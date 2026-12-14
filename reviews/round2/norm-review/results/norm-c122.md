# norm-c122 规范实例逐条复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c122.jsonl](<reviews/round2/norm-review/slices-compact/norm-c122.jsonl>) 全部 **100** 个实例，norm_id 为 `criminal-law-2020-a224-p0-root-784` 至 `criminal-law-2020-a241-p3-root-883`，覆盖《中华人民共和国刑法》第224—241条的本片范围（含第224条之一、第234条之一、第236条之一）。
- 原文依据：[criminal-law-2020.json](<data/normalized/criminal-law-2020.json#L3392-L3672>)。normalized 元数据载明发布日2020-12-26、施行日2021-03-01、有效状态；官方链接取自该文件 `source.detail_url`。
- 库存核对：100个 norm_id 均存在于 [inventory_v2.json](<data/semantic/inventory_v2.json>)；100/100 引文、span 与 normalized 连续原文逐字一致。切片与 inventory 的 template、actor、action、stage、conditions、time_scope、inherited_from、table 一致；3条 `exceptions` 在 compact 切片中由对象摊平为字符串，语义相同。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 不直接涉及本片，但本片重复出现其揭示的“对象/法益作主体、动作残片、条件污染、模态误判、错误继承”失败模式。
- 碎片差异：专家报告统计 `criminal-law-2020` 有27个第452条附件碎片；当前 inventory_v2 中该文档 `skipped_fragments=[]`。本片100条均为 `region=main`、`table={}`，不涉及附件或表格重建。
- 第241条第四、五款（norm_id 884—886）不在本片分配范围，未擅自增补行；本片100条全覆盖指分配区间784—883。只写本目录结果文件，未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。

## 二、判定口径

1. **模态**：直接配置刑罚（含“以强奸论，从重处罚”“从重处罚”）为 `penalty`；纯转致、法条竞合、数罪并罚和单位责任分配为 `procedure`；定义保留 `definition`。
2. **主体**：只填犯罪人或受处罚单位。国家、法律、机构、公司、对方当事人、被绑架人等是法益、对象或语境时不作主体；条文明示的组织者、领导者、中介组织人员、特殊职责人员、国家机关工作人员、单位予以恢复。
3. **动作与后果**：action_key 去除条号、项号、刑罚和整句复述；完整刑罚、并处罚金/没收财产、转致处罚写入 consequence。分则抽象犯罪与刑罚配置的 stage 统一为 `general`。
4. **条件与继承**：目的、身份、情节、结果、数额、手段、枚举择一等进入 conditions；加重档直接继承基础档，避免把其他加重档当作必然累积要件。显式且可解析的跨条引用写入 inherited_from；开放引用“本法有关规定”不擅自穷举。
5. **时间**：time_scope 只记录自由刑边界并保留“以上/以下”；无期、死刑、罚金、没收财产等不虚构成数字刑期，完整刑罚仍留在 consequence。
6. **枚举与重复**：无独立刑罚的枚举项拒绝为独立规范，并入主规则条件并扩展主规则引文；第230条同span重复分支合并，拒绝重复实例。定义不并入枚举。

## 三、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 64 | 64% |
| rejected | 36 | 36% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 99 |
| medium | 1 |
| low | 0 |

| 字段 | 修正数（仅64个corrected） |
|---|---:|
| modality | 41 |
| actor_role | 20 |
| action_key | 64 |
| consequence | 63 |
| stage | 20 |
| priority | 3 |
| conditions | 64 |
| exceptions | 3 |
| time_scope | 44 |
| inherited_from | 30 |
| quote | 12 |

纠正后模态分布：penalty **48**，procedure **15**，definition **1**。原引文100/100准确；12条因合并枚举而扩展 corrected_quote，其余为null。

## 四、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 拒绝并合并合同诈骗枚举 | `a224-p1-一-787` 至 `a224-p5-五-791` | 并入 `a224-p0-root-784/785/786`；三档引文扩展至五项枚举结束 |
| 拒绝并合并非法经营枚举 | `a225-p1-一-796` 至 `a225-p4-四-799` | 并入 `a225-p0-root-794/795`；两档引文扩展至四项枚举结束 |
| 拒绝并合并强迫交易枚举 | `a226-p1-一-802` 至 `a226-p5-五-806` | 并入 `a226-p0-root-800/801`；两档引文扩展至五项枚举结束 |
| 拒绝并合并中介组织特别严重情形 | `a229-p1-一-814` 至 `a229-p3-三-816` | 并入 `a229-p0-root-813`；引文扩展至三项枚举结束 |
| 拒绝同span重复分支 | `a230-p0-root-820` | 出口商品分支并入 `a230-p0-root-819`，避免同条同刑重复 |
| 拒绝并合并强奸加重情形 | `a236-p3-一-840` 至 `a236-p8-六-845` | 并入 `a236-p2-root-839`；引文扩展至六项枚举结束 |
| 拒绝并合并猥亵儿童加重情形 | `a237-p3-一-853` 至 `a237-p6-四-856` | 并入 `a237-p2-root-852`；引文扩展至四项枚举结束 |
| 拒绝并合并拐卖加重情形 | `a240-p1-一-871` 至 `a240-p8-八-878` | 并入 `a240-p0-root-869/870`；两档引文扩展至八项枚举结束 |
| 保留独立刑档 | 第224—240条各基础/加重/特别严重档 | 不同数额、情节、结果对应不同刑罚，保留为独立规范并重建继承 |
| 保留转致/竞合/从重规则 | 第229条第二款、第233—235条例外、第234条之一第二/三款、第236条之一第二款、第238条后三款、第239条第三款、第241条第二至四款 | 作为procedure或带priority的penalty保留，避免丢失竞合、数罪并罚、从重或转致效果 |

## 五、主要工程修复清单

1. **P0 模态**：64个保留实例均需重分类或补全；直接刑罚由 other/duty/procedure 等改为 penalty，纯转致/竞合/单位分配统一为 procedure，定义保留 definition。
2. **P0 主体**：清除国家、法律、机构、公司、当事人、组织、人员等泛词以及行为对象/法益替代主体；恢复组织者、领导者、中介组织人员、特殊职责人员、国家机关工作人员、单位等。
3. **P0 动作**：删除条号、项号、刑罚拼接和整句复述；加重档恢复基础犯罪行为，避免“情节严重/处…”成为动作。
4. **P0 条件与例外**：把目的、身份、情节、结果、数额、手段和枚举写入条件；第233、234、235条“本法另有规定”写入 exceptions，适用全条相关档。
5. **P1 继承**：修正第227条第二款、第237条第三款等错误跨罪继承；第231条继承第221—230条23个保留实例；第238条后三款、第239条第三款、第241条数罪并罚款按实际引用范围重建。
6. **P1 时间与后果**：纠正“十年/三年|十年”等失真表达；自由刑保留开闭边界，无期、死刑、罚金、没收财产完整保留在 consequence。
7. **P1 引文**：12条主规则扩展引文以覆盖合并枚举；其余引文准确。所有扩展引文均通过 normalized 连续子串校验。
8. **P2 阶段**：分则抽象犯罪与刑罚配置统一 general；不因出现销售、出口、猥亵、拐卖等词误标 execution。

## 六、需仲裁/建模口径清单（无 needs_legal_review）

| # | 争点 | 本轮处理 | 备选 | 涉及实例 |
|---:|---|---|---|---|
| 1 | 无独立刑罚的枚举项是否成例 | 拒绝36个枚举/重复实例并并入主规则 | 保留为继承主规则的完整 conditional penalty | 787—791、796—799、802—806、814—816、820、840—845、853—856、871—878 |
| 2 | “以强奸论，从重处罚”的模态 | penalty + priority=aggravated | procedure + 转致第236条 | `a236-p1-root-838` |
| 3 | time_scope 是否承载非自由刑 | 仅记录自由刑边界，完整刑罚放 consequence | 并列记录无期、死刑、罚金等 | 全部corrected |
| 4 | stage 是否区分定罪与刑罚执行 | 抽象分则规范统一 general | 为刑罚交付执行单设 execution 子阶段 | 原execution的792—793、819—820、831—834、847、864—867、869—879等 |
| 5 | 第240条八项情形对死刑档的范围 | 作为root-870可适用择一背景，另需情节特别严重；confidence=medium | 仅attach到root-869，root-870只保留情节特别严重 | `a240-p0-root-870`及871—878 |
| 6 | 显式跨条引用的inherited_from | 可解析引用写入保留实例id；开放引用不穷举 | 仅维护同条继承，跨条引用只保留在consequence | 821、833—834、848、861、867、881—883 |

以上均为工程表示或明确标注的范围建模口径；除第240条死刑档范围标为medium外，实体法含义可由条文确定，因此没有 `needs_legal_review`。

## 七、逐条裁决索引

完整 corrected_template、corrected_applicability、corrected_quote、继承、证据与官方链接见 [norm-c122.jsonl](<reviews/round2/norm-review/results/norm-c122.jsonl>)。

| # | norm_id | verdict | 纠正后模态/主体/动作/阶段 | confidence | 证据与理由 |
|---:|---|---|---|---:|---|
| 1 | `criminal-law-2020-a224-p0-root-784` | corrected | penalty / 未标明 / 在签订履行合同过程中骗取对方当事人财物 / general | high | 合同诈骗罪基础刑档；对方当事人是诈骗对象而非犯罪主体，原other/当事人及整句动作键错误；五项枚举已并入条件并扩展引文。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[0:317]。 |
| 2 | `criminal-law-2020-a224-p0-root-785` | corrected | penalty / 未标明 / 在签订履行合同过程中骗取对方当事人财物 / general | high | 数额巨大或其他严重情节档直接继承基础档，不串行继承；完整保留共同要件与五项择一条件。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[0:317]。 |
| 3 | `criminal-law-2020-a224-p0-root-786` | corrected | penalty / 未标明 / 在签订履行合同过程中骗取对方当事人财物 / general | high | 数额特别巨大或其他特别严重情节档直接继承基础档；无期徒刑与没收财产留在consequence，time_scope仅记十年以上有期徒刑。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[0:317]。 |
| 4 | `criminal-law-2020-a224-p1-一-787` | rejected | 拒绝独立实例；并入主规则 | high | 第224条合同诈骗行为枚举项，无独立刑罚；并入root-784、root-785、root-786的完整择一条件，三档引文均扩展至五项枚举结束。 |
| 5 | `criminal-law-2020-a224-p2-二-788` | rejected | 拒绝独立实例；并入主规则 | high | 第224条合同诈骗行为枚举项，无独立刑罚；并入root-784、root-785、root-786的完整择一条件，三档引文均扩展至五项枚举结束。 |
| 6 | `criminal-law-2020-a224-p3-三-789` | rejected | 拒绝独立实例；并入主规则 | high | 第224条合同诈骗行为枚举项，无独立刑罚；并入root-784、root-785、root-786的完整择一条件，三档引文均扩展至五项枚举结束。 |
| 7 | `criminal-law-2020-a224-p4-四-790` | rejected | 拒绝独立实例；并入主规则 | high | 第224条合同诈骗行为枚举项，无独立刑罚；并入root-784、root-785、root-786的完整择一条件，三档引文均扩展至五项枚举结束。 |
| 8 | `criminal-law-2020-a224-p5-五-791` | rejected | 拒绝独立实例；并入主规则 | high | 第224条合同诈骗行为枚举项，无独立刑罚；并入root-784、root-785、root-786的完整择一条件，三档引文均扩展至五项枚举结束。 |
| 9 | `criminal-law-2020-a224之一-p0-root-792` | corrected | penalty / 组织者、领导者 / 组织领导传销活动 / general | high | 组织、领导传销活动是独立刑罚规范，不是程序；主体为组织者、领导者，七项传销构成特征进入条件。 |
| 10 | `criminal-law-2020-a224之一-p0-root-793` | corrected | penalty / 组织者、领导者 / 组织领导传销活动 / general | high | 情节严重档继承基础档，保持相同主体、行为与传销特征；原other及整句动作键错误。 |
| 11 | `criminal-law-2020-a225-p0-root-794` | corrected | penalty / 未标明 / 实施非法经营行为 / general | high | 非法经营罪基础档；国家规定是违反对象/语境，不是主体；四项枚举并入条件并扩展引文。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[0:274]。 |
| 12 | `criminal-law-2020-a225-p0-root-795` | corrected | penalty / 未标明 / 实施非法经营行为 / general | high | 特别严重档继承基础档，保留四项择一条件与罚金/没收财产；国家不是犯罪主体。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[0:274]。 |
| 13 | `criminal-law-2020-a225-p1-一-796` | rejected | 拒绝独立实例；并入主规则 | high | 第225条非法经营行为枚举项，无独立刑罚；并入root-794、root-795的完整择一条件，两档引文均扩展至四项枚举结束。 |
| 14 | `criminal-law-2020-a225-p2-二-797` | rejected | 拒绝独立实例；并入主规则 | high | 第225条非法经营行为枚举项，无独立刑罚；并入root-794、root-795的完整择一条件，两档引文均扩展至四项枚举结束。 |
| 15 | `criminal-law-2020-a225-p3-三-798` | rejected | 拒绝独立实例；并入主规则 | high | 第225条非法经营行为枚举项，无独立刑罚；并入root-794、root-795的完整择一条件，两档引文均扩展至四项枚举结束。 |
| 16 | `criminal-law-2020-a225-p4-四-799` | rejected | 拒绝独立实例；并入主规则 | high | 第225条非法经营行为枚举项，无独立刑罚；并入root-794、root-795的完整择一条件，两档引文均扩展至四项枚举结束。 |
| 17 | `criminal-law-2020-a226-p0-root-800` | corrected | penalty / 未标明 / 实施强迫交易行为 / general | high | 强迫交易罪基础档；暴力、威胁为手段条件，五项行为枚举并入条件并扩展引文。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[0:189]。 |
| 18 | `criminal-law-2020-a226-p0-root-801` | corrected | penalty / 未标明 / 实施强迫交易行为 / general | high | 特别严重档继承基础档，保留五项择一条件；原other、条件和动作均需修正。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[0:189]。 |
| 19 | `criminal-law-2020-a226-p1-一-802` | rejected | 拒绝独立实例；并入主规则 | high | 第226条强迫交易行为枚举项，无独立刑罚；并入root-800、root-801的完整择一条件，两档引文均扩展至五项枚举结束。 |
| 20 | `criminal-law-2020-a226-p2-二-803` | rejected | 拒绝独立实例；并入主规则 | high | 第226条强迫交易行为枚举项，无独立刑罚；并入root-800、root-801的完整择一条件，两档引文均扩展至五项枚举结束。 |
| 21 | `criminal-law-2020-a226-p3-三-804` | rejected | 拒绝独立实例；并入主规则 | high | 第226条强迫交易行为枚举项，无独立刑罚；并入root-800、root-801的完整择一条件，两档引文均扩展至五项枚举结束。 |
| 22 | `criminal-law-2020-a226-p4-四-805` | rejected | 拒绝独立实例；并入主规则 | high | 第226条强迫交易行为枚举项，无独立刑罚；并入root-800、root-801的完整择一条件，两档引文均扩展至五项枚举结束。 |
| 23 | `criminal-law-2020-a226-p5-五-806` | rejected | 拒绝独立实例；并入主规则 | high | 第226条强迫交易行为枚举项，无独立刑罚；并入root-800、root-801的完整择一条件，两档引文均扩展至五项枚举结束。 |
| 24 | `criminal-law-2020-a227-p0-root-807` | corrected | penalty / 未标明 / 伪造或者倒卖伪造的车票船票邮票或者其他有价票证 / general | high | 伪造、倒卖票证犯罪基础档；actor未标明，动作与刑罚分离，数额较大为条件。 |
| 25 | `criminal-law-2020-a227-p0-root-808` | corrected | penalty / 未标明 / 伪造或者倒卖伪造的车票船票邮票或者其他有价票证 / general | high | 数额巨大档继承基础档，时间范围保留二年以上七年以下。 |
| 26 | `criminal-law-2020-a227-p1-root-809` | corrected | penalty / 未标明 / 倒卖车票船票 / general | high | 倒卖车票、船票为独立罪名，不是伪造票证罪加重档；删除错误继承root-808。 |
| 27 | `criminal-law-2020-a228-p0-root-810` | corrected | penalty / 未标明 / 非法转让倒卖土地使用权 / general | high | 非法转让、倒卖土地使用权罪基础档；以牟利为目的、违反土地管理法规、情节严重均为条件，动作与刑罚分离。 |
| 28 | `criminal-law-2020-a228-p0-root-811` | corrected | penalty / 未标明 / 非法转让倒卖土地使用权 / general | high | 特别严重档继承基础档，罚金比例完整保留在consequence。 |
| 29 | `criminal-law-2020-a229-p0-root-812` | corrected | penalty / 承担资产评估、验资、验证、会计、审计、法律服务、保荐、安全评价、环境影响评价、环境监测等职责的中介组织的人员 / 故意提供虚假证明文件 / general | high | 中介组织人员故意提供虚假证明文件罪；法律不是主体，职责清单归入actor，情节严重为条件。 |
| 30 | `criminal-law-2020-a229-p0-root-813` | corrected | penalty / 承担资产评估、验资、验证、会计、审计、法律服务、保荐、安全评价、环境影响评价、环境监测等职责的中介组织的人员 / 故意提供虚假证明文件 / general | high | 三项特别严重情形无独立刑罚，合并为本档择一条件并扩展引文；继承故意犯罪基础档。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[0:284]。 |
| 31 | `criminal-law-2020-a229-p1-一-814` | rejected | 拒绝独立实例；并入主规则 | high | 第229条第一款第二句的三项特别严重情形，无独立刑罚；并入root-813的完整择一条件，引文扩展至三项枚举结束。 |
| 32 | `criminal-law-2020-a229-p2-二-815` | rejected | 拒绝独立实例；并入主规则 | high | 第229条第一款第二句的三项特别严重情形，无独立刑罚；并入root-813的完整择一条件，引文扩展至三项枚举结束。 |
| 33 | `criminal-law-2020-a229-p3-三-816` | rejected | 拒绝独立实例；并入主规则 | high | 第229条第一款第二句的三项特别严重情形，无独立刑罚；并入root-813的完整择一条件，引文扩展至三项枚举结束。 |
| 34 | `criminal-law-2020-a229-p4-root-817` | corrected | procedure / 承担资产评估、验资、验证、会计、审计、法律服务、保荐、安全评价、环境影响评价、环境监测等职责的中介组织的人员 / 有前款行为同时索取他人财物或者非法收受他人财物 / general | high | 索取/收受财物并构成犯罪的竞合规则；中介组织人员是主体，继承前款两档，按处罚较重定罪。 |
| 35 | `criminal-law-2020-a229-p5-root-818` | corrected | penalty / 承担资产评估、验资、验证、会计、审计、法律服务、保荐、安全评价、环境影响评价、环境监测等职责的中介组织的人员 / 出具重大失实的证明文件 / general | high | 第一款人员严重不负责任出具重大失实证明文件是独立过失犯罪；不继承故意犯罪conditions，保留严重不负责任与严重后果。 |
| 36 | `criminal-law-2020-a230-p0-root-819` | corrected | penalty / 未标明 / 将必须经商检机构检验的进口商品未报经检验而擅自销售使用或者将必须经商检机构检验的出口商品未报经检验合格而擅自出口 / general | high | 本条是逃避商品检验的刑罚规范，不是duty；商检机构是检验主体/语境，犯罪主体未标明；进出口两分支合并为完整择一动作。 |
| 37 | `criminal-law-2020-a230-p0-root-820` | rejected | 拒绝独立实例；并入主规则 | high | 与root-819同条、同刑罚、同source span的重复分支实例；出口商品分支已并入root-819的完整择一动作，拒绝重复实例。 |
| 38 | `criminal-law-2020-a231-p0-root-821` | corrected | procedure / 单位 / 单位犯本节第二百二十一条至第二百三十条规定之罪 / general | high | 单位犯罪责任分配规则；主体为单位，直接责任人员处罚保留在consequence；继承第221—230条23个保留实例，不继承被拒绝枚举。 |
| 39 | `criminal-law-2020-a232-p0-root-822` | corrected | penalty / 未标明 / 故意杀人 / general | high | 故意杀人基础刑档；死刑、无期、十年以上有期徒刑完整保留，time_scope仅记十年以上有期徒刑。 |
| 40 | `criminal-law-2020-a232-p0-root-823` | corrected | penalty / 未标明 / 故意杀人 / general | high | 情节较轻档继承基础档，动作与刑罚分离。 |
| 41 | `criminal-law-2020-a233-p0-root-824` | corrected | penalty / 未标明 / 过失致人死亡 / general | high | 过失致人死亡基础档；刑罚与动作分离，时间范围保留开闭边界。 |
| 42 | `criminal-law-2020-a233-p0-root-825` | corrected | penalty / 未标明 / 过失致人死亡 / general | high | 情节较轻档继承基础档，补回过失致人死亡行为。 |
| 43 | `criminal-law-2020-a233-p0-root-826` | corrected | procedure / 未标明 / 适用本法其他规定 / general | high | 本法另有规定属于例外/转致规则，适用于本条两档；原只继承较轻档且conditions重复整句，已清理。 |
| 44 | `criminal-law-2020-a234-p0-root-827` | corrected | penalty / 未标明 / 故意伤害他人身体 / general | high | 故意伤害基础档；动作与刑罚分离，非自由刑完整保留在consequence。 |
| 45 | `criminal-law-2020-a234-p1-root-828` | corrected | penalty / 未标明 / 故意伤害他人身体 / general | high | 重伤档继承基础档，致人重伤为条件。 |
| 46 | `criminal-law-2020-a234-p1-root-829` | corrected | penalty / 未标明 / 故意伤害他人身体 / general | high | 死亡或特别残忍手段重伤致残档直接继承基础档，避免把重伤档当作必然累积要件。 |
| 47 | `criminal-law-2020-a234-p1-root-830` | corrected | procedure / 未标明 / 适用本法其他规定 / general | high | 另有规定例外覆盖本条三档，继承范围补全；conditions与exceptions不再重复整句。 |
| 48 | `criminal-law-2020-a234之一-p0-root-831` | corrected | penalty / 组织他人出卖人体器官的人员 / 组织他人出卖人体器官 / general | high | 组织他人出卖人体器官基础档；组织者是主体，不是泛称组织动作。 |
| 49 | `criminal-law-2020-a234之一-p0-root-832` | corrected | penalty / 组织他人出卖人体器官的人员 / 组织他人出卖人体器官 / general | high | 情节严重档继承基础档，stage由execution改general。 |
| 50 | `criminal-law-2020-a234之一-p1-root-833` | corrected | procedure / 未标明 / 未经本人同意摘取其器官或者摘取不满十八周岁的人的器官或者强迫欺骗他人捐献器官 / general | high | 未经同意摘取器官、摘取未成年人器官或强迫欺骗捐献是转致定罪规则；主体未标明，继承第232、234条刑档。 |
| 51 | `criminal-law-2020-a234之一-p2-root-834` | corrected | procedure / 未标明 / 违背本人生前意愿摘取其尸体器官或者在本人生前未表示同意的情况下违反国家规定并违背其近亲属意愿摘取其尸体器官 / general | high | 尸体器官摘取转致第302条；国家规定仅限制生前未表示同意分支，已在动作中明确作用域。 |
| 52 | `criminal-law-2020-a235-p0-root-835` | corrected | penalty / 未标明 / 过失伤害他人致人重伤 / general | high | 过失伤害致重伤基础档；动作与刑罚分离。 |
| 53 | `criminal-law-2020-a235-p0-root-836` | corrected | procedure / 未标明 / 适用本法其他规定 / general | high | 另有规定例外适用本条基础档；conditions与exceptions不再重复整句，继承root-835正确。 |
| 54 | `criminal-law-2020-a236-p0-root-837` | corrected | penalty / 未标明 / 以暴力胁迫或者其他手段强奸妇女 / general | high | 强奸妇女基础档；动作与刑罚分离。 |
| 55 | `criminal-law-2020-a236-p1-root-838` | corrected | penalty / 未标明 / 奸淫幼女 / general | high | 奸淫幼女以强奸论从重是独立刑罚/加重规则；不满十四周岁为条件，priority=aggravated。 |
| 56 | `criminal-law-2020-a236-p2-root-839` | corrected | penalty / 未标明 / 强奸妇女或者奸淫幼女 / general | high | 六项加重情形无独立刑罚，合并为本档择一条件并扩展引文；继承强奸基础档及幼女规则。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[65:223]。 |
| 57 | `criminal-law-2020-a236-p3-一-840` | rejected | 拒绝独立实例；并入主规则 | high | 第236条第三款六项加重情形，无独立刑罚；并入root-839的完整择一条件，引文扩展至六项枚举结束。 |
| 58 | `criminal-law-2020-a236-p4-二-841` | rejected | 拒绝独立实例；并入主规则 | high | 第236条第三款六项加重情形，无独立刑罚；并入root-839的完整择一条件，引文扩展至六项枚举结束。 |
| 59 | `criminal-law-2020-a236-p5-三-842` | rejected | 拒绝独立实例；并入主规则 | high | 第236条第三款六项加重情形，无独立刑罚；并入root-839的完整择一条件，引文扩展至六项枚举结束。 |
| 60 | `criminal-law-2020-a236-p6-四-843` | rejected | 拒绝独立实例；并入主规则 | high | 第236条第三款六项加重情形，无独立刑罚；并入root-839的完整择一条件，引文扩展至六项枚举结束。 |
| 61 | `criminal-law-2020-a236-p7-五-844` | rejected | 拒绝独立实例；并入主规则 | high | 第236条第三款六项加重情形，无独立刑罚；并入root-839的完整择一条件，引文扩展至六项枚举结束。 |
| 62 | `criminal-law-2020-a236-p8-六-845` | rejected | 拒绝独立实例；并入主规则 | high | 第236条第三款六项加重情形，无独立刑罚；并入root-839的完整择一条件，引文扩展至六项枚举结束。 |
| 63 | `criminal-law-2020-a236之一-p0-root-846` | corrected | penalty / 对已满十四周岁不满十六周岁的未成年女性负有监护、收养、看护、教育、医疗等特殊职责的人员 / 与该未成年女性发生性关系 / general | high | 特殊职责人员性侵未成年女性基础档；主体恢复完整特殊职责身份，年龄范围保留在actor。 |
| 64 | `criminal-law-2020-a236之一-p0-root-847` | corrected | penalty / 对已满十四周岁不满十六周岁的未成年女性负有监护、收养、看护、教育、医疗等特殊职责的人员 / 与该未成年女性发生性关系 / general | high | 情节恶劣档继承基础档，保持特殊职责主体与年龄范围。 |
| 65 | `criminal-law-2020-a236之一-p1-root-848` | corrected | procedure / 对已满十四周岁不满十六周岁的未成年女性负有监护、收养、看护、教育、医疗等特殊职责的人员 / 有前款行为同时又构成本法第二百三十六条规定之罪 / general | high | 与第236条竞合时按处罚较重定罪；继承本条两档及第236条保留实例。 |
| 66 | `criminal-law-2020-a237-p0-root-849` | corrected | penalty / 未标明 / 以暴力胁迫或者其他方法强制猥亵他人或者侮辱妇女 / general | high | 强制猥亵、侮辱妇女基础档；stage由execution改general，动作与刑罚分离。 |
| 67 | `criminal-law-2020-a237-p1-root-850` | corrected | penalty / 未标明 / 以暴力胁迫或者其他方法强制猥亵他人或者侮辱妇女 / general | high | 聚众、公共场所或其他恶劣情节档继承基础档。 |
| 68 | `criminal-law-2020-a237-p2-root-851` | corrected | penalty / 未标明 / 猥亵儿童 / general | high | 猥亵儿童为独立罪名，不继承强制猥亵他人/侮辱妇女档；删除错误继承root-850。 |
| 69 | `criminal-law-2020-a237-p2-root-852` | corrected | penalty / 未标明 / 猥亵儿童 / general | high | 四项猥亵儿童加重情形合并为本档条件并扩展引文；继承root-851。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[88:212]。 |
| 70 | `criminal-law-2020-a237-p3-一-853` | rejected | 拒绝独立实例；并入主规则 | high | 第237条第三款四项猥亵儿童加重情形，无独立刑罚；并入root-852的完整择一条件，引文扩展至四项枚举结束。 |
| 71 | `criminal-law-2020-a237-p4-二-854` | rejected | 拒绝独立实例；并入主规则 | high | 第237条第三款四项猥亵儿童加重情形，无独立刑罚；并入root-852的完整择一条件，引文扩展至四项枚举结束。 |
| 72 | `criminal-law-2020-a237-p5-三-855` | rejected | 拒绝独立实例；并入主规则 | high | 第237条第三款四项猥亵儿童加重情形，无独立刑罚；并入root-852的完整择一条件，引文扩展至四项枚举结束。 |
| 73 | `criminal-law-2020-a237-p6-四-856` | rejected | 拒绝独立实例；并入主规则 | high | 第237条第三款四项猥亵儿童加重情形，无独立刑罚；并入root-852的完整择一条件，引文扩展至四项枚举结束。 |
| 74 | `criminal-law-2020-a238-p0-root-857` | corrected | penalty / 未标明 / 非法拘禁他人或者以其他方法非法剥夺他人人身自由 / general | high | 非法拘禁基础档；动作与刑罚分离。 |
| 75 | `criminal-law-2020-a238-p0-root-858` | corrected | penalty / 未标明 / 非法拘禁他人或者以其他方法非法剥夺他人人身自由 / general | high | 殴打、侮辱从重条款继承基础档，priority=aggravated；无独立固定刑期，time_scope置空。 |
| 76 | `criminal-law-2020-a238-p1-root-859` | corrected | penalty / 未标明 / 非法拘禁他人或者以其他方法非法剥夺他人人身自由 / general | high | 重伤档直接继承基础档。 |
| 77 | `criminal-law-2020-a238-p1-root-860` | corrected | penalty / 未标明 / 非法拘禁他人或者以其他方法非法剥夺他人人身自由 / general | high | 死亡档直接继承基础档。 |
| 78 | `criminal-law-2020-a238-p1-root-861` | corrected | procedure / 未标明 / 使用暴力致人伤残死亡 / general | high | 使用暴力致伤残、死亡转致第234、232条；继承本条相关档及被引刑档，不把殴打侮辱从重档当作必然前提。 |
| 79 | `criminal-law-2020-a238-p2-root-862` | corrected | procedure / 未标明 / 为索取债务非法扣押拘禁他人 / general | high | 为索取债务非法扣押、拘禁转致前两款；继承前两款全部保留实例。 |
| 80 | `criminal-law-2020-a238-p3-root-863` | corrected | procedure / 国家机关工作人员 / 利用职权犯前三款罪 / general | high | 国家机关工作人员利用职权犯前三款罪从重；主体恢复，继承前三款全部实例，priority=aggravated。 |
| 81 | `criminal-law-2020-a239-p0-root-864` | corrected | penalty / 未标明 / 以勒索财物为目的绑架他人或者绑架他人作为人质 / general | high | 绑架基础档；目的与人质择一动作完整，stage=general。 |
| 82 | `criminal-law-2020-a239-p0-root-865` | corrected | penalty / 未标明 / 以勒索财物为目的绑架他人或者绑架他人作为人质 / general | high | 情节较轻档继承基础档。 |
| 83 | `criminal-law-2020-a239-p1-root-866` | corrected | penalty / 未标明 / 以勒索财物为目的绑架他人或者绑架他人作为人质 / general | high | 杀害被绑架人或故意伤害致重伤死亡档直接继承基础档；无期、死刑、没收财产留consequence。 |
| 84 | `criminal-law-2020-a239-p2-root-867` | corrected | procedure / 未标明 / 以勒索财物为目的偷盗婴幼儿 / general | high | 偷盗婴幼儿转致前两款；继承三档。 |
| 85 | `criminal-law-2020-a240-p0-root-868` | corrected | penalty / 未标明 / 拐卖妇女儿童 / general | high | 拐卖妇女、儿童基础档；动作与刑罚分离。 |
| 86 | `criminal-law-2020-a240-p0-root-869` | corrected | penalty / 未标明 / 拐卖妇女儿童 / general | high | 八项拐卖加重情形合并为本档条件并扩展引文；继承基础档。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[0:279]。 |
| 87 | `criminal-law-2020-a240-p0-root-870` | corrected | penalty / 未标明 / 拐卖妇女儿童 / general | medium | 情节特别严重死刑档直接继承基础档；本报告将八项情形作为可适用背景并附加特别严重条件，不把中等加重档当作必然累积要件。枚举对死刑档的范围属工程建模口径，故置信度为medium。 为覆盖合并枚举，corrected_quote扩展为normalized连续原文[0:279]。 |
| 88 | `criminal-law-2020-a240-p1-一-871` | rejected | 拒绝独立实例；并入主规则 | high | 第240条八项拐卖妇女、儿童加重情形，无独立刑罚；并入root-869、root-870的择一条件，两档引文均扩展至八项枚举结束。 |
| 89 | `criminal-law-2020-a240-p2-二-872` | rejected | 拒绝独立实例；并入主规则 | high | 第240条八项拐卖妇女、儿童加重情形，无独立刑罚；并入root-869、root-870的择一条件，两档引文均扩展至八项枚举结束。 |
| 90 | `criminal-law-2020-a240-p3-三-873` | rejected | 拒绝独立实例；并入主规则 | high | 第240条八项拐卖妇女、儿童加重情形，无独立刑罚；并入root-869、root-870的择一条件，两档引文均扩展至八项枚举结束。 |
| 91 | `criminal-law-2020-a240-p4-四-874` | rejected | 拒绝独立实例；并入主规则 | high | 第240条八项拐卖妇女、儿童加重情形，无独立刑罚；并入root-869、root-870的择一条件，两档引文均扩展至八项枚举结束。 |
| 92 | `criminal-law-2020-a240-p5-五-875` | rejected | 拒绝独立实例；并入主规则 | high | 第240条八项拐卖妇女、儿童加重情形，无独立刑罚；并入root-869、root-870的择一条件，两档引文均扩展至八项枚举结束。 |
| 93 | `criminal-law-2020-a240-p6-六-876` | rejected | 拒绝独立实例；并入主规则 | high | 第240条八项拐卖妇女、儿童加重情形，无独立刑罚；并入root-869、root-870的择一条件，两档引文均扩展至八项枚举结束。 |
| 94 | `criminal-law-2020-a240-p7-七-877` | rejected | 拒绝独立实例；并入主规则 | high | 第240条八项拐卖妇女、儿童加重情形，无独立刑罚；并入root-869、root-870的择一条件，两档引文均扩展至八项枚举结束。 |
| 95 | `criminal-law-2020-a240-p8-八-878` | rejected | 拒绝独立实例；并入主规则 | high | 第240条八项拐卖妇女、儿童加重情形，无独立刑罚；并入root-869、root-870的择一条件，两档引文均扩展至八项枚举结束。 |
| 96 | `criminal-law-2020-a240-p9-root-879` | corrected | definition / 未标明 / 拐卖妇女、儿童 / general | high | 拐卖妇女、儿童定义为独立定义规范；actor未标明，stage=general，conditions清空，删除错误继承末项。 |
| 97 | `criminal-law-2020-a241-p0-root-880` | corrected | penalty / 未标明 / 收买被拐卖的妇女儿童 / general | high | 收买被拐卖妇女、儿童基础档；动作与刑罚分离。 |
| 98 | `criminal-law-2020-a241-p1-root-881` | corrected | procedure / 未标明 / 收买被拐卖的妇女并强行与其发生性关系 / general | high | 收买并强行性交转致第236条；继承收买基础档及第236条保留实例。 |
| 99 | `criminal-law-2020-a241-p2-root-882` | corrected | procedure / 未标明 / 收买被拐卖的妇女儿童并非法剥夺限制其人身自由或者实施伤害侮辱等犯罪 / general | high | 收买并非法剥夺限制自由或实施伤害侮辱等犯罪转致本法有关规定；开放引用无法穷举，仅继承本条基础档。 |
| 100 | `criminal-law-2020-a241-p3-root-883` | corrected | procedure / 未标明 / 收买被拐卖的妇女儿童并实施第二款第三款规定的犯罪行为 / general | high | 第二、三款犯罪数罪并罚；继承root-881、root-882，不串行只继承root-882。 |
