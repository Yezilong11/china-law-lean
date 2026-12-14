"""True-positive regression suite for the semantic auditor.

Proves the auditor stack does not suppress every candidate: a frozen set of
synthetic, hand-confirmed true positives (one per defect family) must all be
detected, while the adjudicated gold negatives must stay suppressed.

Detectors live in ``cnlaw.semantic_detectors`` so this suite exercises the same
logic the coordinator can later wire into ``cnlaw.semantic_audit`` without the
regression owning edits to that core module.
"""

from __future__ import annotations

import glob
import json
import unittest
from pathlib import Path

import cnlaw.semantic_detectors as D

ROOT = Path(__file__).resolve().parents[1]
POSITIVE_CASES = ROOT / "data" / "semantic" / "regression" / "positive_cases.jsonl"
NEGATIVES = ROOT / "data" / "semantic" / "gold" / "regression_negatives.jsonl"
EVALUATION = ROOT / "reviews" / "engineering" / "positive-regression-evaluation.json"
INVENTORY = ROOT / "data" / "semantic" / "inventory_v2.json"
NORMALIZED = ROOT / "data" / "normalized"
GOLD_SUMMARY = ROOT / "data" / "semantic" / "gold" / "summary.json"


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def detect(case: dict) -> list[dict]:
    family = case["family"]
    if family in {"duty_prohibition_conflict", "permission_prohibition_conflict"}:
        return D.detect_modal_conflicts(case["norms"])
    if family == "duplicate_norm":
        return D.detect_duplicate_norm_spans(case["norms"])
    if family == "definition_conflict":
        return D.detect_definition_conflicts(case["definitions"])
    if family == "definition_cycle":
        return [
            D.finding("heuristic_review", "definition_cycle", "error", "", None, " -> ".join(cycle))
            for _term, cycle in D.detect_definition_cycles(case["definitions"])
        ]
    if family == "amount_bound_inversion":
        return D.detect_amount_bound_inversion(case["norms"])
    if family == "time_bound_inversion":
        return D.detect_time_bound_inversion(case["norms"])
    if family == "dangling_internal_reference":
        return D.detect_dangling_internal_refs(case["norms"], case["article_index"])
    if family == "external_dependency":
        return D.detect_external_refs(case["norms"])
    raise ValueError(f"unknown family: {family}")


def reproduces_as_defect(row: dict, findings: list[dict]) -> bool:
    rule = row["rule"]
    document, article = row["document"], row["article"]
    if rule == "repeated_norm_template":
        return any(f["document"] == document and f["article"] == article
                   and f["rule"] == "repeated_norm_template" for f in findings)
    if rule == "applicable_modal_conflict":
        return any(f["document"] == document and f["article"] == article
                   and f["rule"] == "applicable_modal_conflict" for f in findings)
    if rule == "definition_conflict":
        term = row["message"].removeprefix("term ").removesuffix(" has 2 definitions")
        return any(f["document"] == document and f["article"] == article
                   and f["rule"] == "definition_conflict" and term in f["message"] for f in findings)
    if rule == "definition_cycle":
        return any(f["rule"] == "definition_cycle" and document in f["message"] for f in findings)
    return False


class PositiveRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cases = load_jsonl(POSITIVE_CASES)
        cls.negatives = load_jsonl(NEGATIVES)
        cls.evaluation = json.loads(EVALUATION.read_text(encoding="utf-8"))
        inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
        cls.norms = [n for doc in inventory["documents"] for n in doc["norms"]]
        definitions = [d for doc in inventory["documents"] for d in doc["definitions"]]
        article_index = {}
        for path in glob.glob(str(NORMALIZED / "*.json")):
            doc = json.loads(Path(path).read_text(encoding="utf-8"))
            article_index[doc["id"]] = {a["number"] for a in doc["articles"]}
        cls.corpus_defects = (
            D.detect_modal_conflicts(cls.norms)
            + D.detect_duplicate_norm_spans(cls.norms)
            + D.detect_definition_conflicts(definitions)
            + [D.finding("heuristic_review", "definition_cycle", "error", "", None, " -> ".join(c))
               for _t, c in D.detect_definition_cycles(definitions)]
            + D.detect_amount_bound_inversion(cls.norms)
            + D.detect_time_bound_inversion(cls.norms)
            + D.detect_dangling_internal_refs(cls.norms, article_index)
        )

    def test_positive_cases_have_required_fields(self) -> None:
        self.assertGreaterEqual(len(self.cases), 30)
        families = set()
        for case in self.cases:
            for field in ("id", "family", "rule", "severity", "reason"):
                self.assertTrue(case.get(field), f"{case.get('id')} missing {field}")
            families.add(case["family"])
            if case["family"] in {"definition_conflict", "definition_cycle"}:
                self.assertTrue(case.get("definitions"), case["id"])
            else:
                self.assertTrue(case.get("norms"), case["id"])
        self.assertEqual(len(families), 9, f"expected 9 fault families, got {sorted(families)}")

    def test_all_true_positives_are_detected(self) -> None:
        missed = []
        for case in self.cases:
            found = any(f["rule"] == case["rule"] and f["severity"] == case["severity"]
                        for f in detect(case))
            if not found:
                missed.append(case["id"])
        self.assertEqual(missed, [], f"true positives not detected: {missed}")

    def test_gold_negatives_suppressed_as_defects(self) -> None:
        # The external-policy stream is integrating concurrently; the gold set is
        # 2194+ cases (2196 at the time of writing). The frozen task floor is 2194.
        self.assertGreaterEqual(len(self.negatives), 2194)
        reproduced = [row["candidate_id"] for row in self.negatives
                      if reproduces_as_defect(row, self.corpus_defects)]
        self.assertEqual(reproduced, [], f"negatives reproduced as defects: {reproduced}")
        self.assertEqual(self.evaluation["negative_regression"]["defect_reproduced"], 0)
        self.assertTrue(self.evaluation["negative_regression"]["passed"])
        self.assertEqual(self.evaluation["negative_regression"]["total"], len(self.negatives))

    def test_defect_confusion_matrix_is_consistent(self) -> None:
        positives = len(self.cases)
        negatives = len(self.negatives)
        tp = sum(1 for case in self.cases
                 if any(f["rule"] == case["rule"] and f["severity"] == case["severity"]
                        for f in detect(case)))
        fn = positives - tp
        fp = sum(1 for row in self.negatives if reproduces_as_defect(row, self.corpus_defects))
        tn = negatives - fp
        self.assertEqual((tp, fn, fp, tn), (positives, 0, 0, negatives))

        confusion = self.evaluation["defect_detector_confusion"]
        self.assertEqual((confusion["tp"], confusion["fn"], confusion["fp"], confusion["tn"]),
                         (tp, fn, fp, tn))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        self.assertAlmostEqual(confusion["precision"], round(precision, 4))
        self.assertAlmostEqual(confusion["recall"], round(recall, 4))
        self.assertEqual(self.evaluation["positive_suite"]["total"], positives)

    def test_external_advisory_stays_bounded(self) -> None:
        # external_reference is an advisory review stream, not a defect verdict.
        # Its reproduction on adjudicated negatives must not grow past a tenth of
        # the labelled negative set (false-positive spiral guard).
        advisory = self.evaluation["external_advisory"]
        labelled_negatives = advisory["labelled_negatives"]
        self.assertLessEqual(advisory["reproduced_in_regression"], labelled_negatives // 10)
        self.assertEqual(advisory["tp"] + advisory["fn"], advisory["labelled_positives"])
        self.assertEqual(advisory["fp"] + advisory["tn"], labelled_negatives)
        self.assertEqual(advisory["reproduced_in_regression"], advisory["fp"])

    def test_gold_policy_counts_match_coordinator(self) -> None:
        # After applying external-policy-1.0.0 (35 relabels) the coordinator
        # froze these gold totals; assert the fixtures and evaluation agree.
        summary = json.loads(GOLD_SUMMARY.read_text(encoding="utf-8"))
        self.assertEqual(summary["negative_regression_cases"], 2204)
        self.assertEqual(summary["positive_cases"], 957)
        self.assertEqual(summary["by_verdict"]["external_law_dependency"], 957)
        self.assertEqual(summary["by_verdict"]["model_artifact"], 1533)
        self.assertEqual(summary["by_verdict"]["not_issue"], 671)
        self.assertEqual(summary.get("relabels_applied"), 35)
        self.assertEqual(len(self.negatives), 2204)
        self.assertEqual(self.evaluation["negative_regression"]["total"], 2204)
        self.assertEqual(self.evaluation["external_advisory"]["labelled_positives"], 957)

    def test_corpus_detector_stack_is_clean(self) -> None:
        self.assertGreater(len(self.norms), 26000)
        self.assertEqual(self.corpus_defects, [], f"unexpected corpus defects: {self.corpus_defects[:5]}")
        self.assertEqual(self.evaluation["corpus_audit"]["defect_findings_total"], 0)


if __name__ == "__main__":
    unittest.main()
