"""Applicability-first semantic audit for the v2 normative inventory."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from .model import Document
from .parser import chinese_to_int
from .reference_classifier import classify_reference
from .semantic_model import Modality

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "data" / "semantic" / "inventory_v2.json"
NORMALIZED = ROOT / "data" / "normalized"
REPORT_JSON = ROOT / "data" / "reports" / "semantic-audit.json"
REPORT_MD = ROOT / "data" / "reports" / "semantic-audit.md"
NEGATIVES = ROOT / "data" / "semantic" / "negative_cases.json"
OLD_AUDIT = ROOT / "data" / "reports" / "norm-audit.json"
LEGO_NODES = ROOT / "reference" / "LEGO" / "data" / "graph" / "nodes.jsonl"
LEGO_EDGES = ROOT / "reference" / "LEGO" / "data" / "graph" / "edges.jsonl"
LEGO_CIVIL = ROOT / "reference" / "LEGO" / "data" / "civil_code.jsonl"


def finding(category: str, rule: str, severity: str, document: str, article: int | None,
            message: str, evidence: str = "") -> dict:
    return {
        "category": category,
        "rule": rule,
        "severity": severity,
        "document": document,
        "article": article,
        "message": message,
        "evidence": evidence,
    }


def norm_text(norm: dict) -> str:
    return " ".join([
        norm["template"].get("action_text", ""),
        norm["template"].get("consequence", ""),
        norm["span"].get("quote", ""),
        " ".join(c["text"] for c in norm["applicability"]["conditions"]),
        " ".join(c["text"] for c in norm["applicability"]["exceptions"]),
    ])


def condition_atom(condition: dict) -> str:
    text = re.sub(r"[\s，,。；;：:（）()]", "", condition["text"])
    return text


def conditions_contradict(left: dict, right: dict) -> bool:
    for a in left["applicability"]["conditions"]:
        for b in right["applicability"]["conditions"]:
            at, bt = condition_atom(a), condition_atom(b)
            if not at or not bt or at == bt:
                continue
            if ("未" in at and at.replace("未", "", 1) == bt) or ("未" in bt and bt.replace("未", "", 1) == at):
                return True
            if "仲裁协议" in at and "仲裁协议" in bt:
                if ("没有" in at or "未达成" in at or "无仲裁" in at) != ("没有" in bt or "未达成" in bt or "无仲裁" in bt):
                    return True
            if "案件有关" in at and "案件无关" in bt or "案件无关" in at and "案件有关" in bt:
                return True
            if ("证明犯罪嫌疑人" in at and "案件无关" in bt) or ("证明犯罪嫌疑人" in bt and "案件无关" in at):
                return True
            if (("仲裁" in at and "裁决" in at) and "仲裁协议" in bt and ("没有" in bt or "未达成" in bt)) or (("仲裁" in bt and "裁决" in bt) and "仲裁协议" in at and ("没有" in at or "未达成" in at)):
                return True
            if "培训" in at and "培训" in bt and "合格" in at and "合格" in bt:
                if ("不合格" in at) != ("不合格" in bt):
                    return True
            if ("违法事实不清" in at or "证据不足" in at) and "有违法行为" in bt:
                return True
            if ("违法事实不清" in bt or "证据不足" in bt) and "有违法行为" in at:
                return True
            if ("未经验收" in at or "验收不合格" in at) and "竣工经验收合格" in bt:
                return True
            if ("未经验收" in bt or "验收不合格" in bt) and "竣工经验收合格" in at:
                return True
            if at == "其他案件" and bt != "其他案件" or bt == "其他案件" and at != "其他案件":
                return True
            if "解除婚姻关系" in at and "调解书" in bt or "解除婚姻关系" in bt and "调解书" in at:
                return True
            if "仲裁裁决被人民法院裁定不予执行" in at and any(token in bt for token in ("仲裁条款", "仲裁协议", "涉外仲裁机构裁决")):
                return True
            if "仲裁裁决被人民法院裁定不予执行" in bt and any(token in at for token in ("仲裁条款", "仲裁协议", "涉外仲裁机构裁决")):
                return True
            if "只有被告人供述" in at and "没有被告人供述" in bt or "只有被告人供述" in bt and "没有被告人供述" in at:
                return True
            if "中断使用3年以上" in at and "连续使用至" in bt or "中断使用3年以上" in bt and "连续使用至" in at:
                return True
    return False


def _condition_article_exception(norm: dict, other_article: int) -> bool:
    for field in ("conditions", "exceptions"):
        for condition in norm["applicability"][field]:
            text = condition["text"]
            if field == "conditions" and "除" not in text:
                continue
            for match in re.finditer(r"第([一二三四五六七八九十百千零〇两0-9]+)条", text):
                try:
                    if chinese_to_int(match.group(1)) == other_article:
                        return True
                except ValueError:
                    continue
    return False


def exception_blocks(left: dict, right: dict) -> bool:
    left_text = norm_text(left)
    right_text = norm_text(right)
    for norm, other, other_text in ((left, right, right_text), (right, left, left_text)):
        for exc in norm["applicability"]["exceptions"]:
            token = condition_atom(exc)
            if len(token) >= 4 and token in re.sub(r"[\s，,。；;：:（）()]", "", other_text):
                return True
            if "法律规定可以" in token and other["template"]["modality"] == Modality.PERMISSION.value:
                return True
        if norm["applicability"]["exceptions"]:
            if other["id"] in norm.get("inherited_from", []):
                return True
            if norm["span"]["paragraph"] == other["span"]["paragraph"]:
                return True
            if norm.get("inherited_from") and other["id"] not in norm["inherited_from"]:
                return True
    if _condition_article_exception(left, right["span"]["article"]):
        return True
    if _condition_article_exception(right, left["span"]["article"]):
        return True
    return False


def can_apply_together(left: dict, right: dict) -> bool:
    if left["template"]["actor_role"] != right["template"]["actor_role"]:
        return False
    if left["template"]["stage"] != right["template"]["stage"]:
        return False
    if conditions_contradict(left, right):
        return False
    if any("非经法定程序" in c["text"] for c in left["applicability"]["conditions"]):
        return False
    if any("非经法定程序" in c["text"] for c in right["applicability"]["conditions"]):
        return False
    if exception_blocks(left, right):
        return False
    modalities = {left["template"]["modality"], right["template"]["modality"]}
    left_conditions = " ".join(c["text"] for c in left["applicability"]["conditions"])
    right_conditions = " ".join(c["text"] for c in right["applicability"]["conditions"])
    if "协商一致" in left_conditions or "协商一致" in right_conditions:
        return False
    if modalities == {Modality.PERMISSION.value, Modality.PROHIBITION.value} or modalities == {Modality.DUTY.value, Modality.PROHIBITION.value}:
        left_list = any(c["text"] == "下列" for c in left["applicability"]["conditions"])
        right_list = any(c["text"] == "下列" for c in right["applicability"]["conditions"])
        if left_list and right_list:
            return False
    return True


def detect_definition_cycles(definitions: list[dict]) -> list[tuple[str, list[str]]]:
    graph: dict[str, set[str]] = defaultdict(set)
    for definition in definitions:
        source = f"{definition['term']}@{definition['scope']}"
        for dep in definition.get("dependencies", []):
            if dep.get("kind") != "definition":
                continue
            for scope in dep.get("target_scopes", []):
                graph[source].add(f"{dep['target']}@{scope}")

    cycles: list[tuple[str, list[str]]] = []
    seen: set[tuple[str, ...]] = set()

    def canonical(cycle: list[str]) -> tuple[str, ...]:
        if not cycle:
            return ()
        rotations = [tuple(cycle[i:] + cycle[:i]) for i in range(len(cycle))]
        return min(rotations)

    def dfs(node: str, stack: list[str]) -> None:
        if node in stack:
            cycle = stack[stack.index(node):] + [node]
            key = canonical(cycle[:-1])
            if key not in seen:
                seen.add(key)
                cycles.append((node, cycle))
            return
        for nxt in graph.get(node, set()):
            dfs(nxt, stack + [node])

    for node in graph:
        dfs(node, [])
    return cycles


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def lego_alignment(inventory: dict, source_docs: dict[str, Document]) -> dict:
    if not LEGO_NODES.exists() or not LEGO_EDGES.exists() or not LEGO_CIVIL.exists():
        return {"available": False}
    nodes = load_jsonl(LEGO_NODES)
    edges = load_jsonl(LEGO_EDGES)
    gold_articles = load_jsonl(LEGO_CIVIL)
    linked = {int(edge["article"]) for edge in edges}
    gold_by_number = {int(row["article_no"]): row for row in gold_articles}
    civil = source_docs.get("civil-code-2020")
    text_matches = 0
    if civil:
        for article in civil.articles:
            gold = gold_by_number.get(article.number)
            if gold:
                local = re.sub(r"^第[一二三四五六七八九十百千零〇两0-9]+条(?:之[一二三四五六七八九十百千零〇两0-9]+)?\s*", "", article.text)
                if re.sub(r"\s+", "", gold["text"]) == re.sub(r"\s+", "", local):
                    text_matches += 1
    civil_inv = next((d for d in inventory["documents"] if d["document"] == "civil-code-2020"), None)
    norms = civil_inv["norms"] if civil_inv else []
    return {
        "available": True,
        "concept_cards": len(nodes),
        "graph_edges": len(edges),
        "gold_articles": len(gold_articles),
        "linked_articles": len(linked),
        "civil_code_text_matches": text_matches,
        "norms_on_linked_articles": sum(1 for n in norms if n["span"]["article"] in linked),
        "definitions": len(civil_inv["definitions"]) if civil_inv else 0,
    }


def audit() -> dict:
    source_docs = {}
    for path in sorted(NORMALIZED.glob("*.json")):
        document = Document.from_dict(json.loads(path.read_text(encoding="utf-8")))
        source_docs[document.id] = document
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))

    data_findings: list[dict] = []
    review_findings: list[dict] = []
    external_findings: list[dict] = []
    stats = Counter()
    norm_ids: set[str] = set()
    template_instances: dict[str, list[dict]] = defaultdict(list)
    exact_norms: set[tuple] = set()
    all_definitions: list[dict] = []
    covered: set[tuple[str, int, str]] = set()

    for doc_inv in inventory["documents"]:
        doc_id = doc_inv["document"]
        source = source_docs.get(doc_id)
        if source is None:
            data_findings.append(finding("data_consistency", "unknown_document", "error", doc_id, None, "inventory document not in source corpus"))
            continue
        article_map = {(a.number, a.suffix): a for a in source.articles}
        stats["skipped_fragments"] += len(doc_inv.get("skipped_fragments", []))
        stats["evidence_fragments"] += len(doc_inv.get("evidence", []))
        for article in source.articles:
            stats["articles"] += 1
            covered.add((source.id, article.number, article.suffix))
        for norm in doc_inv["norms"]:
            stats["norms"] += 1
            span = norm["span"]
            article = article_map.get((span["article"], span["suffix"]))
            if article is None:
                data_findings.append(finding("data_consistency", "unknown_article", "error", doc_id, span["article"], f"unknown article {span['article']}{span['suffix']}"))
                continue
            quote = span["quote"]
            if article.text[span["start"]:span["end"]] != quote:
                data_findings.append(finding("data_consistency", "span_mismatch", "error", doc_id, span["article"], f"span does not match article text: {span['start']}-{span['end']}"))
            if hashlib.sha256(quote.encode("utf-8")).hexdigest() != norm["quote_sha256"]:
                data_findings.append(finding("data_consistency", "quote_hash_mismatch", "error", doc_id, span["article"], norm["id"]))
            if norm["id"] in norm_ids:
                data_findings.append(finding("data_consistency", "duplicate_norm_id", "error", doc_id, span["article"], norm["id"]))
            norm_ids.add(norm["id"])
            exact_key = (
                span["document"], span["article"], span["suffix"], span["paragraph"], span["item"],
                span["start"], span["end"], norm["template"]["id"],
                json.dumps(norm["applicability"], ensure_ascii=False, sort_keys=True),
                norm["template"].get("consequence", ""),
            )
            if exact_key in exact_norms:
                data_findings.append(finding("data_consistency", "exact_duplicate_norm", "error", doc_id, span["article"], norm["id"]))
            exact_norms.add(exact_key)
            template_instances[norm["template"]["id"]].append(norm)
            reference = classify_reference(quote)
            if reference.is_external:
                evidence = (
                    f"{reference.category}: {reference.reason}; "
                    f"function={reference.dependency_function}; "
                    f"source_kind={reference.source_kind}; "
                    f"corpus_presence={reference.corpus_presence}; "
                    f"target_status={reference.target_status}; "
                    f"all_categories={list(reference.all_categories)}; "
                    f"sources={list(reference.sources)}; {quote[:160]}"
                )
                item = finding("external_law_dependency", "external_reference", "review", doc_id, span["article"], norm["id"], evidence)
                item.update({
                    "category": reference.category,
                    "dependency_function": reference.dependency_function,
                    "source_kind": reference.source_kind,
                    "corpus_presence": reference.corpus_presence,
                    "target_status": reference.target_status,
                    "all_categories": list(reference.all_categories),
                    "sources": list(reference.sources),
                    "reason": reference.reason,
                })
                if reference.exception_scope is not None:
                    item["exception_scope"] = reference.exception_scope
                external_findings.append(item)

        for definition in doc_inv["definitions"]:
            all_definitions.append(definition)
            span = definition["span"]
            article = article_map.get((span["article"], span["suffix"]))
            if article is None or article.text[span["start"]:span["end"]] != span["quote"]:
                data_findings.append(finding("data_consistency", "definition_span_mismatch", "error", doc_id, span["article"], definition["term"]))

    expected = {(doc.id, a.number, a.suffix) for doc in source_docs.values() for a in doc.articles}
    missing = sorted(expected - covered)
    for doc_id, article, suffix in missing[:200]:
        data_findings.append(finding("data_consistency", "missing_article", "error", doc_id, article, f"missing article {article}{suffix}"))
    if len(missing) > 200:
        data_findings.append(finding("data_consistency", "missing_articles", "error", "", None, f"{len(missing) - 200} additional missing articles"))

    for template_id, norms in template_instances.items():
        if len(norms) < 2:
            continue
        if any(norm.get("table") for norm in norms):
            continue
        spans = {(n["span"]["document"], n["span"]["article"], n["span"]["suffix"], n["span"]["paragraph"], n["span"]["item"], n["span"]["start"], n["span"]["end"]) for n in norms}
        articles = {(n["span"]["article"], n["span"]["suffix"]) for n in norms}
        if len(spans) > 1 and len(articles) == 1:
            review_findings.append(finding("heuristic_review", "repeated_norm_template", "review", norms[0]["span"]["document"], norms[0]["span"]["article"], f"{len(norms)} instances of {template_id}"))

    groups: dict[tuple, list[dict]] = defaultdict(list)
    for norms in template_instances.values():
        for norm in norms:
            key = (norm["template"]["actor_role"], norm["template"]["stage"], norm["template"]["action_key"])
            groups[key].append(norm)
    for norms in groups.values():
        for i, left in enumerate(norms):
            for right in norms[i + 1:]:
                if left["span"]["document"] != right["span"]["document"]:
                    continue
                modalities = {left["template"]["modality"], right["template"]["modality"]}
                conflict = (
                    {Modality.DUTY.value, Modality.PROHIBITION.value} <= modalities
                    or {Modality.PERMISSION.value, Modality.PROHIBITION.value} <= modalities
                )
                if not conflict or not can_apply_together(left, right):
                    continue
                review_findings.append(finding(
                    "heuristic_review", "applicable_modal_conflict", "review",
                    left["span"]["document"], left["span"]["article"],
                    f"{left['id']} <> {right['id']}",
                    f"{left['template']['modality']} vs {right['template']['modality']}",
                ))

    definitions_by_key: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for definition in all_definitions:
        definitions_by_key[(definition["term"], definition["scope"])].append(definition)
    for (term, scope), definitions in definitions_by_key.items():
        texts = {re.sub(r"\s+", "", d["text"]) for d in definitions}
        if len(texts) > 1:
            review_findings.append(finding("heuristic_review", "definition_conflict", "review", definitions[0]["span"]["document"], definitions[0]["span"]["article"], f"{term} has {len(texts)} definitions in {scope}"))
    for term, cycle in detect_definition_cycles(all_definitions):
        review_findings.append(finding("heuristic_review", "definition_cycle", "review", "", None, f"{term}: {' -> '.join(cycle)}"))

    negative_regression = {"total": 0, "passed": 0, "failed": []}
    if NEGATIVES.exists() and OLD_AUDIT.exists():
        negatives = json.loads(NEGATIVES.read_text(encoding="utf-8"))["cases"]
        old_items = json.loads(OLD_AUDIT.read_text(encoding="utf-8"))["items"]
        for case, old in zip(negatives, old_items):
            negative_regression["total"] += 1
            doc_id, article, old_rule = old["document"], old["article"], old["rule"]
            if old_rule == "duplicate_norm":
                reproduced = any(
                    f["document"] == doc_id and f["article"] == article and f["rule"] == "exact_duplicate_norm"
                    for f in data_findings
                )
            elif old_rule in {"duty_prohibition_conflict", "permission_prohibition_conflict"}:
                reproduced = any(
                    f["document"] == doc_id and f["article"] == article and f["rule"] == "applicable_modal_conflict"
                    for f in review_findings
                )
            elif old_rule == "definition_conflict":
                term = old["message"].removeprefix("term ").removesuffix(" has 2 definitions")
                reproduced = any(
                    f["document"] == doc_id and f["article"] == article and f["rule"] == "definition_conflict" and term in f["message"]
                    for f in review_findings
                )
            elif old_rule == "definition_cycle":
                reproduced = any(
                    f["rule"] == "definition_cycle" and doc_id in f["message"]
                    for f in review_findings
                )
            else:
                reproduced = False
            if reproduced:
                negative_regression["failed"].append(case["id"])
            else:
                negative_regression["passed"] += 1

    all_findings = data_findings + review_findings + external_findings
    return {
        "schema_version": 3,
        "scope": {
            "documents": len(source_docs),
            "articles": stats["articles"],
            "norms": stats["norms"],
            "definitions": len(all_definitions),
            "skipped_fragments": stats["skipped_fragments"],
            "evidence_fragments": stats["evidence_fragments"],
        },
        "data_consistency": {
            "count": len(data_findings),
            "items": data_findings,
        },
        "heuristic_review": {
            "count": len(review_findings),
            "by_rule": dict(sorted(Counter(f["rule"] for f in review_findings).items())),
            "items": review_findings,
        },
        "external_law_dependency": {
            "count": len(external_findings),
            "items": external_findings,
        },
        "negative_regression": negative_regression,
        "lego_alignment": lego_alignment(inventory, source_docs),
        "conclusion": (
            "v2 semantic audit completed with no data-consistency errors and all frozen negatives suppressed."
            if not data_findings and not negative_regression["failed"]
            else "v2 semantic audit requires attention; see data_consistency and negative_regression."
        ),
    }


def write_markdown(report: dict) -> None:
    scope = report["scope"]
    lines = [
        "# 语义层重设计审计报告",
        "",
        "## 范围",
        "",
        f"- 文档：{scope['documents']}",
        f"- 条文：{scope['articles']}",
        f"- 规范实例：{scope['norms']}",
        f"- 定义：{scope['definitions']}",
        "",
        "## 数据一致性",
        "",
        f"- 错误：{report['data_consistency']['count']}",
        "",
        "## 启发式复核",
        "",
        f"- 候选：{report['heuristic_review']['count']}",
    ]
    for rule, count in report["heuristic_review"]["by_rule"].items():
        lines.append(f"- {rule}: {count}")
    lines.extend([
        "",
        "## 外部法依赖",
        "",
        f"- 候选：{report['external_law_dependency']['count']}",
        "",
        "## 40 个冻结负例回归",
        "",
        f"- 通过：{report['negative_regression']['passed']}/{report['negative_regression']['total']}",
        f"- 失败：{report['negative_regression']['failed']}",
        "",
        "## LEGO 民法典黄金参照",
        "",
    ])
    for key, value in report["lego_alignment"].items():
        lines.append(f"- {key}: {value}")
    lines.extend(["", "## 结论", "", report["conclusion"], ""])
    REPORT_MD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-only", action="store_true")
    args = parser.parse_args()
    report = audit()
    REPORT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if not args.json_only:
        write_markdown(report)
    print(json.dumps({
        "scope": report["scope"],
        "data_errors": report["data_consistency"]["count"],
        "review": report["heuristic_review"]["count"],
        "external": report["external_law_dependency"]["count"],
        "negative_regression": report["negative_regression"],
        "lego": report["lego_alignment"],
    }, ensure_ascii=False))
    if report["data_consistency"]["count"] or report["negative_regression"]["failed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
