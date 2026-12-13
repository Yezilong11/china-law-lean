"""Aggregate Orca worker candidate reviews into a unified audit report."""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "reviews" / "orca"
MANIFEST = BASE / "manifest.json"
OUT_JSON = ROOT / "reviews" / "semantic-candidate-review.json"
OUT_MD = ROOT / "reviews" / "semantic-candidate-review.md"

VERDICTS = {
    "confirmed_issue", "ambiguity", "model_artifact", "not_issue",
    "external_law_dependency", "insufficient_evidence",
}
CONFIDENCES = {"high", "medium", "low"}
SEVERITIES = {"blocking", "major", "minor", "none"}


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_slices() -> dict[str, dict]:
    candidates: dict[str, dict] = {}
    for path in sorted((BASE / "slices").glob("*.jsonl")):
        for row in read_jsonl(path):
            candidate_id = row["candidate_id"]
            row["slice"] = path.stem
            review_key = f"{path.stem}:{candidate_id}"
            if review_key in candidates:
                raise ValueError(f"duplicate candidate id across slices: {review_key}")
            row["review_key"] = review_key
            candidates[review_key] = row
    return candidates


def load_results(candidates: dict[str, dict], allow_partial: bool) -> tuple[list[dict], list[str]]:
    results = []
    errors = []
    seen = set()
    for path in sorted((BASE / "results").glob("*.jsonl")):
        for line_no, row in enumerate(read_jsonl(path), 1):
            cid = row.get("candidate_id", "")
            review_key = f"{path.stem}:{cid}"
            if review_key not in candidates:
                errors.append(f"{path.name}:{line_no}: unknown candidate {review_key}")
                continue
            if review_key in seen:
                errors.append(f"{path.name}:{line_no}: duplicate result {review_key}")
                continue
            seen.add(review_key)
            if row.get("verdict") not in VERDICTS:
                errors.append(f"{path.name}:{line_no}: invalid verdict {row.get('verdict')}")
            if row.get("confidence") not in CONFIDENCES:
                errors.append(f"{path.name}:{line_no}: invalid confidence {row.get('confidence')}")
            if row.get("severity") not in SEVERITIES:
                errors.append(f"{path.name}:{line_no}: invalid severity {row.get('severity')}")
            for field in ("evidence", "reasoning", "recommendation"):
                if not str(row.get(field, "")).strip():
                    errors.append(f"{path.name}:{line_no}: missing {field} for {cid}")
            merged = dict(candidates[review_key])
            merged.update(row)
            results.append(merged)
    missing = sorted(set(candidates) - seen)
    if missing and not allow_partial:
        errors.append(f"missing {len(missing)} candidate results: {missing[:20]}")
    return results, errors


def pct(count: int, total: int) -> str:
    return f"{count / total:.1%}" if total else "0.0%"


def build_report(results: list[dict], candidates: dict[str, dict], errors: list[str], allow_partial: bool) -> dict:
    total = len(candidates)
    by_verdict = Counter(r["verdict"] for r in results)
    by_confidence = Counter(r["confidence"] for r in results)
    by_severity = Counter(r["severity"] for r in results)
    by_category = defaultdict(Counter)
    by_rule = defaultdict(Counter)
    by_slice = defaultdict(Counter)
    for row in results:
        by_category[row["category"]][row["verdict"]] += 1
        by_rule[row["rule"]][row["verdict"]] += 1
        by_slice[row["slice"]][row["verdict"]] += 1

    needs_adjudication = [
        r for r in results
        if r["verdict"] in {"confirmed_issue", "ambiguity", "external_law_dependency"}
        or r["confidence"] == "low"
    ]
    confirmed = [r for r in results if r["verdict"] == "confirmed_issue"]
    artifacts = [r for r in results if r["verdict"] == "model_artifact"]
    return {
        "schema_version": 1,
        "scope": {
            "candidates": total,
            "reviewed": len(results),
            "missing": total - len(results),
            "allow_partial": allow_partial,
        },
        "summary": {
            "by_verdict": dict(sorted(by_verdict.items())),
            "by_confidence": dict(sorted(by_confidence.items())),
            "by_severity": dict(sorted(by_severity.items())),
            "needs_adjudication": len(needs_adjudication),
        },
        "by_category": {k: dict(sorted(v.items())) for k, v in sorted(by_category.items())},
        "by_rule": {k: dict(sorted(v.items())) for k, v in sorted(by_rule.items())},
        "by_slice": {k: dict(sorted(v.items())) for k, v in sorted(by_slice.items())},
        "confirmed_issues": confirmed,
        "model_artifacts": artifacts,
        "needs_adjudication": needs_adjudication,
        "results": results,
        "validation_errors": errors,
        "conclusion": (
            "all candidates reviewed" if total == len(results) and not errors
            else "partial review or validation errors remain"
        ),
    }


def write_markdown(report: dict) -> None:
    scope = report["scope"]
    lines = [
        "# 语义候选多智能体复核报告",
        "",
        "## 覆盖",
        "",
        f"- 候选总数：{scope['candidates']}",
        f"- 已复核：{scope['reviewed']}",
        f"- 未复核：{scope['missing']}",
        f"- 验证错误：{len(report['validation_errors'])}",
        "",
        "## 判定分布",
        "",
        "| 判定 | 数量 | 占比 |",
        "|---|---:|---:|",
    ]
    for verdict, count in report["summary"]["by_verdict"].items():
        lines.append(f"| {verdict} | {count} | {pct(count, scope['reviewed'])} |")
    lines.extend(["", "## 置信度", "", "| 置信度 | 数量 |", "|---|---:|"])
    for confidence, count in report["summary"]["by_confidence"].items():
        lines.append(f"| {confidence} | {count} |")
    lines.extend(["", "## 严重度", "", "| 严重度 | 数量 |", "|---|---:|"])
    for severity, count in report["summary"]["by_severity"].items():
        lines.append(f"| {severity} | {count} |")
    lines.extend(["", "## 分类统计", ""])
    for category, counts in report["by_category"].items():
        lines.append(f"### {category}")
        lines.append("")
        for verdict, count in counts.items():
            lines.append(f"- {verdict}: {count}")
        lines.append("")
    lines.extend(["## 规则统计", ""])
    for rule, counts in report["by_rule"].items():
        lines.append(f"### {rule}")
        lines.append("")
        for verdict, count in counts.items():
            lines.append(f"- {verdict}: {count}")
        lines.append("")
    lines.extend([
        "## 需要仲裁的候选",
        "",
        f"共 {report['summary']['needs_adjudication']} 项。",
        "",
        "| ID | 规则 | 文档 | 条号 | 判定 | 置信度 | 严重度 |",
        "|---|---|---|---:|---|---|---|",
    ])
    for row in report["needs_adjudication"]:
        lines.append(
            f"| {row['review_key']} | {row['rule']} | {row['document']} | {row['article']} | "
            f"{row['verdict']} | {row['confidence']} | {row['severity']} |"
        )
    lines.extend(["", "## 结论", "", report["conclusion"], ""])
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--allow-partial", action="store_true")
    args = parser.parse_args()
    candidates = load_slices()
    results, errors = load_results(candidates, args.allow_partial)
    report = build_report(results, candidates, errors, args.allow_partial)
    OUT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(report)
    print(json.dumps({
        "scope": report["scope"],
        "summary": report["summary"],
        "validation_errors": report["validation_errors"][:20],
        "conclusion": report["conclusion"],
    }, ensure_ascii=False))
    if errors and not args.allow_partial:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
