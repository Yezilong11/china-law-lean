"""Generate the Lean source registry for the minimal formal prototype.

This script copies only document IDs, article numbers and SHA-256 hashes from
normalized source text.  It does not extract rules or interpret legal meaning.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "normalized" / "administrative-punishment-law-2021.json"
OUTPUT = ROOT / "formal" / "ChinaLawFormal" / "SourceRegistry.lean"
ARTICLES = (40, 44, 45, 54, 58, 61, 62, 63, 64, 65, 67)


def lean_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def main() -> None:
    document = json.loads(SOURCE.read_text(encoding="utf-8"))
    by_number = {int(article["number"]): article for article in document["articles"]}
    missing = [number for number in ARTICLES if number not in by_number]
    if missing:
        raise SystemExit(f"missing source articles: {missing}")

    lines = [
        "import ChinaLawFormal.Source",
        "",
        "/-!",
        "# Source registry for the administrative-punishment prototype",
        "",
        "Generated from normalized official text.  Only provenance is encoded here.",
        "-/",
        "",
        "namespace ChinaLawFormal.SourceRegistry",
        "",
        "open ChinaLawFormal",
        "",
        "def documentId : String := " + lean_string(document["id"]),
        "",
        "def provisions : List ProvisionRef := [",
    ]
    for number in ARTICLES:
        text = by_number[number]["text"]
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
        lines.append(
            "  { document := documentId, article := " + str(number)
            + ", paragraph := 0, item := \"\", textHash := " + lean_string(digest) + " },"
        )
    lines.extend([
        "]",
        "",
        "theorem provisions_valid : provisions.all ProvisionRef.valid = true := by",
        "  decide +kernel",
        "",
        "theorem provisions_count : provisions.length = " + str(len(ARTICLES)) + " := by",
        "  decide +kernel",
        "",
        "end ChinaLawFormal.SourceRegistry",
        "",
    ])
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {OUTPUT} ({len(ARTICLES)} provisions)")


if __name__ == "__main__":
    main()
