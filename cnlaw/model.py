"""Data models for the China Law Lean verification pipeline.

The JSON files in ``data/normalized`` are deliberately plain data.  Lean is used
only for properties that can be checked mechanically; legal interpretation is
kept outside the proof boundary.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class Source:
    detail_url: str
    api_url: str
    docx_url: str
    retrieved_at: str
    sha256: str
    bytes: int


@dataclass
class Article:
    number: int
    label: str
    text: str
    official_id: str = ""
    path: list[str] = field(default_factory=list)
    suffix: str = ""


@dataclass
class Reference:
    source_article: int
    raw: str
    target_law: str
    target_article: int
    kind: str
    resolved: bool
    note: str = ""
    source_suffix: str = ""
    target_suffix: str = ""


@dataclass
class Document:
    id: str
    family: str
    version: str
    title: str
    category: str
    authority: str
    published: str
    effective: str
    official_status: str
    official_article_count: int
    source: Source
    articles: list[Article]
    references: list[Reference] = field(default_factory=list)
    official_tree_available: bool = True

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, value: dict[str, Any]) -> "Document":
        source = Source(**value["source"])
        articles = [Article(**article) for article in value["articles"]]
        references = [Reference(**ref) for ref in value.get("references", [])]
        return cls(
            id=value["id"],
            family=value["family"],
            version=value["version"],
            title=value["title"],
            category=value["category"],
            authority=value["authority"],
            published=value["published"],
            effective=value["effective"],
            official_status=value["official_status"],
            official_article_count=int(value.get("official_article_count", len(articles))),
            source=source,
            articles=articles,
            references=references,
            official_tree_available=bool(value.get("official_tree_available", True)),
        )


@dataclass
class Finding:
    rule: str
    severity: str
    document: str
    article: int | None
    message: str
    evidence: str
    confidence: str = "mechanical"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
