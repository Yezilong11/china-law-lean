# norm-c124 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c124.jsonl](<reviews/round2/norm-review/slices-compact/norm-c124.jsonl>) 全部 **100** 个实例，norm_id 唯一。
- 原文依据：[criminal-law-2020.json](<data/normalized/criminal-law-2020.json>) 第二百七十二条第三款至第二百九十二条；逐条核对相应条文与连续 span。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 中对应 template、applicability、span、inherited_from、table；compact 切片与 inventory 字段一致。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 缺陷不直接涉及本切片，但本片同样存在规制对象替代主体、动作残片、条件丢失和阶段误判；skipped-fragments 中刑法2020的27个隔离碎片均属第452条附件一、二，不在本切片范围。
- 官方来源：国家法律法规数据库《中华人民共和国刑法》<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92>。本轮以仓内2020年 normalized 文本为准，不倒灌后续修正案。

## 二、复核口径

1. **模态**：犯罪构成用 `prohibition`；刑罚档、从重处罚和单位责任用 `penalty`；仅规定“依照……定罪处罚/处罚”的转引用 `effect`；“可以减轻或者免除处罚”保留为 `permission`。
2. **主体**：国家、法律、公司、劳动者、人民代表大会、工作人员等语境名词或相对方不得替代实际行为主体；原文未明示时保守记“未标明”，单位责任保留复合主体。
3. **动作与后果**：action_key 去除条号、项号、整句处罚和连接词残片；行为进入 action_key，刑期、罚金、退赔、定罪转引进入 consequence。
4. **阶段**：本片均为具体犯罪构成、定罪量刑、竞合处断或单位刑罚责任，统一使用现有枚举 `decision`；不把对象自身的执行职务误作规范阶段。
5. **条件与例外**：数额、情节、结果、主观目的、责令改正、公诉前支付等构成要件进入 conditions；“除判令退赔外”不是免除刑责的例外，保留在 consequence。
6. **时间**：原 `time_scope` 中的“三年/五年/十年”等均为刑期，全部清空；程序时点保留在 conditions。本片无独立生效期或规范适用期间。
7. **继承**：刑罚档直接继承基础犯罪，不串联上一档；并列分项直接继承主款，不串联上一项；单位责任和竞合处断继承其明确指涉的前款/前三款语境。
8. **拆分/合并/拒绝**：保留主干与分项的关联实例；拒绝第280条之一同 span 的重复抽取 root-1015，由 root-1014 完整承载。未把列表分项合并丢弃。

## 三、总体统计

| 指标 | 数量 |
|---|---:|
| 实例总数 | 100 |
| confirmed_correct | 0 |
| corrected | 99 |
| rejected | 1 |
| needs_legal_review | 0 |
| quote 需纠正 | 0 |
| actor_role 需纠正 | 77 |
| 原 time_scope 需清空 | 56 |
| inherited_from 需重建 | 54 |
| confidence=high | 100 |

纠正后模态分布：

| modality | 数量 |
|---|---:|
| prohibition | 46 |
| penalty | 33 |
| effect | 18 |
| permission | 2 |

## 四、关键裁决

1. **重复实例拒绝**：`criminal-law-2020-a280之一-p0-root-1015` 与 root-1014 的 quote、span 完全相同；原抽取分别误作 permission 与 duty。拒绝 root-1015，root-1014 修正为 `prohibition/未标明/decision`。
2. **刑罚期限纠偏**：所有“三年以下/五年以上/十年以上”等刑期均从 time_scope 移入 consequence；本片 time_scope 全部为空。
3. **主体纠偏**：第273条为直接责任人员；第276条之一为负有支付劳动报酬义务的单位或者个人；第286条之一为网络服务提供者；第290、291、292条按首要分子/其他积极参加者/复合主体分别绑定；其余未明示主体保持未标明。
4. **动作纠偏**：删除条号、项号及整句处罚拼接；第280条第二款“可以用于证明身份”不再误作 permission；第289条“除判令退赔外”不再误作例外。
5. **条件恢复**：第286条之一、第287条之一、第292条主干分别展开四项、三项、四项择一情形；分项再继承主款共同条件。
6. **继承重建**：清除第291条之一第二款对第一款加重档的污染；第287条之一三个并列项和第292条三个并列项均直接继承主款，不串联上一项。

## 五、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见同目录 [norm-c124.jsonl](<reviews/round2/norm-review/results/norm-c124.jsonl>)。

| # | norm_id | verdict | modality | actor_role | action_key | inherited_from 数 | confidence |
|---:|---|---|---|---|---|---:|---|
| 1 | `criminal-law-2020-a272-p2-root-984` | corrected | permission | 公司、企业或者其他单位的工作人员 | 减轻或者免除处罚 | 1 | high |
| 2 | `criminal-law-2020-a273-p0-root-985` | corrected | prohibition | 直接责任人员 | 挪用用于救灾、抢险、防汛、优抚、扶贫、移民、救济款物 | 0 | high |
| 3 | `criminal-law-2020-a273-p0-root-986` | corrected | penalty | 直接责任人员 | 对挪用特定款物犯罪，在情节特别严重时判处刑罚 | 1 | high |
| 4 | `criminal-law-2020-a274-p0-root-987` | corrected | prohibition | 未标明 | 敲诈勒索公私财物 | 0 | high |
| 5 | `criminal-law-2020-a274-p0-root-988` | corrected | penalty | 未标明 | 对敲诈勒索犯罪，在数额巨大或者有其他严重情节时判处刑罚 | 1 | high |
| 6 | `criminal-law-2020-a274-p0-root-989` | corrected | penalty | 未标明 | 对敲诈勒索犯罪，在数额特别巨大或者有其他特别严重情节时判处刑罚 | 1 | high |
| 7 | `criminal-law-2020-a275-p0-root-990` | corrected | prohibition | 未标明 | 故意毁坏公私财物 | 0 | high |
| 8 | `criminal-law-2020-a275-p0-root-991` | corrected | penalty | 未标明 | 对故意毁坏公私财物犯罪，在数额巨大或者有其他特别严重情节时判处刑罚 | 1 | high |
| 9 | `criminal-law-2020-a276-p0-root-992` | corrected | prohibition | 未标明 | 毁坏机器设备、残害耕畜或者以其他方法破坏生产经营 | 0 | high |
| 10 | `criminal-law-2020-a276-p0-root-993` | corrected | penalty | 未标明 | 对破坏生产经营犯罪，在情节严重时判处刑罚 | 1 | high |
| 11 | `criminal-law-2020-a276之一-p0-root-994` | corrected | prohibition | 负有支付劳动报酬义务的单位或者个人 | 逃避支付或者有能力支付而不支付劳动者的劳动报酬 | 0 | high |
| 12 | `criminal-law-2020-a276之一-p0-root-995` | corrected | penalty | 负有支付劳动报酬义务的单位或者个人 | 对拒不支付劳动报酬犯罪，在造成严重后果时判处刑罚 | 1 | high |
| 13 | `criminal-law-2020-a276之一-p1-root-996` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 对犯拒不支付劳动报酬罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员 | 2 | high |
| 14 | `criminal-law-2020-a276之一-p2-root-997` | corrected | permission | 实施前两款行为的单位或者个人 | 减轻或者免除处罚 | 3 | high |
| 15 | `criminal-law-2020-a277-p0-root-998` | corrected | prohibition | 未标明 | 以暴力、威胁方法阻碍国家机关工作人员依法执行职务 | 0 | high |
| 16 | `criminal-law-2020-a277-p1-root-999` | corrected | effect | 未标明 | 以暴力、威胁方法阻碍全国人民代表大会和地方各级人民代表大会代表依法执行代表职务 | 1 | high |
| 17 | `criminal-law-2020-a277-p2-root-1000` | corrected | effect | 未标明 | 在自然灾害和突发事件中，以暴力、威胁方法阻碍红十字会工作人员依法履行职责 | 1 | high |
| 18 | `criminal-law-2020-a277-p3-root-1001` | corrected | effect | 未标明 | 故意阻碍国家安全机关、公安机关依法执行国家安全工作任务 | 1 | high |
| 19 | `criminal-law-2020-a277-p4-root-1002` | corrected | prohibition | 未标明 | 暴力袭击正在依法执行职务的人民警察 | 0 | high |
| 20 | `criminal-law-2020-a277-p4-root-1003` | corrected | penalty | 未标明 | 使用枪支、管制刀具或者以驾驶机动车撞击等手段袭击人民警察 | 1 | high |
| 21 | `criminal-law-2020-a278-p0-root-1004` | corrected | prohibition | 未标明 | 煽动群众暴力抗拒国家法律、行政法规实施 | 0 | high |
| 22 | `criminal-law-2020-a278-p0-root-1005` | corrected | penalty | 未标明 | 对煽动暴力抗拒法律、行政法规实施犯罪，在造成严重后果时判处刑罚 | 1 | high |
| 23 | `criminal-law-2020-a279-p0-root-1006` | corrected | prohibition | 未标明 | 冒充国家机关工作人员招摇撞骗 | 0 | high |
| 24 | `criminal-law-2020-a279-p0-root-1007` | corrected | penalty | 未标明 | 对招摇撞骗犯罪，在情节严重时判处刑罚 | 1 | high |
| 25 | `criminal-law-2020-a279-p1-root-1008` | corrected | penalty | 未标明 | 冒充人民警察招摇撞骗 | 2 | high |
| 26 | `criminal-law-2020-a280-p0-root-1009` | corrected | prohibition | 未标明 | 伪造、变造、买卖或者盗窃、抢夺、毁灭国家机关的公文、证件、印章 | 0 | high |
| 27 | `criminal-law-2020-a280-p0-root-1010` | corrected | penalty | 未标明 | 对伪造、变造、买卖、盗窃、抢夺、毁灭国家机关公文、证件、印章犯罪，在情节严重时判处刑罚 | 1 | high |
| 28 | `criminal-law-2020-a280-p1-root-1011` | corrected | prohibition | 未标明 | 伪造公司、企业、事业单位、人民团体的印章 | 0 | high |
| 29 | `criminal-law-2020-a280-p2-root-1012` | corrected | prohibition | 未标明 | 伪造、变造、买卖居民身份证、护照、社会保障卡、驾驶证等依法可以用于证明身份的证件 | 0 | high |
| 30 | `criminal-law-2020-a280-p2-root-1013` | corrected | penalty | 未标明 | 对伪造、变造、买卖身份证件犯罪，在情节严重时判处刑罚 | 1 | high |
| 31 | `criminal-law-2020-a280之一-p0-root-1014` | corrected | prohibition | 未标明 | 在依照国家规定应当提供身份证明的活动中，使用伪造、变造的或者盗用他人的身份证件 | 0 | high |
| 32 | `criminal-law-2020-a280之一-p0-root-1015` | rejected | — | — | 同 span 重复，并入 root-1014 | — | high |
| 33 | `criminal-law-2020-a280之一-p1-root-1016` | corrected | effect | 未标明 | 使用伪造、变造的或者盗用他人的身份证件 | 1 | high |
| 34 | `criminal-law-2020-a280之二-p0-root-1017` | corrected | prohibition | 未标明 | 盗用、冒用他人身份，顶替他人取得高等学历教育入学资格、公务员录用资格或者就业安置待遇 | 0 | high |
| 35 | `criminal-law-2020-a280之二-p1-root-1018` | corrected | penalty | 组织、指使他人实施前款行为的人 | 组织、指使他人实施前款行为 | 1 | high |
| 36 | `criminal-law-2020-a280之二-p2-root-1019` | corrected | effect | 国家工作人员 | 有前两款行为，又构成其他犯罪 | 2 | high |
| 37 | `criminal-law-2020-a281-p0-root-1020` | corrected | prohibition | 未标明 | 非法生产、买卖人民警察制式服装、车辆号牌等专用标志、警械 | 0 | high |
| 38 | `criminal-law-2020-a281-p1-root-1021` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 对犯非法生产、买卖警用装备罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员 | 1 | high |
| 39 | `criminal-law-2020-a282-p0-root-1022` | corrected | prohibition | 未标明 | 以窃取、刺探、收买方法非法获取国家秘密 | 0 | high |
| 40 | `criminal-law-2020-a282-p0-root-1023` | corrected | penalty | 未标明 | 对非法获取国家秘密犯罪，在情节严重时判处刑罚 | 1 | high |
| 41 | `criminal-law-2020-a282-p1-root-1024` | corrected | prohibition | 未标明 | 非法持有属于国家绝密、机密的文件、资料或者其他物品 | 0 | high |
| 42 | `criminal-law-2020-a283-p0-root-1025` | corrected | prohibition | 未标明 | 非法生产、销售专用间谍器材或者窃听、窃照专用器材 | 0 | high |
| 43 | `criminal-law-2020-a283-p0-root-1026` | corrected | penalty | 未标明 | 对非法生产、销售间谍专用器材犯罪，在情节严重时判处刑罚 | 1 | high |
| 44 | `criminal-law-2020-a283-p1-root-1027` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 对犯非法生产、销售间谍专用器材罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员 | 2 | high |
| 45 | `criminal-law-2020-a284-p0-root-1028` | corrected | prohibition | 未标明 | 非法使用窃听、窃照专用器材 | 0 | high |
| 46 | `criminal-law-2020-a284之一-p0-root-1029` | corrected | prohibition | 未标明 | 在法律规定的国家考试中组织作弊 | 0 | high |
| 47 | `criminal-law-2020-a284之一-p0-root-1030` | corrected | penalty | 未标明 | 对组织考试作弊犯罪，在情节严重时判处刑罚 | 1 | high |
| 48 | `criminal-law-2020-a284之一-p1-root-1031` | corrected | effect | 为他人实施考试作弊犯罪提供帮助的人 | 为他人实施前款犯罪提供作弊器材或者其他帮助 | 2 | high |
| 49 | `criminal-law-2020-a284之一-p2-root-1032` | corrected | effect | 非法出售或者提供考试试题、答案的人 | 为实施考试作弊行为，向他人非法出售或者提供第一款规定的考试的试题、答案 | 2 | high |
| 50 | `criminal-law-2020-a284之一-p3-root-1033` | corrected | prohibition | 未标明 | 代替他人或者让他人代替自己参加第一款规定的考试 | 1 | high |
| 51 | `criminal-law-2020-a285-p0-root-1034` | corrected | prohibition | 未标明 | 侵入国家事务、国防建设、尖端科学技术领域的计算机信息系统 | 0 | high |
| 52 | `criminal-law-2020-a285-p1-root-1035` | corrected | prohibition | 未标明 | 侵入前款规定以外的计算机信息系统，获取数据或者实施非法控制 | 1 | high |
| 53 | `criminal-law-2020-a285-p1-root-1036` | corrected | penalty | 未标明 | 对非法获取计算机信息系统数据或者实施非法控制犯罪，在情节特别严重时判处刑罚 | 1 | high |
| 54 | `criminal-law-2020-a285-p2-root-1037` | corrected | effect | 提供侵入、非法控制计算机信息系统程序、工具的人 | 提供专门用于侵入、非法控制计算机信息系统的程序、工具，或者明知他人违法犯罪而为其提供程序、工具 | 2 | high |
| 55 | `criminal-law-2020-a285-p3-root-1038` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 对犯前三款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员 | 4 | high |
| 56 | `criminal-law-2020-a286-p0-root-1039` | corrected | prohibition | 未标明 | 对计算机信息系统功能进行删除、修改、增加、干扰 | 0 | high |
| 57 | `criminal-law-2020-a286-p0-root-1040` | corrected | penalty | 未标明 | 对破坏计算机信息系统功能犯罪，在后果特别严重时判处刑罚 | 1 | high |
| 58 | `criminal-law-2020-a286-p1-root-1041` | corrected | effect | 未标明 | 对计算机信息系统中存储、处理或者传输的数据和应用程序进行删除、修改、增加 | 2 | high |
| 59 | `criminal-law-2020-a286-p2-root-1042` | corrected | effect | 未标明 | 故意制作、传播计算机病毒等破坏性程序 | 2 | high |
| 60 | `criminal-law-2020-a286-p3-root-1043` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 对犯前三款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员 | 4 | high |
| 61 | `criminal-law-2020-a286之一-p0-root-1044` | corrected | prohibition | 网络服务提供者 | 不履行信息网络安全管理义务，经监管部门责令改正而拒不改正并发生法定情形 | 0 | high |
| 62 | `criminal-law-2020-a286之一-p1-一-1045` | corrected | prohibition | 网络服务提供者 | 致使违法信息大量传播 | 1 | high |
| 63 | `criminal-law-2020-a286之一-p2-二-1046` | corrected | prohibition | 网络服务提供者 | 致使用户信息泄露 | 1 | high |
| 64 | `criminal-law-2020-a286之一-p3-三-1047` | corrected | prohibition | 网络服务提供者 | 致使刑事案件证据灭失 | 1 | high |
| 65 | `criminal-law-2020-a286之一-p4-四-1048` | corrected | prohibition | 网络服务提供者 | 有其他严重情节 | 1 | high |
| 66 | `criminal-law-2020-a286之一-p5-root-1049` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 对犯拒不履行信息网络安全管理义务罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员 | 5 | high |
| 67 | `criminal-law-2020-a286之一-p6-root-1050` | corrected | effect | 实施前两款行为的人或者单位 | 有前两款行为，同时构成其他犯罪 | 6 | high |
| 68 | `criminal-law-2020-a287-p0-root-1051` | corrected | effect | 未标明 | 利用计算机实施金融诈骗、盗窃、贪污、挪用公款、窃取国家秘密或者其他犯罪 | 0 | high |
| 69 | `criminal-law-2020-a287之一-p0-root-1052` | corrected | prohibition | 未标明 | 利用信息网络实施设立违法犯罪网站、通讯群组、发布违法犯罪信息等行为 | 0 | high |
| 70 | `criminal-law-2020-a287之一-p1-一-1053` | corrected | prohibition | 未标明 | 设立用于实施违法犯罪活动的网站、通讯群组 | 1 | high |
| 71 | `criminal-law-2020-a287之一-p2-二-1054` | corrected | prohibition | 未标明 | 发布违禁物品、管制物品或者其他违法犯罪信息 | 1 | high |
| 72 | `criminal-law-2020-a287之一-p3-三-1055` | corrected | prohibition | 未标明 | 为实施诈骗等违法犯罪活动发布信息 | 1 | high |
| 73 | `criminal-law-2020-a287之一-p4-root-1056` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 对犯非法利用信息网络罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员 | 4 | high |
| 74 | `criminal-law-2020-a287之一-p5-root-1057` | corrected | effect | 实施前两款行为的人或者单位 | 有前两款行为，同时构成其他犯罪 | 5 | high |
| 75 | `criminal-law-2020-a287之二-p0-root-1058` | corrected | prohibition | 未标明 | 为他人利用信息网络实施犯罪提供技术支持或者帮助 | 0 | high |
| 76 | `criminal-law-2020-a287之二-p1-root-1059` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 对犯帮助信息网络犯罪活动罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员 | 1 | high |
| 77 | `criminal-law-2020-a287之二-p2-root-1060` | corrected | effect | 实施前两款行为的人或者单位 | 有前两款行为，同时构成其他犯罪 | 2 | high |
| 78 | `criminal-law-2020-a288-p0-root-1061` | corrected | prohibition | 未标明 | 擅自设置、使用无线电台（站）或者擅自使用无线电频率，干扰无线电通讯秩序 | 0 | high |
| 79 | `criminal-law-2020-a288-p0-root-1062` | corrected | penalty | 未标明 | 对扰乱无线电通讯管理秩序犯罪，在情节特别严重时判处刑罚 | 1 | high |
| 80 | `criminal-law-2020-a288-p1-root-1063` | corrected | penalty | 单位及其直接负责的主管人员和其他直接责任人员 | 对犯扰乱无线电通讯管理秩序罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员 | 2 | high |
| 81 | `criminal-law-2020-a289-p0-root-1064` | corrected | effect | 未标明 | 聚众“打砸抢” | 0 | high |
| 82 | `criminal-law-2020-a289-p0-root-1065` | corrected | effect | 首要分子 | 毁坏或者抢走公私财物 | 1 | high |
| 83 | `criminal-law-2020-a290-p0-root-1066` | corrected | prohibition | 首要分子 | 聚众扰乱社会秩序 | 0 | high |
| 84 | `criminal-law-2020-a290-p0-root-1067` | corrected | penalty | 其他积极参加者 | 对聚众扰乱社会秩序的其他积极参加者判处刑罚 | 1 | high |
| 85 | `criminal-law-2020-a290-p1-root-1068` | corrected | prohibition | 首要分子 | 聚众冲击国家机关 | 0 | high |
| 86 | `criminal-law-2020-a290-p1-root-1069` | corrected | penalty | 其他积极参加者 | 对聚众冲击国家机关的其他积极参加者判处刑罚 | 1 | high |
| 87 | `criminal-law-2020-a290-p2-root-1070` | corrected | prohibition | 未标明 | 多次扰乱国家机关工作秩序 | 0 | high |
| 88 | `criminal-law-2020-a290-p3-root-1071` | corrected | effect | 未标明 | 多次组织、资助他人非法聚集，扰乱社会秩序 | 1 | high |
| 89 | `criminal-law-2020-a291-p0-root-1072` | corrected | prohibition | 首要分子 | 聚众扰乱公共场所秩序、堵塞交通或者破坏交通秩序、抗拒阻碍治安管理工作人员执行职务 | 0 | high |
| 90 | `criminal-law-2020-a291之一-p0-root-1073` | corrected | prohibition | 未标明 | 投放虚假危险物质、编造或者传播恐怖信息 | 0 | high |
| 91 | `criminal-law-2020-a291之一-p0-root-1074` | corrected | penalty | 未标明 | 对投放虚假危险物质、编造传播恐怖信息犯罪，在造成严重后果时判处刑罚 | 1 | high |
| 92 | `criminal-law-2020-a291之一-p1-root-1075` | corrected | prohibition | 未标明 | 编造并传播虚假险情、疫情、灾情、警情 | 0 | high |
| 93 | `criminal-law-2020-a291之一-p1-root-1076` | corrected | penalty | 未标明 | 对编造传播虚假险情、疫情、灾情、警情犯罪，在造成严重后果时判处刑罚 | 1 | high |
| 94 | `criminal-law-2020-a291之二-p0-root-1077` | corrected | prohibition | 未标明 | 从建筑物或者其他高空抛掷物品 | 0 | high |
| 95 | `criminal-law-2020-a291之二-p1-root-1078` | corrected | effect | 未标明 | 有前款行为，同时构成其他犯罪 | 1 | high |
| 96 | `criminal-law-2020-a292-p0-root-1079` | corrected | prohibition | 首要分子和其他积极参加者 | 聚众斗殴 | 0 | high |
| 97 | `criminal-law-2020-a292-p0-root-1080` | corrected | penalty | 首要分子和其他积极参加者 | 对实施加重情形的聚众斗殴的首要分子和其他积极参加者判处刑罚 | 1 | high |
| 98 | `criminal-law-2020-a292-p1-一-1081` | corrected | prohibition | 首要分子和其他积极参加者 | 多次聚众斗殴 | 2 | high |
| 99 | `criminal-law-2020-a292-p2-二-1082` | corrected | prohibition | 首要分子和其他积极参加者 | 聚众斗殴人数多、规模大、社会影响恶劣 | 2 | high |
| 100 | `criminal-law-2020-a292-p3-三-1083` | corrected | prohibition | 首要分子和其他积极参加者 | 在公共场所或者交通要道聚众斗殴，造成社会秩序严重混乱 | 2 | high |

## 六、完整性与边界

- 已机器验证：输入100行、输出100行，norm_id 集合完全一致且无重复；每行包含要求的九个字段。
- 100/100 quote 与 normalized 条文连续原文逐字一致；全部 `region=main`、`table={}`，因此 `corrected_quote` 均为 null。
- 本片无需恢复 skipped fragment，无需表格重建；第292条第（四）项仅作为第（三）项所在主款的完整法定条件引用，不新增输出实例。
- 未修改 inventory、黄金集、normalized 原文、源码或 Lean 文件；仅写入本报告与同名 JSONL 结果。
