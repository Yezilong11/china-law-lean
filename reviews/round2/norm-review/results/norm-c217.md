# norm-c217 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c217.jsonl](<reviews/round2/norm-review/slices-compact/norm-c217.jsonl>) 全部 **100/100** 个实例，顺序与 norm_id 全部保留。
- 文档A：[normalized 文档](<data/normalized/external-audit-ff8080816f3cbb3c016f414169611f09.json>)《中国公民因私事往来香港地区或者澳门地区的暂行管理办法》第8—31条，64条；文档B：[normalized 文档](<data/normalized/external-audit-ff8080816f3cbb3c016f414212f61f1c.json>)《行政区划管理条例》第1—13条，36条。
- 语义基线：[inventory_v2.json](<data/semantic/inventory_v2.json>)（schema_version=3）。程序核对确认100/100 norm_id唯一命中，compact切片的模态、主体、动作、阶段、条件、例外、期间、继承和引文与inventory一致；100/100原quote与normalized条文逐字匹配。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告不直接覆盖本批文档；本片沿用其“主体不得由对象/规范来源替代、动作不得为条号/连接词残片、触发条件不得丢失、枚举条件不得独立升格、复合规范按主体和阶段拆分”的口径。
- 碎片与表格：两份文档在inventory中均无skipped_fragments，100条均为region=main、table={}；本片无需恢复附件/附表碎片，也无表格重建。
- 跨片衔接：第8条第（五）项已由相邻 [norm-c216.jsonl](<reviews/round2/norm-review/results/norm-c216.jsonl>) 并入a8-p0-root-15的conditions；本片据此拒绝该项独立实例。
- 官方文本来源：[中国公民因私事往来香港地区或者澳门地区的暂行管理办法](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f414169611f09>)；[行政区划管理条例](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f414212f61f1c>)。本轮以仓内官方来源快照为准。

## 二、统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 2 | 2% |
| corrected | 76 | 76% |
| rejected | 22 | 22% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high=92，medium=8，low=0。

修正后模态分布（仅corrected）：definition=1、duty=44、effect=3、liability=4、penalty=3、permission=5、power=1、procedure=12、purpose=1、right=2。

修正后阶段分布（仅corrected）：decision=10、execution=13、general=45、investigation=2、service=6。

## 三、核心裁决

1. **纯列举项拒绝并合并**：第8条第（五）项、第13条三项、第15条三项、第20条三项、行政区划条例第7条四项及第13条七项均无独立动作，共22条拒绝；择一事由/材料清单并入各自主干条件，主干引文扩展至全部列举项。
2. **主体错绑纠正**：发证、审批、备案的接收者/受益者不再充当义务主体；法律、政府驻地、宾馆机构、部门等对象或语境成分被清除；明确主体补全为内地公民、港澳同胞、持证人、驾驶人员、公安机关出入境管理部门、广东省公安厅、国务院民政部门等。
3. **动作残片与整句复述**：去除条号、项号及“下列”“变更时”“包括”等残片；定义、目的、条件不得整句自引用；第16条两款、第21条使用权、第22条延期/逐次申请、第23—24条报失/发证、第30条组织实施/解释、第11条拟订/批准均作引文收窄或拆分标注。
4. **模态与阶段**：处罚“可以”归penalty，刑事责任归liability，解释/组织实施归power，证件效力/施行日期归effect；申请和材料提交沿用同文档相邻切片口径归general，审批/不予批准/吊销归decision，发证/报失归service，罚没/拘留/备案归execution，边防查验归investigation。一般备案不混同于major-defects所指备案审查record_review。
5. **条件、期间与继承**：删除“下列”空条件和整句自引用；第10条五项不再沿兄弟项链式继承；第11条六十天、第17条24/72小时、第21条十年、第22条五年/二次/每次五年、第26—28条拘留期限等进入time_scope；仅保留真实 antecedent。
6. **quote与table**：原引文100/100准确；为拆分或合并而调整的引文均为对应normalized条文的精确连续子串。table metadata无需修正。

## 四、需工程修复清单

### P0：合并列举项并保留完整条件

- 第8条第（五）项 → a8-p0-root-15（norm-c216已合并）；第13条三项 → a13-p0-root-38；第15条三项 → a15-p0-root-47；第20条三项 → a20-p0-root-58。
- 行政区划条例第7条四项 → a7-p0-root-16；第13条七项 → a13-p0-root-29。拒绝行通过corrected_inherited_from指向合并主干。

### P0：必须新增的拆分实例

- 第21条root-63：另建“持证人保存回乡证”义务和“有效期十年”效果。
- 第22条root-67：另建往来港澳通行证“有效期五年”效果、“持证人保存、使用”义务、“经批准作一次往返签注”发证机关效果。
- 第23条root-70：另建公安机关调查/出具证明、出入境管理部门签发一次有效入出境通行证、港澳同胞凭证返回三个实例。
- 第24条root-72：另建调查属实后重新发给证件的发证机关程序。
- 第30条root-82：另建公安部“负责解释”power实例。
- 行政区划条例第11条root-25/root-26：分别另建国务院批准市/市辖区设立标准、省级政府批准镇/街道设立标准的decision实例。

### P1：字段级修复

- 主体：修正第12、13、14、15、17、19、20、23—25、29条及行政区划条例第1、3、4、8、10—13条的错绑或过泛主体。
- 动作：修正第9、10、12、13、15、16、17、21—32条及行政区划条例第1、2、4、6—13条的条号/项号/整句/残片。
- 条件与继承：清除第10条兄弟项串继、第13/15/20条列举链、第2条自引用；第12、20、21、23、25、27、28、29条及行政区划条例第8、11、12条按真实主干重建继承。
- 阶段与期间：申请general、审批decision、发证/报失service、处罚/备案execution、边防investigation；补齐六十天、24/72小时、十年、五年/延期二次、五日/十日以下、及时等期间。

## 五、需仲裁/建模口径确认

本轮没有needs_legal_review；以下8条为条文含义确定但schema承载方式建议统一的medium项。

| # | norm_id | 当前处理 | 仲裁点 |
|---:|---|---|---|
| 37 | `external-audit-ff8080816f3cbb3c016f414169611f09-a18-p0-root-56` | duty/general，保留申请—登记复合动作 | 是否拆为“事先申请”和“获准后办理常住户口”两实例。 |
| 44 | `external-audit-ff8080816f3cbb3c016f414169611f09-a21-p0-root-63` | permission/general，仅承载多次使用 | 同句保存义务与十年有效期必须另拆。 |
| 48 | `external-audit-ff8080816f3cbb3c016f414169611f09-a22-p0-root-67` | permission/general，仅承载延期 | 同句有效期、保存使用、逐次申请、签注效果必须另拆。 |
| 49 | `external-audit-ff8080816f3cbb3c016f414169611f09-a22-p0-root-68` | duty/general，仅承载逐次申请 | “经批准的作一次往返签注”应另建发证机关效果。 |
| 54 | `external-audit-ff8080816f3cbb3c016f414169611f09-a25-p0-root-73` | effect/decision，未标明主体 | 被动“应予吊销”按证件效果还是处罚义务，建议统一为effect。 |
| 63 | `external-audit-ff8080816f3cbb3c016f414169611f09-a30-p0-root-82` | power/general，仅承载组织实施 | “负责解释”必须另建power，不能与组织实施共键。 |
| 89 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a11-p0-root-25` | procedure/general，仅承载拟订 | “报国务院批准”必须另建国务院decision实例。 |
| 90 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a11-p1-root-26` | procedure/general，仅承载拟订 | “报省级政府批准”必须另建省级政府decision实例。 |

## 六、逐条覆盖索引

下表列出全部100条；完整修正模板、适用条件、继承、证据和官方链接见同目录 [norm-c217.jsonl](<reviews/round2/norm-review/results/norm-c217.jsonl>)。

| # | norm_id | 条 | verdict | confidence | 纠正后模态/主体/动作/阶段或拒绝去向 | 关键依据 |
|---:|---|---:|---|---:|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f414169611f09-a8-p5-五-20` | 8 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414169611f09-a8-p0-root-15 | 第8条第（五）项：“必须短期去”是“可以申请短期前往”资格的限定，不是独立义务；相邻norm-c216已把本项并入a8-p0-root-15的conditions，故拒绝独立实例。 |
| 2 | `external-audit-ff8080816f3cbb3c016f414169611f09-a9-p0-root-21` | 9 | corrected | high | duty / 内地公民 / 回答有关询问并履行下列手续 / general | 第9条：“须”设定回答询问和履行手续义务；主体应限定为内地公民，“下列”不是条件，申请手续属一般申请程序而非处罚执行。 |
| 3 | `external-audit-ff8080816f3cbb3c016f414169611f09-a9-p1-一-22` | 9 | corrected | high | duty / 内地公民 / 交验户口簿或者其他户籍证明 / general | 第9条第（一）项是交验户籍证明的独立手续义务；原other、项号前缀和“下列”条件均不妥，继承第9条引领句。 |
| 4 | `external-audit-ff8080816f3cbb3c016f414169611f09-a9-p2-二-23` | 9 | corrected | high | duty / 内地公民 / 填写申请表 / general | 第9条第（二）项是填写申请表义务；去项号，主体为内地公民，条件保留申请语境并继承引领句。 |
| 5 | `external-audit-ff8080816f3cbb3c016f414169611f09-a9-p3-三-24` | 9 | corrected | high | duty / 内地公民 / 提交所在工作单位对申请人前往香港、澳门的意见 / general | 第9条第（三）项是提交单位意见的申请手续；工作单位是意见来源，不是义务主体，原整句自引用条件应清除。 |
| 6 | `external-audit-ff8080816f3cbb3c016f414169611f09-a9-p4-四-25` | 9 | corrected | high | duty / 内地公民 / 提交与申请事由相应的证明 / general | 第9条第（四）项是提交相应证明的申请手续；原other和整句条件不妥，继承引领句。 |
| 7 | `external-audit-ff8080816f3cbb3c016f414169611f09-a10-p0-root-26` | 10 | corrected | high | definition / 未标明 / 第九条第四项所称的证明是指 / general | 第10条引领句是定义模态；action_key去除条号，定义全文不得重复作为conditions，主体未标明。 |
| 8 | `external-audit-ff8080816f3cbb3c016f414169611f09-a10-p1-一-27` | 10 | corrected | high | duty / 内地公民 / 提交合法婚姻证明以及配偶在香港、澳门有永久居住资格的证明 / general | 第10条第（一）项：夫妻团聚是适用事由，提交两类证明是义务；主体由第9条申请语境确定为内地公民，继承定义引领句而非把定义全文当条件。 |
| 9 | `external-audit-ff8080816f3cbb3c016f414169611f09-a10-p2-二-28` | 10 | corrected | high | duty / 内地公民 / 提交与香港、澳门亲属关系及其在香港、澳门有永久居住资格的证明 / general | 第10条第（二）项：义务主体为内地公民，条件为相应照料/投靠事由；原继承上一项会造成条件串项，应直接继承定义引领句。 |
| 10 | `external-audit-ff8080816f3cbb3c016f414169611f09-a10-p3-三-29` | 10 | corrected | high | duty / 内地公民 / 提交产业状况和合法继承权的证明 / general | 第10条第（三）项：原条件错承第（二）项；应改为继承或者处理产业，并继承定义引领句。 |
| 11 | `external-audit-ff8080816f3cbb3c016f414169611f09-a10-p4-四-30` | 10 | corrected | high | duty / 内地公民 / 提交亲属函件 / general | 第10条第（四）项首句：提交亲属函件是探望事由下的证明义务；主体为内地公民，继承定义引领句。 |
| 12 | `external-audit-ff8080816f3cbb3c016f414169611f09-a10-p4-四-31` | 10 | corrected | high | duty / 内地公民 / 尽可能提交与申请事由相关的说明或者证明 / general | 第10条第（四）项后句：“应尽可能”是尽力义务，不是other；时间急迫是条件，动作不应复述整句，继承同项首句。 |
| 13 | `external-audit-ff8080816f3cbb3c016f414169611f09-a10-p5-五-32` | 10 | corrected | high | duty / 内地公民 / 提交亲属到达香港、澳门日期的确切证明 / general | 第10条第（五）项：原继承时间急迫句错误；本项应直接继承定义引领句，条件为会见亲属事由。 |
| 14 | `external-audit-ff8080816f3cbb3c016f414169611f09-a11-p0-root-33` | 11 | corrected | high | duty / 公安机关出入境管理部门 / 作出批准或者不批准的决定并通知申请人 / decision | 第11条：主体是公安机关出入境管理部门，不是泛称公安机关；六十天必须进入time_scope，决定和通知均在decision阶段。 |
| 15 | `external-audit-ff8080816f3cbb3c016f414169611f09-a12-p0-root-34` | 12 | corrected | high | duty / 公安机关出入境管理部门 / 发给前往港澳通行证 / service | 第12条首句：“由公安机关出入境管理部门发给”配置发证职责，公民是受益人而非义务主体；发证属service阶段。 |
| 16 | `external-audit-ff8080816f3cbb3c016f414169611f09-a12-p0-root-35` | 12 | corrected | high | duty / 持证人 / 到所在地公安派出所注销户口并在规定的时间内前往香港、澳门 / execution | 第12条第二句：义务主体是持证人；注销户口和按期前往是批准后的执行义务，两个时间要求须保留，并继承发证句。 |
| 17 | `external-audit-ff8080816f3cbb3c016f414169611f09-a12-p1-root-36` | 12 | corrected | high | duty / 公安机关出入境管理部门 / 发给往来港澳通行证 / service | 第12条第二款首句：发证主体承同条上款为公安机关出入境管理部门，公民是受益人；原other和整句动作不妥。 |
| 18 | `external-audit-ff8080816f3cbb3c016f414169611f09-a12-p1-root-37` | 12 | corrected | high | duty / 持证人 / 在规定时间内前往并按期返回 / execution | 第12条第二款后句：主体为持证人，时间要求不得遗漏；这是短期前往后的执行义务，继承发证句。 |
| 19 | `external-audit-ff8080816f3cbb3c016f414169611f09-a13-p0-root-38` | 13 | corrected | high | procedure / 公安机关出入境管理部门 / 不予批准 / decision | 第13条：主干是不予批准的决定程序，批准机关由第11条同一申请语境确定为公安机关出入境管理部门；三项是择一事由，引文扩展至全部三项。 |
| 20 | `external-audit-ff8080816f3cbb3c016f414169611f09-a13-p1-一-39` | 13 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414169611f09-a13-p0-root-38 | 第13条第（一）项仅是不予批准的择一事由，没有独立动作；并入a13-p0-root-38，拒绝独立实例。 |
| 21 | `external-audit-ff8080816f3cbb3c016f414169611f09-a13-p2-二-40` | 13 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414169611f09-a13-p0-root-38 | 第13条第（二）项仅是不予批准的择一事由；并入a13-p0-root-38，不能把公民或办法条文当作独立规范主体。 |
| 22 | `external-audit-ff8080816f3cbb3c016f414169611f09-a13-p3-三-41` | 13 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414169611f09-a13-p0-root-38 | 第13条第（三）项描述欺骗事由，不是公安机关的独立动作；并入a13-p0-root-38，原actor=公安机关错把审批机关当作欺骗行为人。 |
| 23 | `external-audit-ff8080816f3cbb3c016f414169611f09-a14-p0-root-42` | 14 | corrected | high | duty / 港澳同胞 / 申请领取港澳同胞回乡证 / general | 第14条首句：申请义务主体是港澳同胞；原未标明不妥，申请程序沿用general。 |
| 24 | `external-audit-ff8080816f3cbb3c016f414169611f09-a14-p0-root-43` | 14 | corrected | high | duty / 广东省公安厅 / 签发港澳同胞回乡证 / service | 第14条第二句：签发主体明示为广东省公安厅；这是发证职责而非other，继承申请句。 |
| 25 | `external-audit-ff8080816f3cbb3c016f414169611f09-a14-p1-root-44` | 14 | corrected | high | duty / 港澳同胞 / 交验居住身份证明并填写申请表 / general | 第14条第三款：主体为申领人港澳同胞，两项手续合并表达完整；继承首句申请义务。 |
| 26 | `external-audit-ff8080816f3cbb3c016f414169611f09-a14-p2-root-45` | 14 | corrected | high | permission / 港澳同胞 / 申请领取入出境通行证 / general | 第14条第四款首句：“可”是申请权限，不是other；主体为不经常来内地的港澳同胞，条件不应复述整句。 |
| 27 | `external-audit-ff8080816f3cbb3c016f414169611f09-a14-p2-root-46` | 14 | corrected | high | procedure / 港澳同胞 / 按照申领港澳同胞回乡证的办法申领入出境通行证 / general | 第14条第四款后句是参引性程序规则：申请权限承前句，申领办法承第三款；不应标other或只继承前句而丢失办法内容。 |
| 28 | `external-audit-ff8080816f3cbb3c016f414169611f09-a15-p0-root-47` | 15 | corrected | high | procedure / 未标明 / 不发给港澳同胞回乡证或者入出境通行证 / decision | 第15条：主干是不发证决定，发证机关本条省略，保留未标明；三项为择一事由，引文扩展至全部三项，阶段为decision。 |
| 29 | `external-audit-ff8080816f3cbb3c016f414169611f09-a15-p1-一-48` | 15 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414169611f09-a15-p0-root-47 | 第15条第（一）项仅是不发证的择一事由，无独立动作；并入a15-p0-root-47。 |
| 30 | `external-audit-ff8080816f3cbb3c016f414169611f09-a15-p2-二-49` | 15 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414169611f09-a15-p0-root-47 | 第15条第（二）项仅是不发证的择一事由，无独立动作；并入a15-p0-root-47。 |
| 31 | `external-audit-ff8080816f3cbb3c016f414169611f09-a15-p3-三-50` | 15 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414169611f09-a15-p0-root-47 | 第15条第（三）项仅列不发证事由，不能独立成规范；并入a15-p0-root-47。 |
| 32 | `external-audit-ff8080816f3cbb3c016f414169611f09-a16-p0-root-51` | 16 | corrected | high | duty / 港澳同胞 / 按照广东省人民政府有关规定申请行车执照 / general | 第16条第一分句：港澳同胞负申请行车执照义务；原动作在“驾驶人员还”处截断，收窄引文以与第二分句拆分。 |
| 33 | `external-audit-ff8080816f3cbb3c016f414169611f09-a16-p0-root-52` | 16 | corrected | high | duty / 驾驶人员 / 向广东省公安厅出入境管理处申请驾驶港澳机动车辆来往内地的许可 / general | 第16条第二分句：义务主体是驾驶人员，公安机关出入境管理处是许可受理机关；收窄引文，与原第一分句分离。 |
| 34 | `external-audit-ff8080816f3cbb3c016f414169611f09-a17-p0-root-53` | 17 | corrected | high | duty / 港澳同胞 / 按照户口管理规定办理暂住登记 / general | 第17条首句：“要”设定暂住登记义务，主体为港澳同胞；去条号，条件保留短期来内地。 |
| 35 | `external-audit-ff8080816f3cbb3c016f414169611f09-a17-p0-root-54` | 17 | corrected | high | duty / 港澳同胞 / 填写临时住宿登记表 / general | 第17条第二句：“在……内住宿的”指住宿人，不是宾馆等机构；义务主体应为港澳同胞，机构列表是住宿条件。 |
| 36 | `external-audit-ff8080816f3cbb3c016f414169611f09-a17-p0-root-55` | 17 | corrected | high | duty / 港澳同胞本人或者亲友 / 到住地公安派出所或者户籍办公室办理暂住登记 / general | 第17条第三句：“由本人或者亲友”表明义务主体，不是机构；二十四小时与农村七十二小时均须保留，继承暂住登记主干。 |
| 37 | `external-audit-ff8080816f3cbb3c016f414169611f09-a18-p0-root-56` | 18 | corrected | medium | duty / 港澳同胞 / 事先向拟定居地的市、县公安局提出申请，获准后持注有回乡定居签注的港澳同胞回乡证至定居地办理常住户口手续 / general | 第18条：主体为要求回内地定居的港澳同胞；原未标明、时间遗漏不妥。本句含申请和获准后登记两阶段，法律内容明确但工程上宜再拆分，故confidence=medium。 |
| 38 | `external-audit-ff8080816f3cbb3c016f414169611f09-a19-p0-root-57` | 19 | corrected | high | duty / 内地公民和港澳同胞 / 向对外开放口岸或者指定口岸的边防检查站出示出入境证件，填交出境、入境登记卡，接受查验 / investigation | 第19条：义务主体同时包括内地公民和港澳同胞，不能仅标公民；出示、填交、接受查验同属边境查验，investigation阶段正确。 |
| 39 | `external-audit-ff8080816f3cbb3c016f414169611f09-a20-p0-root-58` | 20 | corrected | high | right / 边防检查站 / 阻止出境、入境 / investigation | 第20条：有权阻止的主体是边防检查站；三项为择一触发情形，引文扩展至第三项，末段处理权限另由root-62承载。 |
| 40 | `external-audit-ff8080816f3cbb3c016f414169611f09-a20-p1-一-59` | 20 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414169611f09-a20-p0-root-58 | 第20条第（一）项仅是阻止出境、入境权的触发情形，无独立动作；并入a20-p0-root-58。 |
| 41 | `external-audit-ff8080816f3cbb3c016f414169611f09-a20-p2-二-60` | 20 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414169611f09-a20-p0-root-58 | 第20条第（二）项仅是阻止权的触发情形；并入a20-p0-root-58，不能沿列举项链式继承。 |
| 42 | `external-audit-ff8080816f3cbb3c016f414169611f09-a20-p3-三-61` | 20 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414169611f09-a20-p0-root-58 | 第20条第（三）项仅是阻止权的触发情形；并入a20-p0-root-58。 |
| 43 | `external-audit-ff8080816f3cbb3c016f414169611f09-a20-p4-root-62` | 20 | corrected | high | right / 边防检查站 / 依照本办法第二十六条的规定处理 / execution | 第20条末段：“并可……处理”是边防检查站的额外处置权，不是procedure；主体承前款，第二十六条的处罚处理属execution。 |
| 44 | `external-audit-ff8080816f3cbb3c016f414169611f09-a21-p0-root-63` | 21 | corrected | medium | permission / 持证人 / 在有效期内多次使用港澳同胞回乡证 / general | 第21条首句同时含保存义务、十年有效期和多次使用权限；本行承载多次使用权限，保存义务与有效期效果应另拆，故confidence=medium。 |
| 45 | `external-audit-ff8080816f3cbb3c016f414169611f09-a21-p0-root-64` | 21 | corrected | high | permission / 持证人 / 换领新证 / service | 第21条第二句：换领权限主体为持证人，两个事由是择一条件；换领证件属service阶段，继承证件上下文。 |
| 46 | `external-audit-ff8080816f3cbb3c016f414169611f09-a21-p0-root-65` | 21 | corrected | high | procedure / 持证人 / 按照本办法第十四条规定办理新证申请 / general | 第21条第三句是参引程序：新证申请沿用第十四条办法；继承换领句和第十四条申领手续，不只继承前句。 |
| 47 | `external-audit-ff8080816f3cbb3c016f414169611f09-a22-p0-root-66` | 22 | corrected | high | effect / 未标明 / 在有效期内一次使用有效 / general | 第22条首句是通行证使用效力的效果规则，不是other；去条号，有效期进入time_scope。 |
| 48 | `external-audit-ff8080816f3cbb3c016f414169611f09-a22-p0-root-67` | 22 | corrected | medium | permission / 持证人 / 延期往来港澳通行证 / general | 第22条第二句含有效期、延期、保存使用、逐次申请和签注多个规范；本行仅承载延期权限并收窄引文，其余须拆分，故confidence=medium。 |
| 49 | `external-audit-ff8080816f3cbb3c016f414169611f09-a22-p0-root-68` | 22 | corrected | medium | duty / 持证人 / 每次前往香港、澳门按照本办法第六条、第八条、第十条的规定办理申请手续 / general | 第22条第二句中的逐次申请义务；收窄引文，去除混入的“经批准的作一次往返签注”，该效果须另拆，故confidence=medium。 |
| 50 | `external-audit-ff8080816f3cbb3c016f414169611f09-a22-p0-root-69` | 22 | confirmed_correct | high | 确认原实例 | 第22条末句：经公安部特别授权的公安机关可以作多次往返签注；permission、公安机关主体、授权条件、完整动作、general阶段、空例外/期间及quote均正确。 |
| 51 | `external-audit-ff8080816f3cbb3c016f414169611f09-a23-p0-root-70` | 23 | corrected | high | duty / 港澳同胞 / 向遗失地的市、县或者交通运输部门的公安机关报失 / service | 第23条首句含报失、调查出具证明、签发临时证件和凭证返回多个动作；本行承载报失义务并收窄引文，后续机关程序须另拆。 |
| 52 | `external-audit-ff8080816f3cbb3c016f414169611f09-a23-p0-root-71` | 23 | corrected | high | permission / 港澳同胞 / 按照本办法第十四条规定重新申请领取港澳同胞回乡证 / general | 第23条第二句：重新申请权限主体是港澳同胞，不是部门；遗失地点不限香港、澳门或内地，继承报失语境。 |
| 53 | `external-audit-ff8080816f3cbb3c016f414169611f09-a24-p0-root-72` | 24 | corrected | high | duty / 内地公民 / 立即报告原发证机关并由本人登报声明 / service | 第24条含公民报告/登报和机关重新发证；本行承载公民义务并收窄引文，重新发证程序须另拆，报告属service。 |
| 54 | `external-audit-ff8080816f3cbb3c016f414169611f09-a25-p0-root-73` | 25 | corrected | medium | effect / 未标明 / 吊销港澳同胞回乡证 / decision | 第25条首句是被动“应予吊销”的证件法律效果，不是other；主体省略保留未标明，第十五条事由通过继承保留，效果/义务边界confidence=medium。 |
| 55 | `external-audit-ff8080816f3cbb3c016f414169611f09-a25-p1-root-74` | 25 | corrected | high | duty / 原发证机关或其上级机关 / 决定吊销证件并予以收缴 / decision | 第25条第二款：决定和收缴主体明示为原发证机关或其上级机关；这是强制职责，不是主体未标明的程序碎片。 |
| 56 | `external-audit-ff8080816f3cbb3c016f414169611f09-a26-p0-root-75` | 26 | corrected | high | penalty / 未标明 / 对持用伪造、涂改等无效的或者冒用他人的前往港澳通行证、往来港澳通行证、港澳同胞回乡证、入出境通行证者，可以没收证件，并视情节轻重处以警告或者五日以下拘留 / execution | 第26条：“可以”是处罚裁量，不是行为人权限；应标penalty。“除可以没收证件外”是并处结构而非例外，处罚机关省略。 |
| 57 | `external-audit-ff8080816f3cbb3c016f414169611f09-a27-p0-root-76` | 27 | corrected | high | penalty / 未标明 / 对伪造、涂改、转让前往港澳通行证、往来港澳通行证、港澳同胞回乡证、入出境通行证者处十日以下拘留 / execution | 第27条第一分句：处罚动作去条号，拘留入consequence和time_scope；处罚属execution，不是一般阶段。 |
| 58 | `external-audit-ff8080816f3cbb3c016f414169611f09-a27-p0-root-77` | 27 | corrected | high | liability / 伪造、涂改、转让前往港澳通行证、往来港澳通行证、港澳同胞回乡证、入出境通行证的人 / 依照《中华人民共和国刑法》的有关条款的规定追究刑事责任 / execution | 第27条第二分句是刑事责任，不是procedure；责任主体承前款违法行为人，须保留违法行为、情节严重和构成犯罪三项条件。 |
| 59 | `external-audit-ff8080816f3cbb3c016f414169611f09-a28-p0-root-78` | 28 | corrected | high | penalty / 未标明 / 对编造情况、提供假证明或者以行贿等手段获取前往港澳通行证、往来港澳通行证、港澳同胞回乡证、入出境通行证且情节较轻者处以警告或者五日以下拘留 / execution | 第28条第一分句：动作去条号并保留完整违法触发和情节较轻条件；处罚后果入consequence，阶段为execution。 |
| 60 | `external-audit-ff8080816f3cbb3c016f414169611f09-a28-p0-root-79` | 28 | corrected | high | liability / 编造情况、提供假证明或者以行贿等手段获取前往港澳通行证、往来港澳通行证、港澳同胞回乡证、入出境通行证的人 / 依照《中华人民共和国刑法》的有关条款的规定追究刑事责任 / execution | 第28条第二分句是刑事责任；主体承前款行为人，保留违法触发、情节严重和构成犯罪，不能只余抽象程序动作。 |
| 61 | `external-audit-ff8080816f3cbb3c016f414169611f09-a29-p0-root-80` | 29 | corrected | high | liability / 公安机关的工作人员 / 由主管部门酌情予以行政处分 / execution | 第29条第一分句：责任主体是公安机关的工作人员，不是公安机关；“可以”是主管部门处分裁量，应标liability并保留违法触发。 |
| 62 | `external-audit-ff8080816f3cbb3c016f414169611f09-a29-p0-root-81` | 29 | corrected | high | liability / 公安机关的工作人员 / 依照《中华人民共和国刑法》的有关条款的规定追究刑事责任 / execution | 第29条第二分句：刑事责任主体承前款工作人员，不是公安机关；须保留违法失职、情节严重和构成犯罪条件。 |
| 63 | `external-audit-ff8080816f3cbb3c016f414169611f09-a30-p0-root-82` | 30 | corrected | medium | power / 公安部 / 组织实施本办法 / general | 第30条同句含组织实施权和解释权，主体均是公安部；本行承载组织实施权并收窄引文，“负责解释”须另拆为power实例。 |
| 64 | `external-audit-ff8080816f3cbb3c016f414169611f09-a31-p0-root-83` | 31 | corrected | high | effect / 未标明 / 自公布之日起施行 / general | 第31条是施行日期效果，不是other；去条号，施行起始点进入time_scope。 |
| 65 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a1-p0-root-1` | 1 | corrected | high | purpose / 未标明 / 加强行政区划的管理 / general | 第1条是立法目的；地方各级人民政府只是援引法律名称中的主体，不是本条例制定者。主体条文未载，记未标明，立法根据不整体复述为condition。 |
| 66 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a2-p0-root-2` | 2 | confirmed_correct | high | 确认原实例 | 第2条首句：行政区划管理工作应当加强党的领导、加强顶层规划；duty、未标明主体、完整动作、general阶段、空条件/例外/期间及quote均正确。 |
| 67 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a2-p0-root-3` | 2 | corrected | high | duty / 未标明 / 保持行政区划总体稳定 / general | 第2条第二句首段是稳定原则；收窄引文，清除自引用和跨句继承，条件变更后的制订/审批义务由root-5承载。 |
| 68 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a2-p0-root-4` | 2 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a2-p0-root-5 | 第2条“变更时”只是条件连接片段，不是动作；拒绝独立实例，并入a2-p0-root-5。 |
| 69 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a2-p0-root-5` | 2 | corrected | high | duty / 未标明 / 制订变更方案并逐级上报审批 / general | 第2条第二句后段：动作应为制订变更方案并逐级上报审批，原则和方针作为适用条件；主体条文省略，保留未标明，清除自引用。 |
| 70 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a2-p0-root-6` | 2 | corrected | high | duty / 未标明 / 及时报告党中央 / general | 第2条第三句是独立报告义务；原继承上一句会污染条件，清空继承；“及时”进入time_scope，主体条文未载。 |
| 71 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a3-p0-root-7` | 3 | corrected | high | duty / 未标明 / 考虑经济发展、资源环境、人文历史、地形地貌、治理能力等情况 / general | 第3条首句：义务主体条文未明示，保留未标明；动作和触发条件完整，原general可成立。 |
| 72 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a3-p0-root-8` | 3 | corrected | high | duty / 未标明 / 优化资源配置、便于提供公共服务 / general | 第3条第二句：人民政府是驻地变更事项中的语境，不是本条明示履责主体；保留未标明，动作和条件正确。 |
| 73 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a3-p0-root-9` | 3 | corrected | high | duty / 未标明 / 体现当地历史、文化和地理特征 / general | 第3条第三句：条文未明示履责主体，不能仅因出现行政区域名称就标政府；动作和条件完整。 |
| 74 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a4-p0-root-10` | 4 | corrected | high | duty / 国务院民政部门 / 负责全国行政区划的具体管理工作 / general | 第4条首句：管理主体是国务院民政部门，不是泛称国务院；“负责”配置职责，去条号并清除整句自引用条件。 |
| 75 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a4-p0-root-11` | 4 | corrected | high | duty / 国务院其他有关部门 / 按照各自职责做好全国行政区划相关的管理工作 / general | 第4条第二句：主体是国务院其他有关部门；“按照各自职责做好”是职责义务，不是procedure，条件不应复述整句。 |
| 76 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a4-p1-root-12` | 4 | corrected | high | duty / 县级以上地方人民政府民政部门 / 负责本行政区域行政区划的具体管理工作 / general | 第4条第三款首句：主体应完整保留县级以上地方人民政府民政部门，不能缩为县级以上地方人民政府；去条号和自引用条件。 |
| 77 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a4-p1-root-13` | 4 | corrected | high | duty / 县级以上地方人民政府其他有关部门 / 按照各自职责做好本行政区域行政区划相关的管理工作 / general | 第4条第三款后句：主体是县级以上地方人民政府其他有关部门；动作完整，模态为duty而非procedure。 |
| 78 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a5-p0-root-14` | 5 | corrected | high | duty / 县级以上人民政府 / 加强对行政区划管理工作的领导，将行政区划工作纳入国民经济和社会发展规划，将行政区划的管理工作经费纳入预算 / general | 第5条：三项同属县级以上人民政府的领导、规划和预算义务；原actor=政府遗漏层级，补为县级以上人民政府，其余字段成立。 |
| 79 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a6-p0-root-15` | 6 | corrected | high | procedure / 全国人民代表大会 / 批准省、自治区、直辖市的设立、撤销、更名 / decision | 第6条是审批权限配置，不是other；全国人民代表大会主体正确，动作去条号，审批阶段为decision。 |
| 80 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a7-p0-root-16` | 7 | corrected | high | procedure / 国务院 / 审批下列行政区划的变更 / decision | 第7条主干是国务院审批权限；四项为审批范围，引文扩展至第四项并以择一条件保留，阶段为decision。 |
| 81 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a7-p1-一-17` | 7 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a7-p0-root-16 | 第7条第（一）项仅列国务院审批范围，无独立动作；并入a7-p0-root-16。 |
| 82 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a7-p2-二-18` | 7 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a7-p0-root-16 | 第7条第（二）项仅列国务院审批范围，无独立动作；并入a7-p0-root-16。 |
| 83 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a7-p3-三-19` | 7 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a7-p0-root-16 | 第7条第（三）项仅列国务院审批范围，无独立动作；并入a7-p0-root-16。 |
| 84 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a7-p4-四-20` | 7 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a7-p0-root-16 | 第7条第（四）项仅列国务院审批范围，无独立动作；并入a7-p0-root-16。 |
| 85 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a8-p0-root-21` | 8 | corrected | high | procedure / 省、自治区、直辖市人民政府 / 审批县、市、市辖区的部分行政区域界线的变更，县、不设区的市、市辖区人民政府驻地的迁移 / decision | 第8条首句：审批主体是获国务院授权的省、自治区、直辖市人民政府，不是泛称政府；动作去条号，阶段为decision。 |
| 86 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a8-p0-root-22` | 8 | corrected | high | duty / 省、自治区、直辖市人民政府 / 批准变更时同时报送国务院备案 / execution | 第8条后句：报送主体承前款为省、自治区、直辖市人民政府，国务院是备案接收者；这是批准后备案义务，阶段为execution。 |
| 87 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a9-p0-root-23` | 9 | corrected | high | procedure / 省、自治区、直辖市人民政府 / 审批乡、民族乡、镇的设立、撤销、更名，行政区域界线的变更，人民政府驻地的迁移 / decision | 第9条：审批主体明示为省、自治区、直辖市人民政府；动作去条号，审批范围入条件，阶段为decision。 |
| 88 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a10-p0-root-24` | 10 | corrected | high | procedure / 批准设立该派出机关的人民政府 / 审批依照法律、国家有关规定设立的地方人民政府的派出机关的撤销、更名、驻地迁移、管辖范围的确定和变更 / decision | 第10条：法律是设立依据，不是审批主体；主体是批准设立该派出机关的人民政府，动作去条号，阶段为decision。 |
| 89 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a11-p0-root-25` | 11 | corrected | medium | procedure / 国务院民政部门会同国务院其他有关部门 / 拟订市、市辖区的设立标准 / general | 第11条首句含拟订和国务院批准两个主体动作；本行承载拟订程序并收窄引文，“报国务院批准”须另拆为国务院的decision实例。 |
| 90 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a11-p1-root-26` | 11 | corrected | medium | procedure / 省、自治区、直辖市人民政府民政部门会同本级人民政府其他有关部门 / 拟订镇、街道的设立标准 / general | 第11条第二款首句含拟订和省级政府批准；本行承载拟订程序并收窄引文，“报省、自治区、直辖市人民政府批准”须另拆。 |
| 91 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a11-p1-root-27` | 11 | corrected | high | duty / 省、自治区、直辖市人民政府 / 批准设立标准时同时报送国务院备案 / execution | 第11条第二款后句：报送主体是批准设立标准的省、自治区、直辖市人民政府，国务院是接收者；继承设立标准程序，阶段为execution。 |
| 92 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a12-p0-root-28` | 12 | corrected | high | procedure / 省、自治区、直辖市人民政府 / 将依照本条例报送国务院备案的事项径送国务院民政部门 / execution | 第12条是备案路径规则：报送主体为本条例第八、十一条中的省级人民政府，国务院民政部门是接收部门；继承两类备案语境，阶段为execution。 |
| 93 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p0-root-29` | 13 | corrected | high | duty / 未标明 / 向上级人民政府提交申请变更行政区划的材料 / general | 第13条主干是申请材料提交义务；申请主体本条省略，保留未标明，上级人民政府是接收者。七项材料并入条件，引文扩展至第七项。 |
| 94 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p1-一-30` | 13 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p0-root-29 | 第13条第（一）项“申请书”只是材料清单成员，无独立动作；并入a13-p0-root-29。 |
| 95 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p2-二-31` | 13 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p0-root-29 | 第13条第（二）项只是基本情况材料，无独立动作；并入a13-p0-root-29。 |
| 96 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p3-三-32` | 13 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p0-root-29 | 第13条第（三）项只是风险评估报告材料，无独立动作；并入a13-p0-root-29。 |
| 97 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p4-四-33` | 13 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p0-root-29 | 第13条第（四）项只是专家论证报告材料，无独立动作；并入a13-p0-root-29。 |
| 98 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p5-五-34` | 13 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p0-root-29 | 第13条第（五）项只是征求意见情况材料，无独立动作；并入a13-p0-root-29。 |
| 99 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p6-六-35` | 13 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p0-root-29 | 第13条第（六）项只是图件材料，无独立动作；并入a13-p0-root-29。 |
| 100 | `external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p7-七-36` | 13 | rejected | high | 拒绝 → external-audit-ff8080816f3cbb3c016f414212f61f1c-a13-p0-root-29 | 第13条第（七）项只是其他材料的授权性清单成员，无独立动作；并入a13-p0-root-29。 |

## 七、校验声明

- 输出JSONL共100行，norm_id与输入逐项同序、唯一且完全覆盖；verdict统计合计100。
- corrected行的corrected_template与corrected_applicability字段完整；confirmed_correct/rejected行的修正模板和适用性为null。
- 所有corrected_quote（非空行）均为对应normalized条文的精确连续子串；原quote 100/100准确。
- 所有非空corrected_inherited_from目标均存在于inventory，且无自引用；拒绝行的目标为合并主干。
- official_url全部取自对应normalized文档source.detail_url，未猜造URL。
- 本轮只写入指定结果文件，未修改inventory、黄金集、源码、normalized原文或Lean文件。
