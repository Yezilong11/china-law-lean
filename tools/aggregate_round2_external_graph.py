"""Aggregate and validate round-two external dependency graph reviews."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "reviews" / "round2" / "external-graph"
OUT = ROOT / "data" / "semantic" / "external-graph.json"


def main() -> None:
    rows = []
    errors = []
    for path in sorted((BASE / "results").glob("external-*.jsonl")):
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
    by_key = {}
    for row in rows:
        key = row.get("review_key")
        if not key:
            errors.append(f"missing review_key in {row.get('slice')}")
            continue
        if key in by_key:
            errors.append(f"duplicate review_key {key}")
            continue
        by_key[key] = row
    required = {
        "source_title", "source_kind", "source_article", "official_url", "source_quote",
        "corpus_presence", "temporal_status", "relationship", "confidence", "evidence",
    }
    for key, row in by_key.items():
        missing = sorted(required - row.keys())
        if missing:
            errors.append(f"{key}: missing {missing}")
    summary = {
        "schema_version": 1,
        "total": len(by_key),
        "by_source_kind": dict(Counter(r.get("source_kind") for r in by_key.values())),
        "by_corpus_presence": dict(Counter(r.get("corpus_presence") for r in by_key.values())),
        "by_temporal_status": dict(Counter(r.get("temporal_status") for r in by_key.values())),
        "by_relationship": dict(Counter(r.get("relationship") for r in by_key.values())),
        "by_confidence": dict(Counter(r.get("confidence") for r in by_key.values())),
        "errors": errors,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"summary": summary, "dependencies": list(by_key.values())}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
