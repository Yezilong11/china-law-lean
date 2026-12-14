# norm-c132 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c132.jsonl](<reviews/round2/norm-review/slices-compact/norm-c132.jsonl>) 全部 **100** 个实例，覆盖《中华人民共和国刑事诉讼法》（2012）第五十四条至第七十七条。
- 原文依据：[criminal-procedure-law-2012.json](<data/normalized/criminal-procedure-law-2012.json>)；库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>)。100/100 原引文均为对应条文逐字连续子串，且与 inventory span 一致。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 不直接涉及本片；skipped-fragments 报告未列出本法，本片100条均为 `region=main`、`table={}`。
- 官方法源：国家法律法规数据库《中华人民共和国刑事诉讼法》<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf73b09063b>。URL 取自 normalized 元数据，未猜造。
- 本片核心问题不是引文错误，而是主体遗漏/错绑、动作残片、条件截断或跨项污染、列表项缺失主干继承、阶段误判及同 span 重复实例。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 5 |
| corrected | 94 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **79**，medium **21**，low **0**。`corrected_quote` 非空 **1** 条（root-166 扩展至完整连续原文）；其余原引文准确。

94 个 corrected 实例的字段差异如下（同一实例可涉及多个字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 37 | other/procedure 泛化，权限、义务、禁止、责任和效果混用 |
| actor_role | 62 | 未标明、人员/个人/法律等泛称，义务主体与对象倒置 |
| action_key | 58 | 条号/序号残片、连接词残片、整句重复、对象缺失 |
| stage | 45 | 证据调查、决定、执行、通知和资格审查混用 |
| conditions | 89 | “下列/发现有”截断、整句自指、跨款跨项污染 |
| exceptions | 2 | “除无法通知”未进入例外字段 |
| time_scope | 8 | 折算单位误作期间、期间表达不完整 |
| priority | 1 | 独立禁止误标 exception |
| inherited_from | 44 | 自引用、逐项串联、遗漏主干、错误跨款继承 |
| quote | 1 | 排除规则缺少前句适用对象与条件 |

修正后模态分布：duty=42、effect=3、liability=2、penalty=3、permission=24、prohibition=16、right=4。

修正后阶段分布：decision=29、execution=38、general=2、investigation=7、pre_decision=6、review=11、service=1。

## 三、关键法律裁决

1. **第54条**：root-166 扩展引文，恢复“物证、书证不符合法定程序且可能严重影响司法公正，不能补正或合理解释”的完整条件；root-167 排除义务与 root-168 禁止作为依据保留为两条不同规范。
2. **第55—59条**：非法取证刑事责任主体回归侦查人员；非法证据申请权主体恢复为当事人及其辩护人、诉讼代理人；法庭调查、证据排除决定和证据评价阶段分别表达。
3. **第60—63条**：证人资格排除、行为人的刑事/治安责任、三机关保护措施、证人与有关单位的不同角色均予恢复；补助经费条款按复合主体表达。
4. **第64—77条**：强制措施决定、执行、通知、资格审查和折抵刑期分别归入 decision/execution/service/pre_decision；取保候审与监视居住的各项义务直接继承各自主干，不再串联上一项。
5. **重复实例**：root-264 与 root-265 同文同事，但 root-264 动作仅是条件片段，拒绝 root-264，由修正后的 root-265 承载及时解除义务。

## 四、拆分、合并与拒绝决定

- 第54条第二款保留“依法排除”与“不得作为依据”两例；第77条首句保留取保候审十二个月与监视居住六个月两例。
- 第61条刑事责任与治安管理处罚已分为两例；第62、65、67、68、69、72、75条列表项保留为可继承主干的适用分支，不拒绝其规范内容。
- 第68条末款、第69条第三款含罚款/没收/责令/逮捕等复合后果，本轮在单实例内以完整 consequence 保留，工程上建议后续按责任类型再拆。
- 第77条第二款末句“解除……应当及时通知……”未进入本切片实例；建议工程侧补建独立通知规范，本轮不擅自增加第101条。
- 拒绝1条：`criminal-procedure-law-2012-a77-p1-root-264`；无其他拒绝项。

## 五、需工程修复清单

1. **主体词典与复合主体**：增加“当事人及其辩护人、诉讼代理人”“有关侦查人员或者其他人员”“证人、鉴定人、被害人”“有关单位和个人”“提供保证金的人”“取保候审的决定机关”等角色，禁止用“人员/个人/法律”替代。
2. **动作切分**：去除条号、项号和连接词尾叶；root-261 不得混入“监视居住最长”，root-264 不得把条件当动作。
3. **条件与继承**：列表项直接继承本款主干；清除 root-167/168 自引用、root-220/221/254/255/256 等串接污染；root-166 扩展 quote 后同步 span 与 scope。
4. **阶段映射**：非法证据法庭调查/证明用 investigation，排除与逮捕用 decision，取保候审和监视居住执行用 execution，家属通知用 service，保证人资格用 pre_decision，折抵刑期用 decision/effect。
5. **例外与时间**：root-244 的“无法通知”进入 exceptions；root-248/249 的一日/二日是折算单位，必须清空 time_scope；root-244/260 的期间表达补全。
6. **复合责任拆分**：第68条末款、第69条第三款以及第63条经费安排建议在工程侧进一步拆分为可独立验证的责任/效果实例。

## 六、需仲裁清单

本轮 **无 `needs_legal_review`**。以下 medium 项属于表示口径或主体推定，不是实体法疑义，建议首席复核统一：

- `criminal-procedure-law-2012-a63-p0-root-197`：第63条第二句同时规定司法机关业务经费列支和同级财政保障，原 actor=司法机关、other 不完整；以复合主体和 duty 表达经费保障，置信度中。
- `criminal-procedure-law-2012-a65-p1-一-201`：第65条第（一）项是取保候审权限的适用情形，不是独立 procedure；去序号并继承主干，阶段为 decision。
- `criminal-procedure-law-2012-a65-p2-二-202`：第65条第（二）项两项累积条件决定取保候审权限；原 other 和整句动作错误，继承主干。
- `criminal-procedure-law-2012-a65-p3-三-203`：第65条第（三）项保留特殊身体状况及无社会危险性两项条件，作为取保候审权限分支继承主干。
- `criminal-procedure-law-2012-a65-p4-四-204`：第65条第（四）项是羁押届满、未办结且需取保候审的替代权限分支；“羁押期限届满”留在条件而非 time_scope。
- `criminal-procedure-law-2012-a71-p0-root-231`：第71条是符合条件人在取保候审结束时凭通知或法律文书领取退款的权利，不是 actor=法律 的 other；以 right 表达，阶段为 execution。
- `criminal-procedure-law-2012-a72-p1-一-233`：第72条第（一）项是监视居住权限的替代情形，须同时符合逮捕条件；原 other 和孤立条件错误，继承主干。
- `criminal-procedure-law-2012-a72-p2-二-234`：第72条第（二）项为怀孕或哺乳妇女的监视居住适用分支，保留逮捕条件并继承主干。
- `criminal-procedure-law-2012-a72-p3-三-235`：第72条第（三）项为唯一扶养人情形的监视居住权限分支；原 other 未表达主干权限，补逮捕条件。
- `criminal-procedure-law-2012-a72-p4-四-236`：第72条第（四）项保留特殊案情/办案需要与更为适宜两项累积条件，并继承主干。
- `criminal-procedure-law-2012-a72-p5-五-237`：第72条第（五）项为羁押届满等情形下监视居住权限；期限届满是条件而非 time_scope，继承主干。
- `criminal-procedure-law-2012-a73-p0-root-240`：第73条首句规定监视居住的住处执行原则；执行主体依第72条末款为公安机关，动作补足监视居住，置信度中。
- `criminal-procedure-law-2012-a73-p0-root-241`：第73条首句第二分句是无固定住处时指定居所执行权限；主体依第72条为公安机关，继承住处执行原则。
- `criminal-procedure-law-2012-a73-p0-root-242`：第73条首句第三分句是特定犯罪且碍侦查并经批准的指定居所执行权限；原条件尾部“也”残片清除，主体补为公安机关。
- `criminal-procedure-law-2012-a73-p0-root-243`：第73条“但是”是对指定居所执行地点的独立禁止，不是例外字段；主体为执行机关公安机关，继承两种指定居所执行权限。
- `criminal-procedure-law-2012-a73-p2-root-245`：第73条第三款确认被监视居住人委托辩护人并适用第33条，是辩护权而非 actor=公安机关 的 procedure；以 right 表达。
- `criminal-procedure-law-2012-a74-p0-root-247`：第74条主干是指定居所监视居住期限折抵刑期的法律效果，不是一般 duty；主体按刑罚裁量为人民法院，阶段为 decision。
- `criminal-procedure-law-2012-a74-p0-root-248`：第74条管制刑的折抵比例是法律效果；一日是折算单位而非 time_scope，原字段应清空并继承主干。
- `criminal-procedure-law-2012-a74-p0-root-249`：第74条拘役、有期徒刑的折抵比例是法律效果；二日/一日不是执行期限，直接继承主干而非上一比例分支。
- `criminal-procedure-law-2012-a75-p7-root-257`：第75条第二款前句是情节严重违反监视居住规定时的逮捕权限；决定主体依第78条为检察院或法院，原未标明需补。
- `criminal-procedure-law-2012-a75-p7-root-258`：第75条第二款后句是需逮捕时的先行拘留权限；执行主体为公安机关，违反前款条件承前句，阶段为 execution。

## 七、逐条覆盖索引

完整 corrected_template、corrected_applicability、继承与证据见 [norm-c132.jsonl](<reviews/round2/norm-review/results/norm-c132.jsonl>)。

| # | norm_id | 条 | verdict | modality | actor_role | action_key | confidence |
|---:|---|---:|---|---|---|---|---|
| 1 | `criminal-procedure-law-2012-a54-p0-root-166` | 54 | corrected | duty | 未标明 | 对该证据予以排除 | high |
| 2 | `criminal-procedure-law-2012-a54-p1-root-167` | 54 | corrected | duty | 未标明 | 依法予以排除 | high |
| 3 | `criminal-procedure-law-2012-a54-p1-root-168` | 54 | corrected | prohibition | 未标明 | 作为起诉意见、起诉决定和判决的依据 | high |
| 4 | `criminal-procedure-law-2012-a55-p0-root-169` | 55 | confirmed_correct | duty | 人民检察院 | 进行调查核实 | high |
| 5 | `criminal-procedure-law-2012-a55-p0-root-170` | 55 | confirmed_correct | duty | 人民检察院 | 提出纠正意见 | high |
| 6 | `criminal-procedure-law-2012-a55-p0-root-171` | 55 | corrected | liability | 侦查人员 | 以非法方法收集证据 | high |
| 7 | `criminal-procedure-law-2012-a56-p0-root-172` | 56 | corrected | duty | 审判人员 | 对证据收集的合法性进行法庭调查 | high |
| 8 | `criminal-procedure-law-2012-a56-p1-root-173` | 56 | corrected | right | 当事人及其辩护人、诉讼代理人 | 申请人民法院对以非法方法收集的证据依法予以排除 | high |
| 9 | `criminal-procedure-law-2012-a56-p1-root-174` | 56 | corrected | duty | 当事人及其辩护人、诉讼代理人 | 提供相关线索或者材料 | high |
| 10 | `criminal-procedure-law-2012-a57-p0-root-175` | 57 | corrected | duty | 人民检察院 | 对证据收集的合法性加以证明 | high |
| 11 | `criminal-procedure-law-2012-a57-p1-root-176` | 57 | corrected | permission | 人民检察院 | 提请人民法院通知有关侦查人员或者其他人员出庭说明情况 | high |
| 12 | `criminal-procedure-law-2012-a57-p1-root-177` | 57 | corrected | permission | 人民法院 | 通知有关侦查人员或者其他人员出庭说明情况 | high |
| 13 | `criminal-procedure-law-2012-a57-p1-root-178` | 57 | corrected | permission | 有关侦查人员或者其他人员 | 要求出庭说明情况 | high |
| 14 | `criminal-procedure-law-2012-a57-p1-root-179` | 57 | corrected | duty | 有关侦查人员或者其他人员 | 出庭 | high |
| 15 | `criminal-procedure-law-2012-a58-p0-root-180` | 58 | corrected | duty | 人民法院 | 对有关证据予以排除 | high |
| 16 | `criminal-procedure-law-2012-a59-p0-root-181` | 59 | corrected | duty | 人民法院 | 将证人证言作为定案的根据 | high |
| 17 | `criminal-procedure-law-2012-a59-p0-root-182` | 59 | corrected | duty | 人民法院 | 依法处理 | high |
| 18 | `criminal-procedure-law-2012-a60-p0-root-183` | 60 | corrected | duty | 知道案件情况的人 | 作证 | high |
| 19 | `criminal-procedure-law-2012-a60-p1-root-184` | 60 | corrected | prohibition | 生理上、精神上有缺陷或者年幼，不能辨别是非、不能正确表达的人 | 作证人 | high |
| 20 | `criminal-procedure-law-2012-a61-p0-root-185` | 61 | confirmed_correct | duty | 人民法院、人民检察院和公安机关 | 保障证人及其近亲属的安全 | high |
| 21 | `criminal-procedure-law-2012-a61-p1-root-186` | 61 | corrected | liability | 实施威胁、侮辱、殴打或者打击报复行为的人 | 对证人及其近亲属进行威胁、侮辱、殴打或者打击报复 | high |
| 22 | `criminal-procedure-law-2012-a61-p1-root-187` | 61 | corrected | penalty | 实施威胁、侮辱、殴打或者打击报复行为尚不够刑事处罚的人 | 受到治安管理处罚 | high |
| 23 | `criminal-procedure-law-2012-a62-p0-root-188` | 62 | corrected | duty | 人民法院、人民检察院和公安机关 | 采取下列一项或者多项保护措施 | high |
| 24 | `criminal-procedure-law-2012-a62-p1-一-189` | 62 | corrected | duty | 人民法院、人民检察院和公安机关 | 不公开真实姓名、住址和工作单位等个人信息 | high |
| 25 | `criminal-procedure-law-2012-a62-p2-二-190` | 62 | corrected | duty | 人民法院、人民检察院和公安机关 | 采取不暴露外貌、真实声音等出庭作证措施 | high |
| 26 | `criminal-procedure-law-2012-a62-p3-三-191` | 62 | corrected | duty | 人民法院、人民检察院和公安机关 | 禁止特定的人员接触证人、鉴定人、被害人及其近亲属 | high |
| 27 | `criminal-procedure-law-2012-a62-p4-四-192` | 62 | corrected | duty | 人民法院、人民检察院和公安机关 | 对人身和住宅采取专门性保护措施 | high |
| 28 | `criminal-procedure-law-2012-a62-p5-五-193` | 62 | corrected | duty | 人民法院、人民检察院和公安机关 | 采取其他必要的保护措施 | high |
| 29 | `criminal-procedure-law-2012-a62-p6-root-194` | 62 | corrected | right | 证人、鉴定人、被害人 | 向人民法院、人民检察院、公安机关请求予以保护 | high |
| 30 | `criminal-procedure-law-2012-a62-p7-root-195` | 62 | corrected | duty | 有关单位和个人 | 配合 | high |
| 31 | `criminal-procedure-law-2012-a63-p0-root-196` | 63 | confirmed_correct | duty | 未标明 | 给予补助 | high |
| 32 | `criminal-procedure-law-2012-a63-p0-root-197` | 63 | corrected | duty | 司法机关、同级政府财政 | 将证人作证的补助列入司法机关业务经费并由同级政府财政予以保障 | medium |
| 33 | `criminal-procedure-law-2012-a63-p1-root-198` | 63 | corrected | prohibition | 所在单位 | 克扣或者变相克扣其工资、奖金及其他福利待遇 | high |
| 34 | `criminal-procedure-law-2012-a64-p0-root-199` | 64 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人拘传、取保候审或者监视居住 | high |
| 35 | `criminal-procedure-law-2012-a65-p0-root-200` | 65 | corrected | permission | 人民法院、人民检察院和公安机关 | 对有下列情形之一的犯罪嫌疑人、被告人取保候审 | high |
| 36 | `criminal-procedure-law-2012-a65-p1-一-201` | 65 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人取保候审 | medium |
| 37 | `criminal-procedure-law-2012-a65-p2-二-202` | 65 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人取保候审 | medium |
| 38 | `criminal-procedure-law-2012-a65-p3-三-203` | 65 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人取保候审 | medium |
| 39 | `criminal-procedure-law-2012-a65-p4-四-204` | 65 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人取保候审 | medium |
| 40 | `criminal-procedure-law-2012-a65-p5-root-205` | 65 | corrected | duty | 公安机关 | 执行取保候审 | high |
| 41 | `criminal-procedure-law-2012-a66-p0-root-206` | 66 | corrected | duty | 人民法院、人民检察院和公安机关 | 责令犯罪嫌疑人、被告人提出保证人或者交纳保证金 | high |
| 42 | `criminal-procedure-law-2012-a67-p0-root-207` | 67 | corrected | duty | 保证人 | 符合下列条件 | high |
| 43 | `criminal-procedure-law-2012-a67-p1-一-208` | 67 | corrected | duty | 保证人 | 与本案无牵连 | high |
| 44 | `criminal-procedure-law-2012-a67-p2-二-209` | 67 | corrected | duty | 保证人 | 有能力履行保证义务 | high |
| 45 | `criminal-procedure-law-2012-a67-p3-三-210` | 67 | corrected | duty | 保证人 | 享有政治权利，人身自由未受到限制 | high |
| 46 | `criminal-procedure-law-2012-a67-p4-四-211` | 67 | corrected | duty | 保证人 | 有固定的住处和收入 | high |
| 47 | `criminal-procedure-law-2012-a68-p0-root-212` | 68 | corrected | duty | 保证人 | 履行下列义务 | high |
| 48 | `criminal-procedure-law-2012-a68-p1-一-213` | 68 | corrected | duty | 保证人 | 监督被保证人遵守本法第六十九条的规定 | high |
| 49 | `criminal-procedure-law-2012-a68-p2-二-214` | 68 | corrected | duty | 保证人 | 及时向执行机关报告 | high |
| 50 | `criminal-procedure-law-2012-a68-p3-root-215` | 68 | corrected | penalty | 保证人 | 未履行保证义务 | high |
| 51 | `criminal-procedure-law-2012-a69-p0-root-216` | 69 | corrected | duty | 被取保候审的犯罪嫌疑人、被告人 | 遵守以下规定 | high |
| 52 | `criminal-procedure-law-2012-a69-p1-一-217` | 69 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 离开所居住的市、县 | high |
| 53 | `criminal-procedure-law-2012-a69-p2-二-218` | 69 | corrected | duty | 被取保候审的犯罪嫌疑人、被告人 | 向执行机关报告 | high |
| 54 | `criminal-procedure-law-2012-a69-p3-三-219` | 69 | corrected | duty | 被取保候审的犯罪嫌疑人、被告人 | 及时到案 | high |
| 55 | `criminal-procedure-law-2012-a69-p4-四-220` | 69 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 以任何形式干扰证人作证 | high |
| 56 | `criminal-procedure-law-2012-a69-p5-五-221` | 69 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 毁灭、伪造证据或者串供 | high |
| 57 | `criminal-procedure-law-2012-a69-p6-root-222` | 69 | corrected | permission | 人民法院、人民检察院和公安机关 | 责令被取保候审的犯罪嫌疑人、被告人遵守下列一项或者多项规定 | high |
| 58 | `criminal-procedure-law-2012-a69-p7-一-223` | 69 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 进入特定的场所 | high |
| 59 | `criminal-procedure-law-2012-a69-p8-二-224` | 69 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 与特定的人员会见或者通信 | high |
| 60 | `criminal-procedure-law-2012-a69-p9-三-225` | 69 | corrected | prohibition | 被取保候审的犯罪嫌疑人、被告人 | 从事特定的活动 | high |
| 61 | `criminal-procedure-law-2012-a69-p10-四-226` | 69 | corrected | duty | 被取保候审的犯罪嫌疑人、被告人 | 将护照等出入境证件、驾驶证件交执行机关保存 | high |
| 62 | `criminal-procedure-law-2012-a69-p11-root-227` | 69 | corrected | penalty | 被取保候审的犯罪嫌疑人、被告人 | 违反前两款规定 | high |
| 63 | `criminal-procedure-law-2012-a69-p12-root-228` | 69 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人先行拘留 | high |
| 64 | `criminal-procedure-law-2012-a70-p0-root-229` | 70 | corrected | duty | 取保候审的决定机关 | 确定保证金的数额 | high |
| 65 | `criminal-procedure-law-2012-a70-p1-root-230` | 70 | corrected | duty | 提供保证金的人 | 将保证金存入执行机关指定银行的专门账户 | high |
| 66 | `criminal-procedure-law-2012-a71-p0-root-231` | 71 | corrected | right | 犯罪嫌疑人、被告人 | 凭解除取保候审的通知或者有关法律文书到银行领取退还的保证金 | medium |
| 67 | `criminal-procedure-law-2012-a72-p0-root-232` | 72 | corrected | permission | 人民法院、人民检察院和公安机关 | 对符合逮捕条件且有下列情形之一的犯罪嫌疑人、被告人监视居住 | high |
| 68 | `criminal-procedure-law-2012-a72-p1-一-233` | 72 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住 | medium |
| 69 | `criminal-procedure-law-2012-a72-p2-二-234` | 72 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住 | medium |
| 70 | `criminal-procedure-law-2012-a72-p3-三-235` | 72 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住 | medium |
| 71 | `criminal-procedure-law-2012-a72-p4-四-236` | 72 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住 | medium |
| 72 | `criminal-procedure-law-2012-a72-p5-五-237` | 72 | corrected | permission | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住 | medium |
| 73 | `criminal-procedure-law-2012-a72-p6-root-238` | 72 | corrected | permission | 人民法院、人民检察院和公安机关 | 对符合取保候审条件但不能提出保证人也不交纳保证金的犯罪嫌疑人、被告人监视居住 | high |
| 74 | `criminal-procedure-law-2012-a72-p7-root-239` | 72 | corrected | duty | 公安机关 | 执行监视居住 | high |
| 75 | `criminal-procedure-law-2012-a73-p0-root-240` | 73 | corrected | duty | 公安机关 | 在犯罪嫌疑人、被告人的住处执行监视居住 | medium |
| 76 | `criminal-procedure-law-2012-a73-p0-root-241` | 73 | corrected | permission | 公安机关 | 在指定的居所执行监视居住 | medium |
| 77 | `criminal-procedure-law-2012-a73-p0-root-242` | 73 | corrected | permission | 公安机关 | 在指定的居所执行监视居住 | medium |
| 78 | `criminal-procedure-law-2012-a73-p0-root-243` | 73 | corrected | prohibition | 公安机关 | 在羁押场所、专门的办案场所执行监视居住 | medium |
| 79 | `criminal-procedure-law-2012-a73-p1-root-244` | 73 | corrected | duty | 公安机关 | 通知被监视居住人的家属 | high |
| 80 | `criminal-procedure-law-2012-a73-p2-root-245` | 73 | corrected | right | 被监视居住的犯罪嫌疑人、被告人 | 委托辩护人 | medium |
| 81 | `criminal-procedure-law-2012-a73-p3-root-246` | 73 | corrected | duty | 人民检察院 | 对指定居所监视居住的决定和执行是否合法实行监督 | high |
| 82 | `criminal-procedure-law-2012-a74-p0-root-247` | 74 | corrected | effect | 人民法院 | 折抵刑期 | medium |
| 83 | `criminal-procedure-law-2012-a74-p0-root-248` | 74 | corrected | effect | 人民法院 | 折抵刑期 | medium |
| 84 | `criminal-procedure-law-2012-a74-p0-root-249` | 74 | corrected | effect | 人民法院 | 折抵刑期 | medium |
| 85 | `criminal-procedure-law-2012-a75-p0-root-250` | 75 | corrected | duty | 被监视居住的犯罪嫌疑人、被告人 | 遵守以下规定 | high |
| 86 | `criminal-procedure-law-2012-a75-p1-一-251` | 75 | corrected | prohibition | 被监视居住的犯罪嫌疑人、被告人 | 离开执行监视居住的处所 | high |
| 87 | `criminal-procedure-law-2012-a75-p2-二-252` | 75 | corrected | prohibition | 被监视居住的犯罪嫌疑人、被告人 | 会见他人或者通信 | high |
| 88 | `criminal-procedure-law-2012-a75-p3-三-253` | 75 | corrected | duty | 被监视居住的犯罪嫌疑人、被告人 | 及时到案 | high |
| 89 | `criminal-procedure-law-2012-a75-p4-四-254` | 75 | corrected | prohibition | 被监视居住的犯罪嫌疑人、被告人 | 以任何形式干扰证人作证 | high |
| 90 | `criminal-procedure-law-2012-a75-p5-五-255` | 75 | corrected | prohibition | 被监视居住的犯罪嫌疑人、被告人 | 毁灭、伪造证据或者串供 | high |
| 91 | `criminal-procedure-law-2012-a75-p6-六-256` | 75 | corrected | duty | 被监视居住的犯罪嫌疑人、被告人 | 将护照等出入境证件、身份证件、驾驶证件交执行机关保存 | high |
| 92 | `criminal-procedure-law-2012-a75-p7-root-257` | 75 | corrected | permission | 人民检察院或者人民法院 | 予以逮捕 | medium |
| 93 | `criminal-procedure-law-2012-a75-p7-root-258` | 75 | corrected | permission | 公安机关 | 对犯罪嫌疑人、被告人先行拘留 | medium |
| 94 | `criminal-procedure-law-2012-a76-p0-root-259` | 76 | corrected | permission | 执行机关 | 采取电子监控、不定期检查等监视方法，对被监视居住的犯罪嫌疑人、被告人遵守监视居住规定的情况进行监督 | high |
| 95 | `criminal-procedure-law-2012-a76-p0-root-260` | 76 | corrected | permission | 执行机关 | 对被监视居住的犯罪嫌疑人的通信进行监控 | high |
| 96 | `criminal-procedure-law-2012-a77-p0-root-261` | 77 | corrected | prohibition | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人取保候审超过十二个月 | high |
| 97 | `criminal-procedure-law-2012-a77-p0-root-262` | 77 | corrected | prohibition | 人民法院、人民检察院和公安机关 | 对犯罪嫌疑人、被告人监视居住超过六个月 | high |
| 98 | `criminal-procedure-law-2012-a77-p1-root-263` | 77 | confirmed_correct | prohibition | 人民法院、人民检察院和公安机关 | 中断对案件的侦查、起诉和审理 | high |
| 99 | `criminal-procedure-law-2012-a77-p1-root-264` | 77 | rejected | rejected | 人民法院、人民检察院和公安机关 | 追究刑事责任或者取保候审、监视居住期限届满的 | high |
| 100 | `criminal-procedure-law-2012-a77-p1-root-265` | 77 | corrected | duty | 人民法院、人民检察院和公安机关 | 及时解除取保候审、监视居住 | high |

## 八、校验与边界

- JSONL 共100行，norm_id 100/100唯一且与输入顺序一致；每行均含规定字段，corrected 行均含完整 template/applicability。
- 所有非空 corrected_inherited_from 目标均存在且无自引用；confirmed_correct/rejected 的修正对象为 null。
- 100/100原引文逐字准确；唯一 corrected_quote 为 root-166 的连续原文扩展。table 均为空且正确。
- 仅写入本报告与 [norm-c132.jsonl](<reviews/round2/norm-review/results/norm-c132.jsonl>)，未修改 inventory、黄金集、normalized、源码或 Lean 文件。
- 本复核是规范抽取语义审计，不替代具体案件法律意见；stage 细分和列表分支粒度属工程建模口径。
