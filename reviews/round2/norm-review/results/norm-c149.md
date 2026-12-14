# norm-c149 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c149.jsonl](<reviews/round2/norm-review/slices-compact/norm-c149.jsonl>) 全部 **100** 个实例，norm_id 尾号 **898—997**，覆盖《中华人民共和国刑事诉讼法》（2018修正）第 **263—293** 条中本切片所含全部分句、款项和枚举项。
- 原文依据：[criminal-procedure-law-2018.json:3519–3906](<data/normalized/criminal-procedure-law-2018.json#L3519-L3906>)。程序校验确认 **100/100 quote 与对应条文连续原文逐字一致，且与 inventory span 一致**，因此所有 `corrected_quote` 均为 `null`。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`，107份文档、26,878个规范；目标文档 `criminal-procedure-law-2018` 有1,048个规范、0个 skipped fragment。100/100 norm_id 唯一匹配，compact 切片的 template、applicability、span、inherited_from、table 与 inventory 一致（conditions/exceptions 仅存储形式不同）。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法第80—95条和立法法第111条，不直接涉及本片；沿用其“对象不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、权限不得误作义务、枚举项不得错误串联”的口径。skipped-fragments 未列出刑事诉讼法，本片100条均为 `region=main`、`table={}`，无表格或附件恢复问题。
- 交叉核对：同法2012版对应第252—279条的既有复核 [norm-c138.jsonl](<reviews/round2/norm-review/results/norm-c138.jsonl>)、[norm-c139.jsonl](<reviews/round2/norm-review/results/norm-c139.jsonl>) 用于校验平行条款的模态、主体和阶段口径；最终判断均以2018年 normalized 原文为准。
- 官方法源：国家法律法规数据库 [《中华人民共和国刑事诉讼法》](<https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d1b81b01351>)，URL 取自 normalized 元数据，未猜造。
- 总体结论：**confirmed_correct 5，corrected 94，rejected 1，needs_legal_review 0**。置信度 **high 88，medium 12，low 0**。全部100条已覆盖；无待法律仲裁事项。

## 二、判定口径

1. **模态**：职权/程序配置用 `procedure`；“应当/必须”用 `duty`；“不得/不公开”用 `prohibition`；“有权”用 `right`；“可以”用 `permission`；刑期不计入等法律效果用 `effect`；方针原则保留 `other`。
2. **主体**：只把实际义务、权限、权利或程序主体写入 `actor_role`。罪犯、罪犯家属、被追诉对象、法律文件、鉴定对象等不得替代机关主体；原文未明示且不能可靠推断时保留“未标明”。
3. **动作**：`action_key` 去除条号、项号、主体尾巴、连接词残片和条件整句，保留可验证行为及对象；`action_text` 保留当前2018库存的完整原文引文。
4. **条件与继承**：真实触发要件拆开并列；列表项直接继承条主干，不在枚举项之间串联。否定式条件使用 `polarity=negative`，但书和排除情形进入 `exceptions` 或 `priority=exception`。
5. **时间与阶段**：十日、二十日、一个月、考验期等进入 `time_scope`；二年死缓、三个月剩余刑期、一年/三年/五年/七年有期徒刑以下等适用阈值进入 conditions，不当作程序期间。阶段按决定、执行、审判/复议、文书送达、侦查、决定前和通用程序区分。
6. **拆分/合并/拒绝**：同句不同主体或不同义务保留分例；纯重复误拆拒绝；受100个 norm_id 约束，复合程序可在单行内完整保留，并在证据中注明工程上可继续拆分。
7. **quote/table**：100/100 引文准确，全部 `table={}` 且正确；无 `corrected_quote` 非空行。

## 三、裁决与字段统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 5 |
| corrected | 94 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **88**，medium **12**，low **0**。

修正后模态分布（仅94条 corrected）：duty=53、permission=22、procedure=12、prohibition=3、effect=2、other=1、right=1。

修正后阶段分布（仅94条 corrected）：execution=37、decision=18、general=16、review=12、service=6、investigation=3、pre_decision=2。

| 字段 | 修正实例数 | 主要问题 |
|---|---:|---|
| conditions | 86 | “下列”占位、整句自指、跨款污染、主体尾巴、阈值/期限错置 |
| actor_role | 59 | 未标明、对象/文件/泛称人员替代实际机关，复合主体遗漏 |
| action_key | 47 | 条号/项号、条件整句、连接词残片、动作对象不完整 |
| inherited_from | 44 | 列表项串联、错误跨句继承、真实主干依赖遗漏 |
| stage | 38 | execution/service/decision/review/general 混用 |
| modality | 29 | other/procedure/permission/duty/effect 等不够精确 |
| time_scope | 12 | 漏起算点、把实体阈值当时限、立即/及时等履行要求 |
| exceptions | 2 | 但书仅剩“除外”或剩余规则未进入例外 |
| priority | 2 | 但书许可与排除情形未标识 exception |
| quote | 0 | 100/100逐字准确 |
| table | 0 | 全部为空且正确 |

### 3.1 确认正确（5条）

- `criminal-procedure-law-2018-a271-p0-root-933`：不能抗拒灾祸且缴纳困难时，人民法院裁定延期、减少或免除罚金的许可及条件正确。
- `criminal-procedure-law-2018-a274-p0-root-939`：人民检察院提出纠正意见的主体、动作、二十日期限和决定阶段正确。
- `criminal-procedure-law-2018-a279-p0-root-947`：未成年人社会调查的复合主体、许可、调查阶段和“根据情况”条件正确。
- `criminal-procedure-law-2018-a282-p2-root-962`：异议触发人民检察院作出起诉决定，主体、动作、阶段和条件正确。
- `criminal-procedure-law-2018-a283-p0-root-964`：监护人加强管教并配合监督考察的义务正确。

### 3.2 拒绝（1条）

- `criminal-procedure-law-2018-a292-p0-root-994`：与root-993同条同span。原文只有一项“应当通过A或者B送达”的义务，不存在第二个“可以”；本实例动作以“的”开头，是同一送达义务的错误重复拆分，拒绝并由root-993承载完整义务。

## 四、关键法律裁决

1. **第263—264条死刑及刑罚交付执行**：报告、通知家属、送达法律文书均属执行阶段；主体分别为交付执行的人民法院、执行机关、公安机关、看守所。二年死缓不是程序期限，三个月剩余刑期是看守所代为执行的适用条件。
2. **第265条暂予监外执行**：主干及三项情形均为决定/批准机关的 `permission`，列表项直接继承root-907；无期徒刑仅限前款第二项情形。社会危险性/自伤自残禁止保外就医，诊断证明由省级政府指定医院出具；交付执行前后分别由法院决定、监狱/看守所提出意见并报批。
3. **第266—268条执行监督与收监**：抄送、提出意见、送交纠正意见、重新核查分属不同主体；919与920同span但义务不同，保留两条。收监三项平行继承root-921；贿赂取得监外执行、脱逃期间不计入刑期是 `effect`，不是人民法院义务。
4. **第269—276条执行职责与救济**：社区矫正、剥夺政治权利、罚金、没收财产、减刑假释、申诉转处、法律监督分别恢复实际主体。减刑假释建议书主体是执行机关，不是人民检察院；纠正意见二十日、重新审理一个月分别保留。
5. **第277—287条未成年人程序**：方针原则不误作具体义务；辩护通知、社会调查、逮捕限制、分别关押、法定代理人到场、附条件不起诉、考验期义务、撤销/不起诉、不公开审理、犯罪记录封存与剩余规则均按实际主体和阶段修正。
6. **第288—290条当事人和解**：和解权限保留案件范围、悔罪、谅解、自愿四类要件；三年/七年刑期阈值进入conditions，五年内故意犯罪是排除本章程序的追溯期间。公安、检察、法院的从宽建议/处罚权限分列，不跨句继承错误条件。
7. **第291—293条缺席审判**：公诉权限完整保留案件类型、境外、移送起诉、事实证据、追责五类条件；法院审查后决定开庭，管辖与合议庭审理独立成例；传票和起诉书副本送达只有一项义务，重复实例994拒绝；被告人与近亲属的辩护相关规范分列。

## 五、拆分、合并与拒绝结论

- **保留同span分例**：919/920（人民检察院送交意见；决定/批准机关重新核查）、996/997（被告人委托辩护人；近亲属代为委托）。
- **拒绝重复误拆**：994并入993，不把替代送达方式误作独立权限。
- **列表项保留为继承分支**：908—910→907；922—924→921；967—970→966；972—973→971；982—983→981。均已清除逐项串联。
- **复合程序单行保留**：915（提出意见并报批）、925（收监决定并送达文书）、995（开庭、判决及财产处理）受现有实例身份限制保留为完整复合规则；工程上可继续按主体/动作拆分。
- **quote不窄化**：同一source span支持多个分句实例时保留完整原文引文，通过 conditions、exceptions、action_text、inherited_from 表达语义，不用改写文本替换 quote。

## 六、工程修复与回归断言

1. 第263—264条不得把“交付执行的人民法院”写成未标明，不得把二年死缓或三个月剩余刑期写入time_scope。
2. 第265条主干及列表项主体均为决定/批准暂予监外执行的机关；908—910直接继承907，不得串联。
3. 第267条919主体只能是人民检察院，920主体只能是决定/批准机关；一个月只归919，920为立即。
4. 第268条922—924平行继承921；926/927模态为effect，主体未标明。
5. 第273条减刑假释建议书主体为执行机关；第274条二十日与一个月不得互换。
6. 第280条限制逮捕主体为人民检察院、人民法院；分别关押不得继承前句检察院。
7. 第281条通知到场、笔录交付、女性工作人员在场、补充陈述、转适用各条分别恢复实际主体和阶段。
8. 第283条义务主体为被附条件不起诉的未成年犯罪嫌疑人；考验期为六个月以上一年以下，自决定之日起计算。
9. 第285条“不公开审理”为prohibition；第286条但书查询例外必须完整，保密义务主体为依法查询单位。
10. 第288条三年/七年为条件阈值，五年为排除期间；第290条法院从宽处罚不得继承检察院“情节轻微、不需判刑”条件。
11. 第292条993/994不得同时保留；第293条996/997主体分别为被告人和近亲属，均不得标人民法院。
12. 所有corrected_template的scope必须使用2018 inventory的当前span；列表项scope格式为`#条/p款/项:start-end`，无列表项为`#条/p款/root:start-end`。

## 七、逐条覆盖索引

下表列出全部100条；完整修正模板、适用条件、例外、继承、证据和官方链接见 [norm-c149.jsonl](<reviews/round2/norm-review/results/norm-c149.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 模态 | 主体 | 阶段 | action_key | 置信度 |
|---:|---|---|---|---|---|---|---|---|
| 1 | criminal-procedure-law-2018-a263-p5-root-898 | 263/p5 | corrected | duty | 交付执行的人民法院 | execution | 将执行死刑情况报告最高人民法院 | high |
| 2 | criminal-procedure-law-2018-a263-p6-root-899 | 263/p6 | corrected | duty | 交付执行的人民法院 | execution | 通知罪犯家属 | high |
| 3 | criminal-procedure-law-2018-a264-p0-root-900 | 264/p0 | corrected | duty | 交付执行的人民法院 | execution | 在判决生效后十日以内将有关法律文书送达公安机关、监狱或者其他执行机关 | high |
| 4 | criminal-procedure-law-2018-a264-p1-root-901 | 264/p1 | corrected | duty | 公安机关 | execution | 依法将被判处死刑缓期二年执行、无期徒刑、有期徒刑的罪犯送交监狱执行刑罚 | high |
| 5 | criminal-procedure-law-2018-a264-p1-root-902 | 264/p1 | corrected | procedure | 看守所 | execution | 代为执行刑罚 | high |
| 6 | criminal-procedure-law-2018-a264-p1-root-903 | 264/p1 | corrected | procedure | 公安机关 | execution | 执行被判处拘役罪犯的刑罚 | high |
| 7 | criminal-procedure-law-2018-a264-p2-root-904 | 264/p2 | corrected | duty | 执行机关 | execution | 在未成年犯管教所执行刑罚 | medium |
| 8 | criminal-procedure-law-2018-a264-p3-root-905 | 264/p3 | corrected | duty | 执行机关 | execution | 及时收押罪犯并通知罪犯家属 | high |
| 9 | criminal-procedure-law-2018-a264-p4-root-906 | 264/p4 | corrected | duty | 执行机关 | execution | 发给释放证明书 | high |
| 10 | criminal-procedure-law-2018-a265-p0-root-907 | 265/p0 | corrected | permission | 决定或者批准暂予监外执行的机关 | execution | 暂予监外执行 | high |
| 11 | criminal-procedure-law-2018-a265-p1-一-908 | 265/p1/一 | corrected | permission | 决定或者批准暂予监外执行的机关 | execution | 暂予监外执行 | high |
| 12 | criminal-procedure-law-2018-a265-p2-二-909 | 265/p2/二 | corrected | permission | 决定或者批准暂予监外执行的机关 | execution | 暂予监外执行 | high |
| 13 | criminal-procedure-law-2018-a265-p3-三-910 | 265/p3/三 | corrected | permission | 决定或者批准暂予监外执行的机关 | execution | 暂予监外执行 | high |
| 14 | criminal-procedure-law-2018-a265-p4-root-911 | 265/p4 | corrected | permission | 决定或者批准暂予监外执行的机关 | execution | 暂予监外执行 | high |
| 15 | criminal-procedure-law-2018-a265-p5-root-912 | 265/p5 | corrected | prohibition | 决定或者批准暂予监外执行的机关 | execution | 保外就医 | high |
| 16 | criminal-procedure-law-2018-a265-p6-root-913 | 265/p6 | corrected | procedure | 省级人民政府指定的医院 | execution | 诊断并开具证明文件 | high |
| 17 | criminal-procedure-law-2018-a265-p7-root-914 | 265/p7 | corrected | procedure | 交付执行的人民法院 | execution | 决定暂予监外执行 | high |
| 18 | criminal-procedure-law-2018-a265-p7-root-915 | 265/p7 | corrected | procedure | 监狱或者看守所、省级以上监狱管理机关或者设区的市一级以上公安机关 | execution | 提出书面意见并报请批准暂予监外执行 | medium |
| 19 | criminal-procedure-law-2018-a266-p0-root-916 | 266/p0 | corrected | duty | 监狱、看守所 | execution | 将书面意见的副本抄送人民检察院 | high |
| 20 | criminal-procedure-law-2018-a266-p0-root-917 | 266/p0 | corrected | permission | 人民检察院 | execution | 向决定或者批准机关提出书面意见 | high |
| 21 | criminal-procedure-law-2018-a267-p0-root-918 | 267/p0 | corrected | duty | 决定或者批准暂予监外执行的机关 | execution | 将暂予监外执行决定抄送人民检察院 | high |
| 22 | criminal-procedure-law-2018-a267-p0-root-919 | 267/p0 | corrected | duty | 人民检察院 | execution | 自接到通知之日起一个月以内将书面意见送交决定或者批准暂予监外执行的机关 | high |
| 23 | criminal-procedure-law-2018-a267-p0-root-920 | 267/p0 | corrected | duty | 决定或者批准暂予监外执行的机关 | execution | 立即重新核查暂予监外执行决定 | high |
| 24 | criminal-procedure-law-2018-a268-p0-root-921 | 268/p0 | corrected | duty | 执行机关 | execution | 及时收监 | medium |
| 25 | criminal-procedure-law-2018-a268-p1-一-922 | 268/p1/一 | corrected | duty | 执行机关 | execution | 及时收监 | medium |
| 26 | criminal-procedure-law-2018-a268-p2-二-923 | 268/p2/二 | corrected | duty | 执行机关 | execution | 及时收监 | medium |
| 27 | criminal-procedure-law-2018-a268-p3-三-924 | 268/p3/三 | corrected | duty | 执行机关 | execution | 及时收监 | medium |
| 28 | criminal-procedure-law-2018-a268-p4-root-925 | 268/p4 | corrected | duty | 人民法院 | decision | 作出收监决定将有关的法律文书送达公安机关、监狱或者其他执行机关 | high |
| 29 | criminal-procedure-law-2018-a268-p5-root-926 | 268/p5 | corrected | effect | 未标明 | execution | 在监外执行的期间不计入执行刑期 | high |
| 30 | criminal-procedure-law-2018-a268-p5-root-927 | 268/p5 | corrected | effect | 未标明 | execution | 脱逃的期间不计入执行刑期 | high |
| 31 | criminal-procedure-law-2018-a268-p6-root-928 | 268/p6 | corrected | duty | 执行机关 | service | 及时通知监狱或者看守所 | high |
| 32 | criminal-procedure-law-2018-a269-p0-root-929 | 269/p0 | corrected | duty | 社区矫正机构 | execution | 负责执行社区矫正 | high |
| 33 | criminal-procedure-law-2018-a270-p0-root-930 | 270/p0 | corrected | duty | 公安机关 | execution | 执行剥夺政治权利的刑罚 | high |
| 34 | criminal-procedure-law-2018-a270-p0-root-931 | 270/p0 | corrected | duty | 执行机关 | service | 书面通知本人及其所在单位、居住地基层组织 | high |
| 35 | criminal-procedure-law-2018-a271-p0-root-932 | 271/p0 | corrected | duty | 人民法院 | execution | 强制缴纳 | high |
| 36 | criminal-procedure-law-2018-a271-p0-root-933 | 271/p0 | confirmed_correct | permission | 人民法院 | decision | 延期缴纳、酌情减少或者免除 | high |
| 37 | criminal-procedure-law-2018-a272-p0-root-934 | 272/p0 | corrected | duty | 人民法院 | execution | 执行没收财产的判决 | high |
| 38 | criminal-procedure-law-2018-a272-p0-root-935 | 272/p0 | corrected | permission | 人民法院 | execution | 会同公安机关执行 | high |
| 39 | criminal-procedure-law-2018-a273-p0-root-936 | 273/p0 | corrected | duty | 执行机关 | investigation | 移送人民检察院处理 | high |
| 40 | criminal-procedure-law-2018-a273-p1-root-937 | 273/p1 | corrected | duty | 执行机关 | decision | 提出建议书报请人民法院审核裁定并将建议书副本抄送人民检察院 | high |
| 41 | criminal-procedure-law-2018-a273-p1-root-938 | 273/p1 | corrected | permission | 人民检察院 | decision | 向人民法院提出书面意见 | high |
| 42 | criminal-procedure-law-2018-a274-p0-root-939 | 274/p0 | confirmed_correct | duty | 人民检察院 | decision | 在收到裁定书副本后二十日以内向人民法院提出书面纠正意见 | high |
| 43 | criminal-procedure-law-2018-a274-p0-root-940 | 274/p0 | corrected | duty | 人民法院 | review | 在收到纠正意见后一个月以内重新组成合议庭进行审理作出最终裁定 | high |
| 44 | criminal-procedure-law-2018-a275-p0-root-941 | 275/p0 | corrected | duty | 监狱和其他执行机关 | review | 转请人民检察院或者原判人民法院处理 | high |
| 45 | criminal-procedure-law-2018-a276-p0-root-942 | 276/p0 | corrected | duty | 人民检察院 | execution | 对执行机关执行刑罚的活动是否合法实行监督 | high |
| 46 | criminal-procedure-law-2018-a276-p0-root-943 | 276/p0 | corrected | duty | 人民检察院 | execution | 通知执行机关纠正 | high |
| 47 | criminal-procedure-law-2018-a277-p0-root-944 | 277/p0 | corrected | other | 未标明 | general | 实行教育、感化、挽救的方针坚持教育为主、惩罚为辅的原则 | high |
| 48 | criminal-procedure-law-2018-a277-p1-root-945 | 277/p1 | corrected | duty | 人民法院、人民检察院和公安机关 | general | 保障未成年人行使其诉讼权利保障未成年人得到法律帮助并由熟悉未成年人身心特点的审判人员、检察人员、侦查人员承办 | high |
| 49 | criminal-procedure-law-2018-a278-p0-root-946 | 278/p0 | corrected | duty | 人民法院、人民检察院、公安机关 | service | 通知法律援助机构指派律师为其提供辩护 | high |
| 50 | criminal-procedure-law-2018-a279-p0-root-947 | 279/p0 | confirmed_correct | permission | 公安机关、人民检察院、人民法院 | investigation | 对未成年犯罪嫌疑人、被告人的成长经历、犯罪原因、监护教育等情况进行调查 | high |
| 51 | criminal-procedure-law-2018-a280-p0-root-948 | 280/p0 | corrected | duty | 人民检察院、人民法院 | decision | 严格限制适用逮捕措施 | high |
| 52 | criminal-procedure-law-2018-a280-p0-root-949 | 280/p0 | corrected | duty | 人民检察院、人民法院 | decision | 讯问未成年犯罪嫌疑人、被告人听取辩护律师的意见 | high |
| 53 | criminal-procedure-law-2018-a280-p1-root-950 | 280/p1 | corrected | duty | 未标明 | execution | 分别关押、分别管理、分别教育 | high |
| 54 | criminal-procedure-law-2018-a281-p0-root-951 | 281/p0 | corrected | duty | 办案机关 | service | 通知未成年犯罪嫌疑人、被告人的法定代理人到场 | medium |
| 55 | criminal-procedure-law-2018-a281-p0-root-952 | 281/p0 | corrected | procedure | 办案机关 | service | 通知未成年犯罪嫌疑人、被告人的其他成年亲属、所在学校、单位、居住地基层组织或者未成年人保护组织的代表到场并将有关情况记录在案 | medium |
| 56 | criminal-procedure-law-2018-a281-p0-root-953 | 281/p0 | corrected | permission | 到场的法定代理人 | review | 代为行使未成年犯罪嫌疑人、被告人的诉讼权利 | high |
| 57 | criminal-procedure-law-2018-a281-p1-root-954 | 281/p1 | corrected | permission | 到场的法定代理人或者其他人员 | review | 提出意见 | high |
| 58 | criminal-procedure-law-2018-a281-p1-root-955 | 281/p1 | corrected | duty | 办案人员 | review | 交给到场的法定代理人或者其他人员阅读或者向他宣读 | medium |
| 59 | criminal-procedure-law-2018-a281-p2-root-956 | 281/p2 | corrected | duty | 办案人员 | investigation | 有女工作人员在场 | medium |
| 60 | criminal-procedure-law-2018-a281-p3-root-957 | 281/p3 | corrected | permission | 未成年被告人的法定代理人 | pre_decision | 进行补充陈述 | high |
| 61 | criminal-procedure-law-2018-a281-p4-root-958 | 281/p4 | corrected | procedure | 办案人员 | investigation | 询问未成年被害人、证人适用第一款、第二款、第三款的规定 | medium |
| 62 | criminal-procedure-law-2018-a282-p0-root-959 | 282/p0 | corrected | permission | 人民检察院 | decision | 作出附条件不起诉的决定 | high |
| 63 | criminal-procedure-law-2018-a282-p0-root-960 | 282/p0 | corrected | duty | 人民检察院 | pre_decision | 听取公安机关、被害人的意见 | high |
| 64 | criminal-procedure-law-2018-a282-p1-root-961 | 282/p1 | corrected | procedure | 公安机关、被害人 | review | 对附条件不起诉的决定要求复议、提请复核或者申诉适用本法第一百七十九条、第一百八十条的规定 | high |
| 65 | criminal-procedure-law-2018-a282-p2-root-962 | 282/p2 | confirmed_correct | duty | 人民检察院 | decision | 作出起诉的决定 | high |
| 66 | criminal-procedure-law-2018-a283-p0-root-963 | 283/p0 | corrected | duty | 人民检察院 | general | 对被附条件不起诉的未成年犯罪嫌疑人进行监督考察 | high |
| 67 | criminal-procedure-law-2018-a283-p0-root-964 | 283/p0 | confirmed_correct | duty | 监护人 | general | 对未成年犯罪嫌疑人加强管教配合人民检察院做好监督考察工作 | high |
| 68 | criminal-procedure-law-2018-a283-p1-root-965 | 283/p1 | corrected | procedure | 人民检察院 | decision | 附条件不起诉的考验期为六个月以上一年以下从人民检察院作出附条件不起诉的决定之日起计算 | high |
| 69 | criminal-procedure-law-2018-a283-p2-root-966 | 283/p2 | corrected | duty | 被附条件不起诉的未成年犯罪嫌疑人 | general | 遵守下列规定 | high |
| 70 | criminal-procedure-law-2018-a283-p3-一-967 | 283/p3/一 | corrected | duty | 被附条件不起诉的未成年犯罪嫌疑人 | general | 遵守法律法规服从监督 | high |
| 71 | criminal-procedure-law-2018-a283-p4-二-968 | 283/p4/二 | corrected | duty | 被附条件不起诉的未成年犯罪嫌疑人 | general | 按照考察机关的规定报告自己的活动情况 | high |
| 72 | criminal-procedure-law-2018-a283-p5-三-969 | 283/p5/三 | corrected | duty | 被附条件不起诉的未成年犯罪嫌疑人 | general | 离开所居住的市、县或者迁居报经考察机关批准 | high |
| 73 | criminal-procedure-law-2018-a283-p6-四-970 | 283/p6/四 | corrected | duty | 被附条件不起诉的未成年犯罪嫌疑人 | general | 按照考察机关的要求接受矫治和教育 | high |
| 74 | criminal-procedure-law-2018-a284-p0-root-971 | 284/p0 | corrected | duty | 人民检察院 | decision | 撤销附条件不起诉的决定提起公诉 | high |
| 75 | criminal-procedure-law-2018-a284-p1-一-972 | 284/p1/一 | corrected | duty | 人民检察院 | decision | 撤销附条件不起诉的决定提起公诉 | high |
| 76 | criminal-procedure-law-2018-a284-p2-二-973 | 284/p2/二 | corrected | duty | 人民检察院 | decision | 撤销附条件不起诉的决定提起公诉 | high |
| 77 | criminal-procedure-law-2018-a284-p3-root-974 | 284/p3 | corrected | duty | 人民检察院 | decision | 作出不起诉的决定 | high |
| 78 | criminal-procedure-law-2018-a285-p0-root-975 | 285/p0 | corrected | prohibition | 人民法院 | review | 公开审理 | high |
| 79 | criminal-procedure-law-2018-a285-p0-root-976 | 285/p0 | corrected | permission | 未成年被告人所在学校和未成年人保护组织 | review | 派代表到场 | high |
| 80 | criminal-procedure-law-2018-a286-p0-root-977 | 286/p0 | corrected | duty | 未标明 | general | 对相关犯罪记录予以封存 | high |
| 81 | criminal-procedure-law-2018-a286-p1-root-978 | 286/p1 | corrected | prohibition | 未标明 | general | 向任何单位和个人提供 | high |
| 82 | criminal-procedure-law-2018-a286-p1-root-979 | 286/p1 | corrected | duty | 依法进行查询的单位 | general | 对被封存的犯罪记录的情况予以保密 | high |
| 83 | criminal-procedure-law-2018-a287-p0-root-980 | 287/p0 | corrected | procedure | 办理未成年人刑事案件的机关 | general | 按照本法的其他规定进行 | medium |
| 84 | criminal-procedure-law-2018-a288-p0-root-981 | 288/p0 | corrected | permission | 双方当事人 | general | 和解 | high |
| 85 | criminal-procedure-law-2018-a288-p1-一-982 | 288/p1/一 | corrected | permission | 双方当事人 | general | 和解 | high |
| 86 | criminal-procedure-law-2018-a288-p2-二-983 | 288/p2/二 | corrected | permission | 双方当事人 | general | 和解 | high |
| 87 | criminal-procedure-law-2018-a288-p3-root-984 | 288/p3 | corrected | procedure | 犯罪嫌疑人、被告人 | general | 不适用本章规定的程序 | high |
| 88 | criminal-procedure-law-2018-a289-p0-root-985 | 289/p0 | corrected | duty | 公安机关、人民检察院、人民法院 | review | 听取当事人和其他有关人员的意见对和解的自愿性、合法性进行审查并主持制作和解协议书 | high |
| 89 | criminal-procedure-law-2018-a290-p0-root-986 | 290/p0 | corrected | permission | 公安机关 | decision | 向人民检察院提出从宽处理的建议 | high |
| 90 | criminal-procedure-law-2018-a290-p0-root-987 | 290/p0 | corrected | permission | 人民检察院 | decision | 向人民法院提出从宽处罚的建议 | high |
| 91 | criminal-procedure-law-2018-a290-p0-root-988 | 290/p0 | corrected | permission | 人民检察院 | decision | 作出不起诉的决定 | high |
| 92 | criminal-procedure-law-2018-a290-p0-root-989 | 290/p0 | corrected | permission | 人民法院 | decision | 依法对被告人从宽处罚 | high |
| 93 | criminal-procedure-law-2018-a291-p0-root-990 | 291/p0 | corrected | permission | 人民检察院 | decision | 向人民法院提起公诉 | high |
| 94 | criminal-procedure-law-2018-a291-p0-root-991 | 291/p0 | corrected | duty | 人民法院 | decision | 决定开庭审判 | high |
| 95 | criminal-procedure-law-2018-a291-p1-root-992 | 291/p1 | corrected | procedure | 犯罪地、被告人离境前居住地或者最高人民法院指定的中级人民法院 | review | 组成合议庭进行审理 | high |
| 96 | criminal-procedure-law-2018-a292-p0-root-993 | 292/p0 | corrected | duty | 人民法院 | service | 通过有关国际条约规定的或者外交途径提出的司法协助方式，或者被告人所在地法律允许的其他方式，将传票和人民检察院的起诉书副本送达被告人 | high |
| 97 | criminal-procedure-law-2018-a292-p0-root-994 | 292/p0 | rejected | — | — | — | 拒绝重复误拆，并入root-993 | high |
| 98 | criminal-procedure-law-2018-a292-p0-root-995 | 292/p0 | corrected | duty | 人民法院 | decision | 开庭审理，依法作出判决，并对违法所得及其他涉案财产作出处理 | high |
| 99 | criminal-procedure-law-2018-a293-p0-root-996 | 293/p0 | corrected | right | 被告人 | review | 委托辩护人 | high |
| 100 | criminal-procedure-law-2018-a293-p0-root-997 | 293/p0 | corrected | permission | 被告人的近亲属 | review | 代为委托辩护人 | high |

## 八、完整性与非修改声明

- JSONL共 **100行**，norm_id与输入100个一一对应，唯一性校验通过；94条corrected均含完整 `corrected_template` 与 `corrected_applicability`，5条confirmed_correct和1条rejected的修正对象均为null。
- 程序校验：100/100引文与normalized及inventory一致；所有corrected的scope均存在于当前2018 inventory；继承id均存在且无自引用；未发现2012文档标识、旧span或旧条文号残留。
- 本轮仅写入 [norm-c149.jsonl](<reviews/round2/norm-review/results/norm-c149.jsonl>) 与本报告 [norm-c149.md](<reviews/round2/norm-review/results/norm-c149.md>)，未修改 inventory、黄金集、normalized、源码或 Lean 文件。
