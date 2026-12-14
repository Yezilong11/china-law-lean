# norm-c044 法律规范逐条复核

## 一、范围、依据与口径

- 复核对象：[norm-c044.jsonl](<reviews/round2/norm-review/slices-compact/norm-c044.jsonl>) 全部 **100** 个实例，均为《中华人民共和国民事诉讼法》（`civil-procedure-law-2017`）第74—108条，实例尾号 200—299。
- 原文核对：[civil-procedure-law-2017.json](<data/normalized/civil-procedure-law-2017.json>) 第74—108条；并逐条核对 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的模板、span、applicability、继承链与 table 字段。100/100 原引文均为对应条文连续子串，quote SHA-256 与 inventory 一致。
- 交叉读取：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖本片，但本片重复出现其揭示的同类问题：主体错绑、条件丢失、动作残片、把对象当主体、把法律效果泛化为 other/procedure。
- 本片 100/100 为 `region=main`、`table={}`；inventory 中本法 `skipped_fragments` 为0，不涉及附件/附表恢复。
- 官方文本来源：[国家法律法规数据库《中华人民共和国民事诉讼法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf856910a05>)。本轮只写本报告及同名 JSONL，未修改 inventory、黄金集、源码、normalized 或 Lean 文件。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；列表分项继承主干模态，纯条件残片不独立成规范，法律效果不冒充程序动作。

## 二、统计

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 99 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high=91，medium=9，low=0。
本片没有 `confirmed_correct`，因为每个保留实例至少在 modality、actor_role、action_key、stage、conditions、exceptions、time_scope、consequence 或 inherited_from 中有一项需要修正；**并非引文错误**。原引文 100/100 准确，故所有 `corrected_quote` 均为 `null`。

修正字段分布（仅统计 99 个 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 29 | other/procedure/definition 泛化，效果、权利、义务、责任或列表权限误判 |
| actor_role | 53 | 明确主体遗漏、对象/机构/法规文本错绑、复合主体截断 |
| action_key | 79 | 条号序号残留、连接词截断、条件或主体混入动作、对象缺失 |
| stage | 45 | 证据调查、送达、裁判、执行、复议与一般阶段错配 |
| conditions | 97 | 整句重复、主体混入、“下列”占位、跨句污染、累积或或然要件丢失 |
| exceptions | 1 | 但书未结构化或仅存“除外”残片 |
| time_scope | 16 | 期限、起算点、立即/及时等时间维度遗漏或误写 |
| inherited_from | 38 | 自引用、错误串联、列表分项未继承主干、平行分支误继承 |
| consequence | 9 | 法律效果或责任后果未与动作/触发条件分离 |
| priority | 1 | 主规则误标 exception |

修正后模态分布：definition=3、duty=35、effect=8、liability=2、permission=33、procedure=13、prohibition=4、right=1。
修正后阶段分布：decision=17、execution=6、general=27、investigation=21、pre_decision=2、review=1、service=25。

## 三、主要系统性问题

1. **法律效果与程序动作混同**：第74、75条次句、第82条期间规则、第92条视为送达、第97条签收生效、第102条保全范围、第108条复议不停止执行等，原 other/procedure/definition 泛化已改为 effect 或 definition。
2. **主体错绑或遗漏**：第74条法院垫付、第76条法院委托、第77—78条鉴定人、第80条勘验人、第81条利害关系人、第84—90条送达人及签收人、第91条转交机关、第98条分项、第101条申请人、第105/107条赔偿责任等均已纠正。
3. **动作残片与条件污染**：第81条“人民法院也”、第94条“也”、第100条“或者”后截断、第98/106/107条“下列”占位、多款条件错误承袭上一句等已清理。
4. **阶段错配**：证据申请、鉴定、勘验和证据保全归 investigation；送达、通知、署名送达归 service；裁定、判决归 decision；保全实施、解除、执行归 execution；复议归 review；诉前保全许可暂归 pre_decision。
5. **例外与继承**：第87条判决书、裁定书、调解书但书完整进入 exceptions，主规则 priority 复原；清除第77、96条自引用，纠正第92条错误继承root-250、第96条内容禁止错误继承强迫禁止，并为第85、98、106、107条分项补建主干继承。

## 四、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 保留拆分 | root-209/210 | 第77条了解材料权与必要时询问权是独立规范，均保留，不相互继承条件。 |
| 保留拆分 | root-220/221 | 第81条当事人申请与法院主动保全是并列权限，分别成例。 |
| 保留拆分 | root-239/240 | 第86条两种留置方式是替代方案，root-240不继承root-239的步骤。 |
| 保留拆分 | root-253/254 | 第94条审判员一人主持与合议庭主持是并列许可；root-254的“尽可能就地”义务后续宜另拆。 |
| 保留拆分 | root-258/259/260 | 第96条自愿义务、禁止强迫、协议内容不得违法是三个独立规范。 |
| 保留拆分 | root-272/273 | 第100条法院权力拆为财产保全与责令作为（root-272）、禁止作为（root-273）两个不重叠分支；root-273改为permission。 |
| 拒绝重复碎片 | root-229 | 第83条同一引文已由root-230完整表示为顺延申请许可；root-229是无禁止内容的条件残片，拒绝。 |
| 列表分项保留并继承 | root-266—269、root-290—292、root-294—295 | 均为条首权限/义务的适用条件，不另造other规范；分别继承root-265、root-289、root-293。 |
| 建议后续拆分 | root-216、root-228、root-231、root-254、root-263 | 分别涉及出示证件/邀请、在途时间/交邮、回证/签收、主持许可/就地义务、署名用印/送达；受一行一条结果限制，本轮以完整复合字段保留，不丢规范内容。 |

## 五、已拒绝清单

| norm_id | 原文 | 理由 |
|---|---|---|
| `civil-procedure-law-2017-a83-p0-root-229` | 第八十三条　当事人因不可抗拒的事由或者其他正当理由耽误期限的，在障碍消除后的十日内，可以申请顺延期限，是否准许，由人民法院决定。 | 第83条同一引文已由root-230完整抽取为“障碍消除后十日内可以申请顺延期限”；root-229只是条件残片且无禁止规范内容，属于重复碎片，拒绝独立成例。 |

## 六、逐条结果

| # | norm_id | 判定 | 置信度 | 证据/修正要点 |
|---:|---|---|---|---|
| 1 | `civil-procedure-law-2017-a74-p0-root-200` | corrected | high | 第74条首句是诉讼费用和误工损失承担的法律效果，不是other；主体为败诉一方当事人，动作去掉条号和整句重复，条件只保留费用及误工损失，stage由execution改为general。 |
| 2 | `civil-procedure-law-2017-a74-p0-root-201` | corrected | high | 第74条第二句“由该当事人先行垫付”是程序性义务，不是other；条件不应重复整句，阶段改为general，并继承root-200的必要费用和误工损失范围。 |
| 3 | `civil-procedure-law-2017-a74-p0-root-202` | corrected | high | 第74条第三句的垫付主体是人民法院，不是当事人；“没有申请”与“人民法院通知作证”两个触发事实应分开，阶段general，并继承root-200的费用范围。 |
| 4 | `civil-procedure-law-2017-a75-p0-root-203` | corrected | high | 第75条首句主体和义务正确，但stage=pre_decision把证据审查误作决定前程序；应为investigation，条件删除主体重复，动作补足审查对象。 |
| 5 | `civil-procedure-law-2017-a75-p1-root-204` | corrected | high | 第75条次句是当事人拒绝陈述不影响法院认定事实的法律效果，不是other；动作保留“不影响”的效果语义，主体应为人民法院，条件只保留拒绝陈述，阶段为证据审查。 |
| 6 | `civil-procedure-law-2017-a76-p0-root-205` | corrected | high | 第76条首句许可主体和动作正确，但stage=general过泛；鉴定申请属证据调查阶段，且“查明事实的专门性问题”应入条件。 |
| 7 | `civil-procedure-law-2017-a76-p0-root-206` | corrected | high | 第76条第二句“由双方当事人协商确定”是程序义务，不是other；条件只保留申请鉴定，动作去掉整句重复。 |
| 8 | `civil-procedure-law-2017-a76-p0-root-207` | corrected | high | 第76条第三句主体是人民法院，协商不成是触发条件；指定对象“具备资格的鉴定人”承接root-206，故继承该实例而非把整句塞入条件。 |
| 9 | `civil-procedure-law-2017-a76-p1-root-208` | corrected | high | 第76条第二款义务主体是人民法院，不是当事人；未申请鉴定与法院认为需要鉴定两项条件应分别保留，阶段为证据调查。 |
| 10 | `civil-procedure-law-2017-a77-p0-root-209` | corrected | high | 第77条首句主体明示为鉴定人，原未标明不当；“有权”对应right，动作末尾“必要时”属于下一权限，原自引用应清除。 |
| 11 | `civil-procedure-law-2017-a77-p0-root-210` | corrected | high | 第77条同句“必要时可以询问”是鉴定人的独立许可，不是root-209的继承条件；补主体和必要条件，阶段为证据调查。 |
| 12 | `civil-procedure-law-2017-a77-p1-root-211` | corrected | high | 第77条第二款义务主体明示为鉴定人，原未标明不当；错误继承root-210应清除，复合动作完整保留，阶段为证据调查。 |
| 13 | `civil-procedure-law-2017-a78-p0-root-212` | corrected | high | 第78条首句义务主体是鉴定人，不是当事人；异议与法院认为必要是或然触发条件，应在一个条件中保留“或者”，阶段为证据调查。 |
| 14 | `civil-procedure-law-2017-a78-p0-root-213` | corrected | high | 第78条第二句禁止主体是人民法院，动作应明确“将鉴定意见作为根据”；通知和拒不出庭分别入条件，stage=service不符证据排除场景。 |
| 15 | `civil-procedure-law-2017-a78-p0-root-214` | corrected | high | 第78条末句返还请求权以鉴定人经通知拒不出庭为前提，原仅列缴费主体遗漏触发条件；继承root-213的排除语境，阶段为证据调查。 |
| 16 | `civil-procedure-law-2017-a79-p0-root-215` | corrected | high | 第79条许可主体和动作基本正确，但stage=service把出庭提出意见误作送达服务；应为证据调查，并补事项范围条件。 |
| 17 | `civil-procedure-law-2017-a80-p0-root-216` | corrected | high | 第80条首句义务主体明示为勘验人，原未标明不当；勘验物证或现场是适用条件，复合义务暂保留一行，工程上宜拆为出示证件与邀请参加两项。 |
| 18 | `civil-procedure-law-2017-a80-p0-root-217` | corrected | high | 第80条第二句主体应为当事人或者当事人的成年家属，不能截成“当事人或者当事人”；动作只取“到场”，不到场不影响勘验的效果放入consequence，并继承勘验语境。 |
| 19 | `civil-procedure-law-2017-a80-p1-root-218` | corrected | high | 第80条第二款“有义务”表明duty，不是other；主体应保留单位和个人，条件只保留法院通知，动作去掉整句重复。 |
| 20 | `civil-procedure-law-2017-a80-p2-root-219` | corrected | high | 第80条第三款义务主体是勘验人，不是个人；原条件错误承袭上一款的保护现场通知，应改为进行勘验并继承root-216的勘验语境。 |
| 21 | `civil-procedure-law-2017-a81-p0-root-220` | corrected | high | 第81条首句当事人申请权限被截成“人民法院也”，应删除后半残片；灭失或难以取得到条件，诉讼过程中入time_scope，阶段为证据保全调查。 |
| 22 | `civil-procedure-law-2017-a81-p0-root-221` | corrected | high | 第81条同句法院主动保全是独立权限，原条件末尾“当事人”不是条件；应保留证据可能灭失或以后难以取得，阶段为证据保全调查。 |
| 23 | `civil-procedure-law-2017-a81-p1-root-222` | corrected | high | 第81条第二款许可主体是利害关系人，不是人民法院；情况紧急与证据风险两项条件应分开，诉前或仲裁前写入time_scope。 |
| 24 | `civil-procedure-law-2017-a81-p2-root-223` | corrected | high | 第81条第三款是转致程序，不是整句条件；动作只保留参照适用，条件限定为证据保全的其他程序。 |
| 25 | `civil-procedure-law-2017-a82-p0-root-224` | corrected | high | 第82条首句是期间的定义，定义主体不是人民法院；动作去掉条号，定义全文不应重复写入conditions。 |
| 26 | `civil-procedure-law-2017-a82-p1-root-225` | corrected | high | 第82条第二款首句是期间计算口径，宜归definition而非other；主体未标明，清空重复整句的条件。 |
| 27 | `civil-procedure-law-2017-a82-p1-root-226` | corrected | high | 第82条第二款次句是期间起算规则，宜归definition；主体不是人民法院，条件不应重复整句。 |
| 28 | `civil-procedure-law-2017-a82-p2-root-227` | corrected | high | 第82条第三款是节假日顺延的效果，不是other；条件只保留最后一日为节假日，原time_scope“一日”不是期限，应清空。 |
| 29 | `civil-procedure-law-2017-a82-p3-root-228` | corrected | medium | 第82条第四款不是definition，而是在途时间排除与期满前交邮视为不过期的复合效果；一行暂保留两项规则，条件对应次句，后续应拆成两条。 |
| 30 | `civil-procedure-law-2017-a83-p0-root-229` | rejected | high | 第83条同一引文已由root-230完整抽取为“障碍消除后十日内可以申请顺延期限”；root-229只是条件残片且无禁止规范内容，属于重复碎片，拒绝独立成例。 |
| 31 | `civil-procedure-law-2017-a83-p0-root-230` | corrected | high | 第83条许可主体和动作正确，但原动作吞入法院决定且条件为空；应只保留申请顺延期限，补不可抗拒或正当理由条件及十日期限，法院决定部分后续可另拆。 |
| 32 | `civil-procedure-law-2017-a84-p0-root-231` | corrected | medium | 第84条首句包含送达人使用回证与受送达人签收两项义务，原未标明不当；单行以复合主体和动作完整保留，条件限定送达诉讼文书，后续宜拆两项。 |
| 33 | `civil-procedure-law-2017-a84-p1-root-232` | corrected | high | 第84条次款程序主体未明示，原未标明可保留；条件不应重复整个日期规则，继承root-231的送达回证语境。 |
| 34 | `civil-procedure-law-2017-a85-p0-root-233` | corrected | high | 第85条首句义务主体是送达人，原未标明不当；直接送交动作正确，补送达诉讼文书条件。 |
| 35 | `civil-procedure-law-2017-a85-p0-root-234` | corrected | high | 第85条第二句是直接送达的替代程序，主体应为送达人；公民身份与本人不在两项条件应分开，并继承root-233。 |
| 36 | `civil-procedure-law-2017-a85-p0-root-235` | corrected | high | 第85条第三句“应当由……签收”的义务主体是列名签收人，不是组织；动作补签收诉讼文书，继承直接送达语境。 |
| 37 | `civil-procedure-law-2017-a85-p0-root-236` | corrected | high | 第85条第四句许可主体是送达人，不是组织；条件保留有诉讼代理人，动作明确送交代理人签收，继承root-233。 |
| 38 | `civil-procedure-law-2017-a85-p0-root-237` | corrected | high | 第85条第五句是代收送达程序，主体为送达人；条件只保留已指定代收人，动作去掉整句重复并继承root-233。 |
| 39 | `civil-procedure-law-2017-a85-p1-root-238` | corrected | high | 第85条次款是代收签收日期规则，主体未明示；动作用“签收人”概括四类代收人，条件完整保留具体范围，避免把“代收人”窄化为仅指定代收人，并继承直接送达语境。 |
| 40 | `civil-procedure-law-2017-a86-p0-root-239` | corrected | high | 第86条首句是留置送达的许可程序，主体为送达人；原条件末尾混入主体，动作应完整保留邀请、说明、记明、签名和留置步骤。 |
| 41 | `civil-procedure-law-2017-a86-p0-root-240` | corrected | high | 第86条次句是与root-239并列的替代留置方式，不是其继承步骤；主体为送达人，拒绝接收为条件，视为送达效果放入consequence。 |
| 42 | `civil-procedure-law-2017-a87-p0-root-241` | corrected | high | 第87条首句主体和许可正确，但动作吞入但书、例外仅存“除外”且主规则误标priority=exception；应把三类文书放入exceptions，主规则priority留空。 |
| 43 | `civil-procedure-law-2017-a87-p1-root-242` | corrected | high | 第87条次款条件不应重复整个日期规则；动作明确到达特定系统的日期，继承root-241的电子送达权限及例外。 |
| 44 | `civil-procedure-law-2017-a88-p0-root-243` | corrected | high | 第88条首句许可主体是人民法院，原未标明不当；直接送达困难是触发条件，动作保留委托代为送达或邮寄送达两种方式。 |
| 45 | `civil-procedure-law-2017-a88-p0-root-244` | corrected | high | 第88条次句是邮寄送达日期规则，条件只保留邮寄送达，继承root-243，动作去掉整句重复。 |
| 46 | `civil-procedure-law-2017-a89-p0-root-245` | corrected | high | 第89条是军人转交程序，主体应为人民法院；动作去掉条号并补转交对象，条件保留受送达人为军人。 |
| 47 | `civil-procedure-law-2017-a90-p0-root-246` | corrected | high | 第90条首句是监禁人员转交程序，主体为人民法院；动作去掉条号并补诉讼文书，条件只保留被监禁。 |
| 48 | `civil-procedure-law-2017-a90-p1-root-247` | corrected | high | 第90条次句主体是人民法院，不是强制性教育机构；机构是转交渠道，条件保留被采取强制性教育措施。 |
| 49 | `civil-procedure-law-2017-a91-p0-root-248` | corrected | high | 第91条义务主体是代为转交的机关、单位，不是未标明；动作只取立即交付签收，签收日期为送达日期的效果放入consequence，立即写入time_scope。 |
| 50 | `civil-procedure-law-2017-a92-p0-root-249` | corrected | high | 第92条首句是公告送达程序，主体为人民法院；下落不明与其他方式无法送达是或然条件，动作去掉条号和整句重复。 |
| 51 | `civil-procedure-law-2017-a92-p0-root-250` | corrected | high | 第92条次句是公告期满视为送达的效果，不是procedure；六十日及起算点写入time_scope，继承root-249的公告送达语境。 |
| 52 | `civil-procedure-law-2017-a92-p1-root-251` | corrected | high | 第92条第二款义务主体是人民法院；原条件错误承袭六十日视为送达，应改为公告送达，并继承root-249而非root-250。 |
| 53 | `civil-procedure-law-2017-a93-p0-root-252` | corrected | medium | 第93条是法院调解的程序性要求，主体明确；原other过泛，动作只保留进行调解，自愿、事实清楚及审理民事案件分别入条件。模态按调解章上下文暂归duty。 |
| 54 | `civil-procedure-law-2017-a94-p0-root-253` | corrected | high | 第94条首句第一分句许可主体和动作正确，但动作被截成“也”；应只保留由审判员一人主持，并补法院进行调解条件。 |
| 55 | `civil-procedure-law-2017-a94-p0-root-254` | corrected | medium | 第94条同句第二分句是与root-253并列的主持方式许可，不应截断；“尽可能就地”是尽力义务，单行暂复合保留，后续宜拆为许可与义务。 |
| 56 | `civil-procedure-law-2017-a94-p1-root-255` | corrected | high | 第94条第二款许可主体、动作和通知阶段正确；补人民法院进行调解的适用条件。 |
| 57 | `civil-procedure-law-2017-a95-p0-root-256` | corrected | high | 第95条首句许可主体和动作正确；补法院进行调解条件，阶段保持general。 |
| 58 | `civil-procedure-law-2017-a95-p0-root-257` | corrected | high | 第95条次句义务主体是被邀请的单位和个人，不是泛称个人；条件保留受邀事实，并继承root-256的邀请权限语境。 |
| 59 | `civil-procedure-law-2017-a96-p0-root-258` | corrected | high | 第96条首句“必须双方自愿”的义务主体是调解双方当事人，原未标明不当；动作改为自愿达成协议，原自引用应清除。 |
| 60 | `civil-procedure-law-2017-a96-p0-root-259` | corrected | medium | 第96条同句“不得强迫”是独立禁止规范，主体按调解参与者及法院理解，原未标明过泛；条件承接调解达成协议，原自引用清除。 |
| 61 | `civil-procedure-law-2017-a96-p0-root-260` | corrected | high | 第96条次句禁止主体是协议双方，不是未标明；动作明确使协议内容违法，条件只保留达成协议，并继承root-258而非禁止强迫的root-259。 |
| 62 | `civil-procedure-law-2017-a97-p0-root-261` | corrected | high | 第97条首句义务主体和动作正确，但遗漏调解达成协议条件；补条件后阶段保持一般调解程序。 |
| 63 | `civil-procedure-law-2017-a97-p0-root-262` | corrected | high | 第97条第二句义务主体是人民法院，原review阶段不当；写明内容属调解书制作，条件为制作调解书并继承root-261。 |
| 64 | `civil-procedure-law-2017-a97-p1-root-263` | corrected | medium | 第97条第二款是署名、用印和送达的复合程序，主体不能只写人员；条件限定制作调解书，阶段service，继承root-261，后续宜拆为制作完成与送达两段。 |
| 65 | `civil-procedure-law-2017-a97-p2-root-264` | corrected | high | 第97条第三款是签收导致调解书生效的法律效果，不是other；主体为双方当事人，签收条件与时间范围分列，继承root-263的送达语境。 |
| 66 | `civil-procedure-law-2017-a98-p0-root-265` | corrected | high | 第98条主干许可正确，但“下列”不是实质条件；动作只保留不制作调解书，调解达成协议及四类案件范围入条件，具体案件类型由分项继承本实例。 |
| 67 | `civil-procedure-law-2017-a98-p1-一-266` | corrected | high | 第98条第（一）项是“可以不制作调解书”的适用案件，不是other；继承主干权限并补调解和好离婚案件条件，阶段保持general。 |
| 68 | `civil-procedure-law-2017-a98-p2-二-267` | corrected | high | 第98条第（二）项应继承条首不制作调解书的许可，不能作为孤立other；条件限定调解维持收养关系。 |
| 69 | `civil-procedure-law-2017-a98-p3-三-268` | corrected | high | 第98条第（三）项是许可适用情形，不是execution阶段的other；继承root-265并补能够即时履行条件。 |
| 70 | `civil-procedure-law-2017-a98-p4-四-269` | corrected | high | 第98条第（四）项是兜底适用情形，不是execution阶段的other；继承root-265并保留其他不需要制作调解书的案件条件。 |
| 71 | `civil-procedure-law-2017-a98-p5-root-270` | corrected | high | 第98条末款义务主体是人民法院，原execution不当；动作只取记入笔录，签名或盖章后生效的效果放入consequence，并继承不制作调解书的主干。 |
| 72 | `civil-procedure-law-2017-a99-p0-root-271` | corrected | high | 第99条义务主体和动作正确；条件删除末尾主体并保留两项或然触发，阶段decision，及时写入time_scope。 |
| 73 | `civil-procedure-law-2017-a100-p0-root-272` | corrected | high | 第100条首句许可主体正确，原动作在“或者”后截断；本实例保留财产保全与责令作为两个分支，禁止作为由root-273独立承载，并拆分案件风险与申请条件。 |
| 74 | `civil-procedure-law-2017-a100-p0-root-273` | corrected | high | 第100条同句禁止作为是法院可裁定的权力分支，不是法院自身负禁止义务；原prohibition与主体不匹配，改为permission并保留相同条件。 |
| 75 | `civil-procedure-law-2017-a100-p0-root-274` | corrected | high | 第100条第二句是法院依职权的保全许可；原条件截断且遗漏首款案件风险语境，应补案件范围、无申请和必要时三项。 |
| 76 | `civil-procedure-law-2017-a100-p1-root-275` | corrected | high | 第100条第二款许可主体和动作正确，但原条件错误承袭“当事人没有提出申请”；应改为法院采取保全措施，驳回效果放入consequence。 |
| 77 | `civil-procedure-law-2017-a100-p2-root-276` | corrected | high | 第100条第三款首句义务主体和动作正确；接受申请与情况紧急两项条件分列，四十八小时起算点补入time_scope。 |
| 78 | `civil-procedure-law-2017-a100-p2-root-277` | corrected | high | 第100条第三款次句是保全裁定的执行义务，不是decision阶段的一般动作；条件保留裁定采取保全，立即写入time_scope。 |
| 79 | `civil-procedure-law-2017-a101-p0-root-278` | corrected | medium | 第101条首句许可主体是利害关系人，不是未标明；情况紧急与难以弥补损害两项条件应保留，诉前或仲裁前入time_scope，阶段按裁判前保全暂归pre_decision。 |
| 80 | `civil-procedure-law-2017-a101-p0-root-279` | corrected | high | 第101条首句次分句义务主体是申请人，不是未标明；条件限定诉前保全申请，驳回效果放入consequence，并继承root-278。 |
| 81 | `civil-procedure-law-2017-a101-p1-root-280` | corrected | high | 第101条第二款首句义务正确；接受申请与情况紧急两项条件分列，四十八小时起算点补入time_scope。 |
| 82 | `civil-procedure-law-2017-a101-p1-root-281` | corrected | high | 第101条第二款次句是裁定后的执行义务，stage=decision不当；改为execution，立即入time_scope并继承root-280。 |
| 83 | `civil-procedure-law-2017-a101-p2-root-282` | corrected | high | 第101条第三款义务主体正确；原stage=review不当，解除保全属执行阶段，三十日及不起诉或不仲裁的触发条件须完整保留，并继承诉前保全语境。 |
| 84 | `civil-procedure-law-2017-a102-p0-root-283` | corrected | medium | 第102条是保全范围的法律限制，不是other；主体按保全裁定机关补为人民法院，动作去掉条号，阶段暂归decision。 |
| 85 | `civil-procedure-law-2017-a103-p0-root-284` | corrected | high | 第103条首句是财产保全方法程序，主体是人民法院，不是法律；动作去掉条号并补保全财产，阶段为执行。 |
| 86 | `civil-procedure-law-2017-a103-p0-root-285` | corrected | high | 第103条第二句义务主体、动作和通知阶段正确；补保全财产后条件并继承root-284，立即写入time_scope。 |
| 87 | `civil-procedure-law-2017-a103-p1-root-286` | corrected | high | 第103条第三款禁止主体是人民法院，动作应明确重复查封冻结的对象，阶段应为执行而非service。 |
| 88 | `civil-procedure-law-2017-a104-p0-root-287` | corrected | high | 第104条义务主体和动作正确；财产纠纷案件与被申请人提供担保是累积条件，原条件末尾混入主体，应拆分。 |
| 89 | `civil-procedure-law-2017-a105-p0-root-288` | corrected | high | 第105条是错误申请保全的赔偿责任，不是duty；主体为申请人，条件只保留申请有错误，赔偿后果放入consequence。 |
| 90 | `civil-procedure-law-2017-a106-p0-root-289` | corrected | high | 第106条主干许可正确，但“下列”不是实质条件；应保留案件范围与当事人申请，具体三类案件由分项继承。 |
| 91 | `civil-procedure-law-2017-a106-p1-一-290` | corrected | high | 第106条第（一）项是先予执行权限的适用案件，不是other；继承root-289并补费用追索范围，阶段为decision。 |
| 92 | `civil-procedure-law-2017-a106-p2-二-291` | corrected | high | 第106条第（二）项应继承条首先予执行许可，不能作为孤立other；条件限定追索劳动报酬。 |
| 93 | `civil-procedure-law-2017-a106-p3-三-292` | corrected | high | 第106条第（三）项是紧急先予执行的适用情形，不是execution阶段的other；继承root-289并保留情况紧急条件。 |
| 94 | `civil-procedure-law-2017-a107-p0-root-293` | corrected | high | 第107条主干要求法院裁定先予执行时符合累积条件，并非只要条件成立就义务裁定；动作改为使裁定符合法定条件，三项条件完整列入，分项继续继承本实例。 |
| 95 | `civil-procedure-law-2017-a107-p1-一-294` | corrected | high | 第107条第（一）项包含两项累积要件，不是other；继承主干“使裁定符合法定条件”的义务并保留两项条件，不表述为法院必须裁定先予执行。 |
| 96 | `civil-procedure-law-2017-a107-p2-二-295` | corrected | high | 第107条第（二）项是裁定先予执行的义务条件，不是execution阶段的other；条件补为被申请人有履行能力，继承root-293的法定条件义务。 |
| 97 | `civil-procedure-law-2017-a107-p3-root-296` | corrected | high | 第107条第三款首句许可主体和动作正确，但“下列”不是条件；应改为裁定先予执行，驳回效果放入consequence并继承root-293。 |
| 98 | `civil-procedure-law-2017-a107-p3-root-297` | corrected | medium | 第107条末句是申请人败诉后的赔偿责任，不是人民法院的duty；主体改为申请人，条件保留败诉，赔偿后果放入consequence，阶段暂归general。 |
| 99 | `civil-procedure-law-2017-a108-p0-root-298` | corrected | high | 第108条首句许可主体和动作正确，但stage=decision不符复议救济；应为review，条件删除主体重复并保留不服裁定。 |
| 100 | `civil-procedure-law-2017-a108-p0-root-299` | corrected | high | 第108条次句是复议期间不停止执行的法律效果，不是other；主体按执行机关补为人民法院，阶段为execution并继承root-298的复议语境。 |

## 七、校验

- 输出 JSONL 共100行，norm_id 与输入切片一一对应，无遗漏、无新增。
- 99个corrected行均含完整corrected_template与corrected_applicability；唯一rejected行的修正字段为null。
- 所有corrected_inherited_from均无自引用，且不指向被拒实例root-229。
- 所有行均含official_url；corrected_quote均为null，因为原引文100/100准确。
- table字段无需修正：100/100为空且原文均属main区域。
