# norm-c145 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c145.jsonl` 全部 **100** 个规范实例，覆盖《中华人民共和国刑事诉讼法》2018年版本**第151—178条**。切片名 c145 是批次号，不是起始条号。
- 原文依据：`data/normalized/criminal-procedure-law-2018.json`。100/100 `quote` 均为对应条文的逐字连续子串，且与 inventory span、`quote_sha256` 一致；本轮 `corrected_quote` 全部为 null。
- 库存依据：`data/semantic/inventory_v2.json` 当前 `schema_version=3`、文档数107、规范总数 **26,878**。100/100 `norm_id` 唯一匹配；compact 切片的 template、applicability、span、inherited_from、table 与 inventory 一致。
- 专家材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象/被定义术语不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、枚举条件不得错误串联”的复核口径。
- 碎片核对：当前刑事诉讼法2018版本的 `skipped_fragments=[]`；本片100条均为 `region=main`、`table={}`，不涉及 skipped-fragments 报告所述附件/表格恢复。
- 官方法源：国家法律法规数据库 <https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d1b81b01351>（URL 与 retrieved_at 均取自 normalized 元数据）。
- 本轮只写本报告及 `reviews/round2/norm-review/results/norm-c145.jsonl`，未修改 inventory、黄金集、normalized、源码或 Lean 文件。

## 二、复核口径

1. **模态**：职权/权限用 `power` 或 `permission`；应当/必须用 `duty`；不得/不能/上限用 `prohibition`；管辖、准用、期间计算用 `procedure`；纯枚举条件保留 `other`。
2. **主体**：明确义务人、权限人或复合主体；条件中的机关、案件类型、法规文本不得替代主体。正文未明示且无法确定时保留“未标明”，不猜造机关。
3. **动作**：`action_key` 去除条号、项号、连接词残片和条件碎片，保留可验证行为及对象；`action_text` 保留原引文以维持上下文。
4. **阶段**：技术侦查、侦查羁押、侦查终结用 `investigation`；审查、审查起诉用 `review`；逮捕/起诉/不起诉决定用 `decision`；告知、通知、送达用 `service`；不起诉后的检察意见移送用 `execution`。
5. **条件与例外**：只保留真实触发条件，拆开并列要件；枚举项直接继承主干，不在枚举项之间串联；但书完整进入 exceptions 或设为 `priority=exception`。
6. **时间**：期间、期限写入 `time_scope`；量刑门槛（十年、一年）与程序期间分开记录；‘及时’‘立即’不虚构成数字期间。
7. **继承**：清除自引用、跨句误继承和错误串联；延长、例外、枚举、转致规则继承实际依据。
8. **quote/table**：100/100 引文准确；全部 `table={}` 且正确，无表格元数据修正。

## 三、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 5 |
| corrected | 91 |
| rejected | 4 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 83 |
| medium | 17 |
| low | 0 |

| 修正后模态 | 数量 |
|---|---:|
| duty | 50 |
| other | 7 |
| permission | 21 |
| procedure | 11 |
| prohibition | 7 |

| 修正后阶段 | 数量 |
|---|---:|
| decision | 23 |
| execution | 1 |
| investigation | 37 |
| review | 32 |
| service | 3 |

| 字段 | 修正实例数 |
|---|---:|
| modality | 15 |
| actor_role | 40 |
| action_key | 69 |
| stage | 65 |
| conditions | 79 |
| exceptions | 3 |
| time_scope | 5 |
| priority | 1 |
| inherited_from | 57 |
| consequence | 2 |
| quote | 0 |
| table | 0 |

字段修正数仅统计 corrected 实例，同一实例可涉及多个字段。rejected 实例不填修正模板。

## 四、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 拒绝条件误触发 | `a155-p0-root-514` | ‘应当逮捕……如果在逃’是 root-515 的权限条件，不是独立 duty；同 span 由 root-515 承载。 |
| 拒绝动作内误拆 | `a155-p1-root-518` | ‘有权决定的上级机关发布’是 root-517 报请义务的一部分，不是独立 right。 |
| 拒绝否定条件误触发 | `a163-p0-root-537` | ‘不应对……追究刑事责任’是 root-538 撤销义务的触发条件，不是独立 prohibition，且自引用。 |
| 拒绝条件残片 | `a166-p0-root-543` | ‘在发现’/‘拘留的时候’无规范行为；同 span root-544 完整承载立即释放、发证明义务。 |
| 同句分例 | `a151-p0-root-500/501` | 延长有效期的 permission 与每次不超过三个月的 prohibition 分例；删除 root-500 自引用。 |
| 同句分例 | `a153-p0-root-508/509` | 诱使犯罪与采用危险方法两项禁止分例，均作为 root-507 的 exception。 |
| 同句分例 | `a160-p1-root-529/530` | 身份调查、期间计算义务与不得停止侦查取证禁止分例；root-529 删除自引用。 |
| 同句分例 | `a170-p0-root-552/553` | 退回监察机关补充调查义务与必要时自行补充侦查权限分例。 |
| 同句分例 | `a172-p0-root-564/565`、`root-566/567` | 决定期限义务与延长权限分例，期间字段分别归属。 |
| 同句分例 | `a175-p1-root-584/585` | 退回公安补充侦查与自行补充侦查两项权限分例。 |
| 复合规范保留 | `a160-p1-root-529`、`a162-p0-root-534`、`a170-p1-root-554`、`a176-p0-root-590` | 一条输入一行下保留复合义务；root-554 将‘留置措施自动解除’移入 consequence，建议 schema 后续支持子动作。 |
| 枚举直接继承 | `a158` 四项、`a171` 五项、`a173` 四项、`a174` 三项 | 枚举项直接继承各条主干，不在枚举项之间串联。 |

## 五、主要修复清单

1. **模态**：将‘应当逮捕’条件、‘不应当’否定条件、‘以二次为限’上限、纯期间计算和列举项从错误 duty/right/other/liability 中纠正。
2. **主体**：第152—153条将‘个人’改为侦查人员/有关人员，将配合义务主体改为有关单位和个人；第155、156、158、159、160、163条补侦查机关；第157条补最高人民检察院；第165条补人民检察院与公安机关复合主体；第178条补人民检察院。
3. **动作**：清除条号、项号、‘也/但/必要时/下列’残片；补足‘延长有效期’‘发布通缉令’‘查明’‘听取对……的意见’‘超过二次补充侦查’等行为对象。
4. **条件**：第151、156、159、160、163、172、173、174条补全真实触发条件；删除‘下列’占位、整句重复和跨项错抄；第539、555、559—563、572—575、596条将继承条件的 scope 指向实际来源。
5. **例外与继承**：第153条但书设 `priority=exception`；第160条但书由 root-530 独立承载；第174条例外链直接指向 root-578；清除 root-500、root-529、root-537 自引用。
6. **阶段**：技术侦查与侦查终结由 general/service/pre_decision 改为 investigation；审查起诉由 general/decision 改为 review；公开宣布、送达、通知改为 service。

## 六、已确认正确清单

| 实例 | 理由 |
|---|---|
| `criminal-procedure-law-2018-a154-p0-root-511` | 本节收集材料在刑事诉讼中可作为证据使用，permission、未标明主体（法律效果）、conditions、stage=review、quote 均正确。 |
| `criminal-procedure-law-2018-a167-p0-root-545` | 十四日以内作出逮捕决定的义务主体、条件、动作、stage=decision、time_scope=十四日及空继承均与原文一致。 |
| `criminal-procedure-law-2018-a168-p0-root-549` | 侦查终结案件应作出提起公诉、不起诉或者撤销案件的决定，duty、主体、动作、条件、stage=decision 均正确。 |
| `criminal-procedure-law-2018-a175-p3-root-589` | 二次补充侦查后仍证据不足、不符合起诉条件时应作出不起诉决定，duty、主体、动作、条件、stage=decision 均正确。 |
| `criminal-procedure-law-2018-a177-p2-root-594` | 决定不起诉案件应同时解除查封、扣押、冻结，duty、主体、动作、条件、stage=decision 均正确。 |

## 七、需工程/建模确认（无 needs_legal_review）

- 第160条 root-529 同时包含身份调查义务和期间计算，root-530 独立承载但书禁止；建议后续 schema 支持复合动作拆分。
- 第170条 root-554 将‘留置措施自动解除’放入 consequence；若 schema 支持法律效果节点，可再独立成例。
- 第171、173条枚举项按继承主干的 duty 保留；若工程要求 chapeau + sub-items 结构，可改为子项元数据。
- 第174条 root-578 的‘不需要签署’暂用 procedure + priority=exception；如增加 exemption 模态，应改用专门模态。
- 第175条 root-587 的‘以二次为限’暂按 prohibition 表达；如增加数量上限节点，可改为 count_limit。
- 部分侦查机关、使用证据机关主体由上下文补全，confidence=medium；正文义务和条件本身无争议。

## 八、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见 `reviews/round2/norm-review/results/norm-c145.jsonl`。

| # | norm_id | 条/款/项 | verdict | modality | actor_role | action_key | inherited_from 数 | confidence | 核心修复 |
|---:|---|---|---|---|---|---|---:|---|---|
| 1 | `criminal-procedure-law-2018-a151-p0-root-498` | 第151条/p0 | corrected | procedure | 未标明 | 批准决定自签发之日起三个月以内有效 | 0 | high | 批准决定有效期是技术侦查措施的法律效果，不是侦查决定内容义务；stage 应由 general 改为 investigation；删除与 root-497 的误继承，time_scope=三个月保留。 |
| 2 | `criminal-procedure-law-2018-a151-p0-root-499` | 第151条/p0 | corrected | duty | 未标明 | 及时解除技术侦查措施 | 0 | high | 义务主体未明示，保留未标明；动作补足‘技术侦查措施’，阶段改为 investigation；解除义务不继承有效期规则。 |
| 3 | `criminal-procedure-law-2018-a151-p0-root-500` | 第151条/p0 | corrected | permission | 未标明 | 延长有效期 | 1 | high | 延长权限条件应拆为复杂疑难、期限届满仍有必要、经过批准；动作补‘有效期’，删除自引用并仅继承基础有效期 root-498。 |
| 4 | `criminal-procedure-law-2018-a151-p0-root-501` | 第151条/p0 | corrected | prohibition | 未标明 | 每次延长有效期超过三个月 | 1 | high | 每次延长上限为独立禁止规范，动作补足‘每次延长有效期’；条件同 root-500，继承 root-500，删除自引用及跨 root-499 的误继承。 |
| 5 | `criminal-procedure-law-2018-a152-p0-root-502` | 第152条/p0 | corrected | duty | 采取技术侦查措施的机关 | 严格按照批准的措施种类、适用对象和期限执行 | 0 | medium | 义务主体是采取技术侦查措施的机关；严格执行批准的种类、对象和期限属于技术侦查执行，stage 应为 investigation。 |
| 6 | `criminal-procedure-law-2018-a152-p1-root-503` | 第152条/p1 | corrected | duty | 侦查人员 | 对采取技术侦查措施过程中知悉的国家秘密、商业秘密和个人隐私保密 | 0 | high | 保密义务主体是侦查人员，不是个人；动作补足保密对象，去除主体、对象重复条件。 |
| 7 | `criminal-procedure-law-2018-a152-p1-root-504` | 第152条/p1 | corrected | duty | 侦查人员 | 及时销毁与案件无关的材料 | 0 | high | 销毁义务主体承接侦查人员；动作补足销毁对象，conditions 仅保留‘获取材料与案件无关’。 |
| 8 | `criminal-procedure-law-2018-a152-p2-root-505` | 第152条/p2 | corrected | prohibition | 侦查人员 | 将采取技术侦查措施获取的材料用于其他用途 | 0 | high | 禁止主体是侦查人员，不是个人；禁止行为是用于其他用途，允许用途应作为限定条件，不混入 action_key。 |
| 9 | `criminal-procedure-law-2018-a152-p3-root-506` | 第152条/p3 | corrected | duty | 有关单位和个人 | 配合公安机关依法采取技术侦查措施并对有关情况予以保密 | 0 | high | 配合和保密义务主体是有关单位和个人，公安机关是条件中的措施采取者；stage 应为 investigation。 |
| 10 | `criminal-procedure-law-2018-a153-p0-root-507` | 第153条/p0 | corrected | permission | 有关人员 | 隐匿身份实施侦查 | 0 | high | 可以由有关人员隐匿身份实施侦查，实施主体是有关人员；公安机关负责人是决定条件；补‘为了查明案情’、‘在必要的时候’，stage 应为 investigation。 |
| 11 | `criminal-procedure-law-2018-a153-p0-root-508` | 第153条/p0 | corrected | prohibition | 有关人员 | 诱使他人犯罪 | 1 | high | 但书是隐匿身份侦查的禁止性限制，主体为有关人员；priority=exception，不把整句禁止重复写 exceptions；继承 root-507。 |
| 12 | `criminal-procedure-law-2018-a153-p0-root-509` | 第153条/p0 | corrected | prohibition | 有关人员 | 采用可能危害公共安全或者发生重大人身危险的方法 | 1 | high | 但书禁止采用危险方法，主体为有关人员；priority=exception，不把整句禁止重复写 exceptions；继承 root-507。 |
| 13 | `criminal-procedure-law-2018-a153-p1-root-510` | 第153条/p1 | corrected | permission | 公安机关 | 依照规定实施控制下交付 | 0 | high | 控制下交付属于侦查措施，stage=service 错误；条件拆分为案件类型和侦查需要。 |
| 14 | `criminal-procedure-law-2018-a154-p0-root-511` | 第154条/p0 | confirmed_correct | permission | 未标明 | 作为证据使用 | 0 | high | 本节收集材料在刑事诉讼中可作为证据使用，permission、未标明主体（法律效果）、conditions、stage=review、quote 均正确。 |
| 15 | `criminal-procedure-law-2018-a154-p0-root-512` | 第154条/p0 | corrected | duty | 使用该证据的机关 | 采取不暴露有关人员身份、技术方法等保护措施 | 1 | medium | 保护措施义务主体是使用该证据的机关；动作补足保护措施，两项风险条件以‘或者’保持择一关系，继承证据使用 root-511。 |
| 16 | `criminal-procedure-law-2018-a154-p0-root-513` | 第154条/p0 | corrected | permission | 审判人员 | 在庭外对证据进行核实 | 1 | high | 庭外核实权限主体为审判人员；除风险条件外还必须具备‘必要的时候’，stage=review，继承保护措施 root-512。 |
| 17 | `criminal-procedure-law-2018-a155-p0-root-514` | 第155条/p0 | rejected | — | — | — | 0 | high | ‘应当逮捕的犯罪嫌疑人如果在逃’是 root-515 的适用条件，不是独立 duty；action_key 为条件加主体残片，且与 root-515 同 span 重复。 |
| 18 | `criminal-procedure-law-2018-a155-p0-root-515` | 第155条/p0 | corrected | permission | 公安机关 | 发布通缉令，采取有效措施追捕归案 | 0 | high | 发布通缉令和追捕是公安机关权限，条件为‘应当逮捕的犯罪嫌疑人如果在逃’，stage 应为 investigation；不继承被拒 root-514。 |
| 19 | `criminal-procedure-law-2018-a155-p1-root-516` | 第155条/p1 | corrected | permission | 各级公安机关 | 直接发布通缉令 | 1 | high | 在自己辖内直接发布通缉令是权限，stage 应为 investigation，继承通缉权限 root-515。 |
| 20 | `criminal-procedure-law-2018-a155-p1-root-517` | 第155条/p1 | corrected | duty | 各级公安机关 | 报请有权决定的上级机关发布通缉令 | 1 | high | 超出辖应报请上级发布是义务，动作补‘发布通缉令’，stage 应为 investigation，继承 root-516。 |
| 21 | `criminal-procedure-law-2018-a155-p1-root-518` | 第155条/p1 | rejected | — | — | — | 0 | high | ‘有权决定的上级机关发布’是 root-517 动作的一部分，不是独立 right；同 span 重复，action_key 为残片。 |
| 22 | `criminal-procedure-law-2018-a156-p0-root-519` | 第156条/p0 | corrected | prohibition | 侦查机关 | 将逮捕后的侦查羁押期限超过二个月 | 0 | medium | 二个月是逮捕后侦查羁押期限上限，禁止主体为侦查机关；stage 应为 investigation。 |
| 23 | `criminal-procedure-law-2018-a156-p0-root-520` | 第156条/p0 | corrected | permission | 侦查机关 | 延长侦查羁押期限一个月 | 1 | medium | 延长一个月是侦查机关经上一级检察院批准的权限；条件拆为案情复杂、期限届满不能终结、批准，stage 应为 investigation，继承 root-519。 |
| 24 | `criminal-procedure-law-2018-a157-p0-root-521` | 第157条/p0 | corrected | procedure | 最高人民检察院 | 报请全国人民代表大会常务委员会批准延期审理 | 0 | high | 由最高人民检察院报请全国人大常委会批准延期审理是特殊程序，actor 应具体为最高人民检察院，动作是报请批准，stage=review；条件拆为三项。 |
| 25 | `criminal-procedure-law-2018-a158-p0-root-522` | 第158条/p0 | corrected | permission | 侦查机关 | 延长侦查羁押期限二个月 | 1 | medium | 延长二个月权限由侦查机关行使、省级检察院批准或决定；条件不能仅为‘下列’，stage 应为 investigation，继承 root-519。 |
| 26 | `criminal-procedure-law-2018-a158-p1-一-523` | 第158条/p1/一 | corrected | other | 未标明 | 交通十分不便的边远地区的重大复杂案件 | 1 | high | 第一项是 root-522 的案件范围条件，不是人民检察院行为；去项号，actor=未标明，stage=investigation，直接继承 root-522。 |
| 27 | `criminal-procedure-law-2018-a158-p2-二-524` | 第158条/p2/二 | corrected | other | 未标明 | 重大的犯罪集团案件 | 1 | high | 第二项是 root-522 的案件范围条件；去项号，actor=未标明，stage=investigation，直接继承 root-522。 |
| 28 | `criminal-procedure-law-2018-a158-p3-三-525` | 第158条/p3/三 | corrected | other | 未标明 | 流窜作案的重大复杂案件 | 1 | high | 第三项是 root-522 的案件范围条件；去项号，actor=未标明，stage=investigation，直接继承 root-522。 |
| 29 | `criminal-procedure-law-2018-a158-p4-四-526` | 第158条/p4/四 | corrected | other | 未标明 | 犯罪涉及面广，取证困难的重大复杂案件 | 1 | high | 第四项是 root-522 的案件范围条件；去项号，actor=未标明，stage=investigation，直接继承 root-522。 |
| 30 | `criminal-procedure-law-2018-a159-p0-root-527` | 第159条/p0 | corrected | permission | 侦查机关 | 再延长侦查羁押期限二个月 | 1 | medium | 再延长二个月条件包含十年以上、第158条延长期限届满、仍不能终结、省级检察院批准或决定；十年是量刑门槛，应留在 conditions，time_scope 只保留二个月；stage=investigation，继承 root-522。 |
| 31 | `criminal-procedure-law-2018-a160-p0-root-528` | 第160条/p0 | corrected | procedure | 侦查机关 | 自发现之日起依照本法第一百五十六条的规定重新计算侦查羁押期限 | 1 | medium | 另有重要罪行触发重新计算，是期间计算程序；actor=侦查机关，action 去条号并保留‘自发现之日起’，stage=investigation，继承 root-519。 |
| 32 | `criminal-procedure-law-2018-a160-p1-root-529` | 第160条/p1 | corrected | duty | 侦查机关 | 调查犯罪嫌疑人身份并自查明身份之日起计算侦查羁押期限 | 0 | medium | 身份不明时调查身份和计算期限是复合义务，但书限制由 root-530 独立承载；本行保留例外文本和 priority=exception，删除自引用，stage=investigation。 |
| 33 | `criminal-procedure-law-2018-a160-p1-root-530` | 第160条/p1 | corrected | prohibition | 侦查机关 | 停止对其犯罪行为的侦查取证 | 1 | medium | 不得停止侦查取证是但书禁止，主体为侦查机关，priority=exception，继承 root-529。 |
| 34 | `criminal-procedure-law-2018-a160-p1-root-531` | 第160条/p1 | corrected | permission | 人民检察院、人民法院 | 按其自报的姓名起诉、审判 | 1 | medium | 身份确实无法查明时按自报姓名起诉、审判是权限，主体为人民检察院、人民法院，条件为三项，stage=review，继承 root-529。 |
| 35 | `criminal-procedure-law-2018-a161-p0-root-532` | 第161条/p0 | corrected | duty | 侦查机关 | 听取辩护律师的意见，并记录在案 | 0 | high | 侦查终结前听取律师意见并记录是侦查义务，stage 应为 investigation；conditions 去掉主体重复，保留时间和请求条件。 |
| 36 | `criminal-procedure-law-2018-a161-p0-root-533` | 第161条/p0 | corrected | duty | 侦查机关 | 将辩护律师提出的书面意见附卷 | 1 | high | 书面意见附卷是侦查义务，stage 应为 investigation，继承 root-532。 |
| 37 | `criminal-procedure-law-2018-a162-p0-root-534` | 第162条/p0 | corrected | duty | 公安机关 | 做到犯罪事实清楚，证据确实、充分，并且写出起诉意见书，连同案卷材料、证据一并移送同级人民检察院审查决定 | 0 | high | 侦查终结案件的事实证据要求和移送是公安机关义务，stage 应为 investigation。 |
| 38 | `criminal-procedure-law-2018-a162-p0-root-535` | 第162条/p0 | corrected | duty | 公安机关 | 将案件移送情况告知犯罪嫌疑人及其辩护律师 | 1 | high | 移送情况告知是同步程序义务，不是 other；conditions 改为移送时，stage=service，继承 root-534。 |
| 39 | `criminal-procedure-law-2018-a162-p1-root-536` | 第162条/p1 | corrected | duty | 公安机关 | 记录在案，随案移送，并在起诉意见书中写明自愿认罪情况 | 1 | high | 自愿认罪记录、移送和写明是侦查阶段义务，stage 应为 investigation，继承 root-534。 |
| 40 | `criminal-procedure-law-2018-a163-p0-root-537` | 第163条/p0 | rejected | — | — | — | 0 | high | ‘不应对犯罪嫌疑人追究刑事责任’是撤销案件义务的触发条件，不是独立 prohibition；action 为残片且自引用，同 span 由 root-538 完整承载。 |
| 41 | `criminal-procedure-law-2018-a163-p0-root-538` | 第163条/p0 | corrected | duty | 侦查机关 | 撤销案件 | 0 | medium | 撤销案件是侦查机关义务，条件补‘在侦查过程中’和‘发现不应对追究刑事责任’，stage=investigation，清除自引用。 |
| 42 | `criminal-procedure-law-2018-a163-p0-root-539` | 第163条/p0 | corrected | duty | 侦查机关 | 立即释放犯罪嫌疑人，发给释放证明，并且通知原批准逮捕的人民检察院 | 1 | medium | 已逮捕者应立即释放、发证明、通知原批捕检察院；条件包括前句发现不应追究（scope 指向 root-538）和已被逮捕，stage=investigation，继承 root-538。 |
| 43 | `criminal-procedure-law-2018-a164-p0-root-540` | 第164条/p0 | corrected | procedure | 人民检察院 | 对直接受理的案件的侦查适用本章规定 | 0 | high | 本章准用条款，动作去条号，仅保留‘对直接受理的案件的侦查适用本章规定’，conditions 清空，stage=investigation。 |
| 44 | `criminal-procedure-law-2018-a165-p0-root-541` | 第165条/p0 | corrected | procedure | 人民检察院、公安机关 | 对符合逮捕、拘留条件的犯罪嫌疑人由人民检察院作出决定，由公安机关执行 | 1 | high | 逮捕、拘留由人民检察院决定、公安机关执行，复合主体和动作应完整；条件拆为直接受理、法定情形、需要，stage=decision，继承 root-540。 |
| 45 | `criminal-procedure-law-2018-a166-p0-root-542` | 第166条/p0 | corrected | duty | 人民检察院 | 在拘留后的二十四小时以内进行讯问 | 1 | high | 二十四小时内讯问是人民检察院义务，stage 应为 investigation，继承本章准用 root-540。 |
| 46 | `criminal-procedure-law-2018-a166-p0-root-543` | 第166条/p0 | rejected | — | — | — | 0 | high | ‘在发现’只是条件残片，action‘拘留的时候’无规范行为；同 span root-544 完整承载立即释放、发给释放证明义务。 |
| 47 | `criminal-procedure-law-2018-a166-p0-root-544` | 第166条/p0 | corrected | duty | 人民检察院 | 立即释放被拘留的人，发给释放证明 | 1 | high | 不应拘留时立即释放、发证明，条件补完整，stage 应为 investigation，继承 root-542。 |
| 48 | `criminal-procedure-law-2018-a167-p0-root-545` | 第167条/p0 | confirmed_correct | duty | 人民检察院 | 在十四日以内作出决定 | 0 | high | 十四日以内作出逮捕决定的义务主体、条件、动作、stage=decision、time_scope=十四日及空继承均与原文一致。 |
| 49 | `criminal-procedure-law-2018-a167-p0-root-546` | 第167条/p0 | corrected | permission | 人民检察院 | 将决定逮捕的时间延长一日至三日 | 1 | high | 特殊情况可延长决定逮捕时间一至三日，条件保留特殊情况和决定逮捕时间，stage=decision，继承 root-545。 |
| 50 | `criminal-procedure-law-2018-a167-p0-root-547` | 第167条/p0 | corrected | duty | 人民检察院 | 立即释放被拘留的人 | 1 | high | 不需要逮捕时应立即释放，主体为人民检察院，stage=decision，继承 root-545；动作补足对象。 |
| 51 | `criminal-procedure-law-2018-a167-p0-root-548` | 第167条/p0 | corrected | duty | 人民检察院 | 依法对需要继续侦查且符合条件的犯罪嫌疑人取保候审或者监视居住 | 1 | high | 继续侦查且符合取保候审、监视居住条件时依法采取强制措施是义务，不是 other；动作补对象，stage=decision，继承 root-547。 |
| 52 | `criminal-procedure-law-2018-a168-p0-root-549` | 第168条/p0 | confirmed_correct | duty | 人民检察院 | 作出提起公诉、不起诉或者撤销案件的决定 | 0 | high | 侦查终结案件应作出提起公诉、不起诉或者撤销案件的决定，duty、主体、动作、条件、stage=decision 均正确。 |
| 53 | `criminal-procedure-law-2018-a169-p0-root-550` | 第169条/p0 | corrected | procedure | 人民检察院 | 审查决定需要提起公诉的案件 | 0 | high | 公诉案件由人民检察院审查决定是程序配置，动作去条号，条件为‘需要提起公诉’，stage=review。 |
| 54 | `criminal-procedure-law-2018-a170-p0-root-551` | 第170条/p0 | corrected | procedure | 人民检察院 | 依照本法和监察法的有关规定进行审查 | 0 | high | 监察机关移送起诉案件依两法审查是审查程序，动作去条号，条件仅保留案件来源，stage=review。 |
| 55 | `criminal-procedure-law-2018-a170-p0-root-552` | 第170条/p0 | corrected | duty | 人民检察院 | 退回监察机关补充调查 | 1 | high | 需补充核实应退回监察机关补充调查，动作去除‘必要时’残片，stage=review，继承 root-551。 |
| 56 | `criminal-procedure-law-2018-a170-p0-root-553` | 第170条/p0 | corrected | permission | 人民检察院 | 自行补充侦查 | 1 | high | 必要时自行补充侦查是权限，条件补‘必要时’，stage=review，继承 root-552。 |
| 57 | `criminal-procedure-law-2018-a170-p1-root-554` | 第170条/p1 | corrected | duty | 人民检察院 | 对犯罪嫌疑人先行拘留 | 1 | medium | 先行拘留义务与留置自动解除法律效果应区分；consequence 放‘留置措施自动解除’，条件拆移送与已留置，stage=investigation，继承 root-551。 |
| 58 | `criminal-procedure-law-2018-a170-p1-root-555` | 第170条/p1 | corrected | duty | 人民检察院 | 在拘留后的十日以内作出是否逮捕、取保候审或者监视居住的决定 | 1 | high | 拘留后十日内作出是否逮捕、取保候审或者监视居住的决定，条件承接 root-554，stage=decision，继承 root-554。 |
| 59 | `criminal-procedure-law-2018-a170-p1-root-556` | 第170条/p1 | corrected | permission | 人民检察院 | 将决定的时间延长一日至四日 | 1 | high | 特殊情况可延长决定时间一至四日，条件补决定对象，stage=decision，继承 root-555。 |
| 60 | `criminal-procedure-law-2018-a170-p1-root-557` | 第170条/p1 | corrected | procedure | 人民检察院 | 不将决定采取强制措施的期间计入审查起诉期限 | 1 | high | 强制措施期间不计入审查起诉期限是期间计算程序，动作去主体重复，stage=review，继承 root-551。 |
| 61 | `criminal-procedure-law-2018-a171-p0-root-558` | 第171条/p0 | corrected | duty | 人民检察院 | 查明下列事项 | 0 | high | 审查案件必须查明下列事项，动作补‘下列事项’避免孤立‘查明’，stage=review。 |
| 62 | `criminal-procedure-law-2018-a171-p1-一-559` | 第171条/p1/一 | corrected | duty | 人民检察院 | 查明犯罪事实、情节是否清楚，证据是否确实、充分，犯罪性质和罪名的认定是否正确 | 1 | high | 第一项是必须查明的内容，不是 other 条件片段；改为人民检察院 duty，条件为审查案件，继承 root-558。 |
| 63 | `criminal-procedure-law-2018-a171-p2-二-560` | 第171条/p2/二 | corrected | duty | 人民检察院 | 查明有无遗漏罪行和其他应当追究刑事责任的人 | 1 | high | 第二项是必须查明的内容；动作补‘查明’，conditions 删除错抄的第一项，继承 root-558。 |
| 64 | `criminal-procedure-law-2018-a171-p3-三-561` | 第171条/p3/三 | corrected | duty | 人民检察院 | 查明是否属于不应追究刑事责任的 | 1 | high | 第三项是审查义务内容，不是 liability；清除重复 consequence，动作补‘查明’，继承 root-558。 |
| 65 | `criminal-procedure-law-2018-a171-p4-四-562` | 第171条/p4/四 | corrected | duty | 人民检察院 | 查明有无附带民事诉讼 | 1 | high | 第四项是必须查明的内容；conditions 删除错抄的第三项，动作补‘查明’，继承 root-558。 |
| 66 | `criminal-procedure-law-2018-a171-p5-五-563` | 第171条/p5/五 | corrected | duty | 人民检察院 | 查明侦查活动是否合法 | 1 | high | 第五项是必须查明的内容；conditions 删除错抄的第三项，动作补‘查明’，继承 root-558。 |
| 67 | `criminal-procedure-law-2018-a172-p0-root-564` | 第172条/p0 | corrected | duty | 人民检察院 | 在一个月以内作出决定 | 0 | high | 一个月决定义务的动作应去除‘重大、复杂的案件’；time_scope 只保留一个月，延长期由 root-565 承载，stage=decision。 |
| 68 | `criminal-procedure-law-2018-a172-p0-root-565` | 第172条/p0 | corrected | permission | 人民检察院 | 延长十五日 | 1 | high | 重大、复杂案件可延长十五日，条件补‘重大、复杂的案件’，time_scope 只保留十五日，继承 root-564。 |
| 69 | `criminal-procedure-law-2018-a172-p0-root-566` | 第172条/p0 | corrected | duty | 人民检察院 | 在十日以内作出决定 | 0 | high | 速裁程序十日决定义务的动作应去除‘超过一年’条件；time_scope 只保留十日，stage=decision。 |
| 70 | `criminal-procedure-law-2018-a172-p0-root-567` | 第172条/p0 | corrected | permission | 人民检察院 | 延长至十五日 | 1 | high | 可能判有期徒刑超过一年可延至十五日，条件补该门槛，time_scope 只保留十五日，继承 root-566。 |
| 71 | `criminal-procedure-law-2018-a172-p1-root-568` | 第172条/p1 | corrected | procedure | 人民检察院 | 从改变后的人民检察院收到案件之日起计算审查起诉期限 | 0 | high | 改变管辖后从新检察院收案日起算是期间计算程序，modality=procedure，stage=review，conditions 不重复整句。 |
| 72 | `criminal-procedure-law-2018-a173-p0-root-569` | 第173条/p0 | corrected | duty | 人民检察院 | 讯问犯罪嫌疑人，听取辩护人或者值班律师、被害人及其诉讼代理人的意见，并记录在案 | 0 | high | 审查案件时讯问、听取意见并记录是义务，conditions 补‘人民检察院审查案件’，stage=review。 |
| 73 | `criminal-procedure-law-2018-a173-p0-root-570` | 第173条/p0 | corrected | duty | 人民检察院 | 将提出的书面意见附卷 | 1 | high | 书面意见附卷是审查义务，stage=review，继承 root-569 并清除跨条误继承。 |
| 74 | `criminal-procedure-law-2018-a173-p1-root-571` | 第173条/p1 | corrected | duty | 人民检察院 | 告知其享有的诉讼权利和认罪认罚的法律规定，听取犯罪嫌疑人、辩护人或者值班律师、被害人及其诉讼代理人对下列事项的意见，并记录在案 | 0 | high | 认罪认罚告知、听取意见并记录是义务，conditions 补‘犯罪嫌疑人认罪认罚’，不以‘下列’占位，stage=review。 |
| 75 | `criminal-procedure-law-2018-a173-p2-一-572` | 第173条/p2/一 | corrected | duty | 人民检察院 | 听取对涉嫌的犯罪事实、罪名及适用的法律规定的意见 | 1 | high | 第一项是听取意见义务的内容，不是‘法律’行为；actor=人民检察院，stage=review，继承 root-571。 |
| 76 | `criminal-procedure-law-2018-a173-p3-二-573` | 第173条/p3/二 | corrected | duty | 人民检察院 | 听取对从轻、减轻或者免除处罚等从宽处罚建议的意见 | 1 | high | 第二项是听取意见义务的内容，actor=人民检察院，动作补‘听取对……的意见’，stage=review，继承 root-571。 |
| 77 | `criminal-procedure-law-2018-a173-p4-三-574` | 第173条/p4/三 | corrected | duty | 人民检察院 | 听取对认罪认罚后案件审理适用的程序的意见 | 1 | high | 第三项是听取意见义务的内容，actor=人民检察院，动作补‘听取对……的意见’，stage=review，继承 root-571。 |
| 78 | `criminal-procedure-law-2018-a173-p5-四-575` | 第173条/p5/四 | corrected | duty | 人民检察院 | 听取对其他需要听取意见的事项的意见 | 1 | high | 第四项是听取意见义务的内容，actor=人民检察院，动作补‘听取对……的意见’，stage=review，继承 root-571。 |
| 79 | `criminal-procedure-law-2018-a173-p6-root-576` | 第173条/p6 | corrected | duty | 人民检察院 | 提前为值班律师了解案件有关情况提供必要的便利 | 2 | high | 为值班律师提供便利是义务，conditions 保留依照前两款听取意见，stage=review，继承 root-569、root-571。 |
| 80 | `criminal-procedure-law-2018-a174-p0-root-577` | 第174条/p0 | corrected | duty | 犯罪嫌疑人 | 在辩护人或者值班律师在场的情况下签署认罪认罚具结书 | 0 | high | 签署具结书义务主体是犯罪嫌疑人，conditions 为自愿认罪和同意量刑建议、程序适用，stage=decision。 |
| 81 | `criminal-procedure-law-2018-a174-p1-root-578` | 第174条/p1 | corrected | procedure | 犯罪嫌疑人 | 不需要签署认罪认罚具结书 | 1 | medium | 不需签署是 root-577 的例外规则，modality=procedure，priority=exception，conditions 为认罪认罚和本条所列例外情形，stage=decision，继承 root-577。 |
| 82 | `criminal-procedure-law-2018-a174-p2-一-579` | 第174条/p2/一 | corrected | other | 未标明 | 犯罪嫌疑人是盲、聋、哑人，或者是尚未完全丧失辨认或者控制自己行为能力的精神病人 | 1 | high | 第一项是 root-578 的例外条件节点，不是独立义务；去项号，stage=decision，直接继承 root-578。 |
| 83 | `criminal-procedure-law-2018-a174-p3-二-580` | 第174条/p3/二 | corrected | other | 未标明 | 未成年犯罪嫌疑人的法定代理人、辩护人对未成年人认罪认罚有异议 | 1 | high | 第二项是 root-578 的例外条件节点；去项号，stage=decision，直接继承 root-578，不串联第一项。 |
| 84 | `criminal-procedure-law-2018-a174-p4-三-581` | 第174条/p4/三 | corrected | other | 未标明 | 其他不需要签署认罪认罚具结书的情形 | 1 | high | 第三项是 root-578 的兜底例外条件；去项号，stage=decision，直接继承 root-578，不串联第二项。 |
| 85 | `criminal-procedure-law-2018-a175-p0-root-582` | 第175条/p0 | corrected | permission | 人民检察院 | 要求公安机关提供法庭审判所必需的证据材料 | 0 | high | 审查案件时可以要求证据材料，conditions 补‘人民检察院审查案件’，stage=review。 |
| 86 | `criminal-procedure-law-2018-a175-p0-root-583` | 第175条/p0 | corrected | permission | 人民检察院 | 要求其对证据收集的合法性作出说明 | 1 | high | 存在非法方法收集证据风险时可以要求说明，conditions 保留，stage=review，继承 root-582。 |
| 87 | `criminal-procedure-law-2018-a175-p1-root-584` | 第175条/p1 | corrected | permission | 人民检察院 | 退回公安机关补充侦查 | 0 | high | 需要补充侦查时可以退回公安机关，动作去除尾部‘也’，stage=review。 |
| 88 | `criminal-procedure-law-2018-a175-p1-root-585` | 第175条/p1 | corrected | permission | 人民检察院 | 自行补充侦查 | 1 | high | 也可以自行补充侦查，动作补‘补充’，conditions 保留，stage=review，继承 root-584。 |
| 89 | `criminal-procedure-law-2018-a175-p2-root-586` | 第175条/p2 | corrected | duty | 公安机关、人民检察院 | 在一个月以内补充侦查完毕 | 2 | medium | 补充侦查一个月内完毕的义务主体包括公安机关和人民检察院，stage=review，继承 root-584、root-585。 |
| 90 | `criminal-procedure-law-2018-a175-p2-root-587` | 第175条/p2 | corrected | prohibition | 公安机关、人民检察院 | 进行超过二次的补充侦查 | 2 | medium | 二次为限是补充侦查次数上限，modality=prohibition，动作改为‘进行超过二次的补充侦查’，stage=review，继承 root-584、root-585。 |
| 91 | `criminal-procedure-law-2018-a175-p2-root-588` | 第175条/p2 | corrected | procedure | 人民检察院 | 重新计算审查起诉期限 | 1 | high | 补充侦查移送后重新计算审查起诉期限是程序，动作去主体重复，conditions 只保留触发时点，stage=review，继承 root-586。 |
| 92 | `criminal-procedure-law-2018-a175-p3-root-589` | 第175条/p3 | confirmed_correct | duty | 人民检察院 | 作出不起诉的决定 | 0 | high | 二次补充侦查后仍证据不足、不符合起诉条件时应作出不起诉决定，duty、主体、动作、条件、stage=decision 均正确。 |
| 93 | `criminal-procedure-law-2018-a176-p0-root-590` | 第176条/p0 | corrected | duty | 人民检察院 | 作出起诉决定，按照审判管辖的规定向人民法院提起公诉，并将案卷材料、证据移送人民法院 | 0 | high | 起诉决定、公诉和移送义务的条件应补‘依法应当追究刑事责任’，去除尾部‘依法’残片，stage=decision。 |
| 94 | `criminal-procedure-law-2018-a176-p1-root-591` | 第176条/p1 | corrected | duty | 人民检察院 | 就主刑、附加刑、是否适用缓刑等提出量刑建议，并随案移送认罪认罚具结书等材料 | 1 | high | 认罪认罚量刑建议和移送义务的 conditions 去除主体重复，stage=decision，继承 root-590。 |
| 95 | `criminal-procedure-law-2018-a177-p0-root-592` | 第177条/p0 | corrected | duty | 人民检察院 | 作出不起诉决定 | 0 | high | 法定不起诉义务的 conditions 去除主体重复，并以‘或者’保持两项法定事由的择一关系，stage=decision。 |
| 96 | `criminal-procedure-law-2018-a177-p1-root-593` | 第177条/p1 | corrected | permission | 人民检察院 | 作出不起诉决定 | 0 | high | 酌定不起诉权限的 conditions 去除主体重复并拆分两项条件，stage=decision。 |
| 97 | `criminal-procedure-law-2018-a177-p2-root-594` | 第177条/p2 | confirmed_correct | duty | 人民检察院 | 同时对侦查中查封、扣押、冻结的财物解除查封、扣押、冻结 | 0 | high | 决定不起诉案件应同时解除查封、扣押、冻结，duty、主体、动作、条件、stage=decision 均正确。 |
| 98 | `criminal-procedure-law-2018-a177-p2-root-595` | 第177条/p2 | corrected | duty | 人民检察院 | 提出检察意见，移送有关主管机关处理 | 0 | high | 检察意见和移送义务的 conditions 去除义务主体重复，stage=execution。 |
| 99 | `criminal-procedure-law-2018-a177-p2-root-596` | 第177条/p2 | corrected | duty | 有关主管机关 | 将处理结果及时通知人民检察院 | 1 | high | 处理结果通知义务主体是有关主管机关；条件应为检察院移送主管机关处理，不照抄上游处罚条件；stage=service，继承 root-595。 |
| 100 | `criminal-procedure-law-2018-a178-p0-root-597` | 第178条/p0 | corrected | duty | 人民检察院 | 公开宣布不起诉的决定，并且将不起诉决定书送达被不起诉人和他的所在单位 | 0 | medium | 公开宣布和送达义务主体是人民检察院；stage=service；conditions 保留不起诉决定。 |

## 九、与两份历史缺陷报告的交叉核对

### 9.1 major-defects

两项 major 分别针对劳动合同法通用赔偿责任模板和立法法第111条审查主体/动作，本片没有直接重叠。但本片出现同型失败模式：

- **条件中的情态词误触发**：root-514 的‘应当逮捕’、root-537 的‘不应当追究’被误拆为独立规范，与 major-defects 所述‘需要’被误判为 duty 同源。
- **动作在连接词/条件处截断**：root-500 的‘延长每次’、root-552 的‘必要时’、root-584 的尾部‘也’，与立法法第111条‘根据/并’残片同型。
- **对象/主体错位**：第152—153条把义务主体标为‘个人’或公安机关，第171、173条把‘法律’当主体，与 major-defects 的审查对象作主体同型。
- **枚举条件错误串联**：第171、173、174条部分分项继承上一项，应直接继承主干。

### 9.2 skipped-fragments

- 刑事诉讼法2018版本在当前 inventory 中 `skipped_fragments=[]`，本片100条全部 `region=main`、`table={}`。
- 本片不涉及税率表、事故等级表、港澳附件、刑法附件等 skipped-fragments 重点领域；无需恢复被隔离碎片。
- 但第158、171、173、174条的枚举项仍存在结构问题，本轮通过直接继承主干和逐条索引标明。

## 十、置信度与限制

- 高置信度 **83** 条：文本逐字核对，语义错误可由同句、同条或明确上下文直接证明。
- 中置信度 **17** 条：主要涉及上下文补全主体、复合规范承载或例外节点建模，已在第七节列出。
- 低置信度0条；`needs_legal_review=0`。
- 限制：本轮只复核分配的100个实例，不对其他条文或全库同类缺陷发生率作推断；所有修正建议以 JSONL 的 `corrected_template` / `corrected_applicability` / `corrected_inherited_from` 为准。
