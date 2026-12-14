# norm-c028 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c028.jsonl](<reviews/round2/norm-review/slices-compact/norm-c028.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国民法典》（`civil-code-2020`，2020 年公布，2021 年 1 月 1 日施行，仓内标记为现行有效）第六百六十七条至第七百一十五条，实例序号 1601—1700。
- 原文依据：[civil-code-2020.json](<data/normalized/civil-code-2020.json>) 对应条文；语义字段依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 中 100 个同名实例。100/100 原 `quote` 均为对应条文的逐字连续子串，100 个 `norm_id` 唯一且与 inventory 对应。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖本片，但本片仍出现同型系统缺陷，详见第七节。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中 `civil-code-2020` 的 `skipped_fragments=[]`，不涉及附件/附表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf>)。本轮只写本报告及 [norm-c028.jsonl](<reviews/round2/norm-review/results/norm-c028.jsonl>)，未修改 inventory、黄金集、normalized、源码或 Lean 文件。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋阶段＋例外”为最小规则粒度；定义不得冒充责任，法律效果不得泛化为 other/procedure，纯事实条件不独立成规范，责任动作须保留触发行为。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 96 | 96% |
| rejected | 4 | 4% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 95，medium 5，low 0**。

修正字段分布如下（仅统计 96 个 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 35 | other/procedure 泛化，定义、效果、责任和权限边界误判 |
| actor_role | 93 | 明示主体遗漏、对象或来源词作主体、复合主体过泛 |
| action_key | 67 | 条号/序号残留、整句拼接、连接词截断、行为对象缺失 |
| stage | 49 | 合同履行、通知、调查、裁判与一般阶段错配 |
| conditions | 77 | 整句重复、主体混入、共同前提或分支要件缺失 |
| exceptions | 6 | 但书未入例外、纯例外碎片独立成例、例外作用域错误 |
| time_scope | 29 | 期限、起算点、届至时或合理期间未完整表达 |
| inherited_from | 26 | 自引用、同句串联、错误跨款继承、应继承未继承 |
| consequence | 33 | 法律效果或责任后果与事实条件混同 |
| priority | 10 | 主规则误标 exception 或独立限制未清空例外标记 |
| quote | 1 | 第687条拒绝权规则需吸收四项例外并扩展引文 |
| table | 0 | 无修正 |

## 三、主要缺陷与修正

### 3.1 模态与规则粒度

- 第667、681—684、686首款、687首款、688首款、691、692首款、703—704条中的定义由 other/liability 等改为 definition；第679、680、682第二款、685第二款、686第二款、692—698、705—707、710、713条中的成立、拟制、无效、责任消灭、时效起算和效力规则改为 effect；第699—702条另按 liability/permission/right/prohibition 精化。
- 第671条贷款人赔偿责任、第682条过错责任、第699条按份保证责任、第714条保管赔偿责任保留或改为 liability，并把触发行为写入 action_key，避免仅以“赔偿/承担责任”作为规则身份。
- 第687条第二款四项均是拒绝承担保证责任权利的例外事实，不是独立 other 规范；root-1643—1646 已拒绝并并入 root-1642。

### 3.2 主体与动作

- 补全借款人、贷款人、保证人、债权人、出租人、承租人等明示主体；第683条禁止主体精确为机关法人和公益性非营利法人、非法人组织；第682条责任主体精确为有过错的债务人、保证人、债权人。
- 清除 action_key 中的条号、序号、“也/但是/并”等残片；第674、680、685、688、700、714条同句多规则按不同动作分支保留。
- 第696条第二款不是“禁止债权转让”，而是约定禁止转让后未经保证人书面同意转让的责任消灭效果；第697条首句同样不是 permission，而是保证责任排除效果。

### 3.3 条件、例外、期间与继承

- 条件字段删除整句重复和主体残留，补足共同前提与分支要件：第674条一年以上/剩余期间、第680条自然人借款语境、第695条未经书面同意变更、第698条财产信息与债权人放弃/怠于执行等。
- 第677、682、683、687、697、712条的但书或除外移入 exceptions；主规则 priority 恢复空，第700条但书独立为禁止规范而非例外。
- time_scope 补录约定期限、还款期限届满前、合理期限、实际借款期间、每届满一年、主债务履行期限届满起算六个月、宽限期届满、保证期间内、时效起算点及续订起算二十年等。
- 清除第674、680、685、714条自引用；清除第671、695—697、705、715条错误跨款/跨分支继承；第687条四项改指 root-1642。补建第707条书面形式语境和第713条维修语境；第713条第二款排除的是第712条维修义务，继承root-1692而非租金调整root-1695。

## 四、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 保留拆分 | `a674-p0-root-1613/1614/1615` | 不满一年、每满一年、剩余期间不足一年三种付息分支分别保留，后两支共同继承 root-1613。 |
| 保留拆分 | `a680-p0-root-1624/1625` | 禁止高利放贷与禁止利率违反国家规定为两个独立禁止规范。 |
| 保留拆分 | `a685-p0-root-1636/1637` | 单独书面合同与主合同保证条款两种形式分例。 |
| 保留拆分 | `a688-p1-root-1648/1649` | 请求债务人履行与请求保证人承担责任两个权限分例。 |
| 保留拆分 | `a700-p0-root-1673/1674` | 追偿权与不得损害债权人利益的禁止限制分例。 |
| 保留拆分 | `a714-p0-root-1697/1698` | 妥善保管义务与保管不善赔偿责任分例。 |
| 拒绝并合并 | `a687-p2-一-1643` → `a687-p1-root-1642` | 债务人下落不明且无财产可供执行，并入 root-1642 第一项例外。 |
| 拒绝并合并 | `a687-p3-二-1644` → `a687-p1-root-1642` | 法院受理债务人破产案件，并入 root-1642 第二项例外。 |
| 拒绝并合并 | `a687-p4-三-1645` → `a687-p1-root-1642` | 债权人证明债务人财产不足或丧失履行能力，并入 root-1642 第三项例外。 |
| 拒绝并合并 | `a687-p5-四-1646` → `a687-p1-root-1642` | 保证人书面放弃权利，并入 root-1642 第四项例外。 |
| 建议后续拆分 | `a713-p0-root-1694` | 自行维修权限与维修费用由出租人负担，本行以 permission＋consequence 承载。 |
| 建议后续拆分 | `a692-p1-root-1656` | 约定保证期间权限与无效约定视为未约定的效果，本行以 permission＋consequence 承载。 |

### 4.1 引文扩展

- `civil-code-2020-a687-p1-root-1642` 的原引文本身准确，但为承载合并后的完整例外清单，`corrected_quote` 扩展至第687条第二款及第（一）至（四）项；应用时应同步扩展 `span.end` 至 223 并重算 `quote_sha256`。其余 99 条原引文准确，`corrected_quote=null`。

## 五、需工程修复清单

1. **主体解析**：补全“借款人、贷款人、保证人、债权人、出租人、承租人”等明示主语；禁止把“人民法院、法律、当事人、组织”等对象或泛称直接当作责任/权利主体。
2. **动作切分**：在“并/也/但是/除……外”及分号处保留完整动词和宾语；禁止条号、序号、单独“违反/超过/展期/赔偿”等残片进入 action_key。
3. **模态分类**：将“视为/成立/无效/不影响/不再承担/开始计算”等法律效果从 other/procedure 中分出；将合同定义从 liability/other 中分出。
4. **条件与例外分层**：删除整句重复和主体残留；共同前提通过 scope 继承，分支要件逐项保留；但书和四项例外不能既作条件又作例外。
5. **继承图治理**：禁止自引用和 sibling 串联；独立款、独立分支不继承；纯例外碎片拒绝后通过 corrected_inherited_from 指向合并目标。
6. **期间完整化**：time_scope 同时记录起算点、期间和届至时点，不能只保留“一年/六个月/二十年”数字。
7. **责任规则身份**：第671、682、699、714条责任实例须包含触发行为、责任主体和阶段，通用“赔偿/承担责任”不得单独充当 action_key。
8. **复合规则后续拆分**：第692条约定保证期间的权限与视为未约定效果、第713条自行维修权限与费用负担，宜在下一轮拆成两个实例。

## 六、需仲裁清单

- **无 `needs_legal_review`**。100 条均可依现行民法典文本确定法律含义。
- 以下 medium confidence 属于省略主体或复合规则建模口径，不是实体法疑义：
  - `civil-code-2020-a677-p0-root-1620`
  - `civil-code-2020-a678-p0-root-1622`
  - `civil-code-2020-a692-p1-root-1656`
  - `civil-code-2020-a713-p0-root-1694`
  - `civil-code-2020-a713-p0-root-1695`

## 七、与两份历史缺陷报告的交叉核对

### 7.1 major-defects

[major-defects.md](<reviews/legal-experts/major-defects.md>) 的两项 major 分别针对劳动合同法通用赔偿责任和立法法第111条备案审查，本片没有直接重叠；但失败模式同型：

- **来源词/对象作主体**：本片“人民法院、法律、当事人、组织”等错位，与立法法第111条“地方性法规、政府”被当作审查主体同源。
- **情态与动作边界误判**：本片把“视为、成立、无效、不再承担”等切成 other/procedure，与“需要误作 duty”同类。
- **动作残片与条件污染**：本片“也/但是/并”截断、整句入条件，与“根据/并”残片同型。
- **责任身份过粗**：第714条原 action_key 仅以“赔偿·承租人应当妥善保管租赁物”标识，未完整表达保管不善造成毁损灭失的触发行为；本轮已按 major-defects 的粒度建议修正。

### 7.2 skipped-fragments

[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) 统计的 1,009 个碎片不包含 `civil-code-2020`；inventory 中该文档 `skipped_fragments=[]`。本片 100 条全部 `region=main`、`table={}`，故不涉及附件三、税率表、事故等级表或定义碎片恢复分支。

## 八、逐条覆盖索引

> 完整修正模板、applicability、继承、证据和官方 URL 见 [norm-c028.jsonl](<reviews/round2/norm-review/results/norm-c028.jsonl>)。下表覆盖全部 100 条，顺序与输入一致。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 修正后动作/处理 |
|---:|---|---:|---|---|---|
| 1 | `a667-p0-root-1601` | 667 | corrected | high | 借款合同是借款人向贷款人借款，到期返还借款并支付利息的合同 |
| 2 | `a668-p0-root-1602` | 668 | corrected | high | 采用书面形式订立借款合同 |
| 3 | `a668-p1-root-1603` | 668 | corrected | high | 借款合同的内容一般包括借款种类、币种、用途、数额、利率、期限和还款方式等条款 |
| 4 | `a669-p0-root-1604` | 669 | corrected | high | 按照贷款人的要求提供与借款有关的业务活动和财务状况的真实情况 |
| 5 | `a670-p0-root-1605` | 670 | corrected | high | 预先在借款本金中扣除借款利息 |
| 6 | `a670-p0-root-1606` | 670 | corrected | high | 按照实际借款数额返还借款并计算利息 |
| 7 | `a671-p0-root-1607` | 671 | corrected | high | 未按照约定的日期、数额提供借款造成损失承担赔偿责任 |
| 8 | `a671-p1-root-1608` | 671 | corrected | high | 按照约定的日期、数额支付利息 |
| 9 | `a672-p0-root-1609` | 672 | corrected | high | 检查、监督借款的使用情况 |
| 10 | `a672-p0-root-1610` | 672 | corrected | high | 按照约定向贷款人定期提供有关财务会计报表或者其他资料 |
| 11 | `a673-p0-root-1611` | 673 | corrected | high | 停止发放借款、提前收回借款或者解除合同 |
| 12 | `a674-p0-root-1612` | 674 | corrected | high | 按照约定的期限支付利息 |
| 13 | `a674-p0-root-1613` | 674 | corrected | high | 在返还借款时一并支付利息 |
| 14 | `a674-p0-root-1614` | 674 | corrected | high | 每届满一年时支付利息 |
| 15 | `a674-p0-root-1615` | 674 | corrected | high | 在返还借款时一并支付剩余期间利息 |
| 16 | `a675-p0-root-1616` | 675 | corrected | high | 按照约定的期限返还借款 |
| 17 | `a675-p0-root-1617` | 675 | corrected | high | 随时返还借款 |
| 18 | `a675-p0-root-1618` | 675 | corrected | high | 催告借款人在合理期限内返还借款 |
| 19 | `a676-p0-root-1619` | 676 | corrected | high | 按照约定或者国家有关规定支付逾期利息 |
| 20 | `a677-p0-root-1620` | 677 | corrected | medium | 按照实际借款的期间计算利息 |
| 21 | `a678-p0-root-1621` | 678 | corrected | high | 在还款期限届满前向贷款人申请展期 |
| 22 | `a678-p0-root-1622` | 678 | corrected | medium | 借款合同展期 |
| 23 | `a679-p0-root-1623` | 679 | corrected | high | 自然人之间的借款合同成立 |
| 24 | `a680-p0-root-1624` | 680 | corrected | high | 高利放贷 |
| 25 | `a680-p0-root-1625` | 680 | corrected | high | 使借款利率违反国家有关规定 |
| 26 | `a680-p1-root-1626` | 680 | corrected | high | 视为没有利息 |
| 27 | `a680-p2-root-1627` | 680 | corrected | high | 按照当地或者当事人的交易方式、交易习惯、市场利率等因素确定利息 |
| 28 | `a680-p2-root-1628` | 680 | corrected | high | 视为没有利息 |
| 29 | `a681-p0-root-1629` | 681 | corrected | high | 保证合同是为保障债权的实现，保证人和债权人约定，当债务人不履行到期债务或者发生当事人约定的情形时，保证人履行债务或者承担责任的合同 |
| 30 | `a682-p0-root-1630` | 682 | corrected | high | 保证合同是主债权债务合同的从合同 |
| 31 | `a682-p0-root-1631` | 682 | corrected | high | 保证合同无效 |
| 32 | `a682-p1-root-1632` | 682 | corrected | high | 根据各自过错承担相应的民事责任 |
| 33 | `a683-p0-root-1633` | 683 | corrected | high | 为保证人 |
| 34 | `a683-p1-root-1634` | 683 | corrected | high | 为保证人 |
| 35 | `a684-p0-root-1635` | 684 | corrected | high | 保证合同的内容一般包括被保证的主债权的种类、数额，债务人履行债务的期限，保证的方式、范围和期间等条款 |
| 36 | `a685-p0-root-1636` | 685 | corrected | high | 以单独订立的书面合同形式订立保证合同 |
| 37 | `a685-p0-root-1637` | 685 | corrected | high | 在主债权债务合同中以保证条款形式订立保证合同 |
| 38 | `a685-p1-root-1638` | 685 | corrected | high | 保证合同成立 |
| 39 | `a686-p0-root-1639` | 686 | corrected | high | 保证的方式包括一般保证和连带责任保证 |
| 40 | `a686-p1-root-1640` | 686 | corrected | high | 按照一般保证承担保证责任 |
| 41 | `a687-p0-root-1641` | 687 | corrected | high | 当事人在保证合同中约定，债务人不能履行债务时，由保证人承担保证责任的，为一般保证 |
| 42 | `a687-p1-root-1642` | 687 | corrected | high | 拒绝向债权人承担保证责任 |
| 43 | `a687-p2-一-1643` | 687 | rejected | high | 并入 root-1642 的例外 |
| 44 | `a687-p3-二-1644` | 687 | rejected | high | 并入 root-1642 的例外 |
| 45 | `a687-p4-三-1645` | 687 | rejected | high | 并入 root-1642 的例外 |
| 46 | `a687-p5-四-1646` | 687 | rejected | high | 并入 root-1642 的例外 |
| 47 | `a688-p0-root-1647` | 688 | corrected | high | 当事人在保证合同中约定保证人和债务人对债务承担连带责任的，为连带责任保证 |
| 48 | `a688-p1-root-1648` | 688 | corrected | high | 请求债务人履行债务 |
| 49 | `a688-p1-root-1649` | 688 | corrected | high | 请求保证人在其保证范围内承担保证责任 |
| 50 | `a689-p0-root-1650` | 689 | corrected | high | 要求债务人提供反担保 |
| 51 | `a690-p0-root-1651` | 690 | corrected | high | 协商订立最高额保证合同，约定在最高债权额限度内就一定期间连续发生的债权提供保证 |
| 52 | `a690-p1-root-1652` | 690 | corrected | high | 参照适用本法第二编最高额抵押权的有关规定 |
| 53 | `a691-p0-root-1653` | 691 | corrected | high | 保证的范围包括主债权及其利息、违约金、损害赔偿金和实现债权的费用 |
| 54 | `a691-p0-root-1654` | 691 | corrected | high | 按照约定确定保证范围 |
| 55 | `a692-p0-root-1655` | 692 | corrected | high | 保证期间是确定保证人承担保证责任的期间，不发生中止、中断和延长 |
| 56 | `a692-p1-root-1656` | 692 | corrected | medium | 约定保证期间 |
| 57 | `a692-p1-root-1657` | 692 | corrected | high | 保证期间为主债务履行期限届满之日起六个月 |
| 58 | `a692-p2-root-1658` | 692 | corrected | high | 保证期间自债权人请求债务人履行债务的宽限期届满之日起计算 |
| 59 | `a693-p0-root-1659` | 693 | corrected | high | 保证人不再承担保证责任 |
| 60 | `a693-p1-root-1660` | 693 | corrected | high | 保证人不再承担保证责任 |
| 61 | `a694-p0-root-1661` | 694 | corrected | high | 保证债务的诉讼时效自保证人拒绝承担保证责任的权利消灭之日起开始计算 |
| 62 | `a694-p1-root-1662` | 694 | corrected | high | 保证债务的诉讼时效自债权人请求保证人承担保证责任之日起开始计算 |
| 63 | `a695-p0-root-1663` | 695 | corrected | high | 保证人仍对变更后的债务承担保证责任 |
| 64 | `a695-p0-root-1664` | 695 | corrected | high | 保证人对加重的部分不承担保证责任 |
| 65 | `a695-p1-root-1665` | 695 | corrected | high | 保证期间不受影响 |
| 66 | `a696-p0-root-1666` | 696 | corrected | high | 该转让对保证人不发生效力 |
| 67 | `a696-p1-root-1667` | 696 | corrected | high | 保证人对受让人不再承担保证责任 |
| 68 | `a697-p0-root-1668` | 697 | corrected | high | 保证人对未经其同意转移的债务不再承担保证责任 |
| 69 | `a697-p1-root-1669` | 697 | corrected | high | 保证人的保证责任不受影响 |
| 70 | `a698-p0-root-1670` | 698 | corrected | high | 保证人在其提供可供执行财产的价值范围内不再承担保证责任 |
| 71 | `a699-p0-root-1671` | 699 | corrected | high | 按照保证合同约定的保证份额承担保证责任 |
| 72 | `a699-p0-root-1672` | 699 | corrected | high | 请求任何一个保证人在其保证范围内承担保证责任 |
| 73 | `a700-p0-root-1673` | 700 | corrected | high | 在其承担保证责任的范围内向债务人追偿，享有债权人对债务人的权利 |
| 74 | `a700-p0-root-1674` | 700 | corrected | high | 损害债权人的利益 |
| 75 | `a701-p0-root-1675` | 701 | corrected | high | 主张债务人对债权人的抗辩 |
| 76 | `a701-p0-root-1676` | 701 | corrected | high | 向债权人主张抗辩 |
| 77 | `a702-p0-root-1677` | 702 | corrected | high | 在相应范围内拒绝承担保证责任 |
| 78 | `a703-p0-root-1678` | 703 | corrected | high | 租赁合同是出租人将租赁物交付承租人使用、收益，承租人支付租金的合同 |
| 79 | `a704-p0-root-1679` | 704 | corrected | high | 租赁合同的内容一般包括租赁物的名称、数量、用途、租赁期限、租金及其支付期限和方式、租赁物维修等条款 |
| 80 | `a705-p0-root-1680` | 705 | corrected | high | 约定超过二十年的租赁期限 |
| 81 | `a705-p0-root-1681` | 705 | corrected | high | 租赁期限超过部分无效 |
| 82 | `a705-p1-root-1682` | 705 | corrected | high | 续订租赁合同 |
| 83 | `a705-p1-root-1683` | 705 | corrected | high | 约定自续订之日起超过二十年的租赁期限 |
| 84 | `a706-p0-root-1684` | 706 | corrected | high | 不影响租赁合同的效力 |
| 85 | `a707-p0-root-1685` | 707 | corrected | high | 采用书面形式 |
| 86 | `a707-p0-root-1686` | 707 | corrected | high | 视为不定期租赁 |
| 87 | `a708-p0-root-1687` | 708 | corrected | high | 按照约定将租赁物交付承租人，并在租赁期限内保持租赁物符合约定的用途 |
| 88 | `a709-p0-root-1688` | 709 | corrected | high | 按照约定的方法使用租赁物 |
| 89 | `a709-p0-root-1689` | 709 | corrected | high | 根据租赁物的性质使用租赁物 |
| 90 | `a710-p0-root-1690` | 710 | corrected | high | 不承担赔偿责任 |
| 91 | `a711-p0-root-1691` | 711 | corrected | high | 解除合同并请求赔偿损失 |
| 92 | `a712-p0-root-1692` | 712 | corrected | high | 履行租赁物的维修义务 |
| 93 | `a713-p0-root-1693` | 713 | corrected | high | 请求出租人在合理期限内维修 |
| 94 | `a713-p0-root-1694` | 713 | corrected | medium | 自行维修 |
| 95 | `a713-p0-root-1695` | 713 | corrected | medium | 相应减少租金或者延长租期 |
| 96 | `a713-p1-root-1696` | 713 | corrected | high | 不承担前款规定的维修义务 |
| 97 | `a714-p0-root-1697` | 714 | corrected | high | 妥善保管租赁物 |
| 98 | `a714-p0-root-1698` | 714 | corrected | high | 因保管不善造成租赁物毁损、灭失承担赔偿责任 |
| 99 | `a715-p0-root-1699` | 715 | corrected | high | 对租赁物进行改善或者增设他物 |
| 100 | `a715-p1-root-1700` | 715 | corrected | high | 请求承租人恢复原状或者赔偿损失 |

## 九、限制

- 本轮只复核分配的 100 个实例，不推断民法典其他未分配实例或全库缺陷率。
- 所有可落地修正以 [norm-c028.jsonl](<reviews/round2/norm-review/results/norm-c028.jsonl>) 的完整 `corrected_template` / `corrected_applicability` / `corrected_inherited_from` 为准。
