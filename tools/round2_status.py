"""Print round-two review progress across external graph and norm slices."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "reviews" / "round2"


def count_jsonl(path: Path) -> int:
    if not path.exists():
        return 0
    return sum(1 for line in path.read_text(encoding="utf-8").splitlines() if line.strip())


def main() -> None:
    external = sorted((BASE / "external-graph" / "results").glob("external-*.jsonl"))
    norms = []
    for path in sorted((BASE / "norm-review" / "results").glob("norm-c*.jsonl")):
        if path.stem.startswith("norm-c") and len(path.stem) > len("norm-c000"):
            base_name = path.stem[:len("norm-c000")]
            if (BASE / "norm-review" / "results" / f"{base_name}.jsonl").exists():
                continue
        norms.append(path)
    external_rows = sum(count_jsonl(path) for path in external)
    norm_rows = sum(count_jsonl(path) for path in norms)
    print(json.dumps({
        "external": {"slices": len(external), "expected_slices": 8, "rows": external_rows, "expected_rows": 957},
        "norms": {"slices": len(norms), "expected_slices": 269, "rows": norm_rows, "expected_rows": 26878},
        "major_closure": (BASE / "major-closure.json").exists(),
        "real_cases": count_jsonl(ROOT / "data/semantic/regression/real_cases.jsonl"),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
