# norm-c218 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c218.jsonl](<reviews/round2/norm-review/slices-compact/norm-c218.jsonl>) 的 **100/100** 个实例：24 条属于《行政区划管理条例》（`external-audit-ff8080816f3cbb3c016f414212f61f1c`）第14—27条，76 条属于《中华人民共和国价格管理条例》（`external-audit-ff8080816f3cbb3c016f414e564d2130`）第1—28条。
- 原文依据：[行政区划管理条例 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f414212f61f1c.json>)、[价格管理条例 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f414e564d2130.json>)。100/100 个原 quote 均为对应条文逐字连续子串，且与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 `span.quote` 一致；100 个 `norm_id` 均唯一对应 inventory。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接涉及本片两部法规，但本片复现同类问题：机关被缩为“国家/国务院/部门/机构/人员”、条号和整句后果污染动作、定义全文自指为条件、列表项错误继承、模态与阶段错配。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中两份文档 `skipped_fragments=[]`，不涉及附件/附表恢复。所有 `exceptions` 均为空；第15条延长权限已单列，不作为例外重复。
- 官方文本来源：[国家法律法规数据库—行政区划管理条例](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f414212f61f1c>)、[国家法律法规数据库—价格管理条例](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f414e564d2130>)。本轮以仓库内官方来源快照为准，未修改 inventory、黄金集、源码或 Lean 文件。

## 二、统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 2 | 2% |
| corrected | 98 | 98% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high=98，medium=2，low=0。

修正字段分布（仅统计 corrected，同一实例可涉及多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 48 |
| actor_role | 85 |
| action_key | 77 |
| stage | 45 |
| conditions | 81 |
| exceptions | 0 |
| time_scope | 10 |
| inherited_from | 45 |
| quote | 2 |

## 三、主要缺陷与处理口径

1. **主体错标或过泛**：国务院民政部门、国务院业务主管部门、省级物价部门、物价检查机构等被缩为“国务院/部门/机构/人员”；定义中的形成主体（生产者、经营者）被误作规范主体；奖励对象被误作奖励主体。本片一律改为条文明确的功能主体，条文未点名处保留“未标明”或功能任免机关并降低置信度。
2. **动作污染与残片**：`第十七条……`、`第二十二条……`、`第二十七条……`等条号进入 action_key；`是同人民生活关系密切的……`缺谓语； liability 的通用后果未与触发行为合并标识。已去条号、补谓语，并将责任后果单列 `consequence`。
3. **模态错配**：规则制定“由……制定”改为 `power`；“可以”保留 `permission`；“要/应当”的作为义务改为 `duty`；职权配置改为 `power`；施行/废止改为 `effect`；价格定义清单项统一为 `definition`；企业权利清单统一为 `right`。
4. **阶段错配**：变更承办/协商、重要价格会商报批归 `pre_decision`/`decision`；批准后完成变更、代码公布、公告、报送、归档归 `execution`；价格监督、检查、查处、举报保密奖励归 `investigation`；价格争议协调处理归 `review`；制度、定义、权限配置归 `general`。
5. **条件与继承污染**：“下列”、条号、主体自身、动作自身、处分/刑责后果被误作条件。已替换为真实触发条件；列表项直接继承各条 chapeau，删除第5条第（二）项对第（一）项的串联继承；第20条监督检查句继承职权句主体；责任后续句继承触发句。
6. **拆分/合并**：第14、15、23、24、25、27条按分号/句号拆分的实例予以保留；第16条同一主体同一模态的勘界与更新图合并；价格条例第10、11、20、21、22、23、26条的不同模态或不同主体分别保留。第13条第（四）项、第15条第（四）项收窄引文，仅承载重要价格会商报批/审批备案程序，其前半段一般定价权限宜另条工程拆分。第26条保密与奖励同主体同模态，本实例合并保留但建议工程拆分。

## 四、需工程修复清单

- **P0 主体**：补全国务院民政部门、国务院业务主管部门、省级物价部门、物价检查机构、群众价格监督组织/人员、价格制定调整主体及多类并列主体。
- **P0 动作与模态**：清除条号/整句后果残片；修正第17条“确定、公布”义务、第22—25条责任动作、价格条例第9/16/20条职权配置、第23条“以……为重点”谓语。
- **P1 条件与继承**：列表项统一继承 chapeau；第5条第（二）项改继承 root-6；第20条第二句继承 root-62；第23—25条后续责任句继承触发句；第27条废止句继承施行句。
- **P1 引文收窄**：`a13-p4-四-27`、`a15-p4-四-43` 的 corrected_quote 仅保留重要价格审批程序；不得把同项前半段一般定价权限与后半段特别程序混为同一规则身份。
- **P2 复合规范**：`a26-p0-root-73`（保密+奖励）以及第13/15条重要价格项前半段宜在 Lean 建模时进一步拆分。

## 五、需仲裁/建模口径确认

- **功能主体**：第21条“地方各级物价检查机构主要负责人的任免，应当事前征得……”未明文写出任免机关。本报告使用“地方各级物价检查机构主要负责人任免机关”作为功能主体，confidence=medium；若 schema 只允许法定主体枚举，可退为“未标明”，但不得把“机构/上一级物价部门”当作任免义务主体。
- **定义清单粒度**：沿用“chapeau + 分项”口径，第5、13、14、15、17、18条主干保留，分项继承主干；定义主干不把“下列”当条件。
- **复合义务单实例**：第26条保密与奖励共用主体和模态，本报告合并保留，confidence=medium；更精确模型应拆为保密义务与有功人员奖励义务。

## 六、逐条覆盖索引

| # | norm_id（省略文档前缀） | 条 | verdict | confidence | 关键依据 |
|---:|---|---:|---|---|---|
| 1 | `a14-p0-root-37` | 14 | corrected | high | 第一分句是承办变更时的征求意见义务；actor_role不应泛为“部门”，阶段应为决定前程序。与第二分句协商义务分开保留，拆分正确。 |
| 2 | `a14-p0-root-38` | 14 | corrected | high | 第二分句主体承前款县级以上人民政府民政部门；协商义务独立于一般征求意见，条件不得混入主体，继承root-37。 |
| 3 | `a15-p0-root-39` | 15 | corrected | high | 义务是批准后完成变更，时间状语应进入time_scope而非action_key；阶段由general改为execution，并补批准触发条件。 |
| 4 | `a15-p0-root-40` | 15 | corrected | high | “可以”是附条件延长权限，不是一般义务；主体承前款，12个月是原期限而非本权限期限，time_scope仅保留6个月。 |
| 5 | `a15-p0-root-41` | 15 | corrected | high | 完成变更时报告是作为义务，不是procedure；原条件复述动作自身，应改为完成变更时，并继承root-39的主体语境。 |
| 6 | `a16-p0-root-42` | 16 | corrected | high | 条文未明示主体，未标明可成立；勘界、更新图是变更后执行义务，general过泛，改execution。复合动作同一主体、同一模态，合并保留。 |
| 7 | `a17-p0-root-43` | 17 | corrected | high | “由民政部门于1个月内确定、公布”是明确作为义务，不是other；动作去掉条号和条件重复，1个月期限单列。 |
| 8 | `a18-p0-root-44` | 18 | corrected | high | 公告义务主体明确；原条件混入主体，应只保留行政区划变更后，阶段改execution。 |
| 9 | `a19-p0-root-45` | 19 | corrected | high | 主体是国务院民政部门，不能缩为国务院；建立信息系统为日常管理义务，general可成立。 |
| 10 | `a19-p1-root-46` | 19 | corrected | high | 信息报送发生于行政区划变更后，阶段应为execution；补变更事件条件，“及时”作为时间要求保留。 |
| 11 | `a20-p0-root-47` | 20 | corrected | high | 主体应明确为县级以上人民政府民政部门，不能泛为部门；档案管理为持续一般义务。 |
| 12 | `a20-p1-root-48` | 20 | corrected | high | 本款主体承前款民政部门；材料是义务适用对象而非主体，整理归档、妥善保管属档案执行义务，继承root-47。 |
| 13 | `a20-p1-root-49` | 20 | corrected | high | “由……会同……制定”配置规则制定权限，不是other；主体应保留两个会同机关，材料清单不是本款适用条件。 |
| 14 | `a21-p0-root-50` | 21 | corrected | high | 主体是上级人民政府，不能泛为政府；监督、指导属于监管阶段，general改investigation。 |
| 15 | `a22-p0-root-51` | 22 | corrected | high | 条文要求上一级人民政府责令完成，是机关作为义务而非procedure；动作去掉条号和全句重复，期限单列。 |
| 16 | `a23-p0-root-52` | 23 | corrected | high | 第一分句是上级政府责令改正义务；actor_role应明确上一级人民政府，动作去掉条号，阶段归监管。 |
| 17 | `a23-p0-root-53` | 23 | corrected | high | 处分责任主体是直接负责的主管人员和其他直接责任人员；触发条件擅自变更应从前句继承，不能把处分后果本身再作条件。 |
| 18 | `a24-p0-root-54` | 24 | corrected | high | 弄虚作假触发处分；action_key不应残留条号或整句后果，consequence只保留处分法律效果。 |
| 19 | `a24-p0-root-55` | 24 | corrected | high | 刑责以上款弄虚作假为触发条件并另以构成犯罪为要件；主体承前款，继承root-54，不能把刑责句子自身作为条件。 |
| 20 | `a25-p0-root-56` | 25 | corrected | high | 责任主体是国家工作人员，不是国家；动作应保留滥用职权等触发行为，处分进入consequence。 |
| 21 | `a25-p0-root-57` | 25 | corrected | high | 刑责主体仍为国家工作人员，条件承前款并增加构成犯罪；原actor=国家错误，继承root-56。 |
| 22 | `a26-p0-root-58` | 26 | corrected | high | “可以”表明制定实施办法的权限；主体是国务院民政部门，不能缩为国务院。 |
| 23 | `a27-p0-root-59` | 27 | corrected | high | 施行日期是法律效果，不是other；action_key去条号，time_scope保留完整生效日而非拆成三个片段。 |
| 24 | `a27-p0-root-60` | 27 | corrected | high | 废止对象是1985年规定，国务院不是本句规范主体；1985年是发布日期，废止时点应承“同时”为本条例施行日，继承root-59。 |
| 25 | `a1-p0-root-1` | 1 | corrected | high | 立法目的条不是执行义务；actor=国家缺乏依据，目的清单不是适用条件，action_key去条号并仅保留制定行为。 |
| 26 | `a2-p0-root-2` | 2 | corrected | high | “在保障国家利益的前提下”是价格管理原则的适用前提，原conditions遗漏；条文未明示具体主体，未标明可成立。 |
| 27 | `a3-p0-root-3` | 3 | corrected | high | 价格形式条款是制度安排，other可成立；action_key去除条号，conditions不应复述规范自身。 |
| 28 | `a4-p0-root-4` | 4 | corrected | high | 统一领导、分级管理是组织原则；action_key去条号，清空自指条件。 |
| 29 | `a4-p1-root-5` | 4 | corrected | high | 本条并列多类价格管理主体，不能只标人员；严格遵守法规、做好管理监督为执行义务。 |
| 30 | `a5-p0-root-6` | 5 | corrected | high | 这是“价格”外延的定义主干，definition正确；去条号并清除自指条件，由两个分项继承本主干。 |
| 31 | `a5-p1-一-7` | 5 | corrected | high | 第一项是价格定义清单成员，不是other；补足“价格包括”语境并继承root-6，去掉项号和自指条件。 |
| 32 | `a5-p2-二-8` | 5 | corrected | high | 第二项同为价格定义成员；原继承上一项root-7造成串联，应改为直接继承定义主干root-6。 |
| 33 | `a6-p0-root-9` | 6 | corrected | high | 定义模态正确；action_key去条号，定义全文不应复述为conditions。 |
| 34 | `a7-p0-root-10` | 7 | corrected | high | 定价原则义务主体是价格制定、调整主体，不是国家；条件应保留国家定价、国家指导价范围，“下列”不是条件。 |
| 35 | `a7-p1-一-11` | 7 | corrected | high | 第一项是定价原则义务，不是孤立名词；主体、适用价格范围承chapeau，继承root-10。 |
| 36 | `a7-p2-二-12` | 7 | corrected | high | 第二项是定价原则义务；主体不是国家，应继承定价范围主干并去除“下列”占位条件。 |
| 37 | `a7-p3-三-13` | 7 | corrected | high | 第三项“应当”从chapeau继承，模态不是other；减少流通环节、降低流通费用是特殊前提，另继承定价范围。 |
| 38 | `a8-p0-root-14` | 8 | corrected | high | 国家定价是定义，物价部门、业务主管部门是定义要素而非义务主体；去条号并清空自指条件。 |
| 39 | `a8-p1-root-15` | 8 | corrected | high | 国家指导价定义不是国家作为义务；actor改为未标明，定义内容进入action_key，conditions清空。 |
| 40 | `a8-p2-root-16` | 8 | corrected | high | 生产者、经营者是市场调节价的形成主体这一概念要素，不是定义条款的规范actor；去自指条件。 |
| 41 | `a9-p0-root-17` | 9 | corrected | high | “由……制定、调整”配置目录制定调整权限，不是other；主体应保留国家物价部门及被授权地方物价部门。 |
| 42 | `a10-p0-root-18` | 10 | confirmed_correct | high | 条文未明示具体制定调整主体，未标明可成立；duty、动作、execution阶段及空条件/例外/期间/继承均正确，原quote逐字一致。 |
| 43 | `a10-p0-root-19` | 10 | corrected | high | 禁止主体是任何地区、部门、单位和个人，不能只标个人；禁止动作完整，阶段为价格执行。 |
| 44 | `a11-p0-root-20` | 11 | corrected | high | 主体包括国务院有关业务主管部门和地方各级人民政府，不能只标国务院；系列动作同属市场调节执行义务。 |
| 45 | `a11-p0-root-21` | 11 | corrected | high | “可以”是暴涨暴落时的临时干预权限；条件去掉主体自身，时间要求“一定时期内”应保留，阶段为决定。 |
| 46 | `a12-p0-root-22` | 12 | corrected | high | 主体是物价部门，不能泛为部门；价格管理监督属监管阶段，general改investigation。 |
| 47 | `a13-p0-root-23` | 13 | corrected | high | 职责清单主干是义务，不是other；主体明确国家物价部门，“下列”不是适用条件，由八项继承。 |
| 48 | `a13-p1-一-24` | 13 | corrected | high | 第一项是国家物价部门职责；研究拟订与经批准后组织实施应作为复合义务保留，去项号并继承root-23。 |
| 49 | `a13-p2-二-25` | 13 | corrected | high | 第二项是法规草案拟订义务，不是other；主体承主干，去项号并清除“下列”。 |
| 50 | `a13-p3-三-26` | 13 | corrected | high | 第三项是全国价格管理职责；模态改duty，主体承国家物价部门，去项号。 |
| 51 | `a13-p4-四-27` | 13 | corrected | high | 本项前半段是一般定价权限，后半段是重要价格须会商并报批的独立程序义务；本实例收窄引文仅承载后半段，继承root-23。前半段宜另条工程拆分。 |
| 52 | `a13-p5-五-28` | 13 | corrected | high | 第五项含指导监督和检查处理，模态为duty而非other；阶段按价格违法监管归investigation，去项号并继承主干。 |
| 53 | `a13-p6-六-29` | 13 | corrected | high | 第六项是价格争议协调处理职责，不是一般调查；阶段用review，主体承国家物价部门。 |
| 54 | `a13-p7-七-30` | 13 | corrected | high | 第七项是信息网络建设和服务义务，不是investigation；模态改duty并继承主干。 |
| 55 | `a13-p8-八-31` | 13 | corrected | high | 第八项是兜底职责义务；主体是国家物价部门，国务院是赋权机关，阶段一般，去项号并继承主干。 |
| 56 | `a14-p0-root-32` | 14 | corrected | high | 第十四条主干是国务院业务主管部门职责，不是other；“下列”不是条件，由六项继承。 |
| 57 | `a14-p1-一-33` | 14 | corrected | high | 第一项是组织监督义务，actor不是“组织”；主体承国务院业务主管部门，去项号并继承root-32。 |
| 58 | `a14-p2-二-34` | 14 | corrected | high | 第二项是定价管理职责，duty而非procedure；主体不是组织，去项号并继承主干。 |
| 59 | `a14-p3-三-35` | 14 | corrected | high | 第三项是执行监督义务，不是other；主体承国务院业务主管部门，去项号。 |
| 60 | `a14-p4-四-36` | 14 | corrected | high | 第四项复合主体不是机构；指导、协调、协助查处同属价格监管职责，阶段investigation可成立，去项号并继承主干。 |
| 61 | `a14-p5-五-37` | 14 | corrected | high | 第五项为价格调整决策提供资料和方案，不是investigation；阶段改pre_decision，主体承国务院业务主管部门。 |
| 62 | `a14-p6-六-38` | 14 | corrected | high | 第六项是信息建设服务义务，不是investigation；模态改duty，主体承国务院业务主管部门。 |
| 63 | `a15-p0-root-39` | 15 | corrected | high | 第十五条主干是省级物价部门职责，不是other；“下列”不是条件，由八项继承。 |
| 64 | `a15-p1-一-40` | 15 | corrected | high | 第一项是省级物价部门执行义务，actor不是国家；去项号并继承root-39。 |
| 65 | `a15-p2-二-41` | 15 | corrected | high | 第二项是组织监督义务，actor不是“组织”；主体承省级物价部门，去项号。 |
| 66 | `a15-p3-三-42` | 15 | corrected | high | 第三项是地区价格管理和计划执行复合义务，不是other；去项号并继承主干，批准后实施作为条件。 |
| 67 | `a15-p4-四-43` | 15 | corrected | high | 本项前半段为一般定价权限，后半段为重要价格审批备案程序；本实例收窄引文仅承载后半段并继承root-39，前半段宜另条工程拆分。 |
| 68 | `a15-p5-五-44` | 15 | corrected | high | 第五项是价格监管职责，duty而非other；阶段investigation可成立，去项号并继承主干。 |
| 69 | `a15-p6-六-45` | 15 | corrected | high | 第六项是价格争议协调处理，不是一般investigation；阶段改review，主体承省级物价部门。 |
| 70 | `a15-p7-七-46` | 15 | corrected | high | 第七项是信息建设服务义务，不是investigation；模态改duty并继承主干。 |
| 71 | `a15-p8-八-47` | 15 | corrected | high | 第八项主体是省级物价部门，人民政府是赋权机关；去项号、清除自指条件并继承主干。 |
| 72 | `a16-p0-root-48` | 16 | corrected | high | 本条配置省级政府参照本章规定职责的权限，不是other；动作去条号并完整保留职责对象。 |
| 73 | `a17-p0-root-49` | 17 | corrected | high | 第十七条主干是企业权利清单，不是other；去条号并清除“下列”占位条件，由五项继承。 |
| 74 | `a17-p1-一-50` | 17 | corrected | high | 第一项是企业定价权利，不是procedure；actor不是国家，去项号并继承权利主干root-49。 |
| 75 | `a17-p2-二-51` | 17 | corrected | high | 第二项是企业市场调节价定价权，不是other；主体为企业，去项号并继承root-49。 |
| 76 | `a17-p3-三-52` | 17 | corrected | high | 第三项是企业定价和残损废次品处置权利，不是procedure；物价部门是批准机关而非主体，去项号并继承root-49。 |
| 77 | `a17-p4-四-53` | 17 | corrected | high | 第四项是新产品试销定价权，不是other；国家不是主体，期限进入time_scope并继承root-49。 |
| 78 | `a17-p5-五-54` | 17 | corrected | high | 第五项是价格调整建议权，不是other；阶段为决定前，主体企业，去项号并继承root-49。 |
| 79 | `a18-p0-root-55` | 18 | corrected | high | 第十八条主干义务模态正确；action_key去“下列”占位，conditions清空，由五项继承。 |
| 80 | `a18-p1-一-56` | 18 | corrected | high | 第一项是企业价格合规义务，不是other；国家是规范来源而非主体，去项号并继承root-55。 |
| 81 | `a18-p2-二-57` | 18 | corrected | high | 第二项是资料上报义务，不是other；主体企业，去项号并继承root-55。 |
| 82 | `a18-p3-三-58` | 18 | corrected | high | 第三项是企业配合价格检查义务，不是other；物价部门是监管者而非主体，阶段investigation，去项号并继承主干。 |
| 83 | `a18-p4-四-59` | 18 | corrected | high | 第四项是申报备案执行义务，duty而非procedure；主体企业，去项号并继承root-55。 |
| 84 | `a18-p5-五-60` | 18 | corrected | high | 第五项主体是零售商业、饮食行业、服务行业等，不是部门；明码标价为执行义务，去项号并继承企业义务主干。 |
| 85 | `a19-p0-root-61` | 19 | corrected | high | 本条是参照适用规则；主体包括事业单位和个体工商户，不能只标事业单位，动作去条号并保留参照第十七、十八条。 |
| 86 | `a20-p0-root-62` | 20 | corrected | high | “依法行使……职权”是职权配置，不是other；主体为各级物价部门的物价检查机构，去条号。 |
| 87 | `a20-p0-root-63` | 20 | corrected | high | 第二句主体承前句物价检查机构，不是政府；监督检查范围属职权行使，继承root-62。 |
| 88 | `a21-p0-root-64` | 21 | corrected | high | 本句是业务指导关系，不是检查处理职权；actor明确物价检查机构，去条号并清除自指条件。 |
| 89 | `a21-p0-root-65` | 21 | corrected | medium | 义务主体是负责人任免机关，条文未点名具体机关，按功能主体表示；上一级物价部门是同意机关，事前要求进入time_scope。 |
| 90 | `a22-p0-root-66` | 22 | corrected | high | 主体应明确为物价检查机构；系列动作同属群众性价格监督检查义务，general改investigation，合并保留。 |
| 91 | `a22-p1-root-67` | 22 | corrected | high | “要”表达作为义务，不是other；主体物价部门，消费者协会是监督组织，阶段investigation。 |
| 92 | `a23-p0-root-68` | 23 | corrected | high | 原action_key“是同人民……”缺谓语；应表达“以……为重点”，主体为群众价格监督组织。 |
| 93 | `a23-p1-root-69` | 23 | corrected | high | 主体是群众价格监督人员，不能泛为人员；佩带标志、出示证件义务及条件均正确。 |
| 94 | `a24-p0-root-70` | 24 | confirmed_correct | high | 主体、duty模态、复合动作、investigation阶段及空条件/例外/期间/继承均正确，原quote逐字一致。 |
| 95 | `a25-p0-root-71` | 25 | corrected | high | 主体是列举的工商、审计、财政、税务、公安、标准、计量、银行等部门，不能泛为部门；配合义务阶段investigation。 |
| 96 | `a26-p0-root-72` | 26 | corrected | high | 检举权主体是任何单位和个人，不能只标个人；价格违法行为是权利适用条件。 |
| 97 | `a26-p0-root-73` | 26 | corrected | medium | 主体是物价检查机构，不是泛称机构；保密与奖励同主体同模态，本实例合并保留，有功人员条件仅嵌入奖励动作，不提升为整条适用条件；工程上宜拆两条。 |
| 98 | `a26-p1-root-74` | 26 | corrected | high | 条文未明示奖励实施主体，不能把群众价格监督组织（受奖者）当作actor；条件应为工作有成绩，主体保留未标明。 |
| 99 | `a27-p0-root-75` | 27 | corrected | high | 打击报复是触发行为，依法追究责任是后果；action_key去条号并保留触发行为，consequence单列。 |
| 100 | `a28-p0-root-76` | 28 | corrected | high | 主体是物价检查人员，不能泛为人员；依法办事为价格检查义务，阶段investigation。 |

## 七、校验与限制

- JSONL 共 100 行，`norm_id` 100/100 唯一且与输入顺序一致；每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 98 个 corrected 的 template/applicability 均完整；confirmed_correct 的修正对象为 null。所有非空 `corrected_inherited_from` 目标均存在且无自引用。
- 原引文 100/100 准确；2 个 corrected_quote 均为对应条文逐字连续子串，用于隔离重要价格特别程序。
- 本轮只复核分配的 100 个实例，不推断全库缺陷率；未修改 inventory、黄金集、源码或 Lean 文件。
