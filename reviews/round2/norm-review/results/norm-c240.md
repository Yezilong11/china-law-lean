# norm-c240 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[norm-c240.jsonl](<../slices-compact/norm-c240.jsonl>) 全部 **100** 个实例：`external-audit-ff8080816f3e98bd016f424db73c049c`（《军服管理条例》）40 条，`external-audit-ff80808171e9e18101727e5543627f52`（《中华人民共和国森林法》2019 年修订）60 条。
- 原文核对：逐条读取 [军服管理条例 normalized](<../../../../data/normalized/external-audit-ff8080816f3e98bd016f424db73c049c.json>) 第7—20条、[森林法 normalized](<../../../../data/normalized/external-audit-ff80808171e9e18101727e5543627f52.json>) 第1—27条；100/100 原引文均为对应条文连续原文，quote SHA-256 与 inventory 一致。
- 库存核对：从 [inventory_v2.json](<../../../../data/semantic/inventory_v2.json>) 逐条读取本片100个 norm 的 template、applicability、span、inherited_from、table；100条均为 `region=main`、`table={}`。
- 交叉资料：已读取 [major-defects.md](<../../../../reviews/legal-experts/major-defects.md>)、[major-defects.json](<../../../../reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<../../../../reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../../../reviews/legal-experts/skipped-fragments.json>)。两项 major 不直接覆盖本片，但本片重复出现其揭示的对象/法源冒充主体、整句条件、动作残片、清单成员误升格和错误继承，按“主体＋触发条件＋动作/法律效果＋阶段＋例外”重建。
- 隔离碎片：inventory 中两份文档的 `skipped_fragments` 均为空；本片无附件、税率表或事故等级表恢复问题。
- 官方文本来源：[国家法律法规数据库《军服管理条例》](<https://flk.npc.gov.cn/detail?id=ff8080816f3e98bd016f424db73c049c>)、[国家法律法规数据库《中华人民共和国森林法》](<https://flk.npc.gov.cn/detail?id=ff80808171e9e18101727e5543627f52>)。本轮以仓内 normalized 官方文本快照为准，未以其他版本倒灌。
- 只写本报告及 [norm-c240.jsonl](<norm-c240.jsonl>)，未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。

## 二、裁决统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 88 | 88% |
| rejected | 11 | 11% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review | 合计 |
|---|---:|---:|---:|---:|---:|
| 军服管理条例 | 1 | 32 | 7 | 0 | 40 |
| 中华人民共和国森林法 | 0 | 56 | 4 | 0 | 60 |

 corrected 行字段差异如下（同一实例可涉及多个字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 35 | other/procedure/right 泛化；处罚、责任、适用、效果、职权和定义误判 |
| actor_role | 73 | 人员、部门、政府、组织等泛称；对象或法源冒充主体；被动句主体遗漏 |
| action_key | 67 | 条号、项号、整句复述、宾语缺失和“和使用权”残片 |
| stage | 26 | 一般、执行、调查、审查、决定阶段错配 |
| consequence | 13 | 处罚/责任后果混入动作或 consequence 复述条号 |
| conditions | 71 | 主体残留、跨句错误继承、清单占位、条件与动作混杂 |
| exceptions | 5 | 但书遗漏或仅存“除外”残片 |
| time_scope | 6 | 施行日、三十日起算点、争议解决前、定期等未完整表达 |
| inherited_from | 20 | 独立规则错误串联、真实前款依赖遗漏 |
| quote | 4 | 为吸收完整情形清单或合同但书而扩展引文 |
| priority | 1 | 主规则误标 exception |

### corrected 行纠正后模态分布

| modality | 数量 |
|---|---:|
| applicability | 2 |
| definition | 2 |
| duty | 35 |
| effect | 6 |
| liability | 6 |
| penalty | 7 |
| permission | 11 |
| power | 6 |
| prohibition | 10 |
| purpose | 1 |
| right | 2 |

### corrected 行纠正后阶段分布

| stage | 数量 |
|---|---:|
| decision | 3 |
| execution | 27 |
| general | 50 |
| investigation | 5 |
| review | 3 |

## 三、拆分、合并与拒绝决定

1. **重复/残片拒绝**：`a9-p0-root-21` 是“可以穿着军服的人员”误抽成的假权限，并入 `a9-p0-root-22`；森林法 `a17-p0-root-36`、`a18-p0-root-39` 均为“和使用权”残片，分别并入完整流转动作。
2. **处罚情形清单合并**：军服条例第12条三项情形并入 `a12-p0-root-32`，第13条三项情形并入 `a13-p0-root-39`；六个清单成员 `a12-p1-一-35` 至 `a12-p3-三-37`、`a13-p1-一-41` 至 `a13-p3-三-43` 拒绝独立成例。加重处罚和刑责仍由 `root-33/34`、`root-40` 单独承载并继承主干。
3. **主规则与但书合并**：森林法第17条 `root-34` 恢复承包方权利主规则并吸收合同但书；第20条 `root-46/48` 扩展引文吸收“合同另有约定的从其约定”，`root-47/49` 作为纯但书拒绝独立成例。
4. **同句不同主体/动作保留拆分**：军服条例第13条 `root-44/45` 分别为军需主管部门除名义务和不得再列入禁止；第9条 `root-24/25/26` 分别为遵守着装规定、不得损害形象、非拍摄演出时禁穿。
5. **复合职责保留在原实例身份内**：军服条例第8条检查并通报、第14条两类泄露行为、森林法第7条补偿制度四职责、第20条管护并支配收益、第24条复合规划职责、第27条调查监测评价并公布，均以完整复合动作保留；schema 不支持一行多模板时的进一步拆分列入工程清单。
6. **无独立规范标题/日期行**：本片没有纯标题或附件标记；植树节日期和施行日期是实质法律效果/口径，未作结构噪声拒绝。

## 四、主要工程修复清单

| 优先级 | 问题 | 实例/范围 | 修复建议 |
|---|---|---|---|
| P0 | 法源/对象冒充主体 | 军服 `root-21/32/34/46/49/50/54`；森林法 `root-21/23/25/42/51/52` | 主体表增加复合机关、相对人、权利主体和被动句主体识别；禁止把“法律”“公安机关”“组织或个人”等对象/法源当作义务或责任主体。 |
| P0 | 处罚主干与清单成员分离 | 军服第12、13条 | 清单成员只作 conditions；主干保留处罚对象和 consequence；加重档继承主干而非串联清单成员。 |
| P0 | 但书作用域 | 森林法第14、17、20、22条 | 完整但书进入 exceptions；主规则 priority 保持空，纯但书不独立成 other。 |
| P1 | 动作残片/整句复述 | 森林法 `root-25/35/36/38/39/48/51/52/58`；军服 `root-32/39/46/47/51` | 去除条号、项号、整句自指；补足宾语；禁止生成“和使用权”“根据”“并”等残片。 |
| P1 | 错误继承 | 军服 `root-28/29/53`；森林法 `root-6/8/14/16/17` | 独立规则不串联；只对真实前款、主体承前或特殊化依赖建立 inherited_from。 |
| P1 | 条件与主体混杂 | 军服 `root-19/20/24/25/30/31/38/44/45/54`；森林法 `root-13/23/27/28/29/33/42/55/56` | actor_role 已承载主体时删除条件中的主体残留；条件只保留触发、范围、依据和期限。 |
| P1 | 阶段映射 | 军服处罚/调查/保密；森林法权属争议、登记、规划、调查监测 | 处罚执行=execution；鉴定/查封扣押/调查监测=investigation；争议处理=decision；起诉=review；一般职权、权利、定义、适用=general。 |
| P2 | 复合动作单模板限制 | 军服 `root-20/32/39/44/45/46`；森林法 `root-10/19/33/43/56/60` | 后续 schema 允许时按主体+动作拆分；本轮在一行内保留完整复合动作，不丢内容。 |
| P2 | 省略主体推定 | 森林法 `root-3/21/40/50/58` | 保留 medium confidence；若下游要求只使用明示主体，则回退为未标明并保留语境条件，不能伪标“法律”。 |

## 五、需仲裁/建模口径确认（无 needs_legal_review）

本片没有必须留作 `needs_legal_review` 的实体法疑义；以下为已给出可落地修正、但建议法律/建模小组确认表示口径的事项：

| norm_id | 争点 | 本稿处理 |
|---|---|---|
| `external-audit-ff80808171e9e18101727e5543627f52-a3-p0-root-3` | 原则义务未明示主体 | 补为“保护、培育、利用森林资源的主体”，medium。 |
| `external-audit-ff80808171e9e18101727e5543627f52-a13-p0-root-21` | 表彰奖励实施主体未明示 | actor=未标明，组织/个人作为受益条件，medium。 |
| `external-audit-ff80808171e9e18101727e5543627f52-a19-p0-root-40` | 书面合同签订主体省略 | 补为流转双方，medium。 |
| `external-audit-ff80808171e9e18101727e5543627f52-a21-p0-root-50` | 征收征用审批补偿主体省略 | 补为实施征收征用的机关，medium。 |
| `external-audit-ff80808171e9e18101727e5543627f52-a25-p0-root-58` | 下级规划编制主体省略 | 补为下级林业主管部门，medium。 |
| `external-audit-ff8080816f3e98bd016f424db73c049c-a12-p0-root-32` / `a13-p0-root-39` | 处罚清单合并后仍保留加重档 | 主干扩引文并吸收清单；加重档另列并继承主干。 |
| `external-audit-ff8080816f3e98bd016f424db73c049c-a13-p4-root-44/45` | 除名义务与不得再列入的主体 | 两项主体均为军队军需主管部门，分别 duty/prohibition。 |
| `external-audit-ff80808171e9e18101727e5543627f52-a22-p2-root-53` | 起诉权限依赖两类处理决定 | inherited_from 同时指向 root-51、root-52。 |

## 六、与两份历史缺陷报告的交叉核对

- **major-defects**：本片无劳动合同法或立法法第111条直接实例；但第12、13条再次出现“条件清单成员被误当独立 other”“责任主体错标”“整句条件”等同类缺陷，第14、16、17条再次出现刑事责任主体错标和条件污染。本稿按责任主体、触发行为、法律后果和阶段分别建模。
- **skipped-fragments**：两份文档的 skipped_fragments 均为0，本片100条全是正文、table为空；不存在报告所述附件/税率表/事故表误隔离。第12、13条情形清单和第20条合同但书按正文规范粒度处理，而不是以“未 skipped”为理由保留碎片。

## 七、逐条复核表

完整 `corrected_template`、`corrected_applicability`、`corrected_quote`、`corrected_inherited_from`、证据和官方链接见 [norm-c240.jsonl](<norm-c240.jsonl>)。下表覆盖全部100条，顺序与输入一致。

| # | norm_id | verdict | confidence | 纠正后模态/主体/动作/阶段 | 复核要点 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3e98bd016f424db73c049c-a7-p0-root-19` | corrected | high | prohibition / 承运企业工作人员 / 泄露运输的军服、军服专用材料的数量、接收单位等涉及国家秘密的信息 / execution | 禁止主体是承运企业工作人员；原条件“军队军需主管部门或者其授权的机构”属于同条前句签约主体，与本项保密禁止无关，应删除。 |
| 2 | `external-audit-ff8080816f3e98bd016f424db73c049c-a8-p0-root-20` | corrected | high | duty / 军队军需主管部门或者其授权的机构 / 对军服承制企业生产军服、军服专用材料的情况进行检查，并向国务院工商行政管理部门通报军服、军服专用材料生产合同签订和履行的情况 / investigation | 主体应为军队军需主管部门或者其授权的机构，不能泛称“机构”；该主体不是适用条件。检查与通报为复合法定职责，阶段为 investigation。 |
| 3 | `external-audit-ff8080816f3e98bd016f424db73c049c-a9-p0-root-21` | rejected | high | 拒绝独立实例；去向见复核要点 | “依照法律、法规和军队有关规定可以穿着军服的人员”只是第九条首句义务主体范围中的修饰语，并非独立许可规范；该句真实谓语是“应当依照有关规定穿着军服”。本项并入 a9-p0-root-22，不保留重复实例。 |
| 4 | `external-audit-ff8080816f3e98bd016f424db73c049c-a9-p0-root-22` | corrected | high | duty / 现役军人以及依照法律、法规和军队有关规定可以穿着军服的人员 / 依照有关规定穿着军服 / general | 义务主体包括现役军人及依法规、军队有关规定可以穿着军服的人员；原“人员”过泛，且“可以穿着军服”不是独立权限。 |
| 5 | `external-audit-ff8080816f3e98bd016f424db73c049c-a9-p1-root-23` | corrected | high | duty / 军队警备执勤人员 / 加强检查、纠察，及时纠正违法穿着军服的行为 / investigation | 检查、纠察和纠正违法穿着军服的主体是军队警备执勤人员，不是泛称人员。 |
| 6 | `external-audit-ff8080816f3e98bd016f424db73c049c-a9-p2-root-24` | corrected | high | duty / 影视制作和文艺演出单位的演艺人员 / 遵守军队关于军服穿着的规定 / execution | 义务主体是影视制作和文艺演出单位的演艺人员；条件只保留“因扮演军人角色需要穿着军服”，穿着行为阶段应为 execution 而非 investigation。 |
| 7 | `external-audit-ff8080816f3e98bd016f424db73c049c-a9-p2-root-25` | corrected | high | prohibition / 影视制作和文艺演出单位的演艺人员 / 损害军队和军人形象 / execution | 禁止主体及触发场景与 a9-p2-root-24 相同；原 actor=人员、stage=investigation 不准，条件不应重复主体。 |
| 8 | `external-audit-ff8080816f3e98bd016f424db73c049c-a9-p2-root-26` | corrected | high | prohibition / 影视制作和文艺演出单位的演艺人员 / 穿着军服 / execution | 主体承前句为影视制作和文艺演出单位的演艺人员；非拍摄、演出时是时间条件和 time_scope，阶段应为 execution，并继承前句主体语境。 |
| 9 | `external-audit-ff8080816f3e98bd016f424db73c049c-a10-p0-root-27` | confirmed_correct | high | prohibition / 未标明 / 买卖、出租或者擅自出借、赠送军服 / general（维持） | 第十条首句为一般禁止规范，主体未特指，actor=未标明、modality=prohibition、action、stage=general、空条件/例外/继承及引文均正确。 |
| 10 | `external-audit-ff8080816f3e98bd016f424db73c049c-a10-p1-root-28` | corrected | high | prohibition / 未标明 / 使用军服和中国人民解放军曾经装备的制式服装从事经营活动 / general | 本款是独立的一般禁止，不应继承第十条首款 a10-p0-root-27；清除错误继承，其余字段成立。 |
| 11 | `external-audit-ff8080816f3e98bd016f424db73c049c-a10-p2-root-29` | corrected | high | prohibition / 未标明 / 以“军需”、“军服”、“军品”等用语招揽顾客 / general | 本款是独立的一般禁止，不应串联继承 a10-p1-root-28；动作补回引号内完整用语，清除错误继承。 |
| 12 | `external-audit-ff8080816f3e98bd016f424db73c049c-a11-p0-root-30` | corrected | high | duty / 机关、团体、企业事业单位和其他组织 / 使制式服装及其标志服饰与军服有明显区别 / general | 义务主体是机关、团体、企业事业单位和其他组织，不是泛称组织；主体不应重复进入条件，动作补足“使制式服装及其标志服饰”对象。 |
| 13 | `external-audit-ff8080816f3e98bd016f424db73c049c-a11-p1-root-31` | corrected | high | prohibition / 未标明 / 生产、销售、购买和使用仿照军服样式、颜色制作的足以使公众视为军服的仿制品 / general | 本款禁止未限定主体，应为未标明；原条件错借上一款“机关、团体、企业事业单位和其他组织的制式服装及其标志服饰”，应删除。 |
| 14 | `external-audit-ff8080816f3e98bd016f424db73c049c-a12-p0-root-32` | corrected | high | penalty / 违反本条例规定的行为人 / 非法生产军服、军服专用材料，买卖军服、军服专用材料或者生产、销售军服仿制品 / execution | 处罚对象是违反条例的行为人，工商行政管理部门是处罚职权机关；原动作复述条号和全句、条件仅“有下列情形之一”。现将三项择一违法情形并入主干，扩展引文覆盖完整第一款，物品/罚款归 consequence。 |
| 15 | `external-audit-ff8080816f3e98bd016f424db73c049c-a12-p0-root-33` | corrected | high | penalty / 违反本条例规定的行为人 / 实施第十二条所列违法行为并违法经营数额巨大 / execution | “违法经营数额巨大”是加重处罚条件，不是动作；主体为违法经营者，吊销营业执照是 penalty 后果。应继承 a12-p0-root-32 的基础违法情形。 |
| 16 | `external-audit-ff8080816f3e98bd016f424db73c049c-a12-p0-root-34` | corrected | high | liability / 违反本条例规定的行为人 / 实施第十二条所列违法行为并构成犯罪 / general | 刑事责任主体是实施所列违法行为的人，不是工商行政管理部门；条件应保留基础违法情形与“构成犯罪”，追究刑责归 consequence，并继承 a12-p0-root-32。 |
| 17 | `external-audit-ff8080816f3e98bd016f424db73c049c-a12-p1-一-35` | rejected | high | 拒绝独立实例；去向见复核要点 | 第十二条第（一）项只是处罚主干的择一触发情形，没有独立动作或模态；已并入 a12-p0-root-32 的完整条件并扩展其引文。 |
| 18 | `external-audit-ff8080816f3e98bd016f424db73c049c-a12-p2-二-36` | rejected | high | 拒绝独立实例；去向见复核要点 | 第十二条第（二）项只是处罚主干的择一触发情形；已并入 a12-p0-root-32，不保留孤立 other 实例。 |
| 19 | `external-audit-ff8080816f3e98bd016f424db73c049c-a12-p3-三-37` | rejected | high | 拒绝独立实例；去向见复核要点 | 第十二条第（三）项只是处罚主干的择一触发情形；已并入 a12-p0-root-32，不保留孤立 other 实例。 |
| 20 | `external-audit-ff8080816f3e98bd016f424db73c049c-a12-p4-root-38` | corrected | high | permission / 工商行政管理部门 / 查封、扣押涉嫌物品 / investigation | 查封、扣押是工商行政管理部门的调查性强制权限，stage 应为 investigation；条件删除主体残留，仅保留发现涉嫌行为这一触发前提。 |
| 21 | `external-audit-ff8080816f3e98bd016f424db73c049c-a13-p0-root-39` | corrected | high | penalty / 军服承制企业 / 转让军服、军服专用材料生产合同或者生产技术规范，或者委托其他企业生产军服、军服专用材料；销售或者以其他方式转让未经改制、染色等处理的军服、军服专用材料残次品；未将军服生产中剩余的军服专用材料妥善保管、移交 / execution | 处罚对象是军服承制企业，工商部门是处罚机关；原动作复述条号、条件仅“有下列情形之一”。现将三项择一违法情形并入主干，扩展引文覆盖完整第一款，责令改正和罚款归 consequence。 |
| 22 | `external-audit-ff8080816f3e98bd016f424db73c049c-a13-p0-root-40` | corrected | high | penalty / 军服承制企业 / 实施第十三条所列违法行为且经责令改正拒不改正 / execution | 本项是拒不改正后的加重行政责任，不是程序规范；主体为军服承制企业，停业整顿归 consequence，并继承 a13-p0-root-39 的基础违法情形。 |
| 23 | `external-audit-ff8080816f3e98bd016f424db73c049c-a13-p1-一-41` | rejected | high | 拒绝独立实例；去向见复核要点 | 第十三条第（一）项只是处罚主干的择一触发情形；已并入 a13-p0-root-39 的完整条件并扩展其引文。 |
| 24 | `external-audit-ff8080816f3e98bd016f424db73c049c-a13-p2-二-42` | rejected | high | 拒绝独立实例；去向见复核要点 | 第十三条第（二）项只是处罚主干的择一触发情形；已并入 a13-p0-root-39，不保留孤立 other 实例。 |
| 25 | `external-audit-ff8080816f3e98bd016f424db73c049c-a13-p3-三-43` | rejected | high | 拒绝独立实例；去向见复核要点 | 第十三条第（三）项只是处罚主干的择一触发情形；已并入 a13-p0-root-39，不保留孤立 other 实例。 |
| 26 | `external-audit-ff8080816f3e98bd016f424db73c049c-a13-p4-root-44` | corrected | high | duty / 军队军需主管部门 / 将其从军服承制企业备选名录中除名 / execution | 义务主体是军队军需主管部门；条件“具有前款规定情形”指向第十三条第一款违法情形，不应混入主体。除名动作与不得再列入 prohibition 分由两项承载。 |
| 27 | `external-audit-ff8080816f3e98bd016f424db73c049c-a13-p4-root-45` | corrected | high | prohibition / 军队军需主管部门 / 将其再列入军服承制企业备选名录 / execution | “并不得再列入”的主语承前为军队军需主管部门，不是军服承制企业；条件指向第十三条第一款，应与除名义务并列而非错误标为企业义务。 |
| 28 | `external-audit-ff8080816f3e98bd016f424db73c049c-a14-p0-root-46` | corrected | high | liability / 军服承制企业的工作人员、军服承制或者承运企业的工作人员 / 泄露军服专用材料生产技术，或者泄露军服、军服专用材料生产、运输数量以及接收单位等涉及国家秘密的信息 / general | 责任主体是相应企业的工作人员，不是企业本身；动作应去除条号并保留两类泄露行为，构成犯罪为条件，追究刑责为 consequence。 |
| 29 | `external-audit-ff8080816f3e98bd016f424db73c049c-a15-p0-root-47` | corrected | high | penalty / 违反本条例规定的行为人 / 使用军服和中国人民解放军曾经装备的制式服装从事经营活动，或者以“军需”、“军服”、“军品”等用语招揽顾客 / execution | 处罚对象是违法经营者，工商行政管理部门是处罚机关；动作去除条号并保留两类择一行为，条件只保留违反条例，处罚内容归 consequence。 |
| 30 | `external-audit-ff8080816f3e98bd016f424db73c049c-a15-p0-root-48` | corrected | high | penalty / 违反本条例规定的行为人 / 违反第十五条规定且经责令改正拒不改正 / execution | 本项是拒不改正后的加重行政责任，不是一般程序；主体为违法经营者，停业整顿归 consequence，并继承 a15-p0-root-47。 |
| 31 | `external-audit-ff8080816f3e98bd016f424db73c049c-a16-p0-root-49` | corrected | high | penalty / 穿着军服或者军服仿制品冒充军人招摇撞骗的人 / 穿着军服或者军服仿制品冒充军人招摇撞骗 / execution | 这是治安管理处罚规范，modality 应为 penalty；主体是冒充军人招摇撞骗者，公安机关是处罚机关。动作去除条号，处罚归 consequence。 |
| 32 | `external-audit-ff8080816f3e98bd016f424db73c049c-a16-p0-root-50` | corrected | high | liability / 穿着军服或者军服仿制品冒充军人招摇撞骗的人 / 穿着军服或者军服仿制品冒充军人招摇撞骗并构成犯罪 / general | 刑事责任主体是招摇撞骗者，不是公安机关；条件应保留基础违法行为与构成犯罪，追究刑责归 consequence，并继承 a16-p0-root-49。 |
| 33 | `external-audit-ff8080816f3e98bd016f424db73c049c-a17-p0-root-51` | corrected | high | liability / 公务员和现役军人 / 滥用职权、玩忽职守、徇私舞弊 / general | 责任主体是公务员和现役军人，不是未标明；动作去除条号，军服管理工作为条件，依法处分归 consequence。 |
| 34 | `external-audit-ff8080816f3e98bd016f424db73c049c-a17-p0-root-52` | corrected | high | liability / 公务员和现役军人 / 在军服管理工作中滥用职权、玩忽职守、徇私舞弊并构成犯罪 / general | 刑事责任主体承前为公务员和现役军人；条件应保留管理场景与构成犯罪，不能把处分后果重复作为条件，并继承 a17-p0-root-51。 |
| 35 | `external-audit-ff8080816f3e98bd016f424db73c049c-a17-p1-root-53` | corrected | high | liability / 现役军人 / 出租或者擅自出借、赠送军服 / general | 这是现役军人出租、擅自出借、赠送军服的纪律责任，不是程序规范；主体明确，处分依据和后果归 consequence。原继承 a17-p0-root-52 属于不同触发行为，应清除。 |
| 36 | `external-audit-ff8080816f3e98bd016f424db73c049c-a18-p0-root-54` | corrected | high | power / 省军区(卫戍区、警备区)或者军分区(警备区)军需主管部门 / 对公安机关、工商行政管理部门查获的军服仿制品的认定争议进行鉴定 / investigation | 鉴定主体是省军区或者军分区军需主管部门，公安机关、工商行政管理部门只是查获机关；动作去除条号，认定争议为条件，阶段为 investigation。 |
| 37 | `external-audit-ff8080816f3e98bd016f424db73c049c-a18-p1-root-55` | corrected | high | duty / 公安机关、工商行政管理部门 / 将军服、军服专用材料移交省军区(卫戍区、警备区)或者军分区(警备区)军需主管部门 / execution | 移交义务主体包括公安机关和工商行政管理部门，不能仅标公安机关；动作补回移交对象和接收机关。 |
| 38 | `external-audit-ff8080816f3e98bd016f424db73c049c-a18-p1-root-56` | corrected | high | duty / 公安机关、工商行政管理部门 / 按照国家有关规定处理军服仿制品 / execution | 处理义务主体包括公安机关和工商行政管理部门；动作补足“军服仿制品”对象，条件保留依法没收范围。 |
| 39 | `external-audit-ff8080816f3e98bd016f424db73c049c-a19-p0-root-57` | corrected | high | applicability / 中国人民武装警察部队 / 参照本条例执行 / general | 本条是参照适用/适用范围规范，不是 other；主体为中国人民武装警察部队，动作去除条号，条件保留现行装备制式服装及标志服饰的管理范围。 |
| 40 | `external-audit-ff8080816f3e98bd016f424db73c049c-a20-p0-root-58` | corrected | high | effect / 未标明 / 本条例自2009年3月1日起施行 / general | 施行日期是法律生效效果，不是 other；动作去除条号，time_scope 应保留完整起算日期，不能拆成“2009年\|3月\|1日”。 |
| 41 | `external-audit-ff80808171e9e18101727e5543627f52-a1-p0-root-1` | corrected | high | purpose / 全国人民代表大会常务委员会 / 制定本法 / general | 立法主体是全国人民代表大会常务委员会，不是未标明；立法目的不是适用条件，action_key 应只保留“制定本法”，目的全文留 action_text。 |
| 42 | `external-audit-ff80808171e9e18101727e5543627f52-a2-p0-root-2` | corrected | high | applicability / 从事森林、林木保护、培育、利用和经营管理活动的主体 / 适用本法 / general | 本条是法的适用范围规则，不是程序规范；主体为从事列举活动者，领域与活动范围应进入 conditions，动作去除条号。 |
| 43 | `external-audit-ff80808171e9e18101727e5543627f52-a3-p0-root-3` | corrected | medium | duty / 保护、培育、利用森林资源的主体 / 尊重自然、顺应自然，坚持生态优先、保护优先、保育结合、可持续发展的原则 / general | 本条设定保护、培育、利用森林资源的原则义务；原 actor=未标明过泛，按行为范围补足主体，medium 仅表示条文未明示具体主体类型。 |
| 44 | `external-audit-ff80808171e9e18101727e5543627f52-a4-p0-root-4` | corrected | high | duty / 国家 / 实行森林资源保护发展目标责任制和考核评价制度 / general | “国家实行”是制度设立职责，不是 other；动作去除条号，条件保持为空。 |
| 45 | `external-audit-ff80808171e9e18101727e5543627f52-a4-p0-root-5` | corrected | high | duty / 上级人民政府 / 对下级人民政府完成森林资源保护发展目标和森林防火、重大林业有害生物防治工作的情况进行考核，并公开考核结果 / review | 主体是上级人民政府，不是泛称政府；考核与公开是法定职责，stage 应为 review，整句不应重复作为条件。 |
| 46 | `external-audit-ff80808171e9e18101727e5543627f52-a4-p1-root-6` | corrected | high | permission / 地方人民政府 / 根据本行政区域森林资源保护发展的需要，建立林长制 / general | 权限主体是地方人民政府；原条件错抄上一款考核内容，应改为本句“根据本行政区域森林资源保护发展的需要”。 |
| 47 | `external-audit-ff80808171e9e18101727e5543627f52-a5-p0-root-7` | corrected | high | duty / 国家 / 采取财政、税收、金融等方面的措施，支持森林资源保护发展 / general | 国家采取措施支持森林资源保护发展是职责，不是 other；动作去除条号，整句自指条件应删除。 |
| 48 | `external-audit-ff80808171e9e18101727e5543627f52-a5-p0-root-8` | corrected | high | duty / 各级人民政府 / 保障森林生态保护修复的投入，促进林业发展 / general | 主体是各级人民政府，不是泛称政府；原条件错抄上一句国家支持措施，应删除，本条为独立投入保障义务。 |
| 49 | `external-audit-ff80808171e9e18101727e5543627f52-a6-p0-root-9` | corrected | high | duty / 国家 / 对公益林和商品林实行分类经营管理，突出主导功能，发挥多种功能，实现森林资源永续利用 / general | 分类经营管理是国家的法定职责，不是 other；动作去除条号，目标性前提应进入 conditions，整句自指条件删除。 |
| 50 | `external-audit-ff80808171e9e18101727e5543627f52-a7-p0-root-10` | corrected | high | duty / 国家 / 建立森林生态效益补偿制度，加大公益林保护支持力度，完善重点生态功能区转移支付政策，指导受益地区和森林生态保护地区人民政府通过协商等方式进行生态效益补偿 / general | 本条设定国家建立补偿制度及配套职责，不是 other；动作去除条号并保留四项复合职责。 |
| 51 | `external-audit-ff80808171e9e18101727e5543627f52-a8-p0-root-11` | corrected | high | permission / 国务院和省、自治区、直辖市人民政府 / 对民族自治地方的森林保护和林业发展实行更加优惠的政策 / general | 权限主体和动作正确，但“依照国家对民族自治地方自治权的规定”是权限行使条件，应移入 conditions，不能只藏在动作中。 |
| 52 | `external-audit-ff80808171e9e18101727e5543627f52-a9-p0-root-12` | corrected | high | power / 国务院林业主管部门 / 主管全国林业工作 / general | 国务院林业主管部门是全国林业工作的法定主管机关，不是国务院本身；模态应为 power，动作去除条号。 |
| 53 | `external-audit-ff80808171e9e18101727e5543627f52-a9-p0-root-13` | corrected | high | power / 县级以上地方人民政府林业主管部门 / 主管本行政区域的林业工作 / general | 主体是县级以上地方人民政府林业主管部门，不是县级以上人民政府；法定主管职权应为 power，辖区范围进入条件。 |
| 54 | `external-audit-ff80808171e9e18101727e5543627f52-a9-p1-root-14` | corrected | high | permission / 乡镇人民政府 / 确定相关机构或者设置专职、兼职人员承担林业相关工作 / general | 权限主体是乡镇人民政府；原条件错抄上一款林业主管部门主管职责，应删除。 |
| 55 | `external-audit-ff80808171e9e18101727e5543627f52-a10-p0-root-15` | corrected | high | duty / 公民 / 植树造林、保护森林 / general | “公民应尽的义务”表明 modality 应为 duty，不是 other；动作去除条号和义务复述，条件删除整句自指。 |
| 56 | `external-audit-ff80808171e9e18101727e5543627f52-a10-p0-root-16` | corrected | high | duty / 各级人民政府 / 组织开展全民义务植树活动 / general | 主体是各级人民政府，不是泛称政府；原条件错抄公民义务句，应删除，本条是独立组织义务。 |
| 57 | `external-audit-ff80808171e9e18101727e5543627f52-a10-p1-root-17` | corrected | high | definition / 植树节 / 每年三月十二日为植树节 / general | 本条确定植树节的法定日期，属于定义/口径规则，不是政府行为；主体应为植树节，时间完整进入 time_scope，清除错误继承条件。 |
| 58 | `external-audit-ff80808171e9e18101727e5543627f52-a11-p0-root-18` | corrected | high | duty / 国家 / 采取措施，鼓励和支持林业科学研究，推广先进适用的林业技术，提高林业科学技术水平 / general | 国家采取措施鼓励科研、推广技术是法定职责，不是程序规范；动作去除条号，整句自指条件删除。 |
| 59 | `external-audit-ff80808171e9e18101727e5543627f52-a12-p0-root-19` | corrected | high | duty / 各级人民政府 / 加强森林资源保护的宣传教育和知识普及工作，鼓励和支持基层群众性自治组织、新闻媒体、林业企业事业单位、志愿者等开展森林资源保护宣传活动 / general | 主体是各级人民政府，不是泛称政府；动作补回标点并保持完整，其他字段成立。 |
| 60 | `external-audit-ff80808171e9e18101727e5543627f52-a12-p1-root-20` | corrected | high | duty / 教育行政部门、学校 / 对学生进行森林资源保护教育 / general | 义务主体包括教育行政部门和学校，不能仅标部门；动作、阶段和空条件正确。 |
| 61 | `external-audit-ff80808171e9e18101727e5543627f52-a13-p0-root-21` | corrected | medium | duty / 未标明 / 按照国家有关规定给予表彰、奖励 / general | 组织或者个人是表彰奖励的受益对象，不是实施表彰奖励的主体；条文未明示实施机关，actor 保留未标明，成绩显著和受益对象进入条件。 |
| 62 | `external-audit-ff80808171e9e18101727e5543627f52-a14-p0-root-22` | corrected | high | effect / 森林资源 / 属于国家所有 / general | 本条是森林资源所有权的法律效果，不是一般 other；主体应为森林资源，动作只保留“属于国家所有”，完整但书进入 exceptions，主规则 priority 不应标 exception。 |
| 63 | `external-audit-ff80808171e9e18101727e5543627f52-a14-p1-root-23` | corrected | high | power / 国务院 / 代表国家行使国家所有的森林资源的所有权 / general | 国务院代表国家行使国有森林资源所有权是法定权力，不是国家对自身的 right；动作补足所有权客体，原残片条件删除。 |
| 64 | `external-audit-ff80808171e9e18101727e5543627f52-a14-p1-root-24` | corrected | high | permission / 国务院 / 授权国务院自然资源主管部门统一履行国有森林资源所有者职责 / general | 授权主体和动作正确，但 stage 应为 general 而非 execution；原残片条件删除，并继承 a14-p1-root-23 的国有森林资源所有权语境。 |
| 65 | `external-audit-ff80808171e9e18101727e5543627f52-a15-p0-root-25` | corrected | high | duty / 不动产登记机构 / 统一登记造册林地和林地上的森林、林木的所有权、使用权，并核发证书 / execution | 登记义务主体是不动产登记机构，不是未标明；动作补足所有权、使用权及核发证书，阶段为 execution，原残片条件删除。 |
| 66 | `external-audit-ff80808171e9e18101727e5543627f52-a15-p0-root-26` | corrected | high | duty / 国务院自然资源主管部门 / 负责登记国务院确定的国家重点林区的森林、林木和林地 / execution | 登记主体是国务院自然资源主管部门，不是国务院；动作去除条号并保留登记对象，重点林区为条件，并继承 a15-p0-root-25 的登记制度。 |
| 67 | `external-audit-ff80808171e9e18101727e5543627f52-a15-p1-root-27` | corrected | high | prohibition / 任何组织和个人 / 侵犯森林、林木、林地的所有者和使用者的合法权益 / general | 禁止主体是任何组织和个人，不是个人；动作补足合法权益客体，条件删除主体残留。 |
| 68 | `external-audit-ff80808171e9e18101727e5543627f52-a15-p2-root-28` | corrected | high | duty / 森林、林木、林地的所有者和使用者 / 依法保护和合理利用森林、林木、林地 / execution | 主体是所有者和使用者，不是个人；保护、合理利用属于经营管理执行阶段，主体不应重复进入条件。 |
| 69 | `external-audit-ff80808171e9e18101727e5543627f52-a15-p2-root-29` | corrected | high | prohibition / 森林、林木、林地的所有者和使用者 / 非法改变林地用途和毁坏森林、林木、林地 / execution | 禁止主体是所有者和使用者，不是个人；阶段应为 execution，主体不应重复进入条件。 |
| 70 | `external-audit-ff80808171e9e18101727e5543627f52-a16-p0-root-30` | corrected | high | permission / 国家 / 依法确定给林业经营者使用国家所有的林地和林地上的森林、林木 / general | 权限主体是国家，动作补足确定使用的客体；原条件重复主体/客体，改为保留国家所有范围。 |
| 71 | `external-audit-ff80808171e9e18101727e5543627f52-a16-p0-root-31` | corrected | high | permission / 林业经营者 / 转让、出租、作价出资等 / execution | 权限主体是林业经营者；条件应分别保留依法取得使用权和经批准，阶段为 execution，并继承 a16-p0-root-30 的使用权确定语境。 |
| 72 | `external-audit-ff80808171e9e18101727e5543627f52-a16-p0-root-32` | corrected | high | duty / 国务院 / 制定具体办法 / general | “具体办法由国务院制定”是规范制定职责，不是 other；动作只保留制定，条件指向前款使用权处置事项，并继承 a16-p0-root-31。 |
| 73 | `external-audit-ff80808171e9e18101727e5543627f52-a16-p1-root-33` | corrected | high | duty / 林业经营者 / 履行保护、培育森林资源的义务，保证国有森林资源稳定增长，提高森林生态功能 / execution | 主体是林业经营者，不是泛称经营者；动作补回标点，条件删除主体重复，阶段 execution 正确。 |
| 74 | `external-audit-ff80808171e9e18101727e5543627f52-a17-p0-root-34` | corrected | high | right / 承包方 / 享有林地承包经营权和承包林地上的林木所有权 / general | 原实例只抽取但书且把国家误作主体。应恢复主干承包方权利，保留承包经营条件，将“合同另有约定的从其约定”完整纳入 exceptions。 |
| 75 | `external-audit-ff80808171e9e18101727e5543627f52-a17-p0-root-35` | corrected | high | permission / 承包方 / 依法采取出租（转包）、入股、转让等方式流转林地经营权、林木所有权和使用权 / execution | 权限主体是承包方，不是国家；动作补足“林木所有权和使用权”，不得截成“林木所”；阶段为 execution，并继承 a17-p0-root-34。 |
| 76 | `external-audit-ff80808171e9e18101727e5543627f52-a17-p0-root-36` | rejected | high | 拒绝独立实例；去向见复核要点 | “和使用权”只是 a17-p0-root-35 流转客体的尾部残片，没有独立谓语或模态；已并入 a17-p0-root-35 的完整动作。 |
| 77 | `external-audit-ff80808171e9e18101727e5543627f52-a18-p0-root-37` | corrected | high | duty / 农村集体经济组织 / 统一经营未实行承包经营的集体林地以及林地上的林木 / execution | 主体是农村集体经济组织，不是泛称组织；统一经营是职责，动作去除条号，条件只保留未承包经营的客体范围。 |
| 78 | `external-audit-ff80808171e9e18101727e5543627f52-a18-p0-root-38` | corrected | high | permission / 农村集体经济组织 / 通过招标、拍卖、公开协商等方式依法流转林地经营权、林木所有权和使用权 / decision | 主体承前为农村集体经济组织；同意与公示是累积条件，动作补足“林木所有权和使用权”，不得截成“林木所”；流转决策阶段为 decision。 |
| 79 | `external-audit-ff80808171e9e18101727e5543627f52-a18-p0-root-39` | rejected | high | 拒绝独立实例；去向见复核要点 | “和使用权”只是 a18-p0-root-38 流转客体的尾部残片；已并入该条完整动作，不独立成 right。 |
| 80 | `external-audit-ff80808171e9e18101727e5543627f52-a19-p0-root-40` | corrected | medium | duty / 集体林地经营权流转双方 / 签订书面合同 / execution | 条文省略主语，但合同签订义务在语境上由集体林地经营权流转双方承担；actor 由未标明补为流转双方，medium 表示主体为语境推定。 |
| 81 | `external-audit-ff80808171e9e18101727e5543627f52-a19-p0-root-41` | corrected | high | definition / 林地经营权流转合同 / 一般包括流转双方的权利义务、流转期限、流转价款及支付方式、流转期限届满林地上的林木和固定生产设施的处置、违约责任等内容 / general | 定义主体是林地经营权流转合同，不是未标明；定义全文不应重复作为条件，继承 a19-p0-root-40 的书面合同语境。 |
| 82 | `external-audit-ff80808171e9e18101727e5543627f52-a19-p1-root-42` | corrected | high | right / 发包方或者承包方 / 收回林地经营权 / execution | 权利主体是发包方或者承包方，不是法律；两项触发条件应分别保留，阶段为 execution，并继承流转合同语境。 |
| 83 | `external-audit-ff80808171e9e18101727e5543627f52-a20-p0-root-43` | corrected | high | duty / 营造单位 / 管护国有企业事业单位、机关、团体、部队营造的林木，并按照国家规定支配林木收益 / execution | 义务主体是营造单位，不是企业；管护和支配收益是法定职责，动作去除条号并保留完整客体。 |
| 84 | `external-audit-ff80808171e9e18101727e5543627f52-a20-p1-root-44` | corrected | high | effect / 农村居民 / 对在房前屋后、自留地、自留山种植的林木享有所有权 / general | 本条是林木所有权归属的法律效果，不是其他；主体为农村居民，动作改为完整所有权表述，条件保留种植范围。 |
| 85 | `external-audit-ff80808171e9e18101727e5543627f52-a20-p1-root-45` | corrected | high | effect / 城镇居民 / 对在自有房屋的庭院内种植的林木享有所有权 / general | 本条是林木所有权归属的法律效果；主体为城镇居民，动作改为完整所有权表述，条件保留自有房屋庭院范围。 |
| 86 | `external-audit-ff80808171e9e18101727e5543627f52-a20-p2-root-46` | corrected | high | effect / 承包的集体或者个人 / 对承包营造的林木享有所有权 / general | 本条主规则是承包集体或者个人取得林木所有权，原 actor=个人不完整；将同段“合同另有约定的从其约定”纳入 exceptions，并扩展引文覆盖完整第二款。 |
| 87 | `external-audit-ff80808171e9e18101727e5543627f52-a20-p2-root-47` | rejected | high | 拒绝独立实例；去向见复核要点 | “合同另有约定的从其约定”是 a20-p2-root-46 所有权主规则的但书例外，不是独立 other 规范；已并入 a20-p2-root-46 的 exceptions 并扩展其引文。 |
| 88 | `external-audit-ff80808171e9e18101727e5543627f52-a20-p3-root-48` | corrected | high | effect / 营造者 / 依法对营造的林木享有所有权并享有林木收益 / general | 主体应为营造者，不是泛称组织；动作补回“其他”并保留所有权和收益，将同段合同但书纳入 exceptions，扩展引文覆盖完整第四款。 |
| 89 | `external-audit-ff80808171e9e18101727e5543627f52-a20-p3-root-49` | rejected | high | 拒绝独立实例；去向见复核要点 | “合同另有约定的从其约定”是 a20-p3-root-48 所有权和收益主规则的但书例外；已并入该条 exceptions，不独立成 other。 |
| 90 | `external-audit-ff80808171e9e18101727e5543627f52-a21-p0-root-50` | corrected | medium | duty / 征收、征用林地、林木的机关 / 依照《中华人民共和国土地管理法》等法律、行政法规的规定办理审批手续，并给予公平、合理的补偿 / execution | 条文省略义务主体，但审批和补偿义务属于实施征收、征用的机关；actor 作语境推定，两项前提分别保留，阶段为 execution。 |
| 91 | `external-audit-ff80808171e9e18101727e5543627f52-a22-p0-root-51` | corrected | high | power / 县级以上人民政府 / 依法处理单位之间发生的林木、林地所有权和使用权争议 / decision | 处理争议的主体是县级以上人民政府，不是未标明；这是法定处理职权，模态应为 power，动作补足完整争议对象，阶段为 decision。 |
| 92 | `external-audit-ff80808171e9e18101727e5543627f52-a22-p1-root-52` | corrected | high | power / 乡镇人民政府或者县级以上人民政府 / 依法处理个人之间、个人与单位之间发生的林木所有权和林地使用权争议 / decision | 处理主体是乡镇人民政府或者县级以上人民政府，不是个人；模态应为 power，动作补足争议对象，阶段为 decision。 |
| 93 | `external-audit-ff80808171e9e18101727e5543627f52-a22-p2-root-53` | corrected | high | permission / 当事人 / 自接到处理决定通知之日起三十日内，向人民法院起诉 / review | 起诉权限主体是当事人，动作正确；阶段应为 review 而非 service，三十日起算点完整进入 time_scope，并继承两类人民政府处理决定规则。 |
| 94 | `external-audit-ff80808171e9e18101727e5543627f52-a22-p3-root-54` | corrected | high | prohibition / 当事人任何一方 / 砍伐有争议的林木或者改变林地现状 / review | 主体是当事人任何一方；争议解决前为时间条件，三类正当需要应完整进入 exceptions，不能混在条件中。阶段由 service 改为争议解决 review。 |
| 95 | `external-audit-ff80808171e9e18101727e5543627f52-a23-p0-root-55` | corrected | high | duty / 县级以上人民政府 / 将森林资源保护和林业发展纳入国民经济和社会发展规划 / general | 主体是县级以上人民政府，不是泛称政府；动作、阶段、空条件和空例外均正确。 |
| 96 | `external-audit-ff80808171e9e18101727e5543627f52-a24-p0-root-56` | corrected | high | duty / 县级以上人民政府 / 落实国土空间开发保护要求，合理规划森林资源保护利用结构和布局，制定森林资源保护发展目标，提高森林覆盖率、森林蓄积量，提升森林生态系统质量和稳定性 / general | 主体是县级以上人民政府，不是泛称政府；动作补回标点，保持复合职责完整。 |
| 97 | `external-audit-ff80808171e9e18101727e5543627f52-a25-p0-root-57` | corrected | high | duty / 县级以上人民政府林业主管部门 / 根据森林资源保护发展目标，编制林业发展规划 / general | 主体是县级以上人民政府林业主管部门，不是泛称部门；规划依据应进入 conditions，动作去除依据短语后保留编制行为。 |
| 98 | `external-audit-ff80808171e9e18101727e5543627f52-a25-p0-root-58` | corrected | high | duty / 下级林业主管部门 / 依据上级林业发展规划编制下级林业发展规划 / general | 原 actor=部门过泛且动作以规划作主语；应为下级林业主管部门依据上级规划编制下级规划，模态为 duty，并继承 a25-p0-root-57。 |
| 99 | `external-audit-ff80808171e9e18101727e5543627f52-a26-p0-root-59` | corrected | high | permission / 县级以上人民政府林业主管部门 / 结合本地实际，编制林地保护利用、造林绿化、森林经营、天然林保护等相关专项规划 / general | 权限主体是县级以上人民政府林业主管部门，不是泛称部门；“结合本地实际”为权限条件，动作补回标点。 |
| 100 | `external-audit-ff80808171e9e18101727e5543627f52-a27-p0-root-60` | corrected | high | duty / 国家 / 建立森林资源调查监测制度，对全国森林资源现状及变化情况进行调查、监测和评价，并定期公布 / investigation | 国家建立调查监测制度并调查、评价、公布是法定职责，不是 other；动作去除条号，调查监测阶段 investigation 正确，定期公布进入 time_scope。 |

## 八、校验与边界

- JSONL 共100行，`norm_id` 与输入100/100一一对应、顺序一致且无重复；每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 88 个 corrected 行均含完整 template/applicability；confirmed_correct 与 rejected 行的修正模板、适用性、引文和继承均为 null。
- 所有 corrected_template.id 唯一；template 与 applicability 的 actor_role、stage、priority 一致；conditions/exceptions 均带 text/polarity/scope。
- 所有 corrected_quote 均为对应 normalized 条文连续子串；仅军服 `root-32/39`、森林法 `root-46/48` 因合并清单/但书扩展引文，其余为 null。
- 所有 corrected_inherited_from 目标均存在于 inventory、无自引用且不指向被拒实例；独立禁止的旧串联继承已显式清空。
- 原引文100/100逐字准确；本片无表格 metadata 修正。official_url 均取自 normalized 元数据的国家法律法规数据库详情页。
- 本轮只复核分配的100个实例，不推断全库缺陷率；未修改 inventory、黄金集、源码、normalized 原文或其他报告。

## 九、置信度说明

高置信度 96 条，中置信度 4 条，低置信度 0 条。中置信度仅用于条文省略主体的语境推定；所有模态、动作、条件、例外、时限和继承均有现行条文直接支持。
