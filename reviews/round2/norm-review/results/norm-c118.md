# norm-c118 规范逐条复核报告

## 一、范围、依据与判定口径

- 复核对象：[norm-c118.jsonl](<reviews/round2/norm-review/slices-compact/norm-c118.jsonl>) 全部 **100** 个实例，均为 `criminal-law-2020`（《中华人民共和国刑法》2020年 normalized 版本）第133—155条，含第一百三十三/一百三十四/一百三十五/一百三十九/一百四十二条之一。
- 原文依据：[criminal-law-2020.json](<data/normalized/criminal-law-2020.json#L1921-L2313>)；库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>)。程序化核对结果：100/100 norm_id 唯一且在 inventory 中存在，100/100 quote 与对应条文连续子串逐字一致，100/100 为 `region=main`、`table={}`。因此所有 `corrected_quote` 均为 null。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)/[major-defects.json](<reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 两项针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词/整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 中刑法27个隔离碎片均为第452条附件（2个应恢复规范、25个仅证据），不在本片范围。
- 官方来源：国家法律法规数据库《中华人民共和国刑法》<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92>。仅复核仓内2020年文本，不回填其他版本。

判定口径：

1. **模态**：规定犯罪构成并配置刑罚的主句、刑档及列举适用分支为 `penalty`；“依照……定罪处罚/规定处罚”为 `procedure`。条文中“国家禁止进出口”“国务院药品监督管理部门”等是对象属性或规范依据，不得据此标 `prohibition` 或以其为主体。
2. **主体**：只写实际行为人或受罚单位。驾驶人员、消防监督机构、国家规定等作为受害对象、通知者或规范依据时不得充当主体；条文未明示主体者保留“未标明”，不臆造。
3. **动作与后果**：`action_key` 去除条号、项号和刑罚，保留构成行为；`action_text` 保留完整引文；刑罚、罚金、没收财产及参照处罚后果进入 `consequence`。
4. **条件与继承**：基本犯、主观目的、数额/税额、危害结果、加重或减轻情节进入 `conditions`；择一关系必须保留在同一个条件的“或者”中。加减档继承基本犯，情节较轻不继承情节严重档，并列分项直接继承主干而不串联。
5. **阶段**：本片均为分则犯罪构成、刑罚配置或定罪处罚规则，统一 `stage=general`；原 `execution`、`service` 均属错标。
6. **拆分/合并/拒绝**：有独立刑罚的主干与列举分支保留，并通过 `inherited_from` 继承；第153条纯引领句拒绝，其排除范围并入三个税额档；第151条第二款重复实例拒绝。受“一输入一行”限制，第一百四十二条之一四个列举项以同一 `consequence` 完整承载基本档与加重档，并在证据中标注工程拆分建议。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 98 |
| rejected | 2 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **90**、medium **10**、low **0**。

修正后模态分布：penalty=79、procedure=19。

| 字段 | 修正实例数 |
|---|---:|
| modality | 71 |
| actor_role | 60 |
| action_key | 98 |
| consequence | 98 |
| stage | 31 |
| conditions | 98 |
| exceptions | 1 |
| time_scope | 71 |
| priority | 0 |

非空 `corrected_inherited_from` 的修正实例共 **62** 个。`needs_legal_review=0`：本片无实体法律争议；少数 `medium` 仅因条文中主体角色需解释或第142条之一双档承载属于工程粒度选择。

## 三、主要缺陷与修复

1. **模态泛化/错判**：67个 `other` 及18个 `procedure` 原实例需按犯罪构成、刑罚配置、参照处罚重新分层；4个 `prohibition` 均为“国家禁止进出口/进口物品”对象属性误触发，不是独立禁止规范。
2. **主体错绑**：第133条之二驾驶人员是受暴力对象；第135、137、138、139条“国家规定”“消防监督机构”不是受罚主体；第142条之一“国务院药品监督管理部门”是禁药确定机关；第145—148条应补生产者、销售者；第150—153条单位犯罪不能只标“人员”。
3. **动作整句或残片**：清除所有条号/项号；第151条第二款原动作被“国家禁止进出口”截断，第155条第一项原动作以“进口物品的或者……”残片出现。
4. **阶段错标**：30个 `execution`、2个 `service` 全部改为 `general`。第139条消防通知不属于service，第153条单位处罚也不是execution。
5. **条件污染/遗漏**：删除“下列”占位与整句重复；第133条之一、第134条之一、第142条之一完整恢复列举情形；第140条四档金额、第153条三项税额及“一年内二次行政处罚后又走私”完整保留；加减档补基本犯条件。
6. **例外与继承**：第149条“但是销售金额五万元以上”移入conditions，`exceptions=[]`，`priority=exception`；第149条第二款不继承第一款；第151、152条情节较轻档改为继承基本犯而非情节严重档；并列分项不再串联。
7. **引文与表格**：100/100引文准确，无需 corrected_quote；全部 `table={}`，不涉及 skipped-fragments 的表格/附件恢复。

## 四、拒绝与合并清单

| norm_id | 处理 | 理由 |
|---|---|---|
| `criminal-law-2020-a151-p1-root-459` | rejected | 《刑法》第151条（normalized L2247；inventory span 96-159）：与a151-p1-root-458引文及span完全相同的重复抽取；action_key为“进出口的珍贵动物及其制品的处……”残片，conditions误用前款“情节较轻”，应拒绝并由458承载完整规则。 引文本身逐字准确，region=main、table={}。 |
| `criminal-law-2020-a153-p0-root-471` | rejected | 《刑法》第153条（normalized L2275；inventory span 0-65）：本款以冒号引出三项税额刑档，自身没有独立刑罚；排除第151、152、347条的范围已并入472—474的conditions，故拒绝该结构性引领实例。 引文本身逐字准确，region=main、table={}。 |

合并/拆分边界：

- `a153-p0-root-471` 的“第一百五十一条、第一百五十二条、第三百四十七条规定以外”范围已完整并入 `a153-p1-一-472`、`a153-p2-二-473`、`a153-p3-三-474` 的 conditions；三个税额档不互相继承。
- `a151-p1-root-459` 与458同引文、同span，拒绝重复，由458承载第二款基本档。
- 第133条之一、第134条之一、第142条之一、第154/155条列举项保留为继承分支，未将其误立为独立义务/禁止；每个分支的 `inherited_from` 直接指向主干。
- 第142条之一四个列举项同时承接430基本档与431加重档；`consequence` 保留两档，`time_scope` 写“三年以下；三年以上七年以下”。若工程侧要求单档单实例，应按两档再拆，不能删除任一档。

## 五、逐条覆盖索引

完整修正模板、适用性、继承、证据与官方链接见同目录 [norm-c118.jsonl](<reviews/round2/norm-review/results/norm-c118.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 修正后模态/主体 | action_key | time_scope | 置信度 |
|---:|---|---|---|---|---|---|---|
| 1 | `criminal-law-2020-a133-p0-root-384` | 133/p0/root | corrected | penalty / 未标明 | 违反交通运输管理法规，因而发生重大事故，致人重伤、死亡或者使公私财产遭受重大损失 | 三年以下 | high |
| 2 | `criminal-law-2020-a133-p0-root-385` | 133/p0/root | corrected | penalty / 未标明 | 交通运输肇事后逃逸或者有其他特别恶劣情节 | 三年以上七年以下 | high |
| 3 | `criminal-law-2020-a133-p0-root-386` | 133/p0/root | corrected | penalty / 未标明 | 因逃逸致人死亡 | 七年以上 | high |
| 4 | `criminal-law-2020-a133之一-p0-root-387` | 133之一/p0/root | corrected | penalty / 机动车驾驶人 | 在道路上驾驶机动车，实施追逐竞驶、醉酒驾驶、违规从事校车或旅客运输、违规运输危险化学品行为之一 | — | high |
| 5 | `criminal-law-2020-a133之一-p1-一-388` | 133之一/p1/一 | corrected | penalty / 机动车驾驶人 | 追逐竞驶 | — | high |
| 6 | `criminal-law-2020-a133之一-p2-二-389` | 133之一/p2/二 | corrected | penalty / 机动车驾驶人 | 醉酒驾驶机动车 | — | high |
| 7 | `criminal-law-2020-a133之一-p3-三-390` | 133之一/p3/三 | corrected | penalty / 机动车驾驶人 | 从事校车业务或者旅客运输，严重超过额定乘员载客，或者严重超过规定时速行驶 | — | high |
| 8 | `criminal-law-2020-a133之一-p4-四-391` | 133之一/p4/四 | corrected | penalty / 机动车驾驶人 | 违反危险化学品安全管理规定运输危险化学品，危及公共安全 | — | high |
| 9 | `criminal-law-2020-a133之一-p5-root-392` | 133之一/p5/root | corrected | procedure / 机动车所有人、管理人 | 对前款第三项、第四项行为负有直接责任，依照前款的规定处罚 | — | high |
| 10 | `criminal-law-2020-a133之一-p6-root-393` | 133之一/p6/root | corrected | procedure / 未标明 | 有前两款行为，同时构成其他犯罪的，依照处罚较重的规定定罪处罚 | — | high |
| 11 | `criminal-law-2020-a133之二-p0-root-394` | 133之二/p0/root | corrected | penalty / 未标明 | 对行驶中的公共交通工具的驾驶人员使用暴力或者抢控驾驶操纵装置，干扰公共交通工具正常行驶，危及公共安全 | 一年以下 | high |
| 12 | `criminal-law-2020-a133之二-p1-root-395` | 133之二/p1/root | corrected | procedure / 前款规定的驾驶人员 | 在行驶的公共交通工具上擅离职守，与他人互殴或者殴打他人，危及公共安全，依照前款的规定处罚 | — | high |
| 13 | `criminal-law-2020-a133之二-p2-root-396` | 133之二/p2/root | corrected | procedure / 未标明 | 有前两款行为，同时构成其他犯罪的，依照处罚较重的规定定罪处罚 | — | high |
| 14 | `criminal-law-2020-a134-p0-root-397` | 134/p0/root | corrected | penalty / 未标明 | 在生产、作业中违反有关安全管理的规定，因而发生重大伤亡事故或者造成其他严重后果 | 三年以下 | high |
| 15 | `criminal-law-2020-a134-p0-root-398` | 134/p0/root | corrected | penalty / 未标明 | 在生产、作业中违反有关安全管理的规定，因而发生重大伤亡事故或者造成其他严重后果，情节特别恶劣 | 三年以上七年以下 | high |
| 16 | `criminal-law-2020-a134-p1-root-399` | 134/p1/root | corrected | penalty / 强令者、冒险组织作业者 | 强令他人违章冒险作业，或者明知存在重大事故隐患而不排除，仍冒险组织作业，因而发生重大伤亡事故或者造成其他严重后果 | 五年以下 | medium |
| 17 | `criminal-law-2020-a134-p1-root-400` | 134/p1/root | corrected | penalty / 强令者、冒险组织作业者 | 强令他人违章冒险作业，或者明知存在重大事故隐患而不排除，仍冒险组织作业，因而发生重大伤亡事故或者造成其他严重后果，情节特别恶劣 | 五年以上 | medium |
| 18 | `criminal-law-2020-a134之一-p0-root-401` | 134之一/p0/root | corrected | penalty / 未标明 | 在生产、作业中违反有关安全管理的规定，实施关闭破坏安全设备、拒不执行整改指令、未经批准许可从事高度危险作业行为之一，具有现实危险 | 一年以下 | high |
| 19 | `criminal-law-2020-a134之一-p1-一-402` | 134之一/p1/一 | corrected | penalty / 未标明 | 关闭、破坏直接关系生产安全的监控、报警、防护、救生设备、设施，或者篡改、隐瞒、销毁其相关数据、信息 | — | high |
| 20 | `criminal-law-2020-a134之一-p2-二-403` | 134之一/p2/二 | corrected | penalty / 未标明 | 因存在重大事故隐患被依法责令停产停业、停止施工、停止使用有关设备、设施、场所或者立即采取排除危险的整改措施，而拒不执行 | — | high |
| 21 | `criminal-law-2020-a134之一-p3-三-404` | 134之一/p3/三 | corrected | penalty / 未标明 | 涉及安全生产的事项未经依法批准或者许可，擅自从事矿山开采、金属冶炼、建筑施工，以及危险物品生产、经营、储存等高度危险的生产作业活动 | — | high |
| 22 | `criminal-law-2020-a135-p0-root-405` | 135/p0/root | corrected | penalty / 直接负责的主管人员和其他直接责任人员 | 安全生产设施或者安全生产条件不符合国家规定，因而发生重大伤亡事故或者造成其他严重后果 | 三年以下 | high |
| 23 | `criminal-law-2020-a135-p0-root-406` | 135/p0/root | corrected | penalty / 直接负责的主管人员和其他直接责任人员 | 安全生产设施或者安全生产条件不符合国家规定，因而发生重大伤亡事故或者造成其他严重后果，情节特别恶劣 | 三年以上七年以下 | high |
| 24 | `criminal-law-2020-a135之一-p0-root-407` | 135之一/p0/root | corrected | penalty / 直接负责的主管人员和其他直接责任人员 | 举办大型群众性活动违反安全管理规定，因而发生重大伤亡事故或者造成其他严重后果 | 三年以下 | high |
| 25 | `criminal-law-2020-a135之一-p0-root-408` | 135之一/p0/root | corrected | penalty / 直接负责的主管人员和其他直接责任人员 | 举办大型群众性活动违反安全管理规定，因而发生重大伤亡事故或者造成其他严重后果，情节特别恶劣 | 三年以上七年以下 | high |
| 26 | `criminal-law-2020-a136-p0-root-409` | 136/p0/root | corrected | penalty / 未标明 | 违反爆炸性、易燃性、放射性、毒害性、腐蚀性物品的管理规定，在生产、储存、运输、使用中发生重大事故，造成严重后果 | 三年以下 | high |
| 27 | `criminal-law-2020-a136-p0-root-410` | 136/p0/root | corrected | penalty / 未标明 | 违反爆炸性、易燃性、放射性、毒害性、腐蚀性物品的管理规定，在生产、储存、运输、使用中发生重大事故，造成严重后果，后果特别严重 | 三年以上七年以下 | high |
| 28 | `criminal-law-2020-a137-p0-root-411` | 137/p0/root | corrected | penalty / 直接责任人员 | 建设单位、设计单位、施工单位、工程监理单位违反国家规定，降低工程质量标准，造成重大安全事故 | 五年以下 | high |
| 29 | `criminal-law-2020-a137-p0-root-412` | 137/p0/root | corrected | penalty / 直接责任人员 | 建设单位、设计单位、施工单位、工程监理单位违反国家规定，降低工程质量标准，造成重大安全事故，后果特别严重 | 五年以上十年以下 | high |
| 30 | `criminal-law-2020-a138-p0-root-413` | 138/p0/root | corrected | penalty / 直接责任人员 | 明知校舍或者教育教学设施有危险，而不采取措施或者不及时报告，致使发生重大伤亡事故 | 三年以下 | high |
| 31 | `criminal-law-2020-a138-p0-root-414` | 138/p0/root | corrected | penalty / 直接责任人员 | 明知校舍或者教育教学设施有危险，而不采取措施或者不及时报告，致使发生重大伤亡事故，后果特别严重 | 三年以上七年以下 | high |
| 32 | `criminal-law-2020-a139-p0-root-415` | 139/p0/root | corrected | penalty / 直接责任人员 | 违反消防管理法规，经消防监督机构通知采取改正措施而拒绝执行，造成严重后果 | 三年以下 | high |
| 33 | `criminal-law-2020-a139-p0-root-416` | 139/p0/root | corrected | penalty / 直接责任人员 | 违反消防管理法规，经消防监督机构通知采取改正措施而拒绝执行，造成严重后果，后果特别严重 | 三年以上七年以下 | high |
| 34 | `criminal-law-2020-a139之一-p0-root-417` | 139之一/p0/root | corrected | penalty / 负有报告职责的人员 | 在安全事故发生后，负有报告职责的人员不报或者谎报事故情况，贻误事故抢救，情节严重 | 三年以下 | high |
| 35 | `criminal-law-2020-a139之一-p0-root-418` | 139之一/p0/root | corrected | penalty / 负有报告职责的人员 | 在安全事故发生后，负有报告职责的人员不报或者谎报事故情况，贻误事故抢救，情节严重，情节特别严重 | 三年以上七年以下 | high |
| 36 | `criminal-law-2020-a140-p0-root-419` | 140/p0/root | corrected | penalty / 生产者、销售者 | 生产者、销售者在产品中掺杂、掺假，以假充真，以次充好或者以不合格产品冒充合格产品 | 二年以下 | high |
| 37 | `criminal-law-2020-a140-p0-root-420` | 140/p0/root | corrected | penalty / 生产者、销售者 | 销售掺杂、掺假、以假充真、以次充好或者以不合格产品冒充合格产品的产品 | 二年以上七年以下 | high |
| 38 | `criminal-law-2020-a140-p0-root-421` | 140/p0/root | corrected | penalty / 生产者、销售者 | 销售掺杂、掺假、以假充真、以次充好或者以不合格产品冒充合格产品的产品 | 七年以上 | high |
| 39 | `criminal-law-2020-a140-p0-root-422` | 140/p0/root | corrected | penalty / 生产者、销售者 | 销售掺杂、掺假、以假充真、以次充好或者以不合格产品冒充合格产品的产品 | 十五年有期徒刑或者无期徒刑 | high |
| 40 | `criminal-law-2020-a141-p0-root-423` | 141/p0/root | corrected | penalty / 未标明 | 生产、销售假药 | 三年以下 | high |
| 41 | `criminal-law-2020-a141-p0-root-424` | 141/p0/root | corrected | penalty / 未标明 | 生产、销售假药，对人体健康造成严重危害或者有其他严重情节 | 三年以上十年以下 | high |
| 42 | `criminal-law-2020-a141-p0-root-425` | 141/p0/root | corrected | penalty / 未标明 | 生产、销售假药，致人死亡或者有其他特别严重情节 | 十年以上有期徒刑、无期徒刑或者死刑 | high |
| 43 | `criminal-law-2020-a141-p1-root-426` | 141/p1/root | corrected | procedure / 药品使用单位的人员 | 明知是假药而提供给他人使用，依照前款的规定处罚 | — | high |
| 44 | `criminal-law-2020-a142-p0-root-427` | 142/p0/root | corrected | penalty / 未标明 | 生产、销售劣药，对人体健康造成严重危害 | 三年以上十年以下 | high |
| 45 | `criminal-law-2020-a142-p0-root-428` | 142/p0/root | corrected | penalty / 未标明 | 生产、销售劣药，对人体健康造成严重危害，后果特别严重 | 十年以上有期徒刑或者无期徒刑 | high |
| 46 | `criminal-law-2020-a142-p1-root-429` | 142/p1/root | corrected | procedure / 药品使用单位的人员 | 明知是劣药而提供给他人使用，依照前款的规定处罚 | — | high |
| 47 | `criminal-law-2020-a142之一-p0-root-430` | 142之一/p0/root | corrected | penalty / 未标明 | 违反药品管理法规，实施第（一）至（四）项行为之一，足以严重危害人体健康 | 三年以下 | high |
| 48 | `criminal-law-2020-a142之一-p0-root-431` | 142之一/p0/root | corrected | penalty / 未标明 | 违反药品管理法规，实施第（一）至（四）项行为之一，对人体健康造成严重危害或者有其他严重情节 | 三年以上七年以下 | medium |
| 49 | `criminal-law-2020-a142之一-p1-一-432` | 142之一/p1/一 | corrected | penalty / 未标明 | 生产、销售国务院药品监督管理部门禁止使用的药品 | 三年以下；三年以上七年以下 | medium |
| 50 | `criminal-law-2020-a142之一-p2-二-433` | 142之一/p2/二 | corrected | penalty / 未标明 | 未取得药品相关批准证明文件生产、进口药品或者明知是上述药品而销售 | 三年以下；三年以上七年以下 | medium |
| 51 | `criminal-law-2020-a142之一-p3-三-434` | 142之一/p3/三 | corrected | penalty / 未标明 | 药品申请注册中提供虚假的证明、数据、资料、样品或者采取其他欺骗手段 | 三年以下；三年以上七年以下 | medium |
| 52 | `criminal-law-2020-a142之一-p4-四-435` | 142之一/p4/四 | corrected | penalty / 未标明 | 编造生产、检验记录 | 三年以下；三年以上七年以下 | medium |
| 53 | `criminal-law-2020-a142之一-p5-root-436` | 142之一/p5/root | corrected | procedure / 未标明 | 有前款行为，同时又构成本法第一百四十一条、第一百四十二条规定之罪或者其他犯罪的，依照处罚较重的规定定罪处罚 | — | high |
| 54 | `criminal-law-2020-a143-p0-root-437` | 143/p0/root | corrected | penalty / 未标明 | 生产、销售不符合食品安全标准的食品，足以造成严重食物中毒事故或者其他严重食源性疾病 | 三年以下 | high |
| 55 | `criminal-law-2020-a143-p0-root-438` | 143/p0/root | corrected | penalty / 未标明 | 生产、销售不符合食品安全标准的食品，对人体健康造成严重危害或者有其他严重情节 | 三年以上七年以下 | high |
| 56 | `criminal-law-2020-a143-p0-root-439` | 143/p0/root | corrected | penalty / 未标明 | 生产、销售不符合食品安全标准的食品，后果特别严重 | 七年以上有期徒刑或者无期徒刑 | high |
| 57 | `criminal-law-2020-a144-p0-root-440` | 144/p0/root | corrected | penalty / 未标明 | 在生产、销售的食品中掺入有毒、有害的非食品原料，或者销售明知掺有有毒、有害的非食品原料的食品 | 五年以下 | high |
| 58 | `criminal-law-2020-a144-p0-root-441` | 144/p0/root | corrected | penalty / 未标明 | 在生产、销售的食品中掺入有毒、有害的非食品原料，或者销售明知掺有有毒、有害的非食品原料的食品，对人体健康造成严重危害或者有其他严重情节 | 五年以上十年以下 | high |
| 59 | `criminal-law-2020-a144-p0-root-442` | 144/p0/root | corrected | procedure / 未标明 | 实施第一百四十四条有毒有害食品犯罪，致人死亡或者有其他特别严重情节，依照本法第一百四十一条的规定处罚 | — | high |
| 60 | `criminal-law-2020-a145-p0-root-443` | 145/p0/root | corrected | penalty / 生产者、销售者 | 生产或者销售不符合保障人体健康的国家标准、行业标准的医疗器械、医用卫生材料，足以严重危害人体健康 | 三年以下 | high |
| 61 | `criminal-law-2020-a145-p0-root-444` | 145/p0/root | corrected | penalty / 生产者、销售者 | 生产或者销售不符合保障人体健康的国家标准、行业标准的医疗器械、医用卫生材料，对人体健康造成严重危害 | 三年以上十年以下 | high |
| 62 | `criminal-law-2020-a145-p0-root-445` | 145/p0/root | corrected | penalty / 生产者、销售者 | 生产或者销售不符合保障人体健康的国家标准、行业标准的医疗器械、医用卫生材料，后果特别严重 | 十年以上有期徒刑或者无期徒刑 | high |
| 63 | `criminal-law-2020-a146-p0-root-446` | 146/p0/root | corrected | penalty / 生产者、销售者 | 生产或者销售不符合保障人身、财产安全的国家标准、行业标准的产品，造成严重后果 | 五年以下 | high |
| 64 | `criminal-law-2020-a146-p0-root-447` | 146/p0/root | corrected | penalty / 生产者、销售者 | 生产或者销售不符合保障人身、财产安全的国家标准、行业标准的产品，后果特别严重 | 五年以上 | high |
| 65 | `criminal-law-2020-a147-p0-root-448` | 147/p0/root | corrected | penalty / 生产者、销售者 | 生产假农药、假兽药、假化肥，销售明知是假的或者失去使用效能的农药、兽药、化肥、种子，或者以不合格的农药、兽药、化肥、种子冒充合格的农药、兽药、化肥、种子，使生产遭受较大损失 | 三年以下 | high |
| 66 | `criminal-law-2020-a147-p0-root-449` | 147/p0/root | corrected | penalty / 生产者、销售者 | 实施第一百四十七条假劣农资犯罪，使生产遭受重大损失 | 三年以上七年以下 | high |
| 67 | `criminal-law-2020-a147-p0-root-450` | 147/p0/root | corrected | penalty / 生产者、销售者 | 实施第一百四十七条假劣农资犯罪，使生产遭受特别重大损失 | 七年以上有期徒刑或者无期徒刑 | high |
| 68 | `criminal-law-2020-a148-p0-root-451` | 148/p0/root | corrected | penalty / 生产者、销售者 | 生产不符合卫生标准的化妆品或者销售明知是不符合卫生标准的化妆品，造成严重后果 | 三年以下 | high |
| 69 | `criminal-law-2020-a149-p0-root-452` | 149/p0/root | corrected | procedure / 未标明 | 生产、销售本节第一百四十一条至第一百四十八条所列产品，不构成各该条规定的犯罪但销售金额在五万元以上，依照本节第一百四十条的规定定罪处罚 | — | high |
| 70 | `criminal-law-2020-a149-p1-root-453` | 149/p1/root | corrected | procedure / 未标明 | 生产、销售本节第一百四十一条至第一百四十八条所列产品，同时构成各该条犯罪和本节第一百四十条之罪，依照处罚较重的规定定罪处罚 | — | high |
| 71 | `criminal-law-2020-a150-p0-root-454` | 150/p0/root | corrected | procedure / 单位 | 单位犯本节第一百四十条至第一百四十八条规定之罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照各该条的规定处罚 | — | medium |
| 72 | `criminal-law-2020-a151-p0-root-455` | 151/p0/root | corrected | penalty / 未标明 | 走私武器、弹药、核材料或者伪造的货币 | 七年以上 | high |
| 73 | `criminal-law-2020-a151-p0-root-456` | 151/p0/root | corrected | penalty / 未标明 | 走私武器、弹药、核材料或者伪造的货币，情节特别严重 | 无期徒刑 | high |
| 74 | `criminal-law-2020-a151-p0-root-457` | 151/p0/root | corrected | penalty / 未标明 | 走私武器、弹药、核材料或者伪造的货币，情节较轻 | 三年以上七年以下 | high |
| 75 | `criminal-law-2020-a151-p1-root-458` | 151/p1/root | corrected | penalty / 未标明 | 走私国家禁止出口的文物、黄金、白银和其他贵金属或者国家禁止进出口的珍贵动物及其制品 | 五年以上十年以下 | high |
| 76 | `criminal-law-2020-a151-p1-root-459` | 151/p1/root | rejected | — | — | — | high |
| 77 | `criminal-law-2020-a151-p1-root-460` | 151/p1/root | corrected | penalty / 未标明 | 走私国家禁止出口的文物、黄金、白银和其他贵金属或者国家禁止进出口的珍贵动物及其制品，情节特别严重 | 十年以上有期徒刑或者无期徒刑 | high |
| 78 | `criminal-law-2020-a151-p1-root-461` | 151/p1/root | corrected | penalty / 未标明 | 走私国家禁止出口的文物、黄金、白银和其他贵金属或者国家禁止进出口的珍贵动物及其制品，情节较轻 | 五年以下 | high |
| 79 | `criminal-law-2020-a151-p2-root-462` | 151/p2/root | corrected | penalty / 未标明 | 走私珍稀植物及其制品等国家禁止进出口的其他货物、物品 | 五年以下 | high |
| 80 | `criminal-law-2020-a151-p2-root-463` | 151/p2/root | corrected | penalty / 未标明 | 走私珍稀植物及其制品等国家禁止进出口的其他货物、物品，情节严重 | 五年以上 | high |
| 81 | `criminal-law-2020-a151-p3-root-464` | 151/p3/root | corrected | procedure / 单位 | 单位犯本条规定之罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照本条各款的规定处罚 | — | medium |
| 82 | `criminal-law-2020-a152-p0-root-465` | 152/p0/root | corrected | penalty / 未标明 | 以牟利或者传播为目的，走私淫秽的影片、录像带、录音带、图片、书刊或者其他淫秽物品 | 三年以上十年以下 | high |
| 83 | `criminal-law-2020-a152-p0-root-466` | 152/p0/root | corrected | penalty / 未标明 | 以牟利或者传播为目的，走私淫秽的影片、录像带、录音带、图片、书刊或者其他淫秽物品，情节严重 | 十年以上有期徒刑或者无期徒刑 | high |
| 84 | `criminal-law-2020-a152-p0-root-467` | 152/p0/root | corrected | penalty / 未标明 | 以牟利或者传播为目的，走私淫秽的影片、录像带、录音带、图片、书刊或者其他淫秽物品，情节较轻 | 三年以下 | high |
| 85 | `criminal-law-2020-a152-p1-root-468` | 152/p1/root | corrected | penalty / 未标明 | 逃避海关监管，将境外固体废物、液态废物和气态废物运输进境，情节严重 | 五年以下 | high |
| 86 | `criminal-law-2020-a152-p1-root-469` | 152/p1/root | corrected | penalty / 未标明 | 逃避海关监管，将境外固体废物、液态废物和气态废物运输进境，情节严重，情节特别严重 | 五年以上 | high |
| 87 | `criminal-law-2020-a152-p2-root-470` | 152/p2/root | corrected | procedure / 单位 | 单位犯前两款罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前两款的规定处罚 | — | medium |
| 88 | `criminal-law-2020-a153-p0-root-471` | 153/p0/root | rejected | — | — | — | high |
| 89 | `criminal-law-2020-a153-p1-一-472` | 153/p1/一 | corrected | penalty / 未标明 | 走私本法第一百五十一条、第一百五十二条、第三百四十七条规定以外的货物、物品，偷逃应缴税额较大或者一年内曾因走私被给予二次行政处罚后又走私 | 三年以下 | high |
| 90 | `criminal-law-2020-a153-p2-二-473` | 153/p2/二 | corrected | penalty / 未标明 | 走私本法第一百五十一条、第一百五十二条、第三百四十七条规定以外的货物、物品，偷逃应缴税额巨大或者有其他严重情节 | 三年以上十年以下 | high |
| 91 | `criminal-law-2020-a153-p3-三-474` | 153/p3/三 | corrected | penalty / 未标明 | 走私本法第一百五十一条、第一百五十二条、第三百四十七条规定以外的货物、物品，偷逃应缴税额特别巨大或者有其他特别严重情节 | 十年以上有期徒刑或者无期徒刑 | high |
| 92 | `criminal-law-2020-a153-p4-root-475` | 153/p4/root | corrected | penalty / 单位 | 单位犯前款罪，对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员处三年以下有期徒刑或者拘役 | 三年以下 | high |
| 93 | `criminal-law-2020-a153-p4-root-476` | 153/p4/root | corrected | penalty / 单位 | 单位犯前款罪，情节严重，对其直接负责的主管人员和其他直接责任人员处三年以上十年以下有期徒刑 | 三年以上十年以下 | high |
| 94 | `criminal-law-2020-a153-p4-root-477` | 153/p4/root | corrected | penalty / 单位 | 单位犯前款罪，情节特别严重，对其直接负责的主管人员和其他直接责任人员处十年以上有期徒刑 | 十年以上 | high |
| 95 | `criminal-law-2020-a153-p5-root-478` | 153/p5/root | corrected | procedure / 未标明 | 按照累计走私货物、物品的偷逃应缴税额处罚 | — | high |
| 96 | `criminal-law-2020-a154-p0-root-479` | 154/p0/root | corrected | procedure / 走私行为人 | 依照本法第一百五十三条的规定定罪处罚 | — | high |
| 97 | `criminal-law-2020-a154-p1-一-480` | 154/p1/一 | corrected | procedure / 走私行为人 | 未经海关许可并且未补缴应缴税额，擅自将批准进口的来料加工、来件装配、补偿贸易的原材料、零件、制成品、设备等保税货物，在境内销售牟利 | — | high |
| 98 | `criminal-law-2020-a154-p2-二-481` | 154/p2/二 | corrected | procedure / 走私行为人 | 未经海关许可并且未补缴应缴税额，擅自将特定减税、免税进口的货物、物品，在境内销售牟利 | — | high |
| 99 | `criminal-law-2020-a155-p0-root-482` | 155/p0/root | corrected | procedure / 行为人 | 以走私罪论处，依照本节的有关规定处罚 | — | high |
| 100 | `criminal-law-2020-a155-p1-一-483` | 155/p1/一 | corrected | procedure / 行为人 | 直接向走私人非法收购国家禁止进口物品，或者直接向走私人非法收购走私进口的其他货物、物品，数额较大 | — | high |

## 六、建议回归断言

1. 第133—155条保留实例的 `stage` 必须全为 `general`，不得出现 `execution` 或 `service`。
2. 第133条之二第一款主体不得为“人员/驾驶人员”；第二款主体必须为“前款规定的驾驶人员”。
3. 第135、137、138、139条主体必须分别为直接负责的主管人员和其他直接责任人员/直接责任人员，不得为“国家”“机构”。
4. 第133条之一、第134条之一、第142条之一各项必须直接继承主干，禁止分项串联。
5. 第140条四个金额档与第153条三个税额档必须保留全部阈值；第153条各档必须含第151、152、347条以外范围。
6. 第149条第一款的但书是正向条件，`exceptions=[]`；第二款不得继承第一款。
7. 第151条第二款458/459不得同时存活；第151、152条情节较轻档继承基本犯，不继承情节严重档。
8. 第142条之一430/431及432—435必须保留四项列举行为；任何实例不得以“国务院药品监督管理部门”为主体。
9. 第150—153条单位犯罪实例必须保留单位罚金与直接责任人员处罚，不得只标“人员”。
10. 第153条引领句471拒绝；458/459重复对只保留458。

## 七、结论

本切片100条全覆盖：**98 corrected、2 rejected、0 confirmed_correct、0 needs_legal_review**。所有引文逐字准确，问题集中在模态/阶段、主体错绑、动作整句或残片、条件遗漏/污染、继承错误及重复/引领碎片。本轮只写本报告与 `norm-c118.jsonl`，未修改 inventory、黄金集、源码或 normalized 原文。
