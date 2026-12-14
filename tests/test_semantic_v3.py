from __future__ import annotations

import unittest

from cnlaw.model import Article, Document, Source
from cnlaw.reference_classifier import classify_reference
from cnlaw.semantic_audit import audit
from cnlaw.semantic_extract import definition_term, extract_document, is_meaningful_action, modality_segments


def sample_document(text: str) -> Document:
    return Document(
        id="sample-v3", family="sample", version="1", title="示例法", category="法律",
        authority="全国人民代表大会", published="2020-01-01", effective="2020-06-01",
        official_status="有效", official_article_count=1,
        source=Source("u", "a", "d", "2026-12-14", "0" * 64, 1),
        articles=[Article(1, "第一条", text)],
    )


class ReferenceClassifierTests(unittest.TestCase):
    def test_internal_reference_is_not_external(self) -> None:
        self.assertFalse(classify_reference("依照本法第三条和本章规定处理").is_external)

    def test_certificate_title_is_not_external(self) -> None:
        self.assertFalse(classify_reference("申请人取得《爆破作业人员许可证》后可以作业").is_external)

    def test_private_autonomy_is_not_external(self) -> None:
        self.assertFalse(classify_reference("公司章程或者股东会决议另有规定的，依照其规定").is_external)

    def test_repeal_clause_is_not_external(self) -> None:
        self.assertFalse(classify_reference("本法自公布之日起施行，《某条例》同时废止").is_external)

    def test_named_law_is_external(self) -> None:
        result = classify_reference("依照《中华人民共和国国家赔偿法》的规定给予赔偿")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "named_law")

    def test_generic_delegation_is_external(self) -> None:
        self.assertTrue(classify_reference("法律另有规定的，依照其规定").is_external)


class SemanticV3ExtractionTests(unittest.TestCase):
    def test_appendix_fragments_are_skipped(self) -> None:
        text = "第一条　行政机关应当依法履行职责。\n附件一　某表\n税目　税率\n甲　10%"
        result = extract_document(sample_document(text))
        self.assertEqual(len(result["norms"]), 2)
        self.assertGreaterEqual(len(result["skipped_fragments"]), 1)
        self.assertTrue(any(norm.get("table") for norm in result["norms"]))

    def test_definition_term_after_所称(self) -> None:
        self.assertEqual(definition_term("前款所称生产，是指制造消耗臭氧层物质的活动"), "生产")

    def test_review_list_item_is_not_prohibition(self) -> None:
        segments = modality_segments("（三）是否属于不应追究刑事责任的；", "未标明")
        self.assertNotIn("prohibition", [row[0].value for row in segments])

    def test_action_fragments_are_rejected(self) -> None:
        self.assertFalse(is_meaningful_action("根据"))
        self.assertFalse(is_meaningful_action("转让的"))
        self.assertTrue(is_meaningful_action("依法履行职责"))

    def test_laborer_actor_is_extracted(self) -> None:
        text = "第一条　用人单位有下列情形之一的，劳动者可以解除劳动合同。"
        result = extract_document(sample_document(text))
        permission = next(n for n in result["norms"] if n["template"]["modality"] == "permission")
        self.assertEqual(permission["template"]["actor_role"], "劳动者")


class SemanticV3AuditTests(unittest.TestCase):
    def test_full_corpus_has_no_heuristic_review_candidates(self) -> None:
        report = audit()
        self.assertEqual(report["data_consistency"]["count"], 0)
        self.assertEqual(report["heuristic_review"]["count"], 0)
        self.assertEqual(report["negative_regression"]["passed"], 40)
        self.assertEqual(report["scope"]["skipped_fragments"], 108)
        self.assertEqual(report["scope"]["evidence_fragments"], 76)


if __name__ == "__main__":
    unittest.main()
