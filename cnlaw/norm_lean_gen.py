"""Generate per-document Lean normative-rule modules and audit certificates."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from .lean_gen import lean_string, module_name

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "data" / "norms" / "inventory.json"
AUDIT = ROOT / "data" / "reports" / "norm-audit.json"
OUTPUT = ROOT / "lean" / "ChinaLaw" / "NormData.lean"

FAMILY = {
    "reference": "reference",
    "numbering": "numbering",
    "wording": "wording",
    "logic": "logic",
    "outdated": "outdated",
    "metadata": "metadata",
}


def module_component(document_id: str) -> str:
    return "".join(part.capitalize() for part in document_id.split("-"))


def render_norm(norm: dict, ordinal: int) -> str:
    return (
        "{ id := " + lean_string(norm["id"])
        + ", ordinal := " + str(ordinal)
        + ", docId := " + lean_string(norm["document"])
        + ", article := " + str(norm["article"])
        + ", suffix := " + lean_string(norm.get("article_suffix", ""))
        + ", kind := ." + norm["kind"]
        + ", actor := " + lean_string(norm["actor"])
        + ", action := " + lean_string(norm["action"])
        + ", conditions := [" + ", ".join(lean_string(x) for x in norm["conditions"]) + "]"
        + ", exceptions := [" + ", ".join(lean_string(x) for x in norm["exceptions"]) + "]"
        + ", consequence := " + lean_string(norm["consequence"])
        + ", refs := [" + ", ".join(str(x) for x in norm["refs"]) + "]"
        + ", quoteHash := " + lean_string(norm["quote_sha256"])
        + ", amounts := [" + ", ".join(lean_string(x) for x in norm["amounts"]) + "]"
        + ", periods := [" + ", ".join(lean_string(x) for x in norm["periods"]) + "]"
        + ", openConcepts := [" + ", ".join(lean_string(x) for x in norm["open_concepts"]) + "] }"
    )


def render_fault(fault: dict, index: int) -> str:
    family = FAMILY.get(fault["family"], "logic")
    return (
        "{ id := " + lean_string(f"norm-fault-{index:04d}")
        + ", family := ." + family
        + ", rule := " + lean_string(fault["rule"])
        + ", severity := " + lean_string(fault["severity"])
        + ", docId := " + lean_string(fault["document"])
        + ", article := " + str(fault["article"] or 0)
        + ", detail := " + lean_string(fault["message"])
        + ", evidence := " + lean_string(fault.get("evidence", "")) + " }"
    )


def generate() -> None:
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    norms_by_doc: dict[str, list[dict]] = defaultdict(list)
    covered_by_doc: dict[str, list[tuple[int, str]]] = defaultdict(list)
    for item in inventory["documents"]:
        doc_id = item["document"]
        norms_by_doc[doc_id].extend(item["norms"])
        covered_by_doc[doc_id].append((item["article"], item.get("article_suffix", "")))
    faults_by_doc: dict[str, list[dict]] = defaultdict(list)
    for fault in audit["items"]:
        faults_by_doc[fault["document"]].append(fault)

    all_doc_ids = {path.stem for path in (ROOT / "data" / "normalized").glob("*.json")}
    data_dir = OUTPUT.parent / "NormData"
    data_dir.mkdir(parents=True, exist_ok=True)
    modules = []
    for doc_id in sorted(set(norms_by_doc) | all_doc_ids):
        component = module_component(doc_id)
        target_module = "ChinaLaw.NormData." + component
        data_module = "ChinaLaw.Data." + component
        modules.append(target_module)
        norms = norms_by_doc[doc_id]
        faults = faults_by_doc.get(doc_id, [])
        covered = covered_by_doc[doc_id]
        lines = [
            "import ChinaLaw.Norms",
            f"import {data_module}",
            "",
            "set_option maxRecDepth 100000",
            "set_option maxHeartbeats 0",
            "",
            f"namespace {target_module}",
            "open ChinaLaw ChinaLaw.Norms",
            "",
            "def norms : List Norm := [",
        ]
        lines.extend("  " + render_norm(norm, ordinal) + "," for ordinal, norm in enumerate(norms, 1))
        lines.extend(["]", "", "def faults : List Fault := ["])
        lines.extend("  " + render_fault(fault, index) + "," for index, fault in enumerate(faults, 1))
        lines.extend(["]", "", "def coveredArticles : List (Nat × String) := ["])
        lines.extend(f"  ({number}, {lean_string(suffix)})," for number, suffix in covered)
        lines.extend([
            "]",
            "",
            "theorem norm_ordinals_contiguous : contiguousFromOne (norms.map Norm.ordinal) = true := by decide +kernel",
            "theorem norms_key_valid : norms.all Norm.keyValid = true := by decide +kernel",
            f"theorem norm_refs_in_range : norms.all (fun n => n.refsInRange {data_module}.document.articleCount) = true := by decide +kernel",
            f"theorem covered_articles_count : coveredArticles.length = {data_module}.document.articleCount := by decide +kernel",
            "theorem faults_valid : faults.all Fault.valid = true := by decide +kernel",
            "theorem faults_all_review : faults.all Fault.isReview = true := by decide +kernel",
            "",
            f"end {target_module}",
            "",
        ])
        (data_dir / f"{component}.lean").write_text("\n".join(lines), encoding="utf-8")

    lines = [f"import {module}" for module in modules]
    lines.extend([
        "",
        "/-! Generated normative-rule audit data.  Do not edit by hand. -/",
        "",
        "namespace ChinaLaw.NormData",
        "open ChinaLaw ChinaLaw.Norms",
        "",
        "def norms : List Norm :=",
    ])
    for index, module in enumerate(modules):
        prefix = "  " if index == 0 else "  ++ "
        lines.append(prefix + module + ".norms")
    lines.extend(["", "def faults : List Fault :="])
    for index, module in enumerate(modules):
        prefix = "  " if index == 0 else "  ++ "
        lines.append(prefix + module + ".faults")
    lines.extend([
        "",
        "theorem all_faults_are_review : faults.all Fault.isReview = true := by decide +kernel",
        "theorem no_error_faults : faults.all (fun f => !Fault.isError f) = true := by decide +kernel",
        "",
        "end ChinaLaw.NormData",
        "",
    ])
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"generated {len(modules)} normative modules, {sum(len(v) for v in norms_by_doc.values())} norms, {sum(len(v) for v in faults_by_doc.values())} faults")


if __name__ == "__main__":
    generate()
