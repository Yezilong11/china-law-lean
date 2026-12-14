"""Apply aggregated legal-expert norm corrections to the semantic inventory."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "data" / "semantic" / "inventory_v2.json"
SUMMARY = ROOT / "reviews" / "round2" / "norm-review-summary.json"
OUT = ROOT / "reviews" / "round2" / "norm-correction-application.json"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    corrections = {row["norm_id"]: row for row in summary.get("corrections", [])}
    rejected = {row["norm_id"]: row for row in summary.get("rejected", [])}
    changed = []
    removed = []
    for doc in inventory["documents"]:
        kept = []
        for norm in doc["norms"]:
            norm_id = norm["id"]
            if norm_id in rejected:
                removed.append(norm_id)
                continue
            review = corrections.get(norm_id)
            if not review:
                kept.append(norm)
                continue
            if review.get("corrected_template") is not None:
                norm["template"] = review["corrected_template"]
            if review.get("corrected_applicability") is not None:
                norm["applicability"] = review["corrected_applicability"]
            if review.get("corrected_quote") is not None:
                norm["span"]["quote"] = review["corrected_quote"]
            norm["quote_sha256"] = hashlib.sha256(norm["span"]["quote"].encode("utf-8")).hexdigest()
            norm["review_status"] = "expert_corrected"
            norm["expert_review"] = {
                "confidence": review.get("confidence"),
                "evidence": review.get("evidence"),
                "official_url": review.get("official_url"),
            }
            changed.append(norm_id)
            kept.append(norm)
        doc["norms"] = kept
    report = {
        "schema_version": 1,
        "applied": args.apply,
        "corrected": len(changed),
        "rejected": len(removed),
        "corrected_ids": changed,
        "rejected_ids": removed,
    }
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if args.apply:
        INVENTORY.write_text(json.dumps(inventory, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if not k.endswith("_ids")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
