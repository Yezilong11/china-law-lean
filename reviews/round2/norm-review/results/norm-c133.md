# norm-c133 规范实例复核报告

复核对象：[norm-c133.jsonl](<reviews/round2/norm-review/slices-compact/norm-c133.jsonl>) 全部 **100** 个实例，均为 `criminal-procedure-law-2012`（《中华人民共和国刑事诉讼法》2012年 normalized 版本）第77—106条。

## 一、范围、依据与校验

- 逐条对照 [criminal-procedure-law-2012.json](<data/normalized/criminal-procedure-law-2012.json#L1010-L1389>) 对应条文与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 中同名实例。100/100 `norm_id` 唯一且存在于 inventory；100/100 quote 与 normalized 条文连续子串及 inventory span 逐字一致；100/100 为 `region=main`、`table={}`。因此无 `corrected_quote` 非空行，无表格元数据修正。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)/[major-defects.json](<reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 两项针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词/整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 报告不涉及本片正文条款；当前 inventory 的 `criminal-procedure-law-2012.skipped_fragments=[]`。
- 官方文本来源：国家法律法规数据库《中华人民共和国刑事诉讼法》https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf73b09063b（normalized 元数据，2012年版本，2026-12-11取得）。本复核以仓内2012年文本为准，不回填其他版本。

判定口径：

1. 逮捕、拘留的决策权限归 `decision`；侦查中的先行拘留、扭送、讯问归 `investigation`；提请审查批准及期间延长归 `pre_decision`；执行逮捕、送押、释放、变更强制措施归 `execution`；通知、送达归 `service`；复议复核、附带民事诉讼、羁押必要性审查归 `review`；期间计算和用语定义归 `general`。
2. 条文未明示主体时保留“未标明”，不以“国家”或审查/适用对象替代行为主体；同句后段主体依前句明确机关补足，并在 `inherited_from` 中保留语境。
3. 第79、80、82条列举项保留为择一分支，直接继承本条主干，模态分别随主干为 `duty`/`permission`；动作去项号，分支条件同时保留主干共同要件。
4. “除……以外”拆为正向条件与完整 `exceptions`；“但是必须”是并列义务而非例外；期限、刑罚门槛、期间计算规则不混作程序 `time_scope`。
5. 同文同span的动作残片、派生禁止和对象短语合并/拒绝；第106条定义列表引导句拒绝为结构噪声。复合动作在当前一行内完整保留，并另列工程原子化建议。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 7 |
| corrected | 88 |
| rejected | 5 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **98**、medium **2**、low **0**。

修正后模态分布（不含拒绝）：definition=4、duty=51、effect=1、permission=30、procedure=4、prohibition=1、right=4。

修正后阶段分布（不含拒绝）：decision=17、execution=18、general=6、investigation=16、pre_decision=6、review=19、service=13。

| 字段 | 修正实例数 |
|---|---:|
| modality | 26 |
| actor_role | 31 |
| action_key | 56 |
| consequence | 2 |
| stage | 56 |
| conditions | 85 |
| exceptions | 5 |
| time_scope | 12 |
| inherited_from | 41 |
| priority | 6 |

本片无 `needs_legal_review`：所有实体法问题均可依所审2012年条文确定；少量 `medium` 仅因第96条主体未明示及继承语境属于解释性建模。

## 三、主要缺陷与修复

1. **模态**：第79、80、82条分支由 `other` 改为承继主干的 `duty`/`permission`；第78、87、100、104、105条程序或权限残片归 `procedure`/`permission`；第103条期间口径归 `definition`/`effect`/`prohibition`。
2. **主体**：清除“国家”“人员”等误识别；补足第81条配合机关、第87条检察长、第92条公安机关、第95/97/99/100/105条权利主体或送达人。未明示主体不擅自拟制。
3. **动作**：删除条号、项号和连接词残片；修复第81、84、88、92、98、103、104、105条截断/混入下一主体或法律效果的动作。
4. **条件、例外与期间**：第79/80/82条分支补共同要件；第83、91条把“除……以外”拆成 exceptions；第88、89、93、102、103条修复错借条件、遗漏条件、自引用和例外作用域。
5. **阶段**：拘留/逮捕执行、侦查讯问、审查批准、复议复核、通知送达和期间计算分别归位，避免一律 `general` 或仅凭“通知/执行”关键词分类。
6. **引文与表格**：100/100引文准确，全部 `corrected_quote=null`；全部 `table={}`，不涉及 skipped-fragments 的表格/附件恢复。

## 四、拒绝、拆分与工程修复清单

| norm_id | 处理 | 理由 |
|---|---|---|
| `criminal-procedure-law-2012-a83-p1-root-293` | rejected/merge | 并入root-292的24小时time_scope；派生禁止不另成例。 |
| `criminal-procedure-law-2012-a84-p0-root-297` | rejected/merge | “拘留的时候”残片并入root-298。 |
| `criminal-procedure-law-2012-a92-p0-root-328` | rejected/merge | “逮捕的时候”残片并入root-329。 |
| `criminal-procedure-law-2012-a104-p0-root-360` | rejected/merge | “在期满以前完成的诉讼活动”是root-359的申请对象。 |
| `criminal-procedure-law-2012-a106-p0-root-365` | rejected | 定义列表引导句，非独立规范。 |

- 第78条root-267当前以复合 `procedure` 保留批准、决定、执行三环节；若要求原子规则，应拆为检察院批准、法院决定、公安执行三例并共享同一适用条件。
- 第86条root-306合并“询问证人等诉讼参与人”和“听取辩护律师意见”两项权限；第88条root-311、第90条root-323、第105条root-364也含复合动作。当前一行已完整承载，工程侧可按主体—动作原子化拆分。
- 第79/80/82条分支均直接继承主干，不得串行继承；第103条root-357/358已区分一般节假日延期规则与在押例外。
- 第106条后续六个“是指”定义项不在本片，应作为 `definition` 规范/定义库条目单独复核，不得恢复本引导句。
- 第96条释放、取保候审主体在条文中未明示，本稿保留“未标明”；若项目政策要求依职权补全，应由法律专家统一裁定，不得逐条猜造。

## 五、需仲裁清单

无 `needs_legal_review` 项。需工程政策统一而非法律仲裁的事项：复合动作是否强制原子化、未明示主体是否允许上下文补全，以及逮捕决策采用 `decision` 而非更粗的 `investigation` 的阶段粒度。

## 六、逐条覆盖索引（100/100）

完整修正模板、适用性、继承、证据与官方链接见同目录 [norm-c133.jsonl](<reviews/round2/norm-review/results/norm-c133.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 模态/主体 | action_key | stage | time_scope | 置信度 |
|---:|---|---|---|---|---|---|---|---|
| 1 | `criminal-procedure-law-2012-a77-p1-root-266` | 77/p1/root | corrected | duty / 人民法院、人民检察院和公安机关 | 及时通知被取保候审、监视居住人和有关单位 | service | — | high |
| 2 | `criminal-procedure-law-2012-a78-p0-root-267` | 78/p0/root | corrected | procedure / 人民检察院、人民法院、公安机关 | 经人民检察院批准或者人民法院决定，由公安机关执行逮捕 | execution | — | high |
| 3 | `criminal-procedure-law-2012-a79-p0-root-268` | 79/p0/root | corrected | duty / 未标明 | 予以逮捕 | decision | — | high |
| 4 | `criminal-procedure-law-2012-a79-p1-一-269` | 79/p1/一 | corrected | duty / 未标明 | 予以逮捕 | decision | — | high |
| 5 | `criminal-procedure-law-2012-a79-p2-二-270` | 79/p2/二 | corrected | duty / 未标明 | 予以逮捕 | decision | — | high |
| 6 | `criminal-procedure-law-2012-a79-p3-三-271` | 79/p3/三 | corrected | duty / 未标明 | 予以逮捕 | decision | — | high |
| 7 | `criminal-procedure-law-2012-a79-p4-四-272` | 79/p4/四 | corrected | duty / 未标明 | 予以逮捕 | decision | — | high |
| 8 | `criminal-procedure-law-2012-a79-p5-五-273` | 79/p5/五 | corrected | duty / 未标明 | 予以逮捕 | decision | — | high |
| 9 | `criminal-procedure-law-2012-a79-p6-root-274` | 79/p6/root | corrected | duty / 未标明 | 予以逮捕 | decision | — | high |
| 10 | `criminal-procedure-law-2012-a79-p7-root-275` | 79/p7/root | corrected | permission / 未标明 | 予以逮捕 | decision | — | high |
| 11 | `criminal-procedure-law-2012-a80-p0-root-276` | 80/p0/root | corrected | permission / 公安机关 | 先行拘留 | investigation | — | high |
| 12 | `criminal-procedure-law-2012-a80-p1-一-277` | 80/p1/一 | corrected | permission / 公安机关 | 先行拘留 | investigation | — | high |
| 13 | `criminal-procedure-law-2012-a80-p2-二-278` | 80/p2/二 | corrected | permission / 公安机关 | 先行拘留 | investigation | — | high |
| 14 | `criminal-procedure-law-2012-a80-p3-三-279` | 80/p3/三 | corrected | permission / 公安机关 | 先行拘留 | investigation | — | high |
| 15 | `criminal-procedure-law-2012-a80-p4-四-280` | 80/p4/四 | corrected | permission / 公安机关 | 先行拘留 | investigation | — | high |
| 16 | `criminal-procedure-law-2012-a80-p5-五-281` | 80/p5/五 | corrected | permission / 公安机关 | 先行拘留 | investigation | — | high |
| 17 | `criminal-procedure-law-2012-a80-p6-六-282` | 80/p6/六 | corrected | permission / 公安机关 | 先行拘留 | investigation | — | high |
| 18 | `criminal-procedure-law-2012-a80-p7-七-283` | 80/p7/七 | corrected | permission / 公安机关 | 先行拘留 | investigation | — | high |
| 19 | `criminal-procedure-law-2012-a81-p0-root-284` | 81/p0/root | corrected | duty / 公安机关 | 通知被拘留、逮捕人所在地的公安机关 | service | — | high |
| 20 | `criminal-procedure-law-2012-a81-p0-root-285` | 81/p0/root | corrected | duty / 被拘留、逮捕人所在地的公安机关 | 予以配合 | service | — | high |
| 21 | `criminal-procedure-law-2012-a82-p0-root-286` | 82/p0/root | corrected | permission / 任何公民 | 立即扭送公安机关、人民检察院或者人民法院处理 | investigation | — | high |
| 22 | `criminal-procedure-law-2012-a82-p1-一-287` | 82/p1/一 | corrected | permission / 任何公民 | 立即扭送公安机关、人民检察院或者人民法院处理 | investigation | — | high |
| 23 | `criminal-procedure-law-2012-a82-p2-二-288` | 82/p2/二 | corrected | permission / 任何公民 | 立即扭送公安机关、人民检察院或者人民法院处理 | investigation | — | high |
| 24 | `criminal-procedure-law-2012-a82-p3-三-289` | 82/p3/三 | corrected | permission / 任何公民 | 立即扭送公安机关、人民检察院或者人民法院处理 | investigation | — | high |
| 25 | `criminal-procedure-law-2012-a82-p4-四-290` | 82/p4/四 | corrected | permission / 任何公民 | 立即扭送公安机关、人民检察院或者人民法院处理 | investigation | — | high |
| 26 | `criminal-procedure-law-2012-a83-p0-root-291` | 83/p0/root | corrected | duty / 公安机关 | 出示拘留证 | execution | — | high |
| 27 | `criminal-procedure-law-2012-a83-p1-root-292` | 83/p1/root | corrected | duty / 公安机关 | 立即将被拘留人送看守所羁押 | execution | 至迟不得超过二十四小时 | high |
| 28 | `criminal-procedure-law-2012-a83-p1-root-293` | 83/p1/root | rejected | — | — | — | — | high |
| 29 | `criminal-procedure-law-2012-a83-p1-root-294` | 83/p1/root | corrected | duty / 公安机关 | 在拘留后二十四小时以内通知被拘留人的家属 | service | 拘留后二十四小时以内 | high |
| 30 | `criminal-procedure-law-2012-a83-p1-root-295` | 83/p1/root | corrected | duty / 公安机关 | 立即通知被拘留人的家属 | service | — | high |
| 31 | `criminal-procedure-law-2012-a84-p0-root-296` | 84/p0/root | corrected | duty / 公安机关 | 进行讯问 | investigation | 拘留后的二十四小时以内 | high |
| 32 | `criminal-procedure-law-2012-a84-p0-root-297` | 84/p0/root | rejected | — | — | — | — | high |
| 33 | `criminal-procedure-law-2012-a84-p0-root-298` | 84/p0/root | corrected | duty / 公安机关 | 立即释放，发给释放证明 | execution | — | high |
| 34 | `criminal-procedure-law-2012-a85-p0-root-299` | 85/p0/root | corrected | duty / 公安机关 | 写出提请批准逮捕书，连同案卷材料、证据，一并移送同级人民检察院审查批准 | pre_decision | — | high |
| 35 | `criminal-procedure-law-2012-a85-p0-root-300` | 85/p0/root | corrected | permission / 人民检察院 | 派人参加公安机关对于重大案件的讨论 | investigation | — | high |
| 36 | `criminal-procedure-law-2012-a86-p0-root-301` | 86/p0/root | corrected | permission / 人民检察院 | 讯问犯罪嫌疑人 | review | — | high |
| 37 | `criminal-procedure-law-2012-a86-p0-root-302` | 86/p0/root | corrected | duty / 人民检察院 | 讯问犯罪嫌疑人 | review | — | high |
| 38 | `criminal-procedure-law-2012-a86-p1-一-303` | 86/p1/一 | corrected | duty / 人民检察院 | 讯问犯罪嫌疑人 | review | — | high |
| 39 | `criminal-procedure-law-2012-a86-p2-二-304` | 86/p2/二 | corrected | duty / 人民检察院 | 讯问犯罪嫌疑人 | review | — | high |
| 40 | `criminal-procedure-law-2012-a86-p3-三-305` | 86/p3/三 | corrected | duty / 人民检察院 | 讯问犯罪嫌疑人 | review | — | high |
| 41 | `criminal-procedure-law-2012-a86-p4-root-306` | 86/p4/root | corrected | permission / 人民检察院 | 询问证人等诉讼参与人，听取辩护律师的意见 | review | — | high |
| 42 | `criminal-procedure-law-2012-a86-p4-root-307` | 86/p4/root | confirmed_correct | duty / 人民检察院 | 听取辩护律师的意见 | review | — | high |
| 43 | `criminal-procedure-law-2012-a87-p0-root-308` | 87/p0/root | corrected | procedure / 检察长 | 决定审查批准逮捕犯罪嫌疑人 | decision | — | high |
| 44 | `criminal-procedure-law-2012-a87-p0-root-309` | 87/p0/root | corrected | duty / 人民检察院 | 提交检察委员会讨论决定 | decision | — | high |
| 45 | `criminal-procedure-law-2012-a88-p0-root-310` | 88/p0/root | confirmed_correct | duty / 人民检察院 | 根据情况分别作出批准逮捕或者不批准逮捕的决定 | decision | — | high |
| 46 | `criminal-procedure-law-2012-a88-p0-root-311` | 88/p0/root | corrected | duty / 公安机关 | 立即执行，并且将执行情况及时通知人民检察院 | execution | — | high |
| 47 | `criminal-procedure-law-2012-a88-p0-root-312` | 88/p0/root | corrected | duty / 人民检察院 | 说明理由 | decision | — | high |
| 48 | `criminal-procedure-law-2012-a88-p0-root-313` | 88/p0/root | corrected | duty / 人民检察院 | 同时通知公安机关 | service | — | high |
| 49 | `criminal-procedure-law-2012-a89-p0-root-314` | 89/p0/root | corrected | duty / 公安机关 | 提请人民检察院审查批准 | pre_decision | 拘留后的三日以内 | high |
| 50 | `criminal-procedure-law-2012-a89-p0-root-315` | 89/p0/root | corrected | permission / 公安机关 | 延长提请审查批准的时间 | pre_decision | 一日至四日 | high |
| 51 | `criminal-procedure-law-2012-a89-p1-root-316` | 89/p1/root | corrected | permission / 公安机关 | 延长提请审查批准的时间至三十日 | pre_decision | 三十日 | high |
| 52 | `criminal-procedure-law-2012-a89-p2-root-317` | 89/p2/root | corrected | duty / 人民检察院 | 作出批准逮捕或者不批准逮捕的决定 | decision | 七日以内 | high |
| 53 | `criminal-procedure-law-2012-a89-p2-root-318` | 89/p2/root | corrected | duty / 公安机关 | 立即释放，并且将执行情况及时通知人民检察院 | execution | — | high |
| 54 | `criminal-procedure-law-2012-a89-p2-root-319` | 89/p2/root | corrected | duty / 公安机关 | 依法取保候审或者监视居住 | execution | — | high |
| 55 | `criminal-procedure-law-2012-a90-p0-root-320` | 90/p0/root | corrected | permission / 公安机关 | 要求复议 | review | — | high |
| 56 | `criminal-procedure-law-2012-a90-p0-root-321` | 90/p0/root | corrected | duty / 公安机关 | 立即释放被拘留的人 | execution | — | high |
| 57 | `criminal-procedure-law-2012-a90-p0-root-322` | 90/p0/root | corrected | permission / 公安机关 | 向上一级人民检察院提请复核 | review | — | high |
| 58 | `criminal-procedure-law-2012-a90-p0-root-323` | 90/p0/root | corrected | duty / 上级人民检察院 | 立即复核，作出是否变更的决定，通知下级人民检察院和公安机关执行 | review | — | high |
| 59 | `criminal-procedure-law-2012-a91-p0-root-324` | 91/p0/root | corrected | duty / 公安机关 | 出示逮捕证 | execution | — | high |
| 60 | `criminal-procedure-law-2012-a91-p1-root-325` | 91/p1/root | corrected | duty / 公安机关 | 立即将被逮捕人送看守所羁押 | execution | — | high |
| 61 | `criminal-procedure-law-2012-a91-p1-root-326` | 91/p1/root | corrected | duty / 公安机关 | 在逮捕后二十四小时以内通知被逮捕人的家属 | service | 逮捕后二十四小时以内 | high |
| 62 | `criminal-procedure-law-2012-a92-p0-root-327` | 92/p0/root | corrected | duty / 人民法院、人民检察院和公安机关 | 进行讯问 | investigation | 逮捕后的二十四小时以内 | high |
| 63 | `criminal-procedure-law-2012-a92-p0-root-328` | 92/p0/root | rejected | — | — | — | — | high |
| 64 | `criminal-procedure-law-2012-a92-p0-root-329` | 92/p0/root | corrected | duty / 人民法院、人民检察院和公安机关 | 立即释放，发给释放证明 | execution | — | high |
| 65 | `criminal-procedure-law-2012-a93-p0-root-330` | 93/p0/root | corrected | duty / 人民检察院 | 对羁押的必要性进行审查 | review | — | high |
| 66 | `criminal-procedure-law-2012-a93-p0-root-331` | 93/p0/root | corrected | duty / 人民检察院 | 建议予以释放或者变更强制措施 | review | — | high |
| 67 | `criminal-procedure-law-2012-a93-p0-root-332` | 93/p0/root | corrected | duty / 有关机关 | 将处理情况通知人民检察院 | service | 十日以内 | high |
| 68 | `criminal-procedure-law-2012-a94-p0-root-333` | 94/p0/root | corrected | duty / 人民法院、人民检察院和公安机关 | 及时撤销或者变更强制措施 | execution | — | high |
| 69 | `criminal-procedure-law-2012-a94-p0-root-334` | 94/p0/root | confirmed_correct | duty / 公安机关 | 通知原批准的人民检察院 | service | — | high |
| 70 | `criminal-procedure-law-2012-a95-p0-root-335` | 95/p0/root | corrected | right / 犯罪嫌疑人、被告人及其法定代理人、近亲属或者辩护人 | 申请变更强制措施 | execution | — | high |
| 71 | `criminal-procedure-law-2012-a95-p0-root-336` | 95/p0/root | confirmed_correct | duty / 人民法院、人民检察院和公安机关 | 在三日以内作出决定 | decision | 三日 | high |
| 72 | `criminal-procedure-law-2012-a95-p0-root-337` | 95/p0/root | corrected | duty / 人民法院、人民检察院和公安机关 | 告知申请人，并说明不同意的理由 | decision | — | high |
| 73 | `criminal-procedure-law-2012-a96-p0-root-338` | 96/p0/root | corrected | duty / 未标明 | 予以释放 | execution | — | medium |
| 74 | `criminal-procedure-law-2012-a96-p0-root-339` | 96/p0/root | corrected | permission / 未标明 | 取保候审或者监视居住 | execution | — | medium |
| 75 | `criminal-procedure-law-2012-a97-p0-root-340` | 97/p0/root | confirmed_correct | duty / 人民法院、人民检察院或者公安机关 | 予以释放、解除取保候审、监视居住或者依法变更强制措施 | execution | — | high |
| 76 | `criminal-procedure-law-2012-a97-p0-root-341` | 97/p0/root | corrected | right / 犯罪嫌疑人、被告人及其法定代理人、近亲属或者辩护人 | 要求解除强制措施 | execution | — | high |
| 77 | `criminal-procedure-law-2012-a98-p0-root-342` | 98/p0/root | corrected | duty / 人民检察院 | 通知公安机关予以纠正 | review | — | high |
| 78 | `criminal-procedure-law-2012-a98-p0-root-343` | 98/p0/root | confirmed_correct | duty / 公安机关 | 将纠正情况通知人民检察院 | service | — | high |
| 79 | `criminal-procedure-law-2012-a99-p0-root-344` | 99/p0/root | corrected | right / 被害人 | 提起附带民事诉讼 | review | — | high |
| 80 | `criminal-procedure-law-2012-a99-p0-root-345` | 99/p0/root | corrected | right / 被害人的法定代理人、近亲属 | 提起附带民事诉讼 | review | — | high |
| 81 | `criminal-procedure-law-2012-a99-p1-root-346` | 99/p1/root | confirmed_correct | permission / 人民检察院 | 提起附带民事诉讼 | review | — | high |
| 82 | `criminal-procedure-law-2012-a100-p0-root-347` | 100/p0/root | corrected | permission / 人民法院 | 采取保全措施，查封、扣押或者冻结被告人的财产 | pre_decision | — | high |
| 83 | `criminal-procedure-law-2012-a100-p0-root-348` | 100/p0/root | corrected | permission / 附带民事诉讼原告人或者人民检察院 | 申请人民法院采取保全措施 | pre_decision | — | high |
| 84 | `criminal-procedure-law-2012-a100-p0-root-349` | 100/p0/root | corrected | procedure / 人民法院 | 适用民事诉讼法的有关规定 | execution | — | high |
| 85 | `criminal-procedure-law-2012-a101-p0-root-350` | 101/p0/root | corrected | permission / 人民法院 | 进行调解，或者根据物质损失情况作出判决、裁定 | decision | — | high |
| 86 | `criminal-procedure-law-2012-a102-p0-root-351` | 102/p0/root | corrected | duty / 人民法院 | 同刑事案件一并审判 | review | — | high |
| 87 | `criminal-procedure-law-2012-a102-p0-root-352` | 102/p0/root | corrected | permission / 同一审判组织 | 在刑事案件审判后继续审理附带民事诉讼 | review | — | high |
| 88 | `criminal-procedure-law-2012-a103-p0-root-353` | 103/p0/root | corrected | definition / 未标明 | 期间以时、日、月计算 | general | — | high |
| 89 | `criminal-procedure-law-2012-a103-p1-root-354` | 103/p1/root | corrected | definition / 未标明 | 期间开始的时和日不算在期间以内 | general | — | high |
| 90 | `criminal-procedure-law-2012-a103-p2-root-355` | 103/p2/root | corrected | definition / 未标明 | 法定期间不包括路途上的时间 | general | — | high |
| 91 | `criminal-procedure-law-2012-a103-p2-root-356` | 103/p2/root | corrected | effect / 未标明 | 不算过期 | general | — | high |
| 92 | `criminal-procedure-law-2012-a103-p3-root-357` | 103/p3/root | corrected | definition / 未标明 | 以节假日后的第一日为期满日期 | general | — | high |
| 93 | `criminal-procedure-law-2012-a103-p3-root-358` | 103/p3/root | corrected | prohibition / 未标明 | 因节假日而延长犯罪嫌疑人、被告人或者罪犯的在押期间 | general | — | high |
| 94 | `criminal-procedure-law-2012-a104-p0-root-359` | 104/p0/root | corrected | permission / 当事人 | 申请继续进行应当在期满以前完成的诉讼活动 | review | 五日 | high |
| 95 | `criminal-procedure-law-2012-a104-p0-root-360` | 104/p0/root | rejected | — | — | — | — | high |
| 96 | `criminal-procedure-law-2012-a104-p1-root-361` | 104/p1/root | corrected | procedure / 人民法院 | 裁定前款申请是否准许 | decision | — | high |
| 97 | `criminal-procedure-law-2012-a105-p0-root-362` | 105/p0/root | corrected | duty / 送达人 | 交给收件人本人 | service | — | high |
| 98 | `criminal-procedure-law-2012-a105-p0-root-363` | 105/p0/root | corrected | permission / 送达人 | 交给他的成年家属或者所在单位的负责人员代收 | service | — | high |
| 99 | `criminal-procedure-law-2012-a105-p1-root-364` | 105/p1/root | corrected | permission / 送达人 | 邀请他的邻居或者其他见证人到场，说明情况，把文件留在他的住处，在送达证上记明拒绝的事由、送达的日期，由送达人签名 | service | — | high |
| 100 | `criminal-procedure-law-2012-a106-p0-root-365` | 106/p0/root | rejected | — | — | — | — | high |

## 七、校验与限制

- JSONL共100行，`norm_id` 100/100唯一且与输入顺序一致；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 88个corrected行的模板与applicability成对且字段完整；5个rejected行修正对象为null；7个confirmed_correct行维持原实例。所有非空继承目标均存在于 inventory，且无自引用。
- 本轮只复核分配的100个实例，不推断全库错误率；未修改inventory、黄金集、源码或Lean文件。
