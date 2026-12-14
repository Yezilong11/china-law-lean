# norm-c054 逐条复核报告

## 一、范围与依据

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c054.jsonl`，共 **100** 个实例，覆盖《中华人民共和国民事诉讼法》（2021）第118—149条的相关片段。
- 原文依据：`data/normalized/civil-procedure-law-2021.json`；规范字段依据：`data/semantic/inventory_v2.json`。
- 交叉依据：`reviews/legal-experts/major-defects.md/json`、`reviews/legal-experts/skipped-fragments.md/json`，并与此前同型条文复核 `norm-c045`、`norm-c046` 保持口径一致。
- 官方法源：https://flk.npc.gov.cn/detail?id=ff8081817ed766ea017ee6ab99ad1cbc
- 本片全部实例均为 `region=main`、`table={}`；《民事诉讼法》在该 inventory 中 `skipped_fragments=[]`，不存在附件/附表误隔离恢复问题。
- 原始 100 条 quote 均为对应 normalized 条文的连续原文；仅第122条主干和第149条主干因合并清单项而扩展 corrected_quote。

## 二、统计

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 6 |
| corrected | 87 |
| rejected | 7 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 93 |
| medium | 7 |
| low | 0 |

### 修正后模态分布（不含 rejected）

duty=44、effect=1、liability=1、permission=18、power=2、procedure=26、prohibition=1

### 修正后阶段分布（不含 rejected）

decision=15、execution=4、general=2、investigation=30、pre_decision=33、review=4、service=5

## 三、关键裁决

1. **起诉条件清单合并**：第122条四项只是起诉要件，不是独立行为规范。361—364 拒绝独立成例，由 360 承载“具备起诉条件”，conditions 保留四项，corrected_quote 扩展至第（四）项。
2. **延期开庭清单跨片合并**：第149条四项是延期开庭的择一条件。为配合 norm-c055 拒绝 448—451，447 已扩展 corrected_quote 至第（四）项，并在 conditions 中完整保留四项。
3. **重复/虚假碎片拒绝**：384 与 385 同 span，384 为条件残片；408 与 409 同 span，408 为条件加主体残片；445 与 446 同 span，445 把“不准许撤诉”误判为 prohibition。分别由 385、409、446 承载完整规则。
4. **主体纠偏**：罚款/拘留复议主体为不服决定的人；上诉主体为原告；答辩义务主体为被告；管辖异议义务主体为当事人；调查取证主体为调查人员、被调查人及受委托法院；法庭程序主体为书记员、审判长或者独任审判员。
5. **模态纠偏**：违法追债责任改为 liability；另行制定收费办法改为 power；应诉答辩管辖效果改为 effect；不答辩不影响审理、复议期间不停止执行等改为 procedure；条件中的“可以调解”不再误作 permission。
6. **阶段纠偏**：起诉、受理、答辩、审前处理归 pre_decision；送达通知归 service；法庭调查、辩论、巡回审理、延期开庭归 investigation；判决、裁定、处罚处理归 decision；复议上诉归 review；强制措施执行归 execution。
7. **继承纠偏**：清单项直接继承条文主干，不再逐项串接；清除 439、440 的自引用；384/408/445 的重复或虚假实例不再继承；387→388、389→390 等真实上下文继承予以保留并更新到2021编号。
8. **专家缺陷报告交叉核对**：本片出现同型问题——“对象/条件名称作主体”“条件中的可以误作权限”“动作残片”“自引用/错误继承”“例外仅存‘除外’”。均已修正或拒绝。major-defects 的具体劳动合同法、立法法案例不在本片。

## 四、需工程修复清单

- **清单项合并**：建立“主干 + 条件成员”结构，避免把第122条四项、第149条四项抽成独立 other/duty；成员拒绝后必须保留在主干的 conditions/quote 中。
- **同 span 去重**：对同 document/article/paragraph/item/start/end 的多实例进行语义去重；本片 384/385、408/409、445/446 均为同 span 重复或误抽。
- **主体继承**：分句主体不能沿用前一句对象或条件名称；应识别“对决定不服的人”“原告”“被告”“当事人”“受委托人民法院”“书记员”“审判长或者独任审判员”等。
- **条件与动作分离**：删除动作中的条号、项号、连接词残片；条件只保留触发事实，不重复主体、动作或整句。
- **例外结构化**：第125条“当事人拒绝调解”、第127条第（五）项“人民法院准许撤诉的裁定”、第130条“违反级别管辖和专属管辖”、第137条三项不公开事由应完整进入 exceptions。
- **自引用检测**：inherited_from 不得包含 norm_id 自身；439、440 原自引用已清除。
- **复合句拆分建议**：366 同句含原告口头起诉许可与法院记笔录/告知义务；424 同项含告知、作证、宣读三个程序动作。受一实例一条限制，本稿分别保留主动作/复合程序动作，建议后续拆成独立实例。
- **模板键**：修正后的 template.id 已按2021文档、主体、阶段、条件、例外与动作重建，不再使用旧文档编号或旧条号。

## 五、需仲裁/建模确认清单

- 355：采用此前 norm-c045 的口径，以“任何单位和个人”为责任主体、刑责/拘留罚款为 liability 后果；若体系要求处罚权主体，则应另拆“主管部门/法院处罚”实例。
- 366：本行仅承载原告口头起诉许可；人民法院记入笔录并告知对方当事人的义务建议另拆，避免与原告权限共主体。
- 424：告知证人权利义务、证人作证、宣读未到庭证人证言的主体不完全相同，本行沿用“未标明 + 复合程序动作”；建议建模小组确认是否拆为三例。
- 436：互相辩论主体由法庭辩论语境推定为“当事人及其诉讼代理人”，置信度 medium。
- 442：被告反诉缺席判决沿用第146条前句原告不到庭/中途退庭的前提，并追加“被告反诉”条件；已继承441。
- 447：conditions 以一个包含“有下列情形之一”的完整文本保留四项择一关系；若 schema 支持逻辑运算符，建议改为四个条件成员并标记 OR。

## 六、逐条结果

| norm_id | 判定 | 置信度 | 证据与理由 |
|---|---|---|---|
| `civil-procedure-law-2021-a118-p2-root-348` | corrected | high | 第一百一十八条第三款：提前解除权限主体是人民法院；条件应删除末尾主体残留，并保留拘留期间、承认并改正错误两项要件。 |
| `civil-procedure-law-2021-a119-p0-root-349` | corrected | high | 第一百一十九条第一款：批准权的适用主体是人民法院，原“未标明”且action仅“经院长批准”缺对象；批准属于强制措施决定阶段。 |
| `civil-procedure-law-2021-a119-p1-root-350` | corrected | high | 第一百一十九条第二款：拘传票义务主体是人民法院；继承院长批准规则正确，条件应明确适用于实施拘传。 |
| `civil-procedure-law-2021-a119-p2-root-351` | corrected | high | 第一百一十九条第三款：决定书义务主体是人民法院；原action仅“用决定书”缺对象，inherited_from错接拘传票规则，应回到院长批准主干。 |
| `civil-procedure-law-2021-a119-p2-root-352` | corrected | high | 第一百一十九条第三款：复议权限主体是对罚款、拘留决定不服的人，不是未标明；条件应明确决定类型，阶段为review。 |
| `civil-procedure-law-2021-a119-p2-root-353` | corrected | high | 第一百一十九条第三款：这是复议期间继续执行的程序效果，不是other；主体为执行原决定的人民法院，time_scope应明确复议期间。 |
| `civil-procedure-law-2021-a120-p0-root-354` | corrected | high | 第一百二十条第一款：强制措施决定权专属人民法院，原“未标明”不准；action应把“由人民法院决定”改为完整决定行为，阶段为decision。 |
| `civil-procedure-law-2021-a120-p0-root-355` | corrected | medium | 第一百二十条第二款：这是违法追债行为的责任规范，不是任何单位和个人自行追究责任的duty；actor保留责任主体，动作与后果为刑责或拘留、罚款。 |
| `civil-procedure-law-2021-a121-p0-root-356` | corrected | high | 第一百二十一条第一款：交纳受理费是当事人起诉阶段的义务；原stage=review不准确，应为pre_decision。 |
| `civil-procedure-law-2021-a121-p0-root-357` | corrected | high | 第一百二十一条第一款：财产案件交纳其他诉讼费用也是义务，不是procedure；条件应保留“财产案件”，阶段为起诉/受理前。 |
| `civil-procedure-law-2021-a121-p1-root-358` | corrected | high | 第一百二十一条第二款：权限主体、动作与困难条件正确；stage应由review改为诉讼费用申请所在的起诉/受理前阶段。 |
| `civil-procedure-law-2021-a121-p2-root-359` | corrected | medium | 第一百二十一条第三款：这是授权另行制定收费办法的规范，不是当事人的程序动作；条文未明示制定机关，actor保留“未标明”，modality改为power。 |
| `civil-procedure-law-2021-a122-p0-root-360` | corrected | medium | 《民事诉讼法》第122条：起诉条件义务主体是原告；原action仅“符合下列条件”、条件仅“下列”。四项均为起诉要件而非独立行为规范，故并入主干并扩展引文；361—364拒绝独立成例。 |
| `civil-procedure-law-2021-a122-p1-一-361` | rejected | high | 第一百二十二条第（一）项：“原告是与本案有直接利害关系的公民、法人和其他组织”只是起诉要件，不是独立义务或行为；已并入360的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2021-a122-p2-二-362` | rejected | high | 第一百二十二条第（二）项：“有明确的被告”只是起诉要件，不是独立义务或行为；已并入360的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2021-a122-p3-三-363` | rejected | high | 第一百二十二条第（三）项：“有具体的诉讼请求和事实、理由”只是起诉要件，不是独立义务或行为；已并入360的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2021-a122-p4-四-364` | rejected | high | 第一百二十二条第（四）项：“属于人民法院受理民事诉讼的范围和受诉人民法院管辖”只是起诉要件，不是独立义务或行为；已并入360的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2021-a123-p0-root-365` | corrected | high | 第一百二十三条第一款：递交起诉状义务主体是原告，原“未标明”错误；阶段为起诉/受理前。 |
| `civil-procedure-law-2021-a123-p1-root-366` | corrected | medium | 第一百二十三条第二款：可以口头起诉的权限主体是原告；原action把人民法院记入笔录、告知对方当事人的义务混入。本行承载原告权限，法院义务建议另拆实例。 |
| `civil-procedure-law-2021-a124-p0-root-367` | corrected | high | 第一百二十四条主干：记明义务主体是原告，原“未标明”且条件仅“下列”；action应明确在起诉状中记明事项。 |
| `civil-procedure-law-2021-a124-p1-一-368` | corrected | high | 第一百二十四条第（一）项：这是原告对起诉状内容的具体义务，不是以法人为主体的other；去序号并补“在起诉状中记明”，继承主干。 |
| `civil-procedure-law-2021-a124-p2-二-369` | corrected | high | 第一百二十四条第（二）项：记载被告信息的义务主体是原告，不是法人；去序号并补动作，继承起诉状记载主干。 |
| `civil-procedure-law-2021-a124-p3-三-370` | corrected | high | 第一百二十四条第（三）项：该是原告诉请内容的具体记载义务，原other/法人错误；去序号并继承主干。 |
| `civil-procedure-law-2021-a124-p4-四-371` | corrected | high | 第一百二十四条第（四）项：证据记载义务主体是原告；原conditions仅“下列”且主体误为法人，应去序号、补动作并继承主干。 |
| `civil-procedure-law-2021-a125-p0-root-372` | corrected | high | 第一百二十五条：先行调解是人民法院在适宜调解时的程序义务，不是当事人的other；条件与“当事人拒绝调解”例外应分离，删除条号和整句自指。 |
| `civil-procedure-law-2021-a126-p0-root-373` | confirmed_correct | high | 第一百二十六条第一款：人民法院保障当事人起诉权利的义务、主体、动作与general阶段均正确；quote与inventory span一致。 |
| `civil-procedure-law-2021-a126-p0-root-374` | corrected | high | 第一百二十六条第二款：受理义务主体与条件正确；action应明确受理对象，阶段为起诉/受理前而非general。 |
| `civil-procedure-law-2021-a126-p0-root-375` | corrected | high | 第一百二十六条第三款：立案义务主体、条件正确；stage由investigation改为受理阶段，time_scope完整为“七日内”。 |
| `civil-procedure-law-2021-a126-p0-root-376` | confirmed_correct | high | 第一百二十六条第四款：不符合起诉条件时七日内作出不予受理裁定，主体、动作、decision阶段及time_scope=七日均成立；quote准确。 |
| `civil-procedure-law-2021-a126-p0-root-377` | corrected | high | 第一百二十六条第五款：上诉权限主体是原告，不是人民法院；条件应明确不予受理裁定，阶段为review。 |
| `civil-procedure-law-2021-a127-p0-root-378` | corrected | high | 第一百二十七条主干：这是人民法院分别处理起诉的程序规范，不是other；去条号并将阶段定为受理前。 |
| `civil-procedure-law-2021-a127-p1-一-379` | corrected | high | 第一百二十七条第（一）项：主体与程序模态正确；去序号，条件保留行政诉讼受案范围，并继承处理起诉主干。 |
| `civil-procedure-law-2021-a127-p2-二-380` | corrected | medium | 第一百二十七条第（二）项：主动作是人民法院告知申请仲裁；“不得向人民法院起诉”是仲裁协议效力的条件内容，不是以当事人为主体的独立禁止实例。去序号并继承主干。 |
| `civil-procedure-law-2021-a127-p3-三-381` | corrected | high | 第一百二十七条第（三）项：义务主体是人民法院，不是“法律”；条件应保留其他机关处理争议，而非“下列”。 |
| `civil-procedure-law-2021-a127-p4-四-382` | corrected | high | 第一百二十七条第（四）项：程序主体是人民法院；去序号并保留不属于本院管辖条件，继承主干。 |
| `civil-procedure-law-2021-a127-p5-五-383` | corrected | high | 第一百二十七条第（五）项：主体是人民法院，不是“法律”；动作去序号，生效力裁判后再起诉为条件，准许撤诉裁定除外应入exceptions。 |
| `civil-procedure-law-2021-a127-p6-六-384` | rejected | high | 第一百二十七条第（六）项：action_key“起诉的案件在”是条件残片，且与385同span；应拒绝，由385承载完整不予受理程序规范。 |
| `civil-procedure-law-2021-a127-p6-六-385` | corrected | high | 第一百二十七条第（六）项：这是人民法院对期限内起诉不予受理的程序规范，不是以“法律”为主体的prohibition；保留法定禁诉期与期间内起诉两项条件。 |
| `civil-procedure-law-2021-a127-p7-七-386` | corrected | medium | 第一百二十七条第（七）项：该条限制的是原告在特定期限内无新情况、新理由重复起诉，不是“法律”作为主体；条件保留案件类型，后果为不予受理。 |
| `civil-procedure-law-2021-a128-p0-root-387` | corrected | high | 第一百二十八条首句：发送起诉状副本是人民法院的送达义务；原action尾部多出“被告”，time_scope混入被告答辩期，阶段应为service。 |
| `civil-procedure-law-2021-a128-p0-root-388` | corrected | high | 第一百二十八条首句：答辩义务主体是被告，不是人民法院；time_scope只保留收到之日起十五日，并继承起诉状副本送达语境。 |
| `civil-procedure-law-2021-a128-p0-root-389` | corrected | high | 第一百二十八条第二句：答辩状记载义务主体是被告；原actor=人民法院错误，动作应明确在答辩状中记明。 |
| `civil-procedure-law-2021-a128-p0-root-390` | corrected | high | 第一百二十八条第二句：这是被告答辩状内容义务的延续，不是以法人为主体的other；主体为被告，条件明确法人或其他组织被告。 |
| `civil-procedure-law-2021-a128-p0-root-391` | corrected | high | 第一百二十八条第三句：发送答辩状副本是人民法院送达义务；原错误继承法人信息条件，应清空conditions并保留完整时间范围。 |
| `civil-procedure-law-2021-a128-p1-root-392` | corrected | high | 第一百二十八条第二款：这是被告不答辩不影响法院审理的程序效果，不是other；条件只保留不提出答辩状，完整效果放入consequence。 |
| `civil-procedure-law-2021-a129-p0-root-393` | confirmed_correct | high | 第一百二十九条：人民法院对决定受理案件负有告知诉讼权利义务的义务，条件、动作、pre_decision阶段与quote均正确。 |
| `civil-procedure-law-2021-a130-p0-root-394` | corrected | high | 第一百三十条首句：提出管辖异议的义务主体是当事人，不是人民法院；time_scope应明确提交答辩状期间，阶段为受理后准备阶段。 |
| `civil-procedure-law-2021-a130-p0-root-395` | corrected | high | 第一百三十条第二款：审查义务主体是人民法院；原action仅“审查”缺对象，阶段应为异议审查。 |
| `civil-procedure-law-2021-a130-p0-root-396` | corrected | high | 第一百三十条第三款：异议成立时法院应裁定移送，原other过泛；动作去条件重复，继承审查规则。 |
| `civil-procedure-law-2021-a130-p0-root-397` | corrected | high | 第一百三十条第三款：异议不成立时法院应裁定驳回，原other过泛；动作与条件分离并继承审查规则。 |
| `civil-procedure-law-2021-a130-p1-root-398` | corrected | high | 第一百三十条第二款：这是应诉答辩产生的管辖效果，不是other；未提异议与应诉答辩为两项条件，级别/专属管辖例外应入exceptions。 |
| `civil-procedure-law-2021-a131-p0-root-399` | corrected | high | 第一百三十一条：告知义务主体是人民法院，不是“人员”；原conditions与time_scope正确，补正主体即可。 |
| `civil-procedure-law-2021-a132-p0-root-400` | corrected | high | 第一百三十二条：义务主体条文明示为审判人员，原“人员”过泛；动作应保留审核材料与调查收集证据两项内容。 |
| `civil-procedure-law-2021-a133-p0-root-401` | corrected | high | 第一百三十三条第一款：出示证件义务由人民法院派出的调查人员履行，不是抽象的人民法院；条件保留调查语境。 |
| `civil-procedure-law-2021-a133-p1-root-402` | corrected | high | 第一百三十三条第二款：签名/盖章义务主体是被调查人与调查人，原other/人民法院错误；条件保留校阅后这一时点。 |
| `civil-procedure-law-2021-a134-p0-root-403` | confirmed_correct | high | 第一百三十四条第一款：人民法院在必要时可以委托外地人民法院调查，权限主体、动作、条件与investigation阶段均正确。 |
| `civil-procedure-law-2021-a134-p1-root-404` | corrected | high | 第一百三十四条第二款：委托调查时提出明确项目和要求是人民法院的义务；原错误继承“在必要时”而未表明委托语境，应补继承403。 |
| `civil-procedure-law-2021-a134-p1-root-405` | corrected | high | 第一百三十四条第二款：主动补充调查权限主体是受委托人民法院；原条件“人民法院在必要时”错承委托方语境，应改为接受委托调查。 |
| `civil-procedure-law-2021-a134-p2-root-406` | corrected | high | 第一百三十四条第三款：完成调查义务主体是受委托人民法院；time_scope应保留收到委托书后的完整起算口径。 |
| `civil-procedure-law-2021-a134-p2-root-407` | corrected | high | 第一百三十四条第三款：函告义务主体是受委托人民法院；原时间范围为空，应承接406的三十日期限，条件明确因故不能完成。 |
| `civil-procedure-law-2021-a135-p0-root-408` | rejected | high | 第一百三十五条：action_key“共同进行诉讼的当事人没有参加诉讼的人民法院”是条件加主体残片，与409同span；应拒绝并保留409。 |
| `civil-procedure-law-2021-a135-p0-root-409` | corrected | high | 第一百三十五条：通知义务主体是人民法院；原conditions为空，漏掉必须共同诉讼当事人未参加诉讼这一触发条件。 |
| `civil-procedure-law-2021-a136-p0-root-410` | corrected | high | 第一百三十六条主干：这是人民法院对受理案件分别处理的程序规范，不是other；去条号并明确受理案件语境。 |
| `civil-procedure-law-2021-a136-p1-一-411` | corrected | high | 第一百三十六条第（一）项：转入督促程序权限主体是人民法院，不是当事人；条件保留无争议与符合督促程序条件，继承主干。 |
| `civil-procedure-law-2021-a136-p2-二-412` | corrected | high | 第一百三十六条第（二）项：“可以调解”是条件，不是权限谓语；主句要求人民法院采取调解方式解决纠纷，故为duty而非permission，主体也不是当事人。 |
| `civil-procedure-law-2021-a136-p3-三-413` | corrected | high | 第一百三十六条第（三）项：程序确定主体是人民法院，不是当事人；去序号，将“根据案件情况”并入动作而非伪条件。 |
| `civil-procedure-law-2021-a136-p4-四-414` | corrected | high | 第一百三十六条第（四）项：明确争议焦点是人民法院的审前程序，不是当事人的other；去序号并保留需要开庭审理条件。 |
| `civil-procedure-law-2021-a137-p0-root-415` | corrected | high | 第一百三十七条第一款：公开审理义务主体是人民法院；原conditions混入但书，exceptions仅截取“法律另有规定的以外，应当公开进行”。应拆分三项例外，阶段归入开庭审理。 |
| `civil-procedure-law-2021-a137-p1-root-416` | corrected | high | 《民事诉讼法》第一百三十七条：不公开审理的许可主体是人民法院，不是申请人当事人；两类案件应以“或者”表达择一条件。 原文“离婚案件，涉及商业秘密的案件，当事人申请不公开审理的，可以不公开审理。”。 |
| `civil-procedure-law-2021-a138-p0-root-417` | corrected | high | 《民事诉讼法》第一百三十八条：本条是法院审理组织方式，不是以整句为条件的 other；应去掉条号并提取巡回审理、就地办案两个动作。 原文“第一百三十八条　人民法院审理民事案件，根据需要进行巡回审理，就地办案。”。 |
| `civil-procedure-law-2021-a139-p0-root-418` | confirmed_correct | high | 《民事诉讼法》第一百三十九条：法院开庭前三日通知义务、主体、动作、service 阶段及三日时间范围均与原文相符。 原文“第一百三十九条　人民法院审理民事案件，应当在开庭三日前通知当事人和其他诉讼参与人。”。 |
| `civil-procedure-law-2021-a139-p0-root-419` | confirmed_correct | high | 《民事诉讼法》第一百三十九条：公开审理时的公告义务、法院主体、公告事项、条件与 service 阶段均成立。 原文“公开审理的，应当公告当事人姓名、案由和开庭的时间、地点。”。 |
| `civil-procedure-law-2021-a140-p0-root-420` | corrected | high | 《民事诉讼法》第一百四十条：义务主体是书记员；原“未标明”错误，条件应仅保留开庭审理前，阶段应为法庭调查/审理而非 review。 原文“第一百四十条　开庭审理前，书记员应当查明当事人和其他诉讼参与人是否到庭，宣布法庭纪律。”。 |
| `civil-procedure-law-2021-a140-p1-root-421` | corrected | high | 《民事诉讼法》第140条：开庭审理程序主体是审判长或者独任审判员，不是当事人；动作应去除条号并完整保留核对、宣布、告知、询问等复合程序，条件仅保留开庭审理时，阶段归入法庭调查/审理。 |
| `civil-procedure-law-2021-a141-p0-root-422` | corrected | high | 《民事诉讼法》第一百四十一条：法庭调查顺序主干应去掉条号；原文未明示主持主体，保留未标明，不以“下列”充当实质条件。 原文“第一百四十一条　法庭调查按照下列顺序进行：”。 |
| `civil-procedure-law-2021-a141-p1-一-423` | corrected | high | 《民事诉讼法》第一百四十一条：第（一）项是法庭调查的程序步骤，主体为当事人；应直接继承调查顺序主干，不能继承为 pre_decision。 原文“（一）当事人陈述；”。 |
| `civil-procedure-law-2021-a141-p2-二-424` | corrected | high | 《民事诉讼法》第一百四十一条：第（二）项包含告知、作证、宣读三个程序动作，不能把当事人当作全项主体；原文未明示告知和宣读主体，保留未标明。 原文“（二）告知证人的权利义务，证人作证，宣读未到庭的证人证言；”。 |
| `civil-procedure-law-2021-a141-p3-三-425` | corrected | high | 《民事诉讼法》第一百四十一条：第（三）项是当事人出示证据的程序步骤；原 other、pre_decision 和“下列”条件不准确。 原文“（三）出示书证、物证、视听资料和电子数据；”。 |
| `civil-procedure-law-2021-a141-p4-四-426` | corrected | high | 《民事诉讼法》第一百四十一条：第（四）项为法庭调查步骤，原文未明示宣读主体；不应标为当事人或 pre_decision。 原文“（四）宣读鉴定意见；”。 |
| `civil-procedure-law-2021-a141-p5-五-427` | corrected | high | 《民事诉讼法》第一百四十一条：第（五）项为法庭调查步骤，原文未明示宣读主体；应直接继承第一百四十一条主干。 原文“（五）宣读勘验笔录。”。 |
| `civil-procedure-law-2021-a142-p0-root-428` | corrected | high | 《民事诉讼法》第一百四十二条：提出新证据的许可与主体正确，但发生在法庭调查阶段，general 不够精确。 原文“第一百四十二条　当事人在法庭上可以提出新的证据。”。 |
| `civil-procedure-law-2021-a142-p1-root-429` | corrected | high | 《民事诉讼法》第一百四十二条：发问许可与主体正确，但属于法庭调查程序，阶段应改为 investigation。 原文“当事人经法庭许可，可以向证人、鉴定人、勘验人发问。”。 |
| `civil-procedure-law-2021-a142-p2-root-430` | corrected | high | 《民事诉讼法》第一百四十二条：决定是否准许的主体是人民法院，当事人只是申请方；这是法院的程序决定权，不是以当事人为主体的 procedure。 原文“当事人要求重新进行调查、鉴定或者勘验的，是否准许，由人民法院决定。”。 |
| `civil-procedure-law-2021-a143-p0-root-431` | corrected | high | 《民事诉讼法》第一百四十三条：合并审理的许可主体是人民法院；三类触发事由是或者关系，不能只用“未标明”。 原文“第一百四十三条　原告增加诉讼请求，被告提出反诉，第三人提出与本案有关的诉讼请求，可以合并审理。”。 |
| `civil-procedure-law-2021-a144-p0-root-432` | corrected | high | 《民事诉讼法》第一百四十四条：法庭辩论顺序主干应去掉条号并归入法庭审理阶段；原文未明示主体，保留未标明。 原文“第一百四十四条　法庭辩论按照下列顺序进行：”。 |
| `civil-procedure-law-2021-a144-p1-一-433` | corrected | high | 《民事诉讼法》第一百四十四条：第（一）项主体明确为原告及其诉讼代理人；是法庭辩论步骤，不是 other。 原文“（一）原告及其诉讼代理人发言；”。 |
| `civil-procedure-law-2021-a144-p2-二-434` | corrected | high | 《民事诉讼法》第一百四十四条：第（二）项主体明确为被告及其诉讼代理人；应直接继承辩论主干，不能串接上一项。 原文“（二）被告及其诉讼代理人答辩；”。 |
| `civil-procedure-law-2021-a144-p3-三-435` | corrected | high | 《民事诉讼法》第一百四十四条：第（三）项主体明确为第三人及其诉讼代理人；应直接继承辩论主干。 原文“（三）第三人及其诉讼代理人发言或者答辩；”。 |
| `civil-procedure-law-2021-a144-p4-四-436` | corrected | medium | 《民事诉讼法》第一百四十四条：第（四）项互相辩论是法庭辩论步骤；主体由辩论参加人语境确定，受一实例一条限制保留复合角色。 原文“（四）互相辩论。”。 |
| `civil-procedure-law-2021-a144-p5-root-437` | corrected | high | 《民事诉讼法》第144条：征询最后意见的主体是审判长或者独任审判员；应直接继承法庭辩论主干而非第（四）项，条件只保留法庭辩论终结，阶段归入法庭审理。 |
| `civil-procedure-law-2021-a145-p0-root-438` | corrected | high | 《民事诉讼法》第一百四十五条：判决义务主体是人民法院；原未标明且遗漏法庭辩论终结条件。 原文“第一百四十五条　法庭辩论终结，应当依法作出判决。”。 |
| `civil-procedure-law-2021-a145-p0-root-439` | corrected | high | 《民事诉讼法》第一百四十五条：调解许可主体是人民法院；动作被截成“进行调解调解不成的”，条件残留“还”，并含自引用，均应修正。 原文“判决前能够调解的，还可以进行调解，调解不成的，应当及时判决。”。 |
| `civil-procedure-law-2021-a145-p0-root-440` | corrected | high | 《民事诉讼法》第一百四十五条：调解不成后的及时判决是独立义务；条件不能只保留判决前能够调解，且应清除自引用。 原文“判决前能够调解的，还可以进行调解，调解不成的，应当及时判决。”。 |
| `civil-procedure-law-2021-a146-p0-root-441` | corrected | high | 《民事诉讼法》第一百四十六条：按撤诉处理的许可主体是人民法院，不是未标明；阶段应为判决处理而非 general。 原文“第一百四十六条　原告经传票传唤，无正当理由拒不到庭的，或者未经法庭许可中途退庭的，可以按撤诉处理；”。 |
| `civil-procedure-law-2021-a146-p0-root-442` | corrected | high | 《民事诉讼法》第一百四十六条：被告反诉只是追加条件；本款仍以原告经传票传唤无正当理由拒不到庭等为前提，原条件不完整。 原文“被告反诉的，可以缺席判决。”。 |
| `civil-procedure-law-2021-a147-p0-root-443` | corrected | high | 《民事诉讼法》第一百四十七条：缺席判决的许可主体是人民法院，原未标明；其余条件与动作成立。 原文“第一百四十七条　被告经传票传唤，无正当理由拒不到庭的，或者未经法庭许可中途退庭的，可以缺席判决。”。 |
| `civil-procedure-law-2021-a148-p0-root-444` | corrected | high | 《民事诉讼法》第一百四十八条：是否准许撤诉由人民法院裁定，应是法院的程序行为；原 other 和整句动作不合适。 原文“第一百四十八条　宣判前，原告申请撤诉的，是否准许，由人民法院裁定。”。 |
| `civil-procedure-law-2021-a148-p1-root-445` | rejected | high | 《民事诉讼法》第一百四十八条：“不准许撤诉”是否定撤诉，不是禁止主体实施某行为；本行与446同 span，构成虚假 prohibition，应由446承载缺席判决许可。 被拒原文“人民法院裁定不准许撤诉的，原告经传票传唤，无正当理由拒不到庭的，可以缺席判决。”。 |
| `civil-procedure-law-2021-a148-p1-root-446` | corrected | high | 《民事诉讼法》第一百四十八条：缺席判决许可主体是人民法院；原条件误继承第一款申请撤诉，遗漏不准许撤诉及传票传唤前提。 原文“人民法院裁定不准许撤诉的，原告经传票传唤，无正当理由拒不到庭的，可以缺席判决。”。 |
| `civil-procedure-law-2021-a149-p0-root-447` | corrected | high | 《民事诉讼法》第149条：延期开庭许可主体是人民法院，阶段归入法庭审理。四项均是延期开庭的择一触发条件，不是独立义务；为配合norm-c055拒绝448—451，本主干已扩展引文至第（四）项，并在conditions中完整保留四项及“有下列情形之一”的择一口径。 |

## 七、结论

100/100 已完成复核：confirmed_correct 6，corrected 87，rejected 7，needs_legal_review 0。未修改 inventory、黄金集、源码或其他报告。
