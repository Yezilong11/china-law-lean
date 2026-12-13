"""Expand a candidate slice into readable source evidence for reviewers."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "reviews" / "orca"
INVENTORY = ROOT / "data" / "semantic" / "inventory_v2.json"
NORMALIZED = ROOT / "data" / "normalized"


def load_inventory() -> tuple[dict, dict, dict]:
    raw = json.loads(INVENTORY.read_text(encoding="utf-8"))
    docs = {d["document"]: d for d in raw["documents"]}
    norms = {n["id"]: n for d in raw["documents"] for n in d["norms"]}
    definitions = {d["document"]: d["definitions"] for d in raw["documents"]}
    return docs, norms, definitions


def load_article(document: str, article: int, suffix: str = "") -> str:
    path = NORMALIZED / f"{document}.json"
    if not path.exists():
        return ""
    doc = json.loads(path.read_text(encoding="utf-8"))
    for row in doc.get("articles", []):
        if row["number"] == article and row.get("suffix", "") == suffix:
            return row["text"]
    return ""


def render_norm(norm: dict | None) -> str:
    if not norm:
        return "_未找到规范实例。_"
    t, s, a = norm["template"], norm["span"], norm["applicability"]
    lines = [
        f"- ID：`{norm['id']}`",
        f"- 模态/主体/阶段：`{t['modality']}` / `{t['actor_role']}` / `{t['stage']}`",
        f"- 动作：{t['action_text']}",
        f"- 位置：{s['document']} 第{s['article']}条{s['suffix']}，段{s['paragraph']}，项{s['item'] or '无'}，字符{s['start']}-{s['end']}",
        f"- 原文：{s['quote']}",
        f"- 条件：{json.dumps(a['conditions'], ensure_ascii=False)}",
        f"- 例外：{json.dumps(a['exceptions'], ensure_ascii=False)}",
        f"- 继承：{json.dumps(norm.get('inherited_from', []), ensure_ascii=False)}",
    ]
    return "\n".join(lines)


def expand_candidate(row: dict, docs: dict, norms: dict, definitions: dict) -> str:
    lines = [f"## {row['candidate_id']} — {row['rule']}", "", f"- 文档：`{row['document']}`", f"- 条号：{row['article']}", f"- 消息：{row['message']}", ""]
    message = row["message"]
    if row["rule"] == "repeated_norm_template":
        match = re.search(r"instances of (.+)$", message)
        template_id = match.group(1) if match else ""
        instances = [n for n in norms.values() if n["template"]["id"] == template_id]
        lines.append(f"模板 `{template_id}` 共 {len(instances)} 个实例：")
        lines.append("")
        lines.extend(render_norm(n) + "\n" for n in instances)
    elif row["rule"] == "applicable_modal_conflict":
        ids = re.findall(r"[A-Za-z0-9-]+-a\d+(?:之[一二三四五六七八九十百零〇两0-9]+)?-p\d+-[A-Za-z0-9\u4e00-\u9fff]+-\d+", message)
        if not ids:
            ids = [part.strip() for part in message.split("<>")]
        for norm_id in ids:
            lines.extend([f"### {norm_id}", "", render_norm(norms.get(norm_id)), ""])
    elif row["rule"] == "definition_conflict":
        term = message.removeprefix("term ").removesuffix(" has 2 definitions")
        for definition in definitions.get(row["document"], []):
            if definition["term"] == term:
                lines.append(json.dumps(definition, ensure_ascii=False, indent=2))
                lines.append("")
    elif row["rule"] == "external_reference":
        lines.append(render_norm(norms.get(message)))
        lines.append("")
    article_text = load_article(row["document"], int(row["article"] or 0))
    if article_text:
        lines.extend(["### 条文上下文", "", article_text, ""])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--slice", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    slice_path = BASE / "slices" / f"{args.slice}.jsonl"
    rows = [json.loads(line) for line in slice_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    docs, norms, definitions = load_inventory()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as fh:
        fh.write(f"# {args.slice} 候选证据\n\n")
        for row in rows:
            fh.write(expand_candidate(row, docs, norms, definitions))
            fh.write("\n")
    print(f"wrote {len(rows)} candidates to {output}")


if __name__ == "__main__":
    main()
