# norm-c117 规范实例逐条复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c117.jsonl](<reviews/round2/norm-review/slices-compact/norm-c117.jsonl>) 全部 **100** 个实例，norm_id 为 `criminal-law-2020-a102-p1-root-284` 至 `criminal-law-2020-a132-p0-root-383`，覆盖《中华人民共和国刑法》第102—132条及第120条之一至之六。
- 原文依据：[criminal-law-2020.json](<data/normalized/criminal-law-2020.json#L1440-L1918>)。normalized 元数据载明发布日2020-12-26、施行日2021-03-01、有效状态；官方链接取自该文件 `source.detail_url`。
- 库存核对：逐条对照 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的100个同名实例。切片与 inventory 的 template、applicability、span、inherited_from、table **0处不一致**；100/100引文均为对应条文连续原文。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 不直接涉及本片，但本片重复出现其揭示的‘对象/法益作主体、动作残片、条件污染、模态误判、错误继承’失败模式。
- 碎片差异：专家报告统计 `criminal-law-2020` 有27个第452条附件碎片；当前 inventory_v2 中该文档 `skipped_fragments=[]`。两者存在库存现状差异，但本片100条均非第452条附件，故不影响本轮裁决。
- 100条均为 `region=main`、`table={}`；不存在表格重建或附件恢复问题。只写本目录结果文件，未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。

## 二、判定口径

1. **模态**：直接配置刑罚（包括‘可以判处死刑’‘可以并处没收财产’）为 `penalty`；纯转致、法条竞合、数罪并罚和单位责任分配为 `procedure`。‘可以并处罚金’不是行为许可。
2. **主体**：只填犯罪人或受处罚单位。国家、敌人、境外机构、国家机关、航空器上人员等是法益、对象或语境时不作主体；条文明示的首要分子、积极参加者、直接责任人员、国家机关工作人员、航空人员、铁路职工等具体恢复。
3. **动作与后果**：action_key 去除条号、项号、刑罚和整句复述；完整刑罚、并处罚金/没收财产、转致处罚写入 consequence。分则抽象犯罪与刑罚配置的 stage 统一为 `general`。
4. **条件与继承**：身份档、情节、结果、战时、目的、明知等进入 conditions；第113条排除条文进入 exceptions。加重档继承基础规范；转致条款继承其实际引用的全部刑档，不串行继承并列主体档。
5. **时间**：time_scope 只记录自由刑边界并保留‘以上/以下’；无期、死刑、罚金、没收财产等不虚构成数字刑期，完整刑罚仍留在 consequence。
6. **枚举处理**：第110条二项、第120条之二四项、第126条三项均无独立刑罚，拒绝为独立规范并并入主规则；主规则 corrected_quote 扩展至枚举结束，conditions 保留完整择一内容。

## 三、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 91 | 91% |
| rejected | 9 | 9% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 100 |
| medium | 0 |
| low | 0 |

| 字段 | 修正数（仅91个corrected） |
|---|---:|
| modality | 73 |
| actor_role | 56 |
| action_key | 91 |
| consequence | 91 |
| stage | 16 |
| priority | 3 |
| conditions | 91 |
| exceptions | 1 |
| time_scope | 75 |
| inherited_from | 37 |
| quote | 7 |

纠正后模态分布：penalty **78**，procedure **13**。原引文100/100准确；7条因合并枚举而扩展 corrected_quote，其余为null。

## 四、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 拒绝并合并间谍行为枚举 | `a110-p1-一-309`、`a110-p2-二-310` | 并入 `a110-p0-root-307`、`a110-p0-root-308`；两条主规则引文扩展至第110条全文 |
| 拒绝并合并恐怖活动准备枚举 | `a120之二-p1-一-338` 至 `a120之二-p4-四-341` | 并入 `a120之二-p0-root-336`、`a120之二-p0-root-337`；两条主规则引文扩展至四项枚举结束 |
| 拒绝并合并枪支企业违法枚举 | `a126-p1-一-367` 至 `a126-p3-三-369` | 并入 `a126-p0-root-364`、`a126-p0-root-365`、`a126-p0-root-366`；三条主规则引文扩展至三项枚举结束 |
| 保留并列刑档 | 第103、104、105、107—112、115、119、120、120之一、120之三、120之四、121—132条各档 | 不同主体身份、情节或结果对应不同刑罚，均保留为独立规范并重建继承 |
| 保留转致/竞合规则 | 第102条第二款、第104条第二款、第106条、第109条第二款、第120条第二款、第120条之一第二/三款、第120条之二末款、第125条第二/三款、第128条第二至四款 | 作为procedure保留，不并入被引用刑罚而丢失从重、数罪并罚或单位责任分配 |

## 五、主要工程修复清单

1. **P0 模态**：本片91个保留实例全部需要修正，其中73条模态变化；直接刑罚由 other/permission 等改为 penalty，纯转致/竞合/单位分配统一为 procedure。
2. **P0 主体**：清除国家、机构、组织、人员等泛词以及行为对象/法益替代主体；恢复首要分子、积极参加者、其他参加者、直接责任人员、掌握国家秘密的国家工作人员、依法配备/配置枪支人员、航空人员、铁路职工等。
3. **P0 动作**：删除条号、项号、刑罚拼接和整句复述；加重档恢复基础犯罪行为，避免‘情节严重/处…’成为动作。
4. **P0 条件与例外**：把身份、情节、结果、战时、明知、公共场所等写入条件；第113条四项排除条文写入 exceptions；第127条‘危害公共安全’仅约束危险物质分支。
5. **P1 继承**：第106条继承第103—105条全部14个实例；第120条第二款继承前款三档；第120条之一第三款继承前两款；第124条第二款继承前款两档；第125条第二/三款、第128条第二至四款按实际引用范围重建。
6. **P1 时间与后果**：纠正‘十年/三年|十年’等失真表达；自由刑保留开闭边界，无期、死刑、罚金、没收财产完整保留在 consequence。
7. **P1 引文**：7条主规则扩展引文以覆盖合并枚举；其余引文准确。所有扩展引文均通过 normalized 连续子串校验。
8. **P2 阶段**：分则抽象犯罪与刑罚配置统一 general；不因出现叛逃、劫持、供给、杀害等词误标 execution，也不把数罪并罚当 execution。

## 六、需仲裁/建模口径清单（无 needs_legal_review）

| # | 争点 | 本轮处理 | 备选 | 涉及实例 |
|---:|---|---|---|---|
| 1 | 纯转致从重、数罪并罚、单位责任分配的模态 | `procedure`；从重条款另标 `priority=aggravated` | 将具有独立构成要件的转致从重条款并入 `penalty` | 284、293、299、306、331、334、335、342、362、363、375、376、377 |
| 2 | 无独立刑罚的枚举项是否成例 | 拒绝9个枚举项，并入主规则条件并扩展主规则引文 | 将每个枚举项保留为继承主规则的完整 conditional penalty | 309、310、338—341、367—369 |
| 3 | time_scope 是否承载非自由刑 | 仅记录自由刑边界，完整刑罚放 consequence | 在 time_scope 中并列记录无期、死刑、罚金等 | 全部corrected |
| 4 | stage 是否区分定罪与刑罚执行 | 抽象分则规范统一 general | 为刑罚交付执行单设 execution 子阶段 | 原execution的328—331、333—335、337—342、344、347—348 |

以上均为工程表示口径，实体法含义可由条文确定，因此没有 `needs_legal_review`。

## 七、逐条裁决索引

完整 corrected_template、corrected_applicability、corrected_quote、继承、证据与官方链接见 [norm-c117.jsonl](<reviews/round2/norm-review/results/norm-c117.jsonl>)。

| # | norm_id | verdict | 纠正后模态/主体/动作/阶段 | confidence | 证据与理由 |
|---:|---|---|---|---:|---|
| 1 | `criminal-law-2020-a102-p1-root-284` | corrected | procedure / 未标明 / 与境外机构、组织、个人相勾结犯前款罪 / general | high | 第102条第二款是勾结境外主体实施前款罪的转致处罚规则；境外机构、组织、个人是勾结对象，不是犯罪主体。改为procedure/未标明，继承第102条第一款root-283，原procedure虽接近但actor、action和继承均错。 |
| 2 | `criminal-law-2020-a103-p0-root-285` | corrected | penalty / 首要分子或者罪行重大的人 / 组织、策划、实施分裂国家、破坏国家统一 / general | high | 第103条首句配置法定刑罚，不是other；主体应为首要分子或者罪行重大的人，动作去掉条号和刑罚拼接，身份进入条件，刑期保留无期徒刑或十年以上有期徒刑。 |
| 3 | `criminal-law-2020-a103-p0-root-286` | corrected | penalty / 积极参加者 / 组织、策划、实施分裂国家、破坏国家统一 / general | high | 第103条积极参加者是独立刑档；actor应为积极参加者，动作恢复完整分裂国家行为，条件不再复述刑罚，并继承基础规范root-285。 |
| 4 | `criminal-law-2020-a103-p0-root-287` | corrected | penalty / 其他参加者 / 组织、策划、实施分裂国家、破坏国家统一 / general | high | 第103条其他参加者是并列主体档，不应继承上一档；actor改为其他参加者，动作完整，刑期仅记录三年以下有期徒刑。 |
| 5 | `criminal-law-2020-a103-p1-root-288` | corrected | penalty / 未标明 / 煽动分裂国家、破坏国家统一 / general | high | 第103条第二款煽动分裂国家是一般主体犯罪，国家是保护法益不是主体；改为penalty/未标明，动作与刑罚分离。 |
| 6 | `criminal-law-2020-a103-p1-root-289` | corrected | penalty / 首要分子或者罪行重大的人 / 煽动分裂国家、破坏国家统一 / general | high | 第103条第二款末句是煽动罪的加重档，主体为首要分子或者罪行重大的人；应继承root-288，原actor=国家错误。 |
| 7 | `criminal-law-2020-a104-p0-root-290` | corrected | penalty / 首要分子或者罪行重大的人 / 组织、策划、实施武装叛乱或者武装暴乱 / general | high | 第104条首句配置法定刑罚，主体为首要分子或者罪行重大的人；原other/组织及整句动作键均不符。 |
| 8 | `criminal-law-2020-a104-p0-root-291` | corrected | penalty / 积极参加者 / 组织、策划、实施武装叛乱或者武装暴乱 / general | high | 第104条积极参加档应恢复主体和完整武装叛乱、暴乱行为，并继承root-290；刑期保留三年以上十年以下。 |
| 9 | `criminal-law-2020-a104-p0-root-292` | corrected | penalty / 其他参加者 / 组织、策划、实施武装叛乱或者武装暴乱 / general | high | 第104条其他参加档与积极参加档并列，直接继承基础规范root-290，不串行继承root-291。 |
| 10 | `criminal-law-2020-a104-p1-root-293` | corrected | procedure / 未标明 / 策动、胁迫、勾引、收买国家机关工作人员、武装部队人员、人民警察、民兵进行武装叛乱或者武装暴乱 / general | high | 第104条第二款是策动、胁迫、勾引、收买人员实施武装叛乱、暴乱的转致从重规则；被策动人员不是犯罪主体。改为procedure/未标明，继承前款三档并标priority=aggravated。 |
| 11 | `criminal-law-2020-a105-p0-root-294` | corrected | penalty / 首要分子或者罪行重大的人 / 组织、策划、实施颠覆国家政权、推翻社会主义制度 / general | high | 第105条首句为颠覆国家政权、推翻社会主义制度的法定刑；主体为首要分子或者罪行重大的人，不是组织。 |
| 12 | `criminal-law-2020-a105-p0-root-295` | corrected | penalty / 积极参加者 / 组织、策划、实施颠覆国家政权、推翻社会主义制度 / general | high | 第105条积极参加档应改为积极参加者，恢复完整行为并继承root-294。 |
| 13 | `criminal-law-2020-a105-p0-root-296` | corrected | penalty / 其他参加者 / 组织、策划、实施颠覆国家政权、推翻社会主义制度 / general | high | 第105条其他参加档为并列主体，直接继承root-294，不继承root-295。 |
| 14 | `criminal-law-2020-a105-p1-root-297` | corrected | penalty / 未标明 / 以造谣、诽谤或者其他方式煽动颠覆国家政权、推翻社会主义制度 / general | high | 第105条第二款煽动颠覆国家政权、推翻社会主义制度为一般主体犯罪；国家是法益，不是主体。 |
| 15 | `criminal-law-2020-a105-p1-root-298` | corrected | penalty / 首要分子或者罪行重大的人 / 以造谣、诽谤或者其他方式煽动颠覆国家政权、推翻社会主义制度 / general | high | 第105条第二款末句为首要分子或者罪行重大者的加重档，应继承root-297并恢复主体。 |
| 16 | `criminal-law-2020-a106-p0-root-299` | corrected | procedure / 未标明 / 与境外机构、组织、个人相勾结实施本章第一百零三条、第一百零四条、第一百零五条规定之罪 / general | high | 第106条是勾结境外主体实施第103至105条犯罪的转致从重规则；actor不应为机构，继承范围应覆盖第103至105条全部14个刑档/行为实例。 |
| 17 | `criminal-law-2020-a107-p0-root-300` | corrected | penalty / 直接责任人员 / 资助实施本章第一百零二条、第一百零三条、第一百零四条、第一百零五条规定之罪 / general | high | 第107条处罚的是直接责任人员，境内外机构、组织或者个人是资助行为语境；actor改为直接责任人员，动作去掉条号和刑罚。 |
| 18 | `criminal-law-2020-a107-p0-root-301` | corrected | penalty / 直接责任人员 / 资助实施本章第一百零二条、第一百零三条、第一百零四条、第一百零五条规定之罪 / general | high | 第107条加重档主体仍为直接责任人员，应继承root-300并补情节严重条件；原actor=机构错误。 |
| 19 | `criminal-law-2020-a108-p0-root-302` | corrected | penalty / 未标明 / 投敌叛变 / general | high | 第108条投敌叛变为一般主体犯罪，配置刑罚应为penalty，不是other；动作仅保留投敌叛变。 |
| 20 | `criminal-law-2020-a108-p0-root-303` | corrected | penalty / 未标明 / 投敌叛变 / general | high | 第108条加重档包含情节严重或者带领特定人员投敌叛变的择一条件；actor恢复未标明，继承root-302。 |
| 21 | `criminal-law-2020-a109-p0-root-304` | corrected | penalty / 国家机关工作人员 / 在履行公务期间擅离岗位叛逃境外或者在境外叛逃 / general | high | 第109条主体明确为国家机关工作人员，履行公务期间擅离岗位并叛逃是构成行为；stage为抽象犯罪规范general，不是execution。 |
| 22 | `criminal-law-2020-a109-p0-root-305` | corrected | penalty / 国家机关工作人员 / 在履行公务期间擅离岗位叛逃境外或者在境外叛逃 / general | high | 第109条情节严重档应继承root-304，补情节严重条件并保留五年以上十年以下边界。 |
| 23 | `criminal-law-2020-a109-p1-root-306` | corrected | procedure / 掌握国家秘密的国家工作人员 / 叛逃境外或者在境外叛逃 / general | high | 第109条第二款主体是掌握国家秘密的国家工作人员，不当然继承第一款履行公务、擅离岗位条件；改为转致从重procedure并继承两款刑罚。 |
| 24 | `criminal-law-2020-a110-p0-root-307` | corrected | penalty / 未标明 / 实施间谍行为危害国家安全 / general | high | 第110条主干应为penalty/未标明；间谍组织、敌人不是犯罪主体。两项间谍行为已合并为完整择一条件，引文扩展至第110条全文。 |
| 25 | `criminal-law-2020-a110-p0-root-308` | corrected | penalty / 未标明 / 实施间谍行为危害国家安全 / general | high | 第110条情节较轻档继承root-307，保留两项间谍行为择一条件和危害国家安全要件；引文同步扩展至枚举结束。 |
| 26 | `criminal-law-2020-a110-p1-一-309` | rejected | 拒绝独立实例；并入主规则条件 | high | 第110条间谍行为枚举项，无独立刑罚；已并入root-307、root-308的完整择一条件，两条主规则引文均扩展至第110条全文。 |
| 27 | `criminal-law-2020-a110-p2-二-310` | rejected | 拒绝独立实例；并入主规则条件 | high | 第110条间谍行为枚举项，无独立刑罚；已并入root-307、root-308的完整择一条件，两条主规则引文均扩展至第110条全文。 |
| 28 | `criminal-law-2020-a111-p0-root-311` | corrected | penalty / 未标明 / 为境外的机构、组织、人员窃取、刺探、收买、非法提供国家秘密或者情报 / general | high | 第111条为一般主体犯罪，境外机构、组织、人员是行为对象；actor改为未标明，动作与刑罚分离。 |
| 29 | `criminal-law-2020-a111-p0-root-312` | corrected | penalty / 未标明 / 为境外的机构、组织、人员窃取、刺探、收买、非法提供国家秘密或者情报 / general | high | 第111条情节特别严重档应继承root-311，原actor=机构错误，时间范围应保留十年以上有期徒刑。 |
| 30 | `criminal-law-2020-a111-p0-root-313` | corrected | penalty / 未标明 / 为境外的机构、组织、人员窃取、刺探、收买、非法提供国家秘密或者情报 / general | high | 第111条情节较轻档应继承root-311，原actor=机构错误；非监禁刑留在consequence，time_scope仅记五年以下有期徒刑。 |
| 31 | `criminal-law-2020-a112-p0-root-314` | corrected | penalty / 未标明 / 战时供给敌人武器装备、军用物资资敌 / general | high | 第112条战时资敌为一般主体犯罪，敌人是行为对象；改为penalty/未标明并保留战时条件。 |
| 32 | `criminal-law-2020-a112-p0-root-315` | corrected | penalty / 未标明 / 战时供给敌人武器装备、军用物资资敌 / general | high | 第112条情节较轻档应继承root-314，原继承正确但模态、动作和刑期边界需修正。 |
| 33 | `criminal-law-2020-a113-p0-root-316` | corrected | penalty / 未标明 / 实施本章上述危害国家安全罪行 / general | high | 第113条死刑规则是刑罚裁量规范，不是许可；主体为未标明的本章犯罪人。四项排除条文应进入exceptions，不得留在正向条件中。 |
| 34 | `criminal-law-2020-a113-p1-root-317` | corrected | penalty / 未标明 / 犯本章之罪 / general | high | 第113条没收财产是本章犯罪的可选附加刑，不是许可或刑罚执行行为；改为penalty/未标明、stage=general。 |
| 35 | `criminal-law-2020-a114-p0-root-318` | corrected | penalty / 未标明 / 放火、决水、爆炸以及投放毒害性、放射性、传染病病原体等物质或者以其他危险方法危害公共安全 / general | high | 第114条是危险方法危害公共安全尚未造成严重后果的刑罚规范；actor未标明，动作与刑罚分离，条件保留尚未造成严重后果。 |
| 36 | `criminal-law-2020-a115-p0-root-319` | corrected | penalty / 未标明 / 放火、决水、爆炸以及投放毒害性、放射性、传染病病原体等物质或者以其他危险方法致人重伤、死亡或者使公私财产遭受重大损失 / general | high | 第115条第一款是造成重伤、死亡或重大财产损失的刑罚规范；无期、死刑保留在consequence，time_scope仅记十年以上有期徒刑。 |
| 37 | `criminal-law-2020-a115-p1-root-320` | corrected | penalty / 未标明 / 过失犯前款罪 / general | high | 第115条第二款过失犯前款罪为独立刑罚档，继承root-319并保留过失条件。 |
| 38 | `criminal-law-2020-a115-p1-root-321` | corrected | penalty / 未标明 / 过失犯前款罪 / general | high | 第115条第二款过失情节较轻档继承root-320，不得只保留整句复述。 |
| 39 | `criminal-law-2020-a116-p0-root-322` | corrected | penalty / 未标明 / 破坏火车、汽车、电车、船只、航空器足以使其发生倾覆、毁坏危险 / general | high | 第116条破坏交通工具的具体危险犯；actor未标明，动作完整，尚未造成严重后果为条件。 |
| 40 | `criminal-law-2020-a117-p0-root-323` | corrected | penalty / 未标明 / 破坏轨道、桥梁、隧道、公路、机场、航道、灯塔、标志或者进行其他破坏活动足以使火车、汽车、电车、船只、航空器发生倾覆、毁坏危险 / general | high | 第117条破坏交通设施的具体危险犯；actor未标明，动作完整，尚未造成严重后果为条件。 |
| 41 | `criminal-law-2020-a118-p0-root-324` | corrected | penalty / 未标明 / 破坏电力、燃气或者其他易燃易爆设备危害公共安全 / general | high | 第118条破坏电力、燃气等设备危害公共安全的具体危险犯；actor未标明，尚未造成严重后果为条件。 |
| 42 | `criminal-law-2020-a119-p0-root-325` | corrected | penalty / 未标明 / 破坏交通工具、交通设施、电力设备、燃气设备、易燃易爆设备 / general | high | 第119条第一款为造成严重后果的实害犯刑罚；actor未标明，非时间刑保留在consequence。 |
| 43 | `criminal-law-2020-a119-p1-root-326` | corrected | penalty / 未标明 / 过失犯前款罪 / general | high | 第119条第二款过失犯前款罪，应继承root-325并保留过失条件。 |
| 44 | `criminal-law-2020-a119-p1-root-327` | corrected | penalty / 未标明 / 过失犯前款罪 / general | high | 第119条第二款过失情节较轻档应继承root-326，补过失与情节较轻条件。 |
| 45 | `criminal-law-2020-a120-p0-root-328` | corrected | penalty / 恐怖活动组织的组织者、领导者 / 组织、领导恐怖活动组织 / general | high | 第120条组织、领导恐怖活动组织配置刑罚并附没收财产；actor应为组织者、领导者，stage=general而非execution。 |
| 46 | `criminal-law-2020-a120-p0-root-329` | corrected | penalty / 积极参加者 / 参加恐怖活动组织 / general | high | 第120条积极参加档主体为积极参加者，动作是参加恐怖活动组织；继承root-328并保留并处罚金。 |
| 47 | `criminal-law-2020-a120-p0-root-330` | corrected | penalty / 其他参加者 / 参加恐怖活动组织 / general | high | 第120条其他参加档的可以并处罚金是刑罚选择，不是permission；actor为其他参加者，继承root-328。 |
| 48 | `criminal-law-2020-a120-p1-root-331` | corrected | procedure / 未标明 / 犯前款罪并实施杀人、爆炸、绑架等犯罪 / general | high | 第120条第二款是数罪并罚转致规则，不是前款罪本身；继承前款三档，actor未标明，stage=general。 |
| 49 | `criminal-law-2020-a120之一-p0-root-332` | corrected | penalty / 未标明 / 资助恐怖活动组织、实施恐怖活动的个人或者资助恐怖活动培训 / general | high | 第120条之一资助恐怖活动组织、个人或培训为刑罚规范；actor未标明，不是组织，动作与刑罚分离。 |
| 50 | `criminal-law-2020-a120之一-p0-root-333` | corrected | penalty / 未标明 / 资助恐怖活动组织、实施恐怖活动的个人或者资助恐怖活动培训 / general | high | 第120条之一情节严重档应继承root-332，actor未标明，时间范围保留五年以上有期徒刑。 |
| 51 | `criminal-law-2020-a120之一-p1-root-334` | corrected | procedure / 未标明 / 为恐怖活动组织、实施恐怖活动或者恐怖活动培训招募、运送人员 / general | high | 第120条之一第二款招募、运送人员是转致处罚规则；继承前款两档，actor未标明。 |
| 52 | `criminal-law-2020-a120之一-p2-root-335` | corrected | procedure / 单位 / 单位犯前两款罪 / general | high | 第120条之一第三款是单位犯罪的责任分配规则；actor=单位，直接责任人员后果完整保留，继承前两款全部实例。 |
| 53 | `criminal-law-2020-a120之二-p0-root-336` | corrected | penalty / 未标明 / 实施恐怖活动准备行为 / general | high | 第120条之二主干是恐怖活动准备行为的刑罚规范；四项枚举已合并为完整择一条件，引文扩展至四项枚举结束。 |
| 54 | `criminal-law-2020-a120之二-p0-root-337` | corrected | penalty / 未标明 / 实施恐怖活动准备行为 / general | high | 第120条之二情节严重档继承root-336，保留四项择一条件并扩展引文；原actor、动作和conditions均需修正。 |
| 55 | `criminal-law-2020-a120之二-p1-一-338` | rejected | 拒绝独立实例；并入主规则条件 | high | 第120条之二准备行为枚举项，无独立刑罚；已并入root-336、root-337的完整择一条件，两条主规则引文均扩展至四项枚举结束。 |
| 56 | `criminal-law-2020-a120之二-p2-二-339` | rejected | 拒绝独立实例；并入主规则条件 | high | 第120条之二准备行为枚举项，无独立刑罚；已并入root-336、root-337的完整择一条件，两条主规则引文均扩展至四项枚举结束。 |
| 57 | `criminal-law-2020-a120之二-p3-三-340` | rejected | 拒绝独立实例；并入主规则条件 | high | 第120条之二准备行为枚举项，无独立刑罚；已并入root-336、root-337的完整择一条件，两条主规则引文均扩展至四项枚举结束。 |
| 58 | `criminal-law-2020-a120之二-p4-四-341` | rejected | 拒绝独立实例；并入主规则条件 | high | 第120条之二准备行为枚举项，无独立刑罚；已并入root-336、root-337的完整择一条件，两条主规则引文均扩展至四项枚举结束。 |
| 59 | `criminal-law-2020-a120之二-p5-root-342` | corrected | procedure / 未标明 / 实施前款行为同时构成其他犯罪 / general | high | 第120条之二末款是法条竞合转致规则；actor未标明，继承前款两档，stage=general。 |
| 60 | `criminal-law-2020-a120之三-p0-root-343` | corrected | penalty / 未标明 / 以制作、散发宣扬恐怖主义、极端主义的图书、音频视频资料或者其他物品或者通过讲授、发布信息等方式宣扬恐怖主义、极端主义或者煽动实施恐怖活动 / general | high | 第120条之三宣扬、煽动恐怖活动为刑罚规范；actor未标明，动作保留制作散发、讲授发布、煽动三类择一行为。 |
| 61 | `criminal-law-2020-a120之三-p0-root-344` | corrected | penalty / 未标明 / 以制作、散发宣扬恐怖主义、极端主义的图书、音频视频资料或者其他物品或者通过讲授、发布信息等方式宣扬恐怖主义、极端主义或者煽动实施恐怖活动 / general | high | 第120条之三情节严重档应继承root-343，原penalty/execution中的动作和条件仍不完整。 |
| 62 | `criminal-law-2020-a120之四-p0-root-345` | corrected | penalty / 未标明 / 利用极端主义煽动、胁迫群众破坏国家法律确立的婚姻、司法、教育、社会管理等制度 / general | high | 第120条之四利用极端主义破坏法定制度为一般主体犯罪；国家法律确立的制度是行为对象，不是主体。 |
| 63 | `criminal-law-2020-a120之四-p0-root-346` | corrected | penalty / 未标明 / 利用极端主义煽动、胁迫群众破坏国家法律确立的婚姻、司法、教育、社会管理等制度 / general | high | 第120条之四情节严重档应继承root-345，actor未标明，时间范围保留三年以上七年以下。 |
| 64 | `criminal-law-2020-a120之四-p0-root-347` | corrected | penalty / 未标明 / 利用极端主义煽动、胁迫群众破坏国家法律确立的婚姻、司法、教育、社会管理等制度 / general | high | 第120条之四情节特别严重档直接继承基础规范root-345，避免把情节严重误作必然累积要件。 |
| 65 | `criminal-law-2020-a120之五-p0-root-348` | corrected | penalty / 未标明 / 以暴力、胁迫等方式强制他人在公共场所穿着、佩戴宣扬恐怖主义、极端主义服饰、标志 / general | high | 第120条之五强制他人穿着、佩戴宣扬恐怖主义、极端主义服饰、标志为刑罚规范；actor未标明，stage=general。 |
| 66 | `criminal-law-2020-a120之六-p0-root-349` | corrected | penalty / 未标明 / 非法持有宣扬恐怖主义、极端主义的图书、音频视频资料或者其他物品 / general | high | 第120条之六非法持有型犯罪须同时满足明知和情节严重；actor未标明，并处或者单处罚金留在consequence。 |
| 67 | `criminal-law-2020-a121-p0-root-350` | corrected | penalty / 未标明 / 以暴力、胁迫或者其他方法劫持航空器 / general | high | 第121条劫持航空器为一般主体犯罪，配置刑罚应为penalty；动作与刑罚分离。 |
| 68 | `criminal-law-2020-a121-p0-root-351` | corrected | penalty / 未标明 / 以暴力、胁迫或者其他方法劫持航空器 / general | high | 第121条致人重伤、死亡或航空器严重破坏档继承root-350，consequence为死刑，time_scope置空。 |
| 69 | `criminal-law-2020-a122-p0-root-352` | corrected | penalty / 未标明 / 以暴力、胁迫或者其他方法劫持船只、汽车 / general | high | 第122条劫持船只、汽车为一般主体犯罪，配置刑罚应为penalty；动作与刑罚分离。 |
| 70 | `criminal-law-2020-a122-p0-root-353` | corrected | penalty / 未标明 / 以暴力、胁迫或者其他方法劫持船只、汽车 / general | high | 第122条造成严重后果档应继承root-352，actor未标明，刑期保留十年以上有期徒刑。 |
| 71 | `criminal-law-2020-a123-p0-root-354` | corrected | penalty / 未标明 / 对飞行中的航空器上的人员使用暴力危及飞行安全 / general | high | 第123条暴力危及飞行安全罪的人员是受害对象，不是犯罪主体；actor改为未标明，条件保留尚未造成严重后果。 |
| 72 | `criminal-law-2020-a123-p0-root-355` | corrected | penalty / 未标明 / 对飞行中的航空器上的人员使用暴力危及飞行安全 / general | high | 第123条造成严重后果档应继承root-354，原缺失继承且actor=人员错误。 |
| 73 | `criminal-law-2020-a124-p0-root-356` | corrected | penalty / 未标明 / 破坏广播电视设施、公用电信设施危害公共安全 / general | high | 第124条破坏广播电视设施、公用电信设施危害公共安全为刑罚规范；actor未标明，动作与刑罚分离。 |
| 74 | `criminal-law-2020-a124-p0-root-357` | corrected | penalty / 未标明 / 破坏广播电视设施、公用电信设施危害公共安全 / general | high | 第124条造成严重后果档应继承root-356，actor未标明，时间范围保留七年以上有期徒刑。 |
| 75 | `criminal-law-2020-a124-p1-root-358` | corrected | penalty / 未标明 / 过失犯前款罪 / general | high | 第124条第二款过失犯前款罪，应覆盖前款基本档与加重档root-356、root-357，而非仅继承加重档。 |
| 76 | `criminal-law-2020-a124-p1-root-359` | corrected | penalty / 未标明 / 过失犯前款罪 / general | high | 第124条第二款过失情节较轻档应继承root-358，并保留过失与情节较轻条件。 |
| 77 | `criminal-law-2020-a125-p0-root-360` | corrected | penalty / 未标明 / 非法制造、买卖、运输、邮寄、储存枪支、弹药、爆炸物 / general | high | 第125条非法制造、买卖、运输、邮寄、储存枪支、弹药、爆炸物为刑罚规范；actor未标明，动作去掉条号。 |
| 78 | `criminal-law-2020-a125-p0-root-361` | corrected | penalty / 未标明 / 非法制造、买卖、运输、邮寄、储存枪支、弹药、爆炸物 / general | high | 第125条情节严重档应继承root-360，actor未标明，无期和死刑留在consequence。 |
| 79 | `criminal-law-2020-a125-p1-root-362` | corrected | procedure / 未标明 / 非法制造、买卖、运输、储存毒害性、放射性、传染病病原体等物质危害公共安全 / general | high | 第125条第二款是危险物质危害公共安全行为的转致处罚规则；继承前款两档，actor未标明。 |
| 80 | `criminal-law-2020-a125-p2-root-363` | corrected | procedure / 单位 / 单位犯前两款罪 / general | high | 第125条第三款是单位犯罪责任分配规则；actor=单位，继承前两款，直接责任人员处罚完整保留。 |
| 81 | `criminal-law-2020-a126-p0-root-364` | corrected | penalty / 依法被指定、确定的枪支制造企业、销售企业 / 违反枪支管理规定实施枪支制造、销售违法行为 / general | high | 第126条主体是依法被指定、确定的枪支制造企业、销售企业；三项违法枚举已合并为完整择一条件，引文扩展至枚举结束，单位与直接责任人员双罚完整保留。 |
| 82 | `criminal-law-2020-a126-p0-root-365` | corrected | penalty / 依法被指定、确定的枪支制造企业、销售企业 / 违反枪支管理规定实施枪支制造、销售违法行为 / general | high | 第126条情节严重档继承root-364，保留完整三项择一条件并扩展引文；原仅下列条件遗失主体和枚举。 |
| 83 | `criminal-law-2020-a126-p0-root-366` | corrected | penalty / 依法被指定、确定的枪支制造企业、销售企业 / 违反枪支管理规定实施枪支制造、销售违法行为 / general | high | 第126条情节特别严重档直接继承root-364，保留完整三项择一条件并扩展引文；避免把情节严重作为必然累积要件。 |
| 84 | `criminal-law-2020-a126-p1-一-367` | rejected | 拒绝独立实例；并入主规则条件 | high | 第126条违法行为枚举项，无独立刑罚；已并入root-364、root-365、root-366的完整择一条件，三条主规则引文均扩展至三项枚举结束。 |
| 85 | `criminal-law-2020-a126-p2-二-368` | rejected | 拒绝独立实例；并入主规则条件 | high | 第126条违法行为枚举项，无独立刑罚；已并入root-364、root-365、root-366的完整择一条件，三条主规则引文均扩展至三项枚举结束。 |
| 86 | `criminal-law-2020-a126-p3-三-369` | rejected | 拒绝独立实例；并入主规则条件 | high | 第126条违法行为枚举项，无独立刑罚；已并入root-364、root-365、root-366的完整择一条件，三条主规则引文均扩展至三项枚举结束。 |
| 87 | `criminal-law-2020-a127-p0-root-370` | corrected | penalty / 未标明 / 盗窃、抢夺枪支、弹药、爆炸物或者盗窃、抢夺毒害性、放射性、传染病病原体等物质 / general | high | 第127条第一款为一般主体犯罪；危害公共安全要件仅约束盗窃、抢夺危险物质分支，不应误扩至枪支、弹药、爆炸物分支。 |
| 88 | `criminal-law-2020-a127-p0-root-371` | corrected | penalty / 未标明 / 盗窃、抢夺枪支、弹药、爆炸物或者盗窃、抢夺毒害性、放射性、传染病病原体等物质 / general | high | 第127条第一款情节严重档继承root-370，保留分支限定的危害公共安全条件。 |
| 89 | `criminal-law-2020-a127-p1-root-372` | corrected | penalty / 未标明 / 抢劫枪支、弹药、爆炸物抢劫毒害性、放射性、传染病病原体等物质或者盗窃、抢夺国家机关、军警人员、民兵的枪支、弹药、爆炸物 / general | high | 第127条第二款是独立加重犯罪，不是第127条第一款的简单加重档；actor未标明，国家机关等是枪支归属语境，不是主体。 |
| 90 | `criminal-law-2020-a128-p0-root-373` | corrected | penalty / 未标明 / 违反枪支管理规定非法持有、私藏枪支、弹药 / general | high | 第128条非法持有、私藏枪支、弹药为一般主体刑罚规范；actor未标明，动作与刑罚分离。 |
| 91 | `criminal-law-2020-a128-p0-root-374` | corrected | penalty / 未标明 / 违反枪支管理规定非法持有、私藏枪支、弹药 / general | high | 第128条情节严重档应继承root-373，actor未标明，时间范围保留三年以上七年以下。 |
| 92 | `criminal-law-2020-a128-p1-root-375` | corrected | procedure / 依法配备公务用枪的人员 / 非法出租、出借枪支 / general | high | 第128条第二款主体明确为依法配备公务用枪的人员；转致前款两档处罚，actor不能泛为人员。 |
| 93 | `criminal-law-2020-a128-p2-root-376` | corrected | procedure / 依法配置枪支的人员 / 非法出租、出借枪支造成严重后果 / general | high | 第128条第三款主体明确为依法配置枪支的人员，并以致严重后果为条件；转致第一款两档处罚。 |
| 94 | `criminal-law-2020-a128-p3-root-377` | corrected | procedure / 单位 / 单位犯第二款、第三款罪 / general | high | 第128条第四款是单位犯罪责任分配规则；actor=单位，继承第二、三款，直接责任人员处罚完整保留。 |
| 95 | `criminal-law-2020-a129-p0-root-378` | corrected | penalty / 依法配备公务用枪的人员 / 丢失枪支不及时报告 / general | high | 第129条主体明确为依法配备公务用枪的人员；丢失枪支不及时报告并造成严重后果为构成要件，actor不应泛为人员。 |
| 96 | `criminal-law-2020-a130-p0-root-379` | corrected | penalty / 未标明 / 非法携带枪支、弹药、管制刀具或者爆炸性、易燃性、放射性、毒害性、腐蚀性物品进入公共场所或者公共交通工具 / general | high | 第130条非法携带禁带物品进入公共场所或公共交通工具为一般主体犯罪；危及公共安全与情节严重均为条件。 |
| 97 | `criminal-law-2020-a131-p0-root-380` | corrected | penalty / 航空人员 / 违反规章制度致使发生重大飞行事故 / general | high | 第131条主体明确为航空人员；违反规章制度致使重大飞行事故并造成严重后果，动作与条件分别建模。 |
| 98 | `criminal-law-2020-a131-p0-root-381` | corrected | penalty / 航空人员 / 违反规章制度致使发生重大飞行事故 / general | high | 第131条飞机坠毁或人员死亡档应继承root-380，主体仍为航空人员，原缺失继承。 |
| 99 | `criminal-law-2020-a132-p0-root-382` | corrected | penalty / 铁路职工 / 违反规章制度致使发生铁路运营安全事故 / general | high | 第132条主体明确为铁路职工，不是未标明；违反规章制度致使铁路运营安全事故并造成严重后果。 |
| 100 | `criminal-law-2020-a132-p0-root-383` | corrected | penalty / 铁路职工 / 违反规章制度致使发生铁路运营安全事故 / general | high | 第132条特别严重后果档应继承root-382，主体仍为铁路职工，原缺失继承且actor错误。 |

## 八、校验与限制

- JSONL共100行；norm_id 100/100唯一且与输入顺序完全一致；无遗漏、无重复。
- 每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 91个corrected均提供完整template与applicability；9个rejected的修正字段均为null。所有非空继承目标均存在于inventory，且无自引用。
- 7个非空corrected_quote均为normalized对应条文的连续原文；其余引文无需修正。100条table均为空且正确。
- 本复核只覆盖分配的100个实例，不推断全库错误率；stage细分、枚举合并和转致模态属于工程建模选择。

官方来源：[国家法律法规数据库《中华人民共和国刑法》](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92)。