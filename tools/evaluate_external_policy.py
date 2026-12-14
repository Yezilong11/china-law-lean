"""Re-evaluate the reference classifier under external-policy-1.0.0.

The harness reads the 2,122 external_reference gold candidates, classifies the
candidate evidence span with :func:`cnlaw.reference_classifier.classify_reference`,
and reports three views:

* ``historical_baseline`` - the metrics committed before this change;
* ``old_labels`` - the pre-existing gold verdicts, scored with the new classifier;
* ``new_policy_labels`` - gold verdicts with the expert relabel suggestions
  (external-policy relabel_suggestions + ambiguity-58 adjudication) applied,
  scored with the new classifier.

Gold labels themselves are never written back; relabels are only applied in
memory for reporting.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cnlaw.reference_classifier import classify_reference

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "data" / "semantic" / "gold" / "candidates.jsonl"
POLICY = ROOT / "reviews" / "legal-experts" / "external-policy.json"
BASELINE = ROOT / "reviews" / "reference-classifier-evaluation.json"
AMBIGUITY_58 = ROOT / "reviews" / "legal-experts" / "ambiguity-58.json"
OUT = ROOT / "reviews" / "engineering" / "external-policy-evaluation.json"

AMBIGUITY_58_KEYS = {"external-01:EXT-0049", "external-01:EXT-0072"}


def load_external_rows() -> list[dict]:
    rows = [json.loads(line) for line in CANDIDATES.read_text(encoding="utf-8").splitlines() if line.strip()]
    return [row for row in rows if str(row.get("slice", "")).startswith("external")]


def policy_overrides() -> dict[str, str]:
    overrides: dict[str, str] = {}
    for item in json.loads(POLICY.read_text(encoding="utf-8")).get("relabel_suggestions", []):
        overrides[item["review_key"]] = item["suggested"]
    for key in AMBIGUITY_58_KEYS:
        overrides[key] = "model_artifact"
    return overrides


def confusion(pairs: list[tuple[bool, bool]]) -> dict:
    tp = tn = fp = fn = 0
    for predicted, expected in pairs:
        if predicted and expected:
            tp += 1
        elif not predicted and not expected:
            tn += 1
        elif predicted and not expected:
            fp += 1
        else:
            fn += 1
    total = tp + tn + fp + fn
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    accuracy = (tp + tn) / total if total else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "tp": tp, "tn": tn, "fp": fp, "fn": fn,
        "precision": round(precision, 6),
        "recall": round(recall, 6),
        "accuracy": round(accuracy, 6),
        "f1": round(f1, 6),
        "total": total,
    }


def sub_metrics(rows: list[dict], predictions: list) -> dict:
    named_total = named_hit = 0
    generic_pred = generic_good = 0
    false_positive_functions = Counter()
    corpus = Counter()
    for row, result in zip(rows, predictions):
        expected = row["verdict"] == "external_law_dependency"
        has_book = "《" in row.get("evidence", "")
        if has_book and expected:
            named_total += 1
            if result.is_external:
                named_hit += 1
        if result.category in {"generic_application", "reservation"}:
            generic_pred += 1
            if expected:
                generic_good += 1
        if result.dependency_function in {"basis", "mention"} and expected:
            false_positive_functions[result.dependency_function] += 1
        corpus[result.corpus_presence] += 1
    return {
        "named_dependency_recall": round(named_hit / named_total, 6) if named_total else None,
        "named_dependency_total": named_total,
        "generic_precision": round(generic_good / generic_pred, 6) if generic_pred else None,
        "generic_predicted": generic_pred,
        "basis_mention_false_negatives": dict(false_positive_functions),
        "corpus_presence_distribution": dict(corpus),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-only", action="store_true")
    args = parser.parse_args()

    rows = load_external_rows()
    overrides = policy_overrides()
    predictions = [classify_reference(row.get("evidence", "")) for row in rows]

    old_pairs = [(result.is_external, row["verdict"] == "external_law_dependency")
                 for row, result in zip(rows, predictions)]
    new_pairs = []
    relabel_applied = []
    for row, result in zip(rows, predictions):
        key = row["review_key"]
        label = overrides.get(key, row["verdict"])
        if key in overrides:
            relabel_applied.append({
                "review_key": key,
                "gold_verdict": row["verdict"],
                "policy_label": label,
                "predicted_category": result.category,
                "predicted_is_external": result.is_external,
            })
        new_pairs.append((result.is_external, label == "external_law_dependency"))

    baseline = json.loads(BASELINE.read_text(encoding="utf-8")) if BASELINE.exists() else {}
    report = {
        "schema_version": 1,
        "policy_version": "external-policy-1.0.0",
        "adjudication_policy": "external-policy-1.0.0",
        "harness": "classify_reference over each candidate evidence span; expected=verdict==external_law_dependency",
        "gold_candidates": len(rows),
        "historical_baseline": {
            "confusion": baseline.get("confusion"),
            "precision": baseline.get("precision"),
            "recall": baseline.get("recall"),
            "accuracy": baseline.get("accuracy"),
            "note": baseline.get("note"),
        },
        "old_labels": {
            "description": "Pre-existing gold verdicts, scored with the new policy classifier.",
            **confusion(old_pairs),
            **sub_metrics(rows, predictions),
        },
        "new_policy_labels": {
            "description": "Gold verdicts with expert relabel suggestions applied in memory, scored with the new policy classifier.",
            "relabels_applied": len(relabel_applied),
            **confusion(new_pairs),
            **sub_metrics(rows, predictions),
        },
        "relabel_detail": relabel_applied,
        "gold_labels_modified": False,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "old_labels": {k: report["old_labels"][k] for k in ("tp", "tn", "fp", "fn", "precision", "recall", "accuracy")},
        "new_policy_labels": {k: report["new_policy_labels"][k] for k in ("tp", "tn", "fp", "fn", "precision", "recall", "accuracy")},
        "relabels_applied": len(relabel_applied),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
