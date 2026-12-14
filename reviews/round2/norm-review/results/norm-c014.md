# norm-c014 规范实例复核报告

复核对象：`civil-code-2020`（《中华人民共和国民法典》，2020 年公布，2021 年 1 月 1 日起施行，现行有效）第八十九条至第一百三十八条，共 **100** 个规范实例。

## 一、范围、方法与校验

- 逐条读取 `reviews/round2/norm-review/slices-compact/norm-c014.jsonl` 的 100 个实例，并对照 `data/normalized/civil-code-2020.json` 对应条文和 `data/semantic/inventory_v2.json` 的 100 个同名实例。
- 100/100 的 `norm_id` 唯一且均能在 inventory 中命中；100/100 的 quote 与 normalized 条文逐字一致，inventory 的 `span.start/end` 切片、`quote_sha256` 与 slice quote 全部吻合。
- 100 个实例均为 `region=main`、`table={}`；inventory 中本文件 `skipped_fragments=[]`。因此无需修正表格元数据，也不存在本片附表/附件碎片恢复问题。
- 交叉读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两份报告均未直接指向民法典本片；本片仍复现了 major-defects 所警示的‘对象/规范文本误作主体’‘连接词后动作截断’‘条件混入整句或主体’等系统性模式。
- 官方文本来源：国家法律法规数据库 https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf（normalized 元数据，2026-12-11 取得）。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 100 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 89 |
| medium | 11 |
| low | 0 |

字段修正数（同一实例可涉及多个字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 66 |
| actor_role | 93 |
| action_key | 71 |
| stage | 12 |
| conditions | 83 |
| exceptions | 8 |
| time_scope | 9 |
| inherited_from | 12 |
| priority | 10 |

本片没有 `confirmed_correct`：所有实例至少在主体精确性、动作残片、模态、阶段、条件或例外之一上需要修正。没有拒绝项，因为本片未发现纯结构标题或无规范内容的误触发残片；列表 chapeau 与各项均有独立规范价值。

## 三、主要复核结论

1. **模态**：法人资格取得、组织机关设置、合同约束力、决议成立、意思表示生效等系法律效果，宜用 `effect`；术语与客体清单用 `definition`；‘受法律保护’‘享有……权利’用 `right`；‘由法律规定’‘依照其规定’‘参照适用’等立法保留或转致规则保留为 `other`，不得误作程序义务。
2. **主体**：‘法律’‘行政法规’是规范来源，不是行为主体；本片大量实例因此错标。捐助人、被侵权人、管理人、受损失人、任何组织或者个人、居民委员会和村民委员会等具体主体均需补全。
3. **动作**：删除条号、列表序号和‘下列’占位；修复 root-256 的物权定义截断、root-288 尾部‘也’、root-298 的‘知道或者’截断等明显残片。
4. **阶段**：法人组织与民事法律行为的一般规则原则上为 `general`；root-207/213/215/224/231/232/285 等原 `execution` 已纠正。root-218/219 的请求撤销与撤销例外归 `review`。
5. **条件与例外**：整句定义、整句规范不得重复作为条件；第一百零六条和第一百二十三条列表项去除‘下列’占位并继承各自 chapeau。root-210 补入同段特别转致，root-237 补入‘法律另有规定’，root-300 补入同条后句‘法律另有规定’。
6. **继承**：仅 root-278 原有非空 `inherited_from`，补足主体后已清空；第一百零六条三项和第一百二十三条八项新增对 chapeau 的结构继承，避免列表项失去适用语境。
7. **拆分建议**：root-224 同句包含机关法人资格效果与从事民事活动许可。受每输入实例仅输出一行修正的限制，本报告以条件/time_scope 承载资格前提，建议后续建模拆为两个实例；root-231 的资格前提与许可亦按同一口径处理。

## 四、逐条裁决（100/100）

| # | norm_id | 裁决 | 置信度 | 证据摘要 |
|---:|---|---|---|---|
| 1 | `civil-code-2020-a89-p0-root-201` | corrected | high | 这是理事会法律地位的组织法效果，不是 other；条件应仅保留‘事业单位法人设理事会’，例外应仅为‘法律另有规定’，不得把整句但书复制为例外。 |
| 2 | `civil-code-2020-a89-p0-root-202` | corrected | high | 法定代表人的产生方式系组织法效果，不是程序义务；整句规则不应重复写入 conditions，actor 也不应泛化为‘事业单位’。 |
| 3 | `civil-code-2020-a90-p0-root-203` | corrected | high | 取得法人资格是法律效果；actor 应为社会团体，action_key 不应残留‘第九十条’，三项设立要件和登记要件应进入 conditions。 |
| 4 | `civil-code-2020-a90-p0-root-204` | corrected | high | 本句承接前句的社会团体及其设立要件，是不需要登记的替代取得路径；应补齐主体要件并保留‘从成立之日起’，不能仅以泛称‘法人’和整句条件表示。 |
| 5 | `civil-code-2020-a91-p0-root-205` | corrected | medium | duty 判断正确，但义务主体应落到社会团体法人设立人；原文未明示主语，此处按设立行为的一般主体补足，置信度为 medium。 |
| 6 | `civil-code-2020-a91-p1-root-206` | corrected | high | 义务主体应精确为社会团体法人；action_key 可去除重复主语，stage=general 正确。 |
| 7 | `civil-code-2020-a91-p2-root-207` | corrected | high | 组织机关设置义务属一般组织法规范，stage 不应为 execution；主体应精确为社会团体法人。 |
| 8 | `civil-code-2020-a91-p2-root-208` | corrected | high | 这是负责人担任法定代表人的组织法效果，不是 procedure；主体是理事长或者会长等负责人，整句内容不应同时充当条件。 |
| 9 | `civil-code-2020-a92-p0-root-209` | corrected | high | 取得捐助法人资格是法律效果；主体应落实到基金会、社会服务机构等捐助组织，action_key 去条号，条件保留公益捐助目的与登记要件。 |
| 10 | `civil-code-2020-a92-p1-root-210` | corrected | high | 许可主体是依法设立的宗教活动场所，不是泛称法人；同段后句是法律、行政法规的特别转致，应并入本许可的 exceptions。 |
| 11 | `civil-code-2020-a92-p1-root-211` | corrected | high | 这是特别法转致/适用规则，不是由‘法律’承担的程序义务；actor 应为宗教活动场所，并标为 exception 规则。 |
| 12 | `civil-code-2020-a93-p0-root-212` | corrected | medium | 义务内容是依法制定章程，但主体应落实到捐助法人设立人；原文省略主语，按设立行为主体补足，置信度 medium。 |
| 13 | `civil-code-2020-a93-p1-root-213` | corrected | high | 组织机关设置是一般组织法义务，stage 应为 general；主体应为捐助法人，两个‘设’动作应完整保留。 |
| 14 | `civil-code-2020-a93-p1-root-214` | corrected | high | 负责人担任法定代表人是组织法效果，不是 procedure；整句规则不应重复进入 conditions。 |
| 15 | `civil-code-2020-a93-p2-root-215` | corrected | high | 主体应为捐助法人，stage=general；conditions 错用了上一句‘理事长等负责人……担任法定代表人’，必须清除。 |
| 16 | `civil-code-2020-a94-p0-root-216` | corrected | high | 权利主体是捐助人；action_key 末尾混入答复义务主体‘捐助法人’，应删除，保留查询与建议两项权利内容。 |
| 17 | `civil-code-2020-a94-p0-root-217` | corrected | high | 答复义务主体是捐助法人；义务由捐助人查询、建议触发，应把该前句行为写入 conditions，action 明确答复对象。 |
| 18 | `civil-code-2020-a94-p1-root-218` | corrected | high | 许可主体是‘捐助人等利害关系人或者主管机关’复合主体，不能仅取主管机关；请求撤销属 review 而非 decision，条件不得混入主体。 |
| 19 | `civil-code-2020-a94-p1-root-219` | corrected | high | 这是撤销决定不影响善意相对人法律关系的例外效果，不是 procedure；整句规则不应再作为自己的 condition 和 exception。 |
| 20 | `civil-code-2020-a95-p0-root-220` | corrected | high | 禁止主体应精确为‘为公益目的成立的非营利法人’，‘终止时’是适用条件；原 actor 泛化为法人。 |
| 21 | `civil-code-2020-a95-p0-root-221` | corrected | high | 剩余财产公益用途义务承接上句终止条件；action 应明确‘剩余财产’对象，主体不应泛称法人。 |
| 22 | `civil-code-2020-a95-p0-root-222` | corrected | high | 这是无法按章程或决议处理时的法定转交程序，义务主体是主管机关；应拆出终止与无法处理两项条件，不能由法人笼统承担。 |
| 23 | `civil-code-2020-a96-p0-root-223` | corrected | high | 本条是特别法人的法定分类定义，不是 other；定义内容不应进入 conditions，action_key 去除条号。 |
| 24 | `civil-code-2020-a97-p0-root-224` | corrected | medium | 许可主体应为有独立经费的机关和承担行政职能的法定机构，stage=general；同句‘具有机关法人资格’是许可前提，‘从成立之日起’是资格始期。单实例口径下以条件/time_scope 承载，建议后续拆分资格效果与民事活动许可。 |
| 25 | `civil-code-2020-a98-p0-root-225` | corrected | high | 这是撤销后的终止与权利义务承继效果，不是 other；主体应落实到继任机关法人，并保留被撤销、存在继任者两项条件。 |
| 26 | `civil-code-2020-a98-p0-root-226` | corrected | high | 无继任者时由撤销决定机关承继，是法律效果而非程序；主体应明确，stage=general，不能仅以泛称法人和整句条件表示。 |
| 27 | `civil-code-2020-a99-p0-root-227` | corrected | high | 依法取得法人资格是法律效果，不是 other；action_key 不应残留‘第九十九条’，定义性整句不应作为条件。 |
| 28 | `civil-code-2020-a99-p1-root-228` | corrected | high | 这是法律、行政法规的特别转致，不是以‘法律’为主体的程序；actor 应落实到农村集体经济组织，并标为 exception。 |
| 29 | `civil-code-2020-a100-p0-root-229` | corrected | high | 取得法人资格是法律效果；action_key 去除‘第一百条’，整句规则不应重复作为条件。 |
| 30 | `civil-code-2020-a100-p1-root-230` | corrected | high | 这是特别法转致/适用规则，不是程序义务；主体不能是‘法律’，应落实到城镇农村的合作经济组织并标为 exception。 |
| 31 | `civil-code-2020-a101-p0-root-231` | corrected | high | 许可主体是居民委员会、村民委员会；法人资格是许可前提，stage 应为 general，不能以泛称法人且无条件表示。 |
| 32 | `civil-code-2020-a101-p1-root-232` | corrected | high | 许可主体应明确为村民委员会；‘未设立村集体经济组织’是唯一条件，stage=general。 |
| 33 | `civil-code-2020-a102-p0-root-233` | corrected | high | 这是非法人组织的定义，不是 other；‘但是’是定义内部转折，不是法律例外，应清除 priority/exceptions，整句定义不应作为条件。 |
| 34 | `civil-code-2020-a102-p1-root-234` | corrected | high | 这是非法人组织外延的定义；actor 用未标明，定义内容不应进入 conditions。 |
| 35 | `civil-code-2020-a103-p0-root-235` | corrected | high | 登记义务主体应精确为非法人组织，不能泛称组织；duty、action 与 stage=general 正确。 |
| 36 | `civil-code-2020-a103-p1-root-236` | corrected | medium | 这是法定批准条件转化为设立人义务，不是‘法律、行政法规’承担 duty；主语由设立行为推得，故 confidence=medium。 |
| 37 | `civil-code-2020-a104-p0-root-237` | corrected | high | 这是出资人或者设立人的无限责任，不是 other；条件应为财产不足清偿债务，后句‘法律另有规定’应并入 exceptions。 |
| 38 | `civil-code-2020-a104-p0-root-238` | corrected | high | 这是无限责任的特别转致/例外规则，不是程序义务；actor 应落实到出资人或者设立人，整句不应同时作为条件和例外。 |
| 39 | `civil-code-2020-a105-p0-root-239` | corrected | high | 许可主体应精确为非法人组织，不能泛称组织；许可内容与 stage=general 正确。 |
| 40 | `civil-code-2020-a106-p0-root-240` | corrected | high | 这是法定解散事由的概括法律效果，不是 other；‘有下列情形之一’应落实为本条三项具体事由，而不是占位条件或自引用。 |
| 41 | `civil-code-2020-a106-p1-一-241` | corrected | high | 列表项是解散法律效果的适用事由，不是孤立 other；应去除序号、补足‘非法人组织解散’效果，并继承 chapeau。 |
| 42 | `civil-code-2020-a106-p2-二-242` | corrected | high | 出资人、设立人是决定主体，但法律效果主体是非法人组织；本项不是 procedure，应去除序号并继承 chapeau。 |
| 43 | `civil-code-2020-a106-p3-三-243` | corrected | high | ‘法律规定的其他情形’是解散事由，不是 actor；本项应为非法人组织解散的效果规则，去除序号并继承 chapeau。 |
| 44 | `civil-code-2020-a107-p0-root-244` | corrected | high | 清算义务主体应精确为非法人组织；duty、解散条件与 stage=general 均符合原文。 |
| 45 | `civil-code-2020-a108-p0-root-245` | corrected | high | 这是参照适用/法律转致规则，不是 procedure；actor 应明确为非法人组织，整句规则不应进入 conditions。 |
| 46 | `civil-code-2020-a109-p0-root-246` | corrected | high | 这是自然人的人格权保护宣示，应标 right；actor 是自然人，不是‘法律’，action_key 去条号且整句不作为条件。 |
| 47 | `civil-code-2020-a110-p0-root-247` | corrected | high | 这是自然人所享有的人格权清单，应标 right 并明确主体；action_key 去除条号。 |
| 48 | `civil-code-2020-a110-p1-root-248` | corrected | high | 权利主体是法人与非法人组织复合主体，不能仅写法人；应为 right 而非 other。 |
| 49 | `civil-code-2020-a111-p0-root-249` | corrected | high | 个人信息受保护是自然人的 right，不是 other；actor 应为自然人，整句规则不应作为条件。 |
| 50 | `civil-code-2020-a111-p0-root-250` | corrected | high | 义务主体是‘任何组织或者个人’复合主体，不能仅写个人；条件应精简为需要获取他人个人信息。 |
| 51 | `civil-code-2020-a111-p0-root-251` | corrected | high | 禁止主体应为任何组织或者个人；禁止行为与 conditions 可保留，但 actor 不能遗漏组织。 |
| 52 | `civil-code-2020-a111-p0-root-252` | corrected | high | 禁止主体应为任何组织或者个人；这是与 root-251 不同的独立禁止行为，不应合并。 |
| 53 | `civil-code-2020-a112-p0-root-253` | corrected | high | 这是自然人在婚姻家庭关系中的人身权利保护，应标 right；actor 不是‘法律’，整句规则不应作为条件。 |
| 54 | `civil-code-2020-a113-p0-root-254` | corrected | high | 这是民事主体的财产权保护，应标 right；actor 不是‘法律’，action_key 去条号并清除整句条件。 |
| 55 | `civil-code-2020-a114-p0-root-255` | corrected | high | 这是民事主体享有物权的权利规则，不是 other；action_key 去条号，整句规则不应作为条件。 |
| 56 | `civil-code-2020-a114-p1-root-256` | corrected | high | 这是物权的定义，不是 right；原 action_key 只剩‘、用益物权和担保物权’，条件也被截断，应恢复完整定义。 |
| 57 | `civil-code-2020-a115-p0-root-257` | corrected | high | definition 判断正确，但 action_key 残留‘第一百一十五条’，应删除条号。 |
| 58 | `civil-code-2020-a115-p0-root-258` | corrected | high | 这是权利作为物权客体的特别适用/转致规则，不是程序；主体应落实到权利人，并标为 exception。 |
| 59 | `civil-code-2020-a116-p0-root-259` | corrected | medium | 这是物权法定原则/立法保留，不是由‘法律’作为行为主体；actor 以‘立法机关’表示规范创制角色，具体机关法未指明，故 confidence=medium。 |
| 60 | `civil-code-2020-a117-p0-root-260` | corrected | high | 补偿义务主体是实施征收、征用的机关，不是‘法律’；两项前提应完整保留，stage=general。 |
| 61 | `civil-code-2020-a118-p0-root-261` | corrected | high | 这是民事主体的债权权利宣示，应标 right；action_key 去条号，整句规则不应作为条件。 |
| 62 | `civil-code-2020-a118-p1-root-262` | corrected | high | 这是债权的定义，不是 other；actor 不是‘法律’，定义内容不应重复进入 conditions。 |
| 63 | `civil-code-2020-a119-p0-root-263` | corrected | high | 合同约束力是法律效果，不是 other；条件应仅保留合同依法成立，action_key 去除条号。 |
| 64 | `civil-code-2020-a120-p0-root-264` | corrected | high | 权利主体是被侵权人，不能标为未标明；条件应只保留民事权益受侵害，去除混入条件的主体。 |
| 65 | `civil-code-2020-a121-p0-root-265` | corrected | high | 权利主体是进行无因管理的人；原 actor 未标明，条件应拆出无法定/约定义务与避免他人利益受损两项要件。 |
| 66 | `civil-code-2020-a122-p0-root-266` | corrected | high | 权利主体是受损失的人，不是‘法律’；条件应同时保留他人无法律根据取得不当利益与受损失。 |
| 67 | `civil-code-2020-a123-p0-root-267` | corrected | high | 这是民事主体享有知识产权的权利规则，不是 other；action_key 去条号并清除整句条件。 |
| 68 | `civil-code-2020-a123-p1-root-268` | corrected | high | 这是知识产权的定义 chapeau，不是 other；‘下列’不是可执行条件，应由后续八项客体清单具体化。 |
| 69 | `civil-code-2020-a123-p2-一-269` | corrected | high | 这是知识产权客体的定义清单项，不是孤立 other；应去除序号和‘下列’占位条件，补足‘知识产权客体包括’语境并继承定义 chapeau。 |
| 70 | `civil-code-2020-a123-p3-二-270` | corrected | high | 这是知识产权客体的定义清单项，不是孤立 other；应去除序号和‘下列’占位条件，补足‘知识产权客体包括’语境并继承定义 chapeau。 |
| 71 | `civil-code-2020-a123-p4-三-271` | corrected | high | 这是知识产权客体的定义清单项，不是孤立 other；应去除序号和‘下列’占位条件，补足‘知识产权客体包括’语境并继承定义 chapeau。 |
| 72 | `civil-code-2020-a123-p5-四-272` | corrected | high | 这是知识产权客体的定义清单项，不是孤立 other；应去除序号和‘下列’占位条件，补足‘知识产权客体包括’语境并继承定义 chapeau。 |
| 73 | `civil-code-2020-a123-p6-五-273` | corrected | high | 这是知识产权客体的定义清单项，不是孤立 other；应去除序号和‘下列’占位条件，补足‘知识产权客体包括’语境并继承定义 chapeau。 |
| 74 | `civil-code-2020-a123-p7-六-274` | corrected | high | 这是知识产权客体的定义清单项，不是孤立 other；应去除序号和‘下列’占位条件，补足‘知识产权客体包括’语境并继承定义 chapeau。 |
| 75 | `civil-code-2020-a123-p8-七-275` | corrected | high | 这是知识产权客体的定义清单项，不是孤立 other；应去除序号和‘下列’占位条件，补足‘知识产权客体包括’语境并继承定义 chapeau。 |
| 76 | `civil-code-2020-a123-p9-八-276` | corrected | high | 这是知识产权客体的定义清单项，不是孤立 other；应去除序号和‘下列’占位条件，补足‘知识产权客体包括’语境并继承定义 chapeau。 |
| 77 | `civil-code-2020-a124-p0-root-277` | corrected | high | 这是自然人的继承权，应标 right；action_key 去条号，整句规则不应作为条件。 |
| 78 | `civil-code-2020-a124-p1-root-278` | corrected | medium | 本条宣示合法私有财产的可继承性，按法律效果处理比单纯 permission 更准确；主体已直接补足，不再需要从前款继承，故清空 inherited_from。 |
| 79 | `civil-code-2020-a125-p0-root-279` | corrected | high | 这是民事主体的投资性权利，应标 right；action_key 去条号并清除整句条件。 |
| 80 | `civil-code-2020-a126-p0-root-280` | corrected | high | 这是民事主体的兜底权利，应标 right；actor 不是‘法律’，action_key 去条号。 |
| 81 | `civil-code-2020-a127-p0-root-281` | corrected | medium | 这是数据、网络虚拟财产保护的特别转致，不是程序；原文未明示适用主体，actor 暂取未标明，并标为 exception，置信度 medium。 |
| 82 | `civil-code-2020-a128-p0-root-282` | corrected | medium | 这是特定群体民事权利保护的特别转致，不是程序；actor 取受保护群体，具体保护义务人仍由特别法规定，故 confidence=medium。 |
| 83 | `civil-code-2020-a129-p0-root-283` | corrected | medium | 本条列举民事权利的取得原因，属于法律效果规则而非单纯 permission；主体应明确为民事主体，置信度 medium 反映模态建模口径。 |
| 84 | `civil-code-2020-a130-p0-root-284` | corrected | high | 这是民事主体依法行使权利且不受干涉的 right，不是 procedure；actor 应明确，整句规则不应作为条件。 |
| 85 | `civil-code-2020-a131-p0-root-285` | corrected | high | 义务主体是民事主体，不能未标明；行使权利是触发条件，stage 应为 general 而非 execution。 |
| 86 | `civil-code-2020-a132-p0-root-286` | corrected | high | 禁止主体是民事主体，不能未标明；禁止行为与 stage=general 正确。 |
| 87 | `civil-code-2020-a133-p0-root-287` | corrected | high | 这是民事法律行为的定义，不是 other；actor 不是‘法律’，定义内容不应进入 conditions，action_key 去条号。 |
| 88 | `civil-code-2020-a134-p0-root-288` | corrected | medium | 本条列举民事法律行为的成立方式，属于法律效果而非单纯许可；原 action_key 以‘也’结尾，是明显截断，置信度 medium 反映模态口径。 |
| 89 | `civil-code-2020-a134-p0-root-289` | corrected | medium | 单方意思表示的成立方式应独立成例，modality 以 effect 表示其法律效果；actor 不能是‘法律’，置信度 medium。 |
| 90 | `civil-code-2020-a134-p1-root-290` | corrected | high | 这是决议行为成立的法律效果，不是 procedure；主体应补全法人与非法人组织，条件不得重复整句效果。 |
| 91 | `civil-code-2020-a135-p0-root-291` | corrected | high | 形式选择许可的主体是民事主体，不是‘法律’；action 应补足民事法律行为对象。 |
| 92 | `civil-code-2020-a135-p0-root-292` | corrected | high | 义务主体是民事法律行为当事人，不是‘法律、行政法规’；条件保留法定或约定特定形式。 |
| 93 | `civil-code-2020-a136-p0-root-293` | corrected | high | 这是生效时间法律效果，不是 other；条件只保留行为成立，time_scope=自成立时，两个但书事由分别进入 exceptions。 |
| 94 | `civil-code-2020-a136-p1-root-294` | corrected | high | 禁止主体是行为人，不是‘法律’；条件表达未经法定依据或对方同意的禁止情形，stage=general。 |
| 95 | `civil-code-2020-a137-p0-root-295` | corrected | high | 这是对话意思表示的生效时点效果，不是 other；条件保留对话方式与相对人知悉，time_scope 单列知悉时点。 |
| 96 | `civil-code-2020-a137-p1-root-296` | corrected | high | 这是非对话意思表示的生效效果；条件只保留非对话方式，到达相对人的时点应进入 time_scope，整句不应重复为条件。 |
| 97 | `civil-code-2020-a137-p1-root-297` | corrected | high | 这是指定特定系统时的数据电文生效效果；条件保留数据电文与指定系统，进入系统时点应进入 time_scope。 |
| 98 | `civil-code-2020-a137-p1-root-298` | corrected | high | ‘知道或者应当知道’是生效时点，不是 duty；原条件在‘知道或者’处截断，action 也缺‘应当知道’，应完整恢复。 |
| 99 | `civil-code-2020-a137-p1-root-299` | corrected | high | 这是当事人约定生效时间的法律效果，不是程序义务；条件保留另有约定，约定时点进入 time_scope。 |
| 100 | `civil-code-2020-a138-p0-root-300` | corrected | high | 无相对人的意思表示不存在‘相对人’这一 actor；本条是表示完成时生效的效果，并应补入同条后句‘法律另有规定’的例外。 |

## 五、与历史缺陷报告的交叉核对

### 5.1 major-defects

- 本片无劳动合同法或立法法实例，因此不直接重复 REP-0001/REP-0019。
- 同型问题包括：以‘法律’作为 actor（root-211/228/230/238/258/281/282 等转致条款，以及 root-259/260/266/286/287/288/289/291/292/293/294）、动作在连接词或助动词处截断（root-256/288/298）、条件丢失真实触发行为或混入主体（root-218/222/237/260/265/266）。
- 本片未把‘法律规定’‘依照其规定’误判为独立义务动作，而是按转致/适用规则处理；对复合主体（任何组织或者个人、捐助人等利害关系人或者主管机关、法人、非法人组织）作了补全。

### 5.2 skipped-fragments

- 民法典不在 skipped-fragments 报告的 15 个文档清单中；inventory 本片 `skipped_fragments=[]`，100 条均为正文。
- 本片无税率表、事故等级表、港澳附件或刑法附件，故不触发报告所述表格重建、附件规范恢复或结构噪声隔离规则。

## 六、置信度与限制

- high：89 条；medium：11 条；low：0 条。
- medium 主要涉及省略主语的设立人、‘由法律规定’的立法机关角色、数据/虚拟财产与特定群体转致条款的 actor，以及‘可以’表示法律效果还是许可的建模口径。
- 本轮只复核分配的 100 个实例，不推断全库错误率；所有修正以 `norm-c014.jsonl` 的完整 `corrected_template` / `corrected_applicability` 为准。
- 未修改 inventory、黄金集、源码、normalized 原文或其他复核文件。
