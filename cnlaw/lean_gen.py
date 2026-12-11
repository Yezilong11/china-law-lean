"""Generate per-document Lean 4 modules and kernel-checked theorems.

Splitting each law into its own module keeps kernel memory bounded and makes CI
scale with the number of documents rather than with the square of the corpus.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .model import Document, Reference


def lean_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def date_number(value: str) -> int:
    return int(value.replace("-", ""))


def module_name(document: Document) -> str:
    return "ChinaLaw.Data." + "".join(part.capitalize() for part in document.id.split("-"))


def render_document(document: Document) -> str:
    subarticles = ", ".join(
        f"({article.number}, {lean_string(article.suffix)})"
        for article in document.articles if article.suffix
    )
    effective = f"some {date_number(document.effective)}" if document.effective else "none"
    return (
        "{ id := " + lean_string(document.id)
        + ", family := " + lean_string(document.family)
        + ", version := " + lean_string(document.version)
        + ", published := " + str(date_number(document.published))
        + ", effective := " + effective
        + ", articleCount := " + str(len(document.articles))
        + ", sourceHash := " + lean_string(document.source.sha256)
        + ", subarticles := [" + subarticles + "] }"
    )


def render_article(document_id: str, number: int, suffix: str, text_hash: str) -> str:
    return (
        "{ docId := " + lean_string(document_id)
        + ", number := " + str(number)
        + ", suffix := " + lean_string(suffix)
        + ", textHash := " + lean_string(text_hash) + " }"
    )


def render_reference(reference: Reference, source_document: str) -> str:
    return (
        "{ sourceDoc := " + lean_string(source_document)
        + ", sourceArticle := " + str(reference.source_article)
        + ", sourceSuffix := " + lean_string(reference.source_suffix)
        + ", targetDoc := " + lean_string(reference.target_law)
        + ", targetArticle := " + str(reference.target_article)
        + ", targetSuffix := " + lean_string(reference.target_suffix)
        + ", kind := " + lean_string(reference.kind)
        + ", resolved := " + ("true" if reference.resolved else "false") + " }"
    )


def _target_documents(document: Document, by_id: dict[str, Document]) -> list[Document]:
    targets: dict[str, Document] = {}
    for reference in document.references:
        if reference.target_law != document.id and reference.target_law in by_id:
            targets[reference.target_law] = by_id[reference.target_law]
    return [targets[key] for key in sorted(targets)]


def generate_document_module(document: Document, by_id: dict[str, Document], output: Path) -> None:
    module = module_name(document)
    safe = document.id.replace("-", "_")
    targets = _target_documents(document, by_id)
    imports = ["import ChinaLaw.Basic"] + [f"import {module_name(target)}" for target in targets]
    lines = imports + [
        "",
        "set_option maxRecDepth 100000",
        "set_option maxHeartbeats 0",
        "",
        f"namespace {module}",
        "open ChinaLaw",
        "",
        "def document : Document := " + render_document(document),
        "",
        "def articles : List Article := [",
    ]
    for article in document.articles:
        text_hash = hashlib.sha256(article.text.encode("utf-8")).hexdigest()
        lines.append("  " + render_article(document.id, article.number, article.suffix, text_hash) + ",")
    lines.extend(["]", "", "def references : List Reference := ["])
    for reference in document.references:
        lines.append("  " + render_reference(reference, document.id) + ",")
    lines.extend(["]", ""])

    numbers = ", ".join(str(number) for number in sorted({article.number for article in document.articles}))
    subarticles = ", ".join(
        f"({article.number}, {lean_string(article.suffix)})"
        for article in document.articles if article.suffix
    )
    lines.append(f"def numbers : List Nat := [{numbers}]")
    lines.append(f"def subarticles : List (Nat × String) := [{subarticles}]")
    lines.append(
        "theorem subarticles_complete : "
        '(articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl'
    )
    if targets:
        docs_expr = "[document, " + ", ".join(f"{module_name(target)}.document" for target in targets) + "]"
    else:
        docs_expr = "[document]"
    lines.extend([
        f"def proofDocuments : List Document := {docs_expr}",
        "",
        f"theorem article_count : articles.length = {len(document.articles)} := by decide +kernel",
        "theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel",
        "theorem numbers_nodup : numbers.Nodup := by decide +kernel",
        "theorem subarticles_nodup : subarticles.Nodup := by decide +kernel",
        "theorem metadata_valid : Document.valid document = true := by decide +kernel",
        "theorem resolved_references_key_ok : "
        "(references.filter (fun r => r.resolved)).all "
        "(fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel",
    ])

    unresolved = [
        reference for reference in document.references
        if not reference.resolved and reference.note != "target document is outside the committed corpus"
    ]
    lines.append("def unresolved : List Reference := [")
    for reference in unresolved:
        lines.append("  " + render_reference(reference, document.id) + ",")
    lines.extend([
        "]",
        "theorem unresolved_references_missing : "
        "unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel",
        "",
        f"end {module}",
        "",
    ])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines), encoding="utf-8")


def generate_lean(documents: list[Document], output: Path) -> None:
    by_id = {document.id: document for document in documents}
    data_dir = output.parent / "Data"
    data_dir.mkdir(parents=True, exist_ok=True)
    for document in documents:
        generate_document_module(document, by_id, data_dir / f"{module_name(document).split('.')[-1]}.lean")

    lines = [f"import {module_name(document)}" for document in documents]
    lines.extend([
        "",
        "/-!",
        "Generated by `python -m cnlaw.cli generate`.  Do not edit by hand.",
        "Per-document proofs live in `ChinaLaw/Data/*.lean`.",
        "-/",
        "",
        "set_option maxRecDepth 100000",
        "set_option maxHeartbeats 0",
        "",
        "namespace ChinaLaw.Data",
        "open ChinaLaw",
        "",
        "def documents : List Document := [",
    ])
    lines.extend(f"  {module_name(document)}.document," for document in documents)
    lines.extend(["]", "", "def articles : List Article :="])
    for index, document in enumerate(documents):
        prefix = "  " if index == 0 else "  ++ "
        lines.append(prefix + module_name(document) + ".articles")
    lines.extend(["", "def references : List Reference :="])
    for index, document in enumerate(documents):
        prefix = "  " if index == 0 else "  ++ "
        lines.append(prefix + module_name(document) + ".references")
    lines.extend([
        "",
        "theorem document_ids_unique : (documents.map Document.id).Nodup := by decide +kernel",
        "theorem all_documents_valid : documents.all Document.valid = true := by decide +kernel",
        "",
        "end ChinaLaw.Data",
        "",
    ])
    output.write_text("\n".join(lines), encoding="utf-8")


def generate_all(normalized_dir: Path, output: Path) -> None:
    documents = [
        Document.from_dict(json.loads(path.read_text(encoding="utf-8")))
        for path in sorted(normalized_dir.glob("*.json"))
    ]
    generate_lean(documents, output)
