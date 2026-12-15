"""Check the minimal formal prototype's proof contract.

The checker validates provenance and forbidden proof escapes.  It does not
interpret law and it does not replace Lean's kernel.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORMAL = ROOT / "formal"
MANIFEST = FORMAL / "formalizations.json"
REGISTRY = FORMAL / "ChinaLawFormal" / "SourceRegistry.lean"
NORMALIZED = ROOT / "data" / "normalized" / "administrative-punishment-law-2021.json"
FORBIDDEN = {
    "sorry": re.compile(r"\bsorry\b"),
    "admit": re.compile(r"\badmit\b"),
    "native_decide": re.compile(r"\bnative_decide\b"),
    "axiom": re.compile(r"^\s*axiom\b", re.MULTILINE),
}


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    formalizations = manifest["formalizations"]
    if len(formalizations) != 10:
        raise SystemExit(f"expected 10 formalizations, found {len(formalizations)}")

    lean_texts = {path: path.read_text(encoding="utf-8") for path in FORMAL.rglob("*.lean")}
    violations = []
    for path, text in lean_texts.items():
        for name, pattern in FORBIDDEN.items():
            if pattern.search(text):
                violations.append(f"{path.relative_to(ROOT)}: forbidden token {name}")
    if violations:
        raise SystemExit("\n".join(violations))

    missing_theorems = []
    for item in formalizations:
        short_name = item["theorem"].rsplit(".", 1)[1]
        if not any(re.search(rf"\btheorem\s+{re.escape(short_name)}\b", text) for text in lean_texts.values()):
            missing_theorems.append(item["theorem"])
    if missing_theorems:
        raise SystemExit(f"missing Lean theorems: {missing_theorems}")

    source = json.loads(NORMALIZED.read_text(encoding="utf-8"))
    by_number = {int(article["number"]): article for article in source["articles"]}
    registry_text = REGISTRY.read_text(encoding="utf-8")
    for item in formalizations:
        for number in item["source_articles"]:
            article = by_number.get(number)
            if article is None:
                raise SystemExit(f"missing source article {number}")
            digest = hashlib.sha256(article["text"].encode("utf-8")).hexdigest()
            if digest not in registry_text:
                raise SystemExit(f"source hash missing from Lean registry: article {number}")

    print(json.dumps({
        "ok": True,
        "formalizations": len(formalizations),
        "lean_files": len(lean_texts),
        "forbidden_proof_escapes": 0,
        "source_links_checked": sum(len(item["source_articles"]) for item in formalizations),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
