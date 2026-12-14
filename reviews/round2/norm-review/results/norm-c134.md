# norm-c134 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c134.jsonl](<reviews/round2/norm-review/slices-compact/norm-c134.jsonl>) 全部 **100** 个规范实例，norm_id 为 `criminal-procedure-law-2012-a106-p1-一-366` 至 `criminal-procedure-law-2012-a136-p0-root-465`，覆盖《中华人民共和国刑事诉讼法》第106—136条中本切片所含款项、分句和枚举项。
- 原文依据：[criminal-procedure-law-2012.json](<data/normalized/criminal-procedure-law-2012.json>) 第106—136条。100/100 原 `quote` 均为对应条文的逐字连续子串，起始偏移与 inventory span 一致；本轮无 `corrected_quote` 非空行。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、文档数107、规范总数 **26,878**。100/100 `norm_id` 唯一匹配；compact 切片的 template、applicability、span、inherited_from、table 与 inventory 一致，compact 的 exceptions 字符串是库存 exception 对象 text 的紧凑投影。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象/被定义术语不得替代主体、动作不得为条号/连接词/整句残片、触发条件不得丢失、枚举条件不得独立升格”的复核口径。
- 快照差异：[major-defects.md](<reviews/legal-experts/major-defects.md#L5>) 记载当时库存规范数为26,617，当前实际读取为26,878。该差异已如实记录，本轮以当前库存快照为准。
- 碎片差异：专家报告记载的1,009个 skipped fragments 不涉及 `criminal-procedure-law-2012`；当前该文档 `skipped_fragments=[]`。本片100条均为 `region=main`、`table={}`，不涉及附件/表格恢复。
- 官方法源：国家法律法规数据库《中华人民共和国刑事诉讼法》<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf73b09063b>（normalized 元数据，2012年版本，2026-12-11取得）。本复核以仓内2012年 normalized 快照为准，不回填其他版本。
- 本轮只写本报告及 [norm-c134.jsonl](<reviews/round2/norm-review/results/norm-c134.jsonl>)，未修改 inventory、黄金集、normalized、源码或 Lean 文件。

## 二、复核口径

1. **模态**：第106条六项为 `definition`；“有权利也有义务”的复合句以 `duty` 承载义务、在 action_text 保留权利内容；纯申诉控告、起诉、复议等为 `right`；“可以”为 `permission`；“应当/必须”为 `duty`；“不得/禁止”为 `prohibition`；转致条款为 `procedure`。第115条五项是主干申诉控告权的触发情形，保留 `other`，不误升格为独立义务。
2. **主体**：定义中的被定义术语、法益、对象、受诉机关不得替代权利义务主体。第108、112条补全被害人、法定代理人、近亲属；第109条补全报案控告举报人及受领工作人员；第116—136条根据本节语境补全侦查人员。
3. **动作与后果**：action_key 删除条号、项号、“也/但/并且”等连接词残片，保留可验证的行为及对象；同句不同权利义务分入已有实例，不把条件内容误作独立动作。转致动作的 consequence 保留准用对象。
4. **阶段**：第107—115条以立案、侦查、申诉控告处理为语境，分别使用 `investigation` 或 `review`；第116—136条统一为 `investigation`。第115条五项是强制措施/财物执行情形，保留 `execution`；不因“通知、交付”误标 `service`，不因定义中出现“侦查”误标 `investigation`。
5. **条件与例外**：主体、对象、目的、时间、程序前提分别进入 conditions。第109条但书、第118条但书保留为 exception 功能；第117条“但是应当出示证明文件”是义务人自身义务，不是例外，予以清除。
6. **时间**：本片仅第117条有两项时限，分别保留 `time_scope=十二小时` 和 `二十四小时`；其余时间性措辞（如“以后”“后”“的时候”）留在 conditions，不虚构成 time_scope。
7. **继承**：同条分句只继承其直接规范依据；转致条款完整继承被转致规范；清除自继承、跨款误继承和把条件枚举当父规则的错误。第108条第四款完整继承第三款三句，第124条继承第120条七项，第125条继承第122—124条八项。
8. **quote/table**：100/100 引文准确，全部 `corrected_quote=null`；全部 `table={}` 且正确，无表格元数据修正。

## 三、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 98 |
| rejected | 2 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **96**，medium **4**，low **0**。quote 需纠正 **0**；继承来源非空 **52**；`needs_legal_review=0`，所有法律问题均可依本片条文确定。

| 修正后模态 | 数量 |
|---|---:|
| definition | 6 |
| duty | 52 |
| other | 5 |
| permission | 21 |
| procedure | 4 |
| prohibition | 5 |
| right | 5 |
| **保留实例合计** | **98** |

| 修正后阶段 | 数量 |
|---|---:|
| general | 21 |
| investigation | 66 |
| review | 6 |
| execution | 5 |
| **保留实例合计** | **98** |

| 字段 | 修正实例数 |
|---|---:|
| modality | 9 |
| actor_role | 74 |
| action_key | 73 |
| stage | 57 |
| conditions | 82 |
| exceptions | 4 |
| time_scope | 0 |
| inherited_from | 51 |
| priority | 2 |

本片没有 `confirmed_correct`：98个保留实例至少在 modality、actor_role、action_key、stage、conditions、exceptions、priority 或 inherited_from 之一存在实质问题；**并非引文错误**。2个 rejected 均为同 span 的误拆分实例，规范内容已完整并入保留实例。

## 四、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 拒绝重复误拆 | `a118-p1-root-426` | 第118条第二款只有侦查人员告知义务；“可以从宽处理”是告知内容，不是犯罪嫌疑人独立权限。并入 root-425。 |
| 拒绝重复误拆 | `a123-p0-root-445` | 第123条只有询问机关的告知义务；root-445把证人作证/伪证责任内容误作独立 duty，完整内容已在 root-444。 |
| 同句分例 | `a110-p0-root-385/386/387/388` | 审查、立案、不立案并通知、复议分别成例；立案及不立案继承审查规范，复议继承不立案规范。 |
| 同句分例 | `a111-p0-root-389/390/391` | 第111条前三实例同 span。root-391为完整合并主干，root-389/390为两种触发路径；为保持100条一一对应暂保留，工程上应合并为同一主干的两个条件分支。root-390的 medium 仅表示该建模取舍。 |
| 同句分例 | `a113-p0-root-398/399` | 先行拘留权限与逮捕义务分别成例，原拘留动作不得混入逮捕条件。 |
| 同句分例 | `a117-p0-root-414/415/416/417` | 传唤权限、证明文件义务、口头传唤权限、笔录注明义务分别成例；清除原自继承和跨句错误继承。 |
| 同句分例 | `a120-p0-root-428/429` | 交犯罪嫌疑人核对与无阅读能力时宣读分别成例；宣读继承核对规范。 |
| 同句分例 | `a122-p0-root-438/439/440/441/442` | 三个询问地点权限与两个证件出示义务分别成例；各实例只承载本分支动作和条件。 |
| 同句分例 | `a130-p0-root-453/454` | 人身检查权限与指纹/生物样本提取权限分别成例，保留共同目的条件。 |
| 同句分例 | `a132-p0-root-458/459` | 要求复验复查与派检察人员参加分别成例，第二例继承第一例。 |
| 复合规范保留 | `a108-p0-root-373` | “有权利也有义务”以 duty 承载义务，action_text 完整保留权利内容；medium 表示一输入一行下的复合承载，不是实体法不确定。 |
| 复合规范保留 | `a129-p0-root-452` | 同句含公安机关决定解剖权与通知家属义务，以 duty 承载完整复合行为，stage 改 investigation；medium 表示建模口径。 |
| 完整转致 | `a108-p3-root-378`、`a124-p0-root-446`、`a125-p0-root-447` | 分别完整继承第108条第三款三句、第120条七项、第122—124条八项，不得只继承最后一个分句。 |

## 五、主要修复清单

1. **定义规范纠偏**：第106条六项 actor_role 均改“未标明”，统一 stage=general；第（四）（六）项“下列”空条件补成完整人员/亲属范围，六项动作均去除项号。
2. **立案主体与条件**：第108条“个人”改“任何单位和个人”或“被害人”；第110条复议申请主体由三机关改“控告人”；第112条补“被害人”“被害人的法定代理人、近亲属”和“自诉案件”条件。
3. **模态纠偏**：第108条第一款 right→duty；第109条但书 other→procedure；第110条不立案 liability→duty；第118条拒绝回答 other→right；第127条 other→duty；第135条 permission→duty。
4. **动作去残片**：清理“利也有义务”“但是/也/并且”结尾、条号整句、跨句条件拼接，典型包括 root-373、414、416、422、426、438、439、444、446、447、450、458。
5. **条件恢复**：第107条发现事实/嫌疑人、第110条有罪需追究与无罪不需追究、第111条两种不立案路径、第115条五项触发行为、第117条十二/二十四小时条件、第121条录音录像范围、第122条询问地点、第130条强制检查条件、第134条搜查目的、第135条机关要求等均补全或纠正。
6. **例外清理**：第109条但书与第118条但书保留 exception 功能；第117条证明文件义务不再误标 exception/priority；第109条第三款安全保障不再误继承第二款但书。
7. **继承重建**：51个实例的 inherited_from 改变；清除 root-414/416/417/428/429/444 的自继承，清除第109、110、117、120、122、133条的跨款误继承，补齐第108、124、125条转致链。
8. **阶段纠偏**：57个实例改阶段；第116—136条统一 investigation，第115条申诉处理改 review，定义条不再因关键词误入 investigation/review。

## 六、需工程确认（无 needs_legal_review）

- 第106条定义采用 actor_role=未标明、conditions 保存定义范围的口径；如 schema 对定义统一禁用 actor，可全库迁移，但不应以被定义术语充当 actor。
- 第111条 root-389/390/391 是同 span 重复切分，建议工程层合并为 root-391 主干下的两个条件分支；root-390 的 medium 仅表示保留重复分支的建模取舍。
- 第108条 root-373 的“权利+义务”和第129条 root-452 的“决定解剖权+通知义务”受一输入一行限制采用复合承载，建议后续 schema 支持一条规范多个模态/子动作时拆分。
- 第129条按完整复合义务建模为 duty；若系统要求严格区分 right 与 duty，应新增“决定解剖”right 实例并保留 root-452 为通知义务。
- 第115条五项保留 other 并继承主干 root-401；不得把五项分别当作独立可适用的义务规范。

## 七、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见 [norm-c134.jsonl](<reviews/round2/norm-review/results/norm-c134.jsonl>)。

| # | norm_id | 条/款/项 | verdict | modality | actor_role | action_key | inherited_from 数 | confidence | 核心修复 |
|---:|---|---|---|---|---|---|---:|---|---|

| 1 | `criminal-procedure-law-2012-a106-p1-一-366` | 106-p1-一 | corrected | definition | 未标明 | 侦查是指公安机关、人民检察院在办理案件过程中，依照法律进行的专门调查工作和有关的强制性措施 | 0 | medium | 第106条第一项界定“侦查”，公安机关、人民检察院是定义中的行为机关而非本规范权利义务主体；actor_role取未标明，动作删除项号，阶段不由定义中的侦查关键词误标investigation。定义中“在办理案件过程中”“依照法律”作为范围条件保留。 |
| 2 | `criminal-procedure-law-2012-a106-p2-二-367` | 106-p2-二 | corrected | definition | 未标明 | 当事人是指被害人、自诉人、犯罪嫌疑人、被告人、附带民事诉讼的原告人和被告人 | 0 | high | 第106条第二项是“当事人”的法定定义；被定义术语不是权利义务主体，原actor_role=当事人及stage=review均应清除，定义范围作为正向条件。 |
| 3 | `criminal-procedure-law-2012-a106-p3-三-368` | 106-p3-三 | corrected | definition | 未标明 | 法定代理人是指被代理人的父母、养父母、监护人和负有保护责任的机关、团体的代表 | 0 | high | 第106条第三项是“法定代理人”的法定定义；监护人仅为被定义人员范围之一，不能充当本规范主体，stage=review亦属误判。 |
| 4 | `criminal-procedure-law-2012-a106-p4-四-369` | 106-p4-四 | corrected | definition | 未标明 | 诉讼参与人是指当事人、法定代理人、诉讼代理人、辩护人、证人、鉴定人和翻译人员 | 0 | high | 第106条第四项是“诉讼参与人”的法定定义；原conditions仅“下列”丢失完整人员清单，且被定义术语“当事人”不是本规范主体。 |
| 5 | `criminal-procedure-law-2012-a106-p5-五-370` | 106-p5-五 | corrected | definition | 未标明 | 诉讼代理人是指公诉案件的被害人及其法定代理人或者近亲属、自诉案件的自诉人及其法定代理人委托代为参加诉讼的人和附带民事诉讼的当事人及其法定代理人委托代为参加诉讼的人 | 0 | high | 第106条第五项是“诉讼代理人”的法定定义；保留公诉、自诉、附带民事诉讼三类委托主体范围，删除项号，不把被定义术语“当事人”当作规范主体。 |
| 6 | `criminal-procedure-law-2012-a106-p6-六-371` | 106-p6-六 | corrected | definition | 未标明 | 近亲属是指夫、妻、父、母、子、女、同胞兄弟姊妹 | 0 | high | 第106条第六项是“近亲属”的法定定义；原conditions仅“下列”为空指针，actor_role=当事人与stage=review均无规范依据。 |
| 7 | `criminal-procedure-law-2012-a107-p0-root-372` | 107-p0-root | corrected | duty | 公安机关或者人民检察院 | 按照管辖范围立案侦查 | 0 | high | 第107条以发现犯罪事实或者犯罪嫌疑人为触发条件，公安机关或者人民检察院有按照管辖范围立案侦查的义务；原conditions=[]遗漏触发条件。 |
| 8 | `criminal-procedure-law-2012-a108-p0-root-373` | 108-p0-root | corrected | duty | 任何单位和个人 | 发现有犯罪事实或者犯罪嫌疑人，向公安机关、人民检察院或者人民法院报案或者举报 | 0 | medium | 第108条第一款同时规定“有权利也有义务”，不是单纯right；actor应为任何单位和个人而非个人，动作不得以“利也有义务”残片开头。为保持一输入一行，本行以duty承载报案举报义务，关联权利在action_text完整保留。 |
| 9 | `criminal-procedure-law-2012-a108-p1-root-374` | 108-p1-root | corrected | right | 被害人 | 向公安机关、人民检察院或者人民法院报案或者控告 | 0 | high | 第108条第二款权利主体是被害人，不是泛称个人；条件应保留人身、财产权利受侵犯的犯罪事实或犯罪嫌疑人这一适用范围。 |
| 10 | `criminal-procedure-law-2012-a108-p2-root-375` | 108-p2-root | corrected | duty | 公安机关、人民检察院或者人民法院 | 接受报案、控告、举报 | 0 | high | 第108条第三款第一句是受理报案控告举报的一般义务；原conditions误继承上一款被害人人身财产犯罪条件，且动作仅“接受”未完整指向对象。 |
| 11 | `criminal-procedure-law-2012-a108-p2-root-376` | 108-p2-root | corrected | duty | 公安机关、人民检察院或者人民法院 | 移送主管机关处理，并且通知报案人、控告人、举报人 | 0 | high | 第108条第三款第二句规定不属本机关管辖时的移送与通知义务；stage=service由“通知”关键词误判，本条整体仍是立案管辖处理程序。 |
| 12 | `criminal-procedure-law-2012-a108-p2-root-377` | 108-p2-root | corrected | duty | 公安机关、人民检察院或者人民法院 | 先采取紧急措施，然后移送主管机关 | 0 | high | 第108条第三款第三句以不属管辖且必须采取紧急措施为累积条件；原条件遗漏“而又必须采取紧急措施”，stage=service亦为关键词误判。 |
| 13 | `criminal-procedure-law-2012-a108-p3-root-378` | 108-p3-root | corrected | procedure | 犯罪人 | 向公安机关、人民检察院或者人民法院自首，适用第三款规定 | 3 | high | 第108条第四款是自首准用同条第三款的转致规范；适用主体为自首的犯罪人而非公安机关，第三款含接受、移送和紧急措施三句，故完整继承root-375/376/377，stage改general。 |
| 14 | `criminal-procedure-law-2012-a109-p0-root-379` | 109-p0-root | corrected | permission | 报案人、控告人、举报人 | 用书面或者口头提出报案、控告、举报 | 0 | high | 第109条第一款允许报案、控告、举报以书面或口头提出；结合同条受领和签名主体补全actor，动作补明提出对象，不保留未标明。 |
| 15 | `criminal-procedure-law-2012-a109-p0-root-380` | 109-p0-root | corrected | duty | 接受口头报案、控告、举报的工作人员 | 写成笔录，经宣读无误后由报案人、控告人、举报人签名或者盖章 | 0 | high | 第109条第一款规定接受口头报案控告举报工作人员的笔录、宣读和签名盖章义务；补全主体，并把宣读无误作为签名盖章前条件。 |
| 16 | `criminal-procedure-law-2012-a109-p1-root-381` | 109-p1-root | corrected | duty | 接受控告、举报的工作人员 | 向控告人、举报人说明诬告应负的法律责任 | 0 | high | 第109条第二款前句是接受控告举报工作人员的法定义务；补全主体和适用条件，义务内容保持完整。 |
| 17 | `criminal-procedure-law-2012-a109-p1-root-382` | 109-p1-root | corrected | procedure | 接受控告、举报的工作人员 | 对不是捏造事实、伪造证据的控告、举报，即使事实有出入或者属于错告，也与诬告严格加以区别 | 1 | high | 第109条第二款但书是区分错告与诬告的例外判断规则，不是泛称other；主体仍为接受控告举报的工作人员，条件和例外分别保留，继承前句root-381。 |
| 18 | `criminal-procedure-law-2012-a109-p2-root-383` | 109-p2-root | corrected | duty | 公安机关、人民检察院或者人民法院 | 保障报案人、控告人、举报人及其近亲属的安全 | 0 | high | 第109条第三款前句是独立的报案控告举报人及近亲属安全保障义务；原conditions误继承第二款但书，须清空。 |
| 19 | `criminal-procedure-law-2012-a109-p2-root-384` | 109-p2-root | corrected | duty | 公安机关、人民检察院或者人民法院 | 为不愿公开姓名和报案、控告、举报行为的报案人、控告人、举报人保守秘密 | 0 | high | 第109条第三款后句规定保密义务；补全动作对象和主体，并保留不愿公开姓名及行为这一条件。 |
| 20 | `criminal-procedure-law-2012-a110-p0-root-385` | 110-p0-root | corrected | duty | 人民法院、人民检察院或者公安机关 | 按照管辖范围，迅速进行审查 | 0 | high | 第110条前句可拆为材料审查和立案决定两个规范；本root-385专司审查，原action混入立案条件，conditions遗漏迅速审查要求。 |
| 21 | `criminal-procedure-law-2012-a110-p0-root-386` | 110-p0-root | corrected | duty | 人民法院、人民检察院或者公安机关 | 立案 | 1 | high | 第110条“应当立案”以有犯罪事实且需要追究刑事责任为条件；原条件缺少该决定性要件，并继承同句审查规范root-385。 |
| 22 | `criminal-procedure-law-2012-a110-p0-root-387` | 110-p0-root | corrected | duty | 人民法院、人民检察院或者公安机关 | 不予立案，并且将不立案的原因通知控告人 | 1 | high | 第110条第二分句是不立案并通知控告人的程序义务，不是刑事责任liability；保留无罪或显著轻微不需追究的择一条件，删除误混入的应当立案条件，并继承审查规范root-385。 |
| 23 | `criminal-procedure-law-2012-a110-p0-root-388` | 110-p0-root | corrected | permission | 控告人 | 申请复议 | 1 | high | 第110条末句的复议申请权属于控告人，不是人民法院、人民检察院或者公安机关；补明不服对象为不予立案决定，并继承root-387。 |
| 24 | `criminal-procedure-law-2012-a111-p0-root-389` | 111-p0-root | corrected | duty | 人民检察院 | 要求公安机关说明不立案的理由 | 0 | high | 第111条前三实例同span重复。root-389保留第一种触发路径：人民检察院自行认为应立案而不立案；root-390处理被害人提出路径，root-391为完整合并主干。 |
| 25 | `criminal-procedure-law-2012-a111-p0-root-390` | 111-p0-root | corrected | duty | 人民检察院 | 要求公安机关说明不立案的理由 | 1 | medium | 第111条root-390为被害人提出路径的实例；与root-389共享动作和span但触发路径不同。为保持一输入一行保留两条，root-390继承root-389的共同审查义务，工程上应与root-389/391合并为同一主干的两个条件分支。 |
| 26 | `criminal-procedure-law-2012-a111-p0-root-391` | 111-p0-root | corrected | duty | 人民检察院 | 要求公安机关说明不立案的理由 | 0 | high | 第111条root-391作为完整合并主干，完整保留两种触发路径；原action_key和条件均缺失，予以重建。root-389/390为可合并分支，工程落地应合并。 |
| 27 | `criminal-procedure-law-2012-a111-p0-root-392` | 111-p0-root | corrected | duty | 人民检察院 | 通知公安机关立案 | 1 | high | 第111条后句含两个主体义务；本root-392专司人民检察院通知立案，删除混入的“公安机关接到通知后”残片，并继承前句root-391。 |
| 28 | `criminal-procedure-law-2012-a111-p0-root-393` | 111-p0-root | corrected | duty | 公安机关 | 接到人民检察院通知后立案 | 1 | high | 第111条后句的公安机关义务以接到人民检察院通知为触发条件；原仅保留不立案理由不能成立，漏掉接到通知，动作补全时序。 |
| 29 | `criminal-procedure-law-2012-a112-p0-root-394` | 112-p0-root | corrected | right | 被害人 | 向人民法院直接起诉 | 0 | high | 第112条前句权利主体是被害人，适用对象为自诉案件；原actor_role=未标明且conditions=[]遗漏适用范围。 |
| 30 | `criminal-procedure-law-2012-a112-p0-root-395` | 112-p0-root | corrected | right | 被害人的法定代理人、近亲属 | 向人民法院起诉 | 1 | high | 第112条中句是在被害人死亡或丧失行为能力时，由法定代理人、近亲属起诉的特别规则；原actor未标明，条件把主体与条件混写，现补全主体和择一条件并继承基础起诉权root-394。 |
| 31 | `criminal-procedure-law-2012-a112-p0-root-396` | 112-p0-root | corrected | duty | 人民法院 | 依法受理 | 1 | medium | 第112条末句“人民法院应当依法受理”承接自诉案件及被害人死亡或丧失行为能力时的起诉；为完整表达适用范围保留两项条件并继承root-395，避免仅继承上一分句造成过窄。 |
| 32 | `criminal-procedure-law-2012-a113-p0-root-397` | 113-p0-root | corrected | duty | 公安机关 | 进行侦查，收集、调取犯罪嫌疑人有罪或者无罪、罪轻或者罪重的证据材料 | 0 | high | 第113条前句是公安机关对已立案刑事案件的侦查取证义务；原conditions混入主体，动作补回有罪无罪、罪轻罪重证据范围。 |
| 33 | `criminal-procedure-law-2012-a113-p0-root-398` | 113-p0-root | corrected | permission | 公安机关 | 对现行犯或者重大嫌疑分子依法先行拘留 | 0 | high | 第113条后句包含拘留权限和逮捕义务；root-398仅承载先行拘留权限，原action误接入逮捕条件，现删除跨句残片并保留对象条件。 |
| 34 | `criminal-procedure-law-2012-a113-p0-root-399` | 113-p0-root | corrected | duty | 公安机关 | 对符合逮捕条件的犯罪嫌疑人依法逮捕 | 0 | high | 第113条后句的逮捕义务主体为公安机关；原conditions仅已立案案件，遗漏符合逮捕条件这一核心适用条件，动作补明对象。 |
| 35 | `criminal-procedure-law-2012-a114-p0-root-400` | 114-p0-root | corrected | duty | 公安机关 | 进行预审，对收集、调取的证据材料予以核实 | 0 | high | 第114条是侦查预审和证据核实义务；原stage=general未体现侦查阶段，条件拆分经过侦查和有证据证明有犯罪事实两项。 |
| 36 | `criminal-procedure-law-2012-a115-p0-root-401` | 115-p0-root | corrected | right | 当事人和辩护人、诉讼代理人、利害关系人 | 向该机关申诉或者控告 | 5 | high | 第115条主干权利主体为当事人和辩护人、诉讼代理人、利害关系人，不是仅当事人；原conditions仅“下列”丢失五项触发行为，现以引用五项枚举的条件承载并继承五个分项实例。 |
| 37 | `criminal-procedure-law-2012-a115-p1-一-402` | 115-p1-一 | corrected | other | 司法机关及其工作人员 | 采取强制措施法定期限届满，不予以释放、解除或者变更 | 1 | high | 第115条第（一）项是主干申诉控告权的触发情形，不是当事人义务或其他独立规范；actor改为实施强制措施的司法机关及其工作人员，动作删除项号，继承主干root-401。 |
| 38 | `criminal-procedure-law-2012-a115-p2-二-403` | 115-p2-二 | corrected | other | 司法机关及其工作人员 | 应当退还取保候审保证金而不退还 | 1 | high | 第115条第（二）项是保证金应退未退的违法情形，用于支持第（一）项申诉控告权；原duty/当事人误把当事人当义务主体，现改other并继承主干。 |
| 39 | `criminal-procedure-law-2012-a115-p3-三-404` | 115-p3-三 | corrected | other | 司法机关及其工作人员 | 对与案件无关的财物采取查封、扣押、冻结措施 | 1 | high | 第115条第（三）项是违法采取财物强制措施的触发情形；主体为司法机关及其工作人员而非当事人，动作去除项号，继承主干root-401。 |
| 40 | `criminal-procedure-law-2012-a115-p4-四-405` | 115-p4-四 | corrected | other | 司法机关及其工作人员 | 应当解除查封、扣押、冻结而不解除 | 1 | high | 第115条第（四）项是应解除而不解除的触发情形；原duty/当事人误标，现改为other、司法机关及其工作人员并继承主干root-401。 |
| 41 | `criminal-procedure-law-2012-a115-p5-五-406` | 115-p5-五 | corrected | other | 司法机关及其工作人员 | 贪污、挪用、私分、调换、违反规定使用查封、扣押、冻结的财物 | 1 | high | 第115条第（五）项是工作人员侵吞、违规处置财物的触发情形；原actor=当事人错误，现恢复司法机关及其工作人员，删除项号并继承主干root-401。 |
| 42 | `criminal-procedure-law-2012-a115-p6-root-407` | 115-p6-root | corrected | duty | 受理申诉或者控告的机关 | 及时处理申诉或者控告 | 1 | high | 第115条末款首句义务主体为受理申诉或者控告的机关；原actor=当事人错误，stage=execution改为review，动作补明处理对象。 |
| 43 | `criminal-procedure-law-2012-a115-p6-root-408` | 115-p6-root | corrected | permission | 当事人和辩护人、诉讼代理人、利害关系人 | 向同级人民检察院申诉 | 1 | high | 第115条末款第二句是申诉权；主体回指第115条主干权利人，不是仅当事人，stage由execution改review，补明不服对象为受理机关处理。 |
| 44 | `criminal-procedure-law-2012-a115-p6-root-409` | 115-p6-root | corrected | permission | 当事人和辩护人、诉讼代理人、利害关系人 | 向上一级人民检察院申诉 | 1 | high | 第115条末款第三句是上一级检察院申诉权；人民检察院是受诉机关而非申诉主体，actor应回指主干权利人，stage改review。 |
| 45 | `criminal-procedure-law-2012-a115-p6-root-410` | 115-p6-root | corrected | duty | 人民检察院 | 对申诉及时进行审查，情况属实的通知有关机关予以纠正 | 1 | high | 第115条末句是检察院审查申诉并纠正的义务；原条件误继承“人民检察院直接受理的案件”，且stage=service改为review；情况属实是通知纠正的条件，不能无条件并入动作。 |
| 46 | `criminal-procedure-law-2012-a116-p0-root-411` | 116-p0-root | corrected | duty | 人民检察院或者公安机关的侦查人员 | 负责进行讯问犯罪嫌疑人 | 0 | high | 第116条前句限定讯问必须由检察院或公安机关侦查人员进行；原actor=未标明遗漏义务主体，stage=general改为investigation。 |
| 47 | `criminal-procedure-law-2012-a116-p0-root-412` | 116-p0-root | corrected | prohibition | 侦查人员 | 讯问时少于二人 | 1 | high | 第116条中句禁止讯问人员少于二人；原actor=人员过泛，stage=general改为investigation，动作保持禁止对象“少于二人”。 |
| 48 | `criminal-procedure-law-2012-a116-p1-root-413` | 116-p1-root | corrected | duty | 侦查人员 | 在看守所内进行讯问 | 1 | high | 第116条第二款是在押犯罪嫌疑人讯问地点义务；actor由人员改为侦查人员，stage改investigation，时间条件“送交看守所羁押以后”保留。 |
| 49 | `criminal-procedure-law-2012-a117-p0-root-414` | 117-p0-root | corrected | permission | 侦查人员 | 传唤到犯罪嫌疑人所在市、县内的指定地点或者到他的住处进行讯问 | 0 | high | 第117条前句包含传唤权限与出示证明义务；root-414只承载传唤权限，删除“但是”残片和跨句例外，条件保留不需要逮捕拘留，actor补侦查人员，stage改investigation，并清除自继承。 |
| 50 | `criminal-procedure-law-2012-a117-p0-root-415` | 117-p0-root | corrected | duty | 侦查人员 | 出示人民检察院或者公安机关的证明文件 | 1 | high | 第117条前句的但书是传唤时的证明文件出示义务；原exceptions与priority误把本句自身义务当例外，现改为普通条件并继承权限规范root-414。 |
| 51 | `criminal-procedure-law-2012-a117-p0-root-416` | 117-p0-root | corrected | permission | 侦查人员 | 经出示工作证件口头传唤 | 1 | high | 第117条第二句是现场口头传唤权限；原action以“但”结尾，自继承且错误继承root-415，现清为root-414，actor补侦查人员，stage改investigation。 |
| 52 | `criminal-procedure-law-2012-a117-p0-root-417` | 117-p0-root | corrected | duty | 侦查人员 | 在讯问笔录中注明口头传唤情况 | 1 | high | 第117条第二句的“但应当”是口头传唤后的笔录注明义务；原actor未标明、自继承并错误继承root-415，现补主体并仅继承root-416。 |
| 53 | `criminal-procedure-law-2012-a117-p1-root-418` | 117-p1-root | corrected | prohibition | 侦查人员 | 传唤、拘传持续的时间超过十二小时 | 1 | high | 第117条第二款前句是一般时限禁止；补侦查人员主体和传唤拘传对象条件，time_scope保留十二小时，stage改investigation。 |
| 54 | `criminal-procedure-law-2012-a117-p1-root-419` | 117-p1-root | corrected | prohibition | 侦查人员 | 传唤、拘传持续的时间超过二十四小时 | 1 | high | 第117条第二款后句是特别重大复杂案件的延长时限；原条件把主体和对象混写，现拆出三项条件，time_scope保留二十四小时，stage改investigation。 |
| 55 | `criminal-procedure-law-2012-a117-p2-root-420` | 117-p2-root | corrected | prohibition | 侦查人员 | 以连续传唤、拘传的形式变相拘禁犯罪嫌疑人 | 1 | high | 第117条第三款前句是独立禁止变相拘禁规范；原conditions误继承案情特别重大复杂和时限，actor未标明，现清空条件并补侦查人员，stage改investigation。 |
| 56 | `criminal-procedure-law-2012-a117-p2-root-421` | 117-p2-root | corrected | duty | 侦查人员 | 保证犯罪嫌疑人的饮食和必要的休息时间 | 1 | high | 第117条第三款后句是传唤拘传期间饮食休息保障义务；原conditions误继承特别重大复杂和时限，actor未标明，现恢复适用条件并补主体，stage改investigation。 |
| 57 | `criminal-procedure-law-2012-a118-p0-root-422` | 118-p0-root | corrected | duty | 侦查人员 | 首先讯问犯罪嫌疑人是否有犯罪行为，让他陈述有罪的情节或者无罪的辩解，然后向他提出问题 | 0 | high | 第118条前句是侦查人员讯问顺序义务；actor由人员明确为侦查人员，stage由pre_decision改为investigation，动作保持先有罪提问、陈述辩解、再提问题的顺序。 |
| 58 | `criminal-procedure-law-2012-a118-p0-root-423` | 118-p0-root | corrected | duty | 犯罪嫌疑人 | 如实回答侦查人员的提问 | 1 | high | 第118条中句义务主体是犯罪嫌疑人，不是侦查人员；原actor=人员错误，stage由pre_decision改investigation，动作补明回答对象。 |
| 59 | `criminal-procedure-law-2012-a118-p0-root-424` | 118-p0-root | corrected | right | 犯罪嫌疑人 | 拒绝回答与本案无关的问题 | 1 | high | 第118条但书是犯罪嫌疑人对本案无关问题的拒绝回答权；原other和actor=人员均错误，现改right/犯罪嫌疑人并作为root-423义务的例外，stage改investigation。 |
| 60 | `criminal-procedure-law-2012-a118-p1-root-425` | 118-p1-root | corrected | duty | 侦查人员 | 告知犯罪嫌疑人如实供述自己罪行可以从宽处理的法律规定 | 0 | high | 第118条第二款是侦查人员的从宽告知义务；原action遗漏“可以从宽处理的法律规定”，actor由人员明确为侦查人员，stage由pre_decision改investigation。 |
| 61 | `criminal-procedure-law-2012-a118-p1-root-426` | 118-p1-root | rejected | - | - | 拒绝独立实例，内容已并入保留主干 | 0 | high | 第118条第二款只有一项侦查人员告知义务；root-426把同一span中的“可以从宽处理”误拆为犯罪嫌疑人权限，既无独立“可以”规范，也无独立权利主体，动作只是法律规定内容，故拒绝并合并至root-425。 |
| 62 | `criminal-procedure-law-2012-a119-p0-root-427` | 119-p0-root | corrected | duty | 侦查人员 | 讯问聋、哑犯罪嫌疑人时有通晓聋、哑手势的人参加，并且将这种情况记明笔录 | 0 | high | 第119条是聋哑犯罪嫌疑人讯问的手语参加和笔录义务；原actor未标明，stage=general改investigation，补侦查人员主体。 |
| 63 | `criminal-procedure-law-2012-a120-p0-root-428` | 120-p0-root | corrected | duty | 侦查人员 | 将讯问笔录交犯罪嫌疑人核对 | 0 | high | 第120条前句包含核对义务和无阅读能力时宣读义务；root-428专司交犯罪嫌疑人核对，删除“对于没有阅读能力的”跨句残片，清除自继承并补主体。 |
| 64 | `criminal-procedure-law-2012-a120-p0-root-429` | 120-p0-root | corrected | duty | 侦查人员 | 向没有阅读能力的犯罪嫌疑人宣读讯问笔录 | 1 | high | 第120条前句第二义务是在犯罪嫌疑人无阅读能力时宣读；原conditions=[]遗漏关键条件，清除自继承并改继承核对规范root-428，补侦查人员主体。 |
| 65 | `criminal-procedure-law-2012-a120-p0-root-430` | 120-p0-root | corrected | permission | 犯罪嫌疑人 | 提出补充或者改正 | 1 | high | 第120条第二句是犯罪嫌疑人对笔录遗漏差错的补充改正权；原actor未标明，stage=general改investigation，继承核对规范root-428而非宣读规范root-429。 |
| 66 | `criminal-procedure-law-2012-a120-p0-root-431` | 120-p0-root | corrected | duty | 犯罪嫌疑人 | 承认笔录没有错误后签名或者盖章 | 1 | high | 第120条第三句签名盖章义务主体是犯罪嫌疑人；原actor未标明，stage=general改investigation，继承核对规范root-428，条件保留承认无错误后。 |
| 67 | `criminal-procedure-law-2012-a120-p0-root-432` | 120-p0-root | corrected | duty | 侦查人员 | 在笔录上签名 | 1 | high | 第120条第四句是侦查人员笔录签名义务；原conditions误继承“犯罪嫌疑人承认笔录没有错误后”，该条件属于上一句，现清空并补完整侦查人员主体，stage改investigation。 |
| 68 | `criminal-procedure-law-2012-a120-p0-root-433` | 120-p0-root | corrected | duty | 侦查人员 | 准许犯罪嫌疑人请求自行书写供述 | 0 | high | 第120条第五句是侦查人员准许自行书写供述的义务；原actor=人员过泛，stage=general改investigation，动作补明准许对象。 |
| 69 | `criminal-procedure-law-2012-a120-p0-root-434` | 120-p0-root | corrected | permission | 侦查人员 | 必要时要犯罪嫌疑人亲笔书写供词 | 1 | high | 第120条末句是侦查人员在必要时要求亲笔书写供词的权限；原conditions以“也”残片结尾，现改为完整必要性条件，stage改investigation。 |
| 70 | `criminal-procedure-law-2012-a121-p0-root-435` | 121-p0-root | corrected | permission | 侦查人员 | 对讯问过程进行录音或者录像 | 0 | high | 第121条前句是侦查人员讯问录音录像权限；原actor=人员泛化，stage=general改investigation，其他字段正确。 |
| 71 | `criminal-procedure-law-2012-a121-p0-root-436` | 121-p0-root | corrected | duty | 侦查人员 | 对讯问过程进行录音或者录像 | 1 | high | 第121条后句是特定案件的录音录像义务；原actor=人员泛化、stage=general，现补侦查人员并改investigation，条件拆分两类案件，继承一般录音录像权限规范root-435。 |
| 72 | `criminal-procedure-law-2012-a121-p1-root-437` | 121-p1-root | corrected | duty | 侦查人员 | 全程进行录音或者录像，保持完整性 | 2 | high | 第121条第二款是所有录音录像的全程完整性义务；原条件误限于可能判处无期死刑或其他重大案件，现改为已进行录音录像的一般条件，继承一般权限和特定义务两例，stage改investigation。 |
| 73 | `criminal-procedure-law-2012-a122-p0-root-438` | 122-p0-root | corrected | permission | 侦查人员 | 在现场询问证人 | 0 | high | 第122条前句含三个地点权限分支；root-438只承载现场询问，原action以“也”残片结尾，现删除残片，actor明确为侦查人员，stage由service改investigation。 |
| 74 | `criminal-procedure-law-2012-a122-p0-root-439` | 122-p0-root | corrected | permission | 侦查人员 | 到证人所在单位、住处或者证人提出的地点询问证人 | 1 | high | 第122条第二分支是到证人单位、住处或其提出地点询问的权限；原action混入下一分支“在必要的时候”，现删除跨句残片，stage由service改investigation。 |
| 75 | `criminal-procedure-law-2012-a122-p0-root-440` | 122-p0-root | corrected | permission | 侦查人员 | 通知证人到人民检察院或者公安机关提供证言 | 1 | high | 第122条第三分支是必要时通知证人到检察院或公安机关作证的权限；原conditions=[]遗漏必要性条件，stage由service改investigation，actor明确为侦查人员。 |
| 76 | `criminal-procedure-law-2012-a122-p0-root-441` | 122-p0-root | corrected | duty | 侦查人员 | 在现场询问证人时出示工作证件 | 1 | high | 第122条第二句含两个证件出示义务；root-441只承载现场询问出示工作证件，原action混入下一地点分支，现删除残片，stage由service改investigation。 |
| 77 | `criminal-procedure-law-2012-a122-p0-root-442` | 122-p0-root | corrected | duty | 侦查人员 | 到证人所在单位、住处或者证人提出的地点询问证人时出示证明文件 | 1 | high | 第122条第二句后一义务是在单位、住处或证人提出地点询问时出示证明文件；原conditions误为在现场询问证人，现改正地点条件并继承root-439，stage改investigation。 |
| 78 | `criminal-procedure-law-2012-a122-p1-root-443` | 122-p1-root | corrected | duty | 侦查人员 | 个别进行询问证人 | 1 | high | 第122条第二款是个别询问义务；原conditions误为在现场询问证人，现恢复询问证人的一般条件，actor明确侦查人员，stage由service改investigation。 |
| 79 | `criminal-procedure-law-2012-a123-p0-root-444` | 123-p0-root | corrected | duty | 侦查人员 | 告知证人应当如实提供证据、证言和有意作伪证或者隐匿罪证要负的法律责任 | 0 | high | 第123条只有一项侦查人员对证人的告知义务；原action截断为“告知他”，条件空、actor未标明且自继承，现补全主体、对象和告知内容并清除自继承。 |
| 80 | `criminal-procedure-law-2012-a123-p0-root-445` | 123-p0-root | rejected | - | - | 拒绝独立实例，内容已并入保留主干 | 0 | high | 第123条同span重复实例；root-445把证人如实作证和伪证隐匿罪证责任误作独立duty，既无独立规范模态，也不是询问机关的告知义务，完整内容已保留在root-444，故拒绝并合并。 |
| 81 | `criminal-procedure-law-2012-a124-p0-root-446` | 124-p0-root | corrected | procedure | 侦查人员 | 将本法第一百二十条的规定适用于询问证人 | 7 | high | 第124条是第120条讯问笔录规则向证人询问的转致；原action含条号整句、actor未标明、stage=general，现明确侦查人员与准用动作，并完整继承第120条七项规范。 |
| 82 | `criminal-procedure-law-2012-a125-p0-root-447` | 125-p0-root | corrected | procedure | 侦查人员 | 将本节询问证人的各项规定适用于询问被害人 | 8 | high | 第125条是询问被害人准用本节规定的转致；原action含条号整句、actor未标明、stage=general，现明确侦查人员与准用动作，并继承第122至124条的询问证人规范。 |
| 83 | `criminal-procedure-law-2012-a126-p0-root-448` | 126-p0-root | corrected | duty | 侦查人员 | 对与犯罪有关的场所、物品、人身、尸体进行勘验或者检查 | 0 | high | 第126条前句是侦查人员勘验检查义务；原actor=人员泛化、conditions混入主体，现补明主体与对象范围，stage=investigation保持。 |
| 84 | `criminal-procedure-law-2012-a126-p0-root-449` | 126-p0-root | corrected | permission | 侦查人员 | 指派或者聘请具有专门知识的人，在侦查人员的主持下进行勘验、检查 | 1 | high | 第126条后句是必要时指派聘请专家勘验检查的权限；原actor=人员泛化，现明确侦查人员，条件“必要的时候”保留，继承基础勘验检查义务root-448。 |
| 85 | `criminal-procedure-law-2012-a127-p0-root-450` | 127-p0-root | corrected | duty | 任何单位和个人 | 保护犯罪现场，并且立即通知公安机关派员勘验 | 0 | high | 第127条是任何单位和个人的现场保护及立即通知义务；原other、actor=个人、action含条号且stage=service，现改duty/任何单位和个人，动作去条号，阶段改investigation。 |
| 86 | `criminal-procedure-law-2012-a128-p0-root-451` | 128-p0-root | corrected | duty | 侦查人员 | 执行勘验、检查时持有证明文件 | 0 | high | 第128条是侦查人员执行勘验检查的证明文件持有义务；原actor=人员泛化且conditions=[]遗漏执行语境，现补全主体和条件。 |
| 87 | `criminal-procedure-law-2012-a129-p0-root-452` | 129-p0-root | corrected | duty | 公安机关 | 对死因不明的尸体决定解剖，并且通知死者家属到场 | 0 | high | 第129条同时规定公安机关决定解剖权和通知死者家属义务；原right与action合并两种模态，现按完整句以duty承载解剖决定及通知义务，条件恢复死因不明，stage由service改investigation。 |
| 88 | `criminal-procedure-law-2012-a130-p0-root-453` | 130-p0-root | corrected | permission | 侦查人员 | 对人身进行检查 | 0 | high | 第130条前句包含人身检查和生物样本提取两个权限分支；root-453只承载检查，actor由未标明明确为侦查人员，清除自继承，目的条件保留。 |
| 89 | `criminal-procedure-law-2012-a130-p0-root-454` | 130-p0-root | corrected | permission | 侦查人员 | 提取指纹信息，采集血液、尿液等生物样本 | 1 | high | 第130条第二权限分支是提取指纹和采集生物样本；原actor未标明，现补侦查人员并继承检查权限root-453，目的条件保持完整。 |
| 90 | `criminal-procedure-law-2012-a130-p1-root-455` | 130-p1-root | corrected | permission | 侦查人员 | 强制检查 | 1 | high | 第130条第二款是拒绝检查且侦查人员认为必要时的强制检查权限；原actor=人员泛化，现明确主体并拆分累积条件，继承一般检查权限root-453。 |
| 91 | `criminal-procedure-law-2012-a130-p2-root-456` | 130-p2-root | corrected | duty | 侦查人员 | 由女工作人员或者医师进行检查妇女的身体 | 1 | high | 第130条第三款是妇女身体检查人员限定义务；原actor=人员混淆义务主体与执行人员，现明确义务主体为侦查人员，女工作人员或医师是实际执行者，继承一般检查权限root-453。 |
| 92 | `criminal-procedure-law-2012-a131-p0-root-457` | 131-p0-root | corrected | duty | 侦查人员 | 将勘验、检查的情况写成笔录，由参加勘验、检查的人和见证人签名或者盖章 | 0 | high | 第131条是勘验检查笔录及参加人、见证人签名盖章义务；原actor未标明，现补侦查人员为笔录义务主体，签名主体在动作中完整保留。 |
| 93 | `criminal-procedure-law-2012-a132-p0-root-458` | 132-p0-root | corrected | permission | 人民检察院 | 要求公安机关复验、复查 | 0 | high | 第132条含两个权限分支；root-458只承载要求公安机关复验复查，原action以“并且”残片结尾，现删除残片并拆分完整条件。 |
| 94 | `criminal-procedure-law-2012-a132-p0-root-459` | 132-p0-root | corrected | permission | 人民检察院 | 派检察人员参加复验、复查 | 1 | high | 第132条第二权限分支是派检察人员参加；动作补明参加对象为复验复查，条件拆为审查语境、勘验检查对象和需要三点，并继承root-458。 |
| 95 | `criminal-procedure-law-2012-a133-p0-root-460` | 133-p0-root | corrected | permission | 公安机关 | 进行侦查实验 | 0 | high | 第133条前句是侦查实验权限；原stage=general改investigation，条件拆分目的、必要性和负责人批准三项累积条件。 |
| 96 | `criminal-procedure-law-2012-a133-p1-root-461` | 133-p1-root | corrected | duty | 侦查人员 | 将侦查实验的情况写成笔录，由参加实验的人签名或者盖章 | 1 | high | 第133条第二款是实验笔录及参加人签名盖章义务；原actor=公安机关把机关当具体义务主体，现明确侦查人员，stage由general改investigation，并继承实验权限root-460。 |
| 97 | `criminal-procedure-law-2012-a133-p2-root-462` | 133-p2-root | corrected | prohibition | 侦查人员 | 在侦查实验中实施足以造成危险、侮辱人格或者有伤风化的行为 | 1 | high | 第133条第三款禁止侦查实验中的危险、侮辱人格或有伤风化行为；原actor=公安机关泛化，conditions误为实验情况，现明确侦查人员并恢复实验语境，stage由general改investigation。 |
| 98 | `criminal-procedure-law-2012-a134-p0-root-463` | 134-p0-root | corrected | permission | 侦查人员 | 对犯罪嫌疑人以及可能隐藏罪犯或者犯罪证据的人的身体、物品、住处和其他有关的地方进行搜查 | 0 | high | 第134条是侦查人员搜查权限；原actor=人员泛化、stage=general且conditions=[]遗漏目的，现补明主体、目的条件并改investigation。 |
| 99 | `criminal-procedure-law-2012-a135-p0-root-464` | 135-p0-root | corrected | duty | 任何单位和个人 | 按照人民检察院和公安机关的要求交出证据 | 0 | high | 第135条是任何单位和个人按检察院、公安机关要求交出证据的义务；原permission/公安机关完全误判，现改duty/任何单位和个人，动作保留交出证据并补要求条件，stage改investigation。 |
| 100 | `criminal-procedure-law-2012-a136-p0-root-465` | 136-p0-root | corrected | duty | 侦查人员 | 进行搜查时向被搜查人出示搜查证 | 0 | high | 第136条前句是搜查证出示义务；原actor未标明、stage=general，现补侦查人员主体和搜查语境，stage改investigation。 |

## 八、交付校验

- 输入100行、输出100行，norm_id 一一对应且无重复、无遗漏。
- 100/100 原引文与 normalized 条文及 inventory span 逐字一致；100/100 为 region=main、table={}。
- 98个 corrected 均提供完整 corrected_template 与 corrected_applicability；2个 rejected 的两字段均为 null。
- corrected_quote 全部为 null；corrected_inherited_from 仅使用本切片或本 inventory 中真实存在的 norm_id。
- confidence 仅使用 high/medium/low；official_url 均为国家法律法规数据库对应文档链接。
- 未修改 inventory、黄金集、normalized、源码或 Lean 文件。
