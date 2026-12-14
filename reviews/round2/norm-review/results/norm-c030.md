# norm-c030 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c030.jsonl](<reviews/round2/norm-review/slices-compact/norm-c030.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国民法典》（`civil-code-2020`，2020-05-28 公布，2021-01-01 施行，仓内标记为现行有效）第七百六十二条至第八百零九条，实例序号 1801—1900。
- 原文依据：[civil-code-2020.json](<data/normalized/civil-code-2020.json>)；规范身份、span、template 与 applicability 依据 [inventory_v2.json](<data/semantic/inventory_v2.json>)。100/100 个 `norm_id` 唯一对应，100/100 原 `quote` 均为对应条文逐字连续子串，且与 inventory span 完全一致。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖民法典本片；本片仍出现其揭示的“来源/对象作主体、动作残片、条件污染、模态误判、错误继承”同型缺陷。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中 `civil-code-2020` 的 `skipped_fragments=0`，不涉及附件、税率表或事故等级表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf>)。本轮只写本报告与同名 JSONL，未修改 inventory、黄金集、源码或 Lean 文件。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；定义不重复入条件，法律效果不冒充程序动作，纯但书并入 exceptions，列举分项继承实际主干，拒绝同 span 的虚假模态/重复残片。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 99 | 99% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 95**，**medium 5**，**low 0**。

修正字段分布如下（仅统计 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 23 | 法律效果、权利、责任、定义、禁止与义务边界误判 |
| actor_role | 91 | 保理人、承揽人、定作人、发包人、承包人等明确主体遗漏，国家/法律/当事人错位 |
| action_key | 50 | 动作截断、对象遗漏、整句重复、但书混入 |
| stage | 72 | 定义、履行、通知、检查、裁判与执行阶段混用 |
| conditions | 88 | 触发行为、累积前提、损害结果与列举主干未分层 |
| exceptions | 3 | 保理人明知、当事人另有约定、不宜折价拍卖等例外作用域错误 |
| time_scope | 16 | 及时、合理期限、完成工作前、验收合格后等未提取 |
| inherited_from | 36 | 独立规则误继承、并列分项串联、应继承主干未继承 |
| consequence | 18 | 复合责任、无需返还、优先顺位等效果未分离 |
| priority | 5 | 含但书的主规则被标成例外规则 |
| quote | 0 | 100/100 原引文逐字准确，无需 corrected_quote |
| table | 0 | 100/100 为空且正确 |

## 三、主要缺陷与修正

### 3.1 模态与主体

- 第765、768条改为 `effect`，承载变更/终止不发生效力与应收账款取得顺位；第783、807条优先受偿/拒绝交付等改为 `right`；第786、791、793、800—804条相关责任规范改为 `liability`；第799条“方可交付使用”改为 `permission`，不夸大为交付义务。
- 第770、788、809条合同定义由 `other/procedure` 改为 `definition`；第769、796、808条补充适用规则保留或改为 `procedure`。
- 大量 `未标明` 补为实际主体：保理人、应收账款债务人、承揽人、定作人、发包人、承包人、勘察人/设计人、施工人、共同承揽人等。第792条“国家”是重大建设工程的修饰语，第796条“法律”是规范来源，均不当作行为主体。

### 3.2 动作、条件、例外与期间

- 清除 action_key 中的条号、序号和“也/确/并”等残片，补足“支付报酬”“订立合同”“适用”等行为核心。
- 删除定义全文、主体残留和“下列”式整句重复；第801条责任条件由五项堆叠收敛为“修理/返工/改建后”与“逾期交付”两项。
- 第763、772、783、786、807条但书进入 exceptions，主规则 priority 不再误标 exception；第793条“验收合格”是主规范条件，不是 exception。
- 将“及时”“合理期限”“承揽人完成工作前”“经验收合格后”“合理使用期限内”等写入 time_scope。

### 3.3 阶段与继承

- 定义和合同内容列举统一为 `general`；履行、付款、赔偿、解除、顺延等改为 `execution`；通知保留 `service`；检查、验收使用 `investigation`；法院拍卖和无效合同处理使用 `review`。
- 清除第775、784、785、787、803、805条自引用；清除第791条禁止转包/无资质分包/再分包/主体结构施工之间的错误串联；第768条各分支直接继承 root-1809，而不是逐项串联。

## 四、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 保留拆分 | `a766-p0-root-1805` / `1806` / `1807` | 有追索权保理的两项请求权限与剩余返还义务分例 |
| 保留拆分 | `a768-p0-root-1809`—`1812` | 登记/未登记/通知/比例四种竞合顺位分例 |
| 保留拆分 | `a775-p0-root-1824` / `1825`；`a775-p1-root-1826` / `1827` | 检验与通知、两项禁止分别成例 |
| 保留拆分 | `a778-p0-root-1832` / `1833` / `1834` | 催告、顺延、解除三项权限分例 |
| 保留拆分 | `a798-p0-root-1876` / `1877`；`a803-p0-root-1886` / `1887` | 顺延与赔偿请求分例 |
| 保留拆分 | `a807-p0-root-1896` / `1897` | 协议折价与请求法院拍卖分例 |
| 建议后续拆分 | `a767-p0-root-1808` | 向债务人主张义务与超额部分无需返还效果暂以 duty＋consequence 承载 |
| 建议后续拆分 | `a783-p0-root-1843` | 留置权与拒绝交付权暂以并列 right 动作承载 |
| 建议后续拆分 | `a800-p0-root-1882`；`a804-p0-root-1888` | 继续完善/减免费/赔偿，减损措施/赔偿等复合规范建议拆条 |
| 拒绝重复/虚假模态 | `a805-p0-root-1889` | 同 span 的误触发 prohibition 残片，规范由 root-1890 的增付费用义务承载 |

### 4.1 已拒绝清单

| norm_id | 处理 | 理由 |
|---|---|---|
| `civil-code-2020-a805-p0-root-1889` | rejected | 原文无禁止性规范；动作截断为“确或者……发包人”，与 root-1890 同 span 重复，形成虚假禁止。 |

## 五、confirmed_correct 与 needs_legal_review

- `confirmed_correct`：**0**。本片多数实例至少存在主体未标明、动作残片、条件污染、阶段错配或继承错误，不能仅因模态碰巧正确而确认整条。
- `needs_legal_review`：**0**。100 条均可依现行民法典文本确定含义；medium confidence 仅涉及省略主体的建模或复合规范拆分口径，不是实体法疑义。

## 六、与两份历史缺陷报告的交叉核对

### 6.1 major-defects

[major-defects.md](<reviews/legal-experts/major-defects.md>) 的两项 major 分别针对劳动合同法通用赔偿责任和立法法第111条备案审查，本片没有直接重叠；但失败模式同型：

- **来源词/对象作主体**：第792条“国家”、第796条“法律”被当作主体，与立法法第111条“地方性法规、政府”错作审查主体同源。
- **动作残片与条件污染**：第766、791、805条的“也/确”残片，以及整句定义、主体残留进入 conditions，与“根据/并”残片同型。
- **情态与阶段误判**：第765、768、793条法律效果被泛化为 other/procedure，第799—805条履行/责任阶段被标成 general/service。
- **责任身份过粗**：第784、787、800—805条已补全承揽人、定作人、勘察人/设计人、施工人、发包人等责任主体及触发条件，未继续只以“赔偿损失/承担赔偿责任”身份出现。

### 6.2 skipped-fragments

[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) 统计的 1,009 个碎片不包含 `civil-code-2020`；inventory 中该文档 `skipped_fragments=0`。本片 100 条全部 `region=main`、`table={}`，不涉及附件三、税率表、事故等级表或定义碎片恢复分支。

## 七、逐条覆盖索引

> 完整修正模板、applicability、继承、证据和官方 URL 见 [norm-c030.jsonl](<reviews/round2/norm-review/results/norm-c030.jsonl>)。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 修正后动作/处理 |
|---:|---|---:|---|---|---|
| 1 | `a762-p1-root-1801` | 762 | corrected | high | 采用书面形式 |
| 2 | `a763-p0-root-1802` | 763 | corrected | high | 以应收账款不存在为由对抗保理人 |
| 3 | `a764-p0-root-1803` | 764 | corrected | high | 表明保理人身份并附有必要凭证 |
| 4 | `a765-p0-root-1804` | 765 | corrected | high | 协商变更或者终止基础交易合同对保理人不发生效力 |
| 5 | `a766-p0-root-1805` | 766 | corrected | high | 向应收账款债权人主张返还保理融资款本息或者回购应收账款债权 |
| 6 | `a766-p0-root-1806` | 766 | corrected | high | 向应收账款债务人主张应收账款债权 |
| 7 | `a766-p0-root-1807` | 766 | corrected | high | 将剩余部分返还给应收账款债权人 |
| 8 | `a767-p0-root-1808` | 767 | corrected | medium | 向应收账款债务人主张应收账款债权 |
| 9 | `a768-p0-root-1809` | 768 | corrected | high | 已经登记的先于未登记的取得应收账款 |
| 10 | `a768-p0-root-1810` | 768 | corrected | high | 按照登记时间的先后顺序取得应收账款 |
| 11 | `a768-p0-root-1811` | 768 | corrected | high | 取得应收账款 |
| 12 | `a768-p0-root-1812` | 768 | corrected | high | 按照保理融资款或者服务报酬的比例取得应收账款 |
| 13 | `a769-p0-root-1813` | 769 | corrected | high | 适用本编第六章债权转让的有关规定 |
| 14 | `a770-p0-root-1814` | 770 | corrected | high | 承揽合同是承揽人按照定作人的要求完成工作、交付工作成果，定作人支付报酬的合同 |
| 15 | `a770-p1-root-1815` | 770 | corrected | high | 承揽包括加工、定作、修理、复制、测试、检验等工作 |
| 16 | `a771-p0-root-1816` | 771 | corrected | high | 承揽合同的内容一般包括承揽的标的、数量、质量、报酬，承揽方式，材料的提供，履行期限，验收标准和方法等条款 |
| 17 | `a772-p0-root-1817` | 772 | corrected | high | 以自己的设备、技术和劳力完成主要工作 |
| 18 | `a772-p1-root-1818` | 772 | corrected | high | 就该第三人完成的工作成果向定作人负责 |
| 19 | `a772-p1-root-1819` | 772 | corrected | high | 解除合同 |
| 20 | `a773-p0-root-1820` | 773 | corrected | high | 将其承揽的辅助工作交由第三人完成 |
| 21 | `a773-p0-root-1821` | 773 | corrected | high | 就该第三人完成的工作成果向定作人负责 |
| 22 | `a774-p0-root-1822` | 774 | corrected | high | 按照约定选用材料并接受定作人检验 |
| 23 | `a775-p0-root-1823` | 775 | corrected | high | 按照约定提供材料 |
| 24 | `a775-p0-root-1824` | 775 | corrected | high | 及时检验 |
| 25 | `a775-p0-root-1825` | 775 | corrected | high | 及时通知定作人更换、补齐或者采取其他补救措施 |
| 26 | `a775-p1-root-1826` | 775 | corrected | high | 擅自更换定作人提供的材料 |
| 27 | `a775-p1-root-1827` | 775 | corrected | high | 更换不需要修理的零部件 |
| 28 | `a776-p0-root-1828` | 776 | corrected | high | 及时通知定作人 |
| 29 | `a776-p0-root-1829` | 776 | corrected | high | 赔偿承揽人损失 |
| 30 | `a777-p0-root-1830` | 777 | corrected | high | 赔偿承揽人损失 |
| 31 | `a778-p0-root-1831` | 778 | corrected | high | 履行协助义务 |
| 32 | `a778-p0-root-1832` | 778 | corrected | high | 催告定作人在合理期限内履行义务 |
| 33 | `a778-p0-root-1833` | 778 | corrected | high | 顺延履行期限 |
| 34 | `a778-p0-root-1834` | 778 | corrected | high | 解除合同 |
| 35 | `a779-p0-root-1835` | 779 | corrected | high | 接受定作人必要的监督检验 |
| 36 | `a779-p0-root-1836` | 779 | corrected | high | 妨碍承揽人的正常工作 |
| 37 | `a780-p0-root-1837` | 780 | corrected | high | 向定作人交付工作成果并提交必要的技术资料和有关质量证明 |
| 38 | `a780-p0-root-1838` | 780 | corrected | high | 验收该工作成果 |
| 39 | `a781-p0-root-1839` | 781 | corrected | high | 合理选择请求承揽人承担修理、重作、减少报酬、赔偿损失等违约责任 |
| 40 | `a782-p0-root-1840` | 782 | corrected | high | 按照约定的期限支付报酬 |
| 41 | `a782-p0-root-1841` | 782 | corrected | high | 在承揽人交付工作成果时支付报酬 |
| 42 | `a782-p0-root-1842` | 782 | corrected | high | 相应支付报酬 |
| 43 | `a783-p0-root-1843` | 783 | corrected | medium | 对完成的工作成果享有留置权或者有权拒绝交付 |
| 44 | `a784-p0-root-1844` | 784 | corrected | high | 妥善保管定作人提供的材料以及完成的工作成果 |
| 45 | `a784-p0-root-1845` | 784 | corrected | high | 承担赔偿责任 |
| 46 | `a785-p0-root-1846` | 785 | corrected | high | 按照定作人的要求保守秘密 |
| 47 | `a785-p0-root-1847` | 785 | corrected | high | 留存复制品或者技术资料 |
| 48 | `a786-p0-root-1848` | 786 | corrected | high | 对定作人承担连带责任 |
| 49 | `a787-p0-root-1849` | 787 | corrected | high | 随时解除合同 |
| 50 | `a787-p0-root-1850` | 787 | corrected | high | 赔偿承揽人损失 |
| 51 | `a788-p0-root-1851` | 788 | corrected | high | 建设工程合同是承包人进行工程建设，发包人支付价款的合同 |
| 52 | `a788-p1-root-1852` | 788 | corrected | high | 建设工程合同包括工程勘察、设计、施工合同 |
| 53 | `a789-p0-root-1853` | 789 | corrected | high | 采用书面形式 |
| 54 | `a790-p0-root-1854` | 790 | corrected | high | 依照有关法律的规定公开、公平、公正进行 |
| 55 | `a791-p0-root-1855` | 791 | corrected | high | 与总承包人订立建设工程合同 |
| 56 | `a791-p0-root-1856` | 791 | corrected | high | 分别与勘察人、设计人、施工人订立勘察、设计、施工承包合同 |
| 57 | `a791-p0-root-1857` | 791 | corrected | high | 将应当由一个承包人完成的建设工程支解成若干部分发包给数个承包人 |
| 58 | `a791-p1-root-1858` | 791 | corrected | high | 将自己承包的部分工作交由第三人完成 |
| 59 | `a791-p1-root-1859` | 791 | corrected | high | 就其完成的工作成果向发包人承担连带责任 |
| 60 | `a791-p1-root-1860` | 791 | corrected | high | 将其承包的全部建设工程转包给第三人或者将其承包的全部建设工程支解以后以分包的名义分别转包给第三人 |
| 61 | `a791-p2-root-1861` | 791 | corrected | high | 将工程分包给不具备相应资质条件的单位 |
| 62 | `a791-p2-root-1862` | 791 | corrected | high | 将其承包的工程再分包 |
| 63 | `a791-p2-root-1863` | 791 | corrected | high | 自行完成建设工程主体结构的施工 |
| 64 | `a792-p0-root-1864` | 792 | corrected | high | 按照国家规定的程序和国家批准的投资计划、可行性研究报告等文件订立合同 |
| 65 | `a793-p0-root-1865` | 793 | corrected | medium | 请求参照合同关于工程价款的约定折价补偿 |
| 66 | `a793-p1-root-1866` | 793 | corrected | high | 对验收不合格的建设工程按照下列情形处理 |
| 67 | `a793-p2-一-1867` | 793 | corrected | high | 请求承包人承担修复费用 |
| 68 | `a793-p3-二-1868` | 793 | corrected | high | 无权请求参照合同关于工程价款的约定折价补偿 |
| 69 | `a793-p4-root-1869` | 793 | corrected | high | 承担相应的责任 |
| 70 | `a794-p0-root-1870` | 794 | corrected | high | 勘察、设计合同的内容一般包括提交有关基础资料和概预算等文件的期限、质量要求、费用以及其他协作条件等条款 |
| 71 | `a795-p0-root-1871` | 795 | corrected | high | 施工合同的内容一般包括工程范围、建设工期、中间交工工程的开工和竣工时间、工程质量、工程造价、技术资料交付时间、材料和设备供应责任、拨款和结算、竣工验收、质量保修范围和质量保证期、相互协作等条款 |
| 72 | `a796-p0-root-1872` | 796 | corrected | high | 与监理人采用书面形式订立委托监理合同 |
| 73 | `a796-p0-root-1873` | 796 | corrected | high | 适用本编委托合同以及其他有关法律、行政法规的规定 |
| 74 | `a797-p0-root-1874` | 797 | corrected | high | 随时对作业进度、质量进行检查 |
| 75 | `a798-p0-root-1875` | 798 | corrected | high | 通知发包人检查 |
| 76 | `a798-p0-root-1876` | 798 | corrected | high | 顺延工程日期 |
| 77 | `a798-p0-root-1877` | 798 | corrected | high | 请求赔偿停工、窝工等损失 |
| 78 | `a799-p0-root-1878` | 799 | corrected | high | 根据施工图纸及说明书、国家颁发的施工验收规范和质量检验标准及时进行验收 |
| 79 | `a799-p0-root-1879` | 799 | corrected | high | 按照约定支付价款并接收该建设工程 |
| 80 | `a799-p1-root-1880` | 799 | corrected | medium | 交付使用 |
| 81 | `a799-p1-root-1881` | 799 | corrected | high | 交付使用 |
| 82 | `a800-p0-root-1882` | 800 | corrected | high | 继续完善勘察、设计，减收或者免收勘察、设计费并赔偿损失 |
| 83 | `a801-p0-root-1883` | 801 | corrected | high | 请求施工人在合理期限内无偿修理或者返工、改建 |
| 84 | `a801-p0-root-1884` | 801 | corrected | high | 承担违约责任 |
| 85 | `a802-p0-root-1885` | 802 | corrected | high | 承担赔偿责任 |
| 86 | `a803-p0-root-1886` | 803 | corrected | high | 顺延工程日期 |
| 87 | `a803-p0-root-1887` | 803 | corrected | high | 请求赔偿停工、窝工等损失 |
| 88 | `a804-p0-root-1888` | 804 | corrected | medium | 采取措施弥补或者减少损失，赔偿承包人停工、窝工、倒运、机械设备调迁、材料和构件积压等损失和实际费用 |
| 89 | `a805-p0-root-1889` | 805 | rejected | high | 拒绝重复/虚假 prohibition，规范由 root-1890 承载 |
| 90 | `a805-p0-root-1890` | 805 | corrected | high | 按照勘察人、设计人实际消耗的工作量增付费用 |
| 91 | `a806-p0-root-1891` | 806 | corrected | high | 解除合同 |
| 92 | `a806-p1-root-1892` | 806 | corrected | high | 解除合同 |
| 93 | `a806-p2-root-1893` | 806 | corrected | high | 按照约定支付相应的工程价款 |
| 94 | `a806-p2-root-1894` | 806 | corrected | high | 参照本法第七百九十三条的规定处理 |
| 95 | `a807-p0-root-1895` | 807 | corrected | high | 催告发包人在合理期限内支付价款 |
| 96 | `a807-p0-root-1896` | 807 | corrected | high | 与发包人协议将该工程折价 |
| 97 | `a807-p0-root-1897` | 807 | corrected | high | 请求人民法院将该工程依法拍卖 |
| 98 | `a807-p0-root-1898` | 807 | corrected | high | 就该工程折价或者拍卖的价款优先受偿 |
| 99 | `a808-p0-root-1899` | 808 | corrected | high | 适用承揽合同的有关规定 |
| 100 | `a809-p0-root-1900` | 809 | corrected | high | 运输合同是承运人将旅客或者货物从起运地点运输到约定地点，旅客、托运人或者收货人支付票款或者运输费用的合同 |
