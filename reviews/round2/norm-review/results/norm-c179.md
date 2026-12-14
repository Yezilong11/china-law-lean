# norm-c179 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c179.jsonl` 全部 **100** 个实例，顺序与输入一致。前92条为《中华人民共和国环境保护税法》第29条附表二 rows 128—219；后8条为《中华人民共和国船舶吨税法》第1—5条。
- 原文依据：逐条读取 `data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json` 与 `data/normalized/external-audit-ff8080816f135f46016f1d0fc5761317.json`。程序校验确认 **100/100 原quote均为对应条文连续原文，且与 inventory span、quote_sha256一致**；无需改写引文。
- 库存依据：`data/semantic/inventory_v2.json` 当前 `schema_version=3`、规范总数 **26,878**；100/100 `norm_id` 唯一匹配。环保税文档现有219个规范、23个skipped fragments；吨税文档现有81个规范、16个skipped fragments，剩余碎片均为附件标记、表题、表头或节标题。
- 专家材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。两项major不直接涉及本片，但本片同样存在主体缺失、动作残片、整句自指条件、错误继承和表格错配。skipped-fragments明确环保税/吨税附表当量值、税率与表注属于应恢复规范，不能按普通附录丢弃。
- 版本边界：环保税 normalized 元数据为2025-10-28修正文本，吨税为2018-10-26修正文本；本复核只判断给定版本条文的抽取语义，不把结论外推为对其他版本条文的核验。
- 官方法源：国家法律法规数据库 [《中华人民共和国环境保护税法》](<https://flk.npc.gov.cn/detail?id=6bae366fd9f94fbf9450c48a68bfc68a>)、[《中华人民共和国船舶吨税法》](<https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d0fc5761317>)。
- 只写本报告及 `norm-c179.jsonl`，未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。

## 二、裁决与字段统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 99 | 99% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **97**、medium **3**、low **0**。99个corrected均给出完整模板与适用性；1个rejected为pH孤值行。

修正后模态分布：effect=94、duty=1、procedure=3、permission=1。

修正后阶段分布：general=94、execution=5。

| 字段/问题 | 修正实例数 | 说明 |
|---|---:|---|
| modality | 3 | 吨税第3条三款由other/procedure改为effect。 |
| actor_role | 4 | 吨税第1、3条两款、第4条第二款补应税船舶/其他应税船舶/应税船舶负责人。 |
| action_key | 99 | 92个表格实例去序号、孤值或错配并明确当量值关系；8个吨税实例去条号、释义尾巴和整句复述。 |
| stage | 3 | 吨税第4条两款及第5条由general改为execution。 |
| conditions | 97 | 91个保留表格行补介质/表节/适用前提；吨税第1、2、3条两款、第4条第二款、第5条重建或清除自指条件。 |
| exceptions | 2 | 大肠菌群数、余氯量行补“同排放口只征收一项”。 |
| time_scope | 0 | 本片实例无独立期限；不把文档元数据生效日写入各行。 |
| inherited_from | 92 | 91个保留表格行补第八条执行规则及必要表注；吨税第3条第三款改直接继承root-3。 |
| quote | 0 | 100/100原引文准确；pH重建行不能由单一连续span表达，corrected_quote保持null。 |
| table | 92 | 79个两列配对正确但缺section/语境；13个需结构性重建（pH 7个输入、第四节6个输入）。 |

## 三、关键法律裁决

1. **表格数据是规范，不是噪声。** 环保税附表二各行直接决定污染当量数，吨税附表决定税率；skipped-fragments报告亦明确当量值表应恢复。本片92个环保税表格实例全部逐一复核，仅拒绝1个无法独立成立的孤值。
2. **pH表必须按列重建。** normalized文本按“区间列→数值列”顺序展开，原抽取器把相邻行错配成两列。正确六行为：0－1/13－14=5吨污水；1－2/12－13=1吨污水；2－3/11－12=0.5吨污水；3－4/10－11=0.25吨污水；4－5/9－10=0.125吨污水；5－6=0.06吨污水。首个“1.”是行号，不是小数1.0。
3. **pH端点口径必须保留。** 表注明确pH值5－6指大于等于5、小于6；pH值9－10指大于9、小于等于10，其余类推。六个pH行均继承该口径，不能只保留区间数字。
4. **大肠菌群数与余氯量只征收一项。** 两行各自数值正确，但必须附加同排放口限制；否则会重复计算。root-83现有conditions错抄COD备注，本片只在exceptions中继承其note文本，不继承错误条件。
5. **第四节适用前提和门槛不能丢。** 该表仅适用于无法实际监测或物料衡算的禽畜养殖业、小型企业和第三产业等小型排污者；禽畜养殖场另受存栏规模大于50头牛、500头猪、5000羽鸡鸭等限制；医院另要求病床数大于20张。
6. **医院表有四行，不是三行。** 消毒=0.14床、消毒=2.8吨污水、不消毒=0.07床、不消毒=1.4吨污水。row-174把前两项中的后一项与后两项中的前一项拼在一起，row-175只有孤值；本次完整保留并要求工程侧拆为四行。
7. **吨税主体与模态归位。** 第1条义务主体为应税船舶；第3条为税率适用效果，优惠税率为两类择一对象，普通税率为其补集；第4条第二款许可主体为应税船舶负责人。税目税率执行、征收和计算公式属execution，税率种类与适用效果属general。

## 四、拆分、合并与拒绝

- **pH表：7个输入重建为6个法律行。** row-160吸收row-166的5吨污水；row-161、row-162、row-164、row-165分别恢复1吨、0.25吨、0.125吨、0.5吨污水；row-163的5－6/0.06吨配对原已正确。row-166作为孤值拒绝独立实例。
- **第四节：6个输入对应9个法律行。** row-171应拆“猪1头”和“鸡鸭等家禽30羽”；row-172应拆“小型企业1.8吨污水”和“饮食娱乐服务业0.5吨污水”；row-174应拆“医院消毒2.8吨污水”和“医院不消毒0.07床”。受本次严格100行输出限制，这三行在corrected_template中完整保留复合内容，并在evidence明确工程侧必须拆分；未擅自增加第101条。
- **不跨效果合并。** 第二类水污染物、pH/色度/大肠菌群数/余氯量、第四节小型排污者、大气污染物分属不同表节，模板id、conditions和section均保持区分。
- **拒绝仅1条。** row-166不是规范主体或独立参数，而是pH 0－1/13－14行的5吨污水值；已明确并入row-160。其余99条均有独立规范内容或表格适用价值。

## 五、需工程侧修复清单

1. **表格重建先于规范生成。** 按表头、列数和原始段顺序重建完整行；禁止把相邻两个数据行配成“污染物/数值”两列。pH表尤其要区分行号与小数。
2. **保存section与语义列名。** 环保税附表二至少保存“二、第二类水污染物”“三、pH值、色度、大肠菌群数、余氯量”“四、禽畜养殖业、小型企业和第三产业”“五、大气污染物”四个section；第四节列名应为类型/子类型/污染当量值/备注，不得退化为列1/列2/列3。
3. **表注进入适用性。** 第八条表执行规则、pH端点口径、同排放口只征收一项、第四节无法监测/物料衡算前提、存栏规模门槛、医院20床门槛应进入conditions/exceptions/inherited_from。
4. **动作键去序号和残片。** 表内“30.”“1.”等序号不是动作；吨税条号、“以下简称吨税”和整句公式也不应进入action_key。
5. **吨税条件不得跨款污染。** 第3条第三款“其他应税船舶”不得继承第2款优惠税率条件；应直接继承第1款税率设置主干，并用negative条件表达补集。
6. **输出schema边界。** 本次严格使用用户规定的9个字段，未新增corrected_table；所有table重建决定均在evidence和本报告中给出，应用结果时需同步重建table元数据。

## 六、与两份历史缺陷报告的交叉核对

- **major-defects**：无劳动法赔偿责任或立法法第111条直接实例；但吨税第3条第三款再次出现“条件错抄上一款、错误串联继承”，第1—5条出现主体未标明、条号动作和整句自指条件，按同一口径修正。
- **skipped-fragments**：直接涉及本片。报告统计环保税历史319个碎片中291个应恢复规范、2个定义，吨税历史55个碎片中33个应恢复规范、7个定义；当前v3已分别恢复为219/81个规范，剩余23/16个仅为结构噪声。本片不把已恢复的当量值行重新隔离，并重点落实报告要求的pH定义、表注限制和表格行重建。

## 七、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见 `reviews/round2/norm-review/results/norm-c179.jsonl`。下表覆盖全部100条，顺序与输入一致。

| # | norm_id | verdict | modality/actor/action/stage | confidence | 核心理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-128` | corrected | effect / 未标明 / 总磷的污染当量值为0.25千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第114段；inventory span 1020-1031 |
| 2 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-129` | corrected | effect / 未标明 / 单质磷（以P计）的污染当量值为0.05千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第116段；inventory span 1032-1049 |
| 3 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-130` | corrected | effect / 未标明 / 有机磷农药（以P计）的污染当量值为0.05千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第118段；inventory span 1050-1069 |
| 4 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-131` | corrected | effect / 未标明 / 乐果的污染当量值为0.05千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第120段；inventory span 1070-1081 |
| 5 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-132` | corrected | effect / 未标明 / 甲基对硫磷的污染当量值为0.05千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第122段；inventory span 1082-1096 |
| 6 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-133` | corrected | effect / 未标明 / 马拉硫磷的污染当量值为0.05千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第124段；inventory span 1097-1110 |
| 7 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-134` | corrected | effect / 未标明 / 对硫磷的污染当量值为0.05千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第126段；inventory span 1111-1123 |
| 8 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-135` | corrected | effect / 未标明 / 五氯酚及五氯酚钠（以五氯酚计）的污染当量值为0.25千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第128段；inventory span 1124-1148 |
| 9 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-136` | corrected | effect / 未标明 / 三氯甲烷的污染当量值为0.04千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第130段；inventory span 1149-1162 |
| 10 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-137` | corrected | effect / 未标明 / 可吸附有机卤化物（AOX）（以Cl计）的污染当量值为0.25千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第132段；inventory span 1163-1191 |
| 11 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-138` | corrected | effect / 未标明 / 四氯化碳的污染当量值为0.04千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第134段；inventory span 1192-1205 |
| 12 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-139` | corrected | effect / 未标明 / 三氯乙烯的污染当量值为0.04千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第136段；inventory span 1206-1219 |
| 13 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-140` | corrected | effect / 未标明 / 四氯乙烯的污染当量值为0.04千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第138段；inventory span 1220-1233 |
| 14 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-141` | corrected | effect / 未标明 / 苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第140段；inventory span 1234-1244 |
| 15 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-142` | corrected | effect / 未标明 / 甲苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第142段；inventory span 1245-1256 |
| 16 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-143` | corrected | effect / 未标明 / 乙苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第144段；inventory span 1257-1268 |
| 17 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-144` | corrected | effect / 未标明 / 邻－二甲苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第146段；inventory span 1269-1283 |
| 18 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-145` | corrected | effect / 未标明 / 对－二甲苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第148段；inventory span 1284-1298 |
| 19 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-146` | corrected | effect / 未标明 / 间－二甲苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第150段；inventory span 1299-1313 |
| 20 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-147` | corrected | effect / 未标明 / 氯苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第152段；inventory span 1314-1325 |
| 21 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-148` | corrected | effect / 未标明 / 邻二氯苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第154段；inventory span 1326-1339 |
| 22 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-149` | corrected | effect / 未标明 / 对二氯苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第156段；inventory span 1340-1353 |
| 23 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-150` | corrected | effect / 未标明 / 对硝基氯苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第158段；inventory span 1354-1368 |
| 24 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-151` | corrected | effect / 未标明 / 2，4－二硝基氯苯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第160段；inventory span 1369-1388 |
| 25 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-152` | corrected | effect / 未标明 / 苯酚的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第162段；inventory span 1389-1400 |
| 26 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-153` | corrected | effect / 未标明 / 间－甲酚的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第164段；inventory span 1401-1414 |
| 27 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-154` | corrected | effect / 未标明 / 2，4－二氯酚的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第166段；inventory span 1415-1432 |
| 28 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-155` | corrected | effect / 未标明 / 2，4，6－三氯酚的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第168段；inventory span 1433-1452 |
| 29 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-156` | corrected | effect / 未标明 / 邻苯二甲酸二丁酯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第170段；inventory span 1453-1470 |
| 30 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-157` | corrected | effect / 未标明 / 邻苯二甲酸二辛酯的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第172段；inventory span 1471-1488 |
| 31 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-158` | corrected | effect / 未标明 / 丙烯腈的污染当量值为0.125千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第174段；inventory span 1489-1502 |
| 32 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-159` | corrected | effect / 未标明 / 总硒的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第176段；inventory span 1503-1514 |
| 33 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-160` | corrected | effect / 未标明 / pH值0－1或者13－14的污染当量值为5吨污水 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第182段；inventory span 1560-1579 |
| 34 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-161` | corrected | effect / 未标明 / pH值1－2或者12－13的污染当量值为1吨污水 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第184段；inventory span 1580-1605 |
| 35 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-162` | corrected | effect / 未标明 / pH值3－4或者10－11的污染当量值为0.25吨污水 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第186段；inventory span 1606-1630 |
| 36 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-163` | corrected | effect / 未标明 / pH值5－6的污染当量值为0.06吨污水 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第188段；inventory span 1631-1645 |
| 37 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-164` | corrected | effect / 未标明 / pH值4－5或者9－10的污染当量值为0.125吨污水 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第190段；inventory span 1646-1663 |
| 38 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-165` | corrected | effect / 未标明 / pH值2－3或者11－12的污染当量值为0.5吨污水 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第192段；inventory span 1664-1676 |
| 39 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-166` | rejected | 拒绝独立实例；5吨污水并入row-160 | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第194段；inventory span 1677-1681 |
| 40 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-167` | corrected | effect / 未标明 / 色度的污染当量值为5吨水·倍 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第197段；inventory span 1725-1735 |
| 41 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-168` | corrected | effect / 未标明 / 大肠菌群数（超标）的污染当量值为3.3吨污水 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第199段；inventory span 1736-1755 |
| 42 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-169` | corrected | effect / 未标明 / 余氯量（用氯消毒的医院废水）的污染当量值为3.3吨污水 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第202段；inventory span 1772-1796 |
| 43 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-170` | corrected | effect / 未标明 / 禽畜养殖场牛的污染当量值为0.1头 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第209段；inventory span 1897-1912 |
| 44 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-171` | corrected | effect / 未标明 / 禽畜养殖场猪的污染当量值为1头；鸡、鸭等家禽的污染当量值为30羽 / general | medium | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第214段；inventory span 1954-1969 |
| 45 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-172` | corrected | effect / 未标明 / 小型企业的污染当量值为1.8吨污水；饮食娱乐服务业的污染当量值为0.5吨污水 / general | medium | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第218段；inventory span 1977-2002 |
| 46 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-173` | corrected | effect / 未标明 / 医院消毒的污染当量值为0.14床 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第221段；inventory span 2003-2017 |
| 47 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-174` | corrected | effect / 未标明 / 医院消毒的污染当量值为2.8吨污水；医院不消毒的污染当量值为0.07床 / general | medium | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第225段；inventory span 2042-2060 |
| 48 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-175` | corrected | effect / 未标明 / 医院不消毒的污染当量值为1.4吨污水 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第228段；inventory span 2061-2068 |
| 49 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-176` | corrected | effect / 未标明 / 二氧化硫的污染当量值为0.95千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第232段；inventory span 2098-2110 |
| 50 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-177` | corrected | effect / 未标明 / 氮氧化物的污染当量值为0.95千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第234段；inventory span 2111-2123 |
| 51 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-178` | corrected | effect / 未标明 / 一氧化碳的污染当量值为16.7千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第236段；inventory span 2124-2136 |
| 52 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-179` | corrected | effect / 未标明 / 氯气的污染当量值为0.34千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第238段；inventory span 2137-2147 |
| 53 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-180` | corrected | effect / 未标明 / 氯化氢的污染当量值为10.75千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第240段；inventory span 2148-2160 |
| 54 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-181` | corrected | effect / 未标明 / 氟化物的污染当量值为0.87千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第242段；inventory span 2161-2172 |
| 55 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-182` | corrected | effect / 未标明 / 氰化氢的污染当量值为0.005千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第244段；inventory span 2173-2185 |
| 56 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-183` | corrected | effect / 未标明 / 硫酸雾的污染当量值为0.6千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第246段；inventory span 2186-2196 |
| 57 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-184` | corrected | effect / 未标明 / 铬酸雾的污染当量值为0.0007千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第248段；inventory span 2197-2210 |
| 58 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-185` | corrected | effect / 未标明 / 汞及其化合物的污染当量值为0.0001千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第250段；inventory span 2211-2228 |
| 59 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-186` | corrected | effect / 未标明 / 一般性粉尘的污染当量值为4千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第252段；inventory span 2229-2239 |
| 60 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-187` | corrected | effect / 未标明 / 石棉尘的污染当量值为0.53千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第254段；inventory span 2240-2252 |
| 61 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-188` | corrected | effect / 未标明 / 玻璃棉尘的污染当量值为2.13千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第256段；inventory span 2253-2266 |
| 62 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-189` | corrected | effect / 未标明 / 碳黑尘的污染当量值为0.59千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第258段；inventory span 2267-2279 |
| 63 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-190` | corrected | effect / 未标明 / 铅及其化合物的污染当量值为0.02千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第260段；inventory span 2280-2295 |
| 64 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-191` | corrected | effect / 未标明 / 镉及其化合物的污染当量值为0.03千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第262段；inventory span 2296-2311 |
| 65 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-192` | corrected | effect / 未标明 / 铍及其化合物的污染当量值为0.0004千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第264段；inventory span 2312-2329 |
| 66 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-193` | corrected | effect / 未标明 / 镍及其化合物的污染当量值为0.13千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第266段；inventory span 2330-2345 |
| 67 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-194` | corrected | effect / 未标明 / 锡及其化合物的污染当量值为0.27千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第268段；inventory span 2346-2361 |
| 68 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-195` | corrected | effect / 未标明 / 烟尘的污染当量值为2.18千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第270段；inventory span 2362-2373 |
| 69 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-196` | corrected | effect / 未标明 / 苯的污染当量值为0.05千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第272段；inventory span 2374-2384 |
| 70 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-197` | corrected | effect / 未标明 / 甲苯的污染当量值为0.18千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第274段；inventory span 2385-2396 |
| 71 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-198` | corrected | effect / 未标明 / 二甲苯的污染当量值为0.27千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第276段；inventory span 2397-2409 |
| 72 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-199` | corrected | effect / 未标明 / 苯并（a）芘的污染当量值为0.000002千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第278段；inventory span 2410-2429 |
| 73 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-200` | corrected | effect / 未标明 / 甲醛的污染当量值为0.09千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第280段；inventory span 2430-2441 |
| 74 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-201` | corrected | effect / 未标明 / 乙醛的污染当量值为0.45千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第282段；inventory span 2442-2453 |
| 75 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-202` | corrected | effect / 未标明 / 丙烯醛的污染当量值为0.06千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第284段；inventory span 2454-2466 |
| 76 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-203` | corrected | effect / 未标明 / 甲醇的污染当量值为0.67千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第286段；inventory span 2467-2478 |
| 77 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-204` | corrected | effect / 未标明 / 酚类的污染当量值为0.35千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第288段；inventory span 2479-2490 |
| 78 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-205` | corrected | effect / 未标明 / 沥青烟的污染当量值为0.19千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第290段；inventory span 2491-2503 |
| 79 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-206` | corrected | effect / 未标明 / 苯胺类的污染当量值为0.21千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第292段；inventory span 2504-2516 |
| 80 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-207` | corrected | effect / 未标明 / 氯苯类的污染当量值为0.72千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第294段；inventory span 2517-2529 |
| 81 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-208` | corrected | effect / 未标明 / 硝基苯的污染当量值为0.17千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第296段；inventory span 2530-2542 |
| 82 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-209` | corrected | effect / 未标明 / 丙烯腈的污染当量值为0.22千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第298段；inventory span 2543-2555 |
| 83 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-210` | corrected | effect / 未标明 / 氯乙烯的污染当量值为0.55千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第300段；inventory span 2556-2568 |
| 84 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-211` | corrected | effect / 未标明 / 光气的污染当量值为0.04千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第302段；inventory span 2569-2580 |
| 85 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-212` | corrected | effect / 未标明 / 硫化氢的污染当量值为0.29千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第304段；inventory span 2581-2593 |
| 86 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-213` | corrected | effect / 未标明 / 氨的污染当量值为9.09千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第306段；inventory span 2594-2604 |
| 87 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-214` | corrected | effect / 未标明 / 三甲胺的污染当量值为0.32千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第308段；inventory span 2605-2617 |
| 88 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-215` | corrected | effect / 未标明 / 甲硫醇的污染当量值为0.04千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第310段；inventory span 2618-2630 |
| 89 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-216` | corrected | effect / 未标明 / 甲硫醚的污染当量值为0.28千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第312段；inventory span 2631-2643 |
| 90 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-217` | corrected | effect / 未标明 / 二甲二硫的污染当量值为0.28千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第314段；inventory span 2644-2657 |
| 91 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-218` | corrected | effect / 未标明 / 苯乙烯的污染当量值为25千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第316段；inventory span 2658-2667 |
| 92 | `external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a29-row-219` | corrected | effect / 未标明 / 二硫化碳的污染当量值为20千克 / general | high | data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json 第29条第318段；inventory span 2668-2678 |
| 93 | `external-audit-ff8080816f135f46016f1d0fc5761317-a1-p0-root-1` | corrected | duty / 应税船舶 / 依照本法缴纳船舶吨税 / execution | high | data/normalized/external-audit-ff8080816f135f46016f1d0fc5761317.json 第1条；inventory span 0-56 |
| 94 | `external-audit-ff8080816f135f46016f1d0fc5761317-a2-p0-root-2` | corrected | procedure / 未标明 / 依照《吨税税目税率表》执行吨税税目、税率 / execution | high | data/normalized/external-audit-ff8080816f135f46016f1d0fc5761317.json 第2条；inventory span 0-31 |
| 95 | `external-audit-ff8080816f135f46016f1d0fc5761317-a3-p0-root-3` | corrected | effect / 未标明 / 设置优惠税率和普通税率 / general | high | data/normalized/external-audit-ff8080816f135f46016f1d0fc5761317.json 第3条；inventory span 0-18 |
| 96 | `external-audit-ff8080816f135f46016f1d0fc5761317-a3-p1-root-4` | corrected | effect / 应税船舶 / 适用优惠税率 / general | high | data/normalized/external-audit-ff8080816f135f46016f1d0fc5761317.json 第3条第2款；inventory span 19-87 |
| 97 | `external-audit-ff8080816f135f46016f1d0fc5761317-a3-p2-root-5` | corrected | effect / 其他应税船舶 / 适用普通税率 / general | high | data/normalized/external-audit-ff8080816f135f46016f1d0fc5761317.json 第3条第3款；inventory span 88-102 |
| 98 | `external-audit-ff8080816f135f46016f1d0fc5761317-a4-p0-root-6` | corrected | procedure / 未标明 / 按照船舶净吨位和吨税执照期限征收吨税 / execution | high | data/normalized/external-audit-ff8080816f135f46016f1d0fc5761317.json 第4条；inventory span 0-23 |
| 99 | `external-audit-ff8080816f135f46016f1d0fc5761317-a4-p1-root-7` | corrected | permission / 应税船舶负责人 / 按照《吨税税目税率表》选择申领一种期限的吨税执照 / execution | high | data/normalized/external-audit-ff8080816f135f46016f1d0fc5761317.json 第4条第2款；inventory span 24-67 |
| 100 | `external-audit-ff8080816f135f46016f1d0fc5761317-a5-p0-root-8` | corrected | procedure / 未标明 / 按照船舶净吨位乘以适用税率计算吨税应纳税额 / execution | high | data/normalized/external-audit-ff8080816f135f46016f1d0fc5761317.json 第5条；inventory span 0-27 |

## 八、校验与限制

- JSONL共100行，norm_id与输入100/100一一对应、顺序一致且唯一；99个corrected_template.id唯一。
- 每行均含规定字段；corrected_template与corrected_applicability的actor_role、stage、priority一致；所有非空继承目标均存在于inventory且无自引用。
- 原quote 100/100通过span和quote_sha256校验；corrected_quote全部为null，因为本片无需改写连续原文，pH逻辑行只能由跨段单元格重建。
- 本轮只复核分配的100个实例，不对其他条文或全库同类缺陷发生率作推断。
