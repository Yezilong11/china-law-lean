"""Build a gold candidate dataset and regression cases from Orca reviews."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGGREGATE = ROOT / "reviews" / "semantic-candidate-review.json"
INVENTORY = ROOT / "data" / "semantic" / "inventory_v2.json"
OUT = ROOT / "data" / "semantic" / "gold"
CLOSURES = ROOT / "reviews" / "round2" / "major-closure.json"


def closed_fixed_keys() -> set[str]:
    if not CLOSURES.exists():
        return set()
    report = json.loads(CLOSURES.read_text(encoding="utf-8"))
    return {
        key for key, status in report.get("conclusion", {}).items()
        if status == "closed_fixed"
    }


def load_inventory() -> tuple[dict, dict, dict]:
    raw = json.loads(INVENTORY.read_text(encoding="utf-8"))
    norms = {n["id"]: n for d in raw["documents"] for n in d["norms"]}
    templates = {}
    for n in norms.values():
        templates.setdefault(n["template"]["id"], []).append(n["id"])
    definitions = {}
    for d in raw["documents"]:
        for definition in d["definitions"]:
            definitions.setdefault((d["document"], definition["term"]), []).append(definition)
    return norms, templates, definitions


def affected_refs(row: dict, norms: dict, templates: dict, definitions: dict) -> dict:
    norm_ids: list[str] = []
    template_ids: list[str] = []
    definition_terms: list[str] = []
    message = row.get("message", "")
    if row["rule"] == "repeated_norm_template":
        match = re.search(r"instances of (.+)$", message)
        template_id = match.group(1) if match else ""
        if template_id:
            template_ids.append(template_id)
            norm_ids.extend(templates.get(template_id, []))
    elif row["rule"] == "applicable_modal_conflict":
        norm_ids.extend(part.strip() for part in message.split("<>") if part.strip())
    elif row["rule"] == "external_reference":
        if message in norms:
            norm_ids.append(message)
    elif row["rule"] == "definition_conflict":
        term = message.removeprefix("term ").removesuffix(" has 2 definitions")
        definition_terms.append(term)
    return {
        "norm_ids": sorted(set(norm_ids)),
        "template_ids": sorted(set(template_ids)),
        "definition_terms": sorted(set(definition_terms)),
    }


def adjudication_status(row: dict) -> str:
    if row["verdict"] == "insufficient_evidence":
        return "insufficient_evidence"
    if row["verdict"] in {"ambiguity", "external_law_dependency"}:
        return "needs_external_review"
    if row["confidence"] == "low" or row["severity"] in {"blocking", "major"}:
        return "needs_human_review"
    return "accepted"


def build(allow_partial: bool) -> dict:
    report = json.loads(AGGREGATE.read_text(encoding="utf-8"))
    norms, templates, definitions = load_inventory()
    rows = []
    negatives = []
    positives = []
    closed_keys = closed_fixed_keys()
    for result in report["results"]:
        refs = affected_refs(result, norms, templates, definitions)
        row = {
            "review_key": result["review_key"],
            "candidate_id": result["candidate_id"],
            "slice": result["slice"],
            "category": result["category"],
            "rule": result["rule"],
            "document": result["document"],
            "article": result["article"],
            "message": result["message"],
            "verdict": result["verdict"],
            "confidence": result["confidence"],
            "severity": result["severity"],
            "evidence": result["evidence"],
            "reasoning": result["reasoning"],
            "recommendation": result["recommendation"],
            "adjudication_status": (
                "closed_fixed" if result["review_key"] in closed_keys else adjudication_status(result)
            ),
            "reviewer": "orca-opencode-deepseek-v4.1-flash",
            **refs,
        }
        rows.append(row)
        if row["verdict"] in {"model_artifact", "not_issue"}:
            negatives.append(row)
        if row["verdict"] in {"confirmed_issue", "ambiguity", "external_law_dependency"}:
            positives.append(row)

    expected = report["scope"]["candidates"]
    if not allow_partial and len(rows) != expected:
        raise ValueError(f"expected {expected} reviewed candidates, found {len(rows)}")

    summary = {
        "schema_version": 1,
        "expected": expected,
        "reviewed": len(rows),
        "missing": expected - len(rows),
        "by_verdict": dict(sorted(Counter(r["verdict"] for r in rows).items())),
        "by_adjudication_status": dict(sorted(Counter(r["adjudication_status"] for r in rows).items())),
        "negative_regression_cases": len(negatives),
        "positive_cases": len(positives),
    }
    return {"rows": rows, "negatives": negatives, "positives": positives, "summary": summary}


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--allow-partial", action="store_true")
    args = parser.parse_args()
    data = build(args.allow_partial)
    write_jsonl(OUT / "candidates.jsonl", data["rows"])
    write_jsonl(OUT / "regression_negatives.jsonl", data["negatives"])
    write_jsonl(OUT / "regression_positives.jsonl", data["positives"])
    (OUT / "summary.json").write_text(json.dumps(data["summary"], ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(data["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
