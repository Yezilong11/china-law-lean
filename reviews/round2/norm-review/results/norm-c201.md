# norm-c201 规范实例复核报告

## 一、范围与结论

本轮逐条复核 `reviews/round2/norm-review/slices-compact/norm-c201.jsonl` 的 **100** 个规范实例：

- `external-audit-ff8080816f3cbb3c016f40f37ba30da7`（《建设项目环境保护管理条例》）第21—30条，共22条实例；
- `external-audit-ff8080816f3cbb3c016f40f93dba0f16`（《危险废物经营许可证管理办法》）第1—25条，共78条实例。

复核以对应 `data/normalized/<document-id>.json` 条文、`data/semantic/inventory_v2.json` 实例以及 `reviews/legal-experts/major-defects.md/json`、`reviews/legal-experts/skipped-fragments.md/json` 为依据。100/100 条输入引文均为对应条文的逐字连续子串，且与 inventory 的 `span.quote` 一致；100/100 条 `table={}`，两份文档在 inventory 中均无 `skipped_fragments`。未修改 inventory、黄金集、源码或 normalized 数据。

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 98 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

修正字段统计（仅对 corrected 实例计数，同一实例可涉及多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 39 |
| actor_role | 89 |
| action_key | 77 |
| stage | 17 |
| conditions | 86 |
| exceptions | 0 |
| time_scope | 11 |
| inherited_from | 45 |
| consequence | 27 |
| quote | 0 |
| table | 0 |

## 二、主要法律判断

1. **处罚规范的主体是受处罚者，不是处罚机关。** 建设项目环保条例第22—25条、危险废物办法第22—25条原实例大量把‘部门/政府’当作 actor。本轮统一把建设单位、技术机构、评价单位、工作人员、危险废物经营单位或者违法单位/个人作为 actor，并把处罚机关写入 consequence。
2. **法律后果与触发条件分离。** 罚款、没收、暂扣/吊销、责令改正、关闭、刑责等进入 action_key/consequence；具体违法行为、逾期不改正、金额阈值、造成污染事故、构成犯罪等进入 conditions。第23条‘对直接责任人员罚款’不继承‘逾期不改正’，而‘造成重大污染’条款同时继承基础违法和重大污染结果。
3. **列表项不是兄弟继承。** 第21条三项处罚情形、第5/6条许可条件、第10条许可证内容、第12条重新申请情形、第15条四项禁止，均应直接继承各自条文的规范主干，不能继承前一项。
4. **定义、权限、效果与程序分开。** 许可证分类和许可证内容为 definition；‘由……另行规定’为 power；许可证有效期和施行日期为 effect；审批、审查、颁发、通知分别按 pre_decision/decision/service 标识。
5. **程序阶段重建。** 申请为 general；发证审查、现场核查、征求意见为 pre_decision；颁证、换证、不予以许可决定为 decision；书面通知为 service；监督检查为 investigation；处罚和缴罚为 execution。
6. **主体明确化。** ‘部门/政府/机构/国家/未标明’等泛标按条文替换为具体机关或义务主体。原文确实未显式命名且无法可靠推定的主体保留‘未标明’（第27条区域开发环评、第30条施行条款）。
7. **无纯结构噪声拒绝。** 本片没有应拒绝实例。第21条处罚主干、第5/6/10/12条总括款均有规范谓语，故保留为 penalty/duty/definition；具体列表项作为独立规则保留。

## 三、拆分、合并与遗留工程事项

- `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a14-p1-root-49` 原文合并‘经营单位申请注销’与‘原发证机关现场核查合格后注销’。本轮按主要义务修正为经营单位的注销申请，并明确建议工程侧另拆原发证机关的核查注销实例；置信度 medium。
- `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a25-p1-root-78` 的输入引文在分号处截止，未覆盖同句‘构成犯罪的，依法追究刑事责任’。引文本身逐字准确，故 `corrected_quote=null`；建议全库补抽刑责实例，不以罚款实例吸收刑责。
- 本片无需合并规则；同一句中的并列义务在现有单实例模式下保留为复合 action_key，未强行拆成输入之外的新 norm_id。

## 四、与历史缺陷报告交叉核对

- `major-defects.md/json` 直接涉及劳动合同法和立法法，本片无直接重叠；但本片再次出现同型缺陷：法规/机关对象误作主体、动作键整句拼接、条件占位、错误继承、阶段泛化。本轮按‘主体＋触发行为＋法律后果＋阶段’重建，避免通用后果成为唯一规则身份。
- `skipped-fragments.md/json` 重点涉及附件、税率表、事故表等；本片两份文档的 skipped_fragments 均为0，全部 region=main、table={}，不存在被隔离碎片恢复问题。

## 五、逐条复核清单

### 建设项目环境保护管理条例

| # | 实例（文档前缀省略） | 裁决 | 置信度 | 修正后模态/主体/阶段 | 证据摘要 |
|---:|---|---|---|---|---|
| 1 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a21-p0-root-65` | corrected | high | penalty / 建设单位 / execution | 第二十一条主干不是纯列表标题，而是处罚指引；modality应由procedure改为penalty，actor应为受处罚的建设单位，action_key去掉条号并仅保留处罚指引，‘下列’应落为‘有下列行为之一’。 |
| 2 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a21-p1-一-66` | corrected | high | penalty / 建设单位 / execution | 第（一）项是第21条处罚指引的具体违法情形；应继承主干处罚后果，modality=penalty、actor=建设单位，不能以other和整句条件代替规则身份。 |
| 3 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a21-p2-二-67` | corrected | high | penalty / 建设单位 / execution | 第（二）项应继承第21条主干，而不是继承第（一）项；违法条件为未经批准或者重新审核同意擅自开工，处罚指引须进入action/consequence。 |
| 4 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a21-p3-三-68` | corrected | high | penalty / 建设单位 / execution | 第（三）项是未依法备案的处罚情形，不是procedure；应直接继承第21条主干，删除向第（二）项的串联继承。 |
| 5 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a22-p0-root-69` | corrected | high | penalty / 建设单位 / execution | 本条是建设单位违法后的行政处罚，actor不应为处罚机关‘部门’；action_key应提炼责令改正与罚款，完整违法条件保留在conditions，机关进入consequence。 |
| 6 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a22-p0-root-70` | corrected | high | penalty / 建设单位 / execution | 逾期不改正是加重罚款条件，必须继承前句违法情形；actor应为建设单位，action仅保留20万元以上100万元以下罚款。 |
| 7 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a22-p1-root-71` | corrected | high | penalty / 建设单位 / execution | 本款主体是违法建设单位，不是‘组织’；本条为行政处罚，action_key应去除条号和整句拼接，保留责令改正及20—100万元罚款。 |
| 8 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a22-p1-root-72` | corrected | high | penalty / 建设单位 / execution | 责令停止建设是逾期不改正后的行政后果，应为penalty而非procedure；actor=建设单位，并继承前款违法条件。 |
| 9 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a23-p0-root-73` | corrected | high | penalty / 建设单位 / execution | 本句是建设单位违法后的处罚，actor应为建设单位；action_key提炼责令改正和罚款，不能把处罚机关作为规范主体。 |
| 10 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a23-p0-root-74` | corrected | high | penalty / 建设单位 / execution | 逾期不改正的100—200万元罚款须继承第23条前句违法条件；actor=建设单位，不能仅为‘部门’。 |
| 11 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a23-p0-root-75` | corrected | high | penalty / 直接负责的主管人员和其他责任人员 / execution | 本句处罚对象是直接负责的主管人员和其他责任人员；条件为第23条前段违法行为，不以‘逾期不改正’为必要前提，故继承root-73而非root-74。 |
| 12 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a23-p0-root-76` | corrected | high | penalty / 建设单位 / execution | 造成重大环境污染或者生态破坏是停止生产、使用或关闭的触发条件；规范模态为penalty，actor=建设单位，政府批准仅为关闭程序。 |
| 13 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a23-p1-root-77` | corrected | high | penalty / 建设单位 / execution | 未公开验收报告的处罚对象是建设单位；action_key应保留责令公开、罚款和公告三项后果，actor不能为‘部门’。 |
| 14 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a24-p0-root-78` | corrected | high | penalty / 技术机构 / execution | 违法主体是收费的技术机构，actor=机构过泛；action_key应去除条号并保留退费及1—3倍罚款，处罚机关写入consequence。 |
| 15 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a25-p0-root-79` | corrected | high | penalty / 从事建设项目环境影响评价工作的单位 / execution | 弄虚作假的受处罚主体是从事建设项目环境影响评价工作的单位，不是处罚机关‘部门’；action_key仅保留罚款，违法条件独立。 |
| 16 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a26-p0-root-80` | corrected | high | liability / 环境保护行政主管部门的工作人员 / general | 责任主体是环境主管部门工作人员；action_key去掉条号，conditions保留徇私舞弊、滥用职权、玩忽职守及构成犯罪两项要件。 |
| 17 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a26-p0-root-81` | corrected | high | liability / 环境保护行政主管部门的工作人员 / general | 尚不构成犯罪的行政处分与刑事责任是替代关系；应继承前句工作人员违法行为，actor不得为‘部门’，条件补‘尚不构成犯罪’。 |
| 18 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a27-p0-root-82` | confirmed_correct | high | 保持原实例 | 本条duty、actor=未标明、action_key=进行环境影响评价、stage=general及条件均与原文一致；原文未显式命名规划编制主体，保留‘未标明’比推造主体更稳妥。 |
| 19 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a27-p0-root-83` | corrected | high | power / 国务院环境保护行政主管部门会同国务院有关部门 / general | ‘由……另行规定’是具体办法制定权限配置，宜为power而非other；actor为国务院环境保护主管部门会同有关部门，action去掉整句拼接并继承区域开发环评语境。 |
| 20 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a28-p0-root-84` | corrected | medium | procedure / 海洋工程建设单位 / general | 本条是海洋工程环境保护管理的法律适用指引，actor不应为规则制定机关国务院；受规范主体为海洋工程建设单位（原文隐含），stage=general，整句不应重复为条件。 |
| 21 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a29-p0-root-85` | corrected | medium | procedure / 军事设施建设单位 / general | 本条是军事设施项目环境保护管理的适用指引，actor不应为未标明而应指向军事设施建设单位（原文隐含）；中央军委是规则制定机关，stage=general。 |
| 22 | `udit-ff8080816f3cbb3c016f40f37ba30da7-a30-p0-root-86` | corrected | high | effect / 未标明 / general | 施行日期条款是法律生效效果，宜为effect而非other；time_scope应捕获‘自发布之日起’，action_key去掉条号。 |

### 危险废物经营许可证管理办法

| # | 实例（文档前缀省略） | 裁决 | 置信度 | 修正后模态/主体/阶段 | 证据摘要 |
|---:|---|---|---|---|---|
| 23 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a1-p0-root-1` | corrected | high | purpose / 国务院 / general | 立法目的条款的立法主体是国务院；action_key应仅‘制定本办法’，立法目的不应重复写入conditions，stage=general。 |
| 24 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a2-p0-root-2` | corrected | high | duty / 危险废物经营单位 / general | 义务主体是境内从事危险废物收集、贮存、处置经营活动的单位；actor=未标明过泛，条件保留经营活动范围，action_key可沿用。 |
| 25 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a3-p0-root-3` | corrected | high | definition / 未标明 / general | 本条界定许可证法定种类，modality应为definition而非procedure；action_key去条号并概括两类许可证，定义全文不作为条件。 |
| 26 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a3-p1-root-4` | corrected | high | permission / 领取危险废物综合经营许可证的单位 / general | 综合经营许可证的权限主体和范围基本正确；conditions去除‘的单位’冗余，继承第3条许可证分类定义，action_key不含条号或序号。 |
| 27 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a3-p1-root-5` | corrected | high | permission / 领取危险废物收集经营许可证的单位 / general | ‘只能从事’是限定范围的许可，不是other；actor和许可范围应明确，并删除向综合经营许可实例的错误串联，回到第3条分类主干。 |
| 28 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a4-p0-root-6` | corrected | high | procedure / 县级以上人民政府环境保护主管部门 / general | 本条为职责配置，actor=政府过泛；应明确县级以上人民政府环境保护主管部门，action_key去条号，stage=general。 |
| 29 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a5-p0-root-7` | corrected | high | duty / 申请领取危险废物收集、贮存、处置综合经营许可证的单位 / general | 本条是申请综合经营许可证的实质条件总括，不是只有‘下列’占位；actor补申请单位，action_key明确法定条件，具体条件由分项承载。 |
| 30 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a5-p1-一-8` | corrected | high | duty / 申请领取危险废物收集、贮存、处置综合经营许可证的单位 / general | 第5条第（一）项是申请综合经营许可证单位须具备的实质条件，modality应为duty；actor不是技术人员/国家，而是申请单位，并直接继承条件主干root-7。 |
| 31 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a5-p2-二-9` | corrected | high | duty / 申请领取危险废物收集、贮存、处置综合经营许可证的单位 / general | 第5条第（二）项是申请综合经营许可证单位须具备的实质条件，modality应为duty；actor不是技术人员/国家，而是申请单位，并直接继承条件主干root-7。 |
| 32 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a5-p3-三-10` | corrected | high | duty / 申请领取危险废物收集、贮存、处置综合经营许可证的单位 / general | 第5条第（三）项是申请综合经营许可证单位须具备的实质条件，modality应为duty；actor不是技术人员/国家，而是申请单位，并直接继承条件主干root-7。 |
| 33 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a5-p4-四-11` | corrected | high | duty / 申请领取危险废物收集、贮存、处置综合经营许可证的单位 / general | 第5条第（四）项是申请综合经营许可证单位须具备的实质条件，modality应为duty；actor不是技术人员/国家，而是申请单位，并直接继承条件主干root-7。 |
| 34 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a5-p4-四-12` | corrected | high | duty / 申请领取综合经营许可证且涉及医疗废物集中处置设施的单位 / general | ‘其中……还应当’是第5条第（四）项的附加条件；actor为涉及医疗废物集中处置设施的申请单位，不是国家，应继承第（四）项设施条件。 |
| 35 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a5-p5-五-13` | corrected | high | duty / 申请领取危险废物收集、贮存、处置综合经营许可证的单位 / general | 第5条第（五）项是申请综合经营许可证单位须具备的实质条件，modality应为duty；actor不是技术人员/国家，而是申请单位，并直接继承条件主干root-7。 |
| 36 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a5-p6-六-14` | corrected | high | duty / 申请领取危险废物收集、贮存、处置综合经营许可证的单位 / general | 第5条第（六）项是申请综合经营许可证单位须具备的实质条件，modality应为duty；actor不是技术人员/国家，而是申请单位，并直接继承条件主干root-7。 |
| 37 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a5-p7-七-15` | corrected | high | duty / 申请领取危险废物收集、贮存、处置综合经营许可证的单位 / general | 第（七）项是填埋处置单位的特定义务，actor应为申请单位而非国家；conditions补综合许可证申请和填埋方式两项前提，继承第5条主干。 |
| 38 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a6-p0-root-16` | corrected | high | duty / 申请领取危险废物收集经营许可证的单位 / general | 本条为收集经营许可证条件总括；actor补申请单位，action_key去除‘下列’占位并明确法定条件，具体条件由分项承载。 |
| 39 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a6-p1-一-17` | corrected | high | duty / 申请领取危险废物收集经营许可证的单位 / general | 第6条第（一）项是收集许可证申请单位的实质条件，modality应为duty；actor不是国家或未标明，应直接继承第6条条件主干root-16。 |
| 40 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a6-p2-二-18` | corrected | high | duty / 申请领取危险废物收集经营许可证的单位 / general | 第6条第（二）项是收集许可证申请单位的实质条件，modality应为duty；actor不是国家或未标明，应直接继承第6条条件主干root-16。 |
| 41 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a6-p3-三-19` | corrected | high | duty / 申请领取危险废物收集经营许可证的单位 / general | 第6条第（三）项是收集许可证申请单位的实质条件，modality应为duty；actor不是国家或未标明，应直接继承第6条条件主干root-16。 |
| 42 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a7-p0-root-20` | corrected | high | procedure / 国家 / general | 本条确立分级审批制度，procedure可保留；action_key去掉条号并补‘对危险废物经营许可证’，整句不应重复为条件。 |
| 43 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a7-p1-root-21` | corrected | high | procedure / 医疗废物集中处置设施所在地设区的市级人民政府环境保护主管部门 / general | 本条明确医疗废物集中处置许可证的审批机关；actor=政府过泛，action_key应去条号并保留审批颁发动作，stage=general。 |
| 44 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a7-p2-root-22` | corrected | high | procedure / 县级人民政府环境保护主管部门 / general | 收集经营许可证由县级环境主管部门审批颁发；actor应具体到县级人民政府环境保护主管部门，action_key仅保留审批颁发行为。 |
| 45 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a7-p3-root-23` | corrected | high | procedure / 省、自治区、直辖市人民政府环境保护主管部门 / general | 本条是剩余许可证的审批权限配置；actor应明确省级环境主管部门，action_key保留‘第二款、第三款规定之外’的范围限制。 |
| 46 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a8-p0-root-24` | corrected | high | duty / 申请领取危险废物经营许可证的单位 / general | 申请义务主体是申请单位；time_scope应捕获‘从事危险废物经营活动前’这一相对时限，action_key已基本完整，stage=general。 |
| 47 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a9-p0-root-25` | corrected | high | duty / 发证机关 / pre_decision | 审查、现场核查是发证机关在决定前的程序义务；actor=未标明过泛，conditions补‘受理申请’，time_scope保留20个工作日，stage=pre_decision。 |
| 48 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a9-p0-root-26` | corrected | high | procedure / 发证机关 / decision | 符合条件时颁发许可证并公告是许可决定，modality=procedure；actor=发证机关，conditions落到第5/6条条件，stage=decision并继承审查程序。 |
| 49 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a9-p0-root-27` | corrected | high | procedure / 发证机关 / service | 不符合条件时的书面通知是服务/告知程序；actor=发证机关，conditions明确第5/6条条件，不能继承互为替代的颁证实例root-26。 |
| 50 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a9-p1-root-28` | corrected | high | permission / 发证机关 / pre_decision | 颁发前‘可以’征求意见是权限；actor=发证机关，conditions补颁发前和实际需要，stage=pre_decision，并继承审查程序而非不予以通知实例。 |
| 51 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a10-p0-root-29` | corrected | high | definition / 未标明 / general | 本条是许可证内容定义，definition正确；action_key去掉条号并避免‘下列’占位，定义主干不重复作为条件。 |
| 52 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a10-p1-一-30` | corrected | high | definition / 未标明 / general | 第10条第（一）项是许可证法定内容，modality应为definition而非other；actor不是法人，action_key去序号，并直接继承许可证内容定义主干root-29。 |
| 53 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a10-p2-二-31` | corrected | high | definition / 未标明 / general | 第10条第（二）项是许可证法定内容，modality应为definition而非other；actor不是法人，action_key去序号，并直接继承许可证内容定义主干root-29。 |
| 54 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a10-p3-三-32` | corrected | high | definition / 未标明 / general | 第10条第（三）项是许可证法定内容，modality应为definition而非other；actor不是法人，action_key去序号，并直接继承许可证内容定义主干root-29。 |
| 55 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a10-p4-四-33` | corrected | high | definition / 未标明 / general | 第10条第（四）项是许可证法定内容，modality应为definition而非other；actor不是法人，action_key去序号，并直接继承许可证内容定义主干root-29。 |
| 56 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a10-p5-五-34` | corrected | high | definition / 未标明 / general | 第10条第（五）项是许可证法定内容，modality应为definition而非other；actor不是法人，action_key去序号，并直接继承许可证内容定义主干root-29。 |
| 57 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a10-p6-六-35` | corrected | high | definition / 未标明 / general | 第10条第（六）项是许可证法定内容，modality应为definition而非other；actor不是法人，action_key去序号，并直接继承许可证内容定义主干root-29。 |
| 58 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a10-p7-root-36` | corrected | high | duty / 发证机关 / decision | 综合经营许可证还须载明设施地址，义务主体是发证机关而非法人；action_key补‘载明’宾语，stage=decision，条件限定综合许可证。 |
| 59 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a11-p0-root-37` | corrected | high | duty / 危险废物经营单位 / general | 变更登记后的申请义务主体是危险废物经营单位；actor=法人不准确，conditions保留变更事项，time_scope明确15个工作日。 |
| 60 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a12-p0-root-38` | corrected | high | duty / 危险废物经营单位 / general | 本条是重新发证义务总括；actor=未标明过泛，conditions‘有下列情形之一’为占位，四种具体触发情形由分项承载。 |
| 61 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a12-p1-一-39` | corrected | high | duty / 危险废物经营单位 / general | 第12条第（一）项是触发重新申请的具体情形，modality应为duty而非other；actor=危险废物经营单位，并直接继承第12条主干root-38，删除分项间串联。 |
| 62 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a12-p2-二-40` | corrected | high | duty / 危险废物经营单位 / general | 第12条第（二）项是触发重新申请的具体情形，modality应为duty而非other；actor=危险废物经营单位，并直接继承第12条主干root-38，删除分项间串联。 |
| 63 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a12-p3-三-41` | corrected | high | duty / 危险废物经营单位 / general | 第12条第（三）项是触发重新申请的具体情形，modality应为duty而非other；actor=危险废物经营单位，并直接继承第12条主干root-38，删除分项间串联。 |
| 64 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a12-p4-四-42` | corrected | high | duty / 危险废物经营单位 / general | 第12条第（四）项是触发重新申请的具体情形，modality应为duty而非other；actor=危险废物经营单位，并直接继承第12条主干root-38，删除分项间串联。 |
| 65 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a13-p0-root-43` | corrected | high | effect / 未标明 / general | 许可证有效期是法律效果，modality=effect比other更准确；actor=未标明可保留，time_scope=5年，定义全文不作为条件。 |
| 66 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a13-p0-root-44` | corrected | high | effect / 未标明 / general | 收集许可证3年有效期是独立法律效果，不是综合许可证规则的继承；modality=effect，time_scope=3年，删除向root-43的串联。 |
| 67 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a13-p1-root-45` | corrected | high | duty / 危险废物经营单位 / general | 继续经营时的换证申请义务独立于两类许可证期限；actor=危险废物经营单位，conditions保留届满和继续经营，time_scope明确30个工作日前。 |
| 68 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a13-p1-root-46` | corrected | high | duty / 原发证机关 / decision | 审查并换证是原发证机关义务；actor=未标明过泛，conditions补受理和符合条件，stage=decision，time_scope=20个工作日。 |
| 69 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a13-p1-root-47` | corrected | high | procedure / 原发证机关 / service | 不符合条件时的书面通知是服务程序；actor=原发证机关，conditions落到不符合条件，并继承换证审查实例root-46。 |
| 70 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a14-p0-root-48` | corrected | high | duty / 危险废物经营单位 / general | 终止经营后的清理义务主体是危险废物经营单位；actor=未标明过泛，action_key去连接词残片，条件保留终止经营。 |
| 71 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a14-p1-root-49` | corrected | medium | duty / 危险废物经营单位 / general | 本句合并了经营单位申请注销和原发证机关现场核查后注销两个主体/动作；本轮按主要义务修正为经营单位20个工作日内申请，并建议工程另拆‘原发证机关现场核查合格后注销’实例。 |
| 72 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a15-p0-root-50` | confirmed_correct | high | 保持原实例 | 禁止无证或者不按证经营；modality=prohibition、actor=未标明、action_key、stage=general、空条件/例外/时限、空继承与table均正确，quote逐字准确。 |
| 73 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a15-p1-root-51` | corrected | high | prohibition / 未标明 / general | 禁止进口或者过境转移电子类危险废物，除错误继承前一条禁止规范外其余字段正确；本条为独立禁止，应删除向root-50的串联。 |
| 74 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a15-p2-root-52` | corrected | high | prohibition / 未标明 / general | 禁止向无证单位提供或者委托危险废物，是独立禁止规范；应删除向root-51的错误串联，其余字段正确。 |
| 75 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a15-p3-root-53` | corrected | high | prohibition / 未标明 / general | 禁止伪造、变造、转让许可证，是独立禁止规范；应删除向root-52的错误串联，其余字段正确。 |
| 76 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a16-p0-root-54` | corrected | high | duty / 县级以上地方人民政府环境保护主管部门 / general | 年度备案义务主体是县级以上地方人民政府环境保护主管部门，不是截断的‘县级以上地方人民政府’；time_scope整合为每年3月31日前。 |
| 77 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a16-p1-root-55` | corrected | high | duty / 上级环境保护主管部门 / investigation | 上级环境主管部门对下级审批发证实施监督检查；actor=部门过泛，action_key去整句拼接并保留监督和纠正，stage=investigation。 |
| 78 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a17-p0-root-56` | corrected | high | duty / 县级以上人民政府环境保护主管部门 / investigation | 现场检查、记录归档义务主体是县级以上人民政府环境保护主管部门；actor=部门过泛，action_key去条号样整句拼接，stage=investigation。 |
| 79 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a17-p1-root-57` | corrected | high | right / 公众 / investigation | 公众是查阅权主体，不是被查阅记录所属的‘部门’；modality=right正确，stage=investigation符合监督检查记录语境。 |
| 80 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a17-p2-root-58` | corrected | high | duty / 县级以上人民政府环境保护主管部门 / investigation | 发现不符合原发证条件时责令限期整改；actor=部门过泛，action_key补对象，conditions仅保留发现违法情形的触发前提。 |
| 81 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a18-p0-root-59` | corrected | high | right / 县级以上人民政府环境保护主管部门 / investigation | 要求定期报告是环境主管部门的监督权；actor=部门可具体化，stage由general改为investigation以体现监督检查语境。 |
| 82 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a18-p0-root-60` | corrected | high | duty / 危险废物经营单位 / general | 建立并如实记载经营记录簿的义务主体是危险废物经营单位，不是‘部门’；action_key去整句拼接，stage=general。 |
| 83 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a18-p1-root-61` | corrected | high | duty / 危险废物经营单位 / general | 10年以上保存义务主体是危险废物经营单位；actor=部门错误，action_key补记录簿宾语，time_scope保留‘以上’。 |
| 84 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a18-p1-root-62` | corrected | high | duty / 危险废物经营单位 / general | 填埋处置记录簿须永久保存；actor=部门错误，action_key仅‘永久保存’不完整，time_scope应为永久而非10年，并继承一般记录簿保存义务root-61。 |
| 85 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a18-p1-root-63` | corrected | high | duty / 危险废物经营单位 / general | 终止经营时移交记录簿的义务主体是危险废物经营单位，不是‘部门’；conditions保留终止经营，action_key完整。 |
| 86 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a19-p0-root-64` | corrected | high | duty / 县级以上人民政府环境保护主管部门 / general | 建档和公布义务主体是县级以上人民政府环境保护主管部门；actor=部门过泛，action_key去整句拼接并补‘情况’，stage=general。 |
| 87 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a20-p0-root-65` | corrected | high | duty / 领取危险废物收集经营许可证的单位 / general | 签订接收合同和90个工作日内移交处置的义务主体是收集许可证单位；actor=未标明过泛，conditions保留许可证前提，time_scope=90个工作日。 |
| 88 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a21-p0-root-66` | corrected | high | duty / 危险废物经营单位 / general | 无害化处理义务主体是危险废物经营单位（原文隐含）；action_key补设施宾语和时序，conditions保留废弃或者改作其他用途前。 |
| 89 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a21-p1-root-67` | corrected | high | duty / 危险废物经营单位 / general | 服役期届满后的封闭和永久标记义务主体是危险废物经营单位；actor=未标明过泛，并删除向第21条前款root-66的独立规则串联。 |
| 90 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a22-p0-root-68` | corrected | high | penalty / 危险废物经营单位 / execution | 违反第11条的行政后果应为penalty而非procedure；actor为被处罚的危险废物经营单位，action_key保留责令改正和警告，机关写入consequence。 |
| 91 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a22-p0-root-69` | corrected | high | penalty / 危险废物经营单位 / execution | 逾期不改正后暂扣许可证是行政处罚；actor=危险废物经营单位，conditions继承第11条违法情形并补逾期，modality由other改为penalty。 |
| 92 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a23-p0-root-70` | corrected | high | penalty / 危险废物经营单位 / execution | 违反第12条或第13条第2款的停止违法行为是行政后果；actor=危险废物经营单位，modality=penalty，action_key去条号并保留责令停止。 |
| 93 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a23-p0-root-71` | corrected | high | penalty / 危险废物经营单位 / execution | 有违法所得时没收是附加处罚；actor=危险废物经营单位，conditions继承第23条基础违法并补有违法所得，不能仅把整句作为条件。 |
| 94 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a23-p0-root-72` | corrected | high | penalty / 危险废物经营单位 / execution | 违法所得超过10万元时并处1—2倍罚款；actor=危险废物经营单位，conditions保留基础违法和金额阈值，继承第23条主干root-70。 |
| 95 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a23-p0-root-73` | corrected | high | penalty / 危险废物经营单位 / execution | 无违法所得或者不足10万元时处5—10万元罚款；actor=危险废物经营单位，conditions保留两项情形，继承第23条主干root-70。 |
| 96 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a24-p0-root-74` | corrected | high | penalty / 危险废物经营单位 / execution | 违反第14条第1款或第21条的责令限期改正是行政后果；actor=危险废物经营单位，modality=penalty，action_key去条号。 |
| 97 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a24-p0-root-75` | corrected | high | penalty / 危险废物经营单位 / execution | 逾期不改正的5—10万元罚款须继承第24条基础违法；actor=危险废物经营单位，conditions补逾期不改正。 |
| 98 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a24-p0-root-76` | corrected | medium | liability / 危险废物经营单位 / execution | 污染事故构成犯罪时追究刑事责任；actor不应为处罚机关，结合第24条语境取危险废物经营单位，conditions保留违法、事故和犯罪三要件，具体刑事责任主体可随犯罪构成另行认定。 |
| 99 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a25-p0-root-77` | corrected | high | penalty / 违反本办法第十五条第一款、第二款、第三款规定的单位或者个人 / execution | 本条是转致处罚规范，modality=penalty而非procedure；actor为违反第15条第1—3款的单位或者个人，action_key去条号并保留转致依据。 |
| 100 | `udit-ff8080816f3cbb3c016f40f93dba0f16-a25-p1-root-78` | corrected | high | penalty / 违反本办法第十五条第四款规定的单位或者个人 / execution | 伪造、变造、转让许可证的处罚对象是违法单位或者个人；actor=县级以上地方人民政府错误，action_key保留收缴/吊销及罚款，quote虽逐字准确但未覆盖句末刑事责任，建议全库另拆刑责实例。 |

## 六、官方文本来源

- 《建设项目环境保护管理条例》：[https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40f37ba30da7](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40f37ba30da7)
- 《危险废物经营许可证管理办法》：[https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40f93dba0f16](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40f93dba0f16)

以上 URL 取自对应 normalized 文档的 `source.detail_url`，为国家法律法规数据库页面。本轮未使用二手来源补造条文。
