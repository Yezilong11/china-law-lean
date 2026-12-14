# norm-c027 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c027.jsonl](<reviews/round2/norm-review/slices-compact/norm-c027.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国民法典》（`civil-code-2020`，2020 年公布，2021 年 1 月 1 日施行，仓内标记为现行有效）第六百二十二条至第六百六十六条，实例序号 1501—1600。
- 原文依据：[civil-code-2020.json](<data/normalized/civil-code-2020.json>)。100/100 条原 `quote` 均为对应条文的逐字连续子串；100 个 `norm_id` 均与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 唯一对应。compact slice 的 conditions/exceptions 使用字符串，inventory 使用带 `polarity`、`scope` 的对象；除表示形式外，100 条语义与 span 字段无差异。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖民法典本片，但本片仍出现其揭示的同型系统缺陷，详见第七节。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中 `civil-code-2020` 的 `skipped_fragments` 为 0，不涉及附件/附表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf>)。本轮未修改 inventory、黄金集、源码或 Lean 文件。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；纯但书、单纯列举条件和重复切分不独立成规范，法律效果不冒充程序动作。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 86 | 86% |
| rejected | 14 | 14% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 97，medium 3，low 0**。

修正字段分布如下（仅统计 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 27 | other/procedure 泛化，效果、定义、禁止、义务或权限误判 |
| actor_role | 79 | 法律、行政法规等来源词错作主体；明示主体未标注；条件中混入主体 |
| action_key | 53 | 条号/序号残留、连接词残片、条件或主体混入动作、对象缺失 |
| stage | 52 | 一般规则与合同履行、通知抢修、权利行使阶段错配 |
| conditions | 78 | 整句重复、主体残留、‘下列’占位、触发要件缺失或跨句污染 |
| exceptions | 8 | 纯但书独立成例、例外未并入主规则、例外范围不准 |
| time_scope | 27 | 催告后合理期限、试用期、交付前后、回赎期限、除斥期间未结构化 |
| inherited_from | 22 | 自引用、错误串联、平行规则误继承、重复实例未拒绝 |
| consequence | 22 | 责任或效果混入事实、条号或空后果 |
| priority | 4 | 主规则误标 exception 或真正的例外未标注 |
| quote | 6 | 主规则未吸收应合并的但书或列举 |

## 三、主要缺陷与修正

### 3.1 模态与主体

- 第622—624、630—631、637—640、650、662条的期限拟制、检验标准、孳息归属、解除效力、试用效果、风险分配和瑕疵免责，改为 `effect`；第648—649、657条合同定义改为 `definition`。
- 第639、641第二款、648第二款改为 `prohibition`；第625—626、627—629、635—636、651—655、659、661—662条中真正义务改为 `duty`；第642条取回权和第663—664条撤销权期限改为 `right`。
- 明示主体全部补全：买受人、出卖人、供电人、用电人、赠与人、受赠人等。第622条第二款、第644—645条等无单一行为主体的适用规则保留 `未标明`，不再让“法律”“行政法规”承担行为。

### 3.2 动作、条件与例外

- 清除条号、序号、连接词和主体残片，典型包括“购买标的物也”“在标的物所”“转移前买受人……”以及“赔偿·前置义务”等错误模板身份。
- 第642条取回权、第663条撤销权的三项列举情形各合并为一个择一条件并入主干 conditions；第630、658条纯但书并入主规则 exceptions；第662条后两款例外责任并入首句免责规则的 exceptions。
- 责任实例只保留“责任主体＋触发违法行为/违约行为＋损害结果”， generic“承担赔偿责任”进入 consequence，不再拼入 action_key。

### 3.3 期间、阶段与继承

- 合同履行、付款、交付、风险、取回、回赎、返还及撤销权行使使用 `execution`；通知、中断供电和抢修使用 `service`；合同定义、一般适用和撤销权配置使用 `general`。
- 补全交付前后、试用期内、权利转移前、催告后合理期限、回赎期限、一年/六个月撤销权期间等 time_scope。
- 清除第638、660条自引用；平行规则不错误串联；第642—643条取回—协商—回赎—变价—返还—清偿的继承关系按实际依赖重建。

## 四、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 保留拆分 | `a629-p0-root-1513` / `1514` / `1515` | 接收或拒绝权限、接收后付款义务、拒绝后通知义务分例 |
| 保留拆分 | `a634-p0-root-1526` / `1527` | 全部价款请求或解除权限、解除后使用费请求权分例 |
| 保留拆分 | `a635-p0-root-1528` / `1529` / `1530` | 封存义务、说明许可、质量同一义务分例 |
| 保留拆分 | `a638-p0-root-1534` / `1535` / `1536` / `1537` | 购买权限、拒绝权限、届满视为购买、行为视为同意购买分例 |
| 保留拆分 | `a643-p1-root-1553` / `1554` / `1555` | 变价权限、余款返还义务、不足清偿义务分例 |
| 保留拆分 | `a660-p0-root-1584` / `a660-p1-root-1586` | 交付请求权限、毁损灭失赔偿责任分例 |
| 拒绝重复切分 | `a641-p0-root-1541`、`a641-p1-root-1543`、`a642-p0-root-1544` / `1545`、`a660-p0-root-1583`、`a660-p1-root-1585` | 同句重复或残片，分别由 root-1540、1542、1546、1584、1586 承载 |
| 拒绝纯但书并合并 | `a630-p0-root-1518` → root-1516/1517；`a658-p1-root-1581` → root-1580 | 但书并入主规则 exceptions，并扩展主规则引文 |
| 拒绝条件项并合并 | `a642-p1-一-1547` / `p2-二-1548` / `p3-三-1549` → root-1546；`a663-p1-一-1593` / `p2-二-1594` / `p3-三-1595` → root-1592 | 列举项是触发条件，不是独立义务、程序或责任 |

## 五、confirmed_correct 与需法律复核

- `confirmed_correct`：无。每个保留实例至少在主体、模态、动作、阶段、条件、例外、期间或继承之一需要修正；这不是引文错误。
- `needs_legal_review`：无。所有实体法问题均可依现行民法典文本确定。
- medium confidence 3 条：第631条两项的主体“买受人”依买卖合同语境推定；第659条原文未明示手续办理义务人，保留 `未标明`，不臆断为赠与人或双方。

## 六、引文与结构校验

- 原引文逐字校验：**100/100** 通过；本片无 span mismatch。
- 非空 `corrected_quote`：**6** 条，均用于吸收被拒绝的但书、列举项或后续例外，且均为对应 normalized 条文的连续子串。
- 100 条均为正文 `main`，`table={}` 正确；未发现需恢复的表格或附件规范。
- JSONL 100 行，`norm_id` 100/100 唯一且与输入顺序一致；86 个 corrected 均含完整模板、applicability、继承字段；14 个 rejected 的修正对象为 null。

## 七、与两份历史缺陷报告的交叉核对

### 7.1 major-defects

[major-defects.md](<reviews/legal-experts/major-defects.md>) 的两项 major 分别针对劳动合同法通用赔偿责任和立法法第111条备案审查，本片没有直接重叠；但失败模式同型：

- **来源词/对象作主体**：第622条“行政法规”、第625条“法律”、第646条“法律”错位，与立法法第111条“地方性法规、政府”被当作审查主体同源。
- **情态与动作边界误判**：第639条无权请求、第641条不得对抗、第658/660条条件中的“不得撤销”被误作 other/prohibition，与 major-defects 所述“需要误作 duty”同类。
- **动作残片与条件污染**：第638条“购买标的物也”、第641条“在标的物所”、第642条三项条件独立成例，与“根据/并”残片及触发行为丢失同型。
- **责任身份过粗**：第651—655、660、662条已补全供电人、用电人、赠与人等责任主体，未继续仅以泛称“当事人”或“赔偿·前置义务”作为规则身份。

### 7.2 skipped-fragments

[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) 统计的 1,009 个碎片不包含 `civil-code-2020`；inventory 中该文档 `skipped_fragments=0`。本片 100 条全部 `region=main`、`table={}`，故不涉及附件三、税率表、事故等级表或定义碎片恢复分支。

## 八、逐条覆盖索引

> 完整修正模板、applicability、引文、继承、证据和官方 URL 见 [norm-c027.jsonl](<reviews/round2/norm-review/results/norm-c027.jsonl>)。下表覆盖全部 100 条，顺序与输入一致。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 修正后动作/处理 |
|---:|---|---:|---|---|---|
| 1 | `a622-p0-root-1501` | 622 | corrected | high | 将约定检验期限仅视为外观瑕疵异议期限 |
| 2 | `a622-p1-root-1502` | 622 | corrected | high | 以法律、行政法规规定的期限为准 |
| 3 | `a623-p0-root-1503` | 623 | corrected | high | 推定买受人已经对数量和外观瑕疵进行检验 |
| 4 | `a624-p0-root-1504` | 624 | corrected | high | 以出卖人和买受人约定的检验标准为准 |
| 5 | `a625-p0-root-1505` | 625 | corrected | high | 自行或者委托第三人回收标的物 |
| 6 | `a626-p0-root-1506` | 626 | corrected | high | 按照约定的数额和支付方式支付价款 |
| 7 | `a626-p0-root-1507` | 626 | corrected | high | 适用本法第五百一十条、第五百一十一条第二项和第五项的规定 |
| 8 | `a627-p0-root-1508` | 627 | corrected | high | 按照约定的地点支付价款 |
| 9 | `a627-p0-root-1509` | 627 | corrected | high | 在出卖人的营业地支付价款 |
| 10 | `a627-p0-root-1510` | 627 | corrected | high | 在交付标的物或者交付提取标的物单证的所在地支付价款 |
| 11 | `a628-p0-root-1511` | 628 | corrected | high | 按照约定的时间支付价款 |
| 12 | `a628-p0-root-1512` | 628 | corrected | high | 在收到标的物或者提取标的物单证的同时支付价款 |
| 13 | `a629-p0-root-1513` | 629 | corrected | high | 接收或者拒绝接收多交的部分 |
| 14 | `a629-p0-root-1514` | 629 | corrected | high | 按照约定的价格支付价款 |
| 15 | `a629-p0-root-1515` | 629 | corrected | high | 及时通知出卖人 |
| 16 | `a630-p0-root-1516` | 630 | corrected | high | 交付前产生的孳息归出卖人所有 |
| 17 | `a630-p0-root-1517` | 630 | corrected | high | 交付后产生的孳息归买受人所有 |
| 18 | `a630-p0-root-1518` | 630 | rejected | high | 拒绝：第630条末句‘但是，当事人另有约定的除外’是纯但书，没有独立主体或行为；拒绝独立成规范，已并入root-1516、root-1517的exceptions并扩展两条引文。 |
| 19 | `a631-p0-root-1519` | 631 | corrected | medium | 解除合同的效力及于从物 |
| 20 | `a631-p0-root-1520` | 631 | corrected | medium | 解除的效力不及于主物 |
| 21 | `a632-p0-root-1521` | 632 | corrected | high | 就该物解除合同 |
| 22 | `a632-p0-root-1522` | 632 | corrected | high | 就数物解除合同 |
| 23 | `a633-p0-root-1523` | 633 | corrected | high | 就该批标的物解除合同 |
| 24 | `a633-p1-root-1524` | 633 | corrected | high | 就该批以及之后其他各批标的物解除合同 |
| 25 | `a633-p2-root-1525` | 633 | corrected | high | 就已经交付和未交付的各批标的物解除合同 |
| 26 | `a634-p0-root-1526` | 634 | corrected | high | 请求买受人支付全部价款或者解除合同 |
| 27 | `a634-p1-root-1527` | 634 | corrected | high | 向买受人请求支付该标的物的使用费 |
| 28 | `a635-p0-root-1528` | 635 | corrected | high | 封存样品 |
| 29 | `a635-p0-root-1529` | 635 | corrected | high | 对样品质量予以说明 |
| 30 | `a635-p0-root-1530` | 635 | corrected | high | 交付与样品及其说明质量相同的标的物 |
| 31 | `a636-p0-root-1531` | 636 | corrected | high | 使交付的标的物质量符合同种物的通常标准 |
| 32 | `a637-p0-root-1532` | 637 | corrected | high | 约定标的物的试用期限 |
| 33 | `a637-p0-root-1533` | 637 | corrected | high | 确定试用期限 |
| 34 | `a638-p0-root-1534` | 638 | corrected | high | 购买标的物 |
| 35 | `a638-p0-root-1535` | 638 | corrected | high | 拒绝购买标的物 |
| 36 | `a638-p0-root-1536` | 638 | corrected | high | 视为购买 |
| 37 | `a638-p1-root-1537` | 638 | corrected | high | 视为同意购买 |
| 38 | `a639-p0-root-1538` | 639 | corrected | high | 请求买受人支付标的物使用费 |
| 39 | `a640-p0-root-1539` | 640 | corrected | high | 承担标的物毁损、灭失的风险 |
| 40 | `a641-p0-root-1540` | 641 | corrected | high | 在买卖合同中约定买受人未履行支付价款或者其他义务时标的物所有权属于出卖人 |
| 41 | `a641-p0-root-1541` | 641 | rejected | high | 拒绝：第641条首句root-1541与root-1540引用同一句，‘属于出卖人’只是所有权保留约定的内容片段，不是独立权利规范；拒绝并并入root-1540的完整动作。 |
| 42 | `a641-p1-root-1542` | 641 | corrected | high | 对抗善意第三人 |
| 43 | `a641-p1-root-1543` | 641 | rejected | high | 拒绝：第641条第二款root-1543与root-1542引用同一句，构成重复禁止实例；保留并修正root-1542，拒绝本行。 |
| 44 | `a642-p0-root-1544` | 642 | rejected | high | 拒绝：第642条主干root-1544、root-1545、root-1546引用同一句，本行action_key‘在标的物所’为残片；拒绝重复实例，由root-1546承载完整取回权。 |
| 45 | `a642-p0-root-1545` | 642 | rejected | high | 拒绝：第642条主干root-1545是同一取回权的重复切分，动作以‘出卖人’结尾且条件仅有‘有下列情形之一’；拒绝并由root-1546承载完整规则。 |
| 46 | `a642-p0-root-1546` | 642 | corrected | high | 取回标的物 |
| 47 | `a642-p1-一-1547` | 642 | rejected | high | 拒绝：第642条第（一）项只是取回权的触发情形，不是独立程序义务；拒绝并并入root-1546的conditions，原procedure和序号动作键不成立。 |
| 48 | `a642-p2-二-1548` | 642 | rejected | high | 拒绝：第642条第（二）项只是取回权的触发情形，不是独立程序规范；拒绝并并入root-1546的conditions。 |
| 49 | `a642-p3-三-1549` | 642 | rejected | high | 拒绝：第642条第（三）项只是取回权的触发情形，不是法律责任；原liability及consequence复制事实错误，拒绝并并入root-1546的conditions。 |
| 50 | `a642-p4-root-1550` | 642 | corrected | high | 与买受人协商取回标的物 |
| 51 | `a642-p4-root-1551` | 642 | corrected | high | 参照适用担保物权的实现程序 |
| 52 | `a643-p0-root-1552` | 643 | corrected | high | 请求回赎标的物 |
| 53 | `a643-p1-root-1553` | 643 | corrected | high | 以合理价格将标的物出卖给第三人 |
| 54 | `a643-p1-root-1554` | 643 | corrected | high | 将剩余价款返还买受人 |
| 55 | `a643-p1-root-1555` | 643 | corrected | high | 清偿不足部分 |
| 56 | `a644-p0-root-1556` | 644 | corrected | high | 依照有关法律、行政法规的规定确定招标投标买卖当事人的权利和义务并适用招标投标程序 |
| 57 | `a645-p0-root-1557` | 645 | corrected | high | 依照有关法律、行政法规的规定确定拍卖当事人的权利和义务并适用拍卖程序 |
| 58 | `a646-p0-root-1558` | 646 | corrected | high | 依照法律对其他有偿合同的规定 |
| 59 | `a646-p0-root-1559` | 646 | corrected | high | 参照适用买卖合同的有关规定 |
| 60 | `a647-p0-root-1560` | 647 | corrected | high | 参照适用买卖合同的有关规定 |
| 61 | `a648-p0-root-1561` | 648 | corrected | high | 供用电合同的定义 |
| 62 | `a648-p1-root-1562` | 648 | corrected | high | 拒绝用电人合理的订立合同要求 |
| 63 | `a649-p0-root-1563` | 649 | corrected | high | 供用电合同内容的一般条款 |
| 64 | `a650-p0-root-1564` | 650 | corrected | high | 按照当事人约定确定履行地点 |
| 65 | `a650-p0-root-1565` | 650 | corrected | high | 以供电设施的产权分界处为履行地点 |
| 66 | `a651-p0-root-1566` | 651 | corrected | high | 按照国家规定的供电质量标准和约定安全供电 |
| 67 | `a651-p0-root-1567` | 651 | corrected | high | 向用电人承担赔偿责任 |
| 68 | `a652-p0-root-1568` | 652 | corrected | high | 按照国家有关规定事先通知用电人 |
| 69 | `a652-p0-root-1569` | 652 | corrected | high | 向用电人承担赔偿责任 |
| 70 | `a653-p0-root-1570` | 653 | corrected | high | 按照国家有关规定及时抢修 |
| 71 | `a653-p0-root-1571` | 653 | corrected | high | 向用电人承担赔偿责任 |
| 72 | `a654-p0-root-1572` | 654 | corrected | high | 按照国家有关规定和当事人的约定及时支付电费 |
| 73 | `a654-p0-root-1573` | 654 | corrected | high | 按照约定支付违约金 |
| 74 | `a654-p0-root-1574` | 654 | corrected | high | 按照国家规定的程序中止供电 |
| 75 | `a654-p1-root-1575` | 654 | corrected | high | 事先通知用电人 |
| 76 | `a655-p0-root-1576` | 655 | corrected | high | 按照国家有关规定和当事人的约定安全、节约和计划用电 |
| 77 | `a655-p0-root-1577` | 655 | corrected | high | 向供电人承担赔偿责任 |
| 78 | `a656-p0-root-1578` | 656 | corrected | high | 参照适用供用电合同的有关规定 |
| 79 | `a657-p0-root-1579` | 657 | corrected | high | 赠与合同的定义 |
| 80 | `a658-p0-root-1580` | 658 | corrected | high | 撤销赠与 |
| 81 | `a658-p1-root-1581` | 658 | rejected | high | 拒绝：第658条第二款‘不适用前款规定’是纯但书，不是独立prohibition；拒绝并并入root-1580的exceptions，同时扩展root-1580引文。 |
| 82 | `a659-p0-root-1582` | 659 | corrected | medium | 办理有关手续 |
| 83 | `a660-p0-root-1583` | 660 | rejected | high | 拒绝：第660条root-1583与root-1584同引一句，‘不得撤销’只出现在法定合同类型条件中，并非本句独立的禁止规范；拒绝错误prohibition，保留root-1584的交付请求权。 |
| 84 | `a660-p0-root-1584` | 660 | corrected | high | 请求交付赠与财产 |
| 85 | `a660-p1-root-1585` | 660 | rejected | high | 拒绝：第660条第二款root-1585与root-1586同引一句，本行只是‘赠与人应当承担赔偿责任’的义务碎片；真正规范是赔偿责任，由root-1586承载，拒绝本行。 |
| 86 | `a660-p1-root-1586` | 660 | corrected | high | 承担赔偿责任 |
| 87 | `a661-p0-root-1587` | 661 | corrected | high | 附义务 |
| 88 | `a661-p1-root-1588` | 661 | corrected | high | 按照约定履行义务 |
| 89 | `a662-p0-root-1589` | 662 | corrected | high | 不承担责任 |
| 90 | `a662-p0-root-1590` | 662 | corrected | high | 在附义务的限度内承担与出卖人相同的责任 |
| 91 | `a662-p1-root-1591` | 662 | corrected | high | 承担赔偿责任 |
| 92 | `a663-p0-root-1592` | 663 | corrected | high | 撤销赠与 |
| 93 | `a663-p1-一-1593` | 663 | rejected | high | 拒绝：第663条第（一）项只是撤销权的触发情形，没有独立规范行为；拒绝并并入root-1592的conditions，原other和序号动作键不成立。 |
| 94 | `a663-p2-二-1594` | 663 | rejected | high | 拒绝：第663条第（二）项只是撤销权的触发情形，不是独立execution义务；原条件误为‘有下列情形之一’，拒绝并并入root-1592。 |
| 95 | `a663-p3-三-1595` | 663 | rejected | high | 拒绝：第663条第（三）项只是撤销权的触发情形，不是独立规范；拒绝并并入root-1592的conditions。 |
| 96 | `a663-p4-root-1596` | 663 | corrected | high | 行使撤销权 |
| 97 | `a664-p0-root-1597` | 664 | corrected | high | 撤销赠与 |
| 98 | `a664-p1-root-1598` | 664 | corrected | high | 行使撤销权 |
| 99 | `a665-p0-root-1599` | 665 | corrected | high | 向受赠人请求返还赠与的财产 |
| 100 | `a666-p0-root-1600` | 666 | corrected | high | 不再履行赠与义务 |

## 九、限制

- 本轮只复核分配的 100 个实例，不推断全库同类缺陷发生率；未修改 inventory、黄金集、源码或 Lean 文件。
- 所有可落地修正以 [norm-c027.jsonl](<reviews/round2/norm-review/results/norm-c027.jsonl>) 的 `corrected_template` / `corrected_applicability` / `corrected_quote` / `corrected_inherited_from` 为准。
- official_url 使用 normalized 文档登记的国家法律法规数据库详情页；结论以仓内官方来源快照为准。
