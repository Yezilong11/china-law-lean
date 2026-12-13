# 外部法依赖候选独立复核报告：external-01

- 复核对象：`reviews/orca/slices/external-01.jsonl`，共 **200** 个候选。
- 规则：`external_reference`；类别：`external_law_dependency`。
- 数据源：`data/semantic/inventory_v2.json`、`data/normalized/<document-id>.json`、`data/reports/semantic-audit.json`、`docs/SEMANTIC_V2.md`。
- 复核原则：逐个定位候选 norm 的原文与适用条件；区分「真正外部依赖 / 同法内部引用误报 / 普通提及」。文本相同不等于外部依赖成立，也不默认候选成立。

## 一、判定口径

| 判定 | 含义 | 本批口径 |
| --- | --- | --- |
| external_law_dependency | 真正外部法依赖 | 句中出现「依照有关法律、行政法规」「法律另有规定」「法律规定……」「由法律规定」等授权、例外或构成性引用，规范自身不完整，须结合外部法源。 |
| model_artifact | 抽取/归属/口径问题，非法律问题 | 仅引用「本法/本条/本章/本节」的同法内部引用；或条件/例外被错误附加到不含引用的本款；或同句被抽成两条规范。 |
| ambiguity | 真实文本或规范关系歧义 | 例外条款与具体款项的覆盖关系存在解释空间。 |
| not_issue | 候选所指问题不成立 | 「依法」「依照法定」等原则性表述，未指向可定位的外部法条，属普通提及。 |
| confirmed_issue | 真实冲突/定义冲突/循环/规则重复 | 本批未发现。 |
| insufficient_evidence | 材料不足 | 本批材料充分，未使用。 |

## 二、总体分布

| 判定 | 数量 | 占比 |
| --- | ---: | ---: |
| external_law_dependency | 165 | 82.5% |
| model_artifact | 28 | 14.0% |
| ambiguity | 2 | 1.0% |
| not_issue | 5 | 2.5% |

| 置信度 | 数量 |
| --- | ---: |
| high | 188 |
| medium | 12 |

| 严重度 | 数量 |
| --- | ---: |
| minor | 30 |
| none | 170 |

> 说明：真正外部法依赖（`external_law_dependency`）本身不是缺陷，严重度记 `none`；`model_artifact`、`ambiguity` 记 `minor` 以便清理。

## 三、按文档分布

| 文档 | 候选 | 真正外部依赖 | 内部引用误报 | 条件误附 | 普通提及 | 歧义 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| administrative-compulsion-law-2011 | 32 | 24 | 4 | 3 | 1 | 0 |
| administrative-licensing-law-2003 | 22 | 15 | 4 | 1 | 1 | 1 |
| administrative-licensing-law-2019 | 23 | 16 | 4 | 1 | 1 | 1 |
| administrative-punishment-law-2021 | 38 | 28 | 9 | 0 | 1 | 0 |
| civil-code-2020 | 85 | 82 | 1 | 1 | 1 | 0 |

## 四、模型伪影：同法内部引用误报

这些候选句（或其条件）只引用「本法第 X 条 / 本条 / 本章 / 本节」，属同法内部引用，不构成外部法依赖。建议从外部依赖队列剔除并改标为内部引用。

| 候选 | 条 | 判定 | 置信 | 严重 | 依据/说明 |
| --- | --- | --- | --- | --- | --- |
| EXT-0022 | 34 | model_artifact | high | minor | 依照本章规定 |
| EXT-0024 | 46 | model_artifact | high | minor | 依照本法第四十五条 |
| EXT-0025 | 46 | model_artifact | high | minor | 依照本法第三章 |
| EXT-0031 | 53 | model_artifact | high | minor | 依照本章规定 |
| EXT-0039 | 42 | model_artifact | high | minor | 依照本法第二十六条 |
| EXT-0046 | 56 | model_artifact | high | minor | 依照本法第三十四条第三款 |
| EXT-0052 | 69 | model_artifact | high | minor | 依照本条第一款 |
| EXT-0054 | 83 | model_artifact | high | minor | 依照本法规定 |
| EXT-0062 | 42 | model_artifact | high | minor | 依照本法第二十六条 |
| EXT-0069 | 56 | model_artifact | high | minor | 依照本法第三十四条第三款 |
| EXT-0075 | 69 | model_artifact | high | minor | 依照本条第一款 |
| EXT-0077 | 83 | model_artifact | high | minor | 依照本法规定 |
| EXT-0098 | 53 | model_artifact | high | minor | 依照本法第六十七条至第六十九条 |
| EXT-0100 | 59 | model_artifact | high | minor | 依照本法第五十七条 |
| EXT-0103 | 62 | model_artifact | high | minor | 依照本法第四十四条、第四十五条 |
| EXT-0104 | 65 | model_artifact | high | minor | 依照本法第五十七条 |
| EXT-0105 | 67 | model_artifact | high | minor | 依照本法第六十八条、第六十九条 |
| EXT-0106 | 67 | model_artifact | high | minor | （条件中）依照本法第六十八条、第六十九条 |
| EXT-0107 | 67 | model_artifact | high | minor | （条件中）依照本法第六十八条、第六十九条 |
| EXT-0108 | 68 | model_artifact | high | minor | 依照本法第五十一条 |
| EXT-0109 | 69 | model_artifact | high | minor | 依照本法第五十一条、第五十七条 |
| EXT-0120 | 53 | model_artifact | high | minor | 依照本法第六编 |

> 注：EXT-0004/0005、EXT-0006/0007、EXT-0012/0013、EXT-0018、EXT-0078、EXT-0082、EXT-0115、EXT-0174、EXT-0181 等句中虽含「本法」内部引用，但同时存在真正的外部授权/例外，仍判为 `external_law_dependency`。

## 五、模型伪影：条件/例外错误归属

这些候选的引文本身不含外部法引用，但抽取器把相邻款项的条件或例外附到了本款。属于归属问题，须修正后剔除。

| 候选 | 条 | 判定 | 置信 | 严重 | 依据/说明 |
| --- | --- | --- | --- | --- | --- |
| EXT-0010 | 17 | model_artifact | high | minor | 条件误附：依据《中华人民共和国行政处罚法》的规定行使相对集中行政处罚权的行政机关 |
| EXT-0011 | 17 | model_artifact | high | minor | 条件误附：依据《中华人民共和国行政处罚法》的规定行使相对集中行政处罚权的行政机关 |
| EXT-0030 | 51 | model_artifact | high | minor | 条件误附：但是，法律另有规定的除外 |
| EXT-0042 | 50 | model_artifact | high | minor | 条件误附：但是，法律、法规、规章另有规定的，依照其规定 |
| EXT-0065 | 50 | model_artifact | high | minor | 条件误附：但是，法律、法规、规章另有规定的，依照其规定 |
| EXT-0166 | 180 | model_artifact | high | minor | 条件误附：法律另有规定的，依照其规定 |

## 六、普通提及（not_issue）

「依法」「依照法定」等为原则性合法性表述，未指向可定位的外部法条，不构成具体外部法依赖，也不宜计入外部依赖统计。

| 候选 | 条 | 判定 | 置信 | 严重 | 依据/说明 |
| --- | --- | --- | --- | --- | --- |
| EXT-0003 | 4 | not_issue | high | none | 依照法定的权限、范围、条件和程序 |
| EXT-0033 | 4 | not_issue | high | none | 依照法定的权限、范围、条件和程序 |
| EXT-0055 | 4 | not_issue | high | none | 依照法定的权限、范围、条件和程序 |
| EXT-0088 | 24 | not_issue | high | none | 依照法定程序 |
| EXT-0200 | 261 | not_issue | high | none | 依照法定程序 |

## 七、规范关系歧义（ambiguity）

以下候选涉及例外条款的射程争议：例外位于同条前款，是否覆盖本款存在解释空间。建议在语义层显式标注作用域，而非简单保留/剔除。

| 候选 | 条 | 判定 | 置信 | 严重 | 依据/说明 |
| --- | --- | --- | --- | --- | --- |
| EXT-0049 | 58 | ambiguity | medium | minor | 例外射程存疑 |
| EXT-0072 | 58 | ambiguity | medium | minor | 例外射程存疑 |

## 八、真正外部依赖的类型

### 8.1 指名法律（可精确定位）

| 候选 | 文档 | 条 | 被援引法律 |
| --- | --- | ---: | --- |
| EXT-0009 | administrative-compulsion-law-2011 | 17 | 《中华人民共和国行政处罚法》 |
| EXT-0023 | administrative-compulsion-law-2011 | 38 | 《中华人民共和国民事诉讼法》 |
| EXT-0028 | administrative-compulsion-law-2011 | 48 | 《中华人民共和国拍卖法》 |
| EXT-0032 | administrative-compulsion-law-2011 | 60 | 《中华人民共和国拍卖法》 |
| EXT-0053 | administrative-licensing-law-2003 | 76 | 《国家赔偿法》 |
| EXT-0076 | administrative-licensing-law-2019 | 76 | 《国家赔偿法》 |
| EXT-0102 | administrative-punishment-law-2021 | 61 | 《中华人民共和国民事诉讼法》 |
| EXT-0112 | administrative-punishment-law-2021 | 72 | 《中华人民共和国行政强制法》 |

### 8.2 概括授权 / 例外（须补注具体条文）

占绝大多数，形如「法律、行政法规另有规定的，依照其规定」「依照有关法律、行政法规的规定」「法律另有规定的除外」。这些是真实的外部依赖，但现有语义层只记录了「有引用」，未记录「指向哪一部法、哪一条」。建议对其建立可解析的外部引用边，优先级按事项归类（行政处罚、行政许可、行政强制、物权变动、征收征用、时效等）。

### 8.3 构成性引用

如《民法典》「法律规定属于国家所有的 X，属于国家所有」「物权的种类和内容，由法律规定」「诉讼时效的期间……由法律规定」「沉默只有在有法律规定……时，才可以视为意思表示」。此类引用决定规范的构成要件或权利归属，缺少外部法即无法适用，属强依赖。

## 九、重复实例

以下候选与另一候选来自同一句，被抽成两条规范（同引文、不同 modal 或 root 序号）。外部依赖本身成立，但实例重复应在数据层去重。

| 重复实例 | 对应实例 | 文档 | 条 |
| --- | --- | --- | ---: |
| EXT-0005 | EXT-0004 | administrative-compulsion-law-2011 | 10 |
| EXT-0007 | EXT-0006 | administrative-compulsion-law-2011 | 11 |
| EXT-0011 | EXT-0010 | administrative-compulsion-law-2011 | 17 |
| EXT-0013 | EXT-0012 | administrative-compulsion-law-2011 | 20 |
| EXT-0017 | EXT-0016 | administrative-compulsion-law-2011 | 29 |
| EXT-0035 | EXT-0034 | administrative-licensing-law-2003 | 9 |
| EXT-0058 | EXT-0057 | administrative-licensing-law-2019 | 9 |
| EXT-0080 | EXT-0079 | administrative-punishment-law-2021 | 11 |
| EXT-0093 | EXT-0092 | administrative-punishment-law-2021 | 41 |
| EXT-0144 | EXT-0143 | civil-code-2020 | 117 |
| EXT-0159 | EXT-0158 | civil-code-2020 | 161 |
| EXT-0184 | EXT-0183 | civil-code-2020 | 243 |
| EXT-0187 | EXT-0186 | civil-code-2020 | 245 |

## 十、需要协调者注意的争议项

1. **条件误附的判定边界**（EXT-0010/0011、EXT-0030、EXT-0042/0065、EXT-0166）：这些候选的引用确实出现在同条其他款项，但不应附加到本款。若协调者采用「整条继承」而非「逐款归属」的口径，它们可能被视为继承性外部依赖；本报告按 SEMANTIC_V2「支持前款指代继承」但要求条件与本款主体/动作相容的原则，判为 `model_artifact`。
2. **同条首句条件的归属**（EXT-0037/0060、EXT-0083/0084/0085、EXT-0094/0095、EXT-0172、EXT-0189）：条件位于同条首句或前款，是否构成本款的适用条件存在解释空间。本报告认为其方向正确故判为外部依赖（置信 medium），但建议语义层显式记录条件作用域。
3. **例外射程歧义**（EXT-0049/0072）：第五十八条第一款的收费例外是否覆盖第二款的申请书格式文本，属真实规范关系歧义，宜由法解释而非数据修正解决。
4. **「依法 / 法定」的边界**（EXT-0003/0033/0055、EXT-0088、EXT-0200）：本报告将其判为普通提及（`not_issue`）。若协调者希望把所有「依法」都纳入外部依赖，则会改变本批约 5 项的口径，但不影响其余 195 项。
5. **重复实例**：13 组同句重复。若下游按实例计数做统计，需先去重，否则外部依赖数会虚高。

## 十一、全量明细

| 候选 | 文档 | 条 | 判定 | 置信 | 严重 | 依据/说明 |
| --- | --- | ---: | --- | --- | --- | --- |
| EXT-0001 | administrative-compulsion-law-2011 | 3 | external_law_dependency | high | none | 有关法律、行政法规（如突发事件应对法等） |
| EXT-0002 | administrative-compulsion-law-2011 | 3 | external_law_dependency | high | none | 有关法律、行政法规（金融审慎监管、进出境技术监控规定） |
| EXT-0003 | administrative-compulsion-law-2011 | 4 | not_issue | high | none | 依照法定的权限、范围、条件和程序 |
| EXT-0004 | administrative-compulsion-law-2011 | 10 | external_law_dependency | high | none | 法律（是否已制定法律、应由法律规定的事项） |
| EXT-0005 | administrative-compulsion-law-2011 | 10 | external_law_dependency | high | none | 法律（是否已制定法律、应由法律规定的事项） |
| EXT-0006 | administrative-compulsion-law-2011 | 11 | external_law_dependency | high | none | 法律（对行政法规的授权） |
| EXT-0007 | administrative-compulsion-law-2011 | 11 | external_law_dependency | high | none | 法律（对行政法规的授权） |
| EXT-0008 | administrative-compulsion-law-2011 | 16 | external_law_dependency | high | none | 法律、法规 |
| EXT-0009 | administrative-compulsion-law-2011 | 17 | external_law_dependency | high | none | 中华人民共和国行政处罚法 |
| EXT-0010 | administrative-compulsion-law-2011 | 17 | model_artifact | high | minor | 条件误附：依据《中华人民共和国行政处罚法》的规定行使相对集中行政处罚权的行政机关 |
| EXT-0011 | administrative-compulsion-law-2011 | 17 | model_artifact | high | minor | 条件误附：依据《中华人民共和国行政处罚法》的规定行使相对集中行政处罚权的行政机关 |
| EXT-0012 | administrative-compulsion-law-2011 | 20 | external_law_dependency | high | none | 法律（限制人身自由的措施授权） |
| EXT-0013 | administrative-compulsion-law-2011 | 20 | external_law_dependency | high | none | 法律（限制人身自由的措施授权） |
| EXT-0014 | administrative-compulsion-law-2011 | 20 | external_law_dependency | high | none | 法律（其他程序） |
| EXT-0015 | administrative-compulsion-law-2011 | 25 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0016 | administrative-compulsion-law-2011 | 29 | external_law_dependency | high | none | 法律（可实施冻结的行政机关） |
| EXT-0017 | administrative-compulsion-law-2011 | 29 | external_law_dependency | high | none | 法律（可实施冻结的行政机关） |
| EXT-0018 | administrative-compulsion-law-2011 | 30 | external_law_dependency | high | none | 法律（冻结的条件与机关） |
| EXT-0019 | administrative-compulsion-law-2011 | 30 | external_law_dependency | high | none | 法律（有权冻结的机关范围） |
| EXT-0020 | administrative-compulsion-law-2011 | 31 | external_law_dependency | high | none | 法律（冻结的授权） |
| EXT-0021 | administrative-compulsion-law-2011 | 32 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0022 | administrative-compulsion-law-2011 | 34 | model_artifact | high | minor | 依照本章规定 |
| EXT-0023 | administrative-compulsion-law-2011 | 38 | external_law_dependency | high | none | 中华人民共和国民事诉讼法 |
| EXT-0024 | administrative-compulsion-law-2011 | 46 | model_artifact | high | minor | 依照本法第四十五条 |
| EXT-0025 | administrative-compulsion-law-2011 | 46 | model_artifact | high | minor | 依照本法第三章 |
| EXT-0026 | administrative-compulsion-law-2011 | 47 | external_law_dependency | high | none | 法律（可决定划拨的行政机关） |
| EXT-0027 | administrative-compulsion-law-2011 | 47 | external_law_dependency | high | none | 法律（有权划拨的机关范围） |
| EXT-0028 | administrative-compulsion-law-2011 | 48 | external_law_dependency | high | none | 中华人民共和国拍卖法 |
| EXT-0029 | administrative-compulsion-law-2011 | 51 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0030 | administrative-compulsion-law-2011 | 51 | model_artifact | high | minor | 条件误附：但是，法律另有规定的除外 |
| EXT-0031 | administrative-compulsion-law-2011 | 53 | model_artifact | high | minor | 依照本章规定 |
| EXT-0032 | administrative-compulsion-law-2011 | 60 | external_law_dependency | high | none | 中华人民共和国拍卖法 |
| EXT-0033 | administrative-licensing-law-2003 | 4 | not_issue | high | none | 依照法定的权限、范围、条件和程序 |
| EXT-0034 | administrative-licensing-law-2003 | 9 | external_law_dependency | high | none | 法律、法规（许可转让条件） |
| EXT-0035 | administrative-licensing-law-2003 | 9 | external_law_dependency | high | none | 法律、法规（许可转让条件） |
| EXT-0036 | administrative-licensing-law-2003 | 24 | external_law_dependency | high | none | 法律、法规、规章（委托依据） |
| EXT-0037 | administrative-licensing-law-2003 | 24 | external_law_dependency | medium | none | 法律、法规、规章（委托依据，同条首句） |
| EXT-0038 | administrative-licensing-law-2003 | 42 | external_law_dependency | high | none | 法律、法规（例外规定） |
| EXT-0039 | administrative-licensing-law-2003 | 42 | model_artifact | high | minor | 依照本法第二十六条 |
| EXT-0040 | administrative-licensing-law-2003 | 43 | external_law_dependency | high | none | 法律、法规（例外规定） |
| EXT-0041 | administrative-licensing-law-2003 | 50 | external_law_dependency | high | none | 法律、法规、规章（例外规定） |
| EXT-0042 | administrative-licensing-law-2003 | 50 | model_artifact | high | minor | 条件误附：但是，法律、法规、规章另有规定的，依照其规定 |
| EXT-0043 | administrative-licensing-law-2003 | 53 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0044 | administrative-licensing-law-2003 | 53 | external_law_dependency | high | none | 有关法律、行政法规（招标拍卖程序） |
| EXT-0045 | administrative-licensing-law-2003 | 54 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0046 | administrative-licensing-law-2003 | 56 | model_artifact | high | minor | 依照本法第三十四条第三款 |
| EXT-0047 | administrative-licensing-law-2003 | 57 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0048 | administrative-licensing-law-2003 | 58 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0049 | administrative-licensing-law-2003 | 58 | ambiguity | medium | minor | 例外射程存疑 |
| EXT-0050 | administrative-licensing-law-2003 | 59 | external_law_dependency | high | none | 法律、行政法规（收费依据） |
| EXT-0051 | administrative-licensing-law-2003 | 66 | external_law_dependency | high | none | 有关法律、行政法规（处理依据） |
| EXT-0052 | administrative-licensing-law-2003 | 69 | model_artifact | high | minor | 依照本条第一款 |
| EXT-0053 | administrative-licensing-law-2003 | 76 | external_law_dependency | high | none | 国家赔偿法 |
| EXT-0054 | administrative-licensing-law-2003 | 83 | model_artifact | high | minor | 依照本法规定 |
| EXT-0055 | administrative-licensing-law-2019 | 4 | not_issue | high | none | 依照法定的权限、范围、条件和程序 |
| EXT-0056 | administrative-licensing-law-2019 | 5 | external_law_dependency | high | none | 法律（保密义务例外） |
| EXT-0057 | administrative-licensing-law-2019 | 9 | external_law_dependency | high | none | 法律、法规（许可转让条件） |
| EXT-0058 | administrative-licensing-law-2019 | 9 | external_law_dependency | high | none | 法律、法规（许可转让条件） |
| EXT-0059 | administrative-licensing-law-2019 | 24 | external_law_dependency | high | none | 法律、法规、规章（委托依据） |
| EXT-0060 | administrative-licensing-law-2019 | 24 | external_law_dependency | medium | none | 法律、法规、规章（委托依据，同条首句） |
| EXT-0061 | administrative-licensing-law-2019 | 42 | external_law_dependency | high | none | 法律、法规（例外规定） |
| EXT-0062 | administrative-licensing-law-2019 | 42 | model_artifact | high | minor | 依照本法第二十六条 |
| EXT-0063 | administrative-licensing-law-2019 | 43 | external_law_dependency | high | none | 法律、法规（例外规定） |
| EXT-0064 | administrative-licensing-law-2019 | 50 | external_law_dependency | high | none | 法律、法规、规章（例外规定） |
| EXT-0065 | administrative-licensing-law-2019 | 50 | model_artifact | high | minor | 条件误附：但是，法律、法规、规章另有规定的，依照其规定 |
| EXT-0066 | administrative-licensing-law-2019 | 53 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0067 | administrative-licensing-law-2019 | 53 | external_law_dependency | high | none | 有关法律、行政法规（招标拍卖程序） |
| EXT-0068 | administrative-licensing-law-2019 | 54 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0069 | administrative-licensing-law-2019 | 56 | model_artifact | high | minor | 依照本法第三十四条第三款 |
| EXT-0070 | administrative-licensing-law-2019 | 57 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0071 | administrative-licensing-law-2019 | 58 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0072 | administrative-licensing-law-2019 | 58 | ambiguity | medium | minor | 例外射程存疑 |
| EXT-0073 | administrative-licensing-law-2019 | 59 | external_law_dependency | high | none | 法律、行政法规（收费依据） |
| EXT-0074 | administrative-licensing-law-2019 | 66 | external_law_dependency | high | none | 有关法律、行政法规（处理依据） |
| EXT-0075 | administrative-licensing-law-2019 | 69 | model_artifact | high | minor | 依照本条第一款 |
| EXT-0076 | administrative-licensing-law-2019 | 76 | external_law_dependency | high | none | 国家赔偿法 |
| EXT-0077 | administrative-licensing-law-2019 | 83 | model_artifact | high | minor | 依照本法规定 |
| EXT-0078 | administrative-punishment-law-2021 | 4 | external_law_dependency | high | none | 法律、法规、规章（处罚设定） |
| EXT-0079 | administrative-punishment-law-2021 | 11 | external_law_dependency | high | none | 法律（处罚行为、种类、幅度） |
| EXT-0080 | administrative-punishment-law-2021 | 11 | external_law_dependency | high | none | 法律（处罚行为、种类、幅度） |
| EXT-0081 | administrative-punishment-law-2021 | 18 | external_law_dependency | high | none | 法律（限制人身自由处罚的机关） |
| EXT-0082 | administrative-punishment-law-2021 | 20 | external_law_dependency | high | none | 法律、法规、规章（委托依据） |
| EXT-0083 | administrative-punishment-law-2021 | 20 | external_law_dependency | medium | none | 法律、法规、规章（委托依据，同条首句） |
| EXT-0084 | administrative-punishment-law-2021 | 20 | external_law_dependency | medium | none | 法律、法规、规章（委托依据，同条首句） |
| EXT-0085 | administrative-punishment-law-2021 | 20 | external_law_dependency | medium | none | 法律、法规、规章（委托依据，同条首句） |
| EXT-0086 | administrative-punishment-law-2021 | 22 | external_law_dependency | high | none | 法律、行政法规、部门规章（例外规定） |
| EXT-0087 | administrative-punishment-law-2021 | 23 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0088 | administrative-punishment-law-2021 | 24 | not_issue | high | none | 依照法定程序 |
| EXT-0089 | administrative-punishment-law-2021 | 28 | external_law_dependency | high | none | 法律、行政法规、部门规章（违法所得计算） |
| EXT-0090 | administrative-punishment-law-2021 | 33 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0091 | administrative-punishment-law-2021 | 36 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0092 | administrative-punishment-law-2021 | 41 | external_law_dependency | high | none | 法律、行政法规（电子监控） |
| EXT-0093 | administrative-punishment-law-2021 | 41 | external_law_dependency | high | none | 法律、行政法规（电子监控） |
| EXT-0094 | administrative-punishment-law-2021 | 41 | external_law_dependency | medium | none | 法律、行政法规（电子监控，同条条件） |
| EXT-0095 | administrative-punishment-law-2021 | 41 | external_law_dependency | medium | none | 法律、行政法规（电子监控，同条条件） |
| EXT-0096 | administrative-punishment-law-2021 | 42 | external_law_dependency | high | none | 法律（执法人员人数例外） |
| EXT-0097 | administrative-punishment-law-2021 | 51 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0098 | administrative-punishment-law-2021 | 53 | model_artifact | high | minor | 依照本法第六十七条至第六十九条 |
| EXT-0099 | administrative-punishment-law-2021 | 54 | external_law_dependency | high | none | 法律、法规（检查依据） |
| EXT-0100 | administrative-punishment-law-2021 | 59 | model_artifact | high | minor | 依照本法第五十七条 |
| EXT-0101 | administrative-punishment-law-2021 | 60 | external_law_dependency | high | none | 法律、法规、规章（例外规定） |
| EXT-0102 | administrative-punishment-law-2021 | 61 | external_law_dependency | high | none | 中华人民共和国民事诉讼法 |
| EXT-0103 | administrative-punishment-law-2021 | 62 | model_artifact | high | minor | 依照本法第四十四条、第四十五条 |
| EXT-0104 | administrative-punishment-law-2021 | 65 | model_artifact | high | minor | 依照本法第五十七条 |
| EXT-0105 | administrative-punishment-law-2021 | 67 | model_artifact | high | minor | 依照本法第六十八条、第六十九条 |
| EXT-0106 | administrative-punishment-law-2021 | 67 | model_artifact | high | minor | （条件中）依照本法第六十八条、第六十九条 |
| EXT-0107 | administrative-punishment-law-2021 | 67 | model_artifact | high | minor | （条件中）依照本法第六十八条、第六十九条 |
| EXT-0108 | administrative-punishment-law-2021 | 68 | model_artifact | high | minor | 依照本法第五十一条 |
| EXT-0109 | administrative-punishment-law-2021 | 69 | model_artifact | high | minor | 依照本法第五十一条、第五十七条 |
| EXT-0110 | administrative-punishment-law-2021 | 72 | external_law_dependency | high | none | 法律（拍卖、处理依据） |
| EXT-0111 | administrative-punishment-law-2021 | 72 | external_law_dependency | high | none | 法律（其他强制执行方式） |
| EXT-0112 | administrative-punishment-law-2021 | 72 | external_law_dependency | high | none | 中华人民共和国行政强制法 |
| EXT-0113 | administrative-punishment-law-2021 | 73 | external_law_dependency | high | none | 法律（执行不停止的例外） |
| EXT-0114 | administrative-punishment-law-2021 | 73 | external_law_dependency | high | none | 法律（暂缓执行情形） |
| EXT-0115 | administrative-punishment-law-2021 | 84 | external_law_dependency | high | none | 法律（域外适用例外） |
| EXT-0116 | civil-code-2020 | 10 | external_law_dependency | medium | none | 法律（民事纠纷的法律渊源） |
| EXT-0117 | civil-code-2020 | 11 | external_law_dependency | high | none | 其他法律（特别规定） |
| EXT-0118 | civil-code-2020 | 12 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0119 | civil-code-2020 | 31 | external_law_dependency | high | none | 法律（有关组织） |
| EXT-0120 | civil-code-2020 | 53 | model_artifact | high | minor | 依照本法第六编 |
| EXT-0121 | civil-code-2020 | 58 | external_law_dependency | high | none | 法律、行政法规 |
| EXT-0122 | civil-code-2020 | 58 | external_law_dependency | high | none | 法律、行政法规（批准） |
| EXT-0123 | civil-code-2020 | 61 | external_law_dependency | high | none | 法律（或法人章程） |
| EXT-0124 | civil-code-2020 | 62 | external_law_dependency | high | none | 法律（或法人章程） |
| EXT-0125 | civil-code-2020 | 68 | external_law_dependency | high | none | 法律（其他原因） |
| EXT-0126 | civil-code-2020 | 68 | external_law_dependency | high | none | 法律、行政法规（批准） |
| EXT-0127 | civil-code-2020 | 69 | external_law_dependency | high | none | 法律（其他情形） |
| EXT-0128 | civil-code-2020 | 70 | external_law_dependency | high | none | 法律、行政法规（例外规定） |
| EXT-0129 | civil-code-2020 | 71 | external_law_dependency | high | none | 有关法律（清算程序） |
| EXT-0130 | civil-code-2020 | 72 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0131 | civil-code-2020 | 74 | external_law_dependency | high | none | 法律、行政法规（登记） |
| EXT-0132 | civil-code-2020 | 89 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0133 | civil-code-2020 | 89 | external_law_dependency | high | none | 法律、行政法规（或法人章程） |
| EXT-0134 | civil-code-2020 | 92 | external_law_dependency | high | none | 法律、行政法规（宗教活动场所） |
| EXT-0135 | civil-code-2020 | 99 | external_law_dependency | high | none | 法律、行政法规（农村集体经济组织） |
| EXT-0136 | civil-code-2020 | 100 | external_law_dependency | high | none | 法律、行政法规（合作经济组织） |
| EXT-0137 | civil-code-2020 | 103 | external_law_dependency | high | none | 法律（登记） |
| EXT-0138 | civil-code-2020 | 103 | external_law_dependency | high | none | 法律、行政法规（批准） |
| EXT-0139 | civil-code-2020 | 104 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0140 | civil-code-2020 | 106 | external_law_dependency | high | none | 法律（其他情形） |
| EXT-0141 | civil-code-2020 | 115 | external_law_dependency | high | none | 法律（权利作为物权客体） |
| EXT-0142 | civil-code-2020 | 116 | external_law_dependency | high | none | 法律（物权种类和内容） |
| EXT-0143 | civil-code-2020 | 117 | external_law_dependency | high | none | 法律（征收权限和程序） |
| EXT-0144 | civil-code-2020 | 117 | external_law_dependency | high | none | 法律（征收权限和程序） |
| EXT-0145 | civil-code-2020 | 123 | external_law_dependency | high | none | 法律（其他客体） |
| EXT-0146 | civil-code-2020 | 126 | external_law_dependency | high | none | 法律（其他民事权利和利益） |
| EXT-0147 | civil-code-2020 | 127 | external_law_dependency | high | none | 法律（数据、网络虚拟财产保护） |
| EXT-0148 | civil-code-2020 | 128 | external_law_dependency | high | none | 法律（特殊主体保护） |
| EXT-0149 | civil-code-2020 | 129 | external_law_dependency | high | none | 法律（事件、其他取得方式） |
| EXT-0150 | civil-code-2020 | 131 | external_law_dependency | high | none | 法律（义务） |
| EXT-0151 | civil-code-2020 | 134 | external_law_dependency | high | none | 法律（或章程） |
| EXT-0152 | civil-code-2020 | 136 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0153 | civil-code-2020 | 136 | external_law_dependency | high | none | 法律（变更、解除的依据） |
| EXT-0154 | civil-code-2020 | 138 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0155 | civil-code-2020 | 140 | external_law_dependency | high | none | 法律（沉默视为意思表示） |
| EXT-0156 | civil-code-2020 | 146 | external_law_dependency | high | none | 有关法律（隐藏行为效力） |
| EXT-0157 | civil-code-2020 | 157 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0158 | civil-code-2020 | 161 | external_law_dependency | high | none | 法律（不得代理） |
| EXT-0159 | civil-code-2020 | 161 | external_law_dependency | high | none | 法律（不得代理） |
| EXT-0160 | civil-code-2020 | 163 | external_law_dependency | high | none | 法律（法定代理权） |
| EXT-0161 | civil-code-2020 | 175 | external_law_dependency | high | none | 法律（其他情形） |
| EXT-0162 | civil-code-2020 | 176 | external_law_dependency | high | none | 法律（或当事人约定） |
| EXT-0163 | civil-code-2020 | 178 | external_law_dependency | high | none | 法律（或当事人约定，连带责任） |
| EXT-0164 | civil-code-2020 | 179 | external_law_dependency | high | none | 法律（惩罚性赔偿） |
| EXT-0165 | civil-code-2020 | 180 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0166 | civil-code-2020 | 180 | model_artifact | high | minor | 条件误附：法律另有规定的，依照其规定 |
| EXT-0167 | civil-code-2020 | 188 | external_law_dependency | high | none | 法律（诉讼时效例外） |
| EXT-0168 | civil-code-2020 | 188 | external_law_dependency | high | none | 法律（诉讼时效例外） |
| EXT-0169 | civil-code-2020 | 197 | external_law_dependency | high | none | 法律（诉讼时效期间、计算方法等） |
| EXT-0170 | civil-code-2020 | 198 | external_law_dependency | high | none | 法律（仲裁时效） |
| EXT-0171 | civil-code-2020 | 199 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0172 | civil-code-2020 | 199 | external_law_dependency | medium | none | 法律（存续期间的例外） |
| EXT-0173 | civil-code-2020 | 201 | external_law_dependency | high | none | 法律（或当事人约定） |
| EXT-0174 | civil-code-2020 | 204 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0175 | civil-code-2020 | 208 | external_law_dependency | high | none | 法律（登记） |
| EXT-0176 | civil-code-2020 | 208 | external_law_dependency | high | none | 法律（交付） |
| EXT-0177 | civil-code-2020 | 209 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0178 | civil-code-2020 | 214 | external_law_dependency | high | none | 法律（登记生效） |
| EXT-0179 | civil-code-2020 | 215 | external_law_dependency | high | none | 法律（例外或当事人约定） |
| EXT-0180 | civil-code-2020 | 224 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0181 | civil-code-2020 | 232 | external_law_dependency | high | none | 法律（登记） |
| EXT-0182 | civil-code-2020 | 242 | external_law_dependency | high | none | 法律（国家专有） |
| EXT-0183 | civil-code-2020 | 243 | external_law_dependency | high | none | 法律（征收权限和程序） |
| EXT-0184 | civil-code-2020 | 243 | external_law_dependency | high | none | 法律（征收权限和程序） |
| EXT-0185 | civil-code-2020 | 244 | external_law_dependency | high | none | 法律（征收权限和程序） |
| EXT-0186 | civil-code-2020 | 245 | external_law_dependency | high | none | 法律（征用权限和程序） |
| EXT-0187 | civil-code-2020 | 245 | external_law_dependency | high | none | 法律（征用权限和程序） |
| EXT-0188 | civil-code-2020 | 246 | external_law_dependency | high | none | 法律（国家所有范围） |
| EXT-0189 | civil-code-2020 | 246 | external_law_dependency | medium | none | 法律（国家所有范围，同条前款） |
| EXT-0190 | civil-code-2020 | 246 | external_law_dependency | high | none | 法律（例外规定） |
| EXT-0191 | civil-code-2020 | 249 | external_law_dependency | high | none | 法律（国家所有土地） |
| EXT-0192 | civil-code-2020 | 250 | external_law_dependency | high | none | 法律（集体所有例外） |
| EXT-0193 | civil-code-2020 | 251 | external_law_dependency | high | none | 法律（野生动植物资源国家所有） |
| EXT-0194 | civil-code-2020 | 253 | external_law_dependency | high | none | 法律（文物国家所有） |
| EXT-0195 | civil-code-2020 | 254 | external_law_dependency | high | none | 法律（基础设施国家所有） |
| EXT-0196 | civil-code-2020 | 255 | external_law_dependency | high | none | 法律和国务院规定（处分） |
| EXT-0197 | civil-code-2020 | 256 | external_law_dependency | high | none | 法律和国务院规定（收益、处分） |
| EXT-0198 | civil-code-2020 | 257 | external_law_dependency | high | none | 法律、行政法规（出资人职责） |
| EXT-0199 | civil-code-2020 | 260 | external_law_dependency | high | none | 法律（集体所有） |
| EXT-0200 | civil-code-2020 | 261 | not_issue | high | none | 依照法定程序 |
