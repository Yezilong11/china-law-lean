# norm-c183 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c183.jsonl](<../slices-compact/norm-c183.jsonl>) 全部 **100** 个实例，norm_id 尾号为 **27—126**，覆盖《中华人民共和国邮政法实施细则》第11条第（二）—（七）项至第40条首句。
- 原文依据：逐条读取 [normalized 条文](<../../../../data/normalized/external-audit-ff8080816f3cbb3c016f409700e404e5.json>) 第11—40条，并逐条比对 [inventory_v2.json](<../../../../data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。程序校验结果：**100/100 quote 与对应条文逐字一致，100/100 span 偏移一致，compact 与 inventory 字段零差异**。因此所有 `corrected_quote` 均为 null。
- 专家意见：已读取 [major-defects.md](<../../../legal-experts/major-defects.md>)、[major-defects.json](<../../../legal-experts/major-defects.json>)、[skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../../legal-experts/skipped-fragments.json>)。major 两项缺陷不直接涉及本文件，但本复核沿用其“主体不得由规制对象替代、动作不得为条号/连接词残片、责任规则必须保留触发行为、枚举条件不得空泛继承”的口径。skipped-fragments 报告列示本文件 **0 个 skipped_fragments**，无需恢复隔离碎片。
- 版本边界：仅复核仓内 normalized 文本（文档版本 2026-12-10，公布日期 1990-11-12）的抽取语义，不把后续修正内容倒灌，也不对现实效力作独立断言。
- 官方来源：全国人大法律法规数据库《中华人民共和国邮政法实施细则》<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f409700e404e5>。

## 二、判定口径

1. **模态**：明确“不得/禁止”为 prohibition；“应当/必须”为 duty；“可以”为 permission；审批、备案、赔偿及费用负担分别按 procedure/liability 处理；定义、业务范围、规范制定权限分别保留 definition/other。
2. **主体**：以条文实际行为人、义务主体或权限主体为准。邮政企业、邮政工作人员、法律、国家、相关部门等对象/依据不得替代行为人；原文未明示主体时保留“未标明”，不凭空造主体。
3. **动作**：去除条号、项号及连接词残片；动作键保留核心行为及必要的触发/结果要素，通用法律后果放入 consequence。
4. **条件与例外**：引领句的实质范围、审批前提、登记条件、投递例外必须展开；定义不以整句定义作 condition；独立分句不得继承上一分句的无关条件。
5. **阶段**：一般禁止、定义、规范制定用 general；邮政登记、投递、领取、补偿用 service；审批备案用 decision；不再把一般禁止误标 execution/investigation。
6. **拆分/合并/拒绝**：引领句、纯小标题、纯条件成员拒绝独立成例；复合条款先修正主规则，并在 evidence 指明应另拆的权限/程序/责任实例；本文件严格保持100行，不增删norm_id。
7. **模板标识**：`corrected_template.id` 保留 inventory 原值以便追溯；语义校正体现在同对象的模态、主体、动作、阶段等完整字段。`action_text` 保留库存原文动作片段，quote 仍以 normalized 原文为准。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 3 | 3% |
| corrected | 90 | 90% |
| rejected | 7 | 7% |
| needs_legal_review | 0 | 0% |
| confidence=high | 92 | 92% |
| confidence=medium | 8 | 8% |
| confidence=low | 0 | 0% |

无待法律仲裁实例。medium 仅用于复合条款拆分粒度或跨条主体推定，不表示条文含义存在争议。

## 四、重点修复

- **第11条**：六项原 other/企业/工作人员/执行或调查阶段全部改为一般禁止，主体为任何单位或者个人；邮政企业及工作人员是保护对象。
- **第12—18条**：审批主体、设计单位、设施经营者、征用拆迁单位等逐一归位；清除第17条第二句、第18条第二句的跨句条件/主体污染；第16条第三款的主义务与委托权限分离表述。
- **第19—27条**：定义统一无行为主体、无条件；第22条管理/指导关系、第24条定价权限、第25条资费依据、第27条兑换权限与现金禁止均纠正；第27条自继承清除。
- **第28—34条**：印刷单位、县以上邮政企业、其他单位、其他军人、用户等主体归位；第33条引领句拒绝，九项禁寄物品分别形成完整禁止，89的“前款物品”继承整份清单。
- **第35—36条**：第35条处理义务与寄件人责任分离，费用承担继承前款（二）（三）；第36条四项登记条件完整展开，纯条件成员102—104拒绝，105保留独立“应当办妥手续”义务。
- **第37—40条**：两个方式小标题拒绝；投递、领取、交验、赔偿、补偿规则的主体和阶段全部重定位；第39条第三例清除前两款条件污染。

## 五、拒绝实例

| norm_id | 处理理由 |
|---|---|
| external-audit-ff8080816f3cbb3c016f409700e404e5-a25-p0-root-59 | 本款仅以冒号引出第25条三项资费制定/调整依据，不能独立适用；拒绝引领句，并将“制定和调整邮政业务资费”范围分配到60—62。 |
| external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p0-root-79 | 本款是“禁止寄递或者夹带下列物品”的引领句，物品范围在80—88；拒绝空泛引领实例，由各项完整禁止规范承载，89的“前款物品”改继承80—88。 |
| external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p2-一-102 | 本项只是第36条第二款登记条件之一，没有独立义务主体/法律效果；拒绝独立实例并并入101conditions。 |
| external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p3-二-103 | 本项只是门牌号数条件，公安机关是门牌编制机关而非本项规范主体；并入101conditions。 |
| external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p4-三-104 | 本项只是信报箱/收发室设施条件，不应错标公安机关或执行阶段；并入101conditions。 |
| external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p1-一-107 | “(一)按址投递”只是第37条方式小标题，不能独立适用；其实质内容由108—115承载，均继承106。 |
| external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p5-二-116 | “(二)用户领取”只是投递方式小标题，不是独立规范；实质内容由117承载。 |

## 六、逐条覆盖索引

下表列出全部100条；完整修正模板、适用条件、继承、证据和官方链接见同目录 [norm-c183.jsonl](<norm-c183.jsonl>)。

| # | norm_id | 条/款/项 | verdict | confidence | 核心证据/处理 |
|---:|---|---|---|---|---|
| 1 | external-audit-ff8080816f3cbb3c016f409700e404e5-a11-p2-二-27 | 11/p2/二 | corrected | high | 第11条引领句禁止任何单位或者个人从事妨害邮政工作的行为；原模态other、主体企业均误把规制对象当主体，阶段应为general。 |
| 2 | external-audit-ff8080816f3cbb3c016f409700e404e5-a11-p3-三-28 | 11/p3/三 | corrected | high | 第11条禁止性枚举项；邮政企业是场所/业务对象而非行为主体，原other应改为prohibition。 |
| 3 | external-audit-ff8080816f3cbb3c016f409700e404e5-a11-p4-四-29 | 11/p4/四 | corrected | high | 邮政工作人员是被阻碍对象，不是行为人；该条是一般禁止规范，不是execution阶段。 |
| 4 | external-audit-ff8080816f3cbb3c016f409700e404e5-a11-p5-五-30 | 11/p5/五 | corrected | high | 第11条禁止性枚举项；原主体工作人员、阶段execution及空泛条件“下列”均不成立。 |
| 5 | external-audit-ff8080816f3cbb3c016f409700e404e5-a11-p6-六-31 | 11/p6/六 | corrected | high | 第11条禁止性枚举项；不是侦查阶段的 investigation 规范，主体应为任何单位或者个人。 |
| 6 | external-audit-ff8080816f3cbb3c016f409700e404e5-a11-p7-七-32 | 11/p7/七 | corrected | high | 兜底项仍受第11条“任何单位或者个人不得从事”支配；原企业/调查阶段错绑，应还原为一般禁止。 |
| 7 | external-audit-ff8080816f3cbb3c016f409700e404e5-a12-p0-root-33 | 12/p0 | corrected | high | “由邮电部规定”配置的是邮电部的规范制定权限，主体不是邮政企业；动作去除条号。 |
| 8 | external-audit-ff8080816f3cbb3c016f409700e404e5-a12-p0-root-34 | 12/p0 | corrected | high | 邮政企业的设置、撤销是审批对象，邮电部是审批主体；本条属行政决策程序，stage=decision。 |
| 9 | external-audit-ff8080816f3cbb3c016f409700e404e5-a12-p0-root-35 | 12/p0 | corrected | high | 分支机构是审批对象；邮电管理局为批准主体，邮电部为备案接收机关，整体为审批备案程序。 |
| 10 | external-audit-ff8080816f3cbb3c016f409700e404e5-a13-p0-root-36 | 13/p0 | confirmed_correct | high | 第13条主体为地方各级人民政府，义务动作、一般阶段及无条件限制均与原文一致。 |
| 11 | external-audit-ff8080816f3cbb3c016f409700e404e5-a14-p0-root-37 | 14/p0 | corrected | high | 原文未明示建设单位，保留未标明诚实；但“建设城市新区、独立工矿区、住宅区或者旧城区成片改造”是触发条件，不能留空。 |
| 12 | external-audit-ff8080816f3cbb3c016f409700e404e5-a15-p0-root-38 | 15/p0 | corrected | high | 义务主体是“有关单位或者个人”，不是个人一项；条件只保留邮政企业依法设置邮政设施/服务这一触发事实。 |
| 13 | external-audit-ff8080816f3cbb3c016f409700e404e5-a16-p0-root-39 | 16/p0 | corrected | high | “设计单位”是明示义务主体；信报箱属于居民楼房配套设施是适用背景，原条件混入主体。 |
| 14 | external-audit-ff8080816f3cbb3c016f409700e404e5-a16-p1-root-40 | 16/p1 | corrected | high | 本款是独立的信报箱安装义务，不应继承上一款设计单位义务；清除错误inherited_from。 |
| 15 | external-audit-ff8080816f3cbb3c016f409700e404e5-a16-p2-root-41 | 16/p2 | corrected | medium | 本款主规则是产权所有者/管理单位的维修更换义务；“可以委托”及工料费负担应另拆权限/费用规则，本行先修正主规则并在consequence保留附属效果。 |
| 16 | external-audit-ff8080816f3cbb3c016f409700e404e5-a17-p0-root-42 | 17/p0 | corrected | high | 设施经营者是义务主体，不能因句式无“应当”前的显性人称而留空；主体已含“较大”限定。 |
| 17 | external-audit-ff8080816f3cbb3c016f409700e404e5-a17-p0-root-43 | 17/p0 | corrected | high | 本句主体明示为邮政企业；上一句“较大的车站、机场、港口、饭店”不是本句适用条件，应清除污染。 |
| 18 | external-audit-ff8080816f3cbb3c016f409700e404e5-a18-p0-root-44 | 18/p0 | corrected | high | 建设需要征用、拆迁单位负有协商义务；原动作把下一分句的“保证通信正常”截入，且机构角色过泛。 |
| 19 | external-audit-ff8080816f3cbb3c016f409700e404e5-a18-p0-root-45 | 18/p0 | corrected | high | 迁移/另建义务由征用、拆迁单位承担，不是邮政企业；所需费用是其法律负担，放入consequence。 |
| 20 | external-audit-ff8080816f3cbb3c016f409700e404e5-a19-p0-root-46 | 19/p0 | corrected | high | 本句是邮政企业经营业务范围的宣告性规范，不是可由条号充当动作的义务；去除条号并清空整句条件。 |
| 21 | external-audit-ff8080816f3cbb3c016f409700e404e5-a19-p1-root-47 | 19/p1 | corrected | high | 定义项没有行为主体，邮政企业不是定义主体；定义内容应留在action_key，不应同时复制为适用条件。 |
| 22 | external-audit-ff8080816f3cbb3c016f409700e404e5-a19-p1-root-48 | 19/p1 | corrected | high | “中华人民共和国”是定义中的地域要素，不是规范主体；定义无条件。 |
| 23 | external-audit-ff8080816f3cbb3c016f409700e404e5-a20-p0-root-49 | 20/p0 | corrected | high | 去除条号；报刊社、邮政企业是定义中的关系参加者，不能把定义主体标为企业。 |
| 24 | external-audit-ff8080816f3cbb3c016f409700e404e5-a21-p0-root-50 | 21/p0 | corrected | high | 出具证明的义务主体是报刊社，不是邮政企业；委托发行时是触发条件。 |
| 25 | external-audit-ff8080816f3cbb3c016f409700e404e5-a21-p0-root-51 | 21/p0 | corrected | high | 主体应明确为邮政企业；“有接办发行能力”是条件，需从主体短语中剥离。 |
| 26 | external-audit-ff8080816f3cbb3c016f409700e404e5-a22-p0-root-52 | 22/p0 | corrected | medium | 原文同时包含业务定义、邮电部统一管理和邮政企业接受人民银行指导；原procedure/企业/整句动作均失真。本行保留复合关系，建议再拆定义、管理、指导三例。 |
| 27 | external-audit-ff8080816f3cbb3c016f409700e404e5-a22-p0-root-53 | 22/p0 | corrected | high | 本句是独立的银行协助义务；上一句金融业务管理不是其适用条件，应清除继承污染。 |
| 28 | external-audit-ff8080816f3cbb3c016f409700e404e5-a23-p0-root-54 | 23/p0 | corrected | high | “由邮电部规定”是规范制定权限配置；原未标明主体且动作含条号。 |
| 29 | external-audit-ff8080816f3cbb3c016f409700e404e5-a24-p0-root-55 | 24/p0 | corrected | high | 定义无行为主体；去除条号，定义内容不重复作条件。 |
| 30 | external-audit-ff8080816f3cbb3c016f409700e404e5-a24-p0-root-56 | 24/p0 | corrected | high | 定义项无条件；继承基本资费定义55可用于术语解析，但conditions不应复制整句定义。 |
| 31 | external-audit-ff8080816f3cbb3c016f409700e404e5-a24-p1-root-57 | 24/p1 | corrected | high | 基本资费由国务院物价主管部门制定并报国务院批准，是定价审批程序；原主体仅标国务院不完整。 |
| 32 | external-audit-ff8080816f3cbb3c016f409700e404e5-a24-p1-root-58 | 24/p1 | corrected | high | 非基本资费的规定主体是邮电部，不是国务院；上一句基本资费审批不是本句条件。 |
| 33 | external-audit-ff8080816f3cbb3c016f409700e404e5-a25-p0-root-59 | 25/p0 | rejected | high | 本款仅以冒号引出第25条三项资费制定/调整依据，不能独立适用；拒绝引领句，并将“制定和调整邮政业务资费”范围分配到60—62。 |
| 34 | external-audit-ff8080816f3cbb3c016f409700e404e5-a25-p1-一-60 | 25/p1/一 | corrected | medium | 本项是资费制定/调整原则，不是邮政企业的行为义务；主体由第24条定价权限配置确定，范围来自第25条引领句。 |
| 35 | external-audit-ff8080816f3cbb3c016f409700e404e5-a25-p2-二-61 | 25/p2/二 | corrected | medium | 本项是国内资费调整标准，不是企业自主调整；动作去除项号并保留支出费用变动依据。 |
| 36 | external-audit-ff8080816f3cbb3c016f409700e404e5-a25-p3-三-62 | 25/p3/三 | corrected | medium | 本项是国际资费调整标准；原企业主体错误，项号不应进入动作。 |
| 37 | external-audit-ff8080816f3cbb3c016f409700e404e5-a26-p0-root-63 | 26/p0 | corrected | high | 去除条号；定义主体未标明，邮电部只是发行机关这一定义要素，原整句条件应清除。 |
| 38 | external-audit-ff8080816f3cbb3c016f409700e404e5-a27-p0-root-64 | 27/p0 | corrected | high | “可以”是兑换权限；动作不得以“但是”结尾，不得兑换现金是限制/例外；原实例错误地自继承。 |
| 39 | external-audit-ff8080816f3cbb3c016f409700e404e5-a27-p0-root-65 | 27/p0 | corrected | high | 本实例是独立的现金兑换禁止，不是该禁止自身的例外；清空exceptions与exception优先级，保留对权限64的语境继承。 |
| 40 | external-audit-ff8080816f3cbb3c016f409700e404e5-a28-p0-root-66 | 28/p0 | confirmed_correct | high | 第28条第一款主体未明示，保留未标明；因工作需要仿印是条件，报审批准动作、义务模态及一般阶段均准确。 |
| 41 | external-audit-ff8080816f3cbb3c016f409700e404e5-a28-p1-root-67 | 28/p1 | corrected | high | 印刷单位是明示义务主体；本款禁止承印未经批准印件，不以“因工作需要”为适用条件，原条件错误继承。 |
| 42 | external-audit-ff8080816f3cbb3c016f409700e404e5-a29-p0-root-68 | 29/p0 | confirmed_correct | high | 第29条义务主体未明示而诚实标为未标明；印制通信信封的条件、符合标准并由邮电管理局监制的动作及duty模态均准确。 |
| 43 | external-audit-ff8080816f3cbb3c016f409700e404e5-a30-p0-root-69 | 30/p0 | corrected | high | 原条件遗漏“印制明信片”这一适用前提；主体未明示可保留未标明。 |
| 44 | external-audit-ff8080816f3cbb3c016f409700e404e5-a30-p1-root-70 | 30/p1 | corrected | high | 权限主体限定为县以上邮政企业，不是所有企业；经邮电管理局批准是权限条件。 |
| 45 | external-audit-ff8080816f3cbb3c016f409700e404e5-a30-p1-root-71 | 30/p1 | corrected | medium | 禁止对象主体是其他单位，原企业角色及县以上邮政企业条件均错；“由当地邮电管理局监制”应另拆程序义务，本行在consequence保留。 |
| 46 | external-audit-ff8080816f3cbb3c016f409700e404e5-a31-p0-root-72 | 31/p0 | corrected | high | 本句禁止其他军人免费寄递；义务兵免费寄递是相反/例外规则，应另建正向实例，不能混入条件。 |
| 47 | external-audit-ff8080816f3cbb3c016f409700e404e5-a31-p0-root-73 | 31/p0 | corrected | high | “会同”表明两部联合制定；原部门角色过泛，且动作不应保留整句主语。 |
| 48 | external-audit-ff8080816f3cbb3c016f409700e404e5-a32-p0-root-74 | 32/p0 | corrected | high | 交寄邮件义务主体是用户；本实例只承载一般交寄要求，信封专项由75承载；原自继承必须清除。 |
| 49 | external-audit-ff8080816f3cbb3c016f409700e404e5-a32-p0-root-75 | 32/p0 | corrected | high | 主体是交寄信函的用户；动作应明确“符合国家标准”的对象，保留对一般交寄义务74的继承。 |
| 50 | external-audit-ff8080816f3cbb3c016f409700e404e5-a32-p0-root-76 | 32/p0 | corrected | high | 本款是独立禁止，不从上一款信封义务继承；主体为邮政用户。 |
| 51 | external-audit-ff8080816f3cbb3c016f409700e404e5-a32-p0-root-77 | 32/p0 | corrected | high | 本款禁止涂抹/覆盖邮资凭证正面，是独立规则，不能继承76；补正面作为对象条件。 |
| 52 | external-audit-ff8080816f3cbb3c016f409700e404e5-a32-p0-root-78 | 32/p0 | corrected | high | 本款是独立禁止使用伪/改造邮资凭证，不应继承77；主体为用户。 |
| 53 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p0-root-79 | 33/p0 | rejected | high | 本款是“禁止寄递或者夹带下列物品”的引领句，物品范围在80—88；拒绝空泛引领实例，由各项完整禁止规范承载，89的“前款物品”改继承80—88。 |
| 54 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p1-一-80 | 33/p1/一 | corrected | high | “法律”是物品属性的规范依据，不是主体；本项应继承第33条禁止模态并补全寄递/夹带动作。 |
| 55 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p2-二-81 | 33/p2/二 | corrected | high | 本项是禁寄物品枚举，原other/法律主体错误；补全禁止寄递或夹带的动作。 |
| 56 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p3-三-82 | 33/p3/三 | corrected | high | 本项是危险物品禁寄规范，原other/法律主体错误；动作补全引领句的禁止内容。 |
| 57 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p4-四-83 | 33/p4/四 | corrected | high | 本项不是定义或中立陈述，而是禁寄物品范围；主体不得标为法律。 |
| 58 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p5-五-84 | 33/p5/五 | corrected | high | 本项受第33条禁止模态支配，原other及法律主体均错误。 |
| 59 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p6-六-85 | 33/p6/六 | corrected | high | 本项是活体动物禁寄规范，原other及法律主体均错误。 |
| 60 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p7-七-86 | 33/p7/七 | corrected | high | 本项是货币禁寄规范，原other及法律主体均错误；条件“下列”无实质内容。 |
| 61 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p8-八-87 | 33/p8/八 | corrected | high | 本项是不适合邮寄物品的禁寄规范，原other及法律主体均错误。 |
| 62 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p9-九-88 | 33/p9/九 | corrected | high | 本项是包装不妥物品的禁寄规范；危险可能性是物品限定，不是独立主体或阶段。 |
| 63 | external-audit-ff8080816f3cbb3c016f409700e404e5-a33-p10-root-89 | 33/p10 | corrected | high | 收寄权限主体是邮政企业/分支机构，不是法律；这是对80—88禁止清单的例外，应继承整份清单而非仅第九项。 |
| 64 | external-audit-ff8080816f3cbb3c016f409700e404e5-a34-p0-root-90 | 34/p0 | corrected | high | “会同”表明邮电部与国务院有关部门共同规定；原国务院单一主体、条号动作均不准确。 |
| 65 | external-audit-ff8080816f3cbb3c016f409700e404e5-a35-p0-root-91 | 35/p0 | corrected | high | 义务主体是邮政企业或者分支机构；触发条件是存在违反禁寄、限寄规定寄递的物品，不是空泛“下列”。 |
| 66 | external-audit-ff8080816f3cbb3c016f409700e404e5-a35-p1-一-92 | 35/p1/一 | corrected | high | 本项是第35条“应当分别作出”的处理义务，不是中立other；应继承91的触发条件。 |
| 67 | external-audit-ff8080816f3cbb3c016f409700e404e5-a35-p2-二-93 | 35/p2/二 | corrected | medium | 主动作是通知限期领回；“逾期不领的就地处理”是后续附随效果，宜另拆以逾期为条件的实例，本行先在consequence保留。 |
| 68 | external-audit-ff8080816f3cbb3c016f409700e404e5-a35-p3-三-94 | 35/p3/三 | corrected | high | 移送主体是邮政企业/分支机构，相关部门只是接收处理机关；本项为法定义务并继承91。 |
| 69 | external-audit-ff8080816f3cbb3c016f409700e404e5-a35-p4-四-95 | 35/p4/四 | corrected | high | 责任主体是寄件人，不是部门；按major缺陷口径，动作键必须保留触发行为与危害结果，赔偿责任入consequence。 |
| 70 | external-audit-ff8080816f3cbb3c016f409700e404e5-a35-p5-root-96 | 35/p5 | corrected | high | 费用承担主体是寄件人；前款(二)(三)是费用触发范围，应继承93、94，而非标为部门程序。 |
| 71 | external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p0-root-97 | 36/p0 | corrected | high | 登记义务主体是单位或者居民住宅主管部门，邮政企业是登记受理机关；属邮政服务阶段。 |
| 72 | external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p0-root-98 | 36/p0 | corrected | high | 更名/地址变更的通知义务主体是单位或收件人；原“新建住宅”条件错误，动作不得以“也”结尾。 |
| 73 | external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p0-root-99 | 36/p0 | corrected | high | 改寄权限主体与98相同，不是邮政机构；适用条件为更名或地址变更，而非新建住宅。 |
| 74 | external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p0-root-100 | 36/p0 | corrected | high | 本句是邮政企业独立的信息公布义务；“新建的企业、事业、居民住宅”不是其条件。 |
| 75 | external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p1-root-101 | 36/p1 | corrected | high | 登记投递义务主体明确；四项登记条件须完整展开，九十日期限自登记之日起计算。 |
| 76 | external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p2-一-102 | 36/p2/一 | rejected | high | 本项只是第36条第二款登记条件之一，没有独立义务主体/法律效果；拒绝独立实例并并入101conditions。 |
| 77 | external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p3-二-103 | 36/p3/二 | rejected | high | 本项只是门牌号数条件，公安机关是门牌编制机关而非本项规范主体；并入101conditions。 |
| 78 | external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p4-三-104 | 36/p4/三 | rejected | high | 本项只是信报箱/收发室设施条件，不应错标公安机关或执行阶段；并入101conditions。 |
| 79 | external-audit-ff8080816f3cbb3c016f409700e404e5-a36-p5-四-105 | 36/p5/四 | corrected | high | 本项含独立“应当办妥手续”，不是纯条件；主体是需要登记者，不是公安机关，同时并入101作为登记前提。 |
| 80 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p0-root-106 | 37/p0 | corrected | high | 本条是邮政企业投递方式义务；去除条号，邮电部另有规定是例外而非半截例外文本。 |
| 81 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p1-一-107 | 37/p1/一 | rejected | high | “(一)按址投递”只是第37条方式小标题，不能独立适用；其实质内容由108—115承载，均继承106。 |
| 82 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p2-root-108 | 37/p2 | corrected | high | 投递主体是邮政企业/分支机构，城镇居民是邮件类别；本项继承106的方式义务与例外，而非继承小标题107。 |
| 83 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p2-root-109 | 37/p2 | corrected | high | 单位及用户是邮件归属类别，不是投递主体；应继承106并保留邮电部另有规定例外。 |
| 84 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p2-root-110 | 37/p2 | corrected | high | “收发室应当设在……”的义务主体是设收发室的单位；原动作把第二分句条件截入，且不应继承上一句投递规则。 |
| 85 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p2-root-111 | 37/p2 | corrected | high | 本句主体是两个以上同在一处的单位；动作只取协商确定地点， condition保留共同在一处。 |
| 86 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p2-root-112 | 37/p2 | corrected | high | 上楼投递时协商及付费义务主体是用户，不是邮政机构；属特殊邮政服务，继承106的方式框架。 |
| 87 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p3-root-113 | 37/p3 | corrected | high | “一般”表示默认投递方式而非绝对义务，保留other；主体是邮政企业，邮电部另有规定例外须保留。 |
| 88 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p3-root-114 | 37/p3 | corrected | high | “由……与……协商”是两方共同程序义务，不能仅标政府；邮件范围及邮电部例外应保留。 |
| 89 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p4-root-115 | 37/p4 | corrected | high | 投递主体是邮政企业，船舶隶属单位只是接收地点；原政府主体错误，应继承106。 |
| 90 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p5-二-116 | 37/p5/二 | rejected | high | “(二)用户领取”只是投递方式小标题，不是独立规范；实质内容由117承载。 |
| 91 | external-audit-ff8080816f3cbb3c016f409700e404e5-a37-p6-root-117 | 37/p6 | corrected | high | “必须凭通知单……才能领取”是在限定邮件类别，不是对政府的义务；五类邮件应进入conditions，主体为邮政企业并继承106。 |
| 92 | external-audit-ff8080816f3cbb3c016f409700e404e5-a38-p0-root-118 | 38/p0 | corrected | high | 义务主体分别领取给据邮件的收件人、兑领汇款的收款人；原未标明且遗漏领取/兑领条件。 |
| 93 | external-audit-ff8080816f3cbb3c016f409700e404e5-a38-p1-root-119 | 38/p1 | corrected | high | 代收人是义务主体；本款是委托代收的特别规则，不应继承118的一般领取规则。 |
| 94 | external-audit-ff8080816f3cbb3c016f409700e404e5-a38-p2-root-120 | 38/p2 | corrected | high | 定义无条件，原“代收人受委托”条件错误；有效证件同时适用于118、119，继承两者。 |
| 95 | external-audit-ff8080816f3cbb3c016f409700e404e5-a39-p0-root-121 | 39/p0 | corrected | high | 义务主体是收件人；原动作截成“场声明”，必须补“当场”；属接收邮件服务阶段。 |
| 96 | external-audit-ff8080816f3cbb3c016f409700e404e5-a39-p0-root-122 | 39/p0 | corrected | high | 这是邮政企业责任赔偿规则，不是一般duty；动作键保留责任触发与损害结果，condition保留两类择一情形。 |
| 97 | external-audit-ff8080816f3cbb3c016f409700e404e5-a39-p0-root-123 | 39/p0 | corrected | high | 责任主体是相关收发人员；原动作错绑封皮破损，conditions污染了前两款全部内容，必须只保留本款过失致损。 |
| 98 | external-audit-ff8080816f3cbb3c016f409700e404e5-a39-p1-root-124 | 39/p1 | corrected | high | 规定及公告主体是邮电部，不是邮政机构；动作去除“由”字主语结构。 |
| 99 | external-audit-ff8080816f3cbb3c016f409700e404e5-a39-p1-root-125 | 39/p1 | corrected | medium | 本句是邮政企业违反运递规定后的补偿责任，不是一般duty；具体补偿办法由邮电部规定宜另拆，本行保留主责任。 |
| 100 | external-audit-ff8080816f3cbb3c016f409700e404e5-a40-p0-root-126 | 40/p0 | corrected | high | 误收邮件后的退还义务主体是用户，不是未标明；条件应简化为误收邮件，属邮政服务阶段。 |

## 七、建议回归断言

1. 第11条各项模态必须为 prohibition、主体为任何单位或者个人、阶段为 general，不得出现企业/工作人员为主体或 execution/investigation。
2. 第12条33—35主体依次为邮电部、邮电管理局，34—35阶段为 decision；邮政企业/分支机构只能作为审批对象。
3. 第16条40不得继承39；41主体必须含产权所有者或管理单位，并建议另拆委托权限与工料费负担。
4. 第17条43的 conditions 不得含“较大的车站、机场、港口、饭店”；第18条45主体必须为征用、拆迁单位。
5. 第19、20、24、26、38条定义实例 actor_role=未标明、conditions=[]，动作不含条号。
6. 第25条59拒绝；60—62必须保留“制定和调整邮政业务资费”范围，不得以邮政企业为调整主体。
7. 第27条64不得自继承，动作不得以“但是”结尾；65的 exceptions 必须为空。
8. 第33条79拒绝；80—88均为 prohibition；89主体为邮政企业或者分支机构，inherited_from覆盖80—88。
9. 第35条95、96主体为寄件人，action_key必须包含触发行为/费用范围，不得只有“承担”或“赔偿”。
10. 第36条101 conditions 必须含四项登记条件；102—104拒绝；105主体不得为公安机关。
11. 第37条107、116拒绝；108、109、112—115、117继承106；109、115主体不得为单位用户或政府。
12. 第38条119不得继承118；120定义无条件并继承118、119。
13. 第39条123 conditions 只能保留收发人员过失致损，不得含封皮破损或邮政企业赔偿条件。
14. 全部100条 quote 必须继续与 normalized 对应 span 逐字一致，table 必须保持空对象。

## 八、结论

本切片100条全部覆盖：确认正确 3 条，修正 90 条，拒绝 7 条，待法律复核 0 条。所有引文准确，主要问题集中在主体错绑、模态/阶段误判、动作残片、条件污染或遗漏、错误继承及结构片段误升格。本轮仅写本报告与 [norm-c183.jsonl](<norm-c183.jsonl>)，未修改 inventory、黄金集、源码或 normalized 原文。
