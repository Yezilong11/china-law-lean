from __future__ import annotations

import unittest
from pathlib import Path

from cnlaw.model import Article, Document, Source
from cnlaw.semantic_audit import audit, detect_definition_cycles
from cnlaw.semantic_extract import extract_document

ROOT = Path(__file__).resolve().parents[1]


def sample_document(text: str) -> Document:
    return Document(
        id="sample", family="sample", version="1", title="示例法", category="法律",
        authority="全国人民代表大会", published="2020-01-01", effective="2020-06-01",
        official_status="有效", official_article_count=1,
        source=Source("u", "a", "d", "2026-12-12", "0" * 64, 1),
        articles=[Article(1, "第一条", text)],
    )


class SemanticExtractionTests(unittest.TestCase):
    def test_span_offsets_and_multi_actor_modal_split(self) -> None:
        text = "第一条　投保人可以解除合同，保险人不得解除合同。"
        result = extract_document(sample_document(text))
        norms = result["norms"]
        self.assertEqual(len(norms), 2)
        self.assertEqual(norms[0]["template"]["actor_role"], "投保人")
        self.assertEqual(norms[1]["template"]["actor_role"], "保险人")
        for norm in norms:
            span = norm["span"]
            self.assertEqual(text[span["start"]:span["end"]], span["quote"])

    def test_item_inherits_pending_condition(self) -> None:
        text = "第一条　有下列情形之一的，应当处罚：\n（一）主动消除危害后果的；\n（二）受他人胁迫的。"
        result = extract_document(sample_document(text))
        duties = [n for n in result["norms"] if n["template"]["modality"] == "duty"]
        self.assertTrue(duties)
        self.assertTrue(any("有下列情形之一" in c["text"] for n in duties for c in n["applicability"]["conditions"]))

    def test_role_reference_is_not_definition_cycle(self) -> None:
        definitions = [
            {"term": "投保人", "scope": "s1", "text": "投保人是指与保险人订立合同的人", "dependencies": [{"target": "保险人", "kind": "reference", "target_scopes": ["s2"]}]},
            {"term": "保险人", "scope": "s2", "text": "保险人是指承担赔偿责任的保险公司", "dependencies": []},
        ]
        self.assertEqual(detect_definition_cycles(definitions), [])


class SemanticAuditIntegrationTests(unittest.TestCase):
    def test_full_corpus_v2_audit(self) -> None:
        report = audit()
        self.assertEqual(report["data_consistency"]["count"], 0)
        self.assertEqual(report["negative_regression"]["passed"], 40)
        self.assertEqual(report["negative_regression"]["failed"], [])
        self.assertEqual(report["lego_alignment"]["civil_code_text_matches"], 1260)

    def test_lean_semantic_modules_are_generated(self) -> None:
        modules = list((ROOT / "lean" / "ChinaLaw" / "SemanticData").glob("*.lean"))
        self.assertEqual(len(modules), 107)
        aggregator = (ROOT / "lean" / "ChinaLaw" / "SemanticData.lean").read_text(encoding="utf-8")
        self.assertIn("theorem audit_summary_valid", aggregator)
        self.assertIn("theorem semantic_norm_count", aggregator)
        self.assertIn("theorem negative_regression_complete", aggregator)


if __name__ == "__main__":
    unittest.main()
