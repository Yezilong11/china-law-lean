# norm-c170 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c170.jsonl](<reviews/round2/norm-review/slices-compact/norm-c170.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国保险法》（`external-audit-2c909fdd678bf17901678bf7c4060811`，2015-04-24 公布并施行，仓内标记现行有效）第十五条至第四十一条。
- 原文依据：[external-audit-2c909fdd678bf17901678bf7c4060811.json](<data/normalized/external-audit-2c909fdd678bf17901678bf7c4060811.json>)；规范身份、span、template 与 applicability 依据 [inventory_v2.json](<data/semantic/inventory_v2.json>)。100/100 个 `norm_id` 唯一对应，100/100 原 `quote` 均为对应条文逐字连续子串，且与 inventory span 完全一致。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖保险法；本片仍出现其揭示的“对象/主体错位、动作残片、条件污染、情态误判、错误继承”同型缺陷。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中该文档 `skipped_fragments=0`，不涉及附件、税率表或事故等级表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7c4060811>)。本轮只写本报告与同名 JSONL，未修改 inventory、黄金集、源码或 Lean 文件。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；定义不重复入条件，法律效果不冒充程序动作，纯但书并入 exceptions，列举分项继承实际主干，拒绝同 span 的虚假模态/重复残片。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 8 | 8% |
| corrected | 91 | 91% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 97**，**medium 3**，**low 0**。

修正字段分布如下（仅统计 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 35 | 法律效果、责任、权利、定义与 other/procedure 泛化混用 |
| actor_role | 38 | 对象、受益人、被保险人、复合主体或未标明替代真实主体 |
| action_key | 61 | 条号/序号残留、条件复述、连接词残片、对象缺失 |
| stage | 36 | 订立前、理赔服务、执行、争议审查阶段混用 |
| conditions | 86 | 主体残留、整句重复、前段错误继承、真实触发条件缺失 |
| exceptions | 8 | 但书未入例外、整句重复为例外、主规则误标 exception |
| time_scope | 27 | 及时、订立时、合同解除前、约定期限等未提取 |
| inherited_from | 40 | 应继承主干/前款未继承，或错误继承他款条件 |
| consequence | 24 | 复合法律效果未分离，或列表项误填 consequence |
| priority | 6 | 含但书的主规则与例外规则本身混淆 |

## 三、主要缺陷与修正

### 3.1 模态与主体

- 第16条解除权消灭、第17条条款不生效、第19条格式条款无效、第26条诉讼时效、第31条保险利益拟制/合同无效、第36条效力中止等，原 `other/procedure` 已改为 `effect` 或相应责任模态。
- 第16条第4款、第27条第2款的责任主体均为保险人，原实例误为投保人；第21条第二款主体正确但动作/模态错误。第29条三款分别补为再保险接受人、原保险被保险人或者受益人、再保险分出人。
- 第18条十项合同内容原 `other/liability` 改为 duty，主体统一为投保人和保险人；第18条第八项“保险金赔偿或者给付办法”是记载事项，不是责任。
- 第23条第三款两项禁止主体均为“任何单位和个人”，不是“个人”或“保险人”；第30条解释主体补全为合同争议双方、人民法院或者仲裁机构。

### 3.2 动作、条件、例外与期间

- 清除动作中的条号、序号、尾部“也/但/保险人”等残片；第25条先予支付、第33条承保、第34条无效等动作补足对象或效果。
- 删除定义全文、主体残留和“下列”式整句重复；第16条解除权、第23条支付、第27条欺诈责任等条件改为可分别验证的触发要件。
- 第15条“本法另有规定/保险合同另有约定”、第21条“通过其他途径知道”、第23条“合同另有约定”、第27条“第四十三条除外”、第36条“合同另有约定”均进入完整 exceptions；主规则 priority 不再误标 exception。
- 补提取“及时”“订立保险合同时”“合同解除前”“达成协议后十日内”“合同约定期限”“前款规定期限”等 time_scope；固定期间均保持原文。

### 3.3 阶段与继承

- 订立合同前的告知、格式条款提示说明、合同内容记载归 `pre_decision`；通知、证明资料、核定、结果通知归 `service`；支付、退还、赔偿、中止/恢复归 `execution`；诉讼时效与合同条款解释归 `review`。
- 第16条除斥期间继承解除权，第17条无效效果继承提示说明义务，第18/19条分项继承主干，第23/27/32/33/34/36/37/40条补齐实际前款关系。
- 第18条第十项不再污染root-60；第23条第三款不再继承“未及时履行”条件；第29条第三款不再继承root-95主体条件。

## 四、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 保留拆分 | a15 root-33/34 | 投保人解除许可与保险人解除禁止分例 |
| 保留拆分 | a17 root-45/46/47/48 | 附格式条款、说明合同、提示说明、无效效果分例 |
| 保留拆分 | a18 root-49 与十分项 | 合同内容主干与十项记载义务分例，分项继承主干 |
| 保留拆分 | a19 root-64/65/66 | 无效主干与两类无效条款分例 |
| 保留拆分 | a23 root-73—80 | 核定、复杂核定、通知、支付、约定支付、赔偿、两项禁止分例 |
| 保留拆分 | a33 root-110—113 | 两项禁止、父母例外许可、死亡给付限额分例 |
| 保留拆分 | a36 root-118—120 | 欠费复合效果、给付义务、扣减许可分例 |
| 保留拆分 | a37 root-121—123 | 效力恢复、二年解除权、现金价值退还分例 |
| 复合保留 | a16 root-40/41；a27 root-87/88；a36 root-118 | 不赔/不退费、解除/免责、中止/减额分别以 action+consequence 承载，未额外造重复实例 |
| 拒绝重复/虚假许可 | a25-p0-root-83 | “可以确定的数额”不是 permission，与root-82同span重复 |

## 五、与两份历史缺陷报告的交叉核对

### 5.1 major-defects

[major-defects.md](<reviews/legal-experts/major-defects.md>) 的两项 major 分别针对劳动合同法通用赔偿责任和立法法第111条备案审查，本片没有直接重叠；但失败模式同型：

- **对象/主体错位**：第18条把保险金额、保险金赔偿办法当投保人责任，第29条把受益人当再保险分出人，第39条把受益人当指定权主体，与立法法第111条“地方性法规/政府”错作审查主体同源。
- **动作残片与条件污染**：第15条“解除合同保险人”、第17条“附格式条款保险人”、第21条“及时知道保险事故发生的除外”、第23条“赔偿·保险人收到……”等，与“根据/并”残片同型。
- **情态与阶段误判**：第25条“可以确定”误作 permission，第26条时效误作保险人 duty，第36条法律效果误作 procedure，与“‘需要’误判为 duty”同源。
- **责任身份过粗**：第16、21、23、27条已补全责任主体、触发行为、损害/期间与阶段，未继续只以“赔偿”或泛化 other 作为规则身份。

### 5.2 skipped-fragments

[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) 统计的 1,009 个碎片不包含 `external-audit-2c909fdd678bf17901678bf7c4060811`；inventory 中该文档 `skipped_fragments=0`。本片 100 条全部 `region=main`、`table={}`，不涉及附件三、税率表、事故等级表或定义碎片恢复分支。

## 六、置信度与限制

- high 97 条：文本、主体、动作、期间和阶段可由条文直接确定。
- medium 3 条：第16条第3款root-39、第5款root-43的分号条件作用域；第34条root-115省略主语按投保人建模。已在JSONL evidence中标注。
- 本片没有 `needs_legal_review`；medium 是建模/文义作用域提示，不是无法处理的实体法障碍。
- 本轮只复核分配的100个实例；第四十一条后续“保险人批注/批单”和“投保人变更须经被保险人同意”不在本片，不对其遗漏作额外裁决。未修改 inventory、黄金集或源码。

## 七、逐条覆盖索引

> 完整修正模板、applicability、继承、证据和官方 URL 见 [norm-c170.jsonl](<reviews/round2/norm-review/results/norm-c170.jsonl>)。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 修正后动作/处理 |
|---:|---|---:|---|---|---|
| 1 | `a15-p0-root-33` | 15 | corrected | high | 解除合同 |
| 2 | `a15-p0-root-34` | 15 | corrected | high | 解除合同 |
| 3 | `a16-p0-root-35` | 16 | corrected | high | 如实告知 |
| 4 | `a16-p1-root-36` | 16 | corrected | high | 解除合同 |
| 5 | `a16-p2-root-37` | 16 | corrected | high | 合同解除权消灭 |
| 6 | `a16-p2-root-38` | 16 | corrected | high | 解除合同 |
| 7 | `a16-p2-root-39` | 16 | corrected | medium | 承担赔偿或者给付保险金的责任 |
| 8 | `a16-p3-root-40` | 16 | corrected | high | 不承担赔偿或者给付保险金的责任，并不退还保险费 |
| 9 | `a16-p4-root-41` | 16 | corrected | high | 退还保险费 |
| 10 | `a16-p5-root-42` | 16 | corrected | high | 解除合同 |
| 11 | `a16-p5-root-43` | 16 | corrected | medium | 承担赔偿或者给付保险金的责任 |
| 12 | `a16-p6-root-44` | 16 | corrected | high | 保险事故是指保险合同约定的保险责任范围内的事故 |
| 13 | `a17-p0-root-45` | 17 | corrected | high | 在向投保人提供的投保单上附格式条款 |
| 14 | `a17-p0-root-46` | 17 | corrected | high | 向投保人说明合同的内容 |
| 15 | `a17-p1-root-47` | 17 | corrected | high | 作出足以引起投保人注意的提示并明确说明免除保险人责任的条款 |
| 16 | `a17-p1-root-48` | 17 | corrected | high | 免除保险人责任的条款不产生效力 |
| 17 | `a18-p0-root-49` | 18 | corrected | high | 保险合同包括下列事项 |
| 18 | `a18-p1-一-50` | 18 | corrected | high | 载明保险人的名称和住所 |
| 19 | `a18-p2-二-51` | 18 | corrected | high | 载明投保人、被保险人的姓名或者名称、住所，以及人身保险受益人的姓名或者名称、住所 |
| 20 | `a18-p3-三-52` | 18 | corrected | high | 载明保险标的 |
| 21 | `a18-p4-四-53` | 18 | corrected | high | 载明保险责任和责任免除 |
| 22 | `a18-p5-五-54` | 18 | corrected | high | 载明保险期间和保险责任开始时间 |
| 23 | `a18-p6-六-55` | 18 | corrected | high | 载明保险金额 |
| 24 | `a18-p7-七-56` | 18 | corrected | high | 载明保险费以及支付办法 |
| 25 | `a18-p8-八-57` | 18 | corrected | high | 载明保险金赔偿或者给付办法 |
| 26 | `a18-p9-九-58` | 18 | corrected | high | 载明违约责任和争议处理 |
| 27 | `a18-p10-十-59` | 18 | corrected | high | 载明订立合同的年、月、日 |
| 28 | `a18-p11-root-60` | 18 | corrected | high | 约定与保险有关的其他事项 |
| 29 | `a18-p12-root-61` | 18 | corrected | high | 受益人是指人身保险合同中由被保险人或者投保人指定的享有保险金请求权的人 |
| 30 | `a18-p12-root-62` | 18 | corrected | high | 为受益人 |
| 31 | `a18-p13-root-63` | 18 | corrected | high | 保险金额是指保险人承担赔偿或者给付保险金责任的最高限额 |
| 32 | `a19-p0-root-64` | 19 | corrected | high | 下列格式条款无效 |
| 33 | `a19-p1-一-65` | 19 | corrected | high | 免除保险人依法应承担的义务或者加重投保人、被保险人责任的条款无效 |
| 34 | `a19-p2-二-66` | 19 | corrected | high | 排除投保人、被保险人或者受益人依法享有权利的条款无效 |
| 35 | `a20-p0-root-67` | 20 | confirmed_correct | high | 确认原实例正确 |
| 36 | `a20-p1-root-68` | 20 | corrected | high | 批注或者附贴批单，或者订立变更的书面协议 |
| 37 | `a21-p0-root-69` | 21 | corrected | high | 及时通知保险人 |
| 38 | `a21-p0-root-70` | 21 | corrected | high | 对无法确定的部分不承担赔偿或者给付保险金的责任 |
| 39 | `a22-p0-root-71` | 22 | corrected | high | 向保险人提供其所能提供的与确认保险事故的性质、原因、损失程度等有关的证明和资料 |
| 40 | `a22-p1-root-72` | 22 | corrected | high | 及时一次性通知投保人、被保险人或者受益人补充提供 |
| 41 | `a23-p0-root-73` | 23 | corrected | high | 作出核定 |
| 42 | `a23-p0-root-74` | 23 | corrected | high | 在三十日内作出核定 |
| 43 | `a23-p0-root-75` | 23 | corrected | high | 将核定结果通知被保险人或者受益人 |
| 44 | `a23-p0-root-76` | 23 | corrected | high | 履行赔偿或者给付保险金义务 |
| 45 | `a23-p0-root-77` | 23 | corrected | high | 按照约定履行赔偿或者给付保险金义务 |
| 46 | `a23-p1-root-78` | 23 | corrected | high | 赔偿被保险人或者受益人因此受到的损失 |
| 47 | `a23-p2-root-79` | 23 | corrected | high | 非法干预保险人履行赔偿或者给付保险金的义务 |
| 48 | `a23-p2-root-80` | 23 | corrected | high | 限制被保险人或者受益人取得保险金的权利 |
| 49 | `a24-p0-root-81` | 24 | confirmed_correct | high | 确认原实例正确 |
| 50 | `a25-p0-root-82` | 25 | corrected | high | 根据已有证明和资料可以确定的数额先予支付 |
| 51 | `a25-p0-root-83` | 25 | rejected | high | 拒绝同span虚假许可 |
| 52 | `a25-p0-root-84` | 25 | corrected | high | 支付相应的差额 |
| 53 | `a26-p0-root-85` | 26 | corrected | high | 请求赔偿或者给付保险金的诉讼时效期间为二年 |
| 54 | `a26-p1-root-86` | 26 | corrected | high | 请求给付保险金的诉讼时效期间为五年 |
| 55 | `a27-p0-root-87` | 27 | corrected | high | 解除合同 |
| 56 | `a27-p1-root-88` | 27 | corrected | high | 解除合同 |
| 57 | `a27-p1-root-89` | 27 | corrected | high | 不退还保险费 |
| 58 | `a27-p2-root-90` | 27 | corrected | high | 对虚报的部分不承担赔偿或者给付保险金的责任 |
| 59 | `a27-p3-root-91` | 27 | corrected | high | 退回已支付的保险金或者赔偿已支出的费用 |
| 60 | `a28-p0-root-92` | 28 | corrected | high | 保险人将其承担的保险业务以分保形式部分转移给其他保险人的，为再保险 |
| 61 | `a28-p1-root-93` | 28 | corrected | high | 将其自负责任及原保险的有关情况书面告知再保险接受人 |
| 62 | `a29-p0-root-94` | 29 | corrected | high | 向原保险的投保人要求支付保险费 |
| 63 | `a29-p1-root-95` | 29 | corrected | high | 向再保险接受人提出赔偿或者给付保险金的请求 |
| 64 | `a29-p2-root-96` | 29 | corrected | high | 以再保险接受人未履行再保险责任为由，拒绝履行或者迟延履行其原保险责任 |
| 65 | `a30-p0-root-97` | 30 | corrected | high | 按照通常理解予以解释 |
| 66 | `a30-p0-root-98` | 30 | corrected | high | 作出有利于被保险人和受益人的解释 |
| 67 | `a31-p0-root-99` | 31 | corrected | high | 对下列人员具有保险利益 |
| 68 | `a31-p1-一-100` | 31 | corrected | high | 对本人具有保险利益 |
| 69 | `a31-p2-二-101` | 31 | corrected | high | 对配偶、子女、父母具有保险利益 |
| 70 | `a31-p3-三-102` | 31 | corrected | high | 对前项以外与投保人有抚养、赡养或者扶养关系的家庭其他成员、近亲属具有保险利益 |
| 71 | `a31-p4-四-103` | 31 | corrected | high | 对与投保人有劳动关系的劳动者具有保险利益 |
| 72 | `a31-p5-root-104` | 31 | corrected | high | 视为对被保险人具有保险利益 |
| 73 | `a31-p6-root-105` | 31 | corrected | high | 合同无效 |
| 74 | `a32-p0-root-106` | 32 | corrected | high | 解除合同 |
| 75 | `a32-p0-root-107` | 32 | corrected | high | 适用本法第十六条第三款、第六款的规定 |
| 76 | `a32-p1-root-108` | 32 | corrected | high | 更正并要求投保人补交保险费，或者在给付保险金时按照实付保险费与应付保险费的比例支付 |
| 77 | `a32-p2-root-109` | 32 | corrected | high | 将多收的保险费退还投保人 |
| 78 | `a33-p0-root-110` | 33 | corrected | high | 为无民事行为能力人投保以死亡为给付保险金条件的人身保险 |
| 79 | `a33-p0-root-111` | 33 | corrected | high | 承保以死亡为给付保险金条件的人身保险 |
| 80 | `a33-p1-root-112` | 33 | corrected | high | 为未成年子女投保人身保险 |
| 81 | `a33-p1-root-113` | 33 | corrected | high | 使因被保险人死亡给付的保险金总和超过国务院保险监督管理机构规定的限额 |
| 82 | `a34-p0-root-114` | 34 | corrected | high | 合同无效 |
| 83 | `a34-p1-root-115` | 34 | corrected | medium | 转让或者质押保险单 |
| 84 | `a34-p2-root-116` | 34 | corrected | high | 为未成年子女投保以死亡为给付保险金条件的人身保险 |
| 85 | `a35-p0-root-117` | 35 | confirmed_correct | high | 确认原实例正确 |
| 86 | `a36-p0-root-118` | 36 | corrected | high | 合同效力中止或者由保险人按照合同约定的条件减少保险金额 |
| 87 | `a36-p1-root-119` | 36 | corrected | high | 按照合同约定给付保险金 |
| 88 | `a36-p1-root-120` | 36 | corrected | high | 扣减欠交的保险费 |
| 89 | `a37-p0-root-121` | 37 | corrected | high | 合同效力恢复 |
| 90 | `a37-p0-root-122` | 37 | corrected | high | 解除合同 |
| 91 | `a37-p1-root-123` | 37 | corrected | high | 按照合同约定退还保险单的现金价值 |
| 92 | `a38-p0-root-124` | 38 | confirmed_correct | high | 确认原实例正确 |
| 93 | `a39-p0-root-125` | 39 | corrected | high | 指定人身保险的受益人 |
| 94 | `a39-p1-root-126` | 39 | confirmed_correct | high | 确认原实例正确 |
| 95 | `a39-p1-root-127` | 39 | confirmed_correct | high | 确认原实例正确 |
| 96 | `a39-p2-root-128` | 39 | corrected | high | 指定受益人 |
| 97 | `a40-p0-root-129` | 40 | confirmed_correct | high | 确认原实例正确 |
| 98 | `a40-p1-root-130` | 40 | corrected | high | 确定受益顺序和受益份额 |
| 99 | `a40-p1-root-131` | 40 | corrected | high | 按照相等份额享有受益权 |
| 100 | `a41-p0-root-132` | 41 | confirmed_correct | high | 确认原实例正确 |
