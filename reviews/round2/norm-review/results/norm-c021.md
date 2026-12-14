# norm-c021 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c021.jsonl](<reviews/round2/norm-review/slices-compact/norm-c021.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国民法典》（`civil-code-2020`，2020 年公布，2021 年 1 月 1 日施行，仓内标记为现行有效）第三百九十三条至第四百二十七条，实例序号 901—1000。
- 原文依据：[civil-code-2020.json](<data/normalized/civil-code-2020.json>)。程序化核对结果：**100/100 norm_id 唯一且在 inventory 中存在；100/100 quote 与 inventory span 一致并可在 normalized 条文中逐字定位；slice 与 inventory 的模板、span、applicability、继承和 table 字段无不一致**。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告均未直接覆盖民法典本片；本片仍出现其揭示的“规范来源作主体、情态/动作残片、条件污染、错误继承”同型缺陷。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中 `civil-code-2020` 的 `skipped_fragments=0`，不涉及附件/附表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf>)。本轮只写入本报告和同名 JSONL，未修改 inventory、黄金集、源码或 Lean 文件。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；规范来源不得替代行为主体，列表分项直接继承主干，法律效果不冒充程序动作，纯但书/重复残片不独立成规范。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 2 | 2% |
| corrected | 93 | 93% |
| rejected | 5 | 5% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 94，medium 6，low 0**。

修正字段分布如下（仅统计 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 48 | other/procedure 泛化，许可、禁止、权利、效果、定义误判 |
| actor_role | 57 | 法规文本作主体、明示主体遗漏、复合主体过泛 |
| action_key | 62 | 条号/序号残留、连接词截断、条件或主体混入动作 |
| stage | 26 | 设定、执行、通知服务和审查阶段混用 |
| conditions | 83 | “下列”占位、整句重复、主体混入、跨句污染 |
| exceptions | 10 | 但书未入例外、纯但书独立成例、例外重复整句 |
| time_scope | 5 | 十日、二年、诉讼时效期间缺完整起算/范围 |
| inherited_from | 81 | 自引用、错误串联、列表分项未直接继承主干 |
| consequence | 1 | 流质禁止的优先受偿后果未分离 |
| priority | 9 | 主规则误标 exception |
| quote | 1 | 仅第406条转让许可扩展吸收同款但书 |
| table | 0 | 100/100 为空且正确 |

## 三、主要法律语义问题

1. **模态与法律效果**：第393、397—398、402—405、407、409、411—418、419、423条等确立物权消灭、一并抵押、设立、对抗、归属、确定、优先受偿或免责效果，原 `other`/`procedure` 已按语义改为 `effect`、`right`、`prohibition` 或 `procedure`。第401条“只能依法优先受偿”重建为禁止流质约定并单列 consequence。
2. **主体错位**：第395、399、407、412、426条中“法律、行政法规”是规范来源或禁止边界，不是行为主体；第396、410、420、425条优先受偿权主体分别为债权人、抵押权人，不是企业或泛称当事人。省略主体且可依文义补足者补足，确实省略者保留“未标明”并标 medium。
3. **动作残片**：清理“第四百零一条”“四法律规定”“改变土地所”“能发生”“的性质和土地用途”等条号、序号和截断动作；第395条列表、第399条禁止列表、第400条合同条款、第411/423条效果列表均去序号并直接继承主干。
4. **条件与例外作用域**：删除“下列”占位和整句重复；第399条第（二）项、第406条、第407条、第409条、第412条、第416条、第421条的但书进入 exceptions，主规则 priority 恢复为空。第406条“当事人另有约定”并入转让许可，不另立程序残片。
5. **期间**：第412条补“自扣押之日起”，第416条补“标的物交付后十日内”，第419条补“主债权诉讼时效期间”，第423条第（二）项补“自最高额抵押权设立之日起满二年后”。
6. **继承关系**：第395条七项→root-905；第399条六项→root-921；第400条四项→root-929；第411条四项→root-960；第423条六项→root-988。第397条第三款前两款两种一并抵押规则均继承；清除第395、408、409、411、414、423、418条的自引用和错误串联。

## 四、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 拒绝条件残片 | `root-904` | “有权处分”是 root-905 许可的财产资格条件，不独立成 right；并入 root-905 conditions。 |
| 拒绝纯但书并扩展引文 | `root-942`→`root-941` | “当事人另有约定的，按照其约定”并入转让许可 exceptions；root-941 corrected_quote 扩展为两句。 |
| 拒绝虚构义务 | `root-966`→`root-965` | “未通知……除外”是收取孳息权例外，不产生人民法院 duty。 |
| 拒绝重复残片 | `root-980`→`root-979` | 同一引文被切出 right 残片，由完整禁止规范 root-979 承载。 |
| 拒绝重复切片 | `root-999`→`root-998` | 同一禁止规范的动作切片，由修正后的 root-998 承载。 |
| 保留拆分 | `root-914`/`root-915` | 第396条浮动抵押设定许可与债权人优先受偿权是两类规范，分别保留。 |
| 保留独立效果 | `root-978` | 第417条新增建筑物价款无优先受偿权具有独立效果，不并入 root-977 的处分义务。 |
| 暂不进一步拆分 | `root-946`/`root-968` | 价款归属与不足清偿暂以复合 effect 承载；工程后续可拆为两个效果实例。 |

## 五、已拒绝清单

| norm_id | 原文 | 理由 |
|---|---|---|
| `civil-code-2020-a395-p0-root-904` | 第三百九十五条　债务人或者第三人有权处分的下列财产可以抵押： | 同句“有权处分”是“可以抵押”的财产资格条件，不是独立权利规范；该残片与 root-905 同 span，应拒绝，并将“债务人或者第三人有权处分”并入 root-905 的 conditions。 |
| `civil-code-2020-a406-p0-root-942` | 当事人另有约定的，按照其约定。 | “当事人另有约定的，按照其约定”是 root-941 转让许可的但书，无独立行为规范；应拒绝本 procedure 残片，并入 root-941 的 exceptions。 |
| `civil-code-2020-a412-p0-root-966` | 第四百一十二条　债务人不履行到期债务或者发生当事人约定的实现抵押权的情形，致使抵押财产被人民法院依法扣押的，自扣押之日起，抵押权人有权收取该抵押财产的天然孳息或者法定孳息，但是抵押权人未通知应当清偿法定孳息义务人的除外。 | “抵押权人未通知应当清偿法定孳息义务人的除外”是 root-965 收取孳息权的例外条件，并不产生人民法院的独立 duty；应拒绝并并入 root-965 exceptions。 |
| `civil-code-2020-a418-p0-root-980` | 第四百一十八条　以集体所有土地的使用权依法抵押的，实现抵押权后，未经法定程序，不得改变土地所有权的性质和土地用途。 | 本实例与 root-979 引文完全相同，是同一禁止规范被误切出的 right 残片；应拒绝并并入 root-979，不另设权利规范。 |
| `civil-code-2020-a426-p0-root-999` | 第四百二十六条　法律、行政法规禁止转让的动产不得出质。 | 本实例与 root-998 引文、模态相同，仅是同一禁止规范的动作切片；应拒绝重复实例，由修正后的 root-998 完整承载。 |

## 六、确认正确

- `civil-code-2020-a400-p0-root-928`：设立抵押权，当事人应当采用书面形式订立抵押合同：duty、actor=当事人、action=采用书面形式订立抵押合同、stage=general、无条件与例外、quote 准确，均正确。
- `civil-code-2020-a427-p0-root-1000`：设立质权，当事人应当采用书面形式订立质押合同：duty、actor=当事人、action=采用书面形式订立质押合同、stage=general、无条件与例外、quote 准确，均正确。

## 七、需建模口径确认（无 needs_legal_review）

本轮没有 `needs_legal_review`：100 条均可依现行民法典文本确定法律含义。以下 medium confidence 主要涉及省略主体、登记义务主体推断或阶段口径，不是实体法疑义。

| norm_id | 暂定处理 | 说明 |
|---|---|---|
| `civil-code-2020-a402-p0-root-935` | duty / 抵押权人与抵押人 / 办理抵押登记 / general | 登记义务主体在条文中省略，依抵押登记规则补为抵押权人与抵押人；原 actor=未标明过虚，动作、条件和阶段可保留。 |
| `civil-code-2020-a410-p2-root-959` | duty / 未标明 / 参照市场价格 / execution | 本条义务主体在条文中省略，且前文同时涉及抵押人与人民法院实现程序，原 actor=当事人缺少直接文本依据；暂保留“未标明”，模态、动作、条件和阶段正确。 |
| `civil-code-2020-a417-p0-root-977` | duty / 未标明 / 将该土地上新增的建筑物与建设用地使用权一并处分 / execution | 一并处分义务主体在条文中省略，暂保留“未标明”；原 general 阶段不准，且本义务并非从前句归属效果继承。 |
| `civil-code-2020-a418-p0-root-979` | prohibition / 未标明 / 改变土地所有权的性质和土地用途 / execution | 禁止改变土地所有权性质和用途的主体条文省略，暂保留未标明；原动作截断为“改变土地所”，自引用应清除，阶段应为实现抵押权后的 execution。 |
| `civil-code-2020-a420-p1-root-984` | permission / 当事人 / 转入最高额抵押担保的债权范围 / general | 既有债权经同意转入最高额抵押担保是设定阶段的许可，不是执行；原 permission、动作和条件基本正确，阶段暂改为 general。 |
| `civil-code-2020-a426-p0-root-998` | prohibition / 债务人或者第三人 / 出质 / general | 禁止出质的主体依文义补为拟出质的债务人或者第三人；“法律、行政法规”是限制来源而非主体，原 conditions 为空需补。 |

## 八、与两份历史缺陷报告的交叉核对

### 8.1 major-defects

[major-defects.md](<reviews/legal-experts/major-defects.md>) 的两项 major 分别针对劳动合同法通用赔偿责任和立法法第111条备案审查，本片没有直接重叠；但失败模式同型：

- **规范来源作主体**：本片“法律、行政法规”多处错标 actor，与立法法第111条“地方性法规、政府”被当作审查主体同源。
- **动作残片与情态误判**：本片“改变土地所”“能发生”等截断，以及“有权处分”“未通知……除外”被误作独立 right/duty，与 major-defects 所述“根据/并”残片、“需要”误作 duty 同类。
- **条件污染**：多条 conditions 重复整句、混入主体或仅留“下列”，与 major-defects 中真正触发行为丢失的问题一致；本轮已逐条重建。

### 8.2 skipped-fragments

[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) 统计的 1,009 个碎片不包含 `civil-code-2020`；inventory 中该文档 `skipped_fragments=0`。本片 100 条全部 `region=main`、`table={}`，故不涉及附件三、税率表、事故等级表或定义碎片恢复分支。

## 九、逐条覆盖索引

> 完整修正模板、applicability、引文、继承、证据和官方 URL 见 [norm-c021.jsonl](<reviews/round2/norm-review/results/norm-c021.jsonl>)。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 修正后动作/处理 |
|---:|---|---:|---|---|---|
| 1 | `a393-p4-四-901` | 393 | corrected | high | 担保物权消灭 |
| 2 | `a394-p0-root-902` | 394 | corrected | high | 就该财产优先受偿 |
| 3 | `a394-p1-root-903` | 394 | corrected | high | 债务人或者第三人为抵押人，债权人为抵押权人，提供担保的财产为抵押财产 |
| 4 | `a395-p0-root-904` | 395 | rejected | high | 拒绝：同句“有权处分”是“可以抵押”的财产资格条件，不是独立权利规范 |
| 5 | `a395-p0-root-905` | 395 | corrected | high | 将下列财产抵押 |
| 6 | `a395-p1-一-906` | 395 | corrected | high | 抵押建筑物和其他土地附着物 |
| 7 | `a395-p2-二-907` | 395 | corrected | high | 抵押建设用地使用权 |
| 8 | `a395-p3-三-908` | 395 | corrected | high | 抵押海域使用权 |
| 9 | `a395-p4-四-909` | 395 | corrected | high | 抵押生产设备、原材料、半成品、产品 |
| 10 | `a395-p5-五-910` | 395 | corrected | high | 抵押正在建造的建筑物、船舶、航空器 |
| 11 | `a395-p6-六-911` | 395 | corrected | high | 抵押交通运输工具 |
| 12 | `a395-p7-七-912` | 395 | corrected | high | 抵押其他财产 |
| 13 | `a395-p8-root-913` | 395 | corrected | high | 将前款所列财产一并抵押 |
| 14 | `a396-p0-root-914` | 396 | corrected | high | 将现有的以及将有的生产设备、原材料、半成品、产品抵押 |
| 15 | `a396-p0-root-915` | 396 | corrected | high | 就抵押财产确定时的动产优先受偿 |
| 16 | `a397-p0-root-916` | 397 | corrected | high | 该建筑物占用范围内的建设用地使用权一并抵押 |
| 17 | `a397-p0-root-917` | 397 | corrected | high | 该土地上的建筑物一并抵押 |
| 18 | `a397-p1-root-918` | 397 | corrected | high | 未抵押的财产视为一并抵押 |
| 19 | `a398-p0-root-919` | 398 | corrected | high | 单独抵押 |
| 20 | `a398-p0-root-920` | 398 | corrected | high | 其占用范围内的建设用地使用权一并抵押 |
| 21 | `a399-p0-root-921` | 399 | corrected | high | 抵押 |
| 22 | `a399-p1-一-922` | 399 | corrected | high | 抵押土地所有权 |
| 23 | `a399-p2-二-923` | 399 | corrected | high | 抵押宅基地、自留地、自留山等集体所有土地的使用权 |
| 24 | `a399-p3-三-924` | 399 | corrected | high | 抵押学校、幼儿园、医疗机构等为公益目的成立的非营利法人的教育设施、医疗卫生设施和其他公益设施 |
| 25 | `a399-p4-四-925` | 399 | corrected | high | 抵押所有权、使用权不明或者有争议的财产 |
| 26 | `a399-p5-五-926` | 399 | corrected | high | 抵押依法被查封、扣押、监管的财产 |
| 27 | `a399-p6-六-927` | 399 | corrected | high | 抵押其他财产 |
| 28 | `a400-p0-root-928` | 400 | confirmed_correct | high | 确认正确 |
| 29 | `a400-p1-root-929` | 400 | corrected | high | 抵押合同一般包括下列条款 |
| 30 | `a400-p2-一-930` | 400 | corrected | high | 被担保债权的种类和数额 |
| 31 | `a400-p3-二-931` | 400 | corrected | high | 债务人履行债务的期限 |
| 32 | `a400-p4-三-932` | 400 | corrected | high | 抵押财产的名称、数量等情况 |
| 33 | `a400-p5-四-933` | 400 | corrected | high | 担保的范围 |
| 34 | `a401-p0-root-934` | 401 | corrected | high | 约定债务人不履行到期债务时抵押财产归债权人所有 |
| 35 | `a402-p0-root-935` | 402 | corrected | medium | 办理抵押登记 |
| 36 | `a402-p0-root-936` | 402 | corrected | high | 抵押权自登记时设立 |
| 37 | `a403-p0-root-937` | 403 | corrected | high | 抵押权自抵押合同生效时设立 |
| 38 | `a403-p0-root-938` | 403 | corrected | high | 对抗善意第三人 |
| 39 | `a404-p0-root-939` | 404 | corrected | high | 对抗正常经营活动中已经支付合理价款并取得抵押财产的买受人 |
| 40 | `a405-p0-root-940` | 405 | corrected | high | 原租赁关系不受该抵押权的影响 |
| 41 | `a406-p0-root-941` | 406 | corrected | high | 转让抵押财产 |
| 42 | `a406-p0-root-942` | 406 | rejected | high | 拒绝：“当事人另有约定的，按照其约定”是 root-941 转让许可的但书，无独立行为规范 |
| 43 | `a406-p0-root-943` | 406 | corrected | high | 抵押权不受影响 |
| 44 | `a406-p1-root-944` | 406 | corrected | high | 及时通知抵押权人 |
| 45 | `a406-p1-root-945` | 406 | corrected | high | 请求抵押人将转让所得的价款向抵押权人提前清偿债务或者提存 |
| 46 | `a406-p1-root-946` | 406 | corrected | high | 转让的价款超过债权数额的部分归抵押人所有，不足部分由债务人清偿 |
| 47 | `a407-p0-root-947` | 407 | corrected | high | 使抵押权与债权分离而单独转让或者作为其他债权的担保 |
| 48 | `a407-p0-root-948` | 407 | corrected | high | 担保该债权的抵押权一并转让 |
| 49 | `a408-p0-root-949` | 408 | corrected | high | 请求抵押人停止其行为 |
| 50 | `a408-p0-root-950` | 408 | corrected | high | 请求恢复抵押财产的价值或者提供与减少的价值相应的担保 |
| 51 | `a408-p0-root-951` | 408 | corrected | high | 请求债务人提前清偿债务 |
| 52 | `a409-p0-root-952` | 409 | corrected | high | 放弃抵押权或者抵押权的顺位 |
| 53 | `a409-p0-root-953` | 409 | corrected | high | 协议变更抵押权顺位以及被担保的债权数额等内容 |
| 54 | `a409-p0-root-954` | 409 | corrected | high | 对其他抵押权人产生不利影响 |
| 55 | `a409-p1-root-955` | 409 | corrected | high | 在抵押权人丧失优先受偿权益的范围内免除担保责任 |
| 56 | `a410-p0-root-956` | 410 | corrected | high | 与抵押人协议以抵押财产折价或者以拍卖、变卖该抵押财产所得的价款优先受偿 |
| 57 | `a410-p0-root-957` | 410 | corrected | high | 请求人民法院撤销该协议 |
| 58 | `a410-p1-root-958` | 410 | corrected | high | 请求人民法院拍卖、变卖抵押财产 |
| 59 | `a410-p2-root-959` | 410 | corrected | medium | 参照市场价格 |
| 60 | `a411-p0-root-960` | 411 | corrected | high | 抵押财产自下列情形之一发生时确定 |
| 61 | `a411-p1-一-961` | 411 | corrected | high | 抵押财产自下列情形之一发生时确定 |
| 62 | `a411-p2-二-962` | 411 | corrected | high | 抵押财产自下列情形之一发生时确定 |
| 63 | `a411-p3-三-963` | 411 | corrected | high | 抵押财产自下列情形之一发生时确定 |
| 64 | `a411-p4-四-964` | 411 | corrected | high | 抵押财产自下列情形之一发生时确定 |
| 65 | `a412-p0-root-965` | 412 | corrected | high | 收取该抵押财产的天然孳息或者法定孳息 |
| 66 | `a412-p0-root-966` | 412 | rejected | high | 拒绝：“抵押权人未通知应当清偿法定孳息义务人的除外”是 root-965 收取孳息权的例外条件，并不产生人民法院的独立 duty |
| 67 | `a412-p1-root-967` | 412 | corrected | high | 先充抵收取孳息的费用 |
| 68 | `a413-p0-root-968` | 413 | corrected | high | 其价款超过债权数额的部分归抵押人所有，不足部分由债务人清偿 |
| 69 | `a414-p0-root-969` | 414 | corrected | high | 拍卖、变卖抵押财产所得的价款依照下列规定清偿 |
| 70 | `a414-p1-一-970` | 414 | corrected | high | 按照登记的时间先后确定清偿顺序 |
| 71 | `a414-p2-二-971` | 414 | corrected | high | 抵押权已经登记的先于未登记的受偿 |
| 72 | `a414-p3-三-972` | 414 | corrected | high | 按照债权比例清偿 |
| 73 | `a414-p4-root-973` | 414 | corrected | high | 清偿顺序参照适用前款规定 |
| 74 | `a415-p0-root-974` | 415 | corrected | high | 按照登记、交付的时间先后确定清偿顺序 |
| 75 | `a416-p0-root-975` | 416 | corrected | high | 优先于抵押物买受人的其他担保物权人受偿 |
| 76 | `a417-p0-root-976` | 417 | corrected | high | 该土地上新增的建筑物不属于抵押财产 |
| 77 | `a417-p0-root-977` | 417 | corrected | medium | 将该土地上新增的建筑物与建设用地使用权一并处分 |
| 78 | `a417-p0-root-978` | 417 | corrected | high | 无权就新增建筑物所得的价款优先受偿 |
| 79 | `a418-p0-root-979` | 418 | corrected | medium | 改变土地所有权的性质和土地用途 |
| 80 | `a418-p0-root-980` | 418 | rejected | high | 拒绝：本实例与 root-979 引文完全相同，是同一禁止规范被误切出的 right 残片 |
| 81 | `a419-p0-root-981` | 419 | corrected | high | 在主债权诉讼时效期间行使抵押权 |
| 82 | `a419-p0-root-982` | 419 | corrected | high | 抵押权不予保护 |
| 83 | `a420-p0-root-983` | 420 | corrected | high | 在最高债权额限度内就该担保财产优先受偿 |
| 84 | `a420-p1-root-984` | 420 | corrected | medium | 转入最高额抵押担保的债权范围 |
| 85 | `a421-p0-root-985` | 421 | corrected | high | 转让最高额抵押权 |
| 86 | `a422-p0-root-986` | 422 | corrected | high | 通过协议变更债权确定的期间、债权范围以及最高债权额 |
| 87 | `a422-p0-root-987` | 422 | corrected | high | 对其他抵押权人产生不利影响 |
| 88 | `a423-p0-root-988` | 423 | corrected | high | 抵押权人的债权确定 |
| 89 | `a423-p1-一-989` | 423 | corrected | high | 抵押权人的债权确定 |
| 90 | `a423-p2-二-990` | 423 | corrected | high | 抵押权人的债权确定 |
| 91 | `a423-p3-三-991` | 423 | corrected | high | 抵押权人的债权确定 |
| 92 | `a423-p4-四-992` | 423 | corrected | high | 抵押权人的债权确定 |
| 93 | `a423-p5-五-993` | 423 | corrected | high | 抵押权人的债权确定 |
| 94 | `a423-p6-六-994` | 423 | corrected | high | 抵押权人的债权确定 |
| 95 | `a424-p0-root-995` | 424 | corrected | high | 除适用本节规定外，适用本章第一节的有关规定 |
| 96 | `a425-p0-root-996` | 425 | corrected | high | 就该动产优先受偿 |
| 97 | `a425-p1-root-997` | 425 | corrected | high | 债务人或者第三人为出质人，债权人为质权人，交付的动产为质押财产 |
| 98 | `a426-p0-root-998` | 426 | corrected | medium | 出质 |
| 99 | `a426-p0-root-999` | 426 | rejected | high | 拒绝：本实例与 root-998 引文、模态相同，仅是同一禁止规范的动作切片 |
| 100 | `a427-p0-root-1000` | 427 | confirmed_correct | high | 确认正确 |

## 十、置信度与限制

- **high 94 条**：主体、动作、条件、阶段或例外可由条文直接验证。
- **medium 6 条**：主要为省略主体、第402条登记义务主体推断、第420条第二款阶段口径及第426条拟出质主体推断。
- **low 0 条**：无。
- 限制：只复核分配的 100 个实例，不推断民法典其他未分配实例或全库缺陷率。所有可落地修正以 [norm-c021.jsonl](<reviews/round2/norm-review/results/norm-c021.jsonl>) 为准。
