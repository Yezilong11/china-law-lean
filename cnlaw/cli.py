"""Command-line interface for the China Law Lean pipeline."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .checker import build_report
from .fetch import fetch_all
from .lean_gen import generate_all
from .model import Document
from .parser import normalise_all

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RAW = DATA / "raw"
NORMALIZED = DATA / "normalized"
REPORTS = DATA / "reports"
LEAN_DATA = ROOT / "lean" / "ChinaLaw" / "Data.lean"


def load_documents() -> list[Document]:
    return [
        Document.from_dict(json.loads(path.read_text(encoding="utf-8")))
        for path in sorted(NORMALIZED.glob("*.json"))
    ]


def command_fetch() -> None:
    records = fetch_all(DATA / "manifest.json", RAW)
    RAW.mkdir(parents=True, exist_ok=True)
    for record in records:
        path = RAW / f"{record['entry']['id']}.detail.json"
        path.write_text(
            json.dumps(
                {
                    "entry": record["entry"],
                    "detail": record["detail"],
                    "source": record["source"].__dict__,
                    "docx_path": str(Path(record["docx_path"]).relative_to(ROOT)),
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )


def command_normalize() -> None:
    records = []
    for path in sorted(RAW.glob("*.detail.json")):
        value = json.loads(path.read_text(encoding="utf-8"))
        value["docx_path"] = str(ROOT / value["docx_path"])
        records.append(value)
    if not records:
        raise SystemExit("No raw records found; run `python -m cnlaw.cli fetch` first")
    documents = normalise_all(records)
    NORMALIZED.mkdir(parents=True, exist_ok=True)
    for document in documents:
        path = NORMALIZED / f"{document.id}.json"
        path.write_text(
            json.dumps(document.to_dict(), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    print(f"normalized {len(documents)} documents")


def _write_summary(report: dict) -> None:
    lines = [
        "# 验证报告摘要",
        "",
        f"快照日期：{report['snapshot_date']}",
        "",
        "数据源：国家法律法规数据库",
        "",
        "## 总览",
        "",
        f"- 文件版本：{report['documents']}",
        f"- 条文：{report['articles']:,}",
        f"- 显式引用：{report['references']:,}",
        f"- 已解析引用：{report['resolved_references']:,}",
        f"- 机械检查发现：{report['findings']}",
    ]
    if LEAN_DATA.exists():
        lean_files = [LEAN_DATA] + sorted((ROOT / "lean" / "ChinaLaw" / "Data").glob("*.lean"))
        data_theorems = sum(
            1 for path in lean_files for line in path.read_text(encoding="utf-8").splitlines()
            if line.startswith("theorem ")
        )
        test_theorems = sum(
            1 for line in (ROOT / "lean" / "ChinaLaw" / "Tests.lean").read_text(encoding="utf-8").splitlines()
            if line.startswith("theorem ")
        )
        lines.extend([f"- Lean 数据定理：{data_theorems}", f"- Lean 变异测试：{test_theorems}"])
    lines.extend(["", "## 文件", "", "| 文件 | 条文 | 引用 | 状态 |", "|---|---:|---:|---|"])
    for item in report["document_summaries"]:
        label = item["title"] if item["version"] in item["title"] else f"{item['title']} {item['version']}"
        lines.append(f"| {label} | {item['articles']:,} | {item['references']:,} | {item['official_status']} |")
    lines.extend(["", "## 版本差异", "", "| 法律 | 旧版本 | 新版本 | 新增条号 | 删除条号 | 文本变化条号 |", "|---|---|---|---:|---:|---:|"])
    for diff in report.get("version_diffs", []):
        lines.append(f"| {diff['family']} | {diff['from']} | {diff['to']} | {diff['added']} | {diff['removed']} | {diff['changed']} |")
    lines.extend([
        "",
        "差异按条号文本哈希计算，不代表法律实质变化数量。",
        "",
        "## 结论",
        "",
        "本报告只覆盖当前快照和已实现的机械规则，不覆盖上下文引用、司法解释、规范冲突或法律解释正确性。",
        "",
    ])
    (REPORTS / "summary.md").write_text("\n".join(lines), encoding="utf-8")


def command_check() -> None:
    documents = load_documents()
    if not documents:
        raise SystemExit("No normalized documents found; run `python -m cnlaw.cli normalize` first")
    report = build_report(documents)
    REPORTS.mkdir(parents=True, exist_ok=True)
    (REPORTS / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    _write_summary(report)
    print(
        f"documents={report['documents']} articles={report['articles']} "
        f"references={report['references']} resolved={report['resolved_references']} "
        f"findings={report['findings']}"
    )
    print("findings_by_rule=" + json.dumps(report["findings_by_rule"], ensure_ascii=False))
    errors = report["findings_by_severity"].get("error", 0)
    if errors:
        raise SystemExit(f"verification failed: {errors} error-level findings")


def command_generate() -> None:
    generate_all(NORMALIZED, LEAN_DATA)
    print(f"generated {LEAN_DATA.relative_to(ROOT)}")


def command_verify() -> None:
    command_check()
    command_generate()
    print("offline verification and Lean generation completed")


def command_norms() -> None:
    from .norm_extract import build_inventory
    inventory = build_inventory(NORMALIZED)
    output = DATA / "norms" / "inventory.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(inventory.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"norms={sum(len(item.norms) for item in inventory.documents)} articles={len(inventory.documents)}")


def command_norm_audit() -> None:
    from .norm_audit import audit, write_markdown
    report = audit()
    output = REPORTS / "norm-audit.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(report)
    print(json.dumps({k: report[k] for k in ("error_count", "review_count", "by_rule")}, ensure_ascii=False))
    if report["error_count"]:
        raise SystemExit(1)


def command_norm_generate() -> None:
    from .norm_lean_gen import generate
    generate()


def command_norm_verify() -> None:
    command_norms()
    command_norm_audit()
    command_norm_generate()
    print("normative audit and Lean generation completed")


def command_semantic_extract() -> None:
    from .semantic_extract import build_inventory
    inventory = build_inventory(NORMALIZED)
    output = DATA / "semantic" / "inventory_v2.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(inventory.to_dict(), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"semantic_norms={sum(len(d['norms']) for d in inventory.documents)} documents={len(inventory.documents)}")


def command_semantic_audit() -> None:
    from .semantic_audit import audit, write_markdown
    report = audit()
    output = REPORTS / "semantic-audit.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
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


def command_semantic_generate() -> None:
    from .semantic_lean_gen import generate
    generate()


def command_semantic_verify() -> None:
    command_semantic_extract()
    command_semantic_audit()
    command_semantic_generate()
    print("semantic v3 extraction, audit and Lean generation completed")


def command_semantic_query(args: argparse.Namespace) -> None:
    from .semantic_query import format_text, query
    result = query(args.document, args.article, args.suffix, args.modality, args.actor, args.keyword)
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else format_text(result))


def command_semantic_report(args: argparse.Namespace) -> None:
    from .semantic_query import generate_html
    output = args.output or ROOT / "reviews" / "semantic-audit.html"
    generate_html(REPORTS / "semantic-audit.json", output)
    print(f"wrote {output}")


def command_gold_verify() -> None:
    from .semantic_query import validate_gold
    result = validate_gold()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not result["ok"]:
        raise SystemExit(1)


def command_external_graph(args: argparse.Namespace) -> None:
    from .external_graph import query_graph
    result = query_graph(
        review_key=args.review_key,
        document=args.document,
        source_kind=args.source_kind,
        temporal_status=args.temporal_status,
        confidence=args.confidence,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="China Law Lean verification pipeline")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("fetch", help="download official DOCX sources")
    sub.add_parser("normalize", help="parse DOCX and extract references")
    sub.add_parser("check", help="run mechanical checks")
    sub.add_parser("generate", help="generate Lean data and theorems")
    sub.add_parser("verify", help="run offline checks and generate Lean")
    sub.add_parser("norms", help="extract normative rules from all articles")
    sub.add_parser("norm-audit", help="audit normative rules and faults")
    sub.add_parser("norm-generate", help="generate Lean normative certificates")
    sub.add_parser("norm-verify", help="extract, audit and generate normative certificates")
    sub.add_parser("semantic-extract", help="extract span-aware semantic v3 inventory")
    sub.add_parser("semantic-audit", help="run applicability-first semantic audit")
    sub.add_parser("semantic-generate", help="generate Lean semantic v3 certificates")
    sub.add_parser("semantic-verify", help="extract, audit and generate semantic v3 certificates")
    query_parser = sub.add_parser("semantic-query", help="query semantic norms by document, article, modality or keyword")
    query_parser.add_argument("--document")
    query_parser.add_argument("--article", type=int)
    query_parser.add_argument("--suffix")
    query_parser.add_argument("--modality")
    query_parser.add_argument("--actor")
    query_parser.add_argument("--keyword")
    query_parser.add_argument("--json", action="store_true")
    report_parser = sub.add_parser("semantic-report", help="generate a browsable HTML semantic audit report")
    report_parser.add_argument("--output", type=Path)
    sub.add_parser("gold-verify", help="validate the complete gold candidate dataset")
    graph_parser = sub.add_parser("external-graph", help="query the external dependency source graph")
    graph_parser.add_argument("--review-key")
    graph_parser.add_argument("--document")
    graph_parser.add_argument("--source-kind")
    graph_parser.add_argument("--temporal-status")
    graph_parser.add_argument("--confidence")
    args = parser.parse_args()
    if args.command == "semantic-query":
        command_semantic_query(args)
    elif args.command == "semantic-report":
        command_semantic_report(args)
    elif args.command == "external-graph":
        command_external_graph(args)
    else:
        {"fetch": command_fetch, "normalize": command_normalize, "check": command_check,
         "generate": command_generate, "verify": command_verify, "norms": command_norms,
         "norm-audit": command_norm_audit, "norm-generate": command_norm_generate,
         "norm-verify": command_norm_verify, "semantic-extract": command_semantic_extract,
         "semantic-audit": command_semantic_audit, "semantic-generate": command_semantic_generate,
         "semantic-verify": command_semantic_verify, "gold-verify": command_gold_verify}[args.command]()


if __name__ == "__main__":
    main()
