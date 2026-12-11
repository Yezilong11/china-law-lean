"""Mechanical checks over the normalized Chinese law corpus."""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict
import hashlib
from typing import Any

from .model import Document, Finding


def _date(value: str) -> int:
    return int(value.replace("-", ""))


def check_document(document: Document) -> list[Finding]:
    findings: list[Finding] = []
    counts = Counter((article.number, article.suffix) for article in document.articles)
    for (number, suffix), count in sorted(counts.items()):
        if count > 1:
            findings.append(
                Finding(
                    rule="duplicate_article_number",
                    severity="error",
                    document=document.id,
                    article=number,
                    message=f"article {number}{suffix} occurs {count} times",
                    evidence="normalized article list",
                )
            )

    numbers = sorted({article.number for article in document.articles})
    if numbers:
        expected = 1
        for number in numbers:
            if number > expected:
                findings.append(
                    Finding(
                        rule="article_sequence_gap",
                        severity="review",
                        document=document.id,
                        article=expected,
                        message=f"article sequence jumps from {expected - 1} to {number}",
                        evidence="normalized article list",
                    )
                )
            expected = max(expected, number + 1)

    if not document.official_tree_available:
        findings.append(
            Finding(
                rule="official_tree_unavailable",
                severity="review",
                document=document.id,
                article=None,
                message="official detail response has no article tree; DOCX parsed without tree cross-check",
                evidence="official detail API content is null",
            )
        )
    elif len(document.articles) != document.official_article_count:
        findings.append(
            Finding(
                rule="official_tree_count_mismatch",
                severity="review",
                document=document.id,
                article=None,
                message=(
                    f"DOCX parser found {len(document.articles)} articles, "
                    f"official structure lists {document.official_article_count}"
                ),
                evidence="DOCX paragraphs compared with official detail tree",
            )
        )

    if document.published and document.effective and _date(document.effective) < _date(document.published):
        findings.append(
            Finding(
                rule="effective_before_publication",
                severity="error",
                document=document.id,
                article=None,
                message=f"effective date {document.effective} precedes publication {document.published}",
                evidence="official metadata",
            )
        )

    known_documents = {document.id}
    for reference in document.references:
        if reference.resolved:
            continue
        if reference.target_law not in known_documents and reference.note == "target document is outside the committed corpus":
            continue
        implicit = reference.kind == "implicit_same_law"
        findings.append(
            Finding(
                rule="unresolved_implicit_reference" if implicit else "unresolved_explicit_reference",
                severity="review" if implicit else "error",
                document=document.id,
                article=reference.source_article,
                message=(
                    f"{reference.raw} does not resolve to article {reference.target_article}"
                    f"{reference.target_suffix} in {reference.target_law}"
                ),
                evidence=reference.note or "explicit reference extraction",
                confidence="review" if implicit else "mechanical",
            )
        )
    return findings


def check_corpus(documents: list[Document]) -> list[Finding]:
    findings: list[Finding] = []
    ids = [document.id for document in documents]
    duplicates = sorted({doc_id for doc_id, count in Counter(ids).items() if count > 1})
    for doc_id in duplicates:
        findings.append(
            Finding(
                rule="duplicate_document_id",
                severity="error",
                document=doc_id,
                article=None,
                message="document id occurs more than once",
                evidence="manifest",
            )
        )

    by_family: dict[str, list[Document]] = defaultdict(list)
    for document in documents:
        by_focument = check_document(document)
        findings.extend(by_focument)
        by_family[document.family].append(document)

    for family, versions in sorted(by_family.items()):
        versions = sorted(versions, key=lambda doc: (doc.effective, doc.version))
        for older, newer in zip(versions, versions[1:]):
            if newer.effective < older.effective:
                findings.append(
                    Finding(
                        rule="version_date_order",
                        severity="error",
                        document=newer.id,
                        article=None,
                        message=f"{newer.id} is dated before {older.id}",
                        evidence="official metadata",
                    )
                )
    return findings


def version_diffs(documents: list[Document]) -> list[dict[str, Any]]:
    """Compare consecutive versions of the same law by article text hash."""

    by_family: dict[str, list[Document]] = defaultdict(list)
    for document in documents:
        by_family[document.family].append(document)

    diffs: list[dict[str, Any]] = []
    for family, versions in sorted(by_family.items()):
        versions = sorted(versions, key=lambda doc: (doc.effective, doc.version))
        for older, newer in zip(versions, versions[1:]):
            old = {(a.number, a.suffix): hashlib.sha256(a.text.encode("utf-8")).hexdigest() for a in older.articles}
            new = {(a.number, a.suffix): hashlib.sha256(a.text.encode("utf-8")).hexdigest() for a in newer.articles}
            added = sorted(new.keys() - old.keys())
            removed = sorted(old.keys() - new.keys())
            changed = sorted(key for key in old.keys() & new.keys() if old[key] != new[key])
            diffs.append(
                {
                    "family": family,
                    "from": older.id,
                    "to": newer.id,
                    "added": len(added),
                    "removed": len(removed),
                    "changed": len(changed),
                    "added_articles": [f"{n}{s}" for n, s in added],
                    "removed_articles": [f"{n}{s}" for n, s in removed],
                    "changed_articles": [f"{n}{s}" for n, s in changed],
                }
            )
    return diffs


def build_report(documents: list[Document]) -> dict[str, Any]:
    findings = check_corpus(documents)
    by_rule = Counter(finding.rule for finding in findings)
    by_severity = Counter(finding.severity for finding in findings)
    return {
        "schema_version": 1,
        "snapshot_date": max((document.source.retrieved_at for document in documents), default=""),
        "documents": len(documents),
        "articles": sum(len(document.articles) for document in documents),
        "references": sum(len(document.references) for document in documents),
        "resolved_references": sum(
            1 for document in documents for reference in document.references if reference.resolved
        ),
        "non_article_documents": sum(1 for document in documents if not document.articles),
        "documents_without_official_tree": sum(1 for document in documents if not document.official_tree_available),
        "findings": len(findings),
        "findings_by_rule": dict(sorted(by_rule.items())),
        "findings_by_severity": dict(sorted(by_severity.items())),
        "version_diffs": version_diffs(documents),
        "items": [asdict(finding) for finding in findings],
        "document_summaries": [
            {
                "id": document.id,
                "title": document.title,
                "version": document.version,
                "published": document.published,
                "effective": document.effective,
                "official_status": document.official_status,
                "articles": len(document.articles),
                "official_tree_available": document.official_tree_available,
                "references": len(document.references),
                "resolved_references": sum(1 for ref in document.references if ref.resolved),
                "source_sha256": document.source.sha256,
            }
            for document in documents
        ],
    }
