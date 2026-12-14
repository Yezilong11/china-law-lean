"""Span-aware normative extractor v3.

Key differences from v2:
* grammatical subject resolution instead of "last actor mentioned";
* compound review organs (专门委员会 / 备案审查工作机构 / 主管部门及其工作人员)
  are recognised as a single subject phrase;
* multi-actor clauses still split per comma-delimited subject;
* the record-review (备案审查) stage is distinguished from general execution;
* "根据需要" is a condition, never a duty modality;
* liability rules carry the triggering unlawful act, the harm/causation and the
  responsible party, so a bare "承担赔偿责任" can never be a rule identity.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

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
from .semantic_regions import (
    CELL as REGION_CELL,
    DEFINITION as REGION_DEFINITION,
    EVIDENCE as REGION_EVIDENCE,
    MAIN as REGION_MAIN,
    NORMATIVE as REGION_NORMATIVE,
    STRUCTURAL as REGION_STRUCTURAL,
    RegionScanner,
    definition_term_v3,
    is_definition_text,
)

CLAUSE_RE = re.compile(r"[^。；;]+[。；;]?")
PARAGRAPH_RE = re.compile(r"[^\n]+")
ITEM_RE = re.compile(r"^\s*[（(]?([一二三四五六七八九十百零〇两0-9]+)[）)]\s*")
ARTICLE_LABEL_RE = re.compile(
    r"^第[一二三四五六七八九十百千零〇两0-9]+条(?:之[一二三四五六七八九十百千零〇两0-9]+)?[\s　]*"
)
ACTOR_RE = re.compile(
    r"(全国人民代表大会专门委员会|全国人民代表大会常务委员会|常务委员会工作机构|"
    r"国务院备案审查工作机构|备案审查工作机构|其他接受备案的机关|接受备案的机关|备案审查机关|"
    r"劳动行政部门和其他有关主管部门及其工作人员|其他有关主管部门及其工作人员|"
    r"劳动行政部门|专门委员会|工作机构|有过错的一方|该单位或者其出资人|出资人|工作人员|"
    r"全国人民代表大会常务委员会|全国人民代表大会|地方各级人民代表大会常务委员会|"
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
    (Modality.DUTY, re.compile(r"应当|必须|须|应依法")),
    (Modality.PERMISSION, re.compile(r"可以|允许|可得")),
    (Modality.RIGHT, re.compile(r"有权")),
]
DEFINITION_RE = re.compile(r"是指|所称|包括|系指|意为")
PENALTY_RE = re.compile(r"处[^。；;]{0,50}(?:罚款|拘留|没收|警告)|罚款|没收|行政拘留")
LIABILITY_RE = re.compile(r"赔偿|处分|追究|责令改正|承担(?:民事|刑事|行政)?责任")
PROCEDURE_RE = re.compile(r"责令|依照|按照|适用|报送|审批|登记|备案|送达|听证|复审|复核|决定|评估")
PURPOSE_RE = re.compile(r"为了|旨在")
EXCEPTION_RE = re.compile(r"除外|但是|但书|另有规定|法律另有|行政法规另有|规章另有")
CONDITION_MARKERS = re.compile(
    r"的|时|后|前|如|若|在|情况|情形|条件|未经|经|限制|期满|逾期|涉嫌|构成|依法|违反|"
    r"需要|有下列|下列|无法|不能|不足|超过|未满|尚未|已满|协商一致|双方|共同"
)
STAGE_PATTERNS = [
    ("record_review", re.compile(r"备案审查|主动审查|专项审查")),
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
SUBJECT_CONNECTOR_RE = re.compile(r"(?:及其|以及|或者|、|和|与|及|或)")
SUBJECT_LEAD_TRIM_RE = re.compile(r"^(?:并|也|又|则|均|仍|还|但|而)+")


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


def strip_article_label(text: str) -> str:
    return ARTICLE_LABEL_RE.sub("", text, count=1)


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


def leading_subject(text: str) -> str:
    """Return the compound actor phrase that begins ``text`` or "".

    A subject phrase may conjoin several organs/roles (e.g.
    ``全国人民代表大会专门委员会、常务委员会工作机构`` or
    ``劳动行政部门和其他有关主管部门及其工作人员``).
    """

    value = strip_article_label(text).lstrip()
    value = SUBJECT_LEAD_TRIM_RE.sub("", value)
    first = ACTOR_RE.match(value)
    if not first:
        return ""
    end = first.end()
    while True:
        connector = SUBJECT_CONNECTOR_RE.match(value, end)
        if not connector:
            break
        position = connector.end()
        if value[position:position + 1] == "其":
            position += 1
        nxt = ACTOR_RE.match(value, position)
        if not nxt:
            break
        end = nxt.end()
    return value[:end].strip()


def _modality_matches(text: str) -> list[tuple[int, Modality, re.Match]]:
    matches: list[tuple[int, Modality, re.Match]] = []
    for modality, pattern in MODAL_PATTERNS:
        for match in pattern.finditer(text):
            matches.append((match.start(), modality, match))
    matches = [
        row for row in matches
        if not (row[1] == Modality.PROHIBITION and "是否属于" in text[max(0, row[0] - 6):row[0]])
    ]
    matches.sort(key=lambda row: row[0])
    return matches


def _comma_spans(clause: str) -> list[tuple[int, int]]:
    spans = [(match.start(), match.end()) for match in re.finditer(r"[^，]+", clause)]
    return spans or [(0, len(clause))]


def _classify_without_modal(clause: str) -> Modality:
    if DEFINITION_RE.search(clause):
        return Modality.DEFINITION
    if PENALTY_RE.search(clause):
        return Modality.PENALTY
    if PROCEDURE_RE.search(clause):
        return Modality.PROCEDURE
    if LIABILITY_RE.search(clause):
        return Modality.LIABILITY
    if PURPOSE_RE.search(clause):
        return Modality.PURPOSE
    return Modality.OTHER


def actor_from_clause(clause: str, inherited: str) -> tuple[str, bool]:
    match = ACTOR_RE.search(clause)
    if match:
        return match.group(1), True
    return inherited or "未标明", False


def analyze_clause(clause: str, inherited_actor: str) -> dict[str, Any]:
    """Resolve modality segments, subjects and antecedent segments for a clause."""

    clausesubject = leading_subject(clause) or inherited_actor
    spans = _comma_spans(clause)
    seg_texts = [clause[start:end] for start, end in spans]
    matches = _modality_matches(clause)

    if not matches:
        actor, _ = actor_from_clause(clause, inherited_actor)
        modality = _classify_without_modal(clause)
        return {
            "clause_subject": clausesubject,
            "has_modality": False,
            "segments": [clause],
            "units": [{
                "modality": modality,
                "action": clause,
                "actor": actor,
                "seg_index": 0,
                "prior_segments": [],
                "segment": clause,
            }],
            "final_subject": actor if actor != "未标明" else inherited_actor,
        }

    introducers: list[tuple[int, str]] = []
    for index, (start, _) in enumerate(spans):
        subject = leading_subject(seg_texts[index])
        if subject and _modality_matches(seg_texts[index]):
            introducers.append((start, subject))

    clause_leading = leading_subject(clause)

    def governing_subject(position: int) -> tuple[str, bool]:
        chosen = [(start, subject) for start, subject in introducers if start <= position]
        if chosen:
            return chosen[-1][1], True
        return clausesubject, bool(clause_leading)

    def segment_index(position: int) -> int:
        for index, (start, end) in enumerate(spans):
            if start <= position < end:
                return index
        return len(spans) - 1

    units: list[dict[str, Any]] = []
    for index, (position, modality, match) in enumerate(matches):
        end = matches[index + 1][0] if index + 1 < len(matches) else len(clause)
        action = clause[match.end():end].strip(" ，,：:；;。")
        action = action.rstrip("并").strip(" ，,：:；;。")
        if not action or not is_meaningful_action(action):
            continue
        seg_index = segment_index(position)
        prior = [seg_texts[j] for j in range(seg_index)]
        actor, resolved = governing_subject(position)
        preceding_actors = list(ACTOR_RE.finditer(clause[:position]))
        fallback = preceding_actors[-1].group(1) if preceding_actors else ""
        units.append({
            "modality": modality,
            "action": action,
            "actor": actor,
            "resolved": resolved,
            "fallback_actor": fallback,
            "seg_index": seg_index,
            "prior_segments": prior,
            "segment": seg_texts[seg_index],
        })

    if not units:
        actor, _ = actor_from_clause(clause, inherited_actor)
        units = [{
            "modality": _classify_without_modal(clause),
            "action": clause,
            "actor": actor,
            "seg_index": 0,
            "prior_segments": [],
            "segment": clause,
        }]

    return {
        "clause_subject": clausesubject,
        "has_modality": True,
        "segments": seg_texts,
        "units": units,
        "final_subject": units[-1]["actor"],
    }


def modality_segments(clause: str, inherited_actor: str) -> list[tuple[Modality, str, str]]:
    analysis = analyze_clause(clause, inherited_actor)
    return [(unit["modality"], unit["action"], unit["actor"]) for unit in analysis["units"]]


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
    candidates: list[tuple[Definition, bool]] = []
    for span, text in spans:
        if not is_definition_text(text):
            continue
        term = definition_term_v3(text) or definition_term(text)
        if not term:
            continue
        scope = f"{span.document}#{span.article}{span.suffix}/p{span.paragraph}/{span.item or 'root'}"
        bare_include = "包括" in text and not re.search(
            r"所称|是指|系指|意为|以上包括本数|以下不包括本数|指大于|指小于|指等于",
            text,
        )
        candidates.append((Definition(term=term, scope=scope, text=text, span=span), bare_include))

    strong_keys = {(definition.term, definition.scope) for definition, bare in candidates if not bare}
    definitions = [
        definition for definition, bare in candidates
        if not bare or (definition.term, definition.scope) not in strong_keys
    ]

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


def _unique_conditions(texts: list[str], scope: str) -> list[Condition]:
    seen: set[str] = set()
    conditions: list[Condition] = []
    for text in texts:
        cleaned = strip_article_label(text).strip(" ，,：:；;。")
        if not cleaned or cleaned in seen:
            continue
        seen.add(cleaned)
        conditions.append(Condition(text=cleaned, polarity="positive", scope=scope))
    return conditions


def _augment_liability_with_items(norms: list[NormInstance], article_items: list[str]) -> None:
    if not article_items:
        return
    for norm in norms:
        if "赔偿" not in norm.template.action_key and "赔偿" not in norm.template.consequence:
            continue
        text = " ".join(condition.text for condition in norm.applicability.conditions)
        if "有下列情形之一" not in text:
            continue
        existing = {condition.text for condition in norm.applicability.conditions}
        extra = [
            Condition(text=item.strip(" ，,：:；;。"), polarity="positive", scope=norm.span.key())
            for item in article_items
            if item.strip(" ，,：:；;。") not in existing
        ]
        if not extra:
            continue
        app = norm.applicability
        norm.applicability = Applicability(
            actor_role=app.actor_role,
            stage=app.stage,
            conditions=app.conditions + tuple(extra),
            exceptions=app.exceptions,
            time_scope=app.time_scope,
            priority=app.priority,
        )


def extract_document(document: Document) -> dict[str, Any]:
    norms: list[NormInstance] = []
    all_spans: list[tuple[SourceSpan, str]] = []
    skipped_fragments: list[dict] = []
    evidence: list[dict] = []
    seen_norm_keys: set[tuple] = set()

    for article in document.articles:
        current_actor = "未标明"
        current_conditions: list[str] = []
        current_stage = "general"
        pending_condition = ""
        previous_norm_id = ""
        current_region = "main"
        paragraph_antecedent: list[str] = []
        article_item_texts = [
            para.strip()
            for _, para, _ in split_paragraphs(article.text)
            if item_label(para)
        ]
        article_norm_start = len(norms)
        paragraphs = split_paragraphs(article.text)
        scan = RegionScanner().scan(paragraphs)
        event_by_index = {event.paragraph: event for event in scan.events}

        for paragraph_index, paragraph, paragraph_offset in paragraphs:
            item = item_label(paragraph)
            event = event_by_index[paragraph_index]
            current_region = event.region
            if event.action == REGION_STRUCTURAL:
                skipped_fragments.append({
                    "document": document.id,
                    "article": article.number,
                    "suffix": article.suffix,
                    "paragraph": paragraph_index,
                    "start": paragraph_offset,
                    "end": paragraph_offset + len(paragraph),
                    "quote": paragraph,
                    "region": event.region,
                    "reason": event.reason,
                })
                continue
            if event.action == REGION_EVIDENCE:
                evidence.append({
                    "document": document.id,
                    "article": article.number,
                    "suffix": article.suffix,
                    "paragraph": paragraph_index,
                    "start": paragraph_offset,
                    "end": paragraph_offset + len(paragraph),
                    "quote": paragraph,
                    "region": event.region,
                    "kind": event.reason,
                })
                continue
            if event.action == REGION_CELL:
                continue
            if item and pending_condition:
                current_conditions = [pending_condition]
            paragraph_antecedent = []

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

                analysis = analyze_clause(clause, current_actor)
                modal_positions = [match.start() for _, _, match in _modality_matches(clause)]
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

                clause_last_actor = ""
                for unit in analysis["units"]:
                    modality = unit["modality"]
                    action = unit["action"]
                    actor = unit["actor"]
                    if modality == Modality.DUTY and "承担" in action and ("赔偿" in action or "责任" in action):
                        modality = Modality.LIABILITY
                    if modality != Modality.LIABILITY and not unit.get("resolved", True) and unit.get("fallback_actor"):
                        actor = unit["fallback_actor"]
                    if actor == "未标明" and previous_norm_id and previous_norm_id not in inherited:
                        inherited.append(previous_norm_id)

                    if modality == Modality.LIABILITY:
                        condition_texts = paragraph_antecedent + unit["prior_segments"] + list(current_conditions)
                    else:
                        condition_texts = list(current_conditions)
                    if stage == "record_review":
                        segment = unit["segment"]
                        if "报送备案" in clause:
                            condition_texts.append("报送备案")
                        if "根据需要" in segment:
                            condition_texts.append("根据需要")

                    conditions = _unique_conditions(condition_texts, span.key())
                    exceptions = [Condition(text=exception, polarity="exception", scope=span.key())] if exception else []
                    condition_signature = "|".join(sorted(c.key() for c in conditions))
                    exception_signature = "|".join(sorted(c.key() for c in exceptions))

                    if modality == Modality.LIABILITY and "赔偿" in action and conditions:
                        trigger = normalise_action(conditions[0].text)
                        action_key = f"赔偿·{trigger[:40]}"
                    else:
                        action_key = normalise_action(action)

                    template_id = (
                        f"tpl:{document.id}:{modality.value}:{actor}:{stage}:"
                        f"{condition_signature}:{exception_signature}:{action_key}"
                    )
                    consequence = clause.strip(" ，,：:；;。") if modality in {Modality.PENALTY, Modality.LIABILITY, Modality.EFFECT} else ""
                    template = NormTemplate(
                        id=template_id,
                        modality=modality,
                        actor_role=actor,
                        action_key=action_key,
                        action_text=action,
                        consequence=consequence,
                        stage=stage,
                        priority="exception" if exception else "",
                    )
                    dedup_key = (
                        span.key(), modality.value, actor, stage,
                        condition_signature, exception_signature, action_key,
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
                    clause_last_actor = actor

                if clause_last_actor and clause_last_actor != "未标明":
                    current_actor = clause_last_actor
                if analysis["has_modality"]:
                    paragraph_antecedent.extend(
                        strip_article_label(segment).strip(" ，,：:；;。")
                        for segment in analysis["segments"]
                    )
                else:
                    paragraph_antecedent.append(
                        strip_article_label(clause).strip(" ，,：:；;。")
                    )
                paragraph_antecedent = paragraph_antecedent[-6:]

        _augment_liability_with_items(norms[article_norm_start:], article_item_texts)

        for row in scan.rows:
            quote = article.text[row.start:row.end]
            span = SourceSpan(
                document=document.id,
                article=article.number,
                suffix=article.suffix,
                paragraph=row.paragraph,
                item="",
                start=row.start,
                end=row.end,
                quote=quote,
                region=row.region,
            )
            action = row.action_text()
            template = NormTemplate(
                id=f"tpl:{document.id}:effect:row:{row.kind}:{normalise_action(action)}",
                modality=Modality.EFFECT,
                actor_role="未标明",
                action_key=normalise_action(action),
                action_text=action,
                consequence="",
                stage="general",
                priority="",
            )
            norms.append(NormInstance(
                id=f"{document.id}-a{article.number}{article.suffix}-row-{len(norms) + 1}",
                template=template,
                span=span,
                applicability=Applicability(
                    actor_role="未标明", stage="general", conditions=(), exceptions=(),
                ),
                quote_sha256=sha256(quote),
                source="region_v3",
                table=row.metadata(),
            ))
            if is_definition_text(quote):
                all_spans.append((span, quote))

    definitions = build_definitions(all_spans)
    return {
        "document": document.id,
        "title": document.title,
        "version": document.version,
        "article_count": len(document.articles),
        "norms": [norm.to_dict() for norm in norms],
        "definitions": [definition.to_dict() for definition in definitions],
        "evidence": evidence,
        "skipped_fragments": skipped_fragments,
    }


def build_inventory(normalized_dir: Path) -> SemanticInventory:
    documents = []
    for path in sorted(normalized_dir.glob("*.json")):
        document = Document.from_dict(json.loads(path.read_text(encoding="utf-8")))
        print(f"semantic extract: {document.id} ({len(document.articles)} articles)", flush=True)
        documents.append(extract_document(document))
    return SemanticInventory(schema_version=3, documents=documents)
