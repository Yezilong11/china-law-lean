from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

from cnlaw.model import Document
from cnlaw.semantic_regions import (
    CELL,
    DEFINITION,
    EVIDENCE,
    MAIN,
    NORMATIVE,
    STRUCTURAL,
    definition_term_v3,
    is_definition_text,
    scan_article,
)

ROOT = Path(__file__).resolve().parents[1]
NORMALIZED = ROOT / "data" / "normalized"
EXPERT = ROOT / "reviews" / "legal-experts" / "skipped-fragments.json"


def load(document_id: str) -> Document:
    return Document.from_dict(json.loads((NORMALIZED / f"{document_id}.json").read_text(encoding="utf-8")))


def article(document_id: str, number: int):
    return next(a for a in load(document_id).articles if a.number == number)


def scan(document_id: str, number: int):
    text = article(document_id, number).text
    paragraphs = []
    for index, match in enumerate(re.finditer(r"[^\n]+", text)):
        if match.group(0).strip():
            paragraphs.append((index, match.group(0), match.start()))
    return text, scan_article(paragraphs)


def events(result):
    return result.events


def find(events_list, needle: str):
    return [e for e in events_list if needle in e.text]


class CompanyLawFalseTableTests(unittest.TestCase):
    def test_represent_one_tenth_is_not_a_table(self) -> None:
        for document_id in ("company-law-2013", "company-law-2018", "company-law-2023"):
            document = load(document_id)
            for art in document.articles:
                result = scan_article(_paragraphs(art.text))
                self.assertEqual(
                    [e.action for e in result.events],
                    [MAIN] * len(result.events),
                    f"{document_id} 第{art.number}条 被误隔离: "
                    + " | ".join(e.text for e in result.events if e.action != MAIN),
                )

    def test_represent_two_thirds_special_resolution(self) -> None:
        _, result = scan("company-law-2023", 66)
        hits = find(result.events, "代表三分之二以上表决权")
        self.assertTrue(hits)
        self.assertTrue(all(event.action == MAIN for event in hits))


class BasicLawAnnexTests(unittest.TestCase):
    def test_hong_kong_annex_three(self) -> None:
        _, result = scan("external-audit-2c909fdd678bf17901678bf5c6680131", 160)
        events_by_quote = {event.text.strip(): event for event in result.events}

        decisions = find(result.events, "维护国家安全法》")
        self.assertTrue(decisions)
        self.assertTrue(all(event.action == NORMATIVE for event in decisions))

        self.assertEqual(events_by_quote["附件一"].action, STRUCTURAL)
        listed = events_by_quote[
            "下列全国性法律，自一九九七年七月一日起由香港特别行政区在当地公布或立法实施。"
        ]
        self.assertEqual(listed.action, NORMATIVE)
        self.assertEqual(events_by_quote["五、《中华人民共和国国籍法》"].action, NORMATIVE)
        no_suit = events_by_quote[
            "对香港特别行政区候选人资格审查委员会根据香港特别行政区维护国家安全委员会的审查意见书"
            "作出的选举委员会委员候选人和行政长官候选人资格确认的决定，不得提起诉讼。"
        ]
        self.assertEqual(no_suit.action, NORMATIVE)

        titles = find(result.events, "关于增加《中华人民共和国香港特别行政区基本法》附件三所列全国性法律的决定")
        self.assertTrue(titles)
        self.assertTrue(all(event.action == EVIDENCE for event in titles))

        # Composition tables inside the annex are rebuilt into rows.
        self.assertTrue(any(row.cells[0].text.strip() == "工商、金融界" for row in result.rows))

    def test_macau_annex_three_and_amendment_power(self) -> None:
        _, amendment = scan("external-audit-2c909fdd678bf17901678bf5d0280195", 144)
        self.assertTrue(all(event.action == MAIN for event in amendment.events))

        _, result = scan("external-audit-2c909fdd678bf17901678bf5d0280195", 145)
        listed = find(result.events, "下列全国性法律，自一九九九年十二月二十日起由澳门特别行政区")
        self.assertTrue(listed)
        self.assertEqual(listed[0].action, NORMATIVE)
        anthem = find(result.events, "增加全国性法律《中华人民共和国国歌法》")
        self.assertTrue(anthem)
        self.assertEqual(anthem[0].action, NORMATIVE)


class CriminalAnnexTests(unittest.TestCase):
    def test_article_452_main_and_evidence_members(self) -> None:
        _, result = scan("criminal-law-2020", 452)

        repeal = find(result.events, "予以废止：")
        retention = find(result.events, "予以保留，其中")
        self.assertEqual(repeal[0].action, NORMATIVE)
        self.assertEqual(retention[0].action, NORMATIVE)

        members = [event for event in result.events if event.action == EVIDENCE]
        self.assertEqual(len([e for e in members if re.match(r"^\d+\.", e.text.strip())]), 23)
        markers = [e for e in members if e.text.strip() in {"附件一", "附件二"}]
        self.assertEqual(len(markers), 2)
        self.assertEqual(len(members), 25)
        self.assertFalse(any(event.action == CELL for event in result.events))
        self.assertFalse(result.rows)


class ResourceTaxTableTests(unittest.TestCase):
    def test_main_articles_are_not_tables(self) -> None:
        for number in (1, 2, 3, 4):
            _, result = scan("external-audit-ff8080816f3cbb3c016f4635be1b2873", number)
            self.assertTrue(all(event.action == MAIN for event in result.events), number)

    def test_coal_row_is_rebuilt_with_columns(self) -> None:
        text, result = scan("external-audit-ff8080816f3cbb3c016f4635be1b2873", 17)
        coal = next(
            row
            for row in result.rows
            if row.cells[0].text.strip() == "煤"
            and row.cells[1].text.strip() == "原矿或者选矿"
        )
        self.assertEqual(coal.cells[2].text.strip(), "2％－10％")
        self.assertEqual([c["name"] for c in coal.column_values()], ["税　　目", "征税对象", "税　　率"])
        self.assertEqual([c["value"] for c in coal.column_values()], ["煤", "原矿或者选矿", "2％－10％"])
        self.assertTrue(any("能" in section for section in coal.section))

        # The row keeps the whole source span, not three isolated cells.
        span_text = text[coal.start:coal.end]
        self.assertTrue(span_text.startswith("煤"))
        self.assertTrue(span_text.endswith("2％－10％"))
        self.assertIn("原矿或者选矿", span_text)
        self.assertLess(coal.start, text.index("原矿或者选矿", coal.start))

    def test_appendix_contains_one_table_row_per_tax_item(self) -> None:
        _, result = scan("external-audit-ff8080816f3cbb3c016f4635be1b2873", 17)
        kinds = {row.kind for row in result.rows}
        self.assertEqual(kinds, {"resource_tax"})
        self.assertGreaterEqual(len(result.rows), 30)


class IndividualIncomeTaxNoteTests(unittest.TestCase):
    def test_rate_table_notes(self) -> None:
        _, result = scan("individual-income-tax-law-2018", 22)
        note1 = find(result.events, "注1：本表所称全年应纳税所得额")
        note2 = find(result.events, "注2：非居民个人取得工资")
        self.assertEqual(note1[0].action, DEFINITION)
        self.assertEqual(note2[0].action, NORMATIVE)

    def test_rate_rows(self) -> None:
        text, result = scan("individual-income-tax-law-2018", 22)
        rows = [row for row in result.rows if row.kind == "individual_income_tax"]
        self.assertEqual(len(rows), 12)
        first = rows[0]
        self.assertEqual([c.text.strip() for c in first.cells], ["1", "不超过36000元的", "3"])
        self.assertTrue(text[first.start:first.end].startswith("1"))


class AccidentLevelTableTests(unittest.TestCase):
    def test_notes_and_definitions(self) -> None:
        _, result = scan("external-audit-ff8080816f3cbb3c016f41037d6c116b", 37)
        self.assertEqual(find(result.events, "符合本表所列情形之一的")[0].action, NORMATIVE)
        self.assertEqual(find(result.events, "本表中所称的“以上”包括本数")[0].action, DEFINITION)
        self.assertEqual(find(result.events, "本表下列用语的含义")[0].action, STRUCTURAL)
        self.assertEqual(find(result.events, "电网负荷，是指电力调度机构")[0].action, DEFINITION)

    def test_vertical_split_labels_stay_isolated(self) -> None:
        _, result = scan("external-audit-ff8080816f3cbb3c016f41037d6c116b", 37)
        vertical = find(result.events, "特")
        self.assertTrue(vertical)
        self.assertTrue(all(event.action == STRUCTURAL for event in vertical))
        self.assertFalse(any(event.action == CELL for event in vertical))

    def test_article_three_classification_is_main(self) -> None:
        _, result = scan("external-audit-ff8080816f3cbb3c016f41037d6c116b", 3)
        self.assertTrue(any("事故分为" in e.text and e.action == MAIN for e in result.events))


class EnvironmentalTaxNoteTests(unittest.TestCase):
    def test_notes_are_restored(self) -> None:
        _, result = scan("external-audit-6bae366fd9f94fbf9450c48a68bfc68a", 29)
        self.assertEqual(find(result.events, "只征收一项")[0].action, NORMATIVE)
        self.assertEqual(find(result.events, "本表仅适用于")[0].action, NORMATIVE)
        self.assertEqual(find(result.events, "pH值5－6指大于等于5")[0].action, DEFINITION)
        self.assertEqual(find(result.events, "噪声超标，根据最高一处")[0].action, NORMATIVE)


class MarineDumpingAnnexTests(unittest.TestCase):
    def test_dumped_banned_substances_and_exception(self) -> None:
        _, result = scan("external-audit-ff8080816f3cbb3c016f40fe730c106d", 24)
        banned = find(result.events, "含有机卤素化合物")
        self.assertTrue(banned)
        self.assertEqual(banned[0].action, NORMATIVE)
        exception = find(result.events, "但无害的或能在海水中迅速转化为无害物质的除外")
        self.assertTrue(exception)
        self.assertEqual(exception[0].action, NORMATIVE)


class FalseKeywordTests(unittest.TestCase):
    def test_medical_accident_articles_stay_main(self) -> None:
        for number in (49, 55):
            _, result = scan("external-audit-ff8080816f3e9784016f4243e3cb0416", number)
            self.assertTrue(all(event.action == MAIN for event in result.events), number)

    def test_tariff_article_four_stays_main(self) -> None:
        _, result = scan("external-audit-ff8081818f197cf0018f1a72b2c801e0", 4)
        self.assertTrue(all(event.action == MAIN for event in result.events))

    def test_tonnage_article_21_definitions_stay_main(self) -> None:
        _, result = scan("external-audit-ff8080816f135f46016f1d0fc5761317", 21)
        self.assertTrue(all(event.action == MAIN for event in result.events))
        self.assertTrue(any("净吨位，是指" in e.text for e in result.events))


class DefinitionTermTests(unittest.TestCase):
    def test_terms_inside_tables_and_annexes(self) -> None:
        cases = [
            ("individual-income-tax-law-2018", 22, "全年应纳税所得额"),
            ("external-audit-ff8080816f3cbb3c016f41037d6c116b", 37, "电网负荷"),
            ("external-audit-ff8080816f135f46016f1d0fc5761317", 21, "净吨位"),
            ("external-audit-ff8080816f3cbb3c016f4635be1b2873", 3, "应税产品"),
            ("external-audit-6bae366fd9f94fbf9450c48a68bfc68a", 29, "pH值5－6"),
        ]
        for document_id, number, expected in cases:
            text = article(document_id, number).text
            paragraphs = [p for _, p, _ in _paragraphs(text) if is_definition_text(p)]
            terms = {definition_term_v3(p) for p in paragraphs}
            self.assertIn(expected, terms, document_id)

    def test_counting_convention(self) -> None:
        text, _ = scan("external-audit-ff8080816f3cbb3c016f41037d6c116b", 37)
        paragraph = next(p for p in text.splitlines() if "本表中所称" in p)
        self.assertEqual(definition_term_v3(paragraph), "以上")


class AggregateNonRegressionTests(unittest.TestCase):
    def test_isolation_is_scoped_not_disabled(self) -> None:
        expert = json.loads(EXPERT.read_text(encoding="utf-8"))
        totals = {"restore_normative": 0, "restore_definition": 0,
                  "continue_isolate": 0, "evidence_only": 0}
        for document_id in expert["by_document"]:
            document = load(document_id)
            for art in document.articles:
                totals_result = scan_article(_paragraphs(art.text)).counts()
                for key in totals:
                    totals[key] += totals_result[key]

        # Structural noise is still isolated (the fix is not "turn isolation off").
        self.assertGreater(totals["continue_isolate"], 0)
        self.assertLess(totals["continue_isolate"], 200)
        # The main body of the recovered annexes/tables is restored.
        self.assertGreaterEqual(totals["restore_normative"], 700)
        self.assertGreaterEqual(totals["evidence_only"], 70)


def _paragraphs(text: str) -> list[tuple[int, str, int]]:
    return [
        (index, match.group(0), match.start())
        for index, match in enumerate(re.finditer(r"[^\n]+", text))
        if match.group(0).strip()
    ]


if __name__ == "__main__":
    unittest.main()
