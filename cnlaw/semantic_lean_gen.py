"""Generate per-document Lean certificates for the semantic v2 inventory."""

from __future__ import annotations

import hashlib
import json
from collections import defaultdict
from pathlib import Path

from .lean_gen import lean_string

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "data" / "semantic" / "inventory_v2.json"
AUDIT = ROOT / "data" / "reports" / "semantic-audit.json"
OUTPUT = ROOT / "lean" / "ChinaLaw" / "SemanticData.lean"

MODALITY = {
    "duty": "duty", "prohibition": "prohibition", "permission": "permission",
    "power": "power", "right": "right", "definition": "definition",
    "procedure": "procedure", "effect": "effect", "penalty": "penalty",
    "liability": "liability", "purpose": "purpose", "other": "other",
}
POLARITY = {"positive": "positive", "negative": "negative", "exception": "exception"}
DEPENDENCY = {"reference": "reference", "definition": "definition"}


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def module_component(document_id: str) -> str:
    return "".join(part.capitalize() for part in document_id.split("-"))


def render_span(span: dict, quote_hash: str | None = None) -> str:
    return (
        "{ document := " + lean_string(span["document"])
        + ", article := " + str(span["article"])
        + ", suffix := " + lean_string(span["suffix"])
        + ", paragraph := " + str(span["paragraph"])
        + ", item := " + lean_string(span["item"])
        + ", start := " + str(span["start"])
        + ", stop := " + str(span["end"])
        + ", quoteHash := " + lean_string(quote_hash or sha256(span["quote"]))
        + ", region := " + lean_string(span.get("region", "main")) + " }"
    )


def render_condition(condition: dict) -> str:
    return (
        "{ text := " + lean_string(condition["text"])
        + ", polarity := ." + POLARITY.get(condition["polarity"], "positive")
        + ", scope := " + lean_string(condition["scope"]) + " }"
    )


def render_applicability(app: dict) -> str:
    return (
        "{ actorRole := " + lean_string(app["actor_role"])
        + ", stage := " + lean_string(app["stage"])
        + ", conditions := [" + ", ".join(render_condition(c) for c in app["conditions"]) + "]"
        + ", exceptions := [" + ", ".join(render_condition(c) for c in app["exceptions"]) + "]"
        + ", timeScope := " + lean_string(app["time_scope"])
        + ", priority := " + lean_string(app["priority"]) + " }"
    )


def render_template(template: dict, doc_id: str) -> str:
    return (
        "{ id := " + lean_string(template["id"])
        + ", docId := " + lean_string(doc_id)
        + ", modality := ." + MODALITY.get(template["modality"], "other")
        + ", actorRole := " + lean_string(template["actor_role"])
        + ", actionKey := " + lean_string(template["action_key"])
        + ", actionHash := " + lean_string(sha256(template["action_text"]))
        + ", consequenceHash := " + lean_string(sha256(template["consequence"]) if template["consequence"] else "")
        + ", stage := " + lean_string(template["stage"])
        + ", priority := " + lean_string(template["priority"]) + " }"
    )


def render_norm(norm: dict, ordinal: int) -> str:
    return (
        "{ id := " + lean_string(norm["id"])
        + ", ordinal := " + str(ordinal)
        + ", template := " + render_template(norm["template"], norm["span"]["document"])
        + ", span := " + render_span(norm["span"], norm["quote_sha256"])
        + ", applicability := " + render_applicability(norm["applicability"])
        + ", quoteHash := " + lean_string(norm["quote_sha256"])
        + ", inheritedFrom := [" + ", ".join(lean_string(x) for x in norm["inherited_from"]) + "] }"
    )


def render_dependency(dep: dict) -> str:
    return (
        "{ target := " + lean_string(dep["target"])
        + ", kind := ." + DEPENDENCY.get(dep["kind"], "reference")
        + ", targetScopes := [" + ", ".join(lean_string(x) for x in dep.get("target_scopes", [])) + "] }"
    )


def render_definition(definition: dict) -> str:
    return (
        "{ term := " + lean_string(definition["term"])
        + ", scope := " + lean_string(definition["scope"])
        + ", textHash := " + lean_string(sha256(definition["text"]))
        + ", span := " + render_span(definition["span"])
        + ", dependencies := [" + ", ".join(render_dependency(d) for d in definition["dependencies"]) + "] }"
    )


def render_finding(finding: dict, index: int) -> str:
    return (
        "{ id := " + lean_string(f"semantic-finding-{index:04d}")
        + ", category := " + lean_string(finding["category"])
        + ", rule := " + lean_string(finding["rule"])
        + ", severity := " + lean_string(finding["severity"])
        + ", docId := " + lean_string(finding["document"])
        + ", article := " + str(finding["article"] or 0)
        + ", messageHash := " + lean_string(sha256(finding["message"])) + " }"
    )


def generate() -> None:
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    findings = (
        audit["data_consistency"]["items"]
        + audit["heuristic_review"]["items"]
        + audit["external_law_dependency"]["items"]
    )
    findings_by_doc: dict[str, list[dict]] = defaultdict(list)
    global_findings = []
    for item in findings:
        if item["document"]:
            findings_by_doc[item["document"]].append(item)
        else:
            global_findings.append(item)

    data_dir = OUTPUT.parent / "SemanticData"
    data_dir.mkdir(parents=True, exist_ok=True)
    modules = []
    for doc_inv in inventory["documents"]:
        doc_id = doc_inv["document"]
        component = module_component(doc_id)
        module = "ChinaLaw.SemanticData." + component
        modules.append(module)
        norms = doc_inv["norms"]
        definitions = doc_inv["definitions"]
        doc_findings = findings_by_doc.get(doc_id, [])
        lines = [
            "import ChinaLaw.Semantic",
            "",
            "set_option maxRecDepth 100000",
            "set_option maxHeartbeats 0",
            "",
            f"namespace {module}",
            "open ChinaLaw ChinaLaw.Semantic",
            "",
            "def norms : List NormInstance := [",
        ]
        lines.extend("  " + render_norm(norm, ordinal) + "," for ordinal, norm in enumerate(norms, 1))
        lines.extend(["]", "", "def definitions : List Definition := ["])
        lines.extend("  " + render_definition(definition) + "," for definition in definitions)
        lines.extend(["]", "", "def findings : List Semantic.Finding := ["])
        lines.extend("  " + render_finding(item, index) + "," for index, item in enumerate(doc_findings, 1))
        lines.extend([
            "]",
            "",
            "theorem norm_ordinals_contiguous : contiguousFromOne (norms.map NormInstance.ordinal) = true := by decide +kernel",
            "theorem norm_spans_ordered : norms.all (fun n => n.span.start < n.span.stop) = true := by decide +kernel",
            "theorem definitions_valid : definitions.all Definition.valid = true := by decide +kernel",
            "theorem findings_all_review : findings.all Semantic.Finding.isReview = true := by decide +kernel",
            f"theorem norm_count : norms.length = {len(norms)} := by decide +kernel",
            f"theorem definition_count : definitions.length = {len(definitions)} := by decide +kernel",
            f"theorem finding_count : findings.length = {len(doc_findings)} := by decide +kernel",
            "",
            f"end {module}",
            "",
        ])
        (data_dir / f"{component}.lean").write_text("\n".join(lines), encoding="utf-8")

    lines = [f"import {module}" for module in modules]
    lines.extend([
        "",
        "/-! Generated semantic v2 audit data.  Do not edit by hand. -/",
        "",
        "namespace ChinaLaw.SemanticData",
        "open ChinaLaw ChinaLaw.Semantic",
        "",
        "def norms : List NormInstance :=",
    ])
    for index, module in enumerate(modules):
        prefix = "  " if index == 0 else "  ++ "
        lines.append(prefix + module + ".norms")
    lines.extend(["", "def definitions : List Definition :="])
    for index, module in enumerate(modules):
        prefix = "  " if index == 0 else "  ++ "
        lines.append(prefix + module + ".definitions")
    lines.extend(["", "def findings : List Semantic.Finding :="])
    for index, module in enumerate(modules):
        prefix = "  " if index == 0 else "  ++ "
        lines.append(prefix + module + ".findings")
    if global_findings:
        lines.append("  ++ [")
        lines.extend("    " + render_finding(item, index) + "," for index, item in enumerate(global_findings, 1))
        lines.append("  ]")

    scope = audit["scope"]
    lego = audit["lego_alignment"]
    neg = audit["negative_regression"]
    lines.extend([
        "",
        "def auditSummary : AuditSummary := {",
        f"  documents := {scope['documents']}",
        f"  articles := {scope['articles']}",
        f"  norms := {scope['norms']}",
        f"  definitions := {scope['definitions']}",
        f"  dataErrors := {audit['data_consistency']['count']}",
        f"  reviewCount := {audit['heuristic_review']['count']}",
        f"  externalCount := {audit['external_law_dependency']['count']}",
        f"  negativeTotal := {neg['total']}",
        f"  negativePassed := {neg['passed']}",
        "  negativeFailed := [" + ", ".join(lean_string(x) for x in neg["failed"]) + "]",
        f"  legoConceptCards := {lego.get('concept_cards', 0)}",
        f"  legoGraphEdges := {lego.get('graph_edges', 0)}",
        f"  legoGoldArticles := {lego.get('gold_articles', 0)}",
        f"  legoLinkedArticles := {lego.get('linked_articles', 0)}",
        f"  legoTextMatches := {lego.get('civil_code_text_matches', 0)}",
        "}",
        "",
        "theorem audit_summary_valid : AuditSummary.valid auditSummary = true := by decide +kernel",
        "theorem semantic_norm_count : norms.length = auditSummary.norms := by decide +kernel",
        "theorem semantic_definition_count : definitions.length = auditSummary.definitions := by decide +kernel",
        "theorem semantic_finding_count : findings.length = auditSummary.reviewCount + auditSummary.externalCount := by decide +kernel",
        "theorem negative_regression_complete : auditSummary.negativeTotal = 40 ∧ auditSummary.negativePassed = 40 ∧ auditSummary.negativeFailed = [] := by decide +kernel",
        "theorem lego_alignment_complete : auditSummary.legoTextMatches = auditSummary.legoGoldArticles := by decide +kernel",
        "",
        "end ChinaLaw.SemanticData",
        "",
    ])
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"generated {len(modules)} semantic modules, {scope['norms']} norms, {scope['definitions']} definitions, {len(findings)} findings")


if __name__ == "__main__":
    generate()
