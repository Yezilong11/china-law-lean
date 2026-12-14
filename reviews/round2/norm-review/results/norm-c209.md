# norm-c209 规范实例复核报告

## 一、范围、材料与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c209.jsonl`，共 **100** 个规范实例，全部属于 `external-audit-ff8080816f3cbb3c016f4115a6ee1622`（《财政违法行为处罚处分条例》）。
- 逐条对照 `data/normalized/external-audit-ff8080816f3cbb3c016f4115a6ee1622.json` 第八条至第三十二条相关条文，以及 `data/semantic/inventory_v2.json` 中对应模板、span、applicability、inherited_from 与 table。
- 已读取并对照 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两份报告的直接缺陷对象不包含本条例；本片出现的“规范来源当主体”“动作残片”“条件混入后果”“列表情形误升格”等与 major-defects 所述系统性失败模式同型。
- 程序化校验结果：100/100 个 `norm_id` 在 inventory 中唯一对应；slice 与 inventory 的 quote 100/100 一致，且均为对应 normalized 条文的逐字连续子串。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中本条例 `skipped_fragments=[]`，与 skipped-fragments 报告不涉及本条例的结论一致。
- 官方文本来源：国家法律法规数据库，https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f4115a6ee1622（normalized 登记详情页，检索日 2026-12-11）。本轮未访问外网，以仓库内官方来源快照为准。
- 未修改 inventory、黄金集、源码或其他复核切片。

**总体结论：79 条修正、21 条拒绝独立成例并合并、0 条确认正确、0 条需法律仲裁。** 所有保留实例至少在一个字段上需要修正；21 条拒绝项均是制裁主干项下的择一违法情形，已把完整情形写入相关主干 conditions，并以 `corrected_inherited_from` 记录合并去向。

## 二、统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 79 |
| rejected | 21 |
| needs_legal_review | 0 |
| **合计** | **100** |

| confidence | 数量 |
|---|---:|
| high | 94 |
| medium | 6 |
| low | 0 |

| 字段 | 修正数（仅 corrected，可多字段重叠） |
|---|---:|
| modality | 9 |
| actor_role | 73 |
| action_key | 62 |
| stage | 45 |
| conditions | 76 |
| exceptions | 20 |
| time_scope | 3 |
| consequence | 47 |
| priority | 5 |
| inherited_from | 51 |
| quote | 11 |

## 三、主要缺陷与处理

### 3.1 列举违法情形误升格为独立规范（21条）

第九条5项、第十二条4项、第十三条3项、第十四条4项、第十六条5项，均为“有下列行为之一……处罚”结构中的择一触发情形。它们不独立承担义务或处罚模态，原实例又把“国家/政府/人员”等误作主体。本轮拒绝其独立实例身份，并将各项原文合并为相应处罚主干的一条“有下列行为之一”择一条件，避免把本应择一适用的情形误读为累积条件；拒绝项的 `corrected_inherited_from` 保留各项合并来源。

### 3.2 主体错绑与复合主体遗漏

- “法律/行政法规/国家/政府”等规范来源或泛称被当作行为主体，如 root-77、101、108、121、127、131、163；分别改为有关部门、未标明或作出决定的机关。
- 处罚对象与执法机关混同：单位警告、人员处分应为受规范对象；root-133/134 的被调查检查主体、root-140 的有关单位和金融机构、root-146 的当事人或者有关人员、root-150 的财政部门和其他有关主管部门、root-159 的其他监督检查机关、root-162 的受移送机关均被纠正。
- 复合主体被截短：财政部门、审计机关、监察机关及其他有关机关/监督检查机关，多处只保留“财政部门”；本轮按条文补全。
- 条文未明示主体的第25条、第27条保留 `未标明`，不臆断为财政部门或个人，置信度标 medium。

### 3.3 模态与动作键

- 第十三条主干原 `duty`、第十六条公务员处分原 `duty`、第十八条人员处分原 `duty` 分别改为 `penalty` 或 `liability`；单位警告/罚款由 `other` 改为 `penalty`。
- action_key 删除“第X条”、序号、条件/主体残片及尾部混入的其他主体；补足“责令停止”“予以配合”“加以利用”等行为对象。
- 第二十二条 root-139 删除尾部“有关单位和金融机构”；第二十四条 root-149 删除尾部“财政部门和其他有关主管部门”。

### 3.4 条件、例外与继承

- 删除“下列”占位，合并完整列举情形；删除把责令改正、单位警告、前档处分等法律后果当前置条件的错误串联。
- “情节较重”与“情节严重”、“造成损失”与“造成重大损失”是替代或加重适用条件，不应把低档结果累积为高档前提；root-67、71、82、91、126、129/130、137、155/156 均按各自触发条件重建。
- 第九、十三、十四、十六条的特别法转介条款保留为独立 `procedure/exception`，同时写入相关主干的 exceptions；第十五条经营活动但书写入 root-109 的 exceptions，并由 root-110 承载特别适用规则。
- 原 100 条 `inherited_from` 均为空。本轮对依赖前句、同款或主干的实例显式重建继承；拒绝项的 `corrected_inherited_from` 指向合并主干。所有目标均存在且无自引用。

### 3.5 阶段与时间范围

- 第八至二十条、第二十七至二十八条等处罚处分与一般责任条款统一归 `general`，避免仅因出现“罚款/没收/处分”而机械标为 execution。
- 第二十一至二十四条、第二十九条调查检查与结论利用归 `investigation`；第二十五条收缴国库归 `execution`；第三十一条决定程序归 `decision`；第三十二条复议、诉讼、申诉归 `review`。
- 第二十三条 `7日` 是 root-145 的处理决定期限，不是 root-144 登记保存权限的期限；root-146 的禁止期间记录为“先行登记保存证据期间”。
- 第二十五条补 `限期退还期满后` 的时间范围。

### 3.6 quote 与 table

- 100/100 原 quote 均为逐字连续引文；其中 11 条因同句拆分而收窄 `corrected_quote` 到各自义务/权限分句（root-133/134、138—142、144/145、149/150），其余为 null。
- 合并列举情形时没有扩展单一 quote 去覆盖中间其他制裁分句，而是通过 conditions 的完整择一文本和拒绝项的继承目标保留可追溯性，避免 quote 重叠。
- 全部 `region=main`、`table={}`，无表格或附件元数据修正。

## 四、拆分与合并建议

| 实例 | 现行处理 | 工程拆分建议 |
|---|---|---|
| a9-p0-root-69 | 完整承载单位警告与公务员记大过复合制裁 | 拆为单位 penalty 与人员 liability 两条 |
| a22-p1-root-143 | 完整承载持有存款查询通知书与保密义务 | 拆为持有文书 duty 与保密 duty 两条 |
| a24-p0-root-148 | 主权限写 action_key，暂停使用写 consequence | 拆为暂停/停止拨款 permission 与已经拨付时责令暂停使用 duty |
| a24-p0-root-149 | 主权限写 action_key，暂停使用写 consequence | 拆为审计机关通知 permission 与暂停使用命令 |
| a27-p0-root-153 | 保留撤销荣誉称号并收回奖励的复合 duty | 可拆为撤销荣誉称号与收回奖励两条 |
| a30-p0-root-162 | 保留及时处理与书面告知的复合 duty | 可拆为处理义务与结果告知义务 |

受“每个输入实例输出一行”的限制，上述复合实例先在单行给出完整可执行修正，未擅自新增 norm_id。

## 五、拒绝实例及合并去向（21条）

| 行 | 实例 | 原文 | 合并去向 |
|---:|---|---|---|
| 7 | `a9-p1-一-72` | (一)截留、挪用国家建设资金； | `a9-p0-root-68` 的 conditions |
| 8 | `a9-p2-二-73` | (二)以虚报、冒领、关联交易等手段骗取国家建设资金； | `a9-p0-root-68` 的 conditions |
| 9 | `a9-p3-三-74` | (三)违反规定超概算投资； | `a9-p0-root-68` 的 conditions |
| 10 | `a9-p4-四-75` | (四)虚列投资完成额； | `a9-p0-root-68` 的 conditions |
| 11 | `a9-p5-五-76` | (五)其他违反国家投资建设项目有关规定的行为。 | `a9-p0-root-68` 的 conditions |
| 27 | `a12-p1-一-92` | (一)以虚报、冒领等手段骗取政府承贷或者担保的外国政府贷款、国际金融组织贷款； | `a12-p0-root-87` 的 conditions |
| 28 | `a12-p2-二-93` | (二)滞留政府承贷或者担保的外国政府贷款、国际金融组织贷款； | `a12-p0-root-87` 的 conditions |
| 29 | `a12-p3-三-94` | (三)截留、挪用政府承贷或者担保的外国政府贷款、国际金融组织贷款； | `a12-p0-root-87` 的 conditions |
| 30 | `a12-p4-四-95` | (四)其他违反规定使用、骗取政府承贷或者担保的外国政府贷款、国际金融组织贷款的行为。 | `a12-p0-root-87` 的 conditions |
| 33 | `a13-p1-一-98` | (一)隐瞒应当上缴的财政收入； | `a13-p0-root-96` 的 conditions |
| 34 | `a13-p2-二-99` | (二)截留代收的财政收入； | `a13-p0-root-96` 的 conditions |
| 35 | `a13-p3-三-100` | (三)其他不缴或者少缴财政收入的行为。 | `a13-p0-root-96` 的 conditions |
| 39 | `a14-p1-一-104` | (一)以虚报、冒领等手段骗取财政资金以及政府承贷或者担保的外国政府贷款、国际金融组织贷款； | `a14-p0-root-102` 的 conditions |
| 40 | `a14-p2-二-105` | (二)挪用财政资金以及政府承贷或者担保的外国政府贷款、国际金融组织贷款； | `a14-p0-root-102` 的 conditions |
| 41 | `a14-p3-三-106` | (三)从无偿使用的财政资金以及政府承贷或者担保的外国政府贷款、国际金融组织贷款中非法获益； | `a14-p0-root-102` 的 conditions |
| 42 | `a14-p4-四-107` | (四)其他违反规定使用、骗取财政资金以及政府承贷或者担保的外国政府贷款、国际金融组织贷款的行为。 | `a14-p0-root-102` 的 conditions |
| 51 | `a16-p1-一-116` | (一)违反规定印制财政收入票据； | `a16-p0-root-111` 的 conditions |
| 52 | `a16-p2-二-117` | (二)转借、串用、代开财政收入票据； | `a16-p0-root-111` 的 conditions |
| 53 | `a16-p3-三-118` | (三)伪造、变造、买卖、擅自销毁财政收入票据； | `a16-p0-root-111` 的 conditions |
| 54 | `a16-p4-四-119` | (四)伪造、使用伪造的财政收入票据监(印)制章； | `a16-p0-root-111` 的 conditions |
| 55 | `a16-p5-五-120` | (五)其他违反财政收入票据管理规定的行为。 | `a16-p0-root-111` 的 conditions |

## 六、逐条裁决总表（100/100）

| 行 | 实例 | 条 | verdict | confidence | 关键证据/修正 |
|---:|---|---:|---|---|---|
| 1 | `a8-p0-root-66` | 8 | corrected | high | 第八条加重处分档。actor_role 应由泛称“人员”改为直接负责的主管人员和其他直接责任人员；conditions 不得依次串联责令改正、单位警告、记大过等前档后果，只保留违法触发行为和“情节较重”。stage 保持 general。 |
| 2 | `a8-p0-root-67` | 8 | corrected | high | 第八条严重处分档。actor_role 应具体化；conditions 应删除前档处罚结果，不得把“情节较重”作为“情节严重”的累积条件。本档不继承 root-66，避免把加重档错误串联。 |
| 3 | `a9-p0-root-68` | 9 | corrected | high | 第九条处罚主干。actor_role 应为单位和个人，不能仅取个人；action_key 去除条号并保留完整处理动作；conditions 将五项列举违法行为合并为完整择一条件，避免误读为累积条件；stage 由 execution 归为一般责任 general。 |
| 4 | `a9-p0-root-69` | 9 | corrected | medium | 第九条第二句同时规定单位警告和公务员人员记大过，主体不能仅为“人员”。本行完整承载复合制裁；公务员身份条件保留在人员处分动作/后果中，不设为整条规范前提，以免误使单位警告也以人员具有公务员身份为条件。工程上宜将单位处罚与人员处分拆成两条。 |
| 5 | `a9-p0-root-70` | 9 | corrected | high | 第九条情节较重处分档。actor_role 应补公务员身份；conditions 只保留违法行为、身份和情节较重，不得把单位警告、记大过及本档后果全部当前置条件；继承 root-68 的违法清单。 |
| 6 | `a9-p0-root-71` | 9 | corrected | high | 第九条情节严重处分档。actor_role 应补公务员身份；conditions 不得串联“情节较重”或前档处分，严重档直接以违法清单、身份和情节严重为适用条件；继承 root-68。 |
| 7 | `a9-p1-一-72` | 9 | rejected | high | “截留、挪用国家建设资金”是第九条处罚主干项下的择一违法情形，不是独立规范；原 modality=other、actor_role=国家 均误。应并入 a9-p0-root-68 及 root-69—71 的 conditions，本实例拒绝独立成例。 |
| 8 | `a9-p2-二-73` | 9 | rejected | high | “以虚报、冒领、关联交易等手段骗取国家建设资金”是第九条处罚主干项下的择一违法情形，不是独立规范；原 modality=other、actor_role=国家 均误。应并入 a9-p0-root-68 及 root-69—71 的 conditions，本实例拒绝独立成例。 |
| 9 | `a9-p3-三-74` | 9 | rejected | high | “违反规定超概算投资”是第九条处罚主干项下的择一违法情形，不是独立规范；原 modality=other、actor_role=国家 均误。应并入 a9-p0-root-68 及 root-69—71 的 conditions，本实例拒绝独立成例。 |
| 10 | `a9-p4-四-75` | 9 | rejected | high | “虚列投资完成额”是第九条处罚主干项下的择一违法情形，不是独立规范；原 modality=other、actor_role=国家 均误。应并入 a9-p0-root-68 及 root-69—71 的 conditions，本实例拒绝独立成例。 |
| 11 | `a9-p5-五-76` | 9 | rejected | high | “其他违反国家投资建设项目有关规定的行为”是第九条处罚主干项下的择一违法情形，不是独立规范；原 modality=other、actor_role=国家 均误。应并入 a9-p0-root-68 及 root-69—71 的 conditions，本实例拒绝独立成例。 |
| 12 | `a9-p6-root-77` | 9 | corrected | high | 第九条末款是特别法转介规则，不是以政府或法律为主体的实体处罚。actor_role 应为有关部门；action_key 仅保留“依照其规定处理、处罚”；conditions 与 exceptions 应分别表达适用情形和特别法优先效果，并作为 root-68—71 的例外。 |
| 13 | `a10-p0-root-78` | 10 | corrected | high | 第十条处罚主干。actor_role 应为受规范的国家机关及其工作人员，不是泛称国家；action_key 去条号并分离触发行为与制裁后果；conditions 不再重复整句后果；stage 归 general。 |
| 14 | `a10-p0-root-79` | 10 | corrected | high | 第十条单位警告是行政处罚，不是 other；actor_role 应为受处罚单位，不能标国家。conditions 只保留擅自提供担保的违法行为，并继承 root-78。 |
| 15 | `a10-p0-root-80` | 10 | corrected | high | 第十条人员处分档。actor_role 应具体化为直接负责的主管人员和其他直接责任人员；conditions 删除单位警告和本档处分结果，仅保留违法触发行为；继承 root-78。 |
| 16 | `a10-p0-root-81` | 10 | corrected | high | 第十条造成损失处分档。conditions 应保留违法触发行为和“造成损失”，不得串联警告、记大过等前档后果；actor_role 应为责任人员；继承 root-78。 |
| 17 | `a10-p0-root-82` | 10 | corrected | high | 第十条造成重大损失处分档。conditions 只保留违法触发行为和“造成重大损失”，不得把“造成损失”档作为累积前置；actor_role 应为责任人员；继承 root-78。 |
| 18 | `a11-p0-root-83` | 11 | corrected | high | 第十一条处罚主干。actor_role 应为国家机关及其工作人员；action_key 去条号并保留完整处理动作；conditions 与 consequence 分离；stage 归 general。 |
| 19 | `a11-p0-root-84` | 11 | corrected | high | 第十一条单位警告应为 penalty，actor_role 为单位而非国家；conditions 只保留违法触发行为；继承 root-83。 |
| 20 | `a11-p0-root-85` | 11 | corrected | high | 第十一条人员降级处分。actor_role 应具体化；conditions 删除单位警告和本档处分结果，仅保留违法触发行为；继承 root-83。 |
| 21 | `a11-p0-root-86` | 11 | corrected | high | 第十一条情节严重处分档。conditions 应保留违法触发行为和情节严重，不得把降级处分作为前置条件；actor_role 应为责任人员；继承 root-83。 |
| 22 | `a12-p0-root-87` | 12 | corrected | high | 第十二条处罚主干。actor_role 应为国家机关及其工作人员；action_key 去条号；conditions 将四项违法情形逐项并入，不能只保留“下列”；stage 归 general。 |
| 23 | `a12-p0-root-88` | 12 | corrected | high | 第十二条单位警告应为 penalty，actor_role 为单位；conditions 应继承四项违法情形而非“下列”；继承 root-87。 |
| 24 | `a12-p0-root-89` | 12 | corrected | high | 第十二条人员降级处分。actor_role 应具体化；conditions 应包含四项违法情形并删除前档处罚结果；继承 root-87。 |
| 25 | `a12-p0-root-90` | 12 | corrected | high | 第十二条情节较重处分档。conditions 应包含四项违法情形和情节较重，不得串联降级处分；actor_role 应为责任人员；继承 root-87。 |
| 26 | `a12-p0-root-91` | 12 | corrected | high | 第十二条情节严重处分档。conditions 应包含四项违法情形和情节严重，不得把情节较重作为累积条件；actor_role 应为责任人员；继承 root-87。 |
| 27 | `a12-p1-一-92` | 12 | rejected | high | “以虚报、冒领等手段骗取政府承贷或者担保的外国政府贷款、国际金融组织贷款”是第十二条制裁主干的择一违法情形，不是独立规范；原 actor_role=政府、modality=other 均误。应并入 root-87—91 的 conditions。 |
| 28 | `a12-p2-二-93` | 12 | rejected | high | “滞留政府承贷或者担保的外国政府贷款、国际金融组织贷款”是第十二条制裁主干的择一违法情形，不是独立规范；原 actor_role=政府、modality=other 均误。应并入 root-87—91 的 conditions。 |
| 29 | `a12-p3-三-94` | 12 | rejected | high | “截留、挪用政府承贷或者担保的外国政府贷款、国际金融组织贷款”是第十二条制裁主干的择一违法情形，不是独立规范；原 actor_role=政府、modality=other 均误。应并入 root-87—91 的 conditions。 |
| 30 | `a12-p4-四-95` | 12 | rejected | high | “其他违反规定使用、骗取政府承贷或者担保的外国政府贷款、国际金融组织贷款的行为”是第十二条制裁主干的择一违法情形，不是独立规范；原 actor_role=政府、modality=other 均误。应并入 root-87—91 的 conditions。 |
| 31 | `a13-p0-root-96` | 13 | corrected | high | 第十三条处罚主干。modality 应由 duty 改为 penalty；actor_role 应保留企业和个人；action_key 去条号并完整表达制裁；conditions 并入三项违法情形；stage 归 general。 |
| 32 | `a13-p0-root-97` | 13 | corrected | high | 第十三条人员罚款。conditions 不能只重复本句罚款，应继承三项不缴或者少缴财政收入情形；actor_role 应具体化为责任人员；consequence 保留罚款幅度；继承 root-96。 |
| 33 | `a13-p1-一-98` | 13 | rejected | high | “隐瞒应当上缴的财政收入”是第十三条处罚主干的择一违法情形，不是独立义务；原 modality=duty/other、actor_role=人员 均不宜独立成例。应并入 root-96/97 的 conditions。 |
| 34 | `a13-p2-二-99` | 13 | rejected | high | “截留代收的财政收入”是第十三条处罚主干的择一违法情形，不是独立义务；原 modality=duty/other、actor_role=人员 均不宜独立成例。应并入 root-96/97 的 conditions。 |
| 35 | `a13-p3-三-100` | 13 | rejected | high | “其他不缴或者少缴财政收入的行为”是第十三条处罚主干的择一违法情形，不是独立义务；原 modality=duty/other、actor_role=人员 均不宜独立成例。应并入 root-96/97 的 conditions。 |
| 36 | `a13-p4-root-101` | 13 | corrected | high | 第十三条末款是税收领域特别法转介规则，actor_role 不能是“法律”；应为有关部门。action_key 去条号式全文并保留处理处罚动作；conditions 与 exceptions 分离，作为 root-96/97 的例外。 |
| 37 | `a14-p0-root-102` | 14 | corrected | high | 第十四条处罚主干。actor_role 应补个人，不能仅写企业；action_key 去条号并保留完整罚款幅度；conditions 并入四项违法情形；stage 归 general。 |
| 38 | `a14-p0-root-103` | 14 | corrected | high | 第十四条人员罚款。conditions 应继承四项违法情形，不能只重复本句罚款；actor_role 应为责任人员；consequence 保留罚款幅度；继承 root-102。 |
| 39 | `a14-p1-一-104` | 14 | rejected | high | “以虚报、冒领等手段骗取财政资金以及政府承贷或者担保的外国政府贷款、国际金融组织贷款”是第十四条制裁主干的择一违法情形，不是独立规范；原 actor_role=政府、modality=other 均误。应并入 root-102/103 的 conditions。 |
| 40 | `a14-p2-二-105` | 14 | rejected | high | “挪用财政资金以及政府承贷或者担保的外国政府贷款、国际金融组织贷款”是第十四条制裁主干的择一违法情形，不是独立规范；原 actor_role=政府、modality=other 均误。应并入 root-102/103 的 conditions。 |
| 41 | `a14-p3-三-106` | 14 | rejected | high | “从无偿使用的财政资金以及政府承贷或者担保的外国政府贷款、国际金融组织贷款中非法获益”是第十四条制裁主干的择一违法情形，不是独立规范；原 actor_role=政府、modality=other 均误。应并入 root-102/103 的 conditions。 |
| 42 | `a14-p4-四-107` | 14 | rejected | high | “其他违反规定使用、骗取财政资金以及政府承贷或者担保的外国政府贷款、国际金融组织贷款的行为”是第十四条制裁主干的择一违法情形，不是独立规范；原 actor_role=政府、modality=other 均误。应并入 root-102/103 的 conditions。 |
| 43 | `a14-p5-root-108` | 14 | corrected | high | 第十四条末款是政府采购特别法转介规则，actor_role 不能是政府；应为有关部门。action_key 仅保留处理处罚动作；conditions 与 exceptions 分离，作为 root-102/103 的例外。 |
| 44 | `a15-p0-root-109` | 15 | corrected | high | 第十五条第一款是主体适用范围转介，不是由事业单位作出处罚。actor_role 应补全社会团体、其他社会组织及其工作人员；action_key 去条号；conditions 不再重复整句；经营活动但书作为例外。 |
| 45 | `a15-p0-root-110` | 15 | corrected | high | 第十五条第二句是经营活动适用第十三条、第十四条的例外规则。actor_role 应补全复合主体；conditions 只保留经营活动中的财政违法行为；priority=exception，并继承 root-109 的一般适用规则。 |
| 46 | `a16-p0-root-111` | 16 | corrected | high | 第十六条处罚主干。actor_role 应补单位，不能仅取个人；action_key 去条号；conditions 并入五项票据违法情形；stage 归 general。 |
| 47 | `a16-p0-root-112` | 16 | corrected | high | 第十六条单位罚款。actor_role 应为单位而非个人；conditions 应继承五项违法情形，不能只重复罚款本句；继承 root-111。 |
| 48 | `a16-p0-root-113` | 16 | corrected | high | 第十六条人员罚款。actor_role 应由泛称人员具体化；conditions 应继承五项违法情形；继承 root-111。 |
| 49 | `a16-p0-root-114` | 16 | corrected | high | 第十六条公务员人员处分不是 duty，而是 liability；actor_role 应补公务员身份。conditions 应继承五项违法情形并保留身份条件，不能只截取“属于国家公务员的，还”；继承 root-111。 |
| 50 | `a16-p0-root-115` | 16 | corrected | high | 第十六条情节严重开除档。actor_role 不能是国家，应为公务员身份的责任人员；conditions 应继承五项违法情形并保留身份和情节严重，不得把前档处分结果全部串联；继承 root-111。 |
| 51 | `a16-p1-一-116` | 16 | rejected | high | “违反规定印制财政收入票据”是第十六条制裁主干的择一违法情形，不是独立规范；原 actor_role=国家、modality=other 均误。应并入 root-111—115 的 conditions。 |
| 52 | `a16-p2-二-117` | 16 | rejected | high | “转借、串用、代开财政收入票据”是第十六条制裁主干的择一违法情形，不是独立规范；原 actor_role=国家、modality=other 均误。应并入 root-111—115 的 conditions。 |
| 53 | `a16-p3-三-118` | 16 | rejected | high | “伪造、变造、买卖、擅自销毁财政收入票据”是第十六条制裁主干的择一违法情形，不是独立规范；原 actor_role=国家、modality=other 均误。应并入 root-111—115 的 conditions。 |
| 54 | `a16-p4-四-119` | 16 | rejected | high | “伪造、使用伪造的财政收入票据监(印)制章”是第十六条制裁主干的择一违法情形，不是独立规范；原 actor_role=国家、modality=other 均误。应并入 root-111—115 的 conditions。 |
| 55 | `a16-p5-五-120` | 16 | rejected | high | “其他违反财政收入票据管理规定的行为”是第十六条制裁主干的择一违法情形，不是独立规范；原 actor_role=国家、modality=other 均误。应并入 root-111—115 的 conditions。 |
| 56 | `a16-p6-root-121` | 16 | corrected | high | 第十六条末款是税收票据特别法转介规则，actor_role 不能是法律；应为有关部门。action_key 仅保留处理处罚动作；conditions 与 exceptions 分离，作为 root-111—115 的例外。 |
| 57 | `a17-p0-root-122` | 17 | corrected | high | 第十七条处罚主干。actor_role 应补单位；action_key 去条号并分离触发行为与制裁后果；conditions 不再重复整句；stage 归 general。 |
| 58 | `a17-p0-root-123` | 17 | corrected | high | 第十七条单位罚款。actor_role 应为单位而非个人；conditions 应保留私存私放公款违法行为，不能只重复罚款本句；继承 root-122。 |
| 59 | `a17-p0-root-124` | 17 | corrected | high | 第十七条人员罚款。actor_role 应具体化；conditions 应保留违法触发行为；继承 root-122。 |
| 60 | `a17-p0-root-125` | 17 | corrected | high | 第十七条公务员人员记大过是 liability，不是 duty；actor_role 应补公务员身份。conditions 应保留违法行为和身份条件，不能截断为“属于国家公务员的，还”；继承 root-122。 |
| 61 | `a17-p0-root-126` | 17 | corrected | high | 第十七条情节严重处分档。actor_role 不能是国家，应为公务员身份的责任人员；conditions 应保留违法行为、身份和情节严重，不得把记大过处分作为前置条件；继承 root-122。 |
| 62 | `a18-p0-root-127` | 18 | corrected | high | 第十八条首句是会计违法领域的特别法转介规则，actor_role 不能是“法律”；条文未明示处理机关，保留未标明。action_key 去条号并仅保留处理处罚动作；stage 保持 general，priority 标 exception。 |
| 63 | `a18-p0-root-128` | 18 | corrected | high | 第十八条人员警告处分是 liability，不是 duty；actor_role 应补公务员身份，不能标国家。conditions 应保留会计违法和人员身份，不能截断为“还”；继承 root-127 的会计违法语境。 |
| 64 | `a18-p0-root-129` | 18 | corrected | high | 第十八条情节较重处分档。actor_role 应为公务员身份的责任人员；conditions 应保留会计违法、身份和情节较重，不得串联警告、记过、记大过等前档结果；继承 root-127。 |
| 65 | `a18-p0-root-130` | 18 | corrected | high | 第十八条情节严重开除档。actor_role 应为公务员身份的责任人员；conditions 应保留会计违法、身份和情节严重，不得把情节较重作为累积条件；继承 root-127。 |
| 66 | `a19-p0-root-131` | 19 | corrected | high | 第十九条是行政性收费特别法转介规则，不是实体 penalty。actor_role 不能是法律，应为有关部门；action_key 去条号并仅保留处理处罚处分动作；conditions 与 exceptions 分离，priority=exception。 |
| 67 | `a20-p0-root-132` | 20 | corrected | high | 第二十条刑事责任主体是单位和个人，不能仅取个人；action_key 去条号；conditions 应拆分违法行为和构成犯罪两项，不能重复整句刑事责任；stage 保持 general。 |
| 68 | `a21-p0-root-133` | 21 | corrected | high | 第二十一条配合调查义务的主体是被调查、检查的单位和个人，不是财政部门。action_key 正确但 actor_role 错绑；conditions 只保留调查检查场景，stage=investigation 正确。quote 收窄到配合义务分句，与 root-134 的禁止分句分开。 |
| 69 | `a21-p0-root-134` | 21 | corrected | high | 第二十一条禁止拒绝、阻挠、拖延的主体是被调查、检查的单位和个人，不是财政部门；禁止动作与 root-133 的配合义务可并列保留，conditions 只保留调查检查场景。quote 收窄到禁止分句。 |
| 70 | `a21-p1-root-135` | 21 | corrected | high | 第二十一条第二款“违反前款规定的，责令限期改正”是调查检查机关对违反前款者的改正命令，义务主体应为财政部门、审计机关、监察机关，不能仅写财政部门。conditions 应明确违反前款，并继承 root-133/134。 |
| 71 | `a21-p1-root-136` | 21 | corrected | high | 第二十一条逾期不改正处分档。actor_role 应补公务员身份；conditions 应保留违反前款、责令限期改正和逾期不改正，不得重复本档处分结果；继承 root-135。 |
| 72 | `a21-p1-root-137` | 21 | corrected | high | 第二十一条情节严重处分档。actor_role 应补公务员身份；conditions 应保留违反前款、逾期不改正和情节严重，不得把警告、记过、记大过作为累积条件；继承 root-135 而非 root-136。 |
| 73 | `a22-p0-root-138` | 22 | corrected | high | 第二十二条查询业务往来单位情况的权限主体是财政部门、审计机关、监察机关三者，不能仅写财政部门；action_key 正确；conditions 保留调查检查及负责人批准，stage=investigation 正确。quote 收窄到本项查询权限。 |
| 74 | `a22-p0-root-139` | 22 | corrected | high | 第二十二条查询存款权限主体应为三机关全称；action_key 尾部混入“有关单位和金融机构”，应删除，因为它们是配合义务主体而非查询动作对象；继承 root-138 的共同批准语境。quote 收窄到存款查询权限。 |
| 75 | `a22-p0-root-140` | 22 | corrected | high | 第二十二条配合义务主体是有关单位和金融机构，不是财政部门。action_key=配合 过泛，应补“予以配合”；conditions 应指向经批准的查询行为；继承 root-138/139。quote 收窄到配合义务。 |
| 76 | `a22-p1-root-141` | 22 | corrected | high | 第二十二条“执法人员不得少于2人”是调查检查人数禁止。actor_role=执法人员 正确，但 action_key 仅“少于2人”是阈值残片，应补禁止行为；conditions 去除尾部主体，仅保留调查检查场景。quote 收窄到人数禁止。 |
| 77 | `a22-p1-root-142` | 22 | corrected | high | 第二十二条出示证件义务主体、动作和 investigation 阶段均正确；conditions 末尾“执法人员”是主体残留，应仅保留调查检查场景；继承 root-141 的同款程序语境。quote 收窄到出示证件义务。 |
| 78 | `a22-p1-root-143` | 22 | corrected | medium | 第二十二条查询存款时持有通知书和保密义务主体是执法人员。conditions 不能截断为“查询存款时，还”；stage 应由 service 改为 investigation。一个输入实例含两项义务，本行完整承载，工程上宜拆为“持有通知书”和“保密”两条。 |
| 79 | `a23-p0-root-144` | 23 | corrected | high | 第二十三条先行登记保存权限主体应为三机关全称；conditions 已基本完整。time_scope=7日 不应挂在登记保存权限上，七日是后续处理决定期限，应清空；stage=investigation 正确。quote 收窄到登记保存权限。 |
| 80 | `a23-p0-root-145` | 23 | corrected | high | 第二十三条七日内处理决定义务主体应为三机关全称；conditions 应明确已经先行登记保存证据，而非只重复风险与批准；time_scope=7日 正确；继承 root-144。quote 收窄到七日处理决定义务。 |
| 81 | `a23-p0-root-146` | 23 | corrected | high | 第二十三条禁止销毁、转移证据的主体应完整包含当事人或者有关人员；conditions 应明确“在此期间”指先行登记保存期间，time_scope 同步记录；继承 root-144/145。 |
| 82 | `a24-p0-root-147` | 24 | corrected | high | 第二十四条责令停止正在进行财政违法行为的义务主体是财政部门和审计机关，不能仅写财政部门；action_key 应补“责令停止”的对象语义，conditions 保留正在进行违法行为，stage=investigation 正确。 |
| 83 | `a24-p0-root-148` | 24 | corrected | medium | 第二十四条财政部门暂停拨款权限正确，但 action_key 混入“已经拨付的，责令其暂停使用”，应把后者作为条件性后果分离；conditions 不能只截取“拒不执行的，财政部门”；stage 应由 execution 归 investigation。本行完整承载，工程上宜拆权限与暂停使用命令。 |
| 84 | `a24-p0-root-149` | 24 | corrected | medium | 第二十四条审计机关通知暂停拨款权限的 actor_role 不能是财政部门；action_key 尾部混入“财政部门和其他有关主管部门”，应删除。已经拨付的暂停使用作为条件性后果分离；stage 归 investigation，继承 root-147。quote 收窄到审计机关权限及暂停使用命令，不覆盖 root-150 的告知义务。 |
| 85 | `a24-p0-root-150` | 24 | corrected | high | 第二十四条结果告知义务主体是财政部门和其他有关主管部门，不能仅写财政部门；conditions 应明确因审计机关通知暂停拨款或者暂停使用而产生；stage 归调查反馈 investigation，不再用 pre_decision；继承 root-149。quote 收窄到结果告知义务。 |
| 86 | `a25-p0-root-151` | 25 | corrected | medium | 第二十五条到期无法退还的违法所得的收缴义务。条文未明示义务主体，保留未标明，不臆断为财政部门；action_key 正确；conditions 完整；stage 应由 general 改为 execution，time_scope 补限期退还期满后。 |
| 87 | `a26-p0-root-152` | 26 | corrected | high | 第二十六条公告权限主体应为财政部门、审计机关、监察机关三者，不能仅写财政部门；conditions 原为空，应补单位和个人有本条例所列财政违法行为；stage 保持 general。 |
| 88 | `a27-p0-root-153` | 27 | corrected | medium | 第二十七条撤销荣誉称号并收回奖励的义务。条文未明示撤销、收回机关，actor_role 不应臆断为个人，保留未标明；action_key 正确；conditions 已完整；stage 保持 general。 |
| 89 | `a28-p0-root-154` | 28 | corrected | high | 第二十八条工作人员处分。actor_role 应补全审计机关、监察机关，不能仅写财政部门；action_key 去条号并分离违法行为与处分后果；conditions 不再重复整句；stage 保持 general。 |
| 90 | `a28-p0-root-155` | 28 | corrected | high | 第二十八条情节较重处分档。actor_role 应补全三机关工作人员；conditions 保留渎职行为和情节较重，不得把警告、记过、记大过作为前置条件；继承 root-154。 |
| 91 | `a28-p0-root-156` | 28 | corrected | high | 第二十八条情节严重开除档。actor_role 应补全三机关工作人员；conditions 不得把情节较重作为累积条件；继承 root-154 的基础违法行为，而非 root-155。 |
| 92 | `a28-p0-root-157` | 28 | corrected | high | 第二十八条刑事责任主体是三机关工作人员，不能仅写财政部门；conditions 应保留渎职行为和构成犯罪，不得串联各档处分结果；继承 root-154。 |
| 93 | `a29-p0-root-158` | 29 | corrected | high | 第二十九条出具调查检查结论义务主体应补全审计机关、监察机关及其他有关监督检查机关；action_key 正确；conditions 完整；stage=investigation 正确。 |
| 94 | `a29-p0-root-159` | 29 | corrected | high | 第二十九条利用既有结论义务主体是其他监督检查机关，不是财政部门；action_key 应补为“加以利用”的对象语境，conditions 保留结论能满足本机关职责需要；继承 root-158。 |
| 95 | `a30-p0-root-160` | 30 | corrected | high | 第三十条加强配合义务主体应补全审计机关、监察机关及其他有关机关；action_key 正确；无条件、无例外，stage=general 可保留。 |
| 96 | `a30-p0-root-161` | 30 | corrected | high | 第三十条依法移送义务主体应补全；conditions 原为空，应补“对不属于其职权范围的事项”；action_key 不应只截取到“事项”；继承 root-160 的配合义务语境。 |
| 97 | `a30-p0-root-162` | 30 | corrected | high | 第三十条受移送机关处理反馈义务主体是受移送机关，不是财政部门；action_key 完整；conditions 应明确收到移送事项；stage 应由 pre_decision 归一般程序 general；继承 root-161。 |
| 98 | `a31-p0-root-163` | 31 | corrected | high | 第三十一条是处理、处罚和处分程序适用规则，actor_role 不能是“法律”；应为作出决定的机关。action_key 去条号并保留程序适用动作；conditions 不再重复整句；stage=decision 正确。 |
| 99 | `a32-p0-root-164` | 32 | corrected | high | 第三十二条复议诉讼主体应包括单位和个人，不能仅取个人；action_key 去条号并保留依法的救济动作；conditions 只保留对处理、处罚不服；stage=review 正确。 |
| 100 | `a32-p1-root-165` | 32 | corrected | high | 第三十二条第二款申诉主体是国家公务员，不能标泛称国家；action_key 去条号式全文并保留提出申诉动作；conditions 只保留对行政处分不服；stage=review 正确。 |

## 七、与历史缺陷报告的交叉核对

- `major-defects.md/json` 的直接对象为劳动合同法与立法法，本片无直接重叠；但本片同样存在规范来源替代主体（法律/政府）、条件中的情态词或主体被切成动作、动作在连接词处截断、责任后果混入条件等问题，说明不能以历史候选数归零替代语义正确性。
- `skipped-fragments.md/json` 关注的附件、税率表、事故等级表等在本条例 inventory 中无记录；本片 100 条全部 main 且 table 为空，无需恢复被隔离碎片。

## 八、置信度与限制

- 高置信度 94 条：主体、动作、列举合并、条件/例外或期间可由条文直接证明。
- 中置信度 6 条：主要为条文未明示主体的第25/27条，以及 root-69、143、148、149 等复合规范的拆分粒度；已给出完整单行修正。
- 低置信度 0 条；本轮没有把实例留作 needs_legal_review。
- 限制：本轮只复核分配的 100 个实例，不推断本条例其他实例或全库缺陷率；未访问外网，official_url 使用 normalized 登记的国家法律法规数据库详情页。所有修正以 `norm-c209.jsonl` 的 corrected_template / corrected_applicability / corrected_inherited_from 为准。
