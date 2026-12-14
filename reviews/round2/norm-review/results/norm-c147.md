# norm-c147 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c147.jsonl](<reviews/round2/norm-review/slices-compact/norm-c147.jsonl>) 全部 **100** 个实例，编号尾号698—797，覆盖《中华人民共和国刑事诉讼法》（2018）第204条第三项至第235条。
- 原文依据：[criminal-procedure-law-2018.json](<data/normalized/criminal-procedure-law-2018.json>) 第204—235条（L2734—3167），并读取第158、196条核对转致。100/100原引文均为对应条文逐字连续子串，且与inventory span一致；本片无 `corrected_quote` 非空行。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、文档数107、规范总数 **26,878**；目标文档规范1,048条、定义9条、`skipped_fragments=[]`。100/100 `norm_id` 唯一匹配，compact与inventory的template、applicability、span、inherited_from、table一致。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项major分别针对劳动合同法赔偿责任和立法法第111条审查规范，不直接涉及本片；本片沿用其“不得把对象当主体、不得留下条号/连接词残片、不得丢失触发条件、权限不得误作义务、枚举条件不得串联”的口径。
- 碎片核对：本法在当前inventory中无skipped fragments；本片100条均为 `region=main`、`table={}`，不涉及附件/税率表/事故表恢复。
- 官方法源：国家法律法规数据库[《中华人民共和国刑事诉讼法》](<https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d1b81b01351>)。URL取自normalized元数据，未猜造。
- 本片核心问题：把审判机关写成“人员/人民法院”以外的错主体、把条件节点写成独立动作、动作带条号/项号或残尾、跨款跨项条件污染、枚举项逐项串联或自引用、量刑门槛误作 `time_scope`、期间漏“以内”及起算点、程序阶段混用，以及同span条件残片重复成例。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 3 |
| corrected | 96 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **70**、medium **30**、low **0**。

修正后模态分布（仅96条corrected）：definition=4、duty=37、effect=5、permission=26、procedure=6、prohibition=15、right=3。

修正后阶段分布（仅96条corrected）：decision=27、general=36、investigation=2、pre_decision=3、review=24、service=4。

| 字段 | 修正实例数 |
|---|---:|
| modality | 34 |
| actor_role | 62 |
| action_key | 67 |
| stage | 50 |
| conditions | 92 |
| exceptions | 0 |
| time_scope | 18 |
| inherited_from | 44 |
| consequence | 1 |
| priority | 0 |

## 三、确认、拒绝与拆分/合并决定

### 3.1 确认正确（3条）

- `criminal-procedure-law-2018-a207-p2-root-711`：当事人认为记载有遗漏或者差错时请求补充或者改正：permission、当事人、动作、条件、阶段均准确，且为独立权利。
- `criminal-procedure-law-2018-a207-p2-root-712`：当事人承认没有错误后签名或者盖章：duty、当事人、动作、条件、阶段均准确，且为独立义务。
- `criminal-procedure-law-2018-a234-p5-root-792`：第二审法院决定不开庭时应讯问被告人并听取其他诉讼参与人意见：duty、人民法院、动作、条件、review阶段均准确，为独立义务。

### 3.2 拒绝（1条）

- `criminal-procedure-law-2018-a226-p0-root-770`：与 `criminal-procedure-law-2018-a226-p0-root-771` 同span；action_key只是条件残片，条件在“或者”处截断。拒绝独立成例，完整重新审理义务及四类择一触发事由由root-771承载。

### 3.3 拆分、合并与保留

- **同span不同模态保留分例**：第208条root-713（二个月宣判义务）与root-714（三个月最迟禁止）分别保留；第216条root-746/747（合议庭/独任审判择一权限）及第220、225条基础期限与延长权限均不合并删除。
- **纯事由改为可继承分支**：第204条第三项、第206条四项、第214条三项、第215条四项、第223条六项、第234条四项均补足父规范主体、动作和条件，并直接继承本条主干，不在相邻分项间串联。
- **定义成员保留为定义分支**：第210条三项均为“自诉案件”范围成员，改为definition并直接继承root-720；第三项不是duty。
- **复合句工程拆分建议**：第224条root-766只承载判决宣告前听取辩护人意见和被告人最后陈述的义务；同句“不受送达期限限制”“一般不进行法庭调查、法庭辩论”应另建procedure实例。第230条root-779承载判决/裁定两类期限，工程上可拆为两个分支。
- **单实例内保留的复合规则**：第207条root-707的制笔录—审阅—签名、第217条root-750的询问—告知—确认、第231条root-780/781的移送—送交、第232条root-782/783的提出—抄送/移送—送达，均在完整action_text中保留，未改变100个norm_id。

## 四、需工程修复清单

1. **应用结构化结果**：96条corrected应用完整 `corrected_template` / `corrected_applicability`；3条confirmed保持原实例；1条rejected删除独立模板。corrected的继承均显式输出数组。
2. **主体词典与上下文补足**：增加“人民法院（延期/中止/恢复/不计期限）”“书记员、审判长”“自诉人”“自诉案件的被告人”“基层人民法院”“审判人员”“同级/上级/地方各级人民检察院”等角色；被动且未明示主体的第207条宣读/交付阅读及第227条禁止剥夺上诉权保留“未标明”，不猜造。
3. **动作清洗**：去条号、项号、尾部“也”、自引用和整句条件；第208、216、226、230条重点消除截断/残片。
4. **条件与继承**：第206、210、214、215、223、234条分项直接继承主干；第206条root-705/706继承root-700；第207、212、220、225、229、232、235条恢复真实回指；清除第216条root-746自引用和第224条root-767错继承。
5. **期间与量刑门槛**：第205条“一个月以内”、第208条“二个月以内/至迟三个月”、第212条“六个月以内”、第220条“二十日以内/一个半月”、第225条“十日以内/十五日”、第229条“五日以内”、第231条“三日以内”、第235条“一个月以内”均补方向和起算点；第216、220、222、225条的“三年/一年”是量刑门槛，清出 `time_scope`。
6. **阶段映射**：延期/中止/恢复、宣判、期限计算=decision；补充侦查/证据核实=investigation；庭审一般活动=general；判决前告知/最后陈述=pre_decision；通知/移送/送达=service；上诉、抗诉、二审审查=review。
7. **模态与效果**：第215、223条排除规则用prohibition；第210条用definition；第206条期间不计、第208条期限重算、第211条按撤诉处理、第235条查阅时间不计入用effect；第204、206、214、223、234条分项补足父权限/义务/禁止。
8. **span与模板ID**：100条原quote均准确，无需改写；96个corrected_template.id唯一，conditions/exceptions scope指向实际来源实例，非空继承目标均存在于inventory且无自引用。

## 五、需仲裁/口径确认清单

本轮 **无 needs_legal_review**。以下medium项主要是未明示主体的上下文补足或schema粒度选择，法条文本无实质歧义：

- 第204、206、207、208、211、212、213、216、219、223、224、235条部分实例的主体由同条审判/期限计算语境补足；若项目要求严格字面抽取，可保留“未标明”，但不得保留明显错误的“人员”或错绑机关。
- 第214条三项简易程序条件为累积关系；第215、223、234条各项为择一事由。当前conditions未新增逻辑运算符schema，依赖文本中的“和/或者/之一”表达，工程上应补充AND/OR元数据。
- 第224条root-766与第230条root-779建议工程拆分；本轮一行一个norm_id，仅输出完整可执行修正，不虚构额外实例。
- 第227条禁止剥夺上诉权未明示主体，当前保留“未标明”；如采用普遍禁止主体，可规范化为“任何机关、团体和个人”，但须作为建模口径而非正文摘录。

## 六、逐条覆盖索引

完整修正模板、适用条件、继承、证据与官方链接见 [norm-c147.jsonl](<reviews/round2/norm-review/results/norm-c147.jsonl>)。下表覆盖全部100条，顺序与输入一致。

| # | norm_id | verdict | modality | actor_role | action_key | confidence | 核心裁决 |
|---:|---|---|---|---|---|---|---|
| 1 | `criminal-procedure-law-2018-a204-p3-三-698` | corrected | permission | 人民法院 | 延期审理 | medium | 第（三）项是延期审理权限的触发事由；主体依第204条主干补为人民法院，去除“人员”和项号，阶段应为审判程序决定而非送达。 |
| 2 | `criminal-procedure-law-2018-a205-p0-root-699` | corrected | duty | 人民检察院 | 补充侦查完毕 | high | 义务主体、动作正确；条件删去主体尾巴并补足回指，期限补“以内”，阶段由一般改为补充侦查。 |
| 3 | `criminal-procedure-law-2018-a206-p0-root-700` | corrected | permission | 人民法院 | 中止审理 | medium | 中止审理是人民法院的审判程序权限；补审判过程、列举事由和长期无法继续三项条件，“较长时间”是开放性条件而非固定期间。 |
| 4 | `criminal-procedure-law-2018-a206-p1-一-701` | corrected | permission | 人民法院 | 中止审理 | high | 第一项是中止审理权限的疾病事由；补主体和主干条件，直接继承root-700，不把事由写成独立人员动作。 |
| 5 | `criminal-procedure-law-2018-a206-p2-二-702` | corrected | permission | 人民法院 | 中止审理 | high | 第二项是脱逃事由；原继承上一项造成事由串联，应直接继承中止审理主干root-700并补主体。 |
| 6 | `criminal-procedure-law-2018-a206-p3-三-703` | corrected | permission | 人民法院 | 中止审理 | high | 第三项含严重疾病、无法出庭、未委托诉讼代理人三项并列要件；直接继承主干，阶段由review改为决定。 |
| 7 | `criminal-procedure-law-2018-a206-p4-四-704` | corrected | permission | 人民法院 | 中止审理 | high | 第四项是不能抗拒事由；原继承第三项错误，应直接继承root-700并补人民法院主体。 |
| 8 | `criminal-procedure-law-2018-a206-p5-root-705` | corrected | duty | 人民法院 | 恢复审理 | medium | 原因消失后人民法院负有恢复审理义务；主体依同条主干补足，继承中止审理规则而非第四项事由。 |
| 9 | `criminal-procedure-law-2018-a206-p5-root-706` | corrected | effect | 人民法院 | 不计入审理期限 | medium | 本句是中止期间不计入审理期限的法律效果，不是其他模态；主体按期限计算补为人民法院，直接继承中止审理主干。 |
| 10 | `criminal-procedure-law-2018-a207-p0-root-707` | corrected | duty | 书记员、审判长 | 将法庭审判的全部活动做成笔录，经审判长审阅后由审判长和书记员签名 | high | 制笔录、审阅和签名是连续义务；主体应明确为书记员、审判长，不能以“未标明”替代，动作补足签名主体。 |
| 11 | `criminal-procedure-law-2018-a207-p1-root-708` | corrected | duty | 未标明 | 当庭宣读证人证言笔录或者交给证人阅读 | medium | 宣读或交付阅读义务正确，但本款未明示执行人，保留“未标明”并继承法庭笔录制作规则；阶段为庭审一般活动。 |
| 12 | `criminal-procedure-law-2018-a207-p1-root-709` | corrected | duty | 证人 | 签名或者盖章 | high | 签名义务主体是证人；条件补出承认对象为证人证言无误，并继承宣读/阅读义务。 |
| 13 | `criminal-procedure-law-2018-a207-p2-root-710` | corrected | duty | 未标明 | 将法庭笔录交给当事人阅读或者向当事人宣读 | medium | 本句主体未明示，保留“未标明”；原条件错抄证人承认无误，应改为法庭笔录，并继承法庭笔录规则。 |
| 14 | `criminal-procedure-law-2018-a207-p2-root-711` | confirmed_correct | permission | 当事人 | 请求补充或者改正 | high | 当事人认为记载有遗漏或者差错时请求补充或者改正：permission、当事人、动作、条件、阶段均准确，且为独立权利。 |
| 15 | `criminal-procedure-law-2018-a207-p2-root-712` | confirmed_correct | duty | 当事人 | 签名或者盖章 | high | 当事人承认没有错误后签名或者盖章：duty、当事人、动作、条件、阶段均准确，且为独立义务。 |
| 16 | `criminal-procedure-law-2018-a208-p0-root-713` | corrected | duty | 人民法院 | 在受理后二个月以内宣判 | high | 本实例承载二个月宣判义务；原动作在“至迟”处截断，补公诉案件条件并保留完整期间。 |
| 17 | `criminal-procedure-law-2018-a208-p0-root-714` | corrected | prohibition | 人民法院 | 超过三个月宣判 | high | 本实例承载三个月最迟界限的禁止；与root-713同span但模态不同，应保留分例并补公诉案件条件。 |
| 18 | `criminal-procedure-law-2018-a208-p0-root-715` | corrected | permission | 人民法院 | 延长审理期限三个月 | high | 延长权限须同时满足案件类型/第158条事由和上一级法院批准；三个月是延长期间，阶段为审判期限决定。 |
| 19 | `criminal-procedure-law-2018-a208-p0-root-716` | corrected | duty | 人民法院 | 报请最高人民法院批准延长审理期限 | medium | 特殊情况下继续延长须报请最高法院批准，是程序义务而非other；主体依本条上下文补为审理案件的人民法院。 |
| 20 | `criminal-procedure-law-2018-a208-p1-root-717` | corrected | effect | 人民法院 | 从改变后的人民法院收到案件之日起计算审理期限 | high | 改变管辖后的审理期限起算点是改变后法院收到案件之日；本句是法律效果，原other和整句条件不准。 |
| 21 | `criminal-procedure-law-2018-a208-p2-root-718` | corrected | effect | 人民法院 | 重新计算审理期限 | high | 重新计算期限的主体是人民法院，不是人民检察院；本句是期限重算效果，条件应保留补充侦查完毕并移送法院。 |
| 22 | `criminal-procedure-law-2018-a209-p0-root-719` | corrected | right | 人民检察院 | 向人民法院提出纠正意见 | high | 人民检察院的纠正意见权正确；条件删去主体重复，阶段按诉讼法律监督归review。 |
| 23 | `criminal-procedure-law-2018-a210-p0-root-720` | corrected | definition | 未标明 | 自诉案件包括下列案件 | high | 本条是自诉案件范围定义；动作去条号，删除无实质内容的“下列”条件，具体成员由三项定义分支展开。 |
| 24 | `criminal-procedure-law-2018-a210-p1-一-721` | corrected | definition | 未标明 | 自诉案件包括告诉才处理的案件 | high | 第一项是自诉案件定义成员，不是独立义务；去项号并直接继承定义主干。 |
| 25 | `criminal-procedure-law-2018-a210-p2-二-722` | corrected | definition | 未标明 | 自诉案件包括被害人有证据证明的轻微刑事案件 | high | 第二项是自诉案件定义成员；原继承第一项串联错误，应直接继承root-720。 |
| 26 | `criminal-procedure-law-2018-a210-p3-三-723` | corrected | definition | 未标明 | 自诉案件包括被害人有证据证明对被告人侵犯自己人身、财产权利的行为应当依法追究刑事责任，而公安机关或者人民检察院不予追究被告人刑事责任的案件 | high | 第三项仍是自诉案件范围成员，不是duty；完整保留被害人举证、侵权行为、应追责和公安/检察不追究四层要件。 |
| 27 | `criminal-procedure-law-2018-a211-p0-root-724` | corrected | procedure | 人民法院 | 审查自诉案件并按照下列情形分别处理 | high | 本条是人民法院审查自诉案件后的分情形处理程序；动作去条号，补自诉案件条件，阶段为审查决定。 |
| 28 | `criminal-procedure-law-2018-a211-p1-一-725` | corrected | duty | 人民法院 | 开庭审判 | high | 事实清楚、证据足够时法院应当开庭；补自诉案件上下文并直接继承审查处理主干。 |
| 29 | `criminal-procedure-law-2018-a211-p2-二-726` | corrected | duty | 人民法院 | 说服自诉人撤回自诉或者裁定驳回 | high | 缺乏罪证且不能补证时法院应说服撤诉或裁定驳回；两项要件须同时保留，直接继承审查主干。 |
| 30 | `criminal-procedure-law-2018-a211-p3-root-727` | corrected | effect | 人民法院 | 按撤诉处理 | medium | 本句是两类触发事由下的按撤诉处理效果；保留“或者”的择一关系，主体按裁判机关补为人民法院。 |
| 31 | `criminal-procedure-law-2018-a211-p4-root-728` | corrected | procedure | 审判人员 | 适用本法第一百九十六条的规定调查核实证据 | high | 证据疑问需要核实时适用第196条；主体明确为审判人员，动作补调查核实，conditions不再重复整句。 |
| 32 | `criminal-procedure-law-2018-a212-p0-root-729` | corrected | permission | 人民法院 | 对自诉案件进行调解 | high | 法院可以调解自诉案件；补自诉案件条件，阶段按纠纷处理决定而非一般活动。 |
| 33 | `criminal-procedure-law-2018-a212-p0-root-730` | corrected | permission | 自诉人 | 同被告人自行和解或者撤回自诉 | high | 自行和解或撤回自诉的主体是自诉人，不是人民法院；保留宣告判决前时点。 |
| 34 | `criminal-procedure-law-2018-a212-p0-root-731` | corrected | prohibition | 人民法院 | 对本法第二百一十条第三项规定的案件进行调解 | medium | 第210条第三项案件排除调解；以禁止模态表达，主体依调解权补为人民法院，并关联一般调解权限。 |
| 35 | `criminal-procedure-law-2018-a212-p1-root-732` | corrected | procedure | 人民法院 | 适用本法第二百零八条第一款、第二款关于审理期限的规定 | high | 羁押被告人的自诉案件适用第208条前两款期限；补两项条件并继承被引用的两个期限实例。 |
| 36 | `criminal-procedure-law-2018-a212-p1-root-733` | corrected | duty | 人民法院 | 在受理后六个月以内宣判 | high | 未被羁押的自诉案件应在受理后六个月内宣判；补自诉案件上下文并继承同款羁押分支。 |
| 37 | `criminal-procedure-law-2018-a213-p0-root-734` | corrected | permission | 自诉案件的被告人 | 对自诉人提起反诉 | high | 反诉权限主体是自诉案件的被告人；补主体，阶段按诉讼程序归review。 |
| 38 | `criminal-procedure-law-2018-a213-p0-root-735` | corrected | procedure | 人民法院 | 对反诉适用自诉的规定 | medium | 反诉适用自诉规定是程序准用；主体按审理机关补为人民法院，并继承反诉权限。 |
| 39 | `criminal-procedure-law-2018-a214-p0-root-736` | corrected | permission | 基层人民法院 | 适用简易程序审判 | high | 简易程序权限主体是基层人民法院；三项条件在条文中是累积条件而非择一，不能仅保留“下列”。 |
| 40 | `criminal-procedure-law-2018-a214-p1-一-737` | corrected | permission | 基层人民法院 | 适用简易程序审判 | high | 第一项是简易程序累积条件之一；补权限主体和动作，直接继承root-736。 |
| 41 | `criminal-procedure-law-2018-a214-p2-二-738` | corrected | permission | 基层人民法院 | 适用简易程序审判 | high | 第二项含认罪和无异议两项要件；原other不是独立规范，直接继承简易程序权限主干。 |
| 42 | `criminal-procedure-law-2018-a214-p3-三-739` | corrected | permission | 基层人民法院 | 适用简易程序审判 | high | 第三项是被告人对简易程序无异议的累积条件；原procedure泛化，补权限主干并直接继承。 |
| 43 | `criminal-procedure-law-2018-a214-p4-root-740` | corrected | permission | 人民检察院 | 建议人民法院适用简易程序 | high | 检察院建议权正确；条件仅保留提起公诉时点，删去主体重复。 |
| 44 | `criminal-procedure-law-2018-a215-p0-root-741` | corrected | prohibition | 人民法院 | 适用简易程序 | medium | 本条是简易程序排除规则，应以禁止模态表达；主体依审理机关补为人民法院，情形为择一。 |
| 45 | `criminal-procedure-law-2018-a215-p1-一-742` | corrected | prohibition | 人民法院 | 适用简易程序 | medium | 第一类是禁止适用简易程序的主体资格事由；补禁止模态和法院主体，直接继承排除主干。 |
| 46 | `criminal-procedure-law-2018-a215-p2-二-743` | corrected | prohibition | 人民法院 | 适用简易程序 | medium | 重大社会影响是排除事由；原继承第一项串联错误，应直接继承root-741。 |
| 47 | `criminal-procedure-law-2018-a215-p3-三-744` | corrected | prohibition | 人民法院 | 适用简易程序 | medium | 部分被告人不认罪或异议构成排除事由；原procedure不准，直接继承排除主干。 |
| 48 | `criminal-procedure-law-2018-a215-p4-四-745` | corrected | prohibition | 人民法院 | 适用简易程序 | medium | 兜底不宜情形同样排除简易程序；补禁止模态并直接继承root-741。 |
| 49 | `criminal-procedure-law-2018-a216-p0-root-746` | corrected | permission | 人民法院 | 组成合议庭进行审判 | medium | 本实例承载合议庭选项；去自引用和尾部“也”，补法院主体；三年是量刑门槛，不是time_scope。 |
| 50 | `criminal-procedure-law-2018-a216-p0-root-747` | corrected | permission | 人民法院 | 由审判员一人独任审判 | medium | 本实例承载独任审判选项；与root-746是择一权限，不互相继承，三年量刑门槛清出time_scope。 |
| 51 | `criminal-procedure-law-2018-a216-p0-root-748` | corrected | duty | 人民法院 | 组成合议庭进行审判 | medium | 可能判处超过三年有期徒刑时必须组成合议庭；补法院主体，量刑门槛不当作期间。 |
| 52 | `criminal-procedure-law-2018-a216-p1-root-749` | corrected | duty | 人民检察院 | 派员出席法庭 | high | 原条件错抄“超过三年”审判组织分支；本句只以简易程序审理公诉案件为条件。 |
| 53 | `criminal-procedure-law-2018-a217-p0-root-750` | corrected | duty | 审判人员 | 询问被告人对指控的犯罪事实的意见，告知被告人适用简易程序审理的法律规定，确认被告人是否同意适用简易程序审理 | high | 主体由泛称“人员”改为审判人员；补简易程序条件，三项告知/询问/确认义务完整保留。 |
| 54 | `criminal-procedure-law-2018-a218-p0-root-751` | corrected | permission | 被告人及其辩护人 | 同公诉人、自诉人及其诉讼代理人互相辩论 | high | 辩论权限主体是被告人及其辩护人，不是审判人员；条件删主体尾巴并保留许可前提。 |
| 55 | `criminal-procedure-law-2018-a219-p0-root-752` | corrected | procedure | 人民法院 | 适用简易程序审理案件时不受本章第一节关于送达期限、讯问被告人、询问证人、鉴定人、出示证据、法庭辩论程序规定的限制 | medium | 本句是简易程序的程序限制排除，不是service；补法院主体并保留完整排除范围。 |
| 56 | `criminal-procedure-law-2018-a219-p0-root-753` | corrected | duty | 人民法院 | 听取被告人的最后陈述意见 | medium | “但”句保留判决宣告前听取最后陈述的强制义务；补法院主体并继承程序限制排除规则。 |
| 57 | `criminal-procedure-law-2018-a220-p0-root-754` | corrected | duty | 人民法院 | 在受理后二十日以内审结 | high | 主体、动作和期间正确；补简易程序适用条件，阶段按审结决定处理。 |
| 58 | `criminal-procedure-law-2018-a220-p0-root-755` | corrected | permission | 人民法院 | 将审理期限延长至一个半月 | high | 三年是适用延长的量刑门槛，不是time_scope；真正期间为延长至一个半月，并继承基础审结期限。 |
| 59 | `criminal-procedure-law-2018-a221-p0-root-756` | corrected | duty | 人民法院 | 按照本章第一节或者第二节的规定重新审理 | high | 义务主体和动作正确；条件删主体重复并保留发现不宜适用的触发。 |
| 60 | `criminal-procedure-law-2018-a222-p0-root-757` | corrected | permission | 人民法院 | 适用速裁程序，由审判员一人独任审判 | high | 速裁程序条件均为累积要件；三年是量刑门槛而非time_scope，动作保留适用速裁和独任审判。 |
| 61 | `criminal-procedure-law-2018-a222-p1-root-758` | corrected | permission | 人民检察院 | 建议人民法院适用速裁程序 | high | 建议权限正确；条件删去主体重复，仅保留提起公诉时点。 |
| 62 | `criminal-procedure-law-2018-a223-p0-root-759` | corrected | prohibition | 人民法院 | 适用速裁程序 | medium | 本条是速裁程序排除规则；以禁止模态表达，主体依审理机关补为人民法院，六项情形为择一。 |
| 63 | `criminal-procedure-law-2018-a223-p1-一-760` | corrected | prohibition | 人民法院 | 适用速裁程序 | medium | 第一类是速裁排除事由；原other不准，补禁止模态和法院主体并直接继承主干。 |
| 64 | `criminal-procedure-law-2018-a223-p2-二-761` | corrected | prohibition | 人民法院 | 适用速裁程序 | medium | 未成年被告人是独立排除事由；原继承第一项串联错误，应直接继承root-759。 |
| 65 | `criminal-procedure-law-2018-a223-p3-三-762` | corrected | prohibition | 人民法院 | 适用速裁程序 | medium | 重大社会影响是独立排除事由；补禁止模态并直接继承速裁排除主干。 |
| 66 | `criminal-procedure-law-2018-a223-p4-四-763` | corrected | prohibition | 人民法院 | 适用速裁程序 | medium | 部分被告人对事实、罪名、量刑建议或速裁程序有异议均触发排除；原procedure不准，直接继承主干。 |
| 67 | `criminal-procedure-law-2018-a223-p5-五-764` | corrected | prohibition | 人民法院 | 适用速裁程序 | medium | 未达成附带民事赔偿调解/和解是排除事由，不是liability；清除错误 consequence，直接继承主干。 |
| 68 | `criminal-procedure-law-2018-a223-p6-六-765` | corrected | prohibition | 人民法院 | 适用速裁程序 | medium | 兜底不宜情形同样排除速裁；补禁止模态，阶段由review改为一般，并直接继承主干。 |
| 69 | `criminal-procedure-law-2018-a224-p0-root-766` | corrected | duty | 人民法院 | 听取辩护人的意见和被告人的最后陈述意见 | medium | 本实例只承载判决宣告前听取辩护人意见和被告人最后陈述的义务；送达限制和一般不调查/辩论须另拆程序实例，主体依庭审补为人民法院。 |
| 70 | `criminal-procedure-law-2018-a224-p1-root-767` | corrected | duty | 人民法院 | 当庭宣判 | medium | 当庭宣判义务正确；原条件错抄上一款最后陈述前提，删除对root-766的继承并补速裁条件。 |
| 71 | `criminal-procedure-law-2018-a225-p0-root-768` | corrected | duty | 人民法院 | 在受理后十日以内审结 | high | 主体、动作和期间正确；补速裁程序条件，阶段按审结决定处理。 |
| 72 | `criminal-procedure-law-2018-a225-p0-root-769` | corrected | permission | 人民法院 | 将审理期限延长至十五日 | high | 一年是延长权限的量刑门槛，不是time_scope；真正期间为十五日，并继承基础审结期限。 |
| 73 | `criminal-procedure-law-2018-a226-p0-root-770` | rejected | — | — | — | high | 同span的root-771已承载重新审理义务；本实例action_key只是“追究刑事责任、违背意愿认罪认罚……”的条件残片，没有独立行为，且条件在“或者”处截断。 |
| 74 | `criminal-procedure-law-2018-a226-p0-root-771` | corrected | duty | 人民法院 | 按照本章第一节或者第三节的规定重新审理 | high | 保留重新审理义务，完整恢复四类择一触发事由；原条件在“或者”处截断，不能用残片替代完整规范。 |
| 75 | `criminal-procedure-law-2018-a227-p0-root-772` | corrected | right | 被告人、自诉人和他们的法定代理人 | 用书状或者口头向上一级人民法院上诉 | high | 上诉权主体不是人民法院；补全部三类主体及不服第一审裁判条件，阶段归二审诉讼review。 |
| 76 | `criminal-procedure-law-2018-a227-p0-root-773` | corrected | permission | 被告人的辩护人和近亲属 | 提出上诉 | high | 上诉主体是辩护人和近亲属，不是人民法院；保留被告人同意前提并补上诉对象。 |
| 77 | `criminal-procedure-law-2018-a227-p1-root-774` | corrected | permission | 附带民事诉讼的当事人和他们的法定代理人 | 对地方各级人民法院第一审判决、裁定中的附带民事诉讼部分提出上诉 | high | 附带民事上诉权限主体及范围正确；动作补“提出上诉”，条件保留仅限附带民事部分。 |
| 78 | `criminal-procedure-law-2018-a227-p2-root-775` | corrected | prohibition | 未标明 | 以任何借口剥夺被告人的上诉权 | high | 本句被动禁止任何借口剥夺上诉权，正文未明示禁止主体，保留“未标明”而不猜造具体机关。 |
| 79 | `criminal-procedure-law-2018-a228-p0-root-776` | corrected | duty | 地方各级人民检察院 | 向上一级人民法院提出抗诉 | high | 抗诉义务主体是地方各级人民检察院，不是人民法院；条件删主体尾巴并保留确有错误判断。 |
| 80 | `criminal-procedure-law-2018-a229-p0-root-777` | corrected | right | 被害人及其法定代理人 | 请求人民检察院提出抗诉 | high | 请求抗诉权主体是被害人及其法定代理人，不是人民法院；五日期间补起点和“以内”。 |
| 81 | `criminal-procedure-law-2018-a229-p0-root-778` | corrected | duty | 人民检察院 | 作出是否抗诉的决定并且答复请求人 | high | 决定并答复义务正确；条件删主体重复，期限补“以内”，并继承被害人请求抗诉规范。 |
| 82 | `criminal-procedure-law-2018-a230-p0-root-779` | corrected | procedure | 未标明 | 确定上诉和抗诉的期限 | high | 本条规定两类期限和起算点，应用procedure而非other；判决十日、裁定五日分别保留，第二日是起算点。 |
| 83 | `criminal-procedure-law-2018-a231-p0-root-780` | corrected | duty | 原审人民法院 | 将上诉状连同案卷、证据移送上一级人民法院，并将上诉状副本送交同级人民检察院和对方当事人 | high | 通过原审法院上诉时由原审法院移送并送达；主体明确，条件删主体尾巴，阶段为service。 |
| 84 | `criminal-procedure-law-2018-a231-p1-root-781` | corrected | duty | 第二审人民法院 | 将上诉状交原审人民法院送交同级人民检察院和对方当事人 | high | 直接向第二审法院上诉时由第二审法院交原审法院送交；主体、条件、三日期间均须对应本款。 |
| 85 | `criminal-procedure-law-2018-a232-p0-root-782` | corrected | duty | 地方各级人民检察院 | 通过原审人民法院提出抗诉书，并将抗诉书抄送上一级人民检察院 | high | 抗诉书提出和抄送义务主体是地方各级人民检察院，不是人民法院；阶段归二审抗诉review。 |
| 86 | `criminal-procedure-law-2018-a232-p0-root-783` | corrected | duty | 原审人民法院 | 将抗诉书连同案卷、证据移送上一级人民法院，并将抗诉书副本送交当事人 | high | 原审法院承担抗诉材料移送和副本送达；补本句条件并继承检察院抗诉书规范。 |
| 87 | `criminal-procedure-law-2018-a232-p1-root-784` | corrected | permission | 上级人民检察院 | 向同级人民法院撤回抗诉，并通知下级人民检察院 | high | 撤回抗诉是上级检察院在认为抗诉不当时的权限；原stage=service不准，应为二审抗诉review。 |
| 88 | `criminal-procedure-law-2018-a233-p0-root-785` | corrected | duty | 第二审人民法院 | 就第一审判决认定的事实和适用法律进行全面审查，不受上诉或者抗诉范围的限制 | high | 二审全面审查义务正确；补上诉/抗诉案件条件，动作保留不受范围限制的法律效果。 |
| 89 | `criminal-procedure-law-2018-a233-p1-root-786` | corrected | duty | 第二审人民法院 | 对全案进行审查，一并处理 | high | 部分被告人上诉时二审仍审查全案并一并处理；主体、条件、动作准确，阶段保留review。 |
| 90 | `criminal-procedure-law-2018-a234-p0-root-787` | corrected | duty | 第二审人民法院 | 组成合议庭，开庭审理 | high | 本条是二审开庭的组织与程序义务；补“之一”的择一性质，具体四类案件由分项展开。 |
| 91 | `criminal-procedure-law-2018-a234-p1-一-788` | corrected | duty | 第二审人民法院 | 组成合议庭，开庭审理 | high | 第一项要求事实/证据异议、可能影响定罪量刑和上诉案件三要件；补义务主体动作并直接继承主干。 |
| 92 | `criminal-procedure-law-2018-a234-p2-二-789` | corrected | duty | 第二审人民法院 | 组成合议庭，开庭审理 | high | 死刑上诉案件是二审开庭事由；原other不准，直接继承root-787。 |
| 93 | `criminal-procedure-law-2018-a234-p3-三-790` | corrected | duty | 第二审人民法院 | 组成合议庭，开庭审理 | high | 检察院抗诉案件是二审开庭事由；行为主体是第二审法院而非检察院，直接继承主干。 |
| 94 | `criminal-procedure-law-2018-a234-p4-四-791` | corrected | duty | 第二审人民法院 | 组成合议庭，开庭审理 | high | 兜底开庭事由仍受二审法院开庭义务支配；原主体误为检察院且条件仅“下列”，应直接继承主干。 |
| 95 | `criminal-procedure-law-2018-a234-p5-root-792` | confirmed_correct | duty | 人民法院 | 讯问被告人听取其他当事人、辩护人、诉讼代理人的意见 | high | 第二审法院决定不开庭时应讯问被告人并听取其他诉讼参与人意见：duty、人民法院、动作、条件、review阶段均准确，为独立义务。 |
| 96 | `criminal-procedure-law-2018-a234-p6-root-793` | corrected | permission | 第二审人民法院 | 到案件发生地或者原审人民法院所在地进行开庭审理 | high | 原条件错抄“决定不开庭审理”；本句是开庭地点权限，应改为开庭审理上诉/抗诉案件。 |
| 97 | `criminal-procedure-law-2018-a235-p0-root-794` | corrected | duty | 同级人民检察院 | 派员出席法庭 | high | 出庭义务主体是同级人民检察院；两类案件为择一条件，删去主体尾巴，阶段归二审review。 |
| 98 | `criminal-procedure-law-2018-a235-p0-root-795` | corrected | duty | 第二审人民法院 | 及时通知人民检察院查阅案卷 | high | 通知义务条件仅为决定开庭审理后；原条件错抄上一句出庭条件，阶段service正确并继承二审案件规则。 |
| 99 | `criminal-procedure-law-2018-a235-p0-root-796` | corrected | duty | 人民检察院 | 查阅案卷完毕 | high | 查阅义务条件错抄出庭条件；改为收到二审通知，期限补“以内”，并继承通知规范。 |
| 100 | `criminal-procedure-law-2018-a235-p0-root-797` | corrected | effect | 人民法院 | 将人民检察院查阅案卷的时间不计入审理期限 | medium | 本句是查阅时间不计入审理期限的法律效果；主体按期限计算补为人民法院，并继承查阅义务。 |

## 七、校验记录与限制

- 输入100行，输出100行；norm_id 100/100唯一、顺序与输入完全一致，无遗漏。
- 100/100原quote与normalized条文及inventory span逐字一致；全部region=main、table={}。
- confirmed_correct与rejected的纠正模板、适用性、引文、继承均为null；96条corrected的模板与适用性为完整对象且成对提供。
- 96个corrected_template.id唯一；所有非空corrected_inherited_from均为inventory中存在的完整norm_id，无自引用。
- 本轮只复核分配的100个实例，不推断其他条文或全库同类缺陷发生率；未修改inventory、黄金集、源码、normalized或Lean文件。
