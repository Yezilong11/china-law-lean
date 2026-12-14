# norm-c207 规范实例逐条复核报告

## 一、范围、依据与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c207.jsonl` 全部 **100** 个实例，norm_id 为 `external-audit-ff8080816f3cbb3c016f41103e211490-a8-p0-root-25` 至 `external-audit-ff8080816f3cbb3c016f41103e211490-a42-p1-一-124`，覆盖《对外劳务合作管理条例》第8—42条。
- 原文：逐条读取 `data/normalized/external-audit-ff8080816f3cbb3c016f41103e211490.json`。程序校验确认 **100/100 quote 均为对应条文的逐字连续子串**，且与 inventory span.quote 一致，因此所有 `corrected_quote` 均为 null。
- 库存：逐条比对 `data/semantic/inventory_v2.json` 的 template、applicability、span、inherited_from、table；compact 切片与 inventory 的对应字段 **100/100 一致**。100条均为 `region=main`、`table={}`。
- 专家报告：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。major 两项针对劳动合同法、立法法，不直接涉及本文；沿用其“主体不得由对象/机关替代、动作不得为整句或连接词残片、触发条件不得丢失、列表项直接继承主干”的口径。skipped-fragments 报告不涉及本文，且本文 inventory `skipped_fragments=[]`，无隔离碎片需恢复。
- 官方来源：全国人大法律法规数据库《对外劳务合作管理条例》<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f41103e211490>。

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 11 | 11% |
| corrected | 88 | 88% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| 置信度 | 数量 |
|---|---:|
| high | 85 |
| medium | 15 |
| low | 0 |

修正字段统计（仅对 corrected 计数，同一实例可涉及多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 34 |
| actor_role | 87 |
| action_key | 60 |
| consequence | 13 |
| stage | 13 |
| conditions | 72 |
| exceptions | 4 |
| time_scope | 3 |
| inherited_from | 33 |
| quote | 0 |
| table | 0 |

## 二、主要法律判断

1. **禁止与义务不得倒置。** 第8条“不得允许”原误为 permission；第40条第（二）项“允许他人借名”是吊销处罚情形，不是许可。
2. **处罚主体是受处罚者，不是处罚机关。** 第39—42条统一将无证经营者、对外劳务合作企业、其主要负责人作为 actor；商务主管部门、工商行政管理部门写入 consequence。第39条刑责继承无证经营条件，第40条列表项直接继承root-116，第41条吊销继承root-120，第42条罚款和列表项直接继承root-122。
3. **第10条是备用金用途规则。** 主干及四项不是“国家/劳务人员”的义务或责任，而是备用金支付范围；采用 other/未标明，保留“拒绝承担或者无力承担”的启用条件，分项继承root-30。该模型选择置信度为 medium，但避免明显错误主体。
4. **第13条例外合并。** root-42“但是……除外”没有独立行为，拒绝独立实例并并入root-41的 exceptions；root-41保留完整保险义务。
5. **第21条列表项是合同必备内容。** 十一项均由对外劳务合作企业承担“载明”义务，stage 统一为 general，不是劳务人员义务或履行阶段规则；各项直接继承root-59，不得串联继承。
6. **条件污染与错误继承。** 清除第12、22、25、33—36条等处从前款错抄的条件；第19、26、29、34、36、38条的后续动作补足真实上下文继承。
7. **通用责任后果不得充当动作残片。** 第29条第三款改为 liability/对外劳务合作企业/action=承担赔偿责任，隐瞒或虚假信息及权益不符合合同约定分别进入 conditions。
8. **阶段。** 行政处罚、第28—29条履约与赔偿、第37条违法公告使用 execution；第24条订约披露使用 pre_decision；其余一般管理、备案、合同内容义务使用 general。

## 三、拆分、合并与拒绝

- **拒绝1条**：`external-audit-ff8080816f3cbb3c016f41103e211490-a13-p0-root-42`，作为root-41的例外合并，不独立成规范。
- **不拒绝列表主干**：第10条备用金用途主干、第21条合同内容主干、第40条处罚主干、第42条责令改正主干均有实质规范内容，保留为父实例。
- **无需新增拆分**：第19条两个部门动作、第24条权利/义务、第35条权限/禁止、第42条罚款已由不同norm_id承载。第35条使馆三项职责、第36条两地政府职责因输入仅各有一行，保留复合action并在证据中说明；工程上可在后续版本拆成更细实例。
- **无需合并重复实例**：100个norm_id均唯一，quote虽在同一句中重复出现，但对应不同动作或主体，不是同规则重复。

## 四、逐条覆盖索引

下表列出全部100条；完整修正模板、适用条件、继承、证据和官方链接见同目录 `norm-c207.jsonl`。文档前缀统一为 `external-audit-ff8080816f3cbb3c016f41103e211490`。

| # | norm_id后缀 | 条 | verdict | 置信度 | 修正后模态/主体/阶段 | 证据摘要 |
|---:|---|---:|---|---|---|---|
| 1 | `a8-p0-root-25` | 8 | corrected | high | prohibition / 对外劳务合作企业 / general | 第8条是禁止企业允许他人借名组织劳务，原permission与“不得”相反；actor具体为对外劳务合作企业，action补回被截断的“允许” |
| 2 | `a8-p1-root-26` | 8 | corrected | high | prohibition / 任何单位和个人 / general | 第8条第二款禁止任何单位和个人以商务、旅游、留学等名义组织劳务；原actor=个人遗漏单位，应改为“任何单位和个人” |
| 3 | `a9-p0-root-27` | 9 | corrected | high | duty / 对外劳务合作企业 / general | 第9条规定企业缴存备用金义务；actor补为对外劳务合作企业，action去掉登记起算时限和简称说明，time_scope单列“自工商行政管理部门登记之日起5个工作日内” |
| 4 | `a9-p0-root-28` | 9 | corrected | high | permission / 对外劳务合作企业 / general | 第9条第二句是缴存方式的替代许可，不是无条件独立义务；action补宾语“备用金”，并继承root-27的300万元及时限语境 |
| 5 | `a9-p1-root-29` | 9 | corrected | high | duty / 负责审批的商务主管部门 / general | 第9条第二款公布义务主体是负责审批的商务主管部门；原actor=部门过泛，conditions重复主体应删除 |
| 6 | `a10-p0-root-30` | 10 | corrected | medium | other / 未标明 / general | 第10条主干规定备用金的法定用途，不是企业义务；保留other，actor改未标明，action去条号，“对外劳务合作企业拒绝承担或者无力承担”作为适用条件，分项继承本主干 |
| 7 | `a10-p1-一-31` | 10 | corrected | medium | other / 未标明 / general | 第10条第（一）项是备用金支付范围，不是“国家”的退还义务；actor改未标明，action保留服务费支付，conditions补备用金启用前提及企业违反国家规定收取 |
| 8 | `a10-p2-二-32` | 10 | corrected | medium | other / 未标明 / general | 第10条第（二）项是备用金支付范围；原duty/国家错把“依法或者按照约定”当作主体模态。改为other/未标明，conditions保留拒绝承担或无力承担及依法/约定应付两项要件 |
| 9 | `a10-p3-三-33` | 10 | corrected | medium | other / 未标明 / general | 第10条第（三）项是备用金可支付的赔偿费用，不是劳务人员的liability；原actor=人员、consequence整句均不当。改为other/未标明并继承备用金启用主干 |
| 10 | `a10-p4-四-34` | 10 | corrected | medium | other / 未标明 / general | 第10条第（四）项是备用金支付范围；原conditions仅“下列”丢失启用前提。改为other/未标明，conditions补拒绝承担/无力承担和发生突发事件 |
| 11 | `a10-p5-root-35` | 10 | corrected | high | duty / 对外劳务合作企业 / general | 第10条补足义务主体是企业；action去掉时限，conditions仅保留“备用金使用后”，time_scope单列20个工作日 |
| 12 | `a10-p6-root-36` | 10 | corrected | high | power / 国务院商务主管部门会同国务院财政部门 / general | 第10条末款是规则制定权限配置，应为power而非other；actor明确两部门，action仅保留制定具体办法，整句不再重复为条件 |
| 13 | `a11-p0-root-37` | 11 | confirmed_correct | high | 保持 prohibition / 企业 / general | 第11条prohibition、actor=企业、action_key及stage=general均与原文一致；无附加条件、例外或时限，quote与inventory span 0-40逐字一致，维持原实例。 |
| 14 | `a12-p0-root-38` | 12 | confirmed_correct | high | 保持 duty / 企业 / general | 第12条培训安排义务的duty、actor=企业、action_key及stage=general与原文一致；无附加条件或例外，quote与inventory span 0-80逐字一致，维持原实例。 |
| 15 | `a12-p0-root-39` | 12 | corrected | high | prohibition / 对外劳务合作企业 / general | 第12条第二句禁止未安排培训即组织劳务；原actor=人员错误，应为对外劳务合作企业，condition“未安排劳务人员接受培训”保留 |
| 16 | `a12-p1-root-40` | 12 | corrected | high | duty / 劳务人员 / general | 第12条第二款是劳务人员接受培训义务；原conditions“未安排劳务人员接受培训的”属于前句禁止条件，应清除 |
| 17 | `a13-p0-root-41` | 13 | corrected | high | duty / 对外劳务合作企业 / general | 第13条主干义务正确，但applicability遗漏同款但书；应将“与国外雇主约定由国外雇主购买”并入exceptions，避免孤立适用时过度扩张 |
| 18 | `a13-p0-root-42` | 13 | rejected | high | 拒绝并合并至root-41 exceptions | 第13条“但是……除外”只是root-41保险义务的例外，没有独立行为模态；拒绝独立实例，将该但书合并入root-41的exceptions并标exception |
| 19 | `a14-p0-root-43` | 14 | confirmed_correct | high | 保持 duty / 企业 / general | 第14条第一款duty、actor=企业、action_key及stage=general与原文一致；办理出境和协助国外手续完整，无额外条件或例外，quote与inventory span 0-51逐字一致。 |
| 20 | `a14-p1-root-44` | 14 | corrected | high | duty / 对外劳务合作企业 / general | 第14条第二款报告义务主体是对外劳务合作企业，不是“人员”；conditions去掉主体赘语，仅保留“对外劳务合作企业组织劳务人员出境后” |
| 21 | `a15-p0-root-45` | 15 | corrected | high | duty / 对外劳务合作企业、劳务人员 / general | 第15条第一款义务主体包括对外劳务合作企业和劳务人员，原actor=人员遗漏企业 |
| 22 | `a15-p1-root-46` | 15 | corrected | high | prohibition / 对外劳务合作企业、劳务人员 / general | 第15条第二款禁止主体同样包括企业和劳务人员，原actor=人员过窄 |
| 23 | `a16-p0-root-47` | 16 | confirmed_correct | high | 保持 duty / 企业 / general | 第16条第一款跟踪、协助、反映义务的duty、actor=企业、action_key及stage=general与原文一致，无附加条件或例外，quote与inventory span 0-75逐字一致。 |
| 24 | `a16-p1-root-48` | 16 | corrected | high | duty / 对外劳务合作企业 / general | 第16条第二款义务主体是对外劳务合作企业，不是劳务人员；conditions保留“向同一国家或者地区派出的劳务人员数量超过100人” |
| 25 | `a17-p0-root-49` | 17 | confirmed_correct | high | 保持 duty / 企业 / general | 第17条第一款duty、actor=企业、action_key=制定突发事件应急预案及stage=general均正确，无额外条件或例外，quote与inventory span 0-26逐字一致。 |
| 26 | `a17-p0-root-50` | 17 | corrected | high | duty / 对外劳务合作企业 / general | 第17条第二句义务主体是企业；conditions应仅保留“国外发生突发事件”，删除主体赘语 |
| 27 | `a18-p0-root-51` | 18 | corrected | high | duty / 对外劳务合作企业、劳务人员 / general | 第18条义务主体包括企业和劳务人员，原actor=人员遗漏企业；条件拆为突发事件和中国政府作出避险安排两项 |
| 28 | `a19-p0-root-52` | 19 | confirmed_correct | high | 保持 duty / 企业 / general | 第19条第一款duty、actor=企业、action_key、条件“停止开展对外劳务合作”及stage=general均与原文一致，quote与inventory span 0-71逐字一致。 |
| 29 | `a19-p0-root-53` | 19 | corrected | high | duty / 负责审批的商务主管部门 / general | 第19条第二句第一动作主体是负责审批的商务主管部门；原action尾部多拼“国务院商务主管部门”，conditions不应只重复主体，应保留停止合作这一安排方案语境并继承root-52 |
| 30 | `a19-p0-root-54` | 19 | corrected | high | duty / 国务院商务主管部门 / general | 第19条第二句第二动作主体是国务院商务主管部门；原conditions误用前一主体，应改为“负责审批的商务主管部门将安排方案报至国务院商务主管部门”并继承root-53 |
| 31 | `a20-p0-root-55` | 20 | corrected | high | right / 劳务人员 / general | 第20条投诉权主体是劳务人员，原actor=人员过泛；投诉对象违法行为应作为权利触发条件保留 |
| 32 | `a20-p0-root-56` | 20 | corrected | high | duty / 接受投诉的部门 / general | 第20条处理义务主体是接受投诉的部门；原conditions重复主体，应清除，动作和阶段正确 |
| 33 | `a21-p0-root-57` | 21 | confirmed_correct | high | 保持 duty / 企业 / general | 第21条第一款订立书面劳务合作合同义务的duty、actor=企业、action_key及stage=general正确，quote与inventory span 0-32逐字一致。 |
| 34 | `a21-p0-root-58` | 21 | confirmed_correct | high | 保持 prohibition / 企业 / general | 第21条第二句prohibition、actor=企业、action_key及条件“未与国外雇主订立书面劳务合作合同”正确，quote与inventory span 32-64逐字一致。 |
| 35 | `a21-p1-root-59` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第二款是合同必备内容总义务，不是仅有“下列”的条件占位；action去条号样赘语，conditions清除“下列”，并继承root-57的合同订立语境 |
| 36 | `a21-p2-一-60` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（一）项是劳务合作合同必备内容，不是劳务人员的other；改为duty/对外劳务合作企业，stage=general，直接继承root-59 |
| 37 | `a21-p3-二-61` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（二）项是合同必备内容；原other/人员及“下列”条件均不当，改为duty/对外劳务合作企业并继承root-59 |
| 38 | `a21-p4-三-62` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（三）项是合同必备内容；改为duty/对外劳务合作企业，conditions不再重复项文，继承root-59 |
| 39 | `a21-p5-四-63` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（四）项是合同订立时必备内容，不是execution阶段的社保缴纳义务；改为duty/对外劳务合作企业、stage=general并继承root-59 |
| 40 | `a21-p6-五-64` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（五）项是合同必备内容，不是履行阶段的独立劳动保护义务；改为duty/对外劳务合作企业、stage=general并继承root-59 |
| 41 | `a21-p7-六-65` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（六）项是合同必备内容；改为duty/对外劳务合作企业、stage=general并继承root-59 |
| 42 | `a21-p8-七-66` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（七）项是合同必备内容；改为duty/对外劳务合作企业、stage=general并继承root-59 |
| 43 | `a21-p9-八-67` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（八）项是合同必备内容；改为duty/对外劳务合作企业、stage=general并继承root-59 |
| 44 | `a21-p10-九-68` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（九）项是合同必备内容；改为duty/对外劳务合作企业、stage=general并继承root-59 |
| 45 | `a21-p11-十-69` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（十）项是合同必备内容；改为duty/对外劳务合作企业、stage=general并继承root-59 |
| 46 | `a21-p12-十一-70` | 21 | corrected | high | duty / 对外劳务合作企业 / general | 第21条第（十一）项是合同必备内容；改为duty/对外劳务合作企业、stage=general并继承root-59 |
| 47 | `a22-p0-root-71` | 22 | confirmed_correct | high | 保持 duty / 企业 / general | 第22条第一款事先了解义务的duty、actor=企业、action_key及stage=general正确，quote与inventory span 0-66逐字一致。 |
| 48 | `a22-p1-root-72` | 22 | corrected | medium | prohibition / 对外劳务合作企业 / general | 第22条第二款“只能与经批准的企业或者机构订立”是相对禁止，不是国家义务；actor改对外劳务合作企业，conditions保留所在国法律要求批准这一前提 |
| 49 | `a22-p2-root-73` | 22 | corrected | high | prohibition / 对外劳务合作企业 / general | 第22条第三款是独立禁止，不得继承第二款“所在国要求批准”的条件；原conditions污染应清除 |
| 50 | `a23-p0-root-74` | 23 | corrected | high | duty / 对外劳务合作企业 / general | 第23条第一款主干义务正确，但“除本条第二款规定的情形外”应进入exceptions，不能仅作positive条件；actor具体为对外劳务合作企业 |
| 51 | `a23-p0-root-75` | 23 | corrected | high | prohibition / 对外劳务合作企业 / general | 第23条第二句禁止主体是对外劳务合作企业，不是人员；conditions保留未订立书面服务合同，并补本条第二款例外 |
| 52 | `a23-p0-root-76` | 23 | corrected | high | duty / 对外劳务合作企业 / general | 第23条服务合同内容义务主体是企业；原conditions“未与劳务人员订立书面服务合同”属于前句禁止条件，应清除，补第二款例外并继承root-74 |
| 53 | `a23-p1-root-77` | 23 | corrected | high | duty / 对外劳务合作企业 / general | 第23条第二款劳动合同内容义务主体是对外劳务合作企业，不是人员；conditions保留“组织与其建立劳动关系的劳务人员赴国外工作” |
| 54 | `a23-p1-root-78` | 23 | corrected | high | prohibition / 对外劳务合作企业 / general | 第23条第二款末句禁止主体是对外劳务合作企业，不是人员；conditions保留未订立劳动合同 |
| 55 | `a24-p0-root-79` | 24 | corrected | high | duty / 对外劳务合作企业 / pre_decision | 第24条第一款告知提示义务主体是对外劳务合作企业，不是劳务人员；conditions保留订立服务合同或劳动合同时，stage=pre_decision正确 |
| 56 | `a24-p0-root-80` | 24 | corrected | high | prohibition / 对外劳务合作企业 / pre_decision | 第24条第一款后段禁止主体是对外劳务合作企业，不是人员；conditions保留订约语境 |
| 57 | `a24-p1-root-81` | 24 | corrected | high | right / 对外劳务合作企业 / pre_decision | 第24条第二款前段权利主体是企业；action删除尾部误拼的“劳务人员”，conditions改为订约语境而非前款告知义务 |
| 58 | `a24-p1-root-82` | 24 | corrected | high | duty / 劳务人员 / pre_decision | 第24条第二款后段是劳务人员如实说明义务；action补说明对象，conditions保留订约语境，stage=pre_decision |
| 59 | `a25-p0-root-83` | 25 | corrected | high | duty / 对外劳务合作企业 / general | 第25条第一款收费合规义务主体是对外劳务合作企业，不是人员；action补“收取服务费”，conditions仅保留向服务合同劳务人员收费 |
| 60 | `a25-p1-root-84` | 25 | corrected | high | prohibition / 对外劳务合作企业 / general | 第25条第二款是独立禁止；原conditions错抄第一款“向服务合同劳务人员收费”，应清除 |
| 61 | `a25-p2-root-85` | 25 | corrected | high | prohibition / 对外劳务合作企业 / general | 第25条第三款是独立禁止押金和财产担保；原conditions错抄第一款服务费条件，应清除 |
| 62 | `a26-p0-root-86` | 26 | confirmed_correct | high | 保持 duty / 企业 / general | 第26条第一款备案义务的duty、actor=企业、action_key、time_scope=10个工作日及stage=general正确，quote与inventory span 0-88逐字一致。 |
| 63 | `a26-p0-root-87` | 26 | corrected | high | duty / 负责审批的商务主管部门 / general | 第26条第二句上报义务主体是负责审批的商务主管部门；原actor=部门过泛，conditions重复主体应清除，并继承root-86的企业报备语境 |
| 64 | `a26-p1-root-88` | 26 | corrected | high | duty / 商务主管部门 / general | 第26条第二款补正义务主体是商务主管部门；conditions应只保留合同未载明必备事项，删除主体赘语 |
| 65 | `a27-p0-root-89` | 27 | confirmed_correct | high | 保持 duty / 企业 / general | 第27条协助订立劳动合同并保证条款一致的duty、actor=企业、action_key及stage=general正确，quote与inventory span 0-77逐字一致。 |
| 66 | `a28-p0-root-90` | 28 | corrected | high | duty / 对外劳务合作企业、劳务人员 / execution | 第28条履约义务主体包括企业和劳务人员，原actor=人员遗漏企业；stage=execution正确 |
| 67 | `a29-p0-root-91` | 29 | corrected | high | duty / 对外劳务合作企业 / execution | 第29条第一款前段义务主体是企业；conditions去掉主体赘语，仅保留权益不符合合同约定 |
| 68 | `a29-p0-root-92` | 29 | corrected | high | right / 劳务人员 / execution | 第29条第一款中段权利主体是劳务人员；conditions“未得到应有赔偿”正确，补继承root-91的合同权益维护语境 |
| 69 | `a29-p0-root-93` | 29 | corrected | high | permission / 劳务人员 / execution | 第29条第一款后段直接求偿权限主体是劳务人员；conditions保留企业不协助向国外雇主要求赔偿，补继承root-91 |
| 70 | `a29-p1-root-94` | 29 | corrected | high | duty / 对外劳务合作企业 / execution | 第29条第二款义务主体是企业；conditions去掉主体赘语，仅保留权益不符合用工项目所在国家或地区法律规定 |
| 71 | `a29-p2-root-95` | 29 | corrected | high | liability / 对外劳务合作企业 / execution | 第29条第三款赔偿责任主体是企业；通用后果“承担赔偿责任”应进入action/consequence，不得拼成“赔偿·因……”残片；conditions拆为隐瞒/虚假信息等原因和权益不符合合同约定两项 |
| 72 | `a30-p0-root-96` | 30 | corrected | medium | duty / 国务院商务主管部门会同国务院有关部门 / general | 第30条是国务院商务主管部门会同有关部门的职责义务，不是无主体other；actor具体化，action去条号并保留建立制度和无偿信息服务 |
| 73 | `a31-p0-root-97` | 31 | corrected | medium | duty / 国务院商务主管部门会同国务院有关部门 / general | 第31条前段是风险监测评估及发布预警职责，应为duty而非procedure；actor具体化，conditions不再重复整句 |
| 74 | `a31-p0-root-98` | 31 | corrected | high | prohibition / 对外劳务合作企业 / general | 第31条后段禁止主体是企业；conditions去掉主体赘语，仅保留安全状况难以保障劳务人员人身安全 |
| 75 | `a32-p0-root-99` | 32 | corrected | medium | duty / 国务院商务主管部门会同国务院统计部门 / general | 第32条是统计职责，应为duty而非other；actor明确国务院商务主管部门会同国务院统计部门，conditions清除整句重复 |
| 76 | `a33-p0-root-100` | 33 | corrected | medium | other / 国家财政 / general | 第33条前段是国家财政支持条款，未创设可特定化的个人义务；保留other，actor由“国家”具体为“国家财政”，action去条号，conditions清除整句重复 |
| 77 | `a33-p1-root-101` | 33 | corrected | high | duty / 国务院商务主管部门会同国务院人力资源社会保障部门 / general | 第33条第二款指导监督义务主体是国务院商务主管部门会同国务院人力资源社会保障部门；原conditions错抄前段财政支持，应清除 |
| 78 | `a34-p0-root-102` | 34 | corrected | medium | duty / 县级以上地方人民政府 / general | 第34条第一款是地方政府组织建立服务平台的职责，duty比procedure准确；conditions保留实际国情和国务院有关部门规定两项前提，action去条号 |
| 79 | `a34-p1-root-103` | 34 | corrected | high | duty / 国务院商务主管部门会同国务院有关部门 / general | 第34条第二款指导监督义务主体是国务院商务主管部门会同国务院有关部门；原conditions错抄前款整句，应清除并继承root-102 |
| 80 | `a35-p0-root-104` | 35 | corrected | medium | duty / 中国驻外使馆、领馆 / general | 第35条第一款主体是中国驻外使馆、领馆，不是企业；modality=duty，action保留协助、维权、通报三项职责，发现违法行为仅作为通报动作的内部条件，避免误限全句 |
| 81 | `a35-p1-root-105` | 35 | corrected | high | permission / 劳务人员 / general | 第35条第二款前段权限主体是劳务人员；原conditions错抄使馆职责前款，应清除 |
| 82 | `a35-p1-root-106` | 35 | corrected | high | prohibition / 劳务人员 / general | 第35条第二款后段禁止主体是劳务人员；原conditions错抄使馆职责前款，应清除 |
| 83 | `a36-p0-root-107` | 36 | corrected | high | duty / 国务院有关部门、有关县级以上地方人民政府 / general | 第36条第一款义务主体包括国务院有关部门和有关县级以上地方人民政府，原actor=国务院过窄；action去连接词拼接即可 |
| 84 | `a36-p1-root-108` | 36 | corrected | medium | duty / 组织劳务人员赴国外工作的单位或者个人所在地的省、自治区、直辖市人民政府；劳务人员户籍所在地的省、自治区、直辖市人民政府 / general | 第36条第二款是两地政府应急处置职责分配，不是“组织”的other；actor分别列负责政府和配合政府，action对应“负责；予以配合” |
| 85 | `a36-p2-root-109` | 36 | corrected | high | duty / 中国驻外使馆、领馆 / general | 第36条第三款协助处置义务主体是中国驻外使馆、领馆，不是“组织”；conditions错抄前款应清除，并继承root-108的应急处置语境 |
| 86 | `a37-p0-root-110` | 37 | corrected | medium | duty / 国务院商务主管部门会同国务院有关部门 / execution | 第37条是信用记录和公告职责，duty比procedure准确；actor具体化，conditions清除整句重复，stage=execution体现违法后公告 |
| 87 | `a38-p0-root-111` | 38 | corrected | high | right / 任何单位和个人 / general | 第38条第一款举报权主体是任何单位和个人，原actor=个人遗漏单位；conditions保留举报对象违法行为，去掉主体赘语 |
| 88 | `a38-p0-root-112` | 38 | corrected | high | duty / 接到举报的部门 / general | 第38条第二句处理义务主体是接到举报的部门；conditions重复主体应清除，并继承root-111的举报语境 |
| 89 | `a38-p1-root-113` | 38 | corrected | medium | duty / 国务院商务主管部门会同国务院公安、工商行政管理等有关部门 / general | 第38条第二款是相关管理制度建设职责，应为duty；actor具体化，conditions清除整句重复 |
| 90 | `a39-p0-root-114` | 39 | corrected | high | penalty / 未依法取得对外劳务合作经营资格从事对外劳务合作的单位或者个人 / execution | 第39条前段是行政处罚，不是处罚机关的procedure；actor应是无证从事经营者，action/consequence保留提请查处取缔，conditions保留无证经营，stage=execution |
| 91 | `a39-p0-root-115` | 39 | corrected | high | liability / 未依法取得对外劳务合作经营资格从事对外劳务合作的单位或者个人 / execution | 第39条后段刑事责任主体是无证从事经营者，不是“部门”；conditions补无证经营和构成犯罪，继承root-114，stage=execution |
| 92 | `a40-p0-root-116` | 40 | corrected | high | penalty / 对外劳务合作企业 / execution | 第40条主干是吊销和没收处罚，actor=企业正确；action去条号并仅保留处罚内容，处罚机关写入consequence，conditions保留“有下列情形之一” |
| 93 | `a40-p1-一-117` | 40 | corrected | high | penalty / 对外劳务合作企业 / execution | 第40条第（一）项是吊销处罚的具体违法情形，不是other；actor=对外劳务合作企业，conditions改为以商务旅游留学名义组织劳务，继承root-116 |
| 94 | `a40-p2-二-118` | 40 | corrected | high | penalty / 对外劳务合作企业 / execution | 第40条第（二）项是吊销处罚情形，不是允许他人的permission；actor=对外劳务合作企业，conditions改为允许他人借名组织劳务，继承root-116 |
| 95 | `a40-p3-三-119` | 40 | corrected | high | penalty / 对外劳务合作企业 / execution | 第40条第（三）项是吊销处罚情形，不是other；actor=对外劳务合作企业，conditions改为组织赌博色情相关工作，继承root-116 |
| 96 | `a41-p0-root-120` | 41 | corrected | high | penalty / 对外劳务合作企业 / execution | 第41条前段是未缴存或补足备用金的行政处罚，应为penalty而非procedure；actor=企业，action仅保留责令改正，机关写入consequence，stage=execution |
| 97 | `a41-p0-root-121` | 41 | corrected | high | penalty / 对外劳务合作企业 / execution | 第41条后段是拒不改正后的吊销处罚，不是other；conditions补未缴存/补足和拒不改正，继承root-120，stage=execution |
| 98 | `a42-p0-root-122` | 42 | corrected | high | penalty / 对外劳务合作企业 / execution | 第42条主干是列举违法情形的责令改正处罚，应为penalty而非procedure；actor=企业，action仅保留责令改正，stage=execution |
| 99 | `a42-p0-root-123` | 42 | corrected | high | penalty / 对外劳务合作企业；其主要负责人 / execution | 第42条后段是拒不改正后的罚款，actor同时包括企业和其主要负责人；conditions补“有下列情形之一”和“拒不改正”，继承root-122，stage=execution |
| 100 | `a42-p1-一-124` | 42 | corrected | high | penalty / 对外劳务合作企业 / execution | 第42条第（一）项是责令改正的具体违法情形，不是人员other；actor=对外劳务合作企业，conditions恢复未安排培训即组织劳务，直接继承root-122而非罚款档root-123 |

## 五、校验与边界

- 输出 JSONL 100行、100个唯一norm_id，顺序与输入一致；corrected 行均含完整 corrected_template 与 corrected_applicability；confirmed_correct/rejected 行的修正模板与适用性为 null。
- 所有 corrected_inherited_from 均指向本切片已存在的父实例；未修改 inventory、黄金集、源码或 normalized 数据。
- 本报告仅复核仓内 normalized 版本（version=2026-12-10）的条文语义，不对后续修法或未抽取条文作推断。
