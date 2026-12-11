"""Fetch authoritative source files from the National Laws and Regulations Database.

The public site is a single-page application.  Its own frontend uses the
``/law-search/search/flfgDetails`` and ``/law-search/download/pc`` endpoints.
This module calls those endpoints politely, caches the original DOCX files, and
records hashes so later verification is reproducible offline.
"""

from __future__ import annotations

import hashlib
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from .model import Source

SOURCE_BASE = "https://flk.npc.gov.cn"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
STATUS = {1: "已废止", 2: "已修改", 3: "有效", 4: "尚未生效"}


def _get_json(url: str) -> dict[str, Any]:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Referer": SOURCE_BASE + "/",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def _get_bytes(url: str) -> bytes:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Referer": SOURCE_BASE + "/",
        },
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def fetch_document(entry: dict[str, Any], raw_dir: Path, pause: float = 1.0) -> dict[str, Any]:
    """Download one document and return metadata ready for normalization.

    If the cached DOCX exists it is reused.  The detail record is still fetched
    so the official metadata can be compared with the manifest.
    """

    raw_dir.mkdir(parents=True, exist_ok=True)
    bbbs = entry["bbbs"]
    detail_api = f"{SOURCE_BASE}/law-search/search/flfgDetails?bbbs={urllib.parse.quote(bbbs)}"
    payload = _get_json(detail_api)
    if payload.get("code") != 200 or not payload.get("data"):
        raise RuntimeError(f"Official detail request failed for {entry['id']}: {payload}")

    detail = payload["data"]
    if detail.get("bbbs") != bbbs:
        raise RuntimeError(f"Official id mismatch for {entry['id']}")

    download_api = (
        f"{SOURCE_BASE}/law-search/download/pc?format=docx&bbbs="
        f"{urllib.parse.quote(bbbs)}&fileId="
    )
    download = _get_json(download_api)
    if download.get("code") != 200 or not download.get("data", {}).get("url"):
        raise RuntimeError(f"Official download request failed for {entry['id']}: {download}")

    docx_path = raw_dir / f"{entry['id']}.docx"
    if docx_path.exists():
        content = docx_path.read_bytes()
    else:
        content = _get_bytes(download["data"]["url"])
        docx_path.write_bytes(content)
        if pause:
            time.sleep(pause)

    digest = hashlib.sha256(content).hexdigest()
    source = Source(
        detail_url=entry["detail_url"],
        api_url=detail_api,
        docx_url=download_api,
        retrieved_at="2026-12-11",
        sha256=digest,
        bytes=len(content),
    )

    return {
        "entry": entry,
        "detail": detail,
        "source": source,
        "docx_path": str(docx_path),
    }


def fetch_all(manifest_path: Path, raw_dir: Path) -> list[dict[str, Any]]:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    records = []
    for entry in manifest["documents"]:
        print(f"fetching {entry['id']} ...", flush=True)
        records.append(fetch_document(entry, raw_dir))
    return records
