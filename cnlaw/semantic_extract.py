"""Span-aware normative extractor v2.

Key differences from v1:
* exact source spans and paragraph/item context;
* no hard truncation;
* explicit inheritance of actor, conditions and stage;
* exceptions are attached to the rule they qualify;
* definitions are scoped and dependencies are typed;
* duplicate identity includes the source span.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path

from .model import Document
from .semantic_model import (
    Applicability,
    Condition,
    Definition,
    Modality,
    NormInstance,
    NormTemplate,
    SemanticInventory,
    SourceSpan,
)

CLAUSE_RE = re.compile(r"[^。；;]+[。；;]?")
PARAGRAPH_RE = re.compile(r"[^\n]+")
ITEM_RE = re.compile(r"^\s*[（(]?([一二三四五六七八九十百零〇两0-9]+)[）)]\s*")
ACTOR_RE = re.compile(
    r"(全国人民代表大会常务委员会|全国人民代表大会|地方各级人民代表大会常务委员会|"
    r"省、自治区、直辖市人民政府|县级以上地方人民政府|地方各级人民政府|国务院部门|国务院|"
    r"行政机关|实施机关|制定机关|主管机关|有关机关|被请求机关|司法机关|财政部门|银行|"
    r"人民法院|人民检察院|公安机关|监察机关|立法机关|执法部门|执法人员|登记机构|"
    r"扣缴义务人|纳税人|用人单位|劳动者|乡村医生|消费者|经营者|生产者|进口者|出口者|受害人|权利人|"
    r"义务人|监护人|当事人|相对人|公民|法人|组织|个人|企业|公司|事业单位|社会团体|"
    r"学会|协会|政府|部门|国家|机构|人员|法律|行政法规|地方性法规|部门规章|地方政府规章|"
    r"其他规范性文件|投保人|保险人|被保险人|受益人|保险代理人|保险经纪人)"
)
MODAL_PATTERNS = [
    (Modality.PROHIBITION, re.compile(r"不得|禁止|严禁|不准|不应|不可")),
    (Modality.DUTY, re.compile(r"应当|必须|须|需要|应依法")),
    (Modality.PERMISSION, re.compile(r"可以|允许|可得")),
    (Modality.RIGHT, re.compile(r"有权")),
]
DEFINITION_RE = re.compile(r"是指|所称|包括|系指|意为")
PENALTY_RE = re.compile(r"处[^。；;]{0,50}(?:罚款|拘留|没收|警告)|罚款|没收|行政拘留")
LIABILITY_RE = re.compile(r"赔偿|处分|追究|责令改正|承担(?:民事|刑事|行政)?责任")
PROCEDURE_RE = re.compile(r"依照|按照|适用|报送|审批|登记|备案|送达|听证|复审|复核|决定|评估")
PURPOSE_RE = re.compile(r"为了|旨在")
EXCEPTION_RE = re.compile(r"除外|但是|但书|另有规定|法律另有|行政法规另有|规章另有")
CONDITION_MARKERS = re.compile(
    r"的|时|后|前|如|若|在|情况|情形|条件|未经|经|限制|期满|逾期|涉嫌|构成|依法|违反|"
    r"需要|有下列|下列|无法|不能|不足|超过|未满|尚未|已满|协商一致|双方|共同"
)
STAGE_PATTERNS = [
    ("investigation", re.compile(r"调查|检查|取证|立案")),
    ("pre_decision", re.compile(r"决定前|拟作出|告知|陈述|申辩|听证")),
    ("decision", re.compile(r"作出.*决定|决定书|裁定|判决")),
    ("service", re.compile(r"送达|交付|通知")),
    ("execution", re.compile(r"执行|缴纳|罚款|没收|强制|履行")),
    ("review", re.compile(r"复议|诉讼|再审|复核")),
]
TIME_RE = re.compile(r"\d+(?:\.\d+)?(?:个)?(?:年|月|日|工作日|小时)|[一二三四五六七八九十百千零〇两0-9]+(?:个)?(?:年|月|日|工作日|小时)")
AMOUNT_RE = re.compile(r"\d+(?:\.\d+)?(?:万|亿)?元|\d+(?:\.\d+)?%")
OPEN_CONCEPT_RE = re.compile(
    r"重大|严重|合理|适当|必要|及时|定期|较大|轻微|情节|损害|损失|公共利益|公共安全|国家安全|"
    r"社会影响|特殊|急需|迫切|困难|明显|公平|公正|公开|比例|相当|显著|恶劣|谨慎|妥善"
)


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def split_paragraphs(text: str) -> list[tuple[int, str, int]]:
    rows = []
    for index, match in enumerate(PARAGRAPH_RE.finditer(text)):
        value = match.group(0)
        if value.strip():
            rows.append((index, value, match.start()))
    return rows


def split_clauses(text: str, base: int) -> list[tuple[str, int, int]]:
    rows = []
    for match in CLAUSE_RE.finditer(text):
        value = match.group(0)
        if value.strip():
            rows.append((value, base + match.start(), base + match.end()))
    return rows


def item_label(paragraph: str) -> str:
    match = ITEM_RE.match(paragraph)
    return match.group(1) if match else ""


def paragraph_region(paragraph: str, current: str) -> str:
    stripped = paragraph.strip()
    if re.match(r"^(?:附件|附表|附录)\s*[一二三四五六七八九十百0-9]*", stripped):
        return "appendix"
    if re.search(r"税目.*税率|征税对象.*计税依据|证书名称|许可证名称|申请表名称|判定项|事故等级|表[一二三四五六七八九十0-9]", stripped):
        return "table"
    return current


def is_meaningful_action(action: str) -> bool:
    value = re.sub(r"[\s，,。；;：:（）()“”‘’]", "", action)
    if len(value) < 2:
        return False
    if value in {"根据", "按照", "依照", "适用", "执行", "转让", "人", "人员", "机关", "部门", "政府", "国家", "法律", "法规", "规定", "下列", "以上", "以下", "不得超过", "但是", "除外", "的", "是单数"}:
        return False
    if re.match(r"^[一二三四五六七八九十百零〇两0-9]+", value) and len(value) < 8:
        return False
    if value.endswith("的") and len(value) < 8:
        return False
    return True


def detect_stage(text: str, inherited: str = "general") -> str:
    for stage, pattern in STAGE_PATTERNS:
        if pattern.search(text):
            return stage
    return inherited


def detect_time_scope(text: str) -> str:
    values = TIME_RE.findall(text)
    return "|".join(dict.fromkeys(values))


def detect_exception(text: str) -> str:
    match = EXCEPTION_RE.search(text)
    return text[match.start():].strip(" ，,：:；;。") if match else ""


def condition_from_prefix(prefix: str) -> str:
    prefix = prefix.strip(" ，,：:；;。")
    if prefix and CONDITION_MARKERS.search(prefix):
        return prefix
    return ""


def normalise_action(text: str) -> str:
    text = re.sub(r"^(?:前款|前两款|上述|本条|本法|其|该)", "", text.strip())
    text = re.sub(r"[\s，,。；;：:（）()“”‘’]", "", text)
    return text


def actor_from_clause(clause: str, inherited: str) -> tuple[str, bool]:
    match = ACTOR_RE.search(clause)
    if match:
        return match.group(1), True
    return inherited or "未标明", False


def modality_segments(clause: str, inherited_actor: str) -> list[tuple[Modality, str, str]]:
    matches: list[tuple[int, Modality, re.Match]] = []
    for modality, pattern in MODAL_PATTERNS:
        for match in pattern.finditer(clause):
            matches.append((match.start(), modality, match))
    matches = [
        row for row in matches
        if not (row[1] == Modality.PROHIBITION and "是否属于" in clause[max(0, row[0] - 6):row[0]])
    ]
    matches.sort(key=lambda row: row[0])
    if not matches:
        actor, _ = actor_from_clause(clause, inherited_actor)
        if DEFINITION_RE.search(clause):
            return [(Modality.DEFINITION, clause, actor)]
        if PENALTY_RE.search(clause):
            return [(Modality.PENALTY, clause, actor)]
        if LIABILITY_RE.search(clause):
            return [(Modality.LIABILITY, clause, actor)]
        if PROCEDURE_RE.search(clause):
            return [(Modality.PROCEDURE, clause, actor)]
        if PURPOSE_RE.search(clause):
            return [(Modality.PURPOSE, clause, actor)]
        return [(Modality.OTHER, clause, actor)]

    segments: list[tuple[Modality, str, str]] = []
    for index, (_, modality, match) in enumerate(matches):
        end = matches[index + 1][0] if index + 1 < len(matches) else len(clause)
        action = clause[match.end():end].strip(" ，,：:；;。")
        actor_matches = list(ACTOR_RE.finditer(clause[:match.start()]))
        actor = actor_matches[-1].group(1) if actor_matches else inherited_actor
        if action and is_meaningful_action(action):
            segments.append((modality, action, actor))
    return segments or [(Modality.OTHER, clause, inherited_actor)]


def definition_term(text: str) -> str:
    ignored = {"前款", "前条", "本条例", "本法", "该条", "上述", "本款", "本项"}
    quoted = re.search(r"[“\"]([^”\"]+)[”\"]", text)
    if quoted and quoted.group(1).strip() not in ignored:
        return quoted.group(1).strip()
    match = re.search(r"所称\s*([\u4e00-\u9fffA-Za-z0-9]{2,30})", text)
    if match and match.group(1).strip() not in ignored:
        return match.group(1).strip()
    match = re.search(r"([\u4e00-\u9fffA-Za-z0-9]{2,30})(?:是指|系指)", text)
    if match and match.group(1).strip() not in ignored:
        return match.group(1).strip()
    return ""


def build_definitions(spans: list[tuple[SourceSpan, str]]) -> list[Definition]:
    definitions: list[Definition] = []
    for span, text in spans:
        if not DEFINITION_RE.search(text):
            continue
        term = definition_term(text)
        if not term:
            continue
        scope = f"{span.document}#{span.article}{span.suffix}/p{span.paragraph}/{span.item or 'root'}"
        definitions.append(Definition(term=term, scope=scope, text=text, span=span))

    by_term: dict[str, list[Definition]] = {}
    for definition in definitions:
        by_term.setdefault(definition.term, []).append(definition)

    for definition in definitions:
        for term, candidates in by_term.items():
            if term == definition.term or term not in definition.text:
                continue
            quoted = bool(re.search(rf"[“\"]{re.escape(term)}[”\"]", definition.text))
            definitional = bool(re.search(rf"{re.escape(term)}\s*(?:是指|所称|系指)", definition.text))
            kind = "definition" if quoted or definitional else "reference"
            definition.dependencies.append({
                "target": term,
                "kind": kind,
                "target_scopes": sorted({c.scope for c in candidates}),
            })
    return definitions


def extract_document(document: Document) -> dict[str, Any]:
    norms: list[NormInstance] = []
    all_spans: list[tuple[SourceSpan, str]] = []
    skipped_fragments: list[dict] = []
    seen_norm_keys: set[tuple] = set()

    for article in document.articles:
        current_actor = "未标明"
        current_conditions: list[str] = []
        current_stage = "general"
        pending_condition = ""
        previous_norm_id = ""
        current_region = "main"

        for paragraph_index, paragraph, paragraph_offset in split_paragraphs(article.text):
            item = item_label(paragraph)
            current_region = paragraph_region(paragraph, current_region)
            if current_region != "main":
                skipped_fragments.append({
                    "document": document.id,
                    "article": article.number,
                    "suffix": article.suffix,
                    "paragraph": paragraph_index,
                    "start": paragraph_offset,
                    "end": paragraph_offset + len(paragraph),
                    "quote": paragraph,
                    "region": current_region,
                    "reason": "appendix_or_table_fragment",
                })
                continue
            if item and pending_condition:
                current_conditions = [pending_condition]

            for clause, start, end in split_clauses(paragraph, paragraph_offset):
                span = SourceSpan(
                    document=document.id,
                    article=article.number,
                    suffix=article.suffix,
                    paragraph=paragraph_index,
                    item=item,
                    start=start,
                    end=end,
                    quote=clause,
                    region=current_region,
                )
                all_spans.append((span, clause))
                inherited: list[str] = []
                if re.match(r"^(?:前款|前两款|上述)", clause.strip()):
                    inherited.append(previous_norm_id)

                modal_positions = [m.start() for _, pattern in MODAL_PATTERNS for m in pattern.finditer(clause)]
                prefix = clause[:min(modal_positions)] if modal_positions else clause
                prefix_condition = condition_from_prefix(prefix)
                if prefix_condition:
                    current_conditions = [prefix_condition]
                if "有下列情形之一" in clause or "下列情形之一" in clause:
                    pending_condition = "有下列情形之一"
                    current_conditions = [pending_condition]
                elif "下列" in clause:
                    pending_condition = "下列"
                    current_conditions = [pending_condition]

                stage = detect_stage(clause, current_stage)
                current_stage = stage
                exception = detect_exception(clause)
                time_scope = detect_time_scope(clause)

                for modality, action, actor in modality_segments(clause, current_actor):
                    current_actor = actor
                    if actor == "未标明" and previous_norm_id:
                        inherited.append(previous_norm_id)
                    conditions = [Condition(text=value, polarity="positive", scope=span.key()) for value in current_conditions]
                    exceptions = [Condition(text=exception, polarity="exception", scope=span.key())] if exception else []
                    condition_signature = "|".join(sorted(c.key() for c in conditions))
                    exception_signature = "|".join(sorted(c.key() for c in exceptions))
                    template_id = (
                        f"tpl:{document.id}:{modality.value}:{actor}:{stage}:"
                        f"{condition_signature}:{exception_signature}:{normalise_action(action)}"
                    )
                    template = NormTemplate(
                        id=template_id,
                        modality=modality,
                        actor_role=actor,
                        action_key=normalise_action(action),
                        action_text=action,
                        consequence=clause.strip(" ，,：:；;。") if modality in {Modality.PENALTY, Modality.LIABILITY, Modality.EFFECT} else "",
                        stage=stage,
                        priority="exception" if exception else "",
                    )
                    dedup_key = (
                        span.key(), modality.value, actor, stage,
                        condition_signature, exception_signature, normalise_action(action),
                    )
                    if dedup_key in seen_norm_keys:
                        continue
                    seen_norm_keys.add(dedup_key)
                    norm_id = f"{document.id}-a{article.number}{article.suffix}-p{paragraph_index}-{item or 'root'}-{len(norms) + 1}"
                    norms.append(NormInstance(
                        id=norm_id,
                        template=template,
                        span=span,
                        applicability=Applicability(
                            actor_role=actor,
                            stage=stage,
                            conditions=tuple(conditions),
                            exceptions=tuple(exceptions),
                            time_scope=time_scope,
                            priority="exception" if exception else "",
                        ),
                        quote_sha256=sha256(clause),
                        inherited_from=inherited,
                    ))
                    previous_norm_id = norm_id

    definitions = build_definitions(all_spans)
    return {
        "document": document.id,
        "title": document.title,
        "version": document.version,
        "article_count": len(document.articles),
        "norms": [norm.to_dict() for norm in norms],
        "definitions": [definition.to_dict() for definition in definitions],
        "skipped_fragments": skipped_fragments,
    }


def build_inventory(normalized_dir: Path) -> SemanticInventory:
    documents = []
    for path in sorted(normalized_dir.glob("*.json")):
        document = Document.from_dict(json.loads(path.read_text(encoding="utf-8")))
        print(f"semantic extract: {document.id} ({len(document.articles)} articles)", flush=True)
        documents.append(extract_document(document))
    return SemanticInventory(schema_version=3, documents=documents)
