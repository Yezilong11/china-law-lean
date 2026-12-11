from __future__ import annotations

import json
import unittest
from pathlib import Path

from cnlaw.model import Article, Document, Source
from cnlaw.norm_audit import check_amount_ranges, check_period_ranges, detect_definition_cycles
from cnlaw.norm_extract import extract_document

ROOT = Path(__file__).resolve().parents[1]


def sample_document() -> Document:
    source = Source("https://example.invalid/detail", "https://example.invalid/api", "https://example.invalid/docx", "2026-12-12", "a" * 64, 1)
    return Document(
        id="sample", family="sample", version="1", title="示例法", category="法律", authority="全国人民代表大会",
        published="2020-01-01", effective="2020-06-01", official_status="有效", official_article_count=2,
        source=source,
        articles=[
            Article(1, "第一条", "第一条　行政机关应当依法履行职责。"),
            Article(2, "第二条", "第二条　当事人不得提供虚假材料。"),
        ],
    )


class NormExtractionTests(unittest.TestCase):
    def test_extract_duty_and_prohibition(self) -> None:
        coverage = extract_document(sample_document())
        self.assertEqual(len(coverage), 2)
        self.assertEqual(coverage[0].norms[0].kind, "duty")
        self.assertEqual(coverage[1].norms[0].kind, "prohibition")
        for item in coverage:
            self.assertIn(item.norms[0].quote, sample_document().articles[item.article - 1].text)

    def test_amount_and_period_ranges(self) -> None:
        self.assertEqual(check_amount_ranges({"quote": "处十万元以上一百万元以下罚款"}), [])
        self.assertTrue(check_amount_ranges({"quote": "处一百万元以上十万元以下罚款"}))
        self.assertTrue(check_period_ranges({"quote": "七日至五日内完成"}))
        self.assertEqual(check_period_ranges({"quote": "五日至七日内完成"}), [])

    def test_definition_cycle(self) -> None:
        definitions = {
            "甲": [{"action": "甲是指乙", "quote": "甲是指乙"}],
            "乙": [{"action": "乙是指甲", "quote": "乙是指甲"}],
        }
        cycles = detect_definition_cycles(definitions)
        self.assertTrue(cycles)


class CommittedNormInventoryTests(unittest.TestCase):
    def test_inventory_covers_all_source_articles(self) -> None:
        inventory = json.loads((ROOT / "data" / "norms" / "inventory.json").read_text(encoding="utf-8"))
        covered = {(item["document"], item["article"], item.get("article_suffix", "")) for item in inventory["documents"]}
        expected = set()
        for path in (ROOT / "data" / "normalized").glob("*.json"):
            document = json.loads(path.read_text(encoding="utf-8"))
            for article in document["articles"]:
                expected.add((document["id"], article["number"], article.get("suffix", "")))
        self.assertEqual(covered, expected)


if __name__ == "__main__":
    unittest.main()
