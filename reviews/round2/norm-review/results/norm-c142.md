# norm-c142 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c142.jsonl](<reviews/round2/norm-review/slices-compact/norm-c142.jsonl>) 全部 **100** 个实例，编号尾号 198—297，覆盖《中华人民共和国刑事诉讼法》（2018）第六十四条至第八十四条。
- 原文依据：[criminal-procedure-law-2018.json](<data/normalized/criminal-procedure-law-2018.json>) 第64—84条（L841—1111）；库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>)。100/100 原引文均为对应条文逐字连续子串，且与 inventory span 一致；compact 与 inventory 的语义字段一致（conditions/exceptions 在 compact 中压成文本数组）。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法第80—95条和立法法第111条，不直接涉及本片；本片沿用其“不得把对象当主体、不得留下介词/连接词残片、不得丢失触发条件、不得把权限误作义务”的复核标准。skipped-fragments 未列出本法，本片100条均为 `region=main`、`table={}`。
- 官方法源：国家法律法规数据库《中华人民共和国刑事诉讼法》<https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d1b81b01351>。URL 取自 normalized 元数据，未猜造。
- 本片核心问题为主体遗漏/错绑、动作残片或整句自指、条件跨款污染、列表项缺失主干继承、程序阶段误判、折算单位/量刑门槛误作 time_scope，以及同 span 重复残片。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 3 |
| corrected | 96 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **78**、medium **22**、low **0**。`corrected_quote` 非空 **0** 条；原引文无需改写，语义上下文通过 conditions、exceptions、action_text 与 inherited_from 恢复。

修正后模态分布（仅96条 corrected）：duty=39、permission=34、prohibition=14、penalty=2、right=3、effect=3、procedure=1。

修正后阶段分布（仅96条 corrected）：decision=30、execution=38、service=4、review=5、investigation=14、pre_decision=5。

96 个 corrected 实例的字段差异如下（同一实例可涉及多个字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 48 | other/procedure/penalty 等未精确表达权限、义务、权利或效果 |
| actor_role | 62 | 未标明、个人、国家、法律、司法机关等泛称或错绑 |
| action_key | 65 | 条号/项号、条件整句、连接词残尾或对象缺失 |
| action_text | 96 | 条号/项号清洗、主干动作重建或条件/主体混写清理 |
| consequence | 5 | 罚款、没收、刑责、折抵等后果未单列 |
| stage | 56 | general/review/service 等与决定、执行、侦查阶段不符 |
| conditions | 89 | “下列”占位、整句自指、跨款跨项污染或遗漏要件 |
| exceptions | 2 | “除无法通知”等未进入例外字段或禁止句误作例外 |
| time_scope | 9 | 漏“以内/以后”、把折算单位或量刑门槛当时限 |
| priority | 1 | 独立禁止误标 exception |
| inherited_from | 51 | 遗漏主干、逐项串联、自引用或错误跨句继承 |
| quote | 0 | 100/100 逐字准确，保留原 span |
| table | 0 | 本片无表格 |

## 三、关键法律裁决

1. **第64条证人保护**：第（四）（五）项不是孤立 other，而是三机关保护义务的可选/兜底措施，直接继承本片外的 root-194 并恢复三项共同条件；保护请求归证人、鉴定人、被害人的 right，配合义务归有关单位和个人。
2. **第65条证人费用**：root-202 的补助义务确认正确；root-203 是司法机关列支与同级财政保障的复合 duty；root-204 的禁止主体是证人所在单位，不是司法机关。
3. **第66—74条强制措施**：拘传、取保候审、监视居住的决定权限归 decision，执行归 execution；取保候审与监视居住列表项直接继承各自主干。保证人资格归 pre_decision，保证人义务归 execution；root-221 的罚款/刑责与 root-233 的没收/责令后果分别以 penalty 表达，受罚主体不是处罚机关。
4. **第75—78条监视居住**：住处执行原则及两类指定居所执行权限依第74条补公安机关为主体；“但是”句是独立禁止，不是 exception 字段。root-250 的“无法通知”进入 exceptions；root-251 是辩护权；root-253—255 是折抵刑期的 effect，一日/二日是折算单位而非 time_scope。root-265 的监视方法归 execution，root-266 的通信监控归 investigation。
5. **第79条期限与解除**：取保候审十二个月与监视居住六个月已拆为两条禁止，分别保留各自期间；root-269 确认正确；root-270 是 root-271 的重复条件残片，予以拒绝；root-271 保留“不应当追责或者期限届满”的择一触发，root-272 的通知义务以解除为条件。
6. **第80—81条逮捕**：第80条是检察院批准、法院决定、公安执行的复合 procedure；第81条主干及五项社会危险性均恢复为逮捕义务分支，主体依第80条补为检察院或法院。root-281 的“十年”是量刑门槛，不是 time_scope；不得以“国家安全”等对象词推出 actor=国家。
7. **第82—84条侦查措施**：先行拘留归 investigation，七项情形直接继承 root-283；第83条通知与配合按执行地/被拘留逮捕人所在地公安机关分列；第84条扭送主体是任何公民，四项对象情形直接继承 root-293。

## 四、拆分、合并与拒绝决定

- **拒绝1条**：`criminal-procedure-law-2018-a79-p1-root-270`。其 action_key 只是条件片段，与 root-271 同文同事；由 root-271 承载及时解除义务。
- **无合并删除**：root-267/268 是两类强制措施的不同期限上限，root-291/292 是通知与配合两个不同主体义务，均保持分列。
- **列表项保留并还原语义**：第64、67、69、70、71、74、77、81、82、84条列表项均保留为可继承主干的义务、权限或禁止分支，清除逐项串联。
- **跨片继承**：root-198/199 直接继承 inventory 中存在的 `criminal-procedure-law-2018-a64-p0-root-194`；未擅自增加第101条。
- **单实例内保留的复合规则**：root-203 经费列支/财政保障、root-221 罚款/刑责、root-233 没收/责令/变更措施、root-273 批准/决定/执行、root-281 两类替代逮捕条件，均在完整 action_text/consequence 中保留；工程侧可另行拆分，但本轮不改变100个 norm_id。
- **quote 不窄化**：同一 source span 支持多个分句实例时保留完整原文引文；动作键和条件已分句，未用改写文本替换 quote。

## 五、需工程修复清单

1. **主体词典与上下文补足**：增加“保证人”“有关单位和个人”“提供保证金的人”“取保候审的决定机关”“执行机关”“被拘留、逮捕人所在地的公安机关”“任何公民”等角色；对第75—77、80—81条未明示主体按明确交叉条款补足，并保留 medium 置信度。
2. **动作清洗**：去条号、项号、尾部“也”及条件整句；第79条两种期限、第83条两个义务主体必须分列。
3. **条件与继承**：列表项直接继承本条主干；清除 root-224—227、258—262 的逐项串联，以及 root-236、248—249、263、280 的错误跨句继承/污染。
4. **阶段映射**：强制措施决定=decision，执行=execution，通知=service，保证人资格=pre_decision，折抵刑期=decision/effect，先行拘留与扭送=investigation，通信监控=investigation。
5. **期间与例外**：root-224 补“以内”，root-250 补“执行监视居住后……以内”并把无法通知移入 exceptions；root-254/255 的折算单位与 root-281 的十年量刑门槛清出 time_scope；root-249 的 priority 清空。
6. **责任粒度**：root-221、233 已分离触发条件与 consequence；后续工程应按罚款、没收、责令、刑责等责任类型继续拆分，不以通用后果作为唯一规则身份。

## 六、需仲裁/口径确认清单

本轮 **无 needs_legal_review**。medium 项已给出可执行修正，主要属于上下文补主体或复合规范表示口径：

- root-203：经费列支与财政保障以复合主体 duty 表达；也可拆为两个义务实例。
- root-237：保证金领取以 right 表达，time_scope 保留取保候审结束这一时点。
- root-246—249：执行主体依第74条补为公安机关；root-249 是独立地点禁止并继承两类指定居所权限。
- root-251：委托辩护人适用第34条，以 right 表达。
- root-253—255：折抵刑期以 effect 表达，主体按刑罚裁量补为人民法院。
- root-263/264：逮捕决定主体依第80条补为检察院或法院，先行拘留执行主体补为公安机关。
- root-273：逮捕批准、决定、执行以复合 procedure 保留。
- root-274—282：第81条未明示主体，依第80条统一补为检察院或法院；若项目要求字面抽取，可保留“未标明”而不影响其他修正。

## 七、逐条覆盖索引

完整 corrected_template、corrected_applicability、继承与证据见 [norm-c142.jsonl](<reviews/round2/norm-review/results/norm-c142.jsonl>)。

| # | norm_id | 条 | verdict | modality | actor_role | action_key | confidence |
|---:|---|---:|---|---|---|---|---|
| 1 | `criminal-procedure-law-2018-a64-p4-四-198` | 64 | corrected | duty | 人民法院、人民检察院和公安机关 | 对人身和住宅采取专门性保护措施 | high |
| 2 | `criminal-procedure-law-2018-a64-p5-五-199` | 64 | corrected | duty | 人民法院、人民检察院和公安机关 | 采取其他必要的保护措施 | high |
| 3 | `criminal-procedure-law-2018-a64-p6-root-200` | 64 | corrected | right | 证人、鉴定人、被害人 | 向人民法院、人民检察院、公安机关请求予以保护 | high |
| 4 | `criminal-procedure-law-2018-a64-p7-root-201` | 64 | corrected | duty | 有关单位和个人 | 配合 | high |
| 5 | `criminal-procedure-law-2018-a65-p0-root-202` | 65 | confirmed_correct | duty | 未标明 | 给予补助 | high |
| 6 | `criminal-procedure-law-2018-a65-p0-root-203` | 65 | corrected | duty | 司法机关、同级政府财政 | 将证人作证的补助列入司法机关业务经费并由同级政府财政予以保障 | medium |
| 7 | `criminal-procedure-law-2018-a65-p1-root-204` | 65 | corrected | prohibition | 所在单位 | 克扣或者变相克扣其工资、奖金及其他福利待遇 | high |
| 8 | `criminal-procedure-law-2018-a66-p0-root-205` | 66 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人拘传、取保候审或者监视居住 | high |
| 9 | `criminal-procedure-law-2018-a67-p0-root-206` | 67 | corrected | permission | 人民法院、人民检察院和公安机关 | 对有下列情形之一的犯罪嫌疑人、被告人取保候审 | high |
| 10 | `criminal-procedure-law-2018-a67-p1-一-207` | 67 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人取保候审 | high |
| 11 | `criminal-procedure-law-2018-a67-p2-二-208` | 67 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人取保候审 | high |
| 12 | `criminal-procedure-law-2018-a67-p3-三-209` | 67 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人取保候审 | high |
| 13 | `criminal-procedure-law-2018-a67-p4-四-210` | 67 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人取保候审 | high |
| 14 | `criminal-procedure-law-2018-a67-p5-root-211` | 67 | corrected | duty | 公安机关 | 执行取保候审 | high |
| 15 | `criminal-procedure-law-2018-a68-p0-root-212` | 68 | corrected | duty | 人民法院、人民检察院和公安机关 | 责令犯罪嫌疑人、被告人提出保证人或者交纳保证金 | high |
| 16 | `criminal-procedure-law-2018-a69-p0-root-213` | 69 | corrected | duty | 保证人 | 符合下列条件 | high |
| 17 | `criminal-procedure-law-2018-a69-p1-一-214` | 69 | corrected | duty | 保证人 | 与本案无牵连 | high |
| 18 | `criminal-procedure-law-2018-a69-p2-二-215` | 69 | corrected | duty | 保证人 | 有能力履行保证义务 | high |
| 19 | `criminal-procedure-law-2018-a69-p3-三-216` | 69 | corrected | duty | 保证人 | 享有政治权利，人身自由未受到限制 | high |
| 20 | `criminal-procedure-law-2018-a69-p4-四-217` | 69 | corrected | duty | 保证人 | 有固定的住处和收入 | high |
| 21 | `criminal-procedure-law-2018-a70-p0-root-218` | 70 | corrected | duty | 保证人 | 履行下列义务 | high |
| 22 | `criminal-procedure-law-2018-a70-p1-一-219` | 70 | corrected | duty | 保证人 | 监督被保证人遵守本法第七十一条的规定 | high |
| 23 | `criminal-procedure-law-2018-a70-p2-二-220` | 70 | corrected | duty | 保证人 | 及时向执行机关报告 | high |
| 24 | `criminal-procedure-law-2018-a70-p3-root-221` | 70 | corrected | penalty | 保证人 | 未履行保证义务 | high |
| 25 | `criminal-procedure-law-2018-a71-p0-root-222` | 71 | corrected | duty | 被取保候审的犯罪嫌疑人、被告人 | 遵守以下规定 | high |
| 26 | `criminal-procedure-law-2018-a71-p1-一-223` | 71 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 离开所居住的市、县 | high |
| 27 | `criminal-procedure-law-2018-a71-p2-二-224` | 71 | corrected | duty | 被取保候审的犯罪嫌疑人、被告人 | 向执行机关报告 | high |
| 28 | `criminal-procedure-law-2018-a71-p3-三-225` | 71 | corrected | duty | 被取保候审的犯罪嫌疑人、被告人 | 及时到案 | high |
| 29 | `criminal-procedure-law-2018-a71-p4-四-226` | 71 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 以任何形式干扰证人作证 | high |
| 30 | `criminal-procedure-law-2018-a71-p5-五-227` | 71 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 毁灭、伪造证据或者串供 | high |
| 31 | `criminal-procedure-law-2018-a71-p6-root-228` | 71 | corrected | permission | 人民法院、人民检察院和公安机关 | 责令被取保候审的犯罪嫌疑人、被告人遵守下列一项或者多项规定 | high |
| 32 | `criminal-procedure-law-2018-a71-p7-一-229` | 71 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 进入特定的场所 | high |
| 33 | `criminal-procedure-law-2018-a71-p8-二-230` | 71 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 与特定的人员会见或者通信 | high |
| 34 | `criminal-procedure-law-2018-a71-p9-三-231` | 71 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 从事特定的活动 | high |
| 35 | `criminal-procedure-law-2018-a71-p10-四-232` | 71 | corrected | duty | 被取保候审的犯罪嫌疑人、被告人 | 将护照等出入境证件、驾驶证件交执行机关保存 | high |
| 36 | `criminal-procedure-law-2018-a71-p11-root-233` | 71 | corrected | penalty | 被取保候审的犯罪嫌疑人、被告人 | 违反前两款规定 | high |
| 37 | `criminal-procedure-law-2018-a71-p12-root-234` | 71 | confirmed_correct | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人先行拘留 | high |
| 38 | `criminal-procedure-law-2018-a72-p0-root-235` | 72 | corrected | duty | 取保候审的决定机关 | 确定保证金的数额 | high |
| 39 | `criminal-procedure-law-2018-a72-p1-root-236` | 72 | corrected | duty | 提供保证金的人 | 将保证金存入执行机关指定银行的专门账户 | high |
| 40 | `criminal-procedure-law-2018-a73-p0-root-237` | 73 | corrected | right | 犯罪嫌疑人、被告人 | 凭解除取保候审的通知或者法律文书到银行领取退还的保证金 | medium |
| 41 | `criminal-procedure-law-2018-a74-p0-root-238` | 74 | corrected | permission | 人民法院、人民检察院和公安机关 | 对符合逮捕条件且有下列情形之一的犯罪嫌疑人、被告人监视居住 | high |
| 42 | `criminal-procedure-law-2018-a74-p1-一-239` | 74 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住 | high |
| 43 | `criminal-procedure-law-2018-a74-p2-二-240` | 74 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住 | high |
| 44 | `criminal-procedure-law-2018-a74-p3-三-241` | 74 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住 | high |
| 45 | `criminal-procedure-law-2018-a74-p4-四-242` | 74 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住 | high |
| 46 | `criminal-procedure-law-2018-a74-p5-五-243` | 74 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住 | high |
| 47 | `criminal-procedure-law-2018-a74-p6-root-244` | 74 | corrected | permission | 人民法院、人民检察院和公安机关 | 对符合取保候审条件但不能提出保证人也不交纳保证金的犯罪嫌疑人、被告人监视居住 | high |
| 48 | `criminal-procedure-law-2018-a74-p7-root-245` | 74 | corrected | duty | 公安机关 | 执行监视居住 | high |
| 49 | `criminal-procedure-law-2018-a75-p0-root-246` | 75 | corrected | duty | 公安机关 | 在犯罪嫌疑人、被告人的住处执行监视居住 | medium |
| 50 | `criminal-procedure-law-2018-a75-p0-root-247` | 75 | corrected | permission | 公安机关 | 在指定的居所执行监视居住 | medium |
| 51 | `criminal-procedure-law-2018-a75-p0-root-248` | 75 | corrected | permission | 公安机关 | 在指定的居所执行监视居住 | medium |
| 52 | `criminal-procedure-law-2018-a75-p0-root-249` | 75 | corrected | prohibition | 公安机关 | 在羁押场所、专门的办案场所执行监视居住 | medium |
| 53 | `criminal-procedure-law-2018-a75-p1-root-250` | 75 | corrected | duty | 公安机关 | 通知被监视居住人的家属 | high |
| 54 | `criminal-procedure-law-2018-a75-p2-root-251` | 75 | corrected | right | 被监视居住的犯罪嫌疑人、被告人 | 委托辩护人 | medium |
| 55 | `criminal-procedure-law-2018-a75-p3-root-252` | 75 | corrected | duty | 人民检察院 | 对指定居所监视居住的决定和执行是否合法实行监督 | high |
| 56 | `criminal-procedure-law-2018-a76-p0-root-253` | 76 | corrected | effect | 人民法院 | 折抵刑期 | medium |
| 57 | `criminal-procedure-law-2018-a76-p0-root-254` | 76 | corrected | effect | 人民法院 | 折抵刑期 | medium |
| 58 | `criminal-procedure-law-2018-a76-p0-root-255` | 76 | corrected | effect | 人民法院 | 折抵刑期 | medium |
| 59 | `criminal-procedure-law-2018-a77-p0-root-256` | 77 | corrected | duty | 被监视居住的犯罪嫌疑人、被告人 | 遵守以下规定 | high |
| 60 | `criminal-procedure-law-2018-a77-p1-一-257` | 77 | corrected | prohibition | 被监视居住的犯罪嫌疑人、被告人 | 离开执行监视居住的处所 | high |
| 61 | `criminal-procedure-law-2018-a77-p2-二-258` | 77 | corrected | prohibition | 被监视居住的犯罪嫌疑人、被告人 | 会见他人或者通信 | high |
| 62 | `criminal-procedure-law-2018-a77-p3-三-259` | 77 | corrected | duty | 被监视居住的犯罪嫌疑人、被告人 | 及时到案 | high |
| 63 | `criminal-procedure-law-2018-a77-p4-四-260` | 77 | corrected | prohibition | 被监视居住的犯罪嫌疑人、被告人 | 以任何形式干扰证人作证 | high |
| 64 | `criminal-procedure-law-2018-a77-p5-五-261` | 77 | corrected | prohibition | 被监视居住的犯罪嫌疑人、被告人 | 毁灭、伪造证据或者串供 | high |
| 65 | `criminal-procedure-law-2018-a77-p6-六-262` | 77 | corrected | duty | 被监视居住的犯罪嫌疑人、被告人 | 将护照等出入境证件、身份证件、驾驶证件交执行机关保存 | high |
| 66 | `criminal-procedure-law-2018-a77-p7-root-263` | 77 | corrected | permission | 人民检察院或者人民法院 | 予以逮捕 | medium |
| 67 | `criminal-procedure-law-2018-a77-p7-root-264` | 77 | corrected | permission | 公安机关 | 对犯罪嫌疑人、被告人先行拘留 | medium |
| 68 | `criminal-procedure-law-2018-a78-p0-root-265` | 78 | corrected | permission | 执行机关 | 采取电子监控、不定期检查等监视方法，对被监视居住的犯罪嫌疑人、被告人遵守监视居住规定的情况进行监督 | high |
| 69 | `criminal-procedure-law-2018-a78-p0-root-266` | 78 | corrected | permission | 执行机关 | 对被监视居住的犯罪嫌疑人的通信进行监控 | high |
| 70 | `criminal-procedure-law-2018-a79-p0-root-267` | 79 | corrected | prohibition | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人取保候审超过十二个月 | high |
| 71 | `criminal-procedure-law-2018-a79-p0-root-268` | 79 | corrected | prohibition | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住超过六个月 | high |
| 72 | `criminal-procedure-law-2018-a79-p1-root-269` | 79 | confirmed_correct | prohibition | 人民法院、人民检察院和公安机关 | 中断对案件的侦查、起诉和审理 | high |
| 73 | `criminal-procedure-law-2018-a79-p1-root-270` | 79 | rejected | — | — | 拒绝：重复条件残片 | high |
| 74 | `criminal-procedure-law-2018-a79-p1-root-271` | 79 | corrected | duty | 人民法院、人民检察院和公安机关 | 及时解除取保候审、监视居住 | high |
| 75 | `criminal-procedure-law-2018-a79-p1-root-272` | 79 | corrected | duty | 人民法院、人民检察院和公安机关 | 及时通知被取保候审、监视居住人和有关单位 | high |
| 76 | `criminal-procedure-law-2018-a80-p0-root-273` | 80 | corrected | procedure | 人民检察院、人民法院、公安机关 | 经人民检察院批准或者人民法院决定，由公安机关执行逮捕 | medium |
| 77 | `criminal-procedure-law-2018-a81-p0-root-274` | 81 | corrected | duty | 人民检察院或者人民法院 | 予以逮捕 | medium |
| 78 | `criminal-procedure-law-2018-a81-p1-一-275` | 81 | corrected | duty | 人民检察院或者人民法院 | 予以逮捕 | medium |
| 79 | `criminal-procedure-law-2018-a81-p2-二-276` | 81 | corrected | duty | 人民检察院或者人民法院 | 予以逮捕 | medium |
| 80 | `criminal-procedure-law-2018-a81-p3-三-277` | 81 | corrected | duty | 人民检察院或者人民法院 | 予以逮捕 | medium |
| 81 | `criminal-procedure-law-2018-a81-p4-四-278` | 81 | corrected | duty | 人民检察院或者人民法院 | 予以逮捕 | medium |
| 82 | `criminal-procedure-law-2018-a81-p5-五-279` | 81 | corrected | duty | 人民检察院或者人民法院 | 予以逮捕 | medium |
| 83 | `criminal-procedure-law-2018-a81-p6-root-280` | 81 | corrected | duty | 人民检察院或者人民法院 | 将犯罪嫌疑人、被告人涉嫌犯罪的性质、情节，认罪认罚等情况作为是否可能发生社会危险性的考虑因素 | medium |
| 84 | `criminal-procedure-law-2018-a81-p7-root-281` | 81 | corrected | duty | 人民检察院或者人民法院 | 予以逮捕 | medium |
| 85 | `criminal-procedure-law-2018-a81-p8-root-282` | 81 | corrected | permission | 人民检察院或者人民法院 | 予以逮捕 | medium |
| 86 | `criminal-procedure-law-2018-a82-p0-root-283` | 82 | corrected | permission | 公安机关 | 先行拘留 | high |
| 87 | `criminal-procedure-law-2018-a82-p1-一-284` | 82 | corrected | permission | 公安机关 | 先行拘留 | high |
| 88 | `criminal-procedure-law-2018-a82-p2-二-285` | 82 | corrected | permission | 公安机关 | 先行拘留 | high |
| 89 | `criminal-procedure-law-2018-a82-p3-三-286` | 82 | corrected | permission | 公安机关 | 先行拘留 | high |
| 90 | `criminal-procedure-law-2018-a82-p4-四-287` | 82 | corrected | permission | 公安机关 | 先行拘留 | high |
| 91 | `criminal-procedure-law-2018-a82-p5-五-288` | 82 | corrected | permission | 公安机关 | 先行拘留 | high |
| 92 | `criminal-procedure-law-2018-a82-p6-六-289` | 82 | corrected | permission | 公安机关 | 先行拘留 | high |
| 93 | `criminal-procedure-law-2018-a82-p7-七-290` | 82 | corrected | permission | 公安机关 | 先行拘留 | high |
| 94 | `criminal-procedure-law-2018-a83-p0-root-291` | 83 | corrected | duty | 公安机关 | 通知被拘留、逮捕人所在地的公安机关 | high |
| 95 | `criminal-procedure-law-2018-a83-p0-root-292` | 83 | corrected | duty | 被拘留、逮捕人所在地的公安机关 | 予以配合 | high |
| 96 | `criminal-procedure-law-2018-a84-p0-root-293` | 84 | corrected | permission | 任何公民 | 立即扭送公安机关、人民检察院或者人民法院处理 | high |
| 97 | `criminal-procedure-law-2018-a84-p1-一-294` | 84 | corrected | permission | 任何公民 | 立即扭送公安机关、人民检察院或者人民法院处理 | high |
| 98 | `criminal-procedure-law-2018-a84-p2-二-295` | 84 | corrected | permission | 任何公民 | 立即扭送公安机关、人民检察院或者人民法院处理 | high |
| 99 | `criminal-procedure-law-2018-a84-p3-三-296` | 84 | corrected | permission | 任何公民 | 立即扭送公安机关、人民检察院或者人民法院处理 | high |
| 100 | `criminal-procedure-law-2018-a84-p4-四-297` | 84 | corrected | permission | 任何公民 | 立即扭送公安机关、人民检察院或者人民法院处理 | high |

## 八、校验记录

- 输入100行，输出100行，norm_id 一一对应，无重复、无遗漏。
- confirmed_correct 的 corrected_template / corrected_applicability / corrected_quote 均为 null；rejected 同样为空。
- corrected 的 corrected_template 与 corrected_applicability 均为完整对象，包含 modality、actor_role、action_key、action_text、consequence、stage、priority，以及 conditions、exceptions、time_scope。
- corrected 实例的 corrected_inherited_from 均输出数组（无需改动者为 []）；confirmed_correct 与 rejected 实例为 null。96个 corrected_template.id 均唯一，全部条件/例外 scope 均能回指 inventory 实际 span，全部继承父节点均存在且无自引用。
- 所有 evidence 均指向 normalized 条文、inventory 实例和具体裁决理由；official_url 全部来自 normalized 官方元数据。
- 本报告及 norm-c142.jsonl 是本任务唯一写入的仓库文件；未修改 inventory、黄金集、源码或其他报告。
