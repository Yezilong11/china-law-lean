# norm-c125 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c125.jsonl](<reviews/round2/norm-review/slices-compact/norm-c125.jsonl>) 全部 **100** 个实例，均为《中华人民共和国刑法》（`criminal-law-2020`，2020年修正，2021年3月1日施行），覆盖第二百九十二条第四项至第三百一十八条第二项的本片范围。
- 原文依据：[criminal-law-2020.json](<data/normalized/criminal-law-2020.json#L4530-L4952>)。100/100 `quote` 均为对应条文连续原文；起始偏移与 inventory span 一致。全部 `region=main`、`table={}`，本片无表格或附件重建事项。
- 语义基线：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、规范总数 26878。100/100 `norm_id` 唯一匹配；切片字段与 inventory 的 template、applicability、inherited_from、table 一致。
- 已交叉读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 不直接涉及本片，但本片重复呈现其揭示的“对象/法益作主体、动作整句化、条件污染、模态误判、错误继承”失败模式。专家碎片报告所列刑法27个附件碎片属于第452条，不涉及本片。
- 官方法源：[国家法律法规数据库《中华人民共和国刑法》](<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92>)，URL 取自 normalized 元数据；本复核以仓内官方来源快照为准，未访问外网。
- 本轮只写本报告及同名 JSONL，未修改 inventory、黄金集、normalized、源码或 Lean 文件。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 100 | 100% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 84**，**medium 16**，**low 0**。
本片没有 `confirmed_correct`：每个保留实例至少在 modality、actor_role、action_key、consequence、stage、conditions、time_scope、priority 或 inherited_from 之一存在实质问题；并非引文错误。没有 `rejected`：100条均具有独立或可关联的规范价值。没有 `needs_legal_review`：实体法含义均可由现行条文确定，medium 仅表示省略主体、复合单位责任、定义模态或主干/子项粒度等建模口径。

| 修正后 modality | 数量 |
|---|---:|
| penalty | 82 |
| procedure | 12 |
| definition | 6 |

| 修正后 stage | 数量 |
|---|---:|
| general | 86 |
| investigation | 1 |
| execution | 13 |

| 字段 | 修正实例数 |
|---|---:|
| modality | 86 |
| actor_role | 100 |
| action_key | 100 |
| consequence | 95 |
| stage | 53 |
| priority | 6 |
| conditions | 100 |
| exceptions | 0 |
| time_scope | 75 |
| inherited_from | 51 |

## 三、判定口径与主要修复

1. **模态刑法化**：直接配置主刑、附加刑、罚金、没收财产或从重处罚的规范改为 `penalty`；转致定罪、数罪并罚、竞合择一重罪保留 `procedure`；第294条组织特征与第306条第二款排除适用归 `definition`。
2. **主体从对象回归行为人**：清除“国家”“法律”“人民法院”“司法机关”“工作人员”“组织”“人员”等被规范来源、机关、行为对象或动作名词劫持的 actor；恢复国家机关工作人员、邮政工作人员、诉讼参与人、司法工作人员、罪犯、单位及直接责任人员等真实角色。条文未列具体身份时用“行为人”或按行为内容描述，不把受保护对象当主体。
3. **动作与后果分离**：删除条号、项号和法定刑拼接；`action_key` 保留可验证的核心行为，完整法定刑、罚金、没收财产、转致结果进入 `consequence`。
4. **阶段去关键词误判**：分则犯罪与刑罚配置一般用 `general`；第311条司法机关调查情境用 `investigation`；第315—317条关押、押解和越狱情境用 `execution`。纠正由“罚金/没收/判决/裁定/刑事诉讼”等词触发的 `execution`、`decision`、`review` 误判。
5. **条件与继承**：删除整句重复和“下列”空指针；补回基础犯罪、身份、目的、手段、情节、结果及择一关系。加重档直接继承基础罪；平级列举项直接继承主干，不串联前一项。第292条第五款回到基础聚众斗殴罪，第316条第二款清除对脱逃罪的错误继承。
6. **时间范围**：`time_scope` 记录自由刑的完整开闭边界，如“三年以上十年以下”“七年以上”；不再使用“五年|十年”等碎片。无期徒刑、死刑、罚金、没收财产完整保留在 `consequence`，不虚构成数字刑期。转致条款未在本句明列刑期，`time_scope` 置空。
7. **引文与表格**：100/100原引文准确，所有 `corrected_quote=null`；全部 `table={}` 正确。本轮无 `corrected_quote` 非空行。

## 四、拆分、合并与拒绝决定

- **保留拆分**：第293条主干与四项、第293条之一主干与三项、第309条主干与四项、第315条主干与四项、第318条加重主干与两项均保留为“主干—子规则”结构；子规则直接继承主干，主干条件完整纳入各子项，避免空指针。
- **刑罚档保留**：第295、300、303、305、306、307、307之一、308、310、312、313、316、317、318条各基本档、加重档、减轻档分别保留；不同情节对应不同法定刑，不合并为一条。
- **定义保留**：第294条第五款主干与四项特征、第306条第二款排除适用均保留为 `definition`，不按义务或独立刑罚处理。
- **复合单位责任暂合并**：1141、1150、1162、1165 同时规定单位罚金与责任人员处罚。受一行一实例限制，以复合 actor 与完整 `consequence` 保留，confidence=medium；工程落地应拆为“单位”和“直接负责的主管人员/其他直接责任人员”两例。
- **无拒绝项**：100个 norm_id 对应不同 span 或不同规范内容，未发现同 span、同主体、同动作、同条件的重复对；所有列举项、定义项和转致规则均有独立或关联规范价值。

## 五、需工程修复清单

1. 刑罚模态识别：`处…有期徒刑/拘役/管制/罚金/剥夺政治权利` 应优先映射 `penalty`，不得因不含“罚款/没收”而落为 `other`；`可以并处罚金` 不是 permission。
2. 主体解析：阻止“国家、法律、人民法院、司法机关、工作人员、组织、人员”等在没有谓语主体资格时成为 actor；对“对首要分子和其他积极参加的”“对负责人和直接责任人员”等处罚对象进行主体化。
3. 动作/后果分离：直接刑罚的 `action_key` 只保留犯罪行为，法定刑写入 `consequence`；`action_text` 不得复制含条号/项号的整句。
4. 条件继承：加重档必须继承基础罪行为；平级列举项直接继承主干；数罪并罚、竞合、单位责任须保留全部累积要件和真实引用范围。
5. 阶段词典：把“罚金/没收/判决/裁定/刑事诉讼”从宽泛关键词触发中隔离；实体刑事规范默认 `general`，调查与监管执行语境分别使用 `investigation`、`execution`。
6. 复合规范拆分：1141、1150、1162、1165 建立单位与个人双实例；第293、293之一、309、315、318条建立 chapeau—item 关联而非 item 串联。
7. 时间字段：自由刑使用完整区间表达；转致条款不复制被引条文刑期；死刑、无期、罚金、没收财产不进入数字 `time_scope`。
8. span/模板重算：所有 corrected 行需按结果中的 `corrected_template.id`、applicability scope 和 `corrected_inherited_from` 重建；本片无需改动 quote/span/table。

## 六、需仲裁清单（无 needs_legal_review）

- **主干/子项粒度**：本稿保留列举项为继承主干的 `penalty` 子规则，主干条件完整纳入各子项；若系统要求原子规则，可把子项降为 chapeau 的择一条件，但不得丢失任一情形。涉及1086—1090、1092—1095、1151—1155、1167—1171、1181—1183。
- **复合单位责任粒度**：1141、1150、1162、1165 是拆两条还是保留复合主体，需要工程 schema 仲裁；法律内容上不得遗漏单位罚金或责任人员处罚。
- **第306条第二款模态**：本稿归 `definition` 且 `priority=exception`；若项目把排除适用统一归 `effect`，可迁移模态，但“证据失实”且“不是有意伪造”两项条件必须保留。
- **阶段枚举**：第315—317条使用 `execution` 表示关押/押解/越狱的执行语境；若系统增加 `criminal_execution` 或 `sentencing`，应统一迁移而非改变实体内容。
- **省略主体口径**：第311、313、314、316条第二款等按行为内容描述主体；若建模规范要求只允许条文明示主体，可统一改为“未标明”，但不得改用司法机关、人民法院等对象/机关。

## 七、逐条复核表（100/100）

完整 `corrected_template`、`corrected_applicability`、`corrected_inherited_from`、证据与官方链接见 [norm-c125.jsonl](<reviews/round2/norm-review/results/norm-c125.jsonl>)。

| # | norm_id | 裁决 | 模态/主体/阶段 | time_scope | 置信度 | 关键复核结论 |
|---:|---|---|---|---|---:|---|
| 1 | `criminal-law-2020-a292-p4-四-1084` | corrected | penalty / 聚众斗殴的首要分子和其他积极参加的人 / general | 三年以上十年以下 | high | 第四项是第292条加重刑主干下的独立加重情形，不是第三项的连续加重；原other、未标明主体、项号动作、空时间和错指1083均须修正，直接继承加重刑主干1080。 |
| 2 | `criminal-law-2020-a292-p5-root-1085` | corrected | procedure / 聚众斗殴致人重伤、死亡的人 / general | — | high | 本款适用于聚众斗殴致人重伤、死亡的全部情形，并非仅承接持械斗殴项；原错继承1084，应回到基础聚众斗殴规范1079，转致规则保留procedure。 |
| 3 | `criminal-law-2020-a293-p0-root-1086` | corrected | penalty / 实施寻衅滋事行为的人 / general | 五年以下 | medium | 主干是刑罚规范而非other；原条件仅“下列”为空指针。本行完整纳入四项择一情形，四项另保留为子规则；主干/子项粒度属建模口径，实体含义明确。 |
| 4 | `criminal-law-2020-a293-p1-一-1087` | corrected | penalty / 实施寻衅滋事行为的人 / general | 五年以下 | high | 第一项是寻衅滋事罪的择一行为，应继承主干1086而非自成一般规则；补回破坏社会秩序共同要件，动作去项号，刑罚入consequence。 |
| 5 | `criminal-law-2020-a293-p2-二-1088` | corrected | penalty / 实施寻衅滋事行为的人 / general | 五年以下 | high | 第二项与第一项平级，原串联继承1087错误；应直接继承主干1086，保留情节恶劣和破坏社会秩序要件。 |
| 6 | `criminal-law-2020-a293-p3-三-1089` | corrected | penalty / 实施寻衅滋事行为的人 / general | 五年以下 | high | 第三项应直接继承主干1086，不能串继承第二项；补回破坏社会秩序共同要件，动作与刑罚分离。 |
| 7 | `criminal-law-2020-a293-p4-四-1090` | corrected | penalty / 实施寻衅滋事行为的人 / general | 五年以下 | high | 第四项应直接继承主干1086；公共场所秩序严重混乱是实体结果条件，不能仅重复为动作，原平级继承1089须清除。 |
| 8 | `criminal-law-2020-a293-p5-root-1091` | corrected | penalty / 纠集他人多次实施寻衅滋事行为的人 / general | 五年以上十年以下 | high | “可以并处罚金”是裁量附加刑，不使主规范成为permission；本档为penalty。前款行为涵盖四项，原仅继承第四项1090过窄，且动作只剩并处罚金。 |
| 9 | `criminal-law-2020-a293之一-p0-root-1092` | corrected | penalty / 催收高利放贷等产生的非法债务的人 / general | 三年以下 | medium | 主干是催收非法债务罪的刑罚规范；原条件仅“有下列情形之一”。本行纳入三项择一情形并保留子规则，模态由other改penalty。 |
| 10 | `criminal-law-2020-a293之一-p1-一-1093` | corrected | penalty / 催收高利放贷等产生的非法债务的人 / general | 三年以下 | high | 第一项须继承主干1092的非法债务与情节严重要件；原other、未标明主体、项号动作均不准确。 |
| 11 | `criminal-law-2020-a293之一-p2-二-1094` | corrected | penalty / 催收高利放贷等产生的非法债务的人 / general | 三年以下 | high | 第二项与第一项平级，应直接继承主干1092；原串联继承1093错误，且遗漏非法债务和情节严重共同要件。 |
| 12 | `criminal-law-2020-a293之一-p3-三-1095` | corrected | penalty / 催收高利放贷等产生的非法债务的人 / general | 三年以下 | high | 第三项应直接继承主干1092；原串联继承1094错误，动作去项号并补回催收非法债务语境。 |
| 13 | `criminal-law-2020-a294-p0-root-1096` | corrected | penalty / 组织、领导黑社会性质的组织的人 / general | 七年以上 | high | 组织、领导黑社会性质组织罪直接配置刑罚，other应改penalty；原actor=组织是动作名词而非主体，条号和刑罚不应进入动作键。 |
| 14 | `criminal-law-2020-a294-p0-root-1097` | corrected | penalty / 积极参加黑社会性质的组织的人 / general | 三年以上七年以下 | high | 积极参加者是平行受罚主体，不是“可以”许可；主规范为penalty。应继承组织、领导罪的基本组织语境1096，而非把并处罚金当动作。 |
| 15 | `criminal-law-2020-a294-p0-root-1098` | corrected | penalty / 其他参加黑社会性质的组织的人 / general | 三年以下 | high | 其他参加者应直接继承基本组织犯罪语境1096，不能串联积极参加档；可以并处罚金是附加刑裁量，主规范仍为penalty。 |
| 16 | `criminal-law-2020-a294-p1-root-1099` | corrected | penalty / 境外黑社会组织的人员 / general | 三年以上十年以下 | high | 境外黑社会组织人员发展成员是独立犯罪，other应改penalty；actor应保留境外黑社会组织人员限定，stage回归general。 |
| 17 | `criminal-law-2020-a294-p2-root-1100` | corrected | penalty / 国家机关工作人员 / general | 五年以下 | high | 主体明定为国家机关工作人员，原actor=国家过泛；包庇与纵容是择一行为，other应改penalty，动作去条号并分离刑罚。 |
| 18 | `criminal-law-2020-a294-p2-root-1101` | corrected | penalty / 国家机关工作人员 / general | 五年以上 | high | 本档是前句身份犯罪的加重刑，原遗漏基础行为且未继承1100；应保留包庇/纵容行为并增加情节严重条件。 |
| 19 | `criminal-law-2020-a294-p3-root-1102` | corrected | procedure / 犯前三款罪又有其他犯罪行为的人 / general | — | high | 数罪并罚规则覆盖前三款全部犯罪与刑档，不是“国家”实施的行为；procedure可保留，但动作、条件和继承须重建。 |
| 20 | `criminal-law-2020-a294-p4-root-1103` | corrected | definition / 黑社会性质的组织 / general | — | medium | 本句定义黑社会性质组织的认定要件，不是组织自身的duty；应改definition。与四项特征子规则的粒度可在工程侧统一，实体定义内容不变。 |
| 21 | `criminal-law-2020-a294-p5-一-1104` | corrected | definition / 黑社会性质的组织 / general | — | high | 第一项是定义的首要组织性特征，应继承定义主干1103；原other与空条件不能表达其定义功能。 |
| 22 | `criminal-law-2020-a294-p6-二-1105` | corrected | definition / 黑社会性质的组织 / general | — | high | 第二项是经济特征，应与第一项并列继承定义主干1103，而不是独立执行规范；原other、空条件须修正。 |
| 23 | `criminal-law-2020-a294-p7-三-1106` | corrected | definition / 黑社会性质的组织 / general | — | high | 第三项是行为特征；原conditions错抄第二项经济特征，属于明确内容错误，必须改回暴力威胁、多次违法犯罪、欺压残害群众，并继承1103。 |
| 24 | `criminal-law-2020-a294-p8-四-1107` | corrected | definition / 黑社会性质的组织 / general | — | high | 第四项是非法控制/重大影响特征；国家工作人员是可能被利用的对象，不是规范主体，原actor=国家错误。应继承定义主干1103。 |
| 25 | `criminal-law-2020-a295-p0-root-1108` | corrected | penalty / 传授犯罪方法的人 / general | 五年以下 | high | 传授犯罪方法罪基本刑，other应改penalty；原动作含条号、条件重复整句，法定刑应移入consequence。 |
| 26 | `criminal-law-2020-a295-p0-root-1109` | corrected | penalty / 传授犯罪方法的人 / general | 五年以上十年以下 | high | 情节严重加重档应继承基本传授犯罪方法罪1108；原整句动作和条件不含基础行为，时间仅“五年|十年”失去开闭边界。 |
| 27 | `criminal-law-2020-a295-p0-root-1110` | corrected | penalty / 传授犯罪方法的人 / general | 十年以上 | high | 特别严重档直接继承基本罪1108，不应串继承情节严重档1109；无期徒刑完整保留在consequence，time_scope仅记十年以上。 |
| 28 | `criminal-law-2020-a296-p0-root-1111` | corrected | penalty / 集会、游行、示威的负责人和直接责任人员 / general | 五年以下 | high | 受罚主体是集会、游行、示威的负责人和直接责任人员，不是“法律”；procedure应改penalty。三项择一违法情形与拒不服从解散命令、严重破坏秩序须分层。 |
| 29 | `criminal-law-2020-a297-p0-root-1112` | corrected | penalty / 行为人 / general | 三年以下 | high | 违反法律规定是规范语境，不是actor；本罪配置刑罚，other应改penalty，动作去条号并保留武器、管制刀具、爆炸物范围。 |
| 30 | `criminal-law-2020-a298-p0-root-1113` | corrected | penalty / 行为人 / general | 五年以下 | high | 本罪配置刑罚，other应改penalty；原未标明主体可具体化为行为人，动作去条号，公共秩序混乱单列为结果条件。 |
| 31 | `criminal-law-2020-a299-p0-root-1114` | corrected | penalty / 行为人 / general | 三年以下 | high | 侮辱国旗、国徽罪基本刑，other应改penalty；公共场合、故意及法定侮辱方式须完整保留，条号从动作删除。 |
| 32 | `criminal-law-2020-a299-p1-root-1115` | corrected | procedure / 行为人 / general | — | high | 国歌侮辱规则准用前款刑罚，procedure可保留；原动作整句、条件重复且遗漏前款继承，应补1114并保留公共场合、故意、情节严重。 |
| 33 | `criminal-law-2020-a299之一-p0-root-1116` | corrected | penalty / 行为人 / general | 三年以下 | high | 侵害英雄烈士名誉、荣誉罪配置刑罚，other应改penalty；动作去条号，社会公共利益损害与情节严重为累积条件。 |
| 34 | `criminal-law-2020-a300-p0-root-1117` | corrected | penalty / 组织、利用会道门、邪教组织或者利用迷信破坏国家法律、行政法规实施的人 / general | 三年以上七年以下 | high | 本罪配置刑罚，other应改penalty；actor=组织不能表达完整行为主体，动作去条号并保留组织、利用和破坏法律实施的范围。 |
| 35 | `criminal-law-2020-a300-p0-root-1118` | corrected | penalty / 组织、利用会道门、邪教组织或者利用迷信破坏国家法律、行政法规实施的人 / general | 七年以上 | high | 特别严重档原遗漏基础犯罪且未继承1117；应继承基本行为，stage由execution回归general，无期徒刑留在consequence。 |
| 36 | `criminal-law-2020-a300-p0-root-1119` | corrected | penalty / 组织、利用会道门、邪教组织或者利用迷信破坏国家法律、行政法规实施的人 / general | 三年以下 | high | 情节较轻是独立减轻档，应直接继承基本罪1117，不能因排在特别严重档后而串继承；原other、空继承和execution均须修正。 |
| 37 | `criminal-law-2020-a300-p1-root-1120` | corrected | procedure / 组织、利用会道门、邪教组织或者利用迷信蒙骗他人的人 / general | — | high | 蒙骗他人致重伤、死亡准用第一款全部刑档，procedure可保留；原未列继承，且动作整句重复，应继承1117—1119三档。 |
| 38 | `criminal-law-2020-a300-p2-root-1121` | corrected | procedure / 犯第一款罪的人 / general | — | high | 数罪并罚覆盖第一款罪的全部刑档；原procedure可保留，但actor=组织过泛、条件重复且遗漏继承，应重建为累积两项条件。 |
| 39 | `criminal-law-2020-a301-p0-root-1122` | corrected | penalty / 聚众淫乱活动的首要分子或者多次参加的人 / general | 五年以下 | high | 聚众淫乱活动罪直接配置刑罚，other应改penalty；受罚主体是首要分子或者多次参加者，原未标明主体且动作含条号。 |
| 40 | `criminal-law-2020-a301-p1-root-1123` | corrected | procedure / 引诱未成年人参加聚众淫乱活动的人 / general | — | high | 引诱未成年人参加聚众淫乱活动是准用前款并从重的规则，procedure可保留；应继承1122，priority标aggravated，原整句动作须清理。 |
| 41 | `criminal-law-2020-a302-p0-root-1124` | corrected | penalty / 行为人 / general | 三年以下 | high | 盗窃、侮辱、故意毁坏尸体尸骨骨灰罪配置刑罚，other应改penalty；动作去条号并完整保留三种行为与对象。 |
| 42 | `criminal-law-2020-a303-p0-root-1125` | corrected | penalty / 聚众赌博或者以赌博为业的人 / general | 三年以下 | high | 赌博罪基本刑，other应改penalty；以营利为目的是独立主观条件，动作去条号并分离法定刑。 |
| 43 | `criminal-law-2020-a303-p1-root-1126` | corrected | penalty / 开设赌场的人 / general | 五年以下 | high | 开设赌场罪是独立罪名，不是赌博罪的加重档；原错继承1125须清除。other应改penalty，动作与刑罚分离。 |
| 44 | `criminal-law-2020-a303-p1-root-1127` | corrected | penalty / 开设赌场的人 / general | 五年以上十年以下 | high | 情节严重档应继承开设赌场基本罪1126；原整句动作、重复条件及“五年|十年”时间碎片须修正。 |
| 45 | `criminal-law-2020-a303-p2-root-1128` | corrected | procedure / 组织中华人民共和国公民参与国（境）外赌博的人 / general | — | high | 组织公民境外赌博准用前款两档处罚，procedure可保留；原actor=组织不精确、条件重复且遗漏继承，应继承1126与1127。 |
| 46 | `criminal-law-2020-a304-p0-root-1129` | corrected | penalty / 邮政工作人员 / general | 二年以下 | high | 邮政工作人员犯罪配置刑罚，other应改penalty；actor=工作人员须限定为邮政工作人员，重大损失结果单列条件，动作去条号。 |
| 47 | `criminal-law-2020-a305-p0-root-1130` | corrected | penalty / 证人、鉴定人、记录人、翻译人 / general | 三年以下 | high | 伪证罪基本刑，other应改penalty；原未标明主体遗漏四类诉讼参与人，stage=review不能准确表示刑事诉讼语境，改general并保留意图要件。 |
| 48 | `criminal-law-2020-a305-p0-root-1131` | corrected | penalty / 证人、鉴定人、记录人、翻译人 / general | 三年以上七年以下 | high | 情节严重加重档应继承基本伪证罪1130；原仅“情节严重的”缺少犯罪主体与行为，时间碎片“三年|七年”须改为完整区间。 |
| 49 | `criminal-law-2020-a306-p0-root-1132` | corrected | penalty / 辩护人、诉讼代理人 / general | 三年以下 | high | 辩护人、诉讼代理人妨害作证罪基本刑，other应改penalty；原actor=当事人是行为对象而非主体，动作含条号且整句化。 |
| 50 | `criminal-law-2020-a306-p0-root-1133` | corrected | penalty / 辩护人、诉讼代理人 / general | 三年以上七年以下 | high | 情节严重档应继承基本罪1132；原actor=当事人错误、动作仅“情节严重的”不完整，且时间区间被拆碎。 |
| 51 | `criminal-law-2020-a306-p1-root-1134` | corrected | definition / 辩护人、诉讼代理人 / general | — | medium | 本款是伪造证据罪的排除适用/解释规则，不是一般other；本稿归definition并标exception。其与effect的模态选择属建模口径，但“失实且非故意”两项条件必须保留。 |
| 52 | `criminal-law-2020-a307-p0-root-1135` | corrected | penalty / 行为人 / general | 三年以下 | high | 妨害作证罪基本刑，other应改penalty；动作去条号，暴力、威胁、贿买等手段作为条件，主体补为行为人。 |
| 53 | `criminal-law-2020-a307-p0-root-1136` | corrected | penalty / 行为人 / general | 三年以上七年以下 | high | 情节严重档应继承基本妨害作证罪1135；原仅“情节严重的”缺少基础行为，时间碎片须改为完整区间。 |
| 54 | `criminal-law-2020-a307-p1-root-1137` | corrected | penalty / 帮助当事人毁灭、伪造证据的人 / general | 三年以下 | high | 帮助毁灭、伪造证据罪是独立罪名，actor=当事人对象错误，应为帮助行为人；other应改penalty，原动作去条号并保留情节严重。 |
| 55 | `criminal-law-2020-a307-p2-root-1138` | corrected | penalty / 司法工作人员 / general | — | high | 司法工作人员犯前两款罪从重处罚是刑罚加重规则，不是other；主体可保留司法工作人员，priority=aggravated，并继承前两款全部保留实例。 |
| 56 | `criminal-law-2020-a307之一-p0-root-1139` | corrected | penalty / 以捏造的事实提起民事诉讼的人 / general | 三年以下 | high | 虚假诉讼罪基本刑，other应改penalty；原stage=review过泛，改general，动作去条号并保留妨害司法秩序/严重侵害权益的择一结果。 |
| 57 | `criminal-law-2020-a307之一-p0-root-1140` | corrected | penalty / 以捏造的事实提起民事诉讼的人 / general | 三年以上七年以下 | high | 情节严重档应继承基本虚假诉讼罪1139；原整句动作、重复条件和“三年|七年”时间碎片须修正。 |
| 58 | `criminal-law-2020-a307之一-p1-root-1141` | corrected | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / general | — | medium | 单位责任条款同时处罚单位和责任人员，原procedure/人员不能承载双主体；本稿以复合actor和penalty完整保留，工程上宜拆单位与个人两例。 |
| 59 | `criminal-law-2020-a307之一-p2-root-1142` | corrected | procedure / 有第一款行为的人 / general | — | high | 本款是竞合择一重罪并从重规则，procedure可保留；原actor=人员过泛、条件重复且遗漏第一款两档继承，三项累积条件须分列。 |
| 60 | `criminal-law-2020-a307之一-p3-root-1143` | corrected | penalty / 司法工作人员 / general | — | high | 司法工作人员利用职权共同实施前三款行为从重，是penalty而非other；原动作整句、条件重复且遗漏前三款继承。 |
| 61 | `criminal-law-2020-a307之一-p3-root-1144` | corrected | procedure / 司法工作人员 / general | — | high | 本句与1143同属第四款，是司法工作人员共同实施又构成他罪的竞合从重规则；应继承1143而非孤立成“同时构成其他犯罪”，procedure保留。 |
| 62 | `criminal-law-2020-a308-p0-root-1145` | corrected | penalty / 行为人 / general | 三年以下 | high | 打击报复证人罪基本刑，other应改penalty；动作去条号，主体补为行为人，法定刑入consequence。 |
| 63 | `criminal-law-2020-a308-p0-root-1146` | corrected | penalty / 行为人 / general | 三年以上七年以下 | high | 情节严重档应继承基本打击报复证人罪1145；原仅“情节严重的”缺少基础行为，时间碎片须改为完整区间。 |
| 64 | `criminal-law-2020-a308之一-p0-root-1147` | corrected | penalty / 司法工作人员、辩护人、诉讼代理人或者其他诉讼参与人 / general | 三年以下 | high | 泄露不应公开的案件信息罪配置刑罚，duty错误；actor=工作人员遗漏辩护人、诉讼代理人和其他诉讼参与人，原动作从“公开的信息”残片开始，条件被截断。 |
| 65 | `criminal-law-2020-a308之一-p1-root-1148` | corrected | procedure / 司法工作人员、辩护人、诉讼代理人或者其他诉讼参与人 / general | — | high | 泄露国家秘密转致第398条，procedure可保留；原actor=国家错误，动作整句且遗漏前款行为继承，应继承1147。 |
| 66 | `criminal-law-2020-a308之一-p2-root-1149` | corrected | procedure / 公开披露、报道案件信息的人 / general | — | high | 公开披露、报道案件信息准用第一款处罚，procedure可保留；原actor=国家错误，动作整句、条件重复且遗漏第一款继承。 |
| 67 | `criminal-law-2020-a308之一-p3-root-1150` | corrected | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / general | — | medium | 单位责任条款同时处罚单位和责任人员，原procedure/人员不完整；本稿以复合actor和penalty保留，并继承前款公开披露报道罪1149。 |
| 68 | `criminal-law-2020-a309-p0-root-1151` | corrected | penalty / 扰乱法庭秩序的人 / general | 三年以下 | medium | 扰乱法庭秩序罪主干是penalty而非other；原条件仅“下列”。本行完整纳入四项择一情形并保留子规则，主干/子项粒度属建模口径。 |
| 69 | `criminal-law-2020-a309-p1-一-1152` | corrected | penalty / 扰乱法庭秩序的人 / general | 三年以下 | high | 第一项是扰乱法庭秩序罪的择一情形，other应改penalty；动作去项号并直接继承主干1151。 |
| 70 | `criminal-law-2020-a309-p2-二-1153` | corrected | penalty / 扰乱法庭秩序的人 / general | 三年以下 | high | 第二项应直接继承主干1151；原actor=工作人员是殴打对象而非行为人，stage=review不准确，且遗漏主干继承。 |
| 71 | `criminal-law-2020-a309-p3-三-1154` | corrected | penalty / 扰乱法庭秩序的人 / general | 三年以下 | high | 第三项应直接继承主干1151；司法工作人员/诉讼参与人是行为对象，不是actor。不听制止和严重扰乱法庭秩序为累积条件。 |
| 72 | `criminal-law-2020-a309-p4-四-1155` | corrected | penalty / 扰乱法庭秩序的人 / general | 三年以下 | high | 第四项应直接继承主干1151；原actor=工作人员错误、stage=review不准且遗漏主干继承，动作去项号并保留情节严重。 |
| 73 | `criminal-law-2020-a310-p0-root-1156` | corrected | penalty / 窝藏、包庇犯罪的人 / general | 三年以下 | high | 窝藏、包庇罪基本刑，other应改penalty；动作去条号，明知是犯罪的人为独立主观条件，主体补为窝藏、包庇犯罪的人。 |
| 74 | `criminal-law-2020-a310-p0-root-1157` | corrected | penalty / 窝藏、包庇犯罪的人 / general | 三年以上十年以下 | high | 情节严重档应继承基本窝藏、包庇罪1156；原仅“情节严重的”缺少基础行为，时间碎片须改为完整区间。 |
| 75 | `criminal-law-2020-a310-p1-root-1158` | corrected | procedure / 犯窝藏、包庇罪的人 / general | — | high | 事前通谋以共同犯罪论处是procedure而非other；原错继承加重档1157，应回到基本罪1156，并保留犯前款罪与事前通谋两项累积条件。 |
| 76 | `criminal-law-2020-a311-p0-root-1159` | corrected | penalty / 拒绝提供情况的人 / investigation | 三年以下 | medium | 拒绝提供间谍、恐怖主义、极端主义犯罪情况罪配置刑罚，other应改penalty；司法机关是调查主体而非行为人。stage=investigation可保留，具体主体条文省略，以拒绝提供情况的人表示。 |
| 77 | `criminal-law-2020-a312-p0-root-1160` | corrected | penalty / 掩饰、隐瞒犯罪所得及其收益的人 / general | 三年以下 | high | 掩饰、隐瞒犯罪所得罪基本刑，other应改penalty；动作去条号，明知条件单列，主体补为掩饰、隐瞒犯罪所得及其收益的人。 |
| 78 | `criminal-law-2020-a312-p0-root-1161` | corrected | penalty / 掩饰、隐瞒犯罪所得及其收益的人 / general | 三年以上七年以下 | high | 情节严重档应继承基本掩饰隐瞒犯罪所得罪1160；原仅“情节严重的”缺少基础行为，时间碎片须改为完整区间。 |
| 79 | `criminal-law-2020-a312-p1-root-1162` | corrected | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / general | — | medium | 单位责任条款同时处罚单位和责任人员，原procedure/人员不能承载双主体；本稿以复合actor和penalty保留，并继承前款两档1160、1161。 |
| 80 | `criminal-law-2020-a313-p0-root-1163` | corrected | penalty / 有能力执行人民法院判决、裁定而拒不执行的人 / general | 三年以下 | medium | 拒不执行判决、裁定罪配置刑罚，other应改penalty；人民法院是判决作出机关而非犯罪主体，原actor=人民法院错误。主体由行为内容推得，stage=decision改general。 |
| 81 | `criminal-law-2020-a313-p0-root-1164` | corrected | penalty / 有能力执行人民法院判决、裁定而拒不执行的人 / general | 三年以上七年以下 | medium | 特别严重档应继承基本拒不执行判决裁定罪1163；原actor=人民法院错误、遗漏基础行为和继承，时间碎片须改为完整区间。 |
| 82 | `criminal-law-2020-a313-p1-root-1165` | corrected | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / general | — | medium | 单位责任条款同时处罚单位和责任人员，原procedure/人员不完整；本稿以复合actor和penalty保留，并继承前款两档1163、1164。 |
| 83 | `criminal-law-2020-a314-p0-root-1166` | corrected | penalty / 隐藏、转移、变卖、故意毁损已被司法机关查封、扣押、冻结财产的人 / general | 三年以下 | medium | 非法处置查封扣押冻结财产罪配置刑罚，other应改penalty；司法机关是保全主体而非行为人，原actor=司法机关错误，主体按行为内容恢复。 |
| 84 | `criminal-law-2020-a315-p0-root-1167` | corrected | penalty / 依法被关押的罪犯 / execution | 三年以下 | medium | 破坏监管秩序罪主干是penalty而非other；主体应明确为依法被关押的罪犯，stage=execution体现监管执行语境。本行完整纳入四项择一情形并保留子规则。 |
| 85 | `criminal-law-2020-a315-p1-一-1168` | corrected | penalty / 依法被关押的罪犯 / execution | 三年以下 | high | 第一项应继承破坏监管秩序罪主干1167；监管人员是殴打对象而非actor，原other、人员主体、空继承和general阶段均须修正。 |
| 86 | `criminal-law-2020-a315-p2-二-1169` | corrected | penalty / 依法被关押的罪犯 / execution | 三年以下 | high | 第二项应直接继承主干1167；actor=组织是动作名词而非主体，主体仍是依法被关押的罪犯，阶段为监管执行。 |
| 87 | `criminal-law-2020-a315-p3-三-1170` | corrected | penalty / 依法被关押的罪犯 / execution | 三年以下 | high | 第三项应直接继承主干1167；actor=组织错误，主体为依法被关押的罪犯，动作去项号并保留扰乱正常监管秩序结果。 |
| 88 | `criminal-law-2020-a315-p4-四-1171` | corrected | penalty / 依法被关押的罪犯 / execution | 三年以下 | high | 第四项应直接继承主干1167；actor=组织错误，其他被监管人是行为对象，主体仍为依法被关押的罪犯，阶段为监管执行。 |
| 89 | `criminal-law-2020-a316-p0-root-1172` | corrected | penalty / 依法被关押的罪犯、被告人、犯罪嫌疑人 / execution | 五年以下 | high | 脱逃罪配置刑罚，other应改penalty；主体明定为依法被关押的罪犯、被告人、犯罪嫌疑人，stage=execution体现关押执行语境，动作去条号。 |
| 90 | `criminal-law-2020-a316-p1-root-1173` | corrected | penalty / 劫夺押解途中的罪犯、被告人、犯罪嫌疑人的人 / execution | 三年以上七年以下 | medium | 劫夺被押解人罪是独立犯罪，不是脱逃罪的加重档；原错继承1172须清除。主体按行为内容恢复，stage=execution体现押解执行语境。 |
| 91 | `criminal-law-2020-a316-p1-root-1174` | corrected | penalty / 劫夺押解途中的罪犯、被告人、犯罪嫌疑人的人 / execution | 七年以上 | high | 情节严重档应继承劫夺被押解人罪基本档1173；原仅“情节严重的”缺少基础行为，时间“七年”须明确为七年以上。 |
| 92 | `criminal-law-2020-a317-p0-root-1175` | corrected | penalty / 组织越狱的首要分子和积极参加的人 / execution | 五年以上 | high | 组织越狱罪基本档直接配置刑罚，other应改penalty；主体是首要分子和积极参加者，actor=组织不能表达主体，动作去条号。 |
| 93 | `criminal-law-2020-a317-p0-root-1176` | corrected | penalty / 其他参加组织越狱的人 / execution | 五年以下 | high | 其他参加者是平行受罚档，应继承基本组织越狱罪1175；原动作首字被截为“他参加的”、actor=组织错误且遗漏继承。 |
| 94 | `criminal-law-2020-a317-p1-root-1177` | corrected | penalty / 暴动越狱或者聚众持械劫狱的首要分子和积极参加的人 / execution | 十年以上 | high | 暴动越狱/聚众持械劫狱罪基本档配置刑罚，other应改penalty；主体是首要分子和积极参加者，无期徒刑留在consequence，time_scope记十年以上。 |
| 95 | `criminal-law-2020-a317-p1-root-1178` | corrected | penalty / 暴动越狱或者聚众持械劫狱的首要分子和积极参加的人 / execution | — | high | 死刑档是基本暴动越狱/劫狱罪的特别严重加重，应继承1177；原actor=组织错误、动作仅“情节特别严重的”且遗漏基础行为，死刑不构成数字time_scope。 |
| 96 | `criminal-law-2020-a317-p1-root-1179` | corrected | penalty / 其他参加暴动越狱或者聚众持械劫狱的人 / execution | 三年以上十年以下 | high | 其他参加者档应直接继承基本暴动越狱/劫狱罪1177；原动作首字被截、actor=组织错误且遗漏继承，时间须恢复完整区间。 |
| 97 | `criminal-law-2020-a318-p0-root-1180` | corrected | penalty / 组织他人偷越国（边）境的人 / general | 二年以上七年以下 | high | 组织他人偷越国边境罪基本刑，other应改penalty；actor=组织过泛，动作去条号并保留国（边）境完整范围，法定刑入consequence。 |
| 98 | `criminal-law-2020-a318-p0-root-1181` | corrected | penalty / 组织他人偷越国（边）境的人 / general | 七年以上 | medium | 加重刑主干原遗漏基础组织偷越行为且未继承1180；本行完整纳入七项择一情形并保留子规则。无期徒刑留consequence，time_scope记七年以上。 |
| 99 | `criminal-law-2020-a318-p1-一-1182` | corrected | penalty / 组织他人偷越国（边）境集团的首要分子 / general | 七年以上 | high | 第一项是加重刑主干的择一情形，other应改penalty；主体应限定为集团首要分子，直接继承1181而非孤立成例。 |
| 100 | `criminal-law-2020-a318-p2-二-1183` | corrected | penalty / 组织他人偷越国（边）境的人 / general | 七年以上 | high | 第二项是加重刑主干的平行择一情形，应直接继承1181；原other、execution误判、空继承及项号动作须修正，并保留“或者”关系。 |

## 八、校验与边界

- JSONL 共100行，`norm_id` 100/100唯一且与输入顺序一致；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 100个 corrected 的 template/applicability 均完整；`corrected_quote` 均为 null；所有非空继承目标均存在且无自引用。
- 原引文100/100准确；`region=main`、`table={}` 均正确，无表格或附件恢复事项。
- 本片只复核分配的100个实例，不推断全库错误率；未修改 inventory、黄金集、源码、normalized 或 Lean 文件。
