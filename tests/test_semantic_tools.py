from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from cnlaw.semantic_query import generate_html, query, validate_gold


class SemanticToolTests(unittest.TestCase):
    def test_query_by_document_and_article(self) -> None:
        result = query(document="civil-code-2020", article=395)
        self.assertGreater(result["count"], 0)
        self.assertTrue(all(n["span"]["article"] == 395 for n in result["norms"]))

    def test_gold_dataset_is_complete(self) -> None:
        result = validate_gold()
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["candidates"], 3161)

    def test_html_report_is_generated(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "report.html"
            generate_html(Path("data/reports/semantic-audit.json"), output)
            text = output.read_text(encoding="utf-8")
            self.assertIn("语义审计报告", text)
            self.assertIn("Schema v3", text)


if __name__ == "__main__":
    unittest.main()
