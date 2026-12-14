from __future__ import annotations

import unittest

from cnlaw.reference_classifier import (
    article_58_exception_scope,
    article_58_paragraphs,
    classify_reference,
)


class ExternalPolicyRegressionTests(unittest.TestCase):
    """Regression assertions frozen by external-policy-1.0.0."""

    def test_generic_application_true(self) -> None:
        result = classify_reference(
            "依照法律规定实施限制公民人身自由的行政强制措施，除应当履行本法第十八条规定的程序外，还应当遵守下列规定"
        )
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "generic_application")
        self.assertIn("internal_reference", result.all_categories)

    def test_independent_trial_is_mention(self) -> None:
        result = classify_reference("人民法院依照法律规定对民事案件独立进行审判，不受行政机关、社会团体和个人的干涉")
        self.assertFalse(result.is_external)
        self.assertEqual(result.category, "generic_mention")

    def test_reservation_is_external(self) -> None:
        self.assertTrue(classify_reference("法律另有规定的，从其规定").is_external)
        self.assertTrue(classify_reference("海关征收的税款优先于无担保债权，法律另有规定的除外").is_external)

    def test_legislative_basis_is_not_applicable_dependency(self) -> None:
        result = classify_reference(
            "为了加强和规范行政执法监督工作，根据《中华人民共和国宪法》、《中华人民共和国国务院组织法》，制定本条例。"
        )
        self.assertFalse(result.is_external)
        self.assertEqual(result.category, "legislative_basis")
        self.assertEqual(result.dependency_function, "basis")

    def test_variation_limit_is_authority(self) -> None:
        result = classify_reference(
            "自治条例和单行条例可以依照当地民族的特点，对法律和行政法规的规定作出变通规定，"
            "但不得违背法律或者行政法规的基本原则，不得对宪法和民族区域自治法的规定作出变通规定。"
        )
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "authority")

    def test_reservation_and_private_autonomy_split(self) -> None:
        result = classify_reference(
            "公司减少注册资本，应当按照股东出资或者持有股份的比例相应减少出资额或者股份，"
            "法律另有规定、有限责任公司全体股东另有约定或者股份有限公司章程另有规定的除外。"
        )
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "reservation")
        self.assertIn("private_autonomy", result.all_categories)

    def test_in_corpus_cross_document_is_external(self) -> None:
        result = classify_reference(
            "船舶吨税的征收，《中华人民共和国船舶吨税法》未作规定的，适用关税征收管理的规定。"
        )
        self.assertTrue(result.is_external)
        self.assertEqual(result.corpus_presence, "in_corpus")

    def test_certificate_form_title_is_not_auto_external(self) -> None:
        result = classify_reference(
            "《中华人民共和国行政许可法》第58条：行政机关提供行政许可申请书格式文本，不得收费。"
        )
        self.assertFalse(result.is_external)
        self.assertEqual(result.category, "certificate_form")

    def test_certificate_does_not_swallow_same_sentence_application(self) -> None:
        result = classify_reference("许可证申请依照《中华人民共和国行政许可法》的规定办理")
        self.assertTrue(result.is_external)
        self.assertIn("certificate_form", result.all_categories)
        self.assertIn("named_law", result.all_categories)

    def test_repeal_does_not_swallow_same_sentence_application(self) -> None:
        result = classify_reference("依照《中华人民共和国行政处罚法》的规定执行，同时废止《某条例》")
        self.assertTrue(result.is_external)
        self.assertIn("repeal_commencement", result.all_categories)

    def test_fields_are_populated(self) -> None:
        result = classify_reference("依照《中华人民共和国行政处罚法》的规定行使相对集中行政处罚权")
        self.assertTrue(result.is_external)
        self.assertEqual(result.dependency_function, "application")
        self.assertEqual(result.source_kind, "law")
        self.assertEqual(result.target_status, "resolved")
        self.assertIn("named_law", result.all_categories)
        self.assertTrue(result.reason)


class Article58ExceptionScopeTests(unittest.TestCase):
    def test_scope_covers_only_first_paragraph(self) -> None:
        scope = article_58_exception_scope()
        self.assertEqual(scope["applies_to_paragraphs"], ["58.1"])
        self.assertIn("58.2", scope["does_not_apply_to_paragraphs"])
        self.assertIn("58.3", scope["does_not_apply_to_paragraphs"])
        self.assertEqual(scope["inheritance"], "paragraph_local_only")
        self.assertEqual(scope["confidence"], "high")

    def test_second_paragraph_has_no_external_dependency(self) -> None:
        result = classify_reference("行政机关提供行政许可申请书格式文本，不得收费。")
        self.assertFalse(result.is_external)
        self.assertNotIn("reservation", result.all_categories)

    def test_paragraph_records_do_not_inherit_exception(self) -> None:
        paragraphs, scope, version = article_58_paragraphs("administrative-licensing-law-2019")
        self.assertEqual(version, "2019")
        second = next(p for p in paragraphs if p["paragraph"] == 2)
        self.assertFalse(second["external_reference"])
        self.assertFalse(second["inherits_exception"])
        self.assertEqual(second["exception_ids"], [])
        self.assertEqual(scope["source_paragraph"], "58.1")


if __name__ == "__main__":
    unittest.main()
