# norm-c029 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c029.jsonl](<reviews/round2/norm-review/slices-compact/norm-c029.jsonl>) 全部 **100** 个实例，均属《中华人民共和国民法典》第七百一十六条至第七百六十二条，实例序号 1701—1800。
- 原文依据：[civil-code-2020.json](<data/normalized/civil-code-2020.json>)。程序校验确认：100/100 个 `norm_id` 唯一且在 [inventory_v2.json](<data/semantic/inventory_v2.json>) 命中；100/100 个原 `quote` 均为对应条文连续子串，且与 inventory 的 `quote_sha256` 一致；compact slice 与 inventory 的模板、applicability、继承及 table 字段一致。
- 已交叉读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖民法典本片，但本片复现了“对象/来源作主体”“法律效果误作 other/procedure/duty”“连接词或条件残片”“纯但书独立成例”“列举项错误串联继承”等系统缺陷。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中 `civil-code-2020` 的 `skipped_fragments=0`，不涉及附件/附表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf>)，URL 取自 normalized 元数据；本轮未另行网页抓取。
- 判定粒度：以“主体＋触发条件＋动作/法律效果＋阶段＋例外”为最小规则；纯列举事由和纯但书并入主干，独立义务、权利、禁止和法律效果保持分例。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 79 | 79% |
| rejected | 21 | 21% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **97**，medium **3**，low **0**。medium 为 25、49、98 三条含复合义务/效果、需工程拆分的实例。

修正字段分布如下（仅统计 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 28 | other/procedure/duty/right 泛化，效果、定义、责任和权利误判 |
| actor_role | 70 | 承租人、出租人、次承租人、出卖人等明示主体遗漏，来源/对象错作主体 |
| action_key | 47 | 条号/序号残留、条件或主体混入动作、动作截断、对象缺失 |
| consequence | 6 | 整句重复、复合权利/补偿效果未分离 |
| stage | 27 | general/service/execution/review 与履行、通知、救济错配 |
| priority | 10 | 主规则误标 exception，真正例外分支未标 |
| conditions | 73 | 整句重复、主体残留、空泛“下列”、触发要件缺失 |
| exceptions | 16 | 但书未入例外、主规则误标例外、条件误入例外 |
| time_scope | 23 | 约定期限、合理期限、六个月、十五日、五日前等期间缺失 |
| inherited_from | 18 | 自引用、错误串联、独立规则误继承、主干继承遗漏 |
| quote | 8 | 合并列举/但书后需扩展连续原文 |
| table | 0 | 无需修正 |

## 三、主要复核结论

1. **模态**：第717、718、720、725、730、734、737、738、742、747、749、755、757、759、760条的存续、视为、无效、不影响、归属、不承担责任等规则改为 `effect`；第735、736、761、762条定义去条号；第743、748条请求责任和承租人权利改为 `right`；第716条赔偿、第747/749条不承担责任按法律效果或责任语义分别处理。
2. **主体**：补全承租人、出租人、次承租人、出卖人、房屋承租人、共同居住/共同经营人、融资租赁合同当事人等主体；“法律”“行政法规”“司法机关”不得在来源/对象位置充当规范主体。
3. **动作**：清除条号、列表序号和“归责于……”“未经登记”“向承租人支付的租金”等残片；第726、739、760条复合规则以 action_key＋consequence 承载，并在需仲裁清单中建议后续拆分。
4. **条件/例外/期间**：删除整句重复和主体残留；第724、740、743、748、754条列举事由并入主干；第726、747、755条纯但书并入主干例外；第758条“但是无力支付……”是连续适用条件，不是例外。六个月、十五日、五日前、合理期限、约定期限等写入 time_scope。
5. **阶段**：保管、使用、维修、付租、返还等合同履行使用 `execution`；通知、交付使用 `service`；解除、赔偿、减免租金、补偿等救济请求使用 `review`；一般效力、定义和归属使用 `general`。
6. **继承**：清除 root-1708、root-1714、root-1733、root-1763 等自引用；列举分项不再相互串联；独立款（第716条第2款、第729条第2句、第734条第2款、第758条第2款）不误继承前款限定条件。

## 四、拆分、合并与拒绝决定

### 4.1 保留拆分或建议后续拆分

- 第716条保留转租许可、合同继续有效、第三人致损赔偿、未经同意解除四个规范实例。
- 第719条保留代付、充抵、追偿三个规范；root-1709 为重复残片，拒绝。
- 第721条保留一般付租义务、不满一年支付、每满一年支付、剩余期限支付四个规范。
- 第730条保留不定期租赁效果、随时解除权限、合理期限前通知义务三个规范。
- 第752条保留一般付租义务、全部租金请求权、解除并收回权限三个规范。
- 第726条 root-1725、第739条 root-1749、第760条 root-1798 分别含“义务＋权利”或“权属效果＋补偿”，受每输入实例一行限制，本轮以 consequence 承载第二层效果，建议工程后续拆分。

### 4.2 拒绝并合并清单

| norm_id | 并入/对应规范 | 理由 |
|---|---|---|
| `a719-p1-root-1709` | `a719-p1-root-1708` | 与root-1708引文完全相同；原duty仅截取“向承租人支付的租金”这一义务对象，没有独立规范谓语，充抵权限已由root-1708承载，拒绝以免重复。 |
| `a724-p1-一-1721` | `a724-p0-root-1720` | 本项只是root-1720解除权限的触发情形，无独立规范主体和规范谓语；已并入root-1720 conditions并扩展quote。 |
| `a724-p2-二-1722` | `a724-p0-root-1720` | “租赁物权属有争议”只是root-1720解除权限的择一事由；原other/司法机关没有独立规范意义，拒绝并合并。 |
| `a724-p3-三-1723` | `a724-p0-root-1720` | 本项只是root-1720解除权限的择一事由；法律、行政法规是强制性规定的来源而非行为主体，拒绝并合并。 |
| `a726-p0-root-1726` | `a726-p0-root-1725` | 纯但书只排除优先购买权，没有独立主体或动作；已并入root-1725 exceptions并扩展其quote。 |
| `a729-p0-root-1732` | `a729-p0-root-1733` | 与root-1733同引文；原prohibition和动作“归责于承租人的事由……”是错误模态及残片，规范已由root-1733承载，拒绝。 |
| `a740-p1-一-1751` | `a740-p0-root-1750` | “标的物严重不符合约定”只是root-1750拒绝受领权限的触发情形，无独立规范谓语；已并入root-1750 conditions并扩展quote。 |
| `a740-p2-二-1752` | `a740-p0-root-1750` | 本项只是root-1750拒绝受领权限的触发情形，含催告后合理期限要件；原procedure/序号动作不当，拒绝并合并。 |
| `a743-p1-一-1759` | `a743-p0-root-1758` | 本项只是root-1758责任请求权的触发情形；原other/pre_decision把条件名称当独立动作，拒绝并合并。 |
| `a743-p2-二-1760` | `a743-p0-root-1758` | 本项只是root-1758责任请求权的触发情形；无独立规范谓语，且不应串联继承root-1759，拒绝并合并。 |
| `a745-p0-root-1763` | `a745-p0-root-1764` | 与root-1764同引文；原right/动作“未经登记”是重复残片且自引用，真正的禁止对抗规范由root-1764承载，拒绝。 |
| `a747-p0-root-1767` | `a747-p0-root-1766` | 纯但书只排除出租人不承担责任的效果，没有独立主体或动作；已并入root-1766 exceptions并扩展quote。 |
| `a748-p2-一-1770` | `a748-p1-root-1769` | 本项只是root-1769赔偿请求权的触发情形，无独立规范谓语；已并入root-1769 conditions并扩展quote。 |
| `a748-p3-二-1771` | `a748-p1-root-1769` | 本项只是root-1769赔偿请求权的触发情形；原other/序号动作不当，拒绝并合并。 |
| `a748-p4-三-1772` | `a748-p1-root-1769` | 本项只是root-1769赔偿请求权的触发情形；无独立规范谓语，拒绝并合并。 |
| `a748-p5-四-1773` | `a748-p1-root-1769` | 本项只是root-1769赔偿请求权的兜底触发情形；无独立规范谓语，拒绝并合并。 |
| `a754-p1-一-1783` | `a754-p0-root-1782` | 本项只是root-1782解除权限的触发情形；原other/序号动作无独立规范意义，拒绝并合并。 |
| `a754-p2-二-1784` | `a754-p0-root-1782` | 本项只是root-1782解除权限的触发情形；原prohibition把“不可归责于当事人”误读为禁止，拒绝并合并。 |
| `a754-p3-三-1785` | `a754-p0-root-1782` | 本项只是root-1782解除权限的触发情形；无独立规范谓语，拒绝并合并。 |
| `a755-p0-root-1787` | `a755-p0-root-1786` | 纯但书只排除出租人的赔偿请求权，没有独立主体或动作；已并入root-1786 exceptions并扩展quote。 |
| `a756-p0-root-1789` | `a756-p0-root-1790` | 与root-1790同引文；原prohibition和动作“归责于当事人的原因解除……”是错误模态及残片，真正的补偿权限由root-1790承载，拒绝。 |

### 4.3 引文扩展

以下 8 条原引文本身无误，但为承载合并后的完整规则，`corrected_quote` 扩展为连续原文；工程落库时应同步扩展 span 或保存多 span 证据，并重算 `quote_sha256`：

- `a724-p0-root-1720`
- `a726-p0-root-1725`
- `a740-p0-root-1750`
- `a743-p0-root-1758`
- `a747-p0-root-1766`
- `a748-p1-root-1769`
- `a754-p0-root-1782`
- `a755-p0-root-1786`

## 五、需工程修复清单

### P0：语义错误

- **效果/定义/权利模态**：本片大量 `other`、`procedure`、`duty`、`right` 实为法律效果或定义；应按规则谓词重新映射，不能只靠“可以/有权/视为”关键词。
- **主体抽取**：增加“承租人、出租人、次承租人、出卖人、房屋承租人、共同居住人/共同经营人、融资租赁合同当事人”等角色；禁止把“法律、行政法规、司法机关”等来源/对象自动填为 actor_role。
- **重复与残片**：root-1709、root-1732、root-1763、root-1789 与同引文正确实例重复，应拒绝；动作不得以“归责于……”“未经登记”“向承租人支付的租金”等残片作为规则身份。
- **条件污染**：删除整句定义/效果重复、句末主体残留和空泛“有下列情形之一”；责任规则必须保留触发行为、损害/因果关系与责任类型。

### P1：列举、但书、期间与继承

- 第724、740、743、748、754条的列举项是择一条件，不应独立成 other/procedure；建议 schema 增加 `any_of`/条件组，避免多个 positive 条件被误读为 AND。
- 第726、747、755条纯但书并入主干 exceptions；主规则包含但书时 priority 不得自动标 exception。
- time_scope 应保存相对期间及起算点，例如“知道或者应当知道转租后六个月内”“拍卖五日前”“出卖之前的合理期限内”。
- inherited_from 应指向直接上下文主干，不得自引用、串联并列分项或把独立款误接到前款。

### P2：schema 与覆盖

- 为结果 schema 保留 `corrected_inherited_from`；本轮 corrected 行给完整列表，confirmed/rejected 行为 null。
- root-1725、root-1749、root-1798 的复合规则需增加“一实例多模态”或强制拆分机制；当前单 modality 字段无法同时表达通知义务与优先购买权、交付义务与受领权利、所有权效果与补偿义务。
- 第七百六十二条 normalized 原文还有第二款“保理合同应当采用书面形式”，不在本切片100条中；建议工程另行核查该款是否漏抽，本轮不越界新增规范实例。

## 六、需仲裁清单

1. **列举项粒度政策**：本报告将第724、740、743、748、754条的纯事由项并入主干并拒绝分项。若项目要求每个法定列举项可独立检索，应统一改为“分项继承主干”而非“合并拒绝”。
2. **复合规则拆分**：root-1725（通知义务＋优先购买权）、root-1749（交付义务＋受领权利）、root-1798（所有权效果＋补偿义务）应强制拆为多条，还是允许 consequence 承载第二层效果。
3. **效果主体口径**：第717、725、734、747、749、760条的效果主体，本报告按相关合同当事人补全；若 schema 要求严格只取原文明示主体，应统一保留“未标明”并在 action_key 中保留完整效果。
4. **阶段枚举**：本报告将解除、赔偿、减免租金、补偿等救济请求归为 `review`；若项目将合同解除权行使视为履行阶段，应统一调整，而不能逐条任意选择。

本轮没有 `needs_legal_review`：100 条均可依现行民法典文本确定法律含义。medium 仅源于复合规则的 schema 承载方式，不是实体法疑义。

## 七、逐条覆盖索引

> 完整修正模板、applicability、引文、继承、证据和官方 URL 见 [norm-c029.jsonl](<reviews/round2/norm-review/results/norm-c029.jsonl>)。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 修正后动作/处理 |
|---:|---|---:|---|---:|---|
| 1 | `a716-p0-root-1701` | 716 | corrected | high | permission / 承租人 / 将租赁物转租给第三人 |
| 2 | `a716-p0-root-1702` | 716 | corrected | high | effect / 承租人、出租人 / 承租人与出租人之间的租赁合同继续有效 |
| 3 | `a716-p0-root-1703` | 716 | corrected | high | liability / 承租人 / 赔偿损失 |
| 4 | `a716-p1-root-1704` | 716 | corrected | high | permission / 出租人 / 解除租赁合同 |
| 5 | `a717-p0-root-1705` | 717 | corrected | high | effect / 出租人、承租人 / 转租期限超过承租人剩余租赁期限的，超过部分的约定对出租人不具有法律约束力 |
| 6 | `a718-p0-root-1706` | 718 | corrected | high | effect / 出租人 / 视为出租人同意转租 |
| 7 | `a719-p0-root-1707` | 719 | corrected | high | permission / 次承租人 / 代承租人支付其欠付的租金和违约金 |
| 8 | `a719-p1-root-1708` | 719 | corrected | high | permission / 次承租人 / 以代为支付的租金和违约金充抵应向承租人支付的租金 |
| 9 | `a719-p1-root-1709` | 719 | rejected | high | 拒绝：与root-1708引文完全相同 |
| 10 | `a719-p1-root-1710` | 719 | corrected | high | permission / 次承租人 / 向承租人追偿 |
| 11 | `a720-p0-root-1711` | 720 | corrected | high | effect / 承租人 / 在租赁期限内因占有、使用租赁物获得的收益归承租人所有 |
| 12 | `a721-p0-root-1712` | 721 | corrected | high | duty / 承租人 / 按照约定的期限支付租金 |
| 13 | `a721-p0-root-1713` | 721 | corrected | high | duty / 承租人 / 在租赁期限届满时支付租金 |
| 14 | `a721-p0-root-1714` | 721 | corrected | high | duty / 承租人 / 在每届满一年时支付租金 |
| 15 | `a721-p0-root-1715` | 721 | corrected | high | duty / 承租人 / 在租赁期限届满时支付租金 |
| 16 | `a722-p0-root-1716` | 722 | corrected | high | permission / 出租人 / 请求承租人在合理期限内支付租金 |
| 17 | `a722-p0-root-1717` | 722 | corrected | high | permission / 出租人 / 解除租赁合同 |
| 18 | `a723-p0-root-1718` | 723 | corrected | high | permission / 承租人 / 请求减少租金或者不支付租金 |
| 19 | `a723-p1-root-1719` | 723 | corrected | high | duty / 承租人 / 及时通知出租人 |
| 20 | `a724-p0-root-1720` | 724 | corrected | high | permission / 承租人 / 解除租赁合同 |
| 21 | `a724-p1-一-1721` | 724 | rejected | high | 拒绝：本项只是root-1720解除权限的触发情形，无独立规范主体和规范谓语 |
| 22 | `a724-p2-二-1722` | 724 | rejected | high | 拒绝：“租赁物权属有争议”只是root-1720解除权限的择一事由 |
| 23 | `a724-p3-三-1723` | 724 | rejected | high | 拒绝：本项只是root-1720解除权限的择一事由 |
| 24 | `a725-p0-root-1724` | 725 | corrected | high | effect / 承租人、出租人 / 租赁物在承租人按照租赁合同占有期限内发生所有权变动不影响租赁合同的效力 |
| 25 | `a726-p0-root-1725` | 726 | corrected | medium | duty / 出租人 / 在出卖之前的合理期限内通知承租人；consequence=承租人享有以同等条件优先购买的权利 |
| 26 | `a726-p0-root-1726` | 726 | rejected | high | 拒绝：纯但书只排除优先购买权，没有独立主体或动作 |
| 27 | `a726-p1-root-1727` | 726 | corrected | high | effect / 承租人 / 视为承租人放弃优先购买权 |
| 28 | `a727-p0-root-1728` | 727 | corrected | high | duty / 出租人 / 在拍卖五日前通知承租人 |
| 29 | `a727-p0-root-1729` | 727 | corrected | high | effect / 承租人 / 视为承租人放弃优先购买权 |
| 30 | `a728-p0-root-1730` | 728 | corrected | high | right / 承租人 / 请求出租人承担赔偿责任 |
| 31 | `a728-p0-root-1731` | 728 | corrected | high | effect / 出租人、第三人 / 出租人与第三人订立的房屋买卖合同的效力不受影响 |
| 32 | `a729-p0-root-1732` | 729 | rejected | high | 拒绝：与root-1733同引文 |
| 33 | `a729-p0-root-1733` | 729 | corrected | high | permission / 承租人 / 请求减少租金或者不支付租金 |
| 34 | `a729-p0-root-1734` | 729 | corrected | high | permission / 承租人 / 解除租赁合同 |
| 35 | `a730-p0-root-1735` | 730 | corrected | high | effect / 当事人 / 视为不定期租赁 |
| 36 | `a730-p0-root-1736` | 730 | corrected | high | permission / 当事人 / 随时解除合同 |
| 37 | `a730-p0-root-1737` | 730 | corrected | high | duty / 当事人 / 在合理期限之前通知对方 |
| 38 | `a731-p0-root-1738` | 731 | corrected | high | permission / 承租人 / 随时解除合同 |
| 39 | `a732-p0-root-1739` | 732 | corrected | high | right / 与其生前共同居住的人或者共同经营人 / 按照原租赁合同租赁该房屋 |
| 40 | `a733-p0-root-1740` | 733 | corrected | high | duty / 承租人 / 返还租赁物 |
| 41 | `a733-p0-root-1741` | 733 | corrected | high | duty / 承租人 / 使返还的租赁物符合按照约定或者根据租赁物的性质使用后的状态 |
| 42 | `a734-p0-root-1742` | 734 | corrected | high | effect / 承租人、出租人 / 原租赁合同继续有效且租赁期限为不定期 |
| 43 | `a734-p1-root-1743` | 734 | corrected | high | right / 房屋承租人 / 享有以同等条件优先承租的权利 |
| 44 | `a735-p0-root-1744` | 735 | corrected | high | definition / 未标明 / 融资租赁合同是出租人根据承租人对出卖人、租赁物的选择，向出卖人购买租赁物，提供给承租人使用，承租人支付租金的合同 |
| 45 | `a736-p0-root-1745` | 736 | corrected | high | definition / 未标明 / 融资租赁合同的内容一般包括租赁物的名称、数量、规格、技术性能、检验方法，租赁期限，租金构成及其支付期限和方式、币种，租赁期限届满租赁物的归属等条款 |
| 46 | `a736-p1-root-1746` | 736 | corrected | high | duty / 融资租赁合同当事人 / 采用书面形式 |
| 47 | `a737-p0-root-1747` | 737 | corrected | high | effect / 当事人 / 以虚构租赁物方式订立的融资租赁合同无效 |
| 48 | `a738-p0-root-1748` | 738 | corrected | high | effect / 出租人 / 出租人未取得行政许可不影响融资租赁合同的效力 |
| 49 | `a739-p0-root-1749` | 739 | corrected | medium | duty / 出卖人 / 按照约定向承租人交付标的物；consequence=承租人享有与受领标的物有关的买受人的权利 |
| 50 | `a740-p0-root-1750` | 740 | corrected | high | permission / 承租人 / 拒绝受领出卖人向其交付的标的物 |
| 51 | `a740-p1-一-1751` | 740 | rejected | high | 拒绝：“标的物严重不符合约定”只是root-1750拒绝受领权限的触发情形，无独立规范谓语 |
| 52 | `a740-p2-二-1752` | 740 | rejected | high | 拒绝：本项只是root-1750拒绝受领权限的触发情形，含催告后合理期限要件 |
| 53 | `a740-p3-root-1753` | 740 | corrected | high | duty / 承租人 / 及时通知出租人 |
| 54 | `a741-p0-root-1754` | 741 | corrected | high | permission / 出租人、出卖人、承租人 / 约定出卖人不履行买卖合同义务时由承租人行使索赔的权利 |
| 55 | `a741-p0-root-1755` | 741 | corrected | high | duty / 出租人 / 协助承租人行使索赔权利 |
| 56 | `a742-p0-root-1756` | 742 | corrected | high | effect / 承租人 / 承租人对出卖人行使索赔权利不影响其履行支付租金的义务 |
| 57 | `a742-p0-root-1757` | 742 | corrected | high | right / 承租人 / 请求减免相应租金 |
| 58 | `a743-p0-root-1758` | 743 | corrected | high | right / 承租人 / 请求出租人承担相应的责任 |
| 59 | `a743-p1-一-1759` | 743 | rejected | high | 拒绝：本项只是root-1758责任请求权的触发情形 |
| 60 | `a743-p2-二-1760` | 743 | rejected | high | 拒绝：本项只是root-1758责任请求权的触发情形 |
| 61 | `a743-p3-root-1761` | 743 | corrected | high | right / 承租人 / 请求出租人承担赔偿责任 |
| 62 | `a744-p0-root-1762` | 744 | corrected | high | prohibition / 出租人 / 变更与承租人有关的合同内容 |
| 63 | `a745-p0-root-1763` | 745 | rejected | high | 拒绝：与root-1764同引文 |
| 64 | `a745-p0-root-1764` | 745 | corrected | high | prohibition / 出租人 / 对抗善意第三人 |
| 65 | `a746-p0-root-1765` | 746 | corrected | high | duty / 融资租赁合同当事人 / 根据购买租赁物的大部分或者全部成本以及出租人的合理利润确定租金 |
| 66 | `a747-p0-root-1766` | 747 | corrected | high | effect / 出租人 / 租赁物不符合约定或者不符合使用目的时不承担责任 |
| 67 | `a747-p0-root-1767` | 747 | rejected | high | 拒绝：纯但书只排除出租人不承担责任的效果，没有独立主体或动作 |
| 68 | `a748-p0-root-1768` | 748 | corrected | high | duty / 出租人 / 保证承租人对租赁物的占有和使用 |
| 69 | `a748-p1-root-1769` | 748 | corrected | high | right / 承租人 / 请求出租人赔偿损失 |
| 70 | `a748-p2-一-1770` | 748 | rejected | high | 拒绝：本项只是root-1769赔偿请求权的触发情形，无独立规范谓语 |
| 71 | `a748-p3-二-1771` | 748 | rejected | high | 拒绝：本项只是root-1769赔偿请求权的触发情形 |
| 72 | `a748-p4-三-1772` | 748 | rejected | high | 拒绝：本项只是root-1769赔偿请求权的触发情形 |
| 73 | `a748-p5-四-1773` | 748 | rejected | high | 拒绝：本项只是root-1769赔偿请求权的兜底触发情形 |
| 74 | `a749-p0-root-1774` | 749 | corrected | high | effect / 出租人 / 承租人占有租赁物期间因租赁物造成第三人人身损害或者财产损失时不承担责任 |
| 75 | `a750-p0-root-1775` | 750 | corrected | high | duty / 承租人 / 妥善保管、使用租赁物 |
| 76 | `a750-p1-root-1776` | 750 | corrected | high | duty / 承租人 / 履行占有租赁物期间的维修义务 |
| 77 | `a751-p0-root-1777` | 751 | corrected | high | right / 出租人 / 请求承租人继续支付租金 |
| 78 | `a752-p0-root-1778` | 752 | corrected | high | duty / 承租人 / 按照约定支付租金 |
| 79 | `a752-p0-root-1779` | 752 | corrected | high | right / 出租人 / 请求承租人支付全部租金 |
| 80 | `a752-p0-root-1780` | 752 | corrected | high | permission / 出租人 / 解除融资租赁合同并收回租赁物 |
| 81 | `a753-p0-root-1781` | 753 | corrected | high | permission / 出租人 / 解除融资租赁合同 |
| 82 | `a754-p0-root-1782` | 754 | corrected | high | permission / 出租人或者承租人 / 解除融资租赁合同 |
| 83 | `a754-p1-一-1783` | 754 | rejected | high | 拒绝：本项只是root-1782解除权限的触发情形 |
| 84 | `a754-p2-二-1784` | 754 | rejected | high | 拒绝：本项只是root-1782解除权限的触发情形 |
| 85 | `a754-p3-三-1785` | 754 | rejected | high | 拒绝：本项只是root-1782解除权限的触发情形 |
| 86 | `a755-p0-root-1786` | 755 | corrected | high | right / 出租人 / 请求承租人赔偿相应损失 |
| 87 | `a755-p0-root-1787` | 755 | rejected | high | 拒绝：纯但书只排除出租人的赔偿请求权，没有独立主体或动作 |
| 88 | `a755-p1-root-1788` | 755 | corrected | high | effect / 承租人 / 出租人的损失已经在买卖合同解除、被确认无效或者被撤销时获得赔偿的，承租人不再承担相应的赔偿责任 |
| 89 | `a756-p0-root-1789` | 756 | rejected | high | 拒绝：与root-1790同引文 |
| 90 | `a756-p0-root-1790` | 756 | corrected | high | permission / 出租人 / 请求承租人按照租赁物折旧情况给予补偿 |
| 91 | `a757-p0-root-1791` | 757 | corrected | high | permission / 出租人、承租人 / 约定租赁期限届满租赁物的归属 |
| 92 | `a757-p0-root-1792` | 757 | corrected | high | effect / 出租人 / 租赁物的所有权归出租人 |
| 93 | `a758-p0-root-1793` | 758 | corrected | high | permission / 承租人 / 请求相应返还 |
| 94 | `a758-p1-root-1794` | 758 | corrected | high | right / 出租人 / 请求承租人给予合理补偿 |
| 95 | `a759-p0-root-1795` | 759 | corrected | high | effect / 承租人 / 视为约定的租金义务履行完毕后租赁物的所有权归承租人 |
| 96 | `a760-p0-root-1796` | 760 | corrected | high | effect / 当事人 / 融资租赁合同无效时按照当事人关于租赁物归属的约定处理 |
| 97 | `a760-p0-root-1797` | 760 | corrected | high | duty / 承租人 / 将租赁物返还出租人 |
| 98 | `a760-p0-root-1798` | 760 | corrected | medium | effect / 承租人、出租人 / 租赁物的所有权归承租人；consequence=由承租人给予出租人合理补偿 |
| 99 | `a761-p0-root-1799` | 761 | corrected | high | definition / 未标明 / 保理合同是应收账款债权人将现有的或者将有的应收账款转让给保理人，保理人提供资金融通、应收账款管理或者催收、应收账款债务人付款担保等服务的合同 |
| 100 | `a762-p0-root-1800` | 762 | corrected | high | definition / 未标明 / 保理合同的内容一般包括业务类型、服务范围、服务期限、基础交易合同情况、应收账款信息、保理融资款或者服务报酬及其支付方式等条款 |

## 八、交付校验

- `norm-c029.jsonl`：100 行，100 个唯一 norm_id，顺序与输入 1701—1800 完全一致。
- corrected 行均含完整 corrected_template、corrected_applicability、corrected_inherited_from；rejected 行修正字段为 null。
- corrected_quote 仅用于 8 个合并主干的连续原文扩展；table 无需修正。
- 未修改 inventory、黄金集、源码或 Lean 文件。
