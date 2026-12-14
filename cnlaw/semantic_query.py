"""Practical query and reporting helpers for the semantic v3 inventory."""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "data" / "semantic" / "inventory_v2.json"
AUDIT = ROOT / "data" / "reports" / "semantic-audit.json"
GOLD = ROOT / "data" / "semantic" / "gold"


def load_inventory() -> dict:
    return json.loads(INVENTORY.read_text(encoding="utf-8"))


def query(document: str | None = None, article: int | None = None, suffix: str | None = None,
          modality: str | None = None, actor: str | None = None, keyword: str | None = None) -> dict:
    inventory = load_inventory()
    matches = []
    definitions = []
    skipped = []
    evidence = []
    for doc in inventory["documents"]:
        if document and doc["document"] != document:
            continue
        for norm in doc["norms"]:
            span = norm["span"]
            if article is not None and span["article"] != article:
                continue
            if suffix is not None and span["suffix"] != suffix:
                continue
            if modality and norm["template"]["modality"] != modality:
                continue
            if actor and actor not in norm["template"]["actor_role"]:
                continue
            if keyword and keyword not in json.dumps(norm, ensure_ascii=False):
                continue
            matches.append(norm)
        for definition in doc["definitions"]:
            span = definition["span"]
            if article is not None and span["article"] != article:
                continue
            if suffix is not None and span["suffix"] != suffix:
                continue
            definitions.append(definition)
        for fragment in doc.get("skipped_fragments", []):
            if article is not None and fragment["article"] != article:
                continue
            if suffix is not None and fragment["suffix"] != suffix:
                continue
            skipped.append(fragment)
        for item in doc.get("evidence", []):
            if article is not None and item["article"] != article:
                continue
            if suffix is not None and item["suffix"] != suffix:
                continue
            evidence.append(item)
    return {
        "schema_version": inventory["schema_version"],
        "query": {"document": document, "article": article, "suffix": suffix,
                  "modality": modality, "actor": actor, "keyword": keyword},
        "count": len(matches),
        "norms": matches,
        "definitions": definitions,
        "skipped_fragments": skipped,
        "evidence_fragments": evidence,
    }


def format_text(result: dict) -> str:
    lines = [f"查询：{json.dumps(result['query'], ensure_ascii=False)}", f"规范实例：{result['count']}", ""]
    for norm in result["norms"]:
        t, s, a = norm["template"], norm["span"], norm["applicability"]
        lines.extend([
            f"## {norm['id']}",
            f"- 类型：{t['modality']}",
            f"- 主体：{t['actor_role']}",
            f"- 阶段：{t['stage']}",
            f"- 动作：{t['action_text']}",
            f"- 位置：{s['document']} 第{s['article']}条{s['suffix']}，段{s['paragraph']}，项{s['item'] or '无'}，字符{s['start']}-{s['end']}",
            f"- 条件：{json.dumps(a['conditions'], ensure_ascii=False)}",
            f"- 例外：{json.dumps(a['exceptions'], ensure_ascii=False)}",
            f"- 原文：{s['quote']}",
            "",
        ])
    if result["definitions"]:
        lines.append("## 定义")
        lines.extend(json.dumps(d, ensure_ascii=False, indent=2) for d in result["definitions"])
    if result["skipped_fragments"]:
        lines.append("## 已隔离碎片")
        lines.extend(json.dumps(d, ensure_ascii=False, indent=2) for d in result["skipped_fragments"])
    if result.get("evidence_fragments"):
        lines.append("## 证据成员")
        lines.extend(json.dumps(d, ensure_ascii=False, indent=2) for d in result["evidence_fragments"])
    return "\n".join(lines)


def generate_html(audit_path: Path, output: Path) -> None:
    report = json.loads(audit_path.read_text(encoding="utf-8"))
    scope = report["scope"]
    summary = report["summary"] if "summary" in report else {
        "data_errors": report["data_consistency"]["count"],
        "heuristic_review": report["heuristic_review"]["count"],
        "external_law_dependency": report["external_law_dependency"]["count"],
    }
    rows = []
    for category in ("data_consistency", "heuristic_review", "external_law_dependency"):
        for item in report[category]["items"]:
            rows.append({
                "category": category,
                "rule": item["rule"],
                "severity": item["severity"],
                "document": item["document"],
                "article": item["article"],
                "message": item["message"],
                "evidence": item.get("evidence", ""),
            })
    data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
    doc = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>China Law Lean 语义审计报告</title>
<style>
body {{ font-family: system-ui, sans-serif; margin: 2rem; color: #1f2937; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #d1d5db; padding: .45rem; text-align: left; vertical-align: top; }}
th {{ background: #f3f4f6; position: sticky; top: 0; }}
code {{ color: #7c2d12; }}
.filters {{ margin: 1rem 0; display: flex; gap: .5rem; flex-wrap: wrap; }}
input, select {{ padding: .4rem; }}
.badge {{ display: inline-block; padding: .15rem .45rem; border-radius: .35rem; background: #e5e7eb; }}
</style>
</head>
<body>
<h1>China Law Lean 语义审计报告</h1>
<p>Schema v{report['schema_version']} · 文档 {scope['documents']} · 条文 {scope['articles']} · 规范 {scope['norms']} · 定义 {scope['definitions']} · 隔离碎片 {scope.get('skipped_fragments', 0)}</p>
<p>数据错误 {summary.get('data_errors', 0)} · 启发式复核 {summary.get('heuristic_review', 0)} · 外部法依赖 {summary.get('external_law_dependency', 0)}</p>
<div class="filters">
<input id="q" placeholder="搜索文档、条号、规则、证据">
<select id="category"><option value="">全部类别</option><option>data_consistency</option><option>heuristic_review</option><option>external_law_dependency</option></select>
<select id="severity"><option value="">全部严重度</option><option>error</option><option>review</option><option>major</option><option>minor</option><option>none</option></select>
</div>
<table id="results"><thead><tr><th>类别</th><th>规则</th><th>严重度</th><th>文档</th><th>条号</th><th>信息</th><th>证据</th></tr></thead><tbody></tbody></table>
<script>
const rows = {data};
const q = document.getElementById('q'), category = document.getElementById('category'), severity = document.getElementById('severity');
function render() {{
  const term = q.value.toLowerCase(), cat = category.value, sev = severity.value;
  const body = document.querySelector('#results tbody'); body.innerHTML = '';
  let count = 0;
  for (const r of rows) {{
    if (cat && r.category !== cat) continue;
    if (sev && r.severity !== sev) continue;
    const text = JSON.stringify(r).toLowerCase();
    if (term && !text.includes(term)) continue;
    const tr = document.createElement('tr');
    for (const key of ['category','rule','severity','document','article','message','evidence']) {{
      const td = document.createElement('td'); td.textContent = r[key] ?? ''; tr.appendChild(td);
    }}
    body.appendChild(tr); count++;
  }}
  document.title = `语义审计 ${{count}} 条`;
}}
for (const el of [q, category, severity]) el.addEventListener('input', render);
render();
</script>
</body></html>"""
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(doc, encoding="utf-8")


def validate_gold() -> dict:
    summary = json.loads((GOLD / "summary.json").read_text(encoding="utf-8"))
    candidates = [json.loads(line) for line in (GOLD / "candidates.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    negatives = [json.loads(line) for line in (GOLD / "regression_negatives.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    positives = [json.loads(line) for line in (GOLD / "regression_positives.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    errors = []
    if summary["reviewed"] != 3161 or summary["missing"] != 0:
        errors.append("gold summary is not complete")
    if len(candidates) != 3161:
        errors.append(f"candidate count is {len(candidates)}")
    keys = [r["review_key"] for r in candidates]
    if len(keys) != len(set(keys)):
        errors.append("duplicate review_key")
    for row in candidates:
        for field in ("verdict", "confidence", "severity", "evidence", "reasoning", "recommendation", "adjudication_status"):
            if not str(row.get(field, "")).strip():
                errors.append(f"{row.get('review_key')}: missing {field}")
    if len(negatives) != summary["negative_regression_cases"]:
        errors.append("negative regression count mismatch")
    if len(positives) != summary["positive_cases"]:
        errors.append("positive case count mismatch")
    return {"ok": not errors, "candidates": len(candidates), "negatives": len(negatives),
            "positives": len(positives), "errors": errors}


def main() -> None:
    parser = argparse.ArgumentParser(description="Query and report on the semantic v3 inventory")
    sub = parser.add_subparsers(dest="command", required=True)
    q = sub.add_parser("query")
    q.add_argument("--document")
    q.add_argument("--article", type=int)
    q.add_argument("--suffix")
    q.add_argument("--modality")
    q.add_argument("--actor")
    q.add_argument("--keyword")
    q.add_argument("--json", action="store_true")
    r = sub.add_parser("html")
    r.add_argument("--audit", type=Path, default=AUDIT)
    r.add_argument("--output", type=Path, default=ROOT / "reviews" / "semantic-audit.html")
    sub.add_parser("gold-verify")
    args = parser.parse_args()
    if args.command == "query":
        result = query(args.document, args.article, args.suffix, args.modality, args.actor, args.keyword)
        print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else format_text(result))
    elif args.command == "html":
        generate_html(args.audit, args.output)
        print(f"wrote {args.output}")
    else:
        result = validate_gold()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if not result["ok"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
