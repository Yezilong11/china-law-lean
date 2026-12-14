# norm-c112 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c112.jsonl](../slices-compact/norm-c112.jsonl) 全部 **100** 个实例，norm_id 为 `criminal-law-2009-a369-p0-root-1101` 至 `criminal-law-2009-a400-p1-root-1200`，覆盖《刑法》（2009）第369—400条。逐条读取了 [normalized 条文](../../../../data/normalized/criminal-law-2009.json) 与 [inventory_v2.json](../../../../data/semantic/inventory_v2.json) 对应记录。
- 原文校验：100/100 的 compact quote 与 inventory `span.quote` 一致，并且是对应条文 `[start:end]` 的连续原文；因此 `corrected_quote` 全部为 `null`。100条均为 `region=main`、`table={}`，不存在表格重建或附件恢复问题。
- 版本口径：只按仓内 2009 年 normalized 文本复核，不把后续修正案内容倒灌到本切片；历史现行效力问题不在本轮范围内。
- 专家材料：已读取 [major-defects.md](../../../legal-experts/major-defects.md)/[major-defects.json](../../../legal-experts/major-defects.json) 与 [skipped-fragments.md](../../../legal-experts/skipped-fragments.md)/[skipped-fragments.json](../../../legal-experts/skipped-fragments.json)。major 两项分别针对劳动合同法第80—95条、立法法第111条，不直接涉及本切片；本报告沿用其“规制对象不得替代主体、动作不得为条号或整句残片、触发条件不得丢失、枚举/加重档应继承实际主干”的口径。skipped-fragments 所列刑法2009的27个碎片位于第452条附件一、二，不在第369—400条范围。
- 官方来源：全国人大法律法规数据库《中华人民共和国刑法》<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=2c909fdd678bf17901678bf6922504bf>。

## 二、判定口径

1. **模态**：规定犯罪构成并配置刑罚的主句、刑档、从重处罚为 `penalty`；“是……罪/以……论/不是行贿”等罪名定义或法律拟制为 `definition`；单位责任、依照其他条文定罪处罚、竞合择重、本法另有规定为 `procedure`；境外存款申报为 `duty`；情节较轻时行政处分为 `liability`；责令说明来源为 `permission`。
2. **主体**：只填实际行为人/受罚主体。国家工作人员、司法工作人员、单位、首要分子、其他参加者等按条文识别；“国家”“法律”“司法机关”等规制语境或处罚机关不得替代犯罪主体。第395条“可以责令说明来源”省略权力主体，按刑事司法职能推为“司法机关”，置信度标为 medium。
3. **动作与后果**：`action_key` 去除条号、项号、整句自指和刑罚拼接；完整原文留在 `action_text`。处刑、罚金、没收财产、追缴、从重、行政处分、参照处罚写入 `consequence`。分则条款均表示犯罪与刑罚的一般法律评价，stage 统一为 `general`。
4. **条件与继承**：身份、目的、明知、手段、数额、危害结果、加重情节进入 conditions。加重档继承基本档；单位条款继承被援引全部刑档；不同主体档（首要分子/其他参加者）和不继承的独立档不串联。第383条累计数额规则继承全部数额档；第386、393、394、399条转致条款按实际援引范围继承。
5. **时间**：刑期写入 time_scope 并保留“以上/以下”边界；无期、死刑单独保留。“战时”“超过三个月”“被追诉前”等是适用条件，不是 time_scope。
6. **例外**：本切片无“但书/除外”型实体例外。第397条两款“本法另有规定的，依照规定”保留独立 `procedure` 实例，以 `priority=exception` 标识，删除整句自指式 exceptions，并分别继承对应两款刑档。
7. **拆分/合并/拒绝**：保留同一犯罪的不同数额档、情节档、主体档及独立义务/权限；将省略的基本行为、数额条件和转致范围通过 conditions 与 inherited_from 补全。100条的源跨度均可承载独立规范；原动作键中的残片均在原实例内修复，无必须拒绝的纯结构或重复实例，故不拒绝、不新增行。第383条1144与第384条1148含复合法律效果，按现有单行模板完整保留，并在证据中说明；若下游要求原子规范，应在工程层拆成共享 span 的关联实例，而不是丢弃任一部分。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| 复核实例 | 100 | 100% |
| confirmed_correct | 0 | 0% |
| corrected | 100 | 100% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |

置信度：high **99**，medium **1**。medium 仅为第395条1173的责令主体推定；其余判断均可由本版本条文直接确定。

修正模态分布：`definition` 9，`duty` 1，`liability` 2，`penalty` 73，`permission` 1，`procedure` 14。
字段变化：主体 67 条，阶段 12 条，时间 67 条，继承 59 条。全部100条均重建动作键/条件或模态，故无 confirmed_correct。

## 四、拆分、合并与拒绝决定

- **保留拆分**：第369—381条的基本/加重档、第371条首要分子与其他参加者、第383条四个数额项及其加重/减免档、第384—390条各罪与刑档、第395条权限/义务/刑档/处分、第397—400条各款分别保留。
- **补全合并**：第383条1138、1140及第390条1164的“可以并处没收财产”不另立 permission，恢复为完整刑罚；1144、1165、1169的“可以减轻/免除处罚”按刑罚裁量效果处理；1146、1177的行政处分以被处分人为主体。
- **转致继承**：1110→1105—1107；1123→1122；1137→1134—1136；1147→1137—1146；1154→1152、1153及1137—1147；1171→1170及1159—1165；1172→1134—1147；1180→1178—1179；1189→1187—1188；1195→1190—1194及1152—1153。
- **拒绝**：0条。原引文全部准确；动作键残片已原位修复，未发现同 span 重复、纯连接词、无独立规范谓语的枚举碎片或可安全删除的实例。
- **复合保留**：1144（刑罚减免＋行政处分）、1148（罪名定义＋基本刑罚）、1174（非法所得认定＋刑罚＋追缴）、1195（竞合择重）均在单行 corrected_template 中完整承载，未以拆分之名遗漏后果。

## 五、重点修复

- **模态**：71条由 other/permission/procedure/duty 等误标改为 penalty；罪名定义、单位责任、转致、竞合、申报义务、行政处分与说明来源权限分别归入 definition/procedure/duty/liability/permission。
- **主体**：纠正“国家”“法律”“主管机关”“人员”等泛化或错绑；第387、393、396条单位犯罪不再标“国家”；第399条民事/行政枉法裁判主体改为司法工作人员；第395条责令主体作中等置信度司法推定。
- **动作**：清除“第三百六十九条”等条号、“（三）个人”等项号、整句自指和刑罚拼接；将罪名认定、行为、条件、后果分离。
- **条件与继承**：加重档补回基本行为、数额与结果条件；第371条其他参加者保留完整共同前提；第383条清除“下列”占位并继承全部数额档；第397条例外不再重复整句 exception。
- **时间与quote/table**：精确记录“三年以下”“三年以上十年以下”“十年以上或者无期”“死刑”等边界；100/100 quote 准确，全部 table={}，无需 corrected_quote。

## 六、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见同目录 [norm-c112.jsonl](norm-c112.jsonl)。

| # | norm_id | 条/款/项 | verdict | modality | actor_role | action_key | time_scope | inherited | confidence |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | `criminal-law-2009-a369-p0-root-1101` | 369/p0 | corrected | penalty | 未标明 | 破坏武器装备、军事设施、军事通信 | 三年以下 | — | high |
| 2 | `criminal-law-2009-a369-p0-root-1102` | 369/p0 | corrected | penalty | 未标明 | 破坏重要武器装备、军事设施、军事通信 | 三年以上十年以下 | 1101 | high |
| 3 | `criminal-law-2009-a369-p0-root-1103` | 369/p0 | corrected | penalty | 未标明 | 破坏武器装备、军事设施、军事通信，情节特别严重 | 十年以上、无期或者死刑 | 1101、1102 | high |
| 4 | `criminal-law-2009-a369-p0-root-1104` | 369/p0 | corrected | penalty | 未标明 | 战时从重处罚 | — | 1101、1102、1103 | high |
| 5 | `criminal-law-2009-a370-p0-root-1105` | 370/p0 | corrected | penalty | 未标明 | 明知是不合格的武器装备、军事设施而提供给武装部队 | 五年以下 | — | high |
| 6 | `criminal-law-2009-a370-p0-root-1106` | 370/p0 | corrected | penalty | 未标明 | 明知是不合格的武器装备、军事设施而提供给武装部队，情节严重 | 五年以上十年以下 | 1105 | high |
| 7 | `criminal-law-2009-a370-p0-root-1107` | 370/p0 | corrected | penalty | 未标明 | 明知是不合格的武器装备、军事设施而提供给武装部队，情节特别严重 | 十年以上、无期或者死刑 | 1106 | high |
| 8 | `criminal-law-2009-a370-p1-root-1108` | 370/p1 | corrected | penalty | 未标明 | 过失犯前款罪，造成严重后果 | 三年以下 | 1105、1106、1107 | high |
| 9 | `criminal-law-2009-a370-p1-root-1109` | 370/p1 | corrected | penalty | 未标明 | 过失犯前款罪，造成特别严重后果 | 三年以上七年以下 | 1108 | high |
| 10 | `criminal-law-2009-a370-p2-root-1110` | 370/p2 | corrected | procedure | 单位 | 单位犯第一款罪 | — | 1105、1106、1107 | high |
| 11 | `criminal-law-2009-a371-p0-root-1111` | 371/p0 | corrected | penalty | 首要分子 | 聚众冲击军事禁区，严重扰乱军事禁区秩序 | 五年以上十年以下 | — | high |
| 12 | `criminal-law-2009-a371-p0-root-1112` | 371/p0 | corrected | penalty | 其他积极参加者 | 其他积极参加聚众冲击军事禁区 | 五年以下 | — | high |
| 13 | `criminal-law-2009-a371-p1-root-1113` | 371/p1 | corrected | penalty | 首要分子 | 聚众扰乱军事管理区秩序，情节严重，致使军事管理区工作无法进行，造成严重损失 | 三年以上七年以下 | — | high |
| 14 | `criminal-law-2009-a371-p1-root-1114` | 371/p1 | corrected | penalty | 其他积极参加者 | 其他积极参加聚众扰乱军事管理区秩序 | 三年以下 | — | high |
| 15 | `criminal-law-2009-a372-p0-root-1115` | 372/p0 | corrected | penalty | 未标明 | 冒充军人招摇撞骗 | 三年以下 | — | high |
| 16 | `criminal-law-2009-a372-p0-root-1116` | 372/p0 | corrected | penalty | 未标明 | 冒充军人招摇撞骗，情节严重 | 三年以上十年以下 | 1115 | high |
| 17 | `criminal-law-2009-a373-p0-root-1117` | 373/p0 | corrected | penalty | 未标明 | 煽动军人逃离部队或者明知是逃离部队的军人而雇用，情节严重 | 三年以下 | — | high |
| 18 | `criminal-law-2009-a374-p0-root-1118` | 374/p0 | corrected | penalty | 未标明 | 在征兵工作中徇私舞弊，接送不合格兵员，情节严重 | 三年以下 | — | high |
| 19 | `criminal-law-2009-a374-p0-root-1119` | 374/p0 | corrected | penalty | 未标明 | 在征兵工作中徇私舞弊，接送不合格兵员，造成特别严重后果 | 三年以上七年以下 | 1118 | high |
| 20 | `criminal-law-2009-a375-p0-root-1120` | 375/p0 | corrected | penalty | 未标明 | 伪造、变造、买卖或者盗窃、抢夺武装部队公文、证件、印章 | 三年以下 | — | high |
| 21 | `criminal-law-2009-a375-p0-root-1121` | 375/p0 | corrected | penalty | 未标明 | 伪造、变造、买卖或者盗窃、抢夺武装部队公文、证件、印章，情节严重 | 三年以上十年以下 | 1120 | high |
| 22 | `criminal-law-2009-a375-p1-root-1122` | 375/p1 | corrected | penalty | 未标明 | 非法生产、买卖武装部队制式服装、车辆号牌等专用标志，情节严重 | 三年以下 | — | high |
| 23 | `criminal-law-2009-a375-p2-root-1123` | 375/p2 | corrected | procedure | 单位 | 单位犯第二款罪 | — | 1122 | high |
| 24 | `criminal-law-2009-a376-p0-root-1124` | 376/p0 | corrected | penalty | 预备役人员 | 战时拒绝、逃避征召或者军事训练，情节严重 | 三年以下 | — | high |
| 25 | `criminal-law-2009-a376-p1-root-1125` | 376/p1 | corrected | penalty | 公民 | 战时拒绝、逃避服役，情节严重 | 二年以下 | — | high |
| 26 | `criminal-law-2009-a377-p0-root-1126` | 377/p0 | corrected | penalty | 未标明 | 战时故意向武装部队提供虚假敌情，造成严重后果 | 三年以上十年以下 | — | high |
| 27 | `criminal-law-2009-a377-p0-root-1127` | 377/p0 | corrected | penalty | 未标明 | 战时故意向武装部队提供虚假敌情，造成特别严重后果 | 十年以上或者无期 | 1126 | high |
| 28 | `criminal-law-2009-a378-p0-root-1128` | 378/p0 | corrected | penalty | 未标明 | 战时造谣惑众，扰乱军心 | 三年以下 | — | high |
| 29 | `criminal-law-2009-a378-p0-root-1129` | 378/p0 | corrected | penalty | 未标明 | 战时造谣惑众，扰乱军心，情节严重 | 三年以上十年以下 | 1128 | high |
| 30 | `criminal-law-2009-a379-p0-root-1130` | 379/p0 | corrected | penalty | 未标明 | 战时明知是逃离部队的军人而为其提供隐蔽处所、财物，情节严重 | 三年以下 | — | high |
| 31 | `criminal-law-2009-a380-p0-root-1131` | 380/p0 | corrected | penalty | 单位 | 战时拒绝或者故意延误军事订货，情节严重 | 五年以下 | — | high |
| 32 | `criminal-law-2009-a380-p0-root-1132` | 380/p0 | corrected | penalty | 单位 | 战时拒绝或者故意延误军事订货，造成严重后果 | 五年以上 | 1131 | high |
| 33 | `criminal-law-2009-a381-p0-root-1133` | 381/p0 | corrected | penalty | 未标明 | 战时拒绝军事征收、征用，情节严重 | 三年以下 | — | high |
| 34 | `criminal-law-2009-a382-p0-root-1134` | 382/p0 | corrected | definition | 国家工作人员 | 利用职务上的便利，侵吞、窃取、骗取或者以其他手段非法占有公共财物 | — | — | high |
| 35 | `criminal-law-2009-a382-p1-root-1135` | 382/p1 | corrected | definition | 受国家机关、国有公司、企业、事业单位、人民团体委托管理、经营国有财产的人员 | 利用职务上的便利，侵吞、窃取、骗取或者以其他手段非法占有国有财物 | — | 1134 | high |
| 36 | `criminal-law-2009-a382-p2-root-1136` | 382/p2 | corrected | definition | 与前两款所列人员勾结的人 | 与前两款所列人员勾结，伙同贪污 | — | 1134、1135 | high |
| 37 | `criminal-law-2009-a383-p0-root-1137` | 383/p0 | corrected | procedure | 犯贪污罪的人 | 根据情节轻重，分别依照下列规定处罚 | — | 1134、1135、1136 | high |
| 38 | `criminal-law-2009-a383-p1-一-1138` | 383/p1/一 | corrected | penalty | 个人 | 个人贪污数额在十万元以上 | 十年以上或者无期 | 1137 | high |
| 39 | `criminal-law-2009-a383-p1-一-1139` | 383/p1/一 | corrected | penalty | 个人 | 个人贪污数额在十万元以上，情节特别严重 | 死刑 | 1138 | high |
| 40 | `criminal-law-2009-a383-p2-二-1140` | 383/p2/二 | corrected | penalty | 个人 | 个人贪污数额在五万元以上不满十万元 | 五年以上 | 1137 | high |
| 41 | `criminal-law-2009-a383-p2-二-1141` | 383/p2/二 | corrected | penalty | 个人 | 个人贪污数额在五万元以上不满十万元，情节特别严重 | 无期徒刑 | 1140 | high |
| 42 | `criminal-law-2009-a383-p3-三-1142` | 383/p3/三 | corrected | penalty | 个人 | 个人贪污数额在五千元以上不满五万元 | 一年以上七年以下 | 1137 | high |
| 43 | `criminal-law-2009-a383-p3-三-1143` | 383/p3/三 | corrected | penalty | 个人 | 个人贪污数额在五千元以上不满五万元，情节严重 | 七年以上十年以下 | 1142 | high |
| 44 | `criminal-law-2009-a383-p3-三-1144` | 383/p3/三 | corrected | penalty | 个人 | 个人贪污数额在五千元以上不满一万元，犯罪后有悔改表现、积极退赃 | — | 1137、1142 | high |
| 45 | `criminal-law-2009-a383-p4-四-1145` | 383/p4/四 | corrected | penalty | 个人 | 个人贪污数额不满五千元，情节较重 | 二年以下 | 1137 | high |
| 46 | `criminal-law-2009-a383-p4-四-1146` | 383/p4/四 | corrected | liability | 个人 | 被所在单位或者上级主管机关酌情给予行政处分 | — | 1137、1145 | high |
| 47 | `criminal-law-2009-a383-p5-root-1147` | 383/p5 | corrected | procedure | 犯贪污罪的人 | 对多次贪污未经处理的，按照累计贪污数额处罚 | — | 1137、1138、1139、1140、1141、1142、1143、1144、1145、1146 | high |
| 48 | `criminal-law-2009-a384-p0-root-1148` | 384/p0 | corrected | penalty | 国家工作人员 | 利用职务上的便利，挪用公款归个人使用进行非法活动，或者挪用公款数额较大进行营利活动，或者挪用公款数额较大超过三个月未还 | 五年以下 | — | high |
| 49 | `criminal-law-2009-a384-p0-root-1149` | 384/p0 | corrected | penalty | 国家工作人员 | 挪用公款，情节严重 | 五年以上 | 1148 | high |
| 50 | `criminal-law-2009-a384-p0-root-1150` | 384/p0 | corrected | penalty | 国家工作人员 | 挪用公款数额巨大不退还 | 十年以上或者无期 | 1148 | high |
| 51 | `criminal-law-2009-a384-p1-root-1151` | 384/p1 | corrected | penalty | 国家工作人员 | 挪用用于救灾、抢险、防汛、优抚、扶贫、移民、救济款物归个人使用 | — | 1148、1149、1150 | high |
| 52 | `criminal-law-2009-a385-p0-root-1152` | 385/p0 | corrected | definition | 国家工作人员 | 利用职务上的便利，索取他人财物，或者非法收受他人财物，为他人谋取利益 | — | — | high |
| 53 | `criminal-law-2009-a385-p1-root-1153` | 385/p1 | corrected | definition | 国家工作人员 | 在经济往来中，违反国家规定，收受各种名义的回扣、手续费，归个人所有 | — | 1152 | high |
| 54 | `criminal-law-2009-a386-p0-root-1154` | 386/p0 | corrected | procedure | 犯受贿罪的人 | 根据受贿所得数额及情节，依照本法第三百八十三条的规定处罚 | — | 1152、1153、1137、1138、1139、1140、1141、1142、1143、1144、1145、1146、1147 | high |
| 55 | `criminal-law-2009-a386-p0-root-1155` | 386/p0 | corrected | penalty | 犯受贿罪的人 | 索贿 | — | 1152、1153、1154 | high |
| 56 | `criminal-law-2009-a387-p0-root-1156` | 387/p0 | corrected | penalty | 国家机关、国有公司、企业、事业单位、人民团体 | 索取、非法收受他人财物，为他人谋取利益，情节严重 | 五年以下 | — | high |
| 57 | `criminal-law-2009-a387-p1-root-1157` | 387/p1 | corrected | procedure | 前款所列单位 | 在经济往来中，在帐外暗中收受各种名义的回扣、手续费 | — | 1156 | high |
| 58 | `criminal-law-2009-a388-p0-root-1158` | 388/p0 | corrected | definition | 国家工作人员 | 利用本人职权或者地位形成的便利条件，通过其他国家工作人员职务上的行为，为请托人谋取不正当利益，索取请托人财物或者收受请托人财物 | — | 1152 | high |
| 59 | `criminal-law-2009-a389-p0-root-1159` | 389/p0 | corrected | definition | 行贿人 | 为谋取不正当利益，给予国家工作人员以财物 | — | — | high |
| 60 | `criminal-law-2009-a389-p1-root-1160` | 389/p1 | corrected | definition | 行贿人 | 在经济往来中，违反国家规定，给予国家工作人员以财物，数额较大，或者违反国家规定，给予国家工作人员以各种名义的回扣、手续费 | — | 1159 | high |
| 61 | `criminal-law-2009-a389-p2-root-1161` | 389/p2 | corrected | definition | 行贿人 | 因被勒索给予国家工作人员以财物，没有获得不正当利益 | — | 1159、1160 | high |
| 62 | `criminal-law-2009-a390-p0-root-1162` | 390/p0 | corrected | penalty | 行贿人 | 行贿 | 五年以下 | 1159、1160 | high |
| 63 | `criminal-law-2009-a390-p0-root-1163` | 390/p0 | corrected | penalty | 行贿人 | 因行贿谋取不正当利益，情节严重，或者使国家利益遭受重大损失 | 五年以上十年以下 | 1162 | high |
| 64 | `criminal-law-2009-a390-p0-root-1164` | 390/p0 | corrected | penalty | 行贿人 | 行贿，情节特别严重 | 十年以上或者无期 | 1163 | high |
| 65 | `criminal-law-2009-a390-p1-root-1165` | 390/p1 | corrected | penalty | 行贿人 | 在被追诉前主动交待行贿行为 | — | 1162、1163、1164 | high |
| 66 | `criminal-law-2009-a391-p0-root-1166` | 391/p0 | corrected | penalty | 行贿人 | 为谋取不正当利益，给予国家机关、国有公司、企业、事业单位、人民团体以财物，或者在经济往来中违反国家规定给予各种名义的回扣、手续费 | 三年以下 | — | high |
| 67 | `criminal-law-2009-a391-p1-root-1167` | 391/p1 | corrected | procedure | 单位 | 单位犯前款罪 | — | 1166 | high |
| 68 | `criminal-law-2009-a392-p0-root-1168` | 392/p0 | corrected | penalty | 介绍贿赂人 | 向国家工作人员介绍贿赂，情节严重 | 三年以下 | — | high |
| 69 | `criminal-law-2009-a392-p1-root-1169` | 392/p1 | corrected | penalty | 介绍贿赂人 | 在被追诉前主动交待介绍贿赂行为 | — | 1168 | high |
| 70 | `criminal-law-2009-a393-p0-root-1170` | 393/p0 | corrected | penalty | 单位 | 为单位谋取不正当利益而行贿，或者违反国家规定给予国家工作人员以回扣、手续费，情节严重 | 五年以下 | — | high |
| 71 | `criminal-law-2009-a393-p0-root-1171` | 393/p0 | corrected | procedure | 个人 | 因行贿取得的违法所得归个人所有 | — | 1170、1159、1160、1161、1162、1163、1164、1165 | high |
| 72 | `criminal-law-2009-a394-p0-root-1172` | 394/p0 | corrected | procedure | 国家工作人员 | 在国内公务活动或者对外交往中接受礼物，依照国家规定应当交公而不交公，数额较大 | — | 1134、1135、1136、1137、1138、1139、1140、1141、1142、1143、1144、1145、1146、1147 | high |
| 73 | `criminal-law-2009-a395-p0-root-1173` | 395/p0 | corrected | permission | 司法机关 | 责令说明来源 | — | — | medium |
| 74 | `criminal-law-2009-a395-p0-root-1174` | 395/p0 | corrected | penalty | 国家工作人员 | 本人不能说明其来源是合法 | 五年以下 | 1173 | high |
| 75 | `criminal-law-2009-a395-p1-root-1175` | 395/p1 | corrected | duty | 国家工作人员 | 依照国家规定申报 | — | — | high |
| 76 | `criminal-law-2009-a395-p1-root-1176` | 395/p1 | corrected | penalty | 国家工作人员 | 数额较大、隐瞒不报 | 二年以下 | 1175 | high |
| 77 | `criminal-law-2009-a395-p1-root-1177` | 395/p1 | corrected | liability | 国家工作人员 | 被所在单位或者上级主管机关酌情给予行政处分 | — | 1175、1176 | high |
| 78 | `criminal-law-2009-a396-p0-root-1178` | 396/p0 | corrected | penalty | 国家机关、国有公司、企业、事业单位、人民团体 | 违反国家规定，以单位名义将国有资产集体私分给个人，数额较大 | 三年以下 | — | high |
| 79 | `criminal-law-2009-a396-p0-root-1179` | 396/p0 | corrected | penalty | 国家机关、国有公司、企业、事业单位、人民团体 | 违反国家规定，以单位名义将国有资产集体私分给个人，数额巨大 | 三年以上七年以下 | 1178 | high |
| 80 | `criminal-law-2009-a396-p1-root-1180` | 396/p1 | corrected | procedure | 司法机关、行政执法机关 | 违反国家规定，将应当上缴国家的罚没财物以单位名义集体私分给个人 | — | 1178、1179 | high |
| 81 | `criminal-law-2009-a397-p0-root-1181` | 397/p0 | corrected | penalty | 国家机关工作人员 | 滥用职权或者玩忽职守，致使公共财产、国家和人民利益遭受重大损失 | 三年以下 | — | high |
| 82 | `criminal-law-2009-a397-p0-root-1182` | 397/p0 | corrected | penalty | 国家机关工作人员 | 滥用职权或者玩忽职守，致使公共财产、国家和人民利益遭受重大损失，情节特别严重 | 三年以上七年以下 | 1181 | high |
| 83 | `criminal-law-2009-a397-p0-root-1183` | 397/p0 | corrected | procedure | 未标明 | 本法另有规定的，依照规定 | — | 1181、1182 | high |
| 84 | `criminal-law-2009-a397-p1-root-1184` | 397/p1 | corrected | penalty | 国家机关工作人员 | 徇私舞弊，犯前款罪 | 五年以下 | 1181、1182 | high |
| 85 | `criminal-law-2009-a397-p1-root-1185` | 397/p1 | corrected | penalty | 国家机关工作人员 | 徇私舞弊，犯前款罪，情节特别严重 | 五年以上十年以下 | 1184 | high |
| 86 | `criminal-law-2009-a397-p1-root-1186` | 397/p1 | corrected | procedure | 未标明 | 本法另有规定的，依照规定 | — | 1184、1185 | high |
| 87 | `criminal-law-2009-a398-p0-root-1187` | 398/p0 | corrected | penalty | 国家机关工作人员 | 违反保守国家秘密法的规定，故意或者过失泄露国家秘密，情节严重 | 三年以下 | — | high |
| 88 | `criminal-law-2009-a398-p0-root-1188` | 398/p0 | corrected | penalty | 国家机关工作人员 | 违反保守国家秘密法的规定，故意或者过失泄露国家秘密，情节特别严重 | 三年以上七年以下 | 1187 | high |
| 89 | `criminal-law-2009-a398-p1-root-1189` | 398/p1 | corrected | procedure | 非国家机关工作人员 | 犯前款罪 | — | 1187、1188 | high |
| 90 | `criminal-law-2009-a399-p0-root-1190` | 399/p0 | corrected | penalty | 司法工作人员 | 徇私枉法、徇情枉法，对明知是无罪的人而使他受追诉、对明知是有罪的人而故意包庇不使他受追诉，或者在刑事审判活动中故意违背事实和法律作枉法裁判 | 五年以下 | — | high |
| 91 | `criminal-law-2009-a399-p0-root-1191` | 399/p0 | corrected | penalty | 司法工作人员 | 徇私枉法、徇情枉法，对明知是无罪的人而使他受追诉、对明知是有罪的人而故意包庇不使他受追诉，或者在刑事审判活动中故意违背事实和法律作枉法裁判，情节严重 | 五年以上十年以下 | 1190 | high |
| 92 | `criminal-law-2009-a399-p0-root-1192` | 399/p0 | corrected | penalty | 司法工作人员 | 徇私枉法、徇情枉法，对明知是无罪的人而使他受追诉、对明知是有罪的人而故意包庇不使他受追诉，或者在刑事审判活动中故意违背事实和法律作枉法裁判，情节特别严重 | 十年以上 | 1191 | high |
| 93 | `criminal-law-2009-a399-p1-root-1193` | 399/p1 | corrected | penalty | 司法工作人员 | 在民事、行政审判活动中故意违背事实和法律作枉法裁判，情节严重 | 五年以下 | — | high |
| 94 | `criminal-law-2009-a399-p1-root-1194` | 399/p1 | corrected | penalty | 司法工作人员 | 在民事、行政审判活动中故意违背事实和法律作枉法裁判，情节特别严重 | 五年以上十年以下 | 1193 | high |
| 95 | `criminal-law-2009-a399-p2-root-1195` | 399/p2 | corrected | procedure | 司法工作人员 | 贪赃枉法，有前两款行为，同时又构成本法第三百八十五条规定之罪 | — | 1190、1191、1192、1193、1194、1152、1153 | high |
| 96 | `criminal-law-2009-a400-p0-root-1196` | 400/p0 | corrected | penalty | 司法工作人员 | 私放在押的犯罪嫌疑人、被告人或者罪犯 | 五年以下 | — | high |
| 97 | `criminal-law-2009-a400-p0-root-1197` | 400/p0 | corrected | penalty | 司法工作人员 | 私放在押的犯罪嫌疑人、被告人或者罪犯，情节严重 | 五年以上十年以下 | 1196 | high |
| 98 | `criminal-law-2009-a400-p0-root-1198` | 400/p0 | corrected | penalty | 司法工作人员 | 私放在押的犯罪嫌疑人、被告人或者罪犯，情节特别严重 | 十年以上 | 1197 | high |
| 99 | `criminal-law-2009-a400-p1-root-1199` | 400/p1 | corrected | penalty | 司法工作人员 | 由于严重不负责任，致使在押的犯罪嫌疑人、被告人或者罪犯脱逃，造成严重后果 | 三年以下 | — | high |
| 100 | `criminal-law-2009-a400-p1-root-1200` | 400/p1 | corrected | penalty | 司法工作人员 | 由于严重不负责任，致使在押的犯罪嫌疑人、被告人或者罪犯脱逃，造成特别严重后果 | 三年以上十年以下 | 1199 | high |

## 七、校验结论

- 输出100行，norm_id 与原切片一一对应、无重复、无遗漏。
- 每行均含 norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- 所有 corrected_template.id 由文档、模态、主体、阶段、priority、条件 scope 与动作键确定性生成；所有继承目标均存在于本切片。
- 未修改 inventory、黄金集、源码、normalized 或其他复核文件。
