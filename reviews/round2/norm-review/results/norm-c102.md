# norm-c102 法律规范实例逐条复核报告

## 一、范围与核对方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c102.jsonl` 全部 **100/100** 个实例，norm_id 为 `criminal-law-2009-a43-p0-root-101` 至 `criminal-law-2009-a81-p0-root-200`，覆盖《中华人民共和国刑法》第43—81条。
- 逐条对照 `data/normalized/criminal-law-2009.json` 的条文、`data/semantic/inventory_v2.json` 的同名实例及 span，并读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。
- 版本提示：仓内 normalized 文档为 **2009 年版本**，`official_status=已修改`；本报告只复核该版本文本，不把后续修正内容倒灌入 2009 年实例，也不对未分配的现行版本条文作裁决。
- 官方文本来源：国家法律法规数据库 [criminal-law-2009](<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=2c909fdd678bf17901678bf6922504bf>)。
- 紧凑切片把 inventory 的 conditions/exceptions 对象压成文本；98 条形式差异均属序列化差异。100 条原引文都能在对应 normalized 条文中逐字找到，全部 `region=main`、`table={}`。

## 二、裁决统计

| 项目 | 数量 |
|---|---:|
| confirmed_correct | 3 |
| corrected | 95 |
| rejected | 2 |
| needs_legal_review | 0 |
| 合计 | 100 |

| 置信度 | 数量 |
|---|---:|
| high | 95 |
| medium | 5 |
| low | 0 |

## 三、主要系统性问题

1. **主体错认**：公安机关/犯罪分子/人民法院混用；第43条回家与报酬、第59条没收财产、第66条特殊累犯、第75条缓刑义务、第77条撤销缓刑、第79条减刑建议等均出现对象、规范来源或受理机关冒充行为主体。
2. **动作残片与条号污染**：多个 action_key 以“第X条”开头，或仅截取“执行的财产”“下列”“一……”等片段；本报告均改为可独立执行或可独立识别的动作。
3. **模态误判**：第48条同一“可以”许可被重复抽出 duty；第53条“应当随时追缴”被误作 permission；第54条权利范围定义、第64—66条认定规则、第75条列举义务、第78条重大立功情形需要改为 definition/effect/duty。
4. **条件、例外与期间丢失**：第45、55、69、73条的但书未进入 exceptions；第63条特殊减轻把累积条件误作例外；第81条漏掉二分之一执行门槛及同款特殊情形例外。
5. **阶段混淆**：刑期起算、缓刑考验、附加刑执行等多被“判决”一词误触发为 decision；本报告对裁判裁量使用 decision，对刑罚执行与执行期间起算使用 execution。
6. **继承链错误**：第54、75、78条并列列举项错误继承兄弟项；第65条出现自继承；本报告改为直接继承各条主干，且无自引用。
7. **复合规范**：第76条一行同时承载考察/配合程序与期满不再执行效果；已在 corrected_template/consequence 中完整保留，并建议工程实现时再拆为两条。

## 四、确认与拒绝

- `confirmed_correct`（3）：root-127（灾祸困难酌情减少或免除罚金）、root-170（已执行刑期计入新判决刑期）、root-186（执行期间可以减刑）。
- `rejected`（2）：root-112（与 root-113 同 span 的重复 duty，原句只有许可）、root-125（与 root-126 同 span 的重复 permission，原句是应当追缴）。
- `needs_legal_review`（0）：全部实体法问题可依 2009 年 normalized 文本确定；medium 主要表示原文省略主体的补足或第76条复合规范的承载口径。

## 五、逐条复核索引

> 完整 `corrected_template`、`corrected_applicability`、`corrected_quote`、继承、证据与官方链接见同目录 `norm-c102.jsonl`。下表覆盖全部100条，顺序与输入一致。

| # | norm_id | 条 | verdict | 置信度 | 关键判断 |
|---:|---|---:|---|---|---|
| 1 | `criminal-law-2009-a43-p0-root-101` | 43 | corrected | high | 这是拘役执行场所与执行机关的配置规则，不是无动作的 other；条件只保留被判处拘役，删除条号及整句自指。 |
| 2 | `criminal-law-2009-a43-p1-root-102` | 43 | corrected | high | “可以回家”的权利主体是被判处拘役的犯罪分子，不是公安机关；补足执行期间、主体和每月频次，并继承第43条拘役执行主干。 |
| 3 | `criminal-law-2009-a43-p1-root-103` | 43 | corrected | high | 原模态、给付动作与执行阶段正确，但条件漏掉报酬领取的被判处拘役者，且未继承前句拘役执行语境。 |
| 4 | `criminal-law-2009-a44-p0-root-104` | 44 | corrected | medium | 这是刑期起算的法律效果，不是条号式 other；主体为受刑人，阶段属刑罚执行而非判决作出。 |
| 5 | `criminal-law-2009-a44-p0-root-105` | 44 | corrected | high | 先行羁押折抵是第44条刑期起算效果的延续；补明折抵对象为拘役刑期，保留一日对一日和继承关系。 |
| 6 | `criminal-law-2009-a45-p0-root-106` | 45 | corrected | high | 本条定义有期徒刑的一般期限区间；“除……外”应进入例外而不是正面条件，原 exceptions 为空。 |
| 7 | `criminal-law-2009-a46-p0-root-107` | 46 | corrected | medium | 本条配置有期徒刑、无期徒刑的执行场所；原文省略执行主体，按上下文补为刑罚执行机关，不把执行对象当主体。 |
| 8 | `criminal-law-2009-a46-p0-root-108` | 46 | corrected | high | 劳动义务主体是符合前句范围且有劳动能力的犯罪分子，不是未标明；保留 duty 和执行阶段。 |
| 9 | `criminal-law-2009-a47-p0-root-109` | 47 | corrected | medium | 刑期起算属执行阶段法律效果；主体为受刑人，原 decision 阶段由“判决”一词误触发。 |
| 10 | `criminal-law-2009-a47-p0-root-110` | 47 | corrected | high | 补明折抵对象为有期徒刑刑期，作为第47条起算效果的延续，并保留一日对一日。 |
| 11 | `criminal-law-2009-a48-p0-root-111` | 48 | corrected | high | 这是死刑适用的实质边界，不是 procedure；删除条号，阶段为死刑裁量。 |
| 12 | `criminal-law-2009-a48-p0-root-112` | 48 | rejected | high | 本句唯一的规范模态是“可以”判处死刑并宣告缓期二年执行，并不存在独立 duty；root-112 与 root-113 同 span、同引文，动作还被截成“如果不是”，故拒绝该重复误判，完整许可由 root-113 承载。 |
| 13 | `criminal-law-2009-a48-p0-root-113` | 48 | corrected | high | 许可主体是量刑的人民法院；两项累积条件应完整保留，阶段由执行改为裁判，继承第48条死刑适用边界。 |
| 14 | `criminal-law-2009-a48-p1-root-114` | 48 | corrected | high | 义务主体是作出死刑判决的人民法院；最高人民法院自行判决是但书例外，应从条件移至 exceptions。 |
| 15 | `criminal-law-2009-a48-p1-root-115` | 48 | corrected | high | 本条配置死刑缓期执行的判决、核准权限，主体应具体为高级人民法院，不能仅写泛称人民法院。 |
| 16 | `criminal-law-2009-a49-p0-root-116` | 49 | corrected | high | 这是死刑适用的身份排除，不是 procedure；两类主体为择一关系，合成一个条件，禁止动作明确为适用死刑。 |
| 17 | `criminal-law-2009-a50-p0-root-117` | 50 | corrected | high | 无故意犯罪时二年期满减为无期徒刑是执行阶段法律效果；补足死刑缓期执行主体，不把整句重复为条件。 |
| 18 | `criminal-law-2009-a50-p0-root-118` | 50 | corrected | high | 重大立功分支应继承死刑缓期执行语境；保留二年等待期和十五年以下、二十年以下区间，阶段为执行。 |
| 19 | `criminal-law-2009-a50-p0-root-119` | 50 | corrected | high | 本句是故意犯罪查证属实后经最高人民法院核准执行死刑的程序；补足缓期执行期间这一前提，避免把一般故意犯罪直接纳入。 |
| 20 | `criminal-law-2009-a51-p0-root-120` | 51 | corrected | medium | 这是死刑缓期执行期间的起算效果，主体为受刑人；原 decision 阶段应改为执行。 |
| 21 | `criminal-law-2009-a51-p0-root-121` | 51 | corrected | high | 补明主体为因缓期执行减为有期徒刑的人；本条是刑期起算效果，不是无主体的 other。 |
| 22 | `criminal-law-2009-a52-p0-root-122` | 52 | corrected | high | 决定罚金数额是裁判机关的刑罚裁量义务；补入判处罚金前提，阶段由 general 改为 decision。 |
| 23 | `criminal-law-2009-a53-p0-root-123` | 53 | corrected | high | 本条设定罚金缴纳义务，主体为被判处罚金的犯罪分子；补足缴纳动作和判决指定期限。 |
| 24 | `criminal-law-2009-a53-p0-root-124` | 53 | corrected | high | 期满不缴纳的后果是强制缴纳，义务主体为采取强制措施的人民法院；保留执行阶段并继承罚金缴纳主干。 |
| 25 | `criminal-law-2009-a53-p0-root-125` | 53 | rejected | high | 原文明文使用“应当随时追缴”，不存在“可以”许可；root-125 与 root-126 同 span、同引文，且动作键只是“执行的财产”，故拒绝该重复误判，完整 duty 由 root-126 承载。 |
| 26 | `criminal-law-2009-a53-p0-root-126` | 53 | corrected | high | 保留正确 duty，补足不能全部缴纳与发现可执行财产两项累积条件，并明确追缴对象为罚金。 |
| 27 | `criminal-law-2009-a53-p0-root-127` | 53 | confirmed_correct | high | 原文“可以酌情减少或者免除”是人民法院在遭遇不能抗拒灾祸且缴纳确有困难时的执行阶段许可；权限主体、动作、完整条件、空例外、空期间、空继承及引文均正确。 |
| 28 | `criminal-law-2009-a54-p0-root-128` | 54 | corrected | high | 这是剥夺政治权利范围的定义主干，不是 other；“下列”不是适用条件，删除该残片条件。 |
| 29 | `criminal-law-2009-a54-p1-一-129` | 54 | corrected | high | 本项定义剥夺政治权利包含选举权和被选举权；去除项号动作，直接继承第54条定义主干。 |
| 30 | `criminal-law-2009-a54-p2-二-130` | 54 | corrected | high | 本项是第二项权利范围定义；原继承兄弟项 root-129 错误，应直接继承 root-128，且整句不应重复为条件。 |
| 31 | `criminal-law-2009-a54-p3-三-131` | 54 | corrected | high | 本项定义担任国家机关职务权利被剥夺；国家是职务所在而非义务主体，原主体错误且缺继承。 |
| 32 | `criminal-law-2009-a54-p4-四-132` | 54 | corrected | high | 本项定义担任特定国有单位及人民团体领导职务的权利；公司不是规范主体，应直接继承定义主干。 |
| 33 | `criminal-law-2009-a55-p0-root-133` | 55 | corrected | high | 本条定义一般期限区间；第57条终身剥夺是例外，原 exceptions 为空，时间口径应保留上下限。 |
| 34 | `criminal-law-2009-a55-p1-root-134` | 55 | corrected | high | 这是管制附加剥夺政治权利的期限与执行法律效果；补明受刑主体，保留同时执行。 |
| 35 | `criminal-law-2009-a56-p0-root-135` | 56 | corrected | high | 附加剥夺政治权利是量刑义务，主体是人民法院而不是国家；阶段为刑罚裁量。 |
| 36 | `criminal-law-2009-a56-p0-root-136` | 56 | corrected | high | “可以”是对严重破坏社会秩序犯罪分子的量刑许可，主体为人民法院，不是国家；阶段改为 decision。 |
| 37 | `criminal-law-2009-a56-p1-root-137` | 56 | corrected | high | 这是独立适用剥夺政治权利的裁判指引；主体为人民法院，删除条号式动作并保留分则适用程序。 |
| 38 | `criminal-law-2009-a57-p0-root-138` | 57 | corrected | high | 原 duty 与条件正确，但主体应明确为量刑人民法院，阶段为 decision，且终身必须进入 time_scope。 |
| 39 | `criminal-law-2009-a57-p1-root-139` | 57 | corrected | high | 减刑时变更附加剥夺政治权利期限是执行阶段义务；保留两种择一变刑情形和三年以上十年以下区间。 |
| 40 | `criminal-law-2009-a58-p0-root-140` | 58 | corrected | high | 这是附加剥夺政治权利刑期的起算效果；两种起算点为择一关系，主体为被附加剥夺政治权利的人。 |
| 41 | `criminal-law-2009-a58-p0-root-141` | 58 | corrected | high | 本条确定剥夺政治权利效力及于主刑执行期间，属法律效果；补明时间范围并继承第58条起算规则。 |
| 42 | `criminal-law-2009-a58-p1-root-142` | 58 | corrected | high | 义务主体是被剥夺政治权利的犯罪分子，不是未标明；动作完整，保留执行期间。 |
| 43 | `criminal-law-2009-a58-p1-root-143` | 58 | corrected | high | 禁止主体与执行期间应延续前句；原 prohibition 正确，但主体未标明且只继承 root-142 尚可，补明主体。 |
| 44 | `criminal-law-2009-a59-p0-root-144` | 59 | corrected | high | 本条定义没收财产的范围，不是 penalty；个人是财产归属限定而非义务主体，原 consequence 重复整句应删除。 |
| 45 | `criminal-law-2009-a59-p0-root-145` | 59 | corrected | high | 保留生活费用是没收全部财产时的义务，主体为人民法院；个人不是规范主体，继承第59条范围定义。 |
| 46 | `criminal-law-2009-a59-p1-root-146` | 59 | corrected | high | 禁止没收家属财产是裁判阶段的排除规则，主体为人民法院；个人不是规范主体。 |
| 47 | `criminal-law-2009-a60-p0-root-147` | 60 | corrected | high | 偿还义务主体应明确为人民法院；三项累积条件分别保留债务时点、财产偿还必要性与债权人请求。 |
| 48 | `criminal-law-2009-a61-p0-root-148` | 61 | corrected | high | 量刑主体是人民法院，阶段为 decision；动作应完整承载事实、性质、情节、危害程度及法律依据。 |
| 49 | `criminal-law-2009-a62-p0-root-149` | 62 | corrected | high | 原 duty、动作与条件正确；补明量刑主体人民法院，并将 general 改为 decision。 |
| 50 | `criminal-law-2009-a63-p0-root-150` | 63 | corrected | high | 原 duty、动作与条件正确；补明量刑主体人民法院，并将 general 改为 decision。 |
| 51 | `criminal-law-2009-a63-p1-root-151` | 63 | corrected | high | 这是无法定减轻情节时的特殊量刑许可；三项为累积条件，不是但书例外，原 exceptions 重复整句应清空，并继承第63条一般减轻规则。 |
| 52 | `criminal-law-2009-a64-p0-root-152` | 64 | corrected | high | 追缴或责令退赔是裁判机关对违法所得财物的处理义务；阶段为量刑裁判而非 general。 |
| 53 | `criminal-law-2009-a64-p0-root-153` | 64 | corrected | high | 返还合法财产是裁判阶段的处理义务；补明主体人民法院，阶段由 general 改为 decision。 |
| 54 | `criminal-law-2009-a64-p0-root-154` | 64 | corrected | high | 没收义务主体为人民法院；与返还被害财产是并列处理规则，不应继承 root-153，阶段为 decision。 |
| 55 | `criminal-law-2009-a64-p0-root-155` | 64 | corrected | high | 本条同时含上缴国库效果与禁止挪用、自行处理；以禁止为模态，上缴效果放入 consequence，主体为执行机关。 |
| 56 | `criminal-law-2009-a65-p0-root-156` | 65 | corrected | high | 本实例只承载累犯构成认定，与 root-157 的从重处罚后果分开；原自继承必须删除，四项构成要件和过失犯罪例外完整保留。 |
| 57 | `criminal-law-2009-a65-p0-root-157` | 65 | corrected | high | 从重处罚是量刑义务，主体为人民法院；动作键删除但书，累犯构成由条件承载，过失犯罪例外完整保留。 |
| 58 | `criminal-law-2009-a65-p1-root-158` | 65 | corrected | high | 本条是累犯期限的起算效果；主体为被假释者，时间口径应明确为假释期满之日。 |
| 59 | `criminal-law-2009-a66-p0-root-159` | 66 | corrected | high | 本条是特殊累犯认定，不是国家行为；补足三项要件和任何时候，不设五年期限限制。 |
| 60 | `criminal-law-2009-a67-p0-root-160` | 67 | corrected | high | 本条定义自首，不是 other；两项构成要件分别进入条件，删除条号式动作。 |
| 61 | `criminal-law-2009-a67-p0-root-161` | 67 | corrected | high | 自首后的从轻、减轻是量刑许可，主体为人民法院；补明 decision 阶段并继承自首定义。 |
| 62 | `criminal-law-2009-a67-p0-root-162` | 67 | corrected | high | 犯罪较轻时免除处罚是量刑许可；补明主体与 decision 阶段，并继承自首处罚主干。 |
| 63 | `criminal-law-2009-a67-p1-root-163` | 67 | corrected | high | 司法机关是供述对象而非规范主体；主体为三类人员，阶段为自首认定/量刑，不是 execution。 |
| 64 | `criminal-law-2009-a68-p0-root-164` | 68 | corrected | high | 立功后的从轻、减轻是量刑许可；主体为人民法院，两种立功方式为择一关系，保留完整条件。 |
| 65 | `criminal-law-2009-a68-p0-root-165` | 68 | corrected | high | 重大立功分支是量刑许可；补明主体与 decision 阶段，并继承第68条立功处罚主干。 |
| 66 | `criminal-law-2009-a68-p1-root-166` | 68 | corrected | high | 自首与重大立功同时具备时应当减轻或免除；两项累积条件分别保留，并同时继承自首与重大立功规则。 |
| 67 | `criminal-law-2009-a69-p0-root-167` | 69 | corrected | high | 数罪并罚是裁判义务；死刑、无期徒刑排除及三类刑种上限均为但书限制，应移入 exceptions，主规则 priority 不再标 exception。 |
| 68 | `criminal-law-2009-a69-p1-root-168` | 69 | corrected | high | “附加刑仍须执行”是执行义务，不是 other；补足完整条件，主体为执行机关。 |
| 69 | `criminal-law-2009-a70-p0-root-169` | 70 | corrected | high | 漏罪并罚是裁判义务；三项时间及漏罪条件分别保留，明确主体人民法院。 |
| 70 | `criminal-law-2009-a70-p0-root-170` | 70 | confirmed_correct | high | 原文省略义务主体，保留未标明并由继承 root-169 提供漏罪并罚上下文；duty、计算动作、已经执行的刑期条件、decision 阶段、空例外/期间及引文均正确。 |
| 71 | `criminal-law-2009-a71-p0-root-171` | 71 | corrected | high | 新罪并罚是裁判义务；补明主体人民法院，并完整保留三项时间与再犯罪要件。 |
| 72 | `criminal-law-2009-a72-p0-root-172` | 72 | corrected | high | 宣告缓刑是裁判许可，主体为人民法院；三项累积条件分别保留，阶段由 general 改为 decision。 |
| 73 | `criminal-law-2009-a72-p1-root-173` | 72 | corrected | high | 附加刑不因缓刑而免除，属执行义务；原 other 与截断条件应修正，主体补为执行机关。 |
| 74 | `criminal-law-2009-a73-p0-root-174` | 73 | corrected | high | 本条确定拘役缓刑考验期限；主体为被宣告缓刑者，二个月为下限约束，阶段为裁判，主规则 priority 不应标 exception。 |
| 75 | `criminal-law-2009-a73-p1-root-175` | 73 | corrected | high | 本条与第73条前款并列，不应继承兄弟项 root-174；保留一年下限，阶段改为裁判。 |
| 76 | `criminal-law-2009-a73-p2-root-176` | 73 | corrected | high | 缓刑考验期限起算同时适用于拘役与有期徒刑；原条件错误复制 root-175，应清空并继承两个并列期限规则。 |
| 77 | `criminal-law-2009-a74-p0-root-177` | 74 | corrected | high | 本条排除累犯适用缓刑，禁止主体为人民法院；原 procedure、空条件和 general 阶段均需修正。 |
| 78 | `criminal-law-2009-a75-p0-root-178` | 75 | corrected | high | 本条是缓刑考验期间遵守监管规定的义务主干；“下列”不是可执行条件，主体应明确为被宣告缓刑的犯罪分子。 |
| 79 | `criminal-law-2009-a75-p1-一-179` | 75 | corrected | high | 本项是遵守法律、行政法规并服从监督的义务；法律不是主体，原 other 错误，直接缓刑义务主干。 |
| 80 | `criminal-law-2009-a75-p2-二-180` | 75 | corrected | high | 本项是活动报告义务，不是 procedure；主体为被宣告缓刑者，考察机关是规定发布者，直接继承主干。 |
| 81 | `criminal-law-2009-a75-p3-三-181` | 75 | corrected | high | 本项是会客规定遵守义务；法律不是主体，原 other 错误，直接继承缓刑义务主干。 |
| 82 | `criminal-law-2009-a75-p4-四-182` | 75 | corrected | high | 离开或迁居的报批义务主体为被宣告缓刑者；法律不是主体，阶段为缓刑执行而非 general。 |
| 83 | `criminal-law-2009-a76-p0-root-183` | 76 | corrected | medium | 原实例把考察、单位配合和期满不再执行效果压成一个长动作；本行以考察程序为主干、以 consequence 保留期满效果，工程实现时应再拆为考察/配合与期满效果两条。 |
| 84 | `criminal-law-2009-a77-p0-root-184` | 77 | corrected | high | 撤销缓刑并对新罪、漏罪重新量刑是裁判义务；补明主体人民法院，三项要件分别保留。 |
| 85 | `criminal-law-2009-a77-p1-root-185` | 77 | corrected | high | 部门是监管规范来源而非义务主体；主体应为人民法院，阶段为撤销缓刑的裁判，四项要件完整保留。 |
| 86 | `criminal-law-2009-a78-p0-root-186` | 78 | confirmed_correct | high | “可以减刑”是执行期间的许可；原文未明示许可主体，保留未标明不会误认对象，主体范围、执行期间、悔改或立功条件、execution 阶段、空例外/期间及引文均正确。 |
| 87 | `criminal-law-2009-a78-p0-root-187` | 78 | corrected | high | 重大立功时应当减刑；原条件仅“下列”过残，补足完整条件并继承第78条减刑许可主干。 |
| 88 | `criminal-law-2009-a78-p1-一-188` | 78 | corrected | high | 本项不是独立动作，而是重大立功情形；扩展为应当减刑，直接继承 root-187，不再继承兄弟项。 |
| 89 | `criminal-law-2009-a78-p2-二-189` | 78 | corrected | high | 本项定义重大立功情形；动作应为减刑，查证属实条件保留，直接继承 root-187。 |
| 90 | `criminal-law-2009-a78-p3-三-190` | 78 | corrected | high | 本项是重大立功情形；去除项号，扩展为应当减刑并直接继承 root-187。 |
| 91 | `criminal-law-2009-a78-p4-四-191` | 78 | corrected | high | 本项是重大立功情形；去除项号，扩展为应当减刑并直接继承 root-187。 |
| 92 | `criminal-law-2009-a78-p5-五-192` | 78 | corrected | high | 本项是重大立功情形；完整保留抗灾或排事故及突出表现条件，直接继承 root-187。 |
| 93 | `criminal-law-2009-a78-p6-六-193` | 78 | corrected | high | 国家、社会是贡献对象而非义务主体；本项应扩展为应当减刑，并补上对 root-187 的继承。 |
| 94 | `criminal-law-2009-a78-p7-root-194` | 78 | corrected | high | 本条是减刑后实际执行刑期的下限效果；国家不是主体，保留二分之一比例并继承第78条减刑主干。 |
| 95 | `criminal-law-2009-a78-p7-root-195` | 78 | corrected | high | 本条是无期徒刑减刑后的实际执行下限；国家不是主体，十年进入 time_scope，并继承减刑主干。 |
| 96 | `criminal-law-2009-a79-p0-root-196` | 79 | corrected | high | 提出减刑建议书的主体是执行机关，人民法院是受案机关；原 actor_role 错把受理机关当行为主体。 |
| 97 | `criminal-law-2009-a79-p0-root-197` | 79 | corrected | high | 原条件错误复制减刑建议程序；应保留悔改或立功事实这一裁定条件，并继承执行机关提出建议的主干。 |
| 98 | `criminal-law-2009-a79-p0-root-198` | 79 | corrected | high | 禁止非经法定程序减刑正确；将条件极性标为 negative，并继承第79条减刑裁判程序，避免把禁止条件当正面事实。 |
| 99 | `criminal-law-2009-a80-p0-root-199` | 80 | corrected | high | 本条是减刑裁定后的刑期起算效果；补明受刑主体、起算时间，并继承第79条减刑裁判程序。 |
| 100 | `criminal-law-2009-a81-p0-root-200` | 81 | corrected | high | 假释许可主体为人民法院；补足二分之一与十年两档择一执行门槛、行为条件和不再危害社会条件，并吸收同款特殊情形例外。corrected_quote 扩展至同款第二句；第二款不得假释的排除不在本切片。 |

## 六、校验与边界

- JSONL 共 100 行，100 个唯一 norm_id，顺序与输入 101—200 完全一致；每条均含要求的 9 个字段。
- 95 个 corrected 行均有完整 corrected_template 与 corrected_applicability；confirmed_correct/rejected 行的修正对象均为 null。
- corrected_quote 仅 root-200 非空：吸收第81条同款“特殊情况经最高人民法院核准可不受执行刑期限制”的例外；第二款不得假释不在本切片。
- 所有 corrected_inherited_from 目标均存在于本切片，且无自引用；并列项直接继承各条主干而非兄弟项。
- 本轮只写入 `reviews/round2/norm-review/results/norm-c102.jsonl` 与本报告，未修改 inventory、黄金集、normalized、源码或其他切片。
