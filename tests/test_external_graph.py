from __future__ import annotations

import unittest

from cnlaw.external_graph import load_graph, query_graph


class ExternalGraphTests(unittest.TestCase):
    def test_graph_is_complete(self) -> None:
        graph = load_graph()
        self.assertEqual(graph["summary"]["total"], 957)
        self.assertEqual(len(graph["dependencies"]), 957)
        self.assertEqual(graph["summary"]["errors"], [])

    def test_review_key_query(self) -> None:
        result = query_graph(review_key="external-01:EXT-0049")
        self.assertEqual(result["count"], 0)

    def test_temporal_filter(self) -> None:
        result = query_graph(temporal_status="repealed")
        self.assertGreater(result["count"], 0)
        self.assertTrue(all(row["temporal_status"] == "repealed" for row in result["dependencies"]))

    def test_source_kind_filter(self) -> None:
        result = query_graph(source_kind="treaty")
        self.assertGreater(result["count"], 0)
        self.assertTrue(all(row["source_kind"] == "treaty" for row in result["dependencies"]))


if __name__ == "__main__":
    unittest.main()
