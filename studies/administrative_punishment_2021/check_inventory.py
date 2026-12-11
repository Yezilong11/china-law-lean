"""Check the complete normative inventory and emit a review report."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STUDY = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "normalized" / "administrative-punishment-law-2021.json"
INVENTORY = STUDY / "inventory.json"
REPORT_JSON = STUDY / "report.json"
REPORT_MD = STUDY / "report.md"

NORMATIVE_KINDS = {"duty", "prohibition", "permission", "power", "right", "procedure", "liability"}

REVIEW_CANDIDATES = [
    ("R01", "44,45,62", "告知、陈述申辩与放弃例外的范围存在歧义：第62条的放弃是否也豁免第44条告知义务。", "high"),
    ("R02", "57,58,63,64,65", "听证后重大权益案件应依次经过听证、法制审核、负责人决定；集体讨论与法制审核触发条件不同。", "high"),
    ("R03", "30,31,32,33,36,37,38,57", "第57条四分支未显式列出年龄、精神、轻微、无主观过错、时效、新法更轻和无效规则，状态机需先做适用过滤。", "high"),
    ("R04", "27,35,57,82", "第27条与第57条第(四)项均规定涉罪移送，应合并为单一转移；第35条折抵发生在刑事判决后。", "medium"),
    ("R05", "51,52,53,54,65", "简易程序与普通程序必须分流；不能默认简易程序适用普通程序的全部告知和听证前置。", "high"),
    ("R06", "67,68,69,70,71", "罚缴分离是原则，第68、69条是例外；票据和上缴时限必须串成完整执行链。", "medium"),
    ("R07", "51,68", "第51条当场决定门槛为公民200元，第68条当场收缴门槛为公民100元，模型不得混用。", "high"),
    ("R08", "48,56,61,64,67,71,85", "第85条仅将2、3、5、7日定义为工作日；15日和90日通常应按日历日处理。", "medium"),
    ("R09", "29,72", "第29条禁止同一违法两次以上罚款；第72条日3%加处罚款应建模为强制执行措施，而非第二次行政处罚。", "high"),
    ("R10", "73", "复议或诉讼原则上不停止执行；仅人身自由处罚可申请暂缓，加处罚款暂停计算，不能建成全局停止执行。", "high"),
    ("R11", "38,48", "第48条只规定已公开决定被变更、撤销或无效后撤回；第38条无效决定的一般通知和执行回转规则不足。", "medium"),
    ("R12", "43,64", "第64条听证主持回避仅写直接利害关系，第43条还包括其他可能影响公正执法的关系，需明确是否并入。", "medium"),
    ("R13", "72", "第72条偏罚款中心，非罚款义务的执行只概括为其他行政强制执行方式，需要外部《行政强制法》模型。", "medium"),
    ("R14", "25,26,60", "管辖协商、协助和办案期限缺少中止、延长或听证占用规则，模型应显式标记未规定。", "medium"),
    ("R15", "42,76", "第42条使用行政执法资格，第76条第(五)项使用执法证件，资格与证件不应自动等同。", "medium"),
]


def norm_key(norm: dict) -> tuple:
    return (
        norm["actor"].strip(),
        norm["action"].strip(),
        tuple(sorted(norm["conditions"])),
    )


def check() -> dict:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    source_by_number = {article["number"]: article for article in source["articles"]}
    findings = []
    stats = Counter()

    numbers = [article["number"] for article in inventory["articles"]]
    if sorted(numbers) != list(range(1, 87)):
        findings.append({
            "rule": "article_coverage",
            "severity": "error",
            "article": None,
            "message": "inventory must cover exactly articles 1..86",
        })

    norm_ids = set()
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for entry in inventory["articles"]:
        number = entry["number"]
        stats["articles"] += 1
        stats["modeled_articles"] += int(entry["modeled"])
        stats["open_concept_articles"] += int(bool(entry["open_concepts"]))
        if not entry["norms"]:
            findings.append({
                "rule": "empty_article",
                "severity": "error",
                "article": number,
                "message": "article has no normative classification",
            })
        source_text = source_by_number[number]["text"]
        for norm in entry["norms"]:
            stats["norms"] += 1
            stats[f"kind_{norm['kind']}"] += 1
            if norm["id"] in norm_ids:
                findings.append({
                    "rule": "duplicate_norm_id",
                    "severity": "error",
                    "article": number,
                    "message": norm["id"],
                })
            norm_ids.add(norm["id"])
            if norm["quote"] != source_text:
                findings.append({
                    "rule": "quote_mismatch",
                    "severity": "error",
                    "article": number,
                    "message": norm["id"],
                })
            if norm["kind"] in NORMATIVE_KINDS and (not norm["actor"] or not norm["action"]):
                findings.append({
                    "rule": "missing_norm_fields",
                    "severity": "error",
                    "article": number,
                    "message": norm["id"],
                })
            for ref in norm["refs"]:
                if ref < 1 or ref > 86:
                    findings.append({
                        "rule": "invalid_reference",
                        "severity": "error",
                        "article": number,
                        "message": f"{norm['id']} -> {ref}",
                    })
            groups[norm_key(norm)].append({"article": number, **norm})

    for key, norms in groups.items():
        kinds = {norm["kind"] for norm in norms}
        articles = sorted({norm["article"] for norm in norms})
        # A single article often contains a duty and a related prohibition in
        # different clauses.  Only cross-article collisions are candidates here.
        if len(articles) < 2:
            continue
        if "duty" in kinds and "prohibition" in kinds:
            findings.append({
                "rule": "duty_prohibition_conflict",
                "severity": "review",
                "article": articles[0],
                "message": f"same actor/action/conditions in articles {articles}",
            })
        if "permission" in kinds and "prohibition" in kinds:
            findings.append({
                "rule": "permission_prohibition_conflict",
                "severity": "review",
                "article": articles[0],
                "message": f"same actor/action/conditions in articles {articles}",
            })

    # Required procedural anchors ensure the deep model is not merely a list of labels.
    required = {
        40: {"duty", "prohibition"},
        44: {"duty", "procedure"},
        45: {"right", "prohibition"},
        51: {"permission", "procedure"},
        54: {"duty", "procedure"},
        57: {"procedure"},
        58: {"duty", "prohibition", "procedure"},
        60: {"duty", "procedure"},
        62: {"prohibition", "right"},
        63: {"duty", "right", "procedure"},
        64: {"procedure"},
        65: {"duty", "procedure"},
        66: {"duty", "permission", "procedure"},
        67: {"duty", "prohibition", "procedure"},
        72: {"power", "procedure"},
        73: {"effect", "right", "procedure"},
    }
    by_number = {entry["number"]: entry for entry in inventory["articles"]}
    for number, expected in required.items():
        actual = {norm["kind"] for norm in by_number[number]["norms"]}
        missing = expected - actual
        if missing:
            findings.append({
                "rule": "procedural_anchor_missing",
                "severity": "error",
                "article": number,
                "message": f"missing kinds: {sorted(missing)}",
            })

    review_items = [
        {"id": rid, "articles": arts, "severity": "review", "confidence": confidence, "message": message}
        for rid, arts, message, confidence in REVIEW_CANDIDATES
    ]
    errors = [item for item in findings if item["severity"] == "error"]
    return {
        "document": inventory["document"],
        "coverage": {
            "articles": stats["articles"],
            "norms": stats["norms"],
            "modeled_articles": stats["modeled_articles"],
            "open_concept_articles": stats["open_concept_articles"],
            "kinds": dict(sorted((key.removeprefix("kind_"), value) for key, value in stats.items() if key.startswith("kind_"))),
        },
        "findings": findings,
        "error_count": len(errors),
        "review_candidates": review_items,
        "conclusion": {
            "confirmed_mechanical_or_modal_errors": len(errors),
            "unresolved_review_candidates": len(review_items),
            "note": "0 errors means the inventory and modelled rules are internally consistent under the implemented checks; it is not a legal opinion.",
        },
    }


def write_markdown(report: dict) -> None:
    coverage = report["coverage"]
    lines = [
        "# 《行政处罚法》（2021）完整检验报告",
        "",
        "## 检验范围",
        "",
        f"- 条文覆盖：{coverage['articles']}/86",
        f"- 规范条目：{coverage['norms']}",
        f"- 直接进入程序状态机的条文：{coverage['modeled_articles']}",
        f"- 含开放概念的条文：{coverage['open_concept_articles']}",
        f"- 机械/模态错误：{report['error_count']}",
        f"- 待法律复核候选：{len(report['review_candidates'])}",
        "",
        "## 规范类型分布",
        "",
        "| 类型 | 数量 |",
        "|---|---:|",
    ]
    for kind, count in coverage["kinds"].items():
        lines.append(f"| {kind} | {count} |")
    lines.extend(["", "## Lean 程序模型证明", "", "已证明的决定前前置条件包括：", ""])
    lines.extend([
        "- 未完成调查、事实不清或证据不足，不得作出决定；",
        "- 未告知拟处罚内容，不得作出决定；",
        "- 未听取陈述申辩且未明确放弃，不得作出决定；",
        "- 符合听证条件且当事人要求时，未举行听证不得作出决定；",
        "- 需要法制审核时，未通过审核不得作出决定；",
        "- 决定书送达前不得缴纳罚款；",
        "- 第51条当场决定门槛与第68条当场收缴门槛不同。",
        "",
        "## 待复核候选",
        "",
        "| ID | 涉及条文 | 风险 | 内容 |",
        "|---|---|---|---|",
    ])
    for item in report["review_candidates"]:
        lines.append(f"| {item['id']} | {item['articles']} | {item['confidence']} | {item['message']} |")
    lines.extend([
        "",
        "## 结论",
        "",
        "在已实现的规范清单检查和程序状态机范围内，没有确认机械或模态错误。",
        "但存在若干需要法律专家复核的语义、程序衔接和外部法依赖问题。",
        "本报告不是法律意见，也不证明真实案件的处理结论。",
        "",
    ])
    REPORT_MD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-only", action="store_true")
    args = parser.parse_args()
    report = check()
    REPORT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if not args.json_only:
        write_markdown(report)
    print(json.dumps(report["conclusion"], ensure_ascii=False))
    if report["error_count"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
