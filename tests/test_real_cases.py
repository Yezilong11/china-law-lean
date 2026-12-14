from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "data" / "semantic" / "regression" / "real_cases.jsonl"
INVENTORY = ROOT / "data" / "semantic" / "inventory_v2.json"


class RealCaseRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.rows = [json.loads(line) for line in CASES.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
        inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
        cls.norm_ids = {norm["id"] for doc in inventory["documents"] for norm in doc["norms"]}

    def test_at_least_sixty_cases(self) -> None:
        self.assertGreaterEqual(len(self.rows), 60)

    def test_all_cases_have_official_sources(self) -> None:
        self.assertTrue(all(row.get("official_url", "").startswith("https://www.court.gov.cn/") for row in self.rows))

    def test_all_norm_ids_exist(self) -> None:
        for row in self.rows:
            self.assertTrue(row.get("applicable_norm_ids"))
            self.assertTrue(set(row["applicable_norm_ids"]) <= self.norm_ids)

    def test_required_families_are_covered(self) -> None:
        families = {row["detector_family"] for row in self.rows}
        self.assertLessEqual({
            "duty_prohibition_conflict",
            "statutory_exception_priority",
            "external_law_dependency",
            "definition_element_interpretation",
            "procedure_burden_remedy",
            "liability_trigger",
            "version_time_application",
        }, families)


if __name__ == "__main__":
    unittest.main()
