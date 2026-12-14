"""Apply external-policy-1.0.0 adjudications to the gold candidate dataset."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GOLD = ROOT / "data" / "semantic" / "gold"
RELABELS = ROOT / "reviews" / "engineering" / "external-policy-relabels.json"


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def adjudication_status(row: dict) -> str:
    if row["verdict"] == "insufficient_evidence":
        return "insufficient_evidence"
    if row["verdict"] in {"ambiguity", "external_law_dependency"}:
        return "needs_external_review"
    if row["confidence"] == "low" or row["severity"] in {"blocking", "major"}:
        return "needs_human_review"
    return "accepted"


def main() -> None:
    candidates = read_jsonl(GOLD / "candidates.jsonl")
    relabels = json.loads(RELABELS.read_text(encoding="utf-8"))["items"]
    by_key = {row["review_key"]: row for row in candidates}
    applied = []
    for item in relabels:
        key = item["review_key"]
        row = by_key.get(key)
        if not row:
            continue
        old = row["verdict"]
        row["verdict"] = item["suggested_verdict"]
        row["confidence"] = item.get("confidence", row["confidence"])
        row["reasoning"] = item.get("reason", row["reasoning"])
        row["recommendation"] = f"按 external-policy-1.0.0 仲裁为 {row['verdict']}；分类={item.get('category', '')}。"
        row["reviewer"] = "external-policy-1.0.0+step-5"
        row["adjudication_status"] = adjudication_status(row)
        applied.append({"review_key": key, "from": old, "to": row["verdict"], "category": item.get("category")})

    write_jsonl(GOLD / "candidates.jsonl", candidates)
    negatives = [r for r in candidates if r["verdict"] in {"model_artifact", "not_issue"}]
    positives = [r for r in candidates if r["verdict"] in {"confirmed_issue", "ambiguity", "external_law_dependency"}]
    write_jsonl(GOLD / "regression_negatives.jsonl", negatives)
    write_jsonl(GOLD / "regression_positives.jsonl", positives)
    summary = {
        "schema_version": 1,
        "expected": 3161,
        "reviewed": len(candidates),
        "missing": 3161 - len(candidates),
        "by_verdict": dict(sorted(Counter(r["verdict"] for r in candidates).items())),
        "by_adjudication_status": dict(sorted(Counter(r["adjudication_status"] for r in candidates).items())),
        "negative_regression_cases": len(negatives),
        "positive_cases": len(positives),
        "adjudication_policy": "external-policy-1.0.0",
        "relabels_applied": len(applied),
    }
    (GOLD / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    (GOLD / "adjudication-log.json").write_text(json.dumps({"policy": "external-policy-1.0.0", "applied": applied}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
