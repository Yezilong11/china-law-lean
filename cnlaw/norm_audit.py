"""Corpus-wide normative-rule audit.

The audit separates mechanical errors from review candidates.  Heuristic
extraction is never treated as legally confirmed; semantic findings are always
review-level unless they are direct data-integrity failures.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from .model import Document
from .norm_model import KINDS, NormInventory
from .parser import chinese_to_int

ROOT = Path(__file__).resolve().parents[1]
NORM_INVENTORY = ROOT / "data" / "norms" / "inventory.json"
NORMALIZED = ROOT / "data" / "normalized"
REPORT_JSON = ROOT / "data" / "reports" / "norm-audit.json"
REPORT_MD = ROOT / "data" / "reports" / "norm-audit.md"

NORMATIVE = {"duty", "prohibition", "permission", "power", "right", "penalty", "liability", "procedure"}
FAMILY_BY_RULE = {
    "coverage": "metadata",
    "duplicate_norm_id": "numbering",
    "quote_mismatch": "wording",
    "quote_hash_mismatch": "wording",
    "invalid_kind": "metadata",
    "missing_norm_fields": "logic",
    "invalid_reference": "reference",
    "duty_prohibition_conflict": "logic",
    "permission_prohibition_conflict": "logic",
    "definition_conflict": "logic",
    "definition_cycle": "logic",
    "impossible_condition": "logic",
    "amount_range_invalid": "logic",
    "period_range_invalid": "logic",
    "stale_status_word": "outdated",
    "duplicate_norm": "numbering",
}


def finding(rule: str, severity: str, document: str, article: int | None, message: str, evidence: str = "") -> dict:
    return {
        "rule": rule,
        "family": FAMILY_BY_RULE.get(rule, "logic"),
        "severity": severity,
        "document": document,
        "article": article,
        "message": message,
        "evidence": evidence,
    }


def norm_key(norm: dict) -> tuple:
    return (
        norm["document"],
        norm["actor"].strip(),
        re.sub(r"\s+", "", norm["action"]),
        tuple(sorted(norm["conditions"])),
    )


def definition_term(norm: dict) -> str:
    text = norm["action"] + " " + norm["quote"]
    match = re.search(r"[“\"]([^”\"]+)[”\"]", text)
    if match:
        return match.group(1).strip()
    match = re.search(r"([\u4e00-\u9fffA-Za-z0-9]{2,30})是指", text)
    return match.group(1).strip() if match else ""


def amount_value(number: str, unit: str) -> float:
    digit = re.search(r"\d+(?:\.\d+)?", number)
    if digit:
        value = float(digit.group())
        if number.endswith("亿"):
            value *= 100_000_000
        elif number.endswith("万"):
            value *= 10_000
    elif number.endswith("亿"):
        value = float(chinese_to_int(number[:-1])) * 100_000_000
    elif number.endswith("万"):
        value = float(chinese_to_int(number[:-1])) * 10_000
    else:
        value = float(chinese_to_int(number))
    if unit == "万":
        value *= 10_000
    elif unit == "亿":
        value *= 100_000_000
    return value


def check_amount_ranges(norm: dict) -> list[str]:
    errors = []
    text = norm["quote"]
    num = r"[零〇一二三四五六七八九十百千万亿两0-9]+"
    pattern = re.compile(rf"({num})(万|亿)?元(?:以上|以下)?(?:至|到|-)?({num})(万|亿)?元")
    for match in pattern.finditer(text):
        low = amount_value(match.group(1), match.group(2) or "")
        high = amount_value(match.group(3), match.group(4) or "")
        if low > high:
            errors.append(f"amount range {match.group(0)} has minimum {low:g} > maximum {high:g}")
    return errors


def check_period_ranges(norm: dict) -> list[str]:
    errors = []
    num = r"[零〇一二三四五六七八九十百千两0-9]+"
    pattern = re.compile(rf"({num})(日|月|年)(?:至|到|-)({num})(日|年|月)")
    for match in pattern.finditer(norm["quote"]):
        if match.group(2) != match.group(4):
            continue
        left = int(match.group(1)) if match.group(1).isdigit() else chinese_to_int(match.group(1))
        right = int(match.group(3)) if match.group(3).isdigit() else chinese_to_int(match.group(3))
        if left > right:
            errors.append(f"period range {match.group(0)} is reversed")
    return errors


def detect_definition_cycles(definitions: dict[str, list[dict]]) -> list[tuple[str, list[str]]]:
    graph: dict[str, set[str]] = defaultdict(set)
    for term, norms in definitions.items():
        for norm in norms:
            text = norm["action"] + " " + norm["quote"]
            for other in definitions:
                if other != term and other in text:
                    graph[term].add(other)

    cycles: list[tuple[str, list[str]]] = []
    seen: set[tuple[str, ...]] = set()

    def dfs(node: str, stack: list[str]) -> None:
        if node in stack:
            cycle = stack[stack.index(node):] + [node]
            key = tuple(cycle)
            if key not in seen:
                seen.add(key)
                cycles.append((node, cycle))
            return
        for nxt in graph.get(node, set()):
            dfs(nxt, stack + [node])

    for term in definitions:
        dfs(term, [])
    return cycles


def audit() -> dict:
    source_docs = {}
    for path in sorted(NORMALIZED.glob("*.json")):
        document = Document.from_dict(json.loads(path.read_text(encoding="utf-8")))
        source_docs[document.id] = document

    inventory = NormInventory.from_dict(json.loads(NORM_INVENTORY.read_text(encoding="utf-8"))) if hasattr(NormInventory, "from_dict") else None
    if inventory is None:
        raw = json.loads(NORM_INVENTORY.read_text(encoding="utf-8"))
        inventory = NormInventory(schema_version=raw["schema_version"], documents=[])
        from .norm_model import ArticleCoverage, Norm
        for item in raw["documents"]:
            norms = [Norm(**norm) for norm in item["norms"]]
            inventory.documents.append(ArticleCoverage(
                document=item["document"], article=item["article"], classification=item["classification"],
                norms=norms, review_status=item["review_status"], article_suffix=item.get("article_suffix", "")
            ))

    findings: list[dict] = []
    stats = Counter()
    norm_ids: set[str] = set()
    groups: dict[tuple, list[dict]] = defaultdict(list)
    definitions: dict[str, list[dict]] = defaultdict(list)
    seen_norms: set[tuple] = set()
    covered: set[tuple[str, int, str]] = set()

    for item in inventory.documents:
        stats["articles"] += 1
        key = (item.document, item.article, item.article_suffix)
        if key in covered:
            findings.append(finding("coverage", "error", item.document, item.article, "duplicate article coverage entry"))
        covered.add(key)
        source = source_docs.get(item.document)
        if source is None:
            findings.append(finding("coverage", "error", item.document, item.article, "inventory document not in source corpus"))
            continue
        article = next((a for a in source.articles if a.number == item.article and a.suffix == item.article_suffix), None)
        if article is None:
            findings.append(finding("coverage", "error", item.document, item.article, "inventory article not in source document"))
            continue
        if not item.norms:
            findings.append(finding("coverage", "error", item.document, item.article, "article has no normative entries"))
        for norm_value in item.norms:
            norm = norm_value.to_dict()
            stats["norms"] += 1
            stats[f"kind_{norm['kind']}"] += 1
            if norm["id"] in norm_ids:
                findings.append(finding("duplicate_norm_id", "error", norm["document"], norm["article"], norm["id"]))
            norm_ids.add(norm["id"])
            if norm["kind"] not in KINDS:
                findings.append(finding("invalid_kind", "error", norm["document"], norm["article"], norm["kind"]))
            if norm["quote"] not in article.text:
                findings.append(finding("quote_mismatch", "error", norm["document"], norm["article"], norm["id"], norm["quote"][:120]))
            if hashlib.sha256(norm["quote"].encode("utf-8")).hexdigest() != norm["quote_sha256"]:
                findings.append(finding("quote_hash_mismatch", "error", norm["document"], norm["article"], norm["id"]))
            if norm["kind"] in NORMATIVE and (not norm["actor"] or not norm["action"]):
                findings.append(finding("missing_norm_fields", "error", norm["document"], norm["article"], norm["id"]))
            article_numbers = {a.number for a in source.articles}
            for ref in norm["refs"]:
                if ref not in article_numbers:
                    findings.append(finding("invalid_reference", "error", norm["document"], norm["article"], f"{norm['id']} -> {ref}"))
            groups[norm_key(norm)].append(norm)
            if norm["kind"] == "definition":
                term = definition_term(norm)
                if term:
                    definitions[term].append(norm)
            for message in check_amount_ranges(norm):
                findings.append(finding("amount_range_invalid", "error", norm["document"], norm["article"], message, norm["id"]))
            for message in check_period_ranges(norm):
                findings.append(finding("period_range_invalid", "error", norm["document"], norm["article"], message, norm["id"]))
            if re.search(r"已废止|现已废止|现行有效", norm["quote"]):
                findings.append(finding("stale_status_word", "review", norm["document"], norm["article"], norm["id"], norm["quote"][:120]))
            conditions = norm["conditions"]
            for left in conditions:
                for right in conditions:
                    if left == right:
                        continue
                    if "未" in left:
                        term = left.replace("未", "", 1).strip()
                        if term and term in right and "未" not in right:
                            findings.append(finding("impossible_condition", "review", norm["document"], norm["article"], f"{left} <> {right}", norm["id"]))
            duplicate_key = (norm["document"], norm["article"], norm["kind"], norm["action"], norm["quote"])
            if duplicate_key in seen_norms:
                findings.append(finding("duplicate_norm", "review", norm["document"], norm["article"], norm["id"]))
            seen_norms.add(duplicate_key)

    expected = {(doc_id, article.number, article.suffix) for doc_id, doc in source_docs.items() for article in doc.articles}
    missing = sorted(expected - covered)
    for doc_id, article, suffix in missing[:200]:
        findings.append(finding("coverage", "error", doc_id, article, f"source article {article}{suffix} missing from normative inventory"))
    if len(missing) > 200:
        findings.append(finding("coverage", "error", "", None, f"{len(missing) - 200} additional missing articles omitted"))

    for norms in groups.values():
        kinds = {norm["kind"] for norm in norms}
        articles = sorted({f"{norm['article']}{norm.get('article_suffix', '')}" for norm in norms})
        if len({norm["document"] for norm in norms}) < 1 or len(articles) < 2:
            continue
        if "duty" in kinds and "prohibition" in kinds:
            findings.append(finding("duty_prohibition_conflict", "review", norms[0]["document"], norms[0]["article"], f"same key in articles {articles}"))
        if "permission" in kinds and "prohibition" in kinds:
            findings.append(finding("permission_prohibition_conflict", "review", norms[0]["document"], norms[0]["article"], f"same key in articles {articles}"))

    for term, norms in definitions.items():
        texts = {re.sub(r"\s+", "", norm["action"]) for norm in norms}
        if len(texts) > 1:
            findings.append(finding("definition_conflict", "review", norms[0]["document"], norms[0]["article"], f"term {term} has {len(texts)} definitions"))
    for term, cycle in detect_definition_cycles(definitions):
        findings.append(finding("definition_cycle", "review", definitions[term][0]["document"], definitions[term][0]["article"], f"{term}: {' -> '.join(cycle)}"))

    by_rule = Counter(item["rule"] for item in findings)
    by_severity = Counter(item["severity"] for item in findings)
    by_family = Counter(item["family"] for item in findings)
    errors = [item for item in findings if item["severity"] == "error"]
    return {
        "schema_version": 1,
        "scope": {
            "documents": len(source_docs),
            "articles": stats["articles"],
            "norms": stats["norms"],
            "kinds": dict(sorted((key.removeprefix("kind_"), value) for key, value in stats.items() if key.startswith("kind_"))),
        },
        "findings": len(findings),
        "error_count": len(errors),
        "review_count": by_severity.get("review", 0),
        "by_rule": dict(sorted(by_rule.items())),
        "by_family": dict(sorted(by_family.items())),
        "by_severity": dict(sorted(by_severity.items())),
        "items": findings,
        "conclusion": (
            "No mechanical normative-inventory errors were found."
            if not errors else
            f"{len(errors)} mechanical normative-inventory errors require correction."
        ),
    }


def write_markdown(report: dict) -> None:
    scope = report["scope"]
    lines = [
        "# 规范规则审计报告",
        "",
        "## 范围",
        "",
        f"- 文件：{scope['documents']}",
        f"- 条文：{scope['articles']}",
        f"- 规范条目：{scope['norms']}",
        f"- 机械错误：{report['error_count']}",
        f"- 复核候选：{report['review_count']}",
        "",
        "## 规范类型",
        "",
        "| 类型 | 数量 |",
        "|---|---:|",
    ]
    for kind, count in scope["kinds"].items():
        lines.append(f"| {kind} | {count} |")
    lines.extend(["", "## 故障分布", "", "| 规则 | 数量 |", "|---|---:|"])
    for rule, count in report["by_rule"].items():
        lines.append(f"| {rule} | {count} |")
    lines.extend([
        "",
        "## 结论",
        "",
        report["conclusion"],
        "",
        "所有语义类发现均为复核候选，不构成法律意见。自动抽取条目在获得法律复核前仍标记为 pending。",
        "",
    ])
    REPORT_MD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-only", action="store_true")
    args = parser.parse_args()
    report = audit()
    REPORT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if not args.json_only:
        write_markdown(report)
    print(json.dumps({k: report[k] for k in ("documents", "articles", "norms", "error_count", "review_count") if k in report}, ensure_ascii=False))
    print(json.dumps(report["by_rule"], ensure_ascii=False))
    if report["error_count"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
