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


class RecallRuleRegressionTests(unittest.TestCase):
    """Assertions frozen by the round-two classifier recall pass."""

    def test_statutory_delegation_is_reservation(self) -> None:
        result = classify_reference("设立法人，法律、行政法规规定须经有关机关批准的，依照其规定。")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "reservation")

    def test_statutory_allocation_of_state_property(self) -> None:
        result = classify_reference("法律规定专属于国家所有的不动产和动产，任何组织或者个人不能取得所有权。")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "generic_application")

    def test_legal_alternative_keeps_legal_prong(self) -> None:
        result = classify_reference("法律规定或者当事人约定不得留置的动产，不得留置。")
        self.assertTrue(result.is_external)
        self.assertIn("private_autonomy", result.all_categories)
        self.assertIn("generic_application", result.all_categories)

    def test_wide_reservation_subject(self) -> None:
        result = classify_reference("法律、行政法规以及国务院决定对有限责任公司注册资本实缴另有规定的，从其规定。")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "reservation")

    def test_external_exception_proviso(self) -> None:
        result = classify_reference("依法取得的行政许可，除法律、法规规定依照法定条件和程序可以转让的外，不得转让。")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "reservation")

    def test_regulation_title_containing_license_word(self) -> None:
        result = classify_reference("应当依照《安全生产许可证条例》的规定对其进行查验")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "named_administrative_regulation")
        self.assertIn("certificate_form", result.all_categories)

    def test_law_title_containing_contract_word(self) -> None:
        result = classify_reference("该格式条款适用《中华人民共和国合同法》关于合同格式条款的规定")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "named_law")

    def test_normative_document_title_forms(self) -> None:
        result = classify_reference("依照《中国共产党章程》和有关规定执行")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "named_normative_document")

    def test_bare_criminal_law_reference(self) -> None:
        result = classify_reference("依照刑法关于受贿罪、滥用职权罪或者其他罪的规定，依法追究刑事责任")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "named_law")

    def test_bare_trademark_law_paragraph_reference(self) -> None:
        result = classify_reference("依照商标法第四十九条第二款规定申请撤销国际注册商标")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "named_law")

    def test_compliance_with_named_law(self) -> None:
        result = classify_reference("公司发行公司债券应当符合《中华人民共和国证券法》规定的发行条件")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "named_law")

    def test_audit_independence_is_external_but_trial_is_mention(self) -> None:
        audit = classify_reference("审计机关依照法律规定独立行使审计监督权")
        trial = classify_reference("人民法院依照法律规定对民事案件独立进行审判")
        self.assertTrue(audit.is_external)
        self.assertEqual(audit.category, "generic_application")
        self.assertFalse(trial.is_external)
        self.assertEqual(trial.category, "generic_mention")

    def test_scope_and_permission_phrases_stay_mention(self) -> None:
        result = classify_reference(
            "为了公共利益的需要，依照法律规定的权限和程序征收、征用不动产或者动产的，应当给予公平、合理的补偿。"
        )
        self.assertFalse(result.is_external)
        self.assertEqual(result.category, "generic_mention")

    def test_pure_objects_autonomy_and_repeal_stay_false(self) -> None:
        self.assertFalse(classify_reference("颁发《民用爆炸物品安全生产许可证》").is_external)
        self.assertFalse(classify_reference("公司章程另有规定的除外").is_external)
        self.assertFalse(classify_reference("《中华人民共和国居民身份证条例》同时废止").is_external)

    def test_compliance_review_standard_is_generic_application(self) -> None:
        result = classify_reference("不符合法律规定的，裁定驳回申请")
        self.assertTrue(result.is_external)
        self.assertEqual(result.category, "generic_application")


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
