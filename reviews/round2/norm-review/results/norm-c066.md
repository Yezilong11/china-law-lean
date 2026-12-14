# norm-c066 规范实例复核报告

## 一、范围、依据与口径

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c066.jsonl` 全部 **100** 个实例，尾号661—760，属《中华人民共和国民事诉讼法》（2023）第218—250条。
- 原文核对：逐条读取 `data/normalized/civil-procedure-law-2023.json` 第205—251条作为上下文；程序校验确认 **100/100** 原引文均为对应条文的逐字连续子串，quote SHA-256与inventory一致，无span mismatch。
- 库存核对：100/100实例均存在于 `data/semantic/inventory_v2.json`，切片字段与inventory的template、applicability、span、inherited_from、table逐项一致。本片全部为 `region=main`、`table={}`；本法在skipped-fragments报告中为0条。
- 交叉资料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。两份报告不直接覆盖本片，但沿用其“主体＋触发条件＋动作/效果＋阶段＋例外”粒度、反对对象冒充主体、反对介词/连接词残片、反对自引用和错误继承、列表成员并入主干的口径。
- 官方法源：[国家法律法规数据库《中华人民共和国民事诉讼法》](<https://flk.npc.gov.cn/detail?id=ff8081818a21dc13018b425303b7086d>)。URL取自normalized文档官方元数据；本轮以仓内官方来源快照为准，未另行联网改写原文。
- 只写本报告及 `norm-c066.jsonl`，未修改inventory、黄金集、源码、normalized原文或其他复核切片。

## 二、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 13 | 13% |
| corrected | 73 | 73% |
| rejected | 14 | 14% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 92 |
| medium | 8 |
| low | 0 |

### corrected实例纠正后模态与阶段

| modality | 数量 | | stage | 数量 |
|---|---:|---|---|---:|
| duty | 31 | | review | 19 |
| permission | 24 | | decision | 13 |
| right | 2 | | investigation | 1 |
| prohibition | 3 | | service | 7 |
| procedure | 11 | | execution | 33 |
| effect | 2 | |  |  |

### 字段修正分布（仅corrected，可重叠）

| 字段 | 修正数 |
|---|---:|
| modality | 19 |
| actor_role | 51 |
| action_key | 40 |
| stage | 22 |
| conditions | 63 |
| exceptions | 2 |
| time_scope | 18 |
| priority | 4 |
| consequence | 3 |
| quote | 4 |
| inherited_from | 32 |

- 原引文100/100准确；仅666、677、745、760为吸收完整条件清单/计算规则而扩展 `corrected_quote`。
- 明确修正 `inherited_from` 的corrected实例：**32** 条。
- `table` 无需修正：100条均为正文、空表元数据。

## 三、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 条件清单合并 | 667—669 → 666 | 第220条三项申请检察建议/抗诉情形并入主干，拒绝三个other列表实例。 |
| 条件清单合并 | 678—679 → 677 | 第225条两项支付令申请条件并入主干，拒绝两个列表实例。 |
| 同句残片拒绝 | 688；702；740 | 分别保留689、703、741的完整许可/义务，拒绝主体条件残片、期间残片和重复实例。 |
| 不予执行理由清单合并 | 746—751 → 745 | 第248条六项不予执行理由并入主干，quote扩展至第（六）项。 |
| 同句择一权限拆分 | 711/712；738/739；754/755 | 分别保留上级法院两种处理方式、对方当事人申请执行与审判员移送、重新仲裁与起诉。 |
| 主规则与例外分离 | 674；687；745；752 | 但书/驳回理由进入exceptions，主规则priority不误标exception；745/752作为执行义务的例外。 |
| 期间规则补全 | 760 | quote扩展至三种起算规则，清除误取的“一日”，inherited_from改指758。 |

### 拒绝独立实例清单（14条）

| norm_id | 合并/保留目标 | 理由摘要 |
|---|---|---|
| `civil-procedure-law-2023-a220-p1-一-667` | `civil-procedure-law-2023-a220-p0-root-666` | 第220条第（一）项“人民法院驳回再审申请的”只是当事人申请检察建议或抗诉的触发情形，不独立设立规范；并入civil-procedure-law-2023-a220-p0-root-666。原other、主体人民法院及带项号动作均不成立。 |
| `civil-procedure-law-2023-a220-p2-二-668` | `civil-procedure-law-2023-a220-p0-root-666` | 第220条第（二）项“人民法院逾期未对再审申请作出裁定的”是第220条主干的三项择一条件之一；并入civil-procedure-law-2023-a220-p0-root-666，不另立规范。 |
| `civil-procedure-law-2023-a220-p3-三-669` | `civil-procedure-law-2023-a220-p0-root-666` | 第220条第（三）项“再审判决、裁定有明显错误的”是申请检察建议或抗诉的触发情形；并入civil-procedure-law-2023-a220-p0-root-666，原other与带项号动作应拒绝。 |
| `civil-procedure-law-2023-a225-p1-一-678` | `civil-procedure-law-2023-a225-p0-root-677` | 第225条第（一）项“债权人与债务人没有其他债务纠纷”是支付令申请条件，不是独立规范；并入civil-procedure-law-2023-a225-p0-root-677。 |
| `civil-procedure-law-2023-a225-p2-二-679` | `civil-procedure-law-2023-a225-p0-root-677` | 第225条第（二）项“支付令能够送达债务人”是支付令申请条件，不是独立程序规范；并入civil-procedure-law-2023-a225-p0-root-677，原procedure及带项号动作不成立。 |
| `civil-procedure-law-2023-a229-p0-root-688` | `civil-procedure-law-2023-a229-p0-root-689` | 第229条第一句被拆出的“背书转让的票据持有人因票据被盗、遗失或者灭失”只是主体和条件残片，且inherited_from自引用；真正许可动作由civil-procedure-law-2023-a229-p0-root-689承载，本实例拒绝。 |
| `civil-procedure-law-2023-a234-p0-root-702` | `civil-procedure-law-2023-a234-p0-root-703` | 第234条“知道判决公告之日起一年内”只是起诉权限的期间残片，被误判为duty且actor=人民法院；真正规范由civil-procedure-law-2023-a234-p0-root-703承载，本实例拒绝。 |
| `civil-procedure-law-2023-a247-p1-root-740` | `civil-procedure-law-2023-a247-p1-root-741` | 第247条第二款前句被拆出的“由人民法院执行的法律文书，当事人”只是主体/条件残片，与同span的741重复且无独立动作；并入civil-procedure-law-2023-a247-p1-root-741。 |
| `civil-procedure-law-2023-a248-p2-一-746` | `civil-procedure-law-2023-a248-p1-root-745` | 第248条第（一）项“合同中没有仲裁条款或者事后没有达成书面仲裁协议”只是不予执行仲裁裁决的理由成员；并入civil-procedure-law-2023-a248-p1-root-745。 |
| `civil-procedure-law-2023-a248-p3-二-747` | `civil-procedure-law-2023-a248-p1-root-745` | 第248条第（二）项“裁决事项超出仲裁协议范围或者仲裁机构无权仲裁”是不予执行理由成员；并入civil-procedure-law-2023-a248-p1-root-745，原机构主体不成立。 |
| `civil-procedure-law-2023-a248-p4-三-748` | `civil-procedure-law-2023-a248-p1-root-745` | 第248条第（三）项“仲裁庭组成或者仲裁程序违反法定程序”是不予执行理由成员；并入civil-procedure-law-2023-a248-p1-root-745。 |
| `civil-procedure-law-2023-a248-p5-四-749` | `civil-procedure-law-2023-a248-p1-root-745` | 第248条第（四）项“裁决所根据的证据是伪造的”是不予执行理由成员；并入civil-procedure-law-2023-a248-p1-root-745，不另立other规范。 |
| `civil-procedure-law-2023-a248-p6-五-750` | `civil-procedure-law-2023-a248-p1-root-745` | 第248条第（五）项“对方当事人隐瞒足以影响公正裁决的证据”是不予执行理由成员；并入civil-procedure-law-2023-a248-p1-root-745。 |
| `civil-procedure-law-2023-a248-p7-六-751` | `civil-procedure-law-2023-a248-p1-root-745` | 第248条第（六）项“仲裁员贪污受贿、徇私舞弊、枉法裁决”是不予执行理由成员；并入civil-procedure-law-2023-a248-p1-root-745，原actor=当事人错误。 |

## 四、确认正确清单（13条）

行号：10、15、21、37、39、47、53、60、68、69、70、73、76。

- `civil-procedure-law-2023-a220-p4-root-670`：第220条末款前句明确检察院应在三个月内审查当事人的申请并作出是否提出检察建议或抗诉的决定；duty、主体、动作、decision阶段、三个月时限及条件均与原文一致。
- `civil-procedure-law-2023-a223-p0-root-675`：第223条“应当制作抗诉书”的义务主体、duty模态、动作、决定阶段及“决定对判决、裁定、调解书提出抗诉”的条件均准确；无时限、例外或继承问题。
- `civil-procedure-law-2023-a226-p0-root-681`：第226条法院在债权人申请后五日内通知是否受理，duty、主体、动作、service阶段、“债权人提出申请后”条件及五日时限均正确。
- `civil-procedure-law-2023-a232-p1-root-697`：第232条第二款法院收到申报后裁定终结公示催告程序并通知申请人和支付人，duty、主体、动作、decision阶段及条件均正确。
- `civil-procedure-law-2023-a233-p0-root-699`：第233条第一款前句无人申报时法院根据申请作出宣告票据无效判决，duty、主体、动作、decision阶段及条件均正确。
- `civil-procedure-law-2023-a236-p0-root-707`：第236条第二款法院收到书面异议后十五日内审查并在理由成立时撤销或改正，duty、主体、动作、decision阶段、条件及十五日时限均正确。
- `civil-procedure-law-2023-a238-p0-root-713`：第238条第一款前句法院审查案外人书面异议并在理由成立时中止执行，duty、主体、动作、decision阶段、条件及十五日时限均正确。
- `civil-procedure-law-2023-a239-p2-root-720`：第239条第三款法院根据需要设立执行机构的权限，permission、主体、动作、execution阶段及条件均正确。
- `civil-procedure-law-2023-a241-p1-root-728`：第241条第二款在受欺诈胁迫达成和解或一方不履行和解协议时，法院可根据当事人申请恢复执行；permission、主体、动作、execution阶段及两类触发条件均正确。
- `civil-procedure-law-2023-a242-p0-root-729`：第242条第一款被执行人提供担保并经申请执行人同意时法院可决定暂缓执行及期限，permission、主体、动作、execution阶段及条件均正确。
- `civil-procedure-law-2023-a242-p0-root-730`：第242条第二款被执行人逾期仍不履行时法院有权执行担保财产，right、主体、动作、execution阶段及条件均正确。
- `civil-procedure-law-2023-a244-p0-root-733`：第244条前句执行完毕后据以执行文书确有错误并被撤销时，法院应裁定责令取得财产人返还；duty、主体、动作、decision阶段及条件均正确。
- `civil-procedure-law-2023-a246-p0-root-736`：第246条检察院有权对民事执行活动实行法律监督，right、主体、动作及execution阶段均正确，无额外条件、时限或例外。

## 五、需工程修复清单

### P0：主体、模态与规范身份

1. **机关/角色主体解析**：219条“国家”改为最高人民检察院、上级人民检察院或地方各级人民检察院；222—224条把接受抗诉法院、受诉法院与检察院区分；225—227、231—234、236—241、247—249条把债权人、债务人、支付人、利害关系人、申请执行人、对方当事人、执行员、审判员、受委托法院等从对象或泛称中恢复。
2. **法律效果与行为分离**：228条“支付令自行失效”、231条“转让票据权利无效”、243条“以遗产偿还债务”应分别进入effect/consequence，不能由人民法院或死亡公民充当行为主体。
3. **程序/权限/义务/禁止细分**：235、245、250条等转适用与期间规则归procedure；243条权利义务承受人履行义务归duty；248条法院应当执行、裁定不予执行归duty；230条最低期间归prohibition。
4. **删除残片**：清除条号、项号、尾部“也/但/除外”、主体条件残片和期限残片；重点实例为661、674、688、693、702、711、738、740、754、758、760。

### P1：条件、例外、时限与继承

1. **条件清单显式化**：220、225、248条主干的conditions应保留完整择一内容；当前数据模型没有OR组，报告以“有下列情形之一＋分号清单”保持文义，下游不得把清单成员误作并列AND条件。
2. **例外完整化**：674完整保留“经该下一级人民法院再审的”；687完整保留“申请支付令的一方当事人不同意提起诉讼”；745/752标识不予执行例外的priority。
3. **时间范围恢复起算**：673、682、685、694、701、703、710、722、725、726等应保留起算点和终点；760的“一日”是“最后一日”误取，应删除。
4. **继承链重建**：680→677、683/684→682、685→684、687→686、698→697、700→699、701→700、703→699、708→707、711/712→710、714→713、715/716→713/714、719→717、722—725→721、734→733、738/739→737、742→741、744→743、745→744、753—755→745/752、760→758。

### P2：应新增或进一步拆分的实例

- **249条root-756**：原文同时含对方当事人申请执行权限与受申请法院应当执行义务。本次100条输出保留对方当事人分支；工程上须新增“受申请的人民法院应当执行”的duty实例，不能继续混在permission动作中。
- **219条root-663**：提出检察建议的permission与报上级检察院备案的duty宜拆成两条；本行保留检察建议权限，备案义务须新增duty实例。
- **249条root-757**：裁定不予执行与送达裁定书可按decision/service拆成两条；本行暂合并。
- **250条root-760**：三种起算规则可在schema支持OR分支后拆成三条；本行已扩展quote并完整保留文义。
- **219条root-662**：最高检察院与上级检察院的管辖对应、判决/裁定与调解书触发分支，如需机器推理，应增加OR/主体—对象对应结构。

## 六、需仲裁清单

**无需实体法仲裁的实例：0条。** 本片全部条文可由normalized官方文本直接判断，未使用needs_legal_review。

以下为建模口径需汇总层统一，不是法律疑义：

- `civil-procedure-law-2023-a219-p1-root-663`：第219条第二款前半句主体是地方各级人民检察院，不是“国家”；本实例保留提出检察建议的权限。“并报上级人民检察院备案”是行使该权限后的条件性义务，工程上须另拆duty实例，不能一并标为permission。
- `civil-procedure-law-2023-a228-p1-root-687`：第228条第二款是支付令失效后的程序转归规则，主体是人民法院；原other、当事人主体及整句动作不准确，但书应完整进入exceptions并继承686的失效语境。
- `civil-procedure-law-2023-a229-p0-root-690`：第229条第二句是其他事项适用本章规定的转适用规则，不是“法律”享有的申请权限；actor改为未标明，modality归procedure，条件保留“依照法律规定可以申请公示催告的其他事项”。
- `civil-procedure-law-2023-a230-p0-root-693`：第230条第二句禁止法院确定少于六十日的公示催告期间；原action_key仅“少于六十日”、条件以“但”结尾，未形成完整禁止动作，六十日下限应进入time_scope。
- `civil-procedure-law-2023-a231-p1-root-695`：第231条第二句是公示催告期间票据权利转让无效的法律效果，不是人民法院的行为；actor改为转让票据权利的人，modality归effect并分离条件与效果。
- `civil-procedure-law-2023-a240-p0-root-721`：第240条第一款委托执行的权限主体是正在办理执行的法院，原actor未标明；条件与动作正确。
- `civil-procedure-law-2023-a243-p0-root-731`：第243条前句是公民死亡后以其遗产偿债的法律效果，不是死亡公民的行为；原other、公民主体及条号动作不成立，因原文未明示遗产管理主体，actor暂记未标明。
- `civil-procedure-law-2023-a245-p0-root-735`：第245条是调解书执行适用本编的转适用规则，不是一般程序动作；action_key去除条号，条件与动作分离，stage归execution。

## 七、逐条覆盖索引

| 条 | 实例数 | confirmed/corrected/rejected | 本片实例尾号 | 主要问题 |
|---:|---:|---|---|---|
| 218 | 1 | 0/1/0 | 661 | 再审合议庭条件误继承 |
| 219 | 4 | 0/4/0 | 662、663、664、665 | 检察院复合主体与监督阶段 |
| 220 | 6 | 1/2/3 | 666、667、668、669、670、671 | 三项择一条件清单 |
| 221 | 1 | 0/1/0 | 672 | 调查权条件去主体 |
| 222 | 2 | 0/2/0 | 673、674 | 受诉法院主体与但书 |
| 223 | 1 | 1/0/0 | 675 | 制作抗诉书义务正确 |
| 224 | 1 | 0/1/0 | 676 | 通知出庭主体错绑 |
| 225 | 4 | 0/2/2 | 677、678、679、680 | 支付令申请主体与清单 |
| 226 | 1 | 1/0/0 | 681 | 受理通知正确 |
| 227 | 4 | 0/4/0 | 682、683、684、685 | 支付令审查/驳回/债务人响应 |
| 228 | 2 | 0/2/0 | 686、687 | 督促程序终结与失效效果 |
| 229 | 4 | 0/3/1 | 688、689、690、691 | 公示催告申请残片与转适用 |
| 230 | 2 | 0/2/0 | 692、693 | 受理公告与最低期间 |
| 231 | 2 | 0/2/0 | 694、695 | 支付人义务与转让无效 |
| 232 | 3 | 1/2/0 | 696、697、698 | 申报、终结与起诉主体 |
| 233 | 3 | 1/2/0 | 699、700、701 | 判决公告与申请支付权 |
| 234 | 2 | 0/1/1 | 702、703 | 起诉期间残片 |
| 235 | 2 | 0/2/0 | 704、705 | 执行管辖分配 |
| 236 | 4 | 1/3/0 | 706、707、708、709 | 执行异议与复议主体 |
| 237 | 3 | 0/3/0 | 710、711、712 | 申请上级执行与两种处理 |
| 238 | 4 | 1/3/0 | 713、714、715、716 | 案外人异议与救济分支 |
| 239 | 4 | 1/3/0 | 717、718、719、720 | 执行员职务分配 |
| 240 | 6 | 0/6/0 | 721、722、723、724、725、726 | 委托执行主体与十五/三十日 |
| 241 | 2 | 1/1/0 | 727、728 | 执行员记笔录与恢复执行 |
| 242 | 2 | 2/0/0 | 729、730 | 暂缓执行与担保财产正确 |
| 243 | 2 | 0/2/0 | 731、732 | 死亡/终止后的执行承受 |
| 244 | 2 | 1/1/0 | 733、734 | 返还裁定与强制执行 |
| 245 | 1 | 0/1/0 | 735 | 调解书执行转适用 |
| 246 | 1 | 1/0/0 | 736 | 检察监督权正确 |
| 247 | 6 | 0/5/1 | 737、738、739、740、741、742 | 履行义务与移送执行分支 |
| 248 | 13 | 0/7/6 | 743、744、745、746、747、748、749、750、751、752、753、754、755 | 仲裁裁决执行与六项不予执行理由 |
| 249 | 2 | 0/2/0 | 756、757 | 公证债权文书执行复合句 |
| 250 | 3 | 0/3/0 | 758、759、760 | 二年期间与三种起算 |

## 八、逐条裁决附录

| 行 | norm_id | 裁决 | 置信度 | 处理摘要 |
|---:|---|---|---|---|
| 1 | `civil-procedure-law-2023-a218-p1-root-661` | corrected | high | 第218条第二款是适用于全部再审案件的合议庭组成义务；原条件错误来自同条第一段“上级人民法院按照审判监督程序提审”分支，不能限制本款适用范围。 |
| 2 | `civil-procedure-law-2023-a219-p0-root-662` | corrected | high | 第219条第一款的抗诉主体是最高人民检察院和上级人民检察院，不是泛称“国家”；应保留两级检察院的管辖对应及判决/裁定与调解书两类触发条件。 |
| 3 | `civil-procedure-law-2023-a219-p1-root-663` | corrected | medium | 第219条第二款前半句主体是地方各级人民检察院，不是“国家”；本实例保留提出检察建议的权限。“并报上级人民检察院备案”是行使该权限后的条件性义务，工程上须另拆duty实例，不能一并标为permission。 |
| 4 | `civil-procedure-law-2023-a219-p1-root-664` | corrected | high | 第219条第二款“也可以提请”的主体仍是地方各级人民检察院；原actor=国家错误，触发条件与前半句相同。 |
| 5 | `civil-procedure-law-2023-a219-p2-root-665` | corrected | high | 第219条第三款有权主体是各级人民检察院，审判人员只是违法行为人；本款属于对其他审判程序的法律监督，stage应归review而非decision。 |
| 6 | `civil-procedure-law-2023-a220-p0-root-666` | corrected | high | 第220条主干是当事人向检察院申请检察建议或抗诉的权限；原conditions仅“有下列情形之一”过于抽象，应吸收三项择一条件，stage归review。 |
| 7 | `civil-procedure-law-2023-a220-p1-一-667` | rejected | high | 第220条第（一）项“人民法院驳回再审申请的”只是当事人申请检察建议或抗诉的触发情形，不独立设立规范；并入civil-procedure-law-2023-a220-p0-root-666。原other、主体人民法院及带项号动作均不成立。 |
| 8 | `civil-procedure-law-2023-a220-p2-二-668` | rejected | high | 第220条第（二）项“人民法院逾期未对再审申请作出裁定的”是第220条主干的三项择一条件之一；并入civil-procedure-law-2023-a220-p0-root-666，不另立规范。 |
| 9 | `civil-procedure-law-2023-a220-p3-三-669` | rejected | high | 第220条第（三）项“再审判决、裁定有明显错误的”是申请检察建议或抗诉的触发情形；并入civil-procedure-law-2023-a220-p0-root-666，原other与带项号动作应拒绝。 |
| 10 | `civil-procedure-law-2023-a220-p4-root-670` | confirmed_correct | high | 第220条末款前句明确检察院应在三个月内审查当事人的申请并作出是否提出检察建议或抗诉的决定；duty、主体、动作、decision阶段、三个月时限及条件均与原文一致。 |
| 11 | `civil-procedure-law-2023-a220-p4-root-671` | corrected | high | 第220条末款后句禁止的是当事人重复申请；原条件“人民检察院对当事人的申请”未表达“已经申请过”这一禁止触发点。 |
| 12 | `civil-procedure-law-2023-a221-p0-root-672` | corrected | high | 第221条调查核实权属检察院；原条件重复主体“人民检察院”，应只保留履职提出检察建议或抗诉的需要，investigation阶段正确。 |
| 13 | `civil-procedure-law-2023-a222-p0-root-673` | corrected | high | 第222条第一款作出再审裁定的义务主体是接受抗诉的人民法院，不是检察院；三十日起算点为收到抗诉书之日。 |
| 14 | `civil-procedure-law-2023-a222-p0-root-674` | corrected | high | 第222条第一款后句的交下级法院再审权属接受抗诉的人民法院；原actor=人民检察院错误，action_key混入但书，exceptions仅“除外”不完整，主规则priority不应标exception。 |
| 15 | `civil-procedure-law-2023-a223-p0-root-675` | confirmed_correct | high | 第223条“应当制作抗诉书”的义务主体、duty模态、动作、决定阶段及“决定对判决、裁定、调解书提出抗诉”的条件均准确；无时限、例外或继承问题。 |
| 16 | `civil-procedure-law-2023-a224-p0-root-676` | corrected | high | 第224条再审时通知检察院派员出庭的义务主体是人民法院，不是检察院；service阶段正确。 |
| 17 | `civil-procedure-law-2023-a225-p0-root-677` | corrected | high | 第225条申请支付令的主体是债权人；原conditions仅“下列”，应吸收款项请求、无其他债务纠纷和支付令可送达三项条件，stage归review。 |
| 18 | `civil-procedure-law-2023-a225-p1-一-678` | rejected | high | 第225条第（一）项“债权人与债务人没有其他债务纠纷”是支付令申请条件，不是独立规范；并入civil-procedure-law-2023-a225-p0-root-677。 |
| 19 | `civil-procedure-law-2023-a225-p2-二-679` | rejected | high | 第225条第（二）项“支付令能够送达债务人”是支付令申请条件，不是独立程序规范；并入civil-procedure-law-2023-a225-p0-root-677，原procedure及带项号动作不成立。 |
| 20 | `civil-procedure-law-2023-a225-p3-root-680` | corrected | high | 第225条末款申请书义务主体是债权人；原条件错误继承第（二）项“支付令能够送达”，inherited_from应指向申请支付令主干677，stage归review。 |
| 21 | `civil-procedure-law-2023-a226-p0-root-681` | confirmed_correct | high | 第226条法院在债权人申请后五日内通知是否受理，duty、主体、动作、service阶段、“债权人提出申请后”条件及五日时限均正确。 |
| 22 | `civil-procedure-law-2023-a227-p0-root-682` | corrected | high | 第227条第一款前句是法院审查后发出支付令的决定行为，stage应由general改为decision；条件去除主体残留，十五日明确自受理之日起算。 |
| 23 | `civil-procedure-law-2023-a227-p0-root-683` | corrected | high | 第227条第一款后句“申请不成立的，裁定予以驳回”是法院裁定义务，不是other；条件只保留申请不成立，并继承682的审查语境。 |
| 24 | `civil-procedure-law-2023-a227-p1-root-684` | corrected | high | 第227条第二款义务主体是债务人，不是人民法院；原条件错误沿用“申请不成立”，应改为收到支付令，stage归review并继承发出支付令的682。 |
| 25 | `civil-procedure-law-2023-a227-p2-root-685` | corrected | high | 第227条第三款申请执行权属债权人，不是法院；“前款规定的期间”直接指684的十五日，inherited_from应指向684并恢复期间起算。 |
| 26 | `civil-procedure-law-2023-a228-p0-root-686` | corrected | high | 第228条第一款法院义务是裁定终结督促程序；“支付令自行失效”是法律效果，应进入consequence而非action_key。 |
| 27 | `civil-procedure-law-2023-a228-p1-root-687` | corrected | medium | 第228条第二款是支付令失效后的程序转归规则，主体是人民法院；原other、当事人主体及整句动作不准确，但书应完整进入exceptions并继承686的失效语境。 |
| 28 | `civil-procedure-law-2023-a229-p0-root-688` | rejected | high | 第229条第一句被拆出的“背书转让的票据持有人因票据被盗、遗失或者灭失”只是主体和条件残片，且inherited_from自引用；真正许可动作由civil-procedure-law-2023-a229-p0-root-689承载，本实例拒绝。 |
| 29 | `civil-procedure-law-2023-a229-p0-root-689` | corrected | high | 第229条第一句许可主体是按照规定可以背书转让的票据持有人；原conditions为空、actor未标明且错误继承自引用的688，应清除继承并恢复主体与两项条件。 |
| 30 | `civil-procedure-law-2023-a229-p0-root-690` | corrected | medium | 第229条第二句是其他事项适用本章规定的转适用规则，不是“法律”享有的申请权限；actor改为未标明，modality归procedure，条件保留“依照法律规定可以申请公示催告的其他事项”。 |
| 31 | `civil-procedure-law-2023-a229-p1-root-691` | corrected | high | 第229条末款递交公示催告申请书的义务主体是申请人，不是“法律”；stage应归review而非general。 |
| 32 | `civil-procedure-law-2023-a230-p0-root-692` | corrected | high | 第230条第一句以法院决定受理申请为触发条件；原conditions为空，三日仅约束公告而非同时通知，time_scope应补明起算和对象。 |
| 33 | `civil-procedure-law-2023-a230-p0-root-693` | corrected | medium | 第230条第二句禁止法院确定少于六十日的公示催告期间；原action_key仅“少于六十日”、条件以“但”结尾，未形成完整禁止动作，六十日下限应进入time_scope。 |
| 34 | `civil-procedure-law-2023-a231-p0-root-694` | corrected | high | 第231条第一句停止支付义务主体是支付人，不是人民法院；“至公示催告程序终结”是持续期间，应进入time_scope而非动作。 |
| 35 | `civil-procedure-law-2023-a231-p1-root-695` | corrected | medium | 第231条第二句是公示催告期间票据权利转让无效的法律效果，不是人民法院的行为；actor改为转让票据权利的人，modality归effect并分离条件与效果。 |
| 36 | `civil-procedure-law-2023-a232-p0-root-696` | corrected | high | 第232条第一款申报义务主体是利害关系人；原actor未标明、stage=general不准确，动作应补“权利”，公示催告期间应进入time_scope。 |
| 37 | `civil-procedure-law-2023-a232-p1-root-697` | confirmed_correct | high | 第232条第二款法院收到申报后裁定终结公示催告程序并通知申请人和支付人，duty、主体、动作、decision阶段及条件均正确。 |
| 38 | `civil-procedure-law-2023-a232-p2-root-698` | corrected | high | 第232条第三款起诉权主体是申请人或者申报人，不是人民法院；stage归review，并继承697的申报后终结程序语境。 |
| 39 | `civil-procedure-law-2023-a233-p0-root-699` | confirmed_correct | high | 第233条第一款前句无人申报时法院根据申请作出宣告票据无效判决，duty、主体、动作、decision阶段及条件均正确。 |
| 40 | `civil-procedure-law-2023-a233-p0-root-700` | corrected | high | 第233条第一款中句公告判决并通知支付人属service阶段；原条件“没有人申报的”遗漏判决已经作出的前提，应继承699。 |
| 41 | `civil-procedure-law-2023-a233-p0-root-701` | corrected | high | 第233条第一款末句请求支付权属申请人，不是人民法院；stage归execution，条件是判决公告，起算点为判决公告之日，并继承700。 |
| 42 | `civil-procedure-law-2023-a234-p0-root-702` | rejected | high | 第234条“知道判决公告之日起一年内”只是起诉权限的期间残片，被误判为duty且actor=人民法院；真正规范由civil-procedure-law-2023-a234-p0-root-703承载，本实例拒绝。 |
| 43 | `civil-procedure-law-2023-a234-p0-root-703` | corrected | high | 第234条起诉权主体是利害关系人，不是人民法院；原条件截断于“自知道或者”，time_scope应恢复完整起算，继承699的判决语境。 |
| 44 | `civil-procedure-law-2023-a235-p0-root-704` | corrected | high | 第235条第一款是执行管辖分配规则，不是other；actor应为两类有管辖权法院，stage归execution，action_key去除条号并恢复执行对象。 |
| 45 | `civil-procedure-law-2023-a235-p1-root-705` | corrected | high | 第235条第二款是其他法律文书的执行管辖规则；actor不能是“法律”，应为住所地或财产所在地法院，动作与条件应分离。 |
| 46 | `civil-procedure-law-2023-a236-p0-root-706` | corrected | high | 第236条第一款书面异议权主体包括当事人和利害关系人；原actor仅“当事人”不完整，条件不应重复主体。 |
| 47 | `civil-procedure-law-2023-a236-p0-root-707` | confirmed_correct | high | 第236条第二款法院收到书面异议后十五日内审查并在理由成立时撤销或改正，duty、主体、动作、decision阶段、条件及十五日时限均正确。 |
| 48 | `civil-procedure-law-2023-a236-p0-root-708` | corrected | high | 第236条第二款后句理由不成立时裁定驳回是法院义务，不是other；条件应保留书面异议语境并继承707。 |
| 49 | `civil-procedure-law-2023-a236-p0-root-709` | corrected | high | 第236条第三款复议申请主体包括当事人和利害关系人；原actor仅“当事人”不完整，复议阶段应为review而非decision。 |
| 50 | `civil-procedure-law-2023-a237-p0-root-710` | corrected | high | 第237条第一款申请上级法院执行权属申请执行人，不是人民法院；六个月起算点为收到申请执行书之日。 |
| 51 | `civil-procedure-law-2023-a237-p0-root-711` | corrected | high | 第237条第二款第一分支动作应删除尾部连接词“也”，并恢复其以710申请执行及本院审查为前提；本分支与712是择一权限。 |
| 52 | `civil-procedure-law-2023-a237-p0-root-712` | corrected | high | 第237条第二款第二分支与711并列，不是先后继承；应继承710的申请执行语境，条件补全审查前提。 |
| 53 | `civil-procedure-law-2023-a238-p0-root-713` | confirmed_correct | high | 第238条第一款前句法院审查案外人书面异议并在理由成立时中止执行，duty、主体、动作、decision阶段、条件及十五日时限均正确。 |
| 54 | `civil-procedure-law-2023-a238-p0-root-714` | corrected | high | 第238条第一款后句理由不成立时裁定驳回是法院义务，不是other；条件应保留案外人书面异议语境并继承713。 |
| 55 | `civil-procedure-law-2023-a238-p0-root-715` | corrected | high | 第238条第二款前句主体包括案外人和当事人，不是仅“当事人”；动作应净化为“依照审判监督程序办理”，stage归review并继承两类裁定分支。 |
| 56 | `civil-procedure-law-2023-a238-p0-root-716` | corrected | high | 第238条第二款后句起诉权主体包括案外人和当事人；原条件遗漏对裁定不服，stage归review并继承713/714的裁定语境。 |
| 57 | `civil-procedure-law-2023-a239-p0-root-717` | corrected | high | 第239条第一款是执行工作的职务分配规则，不是other；actor应为执行员，action_key去除条号并恢复谓语。 |
| 58 | `civil-procedure-law-2023-a239-p1-root-718` | corrected | high | 第239条第二款前句出示证件义务主体是执行员，不是未标明；条件及继承717正确。 |
| 59 | `civil-procedure-law-2023-a239-p1-root-719` | corrected | high | 第239条第二款后句制作执行笔录义务主体是执行员；原inherited_from指向“出示证件”的718不恰当，应继承执行工作归属717。 |
| 60 | `civil-procedure-law-2023-a239-p2-root-720` | confirmed_correct | high | 第239条第三款法院根据需要设立执行机构的权限，permission、主体、动作、execution阶段及条件均正确。 |
| 61 | `civil-procedure-law-2023-a240-p0-root-721` | corrected | medium | 第240条第一款委托执行的权限主体是正在办理执行的法院，原actor未标明；条件与动作正确。 |
| 62 | `civil-procedure-law-2023-a240-p0-root-722` | corrected | high | 第240条第二款开始执行义务主体是受委托人民法院；原actor泛称人民法院，动作应去除时限残片并把十五日起算写入time_scope，继承721。 |
| 63 | `civil-procedure-law-2023-a240-p0-root-723` | corrected | high | 第240条第二款“不得拒绝”是独立禁止规范，主体为受委托人民法院；十五日期限约束开始执行，不应挂在拒绝禁止上，故清空time_scope并继承721。 |
| 64 | `civil-procedure-law-2023-a240-p0-root-724` | corrected | high | 第240条第三款前句函复执行结果义务主体是受委托人民法院，不是泛称人民法院；继承721的委托执行语境。 |
| 65 | `civil-procedure-law-2023-a240-p0-root-725` | corrected | high | 第240条第三款后句主体是受委托人民法院；原条件遗漏“自收到委托函件之日起”且残留“也”，应恢复三十日起算并继承721。 |
| 66 | `civil-procedure-law-2023-a240-p1-root-726` | corrected | high | 第240条第二款请求指令执行权属委托人民法院，不是泛称人民法院；十五日起算点为受委托法院收到委托函件之日。 |
| 67 | `civil-procedure-law-2023-a241-p0-root-727` | corrected | high | 第241条第一款记入笔录义务主体是执行员，不是当事人；当事人只是签名盖章参与者，条件与动作正确。 |
| 68 | `civil-procedure-law-2023-a241-p1-root-728` | confirmed_correct | high | 第241条第二款在受欺诈胁迫达成和解或一方不履行和解协议时，法院可根据当事人申请恢复执行；permission、主体、动作、execution阶段及两类触发条件均正确。 |
| 69 | `civil-procedure-law-2023-a242-p0-root-729` | confirmed_correct | high | 第242条第一款被执行人提供担保并经申请执行人同意时法院可决定暂缓执行及期限，permission、主体、动作、execution阶段及条件均正确。 |
| 70 | `civil-procedure-law-2023-a242-p0-root-730` | confirmed_correct | high | 第242条第二款被执行人逾期仍不履行时法院有权执行担保财产，right、主体、动作、execution阶段及条件均正确。 |
| 71 | `civil-procedure-law-2023-a243-p0-root-731` | corrected | medium | 第243条前句是公民死亡后以其遗产偿债的法律效果，不是死亡公民的行为；原other、公民主体及条号动作不成立，因原文未明示遗产管理主体，actor暂记未标明。 |
| 72 | `civil-procedure-law-2023-a243-p0-root-732` | corrected | high | 第243条后句履行义务主体是权利义务承受人，不是已终止的法人；原other、法人主体及整句动作应重构为duty。 |
| 73 | `civil-procedure-law-2023-a244-p0-root-733` | confirmed_correct | high | 第244条前句执行完毕后据以执行文书确有错误并被撤销时，法院应裁定责令取得财产人返还；duty、主体、动作、decision阶段及条件均正确。 |
| 74 | `civil-procedure-law-2023-a244-p0-root-734` | corrected | high | 第244条后句“拒不返还的，强制执行”是法院在返还裁定拒不执行时的后续执行义务，不是other；条件应明确拒不返还主体并继承733。 |
| 75 | `civil-procedure-law-2023-a245-p0-root-735` | corrected | medium | 第245条是调解书执行适用本编的转适用规则，不是一般程序动作；action_key去除条号，条件与动作分离，stage归execution。 |
| 76 | `civil-procedure-law-2023-a246-p0-root-736` | confirmed_correct | high | 第246条检察院有权对民事执行活动实行法律监督，right、主体、动作及execution阶段均正确，无额外条件、时限或例外。 |
| 77 | `civil-procedure-law-2023-a247-p0-root-737` | corrected | high | 第247条第一款当事人必须履行生效判决、裁定；原stage=decision过窄，action_key仅“履行”缺宾语，应归execution并恢复履行对象。 |
| 78 | `civil-procedure-law-2023-a247-p0-root-738` | corrected | high | 第247条第一款后句申请执行权属对方当事人；原action_key尾部“也”是残片，条件应明确拒绝履行对象并继承737。 |
| 79 | `civil-procedure-law-2023-a247-p0-root-739` | corrected | high | 第247条第一款末句是审判员移送执行员执行的程序分支，不是泛称法院的permission；actor改为审判员，动作补“将案件”，继承737。 |
| 80 | `civil-procedure-law-2023-a247-p1-root-740` | rejected | high | 第247条第二款前句被拆出的“由人民法院执行的法律文书，当事人”只是主体/条件残片，与同span的741重复且无独立动作；并入civil-procedure-law-2023-a247-p1-root-741。 |
| 81 | `civil-procedure-law-2023-a247-p1-root-741` | corrected | high | 第247条第二款前句义务主体是当事人；原条件错误继承上一款“一方拒绝履行”，应改为调解书和其他应执行法律文书，动作补完整宾语。 |
| 82 | `civil-procedure-law-2023-a247-p1-root-742` | corrected | high | 第247条第二款后句申请执行权属对方当事人；条件应明确拒绝履行的文书范围并继承741，原条件沿用上一款不准确。 |
| 83 | `civil-procedure-law-2023-a248-p0-root-743` | corrected | high | 第248条第一款前句申请执行权属对方当事人，不是泛称当事人；条件应保留仲裁裁决及一方不履行两项要素。 |
| 84 | `civil-procedure-law-2023-a248-p0-root-744` | corrected | high | 第248条第一款后句“受申请的人民法院应当执行”是duty，不是other；action_key去除主体重复，条件恢复收到执行申请并继承743。 |
| 85 | `civil-procedure-law-2023-a248-p1-root-745` | corrected | high | 第248条第二款是仲裁裁决不予执行的审查裁定义务；原conditions仅“有下列情形之一”，应吸收六项择一理由，quote扩展至第六项，并作为744执行义务的例外。 |
| 86 | `civil-procedure-law-2023-a248-p2-一-746` | rejected | high | 第248条第（一）项“合同中没有仲裁条款或者事后没有达成书面仲裁协议”只是不予执行仲裁裁决的理由成员；并入civil-procedure-law-2023-a248-p1-root-745。 |
| 87 | `civil-procedure-law-2023-a248-p3-二-747` | rejected | high | 第248条第（二）项“裁决事项超出仲裁协议范围或者仲裁机构无权仲裁”是不予执行理由成员；并入civil-procedure-law-2023-a248-p1-root-745，原机构主体不成立。 |
| 88 | `civil-procedure-law-2023-a248-p4-三-748` | rejected | high | 第248条第（三）项“仲裁庭组成或者仲裁程序违反法定程序”是不予执行理由成员；并入civil-procedure-law-2023-a248-p1-root-745。 |
| 89 | `civil-procedure-law-2023-a248-p5-四-749` | rejected | high | 第248条第（四）项“裁决所根据的证据是伪造的”是不予执行理由成员；并入civil-procedure-law-2023-a248-p1-root-745，不另立other规范。 |
| 90 | `civil-procedure-law-2023-a248-p6-五-750` | rejected | high | 第248条第（五）项“对方当事人隐瞒足以影响公正裁决的证据”是不予执行理由成员；并入civil-procedure-law-2023-a248-p1-root-745。 |
| 91 | `civil-procedure-law-2023-a248-p7-六-751` | rejected | high | 第248条第（六）项“仲裁员贪污受贿、徇私舞弊、枉法裁决”是不予执行理由成员；并入civil-procedure-law-2023-a248-p1-root-745，原actor=当事人错误。 |
| 92 | `civil-procedure-law-2023-a248-p8-root-752` | corrected | high | 第248条第四款是法院认定违背社会公共利益后裁定不予执行的义务，不是other；该规则是744执行义务的独立例外，action_key去除整句重复。 |
| 93 | `civil-procedure-law-2023-a248-p9-root-753` | corrected | high | 第248条第五款送达裁定书义务属service而非decision；条件应覆盖745和752两类不予执行裁定，动作补“将裁定书”。 |
| 94 | `civil-procedure-law-2023-a248-p10-root-754` | corrected | high | 第248条第六款第一分支是重新申请仲裁权限；原action_key尾部“也”应删除，stage归review并继承745/752的不予执行裁定语境。 |
| 95 | `civil-procedure-law-2023-a248-p10-root-755` | corrected | high | 第248条第六款第二分支是向法院起诉权限；原stage=decision不准确，应归review并继承745/752。 |
| 96 | `civil-procedure-law-2023-a249-p0-root-756` | corrected | high | 第249条第一款含两个不同主体动作。本实例保留对方当事人的申请执行权限并删除混入的“受申请的人民法院”；工程上须另拆“受申请的人民法院应当执行”的duty实例。 |
| 97 | `civil-procedure-law-2023-a249-p1-root-757` | corrected | high | 第249条第二款是法院在公证债权文书确有错误时不予执行并送达的规则，不是procedure；action_key应去除整句重复，条件只保留文书确有错误。 |
| 98 | `civil-procedure-law-2023-a250-p0-root-758` | corrected | high | 第250条第一款是申请执行期间规则，不是other；actor应为申请执行人，action_key去除条号，二年保留在time_scope。 |
| 99 | `civil-procedure-law-2023-a250-p0-root-759` | corrected | high | 第250条第一款后句是申请执行时效中止、中断的转适用规则，主体是申请执行人，不是“法律”；action_key与条件应分离。 |
| 100 | `civil-procedure-law-2023-a250-p1-root-760` | corrected | high | 第250条第二款包含三种起算规则，原quote仅覆盖第一分句且time_scope误取“一日”；应扩展quote吸收全款，清空一日并继承758的二年期间，而非继承759。 |

## 九、置信度与限制

- 高置信度修正均以条文明示主体、动作、条件、例外或时限为基础；中等置信度用于复合权限/义务拆分或原文未明示主体/模态的建模选择（663、687、690、693、695、721、731、735）。
- 本片无附件、表格或 skipped fragments；不存在恢复碎片问题。
- 本轮未访问外网，official_url统一使用normalized文档登记的国家法律法规数据库详情页；未猜造法条或URL。
