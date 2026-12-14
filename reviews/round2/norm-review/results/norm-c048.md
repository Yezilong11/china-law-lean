# norm-c048 法律规范逐条复核报告

## 一、范围、依据与口径

- 复核对象：[norm-c048.jsonl](<reviews/round2/norm-review/slices-compact/norm-c048.jsonl>) 全部 **100** 个实例，均为《中华人民共和国民事诉讼法》2017年修正文本（`civil-procedure-law-2017`）第200—236条，实例尾号600—699。
- 原文核对：[civil-procedure-law-2017.json](<data/normalized/civil-procedure-law-2017.json>) 第200—236条；并逐条核对 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的模板、span、applicability、继承链、quote SHA-256 与 table 字段。100/100 个 `norm_id` 唯一，100/100 原引文均为对应条文连续子串，quote SHA-256 与 inventory 一致。
- 交叉读取：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖本片；本片仍出现其揭示的同型问题：把对象/法源/人员当作主体、动作与条件粘连、连接词或期限残片、列表项未继承主干、法律效果泛化为other/procedure。
- 本片100/100为 `region=main`、`table={}`；inventory 中本法 `skipped_fragments=0`，不涉及附件、税率表或事故等级表恢复。
- 版本提示：normalized 元数据记载本法 `official_status=已修改`、2017-07-01施行。本轮复核的是仓内**2017年修正版本快照**的抽取语义，不以本轮结果断言该版本为当前有效文本。
- 官方文本来源：[国家法律法规数据库《中华人民共和国民事诉讼法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf856910a05>)。本轮未另行联网改写原文。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；列表分项继承主干模态，纯条件或期限碎片不独立成规范，真正的并列权限、义务和禁止分别保留。
- 本轮只写本报告及 [norm-c048.jsonl](<reviews/round2/norm-review/results/norm-c048.jsonl>)，未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。

## 二、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 6 | 6% |
| corrected | 92 | 92% |
| rejected | 2 | 2% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high=100，medium=0，low=0。原引文100/100准确，故所有 `corrected_quote` 均为 `null`；2条拒绝均为重复碎片，未扩展引文。

### 修正后模态分布（92条 corrected）

| modality | 数量 |
|---|---:|
| duty | 41 |
| permission | 31 |
| prohibition | 4 |
| procedure | 10 |
| right | 3 |
| effect | 3 |

### 修正后阶段分布（92条 corrected）

| stage | 数量 |
|---|---:|
| review | 38 |
| decision | 17 |
| service | 7 |
| execution | 30 |

### 修正字段分布（仅统计92条 corrected，可多字段兼计）

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 22 | other/procedure泛化，法律效果、义务和权限误判 |
| actor_role | 58 | 法源、对象、审判人员、财产等误作主体；复合主体截断 |
| action_key | 66 | 条号/序号/连接词/期限混入，动作对象丢失或整句复述 |
| stage | 36 | 再审救济、裁判、送达、执行阶段错配 |
| conditions | 84 | 整句重复、主体残留、占位词、跨句污染、要件丢失 |
| exceptions | 4 | 但书仅存“除外”或主规则误标exception |
| time_scope | 32 | 期限、起算点、持续期间遗漏或误挂 |
| inherited_from | 41 | 列表未继承、错误串联、自引用、重复碎片继承 |
| consequence | 10 | 备案、失效、无效、签名等随附效果未与动作分离 |
| priority | 3 | 含但书的主规则被误标为exception |

## 三、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 列表分项保留并继承 | root-600；root-626—628；root-637—638 | 第200、209、214条分项分别继承条首义务/许可，不再把条件名称当作独立other规范。root-638直接继承root-636，避免与root-637形成累积串联。 |
| 拒绝重复条件碎片 | root-647 → root-648 | 第218条root-647只有“票据持有人因票据被盗、遗失或者灭失”，且自引用；拒绝，完整申请公示催告许可由root-648保留。 |
| 拒绝重复期限碎片 | root-661 → root-662 | 第223条root-661只有“知道判决公告之日起一年内”，误标duty且无起诉动作；拒绝，完整起诉许可由root-662保留。 |
| 保留并行权限 | root-670/671 | 第226条“责令原法院执行”与“本院执行或指令其他法院执行”是不同替代处置，均保留，不相互合并。 |
| 保留义务与禁止 | root-681/682 | 第229条十五日内开始执行与不得拒绝是不同规范，分别保留；root-682的十五日不机械套用于拒绝，通过继承root-681保留语境。 |
| 保留申请与移送 | root-697/698 | 第236条对方当事人申请执行与审判员移送执行员执行主体、动作不同，分别保留。 |
| 复合规范暂留一行 | root-609、616、651、666、672、686 | 分别涉及审查/裁定、中止义务/不中止许可、停止支付通知/公告、审查/撤销改正、审查/中止执行、记笔录/签名。为避免一行一条结果丢失内容，本轮以主动作加consequence/exceptions完整保留；后续工程可再拆。 |
| 主规则与例外复位 | root-612、633、646 | 但书完整进入exceptions，主规则priority由exception恢复为空。 |

## 四、主要系统性问题

1. **主体错绑**：第204条院长批准、第208—209条检察院、第211条接受抗诉法院、第213条通知法院、第214—216条债权人/债务人、第218条申请人、第220条支付人、第222条申请人、第223条利害关系人、第225—229条申请执行人/受委托法院/委托法院、第230条执行员、第232条权利义务承受人、第236条对方当事人/审判员等均已纠正。
2. **条件污染与要件丢失**：第203条“可以补充材料”错误继承“不提交意见”，第207条合议庭错误继承提审，第216条债务人错误继承申请不成立，第222—223条条件被截断，第225—236条多款条件混入主体或遗漏触发点，均已清理。
3. **动作残片**：第204条“也”、第205条只取“知道之日起”、第219条“少于六十日”、第226条“也”、第229条“也”、第236条“也”等残片已去除，并补足再审申请、驳回支付令申请、拒绝对象等动作对象。
4. **法律效果与程序动作分离**：第203条不影响审查、第207条二审裁判生效、第217条支付令失效、第220条转让无效、第228条签名盖章等分别进入consequence；第206条但书许可进入consequence/exceptions。
5. **阶段校准**：再审申请、复议、审判监督程序用review；裁定、判决、驳回、再审裁定用decision；副本发送、公告、通知、受理通知用service；支付、停止支付、执行、强制执行用execution。
6. **继承链重建**：列表分项继承条首主干；第201、203、204、209、211、214、216、217、222、225、226、227、228、229、230、231、233、236条的真实语境依赖已补建；自引用root-647和错误串联已清除。

## 五、已确认正确清单

| norm_id | 依据 |
|---|---|
| `civil-procedure-law-2017-a203-p0-root-604` | 第203条首句：当事人申请再审时提交再审申请书等材料，duty、当事人、动作、review阶段及条件均符合原文；引文与table无误。 |
| `civil-procedure-law-2017-a210-p0-root-631` | 第210条：检察院因履行法律监督职责提出检察建议或抗诉的需要，可以向当事人或案外人调查核实；permission、人民检察院、动作、条件、investigation阶段及无继承均正确。 |
| `civil-procedure-law-2017-a212-p0-root-634` | 第212条：检察院决定对判决、裁定、调解书提出抗诉时制作抗诉书，duty、人民检察院、动作、条件、decision阶段均正确。 |
| `civil-procedure-law-2017-a221-p1-root-656` | 第221条第二款：法院收到利害关系人申报后应裁定终结公示催告程序并通知申请人和支付人，duty、人民法院、复合动作、条件及decision阶段均正确。 |
| `civil-procedure-law-2017-a228-p2-root-679` | 第228条第三款：人民法院根据需要可以设立执行机构，permission、人民法院、动作、执行阶段及条件均符合原文；无异常继承。 |
| `civil-procedure-law-2017-a235-p0-root-695` | 第235条：人民检察院有权对民事执行活动实行法律监督，right、人民检察院、动作、execution阶段、无条件及无继承均正确。 |

## 六、已拒绝清单

| norm_id | 原文 | 理由 |
|---|---|---|
| `civil-procedure-law-2017-a218-p0-root-647` | 第二百一十八条　按照规定可以背书转让的票据持有人，因票据被盗、遗失或者灭失，可以向票据支付地的基层人民法院申请公示催告。 | 第218条同一句已由root-648完整抽取为“票据持有人申请公示催告”；root-647只是“票据持有人因票据被盗、遗失或者灭失”的条件碎片，且自引用，不构成独立规范，拒绝并合并至root-648。 |
| `civil-procedure-law-2017-a223-p0-root-661` | 第二百二十三条　利害关系人因正当理由不能在判决前向人民法院申报的，自知道或者应当知道判决公告之日起一年内，可以向作出判决的人民法院起诉。 | 第223条同一句已由root-662完整抽取为利害关系人起诉许可；root-661只是“知道判决公告之日起一年内”的期限碎片，误标duty且无起诉动作，拒绝并合并至root-662。 |

## 七、逐条结果

| # | norm_id | 判定 | 置信度 | 修正后核心（modality / actor / action / stage） | 证据/修正要点 |
|---:|---|---|---|---|---|
| 1 | `civil-procedure-law-2017-a200-p13-十三-600` | corrected | high | duty / 人民法院 / 再审 / review | 第200条第（十三）项不是审判人员的独立行为规范，而是人民法院应当再审的法定情形；原other、人员主体、整句动作及decision阶段均应改为继承条首root-587的再审义务，并保留贪污受贿、徇私舞弊、枉法裁判条件。 |
| 2 | `civil-procedure-law-2017-a201-p0-root-601` | corrected | high | permission / 当事人 / 申请再审 / review | 第201条首句是当事人对生效调解书申请再审的许可；原条件把两项证明对象和主体混在一起，应分为生效与举证证明违法/违反自愿两项条件，stage=review可以保留。 |
| 3 | `civil-procedure-law-2017-a201-p0-root-602` | corrected | high | duty / 人民法院 / 再审 / review | 第201条次句义务主体是人民法院，审查属实是触发条件；原条件过简，应继承root-601的申请事由，动作“再审”和review阶段正确。 |
| 4 | `civil-procedure-law-2017-a202-p0-root-603` | corrected | high | prohibition / 当事人 / 申请再审 / review | 第202条禁止当事人对解除婚姻关系的生效判决、调解书申请再审；原modality、主体和动作正确，但stage=decision应改为再审救济阶段review，条件应去掉主体重复并保留生效与解除婚姻两项限定。 |
| 5 | `civil-procedure-law-2017-a203-p0-root-604` | confirmed_correct | high | 维持原实例 | 第203条首句：当事人申请再审时提交再审申请书等材料，duty、当事人、动作、review阶段及条件均符合原文；引文与table无误。 |
| 6 | `civil-procedure-law-2017-a203-p0-root-605` | corrected | high | duty / 人民法院 / 将再审申请书副本发送对方当事人 / service | 第203条第二句是人民法院发送副本义务，stage应由review改为service；动作只保留发送副本，五日及起算点放入time_scope。 |
| 7 | `civil-procedure-law-2017-a203-p0-root-606` | corrected | high | duty / 对方当事人 / 提交书面意见 / review | 第203条第三句义务主体是对方当事人，不是泛称当事人；动作与期限应分离，并继承root-605的副本送达语境。 |
| 8 | `civil-procedure-law-2017-a203-p0-root-607` | corrected | high | effect / 人民法院 / 审查再审申请 / review | 第203条“不提交书面意见的，不影响人民法院审查”是程序法律效果，不是other整句重复；条件只保留不提交意见，法院审查动作与不影响效果分别建模。 |
| 9 | `civil-procedure-law-2017-a203-p0-root-608` | corrected | high | permission / 人民法院 / 要求申请人和对方当事人补充有关材料，询问有关事项 / review | 第203条末句是法院补充材料、询问事项的裁量权限；原条件错误承袭“不提交书面意见”，应恢复为再审申请语境，阶段review正确。 |
| 10 | `civil-procedure-law-2017-a204-p0-root-609` | corrected | high | duty / 人民法院 / 审查再审申请；符合本法规定的，裁定再审 / decision | 第204条首句包含三个月审查义务及符合法定条件时裁定再审；原动作把期限、条件、裁定粘连且条件为空，应拆清动作与期限并保留收到申请书这一触发点。 |
| 11 | `civil-procedure-law-2017-a204-p0-root-610` | corrected | high | duty / 人民法院 / 裁定驳回再审申请 / decision | 第204条“不符合本法规定的，裁定驳回申请”是同一审查程序中的驳回义务，不是other；条件只保留不符合法定再审条件，期限和审查语境继承root-609。 |
| 12 | `civil-procedure-law-2017-a204-p0-root-611` | corrected | high | permission / 本院院长 / 批准延长再审审查期限 / decision | 第204条延长审查期限的批准主体是本院院长，不是人民法院；这是批准权限，条件为特殊情况需要延长，并应明确延长的是root-609三个月审查期限。 |
| 13 | `civil-procedure-law-2017-a204-p1-root-612` | corrected | high | procedure / 中级人民法院以上的人民法院 / 审理因当事人申请裁定再审的案件 / review | 第204条第二款是再审案件的级别管辖规则，不是当事人义务；actor应为中级以上法院，主规则priority不应因存在但书而标exception，例外须完整保留当事人选择基层法院申请的情形。 |
| 14 | `civil-procedure-law-2017-a204-p1-root-613` | corrected | high | permission / 最高人民法院、高级人民法院 / 由本院再审；交其他人民法院再审；交原审人民法院再审 / review | 第204条末句原抽取只保留“交原审法院”，丢失本院再审和交其他法院两种并列选择；应完整恢复三个替代处置方式，主体限定为最高人民法院、高级人民法院，条件删除“也”残片。 |
| 15 | `civil-procedure-law-2017-a205-p0-root-614` | corrected | high | duty / 当事人 / 提出再审申请 / review | 第205条首句是当事人申请再审的一般六个月期间；原动作“在……内提出”未点明再审申请，stage=decision应改为review，期限起算点完整写入time_scope。 |
| 16 | `civil-procedure-law-2017-a205-p0-root-615` | corrected | high | duty / 当事人 / 提出再审申请 / review | 第205条次句是特定再审事由下的特别六个月期间，不是一般生效后期间；应保留第二百条四项事由和“知道或者应当知道”双起点，动作补足再审申请，stage=review。 |
| 17 | `civil-procedure-law-2017-a206-p0-root-616` | corrected | high | duty / 人民法院 / 中止原判决、裁定、调解书的执行 / execution | 第206条主干是决定再审时中止执行的义务，原实例只截取“可以不中止执行”而丢失主干；本行以duty保留中止义务，把列举案件写入exceptions并把不中止许可写入consequence，后续工程宜再拆为独立例外实例。 |
| 18 | `civil-procedure-law-2017-a207-p0-root-617` | corrected | high | permission / 当事人 / 上诉 / review | 第207条第一分句是第一审法院再审后当事人可上诉的许可；原条件末尾混入“当事人”，应分离再审、原审层级和一审程序三项条件，stage=review。 |
| 19 | `civil-procedure-law-2017-a207-p0-root-618` | corrected | high | procedure / 人民法院 / 按照第二审程序审理 / review | 第207条第二分句不是“法律”为主体；应为人民法院按第二审程序审理，并将再审裁判即时生效的法律效果放入consequence，条件只保留原判由二审法院作出。 |
| 20 | `civil-procedure-law-2017-a207-p0-root-619` | corrected | high | procedure / 上级人民法院 / 按照第二审程序审理 / review | 第207条第三分句是提审案件适用二审程序并即时生效；原动作整句复述，应提取审理动作，把生效效果放入consequence，主体明确为上级人民法院。 |
| 21 | `civil-procedure-law-2017-a207-p1-root-620` | corrected | high | duty / 人民法院 / 另行组成合议庭 / review | 第207条第二款义务主体和动作正确，但原条件错误承袭“上级人民法院提审”，缩小了适用面；应改为所有再审案件，stage=review。 |
| 22 | `civil-procedure-law-2017-a208-p0-root-621` | corrected | high | duty / 最高人民检察院、上级人民检察院 / 提出抗诉 / decision | 第208条首句抗诉主体是最高人民检察院和上级人民检察院，不是“国家”；应保留两级检察院与法院层级的对应关系，以及判决/裁定再审事由或调解书损害公益两项择一触发条件。 |
| 23 | `civil-procedure-law-2017-a208-p1-root-622` | corrected | high | permission / 地方各级人民检察院 / 向同级人民法院提出检察建议 / decision | 第208条第二款检察建议主体是地方各级人民检察院，不是国家；“可以”对应许可，备案是行使建议权后的随附义务，放入consequence，两项触发条件完整保留。 |
| 24 | `civil-procedure-law-2017-a208-p1-root-623` | corrected | high | permission / 地方各级人民检察院 / 提请上级人民检察院向同级人民法院提出抗诉 / decision | 第208条“也可以提请”是地方各级检察院的另一项独立许可，不是检察建议的后续义务；主体、动作应精确，条件与root-622相同但无需继承为先后关系。 |
| 25 | `civil-procedure-law-2017-a208-p2-root-624` | corrected | high | right / 各级人民检察院 / 向同级人民法院提出检察建议 / review | 第208条第三款权利主体是各级人民检察院，不是审判人员；对象是其他审判程序中审判人员的违法行为，stage应由decision改为review以反映审判监督程序。 |
| 26 | `civil-procedure-law-2017-a209-p0-root-625` | corrected | high | permission / 当事人 / 向人民检察院申请检察建议或者抗诉 / review | 第209条首句许可主体和动作正确，但“有下列情形之一”不能作为完整条件；应展开三项择一情形，stage由general改为review。 |
| 27 | `civil-procedure-law-2017-a209-p1-一-626` | corrected | high | permission / 当事人 / 向人民检察院申请检察建议或者抗诉 / review | 第209条第（一）项只是申请检察建议或抗诉的触发情形，不是独立other规范；应继承root-625的许可主体与动作，条件保留法院驳回再审申请。 |
| 28 | `civil-procedure-law-2017-a209-p2-二-627` | corrected | high | permission / 当事人 / 向人民检察院申请检察建议或者抗诉 / review | 第209条第（二）项是root-625许可的触发情形；应继承申请权限，清除“二人民法院……”残片，条件只保留逾期未裁定。 |
| 29 | `civil-procedure-law-2017-a209-p3-三-628` | corrected | high | permission / 当事人 / 向人民检察院申请检察建议或者抗诉 / review | 第209条第（三）项是root-625许可的触发情形；应继承申请权限，条件保留再审裁判明显错误，不再把人民法院误作独立行为主体。 |
| 30 | `civil-procedure-law-2017-a209-p4-root-629` | corrected | high | duty / 人民检察院 / 审查当事人的申请；作出提出或者不予提出检察建议或者抗诉的决定 / decision | 第209条第二款审查和决定义务主体正确；动作应把审查与作出决定写清，时间“三个月内”单列，条件删除主语重复并补足申请对象。 |
| 31 | `civil-procedure-law-2017-a209-p4-root-630` | corrected | high | prohibition / 当事人 / 再次向人民检察院申请检察建议或者抗诉 / review | 第209条末款禁止再次申请；原条件“人民检察院对当事人的申请”未表达“已经申请过一次”，应补足，并继承root-625明确禁止对象，stage=review。 |
| 32 | `civil-procedure-law-2017-a210-p0-root-631` | confirmed_correct | high | 维持原实例 | 第210条：检察院因履行法律监督职责提出检察建议或抗诉的需要，可以向当事人或案外人调查核实；permission、人民检察院、动作、条件、investigation阶段及无继承均正确。 |
| 33 | `civil-procedure-law-2017-a211-p0-root-632` | corrected | high | duty / 接受抗诉的人民法院 / 作出再审的裁定 / decision | 第211条首句义务主体是接受抗诉的人民法院，不是检察院；动作只保留作出再审裁定，抗诉案件与收到抗诉书起三十日分别入条件和time_scope。 |
| 34 | `civil-procedure-law-2017-a211-p0-root-633` | corrected | high | permission / 接受抗诉的人民法院 / 交下一级人民法院再审 / review | 第211条次句许可主体是接受抗诉的法院，不是检察院；动作应去掉但书，例外完整写为“经该下一级人民法院再审”，主规则priority恢复空并继承抗诉案件语境。 |
| 35 | `civil-procedure-law-2017-a212-p0-root-634` | confirmed_correct | high | 维持原实例 | 第212条：检察院决定对判决、裁定、调解书提出抗诉时制作抗诉书，duty、人民检察院、动作、条件、decision阶段均正确。 |
| 36 | `civil-procedure-law-2017-a213-p0-root-635` | corrected | high | duty / 人民法院 / 通知人民检察院派员出席法庭 / service | 第213条通知义务主体是再审的人民法院，不是检察院；原条件把法院再审时与抗诉案件合并，应拆为两项，动作和service阶段正确。 |
| 37 | `civil-procedure-law-2017-a214-p0-root-636` | corrected | high | permission / 债权人 / 向有管辖权的基层人民法院申请支付令 / review | 第214条首句许可主体是债权人，不是未标明；应补全两项并列条件，不能用“下列”占位，stage由general改为review以反映督促程序。 |
| 38 | `civil-procedure-law-2017-a214-p1-一-637` | corrected | high | permission / 债权人 / 向有管辖权的基层人民法院申请支付令 / review | 第214条第（一）项是支付令申请许可的条件，不是独立other；应继承root-636的主体、动作和阶段，条件去除序号。 |
| 39 | `civil-procedure-law-2017-a214-p2-二-638` | corrected | high | permission / 债权人 / 向有管辖权的基层人民法院申请支付令 / review | 第214条第（二）项是支付令申请许可的另一条件，不是service程序动作；应直接继承root-636而非串联root-637，条件只保留送达可能性。 |
| 40 | `civil-procedure-law-2017-a214-p3-root-639` | corrected | high | duty / 申请人 / 向人民法院递交申请书，写明请求给付金钱或者有价证券的数量和所根据的事实、证据 / review | 第214条末款义务主体是申请人，不是未标明；原动作遗漏“递交申请书”，条件错误继承第二项，应恢复申请支付令语境并完整保留申请书内容。 |
| 41 | `civil-procedure-law-2017-a215-p0-root-640` | corrected | high | duty / 人民法院 / 通知债权人是否受理 / service | 第215条义务主体和通知动作正确；原条件末尾“人民法院”为主语残留，动作中的“五日内”应移入time_scope，stage=service保留。 |
| 42 | `civil-procedure-law-2017-a216-p0-root-641` | corrected | high | duty / 人民法院 / 向债务人发出支付令 / decision | 第216条首句是法院审查后发出支付令的义务，stage=general不准确；动作只保留发出支付令，受理、审查和债权债务明确合法三项条件及十五日期限分别建模。 |
| 43 | `civil-procedure-law-2017-a216-p0-root-642` | corrected | high | duty / 人民法院 / 裁定驳回支付令申请 / decision | 第216条“申请不成立的，裁定予以驳回”是法院的法定义务性裁定，不是other；条件只保留申请不成立，动作补足支付令申请对象并继承root-641。 |
| 44 | `civil-procedure-law-2017-a216-p1-root-643` | corrected | high | duty / 债务人 / 清偿债务或者向人民法院提出书面异议 / review | 第216条第二款义务主体是债务人，不是人民法院；原条件错误继承申请不成立，应改为收到支付令，动作保留清偿或书面异议的择一结构，期限单列。 |
| 45 | `civil-procedure-law-2017-a216-p2-root-644` | corrected | high | permission / 债权人 / 向人民法院申请执行 / execution | 第216条第三款申请执行主体是债权人，不是人民法院；两个“不”要件应分别保留，期间通过继承root-643明确为十五日，stage=execution正确。 |
| 46 | `civil-procedure-law-2017-a217-p0-root-645` | corrected | high | duty / 人民法院 / 裁定终结督促程序 / decision | 第217条首句法院义务动作是裁定终结督促程序，“支付令自行失效”是随之发生的法律效果，不应并入action_key；条件保留收到书面异议和审查成立。 |
| 47 | `civil-procedure-law-2017-a217-p1-root-646` | corrected | high | procedure / 人民法院 / 转入诉讼程序 / review | 第217条第二款是支付令失效后的程序转轨，不是other；主体应为人民法院，主规则priority恢复空，例外完整保留申请方不同意起诉，动作去掉但书。 |
| 48 | `civil-procedure-law-2017-a218-p0-root-647` | rejected | high | 拒绝；见合并目标 | 第218条同一句已由root-648完整抽取为“票据持有人申请公示催告”；root-647只是“票据持有人因票据被盗、遗失或者灭失”的条件碎片，且自引用，不构成独立规范，拒绝并合并至root-648。 |
| 49 | `civil-procedure-law-2017-a218-p0-root-648` | corrected | high | permission / 按照规定可以背书转让的票据持有人 / 向票据支付地的基层人民法院申请公示催告 / review | 第218条首句保留root-648作为完整许可：主体为可背书转让票据持有人，动作为申请公示催告，条件为票据被盗、遗失或灭失；清除对已拒root-647的继承，stage=review。 |
| 50 | `civil-procedure-law-2017-a218-p0-root-649` | corrected | high | procedure / 未标明 / 适用本章规定 / review | 第218条“其他事项适用本章规定”是准用性程序规范，不是新的公示催告许可；“法律”是规范来源而非主体，actor保留未标明，条件只保留其他事项范围。 |
| 51 | `civil-procedure-law-2017-a218-p1-root-650` | corrected | high | duty / 申请人 / 向人民法院递交申请书，写明票面金额、发票人、持票人、背书人等票据主要内容和申请的理由、事实 / review | 第218条第二款义务主体是申请人，不是法律；动作完整保留递交申请书及记载事项，条件恢复公示催告申请语境，stage=review。 |
| 52 | `civil-procedure-law-2017-a219-p0-root-651` | corrected | high | duty / 人民法院 / 通知支付人停止支付；发出公告，催促利害关系人申报权利 / service | 第219条首句原条件为空，遗漏“决定受理申请”触发点；动作应完整保留停止支付通知和公告催告，时间区分“同时”与“三日内”，stage=service。 |
| 53 | `civil-procedure-law-2017-a219-p0-root-652` | corrected | high | prohibition / 人民法院 / 确定少于六十日的公示催告期间 / service | 第219条次句是法院决定公示催告期间的禁止性下限；原action“少于六十日”缺少确定期间的动作，条件末尾“但”为残片，期限应完整写为不得少于六十日。 |
| 54 | `civil-procedure-law-2017-a220-p0-root-653` | corrected | high | duty / 支付人 / 停止支付 / service | 第220条首句义务主体是支付人，不是人民法院；动作只保留停止支付，原动作中的“至公示催告程序终结”移入time_scope。 |
| 55 | `civil-procedure-law-2017-a220-p1-root-654` | corrected | high | effect / 未标明 / 转让票据权利 / review | 第220条第二款是票据权利转让行为无效的法律效果，不是other；原文未明示转让主体，actor保留未标明，动作只取转让行为，无效效果放入consequence。 |
| 56 | `civil-procedure-law-2017-a221-p0-root-655` | corrected | high | duty / 利害关系人 / 向人民法院申报 / review | 第221条首句义务主体明示为利害关系人，原未标明错误；动作补足向法院申报，time_scope保留公示催告期间，stage=review。 |
| 57 | `civil-procedure-law-2017-a221-p1-root-656` | confirmed_correct | high | 维持原实例 | 第221条第二款：法院收到利害关系人申报后应裁定终结公示催告程序并通知申请人和支付人，duty、人民法院、复合动作、条件及decision阶段均正确。 |
| 58 | `civil-procedure-law-2017-a221-p2-root-657` | corrected | high | permission / 申请人或者申报人 / 向人民法院起诉 / review | 第221条第三款起诉主体是申请人或者申报人，不是人民法院；原条件“收到申报后”过窄，应继承root-656的终结语境，stage=review。 |
| 59 | `civil-procedure-law-2017-a222-p0-root-658` | corrected | high | duty / 人民法院 / 根据申请人的申请，作出判决，宣告票据无效 / decision | 第222条首句主体和动作正确；条件应明确“公示催告期间没有人申报”，删除句末主体残留，阶段decision保留。 |
| 60 | `civil-procedure-law-2017-a222-p0-root-659` | corrected | high | duty / 人民法院 / 公告判决，并通知支付人 / service | 第222条“判决应当公告，并通知支付人”是判决作出后的公告通知义务，stage应由decision改为service；条件应继承root-658的无效判决语境。 |
| 61 | `civil-procedure-law-2017-a222-p0-root-660` | corrected | high | right / 申请人 / 向支付人请求支付 / execution | 第222条末句权利主体是申请人，不是人民法院；原条件“没有人申报”不是直接触发点，应改为判决已公告并继承root-659，time_scope保留判决公告之日起，stage=execution。 |
| 62 | `civil-procedure-law-2017-a223-p0-root-661` | rejected | high | 拒绝；见合并目标 | 第223条同一句已由root-662完整抽取为利害关系人起诉许可；root-661只是“知道判决公告之日起一年内”的期限碎片，误标duty且无起诉动作，拒绝并合并至root-662。 |
| 63 | `civil-procedure-law-2017-a223-p0-root-662` | corrected | high | permission / 利害关系人 / 向作出判决的人民法院起诉 / review | 第223条保留root-662为完整许可：主体为利害关系人，动作为起诉，条件为正当理由未能在判决前申报，期限保留知道或应当知道判决公告之日起一年；原actor=人民法院错误。 |
| 64 | `civil-procedure-law-2017-a224-p0-root-663` | corrected | high | procedure / 第一审人民法院或者与第一审人民法院同级的被执行的财产所在地人民法院 / 执行发生法律效力的民事判决、裁定以及刑事判决、裁定中的财产部分 / execution | 第224条首句是执行管辖和职责配置，不是“法律”为主体；actor应为两类有管辖权法院，动作去除条号复述，stage由decision改为execution。 |
| 65 | `civil-procedure-law-2017-a224-p1-root-664` | corrected | high | procedure / 被执行人住所地或者被执行的财产所在地人民法院 / 执行法律规定由人民法院执行的其他法律文书 / execution | 第224条第二款是其他法律文书的执行管辖规则；“法律”是法源不是主体，actor应为住所地或财产所在地法院，动作与条件分离，stage=execution。 |
| 66 | `civil-procedure-law-2017-a225-p0-root-665` | corrected | high | permission / 当事人、利害关系人 / 向负责执行的人民法院提出书面异议 / execution | 第225条首句许可主体包括当事人和利害关系人，原仅标当事人；动作、条件和execution阶段正确。 |
| 67 | `civil-procedure-law-2017-a225-p0-root-666` | corrected | high | duty / 人民法院 / 审查书面异议；理由成立的，裁定撤销或者改正 / decision | 第225条第二句主体和审查义务正确；动作应把审查与理由成立时的裁定分开，十五日期限单列，条件删除主体残留，decision阶段保留。 |
| 68 | `civil-procedure-law-2017-a225-p0-root-667` | corrected | high | duty / 人民法院 / 裁定驳回 / decision | 第225条“理由不成立的，裁定驳回”是审查异议后的法定义务性裁定，不是other；动作补足驳回对象，条件只保留理由不成立并继承root-666。 |
| 69 | `civil-procedure-law-2017-a225-p0-root-668` | corrected | high | permission / 当事人、利害关系人 / 向上一级人民法院申请复议 / review | 第225条末句复议主体包括当事人和利害关系人；动作去除期限，十日及送达起算点写入time_scope，stage由decision改为review并继承异议裁定语境。 |
| 70 | `civil-procedure-law-2017-a226-p0-root-669` | corrected | high | permission / 申请执行人 / 向上一级人民法院申请执行 / execution | 第226条首句申请执行主体是申请执行人，不是人民法院；原条件末尾混入主体，动作正确，六个月起算点完整写入time_scope。 |
| 71 | `civil-procedure-law-2017-a226-p0-root-670` | corrected | high | permission / 上一级人民法院 / 责令原人民法院在一定期限内执行 / execution | 第226条第二句第一项是上级法院责令原法院执行的许可；原动作末尾“也”是残片，应去除并保留“一定期限内”，继承root-669的六个月未执行语境。 |
| 72 | `civil-procedure-law-2017-a226-p0-root-671` | corrected | high | permission / 上一级人民法院 / 决定由本院执行或者指令其他人民法院执行 / execution | 第226条第二句第二项是上级法院自行执行或指令其他法院执行的独立替代权限；与root-670动作不同，不是重复，保留拆分并继承root-669。 |
| 73 | `civil-procedure-law-2017-a227-p0-root-672` | corrected | high | duty / 人民法院 / 审查书面异议；理由成立的，裁定中止对该标的的执行 / decision | 第227条首句法院审查义务和审查后中止执行裁定应分清；动作去除期限和条件粘连，执行过程、案外人书面异议及十五日分别建模，decision阶段保留。 |
| 74 | `civil-procedure-law-2017-a227-p0-root-673` | corrected | high | duty / 人民法院 / 裁定驳回 / decision | 第227条“理由不成立的，裁定驳回”是案外人异议审查后的驳回义务，不是other；条件只保留理由不成立并继承root-672。 |
| 75 | `civil-procedure-law-2017-a227-p0-root-674` | corrected | high | procedure / 案外人、当事人 / 依照审判监督程序办理 / review | 第227条“依照审判监督程序办理”是转致救济程序，不是整句程序动作；actor应含案外人和当事人，条件保留不服裁定与认为原判错误，stage=review。 |
| 76 | `civil-procedure-law-2017-a227-p0-root-675` | corrected | high | permission / 案外人、当事人 / 向人民法院提起诉讼 / review | 第227条末句起诉主体是案外人、当事人；条件应补足不服裁定并与原判无关，十五日及送达起算点单列，stage=review并继承root-672。 |
| 77 | `civil-procedure-law-2017-a228-p0-root-676` | corrected | high | procedure / 执行员 / 进行执行工作 / execution | 第228条首句是执行工作的职务配置，不是未标明主体的other；actor应为执行员，动作去除条号并保留“进行执行工作”，stage=execution。 |
| 78 | `civil-procedure-law-2017-a228-p1-root-677` | corrected | high | duty / 执行员 / 出示证件 / execution | 第228条第二款出示证件义务主体明示为执行员，原未标明错误；条件删除主体残留，动作和执行阶段正确，保留root-676的执行工作继承。 |
| 79 | `civil-procedure-law-2017-a228-p1-root-678` | corrected | high | duty / 执行员 / 将执行情况制作笔录 / execution | 第228条“制作笔录”义务主体是执行员，签名/盖章是在场人员的行为；本行主actor取执行员、动作只取制作笔录，签名效果放入consequence，并改继承root-676而非无必要的root-677。 |
| 80 | `civil-procedure-law-2017-a228-p2-root-679` | confirmed_correct | high | 维持原实例 | 第228条第三款：人民法院根据需要可以设立执行机构，permission、人民法院、动作、执行阶段及条件均符合原文；无异常继承。 |
| 81 | `civil-procedure-law-2017-a229-p0-root-680` | corrected | high | permission / 人民法院 / 委托当地人民法院代为执行 / execution | 第229条首句委托执行主体是正在办理执行的人民法院，原未标明不当；动作、条件及execution阶段正确。 |
| 82 | `civil-procedure-law-2017-a229-p0-root-681` | corrected | high | duty / 受委托人民法院 / 开始执行 / execution | 第229条第二句主体应精确为受委托法院；动作只保留开始执行，十五日单列，并继承root-680委托执行语境；“不得拒绝”由root-682独立表示，避免重复。 |
| 83 | `civil-procedure-law-2017-a229-p0-root-682` | corrected | high | prohibition / 受委托人民法院 / 拒绝受托执行 / execution | 第229条“不得拒绝”是独立禁止规范，保留拆分；主体为受委托法院，动作补足拒绝对象。原time_scope=十五日属于开始执行期限，不宜机械套用于拒绝，故清空并由root-681继承期限语境。 |
| 84 | `civil-procedure-law-2017-a229-p0-root-683` | corrected | high | duty / 受委托人民法院 / 将执行结果及时函复委托人民法院 / execution | 第229条执行完毕后的函复义务主体是受委托法院，不是泛称法院；动作正确，“及时”应入time_scope，并继承root-681受托执行语境。 |
| 85 | `civil-procedure-law-2017-a229-p0-root-684` | corrected | high | duty / 受委托人民法院 / 将执行情况函告委托人民法院 / execution | 第229条三十日未执行完毕的函告义务主体是受委托法院；原条件末尾“也”为残片，应补足收到委托函件起算点，时间与条件分别保留。 |
| 86 | `civil-procedure-law-2017-a229-p1-root-685` | corrected | high | permission / 委托人民法院 / 请求受委托人民法院的上级人民法院指令受委托人民法院执行 / execution | 第229条第二款请求主体是委托人民法院，不是受委托法院；条件删除主体残留并保留十五日不执行触发点，动作正确，继承root-680。 |
| 87 | `civil-procedure-law-2017-a230-p0-root-686` | corrected | high | duty / 执行员 / 将协议内容记入笔录 / execution | 第230条首句记入笔录的义务主体是执行员，不是当事人；动作只取记入笔录，当事人签名/盖章放入consequence，条件保留执行中自行和解。 |
| 88 | `civil-procedure-law-2017-a230-p1-root-687` | corrected | high | permission / 人民法院 / 恢复对原生效法律文书的执行 / execution | 第230条第二款法院恢复执行权限正确；动作去除“根据当事人的申请”，把申请单列为条件，并保留欺诈/胁迫和解与不履行和解的择一触发。 |
| 89 | `civil-procedure-law-2017-a231-p0-root-688` | corrected | high | permission / 人民法院 / 决定暂缓执行及暂缓执行的期限 / execution | 第231条首句主体、动作和权限正确；条件应删除末尾法院主体，并分别保留执行中、提供担保、申请执行人同意三项累积要件。 |
| 90 | `civil-procedure-law-2017-a231-p0-root-689` | corrected | high | right / 人民法院 / 执行被执行人的担保财产或者担保人的财产 / execution | 第231条次句权利主体和动作正确；条件删除主体残留，“逾期仍不履行”单列time_scope，并继承root-688的担保暂缓执行语境。 |
| 91 | `civil-procedure-law-2017-a232-p0-root-690` | corrected | high | effect / 未标明 / 以遗产偿还债务 / execution | 第232条首句是债务人死亡后以遗产偿债的法律效果，不是公民继续实施行为；原文未明示承担主体，actor保留未标明，动作与效果分离，条件只保留死亡。 |
| 92 | `civil-procedure-law-2017-a232-p0-root-691` | corrected | high | duty / 权利义务承受人 / 履行义务 / execution | 第232条次句履行义务主体是权利义务承受人，不是终止的法人；动作只保留履行义务，条件保留法人或其他组织终止。 |
| 93 | `civil-procedure-law-2017-a233-p0-root-692` | corrected | high | duty / 人民法院 / 作出裁定，责令取得财产的人返还已被执行的财产 / decision | 第233条首句法院返还裁定义务正确；动作补足返还对象为已被执行的财产，条件拆分执行完毕、文书错误、被撤销及财产已执行四项，decision阶段保留。 |
| 94 | `civil-procedure-law-2017-a233-p0-root-693` | corrected | high | duty / 人民法院 / 强制执行 / execution | 第233条末句是拒不返还时法院强制执行的后果，不是other；条件只保留拒不返还，动作简化为强制执行并继承root-692返还裁定语境。 |
| 95 | `civil-procedure-law-2017-a234-p0-root-694` | corrected | high | procedure / 人民法院 / 适用本编规定执行人民法院制作的调解书 / execution | 第234条是调解书执行准用本编的程序规范；原动作残留条号并重复整句，actor取执行机关人民法院，条件只保留法院制作调解书，stage=execution。 |
| 96 | `civil-procedure-law-2017-a235-p0-root-695` | confirmed_correct | high | 维持原实例 | 第235条：人民检察院有权对民事执行活动实行法律监督，right、人民检察院、动作、execution阶段、无条件及无继承均正确。 |
| 97 | `civil-procedure-law-2017-a236-p0-root-696` | corrected | high | duty / 当事人 / 履行发生法律效力的民事判决、裁定 / execution | 第236条首句义务主体正确，但动作仅“履行”过泛，应补足生效民事判决、裁定对象；stage由decision改为execution以反映裁判执行。 |
| 98 | `civil-procedure-law-2017-a236-p0-root-697` | corrected | high | permission / 对方当事人 / 向人民法院申请执行 / execution | 第236条第二句申请执行主体是对方当事人，不是泛称当事人；原动作末尾“也”为残片，应删除并继承root-696的生效裁判履行语境。 |
| 99 | `civil-procedure-law-2017-a236-p0-root-698` | corrected | high | permission / 审判员 / 移送执行员执行 / execution | 第236条“由审判员移送执行员执行”的权限主体是审判员，不是人民法院；与root-697申请执行是不同替代方式，保留拆分，条件删除对方当事人残留并继承root-696。 |
| 100 | `civil-procedure-law-2017-a236-p1-root-699` | corrected | high | duty / 当事人 / 履行调解书和其他应当由人民法院执行的法律文书 / execution | 第236条第二款义务主体是当事人，不是人民法院；原动作截成“由人民法院执行的法律文书当事人”，应恢复履行动作及完整对象，条件删除上一款“一方拒绝履行”污染并继承root-696。 |

## 八、校验结论

- 覆盖：输入100条、输出100条，`norm_id` 一一对应且无重复；verdict分布为 confirmed_correct=6、corrected=92、rejected=2、needs_legal_review=0。
- 字段：92条corrected均含完整 `corrected_template` 与 `corrected_applicability`；6条confirmed和2条rejected的修正模板、适用性、引文均为null。所有corrected的模板ID在92条内唯一。
- 引文：100/100原引文与normalized条文及inventory span一致，quote SHA-256全部通过；`corrected_quote`均为null。
- 继承：所有修正后的继承目标均存在于inventory；不存在自引用。root-647的自引用已通过拒绝消除。
- 区域与表格：100/100为main、空table；本法inventory无skipped_fragments。
- 只读约束：未写入 inventory、黄金集、源码、normalized 或 Lean 文件。
