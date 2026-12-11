from __future__ import annotations

import json
import unittest
from pathlib import Path

from studies.administrative_punishment_2021.build_inventory import build
from studies.administrative_punishment_2021.check_inventory import check

ROOT = Path(__file__).resolve().parents[1]


class AdministrativePunishmentStudyTests(unittest.TestCase):
    def test_inventory_covers_all_86_articles(self) -> None:
        inventory = build()
        self.assertEqual([item["number"] for item in inventory["articles"]], list(range(1, 87)))
        self.assertTrue(all(item["norms"] for item in inventory["articles"]))

    def test_inventory_has_no_confirmed_errors(self) -> None:
        report = check()
        self.assertEqual(report["coverage"]["articles"], 86)
        self.assertEqual(report["error_count"], 0)
        self.assertEqual(len(report["review_candidates"]), 15)

    def test_committed_inventory_matches_generator(self) -> None:
        committed = json.loads((ROOT / "studies" / "administrative_punishment_2021" / "inventory.json").read_text(encoding="utf-8"))
        self.assertEqual(committed, build())


if __name__ == "__main__":
    unittest.main()
