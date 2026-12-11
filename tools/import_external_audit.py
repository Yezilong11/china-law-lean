"""Import the 86 official DOCX files exposed by the external reference audit.

Usage:
    python tools/import_external_audit.py --manifest PATH --docx-dir PATH
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://flk.npc.gov.cn"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"


def get_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": BASE + "/"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--docx-dir", type=Path, required=True)
    args = parser.parse_args()

    repo_manifest_path = ROOT / "data" / "manifest.json"
    repo_manifest = json.loads(repo_manifest_path.read_text(encoding="utf-8"))
    existing = {entry["id"] for entry in repo_manifest["documents"]}
    external = json.loads(args.manifest.read_text(encoding="utf-8"))
    raw_dir = ROOT / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    added = 0
    failed = 0
    for record in external:
        bbbs = record["bbbs"]
        doc_id = f"external-audit-{bbbs}"
        if doc_id in existing:
            continue
        try:
            src = args.manifest.parent / record["docx"]
            if not src.exists():
                src = args.docx_dir / Path(record["docx"]).name
            content = src.read_bytes()
            digest = hashlib.sha256(content).hexdigest()
            if digest != record["sha256"]:
                raise RuntimeError(f"hash mismatch: {src}")
            dst = raw_dir / f"{doc_id}.docx"
            shutil.copyfile(src, dst)

            detail_api = f"{BASE}/law-search/search/flfgDetails?bbbs={urllib.parse.quote(bbbs)}"
            detail_path = raw_dir / f"{doc_id}.detail.json"
            if detail_path.exists():
                detail_record = json.loads(detail_path.read_text(encoding="utf-8"))
                entry = detail_record["entry"]
            else:
                payload = get_json(detail_api)
                if payload.get("code") != 200 or not payload.get("data"):
                    raise RuntimeError(f"detail failed for {doc_id}: {payload}")
                detail = payload["data"]
                entry = {
                    "id": doc_id,
                    "family": f"external-law-{bbbs}" if record["category"] == "法律" else f"external-regulation-{bbbs}",
                    "version": "2026-12-10",
                    "title": record["title"],
                    "bbbs": bbbs,
                    "detail_url": record["source_url"],
                    "expected_category": record["category"],
                    "expected_authority": record.get("authority") or "",
                }
                source = {
                    "detail_url": record["source_url"],
                    "api_url": detail_api,
                    "docx_url": f"{BASE}/law-search/download/pc?format=docx&bbbs={urllib.parse.quote(bbbs)}&fileId=",
                    "retrieved_at": "2026-12-11",
                    "sha256": digest,
                    "bytes": len(content),
                }
                detail_record = {
                    "entry": entry,
                    "detail": detail,
                    "source": source,
                    "docx_path": str(dst.relative_to(ROOT)),
                }
                detail_path.write_text(
                    json.dumps(detail_record, ensure_ascii=False, indent=2), encoding="utf-8"
                )
            repo_manifest["documents"].append(entry)
            existing.add(doc_id)
            repo_manifest_path.write_text(json.dumps(repo_manifest, ensure_ascii=False, indent=2), encoding="utf-8")
            added += 1
            print(f"imported {doc_id} {entry['title']}", flush=True)
        except Exception as exc:
            failed += 1
            print(f"FAILED {doc_id} {record['title']}: {exc}", flush=True)

    repo_manifest_path.write_text(json.dumps(repo_manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added {added} failed {failed}; total {len(repo_manifest['documents'])}")
    if failed:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
