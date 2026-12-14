# norm-c126 规范实例复核报告

复核对象：[norm-c126.jsonl](<reviews/round2/norm-review/slices-compact/norm-c126.jsonl>) 全部 **100** 个实例，均为 `criminal-law-2020`（《中华人民共和国刑法》2020年 normalized 版本）第318—342条，含第334条之一、第336条之一、第342条之一。

## 一、范围、依据与校验

- 逐条对照 [criminal-law-2020.json](<data/normalized/criminal-law-2020.json#L4950-L5339>) 对应条文与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 中同名实例。100/100 `norm_id` 唯一且存在于 inventory；100/100 quote 与 normalized 条文连续子串及 inventory span 逐字一致；100/100 为 `region=main`、`table={}`。因此无 `corrected_quote` 非空行，无表格元数据修正。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)/[major-defects.json](<reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 两项针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词/整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 报告所述刑法27个附件碎片属于第452条，不在本片；当前 inventory 的 `criminal-law-2020.skipped_fragments=[]`。
- 官方文本来源：国家法律法规数据库《中华人民共和国刑法》https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92（normalized 元数据，2026-12-11取得）。本复核以仓内2020年文本为准，不回填其他版本。

判定口径：

1. 规定犯罪构成并配置刑罚的主句、刑档及列举适用分支统一为 `penalty`；“依照……定罪处罚/规定处罚”及数罪并罚、竞合处断为 `procedure`；甲类传染病范围确定规则为 `definition`。
2. 主体只写实际行为人或受罚单位。条文未明示者保留“未标明”；“国家”“国务院”“卫生行政部门”等作为权属、前置法依据、许可或措施提出者时不得替代行为主体。
3. `action_key` 去除条号、项号和刑罚，保留完整构成行为；`action_text` 保留完整引文；刑罚、罚金、没收财产及参照处罚后果进入 `consequence`。
4. 基本犯、主观目的、数额、危害结果、加重或减轻情节进入 `conditions`；择一关系必须保留在同一个条件的“或者”中。加减档继承基本犯；并列分项直接继承主干而不串联。
5. 本片均为分则犯罪构成、刑罚配置、定罪处罚或范围确定规则，统一 `stage=general`；原 `execution`/`investigation` 均属关键词误判。
6. 为与同文档相邻复核片 [norm-c121](<reviews/round2/norm-review/results/norm-c121.md>) 的字段口径一致，`penalty` 行的 `time_scope` 记录该档刑罚幅度（如“三年以下”“七年以上”），`procedure`/`definition` 行留空；刑罚原文同时完整保留在 `consequence`。
7. 第325条 root-1210 与 root-1211 同文同 span，“可以并处罚金”不是独立许可，故合并到 root-1210 并拒绝 root-1211；其余99条均有独立规范价值。受“一输入一行”限制，单位与责任人员双罚、并列列举分支分别在完整 `consequence` 和 `inherited_from` 中承载。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 99 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **100**、medium **0**、low **0**。

修正后模态分布：penalty=89、procedure=9、definition=1。

| 字段 | 修正实例数 |
|---|---:|
| modality | 87 |
| actor_role | 76 |
| action_key | 99 |
| consequence | 98 |
| stage | 22 |
| conditions | 97 |
| exceptions | 0 |
| time_scope | 89 |
| inherited_from | 55 |
| priority | 0 |

本片没有 `confirmed_correct`：99个保留实例至少在模态、主体、动作、阶段、条件、期间或继承之一需要修正；唯一拒绝项为第325条重复的“可以并处罚金”权限实例。没有 `needs_legal_review`：所有实体法问题均可依现行条文确定。

## 三、主要缺陷与修复

1. **模态**：大量 `other` 应改为 `penalty`；第318、321、328、330、338条列举分支虽无独立刑罚，仍是加重刑档适用规范。第325条 root-1211 的 `permission` 是刑罚裁量误判，应拒绝并合并。
2. **主体**：第323—326、329、334、337—342条“国家”多为权属、保护对象或前置法依据；第330条“部门/政府/机构”是措施或卫生要求提出者；第339条“国务院”是许可机关。第328条第二项主体应为“盗掘古文化遗址、古墓葬集团的首要分子”；单位犯罪不能只标“人员”。
3. **动作**：删除条号、项号及刑罚；修复第325条 root-1210、第326条 root-1213、第330条 root-1232 的截断动作；第336条两款不得串接。
4. **阶段**：原 `execution`/`investigation` 全部改为 `general`；本片不存在刑罚执行、侦查或行政程序阶段。
5. **条件与继承**：第321、328、330、338条并列分项直接继承主干而非前一项；第328条加重总起不得继承情节较轻档；第336条第二款各档只继承本款；第341条第三款“前款”是第二款狩猎罪；第339条第三款跨条转致不改继承前款。
6. **期间与后果**：刑罚幅度与 `consequence` 分离记录；第320条“五年以上”不得擅自加上限；第333条转致第234条、第328条转致前款三档、第339条转致第152条第二/三款均保留完整转致对象。
7. **引文与表格**：100/100引文准确，所有 `corrected_quote=null`；全部 `table={}`，不涉及 skipped-fragments 的表格/附件恢复。

## 四、拒绝、拆分与工程修复清单

| norm_id | 处理 | 理由 |
|---|---|---|
| `criminal-law-2020-a325-p0-root-1211` | rejected/merge | 与 root-1210 引文、span 完全相同；“可以并处罚金”是刑罚裁量组成部分，不是独立许可。合并后由 root-1210 的 penalty/consequence 完整承载。 |

- 第318条第三—七项、第321条第一—四项、第328条第一—四项、第330条第一—五项、第338条第一—四项保留为列举分支，直接继承主干/刑档，不因分句无独立刑罚而拒绝。
- 第318条 root-1189、第321条 root-1202 的数罪并罚，第329条 root-1227、第338条 root-1268、第342条之一 root-1283 的竞合处断，均应覆盖对应前款全部行为范围；不得把并列列举项串成继承链。
- 第319、325、326、330、332、337条单位犯罪及第327、334条第二款含“单位罚金＋责任人员处罚”。当前一行以复合主体/完整 consequence 承载；若下游要求按受罚主体原子化，应拆成单位责任与责任人员责任两条，并保持同一触发条件。
- 第330条 root-1236 是范围确定规则，建议工程侧移入 definitions 或保留 definition 型 norm；不得继续把国务院当作确定主体。
- 第325条 root-1210 与 root-1211 应执行合并去重；不得保留两个同 span、同 action 的规范。
- 继承目标可跨切片：第318条第三—七项及 root-1189 需引用本片外的 root-1180/1181；二者均在 inventory 中存在。

## 五、需仲裁清单

无 `needs_legal_review` 项。若后续建模要求“一档一实例”或“一受罚主体一实例”，应将第330条各列举分支的两档刑罚、单位双罚条款再拆分；当前一行修正已用完整 `consequence` 与 `inherited_from` 保留全部法律效果，不构成法律疑义。

## 六、逐条覆盖索引（100/100）

完整修正模板、适用性、继承、证据与官方链接见同目录 [norm-c126.jsonl](<reviews/round2/norm-review/results/norm-c126.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 修正后模态/主体 | action_key | time_scope | 置信度 |
|---:|---|---|---|---|---|---|---|
| 1 | `criminal-law-2020-a318-p3-三-1184` | 318/p3/三 | corrected | penalty / 组织他人偷越国（边）境的人 | 组织他人偷越国（边）境，造成被组织人重伤、死亡 | 七年以上有期徒刑或者无期徒刑 | high |
| 2 | `criminal-law-2020-a318-p4-四-1185` | 318/p4/四 | corrected | penalty / 组织他人偷越国（边）境的人 | 组织他人偷越国（边）境，剥夺或者限制被组织人人身自由 | 七年以上有期徒刑或者无期徒刑 | high |
| 3 | `criminal-law-2020-a318-p5-五-1186` | 318/p5/五 | corrected | penalty / 组织他人偷越国（边）境的人 | 组织他人偷越国（边）境，以暴力、威胁方法抗拒检查 | 七年以上有期徒刑或者无期徒刑 | high |
| 4 | `criminal-law-2020-a318-p6-六-1187` | 318/p6/六 | corrected | penalty / 组织他人偷越国（边）境的人 | 组织他人偷越国（边）境，违法所得数额巨大 | 七年以上有期徒刑或者无期徒刑 | high |
| 5 | `criminal-law-2020-a318-p7-七-1188` | 318/p7/七 | corrected | penalty / 组织他人偷越国（边）境的人 | 组织他人偷越国（边）境，有其他特别严重情节 | 七年以上有期徒刑或者无期徒刑 | high |
| 6 | `criminal-law-2020-a318-p8-root-1189` | 318/p8/root | corrected | procedure / 组织他人偷越国（边）境的人 | 犯组织他人偷越国（边）境罪，又对被组织人或者检查人员实施其他犯罪，依照数罪并罚的规定处罚 | — | high |
| 7 | `criminal-law-2020-a319-p0-root-1190` | 319/p0/root | corrected | penalty / 未标明 | 以劳务输出、经贸往来或者其他名义，弄虚作假，骗取护照、签证等出境证件，为组织他人偷越国（边）境使用 | 三年以下 | high |
| 8 | `criminal-law-2020-a319-p0-root-1191` | 319/p0/root | corrected | penalty / 未标明 | 以劳务输出、经贸往来或者其他名义，弄虚作假，骗取护照、签证等出境证件，为组织他人偷越国（边）境使用，情节严重 | 三年以上十年以下 | high |
| 9 | `criminal-law-2020-a319-p1-root-1192` | 319/p1/root | corrected | penalty / 单位 | 单位犯骗取出境证件罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前款的规定处罚 | 三年以下；三年以上十年以下 | high |
| 10 | `criminal-law-2020-a320-p0-root-1193` | 320/p0/root | corrected | penalty / 未标明 | 为他人提供伪造、变造的护照、签证等出入境证件，或者出售护照、签证等出入境证件 | 五年以下 | high |
| 11 | `criminal-law-2020-a320-p0-root-1194` | 320/p0/root | corrected | penalty / 未标明 | 为他人提供伪造、变造的护照、签证等出入境证件，或者出售护照、签证等出入境证件，情节严重 | 五年以上 | high |
| 12 | `criminal-law-2020-a321-p0-root-1195` | 321/p0/root | corrected | penalty / 未标明 | 运送他人偷越国（边）境 | 五年以下 | high |
| 13 | `criminal-law-2020-a321-p0-root-1196` | 321/p0/root | corrected | penalty / 未标明 | 运送他人偷越国（边）境，有本法列举的情形之一 | 五年以上十年以下 | high |
| 14 | `criminal-law-2020-a321-p1-一-1197` | 321/p1/一 | corrected | penalty / 未标明 | 运送他人偷越国（边）境，多次实施运送行为或者运送人数众多 | 五年以上十年以下 | high |
| 15 | `criminal-law-2020-a321-p2-二-1198` | 321/p2/二 | corrected | penalty / 未标明 | 运送他人偷越国（边）境，所使用的船只、车辆等交通工具不具备必要的安全条件，足以造成严重后果 | 五年以上十年以下 | high |
| 16 | `criminal-law-2020-a321-p3-三-1199` | 321/p3/三 | corrected | penalty / 未标明 | 运送他人偷越国（边）境，违法所得数额巨大 | 五年以上十年以下 | high |
| 17 | `criminal-law-2020-a321-p4-四-1200` | 321/p4/四 | corrected | penalty / 未标明 | 运送他人偷越国（边）境，有其他特别严重情节 | 五年以上十年以下 | high |
| 18 | `criminal-law-2020-a321-p5-root-1201` | 321/p5/root | corrected | penalty / 未标明 | 在运送他人偷越国（边）境中造成被运送人重伤、死亡，或者以暴力、威胁方法抗拒检查 | 七年以上 | high |
| 19 | `criminal-law-2020-a321-p6-root-1202` | 321/p6/root | corrected | procedure / 运送他人偷越国（边）境的人 | 犯运送他人偷越国（边）境罪，又对被运送人或者检查人员实施其他犯罪，依照数罪并罚的规定处罚 | — | high |
| 20 | `criminal-law-2020-a322-p0-root-1203` | 322/p0/root | corrected | penalty / 未标明 | 违反国（边）境管理法规，偷越国（边）境 | 一年以下 | high |
| 21 | `criminal-law-2020-a322-p0-root-1204` | 322/p0/root | corrected | penalty / 未标明 | 为参加恐怖活动组织、接受恐怖活动培训或者实施恐怖活动，偷越国（边）境 | 一年以上三年以下 | high |
| 22 | `criminal-law-2020-a323-p0-root-1205` | 323/p0/root | corrected | penalty / 未标明 | 故意破坏国家边境的界碑、界桩或者永久性测量标志 | 三年以下 | high |
| 23 | `criminal-law-2020-a324-p0-root-1206` | 324/p0/root | corrected | penalty / 未标明 | 故意损毁国家保护的珍贵文物或者被确定为全国重点文物保护单位、省级文物保护单位的文物 | 三年以下 | high |
| 24 | `criminal-law-2020-a324-p0-root-1207` | 324/p0/root | corrected | penalty / 未标明 | 故意损毁国家保护的珍贵文物或者被确定为全国重点文物保护单位、省级文物保护单位的文物，情节严重 | 三年以上十年以下 | high |
| 25 | `criminal-law-2020-a324-p1-root-1208` | 324/p1/root | corrected | penalty / 未标明 | 故意损毁国家保护的名胜古迹 | 五年以下 | high |
| 26 | `criminal-law-2020-a324-p2-root-1209` | 324/p2/root | corrected | penalty / 未标明 | 过失损毁国家保护的珍贵文物或者被确定为全国重点文物保护单位、省级文物保护单位的文物 | 三年以下 | high |
| 27 | `criminal-law-2020-a325-p0-root-1210` | 325/p0/root | corrected | penalty / 未标明 | 违反文物保护法规，将收藏的国家禁止出口的珍贵文物私自出售或者私自赠送给外国人 | 五年以下 | high |
| 28 | `criminal-law-2020-a325-p0-root-1211` | 325/p0/root | rejected | — / — | — | — | high |
| 29 | `criminal-law-2020-a325-p1-root-1212` | 325/p1/root | corrected | penalty / 单位 | 单位犯非法向外国人出售、赠送禁止出口珍贵文物罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前款的规定处罚 | 五年以下 | high |
| 30 | `criminal-law-2020-a326-p0-root-1213` | 326/p0/root | corrected | penalty / 未标明 | 以牟利为目的，倒卖国家禁止经营的文物 | 五年以下 | high |
| 31 | `criminal-law-2020-a326-p0-root-1214` | 326/p0/root | corrected | penalty / 未标明 | 以牟利为目的，倒卖国家禁止经营的文物，情节特别严重 | 五年以上十年以下 | high |
| 32 | `criminal-law-2020-a326-p1-root-1215` | 326/p1/root | corrected | penalty / 单位 | 单位犯倒卖文物罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前款的规定处罚 | 五年以下；五年以上十年以下 | high |
| 33 | `criminal-law-2020-a327-p0-root-1216` | 327/p0/root | corrected | penalty / 国有博物馆、图书馆等单位 | 违反文物保护法规，将国家保护的文物藏品出售或者私自送给非国有单位或者个人 | 三年以下 | high |
| 34 | `criminal-law-2020-a328-p0-root-1217` | 328/p0/root | corrected | penalty / 未标明 | 盗掘具有历史、艺术、科学价值的古文化遗址、古墓葬 | 三年以上十年以下 | high |
| 35 | `criminal-law-2020-a328-p0-root-1218` | 328/p0/root | corrected | penalty / 未标明 | 盗掘具有历史、艺术、科学价值的古文化遗址、古墓葬，情节较轻 | 三年以下 | high |
| 36 | `criminal-law-2020-a328-p0-root-1219` | 328/p0/root | corrected | penalty / 未标明 | 盗掘具有历史、艺术、科学价值的古文化遗址、古墓葬，有本法列举的情形之一 | 十年以上有期徒刑或者无期徒刑 | high |
| 37 | `criminal-law-2020-a328-p1-一-1220` | 328/p1/一 | corrected | penalty / 未标明 | 盗掘确定为全国重点文物保护单位和省级文物保护单位的古文化遗址、古墓葬 | 十年以上有期徒刑或者无期徒刑 | high |
| 38 | `criminal-law-2020-a328-p2-二-1221` | 328/p2/二 | corrected | penalty / 盗掘古文化遗址、古墓葬集团的首要分子 | 盗掘古文化遗址、古墓葬 | 十年以上有期徒刑或者无期徒刑 | high |
| 39 | `criminal-law-2020-a328-p3-三-1222` | 328/p3/三 | corrected | penalty / 未标明 | 多次盗掘古文化遗址、古墓葬 | 十年以上有期徒刑或者无期徒刑 | high |
| 40 | `criminal-law-2020-a328-p4-四-1223` | 328/p4/四 | corrected | penalty / 未标明 | 盗掘古文化遗址、古墓葬，并盗窃珍贵文物或者造成珍贵文物严重破坏 | 十年以上有期徒刑或者无期徒刑 | high |
| 41 | `criminal-law-2020-a328-p5-root-1224` | 328/p5/root | corrected | procedure / 未标明 | 盗掘国家保护的具有科学价值的古人类化石和古脊椎动物化石，依照前款的规定处罚 | — | high |
| 42 | `criminal-law-2020-a329-p0-root-1225` | 329/p0/root | corrected | penalty / 未标明 | 抢夺、窃取国家所有的档案 | 五年以下 | high |
| 43 | `criminal-law-2020-a329-p1-root-1226` | 329/p1/root | corrected | penalty / 未标明 | 违反档案法的规定，擅自出卖、转让国家所有的档案 | 三年以下 | high |
| 44 | `criminal-law-2020-a329-p2-root-1227` | 329/p2/root | corrected | procedure / 未标明 | 有抢夺、窃取或者擅自出卖、转让国家所有的档案等前两款行为，同时构成其他犯罪的，依照处罚较重的规定定罪处罚 | — | high |
| 45 | `criminal-law-2020-a330-p0-root-1228` | 330/p0/root | corrected | penalty / 未标明 | 违反传染病防治法的规定，实施本法列举的情形之一，引起甲类传染病以及依法确定采取甲类传染病预防、控制措施的传染病传播或者有传播严重危险 | 三年以下 | high |
| 46 | `criminal-law-2020-a330-p0-root-1229` | 330/p0/root | corrected | penalty / 未标明 | 违反传染病防治法的规定，实施本法列举的情形之一，引起甲类传染病以及依法确定采取甲类传染病预防、控制措施的传染病传播或者有传播严重危险，后果特别严重 | 三年以上七年以下 | high |
| 47 | `criminal-law-2020-a330-p1-一-1230` | 330/p1/一 | corrected | penalty / 供水单位 | 供应不符合国家规定卫生标准的饮用水 | 三年以下；三年以上七年以下 | high |
| 48 | `criminal-law-2020-a330-p2-二-1231` | 330/p2/二 | corrected | penalty / 未标明 | 拒绝按照疾病预防控制机构提出的卫生要求，对传染病病原体污染的污水、污物、场所和物品进行消毒处理 | 三年以下；三年以上七年以下 | high |
| 49 | `criminal-law-2020-a330-p3-三-1232` | 330/p3/三 | corrected | penalty / 未标明 | 准许或者纵容传染病病人、病原携带者和疑似传染病病人从事国务院卫生行政部门规定禁止从事的易使该传染病扩散的工作 | 三年以下；三年以上七年以下 | high |
| 50 | `criminal-law-2020-a330-p4-四-1233` | 330/p4/四 | corrected | penalty / 未标明 | 出售、运输疫区中被传染病病原体污染或者可能被传染病病原体污染的物品，未进行消毒处理 | 三年以下；三年以上七年以下 | high |
| 51 | `criminal-law-2020-a330-p5-五-1234` | 330/p5/五 | corrected | penalty / 未标明 | 拒绝执行县级以上人民政府、疾病预防控制机构依照传染病防治法提出的预防、控制措施 | 三年以下；三年以上七年以下 | high |
| 52 | `criminal-law-2020-a330-p6-root-1235` | 330/p6/root | corrected | penalty / 单位 | 单位犯妨害传染病防治罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前款的规定处罚 | 三年以下；三年以上七年以下 | high |
| 53 | `criminal-law-2020-a330-p7-root-1236` | 330/p7/root | corrected | definition / 未标明 | 甲类传染病的范围，依照《中华人民共和国传染病防治法》和国务院有关规定确定 | — | high |
| 54 | `criminal-law-2020-a331-p0-root-1237` | 331/p0/root | corrected | penalty / 从事实验、保藏、携带、运输传染病菌种、毒种的人员 | 违反国务院卫生行政部门的有关规定，造成传染病菌种、毒种扩散 | 三年以下 | high |
| 55 | `criminal-law-2020-a331-p0-root-1238` | 331/p0/root | corrected | penalty / 从事实验、保藏、携带、运输传染病菌种、毒种的人员 | 违反国务院卫生行政部门的有关规定，造成传染病菌种、毒种扩散，后果特别严重 | 三年以上七年以下 | high |
| 56 | `criminal-law-2020-a332-p0-root-1239` | 332/p0/root | corrected | penalty / 未标明 | 违反国境卫生检疫规定，引起检疫传染病传播或者有传播严重危险 | 三年以下 | high |
| 57 | `criminal-law-2020-a332-p1-root-1240` | 332/p1/root | corrected | penalty / 单位 | 单位犯妨害国境卫生检疫罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前款的规定处罚 | 三年以下 | high |
| 58 | `criminal-law-2020-a333-p0-root-1241` | 333/p0/root | corrected | penalty / 非法组织他人出卖血液的人 | 非法组织他人出卖血液 | 五年以下 | high |
| 59 | `criminal-law-2020-a333-p0-root-1242` | 333/p0/root | corrected | penalty / 以暴力、威胁方法强迫他人出卖血液的人 | 以暴力、威胁方法强迫他人出卖血液 | 五年以上十年以下 | high |
| 60 | `criminal-law-2020-a333-p1-root-1243` | 333/p1/root | corrected | procedure / 有前款行为的人 | 有非法组织他人出卖血液或者强迫他人出卖血液的行为，对他人造成伤害，依照本法第二百三十四条的规定定罪处罚 | — | high |
| 61 | `criminal-law-2020-a334-p0-root-1244` | 334/p0/root | corrected | penalty / 未标明 | 非法采集、供应血液或者制作、供应血液制品 | 五年以下 | high |
| 62 | `criminal-law-2020-a334-p0-root-1245` | 334/p0/root | corrected | penalty / 未标明 | 非法采集、供应血液或者制作、供应血液制品，对人体健康造成严重危害 | 五年以上十年以下 | high |
| 63 | `criminal-law-2020-a334-p0-root-1246` | 334/p0/root | corrected | penalty / 未标明 | 非法采集、供应血液或者制作、供应血液制品，造成特别严重后果 | 十年以上有期徒刑或者无期徒刑 | high |
| 64 | `criminal-law-2020-a334-p1-root-1247` | 334/p1/root | corrected | penalty / 经国家主管部门批准采集、供应血液或者制作、供应血液制品的部门 | 不依照规定进行检测或者违背其他操作规定，造成危害他人身体健康后果 | 五年以下 | high |
| 65 | `criminal-law-2020-a334之一-p0-root-1248` | 334之一/p0/root | corrected | penalty / 未标明 | 违反国家有关规定，非法采集我国人类遗传资源或者非法运送、邮寄、携带我国人类遗传资源材料出境 | 三年以下 | high |
| 66 | `criminal-law-2020-a334之一-p0-root-1249` | 334之一/p0/root | corrected | penalty / 未标明 | 违反国家有关规定，非法采集我国人类遗传资源或者非法运送、邮寄、携带我国人类遗传资源材料出境，情节特别严重 | 三年以上七年以下 | high |
| 67 | `criminal-law-2020-a335-p0-root-1250` | 335/p0/root | corrected | penalty / 医务人员 | 由于严重不负责任，造成就诊人死亡或者严重损害就诊人身体健康 | 三年以下 | high |
| 68 | `criminal-law-2020-a336-p0-root-1251` | 336/p0/root | corrected | penalty / 未取得医生执业资格的人 | 非法行医 | 三年以下 | high |
| 69 | `criminal-law-2020-a336-p0-root-1252` | 336/p0/root | corrected | penalty / 未取得医生执业资格的人 | 非法行医，严重损害就诊人身体健康 | 三年以上十年以下 | high |
| 70 | `criminal-law-2020-a336-p0-root-1253` | 336/p0/root | corrected | penalty / 未取得医生执业资格的人 | 非法行医，造成就诊人死亡 | 十年以上 | high |
| 71 | `criminal-law-2020-a336-p1-root-1254` | 336/p1/root | corrected | penalty / 未取得医生执业资格的人 | 擅自为他人进行节育复通手术、假节育手术、终止妊娠手术或者摘取宫内节育器 | 三年以下 | high |
| 72 | `criminal-law-2020-a336-p1-root-1255` | 336/p1/root | corrected | penalty / 未取得医生执业资格的人 | 擅自为他人进行节育复通手术、假节育手术、终止妊娠手术或者摘取宫内节育器，严重损害就诊人身体健康 | 三年以上十年以下 | high |
| 73 | `criminal-law-2020-a336-p1-root-1256` | 336/p1/root | corrected | penalty / 未取得医生执业资格的人 | 擅自为他人进行节育复通手术、假节育手术、终止妊娠手术或者摘取宫内节育器，造成就诊人死亡 | 十年以上 | high |
| 74 | `criminal-law-2020-a336之一-p0-root-1257` | 336之一/p0/root | corrected | penalty / 未标明 | 将基因编辑、克隆的人类胚胎植入人体或者动物体内，或者将基因编辑、克隆的动物胚胎植入人体内 | 三年以下 | high |
| 75 | `criminal-law-2020-a336之一-p0-root-1258` | 336之一/p0/root | corrected | penalty / 未标明 | 将基因编辑、克隆的人类胚胎植入人体或者动物体内，或者将基因编辑、克隆的动物胚胎植入人体内，情节特别严重 | 三年以上七年以下 | high |
| 76 | `criminal-law-2020-a337-p0-root-1259` | 337/p0/root | corrected | penalty / 未标明 | 违反有关动植物防疫、检疫的国家规定，引起重大动植物疫情或者有引起重大动植物疫情危险 | 三年以下 | high |
| 77 | `criminal-law-2020-a337-p1-root-1260` | 337/p1/root | corrected | penalty / 单位 | 单位犯妨害动植物防疫、检疫罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前款的规定处罚 | 三年以下 | high |
| 78 | `criminal-law-2020-a338-p0-root-1261` | 338/p0/root | corrected | penalty / 未标明 | 违反国家规定，排放、倾倒或者处置有放射性的废物、含传染病病原体的废物、有毒物质或者其他有害物质 | 三年以下 | high |
| 79 | `criminal-law-2020-a338-p0-root-1262` | 338/p0/root | corrected | penalty / 未标明 | 违反国家规定，排放、倾倒或者处置有放射性的废物、含传染病病原体的废物、有毒物质或者其他有害物质，情节严重 | 三年以上七年以下 | high |
| 80 | `criminal-law-2020-a338-p0-root-1263` | 338/p0/root | corrected | penalty / 未标明 | 违反国家规定，排放、倾倒或者处置有放射性的废物、含传染病病原体的废物、有毒物质或者其他有害物质，有本法列举的情形之一 | 七年以上 | high |
| 81 | `criminal-law-2020-a338-p1-一-1264` | 338/p1/一 | corrected | penalty / 未标明 | 在饮用水水源保护区、自然保护地核心保护区等依法确定的重点保护区域排放、倾倒、处置有放射性的废物、含传染病病原体的废物、有毒物质 | 七年以上 | high |
| 82 | `criminal-law-2020-a338-p2-二-1265` | 338/p2/二 | corrected | penalty / 未标明 | 向国家确定的重要江河、湖泊水域排放、倾倒、处置有放射性的废物、含传染病病原体的废物、有毒物质 | 七年以上 | high |
| 83 | `criminal-law-2020-a338-p3-三-1266` | 338/p3/三 | corrected | penalty / 未标明 | 致使大量永久基本农田基本功能丧失或者遭受永久性破坏 | 七年以上 | high |
| 84 | `criminal-law-2020-a338-p4-四-1267` | 338/p4/四 | corrected | penalty / 未标明 | 致使多人重伤、严重疾病，或者致人严重残疾、死亡 | 七年以上 | high |
| 85 | `criminal-law-2020-a338-p5-root-1268` | 338/p5/root | corrected | procedure / 未标明 | 有前款污染环境行为，同时构成其他犯罪的，依照处罚较重的规定定罪处罚 | — | high |
| 86 | `criminal-law-2020-a339-p0-root-1269` | 339/p0/root | corrected | penalty / 未标明 | 违反国家规定，将境外的固体废物进境倾倒、堆放、处置 | 五年以下 | high |
| 87 | `criminal-law-2020-a339-p0-root-1270` | 339/p0/root | corrected | penalty / 未标明 | 违反国家规定，将境外的固体废物进境倾倒、堆放、处置，造成重大环境污染事故，致使公私财产遭受重大损失或者严重危害人体健康 | 五年以上十年以下 | high |
| 88 | `criminal-law-2020-a339-p0-root-1271` | 339/p0/root | corrected | penalty / 未标明 | 违反国家规定，将境外的固体废物进境倾倒、堆放、处置，后果特别严重 | 十年以上 | high |
| 89 | `criminal-law-2020-a339-p1-root-1272` | 339/p1/root | corrected | penalty / 未标明 | 未经国务院有关主管部门许可，擅自进口固体废物用作原料 | 五年以下 | high |
| 90 | `criminal-law-2020-a339-p1-root-1273` | 339/p1/root | corrected | penalty / 未标明 | 未经国务院有关主管部门许可，擅自进口固体废物用作原料，后果特别严重 | 五年以上十年以下 | high |
| 91 | `criminal-law-2020-a339-p2-root-1274` | 339/p2/root | corrected | procedure / 未标明 | 以原料利用为名，进口不能用作原料的固体废物、液态废物和气态废物，依照本法第一百五十二条第二款、第三款的规定定罪处罚 | — | high |
| 92 | `criminal-law-2020-a340-p0-root-1275` | 340/p0/root | corrected | penalty / 未标明 | 违反保护水产资源法规，在禁渔区、禁渔期或者使用禁用的工具、方法捕捞水产品 | 三年以下 | high |
| 93 | `criminal-law-2020-a341-p0-root-1276` | 341/p0/root | corrected | penalty / 未标明 | 非法猎捕、杀害国家重点保护的珍贵、濒危野生动物，或者非法收购、运输、出售国家重点保护的珍贵、濒危野生动物及其制品 | 五年以下 | high |
| 94 | `criminal-law-2020-a341-p0-root-1277` | 341/p0/root | corrected | penalty / 未标明 | 非法猎捕、杀害国家重点保护的珍贵、濒危野生动物，或者非法收购、运输、出售国家重点保护的珍贵、濒危野生动物及其制品，情节严重 | 五年以上十年以下 | high |
| 95 | `criminal-law-2020-a341-p0-root-1278` | 341/p0/root | corrected | penalty / 未标明 | 非法猎捕、杀害国家重点保护的珍贵、濒危野生动物，或者非法收购、运输、出售国家重点保护的珍贵、濒危野生动物及其制品，情节特别严重 | 十年以上 | high |
| 96 | `criminal-law-2020-a341-p1-root-1279` | 341/p1/root | corrected | penalty / 未标明 | 违反狩猎法规，在禁猎区、禁猎期或者使用禁用的工具、方法进行狩猎 | 三年以下 | high |
| 97 | `criminal-law-2020-a341-p2-root-1280` | 341/p2/root | corrected | procedure / 未标明 | 违反野生动物保护管理法规，以食用为目的非法猎捕、收购、运输、出售第一款规定以外的在野外环境自然生长繁殖的陆生野生动物 | — | high |
| 98 | `criminal-law-2020-a342-p0-root-1281` | 342/p0/root | corrected | penalty / 未标明 | 违反土地管理法规，非法占用耕地、林地等农用地，改变被占用土地用途 | 五年以下 | high |
| 99 | `criminal-law-2020-a342之一-p0-root-1282` | 342之一/p0/root | corrected | penalty / 未标明 | 违反自然保护地管理法规，在国家公园、国家级自然保护区进行开垦、开发活动或者修建建筑物 | 五年以下 | high |
| 100 | `criminal-law-2020-a342之一-p1-root-1283` | 342之一/p1/root | corrected | procedure / 未标明 | 有前款破坏自然保护地行为，同时构成其他犯罪的，依照处罚较重的规定定罪处罚 | — | high |

## 七、校验与限制

- JSONL共100行，`norm_id` 100/100唯一且与输入顺序一致；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 99个corrected行的模板与applicability成对且字段完整；rejected行修正对象为null。所有非空继承目标均存在于 inventory，且无自引用。
- 本轮只复核分配的100个实例，不推断全库错误率；未修改inventory、黄金集、源码或Lean文件。
