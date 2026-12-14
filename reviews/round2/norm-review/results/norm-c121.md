# norm-c121 规范实例复核报告

复核对象：[norm-c121.jsonl](<reviews/round2/norm-review/slices-compact/norm-c121.jsonl>) 全部 **100** 个实例，均为 `criminal-law-2020`（《中华人民共和国刑法》2020年 normalized 版本）第197—223条，含第205条之一、第210条之一、第219条之一。

## 一、范围、依据与校验

- 逐条对照 [criminal-law-2020.json](<data/normalized/criminal-law-2020.json#L2974-L3396>) 对应条文与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 中同名实例。100/100 `norm_id` 唯一且在 inventory 中存在；100/100 quote 与 normalized 条文连续子串逐字一致；100/100 为 `region=main`、`table={}`。因此无 `corrected_quote` 非空行，也无表格元数据修正。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)/[major-defects.json](<reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 两项针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词/整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 报告所述刑法27个附件碎片属于第452条，不在本片；当前 inventory 的 `criminal-law-2020.skipped_fragments=[]`，本片100条均未被隔离。
- 官方文本来源：国家法律法规数据库《中华人民共和国刑法》https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92（normalized 元数据，2026-12-11取得）。本复核以仓内2020年文本为准，不回填其他版本。

判定口径：

1. 规定犯罪构成并配置刑罚的主句、刑档及列举适用分支为 `penalty`；“依照……定罪处罚/规定处罚”“以……共犯/侵犯商业秘密论”为 `procedure`；“不予追究刑事责任”为 `liability`；“是指”为 `definition`。条文中“国家发行的”“可以用于”“境外的机构、组织、人员”等是对象属性或行为指向，不据此确定主体或许可模态。
2. 主体只写实际行为人或受罚单位。条文未明示者保留“未标明”；单位犯罪写“单位”；第198条各项、第222条、第223条按原文补全复合主体。
3. `action_key` 去除条号、项号和刑罚，保留构成行为；`action_text` 保留完整引文；刑罚、罚金、没收财产及参照处罚后果进入 `consequence`。
4. 基本犯、主观目的、数额/税额、危害结果、加重或减轻情节进入 `conditions`；择一关系必须保留在同一个条件的“或者”中。加减档继承基本犯；并列分项直接继承主干而不串联。
5. 本片均为分则犯罪构成、刑罚配置、定罪处罚或犯罪认定规则，统一 `stage=general`；第212条税款追缴发生在执行前，保留 `execution`。
6. 第199条“（删去）”是立法废止标记，拒绝为规范；其余99条均有独立规范价值，不因与主句共享刑罚而拒绝。受“一输入一行”限制，多档列举分支在 `consequence` 中完整承载各档，并直接 `inherited_from` 于对应主句/刑档。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 99 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **100**、medium **0**、low **0**。

修正后模态分布：definition=2、duty=1、liability=2、penalty=77、procedure=17。

| 字段 | 修正实例数 |
|---|---:|
| modality | 75 |
| actor_role | 49 |
| action_key | 98 |
| consequence | 96 |
| stage | 38 |
| conditions | 99 |
| exceptions | 1 |
| time_scope | 78 |
| inherited_from | 52 |
| priority | 0 |

本片没有 `confirmed_correct`：99个保留实例至少在模态、主体、动作、阶段、条件、期间或继承之一需要修正；唯一拒绝项为第199条废止标记。没有 `needs_legal_review`：所有实体法问题均可依现行条文确定。

## 三、主要缺陷与修复

1. **模态**：大量 `other` 应改为 `penalty`；第209条root-740、第210条root-747/748、第219条root-773/774/775的 `permission` 均是“可以用于/允许他人使用”误触发。第201条root-709为刑事免责除外，保留 `priority=exception`。
2. **主体**：第197、204条“国家”是证券/退税款属性；第217条“法律”是作品范围依据；第219条“权利人”是被侵权/被披露对象；第219条之一“机构”是境外行为指向对象。单位犯罪不能只标“人员”，第198、222、223条复合主体须补全。
3. **动作**：删除所有条号、项号及刑罚；修复第219条root-773/774/775的“他人使用……”残片，恢复披露、使用、允许他人使用及拟制认定的完整动作。
4. **阶段**：原 `execution` 全部改为 `general`；第201条root-708的 `service` 亦改为 `general`。仅第212条税务机关执行前追缴保留 `execution`。
5. **条件与继承**：删除“下列”占位与整句重复；补入第217条营利目的、列举范围及数额/情节，第219条列举范围及情节严重。加重档补基本犯条件及 `inherited_from`；第198、217、219条列举分支直接继承各自主句/刑档，不串联其他分支。
6. **例外与期间**：第201条“五年内因逃避缴纳税款受过刑事处罚或者被税务机关给予二次以上行政处罚”是root-708免责的除外，写 `priority=exception`、`time_scope=五年内`，不再把整句复制为 `exceptions`。
7. **引文与表格**：100/100引文准确，故所有 `corrected_quote=null`；全部 `table={}`，不涉及 skipped-fragments 的表格/附件恢复。

## 四、拒绝、拆分与工程修复清单

| norm_id | 处理 | 理由 |
|---|---|---|
| `criminal-law-2020-a199-p0-root-700` | rejected | 第199条 normalized L3003、inventory span 0-12，原文仅为“（删去）”；这是立法废止标记，不包含可执行规范。 |

- 第198条五项、第217条六项、第219条三项保留为列举分支，分别继承主句及两/三档刑罚；其 `consequence` 已完整承载各档，不得因分句无独立刑罚而拒绝。
- 第198条root-695是第四、五项行为的数罪并罚规则，直接继承693、694；不继承其他项。
- 第201条root-707累计计算覆盖前两款，主体为纳税人、扣缴义务人；root-708/709免责及除外只针对第一款纳税人，不扩张至扣缴义务人。
- 第209条root-743的“前款规定以外”仅参照范围，继承root-740而非root-742；root-745转致第一款三档，root-746转致第二款两档。
- 第210条两款独立，root-748不得继承root-747。第211、220条为跨条转致，`inherited_from=[]`，不以被援引条文替代本条结构上下文。
- 第205条root-725、第219条root-776为定义，主体改“未标明”、conditions清空，避免把被定义术语当作义务主体。
- 工程侧应统一：刑罚移出 `action_key`；多档分支的 `time_scope` 使用“档1；档2；……”；继承目标使用完整 `norm_id` 且不得自引用。

## 五、需仲裁清单

无 `needs_legal_review` 项。若后续建模要求“一档一实例”，应将第198条五项、第217条六项、第219条三项按各自主句刑档再拆分；当前一行修正已用 `consequence` 与 `inherited_from` 完整保留全部档位，不构成法律疑义。

## 六、逐条覆盖索引（100/100）

完整修正模板、适用性、继承、证据与官方链接见同目录 [norm-c121.jsonl](<reviews/round2/norm-review/results/norm-c121.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 修正后模态/主体 | action_key | time_scope | 置信度 |
|---:|---|---|---|---|---|---|---|
| 1 | `criminal-law-2020-a197-p0-root-684` | 197/p0/root | corrected | penalty / 未标明 | 使用伪造、变造的国库券或者国家发行的其他有价证券，进行诈骗活动 | 五年以下 | high |
| 2 | `criminal-law-2020-a197-p0-root-685` | 197/p0/root | corrected | penalty / 未标明 | 使用伪造、变造的国库券或者国家发行的其他有价证券，进行诈骗活动，数额巨大或者有其他严重情节 | 五年以上十年以下 | high |
| 3 | `criminal-law-2020-a197-p0-root-686` | 197/p0/root | corrected | penalty / 未标明 | 使用伪造、变造的国库券或者国家发行的其他有价证券，进行诈骗活动，数额特别巨大或者有其他特别严重情节 | 十年以上有期徒刑或者无期徒刑 | high |
| 4 | `criminal-law-2020-a198-p0-root-687` | 198/p0/root | corrected | penalty / 未标明 | 进行保险诈骗活动 | 五年以下 | high |
| 5 | `criminal-law-2020-a198-p0-root-688` | 198/p0/root | corrected | penalty / 未标明 | 进行保险诈骗活动，数额巨大或者有其他严重情节 | 五年以上十年以下 | high |
| 6 | `criminal-law-2020-a198-p0-root-689` | 198/p0/root | corrected | penalty / 未标明 | 进行保险诈骗活动，数额特别巨大或者有其他特别严重情节 | 十年以上 | high |
| 7 | `criminal-law-2020-a198-p1-一-690` | 198/p1/一 | corrected | penalty / 投保人 | 故意虚构保险标的，骗取保险金 | 五年以下；五年以上十年以下；十年以上 | high |
| 8 | `criminal-law-2020-a198-p2-二-691` | 198/p2/二 | corrected | penalty / 投保人、被保险人或者受益人 | 对发生的保险事故编造虚假的原因或者夸大损失的程度，骗取保险金 | 五年以下；五年以上十年以下；十年以上 | high |
| 9 | `criminal-law-2020-a198-p3-三-692` | 198/p3/三 | corrected | penalty / 投保人、被保险人或者受益人 | 编造未曾发生的保险事故，骗取保险金 | 五年以下；五年以上十年以下；十年以上 | high |
| 10 | `criminal-law-2020-a198-p4-四-693` | 198/p4/四 | corrected | penalty / 投保人、被保险人 | 故意造成财产损失的保险事故，骗取保险金 | 五年以下；五年以上十年以下；十年以上 | high |
| 11 | `criminal-law-2020-a198-p5-五-694` | 198/p5/五 | corrected | penalty / 投保人、受益人 | 故意造成被保险人死亡、伤残或者疾病，骗取保险金 | 五年以下；五年以上十年以下；十年以上 | high |
| 12 | `criminal-law-2020-a198-p6-root-695` | 198/p6/root | corrected | procedure / 投保人、被保险人、受益人 | 有前款第四项、第五项所列行为，同时构成其他犯罪的，依照数罪并罚的规定处罚 | — | high |
| 13 | `criminal-law-2020-a198-p7-root-696` | 198/p7/root | corrected | penalty / 单位 | 单位犯第一款罪 | 五年以下 | high |
| 14 | `criminal-law-2020-a198-p7-root-697` | 198/p7/root | corrected | penalty / 单位 | 单位犯第一款罪，数额巨大或者有其他严重情节 | 五年以上十年以下 | high |
| 15 | `criminal-law-2020-a198-p7-root-698` | 198/p7/root | corrected | penalty / 单位 | 单位犯第一款罪，数额特别巨大或者有其他特别严重情节 | 十年以上 | high |
| 16 | `criminal-law-2020-a198-p8-root-699` | 198/p8/root | corrected | procedure / 保险事故的鉴定人、证明人、财产评估人 | 故意提供虚假的证明文件，为他人诈骗提供条件，以保险诈骗的共犯论处 | — | high |
| 17 | `criminal-law-2020-a199-p0-root-700` | 199/p0/root | rejected | — / — | — | — | high |
| 18 | `criminal-law-2020-a200-p0-root-701` | 200/p0/root | corrected | penalty / 单位 | 单位犯本节第一百九十四条、第一百九十五条规定之罪 | 五年以下 | high |
| 19 | `criminal-law-2020-a200-p0-root-702` | 200/p0/root | corrected | penalty / 单位 | 单位犯本节第一百九十四条、第一百九十五条规定之罪，数额巨大或者有其他严重情节 | 五年以上十年以下 | high |
| 20 | `criminal-law-2020-a200-p0-root-703` | 200/p0/root | corrected | penalty / 单位 | 单位犯本节第一百九十四条、第一百九十五条规定之罪，数额特别巨大或者有其他特别严重情节 | 十年以上有期徒刑或者无期徒刑 | high |
| 21 | `criminal-law-2020-a201-p0-root-704` | 201/p0/root | corrected | penalty / 纳税人 | 采取欺骗、隐瞒手段进行虚假纳税申报或者不申报，逃避缴纳税款 | 三年以下 | high |
| 22 | `criminal-law-2020-a201-p0-root-705` | 201/p0/root | corrected | penalty / 纳税人 | 采取欺骗、隐瞒手段进行虚假纳税申报或者不申报，逃避缴纳税款，数额巨大并且占应纳税额百分之三十以上 | 三年以上七年以下 | high |
| 23 | `criminal-law-2020-a201-p1-root-706` | 201/p1/root | corrected | procedure / 扣缴义务人 | 采取前款所列手段，不缴或者少缴已扣、已收税款，依照前款的规定处罚 | — | high |
| 24 | `criminal-law-2020-a201-p2-root-707` | 201/p2/root | corrected | procedure / 纳税人、扣缴义务人 | 多次实施前两款行为，未经处理的，按照累计数额计算 | — | high |
| 25 | `criminal-law-2020-a201-p3-root-708` | 201/p3/root | corrected | liability / 纳税人 | 有第一款行为，经税务机关依法下达追缴通知后，补缴应纳税款，缴纳滞纳金，已受行政处罚的，不予追究刑事责任 | — | high |
| 26 | `criminal-law-2020-a201-p3-root-709` | 201/p3/root | corrected | liability / 纳税人 | 五年内因逃避缴纳税款受过刑事处罚或者被税务机关给予二次以上行政处罚的，不适用不予追究刑事责任的规定 | 五年内 | high |
| 27 | `criminal-law-2020-a202-p0-root-710` | 202/p0/root | corrected | penalty / 未标明 | 以暴力、威胁方法拒不缴纳税款 | 三年以下 | high |
| 28 | `criminal-law-2020-a202-p0-root-711` | 202/p0/root | corrected | penalty / 未标明 | 以暴力、威胁方法拒不缴纳税款，情节严重 | 三年以上七年以下 | high |
| 29 | `criminal-law-2020-a203-p0-root-712` | 203/p0/root | corrected | penalty / 纳税人 | 欠缴应纳税款，采取转移或者隐匿财产的手段，致使税务机关无法追缴欠缴的税款 | 三年以下 | high |
| 30 | `criminal-law-2020-a203-p0-root-713` | 203/p0/root | corrected | penalty / 纳税人 | 欠缴应纳税款，采取转移或者隐匿财产的手段，致使税务机关无法追缴欠缴的税款，数额在十万元以上 | 三年以上七年以下 | high |
| 31 | `criminal-law-2020-a204-p0-root-714` | 204/p0/root | corrected | penalty / 未标明 | 以假报出口或者其他欺骗手段，骗取国家出口退税款 | 五年以下 | high |
| 32 | `criminal-law-2020-a204-p0-root-715` | 204/p0/root | corrected | penalty / 未标明 | 以假报出口或者其他欺骗手段，骗取国家出口退税款，数额巨大或者有其他严重情节 | 五年以上十年以下 | high |
| 33 | `criminal-law-2020-a204-p0-root-716` | 204/p0/root | corrected | penalty / 未标明 | 以假报出口或者其他欺骗手段，骗取国家出口退税款，数额特别巨大或者有其他特别严重情节 | 十年以上有期徒刑或者无期徒刑 | high |
| 34 | `criminal-law-2020-a204-p1-root-717` | 204/p1/root | corrected | procedure / 纳税人 | 缴纳税款后，采取前款规定的欺骗方法，骗取所缴纳的税款，依照本法第二百零一条的规定定罪处罚 | — | high |
| 35 | `criminal-law-2020-a204-p1-root-718` | 204/p1/root | corrected | procedure / 纳税人 | 骗取税款超过所缴纳的税款部分，依照前款的规定处罚 | — | high |
| 36 | `criminal-law-2020-a205-p0-root-719` | 205/p0/root | corrected | penalty / 未标明 | 虚开增值税专用发票或者虚开用于骗取出口退税、抵扣税款的其他发票 | 三年以下 | high |
| 37 | `criminal-law-2020-a205-p0-root-720` | 205/p0/root | corrected | penalty / 未标明 | 虚开增值税专用发票或者虚开用于骗取出口退税、抵扣税款的其他发票，虚开的税款数额较大或者有其他严重情节 | 三年以上十年以下 | high |
| 38 | `criminal-law-2020-a205-p0-root-721` | 205/p0/root | corrected | penalty / 未标明 | 虚开增值税专用发票或者虚开用于骗取出口退税、抵扣税款的其他发票，虚开的税款数额巨大或者有其他特别严重情节 | 十年以上有期徒刑或者无期徒刑 | high |
| 39 | `criminal-law-2020-a205-p1-root-722` | 205/p1/root | corrected | penalty / 单位 | 单位犯本条规定之罪 | 三年以下 | high |
| 40 | `criminal-law-2020-a205-p1-root-723` | 205/p1/root | corrected | penalty / 单位 | 单位犯本条规定之罪，虚开的税款数额较大或者有其他严重情节 | 三年以上十年以下 | high |
| 41 | `criminal-law-2020-a205-p1-root-724` | 205/p1/root | corrected | penalty / 单位 | 单位犯本条规定之罪，虚开的税款数额巨大或者有其他特别严重情节 | 十年以上有期徒刑或者无期徒刑 | high |
| 42 | `criminal-law-2020-a205-p2-root-725` | 205/p2/root | corrected | definition / 未标明 | 虚开增值税专用发票或者虚开用于骗取出口退税、抵扣税款的其他发票，是指有为他人虚开、为自己虚开、让他人为自己虚开、介绍他人虚开行为之一 | — | high |
| 43 | `criminal-law-2020-a205之一-p0-root-726` | 205之一/p0/root | corrected | penalty / 未标明 | 虚开本法第二百零五条规定以外的其他发票 | 二年以下 | high |
| 44 | `criminal-law-2020-a205之一-p0-root-727` | 205之一/p0/root | corrected | penalty / 未标明 | 虚开本法第二百零五条规定以外的其他发票，情节特别严重 | 二年以上七年以下 | high |
| 45 | `criminal-law-2020-a205之一-p1-root-728` | 205之一/p1/root | corrected | procedure / 单位 | 单位犯前款罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员，依照前款的规定处罚 | — | high |
| 46 | `criminal-law-2020-a206-p0-root-729` | 206/p0/root | corrected | penalty / 未标明 | 伪造或者出售伪造的增值税专用发票 | 三年以下 | high |
| 47 | `criminal-law-2020-a206-p0-root-730` | 206/p0/root | corrected | penalty / 未标明 | 伪造或者出售伪造的增值税专用发票，数量较大或者有其他严重情节 | 三年以上十年以下 | high |
| 48 | `criminal-law-2020-a206-p0-root-731` | 206/p0/root | corrected | penalty / 未标明 | 伪造或者出售伪造的增值税专用发票，数量巨大或者有其他特别严重情节 | 十年以上有期徒刑或者无期徒刑 | high |
| 49 | `criminal-law-2020-a206-p1-root-732` | 206/p1/root | corrected | penalty / 单位 | 单位犯本条规定之罪 | 三年以下 | high |
| 50 | `criminal-law-2020-a206-p1-root-733` | 206/p1/root | corrected | penalty / 单位 | 单位犯本条规定之罪，数量较大或者有其他严重情节 | 三年以上十年以下 | high |
| 51 | `criminal-law-2020-a206-p1-root-734` | 206/p1/root | corrected | penalty / 单位 | 单位犯本条规定之罪，数量巨大或者有其他特别严重情节 | 十年以上有期徒刑或者无期徒刑 | high |
| 52 | `criminal-law-2020-a207-p0-root-735` | 207/p0/root | corrected | penalty / 未标明 | 非法出售增值税专用发票 | 三年以下 | high |
| 53 | `criminal-law-2020-a207-p0-root-736` | 207/p0/root | corrected | penalty / 未标明 | 非法出售增值税专用发票，数量较大 | 三年以上十年以下 | high |
| 54 | `criminal-law-2020-a207-p0-root-737` | 207/p0/root | corrected | penalty / 未标明 | 非法出售增值税专用发票，数量巨大 | 十年以上有期徒刑或者无期徒刑 | high |
| 55 | `criminal-law-2020-a208-p0-root-738` | 208/p0/root | corrected | penalty / 未标明 | 非法购买增值税专用发票或者购买伪造的增值税专用发票 | 五年以下 | high |
| 56 | `criminal-law-2020-a208-p1-root-739` | 208/p1/root | corrected | procedure / 未标明 | 非法购买增值税专用发票或者购买伪造的增值税专用发票又虚开或者出售的，分别依照本法第二百零五条、第二百零六条、第二百零七条的规定定罪处罚 | — | high |
| 57 | `criminal-law-2020-a209-p0-root-740` | 209/p0/root | corrected | penalty / 未标明 | 伪造、擅自制造或者出售伪造、擅自制造的可以用于骗取出口退税、抵扣税款的其他发票 | 三年以下 | high |
| 58 | `criminal-law-2020-a209-p0-root-741` | 209/p0/root | corrected | penalty / 未标明 | 伪造、擅自制造或者出售伪造、擅自制造的可以用于骗取出口退税、抵扣税款的其他发票，数量巨大 | 三年以上七年以下 | high |
| 59 | `criminal-law-2020-a209-p0-root-742` | 209/p0/root | corrected | penalty / 未标明 | 伪造、擅自制造或者出售伪造、擅自制造的可以用于骗取出口退税、抵扣税款的其他发票，数量特别巨大 | 七年以上 | high |
| 60 | `criminal-law-2020-a209-p1-root-743` | 209/p1/root | corrected | penalty / 未标明 | 伪造、擅自制造或者出售伪造、擅自制造的前款规定以外的其他发票 | 二年以下 | high |
| 61 | `criminal-law-2020-a209-p1-root-744` | 209/p1/root | corrected | penalty / 未标明 | 伪造、擅自制造或者出售伪造、擅自制造的前款规定以外的其他发票，情节严重 | 二年以上七年以下 | high |
| 62 | `criminal-law-2020-a209-p2-root-745` | 209/p2/root | corrected | procedure / 未标明 | 非法出售可以用于骗取出口退税、抵扣税款的其他发票，依照第一款的规定处罚 | — | high |
| 63 | `criminal-law-2020-a209-p3-root-746` | 209/p3/root | corrected | procedure / 未标明 | 非法出售第三款规定以外的其他发票，依照第二款的规定处罚 | — | high |
| 64 | `criminal-law-2020-a210-p0-root-747` | 210/p0/root | corrected | procedure / 未标明 | 盗窃增值税专用发票或者可以用于骗取出口退税、抵扣税款的其他发票，依照本法第二百六十四条的规定定罪处罚 | — | high |
| 65 | `criminal-law-2020-a210-p1-root-748` | 210/p1/root | corrected | procedure / 未标明 | 使用欺骗手段骗取增值税专用发票或者可以用于骗取出口退税、抵扣税款的其他发票，依照本法第二百六十六条的规定定罪处罚 | — | high |
| 66 | `criminal-law-2020-a210之一-p0-root-749` | 210之一/p0/root | corrected | penalty / 未标明 | 明知是伪造的发票而持有 | 二年以下 | high |
| 67 | `criminal-law-2020-a210之一-p0-root-750` | 210之一/p0/root | corrected | penalty / 未标明 | 明知是伪造的发票而持有，数量巨大 | 二年以上七年以下 | high |
| 68 | `criminal-law-2020-a210之一-p1-root-751` | 210之一/p1/root | corrected | procedure / 单位 | 单位犯前款罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员，依照前款的规定处罚 | — | high |
| 69 | `criminal-law-2020-a211-p0-root-752` | 211/p0/root | corrected | procedure / 单位 | 单位犯本节第二百零一条、第二百零三条、第二百零四条、第二百零七条、第二百零八条、第二百零九条规定之罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员，依照各该条的规定处罚 | — | high |
| 70 | `criminal-law-2020-a212-p0-root-753` | 212/p0/root | corrected | duty / 税务机关 | 先由税务机关追缴税款和所骗取的出口退税款 | — | high |
| 71 | `criminal-law-2020-a213-p0-root-754` | 213/p0/root | corrected | penalty / 未标明 | 未经注册商标所有人许可，在同一种商品、服务上使用与其注册商标相同的商标 | 三年以下 | high |
| 72 | `criminal-law-2020-a213-p0-root-755` | 213/p0/root | corrected | penalty / 未标明 | 未经注册商标所有人许可，在同一种商品、服务上使用与其注册商标相同的商标，情节特别严重 | 三年以上十年以下 | high |
| 73 | `criminal-law-2020-a214-p0-root-756` | 214/p0/root | corrected | penalty / 未标明 | 销售明知是假冒注册商标的商品 | 三年以下 | high |
| 74 | `criminal-law-2020-a214-p0-root-757` | 214/p0/root | corrected | penalty / 未标明 | 销售明知是假冒注册商标的商品，违法所得数额巨大或者有其他特别严重情节 | 三年以上十年以下 | high |
| 75 | `criminal-law-2020-a215-p0-root-758` | 215/p0/root | corrected | penalty / 未标明 | 伪造、擅自制造他人注册商标标识或者销售伪造、擅自制造的注册商标标识 | 三年以下 | high |
| 76 | `criminal-law-2020-a215-p0-root-759` | 215/p0/root | corrected | penalty / 未标明 | 伪造、擅自制造他人注册商标标识或者销售伪造、擅自制造的注册商标标识，情节特别严重 | 三年以上十年以下 | high |
| 77 | `criminal-law-2020-a216-p0-root-760` | 216/p0/root | corrected | penalty / 未标明 | 假冒他人专利 | 三年以下 | high |
| 78 | `criminal-law-2020-a217-p0-root-761` | 217/p0/root | corrected | penalty / 未标明 | 以营利为目的，实施侵犯著作权或者与著作权有关的权利的行为 | 三年以下 | high |
| 79 | `criminal-law-2020-a217-p0-root-762` | 217/p0/root | corrected | penalty / 未标明 | 以营利为目的，实施侵犯著作权或者与著作权有关的权利的行为，违法所得数额巨大或者有其他特别严重情节 | 三年以上十年以下 | high |
| 80 | `criminal-law-2020-a217-p1-一-763` | 217/p1/一 | corrected | penalty / 未标明 | 未经著作权人许可，复制发行、通过信息网络向公众传播其文字作品、音乐、美术、视听作品、计算机软件及法律、行政法规规定的其他作品 | 三年以下；三年以上十年以下 | high |
| 81 | `criminal-law-2020-a217-p2-二-764` | 217/p2/二 | corrected | penalty / 未标明 | 出版他人享有专有出版权的图书 | 三年以下；三年以上十年以下 | high |
| 82 | `criminal-law-2020-a217-p3-三-765` | 217/p3/三 | corrected | penalty / 未标明 | 未经录音录像制作者许可，复制发行、通过信息网络向公众传播其制作的录音录像 | 三年以下；三年以上十年以下 | high |
| 83 | `criminal-law-2020-a217-p4-四-766` | 217/p4/四 | corrected | penalty / 未标明 | 未经表演者许可，复制发行录有其表演的录音录像制品，或者通过信息网络向公众传播其表演 | 三年以下；三年以上十年以下 | high |
| 84 | `criminal-law-2020-a217-p5-五-767` | 217/p5/五 | corrected | penalty / 未标明 | 制作、出售假冒他人署名的美术作品 | 三年以下；三年以上十年以下 | high |
| 85 | `criminal-law-2020-a217-p6-六-768` | 217/p6/六 | corrected | penalty / 未标明 | 未经著作权人或者与著作权有关的权利人许可，故意避开或者破坏权利人为其作品、录音录像制品等采取的保护著作权或者与著作权有关的权利的技术措施 | 三年以下；三年以上十年以下 | high |
| 86 | `criminal-law-2020-a218-p0-root-769` | 218/p0/root | corrected | penalty / 未标明 | 以营利为目的，销售明知是本法第二百一十七条规定的侵权复制品 | 五年以下 | high |
| 87 | `criminal-law-2020-a219-p0-root-770` | 219/p0/root | corrected | penalty / 未标明 | 实施侵犯商业秘密的行为 | 三年以下 | high |
| 88 | `criminal-law-2020-a219-p0-root-771` | 219/p0/root | corrected | penalty / 未标明 | 实施侵犯商业秘密的行为，情节特别严重 | 三年以上十年以下 | high |
| 89 | `criminal-law-2020-a219-p1-一-772` | 219/p1/一 | corrected | penalty / 未标明 | 以盗窃、贿赂、欺诈、胁迫、电子侵入或者其他不正当手段获取权利人的商业秘密 | 三年以下；三年以上十年以下 | high |
| 90 | `criminal-law-2020-a219-p2-二-773` | 219/p2/二 | corrected | penalty / 未标明 | 披露、使用或者允许他人使用以前项手段获取的权利人的商业秘密 | 三年以下；三年以上十年以下 | high |
| 91 | `criminal-law-2020-a219-p3-三-774` | 219/p3/三 | corrected | penalty / 未标明 | 违反保密义务或者违反权利人有关保守商业秘密的要求，披露、使用或者允许他人使用其所掌握的商业秘密 | 三年以下；三年以上十年以下 | high |
| 92 | `criminal-law-2020-a219-p4-root-775` | 219/p4/root | corrected | procedure / 未标明 | 明知前款所列行为，获取、披露、使用或者允许他人使用该商业秘密，以侵犯商业秘密论 | — | high |
| 93 | `criminal-law-2020-a219-p5-root-776` | 219/p5/root | corrected | definition / 未标明 | 所称权利人，是指商业秘密的所有人和经商业秘密所有人许可的商业秘密使用人 | — | high |
| 94 | `criminal-law-2020-a219之一-p0-root-777` | 219之一/p0/root | corrected | penalty / 未标明 | 为境外的机构、组织、人员窃取、刺探、收买、非法提供商业秘密 | 五年以下 | high |
| 95 | `criminal-law-2020-a219之一-p0-root-778` | 219之一/p0/root | corrected | penalty / 未标明 | 为境外的机构、组织、人员窃取、刺探、收买、非法提供商业秘密，情节严重 | 五年以上 | high |
| 96 | `criminal-law-2020-a220-p0-root-779` | 220/p0/root | corrected | procedure / 单位 | 单位犯本节第二百一十三条至第二百一十九条之一规定之罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员，依照本节各该条的规定处罚 | — | high |
| 97 | `criminal-law-2020-a221-p0-root-780` | 221/p0/root | corrected | penalty / 未标明 | 捏造并散布虚伪事实，损害他人的商业信誉、商品声誉 | 二年以下 | high |
| 98 | `criminal-law-2020-a222-p0-root-781` | 222/p0/root | corrected | penalty / 广告主、广告经营者、广告发布者 | 违反国家规定，利用广告对商品或者服务作虚假宣传 | 二年以下 | high |
| 99 | `criminal-law-2020-a223-p0-root-782` | 223/p0/root | corrected | penalty / 投标人 | 相互串通投标报价，损害招标人或者其他投标人利益 | 三年以下 | high |
| 100 | `criminal-law-2020-a223-p1-root-783` | 223/p1/root | corrected | procedure / 投标人与招标人 | 投标人与招标人串通投标，损害国家、集体、公民的合法利益，依照前款的规定处罚 | — | high |

## 七、校验与限制

- JSONL共100行，`norm_id` 100/100唯一且与输入顺序一致；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 99个corrected行的模板与applicability成对且字段完整；rejected行修正对象为null。所有非空继承目标均存在于本切片，且无自引用。
- 本轮只复核分配的100个实例，不推断全库错误率；未修改inventory、黄金集、源码或Lean文件。
