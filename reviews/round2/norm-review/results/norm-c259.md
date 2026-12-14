# norm-c259 规范实例复核报告

## 一、范围、方法与结论

逐条复核 [norm-c259.jsonl](<reviews/round2/norm-review/slices-compact/norm-c259.jsonl>) 的 **100** 个实例，并对照 [inventory_v2.json](<data/semantic/inventory_v2.json>) 与两份 normalized 原文。覆盖《消耗臭氧层物质管理条例》第31—42条30条，以及《中华人民共和国个人所得税法》第1—10条70条。

| 文档 | 本片实例数 | 核对条文 | 官方来源 |
|---|---:|---|---|
| `external-audit-ff8081819ff541ea01a0ae8ea0603d55` | 30 | [normalized 第31—42条](<data/normalized/external-audit-ff8081819ff541ea01a0ae8ea0603d55.json#L262-L352>) | https://flk.npc.gov.cn/detail?id=ff8081819ff541ea01a0ae8ea0603d55 |
| `individual-income-tax-law-2018` | 70 | [normalized 第1—10条](<data/normalized/individual-income-tax-law-2018.json#L20-L129>) | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf724bd0609 |

- 100/100 的 `norm_id` 唯一且与输入顺序一致；100/100 在 inventory 中存在，slice 与 inventory 字段一致。
- 100/100 引文与 inventory `span.quote`、`quote_sha256` 及 normalized 对应条文的连续子串一致，故 `corrected_quote` 均为 `null`。
- 100 条均为 `region=main`、`table={}`，本片无需修正表格元数据。
- 已交叉读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)/[major-defects.json](<reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。本片复现“对象/规范文本作主体、动作截断、条件丢失、阶段错标、列表继承缺失”等同类缺陷，但未直接涉及两份报告点名的劳动合同法、立法法或附表文档。
- 仅写入本报告及 [norm-c259.jsonl](<reviews/round2/norm-review/results/norm-c259.jsonl>)，未修改 inventory、黄金集、源码或 normalized 原文。

## 二、裁决统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 97 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 95 |
| medium | 5 |
| low | 0 |

字段修正数（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 72 |
| actor_role | 69 |
| action_key | 90 |
| consequence | 31 |
| stage | 15 |
| conditions | 96 |
| exceptions | 2 |
| time_scope | 11 |
| inherited_from | 58 |
| priority | 3 |
| quote | 0 |
| table | 0 |

## 三、主要复核结论

1. **行政处罚主体与后果分离**：消耗臭氧层物质管理条例各处罚条的 `actor_role` 应指向被处罚单位/人员，不能写主管部门、国务院或“法律”；罚款、没收、核减配额、吊证、停产停业等进入 `action_key`/`consequence`，具体违法事实进入 `conditions`。
2. **加重档与列表项继承**：第31、32、34—38条的“情节严重”“拒不改正”须继承基本违法情形；第32、37条列表项直接继承各自主干，不能彼此串联。第39条刑事责任、第40条人员罚款/治安处罚/刑事责任均继承核心违法，不把其他处罚档串成条件。
3. **个人所得税模态重建**：居民/非居民个人、纳税年度、纳税人/扣缴义务人、专项扣除等定义为 `definition`；税率、免税、计算公式、识别号确定等法律效果为 `effect`；缴税、申报、提供识别号为 `duty`；减征、捐赠扣除、境外税额抵免为 `permission`；纳税调整为 `right`。
4. **纯标题与重复抽取拒绝**：个税法第3条“个人所得税的税率：”和第6条“应纳税所得额的计算：”仅为清单标题；第7条 `root-55` 与 `root-54` 同 span 重复，且但书是抵免上限而非独立禁止，均拒绝或合并。
5. **条件、例外与期间**：删除“下列”占位、整句定义复述和上句错误条件；补足第6条捐赠30%上限及国务院全额扣除例外、第7条境外税额抵免上限、第8条纳税调整三项事由和第10条七项申报事由；保留3年禁申请、纳税年度、每月/每次、四千元分档等期间或阈值。

## 四、已拒绝实例

| # | norm_id | 理由 |
|---:|---|---|
| 49 | `individual-income-tax-law-2018-a3-p0-root-19` | 本条仅为“个人所得税的税率：”清单引导标题，不含独立税率、义务或法律效果；实际规范由第三条第（一）至（三）项承载，故拒绝该标题实例，且后续项不应继承被拒标题。 |
| 69 | `individual-income-tax-law-2018-a6-p0-root-39` | 本条仅为“应纳税所得额的计算：”清单标题，不含独立计算公式或义务；实际计算规范由第六条第（一）至（六）项及后续款项承载，故拒绝。 |
| 85 | `individual-income-tax-law-2018-a7-p0-root-55` | 与root-54为同一span、同一抵免规范的重复抽取；“但抵免额不得超过……”是root-54的法定限制/例外，不是独立prohibition，应合并入root-54的exceptions，不保留第二例。 |

## 五、需工程修复清单

1. **列表继承**：为第32条三项、第37条四项、第2条九项、第4条十项、第5条两项、第8条三项、第10条五项补建对 chapeau 的直接继承；避免串行继承。
2. **复合规则拆分**：
   - 消耗臭氧层物质管理条例第39条第二款应拆为“撤销许可/审批”“3年内不得再次申请”“10万—50万元罚款”三条；本行 `root-129` 暂完整保留复合语义。
   - 个税法第5条主干应拆为个人减征权限与地方政府规定幅度期限并备案义务；第5条后款应拆为国务院授权与报备案义务；第6条末句应拆为专项附加扣除定义与国务院确定标准步骤并备案义务。
3. **重复合并**：将个税法第7条 `root-55` 合并入 `root-54` 的 `exceptions`，不保留独立 prohibition。
4. **标题拒绝**：拒绝个税法第3条 `root-19` 和第6条 `root-39`，后续实质项不得继承被拒标题。
5. **来源版本核验**：normalized 元数据记载《消耗臭氧层物质管理条例》2026-08-15施行，但第42条原文为“自2010年6月1日起施行”。[国家法律法规数据库接口](<https://flk.npc.gov.cn/law-search/search/flfgDetails?bbbs=ff8081819ff541ea01a0ae8ea0603d55>)亦返回2026-08-15。本复核按条文原文保留2010年6月1日，不擅自改写；请来源/版本管线核实该日是否为保留原施行日或抽取版本混合。
6. **表格边界**：本片100条均非表格。个税法当前 inventory 仅有8个 article 22 表标题/表头 `skipped_fragments`，均不在本片；[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>) 建议恢复的税率表内容应在第22条专项处理，不能据此把本片正文实例误判为表格。

## 六、需仲裁清单

本轮 `needs_legal_review=0`。以下5条为 `medium`，均是单行 schema 无法无损拆分或原文省略主体所致的建模口径，不是实体法疑义：

| norm_id | 暂定处理 | 需确认口径 |
|---|---|---|
| `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a39-p1-root-129` | penalty / 以欺骗、贿赂等不正当手段取得消耗臭氧层物质进出口配额、进出口审批单、进出口许可证的单位 | 原prohibition、部门主体和截断action均错误；本句含撤销、三年禁申请和罚款三种效果，单行暂完整保留复合语义，工程上应拆为三条。 |
| `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a41-p0-root-134` | effect / 因违反本条例规定受到行政处罚的单位或者个人 | 这是行政处罚后的信用记录与公布法律效果，不是国家承担的一般procedure；具体记载机关未明示，actor取受处罚者并保留 medium。 |
| `individual-income-tax-law-2018-a5-p0-root-35` | permission / 个人 | “可以减征”是纳税人权限，actor不能未标明；本句同时含地方政府规定幅度期限并备案的义务，单行保留主权限并在consequence承载附属程序，工程上应拆分。 |
| `individual-income-tax-law-2018-a5-p3-root-38` | permission / 国务院 | 国务院可以规定其他减税情形是permission，原conditions错误继承第（二）项；句中同时含报备案义务，单行完整保留，工程上可拆为授权与备案两条。 |
| `individual-income-tax-law-2018-a6-p9-root-53` | definition / 居民个人 | 专项附加扣除的范围是定义，定义主体不是国务院；同句另含国务院确定标准步骤并备案的义务，单行在definition中保留定义并以consequence承载附属义务，工程上应拆分。 |

## 七、逐条复核清单（100/100）

| # | norm_id | 裁决/置信度 | 修正后模态·主体·阶段 | 证据摘要 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a31-p0-root-106` | corrected/high | penalty·无使用配额许可证使用消耗臭氧层物质的单位或者将已淘汰的消耗臭氧层物质用于本条例所列用途的单位·execution | 这是第三十一条基本处罚的加重档；actor不能未标明，条件必须继承第三十一条两类违法使用情形并另含“情节严重”，不得把整句处罚复述为唯一条件。 |
| 2 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a32-p0-root-107` | corrected/high | penalty·消耗臭氧层物质的生产、使用单位·execution | 主干是行政机关对违法生产、使用单位的处罚；actor应指向被处罚单位，action去条号并保留没收、罚款和配额核减，条件不能用“下列”占位。 |
| 3 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a32-p0-root-108` | corrected/high | penalty·消耗臭氧层物质的生产、使用单位·execution | “情节严重”是加重处罚条件，吊销配额许可证是处罚后果；主体不是国务院，且须继承主干及三项并列违法情形。 |
| 4 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a32-p1-一-109` | corrected/high | penalty·消耗臭氧层物质的生产单位·execution | 本项是第三十二条处罚主干的独立违法情形，不是主体为国务院的other；去项号，按生产/使用单位确定actor，事由入条件并继承主干，基本与加重处罚后果均保留。 |
| 5 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a32-p2-二-110` | corrected/high | penalty·消耗臭氧层物质的生产单位·execution | 本项是第三十二条处罚主干的独立违法情形，不是主体为国务院的other；去项号，按生产/使用单位确定actor，事由入条件并继承主干，基本与加重处罚后果均保留。 |
| 6 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a32-p3-三-111` | corrected/high | penalty·消耗臭氧层物质的使用单位·execution | 本项是第三十二条处罚主干的独立违法情形，不是主体为国务院的other；去项号，按生产/使用单位确定actor，事由入条件并继承主干，基本与加重处罚后果均保留。 |
| 7 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a33-p0-root-112` | corrected/high | penalty·消耗臭氧层物质的生产、销售、使用单位·execution | actor应指向实施违法销售或购买的单位而非泛称部门；action去条号，条件只保留相对方不符合本条例规定这一核心违法要件。 |
| 8 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a33-p0-root-113` | corrected/high | penalty·取得生产、使用配额许可证的单位·execution | 这是对已取得配额许可证单位的附加处罚后果，不是other；actor不是国务院，违法销售/购买条件须继承第三十三条主干。 |
| 9 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a34-p0-root-114` | corrected/high | penalty·消耗臭氧层物质的生产、使用单位·execution | 基本处罚档的actor应为生产、使用单位；action去条号，条件保留未采取防泄漏减排措施，不能复制整句。 |
| 10 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a34-p0-root-115` | corrected/high | penalty·消耗臭氧层物质的生产、使用单位·execution | “拒不改正”是加重处罚触发条件，actor仍为原违法单位而非国务院；须继承基本违法情形。 |
| 11 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a35-p0-root-116` | corrected/high | penalty·从事含消耗臭氧层物质的制冷设备、制冷系统或者灭火系统的维修、报废处理等经营活动的单位·execution | actor应为维修、报废处理等单位，action去条号；条件保留未回收、循环利用或交无害化处置的完整违法行为。 |
| 12 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a35-p0-root-117` | corrected/high | penalty·从事含消耗臭氧层物质的制冷设备、制冷系统或者灭火系统的维修、报废处理等经营活动的单位·execution | 拒不改正后的停产/停业整治是行政处罚，不是一般procedure；actor同基本档，条件须继承原违法并补充拒不改正。 |
| 13 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a36-p0-root-118` | corrected/high | penalty·从事消耗臭氧层物质回收、再生利用、销毁等经营活动的单位，以及生产过程中附带产生消耗臭氧层物质的单位·execution | actor应完整覆盖回收再生利用销毁单位及附带产生单位；action去条号，条件保留未无害化处置且直接排放。 |
| 14 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a36-p0-root-119` | corrected/high | penalty·从事消耗臭氧层物质回收、再生利用、销毁等经营活动的单位，以及生产过程中附带产生消耗臭氧层物质的单位·execution | 这是第三十六条基本处罚后的加重行政制裁，模态应为penalty；主体同前，条件须含直接排放违法与拒不改正。 |
| 15 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a37-p0-root-120` | corrected/high | penalty·从事消耗臭氧层物质生产、销售、使用、进出口、回收、再生利用、销毁等经营活动的单位，以及从事含消耗臭氧层物质的制冷设备、制冷系统或者灭火系统的维修、报废处理等经营活动的单位·execution | 主干是责令改正并处罚款；actor应保留两类经营单位全集，不能用部门泛称，条件须落实为四项事由之一。 |
| 16 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a37-p1-一-121` | corrected/high | penalty·从事消耗臭氧层物质生产、销售、使用、进出口、回收、再生利用、销毁等经营活动的单位，以及从事含消耗臭氧层物质的制冷设备、制冷系统或者灭火系统的维修、报废处理等经营活动的单位·execution | 本项是第三十七条行政处罚的具体事由，不是主体为部门/人员的独立义务；去项号，actor恢复主干两类单位，事由入条件并直接继承处罚主干。 |
| 17 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a37-p2-二-122` | corrected/high | penalty·从事消耗臭氧层物质生产、销售、使用、进出口、回收、再生利用、销毁等经营活动的单位，以及从事含消耗臭氧层物质的制冷设备、制冷系统或者灭火系统的维修、报废处理等经营活动的单位·execution | 本项是第三十七条行政处罚的具体事由，不是主体为部门/人员的独立义务；去项号，actor恢复主干两类单位，事由入条件并直接继承处罚主干。 |
| 18 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a37-p3-三-123` | corrected/high | penalty·从事消耗臭氧层物质生产、销售、使用、进出口、回收、再生利用、销毁等经营活动的单位，以及从事含消耗臭氧层物质的制冷设备、制冷系统或者灭火系统的维修、报废处理等经营活动的单位·execution | 本项是第三十七条行政处罚的具体事由，不是主体为部门/人员的独立义务；去项号，actor恢复主干两类单位，事由入条件并直接继承处罚主干。 |
| 19 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a37-p4-四-124` | corrected/high | penalty·从事消耗臭氧层物质生产、销售、使用、进出口、回收、再生利用、销毁等经营活动的单位，以及从事含消耗臭氧层物质的制冷设备、制冷系统或者灭火系统的维修、报废处理等经营活动的单位·investigation | 本项是第三十七条行政处罚的具体事由，不是主体为部门/人员的独立义务；去项号，actor恢复主干两类单位，事由入条件并直接继承处罚主干。 |
| 20 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a38-p0-root-125` | corrected/high | penalty·生产、使用消耗臭氧层物质数量较大，以及生产过程中附带产生消耗臭氧层物质数量较大的单位·execution | 原prohibition及截断action均错误；这是监测义务违反的处罚，actor为数量较大单位，两类违法情形须完整保留。 |
| 21 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a38-p0-root-126` | corrected/high | penalty·生产、使用消耗臭氧层物质数量较大，以及生产过程中附带产生消耗臭氧层物质数量较大的单位·execution | 拒不改正后的停产/停业整治是加重行政处罚，不是procedure；主体同基本档，须继承监测违法条件。 |
| 22 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a39-p0-root-127` | corrected/high | penalty·进出口单位·execution | 这是海关处罚规范，不是主体为“法律”的procedure；actor为进出口单位，阶段应为execution，条件保留无证或超范围进出口。 |
| 23 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a39-p0-root-128` | corrected/high | liability·构成犯罪的进出口单位·execution | 刑事责任主体是实施前段违法进出口且构成犯罪者，不是“法律”；条件须继承前段违法并另含构成犯罪。 |
| 24 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a39-p1-root-129` | corrected/medium | penalty·以欺骗、贿赂等不正当手段取得消耗臭氧层物质进出口配额、进出口审批单、进出口许可证的单位·execution | 原prohibition、部门主体和截断action均错误；本句含撤销、三年禁申请和罚款三种效果，单行暂完整保留复合语义，工程上应拆为三条。 |
| 25 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a40-p0-root-130` | corrected/high | penalty·拒绝、阻碍生态环境主管部门或者其他有关部门的监督检查，或者在接受监督检查时弄虚作假的单位或者个人·investigation | actor应指向被处罚的单位或者个人，action去条号；监督检查阻碍/造假条件与调查阶段均须保留。 |
| 26 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a40-p0-root-131` | corrected/high | penalty·直接负责的主管人员和其他直接责任人员·execution | 人员罚款是第四十条的独立责任档，actor正确但条件不能只复制处罚句；须继承阻碍检查或造假行为。 |
| 27 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a40-p0-root-132` | corrected/high | penalty·构成违反治安管理行为的单位或者个人·execution | 治安管理处罚属penalty而非other；actor不是公安机关，条件须包含第四十条违法及构成违反治安管理行为。 |
| 28 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a40-p0-root-133` | corrected/high | liability·构成犯罪的单位或者个人·execution | 刑事责任主体不是公安机关；条件应仅继承第四十条核心违法并补充构成犯罪，不能把各处罚档串成条件。 |
| 29 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a41-p0-root-134` | corrected/medium | effect·因违反本条例规定受到行政处罚的单位或者个人·execution | 这是行政处罚后的信用记录与公布法律效果，不是国家承担的一般procedure；具体记载机关未明示，actor取受处罚者并保留 medium。 |
| 30 | `external-audit-ff8081819ff541ea01a0ae8ea0603d55-a42-p0-root-135` | corrected/high | effect·未标明·general | 施行日期是法律效果，不是other；action去条号，time_scope保留完整起算日。normalized元数据effective=2026-08-15与本条2010年6月1日存在版本冲突，已在报告列为来源核验事项，不擅改条文。 |
| 31 | `individual-income-tax-law-2018-a1-p0-root-1` | corrected/high | definition·个人·general | 居民个人标准是定义，不是other；actor个人可保留，stage=general，定义全文不应重复作为适用条件。 |
| 32 | `individual-income-tax-law-2018-a1-p0-root-2` | corrected/high | duty·居民个人·execution | 居民个人缴纳境内外所得个人所得税是法定义务，procedure不能表达义务；所得来源范围应入条件。 |
| 33 | `individual-income-tax-law-2018-a1-p1-root-3` | corrected/high | definition·个人·general | 非居民个人标准是定义，不是other；stage应为general，不能沿用上句纳税义务的execution，也不应复制整句为条件。 |
| 34 | `individual-income-tax-law-2018-a1-p1-root-4` | corrected/high | duty·非居民个人·execution | 非居民个人就境内所得纳税是duty；actor应具体为非居民个人，条件限定境内所得。 |
| 35 | `individual-income-tax-law-2018-a1-p2-root-5` | corrected/high | definition·未标明·general | 纳税年度是法定期限定义，actor不是个人；原conditions错误继承非居民个人纳税句，应清空并单列完整年度期间。 |
| 36 | `individual-income-tax-law-2018-a2-p0-root-6` | corrected/high | duty·个人·execution | duty、个人主体和缴纳动作正确，但“下列”不是可执行条件；应落实为第二条第（一）至（九）项所得。 |
| 37 | `individual-income-tax-law-2018-a2-p1-一-7` | corrected/high | duty·个人·execution | 本项是第二条纳税义务的具体所得类型，不是孤立other；去项号，以个人为义务主体，所得类型入条件并直接继承主干。 |
| 38 | `individual-income-tax-law-2018-a2-p2-二-8` | corrected/high | duty·个人·execution | 本项是第二条纳税义务的具体所得类型，不是孤立other；去项号，以个人为义务主体，所得类型入条件并直接继承主干。 |
| 39 | `individual-income-tax-law-2018-a2-p3-三-9` | corrected/high | duty·个人·execution | 本项是第二条纳税义务的具体所得类型，不是孤立other；去项号，以个人为义务主体，所得类型入条件并直接继承主干。 |
| 40 | `individual-income-tax-law-2018-a2-p4-四-10` | corrected/high | duty·个人·execution | 本项是第二条纳税义务的具体所得类型，不是孤立other；去项号，以个人为义务主体，所得类型入条件并直接继承主干。 |
| 41 | `individual-income-tax-law-2018-a2-p5-五-11` | corrected/high | duty·个人·execution | 本项是第二条纳税义务的具体所得类型，不是孤立other；去项号，以个人为义务主体，所得类型入条件并直接继承主干。 |
| 42 | `individual-income-tax-law-2018-a2-p6-六-12` | corrected/high | duty·个人·execution | 本项是第二条纳税义务的具体所得类型，不是孤立other；去项号，以个人为义务主体，所得类型入条件并直接继承主干。 |
| 43 | `individual-income-tax-law-2018-a2-p7-七-13` | corrected/high | duty·个人·execution | 本项是第二条纳税义务的具体所得类型，不是孤立other；去项号，以个人为义务主体，所得类型入条件并直接继承主干。 |
| 44 | `individual-income-tax-law-2018-a2-p8-八-14` | corrected/high | duty·个人·execution | 本项是第二条纳税义务的具体所得类型，不是孤立other；去项号，以个人为义务主体，所得类型入条件并直接继承主干。 |
| 45 | `individual-income-tax-law-2018-a2-p9-九-15` | corrected/high | duty·个人·execution | 本项是第二条纳税义务的具体所得类型，不是孤立other；去项号，以个人为义务主体，所得类型入条件并直接继承主干。 |
| 46 | `individual-income-tax-law-2018-a2-p10-root-16` | corrected/high | effect·居民个人·execution | 这是综合所得按年合并计算的法定计算效果，不是other；actor为居民个人，前四项所得范围应入条件并继承四项，综合所得别名保留。 |
| 47 | `individual-income-tax-law-2018-a2-p10-root-17` | corrected/high | effect·非居民个人·execution | 非居民个人取得前四项所得按月或按次分项计算，是计算效果而非other；须继承前四项并保留计算期间。 |
| 48 | `individual-income-tax-law-2018-a2-p10-root-18` | corrected/high | effect·纳税人·execution | 第五至第九项所得分别计算是法定计算效果，不是一般procedure；actor为纳税人，范围条件须落实并继承五项。 |
| 49 | `individual-income-tax-law-2018-a3-p0-root-19` | rejected/high | — | 本条仅为“个人所得税的税率：”清单引导标题，不含独立税率、义务或法律效果；实际规范由第三条第（一）至（三）项承载，故拒绝该标题实例，且后续项不应继承被拒标题。 |
| 50 | `individual-income-tax-law-2018-a3-p1-一-20` | corrected/high | effect·居民个人·general | 税率适用是法律效果，不是程序；actor应为居民个人，去项号，条件不复述整句，正文引用附表不构成table元数据。 |
| 51 | `individual-income-tax-law-2018-a3-p2-二-21` | corrected/high | effect·纳税人·general | 经营所得税率适用是法律效果；actor取纳税人，去项号，税率区间与附表引用完整保留。 |
| 52 | `individual-income-tax-law-2018-a3-p3-三-22` | corrected/high | effect·纳税人·general | 比例税率是法律效果；原conditions错误指向第（二）项经营所得税率，应清空，五类所得与20%税率完整保留。 |
| 53 | `individual-income-tax-law-2018-a4-p0-root-23` | corrected/high | effect·个人·general | 免税是法律效果，不是other；actor为取得免税所得的个人，条件应落实为第十项所列所得而非“下列”。 |
| 54 | `individual-income-tax-law-2018-a4-p1-一-24` | corrected/high | effect·个人·general | 本项是第四条免税效果的具体所得范围，不是颁发主体/国家承担的other或procedure；actor为个人，去项号，范围入条件并继承免税主干。 |
| 55 | `individual-income-tax-law-2018-a4-p2-二-25` | corrected/high | effect·个人·general | 本项是第四条免税效果的具体所得范围，不是颁发主体/国家承担的other或procedure；actor为个人，去项号，范围入条件并继承免税主干。 |
| 56 | `individual-income-tax-law-2018-a4-p3-三-26` | corrected/high | effect·个人·general | 本项是第四条免税效果的具体所得范围，不是颁发主体/国家承担的other或procedure；actor为个人，去项号，范围入条件并继承免税主干。 |
| 57 | `individual-income-tax-law-2018-a4-p4-四-27` | corrected/high | effect·个人·general | 本项是第四条免税效果的具体所得范围，不是颁发主体/国家承担的other或procedure；actor为个人，去项号，范围入条件并继承免税主干。 |
| 58 | `individual-income-tax-law-2018-a4-p5-五-28` | corrected/high | effect·个人·general | 本项是第四条免税效果的具体所得范围，不是颁发主体/国家承担的other或procedure；actor为个人，去项号，范围入条件并继承免税主干。 |
| 59 | `individual-income-tax-law-2018-a4-p6-六-29` | corrected/high | effect·个人·general | 本项是第四条免税效果的具体所得范围，不是颁发主体/国家承担的other或procedure；actor为个人，去项号，范围入条件并继承免税主干。 |
| 60 | `individual-income-tax-law-2018-a4-p7-七-30` | corrected/high | effect·个人·general | 本项是第四条免税效果的具体所得范围，不是颁发主体/国家承担的other或procedure；actor为个人，去项号，范围入条件并继承免税主干。 |
| 61 | `individual-income-tax-law-2018-a4-p8-八-31` | corrected/high | effect·个人·general | 本项是第四条免税效果的具体所得范围，actor应为享受免税的个人而非法律/政府/国务院；去项号，范围入条件并继承免税主干。 |
| 62 | `individual-income-tax-law-2018-a4-p9-九-32` | corrected/high | effect·个人·general | 本项是第四条免税效果的具体所得范围，actor应为享受免税的个人而非法律/政府/国务院；去项号，范围入条件并继承免税主干。 |
| 63 | `individual-income-tax-law-2018-a4-p10-十-33` | corrected/high | effect·个人·general | 本项是第四条免税效果的具体所得范围，actor应为享受免税的个人而非法律/政府/国务院；去项号，范围入条件并继承免税主干。 |
| 64 | `individual-income-tax-law-2018-a4-p11-root-34` | corrected/high | procedure·国务院·general | 这是国务院对第十项免税规定的备案程序，actor与动作正确；去“第十项”残片并明确备案对象，继承第十项而非泛化。 |
| 65 | `individual-income-tax-law-2018-a5-p0-root-35` | corrected/medium | permission·个人·general | “可以减征”是纳税人权限，actor不能未标明；本句同时含地方政府规定幅度期限并备案的义务，单行保留主权限并在consequence承载附属程序，工程上应拆分。 |
| 66 | `individual-income-tax-law-2018-a5-p1-一-36` | corrected/high | permission·个人·general | 本项是第五条减征权限的适用情形，不是孤立other；actor为个人，去项号，情形入条件并继承主干。 |
| 67 | `individual-income-tax-law-2018-a5-p2-二-37` | corrected/high | permission·个人·general | 本项是第五条减征权限的适用情形，不是主体为人员的other；actor为个人，去项号，重大损失情形入条件并继承主干。 |
| 68 | `individual-income-tax-law-2018-a5-p3-root-38` | corrected/medium | permission·国务院·general | 国务院可以规定其他减税情形是permission，原conditions错误继承第（二）项；句中同时含报备案义务，单行完整保留，工程上可拆为授权与备案两条。 |
| 69 | `individual-income-tax-law-2018-a6-p0-root-39` | rejected/high | — | 本条仅为“应纳税所得额的计算：”清单标题，不含独立计算公式或义务；实际计算规范由第六条第（一）至（六）项及后续款项承载，故拒绝。 |
| 70 | `individual-income-tax-law-2018-a6-p1-一-40` | corrected/high | effect·居民个人·general | 这是综合所得应纳税所得额的计算效果，不是other；去项号，六万元费用与三类扣除完整保留，纳税年度入time_scope，定义式全文不重复作条件。 |
| 71 | `individual-income-tax-law-2018-a6-p2-二-41` | corrected/high | effect·非居民个人·general | 这是非居民个人工资薪金所得的计算效果；去项号，五千元费用与每月口径完整保留。 |
| 72 | `individual-income-tax-law-2018-a6-p2-二-42` | corrected/high | effect·非居民个人·general | 本句与第（二）项前句并列，主体仍为非居民个人；原conditions错误复制工资薪金句，应清空并继承同项前句，保留每次收入额口径。 |
| 73 | `individual-income-tax-law-2018-a6-p3-三-43` | corrected/high | effect·纳税人·general | 经营所得计算公式是法律计算效果；去项号，成本费用损失扣除与年度口径完整保留。 |
| 74 | `individual-income-tax-law-2018-a6-p4-四-44` | corrected/high | effect·个人·general | 这是财产租赁所得四千元以下档的计算效果；条件应保留所得类型与“不超过四千元”，动作只保留减除八百元。 |
| 75 | `individual-income-tax-law-2018-a6-p4-四-45` | corrected/high | effect·个人·general | “四千元以上”是承接前句的另一档，不是独立孤立规则；actor个人，条件明确四千元以上并继承前档，20%费用及余额效果完整。 |
| 76 | `individual-income-tax-law-2018-a6-p5-五-46` | corrected/high | effect·个人·general | 财产转让所得计算公式是法律效果；去项号，财产原值和合理费用扣除完整，整句不应重复作条件。 |
| 77 | `individual-income-tax-law-2018-a6-p6-六-47` | corrected/high | effect·个人·general | 原conditions错误指向第（五）项财产转让公式，应清空；本项是利息股息红利及偶然所得按每次收入额计算的效果。 |
| 78 | `individual-income-tax-law-2018-a6-p7-root-48` | corrected/high | effect·个人·general | 这是三类所得收入额换算效果，不是other；20%费用扣除完整，定义式计算全文不重复作条件。 |
| 79 | `individual-income-tax-law-2018-a6-p7-root-49` | corrected/high | effect·个人·general | 稿酬收入额减按70%计算是独立计算效果；须继承前句收入额语境，去冗余重复条件。 |
| 80 | `individual-income-tax-law-2018-a6-p8-root-50` | corrected/high | permission·个人·general | 公益捐赠扣除权限正确，但条件须同时保留捐赠用途与30%上限；后句国务院全额扣除规定是特别例外，应并入exceptions而非遗漏。 |
| 81 | `individual-income-tax-law-2018-a6-p8-root-51` | corrected/high | permission·个人·general | 这是30%捐赠扣除上限的特别全额扣除规则，不是主体为国务院的other；actor为个人，条件保留国务院特别规定，并继承一般捐赠扣除权限。 |
| 82 | `individual-income-tax-law-2018-a6-p9-root-52` | corrected/high | definition·居民个人·general | definition模态正确，但actor应为本条第一款第一项的居民个人，stage=general；定义内容不应重复作条件，并应继承被解释的专项扣除所在项。 |
| 83 | `individual-income-tax-law-2018-a6-p9-root-53` | corrected/medium | definition·居民个人·general | 专项附加扣除的范围是定义，定义主体不是国务院；同句另含国务院确定标准步骤并备案的义务，单行在definition中保留定义并以consequence承载附属义务，工程上应拆分。 |
| 84 | `individual-income-tax-law-2018-a7-p0-root-54` | corrected/high | permission·居民个人·execution | 境外税额抵免权限正确，但action不能以“但抵免额”截断；actor应为居民个人，境外所得条件与法定抵免额上限须分别完整保留。 |
| 85 | `individual-income-tax-law-2018-a7-p0-root-55` | rejected/high | — | 与root-54为同一span、同一抵免规范的重复抽取；“但抵免额不得超过……”是root-54的法定限制/例外，不是独立prohibition，应合并入root-54的exceptions，不保留第二例。 |
| 86 | `individual-income-tax-law-2018-a8-p0-root-56` | corrected/high | right·税务机关·general | 纳税调整权主体是税务机关，不能未标明；right模态正确，条件应落实为三项情形而非“有下列情形之一”。 |
| 87 | `individual-income-tax-law-2018-a8-p1-一-57` | corrected/high | right·税务机关·general | 本项是第八条纳税调整权的适用情形，不是个人/企业的独立义务；actor应为税务机关，去项号，完整事由入条件并直接继承权力主干。 |
| 88 | `individual-income-tax-law-2018-a8-p2-二-58` | corrected/high | right·税务机关·general | 本项是第八条纳税调整权的适用情形，不是个人/企业的独立义务；actor应为税务机关，去项号，完整事由入条件并直接继承权力主干。 |
| 89 | `individual-income-tax-law-2018-a8-p3-三-59` | corrected/high | right·税务机关·general | 本项是第八条纳税调整权的适用情形，不是个人/企业的独立义务；actor应为税务机关，去项号，完整事由入条件并直接继承权力主干。 |
| 90 | `individual-income-tax-law-2018-a8-p4-root-60` | corrected/high | duty·税务机关·execution | 补税及加收利息的义务主体是税务机关，不是个人；stage=execution，条件须保留已作纳税调整与需要补税，并继承调整权及三种情形。 |
| 91 | `individual-income-tax-law-2018-a9-p0-root-61` | corrected/high | definition·所得人以及支付所得的单位或者个人·general | 这是纳税人与扣缴义务人的角色定义，不是other；actor应覆盖所得人和支付所得者，定义全文不重复作条件。 |
| 92 | `individual-income-tax-law-2018-a9-p1-root-62` | corrected/high | effect·纳税人·general | 纳税人识别号的法定确定是法律效果，不是other；条件保留有中国公民身份号码，动作明确识别号来源。 |
| 93 | `individual-income-tax-law-2018-a9-p1-root-63` | corrected/high | duty·税务机关·general | “由税务机关赋予”是税务机关的程序职责，actor不能是纳税人；条件保留无中国公民身份号码，并继承纳税人角色定义。 |
| 94 | `individual-income-tax-law-2018-a9-p1-root-64` | corrected/high | duty·纳税人·execution | duty与纳税人主体正确，但conditions不应以“纳税人”主体残留结尾；只保留扣缴税款时点，stage=execution，并继承扣缴义务人定义。 |
| 95 | `individual-income-tax-law-2018-a10-p0-root-65` | corrected/high | duty·纳税人·execution | duty、纳税人和申报动作正确，但“有下列情形之一”应落实为本条七项情形，stage应为execution。 |
| 96 | `individual-income-tax-law-2018-a10-p1-一-66` | corrected/high | duty·纳税人·execution | 本项是第十条纳税申报义务的具体情形，不是孤立other；actor一律为纳税人而非扣缴义务人，去项号，情形入条件并直接继承申报义务主干。 |
| 97 | `individual-income-tax-law-2018-a10-p2-二-67` | corrected/high | duty·纳税人·execution | 本项是第十条纳税申报义务的具体情形，不是孤立other；actor一律为纳税人而非扣缴义务人，去项号，情形入条件并直接继承申报义务主干。 |
| 98 | `individual-income-tax-law-2018-a10-p3-三-68` | corrected/high | duty·纳税人·execution | 本项是第十条纳税申报义务的具体情形，不是孤立other；actor一律为纳税人而非扣缴义务人，去项号，情形入条件并直接继承申报义务主干。 |
| 99 | `individual-income-tax-law-2018-a10-p4-四-69` | corrected/high | duty·纳税人·execution | 本项是第十条纳税申报义务的具体情形，不是孤立other；actor一律为纳税人而非扣缴义务人，去项号，情形入条件并直接继承申报义务主干。 |
| 100 | `individual-income-tax-law-2018-a10-p5-五-70` | corrected/high | duty·纳税人·execution | 本项是第十条纳税申报义务的具体情形，不是孤立other；actor一律为纳税人而非扣缴义务人，去项号，情形入条件并直接继承申报义务主干。 |

## 八、校验与限制

- JSONL 共100行；`norm_id` 与输入100/100一一对应且无重复；97个 corrected 的模板ID唯一。
- 所有 corrected 均含完整 `corrected_template` 与 `corrected_applicability`；3个 rejected 的修正模板、适用性、引文和继承均为 `null`。
- 所有非空 `corrected_inherited_from` 目标均存在于 inventory，无自引用、无循环；条件/例外 scope 均指向真实来源 span。
- 所有 `official_url` 来自对应 normalized 元数据；未猜造 URL。
- 本轮只复核分配的100条，不推断全库错误率；medium 表示建模/来源口径需统一，不表示条文含义存在争议。
