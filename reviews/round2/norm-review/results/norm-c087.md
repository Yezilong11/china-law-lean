# norm-c087 规范实例复核报告

复核对象：`company-law-2023`（《中华人民共和国公司法》2023年修订文本）第九十五条第（二）项至第一百二十一条第二款，compact切片共 **100** 个规范实例。

## 一、范围、材料与方法

- 逐条读取 `reviews/round2/norm-review/slices-compact/norm-c087.jsonl`，与 `data/normalized/company-law-2023.json` 对应条文、`data/semantic/inventory_v2.json` 对应模板、适用性、span、继承及表格字段比对。
- 已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两项major历史案例不直接涉及本片，但本片同样出现“条件从句主体误作义务主体”“动作残片”“整句复述入条件”“错误继承”等系统性问题，按同一原则纠正。
- 100/100 条引文均为 normalized 对应条文的逐字连续子串，且与 inventory 的 `span.quote` 完全一致；所有 `corrected_quote` 均为 `null`。
- 100条均为 `region=main`、`table={}`，不存在表格行重建或附件适用问题。skipped-fragments报告虽统计 `company-law-2023` 曾有5个 `table` 隔离碎片，但当前 inventory 该文档 `skipped_fragments=[]`，本片不受影响。
- 版本提示：normalized 元数据标记 `official_status=有效`、`effective=2024-07-01`。本报告复核仓库所载2023年修订文本。官方文本来源：[国家法律法规数据库](https://flk.npc.gov.cn/detail?id=ff8081818c9108eb018cb6922f750c07)（URL取自 normalized 的 `source.detail_url`）。

## 二、总体统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 98 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 95 |
| medium | 5 |
| low | 0 |

98个 corrected 实例的字段修正数如下（同一实例可涉及多个字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 47 | other泛化；权利、权限、义务、程序、定义、效果与责任未区分 |
| actor_role | 97 | 发起人、认股人、股东会、董事会等真实主体遗漏，误将法律或公司泛称作为主体 |
| action_key | 81 | 条号或序号残留、整句复述、连接词截断、动作对象缺失 |
| stage | 19 | 通知、出资执行、会议决策与一般组织阶段混用 |
| conditions | 86 | “下列”占位、主体或本项内容自指、上款错误继承、真实触发条件缺失 |
| exceptions | 7 | 但书未入例外、只存“除外”残片、整句重复为例外 |
| time_scope | 21 | 期间缺失或仅存裸数字，未保留起算点 |
| priority | 4 | 主规则与例外规则标记不清 |
| consequence | 2 | 职权承接或法律后果未从动作中分离 |
| inherited_from | 55 | 列表项漏继承、自引用、错误链继承 |

非空 `corrected_inherited_from` 共 **58** 条。第95条12项继承相邻c086切片的 `company-law-2023-a95-p0-root-330`；其余继承目标均在本切片或inventory中存在，无自引用。

## 三、主要复核结论

### 3.1 模态与主体

- 第95条章程记载事项、第102条股东名册记载事项是 `duty` 的组成规则，不是 `other`；第104条成立大会职权是 `power`。
- 第96条注册资本口径、第111条股东会组成、第117条累积投票制是 `definition`；第99条是出资不足 `liability`；第105条返还请求、第110条查阅权是 `right`；第116条每股表决权是 `right`，本公司股份无表决权是 `effect/exception`。
- 第100条认股书载明与认股人填写签章涉及复合主体；第103条法定出席条件、第114—115条召集与提案程序按 `procedure/duty/permission` 分别建模，避免把条件主语当作义务主体。
- 第121条审计委员会成员的两项禁止分别保留；原429的“且”残片改为过半数成员任职禁止，430保留独立性关系禁止。

### 3.2 动作、条件、期间与例外

- 清理动作键中的条号、列表序号、连接词残片和整句复述；补足“在章程/股东名册中载明”“认购比例低于百分之三十五”“折合实收股本总额高于净资产额”等行为对象。
- 删除“下列”占位和本项内容自指条件；列表项通过 `inherited_from` 继承主干，并以真实语境（股份有限公司章程、股东名册、成立大会职权、临时会议义务等）作为条件。
- 第97、105、115、116、120条但书进入 `exceptions` 或独立例外实例；第115条“不得提高持股比例”不再错误继承上一句但书条件。
- 第98、103、105、113、114、115条的期间补入起算点，例如“公司成立大会结束后三十日内”“收到请求之日起十日内”“会议召开二十日前”。

### 3.3 拆分、合并与拒绝

- **拒绝1条**：`company-law-2023-a104-p6-六-373` 把同一引文的“可以”误作禁止，且与374重复，无独立规范内容，判为 rejected。
- **保留同文异义实例**：第104条374是权限，第119条423/424分别是作成记录与签名义务，第121条429/430分别是过半数任职禁止与独立性关系禁止；均非完全重复。
- **本轮不新增第101条**：第100条354以复合义务保留，建议工程拆为“发起人方面载明认股事项”和“认股人填写、签章”两例；第114条400可再拆为董事会召集与董事长主持；第121条成员三名以上的组成门槛应在后续新增独立实例，不能与429/430的两项禁止混并。
- **切片边界**：第95条列表父实例330位于c086切片，本片12项显式跨切片继承；第121条后续决议表决条款不在本片，未增加覆盖范围。

## 四、需建模口径确认（无 needs_legal_review）

- `company-law-2023-a100-p0-root-354`：复合主体义务是否工程拆分；本轮保留完整复合义务，confidence=medium。
- `company-law-2023-a103-p0-root-365`：成立大会出席条件按 procedure 还是 duty；本轮按程序有效性条件建模，confidence=medium。
- `company-law-2023-a108-p0-root-381`：“应当依法办理”原文省略，未臆造具体审批手续，confidence=medium。
- `company-law-2023-a119-p0-root-425`：会议记录保存主体原文省略，本轮按股份有限公司建模，confidence=medium。
- `company-law-2023-a121-p1-root-429`：仅修正过半数成员任职禁止；三名以上组成门槛需另例，confidence=medium。

以上均可依仓库官方文本确定规范含义，无需要法律仲裁的 `needs_legal_review`。

## 五、逐条复核明细

| # | norm_id | 条 | 裁决 | 置信度 | 复核结论 |
|---:|---|---:|---|---|---|
| 1 | `company-law-2023-a95-p2-二-332` | 95 | corrected | high | 第二项是股份有限公司章程必须载明内容的组成义务，不是other；删除序号和自指条件，继承父实例330的章程记载义务。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 2 | `company-law-2023-a95-p3-三-333` | 95 | corrected | high | 第三项是章程载明义务；action_key残留序号，“下列”不是可验证条件，应改为章程语境并继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 3 | `company-law-2023-a95-p4-四-334` | 95 | corrected | high | 第四项是章程载明义务；保留全部资本与股份数据，去除序号和本项自指条件，继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 4 | `company-law-2023-a95-p5-五-335` | 95 | corrected | high | 第五项是章程载明义务；“发行类别股”是真实适用条件，不应与载明内容一起自指，继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 5 | `company-law-2023-a95-p6-六-336` | 95 | corrected | high | 第六项是章程载明义务，不是other；删除序号和自指条件，继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 6 | `company-law-2023-a95-p7-七-337` | 95 | corrected | high | 第七项是章程载明义务；动作应落在章程记载，不应复述本项内容作为条件，继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 7 | `company-law-2023-a95-p8-八-338` | 95 | corrected | high | 第八项是章程载明义务；去除序号与自指条件，继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 8 | `company-law-2023-a95-p9-九-339` | 95 | corrected | high | 第九项是章程载明义务；不是other，删除序号并继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 9 | `company-law-2023-a95-p10-十-340` | 95 | corrected | high | 第十项是章程载明义务；“下列”是占位而非条件，去除序号并继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 10 | `company-law-2023-a95-p11-十一-341` | 95 | corrected | high | 第十一项是章程载明义务；去除序号和自指条件，继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 11 | `company-law-2023-a95-p12-十二-342` | 95 | corrected | high | 第十二项是章程内容义务，不是通知送达规范，stage应由service改为general；去除序号并继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 12 | `company-law-2023-a95-p13-十三-343` | 95 | corrected | high | 第十三项是章程载明义务；stage不是service，“股东会认为需要规定”是适用条件，继承330。 核对：data/normalized/company-law-2023.json第95条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 13 | `company-law-2023-a96-p0-root-344` | 96 | corrected | high | 本句界定股份有限公司注册资本的口径，应作definition而非procedure；删除条号，定义全文不应复述为适用条件。 核对：data/normalized/company-law-2023.json第96条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 14 | `company-law-2023-a96-p0-root-345` | 96 | confirmed_correct | high | 维持原实例：禁止在发起人认购股份缴足前向他人募集股份；prohibition、公司主体、禁止动作、缴足前条件、general阶段及空例外/期间均正确。 核对：data/normalized/company-law-2023.json第96条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 15 | `company-law-2023-a96-p1-root-346` | 96 | corrected | high | “从其规定”是法律适用规则，不是以“法律”为行为主体；actor应为股份有限公司，条件保留另有规定，priority=exception。 核对：data/normalized/company-law-2023.json第96条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 16 | `company-law-2023-a97-p0-root-347` | 97 | corrected | high | 义务主体是发起人而非公司；条件只保留发起设立方式，动作完整。 核对：data/normalized/company-law-2023.json第97条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 17 | `company-law-2023-a97-p1-root-348` | 97 | corrected | high | 禁止的是认购比例低于百分之三十五，不是残缺的“少于……”；主体应为发起人，并吸收同条法律、行政法规例外。 核对：data/normalized/company-law-2023.json第97条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 18 | `company-law-2023-a97-p1-root-349` | 97 | corrected | high | 本句是认购比例规则的例外适用条款，不是“法律”这一主体实施的行为；继承348并标priority=exception。 核对：data/normalized/company-law-2023.json第97条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 19 | `company-law-2023-a98-p0-root-350` | 98 | corrected | high | 主体明确为发起人；“公司成立前”是履行期间，应进入time_scope，不应只留在动作键中。 核对：data/normalized/company-law-2023.json第98条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 20 | `company-law-2023-a98-p1-root-351` | 98 | corrected | high | 这是发起人出资的转适用规范；actor应为发起人，条件只保留“发起人的出资”，删除整句复述并继承350。 核对：data/normalized/company-law-2023.json第98条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 21 | `company-law-2023-a99-p0-root-352` | 99 | corrected | high | 这是出资不足连带责任而非一般程序；主体是其他发起人与该发起人，两类触发行为应分别保留，责任后果进入consequence。 核对：data/normalized/company-law-2023.json第99条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 22 | `company-law-2023-a100-p0-root-353` | 100 | corrected | high | 义务主体是发起人；公开募集股份是适用条件，复合动作完整。 核对：data/normalized/company-law-2023.json第100条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 23 | `company-law-2023-a100-p0-root-354` | 100 | corrected | medium | 引文同时包含发起人方面的认股书载明义务和认股人填写、签章义务；本轮以复合义务保留，actor与动作分别补全，建议工程上拆为两个实例。 核对：data/normalized/company-law-2023.json第100条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 24 | `company-law-2023-a100-p0-root-355` | 100 | corrected | high | 缴款主体是认股人；继承公开募集主干353比继承认股书制作354更准确，阶段execution正确。 核对：data/normalized/company-law-2023.json第100条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 25 | `company-law-2023-a101-p0-root-356` | 101 | corrected | high | 股款缴足后的验资义务由发起人承担，actor不应为未标明；验资属于缴款执行阶段，stage改为execution。 核对：data/normalized/company-law-2023.json第101条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 26 | `company-law-2023-a102-p0-root-357` | 102 | corrected | high | 条文明确主体为股份有限公司，不应仅泛标公司；制作并置备股东名册的复合义务及general阶段正确。 核对：data/normalized/company-law-2023.json第102条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 27 | `company-law-2023-a102-p0-root-358` | 102 | corrected | high | “下列”不是条件；动作应明确在股东名册中记载，并继承357的股东名册制作义务。 核对：data/normalized/company-law-2023.json第102条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 28 | `company-law-2023-a102-p1-一-359` | 102 | corrected | high | 第一项是股东名册记载义务的组成内容，不是other；去除序号与自指条件，继承358。 核对：data/normalized/company-law-2023.json第102条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 29 | `company-law-2023-a102-p2-二-360` | 102 | corrected | high | 第二项是股东名册记载义务；动作补全对象，删除序号和自指条件，继承358。 核对：data/normalized/company-law-2023.json第102条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 30 | `company-law-2023-a102-p3-三-361` | 102 | corrected | high | 第三项是股东名册记载义务；“发行纸面形式的股票”是真实条件，应保留而删除本项自指，继承358。 核对：data/normalized/company-law-2023.json第102条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 31 | `company-law-2023-a102-p4-四-362` | 102 | corrected | high | 第四项是股东名册记载义务；去除序号和自指条件，继承358。 核对：data/normalized/company-law-2023.json第102条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 32 | `company-law-2023-a103-p0-root-363` | 103 | corrected | high | 主体应为募集设立股份有限公司的发起人；三十日应以股款缴足日为起算点，动作键不必重复期间。 核对：data/normalized/company-law-2023.json第103条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 33 | `company-law-2023-a103-p0-root-364` | 103 | corrected | high | 通知义务主体是发起人；时间范围应含“成立大会召开前”起算点，继承363的成立大会语境。 核对：data/normalized/company-law-2023.json第103条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 34 | `company-law-2023-a103-p0-root-365` | 103 | corrected | medium | 本句是成立大会举行的法定出席条件，不是发起人的一般义务；按程序规范建模，条件保留认股人出席表决权过半数。 核对：data/normalized/company-law-2023.json第103条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 35 | `company-law-2023-a103-p1-root-366` | 103 | corrected | high | 本句将召开和表决程序授权公司章程或者发起人协议规定，应作procedure；删除整句自指条件，stage恢复general。 核对：data/normalized/company-law-2023.json第103条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 36 | `company-law-2023-a104-p0-root-367` | 104 | corrected | high | 公司成立大会的法定职权配置应作power而非other；删除条号和“下列”占位条件。 核对：data/normalized/company-law-2023.json第104条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 37 | `company-law-2023-a104-p1-一-368` | 104 | corrected | high | 第一项是成立大会职权，不是other；去除序号和自指条件，继承367。 核对：data/normalized/company-law-2023.json第104条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 38 | `company-law-2023-a104-p2-二-369` | 104 | corrected | high | 第二项是成立大会通过公司章程的职权；删除序号与“下列”占位，继承367。 核对：data/normalized/company-law-2023.json第104条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 39 | `company-law-2023-a104-p3-三-370` | 104 | corrected | high | 第三项是成立大会选举职权；不是other，删除序号并继承367。 核对：data/normalized/company-law-2023.json第104条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 40 | `company-law-2023-a104-p4-四-371` | 104 | corrected | high | 第四项是成立大会审核职权；去除序号和自指条件，继承367。 核对：data/normalized/company-law-2023.json第104条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 41 | `company-law-2023-a104-p5-五-372` | 104 | corrected | high | 第五项是成立大会审核职权；不是other，去除序号并继承367。 核对：data/normalized/company-law-2023.json第104条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 42 | `company-law-2023-a104-p6-六-373` | 104 | rejected | high | 同一引文已由root-374正确表达“可以作出不设立公司的决议”的权限；本条没有“不得”或任何禁止依据，373是误触发的重复残片，应拒绝且不与374合并计数。 核对：data/normalized/company-law-2023.json第104条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 43 | `company-law-2023-a104-p6-六-374` | 104 | corrected | high | 第六项赋予成立大会在不可抗力或重大经营变化直接影响设立时作出不设立决议的权限；保留两类或然条件并继承367。 核对：data/normalized/company-law-2023.json第104条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 44 | `company-law-2023-a104-p7-root-375` | 104 | corrected | high | 表决通过规则主体是成立大会而非公司；决议阶段应为decision，并继承前款职权语境367。 核对：data/normalized/company-law-2023.json第104条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 45 | `company-law-2023-a105-p0-root-376` | 105 | corrected | high | 本条授予认股人返还请求权，应作right且主体为认股人；两类触发情形分别保留，三十日是判断触发情形的时间范围。 核对：data/normalized/company-law-2023.json第105条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 46 | `company-law-2023-a105-p1-root-377` | 105 | corrected | high | 禁止抽回股本适用于发起人和认股人，阶段是出资执行而非service；三类但书情形必须完整进入exceptions。 核对：data/normalized/company-law-2023.json第105条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 47 | `company-law-2023-a106-p0-root-378` | 106 | corrected | high | 义务主体是董事会；动作应明确授权代表申请设立登记，三十日以成立大会结束日为起算点。 核对：data/normalized/company-law-2023.json第106条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 48 | `company-law-2023-a107-p0-root-379` | 107 | corrected | high | 这是股份有限公司转适用有限责任公司设立规则；actor应为股份有限公司，删除条号和整句自指条件。 核对：data/normalized/company-law-2023.json第107条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 49 | `company-law-2023-a108-p0-root-380` | 108 | corrected | high | 禁止的是折合实收股本总额高于净资产额，原动作缺少行为主体和对象；actor应为变更中的有限责任公司。 核对：data/normalized/company-law-2023.json第108条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 50 | `company-law-2023-a108-p0-root-381` | 108 | corrected | medium | 义务主体是变更中的有限责任公司；“应当依法办理”原文省略具体手续，本轮只补足行为语境而不臆造审批类型。 核对：data/normalized/company-law-2023.json第108条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 51 | `company-law-2023-a109-p0-root-382` | 109 | corrected | high | 条文明确主体为股份有限公司；置备文件清单、复合动作和general阶段均正确，仅将泛称公司具体化。 核对：data/normalized/company-law-2023.json第109条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 52 | `company-law-2023-a110-p0-root-383` | 110 | corrected | high | 权利主体是股东；原actor未标明，动作应完整覆盖查阅复制以及建议质询两类权利。 核对：data/normalized/company-law-2023.json第110条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 53 | `company-law-2023-a110-p1-root-384` | 110 | corrected | high | 本条是股东查阅会计账簿、凭证的权利及转适用，不是公司程序；主体、持股期间和查阅对象应完整保留。 核对：data/normalized/company-law-2023.json第110条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 54 | `company-law-2023-a110-p1-root-385` | 110 | corrected | high | “从其规定”是384查阅权持股门槛的例外适用；actor应具体为股份有限公司，条件保留章程较低比例并标exception。 核对：data/normalized/company-law-2023.json第110条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 55 | `company-law-2023-a110-p2-root-386` | 110 | corrected | high | 股东对全资子公司材料的查阅复制权应作right；前两款包括一般查阅权、会计账簿凭证规则及章程较低比例例外，应一并继承。 核对：data/normalized/company-law-2023.json第110条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 56 | `company-law-2023-a110-p3-root-387` | 110 | corrected | high | 义务主体是上市公司股东而非公司；条件只保留查阅复制相关材料，动作完整。 核对：data/normalized/company-law-2023.json第110条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 57 | `company-law-2023-a111-p0-root-388` | 111 | corrected | high | 本句界定股东会的组成，应作definition；删除条号，定义内容不应复述为条件。 核对：data/normalized/company-law-2023.json第111条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 58 | `company-law-2023-a111-p0-root-389` | 111 | corrected | high | 股东会作为公司权力机构依本法行使职权是权力配置，应作power；删除整句自指条件。 核对：data/normalized/company-law-2023.json第111条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 59 | `company-law-2023-a112-p0-root-390` | 112 | corrected | high | 这是股份有限公司股东会职权的转适用规范；actor应为股份有限公司股东会，删除条号与整句复述。 核对：data/normalized/company-law-2023.json第112条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 60 | `company-law-2023-a112-p1-root-391` | 112 | corrected | high | 只有一个股东的股份有限公司适用不设股东会规则；actor不应泛称公司，动作补足“不设股东会”的对象。 核对：data/normalized/company-law-2023.json第112条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 61 | `company-law-2023-a113-p0-root-392` | 113 | corrected | high | 主体应为股东会；“每年一次”是会议频率时间范围，原time_scope为空。 核对：data/normalized/company-law-2023.json第113条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 62 | `company-law-2023-a113-p0-root-393` | 113 | corrected | high | “有下列情形之一”应落实为对本条列举情形的援引；两个月应说明自情形发生起算。原继承年会392不构成临时会议规则的父实例，改为空继承。 核对：data/normalized/company-law-2023.json第113条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 63 | `company-law-2023-a113-p1-一-394` | 113 | corrected | high | 第一项是临时会议义务的触发条件，不是独立的other行为；去除序号并继承393。 核对：data/normalized/company-law-2023.json第113条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 64 | `company-law-2023-a113-p2-二-395` | 113 | corrected | high | 第二项是未弥补亏损达到股本总额三分之一的触发条件；作为393的组成规则，删除序号。 核对：data/normalized/company-law-2023.json第113条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 65 | `company-law-2023-a113-p3-三-396` | 113 | corrected | high | 第三项是股东请求触发临时会议；动作继承393，条件保留持股门槛和请求行为。 核对：data/normalized/company-law-2023.json第113条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 66 | `company-law-2023-a113-p4-四-397` | 113 | corrected | high | 第四项是董事会认为必要这一触发条件；不是other，去除序号并继承393。 核对：data/normalized/company-law-2023.json第113条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 67 | `company-law-2023-a113-p5-五-398` | 113 | corrected | high | 第五项是监事会提议触发临时会议；作为393的组成规则，删除序号和自指动作。 核对：data/normalized/company-law-2023.json第113条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 68 | `company-law-2023-a113-p6-六-399` | 113 | corrected | high | 第六项是章程其他情形的触发条件；不是other，去除序号并继承393。 核对：data/normalized/company-law-2023.json第113条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 69 | `company-law-2023-a114-p0-root-400` | 114 | corrected | high | 本句配置董事会召集和董事长主持两项程序，应作procedure；复合主体与原未标明不符。 核对：data/normalized/company-law-2023.json第114条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 70 | `company-law-2023-a114-p0-root-401` | 114 | corrected | high | 这是董事长不能履职时副董事长主持的替补程序；条件只保留触发事由，不应复述完整处理规则。 核对：data/normalized/company-law-2023.json第114条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 71 | `company-law-2023-a114-p0-root-402` | 114 | corrected | high | 副董事长不能履职时由过半数董事推举一名董事主持；主体和条件应分别建模，继承401。 核对：data/normalized/company-law-2023.json第114条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 72 | `company-law-2023-a114-p1-root-403` | 114 | corrected | high | 义务主体是监事会；继承400的股东会召集语境，而非继承无关的副董事长主持402。 核对：data/normalized/company-law-2023.json第114条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 73 | `company-law-2023-a114-p1-root-404` | 114 | corrected | high | 自行召集主持的权限主体是达到持股期限和比例的股东，不是公司；继承403并保留九十日期间。 核对：data/normalized/company-law-2023.json第114条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 74 | `company-law-2023-a114-p2-root-405` | 114 | corrected | high | 义务主体是董事会、监事会；十日以收到请求日为起算点，决定与书面答复复合动作完整。 核对：data/normalized/company-law-2023.json第114条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 75 | `company-law-2023-a115-p0-root-406` | 115 | corrected | high | 依第114条股东会由董事会召集，通知义务主体应为董事会；二十日前是完整时间范围。 核对：data/normalized/company-law-2023.json第115条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 76 | `company-law-2023-a115-p0-root-407` | 115 | corrected | high | 临时会议通知主体同为董事会；十五日以会议召开日为起算点，继承406。 核对：data/normalized/company-law-2023.json第115条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 77 | `company-law-2023-a115-p1-root-408` | 115 | corrected | high | 提案权主体是达到百分之一持股门槛的股东，不是公司；十日以会议召开日为起算点。 核对：data/normalized/company-law-2023.json第115条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 78 | `company-law-2023-a115-p1-root-409` | 115 | corrected | high | 临时提案内容要求约束提出提案的股东；不是公司义务，继承408的提案权语境。 核对：data/normalized/company-law-2023.json第115条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 79 | `company-law-2023-a115-p1-root-410` | 115 | corrected | high | 义务主体是董事会；条件应为收到提案，二日以收到提案日为起算点，继承408。 核对：data/normalized/company-law-2023.json第115条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 80 | `company-law-2023-a115-p1-root-411` | 115 | corrected | high | 但书是董事会410义务的例外，不是“法律”为主体；两类除外事由应完整保留并标exception。 核对：data/normalized/company-law-2023.json第115条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 81 | `company-law-2023-a115-p1-root-412` | 115 | corrected | high | 禁止提高提案股东持股比例独立成立；原条件误用了上一句但书，应删除并继承408的提案语境。 核对：data/normalized/company-law-2023.json第115条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 82 | `company-law-2023-a115-p2-root-413` | 115 | corrected | high | 主体应明确为公开发行股份的公司；公告通知继承前两款406、407的普通会议与临时会议期间。 核对：data/normalized/company-law-2023.json第115条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 83 | `company-law-2023-a115-p3-root-414` | 115 | corrected | high | 禁止主体是股东会而非公司；stage应为decision，原“公开发行股份的公司”条件属于错误继承，应删除。 核对：data/normalized/company-law-2023.json第115条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 84 | `company-law-2023-a116-p0-root-415` | 116 | corrected | high | 这是股东表决权配置，应作right；类别股股东除外应完整进入exceptions，主规则priority不应标exception。 核对：data/normalized/company-law-2023.json第116条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 85 | `company-law-2023-a116-p0-root-416` | 116 | corrected | high | 本句是公司持有本公司股份无表决权的法律效果，并构成415的例外；不是以公司为行为主体的other。 核对：data/normalized/company-law-2023.json第116条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 86 | `company-law-2023-a116-p1-root-417` | 116 | corrected | high | 决议通过规则主体是股东会；原条件误用了无表决权股份效果，应改为作出决议并继承表决权规则415、416。 核对：data/normalized/company-law-2023.json第116条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 87 | `company-law-2023-a116-p2-root-418` | 116 | corrected | high | 特别决议主体是股东会，阶段为decision；两类特别决议事项应分别保留为条件，并继承表决权规则。 核对：data/normalized/company-law-2023.json第116条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 88 | `company-law-2023-a117-p0-root-419` | 117 | corrected | high | 权限主体是股东会；“选举董事、监事”和章程或股东会决议依据均为适用条件，原actor未标明且条件缺失。 核对：data/normalized/company-law-2023.json第117条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 89 | `company-law-2023-a117-p1-root-420` | 117 | corrected | high | “本法所称……是指”是累积投票制定义，不是只抽取“集中使用”的权限；删除条号式动作残片并取消对419的错误继承。 核对：data/normalized/company-law-2023.json第117条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 90 | `company-law-2023-a118-p0-root-421` | 118 | corrected | high | 义务主体是委托代理人的股东；条件和动作完整，actor不应为未标明。 核对：data/normalized/company-law-2023.json第118条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 91 | `company-law-2023-a118-p0-root-422` | 118 | corrected | high | 义务主体是代理人；继承421的委托代理语境，复合动作完整。 核对：data/normalized/company-law-2023.json第118条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 92 | `company-law-2023-a119-p0-root-423` | 119 | corrected | high | 本实例只对应作成会议记录义务；原动作混入签名主体，且存在自引用继承，应清理并改为空继承。 核对：data/normalized/company-law-2023.json第119条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 93 | `company-law-2023-a119-p0-root-424` | 119 | corrected | high | 签名义务主体是主持人和出席会议的董事；继承423的会议记录语境，actor不应为未标明。 核对：data/normalized/company-law-2023.json第119条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 94 | `company-law-2023-a119-p0-root-425` | 119 | corrected | medium | 保存义务在原文中省略主体，按股份有限公司承担记录保存职责建模；动作对象完整，继承423。 核对：data/normalized/company-law-2023.json第119条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 95 | `company-law-2023-a120-p0-root-426` | 120 | corrected | high | 设立董事会是股份有限公司的组织义务，不是other；删除条号，第128条例外应完整保留。 核对：data/normalized/company-law-2023.json第120条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 96 | `company-law-2023-a120-p1-root-427` | 120 | corrected | high | 这是股份有限公司董事会等规则的转适用；actor应具体为股份有限公司，删除整句自指条件。 核对：data/normalized/company-law-2023.json第120条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 97 | `company-law-2023-a121-p0-root-428` | 121 | corrected | high | 设置审计委员会是股份有限公司的权限；职权承接和不设监事会或监事属于法律后果，应从动作键移入consequence。 核对：data/normalized/company-law-2023.json第121条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 98 | `company-law-2023-a121-p1-root-429` | 121 | corrected | medium | 本实例对应过半数成员任职禁止；原动作以“且”截断，主体应为审计委员会成员并继承428。成员三名以上的组成门槛另需工程拆分，不与本禁止合并。 核对：data/normalized/company-law-2023.json第121条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 99 | `company-law-2023-a121-p1-root-430` | 121 | corrected | high | 这是审计委员会成员独立性关系的独立禁止；actor应为成员，不应泛称公司，继承428。 核对：data/normalized/company-law-2023.json第121条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 100 | `company-law-2023-a121-p1-root-431` | 121 | corrected | high | 权限主体是公司董事会成员中的职工代表；原条件只是主体自指，应删除并继承428。 核对：data/normalized/company-law-2023.json第121条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |

## 六、输出与只读约束

- 输出 `reviews/round2/norm-review/results/norm-c087.jsonl`，共100行，norm_id与输入一一对应，无重复、无遗漏。
- 98条 corrected 均提供完整 `corrected_template` 与 `corrected_applicability`，并显式给出 `corrected_inherited_from`（无继承时为[]）；confirmed_correct与rejected的修正字段为null。
- 未修改 inventory、黄金集、源码、normalized 或其他复核报告。
