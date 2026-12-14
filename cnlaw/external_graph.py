"""Query the round-two external dependency source graph."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GRAPH = ROOT / "data" / "semantic" / "external-graph.json"


def load_graph() -> dict:
    return json.loads(GRAPH.read_text(encoding="utf-8"))


def query_graph(
    review_key: str | None = None,
    document: str | None = None,
    source_kind: str | None = None,
    temporal_status: str | None = None,
    confidence: str | None = None,
) -> dict:
    graph = load_graph()
    rows = graph["dependencies"]
    filters = {
        "review_key": review_key,
        "document": document,
        "source_kind": source_kind,
        "temporal_status": temporal_status,
        "confidence": confidence,
    }
    for field, expected in filters.items():
        if expected is None:
            continue
        if field == "review_key":
            rows = [row for row in rows if row[field] == expected]
        else:
            rows = [row for row in rows if row.get(field) == expected]
    return {"summary": graph["summary"], "count": len(rows), "dependencies": rows}
