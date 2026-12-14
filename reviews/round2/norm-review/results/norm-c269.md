# norm-c269 规范实例逐条复核报告

## 一、范围、依据与版本边界

- 复核对象：[norm-c269.jsonl](<../slices-compact/norm-c269.jsonl>) 全部 **78** 个实例，norm_id 唯一、顺序完整，覆盖《中华人民共和国立法法》2023年修正文本第97—120条。
- 原文与库存：逐条核对 [legislation-law-2023.json](<../../../data/normalized/legislation-law-2023.json>) 对应条文及 [inventory_v2.json](<../../../data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。程序校验确认 **78/78 原 quote 均为对应 normalized 条文的连续子串，且与 inventory span.quote 逐字一致**；全部为 `region=main`、`table={}`。
- 交叉材料：已读取 [major-defects.md](<../../legal-experts/major-defects.md>)、[major-defects.json](<../../legal-experts/major-defects.json>)、[skipped-fragments.md](<../../legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../legal-experts/skipped-fragments.json>)。REP-0019 直接涉及第111条；本片 root-299、301 经复核确认正确，root-300、302 修正“根据需要”混入动作及对象清单缺失。skipped-fragments 报告未列出本文档，inventory 中本文档 `skipped_fragments=[]`，无附件/表格恢复。
- 官方法源：[国家法律法规数据库《中华人民共和国立法法》](<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E7%AB%8B%E6%B3%95%E6%B3%95&id=ff808181865edc140186d9d6f1cb2503>)。normalized 元数据为 `official_status=有效`、published=2023-03-13、effective=2023-03-15；本轮按仓内2023年文本复核，未以其他版本替换条文。
- 仅写本报告及 [norm-c269.jsonl](<norm-c269.jsonl>)；未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 70 |
| rejected | 6 |
| needs_legal_review | 0 |
| **合计** | **78** |

| 置信度 | 数量 |
|---|---:|
| high | 75 |
| medium | 3 |
| low | 0 |

修正字段分布（仅对 corrected 行比较，同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 20 |
| actor_role | 55 |
| action_key | 57 |
| consequence | 5 |
| stage | 23 |
| priority | 0 |
| conditions | 65 |
| exceptions | 1 |
| time_scope | 14 |
| inherited_from | 26 |
| quote | 1 |
| table | 0 |

修正后模态分布：duty=23，effect=7，permission=9，power=2，procedure=16，prohibition=3，right=10。
修正后阶段分布：general=43，record_review=27。

## 三、主要复核结论

1. **效力与适用规则重分层**：第97—104条的标准文本、效力层级、同等效力、特别/新规定优先使用 effect 或 procedure；“不溯及既往”改为 prohibition，并把保护权利和利益的特别规定纳入 exceptions/priority=exception。
2. **裁决与改变撤销权限还原真实主体**：第105—108条恢复全国人大常委会、国务院、有关机关、制定机关、省级人大、地方人大常委会、授权机关等主体；第108条引导句拒绝，具体权限按项保留。
3. **第107条五项事由合并**：root-268—272 仅是改变/撤销事由清单成员，无独立规范谓语，全部拒绝并并入 root-267；root-267 的 corrected_quote 扩展为第107条全文，应用时须同步扩展 span.end 至175。
4. **备案义务主体与期限结构化**：第109条把规范文本改为制定机关/报送机关，所有备案实例补“公布后的三十日内”或“报送备案时”，阶段统一为 record_review。
5. **第111条专家缺陷落地**：root-299、301 确认正确；root-300、302 均为 permission/record_review，专项审查条件含“根据需要”，并分别继承本款对象清单；第二款不含行政法规。
6. **审查程序阶段纠正**：第110—115条由 general 改为 record_review；第112条恢复完整审查机关、两个月反馈、审查终止和不予修改废止后的撤销议案建议。
7. **附则主体与模态纠正**：第116—120条恢复制定机关、中央军事委员会、武装部队机关、国家监察委员会、最高人民法院/最高人民检察院等主体；军事法规制定、监察法规制定用 power，施行日期用 effect。

## 四、拆分、合并与拒绝

### 4.1 建议拆分

- root-247：宪法最高效力（effect）与各类规范不得抵触（prohibition）拆分；本行承载禁止规范，最高效力放入 consequence。
- root-296、297：提出审查要求/建议（permission）与接受审查机关进行审查、提出意见（procedure/duty）拆分；后续审查放入 consequence。
- root-318：国家监察委员会制定监察法规（power）与报全国人大常委会备案（duty/record_review）拆分；备案放入 consequence。

### 4.2 合并与拒绝

- root-268—272 → root-267：五项改变/撤销事由并入主干 conditions 和 corrected_quote。
- root-273：第108条权限清单引导句，无独立主体和规范谓语，拒绝；具体权限由 root-274—284 承载。
- 同span但不同动作/模态的 root-274/275、root-276/277/278、root-283/284、root-296/297、root-303/304/305、root-308/309、root-311/312 均保留为独立实例，不按重复删除。

## 五、需工程修复清单与回归断言

1. 第98条禁止抵触主体必须含全部五类规范的制定机关，不得仅标“地方性法规”。
2. 第103条主体应为法律适用机关；root-256 必须继承 root-255 的“同一机关”语境。
3. 第104条例外文本必须完整保留“为了更好地保护公民、法人和其他组织的权利和利益而作的特别规定”，不得仅存“除外”。
4. 第106条 root-264 的提请主体必须为国务院，不得为部门；root-262/263/264 应共享冲突与不能确定适用条件。
5. 第107条事由项不得独立成规范；第108条引导句不得作为规范实例。
6. 第109条所有备案实例主体不得为规范文本，期限必须保留“公布后的三十日内”；第119条司法解释备案则保留“自公布之日起三十日内”。
7. 第111条四项实例均须为 permission/record_review；专项审查条件含“根据需要”；第二款对象不得含行政法规。
8. 第112—115条阶段均须为 record_review；第112条两个月期限与完整审查主体不得丢失。
9. 第118条制定监察法规与报备案须分模态；第120条生效日期按原文保留为2000年7月1日。

## 六、需仲裁与置信度说明

- `needs_legal_review=0`。本片实体规范均可由仓内官方法源确定。
- 3个 medium 项：root-298（省略主语承前认定为常委会工作机构）、root-306（审查终止按程序性法律效果概括）、root-313（清理职责按 duty 概括）。均为字段建模口径，不是条文含义不明。
- 所有原引文准确；唯一 corrected_quote 为 root-267 扩展第107条全文。table 全部确认为空对象，无 corrected_table。

## 七、78条逐条覆盖索引

下表 norm_id 省略共同前缀 `legislation-law-2023-`；完整字段见 [norm-c269.jsonl](<norm-c269.jsonl>)。

| # | norm_id 后缀 | 条 | verdict | confidence | 修正后语义/处理 |
|---:|---|---:|---|---|---|
| 1 | `a97-p2-root-246` | 97 | corrected | high | effect / 在国务院公报或者部门公报和地方人民政府公报上刊登的规章文本 / 为标准文本 / general |
| 2 | `a98-p0-root-247` | 98 | corrected | high | prohibition / 法律、行政法规、地方性法规、自治条例和单行条例、规章的制定机关 / 同宪法相抵触 / general；consequence=宪法具有最高的法律效力 |
| 3 | `a99-p0-root-248` | 99 | corrected | high | effect / 法律 / 效力高于行政法规、地方性法规、规章 / general |
| 4 | `a99-p1-root-249` | 99 | corrected | high | effect / 行政法规 / 效力高于地方性法规、规章 / general |
| 5 | `a100-p0-root-250` | 100 | corrected | high | effect / 地方性法规 / 效力高于本级和下级地方政府规章 / general |
| 6 | `a100-p1-root-251` | 100 | corrected | high | effect / 省、自治区的人民政府制定的规章 / 效力高于本行政区域内的设区的市、自治州的人民政府制定的规章 / general |
| 7 | `a101-p0-root-252` | 101 | corrected | high | procedure / 自治条例和单行条例 / 在本自治地方适用自治条例和单行条例的规定 / general |
| 8 | `a101-p1-root-253` | 101 | corrected | high | procedure / 经济特区法规 / 在本经济特区适用经济特区法规的规定 / general |
| 9 | `a102-p0-root-254` | 102 | corrected | high | effect / 部门规章和地方政府规章 / 具有同等效力，在各自的权限范围内施行 / general |
| 10 | `a103-p0-root-255` | 103 | corrected | high | procedure / 法律适用机关 / 适用特别规定 / general |
| 11 | `a103-p0-root-256` | 103 | corrected | high | procedure / 法律适用机关 / 适用新的规定 / general |
| 12 | `a104-p0-root-257` | 104 | corrected | high | prohibition / 法律、行政法规、地方性法规、自治条例和单行条例、规章的适用机关 / 溯及既往 / general |
| 13 | `a105-p0-root-258` | 105 | corrected | high | procedure / 全国人民代表大会常务委员会 / 裁决 / general |
| 14 | `a105-p1-root-259` | 105 | corrected | high | procedure / 国务院 / 裁决 / general |
| 15 | `a106-p0-root-260` | 106 | corrected | high | procedure / 有关机关 / 依照下列规定的权限作出裁决 / general |
| 16 | `a106-p1-一-261` | 106 | corrected | high | procedure / 制定机关 / 裁决 / general |
| 17 | `a106-p2-二-262` | 106 | corrected | high | duty / 国务院 / 提出意见 / general |
| 18 | `a106-p2-二-263` | 106 | corrected | high | duty / 国务院 / 决定在该地方适用地方性法规的规定 / general |
| 19 | `a106-p2-二-264` | 106 | corrected | high | duty / 国务院 / 提请全国人民代表大会常务委员会裁决 / general |
| 20 | `a106-p3-三-265` | 106 | corrected | high | procedure / 国务院 / 裁决 / general |
| 21 | `a106-p4-root-266` | 106 | corrected | high | procedure / 全国人民代表大会常务委员会 / 裁决 / general |
| 22 | `a107-p0-root-267` | 107 | corrected | high | procedure / 有关机关 / 依照本法第一百零八条规定的权限予以改变或者撤销 / general |
| 23 | `a107-p1-一-268` | 107 | rejected | high | 拒绝；并入 a107-p0-root-267 |
| 24 | `a107-p2-二-269` | 107 | rejected | high | 拒绝；并入 a107-p0-root-267 |
| 25 | `a107-p3-三-270` | 107 | rejected | high | 拒绝；并入 a107-p0-root-267 |
| 26 | `a107-p4-四-271` | 107 | rejected | high | 拒绝；并入 a107-p0-root-267 |
| 27 | `a107-p5-五-272` | 107 | rejected | high | 拒绝；并入 a107-p0-root-267 |
| 28 | `a108-p0-root-273` | 108 | rejected | high | 拒绝；并入 a108-p1-一-274、a108-p1-一-275、a108-p2-二-276、a108-p2-二-277、a108-p2-二-278、a108-p3-三-279、a108-p4-四-280、a108-p5-五-281、a108-p6-六-282、a108-p7-七-283、a108-p7-七-284 |
| 29 | `a108-p1-一-274` | 108 | corrected | high | right / 全国人民代表大会 / 改变或者撤销它的常务委员会制定的法律 / general |
| 30 | `a108-p1-一-275` | 108 | corrected | high | right / 全国人民代表大会 / 撤销全国人民代表大会常务委员会批准的自治条例和单行条例 / general |
| 31 | `a108-p2-二-276` | 108 | corrected | high | right / 全国人民代表大会常务委员会 / 撤销行政法规 / general |
| 32 | `a108-p2-二-277` | 108 | corrected | high | right / 全国人民代表大会常务委员会 / 撤销地方性法规 / general |
| 33 | `a108-p2-二-278` | 108 | corrected | high | right / 全国人民代表大会常务委员会 / 撤销省、自治区、直辖市的人民代表大会常务委员会批准的自治条例和单行条例 / general |
| 34 | `a108-p3-三-279` | 108 | corrected | high | right / 国务院 / 改变或者撤销部门规章和地方政府规章 / general |
| 35 | `a108-p4-四-280` | 108 | corrected | high | right / 省、自治区、直辖市的人民代表大会 / 改变或者撤销它的常务委员会制定的和批准的地方性法规 / general |
| 36 | `a108-p5-五-281` | 108 | corrected | high | right / 地方人民代表大会常务委员会 / 撤销本级人民政府制定的规章 / general |
| 37 | `a108-p6-六-282` | 108 | corrected | high | right / 省、自治区的人民政府 / 改变或者撤销下一级人民政府制定的规章 / general |
| 38 | `a108-p7-七-283` | 108 | corrected | high | right / 授权机关 / 撤销被授权机关制定的法规 / general |
| 39 | `a108-p7-七-284` | 108 | corrected | high | permission / 授权机关 / 撤销授权 / general |
| 40 | `a109-p0-root-285` | 109 | corrected | high | duty / 行政法规、地方性法规、自治条例和单行条例、规章的制定机关 / 依照下列规定报有关机关备案 / record_review |
| 41 | `a109-p1-一-286` | 109 | corrected | high | duty / 国务院 / 报全国人民代表大会常务委员会备案 / record_review |
| 42 | `a109-p2-二-287` | 109 | corrected | high | duty / 省、自治区、直辖市的人民代表大会及其常务委员会 / 报全国人民代表大会常务委员会和国务院备案 / record_review |
| 43 | `a109-p2-二-288` | 109 | corrected | high | duty / 省、自治区的人民代表大会常务委员会 / 报全国人民代表大会常务委员会和国务院备案 / record_review |
| 44 | `a109-p3-三-289` | 109 | corrected | high | duty / 省、自治区、直辖市的人民代表大会常务委员会 / 报全国人民代表大会常务委员会和国务院备案 / record_review |
| 45 | `a109-p3-三-290` | 109 | corrected | high | duty / 省、自治区、直辖市的人民代表大会常务委员会 / 说明对法律、行政法规、地方性法规作出变通的情况 / record_review |
| 46 | `a109-p4-四-291` | 109 | corrected | high | duty / 国务院部门、地方人民政府 / 报国务院备案 / record_review |
| 47 | `a109-p4-四-292` | 109 | corrected | high | duty / 地方人民政府 / 同时报本级人民代表大会常务委员会备案 / record_review |
| 48 | `a109-p4-四-293` | 109 | corrected | high | duty / 设区的市、自治州的人民政府 / 同时报省、自治区的人民代表大会常务委员会和人民政府备案 / record_review |
| 49 | `a109-p5-五-294` | 109 | corrected | high | duty / 被授权机关 / 报授权决定规定的机关备案 / record_review |
| 50 | `a109-p5-五-295` | 109 | corrected | high | duty / 经济特区法规、浦东新区法规、海南自由贸易港法规的制定机关 / 说明变通的情况 / record_review |
| 51 | `a110-p0-root-296` | 110 | corrected | high | permission / 国务院、中央军事委员会、国家监察委员会、最高人民法院、最高人民检察院和各省、自治区、直辖市的人民代表大会常务委员会 / 向全国人民代表大会常务委员会书面提出进行审查的要求 / record_review；consequence=由全国人民代表大会有关的专门委员会和常务委员会工作机构进行审查、提出意见 |
| 52 | `a110-p1-root-297` | 110 | corrected | high | permission / 前款规定以外的其他国家机关和社会团体、企业事业组织以及公民 / 向全国人民代表大会常务委员会书面提出进行审查的建议 / record_review；consequence=由常务委员会工作机构进行审查 |
| 53 | `a110-p1-root-298` | 110 | corrected | medium | procedure / 常务委员会工作机构 / 送有关的专门委员会进行审查、提出意见 / record_review |
| 54 | `a111-p0-root-299` | 111 | confirmed_correct | high | 维持原实例 |
| 55 | `a111-p0-root-300` | 111 | corrected | high | permission / 全国人民代表大会专门委员会、常务委员会工作机构 / 进行专项审查 / record_review |
| 56 | `a111-p1-root-301` | 111 | confirmed_correct | high | 维持原实例 |
| 57 | `a111-p1-root-302` | 111 | corrected | high | permission / 国务院备案审查工作机构 / 进行专项审查 / record_review |
| 58 | `a112-p0-root-303` | 112 | corrected | high | permission / 全国人民代表大会专门委员会、常务委员会工作机构 / 向制定机关提出书面审查意见 / record_review |
| 59 | `a112-p0-root-304` | 112 | corrected | high | permission / 宪法和法律委员会与有关的专门委员会、常务委员会工作机构 / 召开联合审查会议，要求制定机关到会说明情况，再向制定机关提出书面审查意见 / record_review |
| 60 | `a112-p0-root-305` | 112 | corrected | high | duty / 制定机关 / 研究提出是否修改或者废止的意见，并向全国人民代表大会宪法和法律委员会、有关的专门委员会或者常务委员会工作机构反馈 / record_review |
| 61 | `a112-p1-root-306` | 112 | corrected | medium | procedure / 全国人民代表大会宪法和法律委员会、有关的专门委员会、常务委员会工作机构 / 终止审查 / record_review |
| 62 | `a112-p2-root-307` | 112 | corrected | high | duty / 全国人民代表大会宪法和法律委员会、有关的专门委员会、常务委员会工作机构 / 向委员长会议提出予以撤销的议案、建议 / record_review；consequence=由委员长会议决定提请常务委员会会议审议决定 |
| 63 | `a113-p0-root-308` | 113 | corrected | high | duty / 全国人民代表大会有关的专门委员会、常务委员会工作机构 / 按照规定要求将审查情况向提出审查建议的国家机关、社会团体、企业事业组织以及公民反馈 / record_review |
| 64 | `a113-p0-root-309` | 113 | corrected | high | permission / 全国人民代表大会有关的专门委员会、常务委员会工作机构 / 向社会公开审查情况 / record_review |
| 65 | `a114-p0-root-310` | 114 | corrected | high | procedure / 接受备案的机关 / 规定审查程序 / record_review |
| 66 | `a115-p0-root-311` | 115 | corrected | high | duty / 备案审查机关 / 建立健全备案审查衔接联动机制 / record_review |
| 67 | `a115-p0-root-312` | 115 | corrected | high | duty / 备案审查机关 / 及时移送有关机关处理 / record_review |
| 68 | `a116-p0-root-313` | 116 | corrected | medium | duty / 制定机关 / 进行清理 / general |
| 69 | `a117-p0-root-314` | 117 | corrected | high | power / 中央军事委员会 / 根据宪法和法律制定军事法规 / general |
| 70 | `a117-p1-root-315` | 117 | corrected | high | permission / 中国人民解放军各战区、军兵种和中国人民武装警察部队 / 制定军事规章 / general |
| 71 | `a117-p2-root-316` | 117 | corrected | high | procedure / 军事法规、军事规章 / 在武装力量内部实施 / general |
| 72 | `a117-p3-root-317` | 117 | corrected | high | procedure / 中央军事委员会 / 依照本法规定的原则规定军事法规、军事规章的制定、修改和废止办法 / general |
| 73 | `a118-p0-root-318` | 118 | corrected | high | power / 国家监察委员会 / 根据宪法和法律、全国人民代表大会常务委员会的有关决定制定监察法规 / general；consequence=报全国人民代表大会常务委员会备案 |
| 74 | `a119-p0-root-319` | 119 | corrected | high | duty / 最高人民法院、最高人民检察院 / 主要针对具体的法律条文，并符合立法的目的、原则和原意 / general |
| 75 | `a119-p0-root-320` | 119 | corrected | high | duty / 最高人民法院、最高人民检察院 / 向全国人民代表大会常务委员会提出法律解释的要求或者提出制定、修改有关法律的议案 / general |
| 76 | `a119-p1-root-321` | 119 | corrected | high | duty / 最高人民法院、最高人民检察院 / 报全国人民代表大会常务委员会备案 / record_review |
| 77 | `a119-p2-root-322` | 119 | corrected | high | prohibition / 最高人民法院、最高人民检察院以外的审判机关和检察机关 / 作出具体应用法律的解释 / general |
| 78 | `a120-p0-root-323` | 120 | corrected | high | effect / 本法 / 自2000年7月1日起施行 / general |

## 八、保护性校验

- 输出 JSONL 共78行，norm_id 与输入78/78一致、顺序一致且无重复。
- corrected=70 行均含完整 corrected_template 与 corrected_applicability；confirmed_correct/rejected 的修正对象为 null。
- 修正模板ID唯一；所有非空 corrected_inherited_from 引用均存在于 inventory，且无自继承。
- 原quote 78/78精确匹配；corrected_quote 非空1行（root-267），为对应 normalized 条文连续原文。
- 全部 region=main、table={}；本文档 skipped_fragments=0。
- 仅写入本报告及 [norm-c269.jsonl](<norm-c269.jsonl>)；未修改任何禁区文件。
