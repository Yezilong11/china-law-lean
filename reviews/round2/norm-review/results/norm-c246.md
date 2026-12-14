# norm-c246 法律规范逐条复核报告

## 一、范围、依据与结论

- 复核输入：[norm-c246.jsonl](<reviews/round2/norm-review/slices-compact/norm-c246.jsonl>)，共 **100** 个实例，全部属于《中国人民解放军选举全国人民代表大会和县级以上地方各级人民代表大会代表的办法》第10—38条，实例序号21—120。
- 对应条文：[external-audit-ff8081817ab22e0c017abd51fda1054a.json](<data/normalized/external-audit-ff8081817ab22e0c017abd51fda1054a.json>)；并逐条对照 [inventory_v2.json](<data/semantic/inventory_v2.json>) 中对应模板、适用性、继承和跨度。程序校验确认：100/100 ID唯一且命中inventory，100/100原quote为对应条文连续子串，100/100为region=main且table={}。
- 已交叉读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖本片；本片适用其一般原则：不以条号、序号、连接词或“根据/按照”残片作动作，不把对象或规范来源当主体，触发条件与法律效果分离，复合规则不得错误串联继承。
- 目标文档在inventory中 `skipped_fragments=0`，本片无附件、表格或误隔离碎片需要恢复；`table={}` 全部适当。
- 官方文本入口：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff8081817ab22e0c017abd51fda1054a>)，URL取自normalized元数据；本轮未另行网页抓取。

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 99 | 99% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high=84，medium=16，low=0。

修正模态分布（99条corrected）：definition=3，duty=46，effect=11，permission=16，power=3，procedure=12，prohibition=4，right=4。
阶段分布（99条corrected）：general=89，pre_decision=10。

## 二、主要复核结论

1. **主体错标系统存在**：第10条六项原actor均为“组织”，第12—14条把名额对应对象或泛称部门当主体，第30、37条把“全国人民代表大会”当候选人/辞职主体，第33—34条多处“未标明”。已分别改为选举委员会、人大常委会、人民解放军选举委员会、代表候选人、被提出罢免代表等实际主体。
2. **动作残片与全文复写**：清除“第十条/第二十条……”等条号、列表序号及“也”尾词；将第20、27、28、29、30、37、38条的全句action_key改为可验证动作，条件只保留触发情形、范围或门槛。
3. **模态重构**：名额决定/分配用power；候选人产生、投票、协商、另行选举名单用procedure；强制人数、期限、公布、主持、说明义务用duty；明确“不得”的期间、委托数量、近亲属任职、选举日介绍用prohibition；无效/有效、当选、资格终止、罢免通过门槛用effect；“不限于本级代表”和任期规则用definition。
4. **条件、例外与期间**：删除空泛“下列”和整句复写；补十人以上联名、最高差额比例、不能形成一致意见、选民要求、残疾、外出并经同意、票数比较、调离本行政区域等触发条件。第20条保留“选举日的十五日以前/七日以前”和“不得少于两天”；第17条保留完整任期起止；第37条保留“及时”；第22条例外和特别补选门槛用priority=exception，但不把规则自身复写进exceptions。
5. **继承修复**：清除第25、26、33、38条的自引用；第17条任期不再继承旅团级代表产生条件；第19条两个差额分支都回到root-52；第20条超过比例分支回到root-60而非直接投票分支；第28—30条并列效力/当选规则不错误串联；第36条备案继承两类罢免；第37条接受辞职后义务继承一般与特别程序。
6. **拆分/合并边界**：第10条主干与六项、第26条四项投票权限、第33条两种申辩方式、第25条数量禁止与按意愿投票义务均保留独立实例。第28条有效/无效、第37条通过/备案、第38条资格终止/补选等复合规则在单行内保留完整内容，并在evidence中建议工程侧进一步原子化；未新增输入之外的norm_id。

## 三、拆分、合并与拒绝决定

- **保留拆分**：第10条root-21与root-22—27；第26条root-78—81；第33条root-101/102；第25条root-76/77。它们分别对应不同职责、权限或义务模态，不是重复碎片。
- **合并建议**：第38条root-120已恢复“多于或等于应选名额”的完整权限，同条未分配入本片的root-121“相等”分支宜并入root-120，不再作为孤立重复实例。
- **拒绝情况**：本片0条rejected。第10条主干虽含“办理下列事项”，但“组织、指导所属单位的选举”本身是独立法定职责；其余条款均能形成主体、动作/效果或程序规则，没有纯标题或纯结构残片。
- **needs_legal_review**：0条。规范含义可由现行条文确定；复合主体或省略主体的表示口径已在evidence中说明，并给出可执行修正。

## 四、confirmed_correct清单

- `external-audit-ff8081817ab22e0c017abd51fda1054a-a24-p0-root-73`：第24条“选举时应当设有秘密写票处”，duty、未标明主体、动作、选举时条件、general阶段、继承root-72及引文均成立。

## 五、逐条裁决表

| # | norm_id | 条 | verdict | confidence | 裁决与关键证据 |
|---:|---|---:|---|---|---|
| 21 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a10-p0-root-21` | 10 | corrected | high | 本条主干有独立的组织、指导选举职责，不是纯清单标题；actor应为团级以上单位的选举委员会，modality应为duty，“下列”不是可适用条件。六项分别继承本主干。 |
| 22 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a10-p1-一-22` | 10 | corrected | high | 第（一）项是选举委员会的法定审查职责；去除项号，主体承第十条主干，删除空泛“下列”条件。 |
| 23 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a10-p2-二-23` | 10 | corrected | high | 第（二）项是确定选举日期的法定职责；去除项号并继承第十条主体，不保留“下列”条件。 |
| 24 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a10-p3-三-24` | 10 | corrected | high | 第（三）项是候选人名单公布职责；主体、模态和继承须补齐，动作去除项号。 |
| 25 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a10-p4-四-25` | 10 | corrected | high | 第（四）项是主持投票选举的职责；原conditions复写整句，应删除并继承第十条主干。 |
| 26 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a10-p5-五-26` | 10 | corrected | high | 第（五）项包含确定效力与公布名单两项关联职责；原整句条件不当，动作去除项号并继承主干。 |
| 27 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a10-p6-六-27` | 10 | corrected | high | 第（六）项是罢免、补选主持及接受辞职的复合职责；保留完整动作，去除项号和“下列”条件，并继承第十条主体。 |
| 28 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a11-p0-root-28` | 11 | corrected | medium | “选举委员会”是设立办公室的主体，“办公室”是承办日常工作的主体；原未标明和整句条件均不准确。本行保留复合组织职责，工程上宜拆为设立办公室与办公室承办职责。 |
| 29 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a11-p1-root-29` | 11 | corrected | high | 两款均属选举委员会的组织安排：办公室设在政治工作部门，工作人员由本级选举委员会确定；原actor=部门把办公场所当作主体。本行保留复合职责，宜再拆地点安排与人事确定。 |
| 30 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a12-p0-root-30` | 12 | corrected | high | 全国人民代表大会常务委员会是名额决定机关，power比procedure更能表达职权配置；人民解放军是名额对应对象，不是主体。动作去除条号，整句不复写为条件。 |
| 31 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a13-p0-root-31` | 13 | corrected | high | 名额分配机关是人民解放军选举委员会，不是泛称部门；这是分配职权，action须保留完整单位范围和名额对象。 |
| 32 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a13-p0-root-32` | 13 | corrected | high | 中央军事委员会直属机构是参加选举的义务主体；原机构过泛且整句条件重复。本句是独立参加选举规则，不继承上句名额分配。 |
| 33 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a14-p0-root-33` | 14 | corrected | high | 决定机关是驻地各该级人民代表大会常务委员会；各地驻军是名额对应对象。原未标明主体、条号动作和整句条件均须修正。 |
| 34 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a14-p1-root-34` | 14 | corrected | high | 这是军队系统有关单位与驻地人大常委会协商决定选举事宜的程序；复合主体必须完整，动作只保留协商决定，继承第十四条名额决定语境。 |
| 35 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a15-p0-root-35` | 15 | corrected | high | 县级代表由驻该行政区域军人和参加军队选举的其他人员按选区直接选举产生，是选举程序；原other、泛称人员及全文条件不准确。 |
| 36 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a15-p0-root-36` | 15 | corrected | medium | 本句规定选区划分标准但未明示划分主体，保留未标明；原人员无依据。程序动作应完整，继承县级直接选举语境。 |
| 37 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a15-p1-root-37` | 15 | corrected | medium | 选区规模一至三名代表是划分标准，属于程序规则；主体未明示，继承root-36的选区划分解释，不把标准复写为条件。 |
| 38 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a16-p0-root-38` | 16 | corrected | high | 团级以上单位负有召开军人代表大会选举地方各级代表的职责；原未标明、other及条号动作均不准确。 |
| 39 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a16-p1-root-39` | 16 | corrected | high | 主体是所列单位的军人代表大会，不是泛称部门；这是全国代表选举程序，动作完整且不需条件复写。 |
| 40 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a17-p0-root-40` | 17 | corrected | high | 下级军人代表大会是选举主体，师级以上单位是代表层级范围；原未标明及全文条件不当，动作去除条号。 |
| 41 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a17-p0-root-41` | 17 | corrected | high | 不召开军人代表大会时改由军人大会选举，是root-40的替代程序；条件必须保留，actor应为军人大会。 |
| 42 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a17-p1-root-42` | 17 | corrected | high | 连和其他基层单位是召开军人大会的主体，原未标明不准；本款是独立旅团级代表产生规则，不应串联继承root-41。 |
| 43 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a17-p2-root-43` | 17 | corrected | medium | 两款分别配置召集主体：军人代表大会由选举委员会召集，军人大会由选举委员会或者军人委员会召集。原未标明及错借旅团级代表产生条件均须修正；本行保留复合职责，宜按两种会议拆分。 |
| 44 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a17-p3-root-44` | 17 | corrected | high | 本句定义军人代表大会的届期，definition比other准确；定义无独立行为主体，actor保留未标明。原旅团级代表产生条件无关，time_scope保留五年。 |
| 45 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a17-p3-root-45` | 17 | corrected | high | 本句以两次会议界定代表任期，是任期定义；定义无独立行为主体，actor保留未标明。原空time_scope丢失完整起止规则，错误旅团级条件应删除并继承root-44的任期语境。 |
| 46 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a18-p0-root-46` | 18 | corrected | high | 候选人的产生方式是按选区或选举单位提名，属于程序；原other、未标明及条号动作不准确，选举范围作为适用条件保留。 |
| 47 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a18-p1-root-47` | 18 | corrected | high | 党组织是法定的推荐权限主体，不是泛称组织；主体不应重复写入conditions，继承候选人产生规则。 |
| 48 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a18-p1-root-48` | 18 | corrected | high | 本句权限主体是选民或者军人代表大会代表，不是党组织；十人以上联名是必备条件，原错借root-47主体条件。 |
| 49 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a18-p1-root-49` | 18 | corrected | high | “应向”构成推荐者义务，原other不准；动作不应复写整句，继承两类推荐主体以解释“推荐者”。 |
| 50 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a18-p1-root-50` | 18 | corrected | high | 义务主体是接受推荐的代表候选人，不是组织；主体限定已入actor，conditions不应重复，继承推荐程序语境。 |
| 51 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a18-p1-root-51` | 18 | corrected | high | 通报义务主体是选举委员会或者军人委员会；不实基本情况是触发条件，原把主体混入条件且未继承root-50。 |
| 52 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a19-p0-root-52` | 19 | corrected | high | “应多于”是差额选举的强制要求，duty比other准确；主体未明示，动作去除条号并保留选举范围条件。 |
| 53 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a19-p1-root-53` | 19 | corrected | high | 直接选举的差额幅度是强制规则；条件只保留直接选举，动作补足比例，继承第十九条差额选举主干。 |
| 54 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a19-p1-root-54` | 19 | corrected | high | 军人代表大会选举的差额幅度是另一独立分支，不应串联继承root-53；应回到root-52主干。 |
| 55 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a20-p0-root-55` | 20 | corrected | high | 汇总、公布、讨论协商和确定正式名单是同一直接选举程序链；actor应为两委员会之一，time_scope应保留“选举日的十五日以前”而非仅“十五日”。 |
| 56 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a20-p0-root-56` | 20 | corrected | high | 超过最高差额比例时由委员会交选民讨论协商；原未标明及全文条件不准确。继承直接选举程序和直接选举差额幅度。 |
| 57 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a20-p0-root-57` | 20 | corrected | medium | 不能形成一致意见时进入预选；主体承前为选举委员会或者军人委员会，原未标明不准，条件只保留触发情形。 |
| 58 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a20-p0-root-58` | 20 | corrected | medium | 公布义务主体承直接选举程序，为选举委员会或者军人委员会；原未标明、仅“七日”的期间不完整，动作应补公布对象。 |
| 59 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a20-p1-root-59` | 20 | corrected | high | “不得少于两天”禁止的是不足两天的提名酝酿期间；prohibition可保留，但actor应为军人代表大会，time_scope须明确最低期间，且不继承上一款直接选举规则。 |
| 60 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a20-p1-root-60` | 20 | corrected | high | 印发主体是各该级选举委员会，不是未标明；动作完整，继承本款军人代表大会选举语境。 |
| 61 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a20-p1-root-61` | 20 | corrected | medium | 符合差额比例时直接投票，主体承前为军人代表大会；原未标明及全文条件不准确，继承root-60而非其他分支。 |
| 62 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a20-p1-root-62` | 20 | corrected | medium | 超过最高差额比例时先预选再投票，是root-61的替代分支，不应继承root-61；主体为军人代表大会，动作和触发条件须完整。 |
| 63 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a21-p0-root-63` | 21 | corrected | high | 本句界定军人代表大会选举中代表候选人的资格范围，definition比other准确；定义无独立行为主体，actor保留未标明，条件保留选举范围。 |
| 64 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a22-p0-root-64` | 22 | corrected | high | 条文已明示两委员会为介绍义务主体，原未标明不准；duty、动作、general阶段及空条件成立。 |
| 65 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a22-p1-root-65` | 22 | corrected | high | 权限主体包括推荐代表候选人的组织或者个人，原仅个人过窄；主体不应重复作为条件，继承候选人介绍规则。 |
| 66 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a22-p1-root-66` | 22 | corrected | high | 义务主体是选举委员会或者军人委员会，不是个人；须同时保留直接选举和选民要求两项条件，动作包含见面、介绍和回答。 |
| 67 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a22-p1-root-67` | 22 | corrected | high | 这是对选举日介绍行为的禁止，也是对root-64至root-66介绍规则的例外；主体法条未具体列明，保留未标明，不得缩窄为个人。exceptions不应再复写本句自身。 |
| 68 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a23-p0-root-68` | 23 | corrected | high | 各选区负有召开军人大会或设立投票站的义务；原未标明不准，两种投票方式须完整保留。 |
| 69 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a23-p0-root-69` | 23 | corrected | high | 驻地分散或行动不便的选民享有流动票箱投票权限；主体身份已含条件，无需重复conditions，继承直接选举投票方式语境。 |
| 70 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a23-p0-root-70` | 23 | corrected | high | 直接选举投票由军人委员会或者选举委员会主持；原未标明及错借root-69的流动票箱条件均须修正。 |
| 71 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a23-p1-root-71` | 23 | corrected | high | 军人代表大会投票由选举委员会主持，主体明确；本句是另一选举类型，原未标明不准，无需串联继承root-70。 |
| 72 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a24-p0-root-72` | 24 | corrected | high | 一律采用无记名投票是强制程序义务，duty比other准确；具体投票人未明示，保留未标明，动作去除条号。 |
| 73 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a24-p0-root-73` | 24 | confirmed_correct | high | 选举时设置秘密写票处的义务、未标明主体、动作、选举时条件、general阶段、继承root-72及引文均成立。 |
| 74 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a24-p1-root-74` | 24 | corrected | high | 代写权限主体是因残疾等原因不能写选票的选民；原未标明不准，且本句与秘密写票处无继承关系，应清除root-73。 |
| 75 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a25-p0-root-75` | 25 | corrected | high | 委托投票权限主体是选民；外出和经同意是两项独立前提，原未标明及合并条件不利于分别验证。 |
| 76 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a25-p0-root-76` | 25 | corrected | high | 禁止每一选民接受超过三人的委托；原actor未标明、自引用均错误。动作改为被禁止事件，仅继承委托投票权限root-75。 |
| 77 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a25-p0-root-77` | 25 | corrected | high | 受委托选民负有按委托人意愿投票的义务；原未标明及自引用须修正，保留对委托权限和数量限制的继承。 |
| 78 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a26-p0-root-78` | 26 | corrected | high | 四项投票权限已合理拆分；本行主体应为选举人，原未标明及自引用/并列互继承错误，各权限独立成例。 |
| 79 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a26-p0-root-79` | 26 | corrected | high | 投反对票是独立投票权限；主体补为选举人，清除自引用和并列权限的错误相互继承。 |
| 80 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a26-p0-root-80` | 26 | corrected | high | 另选其他任何选民是独立权限；删除动作尾词“也”，主体补为选举人，清除自引用和错误并列继承。 |
| 81 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a26-p0-root-81` | 26 | corrected | high | 弃权是独立投票权限；主体补为选举人，清除自引用和并列权限的错误相互继承。 |
| 82 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a27-p0-root-82` | 27 | corrected | high | 核对、记录、签字是复合法定义务；actor须完整保留推选产生的监票计票人员及委员会人员，条件只保留投票结束后。 |
| 83 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a27-p1-root-83` | 27 | corrected | high | 近亲属禁止担任监票人、计票人；原泛称人员丢失身份限定，主体已入actor，conditions应清空。 |
| 84 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a28-p0-root-84` | 28 | corrected | medium | 本条设定票数与投票人数比较的两种法律效果，不是other；原全文动作/条件重复。互斥分支完整保留在consequence，conditions只设比较行为，避免把“多于”和“等于或少于”误设为同时成立；建议工程上按无效/有效拆分。 |
| 85 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a28-p1-root-85` | 28 | corrected | medium | 本条是单张选票人数的效力规则，不是选举整体效力；原other及全文复写不当。互斥分支完整保留在consequence，conditions只设比较行为，建议后续拆分为作废/有效两例。 |
| 86 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a29-p0-root-86` | 29 | corrected | medium | 超过半数选民投票是直接选举有效的构成条件；原other、未标明及全文动作/条件不准确。效果判定主体未明示，保留未标明。 |
| 87 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a29-p0-root-87` | 29 | corrected | high | 获得参加投票选民过半数选票是直接选举当选的法律效果；原other及全文条件不当，继承root-86的直接选举语境。 |
| 88 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a29-p1-root-88` | 29 | corrected | high | 军人代表大会选举的当选门槛是全体代表过半数；这是与root-87并列的规则，不应串联继承root-87。 |
| 89 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a30-p0-root-89` | 30 | corrected | high | 过半数候选人多于应选名额时以得票多者当选，是法律效果；原other、条号动作及全文条件均须修正。 |
| 90 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a30-p0-root-90` | 30 | corrected | medium | 票数相等时应当再次投票，是程序义务；主体承选举组织规则为两委员会之一，原未标明及全文条件不准确。 |
| 91 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a30-p1-root-91` | 30 | corrected | high | 当选人数不足时由原选区或原选举单位另行选举；原未标明不准，动作与触发条件须分离，继承当选规则。 |
| 92 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a30-p1-root-92` | 30 | corrected | medium | 另行选举的候选人名单确定规则未明示具体办理主体，保留未标明；动作去除全文复写，继承root-91。 |
| 93 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a30-p1-root-93` | 30 | corrected | high | 只选一人时候选人应为二人，是强制数量规则；原other及全文条件不准确，主体未明示，继承另行选举程序。 |
| 94 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a30-p2-root-94` | 30 | corrected | high | 县级代表另行选举采用得票多且不低于选票三分之一的门槛，是常规过半门槛的特别规则；不得把门槛本身既作条件又作自身例外。 |
| 95 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a30-p2-root-95` | 30 | corrected | high | 另行选举上述各级代表仍须全体代表过半数；actor是全国人民代表大会明显错把代表层级当主体，应改为代表候选人并继承另行选举语境。 |
| 96 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a31-p0-root-96` | 31 | corrected | high | 两委员会是确定效力并宣布结果的主体；原未标明及条号动作不准确，duty表达法定职责。 |
| 97 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a32-p0-root-97` | 32 | corrected | high | 代表是受监督义务主体，不是未标明；接受监督是duty，动作应去除条号和全文复写。 |
| 98 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a32-p0-root-98` | 32 | corrected | high | 选民或者选举单位享有罢免自己选出代表的权利；原未标明不准，错借的监督句不应作为条件，继承代表监督规则。 |
| 99 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a33-p0-root-99` | 33 | corrected | high | 县级代表罢免要求由原选区选民十人以上联名提出；原未标明且空条件丢失对象和人数门槛，阶段为罢免决定前。 |
| 100 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a33-p1-root-100` | 33 | corrected | high | 罢免要求应当写明理由，义务主体是提出要求的原选区选民；原未标明及空条件不完整，继承root-99。 |
| 101 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a33-p1-root-101` | 33 | corrected | high | 被提出罢免的代表享有会上申辩权；原未标明、动作尾词“也”及自引用须修正，仅继承罢免要求程序。 |
| 102 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a33-p1-root-102` | 33 | corrected | high | 书面申辩是root-101同一权利的另一种行使方式，宜保持right而非另降为permission；原未标明及自引用须修正。 |
| 103 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a33-p2-root-103` | 33 | corrected | high | 印发义务主体是旅、团级选举委员会，不是未标明；被提出罢免代表是程序条件，继承书面申辩规则。 |
| 104 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a33-p3-root-104` | 33 | corrected | high | 表决由旅、团级选举委员会主持；原未标明及错借代表条件不准确，动作去除“由”字结构并继承印发程序。 |
| 105 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a34-p0-root-105` | 34 | corrected | high | 提出罢免案的权限主体是团级以上单位的选举委员会；原未标明不准，条件只保留会议举行时，阶段为决定前。 |
| 106 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a34-p0-root-106` | 34 | corrected | high | 罢免案提出者负有写明理由的义务；原未标明及把会议条件混入条件不完整，继承root-105。 |
| 107 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a34-p1-root-107` | 34 | corrected | high | 被提出罢免的代表享有会上或书面申辩权；原未标明不准，两种申辩方式可保留为同一权利，继承罢免案程序。 |
| 108 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a34-p1-root-108` | 34 | corrected | high | 罢免案经审议后表决是法定程序义务，主体为军人代表大会；原other、未标明及全文条件不准确。 |
| 109 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a35-p0-root-109` | 35 | corrected | high | 罢免代表必须采用无记名投票，duty比other准确；具体表决人未明示，动作去除条号并保留罢免对象。 |
| 110 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a36-p0-root-110` | 36 | corrected | high | 本条设定县级代表罢免的通过门槛，是法律效果而非duty；主体未明示，原动作只剩“经……通过”丢失罢免对象。 |
| 111 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a36-p1-root-111` | 36 | corrected | high | 军人代表大会选出代表的罢免门槛是同级代表大会过半数；这是与root-110并列的效果规则，不应串联继承。 |
| 112 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a36-p2-root-112` | 36 | corrected | medium | 罢免决议须报送两个机关备案；报送主体条文未明示，保留未标明。本条适用于root-110、root-111两类罢免，继承两者而非仅后者。 |
| 113 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a37-p0-root-113` | 37 | corrected | high | 辞职权限主体是上述各级人民代表，不是全国人民代表大会；原actor错把代表层级当主体，主体限定不应重复作为条件。 |
| 114 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a37-p0-root-114` | 37 | corrected | high | 县级代表是向原选区两委员会之一书面辞职的权限主体；原全国人民代表大会明显错标，条件应清空。 |
| 115 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a37-p0-root-115` | 37 | corrected | medium | 本句复合“过半通过”与“报送备案”两个程序环节，涉及会议和选举委员会；原duty、全国人民代表大会及仅县级条件均不准确。本行保留完整程序，建议拆为通过效果与备案义务。 |
| 116 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a37-p1-root-116` | 37 | corrected | high | 无法召开军人代表大会时，团级以上选举委员会享有接受上述各级代表辞职的特别权限；原全国人民代表大会错标，执行任务只是触发条件，stage应为general而非execution。 |
| 117 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a37-p1-root-117` | 37 | corrected | high | 接受辞职后的通报和备案义务主体是选举委员会，不是全国人民代表大会；time_scope保留“及时”，stage为general，并继承一般与特别接受辞职程序。 |
| 118 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a38-p0-root-118` | 38 | corrected | high | 代表任期内因故出缺时由原选区或原选举单位补选；原other、未标明、条号动作及全文条件均须修正。 |
| 119 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a38-p1-root-119` | 38 | corrected | medium | 调离本行政区域导致代表资格自行终止，并引发缺额补选；这是复合法律效果，不是other。本行保留受影响代表与补选主体，建议拆为资格终止效果和补选义务。 |
| 120 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a38-p2-root-120` | 38 | corrected | high | 补选时候选人名额可以多于或等于应选名额，是完整权限规则；原动作截为“多于……也”、自引用及错误继承root-119须修正。同条root-121的“相等”分支宜并入本行，避免重复。 |

## 六、校验与限制

- 结果JSONL共100行，norm_id 100/100唯一且与输入顺序一致；每条均含norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected行的template与applicability成对且字段完整；所有非空继承目标均存在于inventory，且无自引用。原引文100/100准确，故本片corrected_quote均为null。
- 只写入本报告及 [norm-c246.jsonl](<reviews/round2/norm-review/results/norm-c246.jsonl>)，未修改inventory、黄金集、源码或Lean文件。
- 本轮只复核分配的100个实例，不推断同文档未分配条文或全库同类缺陷发生率。
