# norm-c193 规范实例复核报告

复核对象：`reviews/round2/norm-review/slices-compact/norm-c193.jsonl` 的 **100** 个规范实例，涉及《防治船舶污染海洋环境管理条例》第42—76条（89条）与《放射性物品运输安全管理条例》第1—4条（11条）。

## 一、范围、依据与口径

- 逐条比对切片、`data/semantic/inventory_v2.json` 对应实例及两份 `data/normalized/<document-id>.json` 条文；已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。
- 100/100 输入引文与 inventory 的 `span.quote` 逐字一致，且均为对应 normalized 条文的连续子串；本轮无 `corrected_quote`。
- 100 条均为 `region=main`、`table={}`；两份文档在 inventory 中 `skipped_fragments` 均为空，不涉及 skipped-fragments 报告的附件/附表误隔离领域。
- 主体口径：义务、权限、权利、程序及效果规则的主体写入 `actor_role`；penalty/liability 统一采用违法或责任承受主体，处罚机关保留在 `consequence`。定义、目的及未明示主体的效果规则不臆造主体。
- 列表口径：纯引导句或仅列举条件的实例拒绝；具体分项补入主干后果。第49条免责事由、第51/73条但书、第56条第二禁止分支并入相应主干；第71条两项违法情形合并入两档处罚规则。
- 官方法源：[防治船舶污染海洋环境管理条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40df32460884)、[放射性物品运输安全管理条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40e063d508c7)。未修改 inventory、黄金集、源码或 normalized 原文。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 85 |
| rejected | 14 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 91 |
| medium | 9 |
| low | 0 |

修正字段数量（仅 corrected，同一实例可涉及多个字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 39 |
| actor_role | 73 |
| action_key | 70 |
| stage | 17 |
| conditions | 82 |
| exceptions | 3 |
| time_scope | 6 |
| inherited_from | 17 |
| consequence | 43 |
| priority | 1 |
| quote | 0 |
| table | 0 |

## 三、主要缺陷与处理

1. **主体错标**：`国家`、`机构`、`组织`、`国务院`、`人员`等修饰语、动词或泛称替代真实主体。已分别改为船舶所有人、货物所有人或者代理人、海事管理机构、国务院核安全监管部门等具体角色。
2. **动作残片**：条号、序号、尾部‘也/并’、‘赔偿·’伪键及截断动词较多。penalty 实例统一以违法构成行为为 `action_key`，罚款、暂扣、吊销等法律后果移入 `consequence`。
3. **列表与例外**：第43、58、62、63、65、66条引导句拒绝；第49条三项免责事由并入主干；第51条但书和第73条保留条款并入 `exceptions`；第56条禁止措施并入 root-133 的权限动作。
4. **条件与继承**：删除整句自指、主体尾巴和‘下列’占位；补足事故发生、调查需要、拒不改正、船员身份等真实要件。第68条瞒报/谎报分支不再错误继承迟报/漏报分支。
5. **阶段与时间**：调查、应急处置、执行、review、general 分开；第76条旧条例发布日期不再误作废止时间，施行/废止均承 2010年3月1日。
6. **复合规则**：第74、75条一句含监督与调查多项职责，本轮以复合 duty 和 general 保留全部语义，confidence=medium；工程上宜进一步拆分。

## 四、已确认正确清单

| 实例 | 理由 |
|---|---|
| `external-audit-ff8080816f3cbb3c016f40df32460884-a55-p0-root-131` | 当事人可请求调解、申请仲裁或提起民事诉讼；本实例完整保留仲裁/诉讼替代途径，permission、actor、action、review阶段及争议条件均正确，quote与table无误。 |

## 五、已拒绝清单

| 实例 | 裁决依据 |
|---|---|
| `external-audit-ff8080816f3cbb3c016f40df32460884-a43-p0-root-99` | ‘船舶污染事故的调查处理依照下列规定进行’仅是列表引导句，具体调查机关和事故等级由三项分项规定；拒绝独立实例，避免不可验证的‘下列’条件。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a49-p1-一-115` | ‘战争’只是第49条免责事由之一，无独立规范谓语；已并入a49-p0-root-114的择一条件。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a49-p2-二-116` | ‘不可抗拒的自然灾害’只是免责事由，不是禁止规范；已并入a49-p0-root-114，原prohibition及错误继承均拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a49-p3-三-117` | 灯塔等助航设备主管部门的疏忽或其他过失只是免责事由，不是执行阶段独立义务；已并入a49-p0-root-114。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a51-p0-root-122` | ‘1000总吨以下载运非油类物质的船舶除外’是root-121的例外，无独立行为；已并入root-121.exceptions。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a56-p0-root-134` | ‘禁止船舶进出港口……’是root-133中海事管理机构可采取措施的一项，不是独立 prohibition；已合并入root-133.action_key。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a58-p0-root-136` | 本句是处罚列表引导主干，单独保留只有‘有下列情形之一’占位条件；六项具体违法已分别形成完整penalty实例137—142。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a62-p0-root-147` | 本句是2000元以上1万元以下罚款的列表引导主干；四项具体违法已分别形成完整penalty实例148—151。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a63-p0-root-152` | 本句是2万元以上10万元以下罚款的列表引导主干；三项具体违法已分别形成完整penalty实例153—155。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a65-p0-root-157` | 本句是2万元以上10万元以下罚款的列表引导主干；沉没后未报告、未清除两项违法已分别形成完整penalty实例158—159。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a66-p0-root-160` | 本句是1万元以上5万元以下罚款的列表引导主干；未签清除协议、作业单位不合规范两项已分别形成完整penalty实例161—162。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a71-p1-一-176` | 未投保或未取得担保只是第71条第一档处罚的违法情形之一，已并入root-174.action_key/conditions，并由root-175继承。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a71-p2-二-177` | 保险或担保额度低于法定限额只是第71条第一档处罚的另一违法情形，已并入root-174.action_key/conditions，原liability及截断动作拒绝。 |
| `external-audit-ff8080816f3cbb3c016f40df32460884-a73-p0-root-182` | ‘中华人民共和国声明保留的条款除外’是root-181的条约适用例外，无独立行为；已并入root-181.exceptions。 |

## 六、逐条复核结果

| # | 实例 | 裁决 | 置信度 | 复核证据 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40df32460884-a42-p0-root-98` | corrected | medium | 条文规制消油剂使用者而非消油剂本身；actor_role=未标明过虚，action_key缺‘使用’主体行为，stage应为应急处置执行。 |
| 2 | `external-audit-ff8080816f3cbb3c016f40df32460884-a43-p0-root-99` | rejected | high | ‘船舶污染事故的调查处理依照下列规定进行’仅是列表引导句，具体调查机关和事故等级由三项分项规定；拒绝独立实例，避免不可验证的‘下列’条件。 |
| 3 | `external-audit-ff8080816f3cbb3c016f40df32460884-a43-p1-一-100` | corrected | high | 分项是特别重大事故调查机关的法定义务配置；去除序号，主体补全国务院及其授权部门，条件落实事故等级。 |
| 4 | `external-audit-ff8080816f3cbb3c016f40df32460884-a43-p2-二-101` | corrected | high | 原actor_role=国家把修饰语当主体；应为国家海事管理机构，动作去序号，条件为重大事故。 |
| 5 | `external-audit-ff8080816f3cbb3c016f40df32460884-a43-p3-三-102` | corrected | high | 原actor_role=机构过泛；主体是事故发生地的海事管理机构，两类事故等级为择一条件，动作不应含序号和全句。 |
| 6 | `external-audit-ff8080816f3cbb3c016f40df32460884-a43-p4-root-103` | corrected | medium | 义务主体承本条调查处理语境，为组织调查处理的机关或者海事管理机构，不是泛称机构；条件是渔业受损。 |
| 7 | `external-audit-ff8080816f3cbb3c016f40df32460884-a43-p4-root-104` | corrected | medium | 义务主体承前句调查机关；条件是军事港口水域受损，actor_role=机构过泛，动作本身正确。 |
| 8 | `external-audit-ff8080816f3cbb3c016f40df32460884-a44-p0-root-105` | corrected | high | actor_role=组织是动词误作主体；应为完整调查机关。动作保留五项调查措施，条件只保留事故发生。 |
| 9 | `external-audit-ff8080816f3cbb3c016f40df32460884-a45-p0-root-106` | corrected | high | 许可主体应为完整调查机关；原条件混入主体，动作可保留，stage=investigation正确。 |
| 10 | `external-audit-ff8080816f3cbb3c016f40df32460884-a45-p0-root-107` | corrected | high | 这是调查机关在必要时的额外强制权限，不是对船舶的独立禁止；动作补全全部制裁，条件继承root-106的调查需要。 |
| 11 | `external-audit-ff8080816f3cbb3c016f40df32460884-a46-p0-root-108` | corrected | high | 义务主体是当事人和其他有关人员，不是调查机关；条件保留调查进行时，动作与禁止分支分开。 |
| 12 | `external-audit-ff8080816f3cbb3c016f40df32460884-a46-p0-root-109` | corrected | high | 禁止主体应为当事人和其他有关人员；原actor_role=组织错误。与root-108平行，不需要相互继承。 |
| 13 | `external-audit-ff8080816f3cbb3c016f40df32460884-a47-p0-root-110` | corrected | high | 主体补全；20个工作日应作为起算点明确的time_scope，动作保留制作并送达两项义务。 |
| 14 | `external-audit-ff8080816f3cbb3c016f40df32460884-a47-p1-root-111` | corrected | high | 本款主体承前款，条件是制作事故认定书；动作正确，原条件误重复主体。 |
| 15 | `external-audit-ff8080816f3cbb3c016f40df32460884-a48-p0-root-112` | corrected | high | 责任主体明示，actor_role=未标明过虚；条件只保留污染损害事实，动作完整。 |
| 16 | `external-audit-ff8080816f3cbb3c016f40df32460884-a48-p0-root-113` | corrected | high | 这是第三者完全过错时的独立责任分配，主体不是原责任者；触发条件须保留‘完全由于’及故意或过失。 |
| 17 | `external-audit-ff8080816f3cbb3c016f40df32460884-a49-p0-root-114` | corrected | medium | 主干是责任免责规则，三项分项是择一免责事由，已合并入conditions；actor承第48条责任者，故confidence=medium。 |
| 18 | `external-audit-ff8080816f3cbb3c016f40df32460884-a49-p1-一-115` | rejected | high | ‘战争’只是第49条免责事由之一，无独立规范谓语；已并入a49-p0-root-114的择一条件。 |
| 19 | `external-audit-ff8080816f3cbb3c016f40df32460884-a49-p2-二-116` | rejected | high | ‘不可抗拒的自然灾害’只是免责事由，不是禁止规范；已并入a49-p0-root-114，原prohibition及错误继承均拒绝。 |
| 20 | `external-audit-ff8080816f3cbb3c016f40df32460884-a49-p3-三-117` | rejected | high | 灯塔等助航设备主管部门的疏忽或其他过失只是免责事由，不是执行阶段独立义务；已并入a49-p0-root-114。 |
| 21 | `external-audit-ff8080816f3cbb3c016f40df32460884-a50-p0-root-118` | corrected | high | 动作去掉条号并补宾语‘赔偿限额’；条件只保留船舶污染事故，不重复整句。 |
| 22 | `external-audit-ff8080816f3cbb3c016f40df32460884-a50-p0-root-119` | corrected | high | 这是对前款赔偿限额法的条约例外；条件落实散装持久性油类物质与管辖海域污染，priority=exception。 |
| 23 | `external-audit-ff8080816f3cbb3c016f40df32460884-a50-p1-root-120` | corrected | high | 定义主体未标明，动作去‘前款所称’冗余；继承root-119的条约例外语境正确，定义全文不应入conditions。 |
| 24 | `external-audit-ff8080816f3cbb3c016f40df32460884-a51-p0-root-121` | corrected | high | 义务主体是船舶所有人；原actor_role=未标明遗漏明示主体。但书已并入exceptions，root-122不再独立成例。 |
| 25 | `external-audit-ff8080816f3cbb3c016f40df32460884-a51-p0-root-122` | rejected | high | ‘1000总吨以下载运非油类物质的船舶除外’是root-121的例外，无独立行为；已并入root-121.exceptions。 |
| 26 | `external-audit-ff8080816f3cbb3c016f40df32460884-a51-p1-root-123` | corrected | high | 主体是船舶所有人；动作补‘使……额度不低于’，条件保留已投保或取得担保。原继承指向被拒例外root-122，改指保险义务root-121。 |
| 27 | `external-audit-ff8080816f3cbb3c016f40df32460884-a52-p0-root-124` | corrected | high | 主体是中国籍船舶所有人；申请办证属执行阶段，条件保留第51条投保/担保前提，动作完整。 |
| 28 | `external-audit-ff8080816f3cbb3c016f40df32460884-a53-p0-root-125` | corrected | medium | 本句是费用优先受偿的法律效果，不是‘组织’主体的义务；条文未明示权利申报主体，actor保守记未标明。 |
| 29 | `external-audit-ff8080816f3cbb3c016f40df32460884-a54-p0-root-126` | corrected | high | 义务主体是货物所有人或者代理人；条件保留接收水域和货物范围，动作正确。 |
| 30 | `external-audit-ff8080816f3cbb3c016f40df32460884-a54-p1-root-127` | corrected | high | 这是制定基金征收、使用、管理办法的规范制定权限，不是liability；主体应保留财政部与交通运输部的会同关系。 |
| 31 | `external-audit-ff8080816f3cbb3c016f40df32460884-a54-p2-root-128` | corrected | high | ‘设立委员会’与‘负责处理赔偿事务’是组织执行义务，不是赔偿责任；动作去‘赔偿·’伪键并保留完整宾语。 |
| 32 | `external-audit-ff8080816f3cbb3c016f40df32460884-a54-p2-root-129` | corrected | high | 本句界定委员会组成，应为definition；actor=行政机关只是组成成员之一，动作不应复用root-128。 |
| 33 | `external-audit-ff8080816f3cbb3c016f40df32460884-a55-p0-root-130` | corrected | high | 动作尾部‘也’是连接残片，应删除；许可主体、争议条件和review阶段正确。 |
| 34 | `external-audit-ff8080816f3cbb3c016f40df32460884-a55-p0-root-131` | confirmed_correct | high | 当事人可请求调解、申请仲裁或提起民事诉讼；本实例完整保留仲裁/诉讼替代途径，permission、actor、action、review阶段及争议条件均正确，quote与table无误。 |
| 35 | `external-audit-ff8080816f3cbb3c016f40df32460884-a56-p0-root-132` | corrected | high | 义务主体是海事管理机构；条件保留船舶、有关作业单位违法，不应混入主体。 |
| 36 | `external-audit-ff8080816f3cbb3c016f40df32460884-a56-p0-root-133` | corrected | high | 这是海事管理机构在拒不改正时的强制权限，动作原仅保留前两项而截断；已补全并继承root-132违法语境。 |
| 37 | `external-audit-ff8080816f3cbb3c016f40df32460884-a56-p0-root-134` | rejected | high | ‘禁止船舶进出港口……’是root-133中海事管理机构可采取措施的一项，不是独立 prohibition；已合并入root-133.action_key。 |
| 38 | `external-audit-ff8080816f3cbb3c016f40df32460884-a57-p0-root-135` | corrected | high | actor_role=国家错把标准来源当受罚主体；受罚对象是船舶。动作改为违法构成行为，罚款入consequence。 |
| 39 | `external-audit-ff8080816f3cbb3c016f40df32460884-a58-p0-root-136` | rejected | high | 本句是处罚列表引导主干，单独保留只有‘有下列情形之一’占位条件；六项具体违法已分别形成完整penalty实例137—142。 |
| 40 | `external-audit-ff8080816f3cbb3c016f40df32460884-a58-p1-一-137` | corrected | high | 分项已补入主干处罚后果；主体是船舶，动作去序号，actor_role=机构错误。 |
| 41 | `external-audit-ff8080816f3cbb3c016f40df32460884-a58-p2-二-138` | corrected | high | 分项已补入主干处罚后果；复合受罚主体完整保留，动作去序号。 |
| 42 | `external-audit-ff8080816f3cbb3c016f40df32460884-a58-p3-三-139` | corrected | high | 分项是独立处罚触发行为，已补入主干后果；主体是船舶，不是海事管理机构。 |
| 43 | `external-audit-ff8080816f3cbb3c016f40df32460884-a58-p4-四-140` | corrected | high | 分项已补入主干处罚后果；主体是船舶，动作去序号并保留‘未如实记录’。 |
| 44 | `external-audit-ff8080816f3cbb3c016f40df32460884-a58-p5-五-141` | corrected | high | 分项已补入主干处罚后果；主体是船舶，动作去序号。 |
| 45 | `external-audit-ff8080816f3cbb3c016f40df32460884-a58-p6-六-142` | corrected | medium | 分项已补入主干处罚后果；原文未明示作业主体，按行为角色补足，故confidence=medium。 |
| 46 | `external-audit-ff8080816f3cbb3c016f40df32460884-a59-p0-root-143` | corrected | high | 受罚主体是船舶；两种违法情形以‘或者’保留，罚款从动作和条件中分离到consequence。 |
| 47 | `external-audit-ff8080816f3cbb3c016f40df32460884-a60-p0-root-144` | corrected | high | 受罚主体是船舶污染物接收单位；动作保留接收作业及三项违法要件，罚款入consequence。 |
| 48 | `external-audit-ff8080816f3cbb3c016f40df32460884-a60-p0-root-145` | corrected | high | 加重罚款须继承root-144的接收作业语境；条件保留污染物接收和海洋污染结果，不能只复制罚款句。 |
| 49 | `external-audit-ff8080816f3cbb3c016f40df32460884-a61-p0-root-146` | corrected | high | 受罚主体是接收单位；三项违法行为用‘或者’完整保留，罚款入consequence。 |
| 50 | `external-audit-ff8080816f3cbb3c016f40df32460884-a62-p0-root-147` | rejected | high | 本句是2000元以上1万元以下罚款的列表引导主干；四项具体违法已分别形成完整penalty实例148—151。 |
| 51 | `external-audit-ff8080816f3cbb3c016f40df32460884-a62-p1-一-148` | corrected | high | 分项已补入主干罚款后果；主体是船舶，动作去序号。 |
| 52 | `external-audit-ff8080816f3cbb3c016f40df32460884-a62-p2-二-149` | corrected | high | 分项已补入主干罚款后果；主体是燃油供给单位，不是海事管理机构。 |
| 53 | `external-audit-ff8080816f3cbb3c016f40df32460884-a62-p3-三-150` | corrected | high | 分项已补入主干罚款后果；主体是燃油供给单位，动作去序号并保留提供对象。 |
| 54 | `external-audit-ff8080816f3cbb3c016f40df32460884-a62-p4-四-151` | corrected | high | 分项已补入主干罚款后果；复合主体船舶和燃油供给单位完整保留。 |
| 55 | `external-audit-ff8080816f3cbb3c016f40df32460884-a63-p0-root-152` | rejected | high | 本句是2万元以上10万元以下罚款的列表引导主干；三项具体违法已分别形成完整penalty实例153—155。 |
| 56 | `external-audit-ff8080816f3cbb3c016f40df32460884-a63-p1-一-153` | corrected | high | 分项已补入主干罚款后果；主体是载运污染危害性货物的船舶，动作去序号。 |
| 57 | `external-audit-ff8080816f3cbb3c016f40df32460884-a63-p2-二-154` | corrected | high | 分项已补入主干罚款后果；主体是船舶，动作保留码头、装卸站能力要求。 |
| 58 | `external-audit-ff8080816f3cbb3c016f40df32460884-a63-p3-三-155` | corrected | high | 分项已补入主干罚款后果；主体是货物所有人或者代理人，不是执法机构。 |
| 59 | `external-audit-ff8080816f3cbb3c016f40df32460884-a64-p0-root-156` | corrected | high | 受罚主体是船舶；动作保留未经批准及三类作业，罚款入consequence。 |
| 60 | `external-audit-ff8080816f3cbb3c016f40df32460884-a65-p0-root-157` | rejected | high | 本句是2万元以上10万元以下罚款的列表引导主干；沉没后未报告、未清除两项违法已分别形成完整penalty实例158—159。 |
| 61 | `external-audit-ff8080816f3cbb3c016f40df32460884-a65-p1-一-158` | corrected | high | 分项已补入主干罚款后果；主体是船舶所有人或者经营人，条件保留事故沉没，动作保留报告内容和及时性。 |
| 62 | `external-audit-ff8080816f3cbb3c016f40df32460884-a65-p2-二-159` | corrected | high | 分项已补入主干罚款后果；主体是船舶所有人或者经营人，条件保留事故沉没，动作是未及时清除。 |
| 63 | `external-audit-ff8080816f3cbb3c016f40df32460884-a66-p0-root-160` | rejected | high | 本句是1万元以上5万元以下罚款的列表引导主干；未签清除协议、作业单位不合规范两项已分别形成完整penalty实例161—162。 |
| 64 | `external-audit-ff8080816f3cbb3c016f40df32460884-a66-p1-一-161` | corrected | high | 分项已补入主干罚款后果；主体是经营人，条件保留两类船舶范围，动作去序号。 |
| 65 | `external-audit-ff8080816f3cbb3c016f40df32460884-a66-p2-二-162` | corrected | high | 分项已补入主干罚款后果；主体是污染清除作业单位，国家有关技术规范是行为标准而非主体。 |
| 66 | `external-audit-ff8080816f3cbb3c016f40df32460884-a67-p0-root-163` | corrected | high | 受罚主体是船舶、有关作业单位；动作保留事故发生和未立即启动预案，罚款入consequence。 |
| 67 | `external-audit-ff8080816f3cbb3c016f40df32460884-a67-p0-root-164` | corrected | high | 人员罚款须继承root-163的违法语境；actor_role=人员过泛，应明确直接负责的主管人员和其他直接责任人员。 |
| 68 | `external-audit-ff8080816f3cbb3c016f40df32460884-a67-p0-root-165` | corrected | high | 这是船员身份的并处处罚，不是other；条件保留船员身份，时间范围改为连续区间，并继承单位及人员罚款语境。 |
| 69 | `external-audit-ff8080816f3cbb3c016f40df32460884-a68-p0-root-166` | corrected | high | 受罚主体是船舶、有关作业单位；动作是迟报、漏报，罚款入consequence。 |
| 70 | `external-audit-ff8080816f3cbb3c016f40df32460884-a68-p0-root-167` | corrected | high | 人员罚款继承root-166的迟报漏报语境；主体应明确为直接负责的主管人员和其他直接责任人员。 |
| 71 | `external-audit-ff8080816f3cbb3c016f40df32460884-a68-p0-root-168` | corrected | high | 船员并处处罚应为penalty；条件保留船员身份，time_scope改为3个月至6个月，继承root-166/167。 |
| 72 | `external-audit-ff8080816f3cbb3c016f40df32460884-a68-p0-root-169` | corrected | high | 瞒报、谎报是独立于迟报、漏报的加重分支，不应继承root-166；主体是船舶、有关作业单位。 |
| 73 | `external-audit-ff8080816f3cbb3c016f40df32460884-a68-p0-root-170` | corrected | high | 人员罚款继承root-169的瞒报谎报语境；主体明确为直接负责的主管人员和其他直接责任人员。 |
| 74 | `external-audit-ff8080816f3cbb3c016f40df32460884-a68-p0-root-171` | corrected | high | 船员吊销证件处罚应为penalty；保留船员身份条件，并继承瞒报谎报分支root-169/170。 |
| 75 | `external-audit-ff8080816f3cbb3c016f40df32460884-a69-p0-root-172` | corrected | high | 受罚主体是船舶或者使用单位，国家规定是行为标准；动作去条号，罚款入consequence。 |
| 76 | `external-audit-ff8080816f3cbb3c016f40df32460884-a70-p0-root-173` | corrected | high | 主体应补全‘其他有关人员’；动作保留不实反映、提供资料及妨碍取证两类行为，阶段为调查。 |
| 77 | `external-audit-ff8080816f3cbb3c016f40df32460884-a71-p0-root-174` | corrected | high | 两项分项已合并为本主干择一违法条件；‘可以’体现罚款裁量，整体仍是penalty，主体是船舶所有人。 |
| 78 | `external-audit-ff8080816f3cbb3c016f40df32460884-a71-p0-root-175` | corrected | high | 加重罚款以root-174违法情形及拒不改正为条件；动作不应只复述罚款，主体为船舶所有人。 |
| 79 | `external-audit-ff8080816f3cbb3c016f40df32460884-a71-p1-一-176` | rejected | high | 未投保或未取得担保只是第71条第一档处罚的违法情形之一，已并入root-174.action_key/conditions，并由root-175继承。 |
| 80 | `external-audit-ff8080816f3cbb3c016f40df32460884-a71-p2-二-177` | rejected | high | 保险或担保额度低于法定限额只是第71条第一档处罚的另一违法情形，已并入root-174.action_key/conditions，原liability及截断动作拒绝。 |
| 81 | `external-audit-ff8080816f3cbb3c016f40df32460884-a72-p0-root-178` | corrected | high | 这是海事管理机构对未缴基金者的责令改正义务，不是procedure；条件保留完整违法主体和行为。 |
| 82 | `external-audit-ff8080816f3cbb3c016f40df32460884-a72-p0-root-179` | corrected | high | 权限主体是海事管理机构；条件须继承root-178的未缴基金语境并保留拒不改正。 |
| 83 | `external-audit-ff8080816f3cbb3c016f40df32460884-a72-p1-root-180` | corrected | high | 义务主体是货物所有人或者代理人，不是机构；万分之五为费率，起算及按日计算入time_scope。 |
| 84 | `external-audit-ff8080816f3cbb3c016f40df32460884-a73-p0-root-181` | corrected | high | 动作去掉条号并补‘国际条约’宾语；但书已并入exceptions，root-182不再独立成例。 |
| 85 | `external-audit-ff8080816f3cbb3c016f40df32460884-a73-p0-root-182` | rejected | high | ‘中华人民共和国声明保留的条款除外’是root-181的条约适用例外，无独立行为；已并入root-181.exceptions。 |
| 86 | `external-audit-ff8080816f3cbb3c016f40df32460884-a74-p0-root-183` | corrected | medium | 主体补全为县级以上人民政府渔业主管部门；一句含监督、保护、调查三项职责，暂以复合duty保留，stage=general，理想工程结构应拆为三项。 |
| 87 | `external-audit-ff8080816f3cbb3c016f40df32460884-a75-p0-root-184` | corrected | medium | 主体是军队环境保护部门；含监督与调查两项职责，暂以复合duty和general保留，避免单一investigation阶段遗漏监督职责。 |
| 88 | `external-audit-ff8080816f3cbb3c016f40df32460884-a76-p0-root-185` | corrected | high | 施行日期是法律效果，不是other；动作去条号，time_scope保留完整日期而非拆成三段。 |
| 89 | `external-audit-ff8080816f3cbb3c016f40df32460884-a76-p0-root-186` | corrected | high | 国务院是旧条例发布机关而非废止行为主体；1983年是旧条例发布日期，本规范time_scope应承前款为2010年3月1日。 |
| 90 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a1-p0-root-1` | corrected | medium | 目的条款的立法主体是国务院；目的全文不是适用条件，action_key不应含条号和全句，stage=general正确。 |
| 91 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a2-p0-root-2` | corrected | high | 这是适用范围条款；动作仅‘适用本条例’，活动范围入conditions，不重复整句。 |
| 92 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a2-p1-root-3` | corrected | high | 国家规定是豁免值标准而非定义主体；actor_role=未标明，动作补‘放射性物品’并删除‘例’字残片，定义全文不入conditions。 |
| 93 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a3-p0-root-4` | corrected | high | 这是放射性物品法定分类，不是other；动作去条号，分类依据入conditions。 |
| 94 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a3-p1-root-5` | corrected | high | 定义动作完整，但定义全文不应入conditions；继承第3条分类主干root-4正确。 |
| 95 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a3-p2-root-6` | corrected | high | 定义全文不应入conditions；二类定义应直接继承分类主干root-4，而不是串联root-5。 |
| 96 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a3-p3-root-7` | corrected | high | 定义全文不应入conditions；三类定义应直接继承分类主干root-4，而不是串联root-6。 |
| 97 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a3-p4-root-8` | corrected | high | 这是制定分类和名录的规范制定权限，不是other；actor_role=国务院过泛，应保留牵头部门及全部会同部门。 |
| 98 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a4-p0-root-9` | corrected | high | 主体是国务院核安全监管部门，不是泛称国务院；动作去条号，条件不应重复整句。 |
| 99 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a4-p1-root-10` | corrected | high | 主体是国务院公安、交通运输、铁路、民航等有关主管部门；动作去主体前缀并保留职责依据，定义式条件删除。 |
| 100 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a4-p2-root-11` | corrected | high | 主体是地方环境保护主管部门和公安、交通运输等有关主管部门，不是人民政府本身；动作保留本行政区域范围，条件不重复整句。 |

## 七、与历史缺陷报告的交叉核对

- `major-defects` 两项 major 分别针对劳动合同法与立法法，本片无直接重叠；但本片重复出现同型问题：对象/法源作主体、动作残片、条件丢失、列表引导句与分项重复。本轮按‘主体＋触发行为＋后果＋阶段’重建。
- `skipped-fragments` 报告涉及的附件、税率表、事故等级表等不在本片；两文档均无 skipped_fragments，table 全空，无需恢复碎片。
-  confidence=medium 仅用于省略主体、目的条款立法主体或复合职责的建模口径；实体法含义可由现行条文确定，无 `needs_legal_review`。
