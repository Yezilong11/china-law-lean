"""Span-aware, applicability-first semantic model for Chinese legal rules.

The v2 model separates a normative template from each concrete provision
instance.  Every instance carries an exact source span, inherited context,
exceptions and an applicability signature.  This prevents string equality from
being mistaken for legal identity.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class Modality(str, Enum):
    DUTY = "duty"
    PROHIBITION = "prohibition"
    PERMISSION = "permission"
    POWER = "power"
    RIGHT = "right"
    DEFINITION = "definition"
    PROCEDURE = "procedure"
    EFFECT = "effect"
    PENALTY = "penalty"
    LIABILITY = "liability"
    PURPOSE = "purpose"
    OTHER = "other"


@dataclass(frozen=True)
class SourceSpan:
    document: str
    article: int
    suffix: str
    paragraph: int
    item: str
    start: int
    end: int
    quote: str
    region: str = "main"

    def key(self) -> str:
        return (
            f"{self.document}#{self.article}{self.suffix}"
            f"/p{self.paragraph}/{self.item or 'root'}"
            f":{self.start}-{self.end}"
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Condition:
    text: str
    polarity: str = "positive"  # positive | negative | exception
    scope: str = ""

    def key(self) -> str:
        return f"{self.polarity}:{self.scope}:{self.text}".strip()


@dataclass(frozen=True)
class Applicability:
    actor_role: str
    stage: str
    conditions: tuple[Condition, ...]
    exceptions: tuple[Condition, ...]
    time_scope: str = ""
    priority: str = ""

    def signature(self) -> str:
        conds = "|".join(sorted(c.key() for c in self.conditions))
        excs = "|".join(sorted(c.key() for c in self.exceptions))
        return f"{self.actor_role}::{self.stage}::{conds}::{excs}::{self.time_scope}"


@dataclass(frozen=True)
class NormTemplate:
    id: str
    modality: Modality
    actor_role: str
    action_key: str
    action_text: str
    consequence: str
    stage: str
    priority: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "modality": self.modality.value,
            "actor_role": self.actor_role,
            "action_key": self.action_key,
            "action_text": self.action_text,
            "consequence": self.consequence,
            "stage": self.stage,
            "priority": self.priority,
        }


@dataclass
class NormInstance:
    id: str
    template: NormTemplate
    span: SourceSpan
    applicability: Applicability
    quote_sha256: str
    inherited_from: list[str] = field(default_factory=list)
    source: str = "heuristic_v2"
    review_status: str = "pending"
    table: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "template": self.template.to_dict(),
            "span": self.span.to_dict(),
            "applicability": {
                "actor_role": self.applicability.actor_role,
                "stage": self.applicability.stage,
                "conditions": [asdict(c) for c in self.applicability.conditions],
                "exceptions": [asdict(c) for c in self.applicability.exceptions],
                "time_scope": self.applicability.time_scope,
                "priority": self.applicability.priority,
            },
            "quote_sha256": self.quote_sha256,
            "inherited_from": self.inherited_from,
            "source": self.source,
            "review_status": self.review_status,
            "table": self.table,
        }


@dataclass
class Definition:
    term: str
    scope: str
    text: str
    span: SourceSpan
    dependencies: list[dict[str, str]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "term": self.term,
            "scope": self.scope,
            "text": self.text,
            "span": self.span.to_dict(),
            "dependencies": self.dependencies,
        }


@dataclass
class SemanticInventory:
    schema_version: int
    documents: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "documents": self.documents,
        }
