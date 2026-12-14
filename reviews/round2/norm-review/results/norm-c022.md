# norm-c022 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c022.jsonl](<reviews/round2/norm-review/slices-compact/norm-c022.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国民法典》（`civil-code-2020`，2020 年公布，2021 年 1 月 1 日施行，仓内标记为现行有效）第四百二十七条至第四百六十九条，实例序号 1001—1100。
- 原文依据：[civil-code-2020.json](<data/normalized/civil-code-2020.json>)。100/100 条原 `quote` 均为对应条文的逐字连续子串；100 个 `norm_id` 均与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 唯一对应，slice 与 inventory 的模板、span、applicability、继承和 table 字段共 1,300 项比对无不一致。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告均未直接覆盖民法典本片；本片仍出现其揭示的同型系统缺陷，详见第八节。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中 `civil-code-2020` 的 `skipped_fragments` 为 0，不涉及附件/附表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf>)。本轮未修改 inventory、黄金集、源码或 Lean 文件。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；纯但书、重复残片不独立成规范，列表分项继承主干模态，法律效果不冒充程序动作。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 2 | 2% |
| corrected | 94 | 94% |
| rejected | 4 | 4% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 92，medium 8，low 0**。

原引文 100/100 准确，故 `corrected_quote` 均为 null。94 个 corrected 行均给出完整 `corrected_template` 与 `corrected_applicability`；需要修正继承时给出 `corrected_inherited_from`。

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 27 | `other`/`procedure` 泛化，权利、禁止、法律效果、定义、责任误判 |
| actor_role | 78 | 质权人、出质人、债务人、担保人、留置权人、占有人等主体遗漏或法规文本错作主体 |
| action_key | 61 | 条号/序号残留、连接词截断、但书混入、责任触发行为缺失 |
| stage | 21 | 交付/设立误作 service，实现质权、占有保护与一般法律效果混用 |
| conditions | 81 | “下列”占位、整句重复、主体混入、跨句触发前提丢失 |
| exceptions | 3 | 但书未入例外、纯但书独立成例、附随义务误作例外 |
| time_scope | 8 | 届满后、交付/登记时、一年起算点、六十日以上等不完整 |
| inherited_from | 29 | 自引用、错误串联、列表分项未直接继承主干、并列规则错误继承 |
| consequence | 16 | 责任后果与触发行为混杂，或法律效果未单列 |

## 三、主要缺陷与修正

### 3.1 模态与主体

- 第 428 条届前流质约定改为 `prohibition`；第 429、441、443—445、457、462、465 条等设立、消灭、约束力规则改为 `effect`；第 464、469 条定义句改为 `definition`。
- 第 431、432、434、437、451、459、461 条责任实例补全质权人、留置权人、恶意占有人等主体，并把触发行为纳入 `action_key`，不再以通用“赔偿”作为规则身份。
- “法律”“行政法规”在许可依据、法律保留和适用指引中不再充当行为主体；第 440 条第（七）项、第 449 条、第 458 条、第 468 条等已纠正。

### 3.2 动作、条件与例外

- 清除条号、分项序号及“也”“并”等残片；第 436、453 条两个实现方式保留拆分，但动作和主体分别修正。
- 第 433 条第二分句补承前句“不可归责事由＋毁损/价值减少＋危害权利”前提；第 437 条第二款责任区分“请求及时行使”与“请求法院拍卖”，不再错误继承。
- 第 430、435、443—445、465、468 条但书进入 `exceptions`，主规则 `priority` 留空；第 460 条后句是权利人支付义务，不作为纯例外。
- 第 453 条 `time_scope` 修正为“六十日以上”；第 462 条修正为“自侵占发生之日起一年内”；第 437、454 条补“债务履行期限届满后”。

### 3.3 阶段与继承

- 质权设立、留置权消灭、合同约束力等一般法律效果使用 `general`；实现质权、留置财产折价拍卖使用 `execution`；占有保护、返还、赔偿请求使用 `review`。
- 第 427、440 条列表分项直接继承各自主干，不再逐项串联；第 453 条价格参照义务同时继承折价与拍卖变卖两种方式。
- 清除第 433、440、447、449、453 条重复实例及 `root-1067` 自引用；第 432、462、464、468 条错误或遗漏的继承已修正。

## 四、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 保留拆分 | `root-1022`/`root-1023` | 折价协议与拍卖变卖价款优先受偿两个权限分例，主体均为质权人 |
| 保留拆分 | `root-1054`/`root-1055` | 留置权限与优先受偿权利分例 |
| 保留拆分 | `root-1067`/`root-1068` | 折价与拍卖变卖优先受偿两个权限分例 |
| 拒绝重复残片 | `root-1015` | 与 `root-1016` 同引文，截断在“质权人”且模态错误 |
| 拒绝重复残片 | `root-1031` | 与 `root-1032` 同引文，“有权处分的下列权利”不是独立动作且自引用 |
| 拒绝纯但书并合并 | `root-1042` | 法定保留并入 `root-1040`/`root-1041` 的 exceptions |
| 拒绝重复残片 | `root-1058` | 与 `root-1059` 同引文，主体和动作均错误 |
| 暂保留复合效果 | `root-1028` | 价款归属与不足清偿同属债务人相关效果，建议后续拆两条 |
| 建议补拆 | `root-1095` | 同句前段“适用本编通则”为独立强制效果，本行仅承载“可以参照适用” |

## 五、已拒绝清单

| norm_id | 原文 | 理由 |
|---|---|---|
| `civil-code-2020-a433-p0-root-1015` | 第四百三十三条　因不可归责于质权人的事由可能使质押财产毁损或者价值明显减少，足以危害质权人权利的，质权人有权请求出质人提供相应的担保； | 与root-1016同一引文、同一span，action_text截断在“质权人”，且把“不可归责于质权人”误判为prohibition；这是重复残片，拒绝，完整权利规则由root-1016承载。 |
| `civil-code-2020-a440-p0-root-1031` | 第四百四十条　债务人或者第三人有权处分的下列权利可以出质： | 与root-1032同一引文、同一span；本条只切出“有权处分的下列权利”并误标right、自引用，是重复残片。完整许可规则由root-1032承载。 |
| `civil-code-2020-a441-p0-root-1042` | 法律另有规定的，依照其规定。 | “法律另有规定的，依照其规定”是无独立主体、动作的法定保留条款；应作为exceptions并入root-1040/1041，不宜独立成procedure规范。 |
| `civil-code-2020-a449-p0-root-1058` | 第四百四十九条　法律规定或者当事人约定不得留置的动产，不得留置。 | 与root-1059同一引文、同一span；本实例把“法律”误作主体且动作截为“留置的动产”，是重复残片。完整禁止规则由root-1059承载。 |

## 六、需工程修复清单

1. **主体词表与复合主体**：补充质权人、出质人、债务人、其他担保人、留置权人、占有人、恶意占有人等；禁止把“法律”“行政法规”等规范来源当作 actor。
2. **列表继承**：第 427、440 条分项应直接继承 chapeau，而不是继承上一分项；第 440 条 chapeau 与第（七）项尤其要避免法规文本作主体。
3. **模态分类**：区分 `effect`、`definition`、`right`、`prohibition`、`liability` 与 `procedure`；不得把登记设立、权利消灭、合同约束力泛化为 other/procedure。
4. **责任规则身份**：第 431、432、434、437、451、459、461 条必须采用“责任主体＋触发行为＋损害/后果＋阶段”，通用“赔偿”不得单独成为 action_key。
5. **动作清洗**：去条号、分项序号、尾部“也/并”及但书；第 436、453 条已有正确拆分方向，但需修复主体和残片。
6. **条件与跨句继承**：删除“下列”占位和整句重复；第 433、437 条应保留跨句触发前提，不能只保留末句主体。
7. **例外与附随义务**：但书进入 exceptions；第 460 条后段是独立支付义务，不应简单标为 exception；第 441 条法定保留应合并而非独立成规范。
8. **阶段**：设立/消灭/约束力用 general，实现质权用 execution，占有保护请求用 review；交付、登记不当然等于 service。
9. **期间**：保留起算点和“以上/以内”等端点，特别是第 453 条“六十日以上”和第 462 条“自侵占发生之日起一年内”。
10. **去重与自引用**：同一 span 的重复残片应拒绝；列表、并列权限和独立请求权不得错误串联或自引用。
11. **召回缺口**：本切片未含第 427 条第一句“设立质权应当采用书面形式”、第 467 条前段“适用本编通则”、第 469 条第三款数据电文视为书面形式；应在全库召回复核中补查，不能由本 100 条结果推定已覆盖。
12. **span/hash 维护**：本轮无引文修正；若后续合并但书、补拆复合规范或新增缺失实例，必须同步更新 source span 与 quote_sha256。

## 七、需仲裁清单（无 needs_legal_review）

本轮没有 `needs_legal_review`：100 条均可依现行民法典文本确定法律含义。以下 8 条为 medium confidence，属于省略主体或复合规范的建模口径，建议首席复核确认：

| norm_id | 暂定处理 | 备选/后续 |
|---|---|---|
| `civil-code-2020-a428-p0-root-1007` | prohibition / 质权人、出质人 / 届前流质约定 | 如建模体系把“只能依法优先受偿”单列为法律效果，可再拆一条 effect；本行已把后果放入 consequence。 |
| `civil-code-2020-a438-p0-root-1028` | effect / 出质人、债务人 / 复合价款效果 | 建议拆为“超过部分归出质人”与“不足部分由债务人清偿”两条。 |
| `civil-code-2020-a439-p1-root-1030` | procedure / 未标明 / 参照适用最高额质权规则 | 主体条文省略；若体系要求，可标“最高额质权当事人”而非未标明。 |
| `civil-code-2020-a464-p1-root-1089` | permission / 未标明 / 参照适用合同编 | 实际适用主体通常是裁判/适用法律者；是否改标“人民法院、仲裁机构”需体系统一。 |
| `civil-code-2020-a467-p0-root-1095` | permission / 未标明 / 参照适用最相类似合同 | 同句前段强制适用通则尚未成例，建议新增 effect/procedure；本行只承载可以参照适用。 |
| `civil-code-2020-a467-p1-root-1096` | procedure / 当事人 / 适用中国法律 | 涉外合同法律适用的 actor 也可标“未标明”；阶段 general 已排除执行误标。 |
| `civil-code-2020-a468-p0-root-1097` | procedure / 未标明 / 适用债权债务关系法律 | 实际适用主体省略；与第 464 条参照适用规则保持同一 actor 口径。 |
| `civil-code-2020-a468-p0-root-1098` | procedure / 未标明 / 适用合同编通则 | 主体省略；性质不能适用已作为 exception，主规则 priority 留空。 |

## 八、与两份历史缺陷报告的交叉核对

### 8.1 major-defects

[major-defects.md](<reviews/legal-experts/major-defects.md>) 的两项 major 分别针对劳动合同法通用赔偿责任和立法法第 111 条备案审查，本片没有直接重叠；但失败模式同型：

- **法规文本作主体**：本片“法律”“行政法规”错标 actor，与立法法第 111 条“地方性法规、政府”被当作审查主体同源。
- **动作残片**：本片“也”“并”“处分的下列权利”“利凭证的……”等截断，与“根据/并”残片同型。
- **责任身份过粗**：本片通用“赔偿·质权人/留置权人……”未含完整触发行为，已按责任主体＋违法行为/违约行为＋损害后果重建。
- **条件丢失**：第 433、437 条跨句前提缺失，与 major 报告所述分句条件丢失前句触发行为一致。

### 8.2 skipped-fragments

[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) 统计的 1,009 个碎片不包含 `civil-code-2020`；inventory 中该文档 `skipped_fragments=0`。本片 100 条全部 `region=main`、`table={}`，故无需触发附件三、税率表、事故等级表或定义碎片恢复分支。但本片仍按“规范优先于结构噪声”处理列表分项，并把纯但书/重复残片分离，避免以结构理由保留非规范。

## 九、逐条覆盖索引

> 完整修正模板、applicability、继承、证据和官方 URL 见 [norm-c022.jsonl](<reviews/round2/norm-review/results/norm-c022.jsonl>)。下表覆盖全部 100 条，顺序与输入一致。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 修正后动作/处理 |
|---:|---|---:|---|---|---|
| 1 | `a427-p1-root-1001` | 427 | corrected | high | 质押合同的一般内容 |
| 2 | `a427-p2-一-1002` | 427 | corrected | high | 被担保债权的种类和数额 |
| 3 | `a427-p3-二-1003` | 427 | corrected | high | 债务人履行债务的期限 |
| 4 | `a427-p4-三-1004` | 427 | corrected | high | 质押财产的名称、数量等情况 |
| 5 | `a427-p5-四-1005` | 427 | corrected | high | 担保的范围 |
| 6 | `a427-p6-五-1006` | 427 | corrected | high | 质押财产交付的时间、方式 |
| 7 | `a428-p0-root-1007` | 428 | corrected | medium | 约定债务人不履行到期债务时质押财产归债权人所有 |
| 8 | `a429-p0-root-1008` | 429 | corrected | high | 质权自出质人交付质押财产时设立 |
| 9 | `a430-p0-root-1009` | 430 | corrected | high | 收取质押财产的孳息 |
| 10 | `a430-p1-root-1010` | 430 | corrected | high | 先充抵收取孳息的费用 |
| 11 | `a431-p0-root-1011` | 431 | corrected | high | 擅自使用、处分质押财产造成损害·承担赔偿责任 |
| 12 | `a432-p0-root-1012` | 432 | corrected | high | 妥善保管质押财产 |
| 13 | `a432-p0-root-1013` | 432 | corrected | high | 保管不善致使质押财产毁损、灭失·承担赔偿责任 |
| 14 | `a432-p1-root-1014` | 432 | corrected | high | 请求质权人将质押财产提存或者请求提前清偿债务并返还质押财产 |
| 15 | `a433-p0-root-1015` | 433 | rejected | high | 拒绝：与root-1016同一引文、同一span，action_text截断在“质权人”，且把“不可归责于质权人”误判为prohibition |
| 16 | `a433-p0-root-1016` | 433 | corrected | high | 请求出质人提供相应的担保 |
| 17 | `a433-p0-root-1017` | 433 | corrected | high | 拍卖、变卖质押财产并与出质人协议将拍卖、变卖所得的价款提前清偿债务或者提存 |
| 18 | `a434-p0-root-1018` | 434 | corrected | high | 未经出质人同意转质造成质押财产毁损、灭失·承担赔偿责任 |
| 19 | `a435-p0-root-1019` | 435 | corrected | high | 放弃质权 |
| 20 | `a435-p0-root-1020` | 435 | corrected | high | 在质权人丧失优先受偿权益的范围内免除担保责任 |
| 21 | `a436-p0-root-1021` | 436 | corrected | high | 返还质押财产 |
| 22 | `a436-p1-root-1022` | 436 | corrected | high | 与出质人协议以质押财产折价 |
| 23 | `a436-p1-root-1023` | 436 | corrected | high | 就拍卖、变卖质押财产所得的价款优先受偿 |
| 24 | `a436-p2-root-1024` | 436 | corrected | high | 参照市场价格 |
| 25 | `a437-p0-root-1025` | 437 | corrected | high | 请求质权人在债务履行期限届满后及时行使质权 |
| 26 | `a437-p0-root-1026` | 437 | corrected | high | 请求人民法院拍卖、变卖质押财产 |
| 27 | `a437-p1-root-1027` | 437 | corrected | high | 怠于行使质权造成出质人损害·承担赔偿责任 |
| 28 | `a438-p0-root-1028` | 438 | corrected | medium | 质押财产价款超过债权数额的部分归出质人所有不足部分由债务人清偿 |
| 29 | `a439-p0-root-1029` | 439 | corrected | high | 协议设立最高额质权 |
| 30 | `a439-p1-root-1030` | 439 | corrected | medium | 参照适用本编第十七章第二节的有关规定 |
| 31 | `a440-p0-root-1031` | 440 | rejected | high | 拒绝：与root-1032同一引文、同一span |
| 32 | `a440-p0-root-1032` | 440 | corrected | high | 以有权处分的权利出质 |
| 33 | `a440-p1-一-1033` | 440 | corrected | high | 以汇票、本票、支票出质 |
| 34 | `a440-p2-二-1034` | 440 | corrected | high | 以债券、存款单出质 |
| 35 | `a440-p3-三-1035` | 440 | corrected | high | 以仓单、提单出质 |
| 36 | `a440-p4-四-1036` | 440 | corrected | high | 以可以转让的基金份额、股权出质 |
| 37 | `a440-p5-五-1037` | 440 | corrected | high | 以可以转让的注册商标专用权、专利权、著作权等知识产权中的财产权出质 |
| 38 | `a440-p6-六-1038` | 440 | corrected | high | 以现有的以及将有的应收账款出质 |
| 39 | `a440-p7-七-1039` | 440 | corrected | high | 以法律、行政法规规定可以出质的其他财产权利出质 |
| 40 | `a441-p0-root-1040` | 441 | corrected | high | 质权自权利凭证交付质权人时设立 |
| 41 | `a441-p0-root-1041` | 441 | corrected | high | 没有权利凭证的质权自办理出质登记时设立 |
| 42 | `a441-p0-root-1042` | 441 | rejected | high | 拒绝：“法律另有规定的，依照其规定”是无独立主体、动作的法定保留条款 |
| 43 | `a442-p0-root-1043` | 442 | corrected | high | 兑现或者提货并与出质人协议将兑现的价款或者提取的货物提前清偿债务或者提存 |
| 44 | `a443-p0-root-1044` | 443 | corrected | high | 质权自办理出质登记时设立 |
| 45 | `a443-p1-root-1045` | 443 | corrected | high | 转让基金份额、股权 |
| 46 | `a443-p1-root-1046` | 443 | corrected | high | 向质权人提前清偿债务或者提存 |
| 47 | `a444-p0-root-1047` | 444 | corrected | high | 质权自办理出质登记时设立 |
| 48 | `a444-p1-root-1048` | 444 | corrected | high | 转让或者许可他人使用知识产权中的财产权 |
| 49 | `a444-p1-root-1049` | 444 | corrected | high | 向质权人提前清偿债务或者提存 |
| 50 | `a445-p0-root-1050` | 445 | corrected | high | 质权自办理出质登记时设立 |
| 51 | `a445-p1-root-1051` | 445 | corrected | high | 转让应收账款 |
| 52 | `a445-p1-root-1052` | 445 | corrected | high | 向质权人提前清偿债务或者提存 |
| 53 | `a446-p0-root-1053` | 446 | corrected | high | 适用本章第一节的有关规定 |
| 54 | `a447-p0-root-1054` | 447 | corrected | high | 留置已经合法占有的债务人的动产 |
| 55 | `a447-p0-root-1055` | 447 | corrected | high | 就该动产优先受偿 |
| 56 | `a447-p1-root-1056` | 447 | corrected | high | 债权人为留置权人占有的动产为留置财产 |
| 57 | `a448-p0-root-1057` | 448 | corrected | high | 使留置的动产与债权属于同一法律关系 |
| 58 | `a449-p0-root-1058` | 449 | rejected | high | 拒绝：与root-1059同一引文、同一span |
| 59 | `a449-p0-root-1059` | 449 | corrected | high | 留置法律规定或者当事人约定不得留置的动产 |
| 60 | `a450-p0-root-1060` | 450 | corrected | high | 使留置财产的价值相当于债务的金额 |
| 61 | `a451-p0-root-1061` | 451 | corrected | high | 妥善保管留置财产 |
| 62 | `a451-p0-root-1062` | 451 | corrected | high | 保管不善致使留置财产毁损、灭失·承担赔偿责任 |
| 63 | `a452-p0-root-1063` | 452 | corrected | high | 收取留置财产的孳息 |
| 64 | `a452-p1-root-1064` | 452 | corrected | high | 先充抵收取孳息的费用 |
| 65 | `a453-p0-root-1065` | 453 | corrected | high | 约定留置财产后的债务履行期限 |
| 66 | `a453-p0-root-1066` | 453 | corrected | high | 给债务人六十日以上履行债务的期限 |
| 67 | `a453-p0-root-1067` | 453 | corrected | high | 与债务人协议以留置财产折价 |
| 68 | `a453-p0-root-1068` | 453 | corrected | high | 就拍卖、变卖留置财产所得的价款优先受偿 |
| 69 | `a453-p1-root-1069` | 453 | corrected | high | 参照市场价格 |
| 70 | `a454-p0-root-1070` | 454 | corrected | high | 请求留置权人在债务履行期限届满后行使留置权 |
| 71 | `a454-p0-root-1071` | 454 | corrected | high | 请求人民法院拍卖、变卖留置财产 |
| 72 | `a455-p0-root-1072` | 455 | corrected | high | 留置财产价款超过债权数额的部分归债务人所有不足部分由债务人清偿 |
| 73 | `a456-p0-root-1073` | 456 | corrected | high | 就同一动产优先受偿 |
| 74 | `a457-p0-root-1074` | 457 | corrected | high | 留置权消灭 |
| 75 | `a458-p0-root-1075` | 458 | corrected | high | 按照合同约定确定占有不动产或者动产的使用、收益、违约责任等 |
| 76 | `a458-p0-root-1076` | 458 | corrected | high | 依照有关法律规定 |
| 77 | `a459-p0-root-1077` | 459 | corrected | high | 使用占有的不动产或者动产造成损害·承担赔偿责任 |
| 78 | `a460-p0-root-1078` | 460 | corrected | high | 请求返还原物及其孳息 |
| 79 | `a460-p0-root-1079` | 460 | corrected | high | 支付善意占有人因维护该不动产或者动产支出的必要费用 |
| 80 | `a461-p0-root-1080` | 461 | corrected | high | 将因毁损、灭失取得的保险金、赔偿金或者补偿金等返还给权利人 |
| 81 | `a461-p0-root-1081` | 461 | corrected | high | 损害未得到足够弥补·赔偿损失 |
| 82 | `a462-p0-root-1082` | 462 | corrected | high | 请求返还原物 |
| 83 | `a462-p0-root-1083` | 462 | corrected | high | 请求排除妨害或者消除危险 |
| 84 | `a462-p0-root-1084` | 462 | corrected | high | 依法请求损害赔偿 |
| 85 | `a462-p1-root-1085` | 462 | corrected | high | 返还原物的请求权消灭 |
| 86 | `a463-p0-root-1086` | 463 | corrected | high | 调整因合同产生的民事关系 |
| 87 | `a464-p0-root-1087` | 464 | corrected | high | 合同是民事主体之间设立、变更、终止民事法律关系的协议 |
| 88 | `a464-p1-root-1088` | 464 | corrected | high | 适用有关该身份关系的法律规定 |
| 89 | `a464-p1-root-1089` | 464 | corrected | medium | 根据其性质参照适用本编规定 |
| 90 | `a465-p0-root-1090` | 465 | corrected | high | 依法成立的合同受法律保护 |
| 91 | `a465-p1-root-1091` | 465 | corrected | high | 依法成立的合同仅对当事人具有法律约束力 |
| 92 | `a466-p0-root-1092` | 466 | confirmed_correct | high | 确认正确：依据本法第一百四十二条第一款的规定确定争议条款的含义 |
| 93 | `a466-p1-root-1093` | 466 | corrected | high | 对各文本使用的词句推定具有相同含义 |
| 94 | `a466-p1-root-1094` | 466 | corrected | high | 根据合同的相关条款、性质、目的以及诚信原则等予以解释 |
| 95 | `a467-p0-root-1095` | 467 | corrected | medium | 参照适用本编或者其他法律最相类似合同的规定 |
| 96 | `a467-p1-root-1096` | 467 | corrected | medium | 适用中华人民共和国法律 |
| 97 | `a468-p0-root-1097` | 468 | corrected | medium | 适用有关该债权债务关系的法律规定 |
| 98 | `a468-p0-root-1098` | 468 | corrected | medium | 适用本编通则的有关规定 |
| 99 | `a469-p0-root-1099` | 469 | confirmed_correct | high | 确认正确：采用书面形式、口头形式或者其他形式 |
| 100 | `a469-p1-root-1100` | 469 | corrected | high | 书面形式是合同书、信件、电报、电传、传真等可以有形地表现所载内容的形式 |

## 十、限制

- 本轮只复核分配的 100 个实例，不对该法其他条文、其他文档或全库缺陷率作推断。
- 第 427、467、469 条存在本切片外的规范内容，已在工程修复清单中标注为召回缺口；未擅自新增实例或修改 inventory。
- 所有可落地修正以 [norm-c022.jsonl](<reviews/round2/norm-review/results/norm-c022.jsonl>) 的 `corrected_template` / `corrected_applicability` / `corrected_inherited_from` 为准。
