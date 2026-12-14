# norm-c110 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c110.jsonl](<reviews/round2/norm-review/slices-compact/norm-c110.jsonl>) 全部 **100** 个实例，norm_id 为 `criminal-law-2009-a311-p0-root-901` 至 `criminal-law-2009-a339-p2-root-1000`，覆盖《刑法》第311—339条。逐条读取了 [criminal-law-2009.json](<data/normalized/criminal-law-2009.json>) 对应条文。
- 原文校验：100/100 的 compact quote 与 inventory span 一致，且均是对应条文 `[start:end]` 的连续原文；因此 `corrected_quote` 全部为 null。100条均为 `region=main`、`table={}`，不存在表格重建问题。
- 库存核对：逐条对照 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。本切片不存在跨版本 normalized 文本冲突；只按仓内2009年文本复核，不将后续修正内容倒灌。
- 专家意见：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 两项缺陷分别针对劳动合同法第80—95条、立法法第111条，不直接涉及本切片；本报告沿用其“规制对象不得替代主体、动作不得为条号或整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 中刑法2009的27个隔离碎片全部位于第452条附件一、二，**不在第311—339条范围**，无恢复碎片任务。
- 官方来源：全国人大法律法规数据库《中华人民共和国刑法》<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=2c909fdd678bf17901678bf6922504bf>。

## 二、判定口径

1. **模态**：规定犯罪构成并配置刑罚的主句与刑档为 `penalty`；“依照……定罪/数罪并罚”“依照前款规定处罚”为 `procedure`；第330条末款界定甲类传染病范围，为 `definition`。第325条“可以并处罚金”是刑罚适用选择，不是 permission；947保留完整刑罚，948拒绝。
2. **主体**：只填条文中的实际行为人/受罚单位。国家安全机关、人民法院、司法机关、国家、国务院、卫生防疫机构等是调查/裁判/管理主体、规制语境或受害者，不得替代犯罪主体。条文未指定身份的一般主体记为“未标明”；明确写出“依法被关押的罪犯”“医务人员”“未取得医生执业资格的人”等时具体记录。
3. **动作与后果**：action_key 去除条号、项号、主体和刑罚拼接；完整原文留在 action_text。处刑、罚金、没收财产、数罪并罚、依照处罚写入 consequence。分则条款均表示犯罪与刑罚的一般法律评价，stage 统一为 `general`，不因出现“调查”“检查”“抗拒”而误标 investigation/execution。
4. **条件与继承**：明知、目的、手段、违法状态、危害结果、加重情节进入 conditions。加重档继承基本档；同一款的“其他参加”以完整动作自行表达，不错误继承前档。跨款引用按实际范围继承。第315、318、321、328、330条的枚举项分别并入905、919、934、956、965—966，不作为独立规范。
5. **时间**：刑期写入 time_scope，保留“以上/以下”边界；无期、死刑不得简化为数字。程序、定义及引用前款全部刑档者不擅加单一刑期。
6. **例外**：本切片没有独立但书、除外条款或免罚条件，exceptions 均为空。条内“情节较轻”“其他参加”等是刑罚档或主体范围，不虚构为 exceptions。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| 复核实例 | 100 | 100% |
| confirmed_correct | 0 | 0% |
| corrected | 76 | 76% |
| rejected | 24 | 24% |
| needs_legal_review | 0 | 0% |

置信度：high **100**。所有字段判断均能由本版本条文直接确定；历史版本现行效力不在本轮范围内。

## 四、拒绝并合并的实例

| # | norm_id | 条/款/项 | 处理 |
|---:|---|---|---|
| 6 | `criminal-law-2009-a315-p1-一-906` | 315/p1/一 | rejected；第315条破坏监管秩序行为枚举；并入905 |
| 7 | `criminal-law-2009-a315-p2-二-907` | 315/p2/二 | rejected；第315条破坏监管秩序行为枚举；并入905 |
| 8 | `criminal-law-2009-a315-p3-三-908` | 315/p3/三 | rejected；第315条破坏监管秩序行为枚举；并入905 |
| 9 | `criminal-law-2009-a315-p4-四-909` | 315/p4/四 | rejected；第315条破坏监管秩序行为枚举；并入905 |
| 20 | `criminal-law-2009-a318-p1-一-920` | 318/p1/一 | rejected；第318条加重情节枚举；并入919 |
| 21 | `criminal-law-2009-a318-p2-二-921` | 318/p2/二 | rejected；第318条加重情节枚举；并入919 |
| 22 | `criminal-law-2009-a318-p3-三-922` | 318/p3/三 | rejected；第318条加重情节枚举；并入919 |
| 23 | `criminal-law-2009-a318-p4-四-923` | 318/p4/四 | rejected；第318条加重情节枚举；并入919 |
| 24 | `criminal-law-2009-a318-p5-五-924` | 318/p5/五 | rejected；第318条加重情节枚举；并入919 |
| 25 | `criminal-law-2009-a318-p6-六-925` | 318/p6/六 | rejected；第318条加重情节枚举；并入919 |
| 26 | `criminal-law-2009-a318-p7-七-926` | 318/p7/七 | rejected；第318条加重情节枚举；并入919 |
| 35 | `criminal-law-2009-a321-p1-一-935` | 321/p1/一 | rejected；第321条加重情节枚举；并入934 |
| 36 | `criminal-law-2009-a321-p2-二-936` | 321/p2/二 | rejected；第321条加重情节枚举；并入934 |
| 37 | `criminal-law-2009-a321-p3-三-937` | 321/p3/三 | rejected；第321条加重情节枚举；并入934 |
| 38 | `criminal-law-2009-a321-p4-四-938` | 321/p4/四 | rejected；第321条加重情节枚举；并入934 |
| 48 | `criminal-law-2009-a325-p0-root-948` | 325/p0 | rejected；“可以并处罚金”被误抽为许可规范；系刑罚裁量表述，不是行为许可；并入947 |
| 57 | `criminal-law-2009-a328-p1-一-957` | 328/p1/一 | rejected；第328条加重情节枚举；并入956 |
| 58 | `criminal-law-2009-a328-p2-二-958` | 328/p2/二 | rejected；第328条加重情节枚举；并入956 |
| 59 | `criminal-law-2009-a328-p3-三-959` | 328/p3/三 | rejected；第328条加重情节枚举；并入956 |
| 60 | `criminal-law-2009-a328-p4-四-960` | 328/p4/四 | rejected；第328条加重情节枚举；并入956 |
| 67 | `criminal-law-2009-a330-p1-一-967` | 330/p1/一 | rejected；第330条传染病防治情形枚举；并入965、966 |
| 68 | `criminal-law-2009-a330-p2-二-968` | 330/p2/二 | rejected；第330条传染病防治情形枚举；并入965、966 |
| 69 | `criminal-law-2009-a330-p3-三-969` | 330/p3/三 | rejected；第330条传染病防治情形枚举；并入965、966 |
| 70 | `criminal-law-2009-a330-p4-四-970` | 330/p4/四 | rejected；第330条传染病防治情形枚举；并入965、966 |

合计拒绝 **24** 条：23个枚举项，以及第325条“可以并处罚金”的重复许可实例948。拒绝行保持完整 null 修正字段；对应主规则已含枚举原文或完整刑罚后果。

## 五、重点修复

- **模态**：所有配置刑罚的条款由 other/prohibition/execution 等改为 penalty；引用、数罪并罚、单位责任条款为 procedure；972为 definition。
- **主体**：901、903、904、942—947、950—951、962—964、980—983、993—1000等不再把“国家”“国务院”“人民法院”“司法机关”等规制对象当主体；913—917区分首要分子、积极参加者和其他参加者；930、949、952、971、976、992保留“单位”主体；953、983记录国有单位/经批准部门。
- **枚举合并**：315四项→905；318七项→919；321四项→934；328四项→956；330四项→965—966。主规则 conditions 已完整保留全部枚举内容（去除项号及句末助词）。
- **动作与条件**：清除条号、项号、刑罚拼接及仅“下列/有下列情形之一”的空动作；加重档补齐基本行为与结果条件。
- **继承纠正**：911不再错误继承910；912→911；919→918；929→928；930→928、929；932→931；934→933；939→933而非938；940→933、934、939；944→943；949→947；951→950；952→950、951；955→954；956→954而非较轻档955；961→954、955、956；964→962、963；966→965；971→965、966；974→973；976→975；979→977、978；981→980；982→981；986→985；987→986；988不继承987；989→988；990→989；992→991；994→993；996→995；997→996；999→998。
- **阶段与时间**：所有阶段修正为 general；精确记录“三年以下”“三年以上十年以下”“十年以上或者无期”“死刑”等边界。
- **quote/table**：100/100 quote 精确匹配；全部 region=main、table={}，无需 corrected_quote。

## 六、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见同目录 [norm-c110.jsonl](<reviews/round2/norm-review/results/norm-c110.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 核心结果 |
|---:|---|---|---|---|
| 1 | `criminal-law-2009-a311-p0-root-901` | 311/p0 | corrected | penalty；主体=未标明；动作=明知他人有间谍犯罪行为，在国家安全机关向其调查有关情况、收集有关证据时，拒绝提供，情节严重；时间=三年以下 |
| 2 | `criminal-law-2009-a312-p0-root-902` | 312/p0 | corrected | penalty；主体=未标明；动作=明知是犯罪所得的赃物而予以窝藏、转移、收购或者代为销售；时间=三年以下 |
| 3 | `criminal-law-2009-a313-p0-root-903` | 313/p0 | corrected | penalty；主体=未标明；动作=对人民法院的判决、裁定有能力执行而拒不执行，情节严重；时间=三年以下 |
| 4 | `criminal-law-2009-a314-p0-root-904` | 314/p0 | corrected | penalty；主体=未标明；动作=隐藏、转移、变卖、故意毁损已被司法机关查封、扣押、冻结的财产，情节严重；时间=三年以下 |
| 5 | `criminal-law-2009-a315-p0-root-905` | 315/p0 | corrected | penalty；主体=依法被关押的罪犯；动作=实施第315条破坏监管秩序行为之一，情节严重；时间=三年以下 |
| 6 | `criminal-law-2009-a315-p1-一-906` | 315/p1/一 | rejected | rejected；第315条破坏监管秩序行为枚举；并入905 |
| 7 | `criminal-law-2009-a315-p2-二-907` | 315/p2/二 | rejected | rejected；第315条破坏监管秩序行为枚举；并入905 |
| 8 | `criminal-law-2009-a315-p3-三-908` | 315/p3/三 | rejected | rejected；第315条破坏监管秩序行为枚举；并入905 |
| 9 | `criminal-law-2009-a315-p4-四-909` | 315/p4/四 | rejected | rejected；第315条破坏监管秩序行为枚举；并入905 |
| 10 | `criminal-law-2009-a316-p0-root-910` | 316/p0 | corrected | penalty；主体=依法被关押的罪犯、被告人、犯罪嫌疑人；动作=依法被关押的罪犯、被告人、犯罪嫌疑人脱逃；时间=五年以下 |
| 11 | `criminal-law-2009-a316-p1-root-911` | 316/p1 | corrected | penalty；主体=未标明；动作=劫夺押解途中的罪犯、被告人、犯罪嫌疑人；时间=三年以上七年以下 |
| 12 | `criminal-law-2009-a316-p1-root-912` | 316/p1 | corrected | penalty；主体=未标明；动作=劫夺押解途中的罪犯、被告人、犯罪嫌疑人，情节严重；时间=七年以上；继承=criminal-law-2009-a316-p1-root-911 |
| 13 | `criminal-law-2009-a317-p0-root-913` | 317/p0 | corrected | penalty；主体=组织越狱的首要分子和积极参加的；动作=组织越狱，首要分子和积极参加；时间=五年以上 |
| 14 | `criminal-law-2009-a317-p0-root-914` | 317/p0 | corrected | penalty；主体=其他参加组织越狱的人；动作=其他参加组织越狱；时间=五年以下 |
| 15 | `criminal-law-2009-a317-p1-root-915` | 317/p1 | corrected | penalty；主体=暴动越狱或者聚众持械劫狱的首要分子和积极参加的；动作=暴动越狱或者聚众持械劫狱，首要分子和积极参加；时间=十年以上或者无期 |
| 16 | `criminal-law-2009-a317-p1-root-916` | 317/p1 | corrected | penalty；主体=暴动越狱或者聚众持械劫狱的首要分子和积极参加的；动作=暴动越狱或者聚众持械劫狱，首要分子和积极参加，情节特别严重；时间=死刑；继承=criminal-law-2009-a317-p1-root-915 |
| 17 | `criminal-law-2009-a317-p1-root-917` | 317/p1 | corrected | penalty；主体=其他参加暴动越狱或者聚众持械劫狱的人；动作=其他参加暴动越狱或者聚众持械劫狱；时间=三年以上十年以下 |
| 18 | `criminal-law-2009-a318-p0-root-918` | 318/p0 | corrected | penalty；主体=未标明；动作=组织他人偷越国（边）境；时间=二年以上七年以下 |
| 19 | `criminal-law-2009-a318-p0-root-919` | 318/p0 | corrected | penalty；主体=未标明；动作=组织他人偷越国（边）境，且实施第318条列举情形之一；时间=七年以上或者无期；继承=criminal-law-2009-a318-p0-root-918 |
| 20 | `criminal-law-2009-a318-p1-一-920` | 318/p1/一 | rejected | rejected；第318条加重情节枚举；并入919 |
| 21 | `criminal-law-2009-a318-p2-二-921` | 318/p2/二 | rejected | rejected；第318条加重情节枚举；并入919 |
| 22 | `criminal-law-2009-a318-p3-三-922` | 318/p3/三 | rejected | rejected；第318条加重情节枚举；并入919 |
| 23 | `criminal-law-2009-a318-p4-四-923` | 318/p4/四 | rejected | rejected；第318条加重情节枚举；并入919 |
| 24 | `criminal-law-2009-a318-p5-五-924` | 318/p5/五 | rejected | rejected；第318条加重情节枚举；并入919 |
| 25 | `criminal-law-2009-a318-p6-六-925` | 318/p6/六 | rejected | rejected；第318条加重情节枚举；并入919 |
| 26 | `criminal-law-2009-a318-p7-七-926` | 318/p7/七 | rejected | rejected；第318条加重情节枚举；并入919 |
| 27 | `criminal-law-2009-a318-p8-root-927` | 318/p8 | corrected | procedure；主体=未标明；动作=犯前款罪，对被组织人有杀害、伤害、强奸、拐卖等犯罪行为，或者对检查人员有杀害、伤害等犯罪行为；时间=无；继承=criminal-law-2009-a318-p0-root-918、criminal-law-2009-a318-p0-root-919 |
| 28 | `criminal-law-2009-a319-p0-root-928` | 319/p0 | corrected | penalty；主体=未标明；动作=以劳务输出、经贸往来或者其他名义，弄虚作假，骗取护照、签证等出境证件，为组织他人偷越国（边）境使用；时间=三年以下 |
| 29 | `criminal-law-2009-a319-p0-root-929` | 319/p0 | corrected | penalty；主体=未标明；动作=以劳务输出、经贸往来或者其他名义，弄虚作假，骗取护照、签证等出境证件，为组织他人偷越国（边）境使用，情节严重；时间=三年以上十年以下；继承=criminal-law-2009-a319-p0-root-928 |
| 30 | `criminal-law-2009-a319-p1-root-930` | 319/p1 | corrected | procedure；主体=单位；动作=单位犯前款罪；时间=无；继承=criminal-law-2009-a319-p0-root-928、criminal-law-2009-a319-p0-root-929 |
| 31 | `criminal-law-2009-a320-p0-root-931` | 320/p0 | corrected | penalty；主体=未标明；动作=为他人提供伪造、变造的护照、签证等出入境证件，或者出售护照、签证等出入境证件；时间=五年以下 |
| 32 | `criminal-law-2009-a320-p0-root-932` | 320/p0 | corrected | penalty；主体=未标明；动作=为他人提供伪造、变造的护照、签证等出入境证件，或者出售护照、签证等出入境证件，情节严重；时间=五年以上；继承=criminal-law-2009-a320-p0-root-931 |
| 33 | `criminal-law-2009-a321-p0-root-933` | 321/p0 | corrected | penalty；主体=未标明；动作=运送他人偷越国（边）境；时间=五年以下 |
| 34 | `criminal-law-2009-a321-p0-root-934` | 321/p0 | corrected | penalty；主体=未标明；动作=运送他人偷越国（边）境，且实施第321条列举情形之一；时间=五年以上十年以下；继承=criminal-law-2009-a321-p0-root-933 |
| 35 | `criminal-law-2009-a321-p1-一-935` | 321/p1/一 | rejected | rejected；第321条加重情节枚举；并入934 |
| 36 | `criminal-law-2009-a321-p2-二-936` | 321/p2/二 | rejected | rejected；第321条加重情节枚举；并入934 |
| 37 | `criminal-law-2009-a321-p3-三-937` | 321/p3/三 | rejected | rejected；第321条加重情节枚举；并入934 |
| 38 | `criminal-law-2009-a321-p4-四-938` | 321/p4/四 | rejected | rejected；第321条加重情节枚举；并入934 |
| 39 | `criminal-law-2009-a321-p5-root-939` | 321/p5 | corrected | penalty；主体=未标明；动作=在运送他人偷越国（边）境中造成被运送人重伤、死亡，或者以暴力、威胁方法抗拒检查；时间=七年以上；继承=criminal-law-2009-a321-p0-root-933 |
| 40 | `criminal-law-2009-a321-p6-root-940` | 321/p6 | corrected | procedure；主体=未标明；动作=犯前两款罪，对被运送人有杀害、伤害、强奸、拐卖等犯罪行为，或者对检查人员有杀害、伤害等犯罪行为；时间=无；继承=criminal-law-2009-a321-p0-root-933、criminal-law-2009-a321-p0-root-934、criminal-law-2009-a321-p5-root-939 |
| 41 | `criminal-law-2009-a322-p0-root-941` | 322/p0 | corrected | penalty；主体=未标明；动作=违反国（边）境管理法规，偷越国（边）境，情节严重；时间=一年以下 |
| 42 | `criminal-law-2009-a323-p0-root-942` | 323/p0 | corrected | penalty；主体=未标明；动作=故意破坏国家边境的界碑、界桩或者永久性测量标志；时间=三年以下 |
| 43 | `criminal-law-2009-a324-p0-root-943` | 324/p0 | corrected | penalty；主体=未标明；动作=故意损毁国家保护的珍贵文物或者被确定为全国重点文物保护单位、省级文物保护单位的文物；时间=三年以下 |
| 44 | `criminal-law-2009-a324-p0-root-944` | 324/p0 | corrected | penalty；主体=未标明；动作=故意损毁国家保护的珍贵文物或者被确定为全国重点文物保护单位、省级文物保护单位的文物，情节严重；时间=三年以上十年以下；继承=criminal-law-2009-a324-p0-root-943 |
| 45 | `criminal-law-2009-a324-p1-root-945` | 324/p1 | corrected | penalty；主体=未标明；动作=故意损毁国家保护的名胜古迹，情节严重；时间=五年以下 |
| 46 | `criminal-law-2009-a324-p2-root-946` | 324/p2 | corrected | penalty；主体=未标明；动作=过失损毁国家保护的珍贵文物或者被确定为全国重点文物保护单位、省级文物保护单位的文物，造成严重后果；时间=三年以下 |
| 47 | `criminal-law-2009-a325-p0-root-947` | 325/p0 | corrected | penalty；主体=未标明；动作=违反文物保护法规，将收藏的国家禁止出口的珍贵文物私自出售或者私自赠送给外国人；时间=五年以下 |
| 48 | `criminal-law-2009-a325-p0-root-948` | 325/p0 | rejected | rejected；“可以并处罚金”被误抽为许可规范；系刑罚裁量表述，不是行为许可；并入947 |
| 49 | `criminal-law-2009-a325-p1-root-949` | 325/p1 | corrected | procedure；主体=单位；动作=单位犯前款罪；时间=无；继承=criminal-law-2009-a325-p0-root-947 |
| 50 | `criminal-law-2009-a326-p0-root-950` | 326/p0 | corrected | penalty；主体=未标明；动作=以牟利为目的，倒卖国家禁止经营的文物，情节严重；时间=五年以下 |
| 51 | `criminal-law-2009-a326-p0-root-951` | 326/p0 | corrected | penalty；主体=未标明；动作=以牟利为目的，倒卖国家禁止经营的文物，情节特别严重；时间=五年以上十年以下；继承=criminal-law-2009-a326-p0-root-950 |
| 52 | `criminal-law-2009-a326-p1-root-952` | 326/p1 | corrected | procedure；主体=单位；动作=单位犯前款罪；时间=无；继承=criminal-law-2009-a326-p0-root-950、criminal-law-2009-a326-p0-root-951 |
| 53 | `criminal-law-2009-a327-p0-root-953` | 327/p0 | corrected | penalty；主体=国有博物馆、图书馆等单位；动作=违反文物保护法规，将国家保护的文物藏品出售或者私自送给非国有单位或者个人；时间=三年以下 |
| 54 | `criminal-law-2009-a328-p0-root-954` | 328/p0 | corrected | penalty；主体=未标明；动作=盗掘具有历史、艺术、科学价值的古文化遗址、古墓葬；时间=三年以上十年以下 |
| 55 | `criminal-law-2009-a328-p0-root-955` | 328/p0 | corrected | penalty；主体=未标明；动作=盗掘具有历史、艺术、科学价值的古文化遗址、古墓葬，情节较轻；时间=三年以下；继承=criminal-law-2009-a328-p0-root-954 |
| 56 | `criminal-law-2009-a328-p0-root-956` | 328/p0 | corrected | penalty；主体=未标明；动作=盗掘具有历史、艺术、科学价值的古文化遗址、古墓葬，且实施第328条列举情形之一；时间=十年以上、无期或者死刑；继承=criminal-law-2009-a328-p0-root-954 |
| 57 | `criminal-law-2009-a328-p1-一-957` | 328/p1/一 | rejected | rejected；第328条加重情节枚举；并入956 |
| 58 | `criminal-law-2009-a328-p2-二-958` | 328/p2/二 | rejected | rejected；第328条加重情节枚举；并入956 |
| 59 | `criminal-law-2009-a328-p3-三-959` | 328/p3/三 | rejected | rejected；第328条加重情节枚举；并入956 |
| 60 | `criminal-law-2009-a328-p4-四-960` | 328/p4/四 | rejected | rejected；第328条加重情节枚举；并入956 |
| 61 | `criminal-law-2009-a328-p5-root-961` | 328/p5 | corrected | procedure；主体=未标明；动作=盗掘国家保护的具有科学价值的古人类化石和古脊椎动物化石；时间=无；继承=criminal-law-2009-a328-p0-root-954、criminal-law-2009-a328-p0-root-955、criminal-law-2009-a328-p0-root-956 |
| 62 | `criminal-law-2009-a329-p0-root-962` | 329/p0 | corrected | penalty；主体=未标明；动作=抢夺、窃取国家所有的档案；时间=五年以下 |
| 63 | `criminal-law-2009-a329-p1-root-963` | 329/p1 | corrected | penalty；主体=未标明；动作=违反档案法的规定，擅自出卖、转让国家所有的档案，情节严重；时间=三年以下 |
| 64 | `criminal-law-2009-a329-p2-root-964` | 329/p2 | corrected | procedure；主体=未标明；动作=实施第329条前两款行为，同时又构成本法规定的其他犯罪；时间=无；继承=criminal-law-2009-a329-p0-root-962、criminal-law-2009-a329-p1-root-963 |
| 65 | `criminal-law-2009-a330-p0-root-965` | 330/p0 | corrected | penalty；主体=未标明；动作=违反传染病防治法的规定，实施第330条列举情形之一，引起甲类传染病传播或者有传播严重危险；时间=三年以下 |
| 66 | `criminal-law-2009-a330-p0-root-966` | 330/p0 | corrected | penalty；主体=未标明；动作=违反传染病防治法的规定，实施第330条列举情形之一，引起甲类传染病传播或者有传播严重危险，后果特别严重；时间=三年以上七年以下；继承=criminal-law-2009-a330-p0-root-965 |
| 67 | `criminal-law-2009-a330-p1-一-967` | 330/p1/一 | rejected | rejected；第330条传染病防治情形枚举；并入965、966 |
| 68 | `criminal-law-2009-a330-p2-二-968` | 330/p2/二 | rejected | rejected；第330条传染病防治情形枚举；并入965、966 |
| 69 | `criminal-law-2009-a330-p3-三-969` | 330/p3/三 | rejected | rejected；第330条传染病防治情形枚举；并入965、966 |
| 70 | `criminal-law-2009-a330-p4-四-970` | 330/p4/四 | rejected | rejected；第330条传染病防治情形枚举；并入965、966 |
| 71 | `criminal-law-2009-a330-p5-root-971` | 330/p5 | corrected | procedure；主体=单位；动作=单位犯前款罪；时间=无；继承=criminal-law-2009-a330-p0-root-965、criminal-law-2009-a330-p0-root-966 |
| 72 | `criminal-law-2009-a330-p6-root-972` | 330/p6 | corrected | definition；主体=未标明；动作=甲类传染病的范围，依照《中华人民共和国传染病防治法》和国务院有关规定确定；时间=无 |
| 73 | `criminal-law-2009-a331-p0-root-973` | 331/p0 | corrected | penalty；主体=从事实验、保藏、携带、运输传染病菌种、毒种的人员；动作=从事实验、保藏、携带、运输传染病菌种、毒种的人员，违反国务院卫生行政部门的有关规定，造成传染病菌种、毒种扩散，后果严重；时间=三年以下 |
| 74 | `criminal-law-2009-a331-p0-root-974` | 331/p0 | corrected | penalty；主体=从事实验、保藏、携带、运输传染病菌种、毒种的人员；动作=从事实验、保藏、携带、运输传染病菌种、毒种的人员，违反国务院卫生行政部门的有关规定，造成传染病菌种、毒种扩散，后果特别严重；时间=三年以上七年以下；继承=criminal-law-2009-a331-p0-root-973 |
| 75 | `criminal-law-2009-a332-p0-root-975` | 332/p0 | corrected | penalty；主体=未标明；动作=违反国境卫生检疫规定，引起检疫传染病传播或者有传播严重危险；时间=三年以下 |
| 76 | `criminal-law-2009-a332-p1-root-976` | 332/p1 | corrected | procedure；主体=单位；动作=单位犯前款罪；时间=无；继承=criminal-law-2009-a332-p0-root-975 |
| 77 | `criminal-law-2009-a333-p0-root-977` | 333/p0 | corrected | penalty；主体=未标明；动作=非法组织他人出卖血液；时间=五年以下 |
| 78 | `criminal-law-2009-a333-p0-root-978` | 333/p0 | corrected | penalty；主体=未标明；动作=以暴力、威胁方法强迫他人出卖血液；时间=五年以上十年以下 |
| 79 | `criminal-law-2009-a333-p1-root-979` | 333/p1 | corrected | procedure；主体=未标明；动作=实施第333条前款行为，对他人造成伤害；时间=无；继承=criminal-law-2009-a333-p0-root-977、criminal-law-2009-a333-p0-root-978 |
| 80 | `criminal-law-2009-a334-p0-root-980` | 334/p0 | corrected | penalty；主体=未标明；动作=非法采集、供应血液或者制作、供应血液制品，不符合国家规定的标准，足以危害人体健康；时间=五年以下 |
| 81 | `criminal-law-2009-a334-p0-root-981` | 334/p0 | corrected | penalty；主体=未标明；动作=非法采集、供应血液或者制作、供应血液制品，不符合国家规定的标准，对人体健康造成严重危害；时间=五年以上十年以下；继承=criminal-law-2009-a334-p0-root-980 |
| 82 | `criminal-law-2009-a334-p0-root-982` | 334/p0 | corrected | penalty；主体=未标明；动作=非法采集、供应血液或者制作、供应血液制品，不符合国家规定的标准，造成特别严重后果；时间=十年以上或者无期；继承=criminal-law-2009-a334-p0-root-981 |
| 83 | `criminal-law-2009-a334-p1-root-983` | 334/p1 | corrected | penalty；主体=经国家主管部门批准采集、供应血液或者制作、供应血液制品的部门；动作=经批准采集、供应血液或者制作、供应血液制品的部门，不依照规定进行检测或者违背其他操作规定，造成危害他人身体健康后果；时间=五年以下 |
| 84 | `criminal-law-2009-a335-p0-root-984` | 335/p0 | corrected | penalty；主体=医务人员；动作=医务人员由于严重不负责任，造成就诊人死亡或者严重损害就诊人身体健康；时间=三年以下 |
| 85 | `criminal-law-2009-a336-p0-root-985` | 336/p0 | corrected | penalty；主体=未取得医生执业资格的人；动作=未取得医生执业资格的人非法行医，情节严重；时间=三年以下 |
| 86 | `criminal-law-2009-a336-p0-root-986` | 336/p0 | corrected | penalty；主体=未取得医生执业资格的人；动作=未取得医生执业资格的人非法行医，严重损害就诊人身体健康；时间=三年以上十年以下；继承=criminal-law-2009-a336-p0-root-985 |
| 87 | `criminal-law-2009-a336-p0-root-987` | 336/p0 | corrected | penalty；主体=未取得医生执业资格的人；动作=未取得医生执业资格的人非法行医，造成就诊人死亡；时间=十年以上；继承=criminal-law-2009-a336-p0-root-986 |
| 88 | `criminal-law-2009-a336-p1-root-988` | 336/p1 | corrected | penalty；主体=未取得医生执业资格的人；动作=未取得医生执业资格的人擅自为他人进行节育复通手术、假节育手术、终止妊娠手术或者摘取宫内节育器，情节严重；时间=三年以下 |
| 89 | `criminal-law-2009-a336-p1-root-989` | 336/p1 | corrected | penalty；主体=未取得医生执业资格的人；动作=未取得医生执业资格的人擅自为他人进行节育复通手术、假节育手术、终止妊娠手术或者摘取宫内节育器，严重损害就诊人身体健康；时间=三年以上十年以下；继承=criminal-law-2009-a336-p1-root-988 |
| 90 | `criminal-law-2009-a336-p1-root-990` | 336/p1 | corrected | penalty；主体=未取得医生执业资格的人；动作=未取得医生执业资格的人擅自为他人进行节育复通手术、假节育手术、终止妊娠手术或者摘取宫内节育器，造成就诊人死亡；时间=十年以上；继承=criminal-law-2009-a336-p1-root-989 |
| 91 | `criminal-law-2009-a337-p0-root-991` | 337/p0 | corrected | penalty；主体=未标明；动作=违反进出境动植物检疫法的规定，逃避动植物检疫，引起重大动植物疫情；时间=三年以下 |
| 92 | `criminal-law-2009-a337-p1-root-992` | 337/p1 | corrected | procedure；主体=单位；动作=单位犯前款罪；时间=无；继承=criminal-law-2009-a337-p0-root-991 |
| 93 | `criminal-law-2009-a338-p0-root-993` | 338/p0 | corrected | penalty；主体=未标明；动作=违反国家规定，向土地、水体、大气排放、倾倒或者处置有放射性的废物、含传染病病原体的废物、有毒物质或者其他危险废物，造成重大环境污染事故，致使公私财产遭受重大损失或者人身伤亡；时间=三年以下 |
| 94 | `criminal-law-2009-a338-p0-root-994` | 338/p0 | corrected | penalty；主体=未标明；动作=违反国家规定，向土地、水体、大气排放、倾倒或者处置有放射性的废物、含传染病病原体的废物、有毒物质或者其他危险废物，造成重大环境污染事故，致使公私财产遭受重大损失或者人身伤亡，后果特别严重；时间=三年以上七年以下；继承=criminal-law-2009-a338-p0-root-993 |
| 95 | `criminal-law-2009-a339-p0-root-995` | 339/p0 | corrected | penalty；主体=未标明；动作=违反国家规定，将境外的固体废物进境倾倒、堆放、处置；时间=五年以下 |
| 96 | `criminal-law-2009-a339-p0-root-996` | 339/p0 | corrected | penalty；主体=未标明；动作=违反国家规定，将境外的固体废物进境倾倒、堆放、处置，造成重大环境污染事故，致使公私财产遭受重大损失或者严重危害人体健康；时间=五年以上十年以下；继承=criminal-law-2009-a339-p0-root-995 |
| 97 | `criminal-law-2009-a339-p0-root-997` | 339/p0 | corrected | penalty；主体=未标明；动作=违反国家规定，将境外的固体废物进境倾倒、堆放、处置，造成重大环境污染事故，致使公私财产遭受重大损失或者严重危害人体健康，后果特别严重；时间=十年以上；继承=criminal-law-2009-a339-p0-root-996 |
| 98 | `criminal-law-2009-a339-p1-root-998` | 339/p1 | corrected | penalty；主体=未标明；动作=未经国务院有关主管部门许可，擅自进口固体废物用作原料，造成重大环境污染事故，致使公私财产遭受重大损失或者严重危害人体健康；时间=五年以下 |
| 99 | `criminal-law-2009-a339-p1-root-999` | 339/p1 | corrected | penalty；主体=未标明；动作=未经国务院有关主管部门许可，擅自进口固体废物用作原料，造成重大环境污染事故，致使公私财产遭受重大损失或者严重危害人体健康，后果特别严重；时间=五年以上十年以下；继承=criminal-law-2009-a339-p1-root-998 |
| 100 | `criminal-law-2009-a339-p2-root-1000` | 339/p2 | corrected | procedure；主体=未标明；动作=以原料利用为名，进口不能用作原料的固体废物；时间=无 |
