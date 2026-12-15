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


def normalize_applicability(value: dict | None, norm: dict) -> dict | None:
    if value is None:
        return None
    span = norm["span"]
    scope = (
        f"{span['document']}#{span['article']}{span.get('suffix', '')}"
        f"/p{span['paragraph']}/{span.get('item') or 'root'}"
        f":{span['start']}-{span['end']}"
    )
    for field, polarity in (("conditions", "positive"), ("exceptions", "exception")):
        normalized = []
        for item in value.get(field, []):
            if isinstance(item, str):
                normalized.append({"text": item, "polarity": polarity, "scope": scope})
            else:
                normalized.append(item)
        value[field] = normalized
    if isinstance(value.get("time_scope"), list):
        value["time_scope"] = "|".join(str(item) for item in value["time_scope"] if str(item))
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    normalized = {}
    for path in (ROOT / "data" / "normalized").glob("*.json"):
        doc = json.loads(path.read_text(encoding="utf-8"))
        normalized[doc["id"]] = doc
    corrections = {row["norm_id"]: row for row in summary.get("corrections", [])}
    confirmed = {row["norm_id"]: row for row in summary.get("confirmed_correct", [])}
    rejected = {row["norm_id"]: row for row in summary.get("rejected", [])}
    changed = []
    confirmed_ids = []
    removed = []
    added = []
    for doc in inventory["documents"]:
        kept = []
        extras = []
        for norm in doc["norms"]:
            norm_id = norm["id"]
            if norm_id in rejected:
                removed.append(norm_id)
                continue
            if norm_id in confirmed:
                review = confirmed[norm_id]
                confirmed_ids.append(norm_id)
                norm["review_status"] = "expert_confirmed"
                norm["expert_review"] = {
                    "confidence": review.get("confidence"),
                    "evidence": review.get("evidence"),
                    "official_url": review.get("official_url"),
                }
            review = corrections.get(norm_id)
            if not review:
                kept.append(norm)
                continue
            if review.get("corrected_template") is not None:
                norm["template"] = review["corrected_template"]
            if review.get("corrected_applicability") is not None:
                norm["applicability"] = normalize_applicability(review["corrected_applicability"], norm)
            if review.get("corrected_quote") is not None:
                quote = review["corrected_quote"]
                ndoc = normalized[norm["span"]["document"]]
                article = next(
                    a for a in ndoc["articles"]
                    if a["number"] == norm["span"]["article"] and a.get("suffix", "") == norm["span"]["suffix"]
                )
                start = article["text"].find(quote)
                if start < 0:
                    raise ValueError(f"corrected quote not found for {norm_id}")
                norm["span"]["start"] = start
                norm["span"]["end"] = start + len(quote)
                norm["span"]["quote"] = quote
            if "corrected_inherited_from" in review:
                norm["inherited_from"] = review["corrected_inherited_from"] or []
            if review.get("corrected_table") is not None:
                norm["table"] = review["corrected_table"]
            norm["quote_sha256"] = hashlib.sha256(norm["span"]["quote"].encode("utf-8")).hexdigest()
            norm["review_status"] = "expert_corrected"
            norm["expert_review"] = {
                "confidence": review.get("confidence"),
                "evidence": review.get("evidence"),
                "official_url": review.get("official_url"),
            }
            changed.append(norm_id)
            kept.append(norm)
            extras.extend(review.get("additional_norms", []))
        doc["norms"] = kept + extras
        added.extend(extra["id"] for extra in extras)
    report = {
        "schema_version": 1,
        "applied": args.apply,
        "corrected": len(changed),
        "confirmed": len(confirmed_ids),
        "rejected": len(removed),
        "added": len(added),
        "corrected_ids": changed,
        "confirmed_ids": confirmed_ids,
        "rejected_ids": removed,
        "added_ids": added,
    }
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if args.apply:
        INVENTORY.write_text(json.dumps(inventory, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if not k.endswith("_ids")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
