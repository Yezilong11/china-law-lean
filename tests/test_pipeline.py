from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from cnlaw.checker import check_document, version_diffs
from cnlaw.lean_gen import generate_lean
from cnlaw.model import Article, Document, Reference, Source
from cnlaw.parser import chinese_to_int, extract_references, int_to_chinese, parse_articles


def source() -> Source:
    return Source(
        detail_url="https://example.invalid/detail",
        api_url="https://example.invalid/api",
        docx_url="https://example.invalid/docx",
        retrieved_at="2026-12-11",
        sha256="0" * 64,
        bytes=1,
    )


def document(doc_id: str, family: str, articles: list[Article], refs: list[Reference] | None = None) -> Document:
    return Document(
        id=doc_id,
        family=family,
        version="2020",
        title=f"中华人民共和国{family}",
        category="法律",
        authority="全国人民代表大会",
        published="2020-01-01",
        effective="2020-06-01",
        official_status="有效",
        official_article_count=len(articles),
        source=source(),
        articles=articles,
        references=refs or [],
    )


class NumeralTests(unittest.TestCase):
    def test_chinese_numerals(self) -> None:
        cases = {
            "一": 1,
            "十": 10,
            "十一": 11,
            "二十": 20,
            "一百零一": 101,
            "一千二百六十": 1260,
            "二〇二四": 2024,
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(chinese_to_int(text), expected)

    def test_round_trip(self) -> None:
        for number in [1, 9, 10, 11, 20, 99, 100, 101, 110, 999, 1000, 1010, 1260]:
            with self.subTest(number=number):
                self.assertEqual(chinese_to_int(int_to_chinese(number)), number)

    def test_legal_labels_for_ten_to_nineteen(self) -> None:
        self.assertEqual(int_to_chinese(10), "十")
        self.assertEqual(int_to_chinese(11), "十一")
        self.assertEqual(int_to_chinese(19), "十九")


class ParserTests(unittest.TestCase):
    def test_parse_articles_and_headings(self) -> None:
        paragraphs = [
            "中华人民共和国民法典",
            "目录",
            "第一章 基本规定",
            "第一条　为了保护民事主体的合法权益，制定本法。",
            "第二条　民法调整平等主体之间的关系。",
            "第二章 自然人",
            "第三条　民事主体的人身权利受法律保护。",
        ]
        official = {
            (1, ""): {"id": "a1", "path": ["第一章 基本规定"]},
            (2, ""): {"id": "a2", "path": ["第一章 基本规定"]},
            (3, ""): {"id": "a3", "path": ["第二章 自然人"]},
        }
        articles = parse_articles(paragraphs, official)
        self.assertEqual([article.number for article in articles], [1, 2, 3])
        self.assertEqual(articles[0].official_id, "a1")
        self.assertIn("第二章 自然人", articles[2].path)

    def test_parse_article_suffix(self) -> None:
        paragraphs = [
            "第十七条　基础条文。",
            "第十七条之一　附属条文。",
            "第十八条　下一条。",
        ]
        official = {
            (17, ""): {"id": "a17", "path": []},
            (17, "之一"): {"id": "a17-1", "path": []},
            (18, ""): {"id": "a18", "path": []},
        }
        articles = parse_articles(paragraphs, official)
        self.assertEqual([(a.number, a.suffix) for a in articles], [(17, ""), (17, "之一"), (18, "")])
        self.assertEqual(articles[1].official_id, "a17-1")

    def test_reference_extraction(self) -> None:
        target = document(
            "target-2020",
            "target",
            [Article(1, "第一条", "first"), Article(2, "第二条", "second")],
        )
        source_doc = document(
            "source-2020",
            "source",
            [
                Article(1, "第一条", "依照《中华人民共和国target》第二条执行。"),
                Article(2, "第二条", "本法第三条规定了另一事项。"),
            ],
        )
        refs = extract_references(source_doc, [source_doc, target])
        self.assertEqual(len(refs), 2)
        self.assertEqual(refs[0].target_article, 2)
        self.assertTrue(refs[0].resolved)
        self.assertEqual(refs[1].target_article, 3)
        self.assertFalse(refs[1].resolved)
        self.assertEqual(refs[1].kind, "explicit_same_law")


class CheckerTests(unittest.TestCase):
    def test_duplicate_gap_and_date(self) -> None:
        doc = document(
            "broken",
            "broken",
            [Article(1, "第一条", "a"), Article(1, "第一条", "b"), Article(3, "第三条", "c")],
        )
        doc.effective = "2019-01-01"
        rules = {finding.rule for finding in check_document(doc)}
        self.assertIn("duplicate_article_number", rules)
        self.assertIn("article_sequence_gap", rules)
        self.assertIn("effective_before_publication", rules)

    def test_dangling_reference(self) -> None:
        ref = Reference(1, "第二条", "broken", 2, "explicit_same_law", False)
        doc = document("broken", "broken", [Article(1, "第一条", "本法第二条规定了事项。")], [ref])
        rules = {finding.rule for finding in check_document(doc)}
        self.assertIn("unresolved_explicit_reference", rules)


class VersionDiffTests(unittest.TestCase):
    def test_version_diff(self) -> None:
        old = document("old", "sample", [Article(1, "第一条", "old"), Article(2, "第二条", "same")])
        new = document("new", "sample", [Article(2, "第二条", "same"), Article(3, "第三条", "new")])
        new.effective = "2021-01-01"
        diff = version_diffs([new, old])[0]
        self.assertEqual(diff["added"], 1)
        self.assertEqual(diff["removed"], 1)
        self.assertEqual(diff["changed"], 0)


class LeanGenerationTests(unittest.TestCase):
    def test_generate_lean(self) -> None:
        doc = document("sample-2020", "sample", [Article(1, "第一条", "sample")])
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "Data.lean"
            generate_lean([doc], output)
            text = output.read_text(encoding="utf-8")
            self.assertIn("def documents : List Document", text)
            self.assertIn("import ChinaLaw.Data.Sample2020", text)
            module_text = (output.parent / "Data" / "Sample2020.lean").read_text(encoding="utf-8")
            self.assertIn("theorem numbers_contiguous", module_text)
            self.assertIn("decide +kernel", module_text)

    def test_generate_lean_without_effective_date_or_articles(self) -> None:
        doc = document("sample-empty", "sample", [])
        doc.effective = ""
        doc.official_tree_available = False
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "Data.lean"
            generate_lean([doc], output)
            module_text = (output.parent / "Data" / "SampleEmpty.lean").read_text(encoding="utf-8")
            self.assertIn("effective := none", module_text)
            self.assertIn("articleCount := 0", module_text)
            self.assertIn("sourceHash :=", module_text)


if __name__ == "__main__":
    unittest.main()
