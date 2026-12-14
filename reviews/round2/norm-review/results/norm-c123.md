# norm-c123 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c123.jsonl](<reviews/round2/norm-review/slices-compact/norm-c123.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国刑法》（`criminal-law-2020`，2020 年修正，2021 年 3 月 1 日施行），覆盖第二百四十一条第五款至第二百七十二条第三款前段。
- 原文依据：[criminal-law-2020.json](<data/normalized/criminal-law-2020.json>)。100/100 原 `quote` 均为对应条文的逐字连续子串，起始偏移与 inventory span 一致；本轮无 `corrected_quote` 非空行。
- 语义基线：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、规范总数 26,878。100/100 `norm_id` 唯一匹配；切片字段与 inventory 的模板、span、applicability 一致。切片中的 `inherited_from` 为紧凑视图补出的承接链，inventory 原字段为 null，本轮按法律上下文重建，不把该派生链当作权威基线。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖本片条文；本片仍呈现同型系统缺陷，包括规范来源/对象作主体、动作整句化、条件重复、身份加重遗漏继承、程序阶段误判。
- 本片 100 条均为 `region=main`、`table={}`。专家碎片报告所列 `criminal-law-2020` 的 27 个 skipped fragments 全部位于附件，且指向第四百五十二条，不涉及本片；无需恢复表格或附件片段。
- 官方法源：[国家法律法规数据库《中华人民共和国刑法》](<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92>)。结论以仓库内官方来源快照为准，未访问外网。
- 本轮只写入本报告及同名 JSONL，未修改 inventory、黄金集、normalized、源码或 Lean 文件。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 100 | 100% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 84**，**medium 16**，**low 0**。

本片没有 `confirmed_correct`：每个保留实例至少在 modality、actor_role、action_key、stage、conditions、time_scope 或 inherited_from 之一存在实质问题；**并非引文错误**。没有 `rejected`：100 条均具有独立或可关联的规范价值，包括第八项加重情形、告诉才处理条件和特别法适用规则。没有 `needs_legal_review`：实体法含义均可由现行条文确定，medium 仅表示省略主体、复合主体或程序阶段的建模口径。

| modality | 数量 |
|---|---:|
| penalty | 71 |
| procedure | 24 |
| permission | 4 |
| effect | 1 |

| stage | 数量 |
|---|---:|
| general | 89 |
| investigation | 2 |
| execution | 4 |
| review | 5 |

## 三、主要缺陷与修正

1. **模态刑法化**：直接设定主刑、附加刑、罚金或从重处罚的规范由 `other` 改为 `penalty`；转化定罪、数罪并罚、准用处罚、告诉才处理和特别法适用保留/归入 `procedure`；错告排除适用归入 `effect`；可以从宽保留 `permission`。
2. **主体从对象回归行为人**：清除“国家”“银行”“公司”“组织”“公民”“监护人”等被规范来源、单位类型、犯罪对象或受保护对象劫持的主体；补明首要分子、其他参与者、直接责任人员、司法工作人员、邮政工作人员、单位工作人员、国有单位公务人员等真实角色。
3. **动作键去整句化**：删除条号、序号、条件与法定刑的拼接，保留可验证的核心行为；法定刑进入 `consequence`，主观目的、数额、情节、结果等进入 `conditions`。
4. **阶段去关键词误判**：本片实体犯罪与刑罚分配一般使用 `general`；刑讯逼供/暴力取证使用 `investigation`；监管人员虐待被监管人使用 `execution`；告诉才处理与网络证据协助使用 `review`。纠正由“履行职责”“罚金”“执行”等词触发的错误阶段。
5. **条件与例外清洗**：删除整句重复，补回基础犯罪行为、身份加重前提、数罪并罚累积要件和侵占罪拒不退还/交出；第246条第二款与第260条第三款完整保留但书例外，主规则不再误标 `priority=exception`。
6. **时间范围**：保留法定刑幅度；第272条基本刑同时保留“三个月”这一入罪时间要素；第272条第三款补“提起公诉前”。未把程序条件与刑罚期限混为同一阶段。
7. **继承重建**：删除错误跨模态/跨罪串联。第241条第六款改继承基础收买规范 root-880；第257条第三款、第260条第三款直接继承第一款罪；第263条八项直接继承加重刑主干 root-947；第264、266、267、271、272条各档直接继承基础罪而非前一加重档。

## 四、拆分、合并与拒绝决定

- **保留拆分**：第241条第六款对儿童/妇女的两个从宽权限、第242条首要分子/其他参与者、第244条强迫劳动/协助/单位责任、第253条之一出售提供/履职提供/非法获取/单位责任、第263条主干与八项加重情形、第266—267条三档刑罚、第270条保管物/遗忘物埋藏物、第271—272条职务侵占/挪用与国有公务人员转化，均维持分例。
- **复合主体暂合并**：root-897、root-923、root-938 同时含单位罚金和责任人员处罚。受100条一一对应输出限制，本稿以复合 actor 与完整 consequence 保留，confidence=medium；工程落地时应拆成“单位”和“直接负责的主管人员/其他直接责任人员”两例，不得删去任一主体。
- **列举项不拒绝**：第263条八项各自表示不同加重情形，保留为 `penalty` 子规则并继承 root-947；root-947 的 conditions 同时完整纳入八项，避免仅有“有下列情形之一”空指针。若系统要求原子规则，可把八项降为 chapeau 的择一子条件，但必须保留全部文本。
- **程序条件独立保留**：第246、257、260、270条“告诉的才处理”不是新的实体义务，也不能并入刑罚档；本稿以 `procedure/review` 独立承载，并继承对应实体罪。
- **特别法规则不拒绝**：第266条末句“本法另有规定的，依照规定”具有独立适用价值，改为一般 `procedure` 并继承本条三档诈骗刑；不按无行为残片拒绝。
- **本片无重复实例可拒绝**：100 个 norm_id 对应不同 span 或不同规范内容；未发现同 span、同主体、同动作、同条件的重复对。

## 五、需工程修复清单

1. 刑罚模态识别：`处…有期徒刑/拘役/管制/罚金/剥夺政治权利` 应优先映射 `penalty`，不得因不含“罚款/没收”而落为 `other`。
2. 主体解析：阻止“国家、银行、公司、组织、公民、监护人”等在没有谓语主体资格时成为 actor；对“对直接责任人员”“首要分子和积极参加的”等处罚对象进行主体化。
3. 动作/后果分离：直接刑罚的 `action_key` 只保留犯罪行为，法定刑写入 `consequence`；`action_text` 不得再复制含条号的整句。
4. 条件继承：加重档必须继承基础罪行为；身份加重、转化犯、数罪并罚应保留全部累积要件，不能只复制末句结果。
5. 阶段词典：把“履行职责”“罚金”“执行”从宽泛的关键词触发中隔离；实体刑事规范默认 `general`，程序性告诉/证据规则用 `review`。
6. 复合规范拆分：root-897、root-923、root-938 建立单位与个人双实例；第263条建立 chapeau—item 关联而非 item 串联。
7. 引用与例外：正确识别第234、232、236、240、263、264、277、382、383、384条的引用关系；第246/260条但书完整进入 exceptions，并保留主规则 priority 为空。
8. span/模板重算：所有 corrected 行需按结果中的 `corrected_template.id`、applicability scope 和 `corrected_inherited_from` 重建；本片无需改动 quote/span/table。

## 六、需仲裁清单（无 needs_legal_review）

- **省略主体口径**：告诉才处理条款的处理机关未在条文中明示，本稿保留 `actor_role=未标明`；若建模规范要求必须落到人民法院，应全库统一，而不能逐条猜造。
- **复合单位责任粒度**：root-897、root-923、root-938 是拆两条还是保留复合主体，需要工程 schema 仲裁；法律内容上不得遗漏单位罚金或责任人员处罚。
- **第263条 item 粒度**：保留 item 为子规则还是并入 chapeau 条件，需要建模小组仲裁；两种方式都必须完整保留八项加重情形和同一加重法定刑。
- **阶段枚举**：本稿把监管人员虐待被监管人归 `execution`、告诉才处理归 `review`；如系统增加 `sentencing`/`criminal_execution` 等更精细阶段，应统一迁移而非改变实体内容。

## 七、逐条复核表

完整 `corrected_template`、`corrected_applicability`、`corrected_inherited_from`、证据与官方链接见 [norm-c123.jsonl](<reviews/round2/norm-review/results/norm-c123.jsonl>)。

| # | norm_id | 裁决 | 模态/主体/阶段 | 置信度 | 关键复核结论 |
|---:|---|---|---|---|---|
| 1 | `criminal-law-2020-a241-p4-root-884` | corrected | procedure / 收买被拐卖的妇女、儿童又出卖的人 / general | medium | 第241条第五款是收买后出卖的转化定罪规则；procedure可保留，但原actor=未标明、action_key整句、conditions重复全句，且错误继承第四款数罪并罚实例。应清除该继承，主体为收买并出卖者，引文准确。 |
| 2 | `criminal-law-2020-a241-p5-root-885` | corrected | permission / 人民法院 / general | medium | 第241条第六款前段permission和动作从轻处罚正确；从轻处罚的动作主体是刑罚裁量机关，收买人是适用对象。原conditions遗漏收买行为，且不应继承第五款转化定罪实例；基础收买规范root-880才是有意义的继承来源。 |
| 3 | `criminal-law-2020-a241-p5-root-886` | corrected | permission / 人民法院 / general | medium | 第241条第六款后段与前段是按被买儿童/妇女区分的平行从宽权限，必须保留拆分；从轻/减轻处罚的主体为刑罚裁量机关，收买人是适用对象。原conditions遗漏收买行为，并错误串联root-885，应改继承基础收买规范root-880。 |
| 4 | `criminal-law-2020-a242-p0-root-887` | corrected | procedure / 以暴力、威胁方法阻碍解救的人 / general | high | 第242条第一款是阻碍解救罪的定罪指引；原actor=国家把国家利益/对象当主体，action_key残留条号且conditions重复全句。主体应为阻碍解救行为人，阶段为一般刑事定罪，quote准确。 |
| 5 | `criminal-law-2020-a242-p1-root-888` | corrected | penalty / 聚众阻碍解救的首要分子 / general | high | 第242条第二款前段直接设置法定刑，modality应由other改为penalty；actor应为聚众阻碍的首要分子而非国家，action_key去整句并补足行为对象，conditions无需重复全句。 |
| 6 | `criminal-law-2020-a242-p1-root-889` | corrected | procedure / 聚众阻碍解救的其他参与者 / general | high | 第242条第二款后段的other participants是承接前款的首要分子规则；原action_key首字被截为他参与者、actor=国家错误、conditions重复全句且遗漏继承。应继承root-888并保留其他参与者身份条件。 |
| 7 | `criminal-law-2020-a243-p0-root-890` | corrected | penalty / 诬告陷害他人的人 / general | high | 第243条第一款前段是诬告陷害罪的基本刑，other应改penalty；原action_key含条号且把行为、主观目的、情节和刑罚揉为一体，consequence又复制全句。应分离行为、条件与法定刑。 |
| 8 | `criminal-law-2020-a243-p0-root-891` | corrected | penalty / 诬告陷害他人的人 / general | high | 第243条第一款后段是造成严重后果的加重刑；原actor未标明、action_key为整句、conditions重复全句。应继承基本罪root-890，保留主观目的和严重后果两项要件。 |
| 9 | `criminal-law-2020-a243-p1-root-892` | corrected | penalty / 犯诬告陷害罪的国家机关工作人员 / general | high | 第243条第二款主体明定为国家机关工作人员，other应改penalty；原actor=国家过泛，action_key含条号式整句且遗漏前款罪语境，应继承root-890。 |
| 10 | `criminal-law-2020-a243-p2-root-893` | corrected | effect / 错告或者检举失实的人 / general | medium | 第243条第三款是错告/检举失实的排除适用效果，不是由国家实施的procedure；原actor=国家错误、action_key整句且conditions重复。应明确两类替代条件并继承被排除的基本罪与身份加重规则。 |
| 11 | `criminal-law-2020-a244-p0-root-894` | corrected | penalty / 强迫他人劳动的人 / general | high | 第244条第一款前段为强迫劳动罪基本刑，other应改penalty；原actor=未标明、action_key含条号和全句、conditions重复。应把强制方法保留在行为键，法定刑移入consequence。 |
| 12 | `criminal-law-2020-a244-p0-root-895` | corrected | penalty / 强迫他人劳动的人 / general | high | 第244条第一款后段是情节严重加重刑；原actor未标明、动作和条件均为整句。应继承root-894的强迫劳动行为，仅另列情节严重和加重法定刑。 |
| 13 | `criminal-law-2020-a244-p1-root-896` | corrected | procedure / 协助强迫他人劳动的人 / general | high | 第244条第二款是协助强迫劳动罪的准用处罚规则；原actor=人员过泛、action_key整句、conditions重复且遗漏前款行为。应补明知条件并继承root-894。 |
| 14 | `criminal-law-2020-a244-p2-root-897` | corrected | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / general | medium | 第244条第三款同时规定单位罚金与责任人员处罚，procedure/人员不能承载双主体；本行以复合actor和penalty完整保留，条件为单位犯前两款罪，并继承强迫劳动基本/加重及协助规则。工程上宜再拆单位与个人两例。 |
| 15 | `criminal-law-2020-a244之一-p0-root-898` | corrected | penalty / 雇用未成年人从事危重劳动的直接责任人员 / general | high | 第244条之一第一款前段直接规定雇用童工危重劳动罪，other应改penalty；原actor=人员虽接近但应落到直接责任人员，action_key含条号、conditions重复全句。违法前提与情节严重应单列。 |
| 16 | `criminal-law-2020-a244之一-p0-root-899` | corrected | penalty / 雇用未成年人从事危重劳动的直接责任人员 / general | high | 第244条之一第一款后段是情节特别严重加重刑；原actor=人员、action_key整句且遗漏基础雇用行为。应继承root-898并完整保留未满十六周岁、前款劳动类型和特别严重条件。 |
| 17 | `criminal-law-2020-a244之一-p1-root-900` | corrected | procedure / 实施前款雇用行为并造成事故的人 / general | high | 第244条之一第二款是数罪并罚规则；原actor=人员、action_key整句且conditions重复。应继承前款基本/加重规则root-898/899，并把前款行为、事故、其他犯罪三项累积条件拆开。 |
| 18 | `criminal-law-2020-a245-p0-root-901` | corrected | penalty / 非法搜查他人身体、住宅或者非法侵入他人住宅的人 / general | high | 第245条第一款是非法搜查住宅/非法侵入住宅罪基本刑，other应改penalty；原actor=未标明、action_key含条号、conditions重复全句。两个择一行为保留在同一行为键，法定刑单列。 |
| 19 | `criminal-law-2020-a245-p1-root-902` | corrected | penalty / 犯非法搜查、非法侵入住宅罪的司法工作人员 / general | high | 第245条第二款是司法工作人员滥用职权的身份加重，other应改penalty；原actor=工作人员遗漏司法限定，action_key整句且未继承前款罪，应改继承root-901。 |
| 20 | `criminal-law-2020-a246-p0-root-903` | corrected | penalty / 公然侮辱他人或者诽谤他人的人 / general | high | 第246条第一款是侮辱、诽谤罪基本刑，other应改penalty；原actor=未标明、action_key含条号且conditions重复全句。暴力/其他方法与公然侮辱、捏造诽谤均应保留，情节严重单列。 |
| 21 | `criminal-law-2020-a246-p1-root-904` | corrected | procedure / 未标明 / review | medium | 第246条第二款是告诉才处理的刑事程序条件，不是国家实施的other；原action_key混入但书、exceptions正确但主规则priority误标exception、stage=general过泛。本行改procedure/review，保留但书为例外；处理机关条文未明示，actor保留未标明。 |
| 22 | `criminal-law-2020-a246-p2-root-905` | corrected | permission / 人民法院 / review | high | 第246条第三款permission、人民法院和要求公安机关提供协助均正确；原conditions末尾混入主体人民法院，stage=general未体现网络告诉的审判语境，且遗漏第一款行为继承。应清理条件并改review。 |
| 23 | `criminal-law-2020-a247-p0-root-906` | corrected | penalty / 司法工作人员 / investigation | high | 第247条前段是刑讯逼供/暴力取证罪，other应改penalty；原actor=工作人员应精确为司法工作人员，action_key含条号和全句，conditions重复。stage=investigation符合侦查取证语境。 |
| 24 | `criminal-law-2020-a247-p0-root-907` | corrected | procedure / 司法工作人员 / investigation | high | 第247条后段是伤残/死亡的转化定罪从重规则；原procedure可保留，但actor=工作人员不精确、action_key整句、conditions重复且遗漏前款行为。应继承root-906并保留调查阶段。 |
| 25 | `criminal-law-2020-a248-p0-root-908` | corrected | penalty / 监管机构的监管人员 / execution | high | 第248条第一款前段是监管人员虐待被监管人罪，other应改penalty；原actor=机构把工作单位当行为人，action_key含条号且conditions重复。监管/刑罚执行语境用execution，情节严重单列。 |
| 26 | `criminal-law-2020-a248-p0-root-909` | corrected | penalty / 监管机构的监管人员 / execution | high | 第248条第一款后段是特别严重加重刑；原actor=机构错误、action_key整句且遗漏基础殴打/虐待行为。应继承root-908，仅另列特别严重条件和加重刑。 |
| 27 | `criminal-law-2020-a248-p0-root-910` | corrected | procedure / 监管机构的监管人员 / execution | high | 第248条第一款末句是伤残/死亡转化规则；原actor=机构错误、action_key整句、conditions重复且未继承基础监管人员犯罪。应继承root-908而非串联加重刑实例。 |
| 28 | `criminal-law-2020-a248-p1-root-911` | corrected | procedure / 监管人员 / execution | medium | 第248条第二款是监管人员指使他人的准用处罚规则；原actor=人员、action_key整句且conditions重复。前款包含基本刑、加重刑和伤残死亡转化，均应纳入继承；本行保留情节严重为基础适用条件。 |
| 29 | `criminal-law-2020-a249-p0-root-912` | corrected | penalty / 煽动民族仇恨、民族歧视的人 / general | high | 第249条前段是煽动民族仇恨、歧视罪基本刑，other应改penalty；原actor=未标明、action_key含条号且conditions重复。行为、情节严重与法定刑应分离。 |
| 30 | `criminal-law-2020-a249-p0-root-913` | corrected | penalty / 煽动民族仇恨、民族歧视的人 / general | high | 第249条后段是特别严重加重刑；原actor=未标明、action_key整句。应继承root-912的基础煽动行为，并保留特别严重条件和加重法定刑。 |
| 31 | `criminal-law-2020-a250-p0-root-914` | corrected | penalty / 直接责任人员 / general | high | 第250条主体明定为直接责任人员，other应改penalty；原actor=人员不够精确，action_key含条号且conditions重复。刊载行为、情节恶劣与严重后果应分层，两个情节要件为累积关系。 |
| 32 | `criminal-law-2020-a251-p0-root-915` | corrected | penalty / 国家机关工作人员 / general | high | 第251条actor=国家应改为国家机关工作人员，other应改penalty；action_key去条号，conditions只保留情节严重，两个并列违法行为保留在行为键。 |
| 33 | `criminal-law-2020-a252-p0-root-916` | corrected | penalty / 隐匿、毁弃或者非法开拆他人信件的人 / general | high | 第252条actor=公民是受保护对象而非行为人，other应改penalty；原action_key含条号、conditions重复。应补行为主体并保留通信自由受侵害和情节严重两项条件。 |
| 34 | `criminal-law-2020-a253-p0-root-917` | corrected | penalty / 邮政工作人员 / general | high | 第253条第一款是邮政工作人员侵犯通信自由罪，other应改penalty；原actor=工作人员应精确为邮政工作人员，action_key含条号且conditions重复，consequence为空。 |
| 35 | `criminal-law-2020-a253-p1-root-918` | corrected | procedure / 邮政工作人员 / general | high | 第253条第二款是窃取财物的转化定罪从重规则；原actor=工作人员不精确、action_key整句且conditions重复，遗漏前款罪继承。应继承root-917并保留犯前款罪条件。 |
| 36 | `criminal-law-2020-a253之一-p0-root-919` | corrected | penalty / 出售或者提供公民个人信息的人 / general | high | 第253条之一第一款前段是侵犯公民个人信息罪基本刑，other应改penalty；原actor=国家把规范来源当主体，action_key含条号且conditions重复。违反国家有关规定与情节严重应为条件。 |
| 37 | `criminal-law-2020-a253之一-p0-root-920` | corrected | penalty / 出售或者提供公民个人信息的人 / general | high | 第253条之一第一款后段是特别严重加重刑；原actor=国家错误、action_key整句且遗漏基础出售/提供行为。应继承root-919并保留特别严重条件。 |
| 38 | `criminal-law-2020-a253之一-p1-root-921` | corrected | procedure / 在履行职责或者提供服务过程中获得公民个人信息的人 / general | high | 第253条之一第二款是履职/服务过程中获得个人信息后出售或提供的从重规则；原actor=国家错误、stage=execution误由履行职责触发、action_key整句且conditions重复。应改general并继承root-919。 |
| 39 | `criminal-law-2020-a253之一-p2-root-922` | corrected | procedure / 非法获取公民个人信息的人 / general | high | 第253条之一第三款是非法获取个人信息的准用处罚规则；原actor=公民过泛、stage=execution错误、action_key整句且conditions重复。应改general并继承第一款root-919。 |
| 40 | `criminal-law-2020-a253之一-p3-root-923` | corrected | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / general | medium | 第253条之一第四款同时规定单位罚金与责任人员处罚，procedure/人员不能承载双主体；本行以复合actor和penalty保留，条件为单位犯前三款罪，并继承第一款基本/加重、第二款和第三款规则。工程上宜拆单位与个人两例。 |
| 41 | `criminal-law-2020-a254-p0-root-924` | corrected | penalty / 国家机关工作人员 / general | high | 第254条前段是报复陷害罪基本刑，other应改penalty；原actor=国家应改为国家机关工作人员，action_key含条号且conditions重复。报复对象清单必须完整保留。 |
| 42 | `criminal-law-2020-a254-p0-root-925` | corrected | penalty / 国家机关工作人员 / general | high | 第254条后段是情节严重加重刑；原actor=国家错误、action_key整句且遗漏基础报复陷害行为。应继承root-924并保留情节严重。 |
| 43 | `criminal-law-2020-a255-p0-root-926` | corrected | penalty / 公司、企业、事业单位、机关、团体的领导人 / general | high | 第255条actor=公司只是单位类型之一，other应改penalty；原stage=execution由履行职责误触发，action_key含条号且conditions重复。主体应为各单位领导人，阶段回归general。 |
| 44 | `criminal-law-2020-a256-p0-root-927` | corrected | penalty / 破坏选举或者妨害选民和代表行使选举权的人 / general | high | 第256条actor=国家错误，other应改penalty；原action_key含条号且conditions重复。应补实施破坏/妨害行为的人，并把选举时空、法定手段、情节严重分别作为条件，不得遗漏被选举权。 |
| 45 | `criminal-law-2020-a257-p0-root-928` | corrected | penalty / 暴力干涉他人婚姻自由的人 / general | high | 第257条第一款是暴力干涉婚姻自由罪基本刑，other应改penalty；原actor=未标明、action_key含条号且conditions重复。应补干涉婚姻自由的行为人并分离法定刑。 |
| 46 | `criminal-law-2020-a257-p1-root-929` | corrected | penalty / 暴力干涉他人婚姻自由的人 / general | high | 第257条第二款是致使死亡的加重结果犯；原actor=未标明、action_key整句且conditions重复。应继承root-928的基础暴力干涉行为，并保留犯前款罪和死亡结果。 |
| 47 | `criminal-law-2020-a257-p2-root-930` | corrected | procedure / 未标明 / review | medium | 第257条第三款仅针对第一款罪，是告诉才处理程序条件；原other、action_key残缺、stage=general且错误继承第二款死亡加重实例。应改procedure/review并直接继承root-928；处理机关未明示，actor保留未标明。 |
| 48 | `criminal-law-2020-a258-p0-root-931` | corrected | penalty / 重婚的人 / general | high | 第258条other应改penalty；原actor=未标明、action_key含条号且conditions重复。主体为重婚行为人，两个择一犯罪形态应完整保留为条件，不能只留有配偶者重婚。 |
| 49 | `criminal-law-2020-a259-p0-root-932` | corrected | penalty / 与现役军人的配偶同居或者结婚的人 / general | high | 第259条第一款other应改penalty；原actor=未标明、action_key含条号且conditions重复。应补同居/结婚行为人，明知现役军人配偶为独立主观要件。 |
| 50 | `criminal-law-2020-a259-p1-root-933` | corrected | procedure / 奸淫现役军人妻子的人 / general | high | 第259条第二款是独立转化定罪规则，不是同居/结婚罪的加重；原actor=未标明、action_key整句且错误继承root-932。应清除继承，保留利用职权/从属关系条件并指向第236条。 |
| 51 | `criminal-law-2020-a260-p0-root-934` | corrected | penalty / 虐待家庭成员的人 / general | high | 第260条第一款是虐待罪基本刑，other应改penalty；原actor=未标明、action_key含条号且conditions重复。应补虐待行为人并单列情节恶劣。 |
| 52 | `criminal-law-2020-a260-p1-root-935` | corrected | penalty / 虐待家庭成员的人 / general | high | 第260条第二款是重伤/死亡加重结果犯；原actor=未标明、action_key整句且conditions重复。应继承root-934基础虐待罪并保留犯前款罪条件。 |
| 53 | `criminal-law-2020-a260-p2-root-936` | corrected | procedure / 未标明 / review | medium | 第260条第三款是第一款罪的告诉才处理规则，并附两个替代例外；原other、action_key整句、exceptions仅剩除外、stage=execution错误且继承第二款root-935。应改procedure/review、直接继承root-934并完整保留但书。 |
| 54 | `criminal-law-2020-a260之一-p0-root-937` | corrected | penalty / 对被监护、看护的人负有监护、看护职责的人 / general | high | 第260条之一第一款是虐待被监护、看护人罪，other应改penalty；原actor=未标明、action_key含条号且conditions重复。主体必须保留监护/看护职责限定，受照护对象范围不得丢失。 |
| 55 | `criminal-law-2020-a260之一-p1-root-938` | corrected | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / general | medium | 第260条之一第二款同时规定单位罚金与责任人员处罚，procedure/人员不能承载双主体；本行以复合actor和penalty保留并继承root-937。工程上宜拆单位与个人两例。 |
| 56 | `criminal-law-2020-a260之一-p2-root-939` | corrected | procedure / 实施第一款行为的人 / general | high | 第260条之一第三款是竞合时择一重罪处罚规则；原actor=人员、action_key整句且conditions重复。应继承root-937，并把第一款行为与同时构成其他犯罪作为累积条件。 |
| 57 | `criminal-law-2020-a261-p0-root-940` | corrected | penalty / 负有扶养义务的人 / general | high | 第261条other应改penalty；原actor=未标明、action_key含条号且conditions重复。应补负有扶养义务者，保留受扶养对象范围、义务存在和情节恶劣三项条件。 |
| 58 | `criminal-law-2020-a262-p0-root-941` | corrected | penalty / 拐骗未成年人的人 / general | medium | 第262条actor=监护人是受侵害/脱离对象而非拐骗行为人，other应改penalty；原action_key含条号且conditions重复。主体应为拐骗者，年龄与脱离家庭/监护人的结果均须保留。 |
| 59 | `criminal-law-2020-a262之一-p0-root-942` | corrected | penalty / 组织残疾人或者未成年人乞讨的人 / general | high | 第262条之一前段other应改penalty；原actor=组织是动作名词而非主体，action_key含条号且conditions重复。应补组织乞讨者并保留暴力/胁迫、对象年龄与残疾人范围。 |
| 60 | `criminal-law-2020-a262之一-p0-root-943` | corrected | penalty / 组织残疾人或者未成年人乞讨的人 / general | high | 第262条之一后段是情节严重加重刑；原actor=组织错误、action_key整句且遗漏基础组织乞讨行为。应继承root-942并保留情节严重。 |
| 61 | `criminal-law-2020-a262之二-p0-root-944` | corrected | penalty / 组织未成年人实施违反治安管理活动的人 / general | high | 第262条之二前段other应改penalty；原actor=组织不是行为主体，action_key含条号且conditions重复。应补组织者并完整保留盗窃、诈骗、抢夺、敲诈勒索等治安违法活动范围。 |
| 62 | `criminal-law-2020-a262之二-p0-root-945` | corrected | penalty / 组织未成年人实施违反治安管理活动的人 / general | high | 第262条之二后段是情节严重加重刑；原actor=组织错误、action_key整句且遗漏基础组织行为。应继承root-944并保留情节严重。 |
| 63 | `criminal-law-2020-a263-p0-root-946` | corrected | penalty / 抢劫人 / general | high | 第263条第一款前段是抢劫罪基本刑，other应改penalty；原actor=未标明、action_key含条号且conditions重复。应补抢劫人，分离手段、行为与法定刑。 |
| 64 | `criminal-law-2020-a263-p0-root-947` | corrected | penalty / 抢劫人 / general | medium | 第263条第一款后段是加重抢劫的法定刑主干，penalty可保留但stage=execution应改general；原actor未标明、action_key整句且conditions仅有有下列情形之一。本行完整纳入八项择一情形，并继承基本抢劫罪root-946；八项另保留为可关联子规则。 |
| 65 | `criminal-law-2020-a263-p1-一-948` | corrected | penalty / 抢劫人 / general | high | 第263条列举的第（一）项是独立加重情形，other应改penalty，stage=execution应改general；action_key去序号，直接继承加重刑主干root-947而非串联前一平级分项。 |
| 66 | `criminal-law-2020-a263-p2-二-949` | corrected | penalty / 抢劫人 / general | high | 第263条列举的第（二）项是独立加重情形，other应改penalty，stage=execution应改general；action_key去序号，直接继承加重刑主干root-947而非串联前一平级分项。 |
| 67 | `criminal-law-2020-a263-p3-三-950` | corrected | penalty / 抢劫人 / general | high | 第263条列举的第（三）项是独立加重情形，other应改penalty，stage=execution应改general；原actor=银行是抢劫对象而非主体，必须清除；action_key去序号，直接继承加重刑主干root-947而非串联前一平级分项。 |
| 68 | `criminal-law-2020-a263-p4-四-951` | corrected | penalty / 抢劫人 / general | high | 第263条列举的第（四）项是独立加重情形，other应改penalty，stage=execution应改general；原actor=银行沿用错误对象主体，必须清除；action_key去序号，直接继承加重刑主干root-947而非串联前一平级分项。 |
| 69 | `criminal-law-2020-a263-p5-五-952` | corrected | penalty / 抢劫人 / general | high | 第263条列举的第（五）项是独立加重情形，other应改penalty，stage=execution应改general；原actor=银行沿用错误对象主体，必须清除；action_key去序号，直接继承加重刑主干root-947而非串联前一平级分项。 |
| 70 | `criminal-law-2020-a263-p6-六-953` | corrected | penalty / 抢劫人 / general | high | 第263条列举的第（六）项是独立加重情形，other应改penalty，stage=execution应改general；原actor=人员把冒充/持枪/物资对象当主体，必须清除；action_key去序号，直接继承加重刑主干root-947而非串联前一平级分项。 |
| 71 | `criminal-law-2020-a263-p7-七-954` | corrected | penalty / 抢劫人 / general | high | 第263条列举的第（七）项是独立加重情形，other应改penalty，stage=execution应改general；原actor=人员把冒充/持枪/物资对象当主体，必须清除；action_key去序号，直接继承加重刑主干root-947而非串联前一平级分项。 |
| 72 | `criminal-law-2020-a263-p8-八-955` | corrected | penalty / 抢劫人 / general | high | 第263条列举的第（八）项是独立加重情形，other应改penalty，stage=execution应改general；原actor=人员把冒充/持枪/物资对象当主体，必须清除；action_key去序号，直接继承加重刑主干root-947而非串联前一平级分项。 |
| 73 | `criminal-law-2020-a264-p0-root-956` | corrected | penalty / 盗窃人 / general | high | 第264条前段是盗窃罪基本刑，other应改penalty；原actor=未标明、action_key含条号且conditions重复。应补盗窃人，并把数额较大与五个并列特殊形态完整保留为择一条件。 |
| 74 | `criminal-law-2020-a264-p0-root-957` | corrected | penalty / 盗窃人 / general | high | 第264条中段是盗窃罪加重刑；原actor=未标明、action_key整句且conditions重复。应继承root-956基础盗窃行为，并保留数额巨大/其他严重情节的择一关系。 |
| 75 | `criminal-law-2020-a264-p0-root-958` | corrected | penalty / 盗窃人 / general | high | 第264条后段是盗窃罪最高档刑；原penalty可保留但stage=execution错误，actor未标明、action_key整句且conditions重复。应改general并直接继承基础盗窃罪root-956。 |
| 76 | `criminal-law-2020-a265-p0-root-959` | corrected | procedure / 盗接、复制或者使用他人通信设施的人 / general | high | 第265条是盗窃罪的特别定罪规则；原actor=未标明、action_key含条号且conditions重复。应补行为人，保留牟利目的，并准确表达第三种使用形态的明知限定，不能把明知扩大到全部替代行为。 |
| 77 | `criminal-law-2020-a266-p0-root-960` | corrected | penalty / 诈骗人 / general | high | 第266条前段是诈骗罪基本刑，other应改penalty；原actor=未标明、action_key含条号且conditions重复。应补诈骗人并单列数额较大。 |
| 78 | `criminal-law-2020-a266-p0-root-961` | corrected | penalty / 诈骗人 / general | high | 第266条中段是诈骗罪加重刑；原actor=未标明、action_key整句且conditions重复。应继承root-960并保留数额巨大/其他严重情节择一条件。 |
| 79 | `criminal-law-2020-a266-p0-root-962` | corrected | penalty / 诈骗人 / general | high | 第266条后段是诈骗罪最高档刑；原penalty可保留但stage=execution错误，actor未标明、action_key整句且conditions重复。应改general并直接继承root-960。 |
| 80 | `criminal-law-2020-a266-p0-root-963` | corrected | procedure / 未标明 / general | medium | 第266条末句是特别法优先的适用规则，具有独立规范价值，不应拒绝；原procedure可保留，但actor=未标明可接受，action_key残缺、conditions重复、priority=exception和stage=execution不准。本行改一般适用规则并继承本条三档诈骗刑。 |
| 81 | `criminal-law-2020-a267-p0-root-964` | corrected | penalty / 抢夺人 / general | high | 第267条前段是抢夺罪基本刑，other应改penalty；原actor=未标明、action_key含条号且conditions重复。应补抢夺人并保留数额较大/多次抢夺择一条件。 |
| 82 | `criminal-law-2020-a267-p0-root-965` | corrected | penalty / 抢夺人 / general | high | 第267条中段是抢夺罪加重刑；原actor=未标明、action_key整句且conditions重复。应继承root-964并保留数额巨大/其他严重情节。 |
| 83 | `criminal-law-2020-a267-p0-root-966` | corrected | penalty / 抢夺人 / general | high | 第267条后段是抢夺罪最高档刑；原penalty可保留但stage=execution错误，actor未标明、action_key整句且conditions重复。应改general并直接继承root-964。 |
| 84 | `criminal-law-2020-a267-p1-root-967` | corrected | procedure / 抢夺人 / general | high | 第267条第二款是携带凶器抢夺转化抢劫罪规则；原procedure可保留，但actor=未标明、action_key整句、conditions重复且错误继承最高档抢夺刑root-966。应清除该继承，阶段回归general。 |
| 85 | `criminal-law-2020-a268-p0-root-968` | corrected | penalty / 聚众哄抢公私财物的首要分子和积极参加者 / general | high | 第268条前段other应改penalty；原actor=未标明遗漏首要分子/积极参加者限定，action_key含条号且conditions重复。应补复合主体并保留数额/情节择一条件。 |
| 86 | `criminal-law-2020-a268-p0-root-969` | corrected | penalty / 聚众哄抢公私财物的首要分子和积极参加者 / general | high | 第268条后段是聚众哄抢罪加重刑；原actor=未标明、action_key整句且conditions重复。应继承root-968并保留首要分子/积极参加者主体及加重条件。 |
| 87 | `criminal-law-2020-a269-p0-root-970` | corrected | procedure / 犯盗窃、诈骗、抢夺罪的人 / general | high | 第269条是转化型抢劫罪；原actor=未标明、action_key含条号且conditions重复。应补行为人，并把前提罪、目的和当场暴力/威胁三项累积条件分层，不得遗漏当场要求。 |
| 88 | `criminal-law-2020-a270-p0-root-971` | corrected | penalty / 侵占代为保管的他人财物的人 / general | high | 第270条前段是侵占罪基本刑，other应改penalty；原actor=未标明、action_key含条号且conditions重复。应补侵占行为人并保留数额较大、拒不退还两项累积条件。 |
| 89 | `criminal-law-2020-a270-p0-root-972` | corrected | penalty / 侵占代为保管的他人财物的人 / general | high | 第270条中段是侵占罪加重刑；原actor=未标明、action_key整句且conditions重复。应继承root-971基础侵占行为并保留加重条件。 |
| 90 | `criminal-law-2020-a270-p1-root-973` | corrected | procedure / 侵占他人遗忘物或者埋藏物的人 / general | high | 第270条第二款是遗忘物/埋藏物侵占的准用处罚规则；原actor=未标明、action_key整句且conditions重复。应继承前款基本刑与加重刑root-971/972，并保留数额较大、拒不交出。 |
| 91 | `criminal-law-2020-a270-p2-root-974` | corrected | procedure / 未标明 / review | medium | 第270条第三款是本条侵占罪的告诉才处理程序条件；原other、action_key残缺为罪告诉的才处理、stage=general且只继承第二款root-973。应改procedure/review并覆盖本条基本罪、加重刑和遗忘物/埋藏物规则；处理机关未明示，actor保留未标明。 |
| 92 | `criminal-law-2020-a271-p0-root-975` | corrected | penalty / 公司、企业或者其他单位的工作人员 / general | high | 第271条前段是职务侵占罪基本刑，other应改penalty；原actor=公司只是单位类型，action_key含条号且conditions重复。主体应为单位工作人员，职务便利与非法占有行为须保留。 |
| 93 | `criminal-law-2020-a271-p0-root-976` | corrected | penalty / 公司、企业或者其他单位的工作人员 / general | high | 第271条中段是职务侵占罪加重刑；原actor=公司错误、action_key整句且遗漏基础职务侵占行为。应继承root-975并保留数额巨大。 |
| 94 | `criminal-law-2020-a271-p0-root-977` | corrected | penalty / 公司、企业或者其他单位的工作人员 / general | high | 第271条后段是职务侵占罪最高档刑；原other应改penalty，actor=公司错误、action_key整句且遗漏基础行为。应直接继承root-975并保留数额特别巨大。 |
| 95 | `criminal-law-2020-a271-p1-root-978` | corrected | procedure / 国有单位从事公务的人员或者受国有单位委派到非国有单位从事公务的人员 / general | high | 第271条第二款是国有单位公务人员/受派人员的贪污罪转化规则；原actor=公司错误、action_key整句且conditions重复。应明确两类公务人员主体，继承前款三档职务侵占规则root-975—977并指向第382、383条。 |
| 96 | `criminal-law-2020-a272-p0-root-979` | corrected | penalty / 公司、企业或者其他单位的工作人员 / general | high | 第272条前段是挪用资金罪基本刑，other应改penalty；原actor=公司错误、action_key含条号且conditions重复。应补单位工作人员，并完整保留三个择一形态，尤其非法活动分支不受数额较大和三个月限制。 |
| 97 | `criminal-law-2020-a272-p0-root-980` | corrected | penalty / 公司、企业或者其他单位的工作人员 / general | high | 第272条中段是挪用资金罪加重刑；原actor=公司错误、action_key整句且遗漏基础挪用行为。应继承root-979并保留数额巨大。 |
| 98 | `criminal-law-2020-a272-p0-root-981` | corrected | penalty / 公司、企业或者其他单位的工作人员 / general | high | 第272条后段是挪用资金罪最高档刑；原other应改penalty，actor=公司错误、action_key整句且遗漏基础行为。应直接继承root-979并保留数额特别巨大。 |
| 99 | `criminal-law-2020-a272-p1-root-982` | corrected | procedure / 国有单位从事公务的人员或者受国有单位委派到非国有单位从事公务的人员 / general | high | 第272条第二款是国有单位公务人员/受派人员挪用公款的转化规则；原actor=公司错误、action_key整句且conditions重复。应明确两类公务人员主体，继承前款三档挪用资金规则root-979—981并指向第384条。 |
| 100 | `criminal-law-2020-a272-p2-root-983` | corrected | permission / 人民法院 / general | medium | 第272条第三款前段permission和从轻/减轻动作正确；从轻/减轻处罚的主体是刑罚裁量机关，挪用人是适用对象。原actor=公司错误、conditions虽接近但遗漏基础行为继承，time_scope为空且stage=general未反映提起公诉前的时间限定。本行补主体、继承前款三档规则root-979—981并把提起公诉前写入time_scope；后段犯罪较轻规则root-984不在本切片。 |

## 八、校验与边界

- JSONL 共 100 行，`norm_id` 100/100 唯一且与输入切片顺序一致；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 100 个 corrected 的 template/applicability 均完整；`corrected_quote` 均为 null；所有非空继承目标均存在且无自引用。
- 原引文 100/100 准确；`region=main`、`table={}` 均正确，本轮无表格或附件恢复事项。
- 本片只复核分配的100个实例，不推断全库错误率；未修改 inventory、黄金集、源码、normalized 或 Lean 文件。
