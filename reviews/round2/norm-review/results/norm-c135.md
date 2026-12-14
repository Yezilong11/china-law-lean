# norm-c135 规范实例复核报告

复核对象：[norm-c135.jsonl](<reviews/round2/norm-review/slices-compact/norm-c135.jsonl>) 全部 **100** 个实例，均为 `criminal-procedure-law-2012` 第136—173条。

## 一、范围、依据与校验

- 原文依据：[criminal-procedure-law-2012.json](<data/normalized/criminal-procedure-law-2012.json#L1800-L2325>) 第136—173条；本稿只复核仓内2012年文本，不回填2018年修正内容。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 中100个同名实例的 template、applicability、span、inherited_from、table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 缺陷针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、枚举条件不得独立升格”的口径。
- 100/100 `norm_id` 唯一且存在于 inventory；100/100 quote 与 normalized 条文连续子串及 inventory span 逐字一致。100/100 `region=main`、`table={}`，无碎片隔离直接影响。
- 官方来源：国家法律法规数据库[《中华人民共和国刑事诉讼法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf73b09063b>)，URL 取自 normalized 元数据（2026-12-11取得）。

## 二、判定口径

1. 搜查、查封扣押、鉴定、技术侦查、通缉、羁押期限和直接受理案件侦查统一标识 `investigation`；批准决定的执行、技术侦查材料保密和销毁标识 `execution`；证据使用保护、公诉审查和庭外核实标识 `review`；逮捕、延期审理、公诉决定和不起诉标识 `decision`。
2. 义务用 `duty`，权限用 `permission`，上级机关发布通缉令的权能用 `power`，禁止用 `prohibition`，期限计算/适用规则用 `procedure`，故意虚假鉴定的法律后果用 `liability`。
3. 条号、项号、连接词残片和条件尾部不进入 `action_key`；完整原文保留在 `action_text`。批准、依照规定、在逃、身份不明等作为可验证条件。
4. “十年有期徒刑以上”是第157条适用门槛，不是 `time_scope`；`time_scope` 只保留期限长度或起算点，第171条“二次”次数上限保留在 `action_key`。
5. 第151条但书和第158条“但是不得停止侦查取证”是限制/例外：附于权限或义务的 `exceptions`，同时保留独立禁止实例；禁止实例不再自指整个禁止句。
6. 第156条四项、第168条五项直接继承条主干，不串联上一项；同span但模态或动作不同的实例保留。
7. 一行一个输入实例的约束下，复合职权/权利义务以完整复合主体和动作承载，并在下文列出工程拆分建议；未擅自增加或删除输出行。

## 三、总体统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 3 |
| corrected | 94 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **91**、medium **9**、low **0**。

修正后模态分布（仅 corrected 行）：

| modality | 数量 |
|---|---:|
| duty | 44 |
| liability | 1 |
| permission | 29 |
| power | 1 |
| procedure | 9 |
| prohibition | 10 |

| 字段 | 修正实例数 |
|---|---:|
| modality | 18 |
| actor_role | 53 |
| action_key | 68 |
| consequence | 2 |
| stage | 66 |
| conditions | 83 |
| exceptions | 5 |
| time_scope | 23 |
| inherited_from | 39 |
| priority | 1 |
| quote | 1 |

## 四、关键缺陷与修复

1. **主体错标**：第142条“有关单位和个人”被标为“个人”，第150条“侦查人员”被标为“个人”，第150条配合义务主体被标为“公安机关”，第151条隐匿身份权限主体被标为“公安机关”，第148条第三款错误继承人民检察院主体，均已纠正。
2. **动作残片**：第141、155、158、162、163、167条动作含条号或整句；第153条 root-507、第161条 root-529、第164条 root-535 为条件/残片重复实例，予以拒绝。
3. **条件污染与遗漏**：第168条 root-545、root-547、root-548 错抄前项条件；第172条条件截断于“依法”；第169条延长权限缺少“重大、复杂”；均已按本句重建。
4. **期间与次数**：第157条“十年”移出 time_scope；第169条延长期间由一个月改为半个月；第171条“以二次为限”由 other 改为 prohibition，次数上限保留在 action_key。
5. **继承错误**：第149条 root-493 自引用、第158条 root-522 自引用、第161条 root-529 自引用均清除；第156/168条枚举项直接继承主干；第151条禁止规范继承权限条件。
6. **例外结构**：第151条两项但书移入 root-500 的 exceptions，root-501/502 不再自指；第158条 root-522 承载“不得停止侦查取证”例外，root-523 保留独立禁止规范。
7. **引文**：仅 root-500 为承载但书例外而将 corrected_quote 扩展到第151条完整连续段落；其余 corrected_quote 均为 null。

## 五、拆分、合并与拒绝清单

| norm_id / 条文 | 处理 | 理由 |
|---|---|---|
| `criminal-procedure-law-2012-a153-p0-root-507` | rejected/merge | “应当逮捕”是在逃条件，不是义务；同span的 root-508 已承载发布通缉及追捕权限。 |
| `criminal-procedure-law-2012-a161-p0-root-529` | rejected/merge | “不应对……追究刑事责任”是撤销案件条件；同span的 root-530 已承载撤销义务。 |
| `criminal-procedure-law-2012-a164-p0-root-535` | rejected/merge | 动作仅为“拘留的时候”残片；同span的 root-536 已承载立即释放并发给释放证明。 |
| 第149条 root-493/root-494 | 保留两条 | 延长有效期权限与每次不得超三个月禁止，同span但模态不同；删除自引用。 |
| 第151条 root-501/root-502 | 保留两条 | 诱使犯罪与危险方法是两个独立禁止行为；但书同时附于 root-500 权限例外。 |
| 第153条 root-510/root-511 | 保留两条 | 本级公安机关报请义务与有权上级机关发布权能主体不同。 |
| 第158条 root-522/root-523 | 保留两条 | 身份调查/期限起算义务与不得停止侦查取证禁止不同；root-524 起诉审判权限另存。 |
| 第171条 root-556/root-557 | 保留两条 | 退回补充侦查与自行侦查是并列替代权限，不是重复。 |
| 第139条 root-473 | 工程建议拆分 | 本行只承载禁止使用、调换、损毁；前句“妥善保管或者封存”义务应另拆一条。 |
| 第140、148、160、163、171条复合实例 | 工程建议拆分 | 清点/签收/附卷、采取措施/交执行、证明标准/制作移送、决定/执行、退补/自补等可在后续工程中按主体和模态细分；本稿一行承载。 |

## 六、需法律复核与限制

- `needs_legal_review=0`：100条均可依仓内 normalized 条文确定法律含义。medium 用于主体未明示、复合职权或跨阶段建模，不是实体法疑义。
- 第148条第三款、第149条批准/解除/延长主体未在句内明示，保留“未标明”，不从相邻款错误继承人民检察院主体。
- 第153条 root-511 的上级机关发布权能为条文隐含配置，置信度 medium；第158条 root-524 跨起诉与审判，阶段以 decision 承载，置信度 medium。
- 本片未涉及 major-defects 两项具体法条；skipped-fragments 报告确认表格/附件规范恢复的一般原则，但本片全部为 main 区域，无需恢复碎片。
- 未修改 inventory、黄金集、源码或 Lean 文件；仅写入本报告和同名 JSONL。

## 七、逐条覆盖索引（100/100）

完整修正模板、适用性、继承、证据与官方链接见同目录 [norm-c135.jsonl](<reviews/round2/norm-review/results/norm-c135.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 修正后模态 / 主体 | action_key | 置信度 |
|---:|---|---|---|---|---|---|
| 1 | `criminal-procedure-law-2012-a136-p1-root-466` | 136/p1/root | corrected | permission / 侦查人员 | 不另用搜查证进行搜查 | high |
| 2 | `criminal-procedure-law-2012-a137-p0-root-467` | 137/p0/root | corrected | duty / 侦查人员 | 确保被搜查人或者他的家属、邻居或者其他见证人在场 | high |
| 3 | `criminal-procedure-law-2012-a137-p1-root-468` | 137/p1/root | corrected | duty / 侦查人员 | 由女工作人员搜查妇女的身体 | high |
| 4 | `criminal-procedure-law-2012-a138-p0-root-469` | 138/p0/root | corrected | duty / 侦查人员、被搜查人或者他的家属、邻居或者其他见证人 | 将搜查情况写成笔录，并由侦查人员和被搜查人或者他的家属、邻居或者其他见证人签名或者盖章 | high |
| 5 | `criminal-procedure-law-2012-a138-p0-root-470` | 138/p0/root | corrected | duty / 侦查人员 | 在笔录上注明被搜查人或者其家属在逃或者拒绝签名、盖章的情况 | high |
| 6 | `criminal-procedure-law-2012-a139-p0-root-471` | 139/p0/root | corrected | duty / 侦查人员 | 查封、扣押 | high |
| 7 | `criminal-procedure-law-2012-a139-p0-root-472` | 139/p0/root | corrected | prohibition / 侦查人员 | 查封、扣押与案件无关的财物、文件 | high |
| 8 | `criminal-procedure-law-2012-a139-p1-root-473` | 139/p1/root | corrected | prohibition / 侦查人员 | 使用、调换或者损毁查封、扣押的财物、文件 | high |
| 9 | `criminal-procedure-law-2012-a140-p0-root-474` | 140/p0/root | corrected | duty / 侦查人员、在场见证人、被查封扣押财物文件持有人 | 会同查点清楚，当场开列清单一式二份，由侦查人员、见证人和持有人签名或者盖章，一份交持有人，另一份附卷备查 | medium |
| 10 | `criminal-procedure-law-2012-a141-p0-root-475` | 141/p0/root | corrected | permission / 侦查人员 | 通知邮电机关将有关的邮件、电报检交扣押 | high |
| 11 | `criminal-procedure-law-2012-a141-p1-root-476` | 141/p1/root | corrected | duty / 侦查人员 | 立即通知邮电机关 | high |
| 12 | `criminal-procedure-law-2012-a142-p0-root-477` | 142/p0/root | corrected | permission / 人民检察院、公安机关 | 查询、冻结犯罪嫌疑人的存款、汇款、债券、股票、基金份额等财产 | high |
| 13 | `criminal-procedure-law-2012-a142-p0-root-478` | 142/p0/root | corrected | duty / 有关单位和个人 | 配合 | high |
| 14 | `criminal-procedure-law-2012-a142-p1-root-479` | 142/p1/root | corrected | prohibition / 人民检察院、公安机关 | 重复冻结 | high |
| 15 | `criminal-procedure-law-2012-a143-p0-root-480` | 143/p0/root | corrected | duty / 侦查机关 | 解除查封、扣押、冻结，予以退还 | high |
| 16 | `criminal-procedure-law-2012-a144-p0-root-481` | 144/p0/root | corrected | duty / 侦查机关 | 指派、聘请有专门知识的人进行鉴定 | high |
| 17 | `criminal-procedure-law-2012-a145-p0-root-482` | 145/p0/root | corrected | duty / 鉴定人 | 写出鉴定意见并签名 | high |
| 18 | `criminal-procedure-law-2012-a145-p1-root-483` | 145/p1/root | corrected | liability / 鉴定人 | 故意作虚假鉴定 | high |
| 19 | `criminal-procedure-law-2012-a146-p0-root-484` | 146/p0/root | corrected | duty / 侦查机关 | 将用作证据的鉴定意见告知犯罪嫌疑人、被害人 | high |
| 20 | `criminal-procedure-law-2012-a146-p0-root-485` | 146/p0/root | corrected | permission / 侦查机关 | 补充鉴定或者重新鉴定 | high |
| 21 | `criminal-procedure-law-2012-a147-p0-root-486` | 147/p0/root | corrected | procedure / 未标明 | 对犯罪嫌疑人作精神病鉴定的期间不计入办案期限 | high |
| 22 | `criminal-procedure-law-2012-a148-p0-root-487` | 148/p0/root | corrected | permission / 公安机关 | 采取技术侦查措施 | high |
| 23 | `criminal-procedure-law-2012-a148-p1-root-488` | 148/p1/root | corrected | permission / 人民检察院 | 采取技术侦查措施，按照规定交有关机关执行 | medium |
| 24 | `criminal-procedure-law-2012-a148-p2-root-489` | 148/p2/root | corrected | permission / 未标明 | 采取追捕所必需的技术侦查措施 | medium |
| 25 | `criminal-procedure-law-2012-a149-p0-root-490` | 149/p0/root | corrected | duty / 未标明 | 确定采取技术侦查措施的种类和适用对象 | high |
| 26 | `criminal-procedure-law-2012-a149-p0-root-491` | 149/p0/root | corrected | procedure / 未标明 | 批准决定自签发之日起三个月以内有效 | high |
| 27 | `criminal-procedure-law-2012-a149-p0-root-492` | 149/p0/root | corrected | duty / 未标明 | 及时解除技术侦查措施 | high |
| 28 | `criminal-procedure-law-2012-a149-p0-root-493` | 149/p0/root | corrected | permission / 未标明 | 延长技术侦查措施有效期 | high |
| 29 | `criminal-procedure-law-2012-a149-p0-root-494` | 149/p0/root | corrected | prohibition / 未标明 | 每次延长超过三个月 | high |
| 30 | `criminal-procedure-law-2012-a150-p0-root-495` | 150/p0/root | corrected | duty / 侦查机关 | 严格按照批准的措施种类、适用对象和期限执行技术侦查措施 | high |
| 31 | `criminal-procedure-law-2012-a150-p1-root-496` | 150/p1/root | corrected | duty / 侦查人员 | 保密 | high |
| 32 | `criminal-procedure-law-2012-a150-p1-root-497` | 150/p1/root | corrected | duty / 侦查人员 | 及时销毁 | high |
| 33 | `criminal-procedure-law-2012-a150-p2-root-498` | 150/p2/root | corrected | prohibition / 侦查人员 | 将采取技术侦查措施获取的材料用于其他用途 | high |
| 34 | `criminal-procedure-law-2012-a150-p3-root-499` | 150/p3/root | corrected | duty / 有关单位和个人 | 配合，并对有关情况予以保密 | high |
| 35 | `criminal-procedure-law-2012-a151-p0-root-500` | 151/p0/root | corrected | permission / 有关人员 | 隐匿其身份实施侦查 | high |
| 36 | `criminal-procedure-law-2012-a151-p0-root-501` | 151/p0/root | corrected | prohibition / 有关人员 | 诱使他人犯罪 | high |
| 37 | `criminal-procedure-law-2012-a151-p0-root-502` | 151/p0/root | corrected | prohibition / 有关人员 | 采用可能危害公共安全或者发生重大人身危险的方法 | high |
| 38 | `criminal-procedure-law-2012-a151-p1-root-503` | 151/p1/root | corrected | permission / 公安机关 | 实施控制下交付 | high |
| 39 | `criminal-procedure-law-2012-a152-p0-root-504` | 152/p0/root | corrected | permission / 未标明 | 将依照本节规定采取侦查措施收集的材料作为证据使用 | high |
| 40 | `criminal-procedure-law-2012-a152-p0-root-505` | 152/p0/root | corrected | duty / 未标明 | 采取不暴露有关人员身份、技术方法等保护措施 | high |
| 41 | `criminal-procedure-law-2012-a152-p0-root-506` | 152/p0/root | corrected | permission / 审判人员 | 在庭外对证据进行核实 | high |
| 42 | `criminal-procedure-law-2012-a153-p0-root-507` | 153/p0/root | rejected | — | 拒绝：重复或残片实例 | high |
| 43 | `criminal-procedure-law-2012-a153-p0-root-508` | 153/p0/root | corrected | permission / 公安机关 | 发布通缉令，采取有效措施，追捕归案 | high |
| 44 | `criminal-procedure-law-2012-a153-p1-root-509` | 153/p1/root | corrected | permission / 各级公安机关 | 直接发布通缉令 | high |
| 45 | `criminal-procedure-law-2012-a153-p1-root-510` | 153/p1/root | corrected | duty / 各级公安机关 | 报请有权决定的上级机关发布通缉令 | high |
| 46 | `criminal-procedure-law-2012-a153-p1-root-511` | 153/p1/root | corrected | power / 有权决定的上级机关 | 发布通缉令 | medium |
| 47 | `criminal-procedure-law-2012-a154-p0-root-512` | 154/p0/root | corrected | prohibition / 侦查机关 | 将逮捕后的侦查羁押期限超过二个月 | high |
| 48 | `criminal-procedure-law-2012-a154-p0-root-513` | 154/p0/root | corrected | permission / 侦查机关 | 延长侦查羁押期限一个月 | high |
| 49 | `criminal-procedure-law-2012-a155-p0-root-514` | 155/p0/root | corrected | procedure / 最高人民检察院 | 报请全国人民代表大会常务委员会批准延期审理 | high |
| 50 | `criminal-procedure-law-2012-a156-p0-root-515` | 156/p0/root | corrected | permission / 侦查机关 | 延长侦查羁押期限二个月 | high |
| 51 | `criminal-procedure-law-2012-a156-p1-一-516` | 156/p1/一 | corrected | permission / 侦查机关 | 延长侦查羁押期限二个月 | high |
| 52 | `criminal-procedure-law-2012-a156-p2-二-517` | 156/p2/二 | corrected | permission / 侦查机关 | 延长侦查羁押期限二个月 | high |
| 53 | `criminal-procedure-law-2012-a156-p3-三-518` | 156/p3/三 | corrected | permission / 侦查机关 | 延长侦查羁押期限二个月 | high |
| 54 | `criminal-procedure-law-2012-a156-p4-四-519` | 156/p4/四 | corrected | permission / 侦查机关 | 延长侦查羁押期限二个月 | high |
| 55 | `criminal-procedure-law-2012-a157-p0-root-520` | 157/p0/root | corrected | permission / 侦查机关 | 再延长侦查羁押期限二个月 | high |
| 56 | `criminal-procedure-law-2012-a158-p0-root-521` | 158/p0/root | corrected | procedure / 侦查机关 | 自发现之日起依照本法第一百五十四条的规定重新计算侦查羁押期限 | high |
| 57 | `criminal-procedure-law-2012-a158-p1-root-522` | 158/p1/root | corrected | duty / 侦查机关 | 调查其身份，侦查羁押期限自查清其身份之日起计算 | medium |
| 58 | `criminal-procedure-law-2012-a158-p1-root-523` | 158/p1/root | corrected | prohibition / 侦查机关 | 停止对其犯罪行为的侦查取证 | high |
| 59 | `criminal-procedure-law-2012-a158-p1-root-524` | 158/p1/root | corrected | permission / 人民检察院、人民法院 | 按其自报的姓名起诉、审判 | medium |
| 60 | `criminal-procedure-law-2012-a159-p0-root-525` | 159/p0/root | corrected | duty / 侦查机关 | 听取辩护律师的意见，并记录在案 | high |
| 61 | `criminal-procedure-law-2012-a159-p0-root-526` | 159/p0/root | corrected | duty / 侦查机关 | 将辩护律师提出的书面意见附卷 | high |
| 62 | `criminal-procedure-law-2012-a160-p0-root-527` | 160/p0/root | corrected | duty / 公安机关 | 做到犯罪事实清楚，证据确实、充分，写出起诉意见书，连同案卷材料、证据一并移送同级人民检察院审查决定 | medium |
| 63 | `criminal-procedure-law-2012-a160-p0-root-528` | 160/p0/root | corrected | duty / 公安机关 | 将案件移送情况告知犯罪嫌疑人及其辩护律师 | high |
| 64 | `criminal-procedure-law-2012-a161-p0-root-529` | 161/p0/root | rejected | — | 拒绝：重复或残片实例 | high |
| 65 | `criminal-procedure-law-2012-a161-p0-root-530` | 161/p0/root | corrected | duty / 侦查机关 | 撤销案件 | high |
| 66 | `criminal-procedure-law-2012-a161-p0-root-531` | 161/p0/root | corrected | duty / 侦查机关 | 立即释放，发给释放证明，并且通知原批准逮捕的人民检察院 | high |
| 67 | `criminal-procedure-law-2012-a162-p0-root-532` | 162/p0/root | corrected | procedure / 人民检察院 | 对直接受理的案件的侦查适用本章规定 | high |
| 68 | `criminal-procedure-law-2012-a163-p0-root-533` | 163/p0/root | corrected | procedure / 人民检察院、公安机关 | 由人民检察院作出逮捕、拘留决定，由公安机关执行 | medium |
| 69 | `criminal-procedure-law-2012-a164-p0-root-534` | 164/p0/root | corrected | duty / 人民检察院 | 在拘留后的二十四小时以内进行讯问 | high |
| 70 | `criminal-procedure-law-2012-a164-p0-root-535` | 164/p0/root | rejected | — | 拒绝：重复或残片实例 | high |
| 71 | `criminal-procedure-law-2012-a164-p0-root-536` | 164/p0/root | corrected | duty / 人民检察院 | 立即释放，发给释放证明 | high |
| 72 | `criminal-procedure-law-2012-a165-p0-root-537` | 165/p0/root | corrected | duty / 人民检察院 | 在十四日以内作出逮捕决定 | high |
| 73 | `criminal-procedure-law-2012-a165-p0-root-538` | 165/p0/root | corrected | permission / 人民检察院 | 延长决定逮捕的时间 | high |
| 74 | `criminal-procedure-law-2012-a165-p0-root-539` | 165/p0/root | corrected | duty / 人民检察院 | 立即释放 | high |
| 75 | `criminal-procedure-law-2012-a165-p0-root-540` | 165/p0/root | corrected | duty / 人民检察院 | 依法取保候审或者监视居住 | high |
| 76 | `criminal-procedure-law-2012-a166-p0-root-541` | 166/p0/root | confirmed_correct | duty / 人民检察院 | 作出提起公诉、不起诉或者撤销案件的决定 | high |
| 77 | `criminal-procedure-law-2012-a167-p0-root-542` | 167/p0/root | corrected | procedure / 人民检察院 | 审查决定提起公诉案件 | high |
| 78 | `criminal-procedure-law-2012-a168-p0-root-543` | 168/p0/root | corrected | duty / 人民检察院 | 查明下列事项 | high |
| 79 | `criminal-procedure-law-2012-a168-p1-一-544` | 168/p1/一 | corrected | duty / 人民检察院 | 查明犯罪事实、情节是否清楚，证据是否确实、充分，犯罪性质和罪名的认定是否正确 | high |
| 80 | `criminal-procedure-law-2012-a168-p2-二-545` | 168/p2/二 | corrected | duty / 人民检察院 | 查明有无遗漏罪行和其他应当追究刑事责任的人 | high |
| 81 | `criminal-procedure-law-2012-a168-p3-三-546` | 168/p3/三 | corrected | duty / 人民检察院 | 查明是否属于不应追究刑事责任的情形 | high |
| 82 | `criminal-procedure-law-2012-a168-p4-四-547` | 168/p4/四 | corrected | duty / 人民检察院 | 查明有无附带民事诉讼 | high |
| 83 | `criminal-procedure-law-2012-a168-p5-五-548` | 168/p5/五 | corrected | duty / 人民检察院 | 查明侦查活动是否合法 | high |
| 84 | `criminal-procedure-law-2012-a169-p0-root-549` | 169/p0/root | corrected | duty / 人民检察院 | 在一个月以内作出决定 | high |
| 85 | `criminal-procedure-law-2012-a169-p0-root-550` | 169/p0/root | corrected | permission / 人民检察院 | 延长半个月 | high |
| 86 | `criminal-procedure-law-2012-a169-p1-root-551` | 169/p1/root | corrected | procedure / 人民检察院 | 从改变后的人民检察院收到案件之日起计算审查起诉期限 | high |
| 87 | `criminal-procedure-law-2012-a170-p0-root-552` | 170/p0/root | corrected | duty / 人民检察院 | 讯问犯罪嫌疑人，听取辩护人、被害人及其诉讼代理人的意见，并记录在案 | high |
| 88 | `criminal-procedure-law-2012-a170-p0-root-553` | 170/p0/root | corrected | duty / 人民检察院 | 将辩护人、被害人及其诉讼代理人提出的书面意见附卷 | high |
| 89 | `criminal-procedure-law-2012-a171-p0-root-554` | 171/p0/root | corrected | permission / 人民检察院 | 要求公安机关提供法庭审判所必需的证据材料 | high |
| 90 | `criminal-procedure-law-2012-a171-p0-root-555` | 171/p0/root | corrected | permission / 人民检察院 | 要求其对证据收集的合法性作出说明 | high |
| 91 | `criminal-procedure-law-2012-a171-p1-root-556` | 171/p1/root | corrected | permission / 人民检察院 | 退回公安机关补充侦查 | high |
| 92 | `criminal-procedure-law-2012-a171-p1-root-557` | 171/p1/root | corrected | permission / 人民检察院 | 自行侦查 | high |
| 93 | `criminal-procedure-law-2012-a171-p2-root-558` | 171/p2/root | corrected | duty / 公安机关、人民检察院 | 在一个月以内补充侦查完毕 | medium |
| 94 | `criminal-procedure-law-2012-a171-p2-root-559` | 171/p2/root | corrected | prohibition / 公安机关、人民检察院 | 补充侦查超过二次 | high |
| 95 | `criminal-procedure-law-2012-a171-p2-root-560` | 171/p2/root | corrected | procedure / 人民检察院 | 重新计算审查起诉期限 | high |
| 96 | `criminal-procedure-law-2012-a171-p3-root-561` | 171/p3/root | confirmed_correct | duty / 人民检察院 | 作出不起诉的决定 | high |
| 97 | `criminal-procedure-law-2012-a172-p0-root-562` | 172/p0/root | corrected | duty / 人民检察院 | 作出起诉决定，按照审判管辖的规定向人民法院提起公诉，并将案卷材料、证据移送人民法院 | high |
| 98 | `criminal-procedure-law-2012-a173-p0-root-563` | 173/p0/root | corrected | duty / 人民检察院 | 作出不起诉决定 | high |
| 99 | `criminal-procedure-law-2012-a173-p1-root-564` | 173/p1/root | corrected | permission / 人民检察院 | 作出不起诉决定 | high |
| 100 | `criminal-procedure-law-2012-a173-p2-root-565` | 173/p2/root | confirmed_correct | duty / 人民检察院 | 同时对侦查中查封、扣押、冻结的财物解除查封、扣押、冻结 | high |
