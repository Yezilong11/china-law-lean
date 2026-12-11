"""Normative-rule data model for corpus-wide audits.

Automatic extraction is deliberately conservative.  Every norm records its
exact source quote and is marked as heuristic until reviewed.  Lean certificates
bind norms to article keys and reference key spaces; they do not certify legal
interpretation.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

KINDS = (
    "duty",
    "prohibition",
    "permission",
    "power",
    "right",
    "definition",
    "penalty",
    "effect",
    "procedure",
    "liability",
    "purpose",
    "other",
)


@dataclass
class Norm:
    id: str
    document: str
    article: int
    kind: str
    actor: str
    action: str
    conditions: list[str] = field(default_factory=list)
    exceptions: list[str] = field(default_factory=list)
    consequence: str = ""
    refs: list[int] = field(default_factory=list)
    quote: str = ""
    quote_sha256: str = ""
    amounts: list[str] = field(default_factory=list)
    periods: list[str] = field(default_factory=list)
    open_concepts: list[str] = field(default_factory=list)
    source: str = "heuristic"
    review_status: str = "pending"
    article_suffix: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ArticleCoverage:
    document: str
    article: int
    classification: str
    norms: list[Norm]
    review_status: str = "pending"
    article_suffix: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "document": self.document,
            "article": self.article,
            "classification": self.classification,
            "norms": [norm.to_dict() for norm in self.norms],
            "review_status": self.review_status,
            "article_suffix": self.article_suffix,
        }


@dataclass
class NormInventory:
    schema_version: int
    documents: list[ArticleCoverage]

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "documents": [item.to_dict() for item in self.documents],
        }
