# norm-c198 规范实例复核报告

复核对象：`reviews/round2/norm-review/slices-compact/norm-c198.jsonl` 的 **100** 个规范实例，涉及《民用运力国防动员条例》第38—53条（38条）、《公安部对部分刀具实行管制的暂行规定》第1—14条（28条）、《安全生产许可证条例》第1—12条（34条）。

## 一、范围、依据与口径

- 逐条比对切片、`data/semantic/inventory_v2.json` 对应实例及三份 `data/normalized/<document-id>.json` 条文；已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。
- 100/100 输入引文与 inventory 的 `span.quote` 逐字一致，且均为对应 normalized 条文的连续子串；本轮无 `corrected_quote`。100 条均为 `region=main`、`table={}`。
- 三文档在 inventory 中 `skipped_fragments` 均为空，不涉及 skipped-fragments 报告的附件/附表误隔离领域。
- 主体口径：义务、权限、程序及效果规则的主体写入 `actor_role`；penalty/liability 统一采用违法或责任承受主体，处罚机关保留在 `consequence`。定义、目的及未明示主体的效果规则不臆造主体。
- 列表口径：补偿范围、许可条件等无独立谓语的列举项拒绝并并入主干；第51条五项违法因触发行为不同而分别成例，共同处分引导句拒绝。
- 官方法源：[民用运力国防动员条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40e7c6ac0a43)、[公安部对部分刀具实行管制的暂行规定](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40e829a20a56)、[安全生产许可证条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40ee9ee50c0f)。未修改 inventory、黄金集、源码或 normalized 原文。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 3 |
| corrected | 80 |
| rejected | 17 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

修正字段数量（仅 corrected，同一实例可涉及多个字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 44 |
| actor_role | 72 |
| action_key | 73 |
| stage | 27 |
| conditions | 68 |
| exceptions | 1 |
| time_scope | 14 |
| inherited_from | 23 |
| consequence | 21 |
| priority | 0 |
| quote | 0 |
| table | 0 |

## 三、主要缺陷与处理

1. **主体错标**：机构、国家、国务院、人员、部门、政府、公安等修饰语、泛称或处罚机关替代真实主体。已改为国民经济动员机构、财政、国防交通主管机构、许可证颁发管理机关、工厂作坊、商店、责任人员等具体角色。
2. **动作残片与模态**：条号、序号、整句自指及“下列”占位较多。penalty/liability 改为违法构成动作，处罚后果入 `consequence`；定义、目的、施行及有效期规则分别归 definition/purpose/effect。
3. **列表合并与拒绝**：第39条三项补偿范围并入root-85；第6条十三项许可条件并入root-10，列举项均拒绝独立成例；第51条共同处分引导句拒绝，五项违法分别重建为112—116，刑事后果由111统摄。
4. **条件与继承**：删除主体尾巴、全句自指和“下列”占位；补足恢复完成、赔偿范围、责令改正后拒不改正、构成犯罪、许可合规等真实要件。刑事责任只继承基础违法，不把已受强制或罚款误作必要前提。
5. **阶段与时间**：责任处罚、补偿、恢复作业归 execution；许可审查/发证归 general，不予发证决定归 decision；移交前、45日、期满前3个月、每年、定期、上一年度等时间口径单列。
6. **复合规则**：第40条补偿程序链、《公安部对部分刀具实行管制的暂行规定》第11条证件样式与印制两项职责受一行一实例限制保留复合结构，confidence=medium；第38条省略的移交/不恢复主体承前句补足，亦为medium。

## 四、已确认正确清单

| 实例 | 理由 |
|---|---|
| `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a45-p0-root-97` | 第45条。duty、未标明主体（经费管理使用义务未明示具体单位）、“专款专用并接受财政、审计部门的监督”、general阶段及经费范围条件均正确；引文与table无误。 |
| `external-audit-ff8080816f3cbb3c016f40e829a20a56-a4-p0-root-5` | 第4条。prohibition、工作人员、随意带出工作场所、工作场所使用限制条件及general阶段均正确；引文与table无误。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a2-p1-root-3` | 第2条第二款。prohibition、企业、从事生产活动、未取得安全生产许可证条件及general阶段均正确；引文与table无误。 |

## 五、已拒绝清单

| 实例 | 裁决依据 |
|---|---|
| `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a39-p1-一-86` | 第39条第（一）项只是补偿范围列举，无独立规范谓语；已并入a39-p0-root-85的conditions，原other/个人/损失名称动作均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a39-p2-二-87` | 第39条第（二）项只是工资、津贴补偿范围列举，无独立义务或禁止；已并入a39-p0-root-85的conditions。 |
| `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a39-p3-三-88` | 第39条第（三）项只是“其他直接财产损失”的补偿范围兜底项，不是人员义务；已并入a39-p0-root-85的conditions。 |
| `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a51-p0-root-110` | 第51条主干是五项违法共用的处分引导句，单独保留只有“有下列情形之一”占位条件。五项违法已分别重建为a51-p1-一-112至a51-p5-五-116，刑事后果由root-111统摄，故拒绝本重复主干。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p1-一-11` | 第6条第（一）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p2-二-12` | 第6条第（二）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p3-三-13` | 第6条第（三）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p4-四-14` | 第6条第（四）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p5-五-15` | 第6条第（五）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p6-六-16` | 第6条第（六）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p7-七-17` | 第6条第（七）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p8-八-18` | 第6条第（八）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p9-九-19` | 第6条第（九）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p10-十-20` | 第6条第（十）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p11-十一-21` | 第6条第（十一）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p12-十二-22` | 第6条第（十二）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p13-十三-23` | 第6条第（十三）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |

## 六、逐条复核结果

| # | 实例 | 裁决 | 置信度 | 复核证据 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a38-p0-root-81` | corrected | high | 第38条第一款前句。义务主体是国民经济动员机构，不是泛称机构；条件是“需要并能够恢复原有功能”，阶段属动员实施后的恢复作业，移交前时限单列。 |
| 2 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a38-p0-root-82` | corrected | medium | 第38条第一款后句。原文省略移交主体，按前句参与恢复工作的国民经济动员机构、国防交通主管机构和使用单位补足；条件是恢复完成并经检验，阶段为执行，时间口径为及时。 |
| 3 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a38-p1-root-83` | corrected | medium | 第38条第二款前句。“可以不实施”是许可而非义务；主体承前句恢复工作参与主体，条件是不影响原使用功能，阶段为动员实施执行。 |
| 4 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a38-p1-root-84` | corrected | high | 第38条第二款后句。主体明示为国防交通主管机构；不实施恢复后仍须登记造册并列入储备，条件承前句，原泛称机构已修正。 |
| 5 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a39-p0-root-85` | corrected | high | 第39条主干。补偿义务主体是中央财政和县级以上地方各级财政，不是受损单位或个人；三项列举是补偿范围的累积条件，已并入本主干，避免把损失名称当作独立动作。 |
| 6 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a39-p1-一-86` | rejected | high | 第39条第（一）项只是补偿范围列举，无独立规范谓语；已并入a39-p0-root-85的conditions，原other/个人/损失名称动作均拒绝。 |
| 7 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a39-p2-二-87` | rejected | high | 第39条第（二）项只是工资、津贴补偿范围列举，无独立义务或禁止；已并入a39-p0-root-85的conditions。 |
| 8 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a39-p3-三-88` | rejected | high | 第39条第（三）项只是“其他直接财产损失”的补偿范围兜底项，不是人员义务；已并入a39-p0-root-85的conditions。 |
| 9 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a39-p4-root-89` | corrected | high | 第39条末句。这是制定补偿办法的法定职责，不是中立other；主体应保留国务院财政部门及会同部门，动作去掉整句复述。 |
| 10 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a40-p0-root-90` | corrected | medium | 第40条是申报—审核—报批—补偿的复合程序，不能只标受损个人为other。受一行一实例限制，保留三类主体及完整程序链；理想工程结构宜再拆为申报、审核报批、实施补偿三条。 |
| 11 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a41-p0-root-91` | corrected | high | 第41条。执行抚恤优待办法和标准的主体是县级以上地方人民政府退役军人事务部门，不是伤亡人员；条件是履行动员义务遭受人员伤亡。 |
| 12 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a42-p0-root-92` | corrected | high | 第42条第一款。这是财政共同负担义务，主体是中央财政和县级以上地方各级财政；动作补足“共同负担”，不再把全句当条件。 |
| 13 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a42-p1-root-93` | corrected | high | 第42条第二款前段。主体是中央财政，不是未标明；预算列入义务完整，继承第42条第一款经费负担语境正确。 |
| 14 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a42-p1-root-94` | corrected | high | 第42条第二款后段。主体是县级以上地方各级财政，不是本级政府；动作保留“列入本级政府预算”，并直接继承第一款经费负担主干。 |
| 15 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a43-p0-root-95` | corrected | high | 第43条。编制预算并报批是法定义务，主体为国家和县级以上地方各级人民政府国防交通主管机构；本年度工作任务进入时间口径，动作去掉条号和全句复述。 |
| 16 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a44-p0-root-96` | corrected | high | 第44条。这是转致执行规则，条文未明示具体执行主体，不能把“国家”当主体；动作补足经费保障对象，战时及平时特殊情况作为时间范围。 |
| 17 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a45-p0-root-97` | confirmed_correct | high | 第45条。duty、未标明主体（经费管理使用义务未明示具体单位）、“专款专用并接受财政、审计部门的监督”、general阶段及经费范围条件均正确；引文与table无误。 |
| 18 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a46-p0-root-98` | corrected | high | 第46条第一分句。受罚主体是逃避或拒不履行义务的预征单位或个人，处罚机关是设区的市级国防交通主管机构；责令改正入consequence，不能把个人与procedure拼接。 |
| 19 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a46-p0-root-99` | corrected | high | 第46条第二分句。这是拒不改正后的行政强制并处罚款，整体为penalty；“可以”只表示罚款裁量。主体继承第一分句，强制及两档罚款均入consequence。 |
| 20 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a46-p0-root-100` | corrected | high | 第46条第三分句。刑事责任承接基础违法行为，但不以已被强制履行或罚款为必要前提，故只继承root-98、不继承root-99；主体是违法者，侦查追诉机关不是规范主体。 |
| 21 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a47-p0-root-101` | corrected | high | 第47条第一分句。受罚主体是被征民用运力的单位或个人，动作是未按时按地按要求集结；责令改正入consequence，阶段为执行。 |
| 22 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a47-p0-root-102` | corrected | high | 第47条第二分句。刑事责任主体是未集结的被征单位或个人，条件为构成犯罪，并继承root-101的违法语境；原general阶段改为execution。 |
| 23 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a48-p0-root-103` | corrected | high | 第48条第一分句。受罚主体包括两类单位、个人，动作保留“未按国防要求”与“阻碍”两项择一违法行为；处罚机关只进入consequence。 |
| 24 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a48-p0-root-104` | corrected | high | 第48条第二分句。拒不改正后的强制履行及罚款属penalty，主体继承root-103；两档罚款与强制履行完整进入consequence。 |
| 25 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a48-p0-root-105` | corrected | high | 第48条第三分句。刑事责任承接两项基础违法行为，不以已受强制或罚款为必要前提，故继承root-103而非root-104；主体与触发行为须完整。 |
| 26 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a49-p0-root-106` | corrected | high | 第49条第一分句。受罚主体是破坏、阻碍、干扰者，不是公安机关；违法构成包含损失或不良影响结果，治安处罚机关及法源入consequence。 |
| 27 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a49-p0-root-107` | corrected | high | 第49条第二分句。刑事责任主体是违法行为人，条件为构成犯罪，继承root-106的违法语境；公安机关不是刑事责任承受主体。 |
| 28 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a50-p0-root-108` | corrected | high | 第50条第一分句。受罚主体是拒绝或迟延报送的有关部门，本级人民政府是责令机关；上一年度是资料所属期间，动作不再复述全句。 |
| 29 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a50-p0-root-109` | corrected | high | 第50条第二分句。受处分主体是直接责任主管人员和其他直接责任人员；须继承root-108的报送违法及责令限期语境，行政处分入consequence。 |
| 30 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a51-p0-root-110` | rejected | high | 第51条主干是五项违法共用的处分引导句，单独保留只有“有下列情形之一”占位条件。五项违法已分别重建为a51-p1-一-112至a51-p5-五-116，刑事后果由root-111统摄，故拒绝本重复主干。 |
| 31 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a51-p0-root-111` | corrected | high | 第51条刑事后果句。主体责任是直接责任主管人员和其他直接责任人员，不是机构；五项择一违法及“构成犯罪”全部展开，并继承五个分项规则，避免空泛“有下列情形之一”。 |
| 32 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a51-p1-一-112` | corrected | high | 第51条第（一）项。泄露资料是独立违法触发行为；受处分主体是有关机构中直接责任主管人员和其他直接责任人员，处分后果已从被拒主干补入。 |
| 33 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a51-p2-二-113` | corrected | high | 第51条第（二）项。超越权限擅自动员是独立处分触发行为；主体不是泛称机构，行政处分与纪律处分后果完整。 |
| 34 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a51-p3-三-114` | corrected | high | 第51条第（三）项。管理不善并造成严重损失是完整违法构成；主体为直接责任人员，严重损失不得丢失，处分后果补全。 |
| 35 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a51-p4-四-115` | corrected | high | 第51条第（四）项。违法主体是不出具证明且拒不改正的单位所属责任人员，不是“主管机关”；指出后拒不改正要件保留。 |
| 36 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a51-p5-五-116` | corrected | high | 第51条第（五）项。擅自使用动员经费是独立处分触发行为；主体不是主管机关，处分后果补全，阶段为责任执行。 |
| 37 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a52-p0-root-117` | corrected | high | 第52条。这是“平时特殊情况”的法定定义，国家只是定义内容中的主权安全主体，不是规范actor；定义全文不应复制为condition。 |
| 38 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a53-p0-root-118` | corrected | high | 第53条。施行日期是法律效果，不是other；动作去条号，时间口径保留完整起算日期，不再拆成“2004年、1月、1日”三段。 |
| 39 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a1-p0-root-1` | corrected | high | 第1条。公民人身安全是立法保护目的，不是制定主体；条文未明示制订机关，保守记未标明，目的全文不再充当动作或条件。 |
| 40 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a2-p0-root-2` | corrected | high | 第2条。定义模态正确，但action_key含条号且定义全文自指为condition；主体未标明，管制刀具范围应进入定义动作。 |
| 41 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a3-p0-root-3` | corrected | high | 第3条第一款。主体是专业狩猎及地质、勘探等野外作业人员；证明、批准、领证是持有佩带匕首的法定前置程序。“除……以外”是军警配备例外，应进exceptions。 |
| 42 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a3-p1-root-4` | corrected | high | 第3条第二款。“应将”是义务而非other；主体为佩带匕首人员，条件是不再从事原职业，交还匕首与交回证件两项动作完整。 |
| 43 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a4-p0-root-5` | confirmed_correct | high | 第4条。prohibition、工作人员、随意带出工作场所、工作场所使用限制条件及general阶段均正确；引文与table无误。 |
| 44 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a5-p0-root-6` | corrected | high | 第5条第一句。义务主体是制造管制刀具的工厂、作坊，不是未标明；审查同意、公安批准、领证后方可生产的完整程序保留。 |
| 45 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a5-p0-root-7` | corrected | high | 第5条第二句。样品及说明备案义务主体承第一句工厂、作坊；动作补足说明事项，原继承root-6正确。 |
| 46 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a5-p0-root-8` | corrected | high | 第5条第三句。主体承工厂、作坊；产品铸刻商标和号码义务完整。继承应直接指向同条生产主干root-6，而非串联备案句root-7。 |
| 47 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a6-p0-root-9` | corrected | high | 第6条第一句。主体是经销管制刀具的商店，不是未标明；批准义务完整，动作去掉条号。 |
| 48 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a6-p0-root-10` | corrected | high | 第6条第二句。建立购销登记制度是商店义务，不是公安机关的procedure；备检查是目的/后续用途，阶段为一般经营而非investigation。 |
| 49 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a7-p0-root-11` | corrected | high | 第7条第一句。购买主体包括单位和个人，不能只标个人；符合持有、使用规定是完整义务，阶段为一般交易管制。 |
| 50 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a7-p0-root-12` | corrected | high | 第7条第二句。这是军队、警察购买管制刀具的专门程序，不是other；定购主体是县、团以上单位，批准函件和指定单位两项要素保留。 |
| 51 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a7-p0-root-13` | corrected | high | 第7条第三句。所属单位申请购买证、人员凭证购买构成复合程序；主体不能泛称人员，也不能遗漏所属单位，模态由other改为procedure。 |
| 52 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a7-p0-root-14` | corrected | high | 第7条第四句。这是凭介绍信向批准商店购买的程序规则，不是other；购买主体按句义补足，介绍信与批准经销商店两项要素完整。 |
| 53 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a8-p0-root-15` | corrected | high | 第8条第一句。主体是使用管制刀具的单位，不是未标明；三项管理义务完整。阶段属一般使用保管，不是investigation。 |
| 54 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a8-p0-root-16` | corrected | high | 第8条第二句。原prohibition只截取赠送转借，遗漏“妥善保管”积极义务；改以复合duty完整保留义务与禁止，阶段为一般保管。 |
| 55 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a8-p0-root-17` | corrected | high | 第8条第三句。报告义务主体承前句持有刀具的个人，不是公安保卫部门；条件是发现丢失、被盗，动作补“及时”，阶段为一般保管。 |
| 56 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a8-p0-root-18` | corrected | high | 第8条第四句。这是保管不当造成严重后果的责任规则，主体是有关人员和单位领导；条件保留保管不当、丢失被盗、严重后果三项，责任后果单列，阶段改为execution。 |
| 57 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a9-p0-root-19` | corrected | high | 第9条第一句。严禁任何单位和个人，主体明示，不是未标明；动作去除条号，保留非法制造、销售和贩卖的完整禁止对象。 |
| 58 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a9-p0-root-20` | corrected | high | 第9条第二句。主体承前句任何单位和个人；禁止对象为非法携带进入列举公共场所或乘坐列举交通工具，原继承root-19正确。 |
| 59 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a10-p0-root-21` | corrected | high | 第10条第一句。义务主体包括制造销售单位和持匕首的专业人员，不能只标人员；本规定下达后进入time_scope，补办登记许可动作完整。 |
| 60 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a10-p0-root-22` | corrected | high | 第10条第二句。“应一律自动送交”是义务，不是other；主体是非因生产工作需要持刀的单位和个人，公安机关是交付对象。 |
| 61 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a11-p0-root-23` | corrected | medium | 第11条。本条含公安部规定样式与省级公安厅局统一印制两项并列职责；受一行一实例限制以复合duty保留，主体和动作完整，不再标未标明。 |
| 62 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a12-p0-root-24` | corrected | high | 第12条第一款。制订管理办法是民族自治区的职责，不是other；少数民族生活习惯需要是适用条件，动作补足办法管理对象。 |
| 63 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a12-p1-root-25` | corrected | high | 第12条第二款。“只准在民族自治地方销售”是地域限制，宜表述为禁止在自治地方以外销售；主体为销售者，原文不是中立other，继承root-24正确。 |
| 64 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a13-p0-root-26` | corrected | high | 第13条第一分句。受罚主体是非法制造、销售、携带、私自保存者，不是公安机关；取缔、没收、治安处罚完整进入consequence，阶段为执行。 |
| 65 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a13-p0-root-27` | corrected | high | 第13条第二分句。刑事责任主体是违法者，不是公安机关；三项要件妨害公共安全、情节严重、触犯刑律全部保留，并继承root-26违法语境。 |
| 66 | `external-audit-ff8080816f3cbb3c016f40e829a20a56-a14-p0-root-28` | corrected | high | 第14条。“可根据”是制定地方办法的权限，不是procedure；备案是行使权限后的程序义务，合并入动作，主体为省级人民政府。 |
| 67 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a1-p0-root-1` | corrected | high | 第1条。这是立法目的和依据条款，purpose可保留；未明示制定主体，不臆造actor，目的全文不应进入action_key或conditions。 |
| 68 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a2-p0-root-2` | corrected | high | 第2条第一款。本条设定安全生产许可制度并界定“企业”简称，other可保留；动作去条号，企业范围进入动作，不再自指为条件。 |
| 69 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a2-p1-root-3` | confirmed_correct | high | 第2条第二款。prohibition、企业、从事生产活动、未取得安全生产许可证条件及general阶段均正确；引文与table无误。 |
| 70 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a3-p0-root-4` | corrected | high | 第3条第一款。主体是国务院安全生产监督管理部门，不是国务院；颁发和管理是职责义务，不是中立other，动作去条号。 |
| 71 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a3-p1-root-5` | corrected | high | 第3条第二款。主体是省级安全生产监督管理部门；前款规定以外的范围须保留，颁发管理及接受指导监督两项职责完整，继承root-4。 |
| 72 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a3-p2-root-6` | corrected | high | 第3条第三款。主体是国家煤矿安全监察机构，不是国家；中央管理煤矿企业的许可证颁发管理职责完整，模态改为duty。 |
| 73 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a3-p3-root-7` | corrected | high | 第3条第四款。主体是省级设立的煤矿安全监察机构；前款规定指root-6的中央煤矿企业许可规则，其他煤矿企业范围及接受指导监督义务完整。 |
| 74 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a4-p0-root-8` | corrected | high | 第4条。主体是省级建设主管部门，不是省级人民政府本身；颁发管理及接受指导监督为职责义务，动作去条号。 |
| 75 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a5-p0-root-9` | corrected | high | 第5条。主体是省级民用爆炸物品行业主管部门；颁发管理及接受指导监督义务完整，不能标为泛称政府或other。 |
| 76 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p0-root-10` | corrected | high | 第6条主干。企业取得许可须具备十三项累积条件，已全部展开入conditions；不能用“下列”占位，也不能把各项条件拆成独立义务。 |
| 77 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p1-一-11` | rejected | high | 第6条第（一）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 78 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p2-二-12` | rejected | high | 第6条第（二）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 79 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p3-三-13` | rejected | high | 第6条第（三）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 80 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p4-四-14` | rejected | high | 第6条第（四）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 81 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p5-五-15` | rejected | high | 第6条第（五）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 82 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p6-六-16` | rejected | high | 第6条第（六）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 83 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p7-七-17` | rejected | high | 第6条第（七）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 84 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p8-八-18` | rejected | high | 第6条第（八）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 85 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p9-九-19` | rejected | high | 第6条第（九）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 86 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p10-十-20` | rejected | high | 第6条第（十）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 87 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p11-十一-21` | rejected | high | 第6条第（十一）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 88 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p12-十二-22` | rejected | high | 第6条第（十二）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 89 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a6-p13-十三-23` | rejected | high | 第6条第（十三）项只是企业取得安全生产许可证的累积条件，无独立规范谓语；已并入a6-p0-root-10的conditions，原other及错误actor/stage均拒绝。 |
| 90 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a7-p0-root-24` | corrected | high | 第7条第一句。企业生产前申请领证并提供文件资料义务完整；生产前时限单列，原general阶段可保留。 |
| 91 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a7-p0-root-25` | corrected | high | 第7条第二句。审查发证主体是许可证颁发管理机关，不是企业；45日期限及起算点完整，符合条件是发证前提，继承root-24申请语境。 |
| 92 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a7-p0-root-26` | corrected | high | 第7条第三句。不予发证并书面说明理由是颁发机关的决定及通知义务；条件为不符合法定安全生产条件，继承root-25审查分支，阶段以不予发证决定为准。 |
| 93 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a7-p1-root-27` | corrected | high | 第7条第二款。煤矿企业须以矿井为单位分别取证；原条件错误承袭“不符合条件不予发证”，本款是独立取证义务，阶段为一般许可。 |
| 94 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a8-p0-root-28` | corrected | high | 第8条。规定统一式样是国务院安全生产监督管理部门的职责，不是other；主体去除泛称国务院，动作补“统一”。 |
| 95 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a9-p0-root-29` | corrected | high | 第9条第一款前句。证件有效期是法律效果，不是other；定义全文不应入conditions，3年进入time_scope。 |
| 96 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a9-p0-root-30` | corrected | high | 第9条第一款后句。需要延期的企业负有办理义务；期满前3个月是完整时限，原颁发管理机关保留，继承root-29有效期规则。 |
| 97 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a9-p1-root-31` | corrected | high | 第9条第二款。这是符合合规及无死亡事故条件、经原机关同意后不再审查并延期3年的法律效果；主体是颁发管理机关，四项条件完整，继承有效期与延期规则。 |
| 98 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a10-p0-root-32` | corrected | high | 第10条。义务主体明示为许可证颁发管理机关，不是未标明；档案管理和定期公布两项义务完整，定期进入time_scope。 |
| 99 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a11-p0-root-33` | corrected | high | 第11条。主体是三类许可证颁发管理机关，不是企业；每年通报义务完整，年度时限单列。 |
| 100 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a12-p0-root-34` | corrected | high | 第12条。主体是国务院及省级安全生产监督管理部门，不能只标国务院；对企业取证情况的监督是职责义务，不是other，动作去条号。 |

## 七、与历史缺陷报告的交叉核对

- `major-defects` 两项 major 分别针对劳动合同法与立法法，本片无直接重叠；但本片重复出现同型问题：对象/法源/处罚机关作主体、动作残片、条件丢失、列表引导句与分项重复。本轮按“主体＋触发行为＋后果＋阶段”重建，未把通用处罚后果单独当作规则身份。
- `skipped-fragments` 报告涉及的附件、税率表、事故等级表等不在本片；三文档均无 skipped_fragments，table 全空，无需恢复碎片。
- confidence=medium 仅用于省略主体补足或复合职责/程序保留的建模口径；实体法含义可由条文确定，无 `needs_legal_review`。

## 八、校验结论

- 输出 100 行，norm_id 与输入 100 行一一对应且无重复；verdict、confidence 均在允许枚举内。
- corrected 行均含完整 `corrected_template` 与 `corrected_applicability`；confirmed_correct/rejected 行对应字段为 null。
- 每条均含 evidence 与对应文档 official_url；引文无需更正，region/table 无需更正。
