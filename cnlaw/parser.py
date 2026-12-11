"""Parse official DOCX files into articles and extract explicit cross-references."""

from __future__ import annotations

import hashlib
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Iterable

from .model import Article, Document, Reference, Source

W_NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
ARTICLE_RE = re.compile(r"^第([一二三四五六七八九十百千零〇两0-9]+)条(之([一二三四五六七八九十百千零〇两0-9]+))?")
HEADING_RE = re.compile(r"^(第[一二三四五六七八九十百千零〇两0-9]+(?:编|分编|章|节)|附\s*则|序\s*言)")
REF_RE = re.compile(r"第([一二三四五六七八九十百千零两0-9]+)条(之([一二三四五六七八九十百千零两0-9]+))?")
ZERO_WIDTH = re.compile(r"[\u200b\u200c\u200d\ufeff]")
STATUS = {1: "已废止", 2: "已修改", 3: "有效", 4: "尚未生效"}


def clean_text(value: str) -> str:
    value = ZERO_WIDTH.sub("", value)
    value = value.replace("\r", "\n")
    return value.strip()


def chinese_to_int(value: str) -> int:
    """Convert Chinese legal numerals, including 一千二百六十, to integers."""

    value = value.strip()
    if not value:
        raise ValueError("empty numeral")
    if value.isdigit():
        return int(value)

    digits = {
        "零": 0,
        "〇": 0,
        "一": 1,
        "二": 2,
        "两": 2,
        "三": 3,
        "四": 4,
        "五": 5,
        "六": 6,
        "七": 7,
        "八": 8,
        "九": 9,
    }
    if all(char in digits for char in value):
        return int("".join(str(digits[char]) for char in value))

    units = {"十": 10, "百": 100, "千": 1000}
    total = 0
    current = 0
    for char in value:
        if char in digits:
            current = digits[char]
        elif char in units:
            total += (current or 1) * units[char]
            current = 0
        else:
            raise ValueError(f"unsupported numeral character: {char}")
    return total + current


def int_to_chinese(number: int) -> str:
    """Convert an article number back to the label used in Chinese statutes."""

    if number <= 0:
        raise ValueError(number)
    digits = "零一二三四五六七八九"
    if number < 10:
        return digits[number]

    def below_ten_thousand(n: int) -> str:
        out = ""
        zero = False
        for unit, name in ((1000, "千"), (100, "百"), (10, "十"), (1, "")):
            d, n = divmod(n, unit)
            if d:
                if zero and out:
                    out += "零"
                out += digits[d] + name
                zero = False
            elif out and n:
                zero = True
        return out

    if 10 <= number and number < 20:
        return "十" + (digits[number - 10] if number > 10 else "")
    if number < 10000:
        return below_ten_thousand(number)
    high, low = divmod(number, 10000)
    return int_to_chinese(high) + "万" + (below_ten_thousand(low) if low else "")


def docx_paragraphs(path: Path) -> list[str]:
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
    paragraphs = []
    for paragraph in root.findall(".//w:p", W_NS):
        text = "".join(node.text or "" for node in paragraph.findall(".//w:t", W_NS))
        text = clean_text(text)
        if text:
            paragraphs.append(text)
    return paragraphs


def _normalise_heading(value: str) -> str:
    return re.sub(r"[\s\u3000]+", "", clean_text(value))


def official_article_index(tree: dict[str, Any] | None) -> dict[tuple[int, str], dict[str, Any]]:
    """Map full article keys (number and 之-suffix) to official node metadata."""

    if not tree:
        return {}
    result: dict[tuple[int, str], dict[str, Any]] = {}

    def walk(node: dict[str, Any], parents: list[str]) -> None:
        title = clean_text(str(node.get("title", "")))
        compact = _normalise_heading(title)
        match = ARTICLE_RE.match(compact)
        if match:
            number = chinese_to_int(match.group(1))
            suffix = f"之{match.group(3)}" if match.group(3) else ""
            result.setdefault((number, suffix), {"id": node.get("id", ""), "path": parents[:] + [title]})
            return
        is_heading = bool(HEADING_RE.match(compact)) or bool(node.get("children"))
        next_parents = parents + [title] if is_heading and title else parents
        for child in node.get("children", []):
            walk(child, next_parents)

    walk(tree, [])
    return result


def parse_articles(paragraphs: Iterable[str], official: dict[tuple[int, str], dict[str, Any]]) -> list[Article]:
    values = list(paragraphs)
    articles: list[Article] = []
    current: Article | None = None
    started = False

    def flush() -> None:
        nonlocal current
        if current is not None:
            current.text = clean_text(current.text)
            if current.text:
                articles.append(current)
            current = None

    for paragraph in values:
        compact = _normalise_heading(paragraph)
        match = ARTICLE_RE.match(compact)
        if match:
            number = chinese_to_int(match.group(1))
            suffix = f"之{match.group(3)}" if match.group(3) else ""
            started = True
            flush()
            meta = official.get((number, suffix), {})
            current = Article(
                number=number,
                label=f"第{int_to_chinese(number)}条{suffix}",
                text=paragraph,
                official_id=str(meta.get("id", "")),
                path=list(meta.get("path", [])),
                suffix=suffix,
            )
            continue
        if not started:
            continue
        if HEADING_RE.match(compact):
            flush()
            continue
        if current is not None:
            current.text += "\n" + paragraph

    flush()
    return articles


def _canonical_title(title: str) -> str:
    title = re.sub(r"[（(][^）)]*[）)]", "", title)
    return re.sub(r"[\s\u3000]+", "", title)


def _aliases(title: str) -> set[str]:
    canonical = _canonical_title(title)
    aliases = {canonical}
    short = canonical.removeprefix("中华人民共和国")
    if short:
        aliases.add(short)
    return aliases


def select_target_document(
    family: str,
    source_effective: str,
    documents: list[Document],
) -> Document | None:
    candidates = [doc for doc in documents if doc.family == family]
    if not candidates:
        return None
    eligible = [doc for doc in candidates if doc.effective and doc.effective <= source_effective]
    dated = [doc for doc in candidates if doc.effective]
    return max(eligible or dated or candidates, key=lambda doc: (doc.effective, doc.version))


def extract_references(document: Document, documents: list[Document]) -> list[Reference]:
    aliases: dict[str, str] = {}
    for doc in documents:
        for alias in _aliases(doc.title):
            aliases[alias] = doc.family

    references: list[Reference] = []
    seen: set[tuple[int, str, str, str, int, str, str]] = set()
    article_keys = {(article.number, article.suffix) for article in document.articles}

    for article in document.articles:
        for match in REF_RE.finditer(article.text):
            # The leading “第X条” is the article's own label, not a reference.
            if match.start() == 0:
                continue
            target_number = chinese_to_int(match.group(1))
            target_suffix = f"之{match.group(3)}" if match.group(3) else ""
            prefix = article.text[max(0, match.start() - 100) : match.start()]
            target_family = document.family
            kind = "implicit_same_law"
            note = ""
            for alias, family in sorted(aliases.items(), key=lambda item: len(item[0]), reverse=True):
                if not alias or alias not in prefix:
                    continue
                # Avoid reading the short alias 刑法 inside 刑事诉讼法.
                tail = prefix.rsplit(alias, 1)[1]
                if len(alias) <= 2 and tail.startswith("法"):
                    continue
                target_family = family
                kind = "cross_law" if family != document.family else "explicit_same_law"
                break
            if "本法" in prefix[-20:]:
                target_family = document.family
                kind = "explicit_same_law"

            target_doc = (
                document
                if target_family == document.family
                else select_target_document(target_family, document.effective, documents)
            )
            resolved = target_doc is not None and (target_number, target_suffix) in {
                (item.number, item.suffix) for item in target_doc.articles
            }
            target_law = target_doc.id if target_doc else target_family
            if target_doc is None:
                note = "target document is outside the committed corpus"
            elif not resolved and kind == "implicit_same_law":
                note = "implicit same-law reading; review before treating as a defect"

            key = (article.number, article.suffix, match.group(0), target_law, target_number, target_suffix, kind)
            if key in seen:
                continue
            seen.add(key)
            references.append(
                Reference(
                    source_article=article.number,
                    raw=match.group(0),
                    target_law=target_law,
                    target_article=target_number,
                    kind=kind,
                    resolved=resolved,
                    note=note,
                    source_suffix=article.suffix,
                    target_suffix=target_suffix,
                )
            )

    return references


def normalise_record(record: dict[str, Any], documents: list[Document]) -> Document:
    entry = record["entry"]
    detail = record["detail"]
    source = Source(**record["source"])
    paragraphs = docx_paragraphs(Path(record["docx_path"]))
    official = official_article_index(detail["content"])
    articles = parse_articles(paragraphs, official)

    document = Document(
        id=entry["id"],
        family=entry["family"],
        version=entry["version"],
        title=detail["title"],
        category=detail.get("flxz") or entry["expected_category"],
        authority=detail.get("zdjgName") or entry["expected_authority"],
        published=detail.get("gbrq") or "",
        effective=detail.get("sxrq") or "",
        official_status=STATUS.get(int(detail.get("sxx", 0)), "未知"),
        official_article_count=len(official),
        source=source,
        articles=articles,
        official_tree_available=bool(detail.get("content")),
    )
    document.references = extract_references(document, documents)
    return document


def normalise_all(records: list[dict[str, Any]]) -> list[Document]:
    # First create shells so cross-law references can select a historical target.
    shells: list[Document] = []
    for record in records:
        entry = record["entry"]
        detail = record["detail"]
        shells.append(
            Document(
                id=entry["id"],
                family=entry["family"],
                version=entry["version"],
                title=detail["title"],
                category=detail.get("flxz") or entry["expected_category"],
                authority=detail.get("zdjgName") or entry["expected_authority"],
                published=detail.get("gbrq") or "",
                effective=detail.get("sxrq") or "",
                official_status=STATUS.get(int(detail.get("sxx", 0)), "未知"),
                official_article_count=len(official_article_index(detail["content"])),
                source=Source(**record["source"]),
                articles=[],
                official_tree_available=bool(detail.get("content")),
            )
        )

    documents: list[Document] = []
    for record, shell in zip(records, shells):
        print(f"parsing {shell.id} ...", flush=True)
        document = normalise_record(record, shells)
        documents.append(document)

    # Re-extract now that every target document has its articles.
    for document in documents:
        document.references = extract_references(document, documents)
    return documents


def text_sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
