"""Standalone structural detectors for the semantic audit positive regression.

These detectors intentionally live in a separate module from
``cnlaw.semantic_audit`` (which is owned by the external-policy stream) so the
true-positive regression suite can exercise them without editing the core
auditor.  If the coordinator later decides to wire them into ``audit()`` they
can be imported from here unchanged.

Every detector consumes plain inventory-style dictionaries (the same shape as
``data/semantic/inventory_v2.json``) and returns ``finding`` dictionaries.
"""

from __future__ import annotations

import re
from collections import defaultdict

from .parser import chinese_to_int
from .reference_classifier import classify_reference
from .semantic_audit import can_apply_together, detect_definition_cycles, finding, norm_text
from .semantic_model import Modality

__all__ = [
    "detect_modal_conflicts",
    "detect_duplicate_norm_spans",
    "detect_definition_conflicts",
    "detect_definition_cycles",
    "detect_amount_bound_inversion",
    "detect_time_bound_inversion",
    "detect_dangling_internal_refs",
    "detect_external_refs",
]

AMOUNT_LOWER_RE = re.compile(r"(\d+(?:\.\d+)?)(万|亿)?元(?:以上|起)|不低于\s*(\d+(?:\.\d+)?)(万|亿)?元")
AMOUNT_UPPER_RE = re.compile(r"(\d+(?:\.\d+)?)(万|亿)?元(?:以下|以内|止)|(?:不高于|不超过)\s*(\d+(?:\.\d+)?)(万|亿)?元")

TIME_UNIT_DAYS = {"个工作日": 1.0, "工作日": 1.0, "个月": 30.0, "年": 365.0, "月": 30.0, "日": 1.0, "小时": 1.0 / 24.0}
_TIME_UNIT = r"(个工作日|工作日|个月|年|月|日|小时)"
TIME_LOWER_RE = re.compile(rf"(\d+(?:\.\d+)?)\s*{_TIME_UNIT}\s*(?:以上|起)|(?:不低于|不少于)\s*(\d+(?:\.\d+)?)\s*{_TIME_UNIT}")
TIME_UPPER_RE = re.compile(rf"(\d+(?:\.\d+)?)\s*{_TIME_UNIT}\s*(?:以下|以内|止)|(?:不高于|不超过|最长不超过)\s*(\d+(?:\.\d+)?)\s*{_TIME_UNIT}")

INTERNAL_REF_RE = re.compile(
    r"(本法|本条例|本规定|本办法|本细则)[^。；;]{0,6}?第([0-9一二三四五六七八九十百千零〇两]+)条"
)


def _scaled_amount(number: str, unit: str) -> float:
    value = float(number)
    return value * {"万": 10000.0, "亿": 100000000.0}.get(unit or "", 1.0)


def _amount_bounds(text: str) -> tuple[list[float], list[float]]:
    lower = [_scaled_amount(a, b) if a else _scaled_amount(c, d) for a, b, c, d in AMOUNT_LOWER_RE.findall(text)]
    upper = [_scaled_amount(a, b) if a else _scaled_amount(c, d) for a, b, c, d in AMOUNT_UPPER_RE.findall(text)]
    return lower, upper


def _time_value(number: str, unit: str) -> float:
    return float(number) * TIME_UNIT_DAYS.get(unit, 1.0)


def _time_bounds(text: str) -> tuple[list[float], list[float]]:
    lower = [_time_value(a, b) if a else _time_value(c, d) for a, b, c, d in TIME_LOWER_RE.findall(text)]
    upper = [_time_value(a, b) if a else _time_value(c, d) for a, b, c, d in TIME_UPPER_RE.findall(text)]
    return lower, upper


def _article_number(token: str) -> int | None:
    if token.isdigit():
        return int(token)
    try:
        return chinese_to_int(token)
    except ValueError:
        return None


def _condition_signature(norm: dict) -> tuple[str, ...]:
    return tuple(sorted(c["text"] for c in norm["applicability"]["conditions"]))


def detect_modal_conflicts(norms: list[dict]) -> list[dict]:
    """Same actor/stage/action/condition with incompatible modalities that can co-apply.

    A genuine ``same-subject, same-condition`` modal conflict requires the two
    instances to share an identical applicability-condition signature; otherwise
    the pair is a statutory exception or lex-specialis fine-tuning, not a defect.
    """
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for norm in norms:
        template = norm["template"]
        groups[(template["actor_role"], template["stage"], template["action_key"])].append(norm)
    findings: list[dict] = []
    for group in groups.values():
        for index, left in enumerate(group):
            for right in group[index + 1:]:
                if left["span"]["document"] != right["span"]["document"]:
                    continue
                if _condition_signature(left) != _condition_signature(right):
                    continue
                modalities = {left["template"]["modality"], right["template"]["modality"]}
                conflict = (
                    {Modality.DUTY.value, Modality.PROHIBITION.value} <= modalities
                    or {Modality.PERMISSION.value, Modality.PROHIBITION.value} <= modalities
                )
                if not conflict or not can_apply_together(left, right):
                    continue
                findings.append(finding(
                    "heuristic_review", "applicable_modal_conflict", "error",
                    left["span"]["document"], left["span"]["article"],
                    f"{left['id']} <> {right['id']}",
                    f"{left['template']['modality']} vs {right['template']['modality']}",
                ))
    return findings


def detect_duplicate_norm_spans(norms: list[dict]) -> list[dict]:
    """Two normative instances sharing the exact same source span and identity."""
    seen: dict[tuple, str] = {}
    findings: list[dict] = []
    for norm in norms:
        span = norm["span"]
        key = (
            span["document"], span["article"], span["suffix"], span["paragraph"], span["item"],
            span["start"], span["end"], norm["template"]["id"],
            tuple(sorted((c["text"], c["polarity"], c["scope"]) for c in norm["applicability"]["conditions"])),
            tuple(sorted((c["text"], c["polarity"], c["scope"]) for c in norm["applicability"]["exceptions"])),
            norm["template"].get("consequence", ""),
            norm["applicability"].get("time_scope", ""),
        )
        if key in seen:
            findings.append(finding(
                "data_consistency", "exact_duplicate_norm", "error",
                span["document"], span["article"], norm["id"], f"duplicate of {seen[key]}",
            ))
        else:
            seen[key] = norm["id"]
    return findings


def detect_definition_conflicts(definitions: list[dict]) -> list[dict]:
    """Same term defined differently inside the same scope."""
    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for definition in definitions:
        grouped[(definition["term"], definition["scope"])].append(definition)
    findings: list[dict] = []
    for (term, scope), rows in grouped.items():
        texts = {re.sub(r"\s+", "", row["text"]) for row in rows}
        if len(texts) > 1:
            findings.append(finding(
                "heuristic_review", "definition_conflict", "error",
                rows[0]["span"]["document"], rows[0]["span"]["article"],
                f"{term} has {len(texts)} definitions in {scope}",
            ))
    return findings


def detect_amount_bound_inversion(norms: list[dict]) -> list[dict]:
    """A normative span whose stated monetary lower bound exceeds its upper bound."""
    findings: list[dict] = []
    for norm in norms:
        quote = norm["span"]["quote"]
        lower, upper = _amount_bounds(quote)
        if lower and upper and min(lower) > max(upper):
            findings.append(finding(
                "structural_defect", "amount_bound_inversion", "error",
                norm["span"]["document"], norm["span"]["article"], norm["id"],
                f"lower={min(lower):g} upper={max(upper):g}; {quote[:120]}",
            ))
    return findings


def detect_time_bound_inversion(norms: list[dict]) -> list[dict]:
    """A normative span whose stated time lower bound exceeds its upper bound."""
    findings: list[dict] = []
    for norm in norms:
        quote = norm["span"]["quote"]
        lower, upper = _time_bounds(quote)
        if lower and upper and min(lower) > max(upper):
            findings.append(finding(
                "structural_defect", "time_bound_inversion", "error",
                norm["span"]["document"], norm["span"]["article"], norm["id"],
                f"lower_days={min(lower):g} upper_days={max(upper):g}; {quote[:120]}",
            ))
    return findings


def detect_dangling_internal_refs(norms: list[dict], article_index: dict[str, set[int]]) -> list[dict]:
    """An internal citation to a non-existent article of the same instrument."""
    findings: list[dict] = []
    for norm in norms:
        span = norm["span"]
        known = article_index.get(span["document"])
        if known is None:
            continue
        for match in INTERNAL_REF_RE.finditer(span["quote"]):
            number = _article_number(match.group(2))
            if number is None or number in known:
                continue
            findings.append(finding(
                "structural_defect", "dangling_internal_reference", "error",
                span["document"], span["article"], norm["id"], match.group(0),
            ))
    return findings


def detect_external_refs(norms: list[dict]) -> list[dict]:
    """Advisory cross-document external-law dependencies."""
    findings: list[dict] = []
    for norm in norms:
        quote = norm["span"]["quote"]
        reference = classify_reference(quote)
        if reference.is_external:
            evidence = f"{reference.category}: {reference.reason}; sources={list(reference.sources)}; {quote[:160]}"
            findings.append(finding(
                "external_law_dependency", "external_reference", "review",
                norm["span"]["document"], norm["span"]["article"], norm["id"], evidence,
            ))
    return findings
