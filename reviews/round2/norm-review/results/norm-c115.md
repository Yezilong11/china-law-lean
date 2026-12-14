# norm-c115 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c115.jsonl](<reviews/round2/norm-review/slices-compact/norm-c115.jsonl>) 全部 **100** 个实例，norm_id 为 `criminal-law-2020-a34-p3-三-84` 至 `criminal-law-2020-a69-p0-root-183`，覆盖《中华人民共和国刑法》第34—69条中本切片所含全部分句、款项和枚举项。
- 原文依据：逐条读取 [criminal-law-2020.json](<data/normalized/criminal-law-2020.json>) 第34—69条，并读取第32—33条作为第34条种类引领的上下文。程序校验确认 **100/100 quote 与对应条文 `[start:end]` 连续原文逐字一致**，故所有 `corrected_quote` 均为 null。100条均为 `region=main`、`table={}`。
- 库存核对：逐条比对 [inventory_v2.json](<data/semantic/inventory_v2.json>) 对应 template、applicability、span、inherited_from、table；compact 切片的模态、主体、动作、阶段、条件、例外、时间、继承字段与 inventory 一致（conditions 仅存储形式不同）。
- 专家意见：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 两项缺陷针对劳动合同法、立法法，不直接涉及本切片；沿用其“规制对象不得替代主体、动作不得为连接词/整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 中刑法2020的27个隔离碎片均属第452条附件一、二（2个应恢复规范、25个证据成员），**不在第34—69条范围**，本切片无需恢复 skipped fragment。
- 版本边界：仅复核仓内2020年 normalized 文本，不把后续修正案内容倒灌入本版本。
- 官方来源：全国人大法律法规数据库《中华人民共和国刑法》<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92>。

## 二、判定口径

1. **模态**：刑罚种类/权利范围/自首累犯构成用 `definition`；死缓刑种变更用 `effect`；义务、禁止、权限、程序、责任、刑罚分别用 `duty/prohibition/permission/procedure/liability/penalty`。不得把“国家”“法律”“行政法规”“公司”等规范语境或规制对象当作义务主体。
2. **动作**：action_key 去除条号、项号、主体重复和刑罚/后果拼接，保留可验证的行为或法律效果；完整原文留在 action_text。
3. **阶段**：种类、期限、定义、一般量刑原则与从轻减轻权限为 `general`；具体量刑、核准、禁止决定、累犯与自首评价为 `decision`；社区矫正、禁止令执行、财产刑缴纳与处置为 `execution`。
4. **条件与例外**：主体身份、行为时点、情节、财产状况、核准程序分别入 conditions；“除……以外”“但……除外”的真实排除范围入 exceptions。补充性但书（如第37条非刑罚措施、第63条第二款特殊从轻、第67条第三款如实供述从轻）不是例外，priority 不标 exception。
5. **时间**：保留“以上/以下”“三年至五年”“终身”“任何时候”及羁押折抵比例，不用单独数字替代完整边界。
6. **继承**：只继承提供实质上下文且不导入错误条件的实例；同条并列义务、不同法律效果、独立定义不互相继承。拒绝的引领句/枚举项/重复碎片不作继承父节点。
7. **拆分/合并/拒绝**：同句不同模态或不同法律效果分别保留；纯引领句、重复抽取、权利枚举合并后拒绝；同一句含上缴义务与禁止处分的复合规则建议下游拆分。第34条种类引领81—83位于c114切片，84暂保留为跨切片定义元素；第54条引领142在本切片内，故143—146完整合并后拒绝。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 10 | 10% |
| corrected | 82 | 82% |
| rejected | 8 | 8% |
| needs_legal_review | 0 | 0% |
| 合计 | 100 | 100% |

置信度：high **100**，medium **0**，low **0**。所有判断均能由本版本条文直接确定；隐含主体无法由文本确定时保守记“未标明”，不作无依据推断。

### 确认正确实例

`criminal-law-2020-a35-p0-root-86`、`criminal-law-2020-a53-p1-root-141`、`criminal-law-2020-a61-p0-root-162`、`criminal-law-2020-a62-p0-root-163`、`criminal-law-2020-a63-p0-root-164`、`criminal-law-2020-a63-p0-root-165`、`criminal-law-2020-a67-p0-root-176`、`criminal-law-2020-a67-p0-root-177`、`criminal-law-2020-a68-p0-root-181`、`criminal-law-2020-a68-p0-root-182`。这些实例的模态、主体、动作、阶段、条件、时间、继承、quote 与 table 均无需修正。

### 拒绝、合并与拆分实例

| # | norm_id | 条 | 处理 |
|---:|---|---|---|
| 18 | `criminal-law-2020-a39-p0-root-101` | 第三十九条 | rejected；本条是以冒号引出五项义务的结构引领句；具体义务由102—106承载。拒绝独立实例，避免仅含“下列”的空泛规则，102—106改以完整主体和期间条件独立成例。 |
| 40 | `criminal-law-2020-a48-p0-root-123` | 第四十八条 | rejected；与124为同一 quote、同一条款的重复抽取；本条 duty 模态错误且动作截断。拒绝重复实例，由124保留“可以判处死刑同时宣告缓期二年执行”的完整权限规则。 |
| 56 | `criminal-law-2020-a53-p0-root-139` | 第五十三条 | rejected；与140为同一 quote、同一条款的重复抽取；本条 permission 模态错误且动作残为“执行的财产”。拒绝重复实例，由140保留应当随时追缴的完整义务。 |
| 60 | `criminal-law-2020-a54-p1-一-143` | 第五十四条 | rejected；第五十四条第（一）项只是剥夺政治权利范围的枚举成员，无独立行为模态；并入142的完整定义，拒绝独立实例。 |
| 61 | `criminal-law-2020-a54-p2-二-144` | 第五十四条 | rejected；第五十四条第（二）项只是剥夺政治权利范围的枚举成员，且原继承143形成错误链；并入142的完整定义，拒绝独立实例。 |
| 62 | `criminal-law-2020-a54-p3-三-145` | 第五十四条 | rejected；第五十四条第（三）项只是权利范围枚举，国家机关不是行为主体；并入142的完整定义，拒绝独立实例。 |
| 63 | `criminal-law-2020-a54-p4-四-146` | 第五十四条 | rejected；第五十四条第（四）项只是权利范围枚举，公司不是行为主体；并入142的完整定义，拒绝独立实例。 |
| 87 | `criminal-law-2020-a64-p0-root-170` | 第六十四条 | rejected；本条同一句含“一律上缴国库”义务与“不得挪用和自行处理”禁止两种模态，不能由单一 prohibition 完整承载。拒绝该复合实例，建议下游拆分为两条：上缴国库（duty）和禁止挪用/自行处理（prohibition），共用“没收的财物和罚金”条件。 |

合计拒绝 **8** 条：引领句1、重复抽取2、权利枚举4、复合模态1。拒绝行保持完整 null 修正字段；对应内容已并入本条完整规则或在证据中给出拆分方案。

## 四、重点修复

- **定义与模态**：84、142、175、178由 other/procedure/penalty 等改为 definition；129—130改为 effect；87—88、93、100为 liability；122为 penalty。
- **主体错绑**：90区分人民法院/主管部门；92为被禁止从事相关职业的人；93、100为公安机关；102—106为被判处管制的犯罪分子；113为被判处拘役的犯罪分子；126为高级人民法院；127—128为受死刑禁止保护的人员；149—151、156—157、159—160不再把国家、法律、公司、个人当主体；171、174、178补全实质主体。
- **动作残片**：91补全禁止职业决定；94保留参照第313条定罪处罚；100补全治安管理处罚法处罚动作；107、108、112、122、124、126、142、158、161、171、172、174、175、178等去条号/项号并补足宾语或法律效果。
- **条件与例外**：88恢复财产不足/没收的择一条件；89—90把但书拆为可选非刑罚效果；103保留未经执行机关批准；125恢复最高院自行判决例外；128恢复完整但书；129—132恢复死缓期间各项条件；137—141恢复缴纳、强制、追缴和减免条件；147保留第57条排除范围；171—172拆分累犯构成与从重处罚；183把刑期上限归入条件、仅把死刑/无期徒刑作为排除例外。
- **阶段**：量刑、核准、禁止决定、累犯/自首评价统一为 decision；执行义务与财产处置为 execution；定义、刑种期限与一般法律效果为 general。
- **继承纠正**：89、97、123、171清除自继承；95删除前款污染；99不再继承禁止令；107、114、118、130、131、134、155、156、157、169、174、183等按实质上下文独立或重新继承；179—180恢复第67条前两款定义及同款上下文。
- **quote/table**：100/100 quote 精确匹配；全部 region=main、table={}，无需 corrected_quote 或表格重建。

## 五、建议回归断言

1. 第34条84必须是附加刑种类定义，stage=general，不得作为独立没收财产刑罚实例。
2. 第37之一91为人民法院决定权限，92为被禁止职业人员的执行期禁止；93主体必须为公安机关，95不得继承“情节严重的……定罪处罚”。
3. 第39条101拒绝；102—106均以被判处管制的犯罪分子为主体，并保留执行期间。
4. 第48条123与124不得同时保留；124条件必须含应当判处死刑、不是必须立即执行，time_scope=二年。
5. 第49条128例外必须完整为“以特别残忍手段致人死亡”，不得仅写“除外”。
6. 第50条130不得继承129的“没有故意犯罪”条件；131必须保留故意犯罪且情节恶劣；133 stage=decision。
7. 第53条139拒绝，140保留不能全部缴纳与发现可执行财产两项条件，time_scope=任何时候。
8. 第54条142必须完整包含四项权利；143—146不得独立成规范。
9. 第64条170须拆为上缴国库义务与禁止挪用/自行处理两条，不得由单一 prohibition 承载。
10. 第65条171为累犯构成定义，172为从重处罚义务；173时间起算为假释期满之日，174不导入五年期限。
11. 第67条175、178为定义；179—180的但书不是例外，主体不得为司法机关，stage=decision。
12. 第69条183的动作不得粘连全部刑期上限；上限入 conditions，死刑/无期徒刑入 exceptions。

## 六、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见同目录 [norm-c115.jsonl](<reviews/round2/norm-review/results/norm-c115.jsonl>)。

| # | norm_id | 条 | verdict | 核心结果 |
|---:|---|---|---|---|
| 1 | `criminal-law-2020-a34-p3-三-84` | 第三十四条 | corrected | corrected；definition；主体=未标明；动作=没收财产；时间=无；继承=criminal-law-2020-a34-p2-二-83 |
| 2 | `criminal-law-2020-a34-p4-root-85` | 第三十四条 | corrected | corrected；permission；主体=未标明；动作=独立适用附加刑；时间=无；继承=criminal-law-2020-a34-p0-root-81,criminal-law-2020-a34-p1-一-82,criminal-law-2020-a34-p2-二-83,criminal-law-2020-a34-p3-三-84 |
| 3 | `criminal-law-2020-a35-p0-root-86` | 第三十五条 | confirmed_correct | confirmed；permission；主体=未标明；动作=独立适用或者附加适用驱逐出境；时间=无 |
| 4 | `criminal-law-2020-a36-p0-root-87` | 第三十六条 | corrected | corrected；liability；主体=未标明；动作=根据情况判处赔偿经济损失；时间=无 |
| 5 | `criminal-law-2020-a36-p1-root-88` | 第三十六条 | corrected | corrected；liability；主体=承担民事赔偿责任的犯罪分子；动作=先承担对被害人的民事赔偿责任；时间=无；继承=criminal-law-2020-a36-p0-root-87 |
| 6 | `criminal-law-2020-a37-p0-root-89` | 第三十七条 | corrected | corrected；permission；主体=未标明；动作=免予刑事处罚；时间=无 |
| 7 | `criminal-law-2020-a37-p0-root-90` | 第三十七条 | corrected | corrected；permission；主体=人民法院、主管部门；动作=予以训诫或者责令具结悔过、赔礼道歉、赔偿损失或者由主管部门予以行政处罚或者行政处分；时间=无；继承=criminal-law-2020-a37-p0-root-89 |
| 8 | `criminal-law-2020-a37之一-p0-root-91` | 第三十七条之一 | corrected | corrected；permission；主体=人民法院；动作=禁止其自刑罚执行完毕之日或者假释之日起从事相关职业；时间=三年至五年 |
| 9 | `criminal-law-2020-a37之一-p0-root-92` | 第三十七条之一 | corrected | corrected；prohibition；主体=被禁止从事相关职业的人；动作=自刑罚执行完毕之日或者假释之日起从事相关职业；时间=三年至五年；继承=criminal-law-2020-a37之一-p0-root-91 |
| 10 | `criminal-law-2020-a37之一-p1-root-93` | 第三十七条之一 | corrected | corrected；liability；主体=公安机关；动作=对违反禁止职业决定的人依法给予处罚；时间=无；继承=criminal-law-2020-a37之一-p0-root-91,criminal-law-2020-a37之一-p0-root-92 |
| 11 | `criminal-law-2020-a37之一-p1-root-94` | 第三十七条之一 | corrected | corrected；procedure；主体=未标明；动作=依照本法第三百一十三条的规定定罪处罚；时间=无；继承=criminal-law-2020-a37之一-p0-root-91,criminal-law-2020-a37之一-p0-root-92 |
| 12 | `criminal-law-2020-a37之一-p2-root-95` | 第三十七条之一 | corrected | corrected；procedure；主体=未标明；动作=适用其他法律、行政法规关于禁止或者限制从事相关职业的规定；时间=无 |
| 13 | `criminal-law-2020-a38-p0-root-96` | 第三十八条 | corrected | corrected；other；主体=未标明；动作=管制的期限为三个月以上二年以下；时间=三个月以上二年以下 |
| 14 | `criminal-law-2020-a38-p1-root-97` | 第三十八条 | corrected | corrected；permission；主体=未标明；动作=根据犯罪情况，同时禁止犯罪分子在执行期间从事特定活动，进入特定区域、场所，接触特定的人；时间=执行期间；继承=criminal-law-2020-a38-p0-root-96 |
| 15 | `criminal-law-2020-a38-p1-root-98` | 第三十八条 | corrected | corrected；prohibition；主体=被判处管制的犯罪分子；动作=从事特定活动，进入特定区域、场所，接触特定的人；时间=执行期间；继承=criminal-law-2020-a38-p1-root-97 |
| 16 | `criminal-law-2020-a38-p2-root-99` | 第三十八条 | corrected | corrected；duty；主体=未标明；动作=依法实行社区矫正；时间=管制执行期间 |
| 17 | `criminal-law-2020-a38-p3-root-100` | 第三十八条 | corrected | corrected；liability；主体=公安机关；动作=对违反禁止令的人依照《中华人民共和国治安管理处罚法》的规定处罚；时间=无；继承=criminal-law-2020-a38-p1-root-97,criminal-law-2020-a38-p1-root-98 |
| 18 | `criminal-law-2020-a39-p0-root-101` | 第三十九条 | rejected | rejected；本条是以冒号引出五项义务的结构引领句；具体义务由102—106承载。拒绝独立实例，避免仅含“下列”的空泛规则，102—106改以完整主体和期间条件独立成例。 |
| 19 | `criminal-law-2020-a39-p1-一-102` | 第三十九条 | corrected | corrected；duty；主体=被判处管制的犯罪分子；动作=遵守法律、行政法规，服从监督；时间=执行期间 |
| 20 | `criminal-law-2020-a39-p2-二-103` | 第三十九条 | corrected | corrected；prohibition；主体=被判处管制的犯罪分子；动作=行使言论、出版、集会、结社、游行、示威自由的权利；时间=执行期间 |
| 21 | `criminal-law-2020-a39-p3-三-104` | 第三十九条 | corrected | corrected；duty；主体=被判处管制的犯罪分子；动作=按照执行机关规定报告自己的活动情况；时间=执行期间 |
| 22 | `criminal-law-2020-a39-p4-四-105` | 第三十九条 | corrected | corrected；duty；主体=被判处管制的犯罪分子；动作=遵守执行机关关于会客的规定；时间=执行期间 |
| 23 | `criminal-law-2020-a39-p5-五-106` | 第三十九条 | corrected | corrected；duty；主体=被判处管制的犯罪分子；动作=报经执行机关批准；时间=执行期间 |
| 24 | `criminal-law-2020-a39-p6-root-107` | 第三十九条 | corrected | corrected；duty；主体=未标明；动作=同工同酬；时间=执行期间 |
| 25 | `criminal-law-2020-a40-p0-root-108` | 第四十条 | corrected | corrected；duty；主体=执行机关；动作=向本人和其所在单位或者居住地的群众宣布解除管制；时间=管制期满 |
| 26 | `criminal-law-2020-a41-p0-root-109` | 第四十一条 | corrected | corrected；other；主体=未标明；动作=管制的刑期从判决执行之日起计算；时间=无 |
| 27 | `criminal-law-2020-a41-p0-root-110` | 第四十一条 | corrected | corrected；other；主体=未标明；动作=羁押一日折抵刑期二日；时间=羁押一日折抵刑期二日；继承=criminal-law-2020-a41-p0-root-109 |
| 28 | `criminal-law-2020-a42-p0-root-111` | 第四十二条 | corrected | corrected；other；主体=未标明；动作=拘役的期限为一个月以上六个月以下；时间=一个月以上六个月以下 |
| 29 | `criminal-law-2020-a43-p0-root-112` | 第四十三条 | corrected | corrected；duty；主体=公安机关；动作=就近执行拘役；时间=无 |
| 30 | `criminal-law-2020-a43-p1-root-113` | 第四十三条 | corrected | corrected；permission；主体=被判处拘役的犯罪分子；动作=每月回家一天至两天；时间=每月一天至两天；继承=criminal-law-2020-a43-p0-root-112 |
| 31 | `criminal-law-2020-a43-p1-root-114` | 第四十三条 | corrected | corrected；permission；主体=公安机关；动作=酌量发给报酬；时间=执行期间；继承=criminal-law-2020-a43-p0-root-112 |
| 32 | `criminal-law-2020-a44-p0-root-115` | 第四十四条 | corrected | corrected；other；主体=未标明；动作=拘役的刑期从判决执行之日起计算；时间=无 |
| 33 | `criminal-law-2020-a44-p0-root-116` | 第四十四条 | corrected | corrected；other；主体=未标明；动作=羁押一日折抵刑期一日；时间=羁押一日折抵刑期一日；继承=criminal-law-2020-a44-p0-root-115 |
| 34 | `criminal-law-2020-a45-p0-root-117` | 第四十五条 | corrected | corrected；other；主体=未标明；动作=有期徒刑的期限为六个月以上十五年以下；时间=六个月以上十五年以下 |
| 35 | `criminal-law-2020-a46-p0-root-118` | 第四十六条 | corrected | corrected；duty；主体=未标明；动作=在监狱或者其他执行场所执行；时间=无 |
| 36 | `criminal-law-2020-a46-p0-root-119` | 第四十六条 | corrected | corrected；duty；主体=被判处有期徒刑、无期徒刑的犯罪分子；动作=参加劳动，接受教育和改造；时间=无；继承=criminal-law-2020-a46-p0-root-118 |
| 37 | `criminal-law-2020-a47-p0-root-120` | 第四十七条 | corrected | corrected；other；主体=未标明；动作=有期徒刑的刑期从判决执行之日起计算；时间=无 |
| 38 | `criminal-law-2020-a47-p0-root-121` | 第四十七条 | corrected | corrected；other；主体=未标明；动作=羁押一日折抵刑期一日；时间=羁押一日折抵刑期一日；继承=criminal-law-2020-a47-p0-root-120 |
| 39 | `criminal-law-2020-a48-p0-root-122` | 第四十八条 | corrected | corrected；penalty；主体=未标明；动作=适用死刑；时间=无 |
| 40 | `criminal-law-2020-a48-p0-root-123` | 第四十八条 | rejected | rejected；与124为同一 quote、同一条款的重复抽取；本条 duty 模态错误且动作截断。拒绝重复实例，由124保留“可以判处死刑同时宣告缓期二年执行”的完整权限规则。 |
| 41 | `criminal-law-2020-a48-p0-root-124` | 第四十八条 | corrected | corrected；permission；主体=未标明；动作=判处死刑同时宣告缓期二年执行；时间=二年；继承=criminal-law-2020-a48-p0-root-122 |
| 42 | `criminal-law-2020-a48-p1-root-125` | 第四十八条 | corrected | corrected；duty；主体=人民法院；动作=报请最高人民法院核准；时间=无 |
| 43 | `criminal-law-2020-a48-p1-root-126` | 第四十八条 | corrected | corrected；permission；主体=高级人民法院；动作=判决或者核准死刑缓期执行；时间=无 |
| 44 | `criminal-law-2020-a49-p0-root-127` | 第四十九条 | corrected | corrected；prohibition；主体=犯罪的时候不满十八周岁的人、审判的时候怀孕的妇女；动作=适用死刑；时间=无；继承=criminal-law-2020-a48-p0-root-122 |
| 45 | `criminal-law-2020-a49-p1-root-128` | 第四十九条 | corrected | corrected；prohibition；主体=审判的时候已满七十五周岁的人；动作=适用死刑；时间=无；继承=criminal-law-2020-a48-p0-root-122 |
| 46 | `criminal-law-2020-a50-p0-root-129` | 第五十条 | corrected | corrected；effect；主体=未标明；动作=减为无期徒刑；时间=二年 |
| 47 | `criminal-law-2020-a50-p0-root-130` | 第五十条 | corrected | corrected；effect；主体=未标明；动作=减为二十五年有期徒刑；时间=二年|二十五年 |
| 48 | `criminal-law-2020-a50-p0-root-131` | 第五十条 | corrected | corrected；duty；主体=人民法院；动作=报请最高人民法院核准后执行死刑；时间=无 |
| 49 | `criminal-law-2020-a50-p0-root-132` | 第五十条 | corrected | corrected；procedure；主体=人民法院；动作=重新计算死刑缓期执行期间并报最高人民法院备案；时间=无 |
| 50 | `criminal-law-2020-a50-p1-root-133` | 第五十条 | corrected | corrected；permission；主体=人民法院；动作=同时决定对其限制减刑；时间=无 |
| 51 | `criminal-law-2020-a51-p0-root-134` | 第五十一条 | corrected | corrected；other；主体=未标明；动作=死刑缓期执行期间从判决确定之日起计算；时间=无 |
| 52 | `criminal-law-2020-a51-p0-root-135` | 第五十一条 | corrected | corrected；other；主体=未标明；动作=死刑缓期执行减为有期徒刑的刑期从死刑缓期执行期满之日起计算；时间=无；继承=criminal-law-2020-a51-p0-root-134 |
| 53 | `criminal-law-2020-a52-p0-root-136` | 第五十二条 | corrected | corrected；duty；主体=未标明；动作=根据犯罪情节决定罚金数额；时间=无 |
| 54 | `criminal-law-2020-a53-p0-root-137` | 第五十三条 | corrected | corrected；duty；主体=被判处罚金的犯罪分子；动作=在判决指定的期限内一次或者分期缴纳罚金；时间=判决指定的期限 |
| 55 | `criminal-law-2020-a53-p0-root-138` | 第五十三条 | corrected | corrected；duty；主体=未标明；动作=强制缴纳罚金；时间=无；继承=criminal-law-2020-a53-p0-root-137 |
| 56 | `criminal-law-2020-a53-p0-root-139` | 第五十三条 | rejected | rejected；与140为同一 quote、同一条款的重复抽取；本条 permission 模态错误且动作残为“执行的财产”。拒绝重复实例，由140保留应当随时追缴的完整义务。 |
| 57 | `criminal-law-2020-a53-p0-root-140` | 第五十三条 | corrected | corrected；duty；主体=人民法院；动作=随时追缴罚金；时间=任何时候；继承=criminal-law-2020-a53-p0-root-137 |
| 58 | `criminal-law-2020-a53-p1-root-141` | 第五十三条 | confirmed_correct | confirmed；permission；主体=人民法院；动作=延期缴纳、酌情减少或者免除；时间=无 |
| 59 | `criminal-law-2020-a54-p0-root-142` | 第五十四条 | corrected | corrected；definition；主体=未标明；动作=剥夺政治权利是剥夺选举权和被选举权、言论、出版、集会、结社、游行、示威自由的权利、担任国家机关职务的权利、担任国有公司、企业、事业单位和人民团体领导职务的权利；时间=无 |
| 60 | `criminal-law-2020-a54-p1-一-143` | 第五十四条 | rejected | rejected；第五十四条第（一）项只是剥夺政治权利范围的枚举成员，无独立行为模态；并入142的完整定义，拒绝独立实例。 |
| 61 | `criminal-law-2020-a54-p2-二-144` | 第五十四条 | rejected | rejected；第五十四条第（二）项只是剥夺政治权利范围的枚举成员，且原继承143形成错误链；并入142的完整定义，拒绝独立实例。 |
| 62 | `criminal-law-2020-a54-p3-三-145` | 第五十四条 | rejected | rejected；第五十四条第（三）项只是权利范围枚举，国家机关不是行为主体；并入142的完整定义，拒绝独立实例。 |
| 63 | `criminal-law-2020-a54-p4-四-146` | 第五十四条 | rejected | rejected；第五十四条第（四）项只是权利范围枚举，公司不是行为主体；并入142的完整定义，拒绝独立实例。 |
| 64 | `criminal-law-2020-a55-p0-root-147` | 第五十五条 | corrected | corrected；other；主体=未标明；动作=剥夺政治权利的期限为一年以上五年以下；时间=一年以上五年以下 |
| 65 | `criminal-law-2020-a55-p1-root-148` | 第五十五条 | corrected | corrected；other；主体=未标明；动作=剥夺政治权利的期限与管制的期限相等，同时执行；时间=与管制的期限相等；继承=criminal-law-2020-a55-p0-root-147 |
| 66 | `criminal-law-2020-a56-p0-root-149` | 第五十六条 | corrected | corrected；duty；主体=未标明；动作=附加剥夺政治权利；时间=无 |
| 67 | `criminal-law-2020-a56-p0-root-150` | 第五十六条 | corrected | corrected；permission；主体=未标明；动作=附加剥夺政治权利；时间=无 |
| 68 | `criminal-law-2020-a56-p1-root-151` | 第五十六条 | corrected | corrected；procedure；主体=未标明；动作=依照本法分则的规定独立适用剥夺政治权利；时间=无 |
| 69 | `criminal-law-2020-a57-p0-root-152` | 第五十七条 | corrected | corrected；duty；主体=未标明；动作=剥夺政治权利终身；时间=终身 |
| 70 | `criminal-law-2020-a57-p1-root-153` | 第五十七条 | corrected | corrected；duty；主体=未标明；动作=将附加剥夺政治权利的期限改为三年以上十年以下；时间=三年以上十年以下；继承=criminal-law-2020-a57-p0-root-152 |
| 71 | `criminal-law-2020-a58-p0-root-154` | 第五十八条 | corrected | corrected；other；主体=未标明；动作=附加剥夺政治权利的刑期从徒刑、拘役执行完毕之日或者从假释之日起计算；时间=无 |
| 72 | `criminal-law-2020-a58-p0-root-155` | 第五十八条 | corrected | corrected；other；主体=未标明；动作=剥夺政治权利的效力施用于主刑执行期间；时间=主刑执行期间 |
| 73 | `criminal-law-2020-a58-p1-root-156` | 第五十八条 | corrected | corrected；duty；主体=被剥夺政治权利的犯罪分子；动作=遵守法律、行政法规和国务院公安部门有关监督管理的规定，服从监督；时间=执行期间 |
| 74 | `criminal-law-2020-a58-p1-root-157` | 第五十八条 | corrected | corrected；prohibition；主体=被剥夺政治权利的犯罪分子；动作=行使本法第五十四条规定的各项权利；时间=执行期间 |
| 75 | `criminal-law-2020-a59-p0-root-158` | 第五十九条 | corrected | corrected；definition；主体=未标明；动作=没收犯罪分子个人所有财产的一部或者全部；时间=无 |
| 76 | `criminal-law-2020-a59-p0-root-159` | 第五十九条 | corrected | corrected；duty；主体=未标明；动作=对犯罪分子个人及其扶养的家属保留必需的生活费用；时间=无；继承=criminal-law-2020-a59-p0-root-158 |
| 77 | `criminal-law-2020-a59-p1-root-160` | 第五十九条 | corrected | corrected；prohibition；主体=未标明；动作=没收属于犯罪分子家属所有或者应有的财产；时间=无；继承=criminal-law-2020-a59-p0-root-158 |
| 78 | `criminal-law-2020-a60-p0-root-161` | 第六十条 | corrected | corrected；duty；主体=未标明；动作=偿还正当债务；时间=无；继承=criminal-law-2020-a59-p0-root-158 |
| 79 | `criminal-law-2020-a61-p0-root-162` | 第六十一条 | confirmed_correct | confirmed；duty；主体=未标明；动作=根据犯罪的事实、犯罪的性质、情节和对于社会的危害程度依照本法的有关规定判处；时间=无 |
| 80 | `criminal-law-2020-a62-p0-root-163` | 第六十二条 | confirmed_correct | confirmed；duty；主体=未标明；动作=在法定刑的限度以内判处刑罚；时间=无 |
| 81 | `criminal-law-2020-a63-p0-root-164` | 第六十三条 | confirmed_correct | confirmed；duty；主体=未标明；动作=在法定刑以下判处刑罚；时间=无 |
| 82 | `criminal-law-2020-a63-p0-root-165` | 第六十三条 | confirmed_correct | confirmed；duty；主体=未标明；动作=在法定量刑幅度的下一个量刑幅度内判处刑罚；时间=无 |
| 83 | `criminal-law-2020-a63-p1-root-166` | 第六十三条 | corrected | corrected；permission；主体=人民法院；动作=在法定刑以下判处刑罚；时间=无 |
| 84 | `criminal-law-2020-a64-p0-root-167` | 第六十四条 | corrected | corrected；duty；主体=未标明；动作=予以追缴或者责令退赔；时间=无 |
| 85 | `criminal-law-2020-a64-p0-root-168` | 第六十四条 | corrected | corrected；duty；主体=未标明；动作=及时返还；时间=无；继承=criminal-law-2020-a64-p0-root-167 |
| 86 | `criminal-law-2020-a64-p0-root-169` | 第六十四条 | corrected | corrected；duty；主体=未标明；动作=没收违禁品和供犯罪所用的本人财物；时间=无 |
| 87 | `criminal-law-2020-a64-p0-root-170` | 第六十四条 | rejected | rejected；本条同一句含“一律上缴国库”义务与“不得挪用和自行处理”禁止两种模态，不能由单一 prohibition 完整承载。拒绝该复合实例，建议下游拆分为两条：上缴国库（duty）和禁止挪用/自行处理（prohibition），共用“没收的财物和罚金”条件。 |
| 88 | `criminal-law-2020-a65-p0-root-171` | 第六十五条 | corrected | corrected；definition；主体=被判处有期徒刑以上刑罚的犯罪分子；动作=构成累犯；时间=五年 |
| 89 | `criminal-law-2020-a65-p0-root-172` | 第六十五条 | corrected | corrected；duty；主体=未标明；动作=从重处罚；时间=五年；继承=criminal-law-2020-a65-p0-root-171 |
| 90 | `criminal-law-2020-a65-p1-root-173` | 第六十五条 | corrected | corrected；other；主体=被假释的犯罪分子；动作=前款规定的期限从假释期满之日起计算；时间=五年；继承=criminal-law-2020-a65-p0-root-171,criminal-law-2020-a65-p0-root-172 |
| 91 | `criminal-law-2020-a66-p0-root-174` | 第六十六条 | corrected | corrected；other；主体=犯罪分子；动作=以累犯论处；时间=任何时候 |
| 92 | `criminal-law-2020-a67-p0-root-175` | 第六十七条 | corrected | corrected；definition；主体=犯罪分子；动作=构成自首；时间=无 |
| 93 | `criminal-law-2020-a67-p0-root-176` | 第六十七条 | confirmed_correct | confirmed；permission；主体=未标明；动作=从轻或者减轻处罚；时间=无 |
| 94 | `criminal-law-2020-a67-p0-root-177` | 第六十七条 | confirmed_correct | confirmed；permission；主体=未标明；动作=免除处罚；时间=无 |
| 95 | `criminal-law-2020-a67-p1-root-178` | 第六十七条 | corrected | corrected；definition；主体=被采取强制措施的犯罪嫌疑人、被告人和正在服刑的罪犯；动作=以自首论；时间=无；继承=criminal-law-2020-a67-p0-root-175 |
| 96 | `criminal-law-2020-a67-p2-root-179` | 第六十七条 | corrected | corrected；permission；主体=未标明；动作=从轻处罚；时间=无；继承=criminal-law-2020-a67-p0-root-175,criminal-law-2020-a67-p1-root-178 |
| 97 | `criminal-law-2020-a67-p2-root-180` | 第六十七条 | corrected | corrected；permission；主体=未标明；动作=减轻处罚；时间=无；继承=criminal-law-2020-a67-p2-root-179 |
| 98 | `criminal-law-2020-a68-p0-root-181` | 第六十八条 | confirmed_correct | confirmed；permission；主体=未标明；动作=从轻或者减轻处罚；时间=无 |
| 99 | `criminal-law-2020-a68-p0-root-182` | 第六十八条 | confirmed_correct | confirmed；permission；主体=未标明；动作=减轻或者免除处罚；时间=无 |
| 100 | `criminal-law-2020-a69-p0-root-183` | 第六十九条 | corrected | corrected；duty；主体=未标明；动作=酌情决定执行的刑期；时间=三年|一年|三十五年|二十年|二十五年 |

## 七、结论

本切片100条全部覆盖：确认正确 **10** 条，修正 **82** 条，拒绝 **8** 条，无待法律仲裁。所有文本引证准确，问题集中在模态/阶段、主体错绑、动作整句或残片、条件丢失/污染、例外表达、继承错误以及引领句/重复碎片/枚举项/复合规则的处理。本轮仅写本报告与 [norm-c115.jsonl](<reviews/round2/norm-review/results/norm-c115.jsonl>)，未修改 inventory、黄金集、源码或 normalized 原文。
