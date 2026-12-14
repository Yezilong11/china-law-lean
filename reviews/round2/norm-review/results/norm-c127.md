# norm-c127 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c127.jsonl](<reviews/round2/norm-review/slices-compact/norm-c127.jsonl>) 全部 **100** 个实例，均为《中华人民共和国刑法》（`criminal-law-2020`，2020年修正，2021年3月1日施行），覆盖第三百四十三条至第三百七十条（含第三百四十四条之一、第三百五十五条之一）。
- 原文依据：[criminal-law-2020.json](<data/normalized/criminal-law-2020.json#L5342-L5756>)。100/100 `norm_id` 唯一且存在于 [inventory_v2.json](<data/semantic/inventory_v2.json>)；切片字段与 inventory 的 template、applicability、inherited_from、table 一致；100/100 quote 与对应条文连续子串及 inventory span 逐字一致。全部 `region=main`、`table={}`，无 `corrected_quote` 非空行。
- 已交叉读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)/[major-defects.json](<reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词/整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。专家碎片报告中的刑法27个附件碎片属于第四百五十二条，不在本片；当前 inventory 的 `criminal-law-2020.skipped_fragments=[]`。
- 官方法源：[国家法律法规数据库《中华人民共和国刑法》](<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92>)，URL 取自 normalized 元数据；本复核以仓内2020年文本为准，未访问外网。
- 本轮只写本报告及同名 JSONL，未修改 inventory、黄金集、normalized、源码或 Lean 文件。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 100 | 100% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 91**，**medium 9**，**low 0**。medium 仅用于单位双罚的一行复合建模，以及第347、357条数量计算、第367条两项定义排除的 schema 口径；法律内容均可由条文确定。

| 修正后 modality | 数量 |
|---|---:|
| penalty | 86 |
| procedure | 8 |
| definition | 6 |

| 修正后 stage | 数量 |
|---|---:|
| general | 99 |
| investigation | 1 |

| 字段 | 修正实例数 |
|---|---:|
| modality | 88 |
| actor_role | 50 |
| action_key | 98 |
| consequence | 96 |
| stage | 33 |
| conditions | 100 |
| exceptions | 0 |
| time_scope | 67 |
| inherited_from | 51 |
| priority | 2 |

本片没有 `confirmed_correct`：100个保留实例至少在模态、主体、动作、阶段、条件、期间或继承之一存在实质问题。没有 `rejected`：100条均为不同 span 上的独立犯罪、刑档、列举情形、转致、计算或定义规则，未发现同 span 同规范重复。没有 `needs_legal_review`：实体法问题可依现行条文确定。

## 三、判定口径与主要修复

1. **模态刑法化**：直接配置有期徒刑、拘役、管制、罚金、死刑、无期徒刑或从重处罚的规范改为 `penalty`；“依照……定罪/处罚”、共犯论处、数罪并罚保留 `procedure`；第三百五十一条强制铲除沿用 `procedure`；第三百五十七条及第三百四十七条数量计算、第三百六十七条定义排除采用 `definition`。
2. **主体从对象回归行为人**：清除“国家”“组织”“人员”“公安机关”等被权属对象、行为名词或前置处理机关劫持的 actor。条文明确身份的，保留毒品集团首要分子、特定药品从业人员、缉毒人员或国家机关工作人员、单位主要负责人等；未明示的保留“未标明”。
3. **动作与后果分离**：删除条号、项号和法定刑拼接；`action_key` 保留完整犯罪行为或法律效果，`action_text` 保留原引文，法定刑、罚金、没收财产、从重、共犯及转致结果进入 `consequence`。
4. **条件与继承**：基本犯、主观目的、明知、数量阈值、危害结果、加重情节进入 conditions；替代行为以“或者”保留。加重档直接继承基本犯，平级列举项直接继承总起，不串联前一项；不同款、不同罪清除错误继承。第三百四十六条、第三百六十六条等跨条引用建立完整引用图谱。
5. **阶段**：分则犯罪构成与刑罚配置统一为 `general`；仅第三百六十二条因条文明定“在公安机关查处卖淫、嫖娼活动时”采用 `investigation`。原 `execution`/`investigation` 关键词误判均纠正。
6. **时间范围**：`time_scope` 只记录有期徒刑幅度，使用“三年以下”“三年以上七年以下”“七年以上”等完整开闭边界；无期徒刑、死刑、财产刑及参照处罚结果完整保留在 `consequence`，不虚构成数字期限。
7. **引文与表格**：100/100原引文准确，所有 `corrected_quote=null`；全部 `table={}` 正确，不涉及 skipped-fragments 的表格/附件恢复。

## 四、拆分、合并与拒绝决定

- **保留拆分**：第三百四十三条两款、第三百四十五条四款、第三百四十七条十一款、第三百五十一条同款两句与三项列举、第三百五十三条三款、第三百五十五条之一两款、第三百五十八条四款、第三百六十四条四款、第三百六十七条三款、第三百六十九条三款均保持“基本犯—加重档—列举/转致/从宽”结构。不同 span 或不同规范内容不合并。
- **无拒绝项**：100个 norm_id 对应不同 span 或不同规范内容；未发现同 span、同主体、同动作、同条件的重复对。所有列举项、定义项和转致规则均有独立或关联规范价值。
- **复合单位责任暂合并**：1298、1309、1323、1340、1371 同时规定单位罚金与责任人员处罚。受一行一实例限制，以 `actor_role=单位` 与完整 `consequence` 保留双罚，confidence=medium；工程落地应拆为“单位”和“直接负责的主管人员/其他直接责任人员”两例，并保持同一触发条件。
- **跨条引用不合并**：第三百四十六条引用第338—345条，第三百六十一条转致第358、359条，第三百六十六条引用第363—365条；以 `corrected_inherited_from` 建立图谱，不把被引规范并为本条。
- **范围外不补条**：第三百七十条后段加重、过失与单位条款，以及第四百五十二条附件，均不在本片100条分配范围内；本报告不新增 norm_id。

## 五、需工程修复清单

1. 刑罚模态识别：`处…有期徒刑/拘役/管制/罚金/死刑/无期徒刑` 应优先映射 `penalty`；`从重处罚` 亦为刑罚效果；`可以免除处罚` 不得判为行为 permission。
2. 主体解析：阻止“国家、组织、人员、公安机关”等在没有谓语主体资格时成为 actor；对“单位犯……对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员……”保留复合后果。
3. 动作/后果分离：直接刑罚的 `action_key` 只保留犯罪行为或从宽行为，法定刑写入 `consequence`；`action_text` 保留完整引文。
4. 条件继承：加重档必须继承基本犯；平级列举项直接继承总起；数罪并罚、共犯、单位责任保留真实引用范围；不同款、不同罪不得串接。
5. 阶段词典：把“处罚、罚金、没收、反抗检查、拘留、逮捕”等词与 `execution`/`investigation` 解耦；本片仅第362条采用 `investigation`。
6. 时间字段：自由刑使用完整区间；转致、从重、双罚条款不复制被引条文刑期；无期、死刑、财产刑不进入数字 `time_scope`。
7. 模板重算：所有 corrected 行需按结果中的 `corrected_template.id`、applicability scope 和 `corrected_inherited_from` 重建；本片无需改动 quote/span/table。
8. 单位双罚原子化：1298、1309、1323、1340、1371 建立单位与个人双实例；第347条第二至四款、第350条前两款、第355条前款的范围不得缩减。

## 六、需仲裁清单（无 needs_legal_review）

- **单位双罚粒度**：当前一行以复合后果承载；若 schema 要求“一受罚主体一实例”，应拆分，但不得遗漏单位罚金或责任人员处罚。
- **数量计算模态**：1311、1345 本稿归 `definition`；若项目把计算标准统一归 `effect`，可迁移模态，但“多次/未经处理”“查证属实/不以纯度折算”必须保留。
- **定义排除字段**：1373、1374 本稿归 `definition`、`priority=exception`、`exceptions=[]`；若项目要求把排除文本放入 exceptions，可迁移，但两项排除均直接继承1372，不得串联。
- **强制铲除模态**：1324 本稿沿用相邻刑法切片的 `procedure` 口径；若 schema 增设“强制措施”枚举，可迁移，但不得误作有期徒刑刑罚。
- **第369条特别严重档继承**：1379 本稿继承基本犯1377与重要对象档1378；若工程把 inherited_from 理解为严格逻辑合取，应改为单一基本犯继承并在 conditions 中保留对象范围，避免把两档误作累积。
- **第362条阶段**：本稿用 `investigation` 体现“公安机关查处时”；若项目把分则犯罪一律设为 general，可统一迁移，但查处时点与情节严重两项条件不得丢失。

## 七、逐条覆盖索引（100/100）

完整修正模板、适用性、继承、证据与官方链接见同目录 [norm-c127.jsonl](<reviews/round2/norm-review/results/norm-c127.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 修正后模态/主体 | action_key | time_scope | 置信度 |
|---:|---|---|---|---|---|---|---|
| 1 | `criminal-law-2020-a343-p0-root-1284` | 343/p0/root | corrected | penalty / 未标明 | 未取得采矿许可证擅自采矿，擅自进入国家规划矿区、对国民经济具有重要价值的矿区和他人矿区范围采矿，或者擅自开采国家规定实行保护性开采的特定矿种 | 三年以下 | high |
| 2 | `criminal-law-2020-a343-p0-root-1285` | 343/p0/root | corrected | penalty / 未标明 | 未取得采矿许可证擅自采矿，擅自进入国家规划矿区、对国民经济具有重要价值的矿区和他人矿区范围采矿，或者擅自开采国家规定实行保护性开采的特定矿种，情节特别严重 | 三年以上七年以下 | high |
| 3 | `criminal-law-2020-a343-p1-root-1286` | 343/p1/root | corrected | penalty / 未标明 | 采取破坏性的开采方法开采矿产资源 | 五年以下 | high |
| 4 | `criminal-law-2020-a344-p0-root-1287` | 344/p0/root | corrected | penalty / 未标明 | 非法采伐、毁坏珍贵树木或者国家重点保护的其他植物，或者非法收购、运输、加工、出售珍贵树木或者国家重点保护的其他植物及其制品 | 三年以下 | high |
| 5 | `criminal-law-2020-a344-p0-root-1288` | 344/p0/root | corrected | penalty / 未标明 | 非法采伐、毁坏珍贵树木或者国家重点保护的其他植物，或者非法收购、运输、加工、出售珍贵树木或者国家重点保护的其他植物及其制品，情节严重 | 三年以上七年以下 | high |
| 6 | `criminal-law-2020-a344之一-p0-root-1289` | 344之一/p0/root | corrected | penalty / 未标明 | 非法引进、释放或者丢弃外来入侵物种 | 三年以下 | high |
| 7 | `criminal-law-2020-a345-p0-root-1290` | 345/p0/root | corrected | penalty / 未标明 | 盗伐森林或者其他林木 | 三年以下 | high |
| 8 | `criminal-law-2020-a345-p0-root-1291` | 345/p0/root | corrected | penalty / 未标明 | 盗伐森林或者其他林木，数量巨大 | 三年以上七年以下 | high |
| 9 | `criminal-law-2020-a345-p0-root-1292` | 345/p0/root | corrected | penalty / 未标明 | 盗伐森林或者其他林木，数量特别巨大 | 七年以上 | high |
| 10 | `criminal-law-2020-a345-p1-root-1293` | 345/p1/root | corrected | penalty / 未标明 | 违反森林法的规定，滥伐森林或者其他林木 | 三年以下 | high |
| 11 | `criminal-law-2020-a345-p1-root-1294` | 345/p1/root | corrected | penalty / 未标明 | 违反森林法的规定，滥伐森林或者其他林木，数量巨大 | 三年以上七年以下 | high |
| 12 | `criminal-law-2020-a345-p2-root-1295` | 345/p2/root | corrected | penalty / 未标明 | 非法收购、运输明知是盗伐、滥伐的林木 | 三年以下 | high |
| 13 | `criminal-law-2020-a345-p2-root-1296` | 345/p2/root | corrected | penalty / 未标明 | 非法收购、运输明知是盗伐、滥伐的林木，情节特别严重 | 三年以上七年以下 | high |
| 14 | `criminal-law-2020-a345-p3-root-1297` | 345/p3/root | corrected | penalty / 未标明 | 盗伐、滥伐国家级自然保护区内的森林或者其他林木 | — | high |
| 15 | `criminal-law-2020-a346-p0-root-1298` | 346/p0/root | corrected | penalty / 单位 | 单位犯本节第三百三十八条至第三百四十五条规定之罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照本节各该条的规定处罚 | — | medium |
| 16 | `criminal-law-2020-a347-p0-root-1299` | 347/p0/root | corrected | penalty / 未标明 | 走私、贩卖、运输、制造毒品 | — | high |
| 17 | `criminal-law-2020-a347-p1-root-1300` | 347/p1/root | corrected | penalty / 未标明 | 走私、贩卖、运输、制造毒品，有下列情形之一 | 十五年 | high |
| 18 | `criminal-law-2020-a347-p2-一-1301` | 347/p2/一 | corrected | penalty / 未标明 | 走私、贩卖、运输、制造鸦片一千克以上、海洛因或者甲基苯丙胺五十克以上或者其他数量大的毒品 | 十五年 | high |
| 19 | `criminal-law-2020-a347-p3-二-1302` | 347/p3/二 | corrected | penalty / 走私、贩卖、运输、制造毒品集团的首要分子 | 走私、贩卖、运输、制造毒品 | 十五年 | high |
| 20 | `criminal-law-2020-a347-p4-三-1303` | 347/p4/三 | corrected | penalty / 未标明 | 武装掩护走私、贩卖、运输、制造毒品 | 十五年 | high |
| 21 | `criminal-law-2020-a347-p5-四-1304` | 347/p5/四 | corrected | penalty / 未标明 | 以暴力抗拒检查、拘留、逮捕，情节严重 | 十五年 | high |
| 22 | `criminal-law-2020-a347-p6-五-1305` | 347/p6/五 | corrected | penalty / 未标明 | 参与有组织的国际贩毒活动 | 十五年 | high |
| 23 | `criminal-law-2020-a347-p7-root-1306` | 347/p7/root | corrected | penalty / 未标明 | 走私、贩卖、运输、制造毒品 | 七年以上 | high |
| 24 | `criminal-law-2020-a347-p8-root-1307` | 347/p8/root | corrected | penalty / 未标明 | 走私、贩卖、运输、制造毒品 | 三年以下 | high |
| 25 | `criminal-law-2020-a347-p8-root-1308` | 347/p8/root | corrected | penalty / 未标明 | 走私、贩卖、运输、制造毒品，情节严重 | 三年以上七年以下 | high |
| 26 | `criminal-law-2020-a347-p9-root-1309` | 347/p9/root | corrected | penalty / 单位 | 单位犯第二款、第三款、第四款罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照各该款的规定处罚 | — | medium |
| 27 | `criminal-law-2020-a347-p10-root-1310` | 347/p10/root | corrected | penalty / 未标明 | 利用、教唆未成年人走私、贩卖、运输、制造毒品，或者向未成年人出售毒品 | — | high |
| 28 | `criminal-law-2020-a347-p11-root-1311` | 347/p11/root | corrected | definition / 未标明 | 对多次走私、贩卖、运输、制造毒品，未经处理的，毒品数量累计计算 | — | medium |
| 29 | `criminal-law-2020-a348-p0-root-1312` | 348/p0/root | corrected | penalty / 未标明 | 非法持有毒品 | 七年以上 | high |
| 30 | `criminal-law-2020-a348-p0-root-1313` | 348/p0/root | corrected | penalty / 未标明 | 非法持有毒品 | 三年以下 | high |
| 31 | `criminal-law-2020-a348-p0-root-1314` | 348/p0/root | corrected | penalty / 未标明 | 非法持有毒品，情节严重 | 三年以上七年以下 | high |
| 32 | `criminal-law-2020-a349-p0-root-1315` | 349/p0/root | corrected | penalty / 未标明 | 包庇走私、贩卖、运输、制造毒品的犯罪分子，或者为犯罪分子窝藏、转移、隐瞒毒品或者犯罪所得的财物 | 三年以下 | high |
| 33 | `criminal-law-2020-a349-p0-root-1316` | 349/p0/root | corrected | penalty / 未标明 | 包庇走私、贩卖、运输、制造毒品的犯罪分子，或者为犯罪分子窝藏、转移、隐瞒毒品或者犯罪所得的财物，情节严重 | 三年以上十年以下 | high |
| 34 | `criminal-law-2020-a349-p1-root-1317` | 349/p1/root | corrected | penalty / 缉毒人员或者其他国家机关工作人员 | 掩护、包庇走私、贩卖、运输、制造毒品的犯罪分子 | — | high |
| 35 | `criminal-law-2020-a349-p2-root-1318` | 349/p2/root | corrected | procedure / 犯前两款罪，事先通谋的人 | 犯前两款罪，事先通谋 | — | high |
| 36 | `criminal-law-2020-a350-p0-root-1319` | 350/p0/root | corrected | penalty / 未标明 | 非法生产、买卖、运输醋酸酐、乙醚、三氯甲烷或者其他用于制造毒品的原料、配剂，或者携带上述物品进出境 | 三年以下 | high |
| 37 | `criminal-law-2020-a350-p0-root-1320` | 350/p0/root | corrected | penalty / 未标明 | 非法生产、买卖、运输醋酸酐、乙醚、三氯甲烷或者其他用于制造毒品的原料、配剂，或者携带上述物品进出境，情节严重 | 三年以上七年以下 | high |
| 38 | `criminal-law-2020-a350-p0-root-1321` | 350/p0/root | corrected | penalty / 未标明 | 非法生产、买卖、运输醋酸酐、乙醚、三氯甲烷或者其他用于制造毒品的原料、配剂，或者携带上述物品进出境，情节特别严重 | 七年以上 | high |
| 39 | `criminal-law-2020-a350-p1-root-1322` | 350/p1/root | corrected | procedure / 未标明 | 明知他人制造毒品而为其生产、买卖、运输前款规定的物品 | — | high |
| 40 | `criminal-law-2020-a350-p2-root-1323` | 350/p2/root | corrected | penalty / 单位 | 单位犯前两款罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前两款的规定处罚 | — | medium |
| 41 | `criminal-law-2020-a351-p0-root-1324` | 351/p0/root | corrected | procedure / 未标明 | 非法种植罂粟、大麻等毒品原植物 | — | high |
| 42 | `criminal-law-2020-a351-p0-root-1325` | 351/p0/root | corrected | penalty / 未标明 | 非法种植罂粟、大麻等毒品原植物，有下列情形之一 | 五年以下 | high |
| 43 | `criminal-law-2020-a351-p1-一-1326` | 351/p1/一 | corrected | penalty / 未标明 | 种植罂粟或者其他毒品原植物 | 五年以下 | high |
| 44 | `criminal-law-2020-a351-p2-二-1327` | 351/p2/二 | corrected | penalty / 未标明 | 种植毒品原植物 | 五年以下 | high |
| 45 | `criminal-law-2020-a351-p3-三-1328` | 351/p3/三 | corrected | penalty / 未标明 | 抗拒铲除 | 五年以下 | high |
| 46 | `criminal-law-2020-a351-p4-root-1329` | 351/p4/root | corrected | penalty / 未标明 | 非法种植罂粟或者其他毒品原植物 | 五年以上 | high |
| 47 | `criminal-law-2020-a351-p5-root-1330` | 351/p5/root | corrected | penalty / 未标明 | 非法种植罂粟或者其他毒品原植物，在收获前自动铲除 | — | high |
| 48 | `criminal-law-2020-a352-p0-root-1331` | 352/p0/root | corrected | penalty / 未标明 | 非法买卖、运输、携带、持有未经灭活的罂粟等毒品原植物种子或者幼苗 | 三年以下 | high |
| 49 | `criminal-law-2020-a353-p0-root-1332` | 353/p0/root | corrected | penalty / 未标明 | 引诱、教唆、欺骗他人吸食、注射毒品 | 三年以下 | high |
| 50 | `criminal-law-2020-a353-p0-root-1333` | 353/p0/root | corrected | penalty / 未标明 | 引诱、教唆、欺骗他人吸食、注射毒品，情节严重 | 三年以上七年以下 | high |
| 51 | `criminal-law-2020-a353-p1-root-1334` | 353/p1/root | corrected | penalty / 未标明 | 强迫他人吸食、注射毒品 | 三年以上十年以下 | high |
| 52 | `criminal-law-2020-a353-p2-root-1335` | 353/p2/root | corrected | penalty / 未标明 | 引诱、教唆、欺骗或者强迫未成年人吸食、注射毒品 | — | high |
| 53 | `criminal-law-2020-a354-p0-root-1336` | 354/p0/root | corrected | penalty / 未标明 | 容留他人吸食、注射毒品 | 三年以下 | high |
| 54 | `criminal-law-2020-a355-p0-root-1337` | 355/p0/root | corrected | penalty / 依法从事生产、运输、管理、使用国家管制的麻醉药品、精神药品的人员 | 向吸食、注射毒品的人提供国家规定管制的能够使人形成瘾癖的麻醉药品、精神药品 | 三年以下 | high |
| 55 | `criminal-law-2020-a355-p0-root-1338` | 355/p0/root | corrected | penalty / 依法从事生产、运输、管理、使用国家管制的麻醉药品、精神药品的人员 | 向吸食、注射毒品的人提供国家规定管制的能够使人形成瘾癖的麻醉药品、精神药品，情节严重 | 三年以上七年以下 | high |
| 56 | `criminal-law-2020-a355-p0-root-1339` | 355/p0/root | corrected | procedure / 依法从事生产、运输、管理、使用国家管制的麻醉药品、精神药品的人员 | 向走私、贩卖毒品的犯罪分子提供国家规定管制的能够使人形成瘾癖的麻醉药品、精神药品，或者以牟利为目的向吸食、注射毒品的人提供上述药品 | — | high |
| 57 | `criminal-law-2020-a355-p1-root-1340` | 355/p1/root | corrected | penalty / 单位 | 单位犯前款罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前款的规定处罚 | — | medium |
| 58 | `criminal-law-2020-a355之一-p0-root-1341` | 355之一/p0/root | corrected | penalty / 未标明 | 引诱、教唆、欺骗运动员使用兴奋剂参加国内、国际重大体育竞赛，或者明知运动员参加上述竞赛而向其提供兴奋剂 | 三年以下 | high |
| 59 | `criminal-law-2020-a355之一-p1-root-1342` | 355之一/p1/root | corrected | penalty / 未标明 | 组织、强迫运动员使用兴奋剂参加国内、国际重大体育竞赛 | — | high |
| 60 | `criminal-law-2020-a356-p0-root-1343` | 356/p0/root | corrected | penalty / 未标明 | 又犯本节规定之罪 | — | high |
| 61 | `criminal-law-2020-a357-p0-root-1344` | 357/p0/root | corrected | definition / 未标明 | 本法所称的毒品，是指鸦片、海洛因、甲基苯丙胺（冰毒）、吗啡、大麻、可卡因以及国家规定管制的其他能够使人形成瘾癖的麻醉药品和精神药品 | — | high |
| 62 | `criminal-law-2020-a357-p1-root-1345` | 357/p1/root | corrected | definition / 未标明 | 毒品的数量以查证属实的走私、贩卖、运输、制造、非法持有毒品的数量计算，不以纯度折算 | — | medium |
| 63 | `criminal-law-2020-a358-p0-root-1346` | 358/p0/root | corrected | penalty / 未标明 | 组织、强迫他人卖淫 | 五年以上十年以下 | high |
| 64 | `criminal-law-2020-a358-p0-root-1347` | 358/p0/root | corrected | penalty / 未标明 | 组织、强迫他人卖淫，情节严重 | 十年以上 | high |
| 65 | `criminal-law-2020-a358-p1-root-1348` | 358/p1/root | corrected | penalty / 未标明 | 组织、强迫未成年人卖淫 | — | high |
| 66 | `criminal-law-2020-a358-p2-root-1349` | 358/p2/root | corrected | procedure / 未标明 | 犯前两款罪，并有杀害、伤害、强奸、绑架等犯罪行为 | — | high |
| 67 | `criminal-law-2020-a358-p3-root-1350` | 358/p3/root | corrected | penalty / 未标明 | 为组织卖淫的人招募、运送人员或者有其他协助组织他人卖淫行为 | 五年以下 | high |
| 68 | `criminal-law-2020-a358-p3-root-1351` | 358/p3/root | corrected | penalty / 未标明 | 为组织卖淫的人招募、运送人员或者有其他协助组织他人卖淫行为，情节严重 | 五年以上十年以下 | high |
| 69 | `criminal-law-2020-a359-p0-root-1352` | 359/p0/root | corrected | penalty / 未标明 | 引诱、容留、介绍他人卖淫 | 五年以下 | high |
| 70 | `criminal-law-2020-a359-p0-root-1353` | 359/p0/root | corrected | penalty / 未标明 | 引诱、容留、介绍他人卖淫，情节严重 | 五年以上 | high |
| 71 | `criminal-law-2020-a359-p1-root-1354` | 359/p1/root | corrected | penalty / 未标明 | 引诱不满十四周岁的幼女卖淫 | 五年以上 | high |
| 72 | `criminal-law-2020-a360-p0-root-1355` | 360/p0/root | corrected | penalty / 未标明 | 明知自己患有梅毒、淋病等严重性病卖淫、嫖娼 | 五年以下 | high |
| 73 | `criminal-law-2020-a361-p0-root-1356` | 361/p0/root | corrected | procedure / 旅馆业、饮食服务业、文化娱乐业、出租汽车业等单位的人员 | 利用本单位的条件，组织、强迫、引诱、容留、介绍他人卖淫 | — | high |
| 74 | `criminal-law-2020-a361-p1-root-1357` | 361/p1/root | corrected | penalty / 前款所列单位的主要负责人 | 犯前款罪 | — | high |
| 75 | `criminal-law-2020-a362-p0-root-1358` | 362/p0/root | corrected | procedure / 旅馆业、饮食服务业、文化娱乐业、出租汽车业等单位的人员 | 在公安机关查处卖淫、嫖娼活动时，为违法犯罪分子通风报信 | — | high |
| 76 | `criminal-law-2020-a363-p0-root-1359` | 363/p0/root | corrected | penalty / 未标明 | 以牟利为目的，制作、复制、出版、贩卖、传播淫秽物品 | 三年以下 | high |
| 77 | `criminal-law-2020-a363-p0-root-1360` | 363/p0/root | corrected | penalty / 未标明 | 以牟利为目的，制作、复制、出版、贩卖、传播淫秽物品，情节严重 | 三年以上十年以下 | high |
| 78 | `criminal-law-2020-a363-p0-root-1361` | 363/p0/root | corrected | penalty / 未标明 | 以牟利为目的，制作、复制、出版、贩卖、传播淫秽物品，情节特别严重 | 十年以上 | high |
| 79 | `criminal-law-2020-a363-p1-root-1362` | 363/p1/root | corrected | penalty / 未标明 | 为他人提供书号，出版淫秽书刊 | 三年以下 | high |
| 80 | `criminal-law-2020-a363-p1-root-1363` | 363/p1/root | corrected | procedure / 未标明 | 明知他人用于出版淫秽书刊而提供书号 | — | high |
| 81 | `criminal-law-2020-a364-p0-root-1364` | 364/p0/root | corrected | penalty / 未标明 | 传播淫秽的书刊、影片、音像、图片或者其他淫秽物品 | 二年以下 | high |
| 82 | `criminal-law-2020-a364-p1-root-1365` | 364/p1/root | corrected | penalty / 未标明 | 组织播放淫秽的电影、录像等音像制品 | 三年以下 | high |
| 83 | `criminal-law-2020-a364-p1-root-1366` | 364/p1/root | corrected | penalty / 未标明 | 组织播放淫秽的电影、录像等音像制品，情节严重 | 三年以上十年以下 | high |
| 84 | `criminal-law-2020-a364-p2-root-1367` | 364/p2/root | corrected | penalty / 未标明 | 制作、复制淫秽的电影、录像等音像制品组织播放 | — | high |
| 85 | `criminal-law-2020-a364-p3-root-1368` | 364/p3/root | corrected | penalty / 未标明 | 向不满十八周岁的未成年人传播淫秽物品 | — | high |
| 86 | `criminal-law-2020-a365-p0-root-1369` | 365/p0/root | corrected | penalty / 未标明 | 组织进行淫秽表演 | 三年以下 | high |
| 87 | `criminal-law-2020-a365-p0-root-1370` | 365/p0/root | corrected | penalty / 未标明 | 组织进行淫秽表演，情节严重 | 三年以上十年以下 | high |
| 88 | `criminal-law-2020-a366-p0-root-1371` | 366/p0/root | corrected | penalty / 单位 | 单位犯本节第三百六十三条、第三百六十四条、第三百六十五条规定之罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照各该条的规定处罚 | — | medium |
| 89 | `criminal-law-2020-a367-p0-root-1372` | 367/p0/root | corrected | definition / 未标明 | 本法所称淫秽物品，是指具体描绘性行为或者露骨宣扬色情的诲淫性的书刊、影片、录像带、录音带、图片及其他淫秽物品 | — | high |
| 90 | `criminal-law-2020-a367-p1-root-1373` | 367/p1/root | corrected | definition / 未标明 | 有关人体生理、医学知识的科学著作不是淫秽物品 | — | medium |
| 91 | `criminal-law-2020-a367-p2-root-1374` | 367/p2/root | corrected | definition / 未标明 | 包含有色情内容的有艺术价值的文学、艺术作品不视为淫秽物品 | — | medium |
| 92 | `criminal-law-2020-a368-p0-root-1375` | 368/p0/root | corrected | penalty / 未标明 | 以暴力、威胁方法阻碍军人依法执行职务 | 三年以下 | high |
| 93 | `criminal-law-2020-a368-p1-root-1376` | 368/p1/root | corrected | penalty / 未标明 | 故意阻碍武装部队军事行动 | 五年以下 | high |
| 94 | `criminal-law-2020-a369-p0-root-1377` | 369/p0/root | corrected | penalty / 未标明 | 破坏武器装备、军事设施、军事通信 | 三年以下 | high |
| 95 | `criminal-law-2020-a369-p0-root-1378` | 369/p0/root | corrected | penalty / 未标明 | 破坏重要武器装备、军事设施、军事通信 | 三年以上十年以下 | high |
| 96 | `criminal-law-2020-a369-p0-root-1379` | 369/p0/root | corrected | penalty / 未标明 | 破坏武器装备、军事设施、军事通信，情节特别严重 | 十年以上 | high |
| 97 | `criminal-law-2020-a369-p1-root-1380` | 369/p1/root | corrected | penalty / 未标明 | 过失破坏武器装备、军事设施、军事通信 | 三年以下 | high |
| 98 | `criminal-law-2020-a369-p1-root-1381` | 369/p1/root | corrected | penalty / 未标明 | 过失破坏武器装备、军事设施、军事通信，造成特别严重后果 | 三年以上七年以下 | high |
| 99 | `criminal-law-2020-a369-p2-root-1382` | 369/p2/root | corrected | penalty / 未标明 | 战时犯前两款罪 | — | high |
| 100 | `criminal-law-2020-a370-p0-root-1383` | 370/p0/root | corrected | penalty / 未标明 | 明知是不合格的武器装备、军事设施而提供给武装部队 | 五年以下 | high |
