# norm-c045 规范实例复核报告

## 一、范围、版本与方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c045.jsonl`，共 **100** 条，覆盖《中华人民共和国民事诉讼法》（2017年文本）第109—134条，实例尾号300—399。
- 原文依据：`data/normalized/civil-procedure-law-2017.json`。程序化校验结果：**100/100** 的 slice 引文均为对应条文的连续原文，且与 `data/semantic/inventory_v2.json` 的 span.quote、span 偏移完全一致；原引文无需纠错。唯一扩展引文为第119条主干344，用于承载合并后的四项起诉条件。
- 库存核对：slice 的 modality、actor_role、action_key、consequence、stage、priority、conditions、exceptions、time_scope、inherited_from、table 与 inventory 对应字段 **0处差异**；本片100条均为 `region=main`、`table={}`。
- 已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两份报告未直接覆盖民事诉讼法；本片沿用其“对象不得冒充主体、情态词须落在主句、动作不得为残片、触发条件不得丢失、同span重复须拒绝”的复核原则。
- 版本限制：normalized 元数据标记该2017年文本 `official_status=已修改`。本轮只复核分配给本片的2017年条文实例，不把结论外推为对2026年现行有效文本的核验；未使用或猜造外部URL。
- 官方来源：[国家法律法规数据库《中华人民共和国民事诉讼法》](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf856910a05)（normalized 记录取得日期2026-12-11）。
- 未修改 inventory、黄金集、normalized 原文或源码。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 4 |
| corrected | 89 |
| rejected | 7 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 91 |
| medium | 9 |
| low | 0 |

89 个 corrected 实例的字段修正分布（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 36 |
| actor_role | 57 |
| action_key | 60 |
| stage | 40 |
| conditions | 80 |
| exceptions | 4 |
| time_scope | 12 |
| consequence | 26 |
| priority | 4 |
| inherited_from | 45 |
| quote | 1 |
| table | 0 |

## 三、主要缺陷与处理

1. **主体错标**：人民法院的权限/义务被标为“未标明”“人员”“个人”；法律责任主体被标成人民法院；列表项把法人、工作人员、法律文本当作主体。已逐条改为真实义务、权限、责任或禁止主体。
2. **动作残片与整句复述**：清除条号、序号、尾部“被告/人民法院”、“起诉的案件在”等残片；将“依法追究刑事责任”等后果与触发行为分离。
3. **条件中的情态词误触发**：第133条第（二）项“开庭前可以调解”中的“可以”是条件，主句“采取调解方式”是义务；已由 permission 改为 duty。第109条300则由条件“必须到庭……拒不到庭”误生成 duty，已拒绝。
4. **例外作用域**：第122条当事人拒绝调解、第124条第（五）项准许撤诉裁定、第127条级别/专属管辖、第134条国家秘密/个人隐私/法律另有规定均已进入 exceptions，未再自我列入或用“除外”占位。
5. **列表粒度**：第119条四项是起诉要件，拒绝345—348独立成例并并入344；第121条四项是起诉状内容义务，保留352—355并继承351；第111、114条各项是具体受制裁行为，保留为禁止规范并继承主干后果。
6. **拆分建议**：第112条316兼含驳回请求与罚款拘留；第114条320兼含责令履行义务与可处罚款；第120条350兼含原告口头起诉权限与法院记笔录/告知义务。受一实例一行输出限制，本报告以复合义务或主权限承载，并在仲裁清单要求工程侧拆分。
7. **重复/残片拒绝**：300、345—348、368、392共7条。拒绝不是删除法律内容：300/368/392的去向为同句完整实例301/369/393；345—348的去向为344的conditions与扩展引文。

## 四、需工程修复清单

### P0：主体与规则身份

- 责任主体与制裁主体分离：304、307—315、317、319、339等不得继续以人民法院作为刑事责任主体；305保留人民法院为罚款、拘留的制裁主体；328、329的处罚权限主体应为人民法院，对象分别为个人、单位。
- 列表项主体继承：308—313、321—324应分别为诉讼参与人/其他人、有协助义务单位；352—355应为原告；363—369、395—398应为人民法院。
- 拒绝同span残片：300→301、368→369、392→393；345—348→344。

### P1：模态、阶段与条件

- 将`other`泛化改为effect/procedure/duty/power/liability等：330、331、337、339、343、356、362、376、380—382、386、394、398等。
- 阶段校正：送达371、375为service；起诉/受理340—370主要为pre_decision；异议审查379为review；处罚执行303—339相关实例为execution；开庭公开399为review。
- 清除“下列”“除外”等占位条件，补全真实触发：306、320、344、351、355、365、367、370、393等。
- 清理错误继承：335改接333而非334；374接373；375清除法人信息条件；388—391接委托调查语境；395—398直接接394。

### P2：建议新增/拆分实例

- 320：新增 `permission/人民法院/对不履行协助义务的单位予以罚款`，与现有 `duty/责令履行协助义务` 分开。
- 316：拆为 `duty/人民法院/驳回恶意串通诉讼请求`（decision）与 `duty/人民法院/根据情节轻重罚款、拘留`（execution）。
- 350：新增 `duty/人民法院/记入笔录并告知对方当事人`，与原告口头起诉权限分开。
- 326：如数据模型支持，应显式记录拘留对象为单位主要负责人或直接责任人员，而不是只保留抽象条件。

## 五、需仲裁清单

| # | 争点 | 本轮暂定处理 | 涉及实例 |
|---:|---|---|---|
| 1 | 第112条驳回请求与罚款拘留是否必须拆例 | 316暂作复合duty，stage=decision，建议工程拆为两条 | 316 |
| 2 | 第114条“除责令履行协助义务外，并可以罚款”的粒度 | 320先承载duty，罚款权限建议新增实例 | 320 |
| 3 | 第114条拘留对象的省略表达 | 326保留人民法院权限与“单位仍不履行”条件，对象通常理解为主要负责人/直接责任人员 | 326 |
| 4 | 第117条第二款的责任模态与主体 | 339按liability，任何单位和个人为责任主体，后果为刑责或拘留罚款 | 339 |
| 5 | 第118条第三款“另行制定”的主体与模态 | 343按power，制定机关未明示故保留未标明 | 343 |
| 6 | 第119条四项是独立duty还是主干conditions | 拒绝345—348，并入344并扩展引文 | 344—348 |
| 7 | 第120条第二款原告权限与法院义务是否拆例 | 350仅承载口头起诉权限，法院义务建议新增 | 350 |
| 8 | 第124条第（二）项“不得起诉”是独立禁止还是仲裁协议条件 | 364按人民法院告知程序，仲裁协议及不得起诉作为条件内容 | 364 |
| 9 | 第124条第（七）项禁止主体为原告还是法院 | 370按原告禁止重复起诉，法院不予受理作为consequence | 370 |

以上争点均已给出可落地的暂定修正；涉及暂定建模口径的实例多标为medium，拒绝项仍为high。没有实例被留作needs_legal_review。

## 六、已确认正确清单

- `civil-procedure-law-2017-a123-p0-root-357`
- `civil-procedure-law-2017-a123-p0-root-360`
- `civil-procedure-law-2017-a126-p0-root-377`
- `civil-procedure-law-2017-a131-p0-root-387`

## 七、拒绝清单

| norm_id | 理由 |
|---|---|
| `civil-procedure-law-2017-a109-p0-root-300` | 第109条：“必须到庭的被告，经两次传票传唤，无正当理由拒不到庭”是拘传权限的触发条件，不是独立义务；本实例与301同span重复，应拒绝并保留301为完整权限规范。 |
| `civil-procedure-law-2017-a119-p1-一-345` | 第119条第（一）项：“原告是与本案有直接利害关系的公民、法人和其他组织”只是起诉要件，不是独立义务或行为；已并入344的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2017-a119-p2-二-346` | 第119条第（二）项：“有明确的被告”只是起诉要件，不是独立义务或行为；已并入344的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2017-a119-p3-三-347` | 第119条第（三）项：“有具体的诉讼请求和事实、理由”只是起诉要件，不是独立义务或行为；已并入344的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2017-a119-p4-四-348` | 第119条第（四）项：“属于人民法院受理民事诉讼的范围和受诉人民法院管辖”只是起诉要件，不是独立义务或行为；已并入344的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2017-a124-p6-六-368` | 第124条第（六）项：action_key“起诉的案件在”是条件残片，且与369同span；应拒绝，由369承载完整不予受理程序规范。 |
| `civil-procedure-law-2017-a132-p0-root-392` | 第132条：action_key“共同进行诉讼的当事人没有参加诉讼的人民法院”是条件加主体残片，与393同span；应拒绝并保留393。 |

## 八、100条逐条覆盖表

| norm_id | 判定 | 纠正后模态/主体/动作/阶段 | 置信度 | 证据与理由 |
|---|---|---|---:|---|
| `civil-procedure-law-2017-a109-p0-root-300` | rejected | 拒绝独立实例；去向见证据 | high | 第109条：“必须到庭的被告，经两次传票传唤，无正当理由拒不到庭”是拘传权限的触发条件，不是独立义务；本实例与301同span重复，应拒绝并保留301为完整权限规范。 |
| `civil-procedure-law-2017-a109-p0-root-301` | corrected | permission / 人民法院 / 拘传 / execution | high | 第109条：拘传权主体是人民法院；原conditions为空，漏掉必须到庭、两次传票传唤、无正当理由拒不到庭三项要件；stage归入强制措施执行。 |
| `civil-procedure-law-2017-a110-p0-root-302` | corrected | duty / 诉讼参与人和其他人 / 遵守法庭规则 / review | high | 第110条第一款：义务主体条文明示为“诉讼参与人和其他人”，原“未标明”错误；遵守法庭规则属于庭审阶段义务。 |
| `civil-procedure-law-2017-a110-p1-root-303` | corrected | permission / 人民法院 / 予以训诫、责令退出法庭或者予以罚款、拘留 / execution | high | 第110条第二款：主体与权限模态正确；条件应只保留“违反法庭规则”，删除条件中的主体残留；action_key保留训诫、退出法庭、罚款、拘留的选择关系。 |
| `civil-procedure-law-2017-a110-p2-root-304` | corrected | liability / 严重扰乱法庭秩序的人 / 依法追究刑事责任 / execution | high | 第110条第三款：刑事责任主体是实施列举行为并严重扰乱法庭秩序的人，不是人民法院；原action_key整句复述且条件自指，应拆出违法行为与刑事责任。 |
| `civil-procedure-law-2017-a110-p2-root-305` | corrected | penalty / 人民法院 / 予以罚款、拘留 / execution | high | 第110条第三款：“情节较轻”是罚款、拘留的适用条件，并承接同句严重扰乱法庭秩序行为；原条件整句自指，缺前句行为语境。 |
| `civil-procedure-law-2017-a111-p0-root-306` | corrected | permission / 人民法院 / 根据情节轻重予以罚款、拘留 / execution | high | 第111条主干：罚款、拘留权限主体是人民法院；原conditions仅“下列”占位，应落到六项行为择一触发。 |
| `civil-procedure-law-2017-a111-p0-root-307` | corrected | liability / 诉讼参与人或者其他人 / 依法追究刑事责任 / execution | high | 第111条主干：刑事责任主体是实施列举行为的诉讼参与人或者其他人，不是人民法院；条件应保留违法行为与“构成犯罪”，不能把罚款权限结果作为刑责条件。 |
| `civil-procedure-law-2017-a111-p1-一-308` | corrected | prohibition / 诉讼参与人或者其他人 / 伪造、毁灭重要证据，妨碍人民法院审理案件 / execution | high | 第111条第（一）项：该项是受制裁的特定行为，不是以人民法院为行为主体的other/procedure；应去除序号，主体为实施该行为者，并继承主干罚款、拘留及刑责后果。 |
| `civil-procedure-law-2017-a111-p2-二-309` | corrected | prohibition / 诉讼参与人或者其他人 / 以暴力、威胁、贿买方法阻止证人作证或者指使、贿买、胁迫他人作伪证 / execution | high | 第111条第（二）项：该项是受制裁的特定行为，不是以人民法院为行为主体的other/procedure；应去除序号，主体为实施该行为者，并继承主干罚款、拘留及刑责后果。 |
| `civil-procedure-law-2017-a111-p3-三-310` | corrected | prohibition / 诉讼参与人或者其他人 / 隐藏、转移、变卖、毁损已被查封、扣押的财产或者已被清点并责令其保管的财产，转移已被冻结的财产 / execution | high | 第111条第（三）项：该项是受制裁的特定行为，不是以人民法院为行为主体的other/procedure；应去除序号，主体为实施该行为者，并继承主干罚款、拘留及刑责后果。 |
| `civil-procedure-law-2017-a111-p4-四-311` | corrected | prohibition / 诉讼参与人或者其他人 / 对司法工作人员、诉讼参加人、证人、翻译人员、鉴定人、勘验人、协助执行的人进行侮辱、诽谤、诬陷、殴打或者打击报复 / execution | high | 第111条第（四）项：该项是受制裁的特定行为，不是以人民法院为行为主体的other/procedure；应去除序号，主体为实施该行为者，并继承主干罚款、拘留及刑责后果。 |
| `civil-procedure-law-2017-a111-p5-五-312` | corrected | prohibition / 诉讼参与人或者其他人 / 以暴力、威胁或者其他方法阻碍司法工作人员执行职务 / execution | high | 第111条第（五）项：该项是受制裁的特定行为，不是以人民法院为行为主体的other/procedure；应去除序号，主体为实施该行为者，并继承主干罚款、拘留及刑责后果。 |
| `civil-procedure-law-2017-a111-p6-六-313` | corrected | prohibition / 负有履行生效判决、裁定义务的当事人 / 拒不履行人民法院已经发生法律效力的判决、裁定 / execution | high | 第111条第（六）项：该项是受制裁的特定行为，不是以人民法院为行为主体的other/procedure；应去除序号，主体为实施该行为者，并继承主干罚款、拘留及刑责后果。 |
| `civil-procedure-law-2017-a111-p7-root-314` | corrected | permission / 人民法院 / 对其主要负责人或者直接责任人员予以罚款、拘留 / execution | high | 第111条第二款：罚款、拘留权限主体是人民法院，对象是单位主要负责人或直接责任人员；条件应保留单位有前款行为之一，并继承主干。 |
| `civil-procedure-law-2017-a111-p7-root-315` | corrected | liability / 单位的主要负责人或者直接责任人员 / 依法追究刑事责任 / execution | high | 第111条第二款：刑事责任主体是单位主要负责人或直接责任人员，不是人民法院；条件应保留单位违法行为与构成犯罪，删除罚款、拘留结果。 |
| `civil-procedure-law-2017-a112-p0-root-316` | corrected | duty / 人民法院 / 驳回其请求，并根据情节轻重予以罚款、拘留 / decision | medium | 第112条：义务主体是人民法院；原条件末尾混入主体。同句兼含驳回请求（decision）与罚款、拘留（execution），受一实例一行限制暂作复合义务，建议工程拆为两条。 |
| `civil-procedure-law-2017-a112-p0-root-317` | corrected | liability / 恶意串通的当事人 / 依法追究刑事责任 / execution | high | 第112条：刑事责任主体是恶意串通的当事人，不是人民法院；条件应保留完整触发行为并增加“构成犯罪”，删除罚款、拘留结果。 |
| `civil-procedure-law-2017-a113-p0-root-318` | corrected | duty / 人民法院 / 根据情节轻重予以罚款、拘留 / execution | high | 第113条：主体、义务模态与动作正确；条件应删除末尾“人民法院”主体残留，完整保留恶意串通及逃避履行义务两项要件。 |
| `civil-procedure-law-2017-a113-p0-root-319` | corrected | liability / 实施恶意串通逃避履行义务行为的被执行人及他人 / 依法追究刑事责任 / execution | high | 第113条：刑事责任主体是实施恶意串通逃避履行义务的被执行人及他人，不是人民法院；应承接完整违法行为并增加“构成犯罪”。 |
| `civil-procedure-law-2017-a114-p0-root-320` | corrected | duty / 人民法院 / 责令有协助义务的单位履行协助义务 / execution | medium | 第114条主干：“除责令其履行协助义务外”是强制前置义务，“并可以予以罚款”才是许可；原实例仅保留许可且条件为“下列”。本行先承载责令履行义务，另建议新增permission实例承载罚款。 |
| `civil-procedure-law-2017-a114-p1-一-321` | corrected | prohibition / 有义务协助调查、执行的单位 / 拒绝或者妨碍人民法院调查取证 / investigation | high | 第114条第（一）项：该项是有协助义务单位的受制裁行为，不是人民法院的other；去序号并保留完整行为，主体改单位，阶段按调查或执行区分。 |
| `civil-procedure-law-2017-a114-p2-二-322` | corrected | prohibition / 有义务协助调查、执行的单位 / 接到人民法院协助执行通知书后拒不协助查询、扣押、冻结、划拨、变价财产 / execution | high | 第114条第（二）项：该项是有协助义务单位的受制裁行为，不是人民法院的other；去序号并保留完整行为，主体改单位，阶段按调查或执行区分。 |
| `civil-procedure-law-2017-a114-p3-三-323` | corrected | prohibition / 有义务协助调查、执行的单位 / 接到人民法院协助执行通知书后拒不协助扣留被执行人的收入、办理有关财产权证照转移手续、转交有关票证、证照或者其他财产 / execution | high | 第114条第（三）项：该项是有协助义务单位的受制裁行为，不是人民法院的other；去序号并保留完整行为，主体改单位，阶段按调查或执行区分。 |
| `civil-procedure-law-2017-a114-p4-四-324` | corrected | prohibition / 有义务协助调查、执行的单位 / 其他拒绝协助执行 / execution | high | 第114条第（四）项：该项是有协助义务单位的受制裁行为，不是人民法院的other；去序号并保留完整行为，主体改单位，阶段按调查或执行区分。 |
| `civil-procedure-law-2017-a114-p5-root-325` | corrected | permission / 人民法院 / 对其主要负责人或者直接责任人员予以罚款 / execution | high | 第114条第二款：罚款权限主体是人民法院，对象是单位主要负责人或直接责任人员；条件应保留“单位有前款行为之一”，并继承主干。 |
| `civil-procedure-law-2017-a114-p5-root-326` | corrected | permission / 人民法院 / 予以拘留 / execution | medium | 第114条第二款：拘留权限以“仍不履行协助义务”为条件；原文省略了拘留对象，按同款语境通常理解为单位主要负责人或直接责任人员，建议法律/建模小组确认对象字段。 |
| `civil-procedure-law-2017-a114-p5-root-327` | corrected | permission / 人民法院 / 向监察机关或者有关机关提出予以纪律处分的司法建议 / execution | high | 第114条第二款：司法建议权限主体是人民法院；条件应为“仍不履行协助义务”，不能仅写“对仍不履行协助义务的”而不说明适用事件。 |
| `civil-procedure-law-2017-a115-p0-root-328` | corrected | penalty / 人民法院 / 对个人处以十万元以下罚款 / execution | high | 第115条第一款：这是人民法院对个人适用罚款的金额上限，不是个人自身的行为；原actor=个人、action含条号，应改为处罚权限主体人民法院并明确罚款对象与上限。 |
| `civil-procedure-law-2017-a115-p0-root-329` | corrected | penalty / 人民法院 / 对单位处以五万元以上一百万元以下罚款 / execution | high | 第115条第一款：单位罚款上限规范主体是人民法院，适用对象是单位；原actor误为个人，动作应保留完整区间。 |
| `civil-procedure-law-2017-a115-p1-root-330` | corrected | effect / 被拘留的人 / 拘留期限为十五日以下 / execution | high | 第115条第二款：该句确定拘留期限的法律效果，不是个人义务；modality改为effect，time_scope保留“十五日以下”。 |
| `civil-procedure-law-2017-a115-p2-root-331` | corrected | duty / 人民法院 / 将拘留的人交公安机关看管 / execution | high | 第115条第三款：交付看管是人民法院的强制程序义务，原other过泛；动作应明确“交公安机关看管”的对象。 |
| `civil-procedure-law-2017-a115-p2-root-332` | corrected | permission / 人民法院 / 决定提前解除拘留 / execution | high | 第115条第三款：提前解除权限主体是人民法院；条件应删除末尾主体残留，并保留拘留期间、承认并改正错误两项要件。 |
| `civil-procedure-law-2017-a116-p0-root-333` | corrected | duty / 人民法院 / 经院长批准拘传、罚款、拘留 / decision | high | 第116条第一款：批准权的适用主体是人民法院，原“未标明”且action仅“经院长批准”缺对象；批准属于强制措施决定阶段。 |
| `civil-procedure-law-2017-a116-p1-root-334` | corrected | duty / 人民法院 / 发拘传票 / execution | high | 第116条第二款：拘传票义务主体是人民法院；继承院长批准规则正确，条件应明确适用于实施拘传。 |
| `civil-procedure-law-2017-a116-p2-root-335` | corrected | duty / 人民法院 / 对罚款、拘留使用决定书 / decision | high | 第116条第三款：决定书义务主体是人民法院；原action仅“用决定书”缺对象，inherited_from错接拘传票规则，应回到院长批准主干。 |
| `civil-procedure-law-2017-a116-p2-root-336` | corrected | permission / 对罚款、拘留决定不服的人 / 向上一级人民法院申请复议一次 / review | high | 第116条第三款：复议权限主体是对罚款、拘留决定不服的人，不是未标明；条件应明确决定类型，阶段为review。 |
| `civil-procedure-law-2017-a116-p2-root-337` | corrected | procedure / 人民法院 / 复议期间不停止执行 / execution | high | 第116条第三款：这是复议期间继续执行的程序效果，不是other；主体为执行原决定的人民法院，time_scope应明确复议期间。 |
| `civil-procedure-law-2017-a117-p0-root-338` | corrected | duty / 人民法院 / 决定采取对妨害民事诉讼的强制措施 / decision | high | 第117条第一款：强制措施决定权专属人民法院，原“未标明”不准；action应把“由人民法院决定”改为完整决定行为，阶段为decision。 |
| `civil-procedure-law-2017-a117-p0-root-339` | corrected | liability / 任何单位和个人 / 依法追究刑事责任或者予以拘留、罚款 / execution | medium | 第117条第二款：这是违法追债行为的责任规范，不是任何单位和个人自行追究责任的duty；actor保留责任主体，动作与后果为刑责或拘留、罚款。 |
| `civil-procedure-law-2017-a118-p0-root-340` | corrected | duty / 当事人 / 按照规定交纳案件受理费 / pre_decision | high | 第118条第一款：交纳受理费是当事人起诉阶段的义务；原stage=review不准确，应为pre_decision。 |
| `civil-procedure-law-2017-a118-p0-root-341` | corrected | duty / 当事人 / 按照规定交纳其他诉讼费用 / pre_decision | high | 第118条第一款：财产案件交纳其他诉讼费用也是义务，不是procedure；条件应保留“财产案件”，阶段为起诉/受理前。 |
| `civil-procedure-law-2017-a118-p1-root-342` | corrected | permission / 当事人 / 按照规定向人民法院申请缓交、减交或者免交 / pre_decision | high | 第118条第二款：权限主体、动作与困难条件正确；stage应由review改为诉讼费用申请所在的起诉/受理前阶段。 |
| `civil-procedure-law-2017-a118-p2-root-343` | corrected | power / 未标明 / 另行制定收取诉讼费用的办法 / general | medium | 第118条第三款：这是授权另行制定收费办法的规范，不是当事人的程序动作；条文未明示制定机关，actor保留“未标明”，modality改为power。 |
| `civil-procedure-law-2017-a119-p0-root-344` | corrected | duty / 原告 / 具备起诉条件 / pre_decision | medium | 第119条：起诉条件义务主体是原告；原action仅“符合下列条件”、条件仅“下列”。四项均为起诉要件而非独立行为规范，故并入主干并扩展引文；345—348拒绝独立成例。 |
| `civil-procedure-law-2017-a119-p1-一-345` | rejected | 拒绝独立实例；去向见证据 | high | 第119条第（一）项：“原告是与本案有直接利害关系的公民、法人和其他组织”只是起诉要件，不是独立义务或行为；已并入344的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2017-a119-p2-二-346` | rejected | 拒绝独立实例；去向见证据 | high | 第119条第（二）项：“有明确的被告”只是起诉要件，不是独立义务或行为；已并入344的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2017-a119-p3-三-347` | rejected | 拒绝独立实例；去向见证据 | high | 第119条第（三）项：“有具体的诉讼请求和事实、理由”只是起诉要件，不是独立义务或行为；已并入344的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2017-a119-p4-四-348` | rejected | 拒绝独立实例；去向见证据 | high | 第119条第（四）项：“属于人民法院受理民事诉讼的范围和受诉人民法院管辖”只是起诉要件，不是独立义务或行为；已并入344的conditions及完整引文，避免同条重复。 |
| `civil-procedure-law-2017-a120-p0-root-349` | corrected | duty / 原告 / 向人民法院递交起诉状并按照被告人数提出副本 / pre_decision | high | 第120条第一款：递交起诉状义务主体是原告，原“未标明”错误；阶段为起诉/受理前。 |
| `civil-procedure-law-2017-a120-p1-root-350` | corrected | permission / 原告 / 口头起诉 / pre_decision | medium | 第120条第二款：可以口头起诉的权限主体是原告；原action把人民法院记入笔录、告知对方当事人的义务混入。本行承载原告权限，法院义务建议另拆实例。 |
| `civil-procedure-law-2017-a121-p0-root-351` | corrected | duty / 原告 / 在起诉状中记明法定事项 / pre_decision | high | 第121条主干：记明义务主体是原告，原“未标明”且条件仅“下列”；action应明确在起诉状中记明事项。 |
| `civil-procedure-law-2017-a121-p1-一-352` | corrected | duty / 原告 / 在起诉状中记明原告的身份信息：自然人的姓名、性别、年龄、民族、职业、工作单位、住所、联系方式，或者法人、其他组织的名称、住所和法定代表人或者主要负责人的姓名、职务、联系方式 / pre_decision | high | 第121条第（一）项：这是原告对起诉状内容的具体义务，不是以法人为主体的other；去序号并补“在起诉状中记明”，继承主干。 |
| `civil-procedure-law-2017-a121-p2-二-353` | corrected | duty / 原告 / 在起诉状中记明被告的身份信息：自然人的姓名、性别、工作单位、住所等信息，或者法人、其他组织的名称、住所等信息 / pre_decision | high | 第121条第（二）项：记载被告信息的义务主体是原告，不是法人；去序号并补动作，继承起诉状记载主干。 |
| `civil-procedure-law-2017-a121-p3-三-354` | corrected | duty / 原告 / 在起诉状中记明诉讼请求和所根据的事实与理由 / pre_decision | high | 第121条第（三）项：该是原告诉请内容的具体记载义务，原other/法人错误；去序号并继承主干。 |
| `civil-procedure-law-2017-a121-p4-四-355` | corrected | duty / 原告 / 在起诉状中记明证据和证据来源以及证人姓名和住所 / pre_decision | high | 第121条第（四）项：证据记载义务主体是原告；原conditions仅“下列”且主体误为法人，应去序号、补动作并继承主干。 |
| `civil-procedure-law-2017-a122-p0-root-356` | corrected | duty / 人民法院 / 先行调解 / pre_decision | high | 第122条：先行调解是人民法院在适宜调解时的程序义务，不是当事人的other；条件与“当事人拒绝调解”例外应分离，删除条号和整句自指。 |
| `civil-procedure-law-2017-a123-p0-root-357` | confirmed_correct | 维持原实例 | high | 第123条第一款：人民法院保障当事人起诉权利的义务、主体、动作与general阶段均正确；quote与inventory span一致。 |
| `civil-procedure-law-2017-a123-p0-root-358` | corrected | duty / 人民法院 / 受理符合本法第一百一十九条的起诉 / pre_decision | high | 第123条第二款：受理义务主体与条件正确；action应明确受理对象，阶段为起诉/受理前而非general。 |
| `civil-procedure-law-2017-a123-p0-root-359` | corrected | duty / 人民法院 / 在七日内立案并通知当事人 / pre_decision | high | 第123条第三款：立案义务主体、条件正确；stage由investigation改为受理阶段，time_scope完整为“七日内”。 |
| `civil-procedure-law-2017-a123-p0-root-360` | confirmed_correct | 维持原实例 | high | 第123条第四款：不符合起诉条件时七日内作出不予受理裁定，主体、动作、decision阶段及time_scope=七日均成立；quote准确。 |
| `civil-procedure-law-2017-a123-p0-root-361` | corrected | permission / 原告 / 提起上诉 / review | high | 第123条第五款：上诉权限主体是原告，不是人民法院；条件应明确不予受理裁定，阶段为review。 |
| `civil-procedure-law-2017-a124-p0-root-362` | corrected | procedure / 人民法院 / 分别情形处理起诉 / pre_decision | high | 第124条主干：这是人民法院分别处理起诉的程序规范，不是other；去条号并将阶段定为受理前。 |
| `civil-procedure-law-2017-a124-p1-一-363` | corrected | procedure / 人民法院 / 告知原告提起行政诉讼 / pre_decision | high | 第124条第（一）项：主体与程序模态正确；去序号，条件保留行政诉讼受案范围，并继承处理起诉主干。 |
| `civil-procedure-law-2017-a124-p2-二-364` | corrected | procedure / 人民法院 / 告知原告向仲裁机构申请仲裁 / pre_decision | medium | 第124条第（二）项：主动作是人民法院告知申请仲裁；“不得向人民法院起诉”是仲裁协议效力的条件内容，不是以当事人为主体的独立禁止实例。去序号并继承主干。 |
| `civil-procedure-law-2017-a124-p3-三-365` | corrected | duty / 人民法院 / 告知原告向有关机关申请解决 / pre_decision | high | 第124条第（三）项：义务主体是人民法院，不是“法律”；条件应保留其他机关处理争议，而非“下列”。 |
| `civil-procedure-law-2017-a124-p4-四-366` | corrected | procedure / 人民法院 / 告知原告向有管辖权的人民法院起诉 / pre_decision | high | 第124条第（四）项：程序主体是人民法院；去序号并保留不属于本院管辖条件，继承主干。 |
| `civil-procedure-law-2017-a124-p5-五-367` | corrected | procedure / 人民法院 / 告知原告申请再审 / pre_decision | high | 第124条第（五）项：主体是人民法院，不是“法律”；动作去序号，生效力裁判后再起诉为条件，准许撤诉裁定除外应入exceptions。 |
| `civil-procedure-law-2017-a124-p6-六-368` | rejected | 拒绝独立实例；去向见证据 | high | 第124条第（六）项：action_key“起诉的案件在”是条件残片，且与369同span；应拒绝，由369承载完整不予受理程序规范。 |
| `civil-procedure-law-2017-a124-p6-六-369` | corrected | procedure / 人民法院 / 对在不得起诉期限内起诉的案件不予受理 / decision | high | 第124条第（六）项：这是人民法院对期限内起诉不予受理的程序规范，不是以“法律”为主体的prohibition；保留法定禁诉期与期间内起诉两项条件。 |
| `civil-procedure-law-2017-a124-p7-七-370` | corrected | prohibition / 原告 / 在六个月内无新情况、新理由又起诉 / pre_decision | medium | 第124条第（七）项：该条限制的是原告在特定期限内无新情况、新理由重复起诉，不是“法律”作为主体；条件保留案件类型，后果为不予受理。 |
| `civil-procedure-law-2017-a125-p0-root-371` | corrected | duty / 人民法院 / 在立案之日起五日内将起诉状副本发送被告 / service | high | 第125条首句：发送起诉状副本是人民法院的送达义务；原action尾部多出“被告”，time_scope混入被告答辩期，阶段应为service。 |
| `civil-procedure-law-2017-a125-p0-root-372` | corrected | duty / 被告 / 在收到之日起十五日内提出答辩状 / pre_decision | high | 第125条首句：答辩义务主体是被告，不是人民法院；time_scope只保留收到之日起十五日，并继承起诉状副本送达语境。 |
| `civil-procedure-law-2017-a125-p0-root-373` | corrected | duty / 被告 / 在答辩状中记明被告的姓名、性别、年龄、民族、职业、工作单位、住所、联系方式 / pre_decision | high | 第125条第二句：答辩状记载义务主体是被告；原actor=人民法院错误，动作应明确在答辩状中记明。 |
| `civil-procedure-law-2017-a125-p0-root-374` | corrected | duty / 被告 / 在答辩状中记明法人或者其他组织的名称、住所和法定代表人或者主要负责人的姓名、职务、联系方式 / pre_decision | high | 第125条第二句：这是被告答辩状内容义务的延续，不是以法人为主体的other；主体为被告，条件明确法人或其他组织被告。 |
| `civil-procedure-law-2017-a125-p0-root-375` | corrected | duty / 人民法院 / 在收到答辩状之日起五日内将答辩状副本发送原告 / service | high | 第125条第三句：发送答辩状副本是人民法院送达义务；原错误继承法人信息条件，应清空conditions并保留完整时间范围。 |
| `civil-procedure-law-2017-a125-p1-root-376` | corrected | procedure / 人民法院 / 不影响审理 / investigation | high | 第125条第二款：这是被告不答辩不影响法院审理的程序效果，不是other；条件只保留不提出答辩状，完整效果放入consequence。 |
| `civil-procedure-law-2017-a126-p0-root-377` | confirmed_correct | 维持原实例 | high | 第126条：人民法院对决定受理案件负有告知诉讼权利义务的义务，条件、动作、pre_decision阶段与quote均正确。 |
| `civil-procedure-law-2017-a127-p0-root-378` | corrected | duty / 当事人 / 在提交答辩状期间提出管辖权异议 / pre_decision | high | 第127条首句：提出管辖异议的义务主体是当事人，不是人民法院；time_scope应明确提交答辩状期间，阶段为受理后准备阶段。 |
| `civil-procedure-law-2017-a127-p0-root-379` | corrected | duty / 人民法院 / 审查当事人提出的管辖权异议 / review | high | 第127条第二款：审查义务主体是人民法院；原action仅“审查”缺对象，阶段应为异议审查。 |
| `civil-procedure-law-2017-a127-p0-root-380` | corrected | duty / 人民法院 / 裁定将案件移送有管辖权的人民法院 / decision | high | 第127条第三款：异议成立时法院应裁定移送，原other过泛；动作去条件重复，继承审查规则。 |
| `civil-procedure-law-2017-a127-p0-root-381` | corrected | duty / 人民法院 / 裁定驳回管辖权异议 / decision | high | 第127条第三款：异议不成立时法院应裁定驳回，原other过泛；动作与条件分离并继承审查规则。 |
| `civil-procedure-law-2017-a127-p1-root-382` | corrected | effect / 当事人 / 视为受诉人民法院有管辖权 / pre_decision | high | 第127条第二款：这是应诉答辩产生的管辖效果，不是other；未提异议与应诉答辩为两项条件，级别/专属管辖例外应入exceptions。 |
| `civil-procedure-law-2017-a128-p0-root-383` | corrected | duty / 人民法院 / 在三日内告知当事人 / pre_decision | high | 第128条：告知义务主体是人民法院，不是“人员”；原conditions与time_scope正确，补正主体即可。 |
| `civil-procedure-law-2017-a129-p0-root-384` | corrected | duty / 审判人员 / 认真审核诉讼材料并调查收集必要的证据 / investigation | high | 第129条：义务主体条文明示为审判人员，原“人员”过泛；动作应保留审核材料与调查收集证据两项内容。 |
| `civil-procedure-law-2017-a130-p0-root-385` | corrected | duty / 人民法院派出的调查人员 / 向被调查人出示证件 / investigation | high | 第130条第一款：出示证件义务由人民法院派出的调查人员履行，不是抽象的人民法院；条件保留调查语境。 |
| `civil-procedure-law-2017-a130-p1-root-386` | corrected | duty / 被调查人、调查人 / 在调查笔录上签名或者盖章 / investigation | high | 第130条第二款：签名/盖章义务主体是被调查人与调查人，原other/人民法院错误；条件保留校阅后这一时点。 |
| `civil-procedure-law-2017-a131-p0-root-387` | confirmed_correct | 维持原实例 | high | 第131条第一款：人民法院在必要时可以委托外地人民法院调查，权限主体、动作、条件与investigation阶段均正确。 |
| `civil-procedure-law-2017-a131-p1-root-388` | corrected | duty / 人民法院 / 提出明确的项目和要求 / investigation | high | 第131条第二款：委托调查时提出明确项目和要求是人民法院的义务；原错误继承“在必要时”而未表明委托语境，应补继承387。 |
| `civil-procedure-law-2017-a131-p1-root-389` | corrected | permission / 受委托人民法院 / 主动补充调查 / investigation | high | 第131条第二款：主动补充调查权限主体是受委托人民法院；原条件“人民法院在必要时”错承委托方语境，应改为接受委托调查。 |
| `civil-procedure-law-2017-a131-p2-root-390` | corrected | duty / 受委托人民法院 / 在三十日内完成调查 / investigation | high | 第131条第三款：完成调查义务主体是受委托人民法院；time_scope应保留收到委托书后的完整起算口径。 |
| `civil-procedure-law-2017-a131-p2-root-391` | corrected | duty / 受委托人民法院 / 在上述期限内函告委托人民法院 / investigation | high | 第131条第三款：函告义务主体是受委托人民法院；原时间范围为空，应承接390的三十日期限，条件明确因故不能完成。 |
| `civil-procedure-law-2017-a132-p0-root-392` | rejected | 拒绝独立实例；去向见证据 | high | 第132条：action_key“共同进行诉讼的当事人没有参加诉讼的人民法院”是条件加主体残片，与393同span；应拒绝并保留393。 |
| `civil-procedure-law-2017-a132-p0-root-393` | corrected | duty / 人民法院 / 通知其参加诉讼 / service | high | 第132条：通知义务主体是人民法院；原conditions为空，漏掉必须共同诉讼当事人未参加诉讼这一触发条件。 |
| `civil-procedure-law-2017-a133-p0-root-394` | corrected | procedure / 人民法院 / 分别情形处理受理的案件 / pre_decision | high | 第133条主干：这是人民法院对受理案件分别处理的程序规范，不是other；去条号并明确受理案件语境。 |
| `civil-procedure-law-2017-a133-p1-一-395` | corrected | permission / 人民法院 / 转入督促程序 / pre_decision | high | 第133条第（一）项：转入督促程序权限主体是人民法院，不是当事人；条件保留无争议与符合督促程序条件，继承主干。 |
| `civil-procedure-law-2017-a133-p2-二-396` | corrected | duty / 人民法院 / 采取调解方式及时解决纠纷 / pre_decision | high | 第133条第（二）项：“可以调解”是条件，不是权限谓语；主句要求人民法院采取调解方式解决纠纷，故为duty而非permission，主体也不是当事人。 |
| `civil-procedure-law-2017-a133-p3-三-397` | corrected | procedure / 人民法院 / 根据案件情况确定适用简易程序或者普通程序 / pre_decision | high | 第133条第（三）项：程序确定主体是人民法院，不是当事人；去序号，将“根据案件情况”并入动作而非伪条件。 |
| `civil-procedure-law-2017-a133-p4-四-398` | corrected | procedure / 人民法院 / 通过要求当事人交换证据等方式明确争议焦点 / pre_decision | high | 第133条第（四）项：明确争议焦点是人民法院的审前程序，不是当事人的other；去序号并保留需要开庭审理条件。 |
| `civil-procedure-law-2017-a134-p0-root-399` | corrected | duty / 人民法院 / 公开进行 / review | high | 第134条第一款：公开审理义务主体是人民法院；原conditions混入但书，exceptions仅截取“法律另有规定的以外，应当公开进行”。应拆分三项例外，阶段归入开庭审理。 |

## 九、与历史缺陷报告的交叉核对

- `major-defects`揭示的“需要误作duty、对象作主体、根据/并残片、责任触发丢失”在本片有同型表现：304/307/317/319的责任主体错标，396把条件中的“可以”误作权限，300/368/392为条件或连接残片。均已在本片修正或拒绝。
- `skipped-fragments`报告涉及的15份文档不含民事诉讼法；inventory中本文件 `skipped_fragments=[]`，本片也全部为正文区域，故无需恢复附件/表格碎片。
- 本轮只覆盖分配的100条，不推断全库错误率；所有修正以 `norm-c045.jsonl` 的完整 corrected_template / corrected_applicability 为准。
