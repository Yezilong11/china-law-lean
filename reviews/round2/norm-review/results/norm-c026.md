# norm-c026 规范实例逐条复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c026.jsonl](<reviews/round2/norm-review/slices-compact/norm-c026.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国民法典》第五百七十四条至第六百二十一条，实例序号 1401—1500。
- 原文依据：[civil-code-2020.json](<data/normalized/civil-code-2020.json>)。程序校验确认 **100/100 norm_id 唯一且在 [inventory_v2.json](<data/semantic/inventory_v2.json>) 命中**；**100/100 quote 与 normalized 条文偏移逐字一致**，quote_sha256 全部吻合。compact slice 与 inventory 的模板、applicability、继承及 table 字段一致，仅 conditions/exceptions 的字符串与对象表示形式不同。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖民法典本片，但本片复现了其警示的来源词/对象作主体、连接词后动作截断、条件整句重复、纯但书或事实清单独立成例等系统缺陷。
- 100 个实例均为 `region=main`、`table={}`；inventory 中 `civil-code-2020` 的 `skipped_fragments=0`，不涉及附件/附表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf>)。本轮未修改 inventory、黄金集、源码或 Lean 文件。
- 判定粒度：以“主体＋触发条件＋动作/法律效果＋阶段＋例外”为最小规则；纯事实清单和重复残片不独立成规范，独立义务、权利、禁止及法律效果保持分例。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 2 | 2% |
| corrected | 85 | 85% |
| rejected | 13 | 13% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 98，medium 2，low 0**。

修正字段分布如下（仅统计 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 33 | other/procedure 泛化，效果、定义、权利、义务或禁止误判 |
| actor_role | 79 | 未标明、部门、法律等来源/对象错作主体，复合主体遗漏 |
| action_key | 48 | 条号/序号残留、条件或主体混入动作、连接词截断、对象缺失 |
| consequence | 9 | 条号或事实混入后果，效果未与触发条件分离 |
| stage | 27 | general/service/execution 与成立、履行、裁判阶段错配 |
| priority | 13 | 主规则误标 exception，或独立例外分支未标识 |
| conditions | 76 | 整句重复、主体残留、截断、占位条件或跨句污染 |
| exceptions | 14 | 但书未入例外、纯但书独立成例、例外范围不准 |
| time_scope | 22 | 交付、检验、通知、时效等期间/起算点未结构化 |
| inherited_from | 42 | 自引用、错误串联、独立规则误继承、列举/省略语境未继承 |
| quote | 1 | 合并条件碎片后需扩展主规则引文 |
| table | 0 | 100/100 为空且正确 |

## 三、主要复核结论

1. **模态**：第575—576条终止、第584条损害赔偿上限、第586条成立/视为变更、第587条定金效果、第589条免息、第590条免责、第604—610条风险转移、第621条视为符合约定等，分别改为 `effect`；第595—596条改为 `definition`；第598、612条补全 `duty`；第613、618条改为 `effect`/`prohibition`。
2. **主体**：将“部门”“法律”“未标明”等错位或泛化主体落实到债务人、对方、买受人、出卖人、违约方、人民法院或者仲裁机构等具体角色；法律、行政法规及争议对象不再充当行为主体。
3. **动作**：清理条号、列表序号和“但是/也/并”残片，补足“取回提存物”“请求履行”“赔偿损失”“转移标的物所有权”“通知出卖人”等核心动作及对象。
4. **条件/例外/期间**：第580条三项除外事由并入主干；第575—576、600、604、606、612、614条但书分列 exceptions；交付、风险转移、检验、通知和四年时效等写入 time_scope。
5. **阶段**：合同成立、定义和一般法律效果使用 `general`；交付、风险、检验和通知使用 `service`；违约及责任承担使用 `execution`；裁判终止、违约金调整、救济请求和争议处理使用 `review`。
6. **继承**：清除第597、598、613条自引用；第580条后款继承除外情形主干，第603条列举分项继承补充适用主干，第619—621条后续规则继承包装/检验/通知背景；并列分支不相互串联。

## 四、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 保留拆分 | `a590-p0-root-1442` / `a590-p0-root-1443` | 及时通知义务与合理期限提供证明义务分例 |
| 保留拆分 | `a585-p0-root-1421` / `a585-p0-root-1423` | 违约金约定权限与损失赔偿额计算方法约定权限分例 |
| 保留拆分 | `a587-p0-root-1433` / `a587-p0-root-1434` | 给付定金方不得请求返还与收受定金方双倍返还分例 |
| 合并条件碎片 | `a580-p1-一-1408` 至 `a580-p3-三-1410` → `a580-p0-root-1407` | 三项请求履行除外事由并入 root-1407 的 exceptions，并扩展其 quote 至第580条第一款列举末尾 |
| 拒绝重复/残片 | 其余 10 条 | 同引文已有完整规范，或“应当”仅是可约定条款内容，详见下表 |

### 4.1 已拒绝清单

| # | norm_id | 处理 | 理由 |
|---:|---|---|---|
| 8 | `civil-code-2020-a580-p1-一-1408` | 并入/由 root-1407 exceptions 承载 | “法律上或者事实上不能履行”只是第580条请求履行的除外事由，没有独立主体、动作或法律效果；已并入 root-1407 的 exceptions，并扩展其引文。 |
| 9 | `civil-code-2020-a580-p2-二-1409` | 并入/由 root-1407 exceptions 承载 | “债务的标的不适于强制履行或者履行费用过高”只是第580条请求履行的除外事由；已并入 root-1407 的 exceptions，不应把“法律”作为主体。 |
| 10 | `civil-code-2020-a580-p3-三-1410` | 并入/由 root-1407 exceptions 承载 | “债权人在合理期限内未请求履行”只是第580条请求履行的除外事由；已并入 root-1407 的 exceptions，合理期限随该例外保存。 |
| 12 | `civil-code-2020-a581-p0-root-1412` | 并入/由 root-1413 承载 | 与 root-1413 同引文、同跨度，但是把“根据债务的性质不得强制履行”切成 prohibition 残片，动作仅剩“强制履行的对方”；真正的替代履行费用请求权限由 root-1413 承载，本行拒绝。 |
| 18 | `civil-code-2020-a584-p0-root-1418` | 并入/由 root-1417 承载 | 与 root-1417 同引文、同跨度，却把“包括合同履行后可以获得的利益”切成 permission/“获得的利益”；该短语只是损害赔偿范围，已由 root-1417 完整承载，本行拒绝。 |
| 20 | `civil-code-2020-a584-p0-root-1420` | 并入/由 root-1419 承载 | 与 root-1419 同引文、同跨度，却把可预见性上限切成 duty/“预见到的因违约可能造成的损失”；真正上限规范由 root-1419 承载，本行拒绝。 |
| 22 | `civil-code-2020-a585-p0-root-1422` | 并入/由 root-1421 承载 | “应当根据违约情况支付违约金”位于“当事人可以约定”的内容之中，是当事人可选择的合同条款，不是本条独立施加的法定义务；该内容已由 root-1421 的 permission 完整承载，且原动作以“也”残片结尾，故拒绝。 |
| 39 | `civil-code-2020-a590-p0-root-1439` | 并入/由 root-1440 承载 | 与 root-1440 同引文、同跨度，动作却截成“抗力不能履行合同的根据”，丢失不可抗力及免责效果；真正的免责规范由 root-1440 承载，本行拒绝。 |
| 41 | `civil-code-2020-a590-p0-root-1441` | 并入/由 root-1442/1443 承载 | 与 root-1442、root-1443 同引文、同跨度，却把“因不可抗力不能履行合同的”切成 prohibition 残片；通知义务和证明义务分别由 root-1442、root-1443 承载，本行拒绝。 |
| 55 | `civil-code-2020-a597-p0-root-1455` | 并入/由 root-1456 承载 | 与 root-1456 同引文、同跨度，却把买受人的解除/违约责任请求权切成 right/“不能转移的买受人”；完整权限由 root-1456 承载，且本行自引用，故拒绝。 |
| 59 | `civil-code-2020-a598-p0-root-1459` | 并入/由 root-1458 承载 | 与 root-1458 同引文、同跨度，却把“并转移标的物所有权的义务”切成 right/“的义务”；真正交付及所有权转移义务由 root-1458 承载，本行拒绝。 |
| 81 | `civil-code-2020-a613-p0-root-1481` | 并入/由 root-1482 承载 | 与 root-1482 同引文、同跨度，却把买受人知道第三人权利切成 duty/“知道第三人对买卖的标的物享”；真正的出卖人免责效果由 root-1482 承载，本行拒绝。 |
| 97 | `civil-code-2020-a621-p1-root-1497` | 并入/由 root-1496 承载 | 与 root-1496 同引文、同跨度，动作仍缺“应当发现”且只是 root-1496 的重复残片；完整的合理期限通知义务由 root-1496 承载，本行拒绝。 |

### 4.2 引文扩展

- `civil-code-2020-a580-p0-root-1407`：原引文本身无误，但为承载合并后的三项除外事由，`corrected_quote` 扩展为第580条第一款自条号起至“（三）债权人在合理期限内未请求履行。”的连续原文。工程落库时应同步扩展 `span.end` 并重算 `quote_sha256`。

## 五、confirmed_correct 清单

| norm_id | 原规范 | 理由 |
|---|---|---|
| `civil-code-2020-a585-p0-root-1423` | 约定因违约产生的损失赔偿额的计算方法 | “也可以约定因违约产生的损失赔偿额的计算方法”已正确抽取为 permission/当事人/general；动作、条件、例外、期间、继承和 table 均无实质问题。 |
| `civil-code-2020-a586-p0-root-1427` | 约定一方向对方给付定金作为债权的担保 | “当事人可以约定一方向对方给付定金作为债权的担保”已正确抽取为 permission/当事人/general；动作完整，条件、例外、期间、继承和 table 均正确。 |

## 六、需建模口径确认（medium）

| norm_id | 暂定处理 | 说明 |
|---|---|---|
| `civil-code-2020-a592-p1-root-1449` | effect / 未标明 / 减少相应的损失赔偿额 | 对方过错导致损失赔偿额可以减少，是法律效果而非 permission；削减主体原文未明示，暂保留“未标明”，不宜强定为当事人或裁判机关。条件完整，阶段沿用违约执行。 |
| `civil-code-2020-a597-p1-root-1457` | procedure / 买卖合同当事人 / 法律、行政法规禁止或者限制转让的标的物依照其规定处理 | 本条是禁止/限制转让标的物的法律适用指引，不是以“法律、行政法规”为主体的 prohibition；动作补“依照其规定处理”，原条件错用了上句处分权事实，故清空并替换。 |

本轮无 `needs_legal_review`：100 条均可依现行民法典文本确定法律含义。medium 仅表示原文未明示主体或规范适用指引的建模口径需统一，不是实体法疑义。

## 七、与两份历史缺陷报告的交叉核对

### 7.1 major-defects

[major-defects.md](<reviews/legal-experts/major-defects.md>) 的两项 major 分别针对劳动合同法通用赔偿责任和立法法第111条备案审查，本片没有直接重叠；但失败模式同型：

- **来源词/对象作主体**：本片“部门”“法律”错位，与立法法第111条“地方性法规、政府”被当作审查主体同源。
- **情态与动作边界误判**：本片把“视为”“为”“不承担”“无权”等切成 other/procedure/duty，与 major-defects 所述“需要误作 duty”同类。
- **动作残片与条件污染**：本片“抗力不能履行合同的根据”“获得的利益”“的义务”“在发现或者”等截断，以及整句入条件，与“根据/并”残片同型。
- **规则身份过粗或重复**：本片第584、590、597、598、613、621条同引文重复实例已拒绝，避免以残片或错误模态形成重复规则身份。

### 7.2 skipped-fragments

[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) 统计的 1,009 个碎片不包含 `civil-code-2020`；inventory 中该文档 `skipped_fragments=0`。本片 100 条全部 `region=main`、`table={}`，故不涉及附件三、税率表、事故等级表或定义碎片恢复分支。

## 八、逐条覆盖索引

> 完整修正模板、applicability、引文、继承、证据和官方 URL 见 [norm-c026.jsonl](<reviews/round2/norm-review/results/norm-c026.jsonl>)。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 修正后动作/处理 |
|---:|---|---:|---|---|---|
| 1 | `a574-p1-root-1401` | 574 | corrected | high | 取回提存物 |
| 2 | `a575-p0-root-1402` | 575 | corrected | high | 债权债务部分或者全部终止 |
| 3 | `a576-p0-root-1403` | 576 | corrected | high | 债权债务终止 |
| 4 | `a577-p0-root-1404` | 577 | corrected | high | 承担继续履行、采取补救措施或者赔偿损失等违约责任 |
| 5 | `a578-p0-root-1405` | 578 | corrected | high | 请求其承担违约责任 |
| 6 | `a579-p0-root-1406` | 579 | corrected | high | 请求其支付 |
| 7 | `a580-p0-root-1407` | 580 | corrected | high | 请求履行 |
| 8 | `a580-p1-一-1408` | 580 | rejected | high | 拒绝；root-1407 exceptions 承载 |
| 9 | `a580-p2-二-1409` | 580 | rejected | high | 拒绝；root-1407 exceptions 承载 |
| 10 | `a580-p3-三-1410` | 580 | rejected | high | 拒绝；root-1407 exceptions 承载 |
| 11 | `a580-p4-root-1411` | 580 | corrected | high | 根据当事人的请求终止合同权利义务关系 |
| 12 | `a581-p0-root-1412` | 581 | rejected | high | 拒绝；root-1413 承载 |
| 13 | `a581-p0-root-1413` | 581 | corrected | high | 请求其负担由第三人替代履行的费用 |
| 14 | `a582-p0-root-1414` | 582 | corrected | high | 按照当事人的约定承担违约责任 |
| 15 | `a582-p0-root-1415` | 582 | corrected | high | 合理选择请求对方承担修理、重作、更换、退货、减少价款或者报酬等违约责任 |
| 16 | `a583-p0-root-1416` | 583 | corrected | high | 赔偿损失 |
| 17 | `a584-p0-root-1417` | 584 | corrected | high | 赔偿因违约所造成的损失，包括合同履行后可以获得的利益 |
| 18 | `a584-p0-root-1418` | 584 | rejected | high | 拒绝；root-1417 承载 |
| 19 | `a584-p0-root-1419` | 584 | corrected | high | 损失赔偿额不得超过违约一方订立合同时预见到或者应当预见到的因违约可能造成的损失 |
| 20 | `a584-p0-root-1420` | 584 | rejected | high | 拒绝；root-1419 承载 |
| 21 | `a585-p0-root-1421` | 585 | corrected | high | 约定一方违约时根据违约情况向对方支付一定数额的违约金 |
| 22 | `a585-p0-root-1422` | 585 | rejected | high | 拒绝；root-1421 承载 |
| 23 | `a585-p0-root-1423` | 585 | confirmed_correct | high | 约定因违约产生的损失赔偿额的计算方法 |
| 24 | `a585-p1-root-1424` | 585 | corrected | high | 根据当事人的请求予以增加 |
| 25 | `a585-p1-root-1425` | 585 | corrected | high | 根据当事人的请求予以适当减少 |
| 26 | `a585-p2-root-1426` | 585 | corrected | high | 履行债务 |
| 27 | `a586-p0-root-1427` | 586 | confirmed_correct | high | 约定一方向对方给付定金作为债权的担保 |
| 28 | `a586-p0-root-1428` | 586 | corrected | high | 定金合同自实际交付定金时成立 |
| 29 | `a586-p1-root-1429` | 586 | corrected | high | 约定定金数额 |
| 30 | `a586-p1-root-1430` | 586 | corrected | high | 使定金数额超过主合同标的额的百分之二十 |
| 31 | `a586-p1-root-1431` | 586 | corrected | high | 实际交付的定金数额多于或者少于约定数额时视为变更约定的定金数额 |
| 32 | `a587-p0-root-1432` | 587 | corrected | high | 债务人履行债务后定金抵作价款或者收回 |
| 33 | `a587-p0-root-1433` | 587 | corrected | high | 请求返还定金 |
| 34 | `a587-p0-root-1434` | 587 | corrected | high | 双倍返还定金 |
| 35 | `a588-p0-root-1435` | 588 | corrected | high | 选择适用违约金或者定金条款 |
| 36 | `a588-p1-root-1436` | 588 | corrected | high | 请求赔偿超过定金数额的损失 |
| 37 | `a589-p0-root-1437` | 589 | corrected | high | 请求债权人赔偿增加的费用 |
| 38 | `a589-p1-root-1438` | 589 | corrected | high | 在债权人受领迟延期间无须支付利息 |
| 39 | `a590-p0-root-1439` | 590 | rejected | high | 拒绝；root-1440 承载 |
| 40 | `a590-p0-root-1440` | 590 | corrected | high | 根据不可抗力的影响部分或者全部免除责任 |
| 41 | `a590-p0-root-1441` | 590 | rejected | high | 拒绝；root-1442/1443 承载 |
| 42 | `a590-p0-root-1442` | 590 | corrected | high | 及时通知对方，以减轻可能给对方造成的损失 |
| 43 | `a590-p0-root-1443` | 590 | corrected | high | 在合理期限内提供证明 |
| 44 | `a590-p1-root-1444` | 590 | corrected | high | 当事人迟延履行后发生不可抗力不免除其违约责任 |
| 45 | `a591-p0-root-1445` | 591 | corrected | high | 采取适当措施防止损失的扩大 |
| 46 | `a591-p0-root-1446` | 591 | corrected | high | 就扩大的损失请求赔偿 |
| 47 | `a591-p1-root-1447` | 591 | corrected | high | 负担当事人因防止损失扩大而支出的合理费用 |
| 48 | `a592-p0-root-1448` | 592 | corrected | high | 各自承担相应的责任 |
| 49 | `a592-p1-root-1449` | 592 | corrected | medium | 减少相应的损失赔偿额 |
| 50 | `a593-p0-root-1450` | 593 | corrected | high | 依法向对方承担违约责任 |
| 51 | `a593-p0-root-1451` | 593 | corrected | high | 依照法律规定或者按照约定处理当事人一方和第三人之间的纠纷 |
| 52 | `a594-p0-root-1452` | 594 | corrected | high | 提起诉讼或者申请仲裁的时效期间为四年 |
| 53 | `a595-p0-root-1453` | 595 | corrected | high | 买卖合同 |
| 54 | `a596-p0-root-1454` | 596 | corrected | high | 买卖合同的内容一般包括的条款 |
| 55 | `a597-p0-root-1455` | 597 | rejected | high | 拒绝；root-1456 承载 |
| 56 | `a597-p0-root-1456` | 597 | corrected | high | 解除合同并请求出卖人承担违约责任 |
| 57 | `a597-p1-root-1457` | 597 | corrected | medium | 法律、行政法规禁止或者限制转让的标的物依照其规定处理 |
| 58 | `a598-p0-root-1458` | 598 | corrected | high | 向买受人交付标的物或者交付提取标的物的单证，并转移标的物所有权 |
| 59 | `a598-p0-root-1459` | 598 | rejected | high | 拒绝；root-1458 承载 |
| 60 | `a599-p0-root-1460` | 599 | corrected | high | 按照约定或者交易习惯向买受人交付提取标的物单证以外的有关单证和资料 |
| 61 | `a600-p0-root-1461` | 600 | corrected | high | 出卖具有知识产权的标的物时该标的物的知识产权不属于买受人 |
| 62 | `a601-p0-root-1462` | 601 | corrected | high | 按照约定的时间交付标的物 |
| 63 | `a601-p0-root-1463` | 601 | corrected | high | 在该交付期限内的任何时间交付 |
| 64 | `a602-p0-root-1464` | 602 | corrected | high | 适用本法第五百一十条、第五百一十一条第四项的规定 |
| 65 | `a603-p0-root-1465` | 603 | corrected | high | 按照约定的地点交付标的物 |
| 66 | `a603-p1-root-1466` | 603 | corrected | high | 适用交付地点不明确时的补充规定 |
| 67 | `a603-p2-一-1467` | 603 | corrected | high | 将标的物交付给第一承运人以运交给买受人 |
| 68 | `a603-p3-二-1468` | 603 | corrected | high | 在该地点交付标的物 |
| 69 | `a603-p3-二-1469` | 603 | corrected | high | 在出卖人订立合同时的营业地交付标的物 |
| 70 | `a604-p0-root-1470` | 604 | corrected | high | 标的物毁损、灭失的风险在交付前由出卖人承担、交付后由买受人承担 |
| 71 | `a605-p0-root-1471` | 605 | corrected | high | 自违反约定时起承担标的物毁损、灭失的风险 |
| 72 | `a606-p0-root-1472` | 606 | corrected | high | 毁损、灭失的风险自合同成立时起由买受人承担 |
| 73 | `a607-p0-root-1473` | 607 | corrected | high | 标的物毁损、灭失的风险由买受人承担 |
| 74 | `a607-p1-root-1474` | 607 | corrected | high | 出卖人将标的物交付给第一承运人后标的物毁损、灭失的风险由买受人承担 |
| 75 | `a608-p0-root-1475` | 608 | corrected | high | 标的物毁损、灭失的风险自违反约定时起由买受人承担 |
| 76 | `a609-p0-root-1476` | 609 | corrected | high | 出卖人按照约定未交付有关标的物的单证和资料不影响标的物毁损、灭失风险的转移 |
| 77 | `a610-p0-root-1477` | 610 | corrected | high | 拒绝接受标的物或者解除合同 |
| 78 | `a610-p0-root-1478` | 610 | corrected | high | 标的物毁损、灭失的风险由出卖人承担 |
| 79 | `a611-p0-root-1479` | 611 | corrected | high | 请求出卖人承担违约责任 |
| 80 | `a612-p0-root-1480` | 612 | corrected | high | 保证第三人对交付的标的物不享有任何权利 |
| 81 | `a613-p0-root-1481` | 613 | rejected | high | 拒绝；root-1482 承载 |
| 82 | `a613-p0-root-1482` | 613 | corrected | high | 买受人订立合同时知道或者应当知道第三人对买卖的标的物享有权利时出卖人不承担前条规定的义务 |
| 83 | `a614-p0-root-1483` | 614 | corrected | high | 中止支付相应的价款 |
| 84 | `a615-p0-root-1484` | 615 | corrected | high | 按照约定的质量要求交付标的物 |
| 85 | `a615-p0-root-1485` | 615 | corrected | high | 交付符合该说明质量要求的标的物 |
| 86 | `a616-p0-root-1486` | 616 | corrected | high | 适用本法第五百一十一条第一项的规定 |
| 87 | `a617-p0-root-1487` | 617 | corrected | high | 依据本法第五百八十二条至第五百八十四条的规定请求出卖人承担违约责任 |
| 88 | `a618-p0-root-1488` | 618 | corrected | high | 主张减轻或者免除对标的物瑕疵承担的责任 |
| 89 | `a619-p0-root-1489` | 619 | corrected | high | 按照约定的包装方式交付标的物 |
| 90 | `a619-p0-root-1490` | 619 | corrected | high | 按照通用的方式包装 |
| 91 | `a619-p0-root-1491` | 619 | corrected | high | 采取足以保护标的物且有利于节约资源、保护生态环境的包装方式 |
| 92 | `a620-p0-root-1492` | 620 | corrected | high | 在约定的检验期限内检验 |
| 93 | `a620-p0-root-1493` | 620 | corrected | high | 及时检验 |
| 94 | `a621-p0-root-1494` | 621 | corrected | high | 在检验期限内将标的物的数量或者质量不符合约定的情形通知出卖人 |
| 95 | `a621-p0-root-1495` | 621 | corrected | high | 买受人怠于通知时视为标的物的数量或者质量符合约定 |
| 96 | `a621-p1-root-1496` | 621 | corrected | high | 在发现或者应当发现标的物的数量或者质量不符合约定的合理期限内通知出卖人 |
| 97 | `a621-p1-root-1497` | 621 | rejected | high | 拒绝；root-1496 承载 |
| 98 | `a621-p1-root-1498` | 621 | corrected | high | 买受人在合理期限内未通知或者自收到标的物之日起二年内未通知出卖人时视为标的物的数量或者质量符合约定 |
| 99 | `a621-p1-root-1499` | 621 | corrected | high | 对标的物有质量保证期的适用质量保证期，不适用该二年的规定 |
| 100 | `a621-p2-root-1500` | 621 | corrected | high | 出卖人知道或者应当知道提供的标的物不符合约定时买受人不受前两款规定的通知时间限制 |

## 九、交付校验

- `norm-c026.jsonl`：100 行，100 个唯一 norm_id，顺序与输入 1401—1500 完全一致。
- corrected 行均含完整 corrected_template、corrected_applicability、corrected_inherited_from；confirmed_correct/rejected 行修正字段为 null。
- corrected_quote 仅用于 1 个合并主干的连续原文扩展，其余为 null；table 无需修正。
- 未修改 inventory、黄金集、源码或 Lean 文件。
