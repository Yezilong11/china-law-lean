# norm-c107 规范实例逐条复核报告

## 一、范围、依据与版本边界

- 复核对象：[norm-c107.jsonl](<../../slices-compact/norm-c107.jsonl>) 全部 **100** 个实例，norm_id 为 `criminal-law-2009-a205-p2-root-601` 至 `criminal-law-2009-a237-p1-root-700`，覆盖《中华人民共和国刑法》第205—237条中本切片所含全部分句、款项和枚举项。
- 原文依据：逐条读取 [criminal-law-2009.json](<../../../../data/normalized/criminal-law-2009.json>) 第205—237条。程序校验确认 **100/100 quote 与对应条文偏移逐字一致**，因此所有 `corrected_quote` 均为 `null`。
- 库存核对：逐条比对 [inventory_v2.json](<../../../../data/semantic/inventory_v2.json>) 对应 template、applicability、span、inherited_from、table；compact 切片的模态、主体、动作、阶段、条件、例外、时间与继承字段和 inventory 一致（conditions 仅存储形式不同）。100条均为 `region=main`、`table={}`。
- 专家材料：已读取 [major-defects.md](<../../../../reviews/legal-experts/major-defects.md>) / [major-defects.json](<../../../../reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<../../../../reviews/legal-experts/skipped-fragments.md>) / [skipped-fragments.json](<../../../../reviews/legal-experts/skipped-fragments.json>)。major 两项个案分别针对劳动合同法、立法法，不直接涉及本片；沿用其“主体不得由规制对象替代、动作不得为连接词/整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 中刑法27个隔离碎片均属第452条附件一、二（2个应恢复规范、25个证据成员），**不在第205—237条，本切片无需恢复 skipped fragment**。
- 版本边界：仅复核仓内2009年 normalized 文本，不把后续修正案内容倒灌入本版本；第237条仍按2009年文本的“强制猥亵妇女或者侮辱妇女”处理。
- 官方来源：国家法律法规数据库《中华人民共和国刑法》<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=2c909fdd678bf17901678bf6922504bf>。

## 二、判定口径

1. **模态**：规定犯罪构成并配置刑罚的主句和刑档为 `penalty`；“依照……规定处罚/定罪处罚”为 `procedure`；“是指/所称”为 `definition`；第219条第4款“以侵犯商业秘密论”为 `effect`；第212条税务机关追缴义务为 `duty`。不得把“可以用于骗取出口退税”的发票用途误作 `permission`。
2. **主体**：只写入条文实际行为人/受罚单位。第219条“权利人”、第223条“国家”、第224条“对方当事人”、第225条“国家规定”、第230条“商检机构”均不是犯罪主体；单位犯罪条款不能漏“单位”，仅标“人员”。
3. **动作与后果**：`action_key` 去除条号、项号、主体和刑罚，保留构成行为；完整 quote 保存在 `action_text`；刑罚、罚金、没收财产及“依照……处罚”写入 `consequence`。
4. **条件与继承**：基本犯、主观目的、数额/税额、危害结果、加重或减轻情节分别入 conditions。加重/减轻档继承基本犯，不继承兄弟项或前一条的其他犯罪。第209条第三款承接第一款三档，第四款承接第二款两档；第210条第二款独立指引第266条，不继承第264条盗窃规则。
5. **时间与阶段**：刑期、无期徒刑、死刑写入 `time_scope`；年龄（如不满十四周岁）是构成条件而非刑期。分则犯罪与刑罚一般阶段为 `general`，只有第212条刑罚执行前追缴为 `execution`。
6. **拆分/合并/拒绝**：同句多个刑档保留为不同实例；同一复合规范的重复抽取合并后拒绝重复碎片；纯“有下列情形之一”的枚举项并入父规范 conditions，不独立升格为规范。
7. **例外**：第233—235条“本法另有规定的，依照规定”既保留独立 `procedure/priority=exception` 实例，也挂接到各主刑档的 `exceptions`，避免例外只覆盖最后一档。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| 复核实例 | 100 | 100% |
| confirmed_correct | 0 | 0% |
| corrected | 79 | 79% |
| rejected | 21 | 21% |
| needs_legal_review | 0 | 0% |

修正后模态分布：penalty=62、procedure=12、definition=3、duty=1、effect=1。

置信度：high **99**，medium **1**，low **0**。唯一 medium 为 `criminal-law-2009-a219-p4-root-647`：“以侵犯商业秘密论”按法律拟制/范围效果建模，是否改列 procedure 可由建模组确认；其主体、动作、条件和引文无实体法疑义。

本片没有 `confirmed_correct`：每个保留实例至少在模态、主体、动作、阶段、条件、例外、期间或继承之一需要修正；这不是引文错误。没有 `needs_legal_review`：100条均可依仓内2009年条文确定含义。

## 四、主要法律判断

1. **刑罚规范回归 penalty/general。** 第205—210、213—219、221—230、232—237条的基本犯与刑档，原 `other/permission/duty/procedure` 混用均已按文义纠正；第230条商检机构不是义务主体。
2. **主体错绑集中纠正。** 第219条权利人是受害对象；第223条国家是受损法益；第224条当事人是合同相对方；第225条国家规定是行为依据；第229条法律不是主体；第205、206、211、220、231条单位犯罪均补“单位”。
3. **动作残片与整句分离。** 第209条“用于骗取出口退税……”、第210条同类残片、第230条“将”及“商检机构检验……”均已还原完整动作；所有动作键去除条号、项号和刑罚。
4. **枚举条件完整合并。** 第217条四项著作权情形、第219条三项商业秘密行为、第224条五项合同诈骗情形、第225条三项非法经营行为、第236条五项强奸/奸淫幼女加重情形，均完整进入父规范 conditions，并保留“之一”择一关系。
5. **继承方向纠正。** 第209条第三款继承第一款617—619，第四款继承第二款620—621；第210条第二款不继承624；第227条第二款不继承670；第234条死亡/严重残疾档继承685而非仅继承686；第236条加重档继承691/692。
6. **例外作用域完整。** 第233—235条主刑档均挂接“本法另有规定”，独立例外实例覆盖本条各档，避免原抽取只让最后一档携带例外。
7. **重复碎片合并。** 第230条677/678同 quote、同 span，677保留完整复合规则，678拒绝重复。
8. **引文与表格。** 100条引文无需改写；全部为正文，`table={}` 正确。本片无 skipped fragment 恢复问题。

## 五、拒绝实例清单

| norm_id | 处理理由 |
|---|---|
| `criminal-law-2009-a217-p1-一-637` | 第217条著作权情形枚举，并入635/636 |
| `criminal-law-2009-a217-p2-二-638` | 第217条著作权情形枚举，并入635/636 |
| `criminal-law-2009-a217-p3-三-639` | 第217条著作权情形枚举，并入635/636 |
| `criminal-law-2009-a217-p4-四-640` | 第217条著作权情形枚举，并入635/636 |
| `criminal-law-2009-a219-p1-一-644` | 第219条商业秘密行为枚举，并入642/643 |
| `criminal-law-2009-a219-p2-二-645` | 第219条商业秘密行为枚举，不是许可，并入642/643 |
| `criminal-law-2009-a219-p3-三-646` | 第219条商业秘密行为枚举，不是许可，并入642/643 |
| `criminal-law-2009-a224-p1-一-658` | 第224条合同诈骗情形枚举，并入655—657 |
| `criminal-law-2009-a224-p2-二-659` | 第224条合同诈骗情形枚举，并入655—657 |
| `criminal-law-2009-a224-p3-三-660` | 第224条合同诈骗情形枚举，并入655—657 |
| `criminal-law-2009-a224-p4-四-661` | 第224条合同诈骗情形枚举，并入655—657 |
| `criminal-law-2009-a224-p5-五-662` | 第224条合同诈骗情形枚举，并入655—657 |
| `criminal-law-2009-a225-p1-一-665` | 第225条非法经营行为枚举，并入663/664 |
| `criminal-law-2009-a225-p2-二-666` | 第225条非法经营行为枚举，并入663/664 |
| `criminal-law-2009-a225-p3-三-667` | 第225条非法经营行为枚举，并入663/664 |
| `criminal-law-2009-a236-p3-一-694` | 第236条加重情形枚举，并入693 |
| `criminal-law-2009-a236-p4-二-695` | 第236条加重情形枚举，并入693 |
| `criminal-law-2009-a236-p5-三-696` | 第236条加重情形枚举，并入693 |
| `criminal-law-2009-a236-p6-四-697` | 第236条加重情形枚举，并入693 |
| `criminal-law-2009-a236-p7-五-698` | 第236条加重情形枚举，并入693 |
| `criminal-law-2009-a230-p0-root-678` | 与677同 quote、同 span 的重复抽取，677已覆盖完整复合规则 |

## 六、建议回归断言

1. 第205条第三款三档主体均为“单位”，定义604不得继承刑罚档。
2. 第209条622继承617—619，623继承620—621；620不得继承619。
3. 第210条625的 `inherited_from=[]`，不得继承624。
4. 第217、219、224、225、236条父规范 conditions 必须包含完整枚举，不得仅保留“下列”；对应20个枚举实例均拒绝。
5. 第219条642/643主体不得为“权利人”；648/649定义主体为“未标明”。
6. 第223条654主体为“投标人与招标人”，不得为“国家”。
7. 第224条655—657主体为“未标明”，不得为“当事人”。
8. 第225条663/664主体为“未标明”，不得为“国家”或“法律”。
9. 第230条只保留677一条完整复合规范，678拒绝。
10. 第233—235条每个主刑档的 exceptions 均含“本法另有规定的，依照规定”。
11. 第236条692的年龄条件不得写入 time_scope；693必须包含五项加重情形。
12. 所有 `action_key` 不得以条号开头，不得仅为“下列”“根据”“按照”“依照”“并”等残片。

## 七、逐条覆盖索引

下表覆盖全部100条，顺序与输入一致。每条完整修正模板、适用条件、继承、证据和官方链接见 [norm-c107.jsonl](<norm-c107.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 修正后模态/主体 | 核心判断 |
|---:|---|---|---|---|---|
| 1 | `criminal-law-2009-a205-p2-root-601` | 205/p2 | corrected | penalty / 单位 | 原模态other、主体仅“人员”、阶段execution均不准确；单位犯罪基本档应为penalty/单位/general，动作与刑罚分字段。 |
| 2 | `criminal-law-2009-a205-p2-root-602` | 205/p2 | corrected | penalty / 单位 | 原缺继承且条件整句自指；应继承单位犯罪基本档并保留税额/情节加重条件。 |
| 3 | `criminal-law-2009-a205-p2-root-603` | 205/p2 | corrected | penalty / 单位 | 原缺继承、阶段execution错误；特别严重档应回到单位犯罪基本档，无期不能仅记为十年。 |
| 4 | `criminal-law-2009-a205-p3-root-604` | 205/p3 | corrected | definition / 未标明 | 定义模态虽正确，但主体“人员”、阶段execution及整句自指条件均错；本款只界定虚开行为，无独立刑罚或继承。 |
| 5 | `criminal-law-2009-a206-p0-root-605` | 206/p0 | corrected | penalty / 未标明 | 原other应改为penalty；去除条号，行为与刑罚分列，阶段general正确。 |
| 6 | `criminal-law-2009-a206-p0-root-606` | 206/p0 | corrected | penalty / 未标明 | 原other、整句条件不完整；应继承基本伪造/出售行为并保留加重条件。 |
| 7 | `criminal-law-2009-a206-p0-root-607` | 206/p0 | corrected | penalty / 未标明 | 原阶段execution错误且仅继承中间档；应继承基本犯，刑罚与无期分别记录。 |
| 8 | `criminal-law-2009-a206-p1-root-608` | 206/p1 | corrected | penalty / 未标明 | 本款是“伪造并出售”的累积加重情形，四项条件须同时保留；原仅继承607不足，阶段应general。 |
| 9 | `criminal-law-2009-a206-p2-root-609` | 206/p2 | corrected | penalty / 单位 | 原other/人员/execution错误；单位犯罪基本档应为penalty/单位/general，并保留单位罚金与责任人员刑罚。 |
| 10 | `criminal-law-2009-a206-p2-root-610` | 206/p2 | corrected | penalty / 单位 | 原缺继承且条件自指；补单位犯罪基本档及数量/情节加重条件。 |
| 11 | `criminal-law-2009-a206-p2-root-611` | 206/p2 | corrected | penalty / 单位 | 原缺继承、阶段execution错误；应继承单位基本档并正确记录无期。 |
| 12 | `criminal-law-2009-a207-p0-root-612` | 207/p0 | corrected | penalty / 未标明 | 原other与整句动作错误；应为penalty，动作限于非法出售行为。 |
| 13 | `criminal-law-2009-a207-p0-root-613` | 207/p0 | corrected | penalty / 未标明 | 原other；继承基本非法出售行为并补数量较大条件。 |
| 14 | `criminal-law-2009-a207-p0-root-614` | 207/p0 | corrected | penalty / 未标明 | 原阶段execution错误；应继承基本犯而非仅中间档，正确记录无期。 |
| 15 | `criminal-law-2009-a208-p0-root-615` | 208/p0 | corrected | penalty / 未标明 | 原other、动作夹带条号与刑罚；改为penalty并分离字段。 |
| 16 | `criminal-law-2009-a208-p1-root-616` | 208/p1 | corrected | procedure / 未标明 | 本款是择一定罪处罚程序规则，不是独立购买犯罪；保留又虚开/出售条件及三条指引。 |
| 17 | `criminal-law-2009-a209-p0-root-617` | 209/p0 | corrected | penalty / 未标明 | 原permission和残片动作严重错误；“可以用于”是发票用途，不是许可，应还原完整构成行为并改为penalty。 |
| 18 | `criminal-law-2009-a209-p0-root-618` | 209/p0 | corrected | penalty / 未标明 | 原other；应继承完整基本犯并保留数量巨大条件。 |
| 19 | `criminal-law-2009-a209-p0-root-619` | 209/p0 | corrected | penalty / 未标明 | 原阶段execution错误；应继承基本犯并保留数量特别巨大条件。 |
| 20 | `criminal-law-2009-a209-p1-root-620` | 209/p1 | corrected | penalty / 未标明 | 本款针对前款规定以外的其他发票，是独立基本犯；原错误继承619且阶段execution，应清除继承并改general。 |
| 21 | `criminal-law-2009-a209-p1-root-621` | 209/p1 | corrected | penalty / 未标明 | 原other、阶段execution；应继承本款基本犯620而非第一款的加重档。 |
| 22 | `criminal-law-2009-a209-p2-root-622` | 209/p2 | corrected | procedure / 未标明 | 原permission及条件“情节严重”均错；本款仅规定依照第一款处罚，条件应为非法出售行为，并承接第一款三档。 |
| 23 | `criminal-law-2009-a209-p3-root-623` | 209/p3 | corrected | procedure / 未标明 | 原错误继承622；本款应承接第二款620/621，阶段general，动作保留“第三款规定以外”范围。 |
| 24 | `criminal-law-2009-a210-p0-root-624` | 210/p0 | corrected | procedure / 未标明 | 原permission和残片动作错误；盗窃是定罪处罚事由，指引第264条，不是许可。 |
| 25 | `criminal-law-2009-a210-p1-root-625` | 210/p1 | corrected | procedure / 未标明 | 原permission、残片动作及继承624均错；本款独立指引第266条，不应继承前款盗窃规则。 |
| 26 | `criminal-law-2009-a211-p0-root-626` | 211/p0 | corrected | procedure / 单位 | 原主体仅“人员”遗漏单位；本款是单位犯罪参照处罚规则，条号范围须完整保留。 |
| 27 | `criminal-law-2009-a212-p0-root-627` | 212/p0 | corrected | duty / 税务机关 | 原主体未标明；义务主体是税务机关，动作是追缴税款和退税款，条件保留犯罪范围、财产刑与执行前时点。 |
| 28 | `criminal-law-2009-a213-p0-root-628` | 213/p0 | corrected | penalty / 未标明 | 原other、动作整句；改为penalty并拆分许可、同种商品/同商标及情节条件。 |
| 29 | `criminal-law-2009-a213-p0-root-629` | 213/p0 | corrected | penalty / 未标明 | 原other；应继承基本商标侵权行为并保留特别严重情节。 |
| 30 | `criminal-law-2009-a214-p0-root-630` | 214/p0 | corrected | penalty / 未标明 | 原other、动作夹带条号刑罚；改为penalty，拆分销售行为与数额条件。 |
| 31 | `criminal-law-2009-a214-p0-root-631` | 214/p0 | corrected | penalty / 未标明 | 原other；应继承基本销售行为并保留数额巨大条件。 |
| 32 | `criminal-law-2009-a215-p0-root-632` | 215/p0 | corrected | penalty / 未标明 | 原other、动作整句；改为penalty并拆分择一行为与情节条件。 |
| 33 | `criminal-law-2009-a215-p0-root-633` | 215/p0 | corrected | penalty / 未标明 | 原other；应继承基本行为并保留特别严重情节。 |
| 34 | `criminal-law-2009-a216-p0-root-634` | 216/p0 | corrected | penalty / 未标明 | 原other、动作夹带条号刑罚；应为penalty，行为与情节条件分列。 |
| 35 | `criminal-law-2009-a217-p0-root-635` | 217/p0 | corrected | penalty / 未标明 | 原条件仅“下列”丢失四项著作权情形；应把营利目的、择一情形和数额/情节条件完整并入主干。 |
| 36 | `criminal-law-2009-a217-p0-root-636` | 217/p0 | corrected | penalty / 未标明 | 原other且条件不完整；应继承基本犯并完整保留四项择一情形与特别严重条件。 |
| 37 | `criminal-law-2009-a217-p1-一-637` | 217/p1/一 | rejected | — | 第217条第（一）项只是“有下列侵犯著作权情形之一”的择一构成条件，无独立刑罚或完整主体；已并入635/636的conditions，拒绝重复独立实例。 |
| 38 | `criminal-law-2009-a217-p2-二-638` | 217/p2/二 | rejected | — | 第217条第（二）项只是著作权情形枚举，不是独立规范；已并入635/636，且不应继承前一项637。 |
| 39 | `criminal-law-2009-a217-p3-三-639` | 217/p3/三 | rejected | — | 第217条第（三）项只是著作权情形枚举；已并入635/636，拒绝独立升格。 |
| 40 | `criminal-law-2009-a217-p4-四-640` | 217/p4/四 | rejected | — | 第217条第（四）项只是著作权情形枚举；已并入635/636，拒绝独立升格。 |
| 41 | `criminal-law-2009-a218-p0-root-641` | 218/p0 | corrected | penalty / 未标明 | 原other、动作整句；改为penalty并拆分目的、明知销售和数额条件。 |
| 42 | `criminal-law-2009-a219-p0-root-642` | 219/p0 | corrected | penalty / 未标明 | 原主体“权利人”是受害对象而非犯罪主体，条件仅“下列”；改为未标明并完整并入三项行为及重大损失条件。 |
| 43 | `criminal-law-2009-a219-p0-root-643` | 219/p0 | corrected | penalty / 未标明 | 原other、主体权利人且缺继承；应继承基本侵犯商业秘密行为并保留特别严重后果。 |
| 44 | `criminal-law-2009-a219-p1-一-644` | 219/p1/一 | rejected | — | 第219条第（一）项是三项侵犯商业秘密行为之一的构成条件，已并入642/643；无独立刑罚，拒绝独立实例。 |
| 45 | `criminal-law-2009-a219-p2-二-645` | 219/p2/二 | rejected | — | 第219条第（二）项是行为枚举，不是permission；“允许他人使用”是侵权行为描述，已并入642/643。 |
| 46 | `criminal-law-2009-a219-p3-三-646` | 219/p3/三 | rejected | — | 第219条第（三）项是行为枚举，不是permission；已并入642/643，原动作残片和“下列”条件均不成立。 |
| 47 | `criminal-law-2009-a219-p4-root-647` | 219/p4 | corrected | effect / 未标明 | 本款是“以侵犯商业秘密论”的法律拟制/范围效果，不是other或许可；主体不是权利人。效果与程序的口径建议建模组确认。 |
| 48 | `criminal-law-2009-a219-p5-root-648` | 219/p5 | corrected | definition / 未标明 | 原定义模态正确，但主体“权利人”不是定义主体；定义应无适用条件和刑罚继承。 |
| 49 | `criminal-law-2009-a219-p6-root-649` | 219/p6 | corrected | definition / 未标明 | 原定义模态正确，但主体“权利人”是被定义术语；应改未标明并清空自指条件。 |
| 50 | `criminal-law-2009-a220-p0-root-650` | 220/p0 | corrected | procedure / 单位 | 原主体仅“人员”遗漏单位；本款是单位犯罪参照处罚规则，范围第213至219条须完整。 |
| 51 | `criminal-law-2009-a221-p0-root-651` | 221/p0 | corrected | penalty / 未标明 | 原other、动作整句；改为penalty并拆分捏造散布、损害与损失/情节条件。 |
| 52 | `criminal-law-2009-a222-p0-root-652` | 222/p0 | corrected | penalty / 广告主、广告经营者、广告发布者 | 原主体仅“经营者”遗漏广告主、广告发布者；改为完整复合主体并拆分行为条件。 |
| 53 | `criminal-law-2009-a223-p0-root-653` | 223/p0 | corrected | penalty / 投标人 | 原未标明遗漏明示主体投标人；动作去条号刑罚并保留损害与情节条件。 |
| 54 | `criminal-law-2009-a223-p1-root-654` | 223/p1 | corrected | procedure / 投标人与招标人 | 原主体“国家”是受害法益而非行为主体；本款是参照前款处罚规则，应继承653。 |
| 55 | `criminal-law-2009-a224-p0-root-655` | 224/p0 | corrected | penalty / 未标明 | 原主体“当事人”是合同诈骗受害相对方，条件仅“有下列情形之一”；改为未标明并完整保留目的、过程、五项择一情形、骗取与数额条件。 |
| 56 | `criminal-law-2009-a224-p0-root-656` | 224/p0 | corrected | penalty / 未标明 | 原other、主体当事人、阶段execution且缺继承；应继承合同诈骗基本犯并保留严重档条件。 |
| 57 | `criminal-law-2009-a224-p0-root-657` | 224/p0 | corrected | penalty / 未标明 | 原阶段execution、主体当事人且缺继承；应继承基本犯，完整保留五项情形并记录无期。 |
| 58 | `criminal-law-2009-a224-p1-一-658` | 224/p1/一 | rejected | — | 第224条第（一）项只是合同诈骗五项择一情形之一，已并入655—657；无独立刑罚，拒绝独立实例。 |
| 59 | `criminal-law-2009-a224-p2-二-659` | 224/p2/二 | rejected | — | 第224条第（二）项只是担保欺骗情形枚举，已并入655—657；不应独立成规范。 |
| 60 | `criminal-law-2009-a224-p3-三-660` | 224/p3/三 | rejected | — | 第224条第（三）项只是先小额履行诱骗情形枚举，已并入655—657；不应独立成规范。 |
| 61 | `criminal-law-2009-a224-p4-四-661` | 224/p4/四 | rejected | — | 第224条第（四）项只是收受后逃匿情形枚举，已并入655—657；不应独立成规范。 |
| 62 | `criminal-law-2009-a224-p5-五-662` | 224/p5/五 | rejected | — | 第224条第（五）项只是兜底诈骗情形枚举，已并入655—657；不应独立成规范。 |
| 63 | `criminal-law-2009-a225-p0-root-663` | 225/p0 | corrected | penalty / 未标明 | 原主体“国家”是行为依据而非犯罪主体，条件仅“下列”；改为未标明并完整并入三项非法经营行为。 |
| 64 | `criminal-law-2009-a225-p0-root-664` | 225/p0 | corrected | penalty / 未标明 | 原主体国家、阶段execution且缺继承；应继承非法经营基本犯并保留特别严重情节。 |
| 65 | `criminal-law-2009-a225-p1-一-665` | 225/p1/一 | rejected | — | 第225条第（一）项只是非法经营行为枚举，已并入663/664；“法律、行政法规”不是主体，拒绝独立实例。 |
| 66 | `criminal-law-2009-a225-p2-二-666` | 225/p2/二 | rejected | — | 第225条第（二）项只是非法经营行为枚举，已并入663/664；不应独立成规范。 |
| 67 | `criminal-law-2009-a225-p3-三-667` | 225/p3/三 | rejected | — | 第225条第（三）项只是兜底非法经营行为枚举，已并入663/664；不应独立成规范。 |
| 68 | `criminal-law-2009-a226-p0-root-668` | 226/p0 | corrected | penalty / 未标明 | 原other、动作整句；改为penalty并拆分暴力威胁行为与情节条件。 |
| 69 | `criminal-law-2009-a227-p0-root-669` | 227/p0 | corrected | penalty / 未标明 | 原other、动作整句；改为penalty并拆分行为与数额条件。 |
| 70 | `criminal-law-2009-a227-p0-root-670` | 227/p0 | corrected | penalty / 未标明 | 原other；应继承基本票证犯罪并保留数额巨大条件。 |
| 71 | `criminal-law-2009-a227-p1-root-671` | 227/p1 | corrected | penalty / 未标明 | 本款是独立倒卖车船票犯罪；原错误继承670且动作整句，应清除继承并改penalty。 |
| 72 | `criminal-law-2009-a228-p0-root-672` | 228/p0 | corrected | penalty / 未标明 | 原other、动作整句；改为penalty并拆分目的、法规违反、行为与情节条件。 |
| 73 | `criminal-law-2009-a228-p0-root-673` | 228/p0 | corrected | penalty / 未标明 | 原other；应继承基本土地使用权犯罪并保留特别严重情节。 |
| 74 | `criminal-law-2009-a229-p0-root-674` | 229/p0 | corrected | penalty / 承担资产评估、验资、验证、会计、审计、法律服务等职责的中介组织的人员 | 原procedure/法律严重错绑；主体是中介组织人员，行为是故意提供虚假证明文件，模态应为penalty。 |
| 75 | `criminal-law-2009-a229-p1-root-675` | 229/p1 | corrected | penalty / 承担资产评估、验资、验证、会计、审计、法律服务等职责的中介组织的人员 | 原other；应明确前款主体、索取/收受财物与犯前款罪条件，继承674。 |
| 76 | `criminal-law-2009-a229-p2-root-676` | 229/p2 | corrected | penalty / 承担资产评估、验资、验证、会计、审计、法律服务等职责的中介组织的人员 | 原other、主体笼统且缺继承；应承接第一款人员范围并保留失实与严重后果条件。 |
| 77 | `criminal-law-2009-a230-p0-root-677` | 230/p0 | corrected | penalty / 未标明 | 原duty、残片动作和截断条件错误；本款是进口/出口两类择一逃避检验行为的刑罚规则，应还原完整复合动作。 |
| 78 | `criminal-law-2009-a230-p0-root-678` | 230/p0 | rejected | — | 与677为同一quote、同一条款的重复抽取碎片；677已完整覆盖进口未报检验销售/使用与出口未报合格出口两类择一行为，拒绝重复实例。 |
| 79 | `criminal-law-2009-a231-p0-root-679` | 231/p0 | corrected | procedure / 单位 | 原主体仅“人员”遗漏单位；本款是单位犯罪参照处罚规则，范围第221至230条须完整。 |
| 80 | `criminal-law-2009-a232-p0-root-680` | 232/p0 | corrected | penalty / 未标明 | 原other、动作夹带条号刑罚；改为penalty，死刑/无期/十年以上分别记录。 |
| 81 | `criminal-law-2009-a232-p0-root-681` | 232/p0 | corrected | penalty / 未标明 | 原other；情节较轻是减轻档，应继承故意杀人基本犯。 |
| 82 | `criminal-law-2009-a233-p0-root-682` | 233/p0 | corrected | penalty / 未标明 | 原other、动作整句；改为penalty，并把本法另有规定的例外挂接主规范。 |
| 83 | `criminal-law-2009-a233-p0-root-683` | 233/p0 | corrected | penalty / 未标明 | 原other；应继承基本过失致人死亡行为，保留情节较轻及本法另有规定例外。 |
| 84 | `criminal-law-2009-a233-p0-root-684` | 233/p0 | corrected | procedure / 未标明 | 原条件/例外整句自指且仅继承较轻档；本条是覆盖过失致人死亡各档的例外规则，priority=exception，继承682/683。 |
| 85 | `criminal-law-2009-a234-p0-root-685` | 234/p0 | corrected | penalty / 未标明 | 原other、动作夹带条号刑罚；改为penalty并挂接本法另有规定例外。 |
| 86 | `criminal-law-2009-a234-p1-root-686` | 234/p1 | corrected | penalty / 未标明 | 原other；应继承故意伤害基本犯并保留重伤条件及本法另有规定例外。 |
| 87 | `criminal-law-2009-a234-p1-root-687` | 234/p1 | corrected | penalty / 未标明 | 原other、仅继承重伤档且缺基本犯；应继承685，保留死亡/特别残忍重伤残疾条件并记录无期、死刑。 |
| 88 | `criminal-law-2009-a234-p1-root-688` | 234/p1 | corrected | procedure / 未标明 | 原仅继承687不足；本条例外覆盖故意伤害各档，应继承685—687并保持priority=exception。 |
| 89 | `criminal-law-2009-a235-p0-root-689` | 235/p0 | corrected | penalty / 未标明 | 原other、动作夹带条号刑罚；改为penalty并挂接本法另有规定例外。 |
| 90 | `criminal-law-2009-a235-p0-root-690` | 235/p0 | corrected | procedure / 未标明 | 原条件/例外整句自指；本条是过失重伤规范的本法另有规定例外，动作与条件应分离。 |
| 91 | `criminal-law-2009-a236-p0-root-691` | 236/p0 | corrected | penalty / 未标明 | 原other、动作夹带条号刑罚；改为penalty并保留手段条件。 |
| 92 | `criminal-law-2009-a236-p1-root-692` | 236/p1 | corrected | penalty / 未标明 | 原other；本款是奸淫幼女以强奸论并从重处罚规则，年龄是构成条件而非time_scope，刑罚效果写入consequence。 |
| 93 | `criminal-law-2009-a236-p2-root-693` | 236/p2 | corrected | penalty / 未标明 | 原other、条件仅“有下列情形之一”且仅继承692；应完整并入五项加重情形，并承接强奸妇女/奸淫幼女基本规则。 |
| 94 | `criminal-law-2009-a236-p3-一-694` | 236/p3/一 | rejected | — | 第236条第（一）项只是五项加重情形之一，已并入693；无独立刑罚，拒绝独立实例。 |
| 95 | `criminal-law-2009-a236-p4-二-695` | 236/p4/二 | rejected | — | 第236条第（二）项只是多人强奸/奸淫幼女加重情形，已并入693；不应独立成规范。 |
| 96 | `criminal-law-2009-a236-p5-三-696` | 236/p5/三 | rejected | — | 第236条第（三）项只是公共场所当众强奸妇女加重情形，已并入693；不应独立成规范。 |
| 97 | `criminal-law-2009-a236-p6-四-697` | 236/p6/四 | rejected | — | 第236条第（四）项只是二人以上轮奸加重情形，已并入693；不应独立成规范。 |
| 98 | `criminal-law-2009-a236-p7-五-698` | 236/p7/五 | rejected | — | 第236条第（五）项只是重伤/死亡/其他严重后果加重情形，已并入693；不应独立成规范。 |
| 99 | `criminal-law-2009-a237-p0-root-699` | 237/p0 | corrected | penalty / 未标明 | 原other、阶段execution、动作整句；按2009年文本改为penalty/general，保留强制猥亵或侮辱妇女行为。 |
| 100 | `criminal-law-2009-a237-p1-root-700` | 237/p1 | corrected | penalty / 未标明 | 原other、阶段execution；应继承前款强制猥亵/侮辱妇女罪并保留聚众或公共场所当众条件。 |


## 八、完整性与限制

- [norm-c107.jsonl](<norm-c107.jsonl>) 共 **100行**，100个唯一 `norm_id`，顺序与输入601—700完全一致。
- 79个 corrected 均含完整 `corrected_template` 与 `corrected_applicability`；21个 rejected 的修正对象均为 `null`。
- 100条原引文均逐字准确，`corrected_quote` 全部为 `null`。
- 46条继承引用均指向本切片或inventory中存在的规范，无自引用；6个主刑档例外链接均指向有效scope。
- 79个修正模板 id 均唯一；template 与 applicability 的 actor、stage、priority 一致。
- 本片100条均为 `region=main`、`table={}`；第205—237条无 skipped fragment。
- 本轮只写入本报告与 [norm-c107.jsonl](<norm-c107.jsonl>)，未修改 inventory、黄金集、normalized、源码或其他切片；不对未分配条文或全库缺陷率作推断。
