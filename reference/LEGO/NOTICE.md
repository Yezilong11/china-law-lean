# LEGO reference assets

Source: https://github.com/BLK-WHT/LEGO

This directory contains the LEGO Civil Code graph data and selected schema code used as a gold semantic reference.

License: Apache License 2.0. See `LICENSE`.

Absorbed assets:

- `data/graph/nodes.jsonl`: 409 expert concept cards;
- `data/graph/edges.jsonl`: 4,152 concept-to-article edges;
- `data/civil_code.jsonl`: 1,260 Civil Code articles;
- `data/items.jsonl`: 723 reasoning items;
- `lego/graph.py`, `lego/corpus.py`, `lego/reader.py`: schema and loading code.

The upstream project is not vendored as a runtime dependency. Only the semantic assets and schema references are absorbed.
