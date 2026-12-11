from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

from cnlaw.checker import check_corpus
from cnlaw.model import Document

ROOT = Path(__file__).resolve().parents[1]


class CommittedCorpusTests(unittest.TestCase):
    def test_source_hashes(self) -> None:
        for path in sorted((ROOT / "data" / "normalized").glob("*.json")):
            with self.subTest(document=path.name):
                document = Document.from_dict(json.loads(path.read_text(encoding="utf-8")))
                raw = ROOT / "data" / "raw" / f"{document.id}.docx"
                self.assertTrue(raw.exists())
                self.assertEqual(hashlib.sha256(raw.read_bytes()).hexdigest(), document.source.sha256)

    def test_corpus_has_no_mechanical_errors(self) -> None:
        documents = [
            Document.from_dict(json.loads(path.read_text(encoding="utf-8")))
            for path in sorted((ROOT / "data" / "normalized").glob("*.json"))
        ]
        findings = check_corpus(documents)
        errors = [finding for finding in findings if finding.severity == "error"]
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
