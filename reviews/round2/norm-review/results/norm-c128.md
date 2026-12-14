# norm-c128 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c128.jsonl](<reviews/round2/norm-review/slices-compact/norm-c128.jsonl>) 全部 **100** 个实例，norm_id 唯一，覆盖《中华人民共和国刑法》第三百七十条至第三百九十九条（含第三百八十八条之一、第三百九十条之一）。
- 原文依据：[criminal-law-2020.json](<data/normalized/criminal-law-2020.json>)。100/100 原 `quote` 均为对应条文的逐字连续子串，起始偏移与 inventory span 一致；本轮无 `corrected_quote` 非空行。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、规范总数 26,878。100/100 `norm_id` 唯一匹配；compact 切片的 template、span、applicability 与 inventory 一致，compact 的 exceptions 字符串是库存 exception 对象 text 的紧凑投影。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 不直接涉及本片，但本片同样存在对象/法益替代主体、动作整句化、条件丢失和阶段误判；刑法2020的27个 skipped fragments 均属第四百五十二条附件一、二，不涉及本片。
- 本片 100 条均为 `region=main`、`table={}`，无需恢复表格或附件片段。官方法源：国家法律法规数据库《中华人民共和国刑法》<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92>。
- 本轮只写入本报告及同名 JSONL，未修改 inventory、黄金集、normalized、源码或 Lean 文件。

## 二、复核口径

1. **模态**：直接犯罪构成用 `prohibition`；法定刑档、从重处罚、追缴用 `penalty`；拟制定罪、准用处罚、排除成立用 `effect`；处罚框架和特别法适用用 `procedure`；“可以”从宽和法院决定用 `permission`；申报义务用 `duty`；行政处分用 `liability`。
2. **主体**：国家、法律、单位类型、犯罪对象和受损法益不得替代行为主体；受罚的首要分子、其他积极参加者、责任人员、司法工作人员等按明示角色恢复。单位与责任人员并罚时保留复合主体。
3. **动作与后果**：action_key 去除条号、项号、连接词残片和整句法定刑；行为进入 action_key，刑期、罚金、没收财产、追缴、定罪转引进入 consequence。
4. **阶段**：定罪量刑、从宽、单位刑责、追缴、行政处分和特别法处断统一用 `decision`；境外存款持续申报义务保留 `general`。
5. **条件与例外**：数额、情节、结果、主观目的、战时、提起公诉前、被追诉前、不能说明来源等构成或程序条件逐项保留。“本法另有规定的，依照规定”和“不是行贿”标为 exception 功能，但不改写 quote。
6. **时间**：原 `time_scope` 中的二年、三年、五年、十年等均为刑罚期限，全部清空；“超过三个月”“死刑缓期执行二年期满”“提起公诉前”“被追诉前”留在 conditions，属于构成或程序时点。
7. **继承**：加重刑档直接继承基础犯，不串联上一档；独立款不继承前款；单位责任继承其明确指涉的基础款；第三百七十条首两条继承切片外 root-1383。
8. **拆分/合并/拒绝**：保留同句中的权限与禁止、单位与责任人员等关联规范，以复合主体或两个现有实例完整承载；本片无同 span 重复实例，无拒绝项。

## 三、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 100 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **91**，medium **9**，low **0**。quote 需纠正 **0**；actor_role 需纠正 **78**；至少含一个继承来源 **66**。
本片没有 `confirmed_correct`：每个保留实例至少在 modality、actor_role、action_key、stage、conditions、time_scope 或 inherited_from 之一存在实质问题；**并非引文错误**。没有 `rejected`：100 条均具有独立或可关联的规范价值。medium 主要表示单位与责任人员复合责任、征兵工作人员推定或第三百九十五条同句复合环节的建模口径，不表示实体法结论存疑。

| modality | 数量 |
|---|---:|
| prohibition | 34 |
| penalty | 42 |
| effect | 11 |
| procedure | 5 |
| permission | 6 |
| duty | 1 |
| liability | 1 |

| stage | 数量 |
|---|---:|
| decision | 99 |
| general | 1 |

## 四、关键裁决

1. **基础犯与刑罚档分离**：第三百七十、三百七十二、三百七十四、三百七十五、三百七十七、三百七十八、三百八十四条等的基本犯为 prohibition，后续刑档为 penalty，并直接继承基础犯。
2. **主体回归**：第三百八十二条第一、二款分别恢复国家工作人员和受委托管理经营国有财产人员；第三百八十八条之一、第三百九十条之一恢复近亲属/关系密切人或行贿人；第三百九十九条第二款恢复司法工作人员，删除“法律”伪主体。
3. **单位责任复合承载**：第三百七十条第三款、第三百七十五条第四款、第三百八十条、第三百八十七条、第三百九十条之一第二款、第三百九十一条第二款、第三百九十三条均保留单位罚金与责任人员处罚；不得压成“人员”。
4. **条件恢复**：第三百七十一条第二款保留工作无法进行和严重损失；第三百八十三条各档区分数额/情节择一与特别重大损失累积；第三百八十四条恢复三种挪用情形；第三百八十八条之一和第三百九十条之一各档直接继承基本犯。
5. **程序权限与禁止分离**：第三百八十三条第六款 root-1425 为人民法院决定终身监禁的 permission，root-1426 为不得减刑、假释的 prohibition，同 quote 不构成重复。
6. **时间字段清理**：全部刑罚期限移出 time_scope；三个月、二年期满、提起公诉前、被追诉前保留为条件或动作内容。
7. **特别法规则**：第三百九十七条两款末句均保留为 procedure/priority=exception，并分别继承第一款、第二款；不是无意义残片。

## 五、拆分、合并与拒绝决定

- **保留拆分**：第三百七十条故意/过失与两档刑罚、第三百七十一条首要分子/其他积极参加者、第三百七十五条四款、第三百八十三条三项及特别严重后果分句、第三百八十八条之一三档、第三百九十条之一三档、第三百九十七条两款均维持分例。
- **同句复合规范**：root-1425/root-1426 已分别承载终身监禁决定与减刑假释禁止；单位与责任人员并罚的 8 条受 100 条一一对应限制，以复合 actor 和完整 consequence 保留，confidence=medium，工程落地时应再拆为单位与责任人员两例。
- **不拒绝准用或排除规则**：“以贪污论”“以共犯论处”“以受贿论处”“以行贿论处”“不是行贿”“本法另有规定的，依照规定”均有独立法律效果，全部保留。
- **无重复实例**：未发现同 span、同主体、同动作、同条件的重复对；root-1425/root-1426 虽同 quote，但规范功能不同。

## 六、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见同目录 [norm-c128.jsonl](<reviews/round2/norm-review/results/norm-c128.jsonl>)。

| # | norm_id | verdict | modality | actor_role | action_key | inherited_from 数 | confidence |
|---:|---|---|---|---|---|---:|---|
| 1 | `criminal-law-2020-a370-p0-root-1384` | corrected | penalty | 未标明 | 对提供不合格武器装备、军事设施犯罪，在情节严重时判处刑罚 | 1 | high |
| 2 | `criminal-law-2020-a370-p0-root-1385` | corrected | penalty | 未标明 | 对提供不合格武器装备、军事设施犯罪，在情节特别严重时判处刑罚 | 1 | high |
| 3 | `criminal-law-2020-a370-p1-root-1386` | corrected | prohibition | 未标明 | 过失提供不合格武器装备、军事设施，造成严重后果 | 1 | high |
| 4 | `criminal-law-2020-a370-p1-root-1387` | corrected | penalty | 未标明 | 对过失提供不合格武器装备、军事设施犯罪，在造成特别严重后果时判处刑罚 | 1 | high |
| 5 | `criminal-law-2020-a370-p2-root-1388` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 单位犯第三百七十条第一款罪 | 1 | medium |
| 6 | `criminal-law-2020-a371-p0-root-1389` | corrected | prohibition | 未标明 | 聚众冲击军事禁区，严重扰乱军事禁区秩序 | 0 | high |
| 7 | `criminal-law-2020-a371-p0-root-1390` | corrected | penalty | 其他积极参加者 | 参加聚众冲击军事禁区，严重扰乱军事禁区秩序 | 1 | high |
| 8 | `criminal-law-2020-a371-p1-root-1391` | corrected | prohibition | 未标明 | 聚众扰乱军事管理区秩序，情节严重，致使工作无法进行并造成严重损失 | 0 | high |
| 9 | `criminal-law-2020-a371-p1-root-1392` | corrected | penalty | 其他积极参加者 | 参加聚众扰乱军事管理区秩序，情节严重，致使工作无法进行并造成严重损失 | 1 | high |
| 10 | `criminal-law-2020-a372-p0-root-1393` | corrected | prohibition | 未标明 | 冒充军人招摇撞骗 | 0 | high |
| 11 | `criminal-law-2020-a372-p0-root-1394` | corrected | penalty | 未标明 | 对冒充军人招摇撞骗犯罪，在情节严重时判处刑罚 | 1 | high |
| 12 | `criminal-law-2020-a373-p0-root-1395` | corrected | prohibition | 未标明 | 煽动军人逃离部队或者明知是逃离部队的军人而雇用 | 0 | high |
| 13 | `criminal-law-2020-a374-p0-root-1396` | corrected | prohibition | 征兵工作人员 | 在征兵工作中徇私舞弊，接送不合格兵员 | 0 | medium |
| 14 | `criminal-law-2020-a374-p0-root-1397` | corrected | penalty | 征兵工作人员 | 对接送不合格兵员犯罪，在造成特别严重后果时判处刑罚 | 1 | high |
| 15 | `criminal-law-2020-a375-p0-root-1398` | corrected | prohibition | 未标明 | 伪造、变造、买卖或者盗窃、抢夺武装部队公文、证件、印章 | 0 | high |
| 16 | `criminal-law-2020-a375-p0-root-1399` | corrected | penalty | 未标明 | 对伪造、变造、买卖、盗窃、抢夺武装部队公文、证件、印章犯罪，在情节严重时判处刑罚 | 1 | high |
| 17 | `criminal-law-2020-a375-p1-root-1400` | corrected | prohibition | 未标明 | 非法生产、买卖武装部队制式服装 | 0 | high |
| 18 | `criminal-law-2020-a375-p2-root-1401` | corrected | prohibition | 未标明 | 伪造、盗窃、买卖或者非法提供、使用武装部队车辆号牌等专用标志 | 0 | high |
| 19 | `criminal-law-2020-a375-p2-root-1402` | corrected | penalty | 未标明 | 对伪造、盗窃、买卖、非法提供、使用武装部队车辆号牌等专用标志犯罪，在情节特别严重时判处刑罚 | 1 | high |
| 20 | `criminal-law-2020-a375-p3-root-1403` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 单位犯第三百七十五条第二款、第三款罪 | 2 | medium |
| 21 | `criminal-law-2020-a376-p0-root-1404` | corrected | prohibition | 预备役人员 | 战时拒绝、逃避征召或者军事训练 | 0 | high |
| 22 | `criminal-law-2020-a376-p1-root-1405` | corrected | prohibition | 公民 | 战时拒绝、逃避服役 | 0 | high |
| 23 | `criminal-law-2020-a377-p0-root-1406` | corrected | prohibition | 未标明 | 战时故意向武装部队提供虚假敌情，造成严重后果 | 0 | high |
| 24 | `criminal-law-2020-a377-p0-root-1407` | corrected | penalty | 未标明 | 对战时故意向武装部队提供虚假敌情犯罪，在造成特别严重后果时判处刑罚 | 1 | high |
| 25 | `criminal-law-2020-a378-p0-root-1408` | corrected | prohibition | 未标明 | 战时造谣惑众，扰乱军心 | 0 | high |
| 26 | `criminal-law-2020-a378-p0-root-1409` | corrected | penalty | 未标明 | 对战时造谣惑众、扰乱军心犯罪，在情节严重时判处刑罚 | 1 | high |
| 27 | `criminal-law-2020-a379-p0-root-1410` | corrected | prohibition | 未标明 | 战时明知是逃离部队的军人而为其提供隐蔽处所、财物 | 0 | high |
| 28 | `criminal-law-2020-a380-p0-root-1411` | corrected | prohibition | 单位及其直接负责的主管人员和其他直接责任人员 | 战时拒绝或者故意延误军事订货 | 0 | medium |
| 29 | `criminal-law-2020-a380-p0-root-1412` | corrected | penalty | 直接负责的主管人员和其他直接责任人员 | 对战时拒绝或者故意延误军事订货犯罪，在造成严重后果时判处刑罚 | 1 | high |
| 30 | `criminal-law-2020-a381-p0-root-1413` | corrected | prohibition | 未标明 | 战时拒绝军事征收、征用 | 0 | high |
| 31 | `criminal-law-2020-a382-p0-root-1414` | corrected | prohibition | 国家工作人员 | 利用职务上的便利，侵吞、窃取、骗取或者以其他手段非法占有公共财物 | 0 | high |
| 32 | `criminal-law-2020-a382-p1-root-1415` | corrected | effect | 受国家机关、国有公司、企业、事业单位、人民团体委托管理、经营国有财产的人员 | 利用职务上的便利，侵吞、窃取、骗取或者以其他手段非法占有国有财物 | 1 | high |
| 33 | `criminal-law-2020-a382-p2-root-1416` | corrected | effect | 与前两款所列人员勾结伙同贪污的人 | 与前两款所列人员勾结，伙同贪污 | 2 | high |
| 34 | `criminal-law-2020-a383-p0-root-1417` | corrected | procedure | 犯贪污罪的人 | 对犯贪污罪的人，根据情节轻重，分别依照下列规定处罚 | 1 | high |
| 35 | `criminal-law-2020-a383-p1-一-1418` | corrected | penalty | 犯贪污罪的人 | 对贪污犯罪，在贪污数额较大或者有其他较重情节时判处刑罚 | 1 | high |
| 36 | `criminal-law-2020-a383-p2-二-1419` | corrected | penalty | 犯贪污罪的人 | 对贪污犯罪，在贪污数额巨大或者有其他严重情节时判处刑罚 | 1 | high |
| 37 | `criminal-law-2020-a383-p3-三-1420` | corrected | penalty | 犯贪污罪的人 | 对贪污犯罪，在贪污数额特别巨大或者有其他特别严重情节时判处刑罚 | 1 | high |
| 38 | `criminal-law-2020-a383-p3-三-1421` | corrected | penalty | 犯贪污罪的人 | 对贪污数额特别巨大并使国家和人民利益遭受特别重大损失的犯罪判处刑罚 | 1 | high |
| 39 | `criminal-law-2020-a383-p4-root-1422` | corrected | procedure | 多次贪污未经处理的人 | 按累计贪污数额处罚 | 1 | high |
| 40 | `criminal-law-2020-a383-p5-root-1423` | corrected | permission | 犯第一款罪的人 | 从轻、减轻或者免除处罚 | 1 | high |
| 41 | `criminal-law-2020-a383-p5-root-1424` | corrected | permission | 犯第一款罪的人 | 从轻处罚 | 1 | high |
| 42 | `criminal-law-2020-a383-p6-root-1425` | corrected | permission | 人民法院 | 同时决定在其死刑缓期执行二年期满依法减为无期徒刑后，终身监禁 | 1 | high |
| 43 | `criminal-law-2020-a383-p6-root-1426` | corrected | prohibition | 未标明 | 对减刑、假释的禁止 | 1 | high |
| 44 | `criminal-law-2020-a384-p0-root-1427` | corrected | prohibition | 国家工作人员 | 利用职务上的便利挪用公款归个人使用 | 0 | high |
| 45 | `criminal-law-2020-a384-p0-root-1428` | corrected | penalty | 国家工作人员 | 对挪用公款犯罪，在情节严重时判处刑罚 | 1 | high |
| 46 | `criminal-law-2020-a384-p0-root-1429` | corrected | penalty | 国家工作人员 | 对挪用公款数额巨大且不退还的犯罪判处刑罚 | 1 | high |
| 47 | `criminal-law-2020-a384-p1-root-1430` | corrected | penalty | 国家工作人员 | 挪用用于救灾、抢险、防汛、优抚、扶贫、移民、救济款物归个人使用 | 1 | high |
| 48 | `criminal-law-2020-a385-p0-root-1431` | corrected | prohibition | 国家工作人员 | 利用职务上的便利，索取他人财物，或者非法收受他人财物，为他人谋取利益 | 0 | high |
| 49 | `criminal-law-2020-a385-p1-root-1432` | corrected | effect | 国家工作人员 | 在经济往来中，违反国家规定，收受各种名义的回扣、手续费，归个人所有 | 1 | high |
| 50 | `criminal-law-2020-a386-p0-root-1433` | corrected | procedure | 犯受贿罪的人 | 依照本法第三百八十三条的规定处罚 | 2 | high |
| 51 | `criminal-law-2020-a386-p0-root-1434` | corrected | penalty | 犯受贿罪的人 | 索贿 | 1 | high |
| 52 | `criminal-law-2020-a387-p0-root-1435` | corrected | prohibition | 国家机关、国有公司、企业、事业单位、人民团体及其直接负责的主管人员和其他直接责任人员 | 索取、非法收受他人财物，为他人谋取利益 | 0 | medium |
| 53 | `criminal-law-2020-a387-p1-root-1436` | corrected | effect | 前款所列单位及其直接负责的主管人员和其他直接责任人员 | 在经济往来中，在帐外暗中收受各种名义的回扣、手续费 | 1 | high |
| 54 | `criminal-law-2020-a388-p0-root-1437` | corrected | effect | 国家工作人员 | 利用本人职权或者地位形成的便利条件，通过其他国家工作人员职务上的行为，为请托人谋取不正当利益，索取或者收受请托人财物 | 0 | high |
| 55 | `criminal-law-2020-a388之一-p0-root-1438` | corrected | prohibition | 国家工作人员的近亲属或者其他与该国家工作人员关系密切的人 | 通过国家工作人员职务上的行为或者利用其职权、地位便利条件，为请托人谋取不正当利益，索取或者收受请托人财物 | 0 | high |
| 56 | `criminal-law-2020-a388之一-p0-root-1439` | corrected | penalty | 国家工作人员的近亲属或者其他与该国家工作人员关系密切的人 | 对利用影响力受贿犯罪，在数额巨大或者有其他严重情节时判处刑罚 | 1 | high |
| 57 | `criminal-law-2020-a388之一-p0-root-1440` | corrected | penalty | 国家工作人员的近亲属或者其他与该国家工作人员关系密切的人 | 对利用影响力受贿犯罪，在数额特别巨大或者有其他特别严重情节时判处刑罚 | 1 | high |
| 58 | `criminal-law-2020-a388之一-p1-root-1441` | corrected | effect | 离职的国家工作人员或者其近亲属以及其他与其关系密切的人 | 利用该离职的国家工作人员原职权或者地位形成的便利条件实施前款行为 | 1 | high |
| 59 | `criminal-law-2020-a389-p0-root-1442` | corrected | prohibition | 行贿人 | 为谋取不正当利益，给予国家工作人员以财物 | 0 | high |
| 60 | `criminal-law-2020-a389-p1-root-1443` | corrected | effect | 行贿人 | 在经济往来中，违反国家规定，给予国家工作人员以财物或者各种名义的回扣、手续费 | 1 | high |
| 61 | `criminal-law-2020-a389-p2-root-1444` | corrected | effect | 行贿人 | 因被勒索给予国家工作人员以财物，没有获得不正当利益 | 1 | high |
| 62 | `criminal-law-2020-a390-p0-root-1445` | corrected | penalty | 行贿人 | 对行贿犯罪判处刑罚 | 1 | high |
| 63 | `criminal-law-2020-a390-p0-root-1446` | corrected | penalty | 行贿人 | 对因行贿谋取不正当利益情节严重或者使国家利益遭受重大损失的犯罪判处刑罚 | 1 | high |
| 64 | `criminal-law-2020-a390-p0-root-1447` | corrected | penalty | 行贿人 | 对情节特别严重或者使国家利益遭受特别重大损失的行贿犯罪判处刑罚 | 1 | high |
| 65 | `criminal-law-2020-a390-p1-root-1448` | corrected | permission | 行贿人 | 从轻或者减轻处罚 | 1 | high |
| 66 | `criminal-law-2020-a390-p1-root-1449` | corrected | permission | 行贿人 | 减轻或者免除处罚 | 1 | high |
| 67 | `criminal-law-2020-a390之一-p0-root-1450` | corrected | prohibition | 行贿人 | 为谋取不正当利益，向国家工作人员的近亲属或者其他与该国家工作人员关系密切的人，或者向离职的国家工作人员或者其近亲属以及其他与其关系密切的人行贿 | 0 | high |
| 68 | `criminal-law-2020-a390之一-p0-root-1451` | corrected | penalty | 行贿人 | 对有影响力人员行贿犯罪，在情节严重或者使国家利益遭受重大损失时判处刑罚 | 1 | high |
| 69 | `criminal-law-2020-a390之一-p0-root-1452` | corrected | penalty | 行贿人 | 对有影响力人员行贿犯罪，在情节特别严重或者使国家利益遭受特别重大损失时判处刑罚 | 1 | high |
| 70 | `criminal-law-2020-a390之一-p1-root-1453` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 单位犯第三百九十条之一前款罪 | 1 | medium |
| 71 | `criminal-law-2020-a391-p0-root-1454` | corrected | prohibition | 行贿人 | 为谋取不正当利益，给予国家机关、国有公司、企业、事业单位、人民团体以财物，或者在经济往来中违反国家规定给予各种名义的回扣、手续费 | 0 | high |
| 72 | `criminal-law-2020-a391-p1-root-1455` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 单位犯第三百九十一条前款罪 | 1 | medium |
| 73 | `criminal-law-2020-a392-p0-root-1456` | corrected | prohibition | 介绍贿赂人 | 向国家工作人员介绍贿赂 | 0 | high |
| 74 | `criminal-law-2020-a392-p1-root-1457` | corrected | permission | 介绍贿赂人 | 减轻或者免除处罚 | 1 | high |
| 75 | `criminal-law-2020-a393-p0-root-1458` | corrected | prohibition | 单位及其直接负责的主管人员和其他直接责任人员 | 单位为谋取不正当利益而行贿，或者违反国家规定，给予国家工作人员以回扣、手续费 | 0 | medium |
| 76 | `criminal-law-2020-a393-p0-root-1459` | corrected | effect | 将因行贿取得的违法所得归个人所有的人员 | 将因行贿取得的违法所得归个人所有 | 1 | high |
| 77 | `criminal-law-2020-a394-p0-root-1460` | corrected | prohibition | 国家工作人员 | 接受礼物后，依照国家规定应当交公而不交公，数额较大 | 0 | high |
| 78 | `criminal-law-2020-a395-p0-root-1461` | corrected | penalty | 国家工作人员 | 财产、支出明显超过合法收入，差额巨大，经责令仍不能说明来源 | 0 | medium |
| 79 | `criminal-law-2020-a395-p0-root-1462` | corrected | penalty | 国家工作人员 | 财产、支出明显超过合法收入，差额特别巨大，经责令仍不能说明来源 | 1 | high |
| 80 | `criminal-law-2020-a395-p0-root-1463` | corrected | penalty | 国家工作人员 | 追缴财产的差额部分 | 1 | high |
| 81 | `criminal-law-2020-a395-p1-root-1464` | corrected | duty | 国家工作人员 | 依照国家规定申报境外存款 | 0 | high |
| 82 | `criminal-law-2020-a395-p1-root-1465` | corrected | penalty | 国家工作人员 | 隐瞒不报境外存款 | 1 | high |
| 83 | `criminal-law-2020-a395-p1-root-1466` | corrected | liability | 国家工作人员所在单位或者上级主管机关 | 对情节较轻的隐瞒不报境外存款行为酌情给予行政处分 | 1 | high |
| 84 | `criminal-law-2020-a396-p0-root-1467` | corrected | prohibition | 直接负责的主管人员和其他直接责任人员 | 违反国家规定，以单位名义将国有资产集体私分给个人 | 0 | high |
| 85 | `criminal-law-2020-a396-p0-root-1468` | corrected | penalty | 直接负责的主管人员和其他直接责任人员 | 对私分国有资产犯罪，在数额巨大时判处刑罚 | 1 | high |
| 86 | `criminal-law-2020-a396-p1-root-1469` | corrected | effect | 司法机关、行政执法机关直接负责的主管人员和其他直接责任人员 | 违反国家规定，将应当上缴国家的罚没财物以单位名义集体私分给个人 | 1 | high |
| 87 | `criminal-law-2020-a397-p0-root-1470` | corrected | prohibition | 国家机关工作人员 | 滥用职权或者玩忽职守，致使公共财产、国家和人民利益遭受重大损失 | 0 | high |
| 88 | `criminal-law-2020-a397-p0-root-1471` | corrected | penalty | 国家机关工作人员 | 对滥用职权或者玩忽职守犯罪，在情节特别严重时判处刑罚 | 1 | high |
| 89 | `criminal-law-2020-a397-p0-root-1472` | corrected | procedure | 实施第三百九十七条滥用职权或者玩忽职守行为的人 | 依照本法其他规定处理 | 1 | high |
| 90 | `criminal-law-2020-a397-p1-root-1473` | corrected | prohibition | 国家机关工作人员 | 徇私舞弊，犯前款滥用职权或者玩忽职守罪 | 1 | high |
| 91 | `criminal-law-2020-a397-p1-root-1474` | corrected | penalty | 国家机关工作人员 | 对徇私舞弊犯滥用职权或者玩忽职守罪，在情节特别严重时判处刑罚 | 1 | high |
| 92 | `criminal-law-2020-a397-p1-root-1475` | corrected | procedure | 实施第三百九十七条第二款徇私舞弊渎职行为的人 | 依照本法其他规定处理 | 1 | high |
| 93 | `criminal-law-2020-a398-p0-root-1476` | corrected | prohibition | 国家机关工作人员 | 违反保守国家秘密法的规定，故意或者过失泄露国家秘密 | 0 | high |
| 94 | `criminal-law-2020-a398-p0-root-1477` | corrected | penalty | 国家机关工作人员 | 对故意或者过失泄露国家秘密犯罪，在情节特别严重时判处刑罚 | 1 | high |
| 95 | `criminal-law-2020-a398-p1-root-1478` | corrected | effect | 非国家机关工作人员 | 犯前款故意或者过失泄露国家秘密罪 | 1 | high |
| 96 | `criminal-law-2020-a399-p0-root-1479` | corrected | prohibition | 司法工作人员 | 徇私枉法、徇情枉法，对明知是无罪的人而使他受追诉、对明知是有罪的人而故意包庇不使他受追诉，或者在刑事审判活动中故意违背事实和法律作枉法裁判 | 0 | high |
| 97 | `criminal-law-2020-a399-p0-root-1480` | corrected | penalty | 司法工作人员 | 对徇私枉法犯罪，在情节严重时判处刑罚 | 1 | high |
| 98 | `criminal-law-2020-a399-p0-root-1481` | corrected | penalty | 司法工作人员 | 对徇私枉法犯罪，在情节特别严重时判处刑罚 | 1 | high |
| 99 | `criminal-law-2020-a399-p1-root-1482` | corrected | prohibition | 司法工作人员 | 在民事、行政审判活动中故意违背事实和法律作枉法裁判 | 0 | high |
| 100 | `criminal-law-2020-a399-p1-root-1483` | corrected | penalty | 司法工作人员 | 对民事、行政枉法裁判犯罪，在情节特别严重时判处刑罚 | 1 | high |
