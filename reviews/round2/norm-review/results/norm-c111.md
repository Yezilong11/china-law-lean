# norm-c111 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c111.jsonl](<reviews/round2/norm-review/slices-compact/norm-c111.jsonl>) 全部 **100** 个实例，norm_id 为 `criminal-law-2009-a340-p0-root-1001` 至 `criminal-law-2009-a368-p1-root-1100`，覆盖《刑法》第340—368条。逐条读取了 [criminal-law-2009.json](<data/normalized/criminal-law-2009.json>) 对应条文。
- 库存核对：逐条对照 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。100/100 compact quote 与 inventory span 逐字一致，且均为对应条文连续原文；因此 `corrected_quote` 全部为 null。100条均为 `region=main`、`table={}`，无表格重建或 quote 修正。
- 专家意见：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 两项缺陷分别针对劳动合同法第80—95条、立法法第111条，不直接涉及本切片；本报告沿用其“规制对象不得替代主体、动作不得为条号或整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 中刑法2009的27个隔离碎片全部位于第452条附件一、二，**不在第340—368条范围**，无恢复碎片任务。
- 官方来源：全国人大法律法规数据库《中华人民共和国刑法》<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%9B%BD%E5%88%91%E6%B3%95&id=2c909fdd678bf17901678bf6922504bf>。本轮以仓内2009年 normalized 文本为复核版本，不将后续修正内容倒灌。

## 二、判定口径

1. **模态**：规定犯罪构成并配置刑罚的主句与刑档为 `penalty`；强制铲除、数量累计计算、单位责任、定罪/依照处罚为 `procedure`；毒品及淫秽物品的范围、数量计算口径和排除性界定为 `definition`。第351条“可以免除处罚”是刑罚免除的裁量后果，不是行为许可，故为 `penalty`。
2. **主体**：只填条文中的实际行为人或受罚单位。国家、公安机关、组织、人员等规制语境不得替代犯罪主体；条文未指定身份的一般主体记为“未标明”。第355条、第361—362条保留完整身份主体；单位责任条款主体为“单位”。
3. **动作与后果**：action_key 去除条号、项号、整句和刑罚拼接；完整原文留在 action_text。处刑、罚金、没收财产、从重处罚、免除处罚、共犯论处等写入 consequence。分则条款均表示犯罪与刑罚的一般法律评价，stage 统一为 `general`，不因出现“检查”“逮捕”“查处”“执行职务”而误标 investigation/execution。
4. **条件与继承**：明知、目的、手段、数量、危害结果、加重情节进入 conditions；替代行为用“或者/具有下列情形之一”保留逻辑，不把替代项误写为累积条件。加重档继承基本档；跨款引用按实际范围继承。第347、351、358条的枚举项并入各自刑罚主规则，不独立成例。
5. **时间**：刑期写入 time_scope，保留“以上/以下”边界；无期、死刑及复选刑期不简化为单个数字。程序、定义和引用前款全部刑档者不擅加单一刑期。
6. **例外**：本切片没有独立但书、除外条款或免罚条件需要填入 exceptions。第351条免罚和第367条排除性规定均另有独立规范实例；不虚构 exceptions。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| 复核实例 | 100 | 100% |
| confirmed_correct | 0 | 0% |
| corrected | 87 | 87% |
| rejected | 13 | 13% |
| needs_legal_review | 0 | 0% |

置信度：high **100**，medium **0**，low **0**。所有字段判断均能由本版本条文直接确定；历史版本现行效力不在本轮范围内。

## 四、拒绝并合并的实例

| # | norm_id | 条/款/项 | 处理 |
|---:|---|---|---|
| 23 | `criminal-law-2009-a347-p2-一-1023` | 347/p2/一 | rejected；枚举项无独立行为模态或刑罚，并入 22 |
| 24 | `criminal-law-2009-a347-p3-二-1024` | 347/p3/二 | rejected；枚举项无独立行为模态或刑罚，并入 22 |
| 25 | `criminal-law-2009-a347-p4-三-1025` | 347/p4/三 | rejected；枚举项无独立行为模态或刑罚，并入 22 |
| 26 | `criminal-law-2009-a347-p5-四-1026` | 347/p5/四 | rejected；枚举项无独立行为模态或刑罚，并入 22 |
| 27 | `criminal-law-2009-a347-p6-五-1027` | 347/p6/五 | rejected；枚举项无独立行为模态或刑罚，并入 22 |
| 47 | `criminal-law-2009-a351-p1-一-1047` | 351/p1/一 | rejected；枚举项无独立行为模态或刑罚，并入 46 |
| 48 | `criminal-law-2009-a351-p2-二-1048` | 351/p2/二 | rejected；枚举项无独立行为模态或刑罚，并入 46 |
| 49 | `criminal-law-2009-a351-p3-三-1049` | 351/p3/三 | rejected；枚举项无独立行为模态或刑罚，并入 46 |
| 67 | `criminal-law-2009-a358-p1-一-1067` | 358/p1/一 | rejected；枚举项无独立行为模态或刑罚，并入 66 |
| 68 | `criminal-law-2009-a358-p2-二-1068` | 358/p2/二 | rejected；枚举项无独立行为模态或刑罚，并入 66 |
| 69 | `criminal-law-2009-a358-p3-三-1069` | 358/p3/三 | rejected；枚举项无独立行为模态或刑罚，并入 66 |
| 70 | `criminal-law-2009-a358-p4-四-1070` | 358/p4/四 | rejected；枚举项无独立行为模态或刑罚，并入 66 |
| 71 | `criminal-law-2009-a358-p5-五-1071` | 358/p5/五 | rejected；枚举项无独立行为模态或刑罚，并入 66 |

合计拒绝 **13** 条：第347条5项、第351条3项、第358条5项。拒绝行保持完整 null 修正字段；对应主规则已在 conditions 中保留全部枚举原文和完整刑罚后果。

## 五、需工程修复清单

1. **模态**：68 条需要调整，序号为 1(other→penalty)、2(other→penalty)、3(other→penalty)、5(other→penalty)、6(other→penalty)、7(procedure→penalty)、8(other→penalty)、9(other→penalty)、10(other→penalty)、11(other→penalty)、12(other→penalty)、13(other→penalty)、14(other→penalty)、15(other→penalty)、16(other→penalty)、17(other→penalty)、18(other→penalty)、19(other→penalty)、21(duty→penalty)、28(other→penalty)、29(other→penalty)、30(other→penalty)、32(other→penalty)、33(other→procedure)、34(other→penalty)、35(other→penalty)、36(other→penalty)、37(other→penalty)、38(other→penalty)、40(other→procedure)、41(other→penalty)、42(other→penalty)、43(other→procedure)、45(other→procedure)、46(other→penalty)、51(permission→penalty)、52(other→penalty)、53(other→penalty)、54(other→penalty)、55(other→penalty)、56(other→penalty)、57(other→penalty)、58(other→penalty)、59(other→penalty)、62(other→penalty)、64(other→definition)、65(other→penalty)、73(other→penalty)、74(other→penalty)、75(other→penalty)、76(other→penalty)、77(other→penalty)、78(other→penalty)、79(other→penalty)、81(other→penalty)、83(other→penalty)、84(other→penalty)、86(other→penalty)、88(other→penalty)、89(other→penalty)、90(other→penalty)、92(other→penalty)、93(other→penalty)、94(other→penalty)、97(other→definition)、98(other→definition)、99(other→penalty)、100(other→penalty)。重点是将配置刑罚的 `other` 改为 `penalty`，将定罪/依照处罚、强制铲除、数量累计计算、单位责任改为 `procedure`，并将范围与排除性界定改为 `definition`。
2. **主体**：44 条需要调整，序号为 2(国家→未标明)、3(国家→未标明)、4(国家→未标明)、5(国家→未标明)、7(国家→未标明)、8(国家→未标明)、9(国家→未标明)、19(国家→未标明)、20(人员→单位)、28(组织→未标明)、29(组织→未标明)、30(组织→未标明)、31(人员→单位)、32(人员→未标明)、33(人员→未标明)、39(人员→缉毒人员或者其他国家机关工作人员)、40(人员→未标明)、41(国家→未标明)、42(国家→未标明)、43(国家→未标明)、44(人员→单位)、50(公安机关→未标明)、51(公安机关→未标明)、58(国家→依法从事生产、运输、管理、使用国家管制的麻醉药品、精神药品的人员)、59(国家→依法从事生产、运输、管理、使用国家管制的麻醉药品、精神药品的人员)、60(国家→依法从事生产、运输、管理、使用国家管制的麻醉药品、精神药品的人员)、61(人员→单位)、63(国家→未标明)、64(国家→未标明)、65(组织→未标明)、66(组织→未标明)、72(组织→未标明)、73(组织→未标明)、74(组织→未标明)、80(人员→旅馆业、饮食服务业、文化娱乐业、出租汽车业等单位的人员)、81(人员→前款所列单位的主要负责人)、82(人员→旅馆业、饮食服务业、文化娱乐业、出租汽车业等单位的人员)、89(组织→未标明)、90(组织→未标明)、91(组织→未标明)、92(组织→未标明)、93(组织→未标明)、94(组织→未标明)、95(人员→单位)。重点纠正“国家”“公安机关”“组织”等非行为主体，以及单位责任条款的“人员”误标；第355、361、362条保留完整身份主体。
3. **阶段**：22 条需要由 execution/investigation 改为 general，序号为 4(execution→general)、5(execution→general)、22(execution→general)、28(investigation→general)、29(investigation→general)、30(investigation→general)、31(investigation→general)、32(investigation→general)、33(investigation→general)、45(execution→general)、46(execution→general)、50(execution→general)、51(execution→general)、66(execution→general)、72(execution→general)、73(execution→general)、74(execution→general)、85(execution→general)、86(execution→general)、87(execution→general)、99(execution→general)、100(execution→general)。
4. **动作与条件**：清除条号/项号、整句和刑罚拼接；加重档补齐基本行为、数量、结果或情节；第347、351、358条主规则补入全部枚举条件。
5. **时间**：59 条需要由“三年|五年”等粗粒度标记改为“三年以下”“三年以上十年以下”“十年以上有期徒刑或者无期徒刑”等精确边界，序号为 1、2、3、4、5、6、7、8、9、10、11、12、13、14、15、16、17、18、22、28、29、30、34、35、36、37、38、41、42、46、50、52、53、54、55、57、58、59、65、66、72、73、74、75、76、77、78、79、83、84、85、86、88、89、90、93、94、99、100。
6. **继承**：30 条需要纠正，序号为 3、4、8、15、17、30、31、35、39、40、42、43、44、55、56、59、60、61、66、72、74、77、79、86、90、91、94、95、98、100。典型包括345条各款错误链式继承、347条单位条款遗漏四档、358条特别严重档、364条第二款引用、367条两款排除规定应分别继承定义主干而非相互继承；第351条枚举项合并问题见上节。
7. **quote/table**：100/100 quote 精确匹配；全部 region=main、table={}。无需 corrected_quote，也无表格 metadata 修复。

## 六、需仲裁清单

**无。** 100条均有仓内2009年条文直接支持，未发现需要外部法律仲裁的歧义。第351条强制铲除/免罚、第357条数量口径、第367条排除性规定的模态按其法律效果归类；如项目另有更细的模态枚举细则，可由工程团队确认实现映射，但不构成法律内容争议。

## 七、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见同目录 [norm-c111.jsonl](<reviews/round2/norm-review/results/norm-c111.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 模态 | 主体 | action_key | time_scope | inherited_from |
|---:|---|---|---|---|---|---|---|---|
| 1 | `criminal-law-2009-a340-p0-root-1001` | 340/p0 | corrected | penalty | 未标明 | 违反保护水产资源法规，在禁渔区、禁渔期或者使用禁用的工具、方法捕捞水产品，情节严重 | 三年以下 | — |
| 2 | `criminal-law-2009-a341-p0-root-1002` | 341/p0 | corrected | penalty | 未标明 | 非法猎捕、杀害国家重点保护的珍贵、濒危野生动物，或者非法收购、运输、出售国家重点保护的珍贵、濒危野生动物及其制品 | 五年以下 | — |
| 3 | `criminal-law-2009-a341-p0-root-1003` | 341/p0 | corrected | penalty | 未标明 | 非法猎捕、杀害国家重点保护的珍贵、濒危野生动物，或者非法收购、运输、出售国家重点保护的珍贵、濒危野生动物及其制品，情节严重 | 五年以上十年以下 | criminal-law-2009-a341-p0-root-1002 |
| 4 | `criminal-law-2009-a341-p0-root-1004` | 341/p0 | corrected | penalty | 未标明 | 非法猎捕、杀害国家重点保护的珍贵、濒危野生动物，或者非法收购、运输、出售国家重点保护的珍贵、濒危野生动物及其制品，情节特别严重 | 十年以上 | criminal-law-2009-a341-p0-root-1003 |
| 5 | `criminal-law-2009-a341-p1-root-1005` | 341/p1 | corrected | penalty | 未标明 | 违反狩猎法规，在禁猎区、禁猎期或者使用禁用的工具、方法进行狩猎，破坏野生动物资源，情节严重 | 三年以下 | — |
| 6 | `criminal-law-2009-a342-p0-root-1006` | 342/p0 | corrected | penalty | 未标明 | 违反土地管理法规，非法占用耕地改作他用，数量较大，造成耕地大量毁坏 | 五年以下 | — |
| 7 | `criminal-law-2009-a343-p0-root-1007` | 343/p0 | corrected | penalty | 未标明 | 违反矿产资源法的规定，未取得采矿许可证擅自采矿，擅自进入国家规划矿区、对国民经济具有重要价值的矿区和他人矿区范围采矿，或者擅自开采国家规定实行保护性开采的特定矿种，经责令停止开采后拒不停止开采，造成矿产资源破坏 | 三年以下 | — |
| 8 | `criminal-law-2009-a343-p0-root-1008` | 343/p0 | corrected | penalty | 未标明 | 实施第343条非法采矿行为，造成矿产资源严重破坏 | 三年以上七年以下 | criminal-law-2009-a343-p0-root-1007 |
| 9 | `criminal-law-2009-a343-p1-root-1009` | 343/p1 | corrected | penalty | 未标明 | 违反矿产资源法的规定，采取破坏性的开采方法开采矿产资源，造成矿产资源严重破坏 | 五年以下 | — |
| 10 | `criminal-law-2009-a344-p0-root-1010` | 344/p0 | corrected | penalty | 未标明 | 违反森林法的规定，非法采伐、毁坏珍贵树木 | 三年以下 | — |
| 11 | `criminal-law-2009-a344-p0-root-1011` | 344/p0 | corrected | penalty | 未标明 | 违反森林法的规定，非法采伐、毁坏珍贵树木，情节严重 | 三年以上七年以下 | criminal-law-2009-a344-p0-root-1010 |
| 12 | `criminal-law-2009-a345-p0-root-1012` | 345/p0 | corrected | penalty | 未标明 | 盗伐森林或者其他林木，数量较大 | 三年以下 | — |
| 13 | `criminal-law-2009-a345-p0-root-1013` | 345/p0 | corrected | penalty | 未标明 | 盗伐森林或者其他林木，数量巨大 | 三年以上七年以下 | criminal-law-2009-a345-p0-root-1012 |
| 14 | `criminal-law-2009-a345-p0-root-1014` | 345/p0 | corrected | penalty | 未标明 | 盗伐森林或者其他林木，数量特别巨大 | 七年以上 | criminal-law-2009-a345-p0-root-1013 |
| 15 | `criminal-law-2009-a345-p1-root-1015` | 345/p1 | corrected | penalty | 未标明 | 违反森林法的规定，滥伐森林或者其他林木，数量较大 | 三年以下 | — |
| 16 | `criminal-law-2009-a345-p1-root-1016` | 345/p1 | corrected | penalty | 未标明 | 违反森林法的规定，滥伐森林或者其他林木，数量巨大 | 三年以上七年以下 | criminal-law-2009-a345-p1-root-1015 |
| 17 | `criminal-law-2009-a345-p2-root-1017` | 345/p2 | corrected | penalty | 未标明 | 以牟利为目的，在林区非法收购明知是盗伐、滥伐的林木，情节严重 | 三年以下 | — |
| 18 | `criminal-law-2009-a345-p2-root-1018` | 345/p2 | corrected | penalty | 未标明 | 以牟利为目的，在林区非法收购明知是盗伐、滥伐的林木，情节特别严重 | 三年以上七年以下 | criminal-law-2009-a345-p2-root-1017 |
| 19 | `criminal-law-2009-a345-p3-root-1019` | 345/p3 | corrected | penalty | 未标明 | 盗伐、滥伐国家级自然保护区内的森林或者其他林木 | — | — |
| 20 | `criminal-law-2009-a346-p0-root-1020` | 346/p0 | corrected | procedure | 单位 | 单位犯本节第三百三十八条至第三百四十五条规定之罪 | — | — |
| 21 | `criminal-law-2009-a347-p0-root-1021` | 347/p0 | corrected | penalty | 未标明 | 走私、贩卖、运输、制造毒品，无论数量多少 | — | — |
| 22 | `criminal-law-2009-a347-p1-root-1022` | 347/p1 | corrected | penalty | 未标明 | 走私、贩卖、运输、制造毒品，且具有第347条第二款列举情形之一 | 十五年有期徒刑、无期徒刑或者死刑 | criminal-law-2009-a347-p0-root-1021 |
| 23 | `criminal-law-2009-a347-p2-一-1023` | 347/p2/一 | rejected | — | — | 并入 22 | — | — |
| 24 | `criminal-law-2009-a347-p3-二-1024` | 347/p3/二 | rejected | — | — | 并入 22 | — | — |
| 25 | `criminal-law-2009-a347-p4-三-1025` | 347/p4/三 | rejected | — | — | 并入 22 | — | — |
| 26 | `criminal-law-2009-a347-p5-四-1026` | 347/p5/四 | rejected | — | — | 并入 22 | — | — |
| 27 | `criminal-law-2009-a347-p6-五-1027` | 347/p6/五 | rejected | — | — | 并入 22 | — | — |
| 28 | `criminal-law-2009-a347-p7-root-1028` | 347/p7 | corrected | penalty | 未标明 | 走私、贩卖、运输、制造鸦片二百克以上不满一千克、海洛因或者甲基苯丙胺十克以上不满五十克或者其他毒品数量较大 | 七年以上 | — |
| 29 | `criminal-law-2009-a347-p8-root-1029` | 347/p8 | corrected | penalty | 未标明 | 走私、贩卖、运输、制造鸦片不满二百克、海洛因或者甲基苯丙胺不满十克或者其他少量毒品 | 三年以下 | — |
| 30 | `criminal-law-2009-a347-p8-root-1030` | 347/p8 | corrected | penalty | 未标明 | 走私、贩卖、运输、制造鸦片不满二百克、海洛因或者甲基苯丙胺不满十克或者其他少量毒品，情节严重 | 三年以上七年以下 | criminal-law-2009-a347-p8-root-1029 |
| 31 | `criminal-law-2009-a347-p9-root-1031` | 347/p9 | corrected | procedure | 单位 | 单位犯第二款、第三款、第四款罪 | — | criminal-law-2009-a347-p1-root-1022、criminal-law-2009-a347-p7-root-1028、criminal-law-2009-a347-p8-root-1029、criminal-law-2009-a347-p8-root-1030 |
| 32 | `criminal-law-2009-a347-p10-root-1032` | 347/p10 | corrected | penalty | 未标明 | 利用、教唆未成年人走私、贩卖、运输、制造毒品，或者向未成年人出售毒品 | — | — |
| 33 | `criminal-law-2009-a347-p11-root-1033` | 347/p11 | corrected | procedure | 未标明 | 对多次走私、贩卖、运输、制造毒品，未经处理的，累计计算毒品数量 | — | — |
| 34 | `criminal-law-2009-a348-p0-root-1034` | 348/p0 | corrected | penalty | 未标明 | 非法持有鸦片一千克以上、海洛因或者甲基苯丙胺五十克以上或者其他毒品数量大 | 七年以上有期徒刑或者无期徒刑 | — |
| 35 | `criminal-law-2009-a348-p0-root-1035` | 348/p0 | corrected | penalty | 未标明 | 非法持有鸦片二百克以上不满一千克、海洛因或者甲基苯丙胺十克以上不满五十克或者其他毒品数量较大 | 三年以下 | — |
| 36 | `criminal-law-2009-a348-p0-root-1036` | 348/p0 | corrected | penalty | 未标明 | 非法持有鸦片二百克以上不满一千克、海洛因或者甲基苯丙胺十克以上不满五十克或者其他毒品数量较大，情节严重 | 三年以上七年以下 | criminal-law-2009-a348-p0-root-1035 |
| 37 | `criminal-law-2009-a349-p0-root-1037` | 349/p0 | corrected | penalty | 未标明 | 包庇走私、贩卖、运输、制造毒品的犯罪分子，或者为犯罪分子窝藏、转移、隐瞒毒品或者犯罪所得的财物 | 三年以下 | — |
| 38 | `criminal-law-2009-a349-p0-root-1038` | 349/p0 | corrected | penalty | 未标明 | 包庇走私、贩卖、运输、制造毒品的犯罪分子，或者为犯罪分子窝藏、转移、隐瞒毒品或者犯罪所得的财物，情节严重 | 三年以上十年以下 | criminal-law-2009-a349-p0-root-1037 |
| 39 | `criminal-law-2009-a349-p1-root-1039` | 349/p1 | corrected | procedure | 缉毒人员或者其他国家机关工作人员 | 掩护、包庇走私、贩卖、运输、制造毒品的犯罪分子 | — | criminal-law-2009-a349-p0-root-1037、criminal-law-2009-a349-p0-root-1038 |
| 40 | `criminal-law-2009-a349-p2-root-1040` | 349/p2 | corrected | procedure | 未标明 | 犯前两款罪，事先通谋 | — | criminal-law-2009-a349-p0-root-1037、criminal-law-2009-a349-p0-root-1038、criminal-law-2009-a349-p1-root-1039 |
| 41 | `criminal-law-2009-a350-p0-root-1041` | 350/p0 | corrected | penalty | 未标明 | 违反国家规定，非法运输、携带醋酸酐、乙醚、三氯甲烷或者其他用于制造毒品的原料或者配剂进出境，或者在境内非法买卖上述物品 | 三年以下 | — |
| 42 | `criminal-law-2009-a350-p0-root-1042` | 350/p0 | corrected | penalty | 未标明 | 实施第350条非法运输、携带、买卖制毒物品行为，数量大 | 三年以上十年以下 | criminal-law-2009-a350-p0-root-1041 |
| 43 | `criminal-law-2009-a350-p1-root-1043` | 350/p1 | corrected | procedure | 未标明 | 明知他人制造毒品而为其提供前款规定的物品 | — | criminal-law-2009-a350-p0-root-1041 |
| 44 | `criminal-law-2009-a350-p2-root-1044` | 350/p2 | corrected | procedure | 单位 | 单位犯前两款罪 | — | criminal-law-2009-a350-p0-root-1041、criminal-law-2009-a350-p0-root-1042、criminal-law-2009-a350-p1-root-1043 |
| 45 | `criminal-law-2009-a351-p0-root-1045` | 351/p0 | corrected | procedure | 未标明 | 非法种植罂粟、大麻等毒品原植物 | — | — |
| 46 | `criminal-law-2009-a351-p0-root-1046` | 351/p0 | corrected | penalty | 未标明 | 非法种植罂粟、大麻等毒品原植物，且具有第351条列举情形之一 | 五年以下 | criminal-law-2009-a351-p0-root-1045 |
| 47 | `criminal-law-2009-a351-p1-一-1047` | 351/p1/一 | rejected | — | — | 并入 46 | — | — |
| 48 | `criminal-law-2009-a351-p2-二-1048` | 351/p2/二 | rejected | — | — | 并入 46 | — | — |
| 49 | `criminal-law-2009-a351-p3-三-1049` | 351/p3/三 | rejected | — | — | 并入 46 | — | — |
| 50 | `criminal-law-2009-a351-p4-root-1050` | 351/p4 | corrected | penalty | 未标明 | 非法种植罂粟三千株以上或者其他毒品原植物数量大 | 五年以上 | — |
| 51 | `criminal-law-2009-a351-p5-root-1051` | 351/p5 | corrected | penalty | 未标明 | 非法种植罂粟或者其他毒品原植物，在收获前自动铲除 | — | — |
| 52 | `criminal-law-2009-a352-p0-root-1052` | 352/p0 | corrected | penalty | 未标明 | 非法买卖、运输、携带、持有未经灭活的罂粟等毒品原植物种子或者幼苗，数量较大 | 三年以下 | — |
| 53 | `criminal-law-2009-a353-p0-root-1053` | 353/p0 | corrected | penalty | 未标明 | 引诱、教唆、欺骗他人吸食、注射毒品 | 三年以下 | — |
| 54 | `criminal-law-2009-a353-p0-root-1054` | 353/p0 | corrected | penalty | 未标明 | 引诱、教唆、欺骗他人吸食、注射毒品，情节严重 | 三年以上七年以下 | criminal-law-2009-a353-p0-root-1053 |
| 55 | `criminal-law-2009-a353-p1-root-1055` | 353/p1 | corrected | penalty | 未标明 | 强迫他人吸食、注射毒品 | 三年以上十年以下 | — |
| 56 | `criminal-law-2009-a353-p2-root-1056` | 353/p2 | corrected | penalty | 未标明 | 引诱、教唆、欺骗或者强迫未成年人吸食、注射毒品 | — | — |
| 57 | `criminal-law-2009-a354-p0-root-1057` | 354/p0 | corrected | penalty | 未标明 | 容留他人吸食、注射毒品 | 三年以下 | — |
| 58 | `criminal-law-2009-a355-p0-root-1058` | 355/p0 | corrected | penalty | 依法从事生产、运输、管理、使用国家管制的麻醉药品、精神药品的人员 | 违反国家规定，向吸食、注射毒品的人提供国家规定管制的能够使人形成瘾癖的麻醉药品、精神药品 | 三年以下 | — |
| 59 | `criminal-law-2009-a355-p0-root-1059` | 355/p0 | corrected | penalty | 依法从事生产、运输、管理、使用国家管制的麻醉药品、精神药品的人员 | 违反国家规定，向吸食、注射毒品的人提供国家规定管制的能够使人形成瘾癖的麻醉药品、精神药品，情节严重 | 三年以上七年以下 | criminal-law-2009-a355-p0-root-1058 |
| 60 | `criminal-law-2009-a355-p0-root-1060` | 355/p0 | corrected | procedure | 依法从事生产、运输、管理、使用国家管制的麻醉药品、精神药品的人员 | 向走私、贩卖毒品的犯罪分子提供国家规定管制的能够使人形成瘾癖的麻醉药品、精神药品，或者以牟利为目的，向吸食、注射毒品的人提供上述药品 | — | criminal-law-2009-a355-p0-root-1058 |
| 61 | `criminal-law-2009-a355-p1-root-1061` | 355/p1 | corrected | procedure | 单位 | 单位犯前款罪 | — | criminal-law-2009-a355-p0-root-1058、criminal-law-2009-a355-p0-root-1059、criminal-law-2009-a355-p0-root-1060 |
| 62 | `criminal-law-2009-a356-p0-root-1062` | 356/p0 | corrected | penalty | 未标明 | 因走私、贩卖、运输、制造、非法持有毒品罪被判过刑，又犯本节规定之罪 | — | — |
| 63 | `criminal-law-2009-a357-p0-root-1063` | 357/p0 | corrected | definition | 未标明 | 本法所称的毒品，是指鸦片、海洛因、甲基苯丙胺（冰毒）、吗啡、大麻、可卡因以及国家规定管制的其他能够使人形成瘾癖的麻醉药品和精神药品 | — | — |
| 64 | `criminal-law-2009-a357-p1-root-1064` | 357/p1 | corrected | definition | 未标明 | 毒品的数量以查证属实的走私、贩卖、运输、制造、非法持有毒品的数量计算，不以纯度折算 | — | — |
| 65 | `criminal-law-2009-a358-p0-root-1065` | 358/p0 | corrected | penalty | 未标明 | 组织他人卖淫或者强迫他人卖淫 | 五年以上十年以下 | — |
| 66 | `criminal-law-2009-a358-p0-root-1066` | 358/p0 | corrected | penalty | 未标明 | 组织他人卖淫或者强迫他人卖淫，且具有第358条第二款列举情形之一 | 十年以上有期徒刑或者无期徒刑 | criminal-law-2009-a358-p0-root-1065 |
| 67 | `criminal-law-2009-a358-p1-一-1067` | 358/p1/一 | rejected | — | — | 并入 66 | — | — |
| 68 | `criminal-law-2009-a358-p2-二-1068` | 358/p2/二 | rejected | — | — | 并入 66 | — | — |
| 69 | `criminal-law-2009-a358-p3-三-1069` | 358/p3/三 | rejected | — | — | 并入 66 | — | — |
| 70 | `criminal-law-2009-a358-p4-四-1070` | 358/p4/四 | rejected | — | — | 并入 66 | — | — |
| 71 | `criminal-law-2009-a358-p5-五-1071` | 358/p5/五 | rejected | — | — | 并入 66 | — | — |
| 72 | `criminal-law-2009-a358-p6-root-1072` | 358/p6 | corrected | penalty | 未标明 | 组织他人卖淫或者强迫他人卖淫，具有前款所列情形之一，情节特别严重 | 无期徒刑或者死刑 | criminal-law-2009-a358-p0-root-1066 |
| 73 | `criminal-law-2009-a358-p7-root-1073` | 358/p7 | corrected | penalty | 未标明 | 协助组织他人卖淫 | 五年以下 | — |
| 74 | `criminal-law-2009-a358-p7-root-1074` | 358/p7 | corrected | penalty | 未标明 | 协助组织他人卖淫，情节严重 | 五年以上十年以下 | criminal-law-2009-a358-p7-root-1073 |
| 75 | `criminal-law-2009-a359-p0-root-1075` | 359/p0 | corrected | penalty | 未标明 | 引诱、容留、介绍他人卖淫 | 五年以下 | — |
| 76 | `criminal-law-2009-a359-p0-root-1076` | 359/p0 | corrected | penalty | 未标明 | 引诱、容留、介绍他人卖淫，情节严重 | 五年以上 | criminal-law-2009-a359-p0-root-1075 |
| 77 | `criminal-law-2009-a359-p1-root-1077` | 359/p1 | corrected | penalty | 未标明 | 引诱不满十四周岁的幼女卖淫 | 五年以上 | — |
| 78 | `criminal-law-2009-a360-p0-root-1078` | 360/p0 | corrected | penalty | 未标明 | 明知自己患有梅毒、淋病等严重性病卖淫、嫖娼 | 五年以下 | — |
| 79 | `criminal-law-2009-a360-p1-root-1079` | 360/p1 | corrected | penalty | 未标明 | 嫖宿不满十四周岁的幼女 | 五年以上 | — |
| 80 | `criminal-law-2009-a361-p0-root-1080` | 361/p0 | corrected | procedure | 旅馆业、饮食服务业、文化娱乐业、出租汽车业等单位的人员 | 利用本单位的条件，组织、强迫、引诱、容留、介绍他人卖淫 | — | — |
| 81 | `criminal-law-2009-a361-p1-root-1081` | 361/p1 | corrected | penalty | 前款所列单位的主要负责人 | 犯前款罪 | — | criminal-law-2009-a361-p0-root-1080 |
| 82 | `criminal-law-2009-a362-p0-root-1082` | 362/p0 | corrected | procedure | 旅馆业、饮食服务业、文化娱乐业、出租汽车业等单位的人员 | 在公安机关查处卖淫、嫖娼活动时，为违法犯罪分子通风报信，情节严重 | — | — |
| 83 | `criminal-law-2009-a363-p0-root-1083` | 363/p0 | corrected | penalty | 未标明 | 以牟利为目的，制作、复制、出版、贩卖、传播淫秽物品 | 三年以下 | — |
| 84 | `criminal-law-2009-a363-p0-root-1084` | 363/p0 | corrected | penalty | 未标明 | 以牟利为目的，制作、复制、出版、贩卖、传播淫秽物品，情节严重 | 三年以上十年以下 | criminal-law-2009-a363-p0-root-1083 |
| 85 | `criminal-law-2009-a363-p0-root-1085` | 363/p0 | corrected | penalty | 未标明 | 以牟利为目的，制作、复制、出版、贩卖、传播淫秽物品，情节特别严重 | 十年以上有期徒刑或者无期徒刑 | criminal-law-2009-a363-p0-root-1084 |
| 86 | `criminal-law-2009-a363-p1-root-1086` | 363/p1 | corrected | penalty | 未标明 | 为他人提供书号，出版淫秽书刊 | 三年以下 | — |
| 87 | `criminal-law-2009-a363-p1-root-1087` | 363/p1 | corrected | procedure | 未标明 | 明知他人用于出版淫秽书刊而提供书号 | — | criminal-law-2009-a363-p1-root-1086 |
| 88 | `criminal-law-2009-a364-p0-root-1088` | 364/p0 | corrected | penalty | 未标明 | 传播淫秽的书刊、影片、音像、图片或者其他淫秽物品，情节严重 | 二年以下 | — |
| 89 | `criminal-law-2009-a364-p1-root-1089` | 364/p1 | corrected | penalty | 未标明 | 组织播放淫秽的电影、录像等音像制品 | 三年以下 | — |
| 90 | `criminal-law-2009-a364-p1-root-1090` | 364/p1 | corrected | penalty | 未标明 | 组织播放淫秽的电影、录像等音像制品，情节严重 | 三年以上十年以下 | criminal-law-2009-a364-p1-root-1089 |
| 91 | `criminal-law-2009-a364-p2-root-1091` | 364/p2 | corrected | procedure | 未标明 | 制作、复制淫秽的电影、录像等音像制品组织播放 | — | criminal-law-2009-a364-p1-root-1089、criminal-law-2009-a364-p1-root-1090 |
| 92 | `criminal-law-2009-a364-p3-root-1092` | 364/p3 | corrected | penalty | 未标明 | 向不满十八周岁的未成年人传播淫秽物品 | — | — |
| 93 | `criminal-law-2009-a365-p0-root-1093` | 365/p0 | corrected | penalty | 未标明 | 组织进行淫秽表演 | 三年以下 | — |
| 94 | `criminal-law-2009-a365-p0-root-1094` | 365/p0 | corrected | penalty | 未标明 | 组织进行淫秽表演，情节严重 | 三年以上十年以下 | criminal-law-2009-a365-p0-root-1093 |
| 95 | `criminal-law-2009-a366-p0-root-1095` | 366/p0 | corrected | procedure | 单位 | 单位犯本节第三百六十三条、第三百六十四条、第三百六十五条规定之罪 | — | criminal-law-2009-a363-p0-root-1083、criminal-law-2009-a363-p0-root-1084、criminal-law-2009-a363-p0-root-1085、criminal-law-2009-a363-p1-root-1086、criminal-law-2009-a363-p1-root-1087、criminal-law-2009-a364-p0-root-1088、criminal-law-2009-a364-p1-root-1089、criminal-law-2009-a364-p1-root-1090、criminal-law-2009-a364-p2-root-1091、criminal-law-2009-a364-p3-root-1092、criminal-law-2009-a365-p0-root-1093、criminal-law-2009-a365-p0-root-1094 |
| 96 | `criminal-law-2009-a367-p0-root-1096` | 367/p0 | corrected | definition | 未标明 | 本法所称淫秽物品，是指具体描绘性行为或者露骨宣扬色情的诲淫性的书刊、影片、录像带、录音带、图片及其他淫秽物品 | — | — |
| 97 | `criminal-law-2009-a367-p1-root-1097` | 367/p1 | corrected | definition | 未标明 | 有关人体生理、医学知识的科学著作不是淫秽物品 | — | criminal-law-2009-a367-p0-root-1096 |
| 98 | `criminal-law-2009-a367-p2-root-1098` | 367/p2 | corrected | definition | 未标明 | 包含有色情内容的有艺术价值的文学、艺术作品不视为淫秽物品 | — | criminal-law-2009-a367-p0-root-1096 |
| 99 | `criminal-law-2009-a368-p0-root-1099` | 368/p0 | corrected | penalty | 未标明 | 以暴力、威胁方法阻碍军人依法执行职务 | 三年以下 | — |
| 100 | `criminal-law-2009-a368-p1-root-1100` | 368/p1 | corrected | penalty | 未标明 | 故意阻碍武装部队军事行动，造成严重后果 | 五年以下 | — |
