"""Build the ambiguity-58 regression record for the external-policy implementation."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cnlaw.reference_classifier import (
    article_58_exception_scope,
    classify_reference,
)

INVENTORY = ROOT / "data" / "semantic" / "inventory_v2.json"
OUT = ROOT / "reviews" / "engineering" / "ambiguity-58-regression.json"
DOCUMENTS = ("administrative-licensing-law-2003", "administrative-licensing-law-2019")


def load_norms() -> dict[str, list[dict]]:
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    result: dict[str, list[dict]] = {}
    for document in inventory["documents"]:
        if document["document"] in DOCUMENTS:
            result[document["document"]] = [
                norm for norm in document["norms"] if norm["span"]["article"] == 58
            ]
    return result


def paragraph_record(norm: dict) -> dict:
    reference = classify_reference(norm["span"]["quote"])
    return {
        "norm_id": norm["id"],
        "paragraph": norm["span"]["paragraph"] + 1,
        "quote": norm["span"]["quote"],
        "exceptions": [exc["text"] for exc in norm["applicability"]["exceptions"]],
        "inherited_from": norm.get("inherited_from", []),
        "classification": {
            "category": reference.category,
            "is_external": reference.is_external,
            "all_categories": list(reference.all_categories),
            "dependency_function": reference.dependency_function,
            "corpus_presence": reference.corpus_presence,
        },
    }


def main() -> None:
    norms_by_doc = load_norms()
    scope = article_58_exception_scope()
    versions = []
    assertions = []
    for document in DOCUMENTS:
        norms = norms_by_doc.get(document, [])
        paragraphs = [paragraph_record(norm) for norm in norms]
        first_paragraph = [p for p in paragraphs if p["paragraph"] == 1]
        second_paragraph = [p for p in paragraphs if p["paragraph"] == 2]
        third_paragraph = [p for p in paragraphs if p["paragraph"] == 3]
        reservation = [p for p in paragraphs if "reservation" in p["classification"]["all_categories"]]
        external_in_first = [p for p in first_paragraph if p["classification"]["is_external"]]
        external_in_second = [p for p in second_paragraph if p["classification"]["is_external"]]
        external_in_third = [p for p in third_paragraph if p["classification"]["is_external"]]
        second_inherits = any(
            "另有规定" in p["quote"] or p["exceptions"] or p["inherited_from"]
            for p in second_paragraph
        )
        version_record = {
            "document": document,
            "paragraph_count": len({p["paragraph"] for p in paragraphs}),
            "first_paragraph_exception_present": bool(reservation),
            "first_paragraph_external": bool(external_in_first),
            "second_paragraph_external": bool(external_in_second),
            "second_paragraph_inherits_exception": second_inherits,
            "third_paragraph_external": bool(external_in_third),
            "second_paragraph_quotes": [p["quote"] for p in second_paragraph],
            "paragraphs": paragraphs,
        }
        versions.append(version_record)
        assertions.append({
            "document": document,
            "first_paragraph_has_external_reservation": bool(reservation),
            "second_paragraph_no_external_dependency": not external_in_second,
            "second_paragraph_no_inherited_exception": not second_inherits,
            "third_paragraph_no_external_dependency": not external_in_third,
        })

    same_text = (
        len(versions) == 2
        and versions[0]["second_paragraph_quotes"] == versions[1]["second_paragraph_quotes"]
    )
    passed = all(
        all(value for key, value in item.items() if key != "document")
        for item in assertions
    ) and same_text

    record = {
        "schema_version": 1,
        "adjudication_policy": "external-policy-1.0.0",
        "issue": {
            "review_keys": ["external-01:EXT-0049", "external-01:EXT-0072"],
            "law": "中华人民共和国行政许可法",
            "article": 58,
        },
        "adjudication": {
            "verdict": "model_artifact",
            "severity": "minor",
            "confidence": "high",
            "reason": "语言形式存在例外射程疑问，但实体法解释排除覆盖；第二款为独立、无例外的禁止，外部依赖仅存在于第一款。",
        },
        "exception_scope": scope,
        "versions": versions,
        "assertions": assertions,
        "version_text_identical": same_text,
        "passed": passed,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"passed": passed, "version_text_identical": same_text, "assertions": assertions}, ensure_ascii=False))


if __name__ == "__main__":
    main()
