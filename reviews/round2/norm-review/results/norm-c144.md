# norm-c144 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c144.jsonl` 全部 **100** 个规范实例，覆盖《中华人民共和国刑事诉讼法》（2018）第113—151条中本切片所含款项、分句和枚举项。
- 原文依据：`data/normalized/criminal-procedure-law-2018.json` 第113—151条。100/100 原 `quote` 均为对应条文的逐字连续子串，且与 inventory span 一致；本轮 `corrected_quote` 均为 `null`。
- 库存依据：`data/semantic/inventory_v2.json` 当前 `schema_version=3`、文档数107、规范总数 **26,878**。100/100 `norm_id` 唯一匹配；compact 切片的 template、applicability、span、inherited_from、table 与 inventory 一致。
- 专家材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象/告知内容不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、枚举条件不得错误串联”的复核口径。
- 快照差异：`major-defects.md` 记载当时库存规范数为26,617，当前实际读取为26,878；本轮以当前库存快照为准。
- 碎片核对：当前 `criminal-procedure-law-2018` 的 `skipped_fragments` 为0；本片100条均为 `region=main`、`table={}`，不涉及 skipped-fragments 报告所述附件/表格恢复。
- 官方法源：国家法律法规数据库2018年版本 <https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d1b81b01351>（取自 normalized 元数据，2026-12-11取得）。
- 本轮只写本报告及 `reviews/round2/norm-review/results/norm-c144.jsonl`，未修改 inventory、黄金集、normalized、源码或 Lean 文件。

## 二、复核口径

1. **模态**：职权配置用 `power`；‘应当/必须/有义务’用 `duty`；‘不得/禁止’用 `prohibition`；‘有权’用 `right`；‘可以’用 `permission`；准用条款用 `procedure`；期限计算效果用 `effect`；纯枚举事由保留 `other` 条件节点。
2. **主体**：明示主体优先；省略主体仅在条内语境清楚时补为侦查人员、侦查机关、批准机关等。确无明示或不宜推断时保留 `未标明`，不以‘人员’‘个人’等泛称替代。
3. **动作**：`action_key` 去除条号、项号、连接词残片，保留可验证行为及对象；`action_text` 保留原引文以维持上下文。
4. **阶段**：第113—151条位于立案、侦查编，具体侦查行为及侦查中的告知、通知、笔录义务统一用 `investigation`；第117条申诉控告处理用 `review`；第114条自诉起诉与受理保留 `general`。阶段按程序功能判断，不因出现‘告知/通知’即机械改为 service/pre_decision。
5. **条件与例外**：只保留真实触发条件，拆开并列要件；‘下列’由分项实例展开；但书完整进入 exceptions，并标 `priority=exception`。
6. **时间**：第119条十二小时、二十四小时及第145条三日保留 `time_scope`；程序时点（立案后、鉴定后、接到通知等）保留在 conditions，不虚构成期间。
7. **继承**：枚举项直接继承主干，不在枚举项之间串联；准用、特殊规则、复合条件继承实际依据；清除自引用和跨句误继承。
8. **quote/table**：100/100 引文准确；全部 `table={}` 且正确，无表格元数据修正。

## 三、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 98 |
| rejected | 2 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 90 |
| medium | 10 |
| low | 0 |

| 修正后模态 | 数量 |
|---|---:|
| duty | 51 |
| effect | 1 |
| liability | 1 |
| other | 5 |
| permission | 26 |
| power | 1 |
| procedure | 2 |
| prohibition | 7 |
| right | 4 |

| 修正后阶段 | 数量 |
|---|---:|
| general | 3 |
| investigation | 85 |
| review | 10 |

| 字段 | 修正实例数 |
|---|---:|
| modality | 10 |
| actor_role | 76 |
| action_key | 58 |
| consequence | 2 |
| stage | 75 |
| conditions | 92 |
| exceptions | 5 |
| time_scope | 0 |
| priority | 4 |
| inherited_from | 52 |
| quote | 0 |

本片没有 `confirmed_correct`：98个保留实例至少在 modality、actor_role、action_key、consequence、stage、conditions、exceptions、time_scope、priority 或 inherited_from 之一存在实质问题；**并非引文错误**。2个 rejected 均为同 span 的误拆分实例，规范内容已完整并入保留实例。

## 四、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 拒绝内容误作独立许可 | `a120-p1-root-433` | ‘如实供述从宽处理和认罪认罚的法律规定’是 root-432 告知义务的内容，不是独立 permission；合并入 root-432。 |
| 拒绝告知内容误作独立义务 | `a125-p0-root-452` | ‘如实提供证据、证言和法律责任’是 root-451 告知义务的内容，不是证人依本句独立 duty；合并入 root-451。 |
| 同句分例 | `a113-p0-root-399/400` | 人民检察院通知立案与公安机关接到通知后立案分别成例；root-400 继承 root-399。 |
| 同句分例 | `a115-p0-root-405/406` | 先行拘留权限与逮捕义务分别成例，条件分别为现行犯/重大嫌疑分子、符合逮捕条件。 |
| 同句分例 | `a119-p0-root-421/422`、`root-423/424` | 传唤/口头传唤权限与出示证明文件/笔录注明义务分别成例；但书限制与义务本体不重复。 |
| 同句分例 | `a120-p0-root-430/431` | 如实回答义务与对本案无关问题的拒绝回答权分别成例，拒绝权作为回答义务的 exception。 |
| 同句分例 | `a122-p0-root-435/436` | 交笔录核对与向无阅读能力者宣读是两种程序路径，分别保留并继承同一笔录语境。 |
| 同句分例 | `a123-p0-root-442/443` | 一般录音录像权限与重大案件录音录像义务分别成例；root-444 的全程完整性适用于所有录音录像。 |
| 同句分例 | `a124-p0-root-445/446/447`、`root-448/449` | 三种询问地点权限与两种出示文件义务分别成例，避免动作和条件串句。 |
| 同句分例 | `a132-p0-root-460/461` | 人身检查权限与提取指纹、采集生物样本权限分别成例，共享目的条件。 |
| 同句分例 | `a134-p0-root-465/466` | 要求复验复查与派检察人员参加分别成例，后者继承前者。 |
| 同句分例 | `a150-p0-root-494`、`p1-root-495`、`p2-root-496` | 公安、检察及追捕情境下的技术侦查权限分别成例；root-496 主体补为两机关。 |
| 枚举条件节点 | `a117-p1-一-409` 至 `p5-五-413` | 五项均是 root-408 申诉控告权的触发事由，不是独立 duty；以 other/未标明保留，平行继承 root-408。 |
| 复合规范保留 | `a131-p0-root-459`、`a133-p0-root-464`、`a135-p1-root-468`、`a140-p0-root-476`、`a141-p1-root-480`、`a150-p1-root-495` | 一条输入一行下保留权力+通知、笔录+签名、保管+禁止、措施+交办等复合内容，并在 evidence 标明工程上可继续拆分。 |

## 五、主要修复清单

1. **主体纠偏**：第114、117—125、128—131、133、136—145、147—148、150条将‘未标明/人员/个人/人民检察院’等改为被害人及其法定代理人近亲属、申诉人控告人、侦查人员、任何单位和个人、有关单位和个人、鉴定人、侦查机关、公安机关和人民检察院等正确角色。
2. **动作去残片**：第113、115、119、120、122、124、126—127、129、133—135、140—143、149、151条删除条号、项号、‘也/但/并且’等残片，补足动作对象与程序步骤。
3. **条件重建**：第113、115—117、119—120、123—125、128、130、132、134—151条删除整句重复和‘下列’占位，拆分立案后、案件范围、侦查需要、严格批准等并列条件。
4. **例外恢复**：第119条出示证明文件与笔录注明、第120条无关问题拒绝回答、第138条紧急搜查例外均完整保留并标 `priority=exception`。
5. **继承清理**：清除 root-421、423、435、451、460 等自引用；第117条五项平行继承 root-408；第126条显式继承第122条七项规则；第145、150—151条继承实际查封扣押、冻结及技术侦查依据。
6. **阶段纠偏**：侦查章内告知、通知、笔录、录音录像、搜查、鉴定等由 general/service/pre_decision/execution 改为 investigation；第117条申诉控告处理改为 review。

## 六、覆盖缺口与需工程确认（无 needs_legal_review）

- 本片100条均可依现行2018年条文确定法律含义，故 `needs_legal_review=0`。`medium` 仅用于省略主体推断或复合规范的表示口径，不是实体法疑义。
- **第151条覆盖缺口**：本切片只含第151条第一句。normalized 同条后续三句仍规定批准决定自签发之日起三个月以内有效、不需要继续采取措施应及时解除、复杂疑难案件期限届满经批准可延长且每次不超过三个月；这些规则不在本片100个实例内，未擅自新增 norm_id，建议另行切片复核。
- 复合规范若后续 schema 要求单模态，应优先拆分：root-459 的解剖权力/通知义务，root-464/468/476 的制作笔录/签名义务，root-480 的保管义务/禁止行为，root-495 的采取措施权限/交办执行义务。

## 七、逐条结果

| # | norm_id | 条 | verdict | 模态 | 主体 | 阶段 | 置信度 | 依据与修正要点 |
|---:|---|---:|---|---|---|---|---|---|
| 1 | `criminal-procedure-law-2018-a113-p0-root-398` | 113 | corrected | duty | 人民检察院 | investigation | high | 首句设定两类替代触发：人民检察院自行认为不立案，或者被害人提出后由人民检察院要求说明理由。原 conditions 为空，丢失全部适用前提；模态、主体、动作和侦查阶段可保留。 |
| 2 | `criminal-procedure-law-2018-a113-p0-root-399` | 113 | corrected | duty | 人民检察院 | investigation | high | 本句只配置人民检察院的通知立案义务；原 action_key 末尾混入下一分句‘公安机关接到通知后’，该内容由 root-400 单独承载。 |
| 3 | `criminal-procedure-law-2018-a113-p0-root-400` | 113 | corrected | duty | 公安机关 | investigation | high | 公安机关的立案义务以收到人民检察院通知为直接触发，并处于不立案理由不能成立的前后文中。原条件缺少‘接到通知’，且未继承 root-399 的通知立案规则。 |
| 4 | `criminal-procedure-law-2018-a114-p0-root-401` | 114 | corrected | right | 被害人 | general | high | ‘对于自诉案件’是适用条件，‘被害人’是明示权利主体；原 actor_role=未标明、conditions 为空均需修正。 |
| 5 | `criminal-procedure-law-2018-a114-p0-root-402` | 114 | corrected | right | 被害人的法定代理人、近亲属 | general | high | 主体是被害人的法定代理人、近亲属，不是未标明；死亡或丧失行为能力是替代起诉条件，并继承 root-401 的自诉案件语境。 |
| 6 | `criminal-procedure-law-2018-a114-p0-root-403` | 114 | corrected | duty | 人民法院 | general | high | 受理义务承接本条两种自诉起诉路径：被害人直接起诉，以及被害人死亡或丧失行为能力时法定代理人、近亲属起诉。原条件只保留后者，范围过窄；现以两个带来源 scope 的条件补全两种路径并继承 root-401、root-402。 |
| 7 | `criminal-procedure-law-2018-a115-p0-root-404` | 115 | corrected | duty | 公安机关 | investigation | high | 条件应为‘已经立案的刑事案件’，不应重复义务主体公安机关；动作补足逗号以区分侦查与收集、调取证据两组行为。 |
| 8 | `criminal-procedure-law-2018-a115-p0-root-405` | 115 | corrected | permission | 公安机关 | investigation | high | 本实例只承载先行拘留权限；原 action_key 混入逮捕分句，条件误抄上一句‘已经立案’，未保留现行犯或重大嫌疑分子这一法定对象条件。 |
| 9 | `criminal-procedure-law-2018-a115-p0-root-406` | 115 | corrected | duty | 公安机关 | investigation | high | 本实例只承载逮捕义务；原条件误用上一句‘已经立案’，应改为犯罪嫌疑人符合逮捕条件。 |
| 10 | `criminal-procedure-law-2018-a116-p0-root-407` | 116 | corrected | duty | 公安机关 | investigation | high | 预审与核实证据属于侦查阶段，原 stage=general 错配；条件应剥离主体并分为经过侦查、有证据证明有犯罪事实两项。 |
| 11 | `criminal-procedure-law-2018-a117-p0-root-408` | 117 | corrected | right | 当事人和辩护人、诉讼代理人、利害关系人 | review | high | 权利主体应包括当事人、辩护人、诉讼代理人、利害关系人；‘下列’不是完整条件，应由五项事由展开。申诉控告属于救济审查阶段，不是 execution。 |
| 12 | `criminal-procedure-law-2018-a117-p1-一-409` | 117 | corrected | other | 未标明 | review | high | 本项是 root-408 申诉控告权的触发事由，不是独立义务；去除项号，改 stage=review，并直接继承主干 root-408。 |
| 13 | `criminal-procedure-law-2018-a117-p2-二-410` | 117 | corrected | other | 未标明 | review | high | 本项描述应退保证金而不退还的违法情形，是申诉控告事由，不是当事人的 duty；去除项号并直接继承 root-408。 |
| 14 | `criminal-procedure-law-2018-a117-p3-三-411` | 117 | corrected | other | 未标明 | review | high | 本项是查封、扣押、冻结无关财物的申诉事由，不是独立义务；去除项号，阶段改 review，直接继承 root-408。 |
| 15 | `criminal-procedure-law-2018-a117-p4-四-412` | 117 | corrected | other | 未标明 | review | high | 本项描述应解除而不解除的违法情形，是申诉控告事由，不是当事人的 duty；去除项号并直接继承 root-408。 |
| 16 | `criminal-procedure-law-2018-a117-p5-五-413` | 117 | corrected | other | 未标明 | review | high | 本项是侵害查封扣押冻结财物的申诉事由，不是独立义务；去除项号，阶段改 review，直接继承 root-408。 |
| 17 | `criminal-procedure-law-2018-a117-p6-root-414` | 117 | corrected | duty | 受理申诉或者控告的机关 | review | high | 义务主体是受理机关，不是当事人；条件应表达存在受理的申诉控告，而非重复主体。处理申诉控告属 review。 |
| 18 | `criminal-procedure-law-2018-a117-p6-root-415` | 117 | corrected | permission | 申诉人、控告人 | review | high | 申诉主体由 root-408 的权利主体及上下文确定为申诉人、控告人；阶段应为 review，原 execution 错配。 |
| 19 | `criminal-procedure-law-2018-a117-p6-root-416` | 117 | corrected | permission | 申诉人、控告人 | review | high | 本句省略的申诉主体仍是申诉人、控告人，不是人民检察院；‘人民检察院直接受理的案件’是适用条件，并承接 root-415 的对处理不服及 root-408 的权利主体。 |
| 20 | `criminal-procedure-law-2018-a117-p6-root-417` | 117 | corrected | duty | 人民检察院 | review | high | 审查义务覆盖所有申诉，通知纠正以情况属实的条件触发；原条件误限于人民检察院直接受理的案件，阶段 service 错配，动作残片需整理。 |
| 21 | `criminal-procedure-law-2018-a118-p0-root-418` | 118 | corrected | duty | 人民检察院或者公安机关的侦查人员 | investigation | high | 条文明确讯问只能由人民检察院或者公安机关的侦查人员负责，原 actor_role=未标明遗漏法定主体；阶段应为 investigation。 |
| 22 | `criminal-procedure-law-2018-a118-p0-root-419` | 118 | corrected | prohibition | 侦查人员 | investigation | high | 不得少于二人的义务主体是侦查人员；禁止动作应完整表达‘讯问时少于二人’，条件去除主体重复，阶段改 investigation。 |
| 23 | `criminal-procedure-law-2018-a118-p1-root-420` | 118 | corrected | duty | 侦查人员 | investigation | high | 主体是侦查人员，不是泛称人员；条件应保留送交看守所羁押以后，动作补足讯问对象，阶段改 investigation。 |
| 24 | `criminal-procedure-law-2018-a119-p0-root-421` | 119 | corrected | permission | 侦查人员 | investigation | medium | 主体依本节讯问规则为侦查人员；动作删除残句‘但是’，但书作为权限限制保留在 exceptions。原 inherited_from 自引用必须清除。 |
| 25 | `criminal-procedure-law-2018-a119-p0-root-422` | 119 | corrected | duty | 侦查人员 | investigation | high | 本实例是但书中的出示证明文件义务，不是权限本身；exceptions 不应在本义务上重复，priority 恢复为空，主体补为侦查人员并继承 root-421。 |
| 26 | `criminal-procedure-law-2018-a119-p0-root-423` | 119 | corrected | permission | 侦查人员 | investigation | medium | 本实例只承载口头传唤权限，动作删除‘但’；现场发现、出示工作证件是条件，笔录注明作为但书限制保留。原继承包含自身 root-423，必须清除。 |
| 27 | `criminal-procedure-law-2018-a119-p0-root-424` | 119 | corrected | duty | 侦查人员 | investigation | high | 本实例承载口头传唤后的笔录注明义务；主体补为侦查人员，条件完整表达口头传唤语境，继承 root-423，不再继承 root-422 或自身。 |
| 28 | `criminal-procedure-law-2018-a119-p1-root-425` | 119 | corrected | prohibition | 侦查人员 | investigation | high | 主体应为侦查人员；禁止动作补足‘传唤、拘传持续时间’，条件去除主体重复。原继承 root-424 的笔录注明义务与时间上限无关，予以清除。 |
| 29 | `criminal-procedure-law-2018-a119-p1-root-426` | 119 | corrected | prohibition | 侦查人员 | investigation | high | 二十四小时是特别重大、复杂且需拘留逮捕案件的特殊上限；条件拆为两项，主体补为侦查人员，并继承 root-425 的一般时间限制规则。 |
| 30 | `criminal-procedure-law-2018-a119-p2-root-427` | 119 | corrected | prohibition | 侦查人员 | investigation | high | 本句是适用于所有传唤拘传的禁止，不应继承 root-426 的特别重大复杂案件条件；主体补为侦查人员，阶段改 investigation。 |
| 31 | `criminal-procedure-law-2018-a119-p2-root-428` | 119 | corrected | duty | 侦查人员 | investigation | high | 本句是传唤拘传中的一般保障义务，不应继承 root-427 的变相拘禁事实；条件应为本句‘传唤、拘传犯罪嫌疑人’，主体补为侦查人员。 |
| 32 | `criminal-procedure-law-2018-a120-p0-root-429` | 120 | corrected | duty | 侦查人员 | investigation | high | 主体是侦查人员，不是泛称人员；动作补足标点以保持先问、陈述、后提问的完整顺序，阶段由 pre_decision 改为 investigation。 |
| 33 | `criminal-procedure-law-2018-a120-p0-root-430` | 120 | corrected | duty | 犯罪嫌疑人 | investigation | high | 义务主体是犯罪嫌疑人；回答义务受下一句与本案无关问题可拒绝的但书限制，故条件限定本案有关问题，并将 root-431 的拒绝权作为 exception。 |
| 34 | `criminal-procedure-law-2018-a120-p0-root-431` | 120 | corrected | right | 犯罪嫌疑人 | investigation | high | 这是犯罪嫌疑人对与本案无关问题的拒绝回答权，不是 other；主体改为犯罪嫌疑人，动作删除‘但是’和重复权利表述，并继承 root-430 的回答义务语境。 |
| 35 | `criminal-procedure-law-2018-a120-p1-root-432` | 120 | corrected | duty | 侦查人员 | investigation | high | 主体是侦查人员；告知内容必须完整包含诉讼权利、如实供述从宽处理和认罪认罚法律规定，原 action_key 截断且遗漏认罪认罚内容。 |
| 36 | `criminal-procedure-law-2018-a120-p1-root-433` | 120 | rejected | — | — | — | high | 与 root-432 同 span，所谓 permission/从宽处理和认罪认罚的法律规定只是侦查人员告知义务的内容，并非犯罪嫌疑人在本条中的独立许可；合并入 root-432 的完整 action_key。 |
| 37 | `criminal-procedure-law-2018-a121-p0-root-434` | 121 | corrected | duty | 侦查人员 | investigation | high | 主体依讯问章为侦查人员；动作补足‘使……参加讯问’和‘将这种情况记明笔录’，条件保留聋哑犯罪嫌疑人，阶段改 investigation。 |
| 38 | `criminal-procedure-law-2018-a122-p0-root-435` | 122 | corrected | duty | 侦查人员 | investigation | high | 主体是侦查人员；本实例只承载交犯罪嫌疑人核对义务，动作删除下一分句‘对于没有阅读能力的’，并清除自引用 root-435。 |
| 39 | `criminal-procedure-law-2018-a122-p0-root-436` | 122 | corrected | duty | 侦查人员 | investigation | high | 本句是核对笔录的替代方式，不是 root-435 的重复；主体补为侦查人员，条件为没有阅读能力，并继承 root-435 的笔录核对语境。 |
| 40 | `criminal-procedure-law-2018-a122-p0-root-437` | 122 | corrected | permission | 犯罪嫌疑人 | investigation | high | 权利主体是犯罪嫌疑人，不是未标明；条件应保留记载有遗漏或差错，动作明确为提出补充或改正，并继承 root-435 的笔录核对语境。 |
| 41 | `criminal-procedure-law-2018-a122-p0-root-438` | 122 | corrected | duty | 犯罪嫌疑人 | investigation | high | 义务主体是犯罪嫌疑人；条件保留承认笔录没有错误后，直接继承 root-435 的笔录核对语境，不再串接 root-437 的补充改正权。 |
| 42 | `criminal-procedure-law-2018-a122-p0-root-439` | 122 | corrected | duty | 侦查人员 | investigation | high | 侦查人员的签名义务不以犯罪嫌疑人承认无误为条件；原条件误抄 root-438，应改为笔录已制成，并继承 root-435 的笔录语境。 |
| 43 | `criminal-procedure-law-2018-a122-p0-root-440` | 122 | corrected | duty | 侦查人员 | investigation | high | 义务主体是侦查人员；动作应完整表达准许自行书写供述，而不是仅‘准许’，条件保留犯罪嫌疑人请求。 |
| 44 | `criminal-procedure-law-2018-a122-p0-root-441` | 122 | corrected | permission | 侦查人员 | investigation | high | 主体是侦查人员，条件只保留必要的时候，不再把主体和‘也’混入条件；动作已完整。 |
| 45 | `criminal-procedure-law-2018-a123-p0-root-442` | 123 | corrected | permission | 侦查人员 | investigation | high | 主体是侦查人员，不是泛称人员；阶段由 general 改为 investigation，其余权限动作和条件正确。 |
| 46 | `criminal-procedure-law-2018-a123-p0-root-443` | 123 | corrected | duty | 侦查人员 | investigation | high | 主体补为侦查人员；条件保留两类重大案件，阶段改 investigation，并继承 root-442 的录音录像权限语境。 |
| 47 | `criminal-procedure-law-2018-a123-p1-root-444` | 123 | corrected | duty | 侦查人员 | investigation | high | 全程完整性要求适用于所有已进行的录音录像，不只限于重大案件；原条件误限 root-443 的重大案件，应继承 root-442 的一般录音录像语境。 |
| 48 | `criminal-procedure-law-2018-a124-p0-root-445` | 124 | corrected | permission | 侦查人员 | investigation | high | 本实例承载现场询问权限；动作删除连接词‘也’，补足询问证人，条件补‘询问证人’，阶段由 service 改为 investigation。 |
| 49 | `criminal-procedure-law-2018-a124-p0-root-446` | 124 | corrected | permission | 侦查人员 | investigation | high | 本实例承载到证人单位、住处或提出地点询问的权限；动作删除下一分句‘在必要的时候’，补足询问证人，阶段改 investigation。 |
| 50 | `criminal-procedure-law-2018-a124-p0-root-447` | 124 | corrected | permission | 侦查人员 | investigation | high | 本实例承载必要时的通知作证权限；原条件为空，应补询问证人和必要的时候，阶段由 service 改为 investigation。 |
| 51 | `criminal-procedure-law-2018-a124-p0-root-448` | 124 | corrected | duty | 侦查人员 | investigation | high | 本实例只承载现场询问出示工作证件义务；动作删除下一分句，阶段改 investigation，并继承 root-445 的现场询问权限。 |
| 52 | `criminal-procedure-law-2018-a124-p0-root-449` | 124 | corrected | duty | 侦查人员 | investigation | high | 本实例只承载到单位、住处或提出地点询问的证明文件义务；原条件误为现场询问，应改并继承 root-446。 |
| 53 | `criminal-procedure-law-2018-a124-p1-root-450` | 124 | corrected | duty | 侦查人员 | investigation | high | 个别询问义务适用于所有证人询问，不只现场询问；原条件误抄 root-448，应改为询问证人并继承 root-445 的一般询问语境。 |
| 54 | `criminal-procedure-law-2018-a125-p0-root-451` | 125 | corrected | duty | 侦查人员 | investigation | high | 义务主体是侦查人员；动作必须完整保留告知内容，条件为询问证人，并清除自引用 root-451。 |
| 55 | `criminal-procedure-law-2018-a125-p0-root-452` | 125 | rejected | — | — | — | high | 与 root-451 同 span；‘如实提供证据、证言和……法律责任’是侦查人员告知义务的内容，不是证人依本句独立承担的 duty，且原 actor_role=未标明、action_key 不完整。合并入 root-451。 |
| 56 | `criminal-procedure-law-2018-a126-p0-root-453` | 126 | corrected | procedure | 侦查人员 | investigation | high | 本条是准用条款，不是含条号的独立行为；动作改为询问证人时适用第一百二十二条，并显式继承该条关于核对、宣读、补充改正、签名、自行书写等七项规则。 |
| 57 | `criminal-procedure-law-2018-a127-p0-root-454` | 127 | corrected | procedure | 侦查人员 | investigation | high | 本条是询问被害人的节内准用规则；动作删除条号，条件为询问被害人，主体依本节为侦查人员，阶段改 investigation。 |
| 58 | `criminal-procedure-law-2018-a128-p0-root-455` | 128 | corrected | duty | 侦查人员 | investigation | high | 主体是侦查人员，不是泛称人员；条件去除主体重复，动作保留勘验检查及对象范围，阶段 investigation 正确。 |
| 59 | `criminal-procedure-law-2018-a128-p0-root-456` | 128 | corrected | permission | 侦查人员 | investigation | high | 主体补为侦查人员；条件保留必要的时候，并继承 root-455 的勘验检查语境。 |
| 60 | `criminal-procedure-law-2018-a129-p0-root-457` | 129 | corrected | duty | 任何单位和个人 | investigation | high | ‘有义务’对应 duty，主体是任何单位和个人，不是个人；动作删除条号并完整表达保护现场和立即通知，阶段由 service 改为 investigation。 |
| 61 | `criminal-procedure-law-2018-a130-p0-root-458` | 130 | corrected | duty | 侦查人员 | investigation | high | 主体是侦查人员，不是泛称人员；条件补执行勘验检查，并继承 root-455 的勘验检查规则。 |
| 62 | `criminal-procedure-law-2018-a131-p0-root-459` | 131 | corrected | power | 公安机关 | investigation | medium | 有权决定解剖是公安机关的法定权力，应标 power 而非 right；通知死者家属到场是伴随义务。单行输入保留复合动作，阶段由 service 改为 investigation；工程上可另拆通知义务。 |
| 63 | `criminal-procedure-law-2018-a132-p0-root-460` | 132 | corrected | permission | 侦查人员 | investigation | high | 主体依本条下文为侦查人员；动作和目的条件正确，但原 inherited_from 自引用 root-460 必须清除。 |
| 64 | `criminal-procedure-law-2018-a132-p0-root-461` | 132 | corrected | permission | 侦查人员 | investigation | high | 主体补为侦查人员；动作补足逗号以区分提取指纹与采集生物样本，目的条件完整，并继承 root-460 的人身检查权限。 |
| 65 | `criminal-procedure-law-2018-a132-p1-root-462` | 132 | corrected | permission | 侦查人员 | investigation | high | 主体是侦查人员，不是泛称人员；条件拆为拒绝检查和认为必要两项，并继承 root-460 的检查权限。 |
| 66 | `criminal-procedure-law-2018-a132-p2-root-463` | 132 | corrected | duty | 侦查人员 | investigation | high | 义务主体是实施检查的侦查人员，女工作人员或医师是执行者；动作补足检查，条件保留妇女身体，并继承 root-460。 |
| 67 | `criminal-procedure-law-2018-a133-p0-root-464` | 133 | corrected | duty | 未标明 | investigation | medium | 条文被动规定制作笔录和参加人、见证人签名，未明示制作主体，保留未标明；动作补标点并完整保留签名义务，条件改为进行勘验检查。单行保留复合义务，工程上可拆分。 |
| 68 | `criminal-procedure-law-2018-a134-p0-root-465` | 134 | corrected | permission | 人民检察院 | investigation | high | 动作删除连接词‘并且’，只保留要求复验复查；条件拆为审查案件时和认为需要复验复查，主体、权限和调查阶段正确。 |
| 69 | `criminal-procedure-law-2018-a134-p0-root-466` | 134 | corrected | permission | 人民检察院 | investigation | high | 本实例只承载派检察人员参加权限；条件完整，并继承 root-465 的复验复查语境。 |
| 70 | `criminal-procedure-law-2018-a135-p0-root-467` | 135 | corrected | permission | 公安机关 | investigation | high | 侦查实验属 investigation，原 stage=general 错配；条件拆为查明案情、必要时候、经负责人批准三项。 |
| 71 | `criminal-procedure-law-2018-a135-p1-root-468` | 135 | corrected | duty | 公安机关 | investigation | medium | 主体承继 root-467 的公安机关；动作补标点并完整保留参加人签名盖章，条件改为进行侦查实验，阶段改 investigation。单行保留复合义务。 |
| 72 | `criminal-procedure-law-2018-a135-p2-root-469` | 135 | corrected | prohibition | 公安机关 | investigation | high | 禁止的是侦查实验中危险、侮辱人格、有伤风化的行为，不是‘侦查实验的情况’；条件改为进行侦查实验，阶段改 investigation，并继承 root-467。 |
| 73 | `criminal-procedure-law-2018-a136-p0-root-470` | 136 | corrected | permission | 侦查人员 | investigation | high | 搜查属 investigation，原 stage=general 错配且 conditions 为空；补入收集犯罪证据、查获犯罪人的目的条件，主体改侦查人员。 |
| 74 | `criminal-procedure-law-2018-a137-p0-root-471` | 137 | corrected | duty | 任何单位和个人 | investigation | high | ‘有义务’对应 duty，主体是任何单位和个人，不是公安机关；动作应完整表达交出证据，条件为检察院或公安提出要求，阶段改 investigation。 |
| 75 | `criminal-procedure-law-2018-a138-p0-root-472` | 138 | corrected | duty | 侦查人员 | investigation | high | 义务主体是侦查人员；条件补进行搜查，并继承 root-470 的搜查权语境，阶段由 general 改为 investigation。 |
| 76 | `criminal-procedure-law-2018-a138-p1-root-473` | 138 | corrected | permission | 侦查人员 | investigation | high | 本句是 root-472 出示搜查证义务的紧急例外；动作明确不另用搜查证，条件拆为执行逮捕拘留时和紧急情况，priority=exception，阶段由 execution 改为 investigation。 |
| 77 | `criminal-procedure-law-2018-a139-p0-root-474` | 139 | corrected | duty | 侦查人员 | investigation | high | 义务主体是侦查人员；动作补足标点以明确在场人选择关系，条件为进行搜查，并继承 root-470，阶段改 investigation。 |
| 78 | `criminal-procedure-law-2018-a139-p1-root-475` | 139 | corrected | duty | 侦查人员 | investigation | high | 义务主体是侦查人员，女工作人员是执行者；动作补足搜查，条件保留妇女身体。原继承 root-474 的在場人规则无关，改为继承 root-470 的搜查权。 |
| 79 | `criminal-procedure-law-2018-a140-p0-root-476` | 140 | corrected | duty | 侦查人员 | investigation | medium | 义务主体是侦查人员；动作补标点并完整保留签名盖章主体，条件为进行搜查，阶段改 investigation。单行保留制作笔录与签名的复合义务。 |
| 80 | `criminal-procedure-law-2018-a140-p0-root-477` | 140 | corrected | duty | 侦查人员 | investigation | high | 义务主体是侦查人员；条件拆为在逃或拒绝签名盖章两种替代情形，继承 root-476 的搜查笔录语境，阶段改 investigation。 |
| 81 | `criminal-procedure-law-2018-a141-p0-root-478` | 141 | corrected | duty | 侦查人员 | investigation | high | 义务主体是侦查人员；条件保留侦查中发现及证明有罪无罪的财物文件范围，阶段由 general 改为 investigation。 |
| 82 | `criminal-procedure-law-2018-a141-p0-root-479` | 141 | corrected | prohibition | 侦查人员 | investigation | high | 义务主体是侦查人员；条件表达与案件无关，动作保留查封扣押，阶段改 investigation，并继承 root-478 的查封扣押义务。 |
| 83 | `criminal-procedure-law-2018-a141-p1-root-480` | 141 | corrected | duty | 侦查人员 | investigation | medium | 同句含‘要妥善保管或者封存’的 duty 与‘不得使用、调换或者损毁’的 prohibition。单行输入以 duty 为主并完整保留禁止内容；条件去除义务内容重复，改继承 root-478，阶段改 investigation。 |
| 84 | `criminal-procedure-law-2018-a142-p0-root-481` | 142 | corrected | duty | 侦查人员 | investigation | high | 义务主体是侦查人员；动作补足程序步骤间的标点，条件改为实施查封扣押，并继承 root-478，阶段由 general 改为 investigation。 |
| 85 | `criminal-procedure-law-2018-a143-p0-root-482` | 143 | corrected | permission | 侦查人员 | investigation | high | 经批准即可通知扣押是侦查人员的权限，不是 other；动作删除条号并完整表达通知邮电机关检交扣押，条件拆为认为需要和经批准，阶段由 service 改为 investigation。 |
| 86 | `criminal-procedure-law-2018-a143-p1-root-483` | 143 | corrected | duty | 侦查人员 | investigation | high | ‘应即通知’是 duty，不是 other；动作只保留立即通知邮电机关，条件为不需要继续扣押，继承 root-482 的扣押语境，阶段改 investigation。 |
| 87 | `criminal-procedure-law-2018-a144-p0-root-484` | 144 | corrected | permission | 人民检察院、公安机关 | investigation | high | 查询冻结属 investigation，原 stage=general 错配；条件去除主体重复，只保留根据侦查犯罪需要。 |
| 88 | `criminal-procedure-law-2018-a144-p0-root-485` | 144 | corrected | duty | 有关单位和个人 | investigation | high | 义务主体是有关单位和个人，不是个人；条件应指向 root-484 的查询冻结措施，而非仅侦查需要，阶段改 investigation。 |
| 89 | `criminal-procedure-law-2018-a144-p1-root-486` | 144 | corrected | prohibition | 人民检察院、公安机关 | investigation | high | 禁止重复冻结的义务主体是查询冻结的检察机关、公安机关，不是个人；条件保留已被冻结，继承 root-484，阶段改 investigation。 |
| 90 | `criminal-procedure-law-2018-a145-p0-root-487` | 145 | corrected | duty | 未标明 | investigation | high | 条文未明示义务主体，保留未标明；动作补足三日内并予以退还，条件保留查明确实与案件无关，time_scope=三日。对象跨越查封扣押与冻结，继承 root-478、root-484，阶段改 investigation。 |
| 91 | `criminal-procedure-law-2018-a146-p0-root-488` | 146 | corrected | duty | 未标明 | investigation | high | 条文未明示指派聘请主体，保留未标明；条件拆为查明案情和需要解决专门性问题，阶段由 general 改为 investigation。 |
| 92 | `criminal-procedure-law-2018-a147-p0-root-489` | 147 | corrected | duty | 鉴定人 | investigation | high | 义务主体是鉴定人，不是未标明；动作补足标点，条件保留鉴定后，阶段由 general 改为 investigation。 |
| 93 | `criminal-procedure-law-2018-a147-p1-root-490` | 147 | corrected | liability | 鉴定人 | investigation | high | 责任主体是鉴定人；consequence 只保留法律后果‘承担法律责任’，不重复全文，条件为故意作虚假鉴定，继承 root-489 的鉴定义务，阶段改 investigation。 |
| 94 | `criminal-procedure-law-2018-a148-p0-root-491` | 148 | corrected | duty | 侦查机关 | investigation | high | 义务主体是条文明示的侦查机关；条件补鉴定意见用作证据，阶段由 pre_decision 改为 investigation。 |
| 95 | `criminal-procedure-law-2018-a148-p0-root-492` | 148 | corrected | permission | 侦查机关 | investigation | high | 权限主体是侦查机关，不是未标明；条件保留申请，继承 root-491 的鉴定意见告知语境，阶段由 pre_decision 改为 investigation。 |
| 96 | `criminal-procedure-law-2018-a149-p0-root-493` | 149 | corrected | effect | 未标明 | investigation | high | 本条规定办案期限计算的法律效果，不是 other 的独立作为；动作删除条号，后果移入 consequence，条件为作精神病鉴定，阶段改 investigation。 |
| 97 | `criminal-procedure-law-2018-a150-p0-root-494` | 150 | corrected | permission | 公安机关 | investigation | high | 原长条件语义基本完整，但混入主体且不便逐项验证；拆为立案后、法定案件范围、侦查需要、严格批准手续四个条件，权限主体和动作保持不变。 |
| 98 | `criminal-procedure-law-2018-a150-p1-root-495` | 150 | corrected | permission | 人民检察院 | investigation | medium | 条件拆为立案后、特定重大犯罪案件、侦查需要、严格批准手续；动作保留采取措施并按规定交有关机关执行的复合内容。单行以 permission 为主，执行交办义务工程上可另拆。 |
| 99 | `criminal-procedure-law-2018-a150-p2-root-496` | 150 | corrected | permission | 公安机关、人民检察院 | investigation | medium | 本款承接本条两款有权采取技术侦查措施的主体，应为公安机关和人民检察院，不是仅人民检察院；条件拆为追捕对象和经过批准，并继承 root-494、root-495。 |
| 100 | `criminal-procedure-law-2018-a151-p0-root-497` | 151 | corrected | duty | 批准机关 | investigation | medium | 义务主体是作出批准决定的批准机关，条文未逐名，故以批准机关表示；条件为作出批准决定，动作保留根据侦查需要确定种类和对象，阶段由 general 改为 investigation，并继承 root-494 至 root-496 的技术侦查权限。 |

## 八、校验

- JSONL 共100行，`norm_id` 100/100唯一且与输入切片顺序一致；每条均含 `norm_id`、`verdict`、`corrected_template`、`corrected_applicability`、`corrected_quote`、`corrected_inherited_from`、`confidence`、`evidence`、`official_url`。
- 98个 corrected 的 template 与 applicability 均完整；2个 rejected 的修正对象为 null。所有非空继承目标均存在，且无自引用。
- 98个 `corrected_template.id` 均唯一；conditions/exceptions 的 scope 指向实际来源实例；所有引文、region、table 均保持原值。
- 判定统计：confirmed_correct=0，corrected=98，rejected=2，needs_legal_review=0。
- 完整机器可读结果见 [norm-c144.jsonl](<reviews/round2/norm-review/results/norm-c144.jsonl>)。
