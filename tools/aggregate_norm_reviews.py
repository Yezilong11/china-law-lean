"""Aggregate per-norm legal expert reviews and report correction workload."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "reviews" / "round2" / "norm-review"
OUT = ROOT / "reviews" / "round2" / "norm-review-summary.json"


def main() -> None:
    rows = []
    errors = []
    for path in sorted((BASE / "results").glob("norm-c*.jsonl")):
        if path.stem.startswith("norm-c") and len(path.stem) > len("norm-c000"):
            base_name = path.stem[:len("norm-c000")]
            if (BASE / "results" / f"{base_name}.jsonl").exists():
                continue
        for line_no, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{path.name}:{line_no}: {exc}")
                continue
            row["slice"] = path.stem
            rows.append(row)
    by_id = {}
    for row in rows:
        norm_id = row.get("norm_id")
        if not norm_id:
            errors.append(f"missing norm_id in {row.get('slice')}")
            continue
        if norm_id in by_id:
            errors.append(f"duplicate norm_id {norm_id}")
            continue
        by_id[norm_id] = row
    summary = {
        "schema_version": 1,
        "reviewed": len(by_id),
        "expected": 26878,
        "missing": 26878 - len(by_id),
        "by_verdict": dict(Counter(r.get("verdict") for r in by_id.values())),
        "by_confidence": dict(Counter(r.get("confidence") for r in by_id.values())),
        "corrections": [r for r in by_id.values() if r.get("verdict") == "corrected"],
        "confirmed_correct": [r for r in by_id.values() if r.get("verdict") == "confirmed_correct"],
        "rejected": [r for r in by_id.values() if r.get("verdict") == "rejected"],
        "needs_legal_review": [r for r in by_id.values() if r.get("verdict") == "needs_legal_review"],
        "errors": errors,
    }
    OUT.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k not in {"corrections", "confirmed_correct", "rejected", "needs_legal_review"}}, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
