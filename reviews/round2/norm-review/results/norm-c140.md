# norm-c140 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c140.jsonl` 全部 **100** 个规范实例，覆盖《中华人民共和国刑事诉讼法》2012 年版本第290条（3条）及2018年版本第1—36条中本切片所含款项、分句和枚举项（97条）。
- 原文依据：`data/normalized/criminal-procedure-law-2012.json` 第290条、`data/normalized/criminal-procedure-law-2018.json` 第1—36条。100/100 原 `quote` 均为对应条文的逐字连续子串，且与 inventory span 完全一致；本轮无 `corrected_quote` 非空行。
- 库存依据：`data/semantic/inventory_v2.json` 当前 `schema_version=3`、文档数107、规范总数 **26,878**。100/100 `norm_id` 唯一匹配；compact 切片的 template、applicability、span、inherited_from、table 与 inventory 一致。
- 专家材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象/被定义术语不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、枚举条件不得错误串联”的复核口径。
- 快照差异：`major-defects.md` 记载当时库存规范数为26,617，当前实际读取为26,878；本轮以当前库存快照为准。
- 碎片核对：当前 `criminal-procedure-law-2012` 与 `criminal-procedure-law-2018` 的 `skipped_fragments` 均为0；本片100条均为 `region=main`、`table={}`，不涉及 skipped-fragments 报告所述附件/表格恢复。
- 官方法源：国家法律法规数据库2012年版本 <https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf73b09063b>、2018年版本 <https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d1b81b01351>（均取自 normalized 元数据，2026-12-11取得）。
- 本轮只写本报告及 `reviews/round2/norm-review/results/norm-c140.jsonl`，未修改 inventory、黄金集、normalized、源码或 Lean 文件。

## 二、复核口径

1. **模态**：职权配置用 `power`；“应当/必须”用 `duty`；“不得/不能/只能”用 `prohibition`；“有权/可以”分别用 `right`/`permission`；管辖、适用范围、准用条款用 `procedure`；目的条款用 `purpose`；纯枚举事由保留 `other` 条件节点。
2. **主体**：不得以“法律”“国家”“部门”“人员”等泛称替代明确机关；复合主体补全，条件中的主体不重复写入 conditions。
3. **动作**：`action_key` 去除条号、项号和连接词残片，保留可验证行为及对象；`action_text` 保留原引文以维持上下文。
4. **阶段**：总则中的职权配置、管辖、回避、辩护原则用 `general`；立案侦查用 `investigation`；回避决定用 `decision`；告知、通知、转达用 `pre_decision`；辩护人接受委托后的告知用 `service`；复议用 `review`。
5. **条件与例外**：只保留真实触发条件，拆开并列要件；“下列”由分项实例展开；但书完整进入 exceptions，并标 `priority=exception`。
6. **时间**：第34条两处“三日”保留 `time_scope=三日`；权利起点、程序时点保留在 conditions，不虚构成期间。
7. **继承**：枚举项直接继承主干，不在枚举项之间串联；转致/特例继承实际依据；清除自引用和跨句误继承。
8. **quote/table**：100/100 引文准确；全部 `table={}` 且正确，无表格元数据修正。

## 三、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 97 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 88 |
| medium | 12 |
| low | 0 |

| 修正后模态 | 数量 |
|---|---:|
| duty | 24 |
| other | 13 |
| permission | 17 |
| power | 9 |
| procedure | 18 |
| prohibition | 8 |
| purpose | 2 |
| right | 6 |

| 修正后阶段 | 数量 |
|---|---:|
| decision | 4 |
| general | 74 |
| investigation | 7 |
| pre_decision | 8 |
| review | 3 |
| service | 1 |

| 字段 | 修正实例数 |
|---|---:|
| modality | 32 |
| actor_role | 66 |
| action_key | 69 |
| stage | 33 |
| conditions | 86 |
| exceptions | 4 |
| time_scope | 0 |
| priority | 1 |
| inherited_from | 28 |
| quote | 0 |

本片没有 `confirmed_correct`：97个保留实例至少在 modality、actor_role、action_key、stage、conditions、exceptions、priority 或 inherited_from 之一存在实质问题；**并非引文错误**。3个 rejected 均为同 span 的误拆分实例，规范内容已完整并入保留实例。

## 四、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 拒绝重复误拆 | `a34-p1-root-83` | 第34条第二款第一句只有侦查机关告知义务；“有权委托辩护人”是告知内容，已由 root-79/82 承载，且原 inherited_from 自引用。 |
| 拒绝重复误拆 | `a34-p1-root-85` | 同 span 的 root-84 已完整承载人民检察院告知义务；本实例把告知内容误作独立 right。 |
| 拒绝重复误拆 | `a34-p1-root-87` | 同 span 的 root-86 已完整承载人民法院告知义务；本实例把告知内容误作独立 right。 |
| 同句分例 | `a3-p0-root-3/4/5/6` | 公安、检察、审判职权与无权主体禁止分别成例；root-6 继承前三项职权。 |
| 同句分例 | `a6-p0-root-10/11/12` | 依靠群众、事实法律准绳、法律适用平等分别成例。 |
| 同句分例 | `a11-p0-root-19/20` | 公开审判与辩护保障分别成例，清除公开审判条件对辩护权的误继承。 |
| 同句分例 | `a24-p0-root-46/47`、`a27-p0-root-52/53` | 上下级法院审判/移送权限及两项指定权限分别成例。 |
| 同句分例 | `a29-p0-root-55/56` | 自行回避义务与当事人申请回避权分别成例；四项事由同时继承两者。 |
| 同句分例 | `a30-p0-root-61/62` | 请客送礼与违规会见两项禁止分别成例。 |
| 复合规范保留 | `a5-p0-root-9`、`a11-p0-root-20`、`a6-p0-root-12` | 一条输入一行下保留复合主体/复合规范，action_text 保留完整原文；medium 表示建模口径而非实体法不确定。 |

## 五、主要修复清单

1. **职权与主体**：第3—5、8、19条将“国家/法律/部门/人员”等泛称改为公安机关、人民检察院、人民法院、国家安全机关等明确主体；第12条禁止主体改为任何机关、团体和个人。
2. **动作去残片**：清除所有条号、项号及“也/但/除外”等残片；补足“负责审判”“管辖”“决定回避”“告知并提供便利”等行为对象。
3. **条件重建**：删除整句重复和“下列”占位；第16、29、33条枚举项直接继承主干；第34条修正审查起诉/受理案件条件错抄。
4. **例外恢复**：第3条无权但书、第11条公开审判但书、第19条侦查但书、第20条级别管辖但书、第33条辩护人禁任但书均完整保留。
5. **继承清理**：清除 root-82 自引用；第16条六项、第21条两项、第29条四项、第33条三项均改为直接继承主干；第34条告知义务继承对应委托权。
6. **阶段纠偏**：总则职权、管辖、回避、辩护原则由 execution/review/service 等改为 general；侦查权改 investigation；回避决定改 decision；复议保留 review。

## 六、需工程确认（无 needs_legal_review）

- 第6条平等原则、第11条辩护保障、第5条独立行使职权含复合内容，本轮在一条输入一行下用单一 modality 承载，建议 schema 支持多模态/子动作后再拆分。
- 第16、29、33条枚举项保留为 `other` 条件节点并直接继承主干；若工程要求每个实例均可独立执行，可改为继承主干动作的完整条件规范。
- 第15、16条主体分别使用“办案机关”的语境补全，medium 仅表示主体抽象度；正文义务和条件本身无争议。
- 第28条“另行规定”未明确具体制定主体，actor_role 保留“未标明”，不建议猜造机关。

## 七、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见 `reviews/round2/norm-review/results/norm-c140.jsonl`。

| # | norm_id | 条/款/项 | verdict | modality | actor_role | action_key | inherited_from 数 | confidence | 核心修复 |
|---:|---|---|---|---|---|---|---:|---|---|
| 1 | `criminal-procedure-law-2012-a290-p0-root-966` | law-2012-a290-p0-root-966 | corrected | power | 军队保卫部门 | 对军队内部发生的刑事案件行使侦查权 | 0 | high | 军队保卫部门是法定侦查权主体，不是泛称“部门”；“军队内部发生的刑事案件”是适用条件。删除条号，阶段应为侦查。 |
| 2 | `criminal-procedure-law-2012-a290-p1-root-967` | law-2012-a290-p1-root-967 | corrected | power | 监狱 | 对罪犯在监狱内犯罪的案件进行侦查 | 0 | high | 监狱对罪犯在监狱内犯罪的案件行使侦查权；原“部门”过泛，整句重复入条件，阶段应由一般改为侦查。 |
| 3 | `criminal-procedure-law-2012-a290-p2-root-968` | law-2012-a290-p2-root-968 | corrected | procedure | 军队保卫部门、监狱 | 办理刑事案件时适用本法的有关规定 | 0 | high | 本条是准用本法规定的程序条款；主体应为军队保卫部门和监狱，条件仅保留“办理刑事案件”，不重复整句。 |
| 4 | `criminal-procedure-law-2018-a1-p0-root-1` | law-2018-a1-p0-root-1 | corrected | purpose | 全国人民代表大会 | 根据宪法制定本法 | 0 | medium | 第一条是立法目的条款；制定主体按 normalized 权威元数据为全国人民代表大会。action_key 不应包含条号和全文，立法目的作为目的条件保留。 |
| 5 | `criminal-procedure-law-2018-a2-p0-root-2` | law-2018-a2-p0-root-2 | corrected | purpose | 未标明 | 保证准确及时查明犯罪事实正确应用法律惩罚犯罪分子保障无罪的人不受刑事追究教育公民自觉遵守法律维护社会主义法制尊重和保障人权保护公民权利保障社会主义建设事业顺利进行 | 0 | high | 第二条是刑事诉讼法任务的目的性规范，不是法律责任；“法律”不是主体，stage=review 和 consequence 重复全文均应清除。 |
| 6 | `criminal-procedure-law-2018-a3-p0-root-3` | law-2018-a3-p0-root-3 | corrected | power | 公安机关 | 负责刑事案件的侦查、拘留、执行逮捕和预审 | 0 | high | 第三条配置公安机关侦查权，不是 execution 阶段的具体执行动作；删除条号，conditions 不应重复整句。 |
| 7 | `criminal-procedure-law-2018-a3-p0-root-4` | law-2018-a3-p0-root-4 | corrected | power | 人民检察院 | 负责检察、批准逮捕、检察机关直接受理的案件的侦查和提起公诉 | 0 | high | 第三条配置人民检察院检察、批捕、直接受理案件侦查和公诉权；stage 应为 general，条件不应重复整句。 |
| 8 | `criminal-procedure-law-2018-a3-p0-root-5` | law-2018-a3-p0-root-5 | corrected | power | 人民法院 | 负责审判 | 0 | high | 第三条配置人民法院审判权；原条件错抄上一句人民检察院职权，必须清除，阶段应为 general。 |
| 9 | `criminal-procedure-law-2018-a3-p0-root-6` | law-2018-a3-p0-root-6 | corrected | prohibition | 其他任何机关、团体和个人 | 行使这些权力 | 3 | high | “这些权力”指前三句分别配置给公安机关、人民检察院、人民法院的权力；禁止主体是其他任何机关、团体和个人，不是“法律”。但书应完整保留为例外。 |
| 10 | `criminal-procedure-law-2018-a3-p1-root-7` | law-2018-a3-p1-root-7 | corrected | duty | 人民法院、人民检察院和公安机关 | 严格遵守本法和其他法律的有关规定 | 0 | high | 第二款是三机关进行刑事诉讼时的合规义务；原条件错抄第一款末句，stage=review 无依据，应为 general。 |
| 11 | `criminal-procedure-law-2018-a4-p0-root-8` | law-2018-a4-p0-root-8 | corrected | power | 国家安全机关 | 办理危害国家安全的刑事案件并行使与公安机关相同的职权 | 0 | high | 国家安全机关是明确授权主体，不是“国家”；“依照法律规定”为条件，办理危害国家安全案件时行使与公安机关相同职权。 |
| 12 | `criminal-procedure-law-2018-a5-p0-root-9` | law-2018-a5-p0-root-9 | corrected | power | 人民法院、人民检察院 | 依照法律规定独立行使审判权或者检察权 | 0 | medium | 第五条同时规定人民法院审判权和人民检察院检察权，原主体仅列人民法院不完整；不受干涉是权力行使保障，保留在条件/动作文本中，stage 为 general。 |
| 13 | `criminal-procedure-law-2018-a6-p0-root-10` | law-2018-a6-p0-root-10 | corrected | duty | 人民法院、人民检察院和公安机关 | 依靠群众 | 0 | high | “必须依靠群众”是三机关刑事诉讼义务；补“进行刑事诉讼”条件，stage 不应为 review。 |
| 14 | `criminal-procedure-law-2018-a6-p0-root-11` | law-2018-a6-p0-root-11 | corrected | duty | 人民法院、人民检察院和公安机关 | 以事实为根据以法律为准绳 | 0 | high | “必须以事实为根据，以法律为准绳”是独立义务；补“进行刑事诉讼”条件，stage 应为 general。 |
| 15 | `criminal-procedure-law-2018-a6-p0-root-12` | law-2018-a6-p0-root-12 | corrected | duty | 人民法院、人民检察院和公安机关 | 在适用法律上对一切公民一律平等 | 0 | medium | 本条前半规定法律适用平等，后半禁止特权；原 modality=permission、actor=法律、action_key=有任何特权均错误。按上下文以三机关为义务主体，用 duty 承载平等原则。 |
| 16 | `criminal-procedure-law-2018-a7-p0-root-13` | law-2018-a7-p0-root-13 | corrected | duty | 人民法院、人民检察院和公安机关 | 分工负责互相配合互相制约 | 0 | high | 第七条是三机关刑事诉讼基本原则；action_key 可保留完整行为组合，但应补“进行刑事诉讼”条件，stage 应由 execution 改为 general。 |
| 17 | `criminal-procedure-law-2018-a8-p0-root-14` | law-2018-a8-p0-root-14 | corrected | power | 人民检察院 | 依法对刑事诉讼实行法律监督 | 0 | high | 第八条是人民检察院法律监督职权配置；删除条号，conditions 不重复整句，stage 为 general。 |
| 18 | `criminal-procedure-law-2018-a9-p0-root-15` | law-2018-a9-p0-root-15 | corrected | right | 各民族公民 | 用本民族语言文字进行诉讼 | 0 | high | 第九条第一款是各民族公民的诉讼语言权利，不是 other；actor=公民过泛，action_key 不应含条号。 |
| 19 | `criminal-procedure-law-2018-a9-p0-root-16` | law-2018-a9-p0-root-16 | corrected | duty | 人民法院、人民检察院和公安机关 | 为不通晓当地通用的语言文字的诉讼参与人翻译 | 0 | high | 翻译义务主体是三机关；条件应仅保留“不通晓当地通用的语言文字的诉讼参与人”，不能把义务主体写入条件。 |
| 20 | `criminal-procedure-law-2018-a9-p1-root-17` | law-2018-a9-p1-root-17 | corrected | duty | 人民法院、人民检察院和公安机关 | 用当地通用的语言进行审讯并用当地通用的文字发布判决书、布告和其他文件 | 0 | medium | 第二款主体承接上一款三机关；地区条件正确，但 stage=decision 过窄，审讯和发布文件贯穿程序，应为 general。 |
| 21 | `criminal-procedure-law-2018-a10-p0-root-18` | law-2018-a10-p0-root-18 | corrected | procedure | 人民法院 | 审判案件时实行两审终审制 | 0 | high | 第十条是审级制度；删除条号，补“审判案件”条件，stage 保持 general。 |
| 22 | `criminal-procedure-law-2018-a11-p0-root-19` | law-2018-a11-p0-root-19 | corrected | duty | 人民法院 | 公开进行审判 | 0 | high | 公开审判是人民法院义务，原 other 不准；原 exception 混入“一律公开进行”，应只保留“本法另有规定的以外”。 |
| 23 | `criminal-procedure-law-2018-a11-p0-root-20` | law-2018-a11-p0-root-20 | corrected | duty | 人民法院 | 保证被告人获得辩护 | 0 | medium | 本句同时包含被告人辩护权和人民法院保障义务；在一条输入一行下以 duty 承载法院义务，action_text 保留被告人权利，stage 为 general，不得继承公开审判条件。 |
| 24 | `criminal-procedure-law-2018-a12-p0-root-21` | law-2018-a12-p0-root-21 | corrected | prohibition | 任何机关、团体和个人 | 确定有罪 | 0 | medium | 未经人民法院依法判决不得确定有罪；人民法院是判决主体/条件，不是被禁止确定有罪的主体。禁止主体按“任何人”扩张为任何机关、团体和个人，阶段为 decision。 |
| 25 | `criminal-procedure-law-2018-a13-p0-root-22` | law-2018-a13-p0-root-22 | corrected | procedure | 人民法院 | 依照本法实行人民陪审员陪审的制度 | 0 | high | 第十三条是审判组织制度；删除条号，补“审判案件”条件，stage 为 general。 |
| 26 | `criminal-procedure-law-2018-a14-p0-root-23` | law-2018-a14-p0-root-23 | corrected | duty | 人民法院、人民检察院和公安机关 | 保障犯罪嫌疑人、被告人和其他诉讼参与人依法享有的辩护权和其他诉讼权利 | 0 | high | 第十四条第一款义务主体、动作均正确；stage=review 过窄，辩护权和其他诉讼权利保障贯穿程序，应为 general。 |
| 27 | `criminal-procedure-law-2018-a14-p1-root-24` | law-2018-a14-p1-root-24 | corrected | right | 诉讼参与人 | 提出控告 | 0 | high | 控告主体是诉讼参与人，不是“公民”；条件应去掉主体重复并补“人身侮辱”的行为对象，stage=review 可保留。 |
| 28 | `criminal-procedure-law-2018-a15-p0-root-25` | law-2018-a15-p0-root-25 | corrected | permission | 办案机关 | 依法从宽处理 | 0 | medium | 认罪认罚从宽是办案机关可行使的处置权限；原 actor=未标明过虚。三项条件应分别保留，stage 为 general。 |
| 29 | `criminal-procedure-law-2018-a16-p0-root-26` | law-2018-a16-p0-root-26 | corrected | duty | 办案机关 | 不追究刑事责任；已经追究的撤销案件或者不起诉或者终止审理或者宣告无罪 | 0 | medium | 第十六条主干是不追究刑事责任及已追究时的程序处置义务；主体按上下文为办案机关，六项情形由分项实例展开，action_key 应完整保留四种处置。 |
| 30 | `criminal-procedure-law-2018-a16-p1-一-27` | law-2018-a16-p1-一-27 | corrected | other | 未标明 | 情节显著轻微、危害不大，不认为是犯罪 | 1 | high | 第十六条第一项是主干免责处置的触发条件，不是独立义务；去除项号，actor=未标明，直接继承主干 root-26。 |
| 31 | `criminal-procedure-law-2018-a16-p2-二-28` | law-2018-a16-p2-二-28 | corrected | other | 未标明 | 犯罪已过追诉时效期限 | 1 | high | 第二项是追诉时效免责条件；原继承上一项造成错误串联，应直接继承主干 root-26，去除项号。 |
| 32 | `criminal-procedure-law-2018-a16-p3-三-29` | law-2018-a16-p3-三-29 | corrected | other | 未标明 | 经特赦令免除刑罚 | 1 | high | 第三项是特赦免责条件；应直接继承主干 root-26，不能继承第二项，动作去项号。 |
| 33 | `criminal-procedure-law-2018-a16-p4-四-30` | law-2018-a16-p4-四-30 | corrected | other | 未标明 | 依照刑法告诉才处理的犯罪，没有告诉或者撤回告诉 | 1 | high | 第四项是告诉才处理犯罪的免责条件，不是 procedure；直接继承主干 root-26，去除项号。 |
| 34 | `criminal-procedure-law-2018-a16-p5-五-31` | law-2018-a16-p5-五-31 | corrected | other | 未标明 | 犯罪嫌疑人、被告人死亡 | 1 | high | 第五项是死亡免责条件；直接继承主干 root-26，不能继承第四项，动作去项号。 |
| 35 | `criminal-procedure-law-2018-a16-p6-六-32` | law-2018-a16-p6-六-32 | corrected | other | 未标明 | 其他法律规定免予追究刑事责任 | 1 | high | 第六项是法定免责条件，不是 liability；原 consequence 重复条件、inherited_from 为空，应直接继承主干 root-26。 |
| 36 | `criminal-procedure-law-2018-a17-p0-root-33` | law-2018-a17-p0-root-33 | corrected | procedure | 我国司法机关 | 适用本法规定 | 0 | high | 第十七条第一款是本法对外国人犯罪的适用范围；原 duty、actor=未标明、conditions=[] 均不准确，stage 为 general。 |
| 37 | `criminal-procedure-law-2018-a17-p1-root-34` | law-2018-a17-p1-root-34 | corrected | procedure | 我国司法机关 | 通过外交途径解决 | 1 | high | 第二款是外交特权豁免外国人犯罪的特殊解决程序；条件应完整，主体为我国司法机关，继承第一款适用范围规则。 |
| 38 | `criminal-procedure-law-2018-a18-p0-root-35` | law-2018-a18-p0-root-35 | corrected | permission | 我国司法机关和外国司法机关 | 相互请求刑事司法协助 | 0 | high | 司法协助请求主体应完整包含我国和外国司法机关；条约或互惠是两项备选条件，不应把主体混入条件。 |
| 39 | `criminal-procedure-law-2018-a19-p0-root-36` | law-2018-a19-p0-root-36 | corrected | power | 公安机关 | 进行刑事案件的侦查 | 0 | high | 第十九条配置公安机关侦查权，法律另有规定除外；原 other、stage=general 不准，条件不应重复整句。 |
| 40 | `criminal-procedure-law-2018-a19-p1-root-37` | law-2018-a19-p1-root-37 | corrected | permission | 人民检察院 | 立案侦查 | 0 | high | 本句是人民检察院在诉讼监督中发现特定司法工作人员犯罪时的立案侦查权限；原字段基本正确，仅删除条件中的主体重复并保持 investigation。 |
| 41 | `criminal-procedure-law-2018-a19-p1-root-38` | law-2018-a19-p1-root-38 | corrected | permission | 人民检察院 | 立案侦查 | 0 | high | 本句包含案件范围、直接受理需要和省级以上检察院决定三项条件；拆列可核验，actor 和 permission 正确。 |
| 42 | `criminal-procedure-law-2018-a19-p2-root-39` | law-2018-a19-p2-root-39 | corrected | procedure | 人民法院 | 直接受理自诉案件 | 0 | high | 自诉案件由人民法院直接受理；原条件错抄上一句人民检察院立案侦查条件，应改为“自诉案件”。 |
| 43 | `criminal-procedure-law-2018-a20-p0-root-40` | law-2018-a20-p0-root-40 | corrected | procedure | 基层人民法院 | 管辖第一审普通刑事案件 | 0 | high | 第二十条是级别管辖规则；删除条号，conditions 不重复整句，例外只保留上级人民法院管辖的除外。 |
| 44 | `criminal-procedure-law-2018-a21-p0-root-41` | law-2018-a21-p0-root-41 | corrected | procedure | 中级人民法院 | 管辖第一审刑事案件 | 0 | high | 第二十一条主干是中级人民法院级别管辖；删除条号，“下列”不是有效条件，具体案件范围由两个分项实例承载。 |
| 45 | `criminal-procedure-law-2018-a21-p1-一-42` | law-2018-a21-p1-一-42 | corrected | procedure | 中级人民法院 | 管辖危害国家安全、恐怖活动案件的第一审刑事案件 | 1 | high | 第一项是中级人民法院管辖的案件范围，不是“国家”行为；去除项号，直接继承主干 root-41。 |
| 46 | `criminal-procedure-law-2018-a21-p2-二-43` | law-2018-a21-p2-二-43 | corrected | procedure | 中级人民法院 | 管辖可能判处无期徒刑、死刑的案件的第一审刑事案件 | 1 | high | 第二项是中级人民法院管辖范围；原 actor=国家 错误，动作缺管辖行为，应继承主干 root-41。 |
| 47 | `criminal-procedure-law-2018-a22-p0-root-44` | law-2018-a22-p0-root-44 | corrected | procedure | 高级人民法院 | 管辖全省（自治区、直辖市）性的重大刑事案件 | 0 | high | 第二十二条是高级人民法院级别管辖；删除条号，action_key 保留“全省性重大刑事案件”范围，条件保留第一审。 |
| 48 | `criminal-procedure-law-2018-a23-p0-root-45` | law-2018-a23-p0-root-45 | corrected | procedure | 最高人民法院 | 管辖全国性的重大刑事案件 | 0 | high | 第二十三条是最高人民法院级别管辖；删除条号，action_key 保留全国性重大案件范围，条件保留第一审。 |
| 49 | `criminal-procedure-law-2018-a24-p0-root-46` | law-2018-a24-p0-root-46 | corrected | permission | 上级人民法院 | 审判下级人民法院管辖的第一审刑事案件 | 0 | high | 第二十四条前句是上级人民法院提级审判权限；actor 应具体为上级人民法院，条件仅保留“必要的时候”。 |
| 50 | `criminal-procedure-law-2018-a24-p0-root-47` | law-2018-a24-p0-root-47 | corrected | permission | 下级人民法院 | 请求移送上一级人民法院审判 | 0 | high | 第二十四条后句是下级人民法院移送请求权限；原 actor=人民法院过泛，动作和条件基本正确。 |
| 51 | `criminal-procedure-law-2018-a25-p0-root-48` | law-2018-a25-p0-root-48 | corrected | procedure | 犯罪地的人民法院 | 管辖刑事案件 | 0 | high | 第二十五条前句是地域管辖规则；删除条号，条件不应重复整句，actor 已具体到犯罪地人民法院。 |
| 52 | `criminal-procedure-law-2018-a25-p0-root-49` | law-2018-a25-p0-root-49 | corrected | permission | 被告人居住地的人民法院 | 管辖刑事案件 | 1 | high | 后句是被告人居住地法院的替代管辖权限；actor 应具体，条件保留“更为适宜”，继承犯罪地管辖主干。 |
| 53 | `criminal-procedure-law-2018-a26-p0-root-50` | law-2018-a26-p0-root-50 | corrected | procedure | 最初受理的人民法院 | 审判几个同级人民法院都有权管辖的案件 | 0 | high | 第二十六条前句确定最初受理法院审判，不是 right；原 conditions=[] 遗漏共同管辖前提，动作缺“几个同级法院都有权管辖”。 |
| 54 | `criminal-procedure-law-2018-a26-p0-root-51` | law-2018-a26-p0-root-51 | corrected | permission | 最初受理的人民法院 | 移送主要犯罪地的人民法院审判 | 1 | high | 后句是必要时的移送权限；主体承接最初受理法院，条件正确，继承前句管辖规则。 |
| 55 | `criminal-procedure-law-2018-a27-p0-root-52` | law-2018-a27-p0-root-52 | corrected | permission | 上级人民法院 | 指定下级人民法院审判管辖不明的案件 | 0 | high | 第二十七条包含两个并行指定权限；本实例承载第一动作，原 action_key 在“也”处截断，条件应明确“管辖不明的案件”。 |
| 56 | `criminal-procedure-law-2018-a27-p0-root-53` | law-2018-a27-p0-root-53 | corrected | permission | 上级人民法院 | 指定下级人民法院将案件移送其他人民法院审判 | 0 | high | 本实例承载第二动作，原动作完整但 quote 重复全文；保留独立权限，不继承第一动作作为条件。 |
| 57 | `criminal-procedure-law-2018-a28-p0-root-54` | law-2018-a28-p0-root-54 | corrected | procedure | 未标明 | 专门人民法院案件的管辖另行规定 | 0 | medium | 第二十八条是准用/另行规定声明，未明确具体规范主体；actor=人民法院过泛，conditions 不重复整句，stage 为 general。 |
| 58 | `criminal-procedure-law-2018-a29-p0-root-55` | law-2018-a29-p0-root-55 | corrected | duty | 审判人员、检察人员、侦查人员 | 自行回避 | 0 | high | 第二十九条主干包含自行回避义务和当事人申请回避权；本实例承载义务，原 action_key 在“也”处截断，主体应为三类人员。 |
| 59 | `criminal-procedure-law-2018-a29-p0-root-56` | law-2018-a29-p0-root-56 | corrected | right | 当事人及其法定代理人 | 要求审判人员、检察人员、侦查人员回避 | 0 | high | 本实例承载当事人及其法定代理人的申请回避权；原 actor=当事人遗漏法定代理人，动作缺人员对象。 |
| 60 | `criminal-procedure-law-2018-a29-p1-一-57` | law-2018-a29-p1-一-57 | corrected | other | 未标明 | 是本案的当事人或者是当事人的近亲属 | 2 | high | 第一项是回避事由条件，不是当事人行为；actor=当事人错误，去除项号，同时继承自行回避义务和申请回避权。 |
| 61 | `criminal-procedure-law-2018-a29-p2-二-58` | law-2018-a29-p2-二-58 | corrected | other | 未标明 | 本人或者他的近亲属和本案有利害关系 | 2 | high | 第二项是回避事由条件；actor=当事人错误，去除项号，直接继承两个主干规范。 |
| 62 | `criminal-procedure-law-2018-a29-p3-三-59` | law-2018-a29-p3-三-59 | corrected | other | 未标明 | 担任过本案的证人、鉴定人、辩护人、诉讼代理人 | 2 | high | 第三项是回避事由条件；actor=当事人错误，stage=review 无依据，去除项号并继承两个主干。 |
| 63 | `criminal-procedure-law-2018-a29-p4-四-60` | law-2018-a29-p4-四-60 | corrected | other | 未标明 | 与本案当事人有其他关系，可能影响公正处理案件 | 2 | high | 第四项是回避事由条件；actor=当事人错误，stage=review 无依据，去除项号并继承两个主干。 |
| 64 | `criminal-procedure-law-2018-a30-p0-root-61` | law-2018-a30-p0-root-61 | corrected | prohibition | 审判人员、检察人员、侦查人员 | 接受当事人及其委托的人的请客送礼 | 0 | high | 第三十条前句第一项禁止请客送礼；原 actor=人员过泛，删除条号，阶段为 general。 |
| 65 | `criminal-procedure-law-2018-a30-p0-root-62` | law-2018-a30-p0-root-62 | corrected | prohibition | 审判人员、检察人员、侦查人员 | 违反规定会见当事人及其委托的人 | 0 | high | 第三十条前句第二项禁止违规会见；原 actor=当事人错误，应为三类人员，阶段为 general。 |
| 66 | `criminal-procedure-law-2018-a30-p1-root-63` | law-2018-a30-p1-root-63 | corrected | duty | 未标明 | 依法追究法律责任 | 2 | medium | 第三十条第二款前句是违反禁止规范后的法律责任；原 actor=人员把违法者当责任追究主体，改为未标明，并继承两项禁止规范。 |
| 67 | `criminal-procedure-law-2018-a30-p1-root-64` | law-2018-a30-p1-root-64 | corrected | right | 当事人及其法定代理人 | 要求他们回避 | 2 | high | 第二款后句是申请回避权；原条件错抄“违反前款规定”，该权利并非以违反本条为条件。继承第二十九条主干，阶段为 general。 |
| 68 | `criminal-procedure-law-2018-a31-p0-root-65` | law-2018-a31-p0-root-65 | corrected | duty | 院长、检察长、公安机关负责人 | 分别决定审判人员、检察人员、侦查人员的回避 | 0 | high | 第三十一条第一款是回避决定权限/义务；原 actor=人员错误，主体应是院长、检察长、公安机关负责人，stage=decision。 |
| 69 | `criminal-procedure-law-2018-a31-p0-root-66` | law-2018-a31-p0-root-66 | corrected | procedure | 本院审判委员会 | 决定院长的回避 | 0 | high | 院长回避由本院审判委员会决定；原 actor=人员错误，conditions 重复整句，阶段为 decision。 |
| 70 | `criminal-procedure-law-2018-a31-p0-root-67` | law-2018-a31-p0-root-67 | corrected | procedure | 同级人民检察院检察委员会 | 决定检察长和公安机关负责人的回避 | 0 | high | 检察长和公安机关负责人回避由同级人民检察院检察委员会决定；原 actor=公安机关错误，阶段为 decision。 |
| 71 | `criminal-procedure-law-2018-a31-p1-root-68` | law-2018-a31-p1-root-68 | corrected | prohibition | 侦查人员 | 停止对案件的侦查 | 1 | high | 侦查人员在回避决定前不能停止侦查；原 procedure 不准，action_key 混入条件，主体应为侦查人员。 |
| 72 | `criminal-procedure-law-2018-a31-p2-root-69` | law-2018-a31-p2-root-69 | corrected | permission | 当事人及其法定代理人 | 申请复议一次 | 1 | high | 驳回回避申请后当事人及其法定代理人可申请复议一次；原 actor=当事人遗漏法定代理人，条件应去掉主体重复。 |
| 73 | `criminal-procedure-law-2018-a32-p0-root-70` | law-2018-a32-p0-root-70 | corrected | procedure | 书记员、翻译人员和鉴定人 | 适用本章关于回避的规定 | 0 | high | 第三十二条第一款是回避规定的适用范围；原 actor=人员过泛，条件不应重复整句。 |
| 74 | `criminal-procedure-law-2018-a32-p1-root-71` | law-2018-a32-p1-root-71 | corrected | permission | 辩护人、诉讼代理人 | 要求回避、申请复议 | 1 | high | 第二款是辩护人、诉讼代理人的程序权限；原 actor=人员错误，条件错抄第一款，应继承 root-70。 |
| 75 | `criminal-procedure-law-2018-a33-p0-root-72` | law-2018-a33-p0-root-72 | corrected | permission | 犯罪嫌疑人、被告人 | 委托一至二人作为辩护人 | 0 | high | 第三十三条前句是犯罪嫌疑人、被告人委托辩护人的权限；原 actor=未标明，action_key 可保留数量限制，stage 为 general。 |
| 76 | `criminal-procedure-law-2018-a33-p0-root-73` | law-2018-a33-p0-root-73 | corrected | permission | 犯罪嫌疑人、被告人 | 委托下列人员作为辩护人 | 1 | medium | “下列的人可以被委托为辩护人”承接前句委托权限；actor 应为委托主体，而不是未标明，“下列”由三个分项实例展开。 |
| 77 | `criminal-procedure-law-2018-a33-p1-一-74` | law-2018-a33-p1-一-74 | corrected | other | 未标明 | 律师 | 1 | high | 第一项是可受托辩护人的资格条件，不是独立义务；去除项号，actor=未标明，直接继承 root-73。 |
| 78 | `criminal-procedure-law-2018-a33-p2-二-75` | law-2018-a33-p2-二-75 | corrected | other | 未标明 | 人民团体或者犯罪嫌疑人、被告人所在单位推荐的人 | 1 | high | 第二项是辩护人资格条件；原继承第一项造成串联，应直接继承 root-73，去除项号。 |
| 79 | `criminal-procedure-law-2018-a33-p3-三-76` | law-2018-a33-p3-三-76 | corrected | other | 未标明 | 犯罪嫌疑人、被告人的监护人、亲友 | 1 | high | 第三项是辩护人资格条件；原 actor=监护人只是范围之一，inherited_from 为空，应直接继承 root-73。 |
| 80 | `criminal-procedure-law-2018-a33-p4-root-77` | law-2018-a33-p4-root-77 | corrected | prohibition | 正在被执行刑罚或者依法被剥夺、限制人身自由的人 | 担任辩护人 | 0 | high | 正在服刑或被剥夺、限制人身自由者不得担任辩护人；原 actor=监护人错误，stage=execution 不准，应为任职资格禁止。 |
| 81 | `criminal-procedure-law-2018-a33-p5-root-78` | law-2018-a33-p5-root-78 | corrected | prohibition | 被开除公职和被吊销律师、公证员执业证书的人 | 担任辩护人 | 1 | high | 被开除公职或吊销执业证书者禁任辩护人，但监护人、近亲属除外；原 actor=监护人错误，例外仅“除外”不完整，stage 应为 general。 |
| 82 | `criminal-procedure-law-2018-a34-p0-root-79` | law-2018-a34-p0-root-79 | corrected | right | 犯罪嫌疑人 | 委托辩护人 | 0 | high | 第三十四条前句是犯罪嫌疑人委托辩护权；原 actor=未标明、conditions=[]，起始时间应进入条件而非 time_scope。 |
| 83 | `criminal-procedure-law-2018-a34-p0-root-80` | law-2018-a34-p0-root-80 | corrected | prohibition | 犯罪嫌疑人、被告人 | 委托非律师作为辩护人 | 1 | medium | “在侦查期间，只能委托律师作为辩护人”是辩护人资格限制；以 prohibition 承载“非律师不得受托”，主体承接犯罪嫌疑人、被告人。 |
| 84 | `criminal-procedure-law-2018-a34-p0-root-81` | law-2018-a34-p0-root-81 | corrected | right | 被告人 | 随时委托辩护人 | 0 | high | 被告人有权随时委托辩护人；原条件错抄侦查期间律师限制，inherited_from 也错误串联，应独立成 rights 规范。 |
| 85 | `criminal-procedure-law-2018-a34-p1-root-82` | law-2018-a34-p1-root-82 | corrected | duty | 侦查机关 | 告知犯罪嫌疑人有权委托辩护人 | 1 | high | 第一次讯问或采取强制措施时侦查机关负有告知义务；原自引用 inherited_from 必须清除，actor 应为侦查机关。 |
| 86 | `criminal-procedure-law-2018-a34-p1-root-83` | law-2018-a34-p1-root-83 | rejected | — | — | — | 0 | high | 同 span 的 root-82 已完整承载侦查机关告知义务；本实例把告知内容“有权委托辩护人”误拆成 right，且 actor、conditions、inherited_from 均错误，其中 inherited_from 自引用，应拒绝。 |
| 87 | `criminal-procedure-law-2018-a34-p1-root-84` | law-2018-a34-p1-root-84 | corrected | duty | 人民检察院 | 告知犯罪嫌疑人有权委托辩护人 | 1 | high | 人民检察院在收到审查起诉材料三日内负有告知义务；原字段基本正确，补继承犯罪嫌疑人委托辩护权，阶段为 pre_decision。 |
| 88 | `criminal-procedure-law-2018-a34-p1-root-85` | law-2018-a34-p1-root-85 | rejected | — | — | — | 0 | high | 同 span 的 root-84 已完整承载人民检察院告知义务；本实例把“有权”告知内容误作独立 right，actor 误为人民检察院且条件重复，应拒绝。 |
| 89 | `criminal-procedure-law-2018-a34-p1-root-86` | law-2018-a34-p1-root-86 | corrected | duty | 人民法院 | 告知被告人有权委托辩护人 | 1 | high | 人民法院在受理案件三日内负有告知义务；原条件错抄人民检察院条件，应改为人民法院受理条件并继承被告人委托权。 |
| 90 | `criminal-procedure-law-2018-a34-p1-root-87` | law-2018-a34-p1-root-87 | rejected | — | — | — | 0 | high | 同 span 的 root-86 已完整承载人民法院告知义务；本实例把告知内容误拆成 right，actor 误为人民法院且条件错抄，应拒绝。 |
| 91 | `criminal-procedure-law-2018-a34-p1-root-88` | law-2018-a34-p1-root-88 | corrected | duty | 人民法院、人民检察院和公安机关 | 及时转达其要求 | 2 | high | 在押犯罪嫌疑人、被告人要求委托辩护人时三机关应及时转达；原条件混入义务主体，阶段为 pre_decision。 |
| 92 | `criminal-procedure-law-2018-a34-p2-root-89` | law-2018-a34-p2-root-89 | corrected | permission | 监护人、近亲属 | 代为委托辩护人 | 0 | high | 在押犯罪嫌疑人、被告人可由监护人、近亲属代为委托；原 actor 误为三机关，条件残片“也”应清除。 |
| 93 | `criminal-procedure-law-2018-a34-p3-root-90` | law-2018-a34-p3-root-90 | corrected | duty | 辩护人 | 及时告知办理案件的机关 | 0 | high | 辩护人接受委托后负有及时告知办理机关义务；原 actor 误为三机关，阶段按通知行为标 service。 |
| 94 | `criminal-procedure-law-2018-a35-p0-root-91` | law-2018-a35-p0-root-91 | corrected | permission | 犯罪嫌疑人、被告人及其近亲属 | 向法律援助机构提出申请 | 0 | high | 本人及近亲属可申请法律援助；原 actor=未标明，条件不应混入申请主体，stage 为 general。 |
| 95 | `criminal-procedure-law-2018-a35-p0-root-92` | law-2018-a35-p0-root-92 | corrected | duty | 法律援助机构 | 指派律师为其提供辩护 | 1 | high | 符合法律援助条件时法律援助机构应指派律师；原 actor=法律错误，条件应去掉主体重复，继承申请规范。 |
| 96 | `criminal-procedure-law-2018-a35-p1-root-93` | law-2018-a35-p1-root-93 | corrected | duty | 人民法院、人民检察院和公安机关 | 通知法律援助机构指派律师为其提供辩护 | 0 | high | 盲聋哑或特定精神病人且无委托辩护人时三机关应通知法援；原条件混入义务主体，stage=service 改为 pre_decision。 |
| 97 | `criminal-procedure-law-2018-a35-p2-root-94` | law-2018-a35-p2-root-94 | corrected | duty | 人民法院、人民检察院和公安机关 | 通知法律援助机构指派律师为其提供辩护 | 0 | high | 可能判处无期、死刑且无委托辩护人时三机关应通知法援；原条件混入义务主体，stage=service 改为 pre_decision。 |
| 98 | `criminal-procedure-law-2018-a36-p0-root-95` | law-2018-a36-p0-root-95 | corrected | permission | 法律援助机构 | 在人民法院、看守所等场所派驻值班律师 | 0 | high | 第三十六条前句是法律援助机构的派驻权限；原 actor=法律错误，stage=general 可保留。 |
| 99 | `criminal-procedure-law-2018-a36-p0-root-96` | law-2018-a36-p0-root-96 | corrected | duty | 值班律师 | 为犯罪嫌疑人、被告人提供法律咨询、程序选择建议、申请变更强制措施、对案件处理提出意见等法律帮助 | 0 | high | 满足无委托辩护人且法援未指派律师两项条件时，由值班律师提供法律帮助；原 actor=法律错误，条件不应重复整句。 |
| 100 | `criminal-procedure-law-2018-a36-p1-root-97` | law-2018-a36-p1-root-97 | corrected | duty | 人民法院、人民检察院、看守所 | 告知犯罪嫌疑人、被告人有权约见值班律师并为约见提供便利 | 0 | high | 第三十六条第二款义务主体包括人民法院、人民检察院和看守所；原 actor 遗漏看守所，条件错抄上一款，动作缺“提供便利”。 |

## 八、与两份历史缺陷报告的交叉核对

### 8.1 major-defects

两项 major 分别针对劳动合同法通用赔偿责任模板和立法法第111条审查主体/动作，本片没有直接重叠。但本片出现同型失败模式：

- **对象/条件误作主体**：第12条把人民法院（判决主体）当禁止主体，第29、33条把当事人/监护人当回避事由或资格条件主体。
- **动作残片**：第3、29条动作在“也”处截断，第27条动作以“也”结尾，第34条多处在告知内容处误拆。
- **条件中的情态词误触发**：第34条三个告知句中的“有权”被误拆为独立 right，与 major-defects 所述“‘需要’被误判为 duty”同源。
- **条件错误继承**：第3、19、31、32、34条均出现跨句条件错抄或自引用，说明 inherited_from/条件作用域需工程修复。

### 8.2 skipped-fragments

- 两部刑事诉讼法在当前 inventory 中 `skipped_fragments=[]`，本片100条全部 `region=main`、`table={}`。
- 本片不涉及税率表、事故等级表、港澳附件、刑法附件等 skipped-fragments 重点领域；无需恢复被隔离碎片。
- 但第16、21、29、33条的枚举项仍存在“条件节点是否独立成规范”的结构问题，已通过直接继承主干和仲裁清单标明。

## 九、置信度与限制

- 高置信度 **88** 条：文本逐字核对，语义错误可由同句、同条或明确上下文直接证明。
- 中置信度 **12** 条：主要涉及复合规范承载、办案机关抽象度或未明示主体的补全，已在第六节列出。
- 低置信度0条；`needs_legal_review=0`。
- 限制：本轮只复核分配的100个实例，不对两部刑事诉讼法其他条文或全库同类缺陷发生率作推断；所有修正建议以 JSONL 的 `corrected_template` / `corrected_applicability` / `corrected_inherited_from` 为准。
