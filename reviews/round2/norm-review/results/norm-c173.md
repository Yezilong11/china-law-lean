# norm-c173 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c173.jsonl` 全部 **100** 个唯一实例，覆盖《中华人民共和国保险法》第111—149条。
- 原文与库存：逐条比对 `data/normalized/external-audit-2c909fdd678bf17901678bf7c4060811.json`、`data/semantic/inventory_v2.json` 对应 template、applicability、span、inherited_from 与 table。100/100 原 quote 均为对应条文连续原文，与 inventory span.quote 一致，故 `corrected_quote` 均为 null；100条均为 `region=main`、`table={}`。
- 专家材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。两项 major 分别针对劳动合同法、立法法，本片无直接重叠；本片仍复现“规制对象冒充主体、动作残片、条件丢失或整句复述、错误继承、但书自指”等同类缺陷，按“主体＋触发条件＋动作/后果＋阶段＋例外”口径重建。
- 隔离碎片：本片文档在 skipped-fragments 报告中为 0 条，无需恢复附件/表格规范；未修改 inventory、黄金集或源码。
- 官方文本来源：国家法律法规数据库 <https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7c4060811>。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 5 |
| corrected | 90 |
| rejected | 5 |
| needs_legal_review | 0 |
| **合计** | **100** |

| confidence | 数量 |
|---|---:|
| high | 97 |
| medium | 3 |
| low | 0 |

修正字段分布（仅统计 corrected 行，同一实例可涉及多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 49 |
| actor_role | 84 |
| action_key | 80 |
| stage | 19 |
| conditions | 83 |
| exceptions | 2 |
| time_scope | 4 |
| inherited_from | 16 |
| consequence | 4 |
| priority | 0 |

## 三、主要缺陷与处理

1. **清单引领句与择一条件拒绝**：344、381 仅为“不得有下列行为”引领句，拒绝独立成例，其主体和业务场景合并至345—357、382—391；424、425 仅为接管权限的两项择一触发情形，拒绝并完整并入423。
2. **禁止模态与主体恢复**：第116条13项、第131条10项均由 other/liability/procedure 等改为 prohibition，主体分别恢复为“保险公司及其工作人员”“保险代理人、保险经纪人及其从业人员”，阶段统一为 general。
3. **责任与效果分字段**：372、375、379 的赔偿/承担责任后果移入 consequence，动作不再吞入条号或整句；373、420、426 改为 effect，分别承载表见代理效力、整顿期间业务继续和接管不改变债权债务。
4. **监管权限与义务区分**：111条第二款、134条、135条第二款、363条的“由……规定/制定”“可以调整”按 right；138条十项措施均为监管机关 permission；136条后句是监管机关禁止申报权限，不是对保险公司的直接 prohibition。
5. **条件、例外与继承**：138条补齐偿付能力不足及具体情况；139条恢复三类违法情形；140—149条恢复限期改正、逾期未改正、接管条件等。420并入421但书例外，421清除自指例外；379回指377而非378；392显式继承第86条第一款及第113条两项规范。
6. **时间范围**：121条补“任职前”；401条补“一定期限内”；428、429条补“接管期限最长二年”，并明确二年是总期限上限。

## 四、拆分、合并与拒绝边界

- **已拒绝并合并**：344→345—357；381→382—391；400→401；424、425→423。不得让保留实例继承被拒实例。
- **同句异模态已拆分**：127条第二款373/374（effect/permission）；129条第二款377/378（duty/prohibition）；120条第二款363/364（right/prohibition）；142条420/421（effect/exception permission）；146条428/429（permission/prohibition）。
- **工程上仍应进一步拆分**：139条415含“责令限期改正”与“可以责令调整负责人”，应新增一条 duty 和一条 permission；143条422含报告、批准、公告多主体程序；149条432含撤销、公告、清算复合动作。为保持本文件100行一一覆盖，本行以完整复合 procedure 保存，未丢内容。
- **准用条款**：132条使用 other（现有 modality 枚举无 applicability），并通过 corrected_inherited_from 指向第86条第一款及第113条 duty/prohibition。

## 五、需工程修复清单

1. 以 JSONL 的 `corrected_template.id` 重建模板，不得复用含旧主体、旧动作或旧条件的模板键。
2. 对第116、131条清单项应用修正后的 prohibition、主体、general 阶段及条首业务场景；删除项号。
3. 对第138条清单项应用 permission、监管机关主体及404继承；不得把保险公司、人员或机构泛称当作监管主体。
4. 应用420的例外和421的 exception 优先级；清除421自指 exceptions。
5. 对379、392、405—414、417、421、429应用显式继承；不得继承被拒的344、381、400、424、425。
6. 将372、375、379的后果写入 consequence；将121、401、428、429的期间写入 time_scope。

## 六、需仲裁清单

- `needs_legal_review=0`：100条均可依仓内现行条文确定规范含义。
- medium 仅用于条文未具名的义务主体补足：380条佣金支付人补为保险人；395、397条报批/备案主体依第114条上下文补为保险公司。若 schema 要求严格字面主体，可统一改为“未标明”，但不得回退为保险经纪人等错误主体。
- 415、422、432的复合程序拆分属于工程粒度建议，不构成实体法疑义。

## 七、逐条覆盖索引

| # | norm_id | 条 | verdict | confidence | 修正后模态/主体/动作或拒绝理由 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf7c4060811-a111-p0-root-333` | 111 | corrected | high | duty / 保险公司从事保险销售的人员 / 品行良好，具有保险销售所需的专业能力 |
| 2 | `external-audit-2c909fdd678bf17901678bf7c4060811-a111-p0-root-334` | 111 | corrected | high | right / 国务院保险监督管理机构 / 规定保险销售人员的行为规范和管理办法 |
| 3 | `external-audit-2c909fdd678bf17901678bf7c4060811-a112-p0-root-335` | 112 | confirmed_correct | high | 维持原实例；字段与原文一致 |
| 4 | `external-audit-2c909fdd678bf17901678bf7c4060811-a112-p0-root-336` | 112 | corrected | high | prohibition / 保险公司 / 唆使、诱导保险代理人进行违背诚信义务的活动 |
| 5 | `external-audit-2c909fdd678bf17901678bf7c4060811-a113-p0-root-337` | 113 | corrected | high | duty / 保险公司及其分支机构 / 依法使用经营保险业务许可证 |
| 6 | `external-audit-2c909fdd678bf17901678bf7c4060811-a113-p0-root-338` | 113 | corrected | high | prohibition / 保险公司及其分支机构 / 转让、出租、出借经营保险业务许可证 |
| 7 | `external-audit-2c909fdd678bf17901678bf7c4060811-a114-p0-root-339` | 114 | confirmed_correct | high | 维持原实例；字段与原文一致 |
| 8 | `external-audit-2c909fdd678bf17901678bf7c4060811-a114-p0-root-340` | 114 | corrected | high | prohibition / 保险公司 / 损害投保人、被保险人和受益人的合法权益 |
| 9 | `external-audit-2c909fdd678bf17901678bf7c4060811-a114-p1-root-341` | 114 | confirmed_correct | high | 维持原实例；字段与原文一致 |
| 10 | `external-audit-2c909fdd678bf17901678bf7c4060811-a115-p0-root-342` | 115 | confirmed_correct | high | 维持原实例；字段与原文一致 |
| 11 | `external-audit-2c909fdd678bf17901678bf7c4060811-a115-p0-root-343` | 115 | confirmed_correct | high | 维持原实例；字段与原文一致 |
| 12 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p0-root-344` | 116 | rejected | high | 拒绝：本句仅为“不得有下列行为”的清单引领句，没有独立禁止内容；拒绝独立成例，将“保险公司及其工作人员”“在保险业务活动中”合并到345—357。 |
| 13 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p1-一-345` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 欺骗投保人、被保险人或者受益人 |
| 14 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p2-二-346` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 对投保人隐瞒与保险合同有关的重要情况 |
| 15 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p3-三-347` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 阻碍投保人履行本法规定的如实告知义务，或者诱导其不履行本法规定的如实告知义务 |
| 16 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p4-四-348` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 给予或者承诺给予投保人、被保险人、受益人保险合同约定以外的保险费回扣或者其他利益 |
| 17 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p5-五-349` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 拒不依法履行保险合同约定的赔偿或者给付保险金义务 |
| 18 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p6-六-350` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 故意编造未曾发生的保险事故、虚构保险合同或者故意夸大已经发生的保险事故的损失程度进行虚假理赔，骗取保险金或者牟取其他不正当利益 |
| 19 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p7-七-351` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 挪用、截留、侵占保险费 |
| 20 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p8-八-352` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 委托未取得合法资格的机构从事保险销售活动 |
| 21 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p9-九-353` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 利用开展保险业务为其他机构或者个人牟取不正当利益 |
| 22 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p10-十-354` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 利用保险代理人、保险经纪人或者保险评估机构，从事以虚构保险中介业务或者编造退保等方式套取费用等违法活动 |
| 23 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p11-十一-355` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 以捏造、散布虚假事实等方式损害竞争对手的商业信誉，或者以其他不正当竞争行为扰乱保险市场秩序 |
| 24 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p12-十二-356` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 泄露在业务活动中知悉的投保人、被保险人的商业秘密 |
| 25 | `external-audit-2c909fdd678bf17901678bf7c4060811-a116-p13-十三-357` | 116 | corrected | high | prohibition / 保险公司及其工作人员 / 违反法律、行政法规和国务院保险监督管理机构规定的其他行为 |
| 26 | `external-audit-2c909fdd678bf17901678bf7c4060811-a117-p0-root-358` | 117 | corrected | high | definition / 保险代理人 / 保险代理人是根据保险人的委托，向保险人收取佣金，并在保险人授权的范围内代为办理保险业务的机构或者个人 |
| 27 | `external-audit-2c909fdd678bf17901678bf7c4060811-a117-p1-root-359` | 117 | corrected | high | definition / 保险代理机构 / 保险代理机构包括专门从事保险代理业务的保险专业代理机构和兼营保险代理业务的保险兼业代理机构 |
| 28 | `external-audit-2c909fdd678bf17901678bf7c4060811-a118-p0-root-360` | 118 | corrected | high | definition / 保险经纪人 / 保险经纪人是基于投保人的利益，为投保人与保险人订立保险合同提供中介服务，并依法收取佣金的机构 |
| 29 | `external-audit-2c909fdd678bf17901678bf7c4060811-a119-p0-root-361` | 119 | corrected | high | duty / 保险代理机构、保险经纪人 / 具备国务院保险监督管理机构规定的条件，并取得保险监督管理机构颁发的经营保险代理业务许可证、保险经纪业务许可证 |
| 30 | `external-audit-2c909fdd678bf17901678bf7c4060811-a120-p0-root-362` | 120 | corrected | high | other / 以公司形式设立的保险专业代理机构、保险经纪人 / 适用《中华人民共和国公司法》关于注册资本最低限额的规定 |
| 31 | `external-audit-2c909fdd678bf17901678bf7c4060811-a120-p1-root-363` | 120 | corrected | high | right / 国务院保险监督管理机构 / 根据保险专业代理机构、保险经纪人的业务范围和经营规模，调整其注册资本最低限额 |
| 32 | `external-audit-2c909fdd678bf17901678bf7c4060811-a120-p1-root-364` | 120 | corrected | high | prohibition / 国务院保险监督管理机构 / 将调整后的注册资本最低限额降至《中华人民共和国公司法》规定的限额以下 |
| 33 | `external-audit-2c909fdd678bf17901678bf7c4060811-a120-p2-root-365` | 120 | corrected | high | duty / 保险专业代理机构、保险经纪人 / 将注册资本或者出资额实缴为货币资本 |
| 34 | `external-audit-2c909fdd678bf17901678bf7c4060811-a121-p0-root-366` | 121 | corrected | high | duty / 保险专业代理机构、保险经纪人的高级管理人员 / 品行良好，熟悉保险法律、行政法规，具有履行职责所需的经营管理能力，并在任职前取得保险监督管理机构核准的任职资格 |
| 35 | `external-audit-2c909fdd678bf17901678bf7c4060811-a122-p0-root-367` | 122 | corrected | high | duty / 个人保险代理人、保险代理机构的代理从业人员、保险经纪人的经纪从业人员 / 品行良好，具有从事保险代理业务或者保险经纪业务所需的专业能力 |
| 36 | `external-audit-2c909fdd678bf17901678bf7c4060811-a123-p0-root-368` | 123 | corrected | high | duty / 保险代理机构、保险经纪人 / 有自己的经营场所，并设立专门账簿记载保险代理业务、经纪业务的收支情况 |
| 37 | `external-audit-2c909fdd678bf17901678bf7c4060811-a124-p0-root-369` | 124 | corrected | high | duty / 保险代理机构、保险经纪人 / 按照国务院保险监督管理机构的规定缴存保证金或者投保职业责任保险 |
| 38 | `external-audit-2c909fdd678bf17901678bf7c4060811-a125-p0-root-370` | 125 | corrected | high | prohibition / 个人保险代理人 / 同时接受两个以上保险人的委托 |
| 39 | `external-audit-2c909fdd678bf17901678bf7c4060811-a126-p0-root-371` | 126 | corrected | high | duty / 保险人 / 与保险代理人签订委托代理协议，并依法约定双方的权利和义务 |
| 40 | `external-audit-2c909fdd678bf17901678bf7c4060811-a127-p0-root-372` | 127 | corrected | high | liability / 保险人 / 对保险代理人根据其授权代为办理保险业务的行为承担责任 |
| 41 | `external-audit-2c909fdd678bf17901678bf7c4060811-a127-p1-root-373` | 127 | corrected | high | effect / 保险代理人 / 代理行为有效 |
| 42 | `external-audit-2c909fdd678bf17901678bf7c4060811-a127-p1-root-374` | 127 | corrected | high | permission / 保险人 / 依法追究越权的保险代理人的责任 |
| 43 | `external-audit-2c909fdd678bf17901678bf7c4060811-a128-p0-root-375` | 128 | corrected | high | liability / 保险经纪人 / 因过错给投保人、被保险人造成损失而依法承担赔偿责任 |
| 44 | `external-audit-2c909fdd678bf17901678bf7c4060811-a129-p0-root-376` | 129 | corrected | high | permission / 保险活动当事人 / 委托保险公估机构等依法设立的独立评估机构或者具有相关专业知识的人员，对保险事故进行评估和鉴定 |
| 45 | `external-audit-2c909fdd678bf17901678bf7c4060811-a129-p1-root-377` | 129 | corrected | high | duty / 接受委托对保险事故进行评估和鉴定的机构和人员 / 依法、独立、客观、公正地进行评估和鉴定 |
| 46 | `external-audit-2c909fdd678bf17901678bf7c4060811-a129-p1-root-378` | 129 | corrected | high | prohibition / 任何单位和个人 / 干涉接受委托的机构和人员对保险事故进行评估和鉴定 |
| 47 | `external-audit-2c909fdd678bf17901678bf7c4060811-a129-p2-root-379` | 129 | corrected | high | liability / 接受委托对保险事故进行评估和鉴定的机构和人员 / 因故意或者过失给保险人或者被保险人造成损失而依法承担赔偿责任 |
| 48 | `external-audit-2c909fdd678bf17901678bf7c4060811-a130-p0-root-380` | 130 | corrected | medium | prohibition / 保险人 / 向保险代理人、保险经纪人以外的人支付保险佣金 |
| 49 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p0-root-381` | 131 | rejected | high | 拒绝：本句仅为“不得有下列行为”的清单引领句，无独立禁止内容；拒绝独立成例，将“保险代理人、保险经纪人及其从业人员”“在办理保险业务活动中”合并到382—391。 |
| 50 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p1-一-382` | 131 | corrected | high | prohibition / 保险代理人、保险经纪人及其从业人员 / 欺骗保险人、投保人、被保险人或者受益人 |
| 51 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p2-二-383` | 131 | corrected | high | prohibition / 保险代理人、保险经纪人及其从业人员 / 隐瞒与保险合同有关的重要情况 |
| 52 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p3-三-384` | 131 | corrected | high | prohibition / 保险代理人、保险经纪人及其从业人员 / 阻碍投保人履行本法规定的如实告知义务，或者诱导其不履行本法规定的如实告知义务 |
| 53 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p4-四-385` | 131 | corrected | high | prohibition / 保险代理人、保险经纪人及其从业人员 / 给予或者承诺给予投保人、被保险人或者受益人保险合同约定以外的利益 |
| 54 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p5-五-386` | 131 | corrected | high | prohibition / 保险代理人、保险经纪人及其从业人员 / 利用行政权力、职务或者职业便利以及其他不正当手段强迫、引诱或者限制投保人订立保险合同 |
| 55 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p6-六-387` | 131 | corrected | high | prohibition / 保险代理人、保险经纪人及其从业人员 / 伪造、擅自变更保险合同，或者为保险合同当事人提供虚假证明材料 |
| 56 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p7-七-388` | 131 | corrected | high | prohibition / 保险代理人、保险经纪人及其从业人员 / 挪用、截留、侵占保险费或者保险金 |
| 57 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p8-八-389` | 131 | corrected | high | prohibition / 保险代理人、保险经纪人及其从业人员 / 利用业务便利为其他机构或者个人牟取不正当利益 |
| 58 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p9-九-390` | 131 | corrected | high | prohibition / 保险代理人、保险经纪人及其从业人员 / 串通投保人、被保险人或者受益人，骗取保险金 |
| 59 | `external-audit-2c909fdd678bf17901678bf7c4060811-a131-p10-十-391` | 131 | corrected | high | prohibition / 保险代理人、保险经纪人及其从业人员 / 泄露在业务活动中知悉的保险人、投保人、被保险人的商业秘密 |
| 60 | `external-audit-2c909fdd678bf17901678bf7c4060811-a132-p0-root-392` | 132 | corrected | high | other / 保险代理机构、保险经纪人 / 适用本法第八十六条第一款、第一百一十三条的规定 |
| 61 | `external-audit-2c909fdd678bf17901678bf7c4060811-a133-p0-root-393` | 133 | corrected | high | duty / 保险监督管理机构 / 依照本法和国务院规定的职责，遵循依法、公开、公正的原则，对保险业实施监督管理，维护保险市场秩序，保护投保人、被保险人和受益人的合法权益 |
| 62 | `external-audit-2c909fdd678bf17901678bf7c4060811-a134-p0-root-394` | 134 | corrected | high | right / 国务院保险监督管理机构 / 依照法律、行政法规制定并发布有关保险业监督管理的规章 |
| 63 | `external-audit-2c909fdd678bf17901678bf7c4060811-a135-p0-root-395` | 135 | corrected | medium | duty / 保险公司 / 将保险条款和保险费率报国务院保险监督管理机构批准 |
| 64 | `external-audit-2c909fdd678bf17901678bf7c4060811-a135-p0-root-396` | 135 | corrected | high | duty / 国务院保险监督管理机构 / 审批保险条款和保险费率时，遵循保护社会公众利益和防止不正当竞争的原则 |
| 65 | `external-audit-2c909fdd678bf17901678bf7c4060811-a135-p0-root-397` | 135 | corrected | medium | duty / 保险公司 / 将保险条款和保险费率报保险监督管理机构备案 |
| 66 | `external-audit-2c909fdd678bf17901678bf7c4060811-a135-p1-root-398` | 135 | corrected | high | right / 国务院保险监督管理机构 / 依照前款规定制定保险条款和保险费率审批、备案的具体办法 |
| 67 | `external-audit-2c909fdd678bf17901678bf7c4060811-a136-p0-root-399` | 136 | corrected | high | procedure / 保险监督管理机构 / 责令保险公司停止使用违法的保险条款和保险费率，并限期修改 |
| 68 | `external-audit-2c909fdd678bf17901678bf7c4060811-a136-p0-root-400` | 136 | rejected | high | 拒绝：“在一定期限内”只是后句权限的时间状语，不能独立成规范；拒绝该残片，由401承载“可以禁止申报”的完整权限。 |
| 69 | `external-audit-2c909fdd678bf17901678bf7c4060811-a136-p0-root-401` | 136 | corrected | high | permission / 保险监督管理机构 / 在一定期限内禁止保险公司申报新的保险条款和保险费率 |
| 70 | `external-audit-2c909fdd678bf17901678bf7c4060811-a137-p0-root-402` | 137 | corrected | high | duty / 国务院保险监督管理机构 / 建立健全保险公司偿付能力监管体系，并对保险公司的偿付能力实施监控 |
| 71 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p0-root-403` | 138 | corrected | high | duty / 国务院保险监督管理机构 / 将偿付能力不足的保险公司列为重点监管对象 |
| 72 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p0-root-404` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 根据具体情况采取本法第一百三十八条规定的监管措施 |
| 73 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p1-一-405` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 责令增加资本金、办理再保险 |
| 74 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p2-二-406` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 限制业务范围 |
| 75 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p3-三-407` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 限制向股东分红 |
| 76 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p4-四-408` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 限制固定资产购置或者经营费用规模 |
| 77 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p5-五-409` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 限制资金运用的形式、比例 |
| 78 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p6-六-410` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 限制增设分支机构 |
| 79 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p7-七-411` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 责令拍卖不良资产、转让保险业务 |
| 80 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p8-八-412` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 限制董事、监事、高级管理人员的薪酬水平 |
| 81 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p9-九-413` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 限制商业性广告 |
| 82 | `external-audit-2c909fdd678bf17901678bf7c4060811-a138-p10-十-414` | 138 | corrected | high | permission / 国务院保险监督管理机构 / 责令停止接受新业务 |
| 83 | `external-audit-2c909fdd678bf17901678bf7c4060811-a139-p0-root-415` | 139 | corrected | high | procedure / 保险监督管理机构 / 责令保险公司限期改正，并可以责令调整负责人及有关管理人员 |
| 84 | `external-audit-2c909fdd678bf17901678bf7c4060811-a140-p0-root-416` | 140 | corrected | high | permission / 国务院保险监督管理机构 / 决定选派保险专业人员和指定该保险公司的有关人员组成整顿组，对公司进行整顿 |
| 85 | `external-audit-2c909fdd678bf17901678bf7c4060811-a140-p1-root-417` | 140 | corrected | high | duty / 国务院保险监督管理机构 / 在整顿决定中载明被整顿公司的名称、整顿理由、整顿组成员和整顿期限，并予以公告 |
| 86 | `external-audit-2c909fdd678bf17901678bf7c4060811-a141-p0-root-418` | 141 | corrected | high | right / 整顿组 / 监督被整顿保险公司的日常业务 |
| 87 | `external-audit-2c909fdd678bf17901678bf7c4060811-a141-p0-root-419` | 141 | corrected | high | duty / 被整顿公司的负责人及有关管理人员 / 在整顿组的监督下行使职权 |
| 88 | `external-audit-2c909fdd678bf17901678bf7c4060811-a142-p0-root-420` | 142 | corrected | high | effect / 被整顿保险公司 / 在整顿过程中继续原有业务 |
| 89 | `external-audit-2c909fdd678bf17901678bf7c4060811-a142-p0-root-421` | 142 | corrected | high | permission / 国务院保险监督管理机构 / 责令被整顿公司停止部分原有业务、停止接受新业务，调整资金运用 |
| 90 | `external-audit-2c909fdd678bf17901678bf7c4060811-a143-p0-root-422` | 143 | corrected | high | procedure / 整顿组、国务院保险监督管理机构 / 由整顿组提出报告，经国务院保险监督管理机构批准，结束整顿，并由国务院保险监督管理机构予以公告 |
| 91 | `external-audit-2c909fdd678bf17901678bf7c4060811-a144-p0-root-423` | 144 | corrected | high | permission / 国务院保险监督管理机构 / 对保险公司实行接管 |
| 92 | `external-audit-2c909fdd678bf17901678bf7c4060811-a144-p1-一-424` | 144 | rejected | high | 拒绝：第（一）项仅是接管权限的择一触发情形，没有独立动作或法律后果；拒绝独立成例并并入423的条件。 |
| 93 | `external-audit-2c909fdd678bf17901678bf7c4060811-a144-p2-二-425` | 144 | rejected | high | 拒绝：第（二）项仅是接管权限的另一择一触发情形，没有独立动作或法律后果；拒绝独立成例并并入423的条件。 |
| 94 | `external-audit-2c909fdd678bf17901678bf7c4060811-a144-p3-root-426` | 144 | corrected | high | effect / 被接管的保险公司 / 债权债务关系不因接管而变化 |
| 95 | `external-audit-2c909fdd678bf17901678bf7c4060811-a145-p0-root-427` | 145 | corrected | high | procedure / 国务院保险监督管理机构 / 决定接管组的组成和接管的实施办法，并予以公告 |
| 96 | `external-audit-2c909fdd678bf17901678bf7c4060811-a146-p0-root-428` | 146 | corrected | high | permission / 国务院保险监督管理机构 / 决定延长接管期限 |
| 97 | `external-audit-2c909fdd678bf17901678bf7c4060811-a146-p0-root-429` | 146 | corrected | high | prohibition / 国务院保险监督管理机构 / 使接管期限超过二年 |
| 98 | `external-audit-2c909fdd678bf17901678bf7c4060811-a147-p0-root-430` | 147 | corrected | high | procedure / 国务院保险监督管理机构 / 决定终止接管，并予以公告 |
| 99 | `external-audit-2c909fdd678bf17901678bf7c4060811-a148-p0-root-431` | 148 | corrected | high | permission / 国务院保险监督管理机构 / 依法向人民法院申请对被整顿、被接管的保险公司进行重整或者破产清算 |
| 100 | `external-audit-2c909fdd678bf17901678bf7c4060811-a149-p0-root-432` | 149 | corrected | high | procedure / 国务院保险监督管理机构 / 依法撤销保险公司并公告，及时组织清算组进行清算 |

## 八、校验与限制

- 输出 JSONL 共100行，norm_id 与输入100个唯一实例一一对应；confirmed_correct 与 rejected 行的 corrected_template、corrected_applicability、corrected_quote 均为 null。
- 所有 corrected 行均含完整 template 与 applicability；quote 无需改写，table 无需重建。
- 仅复核仓内 normalized 文本与 inventory 语义，不把后续修正案内容倒灌入本版本；未修改 inventory、黄金集、源码或其他切片。
