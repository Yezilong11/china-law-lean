"""Classify legal references without confusing internal citations or forms with external law sources."""

from __future__ import annotations

import re
from dataclasses import dataclass

BOOK_RE = re.compile(r"《([^》]+)》")
LAW_SUFFIX_RE = re.compile(r"(?:法|法典|条例|规定|办法|细则|解释|通则)$")
REGULATION_SUFFIX_RE = re.compile(r"(?:条例|规定|办法|细则)$")
NON_LAW_TITLE_RE = re.compile(
    r"许可证|证书|证明|登记表|申请表|名单|名册|档案|合同|章程|决议|公告|通知|函|照|标志|标识|"
    r"资格证|合格证|作业证|运输证|备案表|审批表|决定书|裁定书|判决书|调解书|仲裁书"
)
INTERNAL_RE = re.compile(r"本法|本条例|本规定|本办法|本细则|本条|本章|本节|本编|前款|前条|第一款|第二款|第三款|第一审程序|第二审程序")
PRIVATE_AUTONOMY_RE = re.compile(r"公司章程|股东会决议|董事会决议|合同约定|当事人约定|章程规定|合伙协议|村规民约|居民公约")
REPEAL_RE = re.compile(r"废止|自公布之日起|施行之日起|同时废止|本法自|本条例自|本规定自|本办法自")
FOREIGN_RE = re.compile(r"外国法|该国法律|所在国法律|本国法|住所地法|经常居所地法|行为地法|法院地法")
TREATY_RE = re.compile(r"国际条约|缔结或者参加的条约|参加的条约|互惠|外国法院|外国仲裁机构|国外仲裁机构|承认和执行")
JUDICIAL_RE = re.compile(r"司法解释|最高人民法院.*解释|最高人民检察院.*解释|两高")
STRONG_DELEGATION_RE = re.compile(
    r"法律另有规定|法律、行政法规另有规定|行政法规另有规定|规章另有规定|"
    r"有关法律|相关法律|法律授权|由法律规定|法律规定的其他|法律规定由|"
    r"法律、行政法规对[^。；;]{0,40}有规定|法律对[^。；;]{0,40}有(?:特别)?规定|"
    r"依照法律|根据法律|适用法律|法律规定|法律、行政法规|行政法规|"
    r"法律、行政法规规定|行政法规规定|部门规章|地方政府规章|"
    r"国务院规定|国务院财政部门规定|外汇管理局规定|"
    r"外国法|该国法律|所在国法律|国际条约|缔结或者参加的条约|司法解释"
)
WEAK_GENERIC_RE = re.compile(r"依法|依照法定|违反法律规定|法律规定的范围内|法律规定的程序|法律规定独立")


@dataclass(frozen=True)
class ReferenceClassification:
    category: str
    is_external: bool
    sources: tuple[str, ...] = ()
    reason: str = ""


def _named_sources(text: str) -> tuple[list[str], list[str]]:
    laws: list[str] = []
    regulations: list[str] = []
    for title in BOOK_RE.findall(text):
        title = title.strip()
        if not title or NON_LAW_TITLE_RE.search(title):
            continue
        if LAW_SUFFIX_RE.search(title):
            if REGULATION_SUFFIX_RE.search(title):
                regulations.append(title)
            else:
                laws.append(title)
    bare_law = re.compile(
        r"(国家赔偿法|行政诉讼法|民事诉讼法|刑事诉讼法|刑法|民法典|公司法|证券法|"
        r"海洋环境保护法|道路交通安全法|劳动合同法|行政许可法|行政处罚法|立法法|宪法)的规定"
    )
    laws.extend(bare_law.findall(text))
    return laws, regulations


def classify_reference(text: str) -> ReferenceClassification:
    """Return a conservative, explainable classification for a normative span."""
    text = re.sub(r"\s+", "", text)
    laws, regulations = _named_sources(text)
    sources = tuple(dict.fromkeys(laws + regulations))

    if FOREIGN_RE.search(text):
        return ReferenceClassification("foreign_law", True, sources, "涉外外国法引用")
    if TREATY_RE.search(text):
        return ReferenceClassification("treaty", True, sources, "国际条约、互惠或司法协助引用")
    if JUDICIAL_RE.search(text):
        return ReferenceClassification("judicial_interpretation", True, sources, "司法解释引用")
    if re.search(r"附件[一二三四五六七八九十百0-9]", text) and sources:
        return ReferenceClassification("internal_reference", False, sources, "本法附件引用，不是外部法依赖")
    if REPEAL_RE.search(text):
        return ReferenceClassification("repeal_commencement", False, sources, "废止或施行条款，不是规范外部依赖")
    if laws:
        return ReferenceClassification("named_law", True, sources, "指名法律或法典")
    if regulations:
        return ReferenceClassification("named_regulation", True, sources, "指名行政法规、规章或办法")

    if STRONG_DELEGATION_RE.search(text):
        return ReferenceClassification("generic_delegation", True, sources, "法律授权、保留或外部规范授权")
    if PRIVATE_AUTONOMY_RE.search(text):
        return ReferenceClassification("private_autonomy", False, sources, "自治文件或当事人约定，不是外部法源")
    if INTERNAL_RE.search(text):
        return ReferenceClassification("internal_reference", False, sources, "同法内部引用")
    if WEAK_GENERIC_RE.search(text):
        return ReferenceClassification("generic_mention", False, sources, "原则性依法表述，未指向可定位外部法源")
    return ReferenceClassification("none", False, sources, "未发现外部法引用")
