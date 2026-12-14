# norm-c214 规范实例复核报告

复核对象：`reviews/round2/norm-review/slices-compact/norm-c214.jsonl` 的 **100** 个规范实例，覆盖三部行政法规：

1. 《放射性同位素与射线装置安全和防护条例》第61—69条，20条；
2. 《国务院关于鼓励外商投资的规定》第1—22条，48条；
3. 《民用爆炸物品安全管理条例》第1—12条，32条。

## 一、范围、方法与校验

- 逐条读取 slice，并与 `data/semantic/inventory_v2.json` 的对应实体、`data/normalized/<document-id>.json` 的条文原文比对。100个 `norm_id` 均唯一且在 inventory 中精确命中；slice 的模态、主体、动作、阶段、条件、例外、时间范围、继承和 table 与 inventory 一致。
- 100/100 quote 均为对应 normalized 条文的逐字连续引文；inventory 的文章级 `start/end` 偏移与 quote 完全吻合。本片无需 `corrected_quote`。
- 本片全部 `region=main`、`table={}`；三部文档在 inventory 中 `skipped_fragments` 均为0，故不涉及 `skipped-fragments.md/json` 所述附件、税率表、事故表误隔离问题。
- 已读取 `major-defects.md/json` 与 `skipped-fragments.md/json`。major-defects 直接针对劳动合同法和立法法，不适用于本片；但其“条件丢失前句触发行为、对象/法文本误作主体、动作残片、列表项错误继承”的共性在本片多处复现，已按同一口径修正。
- 官方文本 URL 取自 normalized 文档的 `source.detail_url`：
  - 放射性同位素与射线装置安全和防护条例：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f412c3e031b23
  - 国务院关于鼓励外商投资的规定：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f41348bc71d01
  - 民用爆炸物品安全管理条例：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f4136f7ed1d4f

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 3 |
| corrected | 95 |
| rejected | 2 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 90 |
| medium | 10 |
| low | 0 |

95个 corrected 实例的字段修正数如下（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 41 |
| actor_role | 77 |
| action_key | 74 |
| stage | 22 |
| conditions | 83 |
| exceptions | 4 |
| time_scope | 7 |
| consequence | 5 |
| priority | 3 |
| inherited_from | 29 |
| quote | 0 |
| table | 0 |

## 三、主要缺陷与处理

### 3.1 主体错标

- 第61条将公安机关误作吊证、刑责和民事责任主体；实际主体依次为原发证机关、未明示刑责追诉主体、辐射事故民事责任主体。
- 第62、64条将受罚单位或县级以上地方主管部门误作行为主体；应为原发证机关、省自治区直辖市人民政府。
- 第68条“辐射事故”定义把受到照射的“人员”误作定义主体；定义主体应未标明。
- 外商投资规定第5—7条把受益企业误作提供条件、贷款和免税主体；第17条把审批对象企业误作审批机关；第18条把被确认企业误作确认机关。
- 民用爆炸物品条例第3、5、6、8、11条普遍存在“任何单位或者个人”只剩“个人”、义务主体“未标明”、列表项把国家/法律/人员误作主体等问题。

### 3.2 模态与阶段

- 吊证、暂扣吊销、治安处罚由 `other` 改为 `penalty`；生效、废止由 `other` 改为 `effect`；税收优惠和免税改为 `right`；许可条件总括及分项统一为 `duty/pre_decision`。
- 第68条引导标题拒绝；七个定义保留，但清除定义项之间的伪继承。
- 适用范围、转致条款、定义、目的、权力配置等由 `execution` 或含混阶段改为 `general`；审批、许可申请、查处分别使用 `decision`、`pre_decision`、`investigation`。

### 3.3 条件、例外、时间与继承

- 第61条各后果只继承“违反本条例规定，造成辐射事故”这一共同触发基础，不再把吊证、治安处罚等前句后果串联为刑事责任条件。
- 第3条但书、第4条繁华地段排除、第11条原油成品油排除、第19条特别适用条款排除均重建为 `exceptions`，并标 `priority=exception`。
- 第4条“一定期限内”、第12条“每半年”、第17条“三个月”、第18条“下一年度内”、第22条“发布之日起”等时间范围补齐或精确化。
- 外商投资规定第8条第二款继承第8条前款条件；第13条内销义务继承进口料件范围；第15条连续权利/许可继承前句主体和合同范围；第4条费率分项继承总括计收规则。
- 民用爆炸物品条例第2、5、6条清除跨款错误继承；第11条六个分项统一继承许可条件总括句。

### 3.4 拆分、合并与拒绝

- **拒绝2条**：放射性条例第68条定义引导标题 `a68-p0-root-223`；外商投资规定第15条重复“流动”碎片 `a15-p2-root-34`。后者已合并入 `a15-p2-root-33` 的“给予支持，允许流动”义务。
- **建议拆分但本轮保留复合规范3条**：外商投资规定第13条前款（审批/许可证豁免与海关监管验放）、第16条前款（执行通知与省级制定办法）、民用爆炸物品条例第6条第二款首句（培训义务与上岗资格）。三者法律内容明确，但当前一行一实例 schema 下以复合 `procedure/duty` 保留，并在 evidence 标注工程拆分点。
- **其余列表/定义关系**：第2条特别优惠引导句保留，两个企业类别作为定义继承；第4条计收总括保留，两个费率标准作为分项继承；第11条许可条件总括保留，六个分项作为独立条件继承。

## 四、逐条复核结果

### 放射性同位素与射线装置安全和防护条例

| # | 实例 | 裁决 | 置信度 | 复核证据 |
|---:|---|---|---|---|
| 1 | `audit-ff8080816f3cbb3c016f412c3e031b23-a61-p0-root-213` | corrected | high | 吊销许可证是行政处罚，不是other；处罚主体是原发证机关。条件应继承第61条前句的“违反本条例规定，造成辐射事故”，并另保留“情节严重”，不能把整句后果复制作条件。 |
| 2 | `audit-ff8080816f3cbb3c016f412c3e031b23-a61-p0-root-214` | corrected | high | 治安处罚属penalty；主体公安机关正确，但条件缺少前句“违反本条例规定，造成辐射事故”，且整句后果被重复写入conditions。 |
| 3 | `audit-ff8080816f3cbb3c016f412c3e031b23-a61-p0-root-215` | corrected | high | 刑事责任主体不是公安机关；原文未列明追究刑事责任的具体机关。条件应仅保留辐射事故违法基础和“构成犯罪”，不能串联吊证、治安处罚等前句后果。 |
| 4 | `audit-ff8080816f3cbb3c016f412c3e031b23-a61-p1-root-216` | corrected | medium | 民事责任主体是造成辐射事故并致他人损害的责任主体，不是公安机关；条件应仅保留“因辐射事故造成他人损害”，整句后果不应重复入conditions。 |
| 5 | `audit-ff8080816f3cbb3c016f412c3e031b23-a62-p0-root-217` | corrected | high | 暂扣、吊销许可证是行政处罚；主体是原发证机关，被整改单位是条件中的相对人。action_key不应残留条号和整句，stage应为execution。 |
| 6 | `audit-ff8080816f3cbb3c016f412c3e031b23-a63-p0-root-218` | corrected | high | 禁止主体是条例列明的两类单位，不是“未标明”；主体已写入actor_role，conditions不应重复主体，5年应保留在time_scope。 |
| 7 | `audit-ff8080816f3cbb3c016f412c3e031b23-a64-p0-root-219` | corrected | high | 确定行政处罚权限划分是省、自治区、直辖市人民政府的法定权力，不是县级以上地方人民政府自身的行为；action_key应去掉条号并补足“确定”的宾语。 |
| 8 | `audit-ff8080816f3cbb3c016f412c3e031b23-a65-p0-root-220` | corrected | high | 这是依照其他法律执行的适用/转致规则，不是具体执法行为；主体未在句中明确，action_key不应残留第六十五条，stage宜为general。 |
| 9 | `audit-ff8080816f3cbb3c016f412c3e031b23-a66-p0-root-221` | corrected | high | 劳动者是保护/适用对象，不是职业病防治义务主体；主体应未标明。职业接触情形是适用条件，stage应为general而非execution。 |
| 10 | `audit-ff8080816f3cbb3c016f412c3e031b23-a67-p0-root-222` | corrected | high | 国务院是所依据规定的制定机关，不是运输或废物处置的行为主体；主体应未标明，action_key去掉条号，stage改为general。 |
| 11 | `audit-ff8080816f3cbb3c016f412c3e031b23-a68-p0-root-223` | rejected | high | “本条例中下列用语的含义：”仅是第68条定义项的引导标题，无独立规范谓语；后续七个定义已各自成例，应拒绝该标题实例并清除定义项对它的继承。 |
| 12 | `audit-ff8080816f3cbb3c016f412c3e031b23-a68-p1-root-224` | corrected | high | 定义模态和一般阶段正确，但整句定义被重复写入conditions；被继承的第68条引导标题应拒绝，故inherited_from应清空。 |
| 13 | `audit-ff8080816f3cbb3c016f412c3e031b23-a68-p2-root-225` | corrected | high | 定义内容不是适用条件；本项不应继承上一项“放射性同位素”的定义，定义项之间无语义继承关系。 |
| 14 | `audit-ff8080816f3cbb3c016f412c3e031b23-a68-p3-root-226` | corrected | high | 定义整句被重复写入conditions，且错误继承上一项“放射源”的定义；应独立成definition。 |
| 15 | `audit-ff8080816f3cbb3c016f412c3e031b23-a68-p4-root-227` | corrected | high | 定义整句被重复写入conditions，且错误继承上一项“射线装置”的定义；应独立成definition。 |
| 16 | `audit-ff8080816f3cbb3c016f412c3e031b23-a68-p5-root-228` | corrected | high | “转让”在本条是被定义的术语，不是权利（right）；action_key丢失定义主体和除外范围，conditions误用上一项定义，继承链亦错误。 |
| 17 | `audit-ff8080816f3cbb3c016f412c3e031b23-a68-p6-root-229` | corrected | high | 定义整句被重复写入conditions，且不应继承上一项“转让”的定义；定义项应独立。 |
| 18 | `audit-ff8080816f3cbb3c016f412c3e031b23-a68-p7-root-230` | corrected | high | “人员”是定义中受到照射的对象，不是定义主体；actor_role应未标明，整句定义不应作为conditions。 |
| 19 | `audit-ff8080816f3cbb3c016f412c3e031b23-a69-p0-root-231` | corrected | high | 施行日期是法律生效效果，模态宜为effect；action_key不应含第六十九条，time_scope应使用完整日期而不是拆分管道值。 |
| 20 | `audit-ff8080816f3cbb3c016f412c3e031b23-a69-p0-root-232` | corrected | high | 国务院是旧条例的发布机关，不是废止行为主体；1989年10月24日是旧条例发布日期，废止时间应继承本条例施行日2005年12月1日。 |

### 国务院关于鼓励外商投资的规定

| # | 实例 | 裁决 | 置信度 | 复核证据 |
|---:|---|---|---|---|
| 21 | `audit-ff8080816f3cbb3c016f41348bc71d01-a1-p0-root-1` | corrected | high | 目的条款的立法主体是国务院；action_key不应残留第一条和全部目的状语，立法目的也不应整体作为适用条件。 |
| 22 | `audit-ff8080816f3cbb3c016f41348bc71d01-a2-p0-root-2` | corrected | high | 国家鼓励条款的模态other可保留，但action_key不应含条号；整句鼓励内容不是conditions。 |
| 23 | `audit-ff8080816f3cbb3c016f41348bc71d01-a2-p1-root-3` | corrected | medium | “下列”不是可验证条件；应落实为产品出口企业或先进技术企业。国家给予特别优惠是规范性支持义务，后续两项是类别定义。 |
| 24 | `audit-ff8080816f3cbb3c016f41348bc71d01-a2-p2-root-4` | corrected | high | 本项是“产品出口企业”的法定定义，不是other；主体不是被定义的企业本身。应去掉序号、补足定义主词，并继承特别优惠引导句。 |
| 25 | `audit-ff8080816f3cbb3c016f41348bc71d01-a2-p3-root-5` | corrected | high | 本项是“先进技术企业”的法定定义；actor_role不应为泛称企业，action_key去掉序号并补足定义主词，conditions整句重复应删除。 |
| 26 | `audit-ff8080816f3cbb3c016f41348bc71d01-a3-p0-root-6` | corrected | medium | 免缴补贴是法律优惠/权利，不是一般procedure；但书“除……外”应进入exceptions，原exceptions抓取了错误的尾句。 |
| 27 | `audit-ff8080816f3cbb3c016f41348bc71d01-a4-p0-root-7` | corrected | high | 这是场地使用费计收标准的总括规则，保留为程序/标准规范；条件不应仅为“下列”，大城市市区繁华地段是排除范围，应入exceptions。 |
| 28 | `audit-ff8080816f3cbb3c016f41348bc71d01-a4-p1-root-8` | corrected | medium | 这是费率标准而非企业行为；收费主体原文未明示，actor_role宜未标明。应去序号、补足“场地使用费”，并继承第4条总括计收规则。 |
| 29 | `audit-ff8080816f3cbb3c016f41348bc71d01-a4-p2-root-9` | corrected | medium | 这是费率上限规则，不是企业自身的动作；主体原文未明示。去序号、补足宾语，并继承第4条总括规则。 |
| 30 | `audit-ff8080816f3cbb3c016f41348bc71d01-a4-p3-root-10` | corrected | high | 许可模态和地方人民政府主体正确，但action_key缺“前款规定的费用”宾语，conditions混入主体；“一定期限内”应进入time_scope。 |
| 31 | `audit-ff8080816f3cbb3c016f41348bc71d01-a5-p0-root-11` | corrected | medium | 义务主体是提供水、电、运输、通信条件并计收费用的主体，不是受益企业；原文未明示具体提供者，宜未标明。action_key应补足义务内容。 |
| 32 | `audit-ff8080816f3cbb3c016f41348bc71d01-a6-p0-root-12` | corrected | high | 优先贷放义务主体是中国银行，不是借款企业；条件应保留企业资金需求，经中国银行审核是贷款程序。 |
| 33 | `audit-ff8080816f3cbb3c016f41348bc71d01-a7-p0-root-13` | corrected | high | 权利主体是外国投资者，不是企业泛称；免缴所得税是税收优惠效果，action_key应去条号并保留完整触发情形。 |
| 34 | `audit-ff8080816f3cbb3c016f41348bc71d01-a8-p0-root-14` | confirmed_correct | high | 许可模态、产品出口企业主体、减免期满后且当年出口产值达到70%以上的条件、按现行税率减半缴纳的动作及execution阶段均与原文一致；quote准确。 |
| 35 | `audit-ff8080816f3cbb3c016f41348bc71d01-a8-p1-root-15` | corrected | high | 减按10%纳税是税收优惠/权利，不是other；“符合前款条件”须继承第8条前款的减免期满和70%出口产值条件，不能仅复制整句。 |
| 36 | `audit-ff8080816f3cbb3c016f41348bc71d01-a9-p0-root-16` | confirmed_correct | high | 许可模态、先进技术企业主体、减免企业所得税期满后的条件、延长三年减半纳税动作、time_scope=三年及execution阶段均正确；quote准确。 |
| 37 | `audit-ff8080816f3cbb3c016f41348bc71d01-a10-p0-root-17` | corrected | high | 退税利益主体是外国投资者，不是企业泛称；模态应为right。条件应拆出再投资、经营期、税务机关核准，不应把整句退税后果写入conditions。 |
| 38 | `audit-ff8080816f3cbb3c016f41348bc71d01-a10-p0-root-18` | corrected | high | 义务主体是外国投资者（可能为企业、其他经济组织或个人），原actor_role=企业过窄；动作、条件与五年期间可保留。 |
| 39 | `audit-ff8080816f3cbb3c016f41348bc71d01-a11-p0-root-19` | corrected | high | 免税是权利/优惠效果，不是other；exceptions应完整列出原油、成品油和国家另有规定的产品，原例外文本抓取错误。 |
| 40 | `audit-ff8080816f3cbb3c016f41348bc71d01-a12-p0-root-20` | corrected | high | 许可模态和主体正确，但action_key以“也”结尾，是连接词残片；本实例仅覆盖自行组织出口。 |
| 41 | `audit-ff8080816f3cbb3c016f41348bc71d01-a12-p0-root-21` | corrected | high | 许可主体是外商投资企业，不是“组织”；action_key本身可保留，但actor_role须修正。 |
| 42 | `audit-ff8080816f3cbb3c016f41348bc71d01-a12-p0-root-22` | corrected | high | 这是出口许可证申领义务，主体为外商投资企业；time_scope漏掉“每半年”，阶段宜为许可决定前的pre_decision。 |
| 43 | `audit-ff8080816f3cbb3c016f41348bc71d01-a13-p0-root-23` | corrected | medium | 本条不是definition，而是进口豁免与海关监管放行的复合程序；主体以外商投资企业为主，条件应落实出口合同和物资范围。工程上宜拆为“审批/许可证豁免”与“海关监管验放”两例。 |
| 44 | `audit-ff8080816f3cbb3c016f41348bc71d01-a13-p1-root-24` | confirmed_correct | high | 禁止主体外商投资企业、行为“在国内市场出售”、条件“前款进口料件只限本企业自用”、继承第13条前款及execution阶段均正确；quote准确。 |
| 45 | `audit-ff8080816f3cbb3c016f41348bc71d01-a13-p1-root-25` | corrected | high | 义务主体和动作正确，但“如用于内销产品”的指代对象须继承第13条前款进口料件；应补inherited_from并明确条件。 |
| 46 | `audit-ff8080816f3cbb3c016f41348bc71d01-a14-p0-root-26` | corrected | high | 许可主体是外商投资企业，不是外汇管理部门；监管条件可保留，action_key已准确。 |
| 47 | `audit-ff8080816f3cbb3c016f41348bc71d01-a14-p1-root-27` | corrected | high | 许可主体应具体为中国银行及经中国人民银行指定的其他银行，不能仅泛称银行；主体短语不应同时作为conditions。 |
| 48 | `audit-ff8080816f3cbb3c016f41348bc71d01-a15-p0-root-28` | corrected | high | 义务主体包括各级人民政府和有关主管部门，原actor_role=部门遗漏人民政府；动作可保留。 |
| 49 | `audit-ff8080816f3cbb3c016f41348bc71d01-a15-p1-root-29` | corrected | high | 权利模态和主体正确，但“在批准的合同范围内”是权利边界，应进入conditions，不能只藏在action_key中。 |
| 50 | `audit-ff8080816f3cbb3c016f41348bc71d01-a15-p1-root-30` | corrected | high | 这是承接前句“有权”的经营自主权，不是other；应改为right，并继承前句的合同范围条件。 |
| 51 | `audit-ff8080816f3cbb3c016f41348bc71d01-a15-p2-root-31` | corrected | high | 许可模态正确，但“根据生产经营需要”是许可条件，应进入conditions。 |
| 52 | `audit-ff8080816f3cbb3c016f41348bc71d01-a15-p2-root-32` | corrected | high | 本段许可主体仍是外商投资企业；action_key误把后句“被录用人员所在单位”拼接进来，应只保留招聘/招收行为，并继承前句主体与许可语境。 |
| 53 | `audit-ff8080816f3cbb3c016f41348bc71d01-a15-p2-root-33` | corrected | high | 义务主体是被录用人员所在单位，不是泛称人员；action_key漏掉“允许流动”，应补全。 |
| 54 | `audit-ff8080816f3cbb3c016f41348bc71d01-a15-p2-root-34` | rejected | high | 该实例与a15-p2-root-33同引文、同规范内容：“允许流动”已包含在“被录用人员所在单位应当给予支持，允许流动”义务中。单独以“人员/流动”成例造成重复且主体错位，应合并入root-33。 |
| 55 | `audit-ff8080816f3cbb3c016f41348bc71d01-a15-p2-root-35` | corrected | high | 处分权主体是外商投资企业，不是职工；条件应明确职工违反规章制度并造成一定后果。 |
| 56 | `audit-ff8080816f3cbb3c016f41348bc71d01-a15-p2-root-36` | corrected | high | 备案义务主体和动作正确，但conditions误用了上一句“违反规章制度、造成一定后果”的处分条件；应改为招聘、招收、辞退或开除职工的备案触发情形。 |
| 57 | `audit-ff8080816f3cbb3c016f41348bc71d01-a16-p0-root-37` | corrected | medium | 本句含“各地区、各部门执行通知”和“省级人民政府制定办法、加强监管”两项义务，原actor_role=部门过窄；stage不是service。工程上宜拆为两例，本轮以复合duty保留。 |
| 58 | `audit-ff8080816f3cbb3c016f41348bc71d01-a16-p1-root-38` | corrected | high | 许可主体、动作和条件正确，但stage=service容易误解为文书送达；拒绝不合理收费是执法/服务场景中的一般权利，宜为general。 |
| 59 | `audit-ff8080816f3cbb3c016f41348bc71d01-a16-p1-root-39` | corrected | high | 申诉主体是外商投资企业，条件是遇有不合理收费；stage=service不准确，宜为general。 |
| 60 | `audit-ff8080816f3cbb3c016f41348bc71d01-a17-p0-root-40` | corrected | high | 义务主体包括各级人民政府和有关主管部门，原actor_role=部门不完整；动作和一般阶段可保留。 |
| 61 | `audit-ff8080816f3cbb3c016f41348bc71d01-a17-p0-root-41` | corrected | high | 义务主体是审批机关，不是企业；条件应保留国务院主管部门审批的协议、合同、章程范围，阶段应为decision。 |
| 62 | `audit-ff8080816f3cbb3c016f41348bc71d01-a18-p0-root-42` | corrected | high | 确认、出具证明的义务主体是对外经济贸易部门会同有关部门，不是企业；action_key去掉条号，阶段为行政确认decision。 |
| 63 | `audit-ff8080816f3cbb3c016f41348bc71d01-a18-p1-root-43` | corrected | high | 义务主体和条件基本正确，但time_scope应精确为“下一年度内”，阶段属于补缴执行而非一般general。 |
| 64 | `audit-ff8080816f3cbb3c016f41348bc71d01-a19-p0-root-44` | corrected | medium | 这是适用范围总则；action_key不应含条号。明确适用于产品出口企业、先进技术企业的条款是例外范围，应入exceptions。 |
| 65 | `audit-ff8080816f3cbb3c016f41348bc71d01-a19-p1-root-45` | corrected | high | 主体是施行前获准举办且符合优惠条件的外商投资企业；条件不应重复整句，action_key只保留“适用本规定”，施行时点入time_scope。 |
| 66 | `audit-ff8080816f3cbb3c016f41348bc71d01-a20-p0-root-46` | corrected | high | 适用主体是港澳台投资者举办的企业，不是仅“公司”；这是参照适用规则，stage应为general而非execution。 |
| 67 | `audit-ff8080816f3cbb3c016f41348bc71d01-a21-p0-root-47` | corrected | high | 解释本规定是对外经济贸易部的法定职权，主体不是未标明；action_key去掉条号，conditions整句重复应删除。 |
| 68 | `audit-ff8080816f3cbb3c016f41348bc71d01-a22-p0-root-48` | corrected | high | 施行条款是生效效果，模态宜为effect；action_key去掉条号，time_scope漏“发布之日起”应补上。 |

### 民用爆炸物品安全管理条例

| # | 实例 | 裁决 | 置信度 | 复核证据 |
|---:|---|---|---|---|
| 69 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a1-p0-root-1` | corrected | high | 目的条款的立法主体是国务院，公民是保护对象；action_key不应含条号和目的全文，目的不宜作为conditions。 |
| 70 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a2-p0-root-2` | corrected | high | 适用范围条款的action_key不应含条号；conditions应具体列出条例调整活动，而不是重复“适用本条例”整句。 |
| 71 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a2-p1-root-3` | corrected | high | 定义action_key开头误截为“例所称”；整句定义不应作为conditions，也不应继承第2条适用范围句。 |
| 72 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a2-p2-root-4` | corrected | high | 制订、公布品名表是两部门共同义务，不是国务院单独行为；conditions误用上一款民用爆炸物品定义，应删除。 |
| 73 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a3-p0-root-5` | corrected | high | 实行许可证制度是国家的制度性义务，模态宜为duty；action_key去掉条号，整句不应重复入conditions。 |
| 74 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a3-p1-root-6` | corrected | high | 禁止主体是任何单位或者个人，不是仅个人；条件只保留“未经许可”，主体不应混入conditions。 |
| 75 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a3-p1-root-7` | corrected | high | 禁止主体应为任何单位或者个人；本动作与前一禁止句共享“未经许可”条件，应显式继承root-6。 |
| 76 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a3-p2-root-8` | corrected | high | “严禁”是对任何单位或者个人的普遍禁止；原条件“未经许可，任何单位或者个人”属于上一款，不能继承到本款。 |
| 77 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a4-p0-root-9` | corrected | high | 监督管理主体是民用爆炸物品行业主管部门，不是泛称部门；action_key去掉条号，整句义务不应作为conditions。 |
| 78 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a4-p1-root-10` | corrected | high | 主体公安机关正确，但action_key重复主体且conditions复述整句；应只保留义务内容并清空条件。 |
| 79 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a4-p2-root-11` | corrected | high | 主体是四类具体主管部门，不是泛称部门；这是法定义务而非一般procedure，action_key应去掉主体前缀。 |
| 80 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a4-p3-root-12` | corrected | high | 主体是三个具体查处机关，不是泛称部门；动作应去主体前缀，阶段为investigation。 |
| 81 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a5-p0-root-13` | corrected | high | 义务主体是从业单位的主要负责人，不是未标明；action_key去掉条号和身份说明，保留“全面负责”义务。 |
| 82 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a5-p1-root-14` | corrected | high | 义务主体是民用爆炸物品从业单位，不是未标明；“重点单位”是主体属性，不必另作条件；不应继承第5条前款负责人义务。 |
| 83 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a5-p2-root-15` | corrected | high | 义务主体是民用爆炸物品从业单位；conditions误用上一款“治安保卫重点单位”且继承链错误，本款义务应独立。 |
| 84 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a6-p0-root-16` | corrected | high | 禁止主体是条文明列的三类人员，不是未标明；主体已入actor_role，conditions不应重复。 |
| 85 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a6-p1-root-17` | corrected | medium | 义务主体是从业单位，不是未标明；原条件误继承第6条前款人员禁止。本句含培训义务和上岗资格两项规范，工程上宜拆分，本轮以复合duty保留。 |
| 86 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a6-p1-root-18` | corrected | high | 义务主体是从业单位；条件“有资格要求的岗位”正确，但不应继承上一分句，且actor_role须补明。 |
| 87 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a7-p0-root-19` | corrected | high | 这是国家建立管理系统的制度性义务，模态宜为duty；action_key不应含第七条。 |
| 88 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a7-p1-root-20` | corrected | high | 义务主体应具体为生产企业、销售企业和爆破作业单位，不能仅泛称企业；动作与一般阶段可保留。 |
| 89 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a8-p0-root-21` | corrected | high | 举报权主体是任何单位或者个人，不是仅个人；动作正确。 |
| 90 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a8-p0-root-22` | corrected | high | 义务主体包括接到举报的主管部门和公安机关，不能仅标公安机关；条件应只保留“接到举报”，阶段为investigation。 |
| 91 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a9-p0-root-23` | corrected | high | 鼓励条款的other可保留，但action_key不应含条号，整句鼓励内容不应作为conditions。 |
| 92 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a10-p0-root-24` | corrected | high | 义务主体是设立/经营民用爆炸物品生产企业的相关主体；条件应保留“设立民用爆炸物品生产企业”，不能只留原则动作。 |
| 93 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a11-p0-root-25` | corrected | high | 这是许可条件总括义务，保留chapeau；conditions不应仅为“下列”，具体条件由六个分项承载，阶段为pre_decision。 |
| 94 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a11-p1-一-26` | corrected | high | 本项是申请企业须满足的许可条件，不是国家义务；去序号、主体改为申请企业，并继承第11条总括条件。 |
| 95 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a11-p2-二-27` | corrected | high | 本项是申请企业的场所设施合规条件，不是国家义务；去序号、补主体，并继承许可条件总括句。 |
| 96 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a11-p3-三-28` | corrected | high | 本项是申请企业的设备工艺合规条件，不是国家义务；去序号、补主体，并继承许可条件总括句。 |
| 97 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a11-p4-四-29` | corrected | high | 本项是申请企业的人员配置条件，不是“人员”自身的义务；去序号、补主体，并继承许可条件总括句。 |
| 98 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a11-p5-五-30` | corrected | high | 本项是申请企业的制度配置条件，不是“人员”义务；去序号、补主体，并继承许可条件总括句。 |
| 99 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a11-p6-六-31` | corrected | high | 本项是申请企业须满足的兜底许可条件，不是“法律”义务；去序号、补主体和“具备”，并继承第11条总括句。 |
| 100 | `audit-ff8080816f3cbb3c016f4136f7ed1d4f-a12-p0-root-32` | corrected | high | 申请提交义务主体和动作正确；阶段应为许可决定前的pre_decision，而不是一般general。 |

## 五、结论

本片100条全部完成复核：确认正确 **3** 条，修正 **95** 条，拒绝 **2** 条，需法律复核 **0** 条。所有引文准确、无表格问题；主要风险集中在主体识别、模态泛化、条件误继承和复合规范粒度。

本次在仓库内仅写入 `reviews/round2/norm-review/results/norm-c214.jsonl` 与本报告，未修改 inventory、黄金集、源码或其他复核文件。
