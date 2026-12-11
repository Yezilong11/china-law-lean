"""Conservative normative-rule extraction for Chinese legal articles."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from .model import Document
from .norm_model import ArticleCoverage, Norm, NormInventory

CLAUSE_RE = re.compile(r"[^。；;\n]+[。；;]?")
PROHIBITION_RE = re.compile(r"不得|禁止|严禁|不准|不应|不可")
DUTY_RE = re.compile(r"应当|必须|须|需要|应依法")
PERMISSION_RE = re.compile(r"可以|允许|可得")
RIGHT_RE = re.compile(r"有权")
DEFINITION_RE = re.compile(r"是指|所称|包括|系指|意为")
PENALTY_RE = re.compile(r"处[^。；;]{0,40}(?:罚款|拘留|没收|警告)|罚款|没收|行政拘留")
LIABILITY_RE = re.compile(r"赔偿|处分|追究|责令改正|承担(?:民事|刑事|行政)?责任")
PROCEDURE_RE = re.compile(r"依照|按照|适用|报送|审批|登记|备案|送达|听证|复审|复核|决定|评估")
PURPOSE_RE = re.compile(r"为了|旨在")
EXCEPTION_RE = re.compile(r"除外|但是|但书|另有规定|法律另有|行政法规另有|规章另有")
AMOUNT_RE = re.compile(r"\d+(?:\.\d+)?(?:万|亿)?元|\d+(?:\.\d+)?%|\d+(?:\.\d+)?(?:万|亿)?")
PERIOD_RE = re.compile(r"\d+(?:\.\d+)?(?:个)?(?:年|月|日|工作日|小时)")
OPEN_CONCEPT_RE = re.compile(
    r"重大|严重|合理|适当|必要|及时|定期|较大|轻微|情节|损害|损失|公共利益|公共安全|国家安全|"
    r"社会影响|特殊|急需|迫切|困难|明显|公平|公正|公开|比例|相当|显著|恶劣|谨慎|妥善"
)

ACTORS = [
    "全国人民代表大会常务委员会", "全国人民代表大会", "地方各级人民代表大会常务委员会",
    "省、自治区、直辖市人民政府", "县级以上地方人民政府", "地方各级人民政府",
    "国务院部门", "国务院", "行政机关", "实施机关", "制定机关", "主管机关", "有关机关",
    "被请求机关", "司法机关", "财政部门", "银行", "人民法院", "人民检察院", "公安机关",
    "监察机关", "立法机关", "执法部门", "执法人员", "登记机构", "扣缴义务人", "纳税人",
    "用人单位", "消费者", "经营者", "生产者", "进口者", "出口者", "受害人", "权利人",
    "义务人", "监护人", "当事人", "相对人", "公民", "法人", "组织", "个人", "企业",
    "公司", "事业单位", "社会团体", "学会", "协会", "政府", "部门", "国家", "机构", "人员",
]
ACTOR_PATTERN = "|".join(re.escape(actor) for actor in sorted(ACTORS, key=len, reverse=True))
ACTOR_BEFORE_MODAL_RE = re.compile(rf"({ACTOR_PATTERN})[^。；;]{{0,40}}?(?:不得|禁止|严禁|不准|应当|必须|须|可以|有权|需要)")


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def split_clauses(text: str) -> list[str]:
    return [match.group(0).strip() for match in CLAUSE_RE.finditer(text) if match.group(0).strip()]


def detect_kind(clause: str) -> str:
    if PROHIBITION_RE.search(clause):
        return "prohibition"
    if DUTY_RE.search(clause):
        return "duty"
    if PERMISSION_RE.search(clause):
        return "permission"
    if RIGHT_RE.search(clause):
        return "right"
    if DEFINITION_RE.search(clause):
        return "definition"
    if PENALTY_RE.search(clause):
        return "penalty"
    if LIABILITY_RE.search(clause):
        return "liability"
    if PROCEDURE_RE.search(clause):
        return "procedure"
    if PURPOSE_RE.search(clause):
        return "purpose"
    return "other"


def extract_actor(clause: str, kind: str) -> str:
    match = ACTOR_BEFORE_MODAL_RE.search(clause)
    if match:
        return match.group(1)
    if "纳税" in clause or "缴税" in clause:
        return "纳税人"
    if any(word in clause for word in ("陈述", "申辩", "听证", "复议", "诉讼", "举报", "申诉")):
        return "当事人"
    if any(word in clause for word in ("罚款", "没收", "拘留", "责令", "行政处罚", "执法")):
        return "行政机关"
    if any(word in clause for word in ("劳动", "劳动合同", "工资")):
        return "用人单位或劳动者"
    return "未标明"


def extract_action(clause: str, kind: str) -> str:
    for pattern in (PROHIBITION_RE, DUTY_RE, PERMISSION_RE, RIGHT_RE, DEFINITION_RE):
        match = pattern.search(clause)
        if match:
            action = clause[match.end():].strip(" ，,：:；;。")
            return action or clause
    if kind in {"penalty", "liability", "procedure", "purpose", "other"}:
        return clause.strip(" ，,：:；;。")
    return clause.strip(" ，,：:；;。")


def extract_conditions(clause: str, kind: str) -> list[str]:
    match = ACTOR_BEFORE_MODAL_RE.search(clause)
    if not match:
        return []
    prefix = clause[:match.start()].strip(" ，,：:；;。")
    if not prefix:
        return []
    if re.search(r"的|时|后|前|如|若|在|情况|情形|条件|未经|经|限制|期满|逾期|涉嫌|构成|依法|违反|需要|有下列", prefix):
        return [prefix]
    return []


def extract_exceptions(clause: str) -> list[str]:
    match = EXCEPTION_RE.search(clause)
    if not match:
        return []
    return [clause[match.start():].strip(" ，,：:；;。")]


def extract_consequence(clause: str, kind: str) -> str:
    if kind in {"penalty", "liability"}:
        return clause.strip(" ，,：:；;。")
    match = re.search(r"(?:责令|处以|处|没收|赔偿|追究|承担)[^。；;]{0,80}", clause)
    return match.group(0).strip(" ，,：:；;。") if match else ""


def unique_refs(document: Document, article: int) -> list[int]:
    refs = {
        reference.target_article
        for reference in document.references
        if reference.source_article == article and reference.target_law == document.id and reference.resolved
    }
    return sorted(refs)


def extract_document(document: Document) -> list[ArticleCoverage]:
    coverage = []
    for article in document.articles:
        article_key = f"{article.number}{article.suffix}"
        clauses = split_clauses(article.text)
        norms: list[Norm] = []
        for clause in clauses:
            kind = detect_kind(clause)
            if kind == "other" and norms:
                continue
            actor = extract_actor(clause, kind)
            conditions = extract_conditions(clause, kind)
            norm = Norm(
                id=f"{document.id}-a{article_key}-n{len(norms) + 1}",
                document=document.id,
                article=article.number,
                kind=kind,
                actor=actor,
                action=extract_action(clause, kind),
                conditions=conditions,
                exceptions=extract_exceptions(clause),
                consequence=extract_consequence(clause, kind),
                refs=unique_refs(document, article.number),
                quote=clause,
                quote_sha256=sha256(clause),
                amounts=sorted(set(AMOUNT_RE.findall(clause))),
                periods=sorted(set(PERIOD_RE.findall(clause))),
                open_concepts=sorted(set(OPEN_CONCEPT_RE.findall(clause))),
                source="heuristic",
                review_status="pending",
                article_suffix=article.suffix,
            )
            norms.append(norm)
            if len(norms) >= 16:
                break
        if not norms:
            quote = article.text
            norms.append(
                Norm(
                    id=f"{document.id}-a{article_key}-n1",
                    document=document.id,
                    article=article.number,
                    kind="other",
                    actor="未标明",
                    action=quote,
                    refs=unique_refs(document, article.number),
                    quote=quote,
                    quote_sha256=sha256(quote),
                    amounts=sorted(set(AMOUNT_RE.findall(quote))),
                    periods=sorted(set(PERIOD_RE.findall(quote))),
                    open_concepts=sorted(set(OPEN_CONCEPT_RE.findall(quote))),
                    source="heuristic",
                    review_status="pending",
                    article_suffix=article.suffix,
                )
            )
        classification = "/".join(dict.fromkeys(norm.kind for norm in norms))
        coverage.append(
            ArticleCoverage(
                document=document.id,
                article=article.number,
                classification=classification,
                norms=norms,
                review_status="pending",
                article_suffix=article.suffix,
            )
        )
    return coverage


def build_inventory(normalized_dir: Path) -> NormInventory:
    documents = []
    for path in sorted(normalized_dir.glob("*.json")):
        document = Document.from_dict(json.loads(path.read_text(encoding="utf-8")))
        print(f"extracting norms: {document.id} ({len(document.articles)} articles)", flush=True)
        documents.extend(extract_document(document))
    return NormInventory(schema_version=1, documents=documents)
