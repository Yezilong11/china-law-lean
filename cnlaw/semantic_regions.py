"""Region-aware classification and table reconstruction for semantic v3.

The v3 extractor used to mark every paragraph after an appendix or table marker
as non-normative and skip it.  That both misfired on ordinary words such as
``代表十分之一`` (the ``表十`` substring) and threw away genuinely normative
appendix and table content.

This module replaces that sticky region heuristic.  It is deliberately kept
independent of :mod:`cnlaw.semantic_extract` so it can be unit-tested on its own
and wired into the extractor without duplicating the clause grammar.

It implements the eight rules agreed with the legal reviewers:

R1  appendices/tables are opened only by a whole-line marker/title; the broad
    ``表[数字]`` regular expression is gone;
R2  region state is re-derived per paragraph and no longer sticks to every later
    paragraph;
R3  normative markers inside an appendix or table are still extracted;
R4  table cells are first rebuilt into rows, and a row carries its full source
    span, column semantics and section;
R5  Hong Kong / Macau annexes are treated as normative annexes;
R6  repeal/retention lists distinguish the normative lead from evidence members;
R7  definitions and counting conventions inside annexes/tables become
    definitions;
R8  pure titles, headers, dates, pattern captions, continuation markers and
    vertically split characters stay isolated; decision titles and listed file
    names are retained as evidence, never as norms.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Iterable

# ---------------------------------------------------------------------------
# Public outcome vocabulary
# ---------------------------------------------------------------------------

MAIN = "main"
STRUCTURAL = "structural"
EVIDENCE = "evidence"
NORMATIVE = "normative"
DEFINITION = "definition"
CELL = "cell"

REGION_MAIN = "main"
REGION_TABLE = "table"
REGION_APPENDIX = "appendix"

# ---------------------------------------------------------------------------
# R1: whole-line anchors
# ---------------------------------------------------------------------------

# ``附件一``, ``附件1``, ``附表二：``, ``附：``.  A line such as
# ``附件一　某表`` or ``附件三所列全国性法律的决定`` is *not* a bare marker.
APPENDIX_TITLE_RE = re.compile(
    r"^\s*(?:附件|附表|附录|附)\s*[一二三四五六七八九十百零〇两0-9]*\s*[:：]?\s*$"
)

# A whole-line table title.  It must end with a table/standard word so that an
# ordinary sentence containing ``税目``/``税率`` never opens a table.
TABLE_TITLE_RE = re.compile(
    r"^\s*(?!.*代表\s*$)[^\n。；;]{0,48}"
    r"(?:税目税率表|税率表|税目税额表|税额表|当量值表|税率表[一二三四五六七八九十]*|"
    r"划分标准|等级标准|统计表|一览表|对照表|附表|(?<!代)表[一二三四五六七八九十]?)"
    r"\s*(?:[（(][^）)]*[）)])?\s*$"
)

CONTINUED_RE = re.compile(r"^\s*续\s*表\s*$")
# A single CJK character alone on a line is a vertically split label (e.g.
# ``特``/``别``/``重``/``大``).  A lone digit is *not*: it is a table value.
VERTICAL_CHAR_RE = re.compile(r"^[\u4e00-\u9fff]$")

HEADER_RE = re.compile(
    r"^\s*(?:"
    r"税\s*目|征税对象|税\s*率.*|级数|全年应纳税所得额|计税单位|税\s*额|备\s*注|"
    r"判定项|事故等级|污染当量值.*|污染物|证书名称|许可证名称|申请表名称|"
    r"普通税率.*|优惠税率.*|"
    r"[0-9一二三四五六七八九十]+\s*年|90\s*日|30\s*日|"
    r"[（(]按.*?划分[）)]|.*税率[（(].*[）)]"
    r")\s*$"
)

# Appendix headings that are structural, not norms.
HEADING_SUFFIX_RE = re.compile(
    r"(?:办法|程序|标准|规则|名单|目录|物质|全国性法律|组成|方案|修正案|表决程序|"
    r"产生办法|图案|说明书)$"
)
PATTERN_CAPTION_RE = re.compile(r"^(?:香港|澳门)特别行政区区[旗徽]图案$")
DATE_LINE_RE = re.compile(
    r"^\s*[（(][^）)]{0,100}(?:通过|批准|备案|修订)[^）)]{0,20}[）)]\s*$"
)
DECISION_TITLE_RE = re.compile(
    r"^(?:全国人民代表大会常务委员会)?关于.*?的(?:决定|批复|通知)$"
)
LIST_ITEM_RE = re.compile(r"^\s*(?:[一二三四五六七八九十百]+、|[（(][一二三四五六七八九十0-9]+[）)]|[0-9]+[.．、])")
SUBHEADING_RE = re.compile(r"^\s*[一二三四五六七八九十]+、")

# ---------------------------------------------------------------------------
# R3/R7: normative and definition markers
# ---------------------------------------------------------------------------

NOTE_MARKER_RE = re.compile(
    r"应当|必须|不得|禁止|严禁|可以|有权|允许|是指|所称|系指|意为|包括|"
    r"除外|但书|予以废止|予以保留|继续有效|继续适用|"
    r"自.{0,24}(?:起施行|起实施)|决定[：:]|"
    r"仅适用|仅对|只征收|以上包括本数|以下不包括本数|"
    r"不承担|责令|处罚|吊销|适用本法|纳入|增加全国性法律|删去|增减|"
    r"公布|立法实施|停止征收|减半|折合|按照本表|即构成|"
    r"指大于|指小于|指等于"
)

DEFINITION_MARKER_RE = re.compile(
    r"是指|所称|系指|意为|包括|"
    r"以上包括本数|以下不包括本数|"
    r"指大于|指小于|指等于"
)

# Definition triggers used when building ``Definition`` objects in the
# extractor.  Kept separately from the region classifier so a paragraph can be
# both normative and definitional.
DEFINITION_TRIGGER_RE = DEFINITION_MARKER_RE

_IGNORED_TERMS = {"前款", "前条", "本条例", "本法", "该条", "上述", "本款", "本项"}
_TERM_ATOM = r"[^\s，。；：（）()《》“”\"']"
_TERM_ATOM_PH = r"[A-Za-z\u4e00-\u9fff0-9－\-]"


def is_definition_text(text: str) -> bool:
    return bool(DEFINITION_TRIGGER_RE.search(text))


def definition_term_v3(text: str) -> str:
    """Return the defined term for annex/table definitions (R7).

    Handles forms that the v3 extractor missed inside annexes and tables:

    * ``本表所称全年应纳税所得额是指……`` (no comma after ``所称``);
    * ``净吨位，是指……`` and ``(1)电网负荷，是指……`` (comma before ``是指``);
    * ``应税产品为矿产品的，包括……``;
    * ``pH值5－6指大于等于5……``;
    * ``“以上”包括本数，“以下”不包括本数``.
    """

    quoted = re.search(r"[“\"]([^”\"]+)[”\"]", text)
    if quoted and quoted.group(1).strip() not in _IGNORED_TERMS:
        return quoted.group(1).strip()

    match = re.search(rf"所称\s*({_TERM_ATOM}{{2,30}}?)\s*(?:是指|系指|，|,|包括)", text)
    if match and match.group(1).strip() not in _IGNORED_TERMS:
        return match.group(1).strip()

    match = re.search(rf"({_TERM_ATOM}{{2,30}}?)\s*[，,]?\s*(?:是指|系指)", text)
    if match and match.group(1).strip() not in _IGNORED_TERMS:
        return match.group(1).strip()

    match = re.search(
        rf"({_TERM_ATOM}{{2,20}}?)(?:为[^，。；]{{0,12}})?[，,]?\s*包括", text
    )
    if match and match.group(1).strip() not in _IGNORED_TERMS:
        return match.group(1).strip()

    match = re.search(rf"({_TERM_ATOM_PH}{{2,20}}?)\s*指(?:大于|小于|等于)", text)
    if match:
        return match.group(1).strip()

    if "以上包括本数" in text:
        return "以上"
    if "以下不包括本数" in text:
        return "以下"
    return ""
# Strong modal language means the paragraph is a norm even if it happens to
# contain ``包括`` (e.g. ``应当包括下列内容``).
STRONG_MODAL_RE = re.compile(r"应当|必须|不得|禁止|可以|有权|予以废止|予以保留|只征收|仅适用")

REPEAL_LEAD_RE = re.compile(r"予以废止|予以保留|已纳入本法|继续有效")
APPLY_LEAD_RE = re.compile(r"公布|实施|纳入|增加|删去|增减|适用")

# ---------------------------------------------------------------------------
# R4: row reconstruction
# ---------------------------------------------------------------------------

_NUMBER = r"\d+(?:[.．]\s?\d+)?"
_UNIT = (
    r"元|吨|千克|公斤|克|分贝|瓦|千瓦|兆瓦|立方米|升|头|羽|床|张|席|人|户|"
    r"台|套|艘|辆|架|座|条|只|粒|包|份|项|次|个|年|月|日|小时|分钟|%|％|倍"
)
_BARE_NUMBER_RE = re.compile(rf"^\s*{_NUMBER}\s*$")
_UNIT_RE = re.compile(rf"{_NUMBER}\s*(?:[％%]|{_UNIT})")
_RANGE_RE = re.compile(rf"{_NUMBER}\s*[－\-~至]\s*{_NUMBER}")


def is_terminal_cell(text: str) -> bool:
    """True when a cell looks like a terminal value (rate/amount/quantity)."""

    if _BARE_NUMBER_RE.match(text):
        return True
    if _RANGE_RE.search(text):
        return True
    if _UNIT_RE.search(text):
        return True
    return False


@dataclass
class Cell:
    paragraph: int
    text: str
    start: int
    end: int


@dataclass
class TableRow:
    kind: str
    region: str
    headers: list[str]
    cells: list[Cell]
    section: list[str] = field(default_factory=list)

    @property
    def paragraph(self) -> int:
        return min(cell.paragraph for cell in self.cells)

    @property
    def start(self) -> int:
        return min(cell.start for cell in self.cells)

    @property
    def end(self) -> int:
        return max(cell.end for cell in self.cells)

    def column_values(self) -> list[dict[str, str]]:
        values: list[dict[str, str]] = []
        for index, cell in enumerate(self.cells):
            name = self.headers[index] if index < len(self.headers) else f"列{index + 1}"
            values.append({"name": name, "value": cell.text})
        return values

    def action_text(self) -> str:
        return "；".join(cell.text for cell in self.cells if cell.text)

    def metadata(self) -> dict[str, Any]:
        return {
            "kind": self.kind,
            "region": self.region,
            "section": list(self.section),
            "columns": self.column_values(),
            "cells": [cell.text for cell in self.cells],
        }


class TableReconstructor:
    """Buffer table cells and emit rows once a terminal value is seen."""

    def __init__(self) -> None:
        self.kind = "generic"
        self.region = REGION_TABLE
        self.headers: list[str] = []
        self.header_open = True
        self.buffer: list[Cell] = []
        self.section: list[str] = []

    def start(self, region: str, headers: list[str] | None = None) -> None:
        self.region = region
        self.headers = list(headers or [])
        self.header_open = True
        self.buffer = []
        self.section = []
        self.kind = "generic"

    def reset(self) -> None:
        self.headers = []
        self.header_open = True
        self.buffer = []
        self.section = []
        self.kind = "generic"

    def configure(self, region: str, headers: list[str] | None = None) -> None:
        self.region = region
        self.headers = list(headers or [])
        self.header_open = True
        self.buffer = []
        self.section = []
        self.kind = "generic"

    def try_header(self, text: str) -> bool:
        if not self.header_open:
            return False
        compact = re.sub(r"\s+", "", text.strip())
        if HEADER_RE.match(compact):
            self.headers.append(text.strip())
            return True
        return False

    def is_note(self, text: str) -> bool:
        stripped = text.strip()
        if re.match(r"^[（(]?\s*注\s*(?:[：:0-9０-９]|$)", stripped):
            return True
        if stripped.startswith(("但", "除", "其中")):
            return True
        return bool(NOTE_MARKER_RE.search(stripped))

    def add_cell(self, cell: Cell) -> None:
        self.header_open = False
        self.buffer.append(cell)
        self._maybe_flush()

    def _column_count(self) -> int:
        joined = re.sub(r"\s+", "", "".join(self.headers))
        if "征税对象" in joined:
            self.kind = "resource_tax"
            return 3
        if "级数" in joined:
            self.kind = "individual_income_tax"
            return 3
        if "计税单位" in joined:
            self.kind = "environmental_tax"
            return 3
        if "污染当量值" in joined:
            self.kind = "pollution_equivalent"
            return 2
        if "判定项" in joined:
            self.kind = "accident_level"
            return 1
        if "备注" in joined and ("普通税率" in joined or "优惠税率" in joined):
            self.kind = "tonnage_tax"
            return 7
        if "备注" in joined:
            self.kind = "generic_notes"
            return 3
        if self.region == REGION_APPENDIX:
            self.kind = "appendix_composition"
            return 2
        self.kind = "generic"
        return 3

    def _maybe_flush(self) -> None:
        if not self.buffer:
            return
        if not is_terminal_cell(self.buffer[-1].text):
            return
        width = self._column_count()
        if width > 1 and len(self.buffer) < width:
            return
        self._flush_one(width)

    def _flush_one(self, width: int) -> None:
        if width <= 1:
            row_cells = [self.buffer[-1]]
            leftover = self.buffer[:-1]
        else:
            row_cells = self.buffer[-width:]
            leftover = self.buffer[:-width]
        if leftover:
            self.section = [cell.text for cell in leftover if cell.text]
        self.rows.append(TableRow(self.kind, self.region, list(self.headers), row_cells, list(self.section)))
        self.buffer = []

    rows: list[TableRow]

    def drain(self) -> list[TableRow]:
        emitted = list(self.rows)
        if self.buffer:
            self.rows = []
            width = self._column_count()
            # Incomplete trailing buffer: emit whatever remains as one row.
            row_cells = list(self.buffer[-width:]) if width > 1 else [self.buffer[-1]]
            self.rows.append(TableRow(self.kind, self.region, list(self.headers), row_cells, list(self.section)))
            self.buffer = []
            emitted.extend(self.rows)
        self.rows = []
        return emitted


# Attach the row buffer storage without a noisy __init__.
TableReconstructor.rows = []  # type: ignore[attr-defined]


# ---------------------------------------------------------------------------
# Per-paragraph events
# ---------------------------------------------------------------------------


@dataclass
class FragmentEvent:
    paragraph: int
    text: str
    start: int
    end: int
    action: str
    region: str
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "paragraph": self.paragraph,
            "start": self.start,
            "end": self.end,
            "quote": self.text,
            "action": self.action,
            "region": self.region,
            "reason": self.reason,
        }


@dataclass
class ScanResult:
    events: list[FragmentEvent] = field(default_factory=list)
    rows: list[TableRow] = field(default_factory=list)

    def counts(self) -> dict[str, int]:
        counts = {
            "restore_normative": 0,
            "restore_definition": 0,
            "continue_isolate": 0,
            "evidence_only": 0,
        }
        for event in self.events:
            if event.action == NORMATIVE:
                counts["restore_normative"] += 1
            elif event.action == DEFINITION:
                counts["restore_definition"] += 1
            elif event.action == EVIDENCE:
                counts["evidence_only"] += 1
            elif event.action == STRUCTURAL:
                counts["continue_isolate"] += 1
            elif event.action == CELL:
                # Cells are restored once their row is rebuilt.
                counts["restore_normative"] += 1
        return counts


class RegionScanner:
    """Stateful, per-article scanner turning paragraphs into region events."""

    def __init__(self) -> None:
        self.mode = REGION_MAIN
        self.list_mode: str | None = None
        self.table = TableReconstructor()
        self.table.rows = []

    # -- helpers ---------------------------------------------------------
    @staticmethod
    def _next_non_empty(paragraphs: list[tuple[int, str, int]], position: int) -> str:
        for _, text, _ in paragraphs[position + 1:]:
            if text.strip():
                return text.strip()
        return ""

    @staticmethod
    def _in_vertical_run(paragraphs: list[tuple[int, str, int]], position: int, stripped: str) -> bool:
        """A lone CJK character is a split label only inside a run of them.

        ``煤``/``钨``/``磷`` are legitimate one-character tax items; the labels
        in the accident table are split into ``特/别/重/大/事/故`` runs.
        """

        if not VERTICAL_CHAR_RE.match(stripped):
            return False
        for direction in (-1, 1):
            index = position + direction
            while 0 <= index < len(paragraphs):
                neighbour = paragraphs[index][1].strip()
                if not neighbour:
                    index += direction
                    continue
                if VERTICAL_CHAR_RE.match(neighbour):
                    return True
                break
        return False

    def _flush_table(self) -> None:
        if self.table.rows or self.table.buffer:
            self.rows.extend(self.table.drain())
        self.table.reset()

    def _drain_rows(self) -> None:
        """Emit pending rows but keep the current header/column context."""

        if self.table.rows or self.table.buffer:
            self.rows.extend(self.table.drain())

    def scan(self, paragraphs: Iterable[tuple[int, str, int]]) -> ScanResult:
        rows: list[tuple[int, str, int]] = list(paragraphs)
        self.rows: list[TableRow] = []
        events: list[FragmentEvent] = []

        for position, (index, text, start) in enumerate(rows):
            stripped = text.strip()
            event = self._classify(position, rows, index, text, start, stripped)
            events.append(event)

        self._flush_table()
        emitted_rows = list(self.rows)
        self.rows = []
        return ScanResult(events=events, rows=emitted_rows)

    # -- classification --------------------------------------------------
    def _classify(
        self,
        position: int,
        paragraphs: list[tuple[int, str, int]],
        index: int,
        text: str,
        start: int,
        stripped: str,
    ) -> FragmentEvent:
        end = start + len(text)

        def event(action: str, region: str, reason: str) -> FragmentEvent:
            return FragmentEvent(index, text, start, end, action, region, reason)

        # A continuation marker keeps the current table state (same headers and
        # row width); only the marker itself is structural noise.
        if CONTINUED_RE.match(stripped):
            region = self.mode if self.mode != REGION_MAIN else REGION_TABLE
            return event(STRUCTURAL, region, "continued_table")

        # R1: an appendix marker closes any open table; it is a whole line.
        if APPENDIX_TITLE_RE.match(stripped):
            self._flush_table()
            self.mode = REGION_APPENDIX
            self.list_mode = None
            self.table.configure(REGION_APPENDIX)
            self.table.rows = []
            nxt = self._next_non_empty(paragraphs, position)
            if nxt and REPEAL_LEAD_RE.search(nxt):
                # In the criminal-law appendices the marker is the only handle
                # on the repeal scope, so it is retained as evidence.
                return event(EVIDENCE, REGION_APPENDIX, "appendix_scope_marker")
            return event(STRUCTURAL, REGION_APPENDIX, "appendix_marker")

        # R1/R4: a whole-line table title opens/resets a table.
        if TABLE_TITLE_RE.match(stripped):
            self._flush_table()
            self.mode = REGION_TABLE
            self.list_mode = None
            self.table.configure(REGION_TABLE)
            self.table.rows = []
            return event(STRUCTURAL, REGION_TABLE, "table_title")

        # R8: a character alone on a line is only a vertical label when its
        # neighbours are also single characters (``特/别/重/大/事/故``).
        if self._in_vertical_run(paragraphs, position, stripped):
            return event(STRUCTURAL, self.mode, "vertical_label")

        if self.mode == REGION_TABLE:
            return self._classify_table(index, text, start, end, stripped, event)
        if self.mode == REGION_APPENDIX:
            return self._classify_appendix(index, text, start, end, stripped, event)

        # R2: main body.  Nothing here is skipped; the old ``税目.*税率`` /
        # ``表[数字]`` triggers are gone, so company-law and basic-law provisions
        # stay in main.
        return event(MAIN, REGION_MAIN, "main")

    def _classify_table(self, index, text, start, end, stripped, event) -> FragmentEvent:
        if DECISION_TITLE_RE.match(stripped) or stripped.endswith("修正案") or DATE_LINE_RE.match(stripped):
            # A later decision/amendment lives in the annex, not in the table.
            self._flush_table()
            self.mode = REGION_APPENDIX
            self.table.configure(REGION_APPENDIX)
            reason = "decision_date" if DATE_LINE_RE.match(stripped) else "decision_title"
            return event(EVIDENCE, REGION_APPENDIX, reason)
        if "含义" in stripped and stripped.endswith("："):
            # ``3．本表下列用语的含义：`` heads a list of definitions.
            self._drain_rows()
            return event(STRUCTURAL, REGION_TABLE, "table_subheading")
        if TABLE_TITLE_RE.match(stripped):
            # A nested table title (e.g. the second IIT rate table).
            self._flush_table()
            self.table.configure(REGION_TABLE)
            return event(STRUCTURAL, REGION_TABLE, "table_title")
        if SUBHEADING_RE.match(stripped) and re.search(
            r"当量值|污染物|矿产|类$|项$", stripped
        ):
            self._flush_table()
            self.table.configure(REGION_TABLE)
            return event(STRUCTURAL, REGION_TABLE, "table_section_heading")
        if self.table.try_header(stripped):
            return event(STRUCTURAL, REGION_TABLE, "table_header")
        self.table.header_open = False
        if self.table.is_note(stripped):
            headers = list(self.table.headers)
            self._drain_rows()
            self.table.configure(REGION_TABLE, headers)
            action = DEFINITION if self._is_definition(stripped) else NORMATIVE
            return event(action, REGION_TABLE, "table_note")
        if "。" in stripped:
            headers = list(self.table.headers)
            self._drain_rows()
            self.table.configure(REGION_TABLE, headers)
            return event(NORMATIVE, REGION_TABLE, "table_prose")
        self.table.add_cell(Cell(index, text, start, end))
        return event(CELL, REGION_TABLE, "table_cell")

    def _classify_appendix(self, index, text, start, end, stripped, event) -> FragmentEvent:
        if CONTINUED_RE.match(stripped):
            return event(STRUCTURAL, REGION_APPENDIX, "continued_table")
        if DECISION_TITLE_RE.match(stripped) or stripped.endswith("修正案"):
            return event(EVIDENCE, REGION_APPENDIX, "decision_title")
        if DATE_LINE_RE.match(stripped):
            return event(EVIDENCE, REGION_APPENDIX, "decision_date")
        if PATTERN_CAPTION_RE.match(stripped):
            return event(STRUCTURAL, REGION_APPENDIX, "pattern_caption")
        if TABLE_TITLE_RE.match(stripped):
            self._flush_table()
            self.mode = REGION_TABLE
            self.table.configure(REGION_TABLE)
            return event(STRUCTURAL, REGION_TABLE, "table_title")
        if self.list_mode == "evidence" and LIST_ITEM_RE.match(stripped):
            return event(EVIDENCE, REGION_APPENDIX, "evidence_member")
        if self._is_heading(stripped):
            if re.search(r"禁止|特别许可|许可证", stripped):
                self.list_mode = "normative"
            self._flush_table()
            self.table.configure(REGION_APPENDIX)
            return event(STRUCTURAL, REGION_APPENDIX, "appendix_heading")
        if self.table.is_note(stripped) or "。" in stripped or DEFINITION_MARKER_RE.search(stripped):
            self._update_list_mode(stripped)
            self._flush_table()
            self.table.configure(REGION_APPENDIX)
            action = DEFINITION if self._is_definition(stripped) else NORMATIVE
            return event(action, REGION_APPENDIX, "appendix_normative")
        if LIST_ITEM_RE.match(stripped):
            self._update_list_mode(stripped)
            return event(NORMATIVE, REGION_APPENDIX, "appendix_list_item")
        # R4: composition tables embedded in annexes (committee membership etc.).
        self.table.add_cell(Cell(index, text, start, end))
        return event(CELL, REGION_APPENDIX, "appendix_cell")

    # -- predicates ------------------------------------------------------
    @staticmethod
    def _is_definition(text: str) -> bool:
        if not DEFINITION_MARKER_RE.search(text):
            return False
        if STRONG_MODAL_RE.search(text):
            return False
        return True

    @staticmethod
    def _is_heading(text: str) -> bool:
        if "。" in text or len(text) > 60:
            return False
        if "《" in text:
            # A listed instrument such as ``三、《...》附：...`` is content, not
            # a heading, even though it ends in a heading-like word.
            return False
        return bool(HEADING_SUFFIX_RE.search(text))

    def _update_list_mode(self, text: str) -> None:
        if REPEAL_LEAD_RE.search(text):
            self.list_mode = "evidence"
        elif APPLY_LEAD_RE.search(text) and self.list_mode != "evidence":
            self.list_mode = "normative"


def scan_article(paragraphs: Iterable[tuple[int, str, int]]) -> ScanResult:
    """Convenience wrapper for tests and callers scanning one article."""

    return RegionScanner().scan(paragraphs)
