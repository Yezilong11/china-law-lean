"""Aggregate Step-5 legal expert outputs into one review summary."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "reviews" / "legal-experts"
TASKS = {
    "ambiguity-58": ["issue", "conclusion", "reasoning", "authorities", "cases", "confidence", "semantic_annotation", "remaining_uncertainty"],
    "external-policy": ["policy_version", "categories", "decision_order", "boundary_cases", "classifier_changes", "relabel_suggestions", "confidence"],
    "skipped-fragments": ["total", "by_document", "by_region", "classifications", "representatives", "extraction_rules", "estimated_false_skip_range", "confidence"],
    "major-defects": ["cases", "v3_status", "correct_semantics", "regression_assertions", "corpus_audit_recommendation", "confidence"],
}


def load_results(allow_partial: bool) -> tuple[dict, list[str]]:
    results = {}
    errors = []
    for task, required in TASKS.items():
        path = BASE / f"{task}.json"
        if not path.exists():
            errors.append(f"missing {path.name}")
            continue
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{path.name}: {exc}")
            continue
        for field in required:
            if field not in value:
                errors.append(f"{path.name}: missing {field}")
        results[task] = value
    if errors and not allow_partial:
        raise ValueError("; ".join(errors))
    return results, errors


def build_summary(results: dict, errors: list[str], allow_partial: bool) -> dict:
    summary = {"schema_version": 1, "model": "opencode-go/step-5", "tasks": {}, "errors": errors}
    for task, value in results.items():
        entry = {"present": True, "confidence": value.get("confidence")}
        if task == "ambiguity-58":
            entry.update({"conclusion": value.get("conclusion"), "semantic_annotation": value.get("semantic_annotation")})
        elif task == "external-policy":
            entry.update({"policy_version": value.get("policy_version"),
                          "categories": len(value.get("categories", [])),
                          "classifier_changes": len(value.get("classifier_changes", [])),
                          "relabel_suggestions": len(value.get("relabel_suggestions", []))})
        elif task == "skipped-fragments":
            entry.update({"total": value.get("total"),
                          "representatives": len(value.get("representatives", [])),
                          "estimated_false_skip_range": value.get("estimated_false_skip_range")})
        elif task == "major-defects":
            entry.update({"cases": len(value.get("cases", [])),
                          "regression_assertions": len(value.get("regression_assertions", [])),
                          "v3_status": value.get("v3_status")})
        summary["tasks"][task] = entry
    summary["complete"] = len(results) == len(TASKS) and not errors
    summary["allow_partial"] = allow_partial
    return summary


def write_markdown(summary: dict) -> None:
    lines = ["# Step-5 法律专家复核汇总", "", f"完整：{summary['complete']}", "", "| 任务 | 状态 | 置信度 | 关键结果 |", "|---|---|---|---|"]
    for task, entry in summary["tasks"].items():
        key = entry.get("conclusion") or entry.get("policy_version") or entry.get("estimated_false_skip_range") or entry.get("v3_status") or ""
        lines.append(f"| {task} | present | {entry.get('confidence')} | {key} |")
    if summary["errors"]:
        lines.extend(["", "## 错误", ""] + [f"- {e}" for e in summary["errors"]])
    lines.append("")
    (BASE / "summary.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--allow-partial", action="store_true")
    args = parser.parse_args()
    results, errors = load_results(args.allow_partial)
    summary = build_summary(results, errors, args.allow_partial)
    (BASE / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if errors and not args.allow_partial:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
