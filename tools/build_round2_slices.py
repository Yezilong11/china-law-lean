"""Build round-two review slices and per-slice expert specifications."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "reviews" / "round2"

EXTERNAL_SPEC = '''你是中国法律法源与规范依赖专家。仓库位于 E:\\法律+AI计划\\05-Lean的形式化\\china-law-lean。

任务：为分配给你的外部法依赖候选建立可核验的法源图谱。

必须读取：
1. reviews/round2/external-graph/slices/<SLICE>.jsonl
2. data/semantic/gold/candidates.jsonl 中对应 review_key
3. data/semantic/inventory_v2.json 中对应规范实例
4. data/normalized/<document-id>.json
5. reviews/legal-experts/external-policy.md/json
6. 必要时访问国家法律法规数据库、中国人大网、最高人民法院、最高人民检察院、国务院和官方条约库。

逐条输出字段：
- review_key
- source_title：外部法源全称；无法定位时为空
- source_kind：law / administrative_regulation / department_rule / local_rule / judicial_interpretation / treaty / foreign_law / normative_list / department_normative_document / unknown
- source_article：具体条、款、项或条款主题；无法定位时为空
- official_url：官方来源 URL
- source_quote：外部法源原文
- corpus_presence：in_corpus / out_of_corpus / unknown
- temporal_status：in_force / amended / repealed / superseded / unknown
- relationship：application / authority / reservation / interpretation / incorporation / reference
- confidence：high / medium / low
- evidence：裁决依据
- unresolved_reason：无法定位的原因

要求：
- 不得猜造条号、法名或URL。
- 泛指“有关法律/法律规定”只有在能确定具体法源时才填source_title，否则保留unknown并说明。
- 语料内跨文档引用仍为外部依赖，corpus_presence=in_corpus。
- 条约和外国法分别处理，不要把外国法院、互惠单独出现都当成条约依赖。
- 每个候选必须有结论；证据不足时明确标记。
- 只写指定结果文件，不修改黄金集或源码。

输出：
1. reviews/round2/external-graph/results/<SLICE>.jsonl
2. reviews/round2/external-graph/results/<SLICE>.md

JSONL每行一个候选；MD包含统计表、无法定位清单和需要协调者仲裁的候选。
'''

NORM_SPEC = '''你是中国法律规范抽取与解释专家。仓库位于 E:\\法律+AI计划\\05-Lean的形式化\\china-law-lean。

任务：逐条复核分配给你的100个规范实例。

必须读取：
1. reviews/round2/norm-review/slices-compact/<SLICE>.jsonl
2. data/normalized/<document-id>.json 中对应条文
3. data/semantic/inventory_v2.json 中对应规范
4. reviews/legal-experts/major-defects.md/json
5. reviews/legal-experts/skipped-fragments.md/json
6. 必要时访问国家法律法规数据库、中国人大网、最高人民法院、最高人民检察院官方来源。

逐条判断：
- modality 是否正确；
- actor_role 是否正确；
- action_key 是否完整且不是残片；
- stage 是否正确；
- conditions/exceptions/time_scope 是否正确；
- inherited_from 是否遗漏或错误；
- table metadata 是否正确；
- quote 是否准确；
- 是否应拆分为多个规范或合并；
- 是否应拒绝为非规范。

输出 reviews/round2/norm-review/results/<SLICE>.jsonl，每行：
- norm_id
- verdict：confirmed_correct / corrected / rejected / needs_legal_review
- corrected_template：需要修正时给出完整template，否则null
- corrected_applicability：需要修正时给出完整applicability，否则null
- corrected_quote：需要修正时给出，否则null
- confidence：high / medium / low
- evidence：裁决依据
- official_url：如使用外部官方来源

同时输出 reviews/round2/norm-review/results/<SLICE>.md，包含统计、需工程修复清单和需仲裁清单。

要求：
- 不得只按关键词判断；必须阅读所在条文上下文。
- 不得猜造法条或URL。
- 对复合主体、责任触发条件、程序阶段、例外作用域特别严格。
- 只写指定结果文件，不修改inventory、黄金集或源码。
'''


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def build_external() -> None:
    gold = [json.loads(line) for line in (ROOT / "data/semantic/gold/candidates.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    external = [row for row in gold if row["verdict"] == "external_law_dependency"]
    audit = json.loads((ROOT / "data/reports/semantic-audit.json").read_text(encoding="utf-8"))
    findings = {(x["document"], x["article"], x["message"]): x for x in audit["external_law_dependency"]["items"]}
    inventory = json.loads((ROOT / "data/semantic/inventory_v2.json").read_text(encoding="utf-8"))
    norms = {n["id"]: n for d in inventory["documents"] for n in d["norms"]}
    rows = []
    for row in external:
        finding = findings.get((row["document"], row["article"], row["message"]), {})
        norm = norms.get(row["message"]) if row["message"] in norms else None
        rows.append({
            "review_key": row["review_key"], "candidate_id": row["candidate_id"],
            "document": row["document"], "article": row["article"], "message": row["message"],
            "evidence": row["evidence"], "reasoning": row["reasoning"], "recommendation": row["recommendation"],
            "category": finding.get("category"), "source_kind": finding.get("source_kind"),
            "dependency_function": finding.get("dependency_function"),
            "corpus_presence": finding.get("corpus_presence"), "target_status": finding.get("target_status"),
            "sources": finding.get("sources", []),
            "source_quote": norm["span"]["quote"] if norm else "",
            "source_template": norm["template"] if norm else None,
            "source_applicability": norm["applicability"] if norm else None,
        })
    order = {"named_law": 0, "named_administrative_regulation": 1, "named_department_rule": 2,
             "judicial_interpretation": 3, "normative_list": 4, "named_normative_document": 5,
             "treaty": 6, "foreign_law": 7, "reservation": 8, "authority": 9, "generic_application": 10}
    rows.sort(key=lambda r: (order.get(r["category"], 99), r["document"], r["article"], r["review_key"]))
    for index in range(0, len(rows), 120):
        name = f"external-{index // 120 + 1:02d}"
        write_jsonl(BASE / "external-graph" / "slices" / f"{name}.jsonl", rows[index:index + 120])
        (BASE / "specs").mkdir(parents=True, exist_ok=True)
        (BASE / "specs" / f"{name}.md").write_text(EXTERNAL_SPEC.replace("<SLICE>", name), encoding="utf-8")


def build_norms() -> None:
    inventory = json.loads((ROOT / "data/semantic/inventory_v2.json").read_text(encoding="utf-8"))
    rows = []
    for doc in inventory["documents"]:
        for norm in doc["norms"]:
            template = norm["template"]
            applicability = norm["applicability"]
            rows.append({
                "norm_id": norm["id"], "document": norm["span"]["document"],
                "article": norm["span"]["article"], "suffix": norm["span"]["suffix"],
                "paragraph": norm["span"]["paragraph"], "item": norm["span"]["item"],
                "region": norm["span"].get("region", "main"), "quote": norm["span"]["quote"],
                "modality": template["modality"], "actor_role": template["actor_role"],
                "action_key": template["action_key"], "consequence": template["consequence"],
                "stage": template["stage"], "priority": template["priority"],
                "conditions": [c["text"] for c in applicability["conditions"]],
                "exceptions": [c["text"] for c in applicability["exceptions"]],
                "time_scope": applicability["time_scope"], "inherited_from": norm.get("inherited_from", []),
                "table": norm.get("table", {}),
            })
    for index in range(0, len(rows), 100):
        name = f"norm-c{index // 100 + 1:03d}"
        write_jsonl(BASE / "norm-review" / "slices-compact" / f"{name}.jsonl", rows[index:index + 100])
        (BASE / "specs").mkdir(parents=True, exist_ok=True)
        (BASE / "specs" / f"{name}.md").write_text(NORM_SPEC.replace("<SLICE>", name), encoding="utf-8")


def main() -> None:
    build_external()
    build_norms()
    print("round2 slices rebuilt")


if __name__ == "__main__":
    main()
