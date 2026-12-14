"""Classify legal references under external-policy-1.0.0.

The classifier is applicability-first: it decides the syntactic function of a
span before treating any law title as an external dependency.  A book title on
its own never makes a span external ("禁止见书名号即true").  Fragments
(internal references, private autonomy, certificate/form objects, repeal or
commencement clauses) are evaluated at clause level so they cannot swallow a
real external dependency that appears in the same sentence.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

BOOK_RE = re.compile(r"《([^》]+)》")
LAW_SUFFIX_RE = re.compile(r"(?:法|法典)$")
REGULATION_SUFFIX_RE = re.compile(r"(?:条例|规定|办法|细则|解释|通则)")
TREATY_TITLE_RE = re.compile(r"(?:议定书|公约|条约|国际协定)$")
RULE_TITLE_RE = re.compile(r"(?:规定|办法|细则|通则)$")
NORM_DOC_TITLE_RE = re.compile(
    r"(?:通知|公告|意见|决定|命令|规则|规程|标准|规范|条令|宪章|药典|声明)$"
)
PARTY_CHARTER_RE = re.compile(r"(?:共产党|中国共产党)[^。；;]{0,8}章程$")

# Decision order 1: invalid spans and non-legal objects.
NON_LAW_TITLE_RE = re.compile(
    r"许可证|证书|证明|登记表|申请表|格式文本|名单|名册|档案|合同|章程|决议|公告|通知|函|"
    r"标志|标识|资格证|合格证|作业证|运输证|备案表|审批表|决定书|裁定书|判决书|调解书|仲裁书"
)
CERT_FORM_RE = re.compile(
    r"许可证|证书|证明|登记表|申请表|格式文本|申请书|名单|名册|档案|资格证|合格证|作业证|"
    r"运输证|备案表|审批表|决定书|裁定书|判决书|调解书|仲裁书"
)

# Decision order 2: historical / commencement only.
REPEAL_RE = re.compile(
    r"废止|同时废止|自公布之日起|自施行之日起|施行之日起|本法自|本条例自|本规定自|"
    r"本办法自|自[〇零一二三四五六七八九十百千0-9]{2,4}年[〇零一二三四五六七八九十0-9]{1,2}月"
)

# Decision order 4: internal references (mask, do not short-circuit whole sentence).
INTERNAL_RE = re.compile(
    r"本法|本条例|本规定|本办法|本细则|本条|本章|本节|本编|本附件|前款|前条"
)

# Decision order 5: private autonomy.
PRIVATE_AUTONOMY_RE = re.compile(
    r"公司章程|股东会决议|董事会决议|合同约定|当事人约定|当事人另有约定|章程规定|"
    r"章程另有规定|章程另有约定|合伙协议|村规民约|居民公约|全体股东另有约定|股东另有约定|"
    r"发起人协议"
)

# Decision order 7-9: foreign law, treaty, judicial interpretation.
FOREIGN_RE = re.compile(
    r"外国法|该国法律|所在国法律|所在国家(?:或者地区)?法律|本国法|住所地法|"
    r"经常居所地法|行为地法|法院地法|准据法"
)
TREATY_RE = re.compile(r"国际条约|国际协定|缔结或者参加的条约|缔结或参加的条约|参加的条约|议定书|公约|条约|协定")
TREATY_BARE_RE = re.compile(r"外国法院|外国仲裁机构|国外仲裁机构|承认和执行|互惠")
JUDICIAL_RE = re.compile(r"司法解释|最高人民法院[^。；;]{0,24}解释|最高人民检察院[^。；;]{0,24}解释|两高")
JUDICIAL_MENTION_RE = re.compile(r"加强[^。；;]{0,8}司法解释|司法解释工作")

# Decision order 3: legislative basis.
BASIS_RE = re.compile(r"制定(?:本(?:法|条例|规定|办法|细则)|该(?:法|条例|规定|办法|细则))?")
APPLY_STRUCT_RE = re.compile(
    r"依照|按照|适用|依据其规定|另有规定|享有|行使|登记|征收|征用|办理|给予|执行|实行"
)

# Decision order 11-12: authority / reservation.
AUTHORITY_RE = re.compile(
    r"应当由法律规定|由法律规定|法律授权|法律规定由|法律规定的其他|法律保留|"
    r"法律、行政法规对[^。；;]{0,40}有规定|法律对[^。；;]{0,40}有(?:特别)?规定|"
    r"法律对[^。；;]{0,30}作出[^。；;]{0,20}规定|"
    r"不得违背[^。；;]{0,24}(?:基本原则|规定)|不得对[^。；;]{0,40}作出变通|"
    r"专门就[^。；;]{0,24}作出(?:的)?规定"
)
RESERVATION_RE = re.compile(
    r"(?:法律、行政法规|法律、法规|法律|行政法规|法规(?!定)|规章|有关[^。；;，,]{0,12}法律|相关法律)"
    r"(?:、行政法规)?[^。；;]{0,60}另有[^。；;]{0,8}规定"
)
RESERVATION_STRUCT_RE = re.compile(
    r"从其规定|依照其规定|依照规定|适用其规定|适用规定|按照其规定|另行规定|另作规定|除外|除[^。；;]{0,60}外"
)
# "法律、行政法规规定须经……的，依照其规定" - statutory delegation to an
# external source without the word 另有.
DELEGATION_RE = re.compile(
    r"(?:法律、行政法规|法律、法规|法律|行政法规|法规(?!定))"
    r"[^。；;]{0,60}(?:的)?[，,]?(?:依照|适用|按照)其规定"
)
# "除法律、法规规定……的外" - proviso that lets external law change the rule.
EXCEPTION_RE = re.compile(
    r"除[^。；;]{0,40}(?:法律|法规(?!定)|行政法规)[^。；;]{0,60}外"
)
# "法律规定属于国家所有" / "法律规定不得……" / "法律规定的机关和组织" etc.:
# the content of the norm is supplied by another statute.
STATUTORY_REFERENCE_RE = re.compile(
    r"法律规定(?:属于|专属于)|"
    r"法律规定[^。；;]{0,25}其他情形|"
    r"法律规定(?:可以|应当|不得|禁止|需要|没有规定|未规定)[^。；;]{0,20}|"
    r"法律规定[^。；;]{0,20}(?:除外|不在此限)|"
    r"法律规定(?:的)?[^。；;]{0,10}(?:机关|组织)"
)
LEGAL_ALTERNATIVE_RE = re.compile(
    r"非依法律规定|法律规定(?:或者|、)(?:当事人|合同|公司章程|合伙)|法律(?:没有|未)规定"
)
COMPLIANCE_RE = re.compile(r"(?:不)?符合法律规定的?")
VIOLATION_LAW_RE = re.compile(r"违反法律、行政法规[^。；;]{0,12}规定")

# Decision order 13-14: generic application vs. mere mention.
GENERIC_LEGAL_RE = re.compile(
    r"(?:依照|按照|适用|依据|根据)[^。；;]{0,16}?"
    r"(?:法律、法规、规章|法律、行政法规|法律、法规|有关法律|相关法律|法律|行政法规|(?<!本)法规)"
    r"(?:的)?(?:规定|要求)?"
)
GENERIC_DELEGATION_ALT_RE = re.compile(
    r"由(?:法律、法规、规章|法律、行政法规|法律、法规|法律|行政法规|法规)(?:的)?规定"
)
GENERIC_CONTENT_RE = re.compile(
    r"实施|执行|办理|确定|给予|登记|征收|征用|处理|进行|行使|享有|承担|保护|处罚|"
    r"收取|缴纳|申请|实行|批准|认定|解释"
)
MENTION_GUARD_RE = re.compile(
    r"独立行使审判权|独立行使检察权|独立行使审判|独立行使检察|独立进行审判|独立进行检察|"
    r"独立审判|起诉权利|"
    r"实行合议|合议|回避|公开审判|两审终审|法律规定的权限和程序|法律规定的范围内|"
    r"依法履职|依法履行职责|依照法定权限|依法独立"
)
WEAK_GENERIC_RE = re.compile(r"依法|依照法定|违反法律规定|法律规定的范围内|法律规定的程序|法律规定独立")

# Application markers used to decide whether a named source is actually applied.
NAMED_APPLY_RE = re.compile(
    r"依照|按照|适用|依据|根据|参照|符合|遵守|违反|属于|具有|履行|所称|"
    r"以[^。；;]{0,12}为准|办理|行使|给予|确定|执行|"
    r"缴纳|收取|处罚|登记|批准|解释|归入|列入"
)
NAMED_STATUTORY_RE = re.compile(r"有《[^》]+》[^。；;]{0,16}(?:规定|所列|法定)")

PRIORITY = [
    "foreign_law",
    "treaty",
    "judicial_interpretation",
    "named_law",
    "named_administrative_regulation",
    "named_department_rule",
    "named_local_rule",
    "named_normative_document",
    "normative_list",
    "authority",
    "reservation",
    "generic_application",
    "generic_mention",
    "internal_reference",
    "private_autonomy",
    "certificate_form",
    "repeal_commencement",
    "legislative_basis",
    "no_reference_span",
    "none",
]
_RANK = {name: index for index, name in enumerate(PRIORITY)}

_EXTERNAL_CATEGORIES = {
    "foreign_law",
    "treaty",
    "judicial_interpretation",
    "named_law",
    "named_administrative_regulation",
    "named_department_rule",
    "named_local_rule",
    "named_normative_document",
    "normative_list",
    "authority",
    "reservation",
    "generic_application",
}

_FUNCTION = {
    "foreign_law": "application",
    "treaty": "application",
    "judicial_interpretation": "application",
    "named_law": "application",
    "named_administrative_regulation": "application",
    "named_department_rule": "application",
    "named_local_rule": "application",
    "named_normative_document": "application",
    "normative_list": "application",
    "generic_application": "application",
    "reservation": "application",
    "authority": "authority",
    "legislative_basis": "basis",
    "generic_mention": "mention",
    "repeal_commencement": "historical",
    "internal_reference": "none",
    "private_autonomy": "none",
    "certificate_form": "none",
    "no_reference_span": "none",
    "none": "none",
}

_SOURCE_KIND = {
    "foreign_law": "foreign_law",
    "treaty": "international_treaty",
    "judicial_interpretation": "judicial_interpretation",
    "named_law": "law",
    "named_administrative_regulation": "administrative_regulation",
    "named_department_rule": "department_rule",
    "named_local_rule": "local_rule",
    "named_normative_document": "department_normative_document",
    "normative_list": "normative_list",
}


BARE_LAW_RE = re.compile(
    r"(国家赔偿法|行政处罚法|行政许可法|行政强制法|民事诉讼法|刑事诉讼法|行政诉讼法|"
    r"民法典|公司法|证券法|劳动合同法|道路交通安全法|海洋环境保护法|立法法|民族区域自治法|"
    r"宪法|刑法|监察法|商标法|渔业法|合同法|执业医师法|传染病防治法|治安管理处罚法|"
    r"国务院组织法|邮政法|兵役法|著作权法|药品管理法|固体废物污染环境防治法|"
    r"环境保护法|城乡规划法|土地管理法|选举法|审计法|预算法|海关法|税收征收管理法|"
    r"价格法|反垄断法|反不正当竞争法|消费者权益保护法|食品安全法|安全生产法|"
    r"矿产资源法|水法|森林法|草原法|野生动物保护法|社会保险法|工会法|教育法|"
    r"科学技术进步法|农业法|种子法|动物防疫法|国境卫生检疫法|中医药法|慈善法)"
)


@dataclass(frozen=True)
class ReferenceClassification:
    category: str
    is_external: bool
    sources: tuple[str, ...] = ()
    reason: str = ""
    dependency_function: str = "none"
    source_kind: str | None = None
    corpus_presence: str = "unknown"
    target_status: str = "not_applicable"
    all_categories: tuple[str, ...] = ()
    exception_scope: dict | None = None
    evidence_span: str = ""


@dataclass
class _Fragment:
    category: str
    sources: tuple[str, ...] = ()
    reason: str = ""
    source_kind: str | None = None
    exception_scope: dict | None = None


# ---------------------------------------------------------------------------
# Corpus presence
# ---------------------------------------------------------------------------


@lru_cache(maxsize=1)
def _corpus_titles() -> tuple[str, ...]:
    root = Path(__file__).resolve().parents[1]
    titles: list[str] = []
    normalized = root / "data" / "normalized"
    if normalized.is_dir():
        for path in normalized.glob("*.json"):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            title = str(data.get("title", "")).strip()
            if title:
                titles.append(title)
    return tuple(dict.fromkeys(titles))


def _corpus_presence(sources: tuple[str, ...], is_external: bool) -> str:
    if not is_external:
        return "not_applicable"
    if not sources:
        return "unknown"
    corpus = _corpus_titles()
    for source in sources:
        probe = source.strip()
        if not probe:
            continue
        for title in corpus:
            if probe == title or probe in title or title in probe:
                return "in_corpus"
    return "out_of_corpus"


# ---------------------------------------------------------------------------
# Span helpers
# ---------------------------------------------------------------------------


def _strip_header(text: str) -> str:
    """Drop a leading ``《X法》第N条：`` / ``第N条`` header from a candidate span."""
    match = re.match(r"^(.{0,48}?)第[一二三四五六七八九十百千零〇两0-9]+条[：:]\s*", text)
    if match and ("《" in match.group(1) or re.search(r"(?:法|条例|规定|办法|细则)$", match.group(1).strip())):
        text = text[match.end():]
    text = re.sub(r"^第[一二三四五六七八九十百千零〇两0-9]+条[\s　]*", "", text)
    return text.strip()


def _split_clauses(text: str) -> list[str]:
    """Split into sentence-level clauses; commas stay to keep intra-sentence structure."""
    parts = [part.strip(" ，,") for part in re.split(r"[。；;]", text)]
    return [part for part in parts if part]


def _titles(text: str) -> list[str]:
    return [title.strip() for title in BOOK_RE.findall(text) if title.strip()]


def _title_kind(title: str) -> tuple[str | None, str | None]:
    """Return (role, source_kind). role is 'object' for non-legal objects.

    Legal suffixes win over object-word substrings: 《安全生产许可证条例》 is a
    regulation even though the title contains 许可证, and 《中华人民共和国合同法》
    is a law even though it contains 合同.
    """
    if not title:
        return None, None
    if re.search(r"税则|清单|名录|目录", title):
        return "list", "normative_list"
    if TREATY_TITLE_RE.search(title):
        return "treaty", "international_treaty"
    if "解释" in title:
        return "judicial", "judicial_interpretation"
    if PARTY_CHARTER_RE.search(title):
        return "normdoc", "department_normative_document"
    if re.search(r"(?:省|市|自治区|县|州)[^。；;]{0,20}(?:条例|规定|办法|细则)", title):
        return "local", "local_rule"
    if LAW_SUFFIX_RE.search(title):
        return "law", "law"
    if re.search(r"条例$", title):
        return "regulation", "administrative_regulation"
    if RULE_TITLE_RE.search(title):
        return "rule", "department_rule"
    if NORM_DOC_TITLE_RE.search(title):
        return "normdoc", "department_normative_document"
    if NON_LAW_TITLE_RE.search(title):
        return "object", None
    return None, None


def _named_sources(text: str) -> tuple[list[str], dict[str, str], bool]:
    """Collect named legal sources and their source kinds.

    Returns (sources, kind_by_source, has_object_title).
    """
    sources: list[str] = []
    kinds: dict[str, str] = {}
    has_object = False
    for title in _titles(text):
        role, kind = _title_kind(title)
        if role is None:
            continue
        if role == "object":
            has_object = True
            continue
        sources.append(title)
        kinds[title] = kind or "other"
    bare = dict.fromkeys(
        (
            "宪法", "民法典", "刑法", "监察法", "民族区域自治法", "立法法",
            "国家赔偿法", "行政处罚法", "行政许可法", "行政强制法",
            "民事诉讼法", "刑事诉讼法", "行政诉讼法", "公司法", "证券法",
            "劳动合同法", "合同法", "道路交通安全法", "海洋环境保护法",
            "商标法", "渔业法", "执业医师法", "传染病防治法", "治安管理处罚法",
            "国务院组织法", "邮政法", "兵役法", "著作权法", "药品管理法",
            "固体废物污染环境防治法", "环境保护法", "城乡规划法", "土地管理法",
            "选举法", "审计法", "预算法", "海关法", "税收征收管理法",
            "价格法", "反垄断法", "反不正当竞争法", "消费者权益保护法",
            "食品安全法", "安全生产法", "矿产资源法", "水法", "森林法",
            "草原法", "野生动物保护法", "社会保险法", "工会法", "教育法",
            "科学技术进步法", "农业法", "种子法", "动物防疫法",
            "国境卫生检疫法", "中医药法", "慈善法",
        ),
        "law",
    )
    for name, kind in bare.items():
        if name in text and not any(name in source for source in sources):
            if BOOK_RE.search(text) and any(name in title for title in _titles(text)):
                continue
            sources.append(name)
            kinds[name] = kind
    return sources, kinds, has_object


def _source_kind_for(source: str, kinds: dict[str, str]) -> str:
    return kinds.get(source, "other")


def _external_source_types(text: str) -> list[str]:
    types: list[str] = []
    for token in ("法律", "行政法规", "规章", "地方性法规", "国际条约"):
        if token in text:
            types.append(token)
    return types


# ---------------------------------------------------------------------------
# Clause classification
# ---------------------------------------------------------------------------


def _classify_clause(clause: str) -> list[_Fragment]:
    fragments: list[_Fragment] = []
    sources, kinds, has_object_title = _named_sources(clause)
    book_titles = _titles(clause)
    external_titles = tuple(dict.fromkeys(sources))

    is_basis = bool(
        sources
        and BASIS_RE.search(clause)
        and re.search(r"根据|依据", clause)
        and not re.search(r"另有规定|依照|按照|适用", clause.replace("依据其规定", ""))
        and "制定" in clause
    )
    is_repeal = bool(REPEAL_RE.search(clause))
    pure_repeal = is_repeal and not re.search(r"依照|按照|适用|另有规定|根据", clause)

    generic_phrase = bool(GENERIC_LEGAL_RE.search(clause) or GENERIC_DELEGATION_ALT_RE.search(clause))
    mention_guard = bool(MENTION_GUARD_RE.search(clause))
    external_exception = bool(EXCEPTION_RE.search(clause))
    delegation = bool(DELEGATION_RE.search(clause))
    reservation = bool(
        (RESERVATION_RE.search(clause) and RESERVATION_STRUCT_RE.search(clause))
        or delegation
        or (external_exception and not is_repeal)
    )
    statutory_reference = bool(STATUTORY_REFERENCE_RE.search(clause))
    legal_alternative = bool(LEGAL_ALTERNATIVE_RE.search(clause))
    compliance = bool(COMPLIANCE_RE.search(clause))
    law_violation = bool(VIOLATION_LAW_RE.search(clause))
    authority = bool(AUTHORITY_RE.search(clause))
    foreign = bool(FOREIGN_RE.search(clause))
    treaty_bare = bool(TREATY_BARE_RE.search(clause))
    treaty = bool(TREATY_RE.search(clause)) or (treaty_bare and bool(re.search(r"依照|按照|适用|协助|承认和执行", clause)))
    judicial = bool(JUDICIAL_RE.search(clause)) and not JUDICIAL_MENTION_RE.search(clause)

    # Decision order 1/5/6: objects, autbonomy and forms (do not short-circuit).
    if INTERNAL_RE.search(clause) and not is_basis:
        fragments.append(_Fragment("internal_reference", reason="同法内部引用片段"))
    if PRIVATE_AUTONOMY_RE.search(clause):
        fragments.append(_Fragment("private_autonomy", reason="自治文件或当事人约定片段"))
    if CERT_FORM_RE.search(clause) or has_object_title:
        fragments.append(_Fragment("certificate_form", reason="证书、表单、证照或文书名称片段"))

    # Decision order 2/3: historical and pure legislative basis.
    if is_repeal:
        fragments.append(_Fragment("repeal_commencement", sources=external_titles, reason="废止或施行条款片段"))
    if is_basis:
        fragments.append(_Fragment(
            "legislative_basis", sources=external_titles,
            reason="句法主干为根据或依据《X》制定本法，不是适用型依赖",
        ))

    # Decision order 7/8/9: foreign law, treaty, judicial interpretation.
    if foreign:
        fragments.append(_Fragment("foreign_law", sources=external_titles, reason="外国法作为准据法或适用规则"))
    if treaty:
        fragments.append(_Fragment(
            "treaty", sources=external_titles, reason="国际条约、协定或国际规则实际决定适用",
        ))
    if judicial:
        fragments.append(_Fragment(
            "judicial_interpretation", sources=external_titles, reason="司法解释实际决定裁判或执法标准",
        ))

    # Decision order 10: named sources, only when an application marker exists.
    if not is_basis and not pure_repeal:
        for title in book_titles:
            role, kind = _title_kind(title)
            if role == "list":
                if re.search(r"适用|按照|依照|以[^。；;]{0,12}为准|列入|归入|解释|确定|税目|税率|分类", clause):
                    fragments.append(_Fragment(
                        "normative_list", sources=(title,), source_kind=kind,
                        reason="清单、目录或税则实质决定范围、税目或税率",
                    ))
                    continue
            elif role == "treaty":
                continue
            elif role == "judicial":
                continue
            if role in {"law", "regulation", "rule", "local", "normdoc"} and (
                NAMED_APPLY_RE.search(clause) or NAMED_STATUTORY_RE.search(clause)
            ):
                category = {
                    "law": "named_law",
                    "regulation": "named_administrative_regulation",
                    "rule": "named_department_rule",
                    "local": "named_local_rule",
                    "normdoc": "named_normative_document",
                }[role]
                fragments.append(_Fragment(
                    category, sources=(title,), source_kind=kind,
                    reason="指名法源并经句法功能确认实际适用",
                ))
        for match in BARE_LAW_RE.finditer(clause):
            name = match.group(1)
            if any(name in title for title in book_titles):
                continue
            if re.search(r"(?:依照|按照|适用|依据|根据|参照)[^。；;]{0,8}" + re.escape(name), clause):
                fragments.append(_Fragment(
                    "named_law", sources=(name,), source_kind="law",
                    reason="未加书名号但可无歧义识别的法律简称实际适用",
                ))

    # Decision order 11: authority / reservation (evaluated even if basis).
    if authority:
        fragments.append(_Fragment("authority", sources=external_titles, reason="法律保留、授权或变通权限限制"))
    if reservation:
        if delegation:
            reservation_reason = "法律规定特定事项依照其规定，属外部法源保留"
        elif external_exception:
            reservation_reason = "除法律、法规另有规定外，属外部例外保留"
        else:
            reservation_reason = "法律、行政法规另有规定，允许外部法改变默认效果"
        fragments.append(_Fragment(
            "reservation", sources=external_titles, reason=reservation_reason,
            exception_scope={
                "kind": "external_exception",
                "source": "reservation",
                "external_source_types": _external_source_types(clause),
                "inheritance": "paragraph_local_only",
                "applies_to_paragraphs": ["current"],
                "does_not_apply_to_paragraphs": [],
                "targets": ["current_rule_default_effect"],
            },
        ))

    # Decision order 13/14: generic application vs. mention.
    if statutory_reference or legal_alternative or compliance or law_violation:
        fragments.append(_Fragment(
            "generic_application",
            reason="法律规定的内容补足构成要件、范围、条件或责任，属概括外部适用",
        ))
    if generic_phrase and not reservation:
        if mention_guard:
            fragments.append(_Fragment(
                "generic_mention", reason="纯合法性宣示或原则性依法表述，未补足规范内容",
            ))
        elif GENERIC_CONTENT_RE.search(clause) or re.search(r"规定|确定|依照|按照|适用", clause):
            fragments.append(_Fragment(
                "generic_application", reason="概括援引法律但实质补足权限、程序、条件或责任",
            ))
        elif WEAK_GENERIC_RE.search(clause):
            fragments.append(_Fragment(
                "generic_mention", reason="原则性依法表述，未指向可定位外部法源",
            ))
    if re.search(r"法律规定以外", clause):
        fragments.append(_Fragment(
            "generic_application", reason="以法律规定为参照排除其他机关或组织，实质依赖外部法",
        ))

    if not fragments and WEAK_GENERIC_RE.search(clause) and not BOOK_RE.search(clause):
        fragments.append(_Fragment("generic_mention", reason="原则性依法表述，未指向可定位外部法源"))
    if not fragments:
        fragments.append(_Fragment("no_reference_span" if not BOOK_RE.search(clause) else "none",
                                   reason="未发现外部法引用"))
    return fragments


def _merge(reason_fragments: list[_Fragment]) -> ReferenceClassification:
    categories: list[str] = []
    sources: list[str] = []
    reasons: list[str] = []
    kinds: dict[str, str] = {}
    exception_scope: dict | None = None
    for fragment in reason_fragments:
        if fragment.category not in categories:
            categories.append(fragment.category)
        for source in fragment.sources:
            if source not in sources:
                sources.append(source)
            if fragment.source_kind and source not in kinds:
                kinds[source] = fragment.source_kind
        if fragment.reason and fragment.reason not in reasons:
            reasons.append(fragment.reason)
        if fragment.exception_scope and exception_scope is None:
            exception_scope = fragment.exception_scope
    for source in sources:
        if source not in kinds:
            _, kind = _title_kind(source)
            if kind:
                kinds[source] = kind
            elif re.search(r"(?:法|法典)$", source):
                kinds[source] = "law"
            elif re.search(r"条例$", source):
                kinds[source] = "administrative_regulation"

    if not categories:
        categories = ["none"]
    ordered = sorted(categories, key=lambda name: _RANK.get(name, len(PRIORITY)))
    primary = ordered[0]
    is_external = any(name in _EXTERNAL_CATEGORIES for name in ordered)

    source_kind: str | None
    if primary in _SOURCE_KIND:
        source_kind = _SOURCE_KIND[primary]
    else:
        source_kind = next((kinds[s] for s in sources if s in kinds), None)

    targets: list[str] = []
    for source in sources:
        kind = _source_kind_for(source, kinds)
        if is_external and kind not in targets:
            targets.append(kind)

    if is_external:
        if primary == "generic_application" or primary in {"authority", "reservation"} and not sources:
            target_status = "unresolved"
        elif sources:
            target_status = "resolved"
        else:
            target_status = "unresolved"
    else:
        target_status = "not_applicable"

    merged_sources = tuple(dict.fromkeys(sources))
    return ReferenceClassification(
        category=primary,
        is_external=is_external,
        sources=merged_sources,
        reason="；".join(reasons),
        dependency_function=_FUNCTION.get(primary, "none"),
        source_kind=source_kind,
        corpus_presence=_corpus_presence(merged_sources, is_external),
        target_status=target_status,
        all_categories=tuple(ordered),
        exception_scope=exception_scope,
    )


def classify_reference(text: str) -> ReferenceClassification:
    """Return an explainable classification for a normative span."""
    original = re.sub(r"\s+", "", text)
    body = _strip_header(original)
    fragments: list[_Fragment] = []
    for clause in _split_clauses(body) or ([body] if body else []):
        fragments.extend(_classify_clause(clause))
    result = _merge(fragments)
    return ReferenceClassification(
        category=result.category,
        is_external=result.is_external,
        sources=result.sources,
        reason=result.reason,
        dependency_function=result.dependency_function,
        source_kind=result.source_kind,
        corpus_presence=result.corpus_presence,
        target_status=result.target_status,
        all_categories=result.all_categories,
        exception_scope=result.exception_scope,
        evidence_span=body[:200],
    )


# ---------------------------------------------------------------------------
# Article 58 (Administrative Licensing Law) exception scope
# ---------------------------------------------------------------------------


def article_58_exception_scope() -> dict:
    """Canonical exception scope for Art. 58 of the Administrative Licensing Law.

    The first-paragraph proviso only covers 58.1 (implementation/inspection
    fees); it does not reach 58.2 (format-text prohibition) or 58.3 (budget
    guarantee).  Paragraph 2 is an independent, exception-free prohibition.
    """
    return {
        "exception_id": "a58-p1-external-law-or-admin-regulation",
        "source_paragraph": "58.1",
        "source_span": "但是，法律、行政法规另有规定的，依照其规定",
        "kind": "external_exception",
        "external_source_types": ["法律", "行政法规"],
        "targets": [
            "implementation_of_administrative_licensing",
            "supervision_and_inspection_of_licensed_matters",
        ],
        "target_fee_type": "implementation_and_inspection_fees",
        "applies_to_paragraphs": ["58.1"],
        "does_not_apply_to_paragraphs": ["58.2", "58.3"],
        "inheritance": "paragraph_local_only",
        "confidence": "high",
    }


def article_58_paragraphs(document_id: str = "administrative-licensing-law-2003") -> tuple[list[dict], dict, str]:
    """Return the three paragraph records for Art. 58 with explicit scope wiring."""
    scope = article_58_exception_scope()
    version = "2019" if document_id.endswith("2019") else "2003"
    return [
        {
            "document": document_id,
            "article": 58,
            "paragraph": 1,
            "modality": "prohibition",
            "content": "implementation_and_supervision_fees",
            "external_reference": True,
            "exception_id": scope["exception_id"],
        },
        {
            "document": document_id,
            "article": 58,
            "paragraph": 2,
            "modality": "prohibition",
            "content": "provision_of_application_form_format_text",
            "charging_allowed": False,
            "external_reference": False,
            "exception_ids": [],
            "inherits_exception": False,
            "fee_labels_covered": ["工本费", "资料费", "打印费", "变相费用"],
        },
        {
            "document": document_id,
            "article": 58,
            "paragraph": 3,
            "modality": "obligation",
            "content": "budget_and_fiscal_funding_guarantee",
            "external_reference": False,
            "exception_ids": [],
            "inherits_exception": False,
        },
    ], scope, version
