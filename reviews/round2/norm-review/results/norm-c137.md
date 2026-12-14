# norm-c137 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c137.jsonl](<reviews/round2/norm-review/slices-compact/norm-c137.jsonl>) 全部 **100** 个实例，覆盖《中华人民共和国刑事诉讼法》（2012）第二百条至第二百三十二条。
- 原文依据：[criminal-procedure-law-2012.json](<data/normalized/criminal-procedure-law-2012.json>)；库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>)。100/100 原引文均为对应条文逐字连续子串，且与 inventory span、modality、actor_role、action_key、stage、conditions、exceptions、time_scope、inherited_from、table 全部一致。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法和立法法，不直接涉及本片；skipped-fragments 文档统计未列出本法，本片100条均为 `region=main`、`table={}`。
- 官方法源：国家法律法规数据库《中华人民共和国刑事诉讼法》<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf73b09063b>。URL 取自 normalized 元数据，未猜造。
- 本片核心问题为主体错绑/遗漏、动作残片或整句自指、条件跨款污染、列表项缺失主干继承、程序阶段误判、期间/量刑阈值混淆以及“除……以外”未进入例外字段。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 98 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **94**，medium **6**，low **0**。`corrected_quote` 非空 **0** 条；原引文无需改写，语义上下文通过 conditions、exceptions、action_text 与 inherited_from 恢复。

98 个 corrected 实例的字段差异如下（同一实例可涉及多个字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 31 | other/procedure 泛化，效果、定义、权限、义务和禁止混用 |
| actor_role | 73 | 法院/检察院/当事人错绑，人员、法律、组织等泛称 |
| action_key | 64 | 条号项号、连接词残尾、整句自指、对象缺失 |
| stage | 59 | general/service/review/decision 与具体程序阶段不符 |
| conditions | 92 | “下列”截断、整句自指、跨款跨项污染 |
| exceptions | 2 | 但书/除……以外未进入例外字段 |
| time_scope | 17 | 量刑阈值误作期间、起算点缺失、复合期限表达 |
| inherited_from | 38 | 自引用、逐项串联、遗漏主干、错误跨句继承 |
| quote | 0 | 原引文均为准确连续子串 |

修正后模态分布：definition=4、duty=46、effect=6、permission=21、procedure=8、prohibition=11、right=4。
修正后阶段分布：decision=28、investigation=1、pre_decision=2、review=64、service=5。

## 三、关键法律裁决

1. **第200—203条**：中止期间不计入期限是法律效果；法庭笔录义务恢复书记员、审判长、证人和当事人的分别主体；公诉案件二个月义务与三个月最迟禁止分列；延长、报批和期限重新计算分别表达。
2. **第204—209条**：自诉案件三项范围均按定义分支保留，不把“应当依法追究刑事责任”误作义务；第205条各处理分支直接继承审查主干；第208条简易程序三项累积条件与第209条四项排除情形均保留。
3. **第210—215条**：合议庭/独任审判两种权限与超过三年必须合议庭义务分开；三年刑期是适用阈值而非 time_scope；第214条延长期间应为一个半月；第213条“但”句保留最后陈述义务。
4. **第216—224条**：上诉权、辩护人/近亲属上诉权限、附带民事上诉权与禁止剥夺上诉权分别表达；抗诉、阅卷、移送和通知按 decision/service/review 区分；第219条判决十日与裁定五日期间及起算点完整保留。
5. **第225—232条**：二审处理分支、禁止加刑及但书、程序违法撤销发回、发回重审期限与二审参照一审程序分别建模；第232条延长权限归省、自治区、直辖市高级人民法院，不能由审理法院自行延长。

## 四、拆分、合并与拒绝决定

- **无拒绝、无合并**：100条均有独立规范内容或列表适用分支；root-706/707 是合议庭与独任审判的择一权限，root-748/749 是判决义务与禁止再发回，root-673/674 是通常期限义务与最迟期限禁止，均不应互为重复删除。
- **已在库存中拆分并保留**：第202条通常期限/最迟禁止/延长/报批；第210条合议庭权限/独任权限/合议庭义务；第224条出席/通知/阅卷/期限排除；第225条改判与发回重审两权限。
- **本轮单实例内保留、建议工程侧再拆**：第201条首句的书记员制作、审判长审阅、双方签名；第219条判决十日与裁定五日两段期间；第220条移送与副本送交；第221条提出抗诉书与抄送。上述内容已在 corrected_template.action_text 中完整保留，未擅自增加第101条。
- **列表项不拒绝**：第204、208、209、223、225、227条列表项均作为可继承主干的定义/权限/义务/禁止分支保留，并清除逐项串联继承。

## 五、需工程修复清单

1. **主体词典与角色解析**：增加“书记员、审判长”“自诉人”“自诉案件的被告人”“同级人民检察院”“原审人民法院”“第二审人民法院”“省、自治区、直辖市高级人民法院”等角色，禁止以“人员/法律/组织/当事人”替代具体主体。
2. **动作清洗**：去条号、项号及“也/并”残尾；法律效果、定义、权限与义务不得共用一个泛化动作键。
3. **条件与继承**：列表项直接继承本条主干；清除 root-666 跨句继承、root-706 自引用、root-708 跨分支继承、root-670 跨款条件污染等。
4. **阶段映射**：法庭审判与二审审查用 review，裁判处理用 decision，移送/通知/阅卷用 service，法庭证据调查用 investigation，判决前最后陈述用 pre_decision。
5. **期间与例外**：三年有期徒刑、死刑等是量刑/案件条件，不是 time_scope；第226条“新的犯罪事实+补充起诉”和第231条“本章已有规定”必须进入 exceptions。
6. **复合规则再拆分**：按第四节清单把同一实例中的多个主体动作和两类期限拆成可独立验证的规则，同时保留 source span 与共同主干。

## 六、需仲裁清单

本轮 **无 needs_legal_review**。medium 共 6 条，均属表示口径或省略主体推定，不是实体法疑义：root-668/670 由法庭笔录上下文补人民法院，root-742 将期限排除效果归于二审法院，root-752 排除效果及于前两款两类法院，root-760 聚合第216—218条上诉/抗诉主体，root-724 以复合 time_scope 暂存两类期间。

## 七、逐条覆盖索引

完整 corrected_template、corrected_applicability、继承与证据见 [norm-c137.jsonl](<reviews/round2/norm-review/results/norm-c137.jsonl>)。

| # | norm_id | 条 | verdict | modality | actor_role | action_key | confidence |
|---:|---|---:|---|---|---|---|---|
| 1 | `criminal-procedure-law-2012-a200-p5-root-666` | 200 | corrected | effect | 未标明 | 中止审理的期间不计入审理期限 | high |
| 2 | `criminal-procedure-law-2012-a201-p0-root-667` | 201 | corrected | duty | 书记员、审判长 | 制作法庭笔录、审阅并签名 | high |
| 3 | `criminal-procedure-law-2012-a201-p1-root-668` | 201 | corrected | duty | 人民法院 | 当庭宣读或者交给证人阅读 | medium |
| 4 | `criminal-procedure-law-2012-a201-p1-root-669` | 201 | corrected | duty | 证人 | 签名或者盖章 | high |
| 5 | `criminal-procedure-law-2012-a201-p2-root-670` | 201 | corrected | duty | 人民法院 | 交给当事人阅读或者向他宣读 | medium |
| 6 | `criminal-procedure-law-2012-a201-p2-root-671` | 201 | corrected | permission | 当事人 | 请求补充或者改正 | high |
| 7 | `criminal-procedure-law-2012-a201-p2-root-672` | 201 | corrected | duty | 当事人 | 签名或者盖章 | high |
| 8 | `criminal-procedure-law-2012-a202-p0-root-673` | 202 | corrected | duty | 人民法院 | 在受理后二个月以内宣判 | high |
| 9 | `criminal-procedure-law-2012-a202-p0-root-674` | 202 | corrected | prohibition | 人民法院 | 超过三个月宣判 | high |
| 10 | `criminal-procedure-law-2012-a202-p0-root-675` | 202 | corrected | permission | 审理公诉案件的人民法院 | 延长三个月 | high |
| 11 | `criminal-procedure-law-2012-a202-p0-root-676` | 202 | corrected | duty | 审理公诉案件的人民法院 | 报请最高人民法院批准 | high |
| 12 | `criminal-procedure-law-2012-a202-p1-root-677` | 202 | corrected | effect | 人民法院 | 计算审理期限 | high |
| 13 | `criminal-procedure-law-2012-a202-p2-root-678` | 202 | corrected | effect | 人民法院 | 重新计算审理期限 | high |
| 14 | `criminal-procedure-law-2012-a203-p0-root-679` | 203 | confirmed_correct | right | 人民检察院 | 向人民法院提出纠正意见 | high |
| 15 | `criminal-procedure-law-2012-a204-p0-root-680` | 204 | corrected | definition | 未标明 | 自诉案件包括下列案件 | high |
| 16 | `criminal-procedure-law-2012-a204-p1-一-681` | 204 | corrected | definition | 未标明 | 自诉案件包括 | high |
| 17 | `criminal-procedure-law-2012-a204-p2-二-682` | 204 | corrected | definition | 未标明 | 自诉案件包括 | high |
| 18 | `criminal-procedure-law-2012-a204-p3-三-683` | 204 | corrected | definition | 未标明 | 自诉案件包括 | high |
| 19 | `criminal-procedure-law-2012-a205-p0-root-684` | 205 | corrected | procedure | 人民法院 | 审查自诉案件并按照情形分别处理 | high |
| 20 | `criminal-procedure-law-2012-a205-p1-一-685` | 205 | corrected | duty | 人民法院 | 开庭审判 | high |
| 21 | `criminal-procedure-law-2012-a205-p2-二-686` | 205 | corrected | duty | 人民法院 | 说服自诉人撤回自诉或者裁定驳回 | high |
| 22 | `criminal-procedure-law-2012-a205-p3-root-687` | 205 | corrected | effect | 人民法院 | 按撤诉处理 | high |
| 23 | `criminal-procedure-law-2012-a205-p4-root-688` | 205 | corrected | procedure | 审判人员 | 对证据进行调查核实 | high |
| 24 | `criminal-procedure-law-2012-a206-p0-root-689` | 206 | corrected | permission | 人民法院 | 对自诉案件进行调解 | high |
| 25 | `criminal-procedure-law-2012-a206-p0-root-690` | 206 | corrected | permission | 自诉人 | 同被告人自行和解或者撤回自诉 | high |
| 26 | `criminal-procedure-law-2012-a206-p0-root-691` | 206 | corrected | prohibition | 人民法院 | 不适用调解 | high |
| 27 | `criminal-procedure-law-2012-a206-p1-root-692` | 206 | corrected | procedure | 人民法院 | 适用本法第二百零二条第一款、第二款确定审理期限 | high |
| 28 | `criminal-procedure-law-2012-a206-p1-root-693` | 206 | corrected | duty | 人民法院 | 在受理后六个月以内宣判 | high |
| 29 | `criminal-procedure-law-2012-a207-p0-root-694` | 207 | corrected | permission | 自诉案件的被告人 | 对自诉人提起反诉 | high |
| 30 | `criminal-procedure-law-2012-a207-p0-root-695` | 207 | corrected | procedure | 人民法院 | 适用自诉的规定 | high |
| 31 | `criminal-procedure-law-2012-a208-p0-root-696` | 208 | corrected | permission | 基层人民法院 | 适用简易程序审判 | high |
| 32 | `criminal-procedure-law-2012-a208-p1-一-697` | 208 | corrected | permission | 基层人民法院 | 适用简易程序审判 | high |
| 33 | `criminal-procedure-law-2012-a208-p2-二-698` | 208 | corrected | permission | 基层人民法院 | 适用简易程序审判 | high |
| 34 | `criminal-procedure-law-2012-a208-p3-三-699` | 208 | corrected | permission | 基层人民法院 | 适用简易程序审判 | high |
| 35 | `criminal-procedure-law-2012-a208-p4-root-700` | 208 | corrected | permission | 人民检察院 | 建议人民法院适用简易程序 | high |
| 36 | `criminal-procedure-law-2012-a209-p0-root-701` | 209 | corrected | prohibition | 人民法院 | 不适用简易程序 | high |
| 37 | `criminal-procedure-law-2012-a209-p1-一-702` | 209 | corrected | prohibition | 人民法院 | 不适用简易程序 | high |
| 38 | `criminal-procedure-law-2012-a209-p2-二-703` | 209 | corrected | prohibition | 人民法院 | 不适用简易程序 | high |
| 39 | `criminal-procedure-law-2012-a209-p3-三-704` | 209 | corrected | prohibition | 人民法院 | 不适用简易程序 | high |
| 40 | `criminal-procedure-law-2012-a209-p4-四-705` | 209 | corrected | prohibition | 人民法院 | 不适用简易程序 | high |
| 41 | `criminal-procedure-law-2012-a210-p0-root-706` | 210 | corrected | permission | 人民法院 | 组成合议庭进行审判 | high |
| 42 | `criminal-procedure-law-2012-a210-p0-root-707` | 210 | corrected | permission | 人民法院 | 由审判员一人独任审判 | high |
| 43 | `criminal-procedure-law-2012-a210-p0-root-708` | 210 | corrected | duty | 人民法院 | 组成合议庭进行审判 | high |
| 44 | `criminal-procedure-law-2012-a210-p1-root-709` | 210 | corrected | duty | 人民检察院 | 派员出席法庭 | high |
| 45 | `criminal-procedure-law-2012-a211-p0-root-710` | 211 | corrected | duty | 审判人员 | 询问被告人意见、告知简易程序法律规定并确认是否同意适用 | high |
| 46 | `criminal-procedure-law-2012-a212-p0-root-711` | 212 | corrected | permission | 被告人及其辩护人 | 同公诉人、自诉人及其诉讼代理人互相辩论 | high |
| 47 | `criminal-procedure-law-2012-a213-p0-root-712` | 213 | corrected | procedure | 人民法院 | 不受本章第一节有关程序规定的限制 | high |
| 48 | `criminal-procedure-law-2012-a213-p0-root-713` | 213 | corrected | duty | 人民法院 | 听取被告人的最后陈述意见 | high |
| 49 | `criminal-procedure-law-2012-a214-p0-root-714` | 214 | corrected | duty | 人民法院 | 在受理后二十日以内审结 | high |
| 50 | `criminal-procedure-law-2012-a214-p0-root-715` | 214 | corrected | permission | 人民法院 | 延长审理期限至一个半月 | high |
| 51 | `criminal-procedure-law-2012-a215-p0-root-716` | 215 | corrected | duty | 人民法院 | 按照本章第一节或者第二节的规定重新审理 | high |
| 52 | `criminal-procedure-law-2012-a216-p0-root-717` | 216 | corrected | right | 被告人、自诉人和他们的法定代理人 | 用书状或者口头向上一级人民法院上诉 | high |
| 53 | `criminal-procedure-law-2012-a216-p0-root-718` | 216 | corrected | permission | 被告人的辩护人和近亲属 | 提出上诉 | high |
| 54 | `criminal-procedure-law-2012-a216-p1-root-719` | 216 | corrected | permission | 附带民事诉讼的当事人和他们的法定代理人 | 提出上诉 | high |
| 55 | `criminal-procedure-law-2012-a216-p2-root-720` | 216 | corrected | prohibition | 未标明 | 以任何借口剥夺被告人的上诉权 | high |
| 56 | `criminal-procedure-law-2012-a217-p0-root-721` | 217 | corrected | duty | 地方各级人民检察院 | 向上一级人民法院提出抗诉 | high |
| 57 | `criminal-procedure-law-2012-a218-p0-root-722` | 218 | corrected | right | 被害人及其法定代理人 | 请求人民检察院提出抗诉 | high |
| 58 | `criminal-procedure-law-2012-a218-p0-root-723` | 218 | confirmed_correct | duty | 人民检察院 | 作出是否抗诉的决定并且答复请求人 | high |
| 59 | `criminal-procedure-law-2012-a219-p0-root-724` | 219 | corrected | procedure | 未标明 | 确定上诉、抗诉期限及起算点 | medium |
| 60 | `criminal-procedure-law-2012-a220-p0-root-725` | 220 | corrected | duty | 原审人民法院 | 在三日内移送上诉状连同案卷、证据并送交副本 | high |
| 61 | `criminal-procedure-law-2012-a220-p1-root-726` | 220 | corrected | duty | 第二审人民法院 | 在三日内将上诉状交原审人民法院送交 | high |
| 62 | `criminal-procedure-law-2012-a221-p0-root-727` | 221 | corrected | duty | 地方各级人民检察院 | 通过原审人民法院提出抗诉书并抄送上一级人民检察院 | high |
| 63 | `criminal-procedure-law-2012-a221-p0-root-728` | 221 | corrected | duty | 原审人民法院 | 将抗诉书连同案卷、证据移送上一级人民法院并将副本送交当事人 | high |
| 64 | `criminal-procedure-law-2012-a221-p1-root-729` | 221 | corrected | permission | 上级人民检察院 | 向同级人民法院撤回抗诉并通知下级人民检察院 | high |
| 65 | `criminal-procedure-law-2012-a222-p0-root-730` | 222 | corrected | duty | 第二审人民法院 | 就第一审判决认定的事实和适用法律进行全面审查 | high |
| 66 | `criminal-procedure-law-2012-a222-p1-root-731` | 222 | corrected | duty | 第二审人民法院 | 对全案进行审查，一并处理 | high |
| 67 | `criminal-procedure-law-2012-a223-p0-root-732` | 223 | corrected | duty | 第二审人民法院 | 组成合议庭，开庭审理 | high |
| 68 | `criminal-procedure-law-2012-a223-p1-一-733` | 223 | corrected | duty | 第二审人民法院 | 组成合议庭，开庭审理 | high |
| 69 | `criminal-procedure-law-2012-a223-p2-二-734` | 223 | corrected | duty | 第二审人民法院 | 组成合议庭，开庭审理 | high |
| 70 | `criminal-procedure-law-2012-a223-p3-三-735` | 223 | corrected | duty | 第二审人民法院 | 组成合议庭，开庭审理 | high |
| 71 | `criminal-procedure-law-2012-a223-p4-四-736` | 223 | corrected | duty | 第二审人民法院 | 组成合议庭，开庭审理 | high |
| 72 | `criminal-procedure-law-2012-a223-p5-root-737` | 223 | corrected | duty | 第二审人民法院 | 讯问被告人并听取其他当事人、辩护人、诉讼代理人的意见 | high |
| 73 | `criminal-procedure-law-2012-a223-p6-root-738` | 223 | corrected | permission | 第二审人民法院 | 到案件发生地或者原审人民法院所在地开庭审理 | high |
| 74 | `criminal-procedure-law-2012-a224-p0-root-739` | 224 | corrected | duty | 同级人民检察院 | 派员出席法庭 | high |
| 75 | `criminal-procedure-law-2012-a224-p0-root-740` | 224 | corrected | duty | 第二审人民法院 | 及时通知人民检察院查阅案卷 | high |
| 76 | `criminal-procedure-law-2012-a224-p0-root-741` | 224 | corrected | duty | 人民检察院 | 在一个月以内查阅完毕 | high |
| 77 | `criminal-procedure-law-2012-a224-p0-root-742` | 224 | corrected | effect | 第二审人民法院 | 不计入审理期限 | medium |
| 78 | `criminal-procedure-law-2012-a225-p0-root-743` | 225 | corrected | duty | 第二审人民法院 | 按照情形分别处理 | high |
| 79 | `criminal-procedure-law-2012-a225-p1-一-744` | 225 | corrected | duty | 第二审人民法院 | 裁定驳回上诉或者抗诉，维持原判 | high |
| 80 | `criminal-procedure-law-2012-a225-p2-二-745` | 225 | corrected | duty | 第二审人民法院 | 改判 | high |
| 81 | `criminal-procedure-law-2012-a225-p3-三-746` | 225 | corrected | permission | 第二审人民法院 | 在查清事实后改判 | high |
| 82 | `criminal-procedure-law-2012-a225-p3-三-747` | 225 | corrected | permission | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high |
| 83 | `criminal-procedure-law-2012-a225-p4-root-748` | 225 | corrected | duty | 第二审人民法院 | 依法作出判决或者裁定 | high |
| 84 | `criminal-procedure-law-2012-a225-p4-root-749` | 225 | corrected | prohibition | 第二审人民法院 | 再发回原审人民法院重新审判 | high |
| 85 | `criminal-procedure-law-2012-a226-p0-root-750` | 226 | corrected | prohibition | 第二审人民法院 | 加重被告人的刑罚 | high |
| 86 | `criminal-procedure-law-2012-a226-p0-root-751` | 226 | corrected | prohibition | 原审人民法院 | 加重被告人的刑罚 | high |
| 87 | `criminal-procedure-law-2012-a226-p1-root-752` | 226 | corrected | procedure | 第二审人民法院及原审人民法院 | 不受禁止加重刑罚规定的限制 | medium |
| 88 | `criminal-procedure-law-2012-a227-p0-root-753` | 227 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high |
| 89 | `criminal-procedure-law-2012-a227-p1-一-754` | 227 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high |
| 90 | `criminal-procedure-law-2012-a227-p2-二-755` | 227 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high |
| 91 | `criminal-procedure-law-2012-a227-p3-三-756` | 227 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high |
| 92 | `criminal-procedure-law-2012-a227-p4-四-757` | 227 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high |
| 93 | `criminal-procedure-law-2012-a227-p5-五-758` | 227 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high |
| 94 | `criminal-procedure-law-2012-a228-p0-root-759` | 228 | corrected | duty | 原审人民法院 | 另行组成合议庭，依照第一审程序进行审判 | high |
| 95 | `criminal-procedure-law-2012-a228-p0-root-760` | 228 | corrected | right | 上诉权人及抗诉机关 | 依照本法第二百一十六条至第二百一十八条的规定上诉、抗诉 | medium |
| 96 | `criminal-procedure-law-2012-a229-p0-root-761` | 229 | corrected | duty | 第二审人民法院 | 分别情形用裁定驳回上诉、抗诉，或者撤销、变更原裁定 | high |
| 97 | `criminal-procedure-law-2012-a230-p0-root-762` | 230 | corrected | effect | 原审人民法院 | 重新计算审理期限 | high |
| 98 | `criminal-procedure-law-2012-a231-p0-root-763` | 231 | corrected | procedure | 第二审人民法院 | 参照第一审程序的规定进行 | high |
| 99 | `criminal-procedure-law-2012-a232-p0-root-764` | 232 | corrected | duty | 第二审人民法院 | 在二个月以内审结 | high |
| 100 | `criminal-procedure-law-2012-a232-p0-root-765` | 232 | corrected | permission | 省、自治区、直辖市高级人民法院 | 批准或者决定延长二个月 | high |
