# norm-c194 规范实例逐条复核报告

## 一、范围、方法与总体结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c194.jsonl` 全部 **100/100** 个实例，均属《放射性物品运输安全管理条例》（`external-audit-ff8080816f3cbb3c016f40e063d508c7`，仓内标记现行有效）第五条至第四十条。
- 已逐条对照 `data/normalized/external-audit-ff8080816f3cbb3c016f40e063d508c7.json` 对应条文、`data/semantic/inventory_v2.json` 对应100个实例，以及 `reviews/legal-experts/major-defects.md/json`、`reviews/legal-experts/skipped-fragments.md/json`。
- 100条引文均通过程序化子串校验：**100/100为对应条文的逐字连续引文**；因此 `corrected_quote` 均为 `null`。100条均为 `region=main`、`table={}`，目标文档在 inventory 中 `skipped_fragments=0`。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40e063d508c7>)，与 normalized 的 `source.detail_url` 一致；页面可访问（HTTP 200），正文以仓内 normalized 为准。
- 本片100条均有至少一项字段需要修正，故全部裁决为 `corrected`；没有非规范实例需要拒绝，也没有实体法疑义需要升级为 `needs_legal_review`。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 100 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 79 |
| medium | 21 |
| low | 0 |

| 字段 | 修正数 | 说明 |
|---|---:|---|
| modality | 30 | other/权利/许可/禁止/效果/权限/程序模态重建 |
| actor_role | 99 | 补足具体主体，清除法律、国家、人员等错标 |
| action_key | 76 | 去条号、序号、括注、主体残片和整句重复 |
| stage | 92 | 由 general 泛化改为设计、制造、许可、运输、决定、通知等阶段 |
| conditions | 90 | 删除“下列”占位、主体/整句重复和错误继承，保留真实触发事实 |
| exceptions | 0 | 本片无但书例外需要新增 |
| time_scope | 19 | 补足相对起算点或年度窗口 |
| inherited_from | 37 | 清除自引用、兄弟项串联和错误跨款继承 |
| quote | 0 | 原引文全部准确 |
| table | 0 | 原 table 全部正确 |

## 三、主要缺陷

1. **主体错标与遗漏**：`未标明` 未补足托运人、承运人、设计单位、制造单位、使用单位；`国家/国务院/部门/机构/人员/法律` 等泛称掩盖了国务院核安全监管部门、国务院公安部门、辐射监测机构、邮寄人等真实主体。
2. **动作残片与过度合并**：条号、项序号、“以下简称”“下列”进入动作键；第三十条、第三十四条同句双主体被混入同一动作；第四十条许可与承担义务混在一个 permission 中。
3. **列表项模态错误**：第十条、第十六条、第十九条、第二十六条、第三十六条、第四十条分项原标为 `other`，实际是申请材料、资格条件或许可证记载义务，应为 `duty` 并继承 chapeau。
4. **条件误继承**：第三十二条警示标志误继承“考核不合格”；第二十五条每两年评价误继承“达到年限或隐患”；第三十九条禁止邮寄误继承铁路航空条款；多处把主体短语或整句作为条件。
5. **继承关系错误**：第三十四条 root-86 自引用；第九条、第十条、第十九条、第二十六条、第三十六条、第四十条分项串联兄弟项；第三十八条其他放射性物品错误继承乏燃料兄弟句。
6. **阶段泛化**：审查批准、许可决定、书面通知、设计、制造、使用、运输、备案、培训、职业健康等阶段原多为 `general`，无法区分规范所处程序。
7. **时间口径不完整**：20日、30日、6个月、45个工作日等只剩数字，丢失起算点；年度备案被拆成 `1月|31日|一年`。

## 四、需工程修复清单

### P0：规范身份与主体

1. 补全隐含主体，尤其第五条第一句、第十条、第十五条第二款、第二十六条、第二十七条、第三十条第三款、第三十八条第一款、第三十九条、第四十条分项。
2. 将“法律/国家/国务院/部门/机构/人员”等泛称替换为条文中的具体主体；复合主体应保留完整联结词。
3. 清除 `inherited_from` 自引用和兄弟项串联；列表项统一继承 chapeau，不继承前一并列项。
4. 删除动作键中的条号、项序号、括注和“下列”占位；同句多主体应按主体拆成独立实例。

### P1：模态、阶段与条件

5. 将标准制定发布、在线监控、具体办法制定改为 `power`；许可证期间改为 `effect`；水路、铁路航空、邮政指引保留 `procedure` 但主体改为运输参与者。
6. 用阶段标签区分 `design/design_approval/design_filing/manufacture/manufacturing_license/license_issuance/license_change/license_renewal/use/use_approval/use_filing/transport/transport_preparation/monitoring/transport_qualification/training/occupational_health/transport_documentation/road_transport/water_transport/rail_air_transport/mail_transport/decision/service` 等。
7. 条件只保留触发事实：申请、受理、符合/不符合标准、无证/超范围、考核不合格、文件不齐、监测不达标、启运前等；不得重复主体或整句。
8. 时间口径保留起算点与窗口，如“自受理申请之日起45个工作日内”“首次制造活动开始30日前”“每年1月31日前（上一年度）”。

### P2：拆分与结构化

9. 第十条、第十六条、第十九条、第二十六条、第三十六条、第四十条分项已按独立 `duty` 修正；若工程侧要求 chapeau + sub-items，应改为结构化子项而不是 `other`。
10. 第四十条 root-108 的“并承担托运人和承运人义务”应新增 `duty` 实例；本片保留实例先修正为 permission。
11. 第五条第三款、第二十三条、第二十九条、第三十二条第一款、第三十八条第一款含复合动作；若模板键要求单一动作，应按主体/动作进一步拆分。

## 五、需仲裁清单（无 needs_legal_review）

| # | 争点 | 暂定处理 | 涉及实例 |
|---:|---|---|---|
| 1 | 复合义务是否一律拆分 | 暂保留 compound duty，仅在 modal 冲突时拆分 | root-14、root-17、root-20、root-56、root-72、root-80、root-100 |
| 2 | 列表项是独立规范还是 chapeau 子项 | 独立 duty，继承 chapeau | 第十、十六、十九、二十六、三十六、四十条分项 |
| 3 | 阶段标签粒度 | 使用本片描述性阶段；若下游只接受既有枚举，再映射为 general/decision/service/execution | 全部 corrected 行 |
| 4 | 省略主体的补足 | 依同条上下文补足，标 medium | root-12、root-24、root-35、root-61、root-70、root-100、root-104、root-105、root-107 |
| 5 | 第四十条许可与义务分离 | permission 保留申请/运输；承担义务新增 duty | root-108 |

## 六、与两份历史缺陷报告的交叉核对

- `major-defects.md/json` 直接涉及劳动合同法与立法法，本片无直接重叠；但本片复现了同型失败：条件从句误继承、对象/法源误作主体、动作在连接词处混入残片、具体机关被泛化为“国务院/国家”。本轮已逐条修正。
- `skipped-fragments.md/json` 涉及附件、附表与表格误隔离；目标文档在 inventory 中 `skipped_fragments=0`，本片100条均为 `region=main`、`table={}`，无需恢复碎片。

## 七、100条逐条索引

> 完整 `corrected_template`、`corrected_applicability`、`corrected_inherited_from`、evidence 与 official_url 见 [norm-c194.jsonl](<reviews/round2/norm-review/results/norm-c194.jsonl>)。

| # | 实例 | 裁决 | 修正后模态/主体/阶段 | 置信度 | 关键依据 |
|---:|---|---|---|---|---|
| 1 | `-a5-p0-root-12` | corrected | duty / 托运人和承运人 / transport | medium | 第五条第一句的义务主体未明示，依第六条托运人定义及本条运输场景补足为托运人和承运人；动作键应删除“以下简称运输容器”这一括注。 |
| 2 | `-a5-p1-root-13` | corrected | duty / 托运人和承运人及放射性物品运输容器设计、制造单位 / general | high | 第五条第二款覆盖运输、容器设计和制造三类活动，主体应整体保留；原条件只是活动范围而非触发事实，且不应继承第五条第一句。 |
| 3 | `-a5-p2-root-14` | corrected | power / 国务院核安全监管部门；国务院核安全监管部门和国务院标准化主管部门 / standard_setting | high | “由……制定、由……联合发布”是标准制定与发布权限配置，不是以“国家”为动作主体的 other；条件为上一款活动范围的误继承，应清除。 |
| 4 | `-a5-p2-root-15` | corrected | duty / 国务院核安全监管部门 / standard_setting | high | 义务主体是国务院核安全监管部门，不是泛称国务院；真实条件是“制定国家放射性物品运输安全标准”，不是运输或设计制造活动。 |
| 5 | `-a6-p0-root-16` | corrected | duty / 放射性物品运输容器设计、制造单位 / general | high | 主体应在 actor_role 中明示，不应把主体短语放入 conditions；复合义务动作完整，阶段为设计制造 general。 |
| 6 | `-a6-p1-root-17` | corrected | duty / 托运人 / transport | high | 主体是放射性物品的托运人；与上一款设计制造单位不同，不应继承 root-16，条件不应重复主体。 |
| 7 | `-a7-p0-root-18` | corrected | right / 任何单位和个人 / supervision | high | “有权”是举报权，主体为任何单位和个人，不是个人；违法本条例的行为是权利触发条件。 |
| 8 | `-a7-p1-root-19` | corrected | duty / 接到举报的部门 / investigation | high | 条件是部门接到举报，不是把“接到举报的部门”主体短语作为条件；调查处理与保密义务完整。 |
| 9 | `-a8-p0-root-20` | corrected | duty / 放射性物品运输容器设计单位 / design | high | 主体应明确为运输容器设计单位；动作键应保留质量保证、依标准设计、安全性能评价三项完整义务，阶段为 design。 |
| 10 | `-a9-p0-root-21` | corrected | duty / 放射性物品运输容器设计单位 / design | high | 主体应明确为设计单位；动作完整，阶段为设计，不适用条件。 |
| 11 | `-a9-p1-root-22` | corrected | duty / 放射性物品运输容器设计单位 / design | high | 本句主体承前款设计单位，应继承 root-21；一类设计是触发条件，原 conditions 为空。 |
| 12 | `-a9-p1-root-23` | corrected | duty / 放射性物品运输容器设计单位 / design | high | 本句应继承第九条第一款设计单位，而非并列的一类设计实例 root-22；二类设计条件必须保留。 |
| 13 | `-a10-p0-root-24` | corrected | duty / 放射性物品运输容器设计单位 / design_approval | medium | 主体依同条申请款补足为设计单位；一类设计是适用条件，阶段为设计审查批准。 |
| 14 | `-a10-p1-root-25` | corrected | duty / 设计单位 / design_approval | high | “下列”是占位残片，应改为申请批准一类容器设计的真实前提；主体设计单位承前款。 |
| 15 | `-a10-p2-一-26` | corrected | duty / 设计单位 / design_approval | high | 分项是申请材料义务，不是 other；应删除序号并补“提交”，继承申请主干 root-25 而非兄弟项。 |
| 16 | `-a10-p3-二-27` | corrected | duty / 设计单位 / design_approval | high | 分项是申请材料义务，应删除序号、补足提交动作，并继承申请主干 root-25。 |
| 17 | `-a10-p4-三-28` | corrected | duty / 设计单位 / design_approval | high | 分项是申请材料义务，不是 other；继承申请主干 root-25，不能串联上一分项。 |
| 18 | `-a11-p0-root-29` | corrected | duty / 国务院核安全监管部门 / decision | high | 主体应为国务院核安全监管部门；阶段为审查决定；应保留受理、符合标准两项条件及45个工作日期限。 |
| 19 | `-a11-p0-root-30` | corrected | duty / 国务院核安全监管部门 / service | high | 不符合标准时的书面通知是义务而非 other；主体承前句，条件不应重复整句，45日期限属于同一审查程序。 |
| 20 | `-a12-p0-root-31` | corrected | duty / 设计单位 / design_approval | high | 主体、触发条件与重新申请动作均明确；阶段应为设计审查批准，而非一般阶段。 |
| 21 | `-a13-p0-root-32` | corrected | duty / 设计单位 / design_filing | high | 主体是设计单位；二类设计及首次用于制造前均应保留，阶段为设计备案。 |
| 22 | `-a14-p0-root-33` | corrected | duty / 设计单位 / design | high | 主体是设计单位；三类设计是适用条件，阶段为设计，不应用主体短语代替条件。 |
| 23 | `-a15-p0-root-34` | corrected | duty / 放射性物品运输容器制造单位 / manufacture | high | 主体应明确为制造单位；质量检验与报告义务完整，阶段为制造。 |
| 24 | `-a15-p1-root-35` | corrected | prohibition / 放射性物品运输容器制造单位 / delivery | medium | 禁止交付使用的主体依上下文为制造单位；两个否定情形应分别作为择一条件，阶段为交付。 |
| 25 | `-a16-p0-root-36` | corrected | duty / 从事一类放射性物品运输容器制造活动的单位 / manufacturing_license | high | “下列”不是真实条件；本条是一类容器制造单位应具备法定条件的总义务，主体与阶段应明确。 |
| 26 | `-a16-p1-一-37` | corrected | duty / 从事一类放射性物品运输容器制造活动的单位 / manufacturing_license | high | 分项是一类制造单位应具备的资格条件，不是以“人员”为主体的 other；删除序号并继承总义务 root-36。 |
| 27 | `-a16-p2-二-38` | corrected | duty / 从事一类放射性物品运输容器制造活动的单位 / manufacturing_license | high | 分项主体是一类制造单位而非人员；应删除序号并继承总义务 root-36。 |
| 28 | `-a16-p3-三-39` | corrected | duty / 从事一类放射性物品运输容器制造活动的单位 / manufacturing_license | high | 分项主体是一类制造单位而非人员；应删除序号并继承总义务 root-36。 |
| 29 | `-a17-p0-root-40` | corrected | duty / 从事一类放射性物品运输容器制造活动的单位 / manufacturing_license | high | 主体与领证义务明确；“以下简称制造许可证”不应进入动作键，阶段为制造许可。 |
| 30 | `-a17-p1-root-41` | corrected | duty / 申请领取制造许可证的单位 / manufacturing_license | high | 申请主体、材料义务与第十六条条件引用完整；继承领证主干 root-40。 |
| 31 | `-a17-p2-root-42` | corrected | prohibition / 从事一类放射性物品运输容器制造活动的单位 / manufacturing_license | high | 禁止主体是一类制造单位，不是许可证申请单位；无证与超范围是两项择一触发条件，原继承 root-41 错误。 |
| 32 | `-a18-p0-root-43` | corrected | duty / 国务院核安全监管部门 / decision | high | 主体应为国务院核安全监管部门；阶段为许可决定；受理、符合条件与45日期限应完整保留。 |
| 33 | `-a18-p0-root-44` | corrected | duty / 国务院核安全监管部门 / service | high | 不符合条件时的通知是义务；主体承前句，条件应落到不符合第十六条条件，而非重复整句。 |
| 34 | `-a19-p0-root-45` | corrected | duty / 国务院核安全监管部门 / license_issuance | medium | 许可证内容义务主体是发证机关国务院核安全监管部门；“下列”不是条件，阶段为许可证签发。 |
| 35 | `-a19-p1-一-46` | corrected | duty / 国务院核安全监管部门 / license_issuance | medium | 分项是发证机关载明许可证内容的义务，不是 other；删除序号并继承 root-45。 |
| 36 | `-a19-p2-二-47` | corrected | duty / 国务院核安全监管部门 / license_issuance | medium | 分项是载明许可证型号的义务；应继承 root-45，而非串联上一分项。 |
| 37 | `-a19-p3-三-48` | corrected | duty / 国务院核安全监管部门 / license_issuance | medium | 分项是载明许可证有效期限的义务；不是独立期间规则，time_scope 应为空。 |
| 38 | `-a19-p4-四-49` | corrected | duty / 国务院核安全监管部门 / license_issuance | medium | 分项是载明发证信息的义务；应继承 root-45，删除序号。 |
| 39 | `-a20-p0-root-50` | corrected | duty / 一类放射性物品运输容器制造单位 / license_change | high | 主体与变更触发条件明确；time_scope 应保留起算点，阶段为许可证变更。 |
| 40 | `-a20-p1-root-51` | corrected | duty / 一类放射性物品运输容器制造单位 / license_change | high | 型号变更是独立触发情形，不应继承上一款名称住所变更 root-50；阶段为许可证变更。 |
| 41 | `-a21-p0-root-52` | corrected | effect / 制造许可证 / license_duration | high | 本条确定许可证存续期间，是法律效果而非 other；动作键不应含“第二十一条”，time_scope=5年正确。 |
| 42 | `-a21-p1-root-53` | corrected | duty / 一类放射性物品运输容器制造单位 / license_renewal | high | 届满与需要延续是两项条件；time_scope 应保留起算点；继承许可证期间 root-52。 |
| 43 | `-a21-p2-root-54` | corrected | duty / 国务院核安全监管部门 / decision | high | 主体明确；决定须在届满前作出，并承接延续申请语境，阶段为决定。 |
| 44 | `-a22-p0-root-55` | corrected | duty / 从事二类放射性物品运输容器制造活动的单位 / manufacturing_filing | high | 主体与备案材料完整；time_scope 应保留“首次制造活动开始前”起算点，阶段为二类制造备案。 |
| 45 | `-a23-p0-root-56` | corrected | duty / 一类、二类放射性物品运输容器制造单位 / coding_and_annual_filing | high | 主体应明确为一类、二类制造单位；统一编码与年度备案是复合义务，time_scope 不应拆成无起算关系的“1月\|31日\|一年”。 |
| 46 | `-a24-p0-root-57` | corrected | duty / 从事三类放射性物品运输容器制造活动的单位 / annual_filing | high | 主体与备案内容完整；time_scope 应表达年度备案窗口，阶段为年度备案。 |
| 47 | `-a25-p0-root-58` | corrected | duty / 放射性物品运输容器使用单位 / use | high | 主体应明确为使用单位；定期保养维护与建档义务完整，阶段为使用维护。 |
| 48 | `-a25-p0-root-59` | corrected | duty / 放射性物品运输容器使用单位 / use | high | 主体承前款使用单位；达到年限与发现隐患是两项择一条件，原 conditions 合并文本可结构化。 |
| 49 | `-a25-p1-root-60` | corrected | duty / 一类放射性物品运输容器使用单位 / periodic_evaluation | high | “还应当”承接使用单位一般义务，应继承 root-58 而非停止使用兄弟句 root-59；原条件误用了达到年限或隐患。 |
| 50 | `-a26-p0-root-61` | corrected | duty / 使用境外单位制造的一类放射性物品运输容器的单位 / use_approval | medium | 主体依“使用……的”补足为使用单位；一类境外容器与首次使用前均应保留，阶段为使用批准。 |
| 51 | `-a26-p1-root-62` | corrected | duty / 申请使用境外单位制造的一类放射性物品运输容器的单位 / use_approval | high | “下列”应替换为真实申请前提；主体承前款，继承使用批准主干 root-61。 |
| 52 | `-a26-p2-一-63` | corrected | duty / 申请使用境外单位制造的一类放射性物品运输容器的单位 / use_approval | high | 分项是申请材料义务，不是以部门为主体的 other；删除序号并继承申请主干 root-62。 |
| 53 | `-a26-p3-二-64` | corrected | duty / 申请使用境外单位制造的一类放射性物品运输容器的单位 / use_approval | high | 分项是申请材料义务；应删除序号并继承 root-62，原 inherited_from 为空。 |
| 54 | `-a26-p4-三-65` | corrected | duty / 申请使用境外单位制造的一类放射性物品运输容器的单位 / use_approval | high | 分项是申请材料义务，不是以部门为主体的 other；继承 root-62。 |
| 55 | `-a26-p5-四-66` | corrected | duty / 申请使用境外单位制造的一类放射性物品运输容器的单位 / use_approval | high | 分项是申请材料义务；删除序号并继承 root-62。 |
| 56 | `-a26-p6-五-67` | corrected | duty / 申请使用境外单位制造的一类放射性物品运输容器的单位 / use_approval | high | 分项是申请材料义务，不是以“法律”为主体的 other；应保留或者标准关系并继承 root-62。 |
| 57 | `-a26-p7-root-68` | corrected | duty / 国务院核安全监管部门 / decision | high | 主体是国务院核安全监管部门；原条件误用第（五）项材料，应改为受理申请与符合标准，阶段为决定。 |
| 58 | `-a26-p7-root-69` | corrected | duty / 国务院核安全监管部门 / service | high | 不符合标准时的通知是义务；主体承前句，条件不应重复整句，阶段为通知。 |
| 59 | `-a27-p0-root-70` | corrected | duty / 使用境外单位制造的二类放射性物品运输容器的单位 / use_filing | medium | 主体依“使用……的”补足为使用单位；二类境外容器备案义务完整，time_scope 应保留首次使用前。 |
| 60 | `-a28-p0-root-71` | corrected | duty / 国务院核安全监管部门 / coding | high | 主体应为国务院核安全监管部门而非泛称国务院；办理批准备案时的编码义务完整，阶段为编码。 |
| 61 | `-a29-p0-root-72` | corrected | duty / 托运人 / transport_preparation | high | 主体是托运人；动作键应保留有效证明、适类包装、设备配备和文件编制四项义务，阶段为运输准备。 |
| 62 | `-a29-p1-root-73` | corrected | duty / 托运人 / transport_preparation | high | 主体承前款托运人；条件是编制运输说明书，而不是重复托运人短语；继承 root-72。 |
| 63 | `-a30-p0-root-74` | corrected | duty / 托运人 / monitoring | high | 同句包含两个主体义务，本实例应只保留托运人委托监测；原动作键尾部混入“辐射监测机构”。 |
| 64 | `-a30-p0-root-75` | corrected | duty / 有资质的辐射监测机构 / monitoring | high | 本实例对应同句第二主体辐射监测机构的出具报告义务；应继承委托监测主干 root-74，条件补足受托监测语境。 |
| 65 | `-a30-p1-root-76` | corrected | duty / 托运人 / monitoring | high | 二类、三类物品由托运人自行监测并编制报告，主体不是机构；条件与动作完整。 |
| 66 | `-a30-p2-root-77` | corrected | prohibition / 托运人 / monitoring | high | 禁止主体是托运人，不是国家；监测不达标是禁止托运条件，承接通用于一、二、三类物品的监测义务。 |
| 67 | `-a31-p0-root-78` | corrected | duty / 承运人 / transport_qualification | high | 主体是承运人；承运放射性物品是适用条件，阶段为运输资质。 |
| 68 | `-a31-p0-root-79` | corrected | procedure / 承运人 / transport_qualification | high | 资质管理指引的义务对象是承运人，不是“法律”；动作键应去除整句重复，阶段为运输资质。 |
| 69 | `-a32-p0-root-80` | corrected | duty / 托运人和承运人 / training | high | 复合主体托运人和承运人应明确；培训与考核义务完整，阶段为培训考核。 |
| 70 | `-a32-p0-root-81` | corrected | prohibition / 考核不合格的工作人员 / training | high | “考核不合格的，不得从事相关工作”直接禁止考核不合格的工作人员从事相关工作；义务主体不是托运人和承运人，仍继承培训考核主干 root-80。 |
| 71 | `-a32-p1-root-82` | corrected | duty / 托运人和承运人 / transport | high | 本款主体明示，不应继承上一款“考核不合格”条件或 root-81；设置警示标志义务完整。 |
| 72 | `-a32-p2-root-83` | corrected | power / 国家 / transport_monitoring | medium | 本句配置国家在线监控权能，宜用 power；条件应为运输过程，而不是重复整句。 |
| 73 | `-a32-p2-root-84` | corrected | power / 国务院核安全监管部门会同国务院有关部门 / rulemaking | high | 具体办法制定权由国务院核安全监管部门会同有关部门行使，不是泛称国务院的 other；继承在线监控主干 root-83。 |
| 74 | `-a33-p0-root-85` | corrected | duty / 托运人和承运人 / occupational_health | high | 主体是托运人和承运人；个人剂量监测与两类档案义务完整，阶段为职业健康防护。 |
| 75 | `-a34-p0-root-86` | corrected | duty / 托运人 / transport_documentation | high | 本实例只对应托运人提交文件义务；原动作键尾部混入“承运人”，且 inherited_from 自引用错误。 |
| 76 | `-a34-p0-root-87` | corrected | duty / 承运人 / transport_documentation | high | 本实例对应承运人查验收存义务，主体应为承运人；继承托运人提交文件主干 root-86。 |
| 77 | `-a34-p0-root-88` | corrected | prohibition / 承运人 / transport_documentation | high | 禁止主体是承运人；文件不齐全是触发条件，条件中不应混入主体，继承 root-87 合理。 |
| 78 | `-a35-p0-root-89` | corrected | duty / 托运人 / transport_approval | high | 主体是托运人；编制报告与报批义务完整，阶段为运输安全分析报告审批。 |
| 79 | `-a35-p1-root-90` | corrected | duty / 托运人 / transport_approval | high | 主体承前款托运人；条件是编制报告书，而不是把报告书名称作为条件，继承 root-89。 |
| 80 | `-a35-p2-root-91` | corrected | duty / 国务院核安全监管部门 / decision | high | 主体明确；原条件仅保留报告书名称，应补受理申请与符合标准，阶段为决定。 |
| 81 | `-a35-p2-root-92` | corrected | duty / 国务院核安全监管部门 / service | high | 不符合标准时的通知是义务；主体承前句，条件不应重复整句，阶段为通知。 |
| 82 | `-a36-p0-root-93` | corrected | duty / 国务院核安全监管部门 / decision | medium | 批准书内容义务主体是发证机关国务院核安全监管部门；“下列”不是条件，阶段为审批决定。 |
| 83 | `-a36-p1-一-94` | corrected | duty / 国务院核安全监管部门 / decision | medium | 分项是发证机关载明批准书内容的义务，不是 other；删除序号并继承 root-93。 |
| 84 | `-a36-p2-二-95` | corrected | duty / 国务院核安全监管部门 / decision | medium | 分项是载明批准书内容的义务；应继承 root-93 而非串联上一分项。 |
| 85 | `-a36-p3-三-96` | corrected | duty / 国务院核安全监管部门 / decision | medium | 分项是载明批准书内容的义务；删除序号并继承 root-93。 |
| 86 | `-a36-p4-四-97` | corrected | duty / 国务院核安全监管部门 / decision | medium | 分项是载明批准书日期和期间的义务，不是独立 time_scope；继承 root-93。 |
| 87 | `-a37-p0-root-98` | corrected | duty / 托运人 / pre_departure_filing | high | 主体是托运人；启运前与启运地省级环境保护主管部门是关键适用要素，阶段为启运前备案。 |
| 88 | `-a37-p1-root-99` | corrected | duty / 收到备案材料的环境保护主管部门 / service | high | 主体是收到备案材料的环境保护主管部门；触发条件是收到备案材料，阶段为通报服务。 |
| 89 | `-a38-p0-root-100` | corrected | duty / 承运人 / road_transport | medium | 道路运输义务主体依上下文补足为承运人；批准、按指定要素行驶、警示标志、押运与监管义务应完整保留。 |
| 90 | `-a38-p1-root-101` | corrected | duty / 托运人 / road_transport_approval | high | 主体是托运人；核反应堆乏燃料是特殊适用条件，继承道路运输主干 root-100。 |
| 91 | `-a38-p1-root-102` | corrected | duty / 托运人 / road_transport_approval | high | 主体是托运人；其他放射性物品与启运地县级以上公安机关是关键要素，应继承 root-100 而非乏燃料兄弟句 root-101。 |
| 92 | `-a38-p1-root-103` | corrected | power / 国务院公安部门 / rulemaking | high | 具体办法制定权由国务院公安部门商核安全监管部门行使，不是泛称国务院的 other；条件应承接道路运输场景。 |
| 93 | `-a39-p0-root-104` | corrected | procedure / 托运人和承运人 / water_transport | medium | 主体依运输场景补足为托运人和承运人，不是“法律”；动作键不应含条号或重复全句，阶段为水路运输。 |
| 94 | `-a39-p1-root-105` | corrected | procedure / 托运人和承运人 / rail_air_transport | medium | 主体不是国务院，而是铁路航空运输参与者；条件与指引动作完整，阶段为铁路航空运输。 |
| 95 | `-a39-p2-root-106` | corrected | prohibition / 任何单位和个人 / mail_transport | high | 禁止邮寄主体不是国务院；原条件误继承铁路航空运输款，应清除，一类、二类范围已进入动作。 |
| 96 | `-a39-p2-root-107` | corrected | procedure / 邮寄人 / mail_transport | medium | 主体是邮寄三类放射性物品的邮寄人，不是国务院；条件与邮政管理指引完整。 |
| 97 | `-a40-p0-root-108` | corrected | permission / 生产、销售、使用或者处置放射性物品的单位 / transport_qualification | medium | “可以”是申请资质并运输本单位物品的许可；同句“并承担托运人和承运人义务”是另一义务模态，需拆分为新增 duty 实例，本模板先保留许可部分。 |
| 98 | `-a40-p1-root-109` | corrected | duty / 申请放射性物品非营业性道路危险货物运输资质的单位 / transport_qualification | high | “下列”不是真实条件；本条是申请单位具备法定资格条件的总义务，继承许可主干 root-108。 |
| 99 | `-a40-p2-一-110` | corrected | duty / 申请放射性物品非营业性道路危险货物运输资质的单位 / transport_qualification | high | 分项是申请单位应具备的资格条件，不是 other；删除序号并继承 root-109。 |
| 100 | `-a40-p3-二-111` | corrected | duty / 申请放射性物品非营业性道路危险货物运输资质的单位 / transport_qualification | high | 分项是申请单位应具备的资格条件；应继承 root-109 而非串联上一分项。 |

## 八、限制

- 本轮只复核分配的100个实例，不推断本条例第四十一条以后或全库同类缺陷发生率。
- 未修改 inventory、黄金集、normalized、源码或 Lean 文件；仅写入本报告与 `norm-c194.jsonl`。
- `corrected_quote` 均为 `null`，因为原引文100/100逐字准确；`corrected_inherited_from` 在 corrected 行全部显式给出，空列表表示应清除继承。
