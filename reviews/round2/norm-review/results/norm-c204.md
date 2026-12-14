# norm-c204 规范实例复核报告
## 一、范围、依据与结论
- 复核对象：[norm-c204.jsonl](<reviews/round2/norm-review/slices-compact/norm-c204.jsonl>) 全部 **100** 个实例：电力安全事故应急处置和调查处理条例第28—37条93个，放射性废物安全管理条例第1—4条7个。
- 原文依据：[电力条例 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f41037d6c116b.json>)、[放射性废物条例 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f41099ee712ca.json>)；库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>)。100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；仅 row-155 因合并换行单元格提供 corrected_quote。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 两项针对劳动合同法、立法法，不直接涉及本片；本片按同型原则复核了对象冒充主体、条件残片、动作截断、错误继承和复合后果。skipped-fragments 明确要求恢复电力安全事故等级表及表内定义，本片54个表格区域实例全部复核，其中53个保留并校正、1个换行碎片拒绝。
- 官方来源：[电力安全事故应急处置和调查处理条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f41037d6c116b)、[放射性废物安全管理条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f41099ee712ca)。
- 本轮仅写 [norm-c204.jsonl](<reviews/round2/norm-review/results/norm-c204.jsonl>) 与本报告，未修改 inventory、黄金集、源码或 normalized 数据。
## 二、裁决统计
| verdict | 数量 |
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

98个 corrected 实例的字段修正数（同一实例可计多字段）：
| 字段 | 修正数 |
|---|---:|
| modality | 16 |
| actor_role | 42 |
| action_key | 75 |
| stage | 4 |
| conditions | 97 |
| exceptions | 1 |
| time_scope | 11 |
| inherited_from | 73 |
| table | 53 |
| quote | 1 |

## 三、主要缺陷与处理
1. **主体错绑**：第28条“公安机关”、第30条“国家”、第32条泛称“机构/组织”、第34条“人员”均非规范主体；分别恢复电力企业、有关人员、主要负责人、有关机关、事故调查机关。定义条中的“国家”“电力调度机构”是定义参照，不是 actor。
2. **模态重分层**：施行与表注改 effect；治安处罚改 penalty；第28条六项行为按继承的处罚规则保留；第32/33条行为按 liability 继承处分与刑事责任；表内“允许”不触发 permission。
3. **动作与条件分离**：清除条号、项号、序号及“下列”占位；第28—33条分项继承共同主干，不把整句处罚重复入 conditions；第34条拆出等级冲突、人员伤亡、特别法等要件。
4. **例外与时间**：第34条后句作为前句例外并标 priority=exception；第31条5年禁任期补起算点；第28/30条“上一年”补足；第37条施行日期改为完整起算表达式；表内持续时间进入 time_scope。
5. **表格重建**：54个 region=table 实例全部复核，其中53个提供 corrected_table。阈值行补 accident_level 与单一 section；row-154/155 是同一换行单元格，拒绝154并由155承载完整引文；原表头数组、错误大修/小修 section 均纠正。
6. **拆分/合并/拒绝**：第28条人员罚款与附条件处分暂保留复合后果，建议引擎侧另派生处分子实例；第34条特别法规则独立成例并作为例外；row-154 拒绝；其余分项保留并继承主干。
## 四、表格校正口径
| 行号范围 | 事故等级 | section |
|---|---|---|
| 139—143 | 特别重大事故 | 造成电网减供负荷的比例 |
| 144—145 | 特别重大事故 | 造成城市供电用户停电的比例 |
| 146—152 | 重大事故 | 造成电网减供负荷的比例 |
| 153—156 | 重大事故 | 造成城市供电用户停电的比例 |
| 157—165 | 较大事故 | 造成电网减供负荷的比例 |
| 166—169 | 较大事故 | 造成城市供电用户停电的比例 |
| 170 | 较大事故 | 发电厂或者变电站因安全故障造成全厂(站)对外停电的影响和持续时间 |
| 171 | 较大事故 | 供热机组对外停止供热的时间 |
| 172—175 | 一般事故 | 造成电网减供负荷的比例 |
| 176—179 | 一般事故 | 造成城市供电用户停电的比例 |
| 180 | 一般事故 | 发电厂或者变电站因安全故障造成全厂(站)对外停电的影响和持续时间 |
| 181 | 一般事故 | 供热机组对外停止供热的时间 |
| 182—186 | 一般事故 | 造成电网减供负荷的比例 |

所有阈值行继承 root-133（构成规则）与 root-134（以上/以下端点口径）；表内定义 root-135—138 用于解释电网负荷、减供负荷、全厂停电和机组停运，但不冒充行为主体。
## 五、100条逐条裁决索引
| # | norm_id | 条/款/项 | verdict | confidence | 核心修正或确认/拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a28-p0-root-94` | 28/p0 | corrected | high | penalty / 电力企业 / 对电力企业处100万元以上500万元以下的罚款 / execution |
| 2 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a28-p0-root-95` | 28/p0 | corrected | medium | penalty / 主要负责人、直接负责的主管人员和其他直接责任人员 / 对主要负责人直接负责的主管人员和其他直接责任人员处其上一年年收入60%至100%的罚款 / execution |
| 3 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a28-p0-root-96` | 28/p0 | corrected | high | penalty / 电力企业有关人员 / 依法给予治安管理处罚 / execution |
| 4 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a28-p0-root-97` | 28/p0 | corrected | high | liability / 电力企业及其有关人员 / 依法追究刑事责任 / execution |
| 5 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a28-p1-一-98` | 28/p1/一 | corrected | high | penalty / 电力企业及其有关人员 / 谎报或者瞒报事故 / execution |
| 6 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a28-p2-二-99` | 28/p2/二 | corrected | high | penalty / 电力企业及其有关人员 / 伪造或者故意破坏事故现场 / execution |
| 7 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a28-p3-三-100` | 28/p3/三 | corrected | high | penalty / 电力企业及其有关人员 / 转移隐匿资金财产或者销毁有关证据资料 / execution |
| 8 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a28-p4-四-101` | 28/p4/四 | corrected | high | penalty / 电力企业及其有关人员 / 拒绝接受调查或者拒绝提供有关情况和资料 / investigation |
| 9 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a28-p5-五-102` | 28/p5/五 | corrected | high | penalty / 电力企业及其有关人员 / 在事故调查中作伪证或者指使他人作伪证 / investigation |
| 10 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a28-p6-六-103` | 28/p6/六 | corrected | high | penalty / 电力企业及其有关人员 / 事故发生后逃匿 / investigation |
| 11 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a29-p0-root-104` | 29/p0 | corrected | high | penalty / 电力企业 / 依照事故等级处以罚款 / execution |
| 12 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a29-p1-一-105` | 29/p1/一 | corrected | high | penalty / 电力企业 / 对发生一般事故的电力企业处以罚款 / execution |
| 13 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a29-p2-二-106` | 29/p2/二 | corrected | high | penalty / 电力企业 / 对发生较大事故的电力企业处以罚款 / execution |
| 14 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a29-p3-三-107` | 29/p3/三 | corrected | high | penalty / 电力企业 / 对发生重大事故的电力企业处以罚款 / execution |
| 15 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a29-p4-四-108` | 29/p4/四 | corrected | high | penalty / 电力企业 / 对发生特别重大事故的电力企业处以罚款 / execution |
| 16 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a30-p0-root-109` | 30/p0 | corrected | high | penalty / 电力企业主要负责人 / 对未依法履行安全生产管理职责并导致事故发生的电力企业主要负责人处以罚款 / execution |
| 17 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a30-p0-root-110` | 30/p0 | corrected | high | liability / 电力企业主要负责人 / 依法给予处分 / execution |
| 18 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a30-p0-root-111` | 30/p0 | corrected | high | liability / 电力企业主要负责人 / 依法追究刑事责任 / execution |
| 19 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a30-p1-一-112` | 30/p1/一 | corrected | high | penalty / 电力企业主要负责人 / 对发生一般事故的电力企业主要负责人处以罚款 / execution |
| 20 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a30-p2-二-113` | 30/p2/二 | corrected | high | penalty / 电力企业主要负责人 / 对发生较大事故的电力企业主要负责人处以罚款 / execution |
| 21 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a30-p3-三-114` | 30/p3/三 | corrected | high | penalty / 电力企业主要负责人 / 对发生重大事故的电力企业主要负责人处以罚款 / execution |
| 22 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a30-p4-四-115` | 30/p4/四 | corrected | high | penalty / 电力企业主要负责人 / 对发生特别重大事故的电力企业主要负责人处以罚款 / execution |
| 23 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a31-p0-root-116` | 31/p0 | corrected | high | prohibition / 电力企业主要负责人 / 担任任何生产经营单位主要负责人 / execution |
| 24 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a32-p0-root-117` | 32/p0 | corrected | high | liability / 电力监管机构、有关地方人民政府以及其他负有安全生产监督管理职责的有关部门 / 对直接负责的主管人员和其他直接责任人员依法给予处分 / execution |
| 25 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a32-p0-root-118` | 32/p0 | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 依法追究刑事责任 / execution |
| 26 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a32-p1-一-119` | 32/p1/一 | corrected | high | liability / 电力监管机构、有关地方人民政府以及其他负有安全生产监督管理职责的有关部门 / 不立即组织事故抢救 / execution |
| 27 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a32-p2-二-120` | 32/p2/二 | corrected | high | liability / 电力监管机构、有关地方人民政府以及其他负有安全生产监督管理职责的有关部门 / 迟报漏报或者瞒报谎报事故 / execution |
| 28 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a32-p3-三-121` | 32/p3/三 | corrected | high | liability / 电力监管机构、有关地方人民政府以及其他负有安全生产监督管理职责的有关部门 / 阻碍干涉事故调查工作 / investigation |
| 29 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a32-p4-四-122` | 32/p4/四 | corrected | high | liability / 电力监管机构、有关地方人民政府以及其他负有安全生产监督管理职责的有关部门 / 在事故调查中作伪证或者指使他人作伪证 / investigation |
| 30 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a33-p0-root-123` | 33/p0 | corrected | high | liability / 参与事故调查的人员 / 依法给予处分 / investigation |
| 31 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a33-p0-root-124` | 33/p0 | corrected | high | liability / 参与事故调查的人员 / 依法追究刑事责任 / investigation |
| 32 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a33-p1-一-125` | 33/p1/一 | corrected | high | liability / 参与事故调查的人员 / 对事故调查工作不负责任致使事故调查工作有重大疏漏 / investigation |
| 33 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a33-p2-二-126` | 33/p2/二 | corrected | high | liability / 参与事故调查的人员 / 包庇袒护负有事故责任的人员或者借机打击报复 / investigation |
| 34 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a34-p0-root-127` | 34/p0 | corrected | medium | procedure / 事故调查机关 / 按事故等级较高者确定事故等级并依照本条例的规定调查处理 / investigation |
| 35 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a34-p0-root-128` | 34/p0 | corrected | high | procedure / 事故调查机关 / 依照《生产安全事故报告和调查处理条例》的规定调查处理 / investigation |
| 36 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a34-p1-root-129` | 34/p1 | corrected | high | procedure / 电力监管机构 / 组成事故调查组对重大事故较大事故一般事故进行调查处理 / investigation |
| 37 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a35-p0-root-130` | 35/p0 | corrected | medium | procedure / 未标明 / 适用《生产安全事故报告和调查处理条例》的规定 / investigation |
| 38 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a36-p0-root-131` | 36/p0 | corrected | medium | procedure / 未标明 / 依照《核电厂核事故应急管理条例》的规定执行 / investigation |
| 39 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-p0-root-132` | 37/p0 | corrected | high | effect / 未标明 / 本条例自2011年9月1日起施行 / general |
| 40 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-p86-root-133` | 37/p86 | corrected | high | effect / 未标明 / 符合本表所列情形之一的即构成相应等级的电力安全事故 / general；同步 corrected_table |
| 41 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-p87-root-134` | 37/p87 | corrected | high | definition / 未标明 / 本表中所称的以上包括本数以下不包括本数 / general；同步 corrected_table |
| 42 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-p89-1-135` | 37/p89/1 | corrected | high | definition / 未标明 / 电网负荷是指电力调度机构统一调度的电网在事故发生起始时刻的实际负荷 / general；同步 corrected_table |
| 43 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-p90-2-136` | 37/p90/2 | corrected | high | definition / 未标明 / 电网减供负荷是指电力调度机构统一调度的电网在事故发生期间的实际负荷最大减少量 / general；同步 corrected_table |
| 44 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-p91-3-137` | 37/p91/3 | corrected | high | definition / 未标明 / 全厂对外停电是指发电厂对外有功负荷降到零虽电网经发电厂母线传送的负荷没有停止仍视为全厂对外停电 / general；同步 corrected_table |
| 45 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-p92-4-138` | 37/p92/4 | corrected | high | definition / 未标明 / 发电机组因安全故障停止运行是指并网运行的发电机组包括各种类型的电站锅炉汽轮机燃气轮机水轮机发电机和主变压器等主要发电设备在未经电力调度机构允许的情况下因安全故障需要停止运行的状态 / general；同步 corrected_table |
| 46 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-139` | 37/p18 | corrected | high | effect / 未标明 / 区域性电网减供负荷30%以上 / general；同步 corrected_table |
| 47 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-140` | 37/p19 | corrected | high | effect / 未标明 / 电网负荷20000兆瓦以上的省自治区电网减供负荷30%以上 / general；同步 corrected_table |
| 48 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-141` | 37/p20 | corrected | high | effect / 未标明 / 电网负荷5000兆瓦以上20000兆瓦以下的省自治区电网减供负荷40%以上 / general；同步 corrected_table |
| 49 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-142` | 37/p21 | corrected | high | effect / 未标明 / 直辖市电网减供负荷50%以上 / general；同步 corrected_table |
| 50 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-143` | 37/p22 | corrected | high | effect / 未标明 / 电网负荷2000兆瓦以上的省自治区人民政府所在地城市电网减供负荷60%以上 / general；同步 corrected_table |
| 51 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-144` | 37/p23 | corrected | high | effect / 未标明 / 直辖市60%以上供电用户停电 / general；同步 corrected_table |
| 52 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-145` | 37/p24 | corrected | high | effect / 未标明 / 电网负荷2000兆瓦以上的省自治区人民政府所在地城市70%以上供电用户停电 / general；同步 corrected_table |
| 53 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-146` | 37/p29 | corrected | high | effect / 未标明 / 区域性电网减供负荷10%以上30%以下 / general；同步 corrected_table |
| 54 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-147` | 37/p30 | corrected | high | effect / 未标明 / 电网负荷20000兆瓦以上的省自治区电网减供负荷13%以上30%以下 / general；同步 corrected_table |
| 55 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-148` | 37/p31 | corrected | high | effect / 未标明 / 电网负荷5000兆瓦以上20000兆瓦以下的省自治区电网减供负荷16%以上40%以下 / general；同步 corrected_table |
| 56 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-149` | 37/p32 | corrected | high | effect / 未标明 / 电网负荷1000兆瓦以上5000兆瓦以下的省自治区电网减供负荷50%以上 / general；同步 corrected_table |
| 57 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-150` | 37/p33 | corrected | high | effect / 未标明 / 直辖市电网减供负荷20%以上50%以下 / general；同步 corrected_table |
| 58 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-151` | 37/p34 | corrected | high | effect / 未标明 / 省自治区人民政府所在地城市电网减供负荷40%以上电网负荷2000兆瓦以上的减供负荷40%以上60%以下 / general；同步 corrected_table |
| 59 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-152` | 37/p35 | corrected | high | effect / 未标明 / 电网负荷600兆瓦以上的其他设区的市电网减供负荷60%以上 / general；同步 corrected_table |
| 60 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-153` | 37/p36 | corrected | high | effect / 未标明 / 直辖市30%以上60%以下供电用户停电 / general；同步 corrected_table |
| 61 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-154` | 37/p37 | rejected | high | 拒绝：row-154 是 row-155 完整停电比例单元格的换行前半段，合并后不独立成规范 |
| 62 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-155` | 37/p38 | corrected | high | effect / 未标明 / 省自治区人民政府所在地城市50%以上供电用户停电电网负荷2000兆瓦以上的50%以上70%以下 / general；合并换行引文；同步 corrected_table |
| 63 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-156` | 37/p39 | corrected | high | effect / 未标明 / 电网负荷600兆瓦以上的其他设区的市70%以上供电用户停电 / general；同步 corrected_table |
| 64 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-157` | 37/p45 | corrected | high | effect / 未标明 / 区域性电网减供负荷7%以上10%以下 / general；同步 corrected_table |
| 65 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-158` | 37/p46 | corrected | high | effect / 未标明 / 电网负荷20000兆瓦以上的省自治区电网减供负荷10%以上13%以下 / general；同步 corrected_table |
| 66 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-159` | 37/p47 | corrected | high | effect / 未标明 / 电网负荷5000兆瓦以上20000兆瓦以下的省自治区电网减供负荷12%以上16%以下 / general；同步 corrected_table |
| 67 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-160` | 37/p48 | corrected | high | effect / 未标明 / 电网负荷1000兆瓦以上5000兆瓦以下的省自治区电网减供负荷20%以上50%以下 / general；同步 corrected_table |
| 68 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-161` | 37/p49 | corrected | high | effect / 未标明 / 电网负荷1000兆瓦以下的省自治区电网减供负荷40%以上 / general；同步 corrected_table |
| 69 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-162` | 37/p50 | corrected | high | effect / 未标明 / 直辖市电网减供负荷10%以上20%以下 / general；同步 corrected_table |
| 70 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-163` | 37/p51 | corrected | high | effect / 未标明 / 省自治区人民政府所在地城市电网减供负荷20%以上40%以下 / general；同步 corrected_table |
| 71 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-164` | 37/p52 | corrected | high | effect / 未标明 / 其他设区的市电网减供负荷40%以上电网负荷600兆瓦以上的减供负荷40%以上60%以下 / general；同步 corrected_table |
| 72 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-165` | 37/p53 | corrected | high | effect / 未标明 / 电网负荷150兆瓦以上的县级市电网减供负荷60%以上 / general；同步 corrected_table |
| 73 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-166` | 37/p54 | corrected | high | effect / 未标明 / 直辖市15%以上30%以下供电用户停电 / general；同步 corrected_table |
| 74 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-167` | 37/p55 | corrected | high | effect / 未标明 / 省自治区人民政府所在地城市30%以上50%以下供电用户停电 / general；同步 corrected_table |
| 75 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-168` | 37/p56 | corrected | high | effect / 未标明 / 其他设区的市50%以上供电用户停电电网负荷600兆瓦以上的50%以上70%以下 / general；同步 corrected_table |
| 76 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-169` | 37/p57 | corrected | high | effect / 未标明 / 电网负荷150兆瓦以上的县级市70%以上供电用户停电 / general；同步 corrected_table |
| 77 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-170` | 37/p58 | corrected | high | effect / 未标明 / 发电厂或者220千伏以上变电站因安全故障造成全厂站对外停电导致周边电压监视控制点电压低于调度机构规定的电压曲线值20%并且持续时间30分钟以上或者导致周边电压监视控制点电压低于调度机构规定的电压曲线值10%并且持续时间1小时以上 / general；同步 corrected_table |
| 78 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-171` | 37/p60 | corrected | high | effect / 未标明 / 供热机组装机容量200兆瓦以上的热电厂在当地人民政府规定的采暖期内同时发生2台以上供热机组因安全故障停止运行造成全厂对外停止供热并且持续时间48小时以上 / general；同步 corrected_table |
| 79 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-172` | 37/p65 | corrected | high | effect / 未标明 / 区域性电网减供负荷4%以上7%以下 / general；同步 corrected_table |
| 80 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-173` | 37/p66 | corrected | high | effect / 未标明 / 电网负荷20000兆瓦以上的省自治区电网减供负荷5%以上10%以下 / general；同步 corrected_table |
| 81 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-174` | 37/p67 | corrected | high | effect / 未标明 / 电网负荷5000兆瓦以上20000兆瓦以下的省自治区电网减供负荷6%以上12%以下 / general；同步 corrected_table |
| 82 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-175` | 37/p68 | corrected | high | effect / 未标明 / 电网负荷1000兆瓦以上5000兆瓦以下的省自治区电网减供负荷10%以上20%以下 / general；同步 corrected_table |
| 83 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-176` | 37/p69 | corrected | high | effect / 未标明 / 直辖市10%以上15%以下供电用户停电 / general；同步 corrected_table |
| 84 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-177` | 37/p70 | corrected | high | effect / 未标明 / 省自治区人民政府所在地城市15%以上30%以下供电用户停电 / general；同步 corrected_table |
| 85 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-178` | 37/p71 | corrected | high | effect / 未标明 / 其他设区的市30%以上50%以下供电用户停电 / general；同步 corrected_table |
| 86 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-179` | 37/p72 | corrected | high | effect / 未标明 / 县级市50%以上供电用户停电电网负荷150兆瓦以上的50%以上70%以下 / general；同步 corrected_table |
| 87 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-180` | 37/p73 | corrected | high | effect / 未标明 / 发电厂或者220千伏以上变电站因安全故障造成全厂站对外停电导致周边电压监视控制点电压低于调度机构规定的电压曲线值5%以上10%以下并且持续时间2小时以上 / general；同步 corrected_table |
| 88 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-181` | 37/p75 | corrected | high | effect / 未标明 / 供热机组装机容量200兆瓦以上的热电厂在当地人民政府规定的采暖期内同时发生2台以上供热机组因安全故障停止运行造成全厂对外停止供热并且持续时间24小时以上 / general；同步 corrected_table |
| 89 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-182` | 37/p81 | corrected | high | effect / 未标明 / 电网负荷1000兆瓦以下的省自治区电网减供负荷25%以上40%以下 / general；同步 corrected_table |
| 90 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-183` | 37/p82 | corrected | high | effect / 未标明 / 直辖市电网减供负荷5%以上10%以下 / general；同步 corrected_table |
| 91 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-184` | 37/p83 | corrected | high | effect / 未标明 / 省自治区人民政府所在地城市电网减供负荷10%以上20%以下 / general；同步 corrected_table |
| 92 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-185` | 37/p84 | corrected | high | effect / 未标明 / 其他设区的市电网减供负荷20%以上40%以下 / general；同步 corrected_table |
| 93 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a37-row-186` | 37/p85 | corrected | high | effect / 未标明 / 县级市减供负荷40%以上电网负荷150兆瓦以上的减供负荷40%以上60%以下 / general；同步 corrected_table |
| 94 | `external-audit-ff8080816f3cbb3c016f41099ee712ca-a1-p0-root-1` | 1/p0 | corrected | medium | purpose / 国务院 / 制定本条例 / general |
| 95 | `external-audit-ff8080816f3cbb3c016f41099ee712ca-a2-p0-root-2` | 2/p0 | corrected | high | definition / 未标明 / 放射性废物是指含有放射性核素或者被放射性核素污染其放射性核素浓度或者比活度大于国家确定的清洁解控水平预期不再使用的废弃物 / general |
| 96 | `external-audit-ff8080816f3cbb3c016f41099ee712ca-a3-p0-root-3` | 3/p0 | corrected | high | procedure / 未标明 / 放射性废物的处理贮存和处置及其监督管理等活动适用本条例 / general |
| 97 | `external-audit-ff8080816f3cbb3c016f41099ee712ca-a3-p1-root-4` | 3/p1 | corrected | high | definition / 未标明 / 处理是指为了能够安全和经济地运输贮存处置放射性废物通过净化浓缩固化压缩和包装等手段改变放射性废物的属性形态和体积的活动 / general |
| 98 | `external-audit-ff8080816f3cbb3c016f41099ee712ca-a3-p2-root-5` | 3/p2 | corrected | high | definition / 未标明 / 贮存是指将废旧放射源和其他放射性固体废物临时放置于专门建造的设施内进行保管的活动 / general |
| 99 | `external-audit-ff8080816f3cbb3c016f41099ee712ca-a3-p3-root-6` | 3/p3 | corrected | high | definition / 未标明 / 处置是指将废旧放射源和其他放射性固体废物最终放置于专门建造的设施内并不再回取的活动 / general |
| 100 | `external-audit-ff8080816f3cbb3c016f41099ee712ca-a4-p0-root-7` | 4/p0 | confirmed_correct | high | 确认正确：duty / 未标明 / 坚持减量化、无害化和妥善处置、永久安全的原则 / general |

## 六、范围外缺口与工程建议
- 第37条 normalized 第59段“发电机组因安全故障停止运行超过行业标准规定的大修时间两周，并导致电网减供负荷”和第74段对应“小修时间两周”条款，是事故等级表的实质性阈值，但当前 inventory 既无对应 norm 也无 skipped_fragment，且不在本片100条中。本轮不新增实例、不修改 inventory，建议另行恢复并继承 root-133/134/138。
- 第28条 root-95 同时包含人员罚款与“属于国家工作人员的”处分。本行以 penalty 为主模态并保留附条件复合后果；若建模要求一个实例一个模态，应新增 liability 子实例，而不能丢失处分。
- 第34条 root-127 的 actor 为按上下文推定的“事故调查机关”，confidence=medium；第35/36条未明示主体，保留“未标明”，建议由法律/建模小组确认阶段枚举。
- 第37条附表所有“以上/以下”必须统一应用 root-134：以上含本数，以下不含本数；不得把区间端点按自然语言直觉另行扩张。
## 七、与两份历史缺陷报告的交叉核对
### 7.1 major-defects
本片无劳动合同法第80—95条或立法法第111条实例，不存在直接重叠；但复现了同型问题：处罚/调查对象被当作主体（第28条公安机关）、条件从句中的情态词被误作许可（表定义“允许”）、动作在连接词或主语处截断（第34/38条定义）、前句触发行为未进入分项条件（第28—33条）。本报告已按“主体+触发行为+后果+阶段”重建。
### 7.2 skipped-fragments
skipped-fragments 将电力事故条例95个碎片列为55个应恢复规范、6个应恢复定义、34个结构噪声，并明确要求恢复第37条表注、以上/以下口径和表内定义。本片54个表格区域实例对应已进入 inventory 的表注、定义与48个阈值碎片；其中row-154/155需合并。剩余31个 skipped_fragments 经核对均为附注标记、表头、续表、竖排拆字或表下列用语小标题，可继续隔离。
## 八、校验与限制
- 程序校验：输入/输出各100行，norm_id 全覆盖且无重复；98条 corrected 的模板ID唯一；corrected_inherited_from 无自引用、均指向已存在 norm_id；row-155 的 corrected_quote 是 normalized 第37条连续子串；所有 corrected_template.action_key 无条号前缀。
- 置信度：high 95条，medium 5条，low 0条。medium 集中于第28条复合后果、第34条推定调查主体、第35/36条未明示主体及放射性废物条例第1条立法主体。
- 限制：仅复核分配切片，不把范围外缺口倒灌为本次第101条；未修改 inventory、黄金集、源码。所有修正以同目录 JSONL 为准。
