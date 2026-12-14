# norm-c172 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c172.jsonl` 全部 **100** 个唯一实例，覆盖《中华人民共和国保险法》第74—110条。
- 原文依据：逐条读取 `data/normalized/external-audit-2c909fdd678bf17901678bf7c4060811.json` 对应条文，并逐条比对 `data/semantic/inventory_v2.json` 的 template、applicability、span、inherited_from 与 table。
- 专家材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。两项 major 分别针对劳动合同法、立法法，本片无直接重叠；本片仍复现“法源/规制对象冒充主体、动作残片、条件丢失、错误继承、但书自指”等同类问题，按“主体＋触发条件＋动作/后果＋阶段＋例外”口径重建。
- 引文与表格：100/100 原 quote 均为对应条文连续原文，与 inventory span.quote 一致，故 `corrected_quote` 均为 null；100条均为 `region=main`、`table={}`，无表格或附件元数据错误。本片无 skipped_fragments 恢复问题。
- 官方文本来源：国家法律法规数据库 <https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7c4060811>。未使用二手来源，未猜造法条或 URL。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 14 |
| corrected | 83 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

| confidence | 数量 |
|---|---:|
| high | 90 |
| medium | 10 |
| low | 0 |

修正字段分布（仅统计 corrected 行，同一实例可涉及多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 38 |
| actor_role | 81 |
| action_key | 61 |
| stage | 4 |
| conditions | 76 |
| exceptions | 5 |
| time_scope | 8 |
| inherited_from | 37 |
| consequence | 2 |
| priority | 1 |

## 三、主要缺陷与处理

1. **主体错绑**：第74—75、80—82、88、91、98、100、106—107条的“机构/公司/人员/国务院/银行/行政法规”等泛称或法源、规制对象，分别改为保险公司、外国保险机构、具体任职禁止人员、保险监督管理机构、破产管理人、基金管理机构、国务院有关机关等。
2. **模态错置**：第74条第二款法人资格/责任、第78条许可证失效改为 effect；第82条两项任职禁止、第87条两项期限禁止、第95条业务范围限制、第97条保证金禁用、第101—103条限额规则按 prohibition 重建；第81、98、100、106、107条的“由……制定/规定”改为 right。
3. **条件与例外**：第75条四项材料、第82条两项禁止、第84条八项批准、第91条四项清偿顺位、第96条两项再保险、第100条两项基金救济、第106条四项资金形式均补足主干条件与继承；第89条解散但书、第95条兼营例外、第97条清算动用例外、第94条公司法补充适用例外分别进入 exceptions。
4. **错误继承清除**：第89条第三款不再继承人寿公司禁止解散条件；第95条第五款不再继承财产保险例外；第101条补救义务回指差额低于规定数额；第103条再保险义务回指危险单位限额；第107条第二款不再继承保险公司设立资产管理公司的批准条件。
5. **拒绝与合并**：root-279 与 root-278 同 span 同 quote，属重复实例，拒绝并并入 root-278；root-290 是纯清单标题，拒绝独立成例；root-309 仅为“国务院规定的其他情形”开放条件，拒绝并并入 root-306。
6. **期间与文本边界**：第76条决定期间补为“自受理之日起六十日内”；第87条两档分别补为保险合同终止日起不少于五年/十年。条文仅规定“一年以下”和“超过一年”，恰好一年未覆盖，本轮不类推补造。

## 四、需工程修复清单

### P0：规则身份、主体与继承

- 按 JSONL 的 `corrected_template.id` 重建模板；不得复用含错误主体、动作或条件的旧模板键。
- 对第75、82、84、91、96、100、106条的清单项应用修正后的 modality、actor、action_key 与 `corrected_inherited_from`，禁止把项号、银行、国务院、行政法规等当作主体。
- 应用第89、95、97、94条的 exceptions；主规则 priority 仅在第95条财产保险例外权限保留 `exception`，其余主规则恢复空值。
- 删除 root-279 重复实例；root-290、root-309 不生成独立规范，其内容已分别并入 root-291—293 与 root-306。不得让任何保留实例继承被拒实例。
- 全部 corrected 行的 conditions/exceptions scope 均指向 inventory 实际 span；跨句条件指向来源实例，落库时保留多来源 scope。

### P1：拆分与表示边界

- 第74条第二款可拆为“分支机构无法人资格”与“民事责任由保险公司承担”两个 effect；本行用复合 actor/action 完整承载。
- 第85条可拆为聘用专业人员、建立精算报告制度、建立合规报告制度三项 duty；第105条可拆为办理再保险、审慎选择再保险接受人两项 duty。现有复合动作已完整保留。
- 第91条清偿顺位已有四个分项，工程层应保持顺位元数据；root-278 的重复实例不得恢复。
- 第95条禁止兼营与财产保险例外权限已拆分；第97条提取存入义务与保证金禁用已拆分；第86条如实记录与禁止虚假记载已拆分。
- 第87条“恰好一年”属于条文未覆盖区间，应作为立法文本边界记录，不得自动归入五年或十年档。

## 五、需仲裁清单

- `needs_legal_review=0`：100条均可依仓内现行条文确定规范含义。
- medium 仅用于条文未具名的执行主体补足：第91条破产清偿程序补足“破产管理人”（root-277—284），第100条基金管理和使用补足“保险保障基金管理机构”（root-306—308）。这是建模口径，不是实体法疑义；若 schema 要求严格字面主体，可统一改为“未标明”，但不得回退为“公司/机构/国务院”等错误主体。
- 第94条采用 `other` 表示公司法补充适用的冲突/适用规则，因为现有 modality 枚举无 applicability；如后续扩充枚举，可迁移为专门的 applicability 类型。

## 六、逐条裁决

| # | norm_id | 条 | verdict | confidence | 修正后模态/主体/动作或拒绝理由 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf7c4060811-a74-p0-root-233` | 74 | corrected | high | duty / 保险公司 / 经保险监督管理机构批准 |
| 2 | `external-audit-2c909fdd678bf17901678bf7c4060811-a74-p1-root-234` | 74 | corrected | high | effect / 保险公司分支机构、保险公司 / 不具有法人资格，其民事责任由保险公司承担 |
| 3 | `external-audit-2c909fdd678bf17901678bf7c4060811-a75-p0-root-235` | 75 | corrected | high | duty / 保险公司 / 向保险监督管理机构提出书面申请，并提交下列材料 |
| 4 | `external-audit-2c909fdd678bf17901678bf7c4060811-a75-p1-一-236` | 75 | corrected | high | duty / 保险公司 / 提交设立申请书 |
| 5 | `external-audit-2c909fdd678bf17901678bf7c4060811-a75-p2-二-237` | 75 | corrected | high | duty / 保险公司 / 提交拟设机构三年业务发展规划和市场分析材料 |
| 6 | `external-audit-2c909fdd678bf17901678bf7c4060811-a75-p3-三-238` | 75 | corrected | high | duty / 保险公司 / 提交拟任高级管理人员的简历及相关证明材料 |
| 7 | `external-audit-2c909fdd678bf17901678bf7c4060811-a75-p4-四-239` | 75 | corrected | high | duty / 保险公司 / 提交国务院保险监督管理机构规定的其他材料 |
| 8 | `external-audit-2c909fdd678bf17901678bf7c4060811-a76-p0-root-240` | 76 | corrected | high | duty / 保险监督管理机构 / 对保险公司设立分支机构的申请进行审查，并自受理之日起六十日内作出批准或者不批准的决定 |
| 9 | `external-audit-2c909fdd678bf17901678bf7c4060811-a76-p0-root-241` | 76 | corrected | high | procedure / 保险监督管理机构 / 颁发分支机构经营保险业务许可证 |
| 10 | `external-audit-2c909fdd678bf17901678bf7c4060811-a76-p0-root-242` | 76 | corrected | high | duty / 保险监督管理机构 / 书面通知申请人并说明理由 |
| 11 | `external-audit-2c909fdd678bf17901678bf7c4060811-a77-p0-root-243` | 77 | corrected | high | procedure / 经批准设立的保险公司及其分支机构 / 凭经营保险业务许可证向工商行政管理机关办理登记，领取营业执照 |
| 12 | `external-audit-2c909fdd678bf17901678bf7c4060811-a78-p0-root-244` | 78 | corrected | high | effect / 保险公司及其分支机构 / 经营保险业务许可证失效 |
| 13 | `external-audit-2c909fdd678bf17901678bf7c4060811-a79-p0-root-245` | 79 | corrected | high | duty / 保险公司 / 经国务院保险监督管理机构批准 |
| 14 | `external-audit-2c909fdd678bf17901678bf7c4060811-a80-p0-root-246` | 80 | corrected | high | duty / 外国保险机构 / 经国务院保险监督管理机构批准 |
| 15 | `external-audit-2c909fdd678bf17901678bf7c4060811-a80-p0-root-247` | 80 | corrected | high | prohibition / 外国保险机构在中华人民共和国境内设立的代表机构 / 从事保险经营活动 |
| 16 | `external-audit-2c909fdd678bf17901678bf7c4060811-a81-p0-root-248` | 81 | corrected | high | duty / 保险公司的董事、监事和高级管理人员 / 品行良好，熟悉与保险相关的法律、行政法规，具有履行职责所需的经营管理能力，并在任职前取得保险监督管理机构核准的任职资格 |
| 17 | `external-audit-2c909fdd678bf17901678bf7c4060811-a81-p1-root-249` | 81 | corrected | high | right / 国务院保险监督管理机构 / 规定保险公司高级管理人员的范围 |
| 18 | `external-audit-2c909fdd678bf17901678bf7c4060811-a82-p0-root-250` | 82 | corrected | high | prohibition / 有《中华人民共和国公司法》第一百四十六条规定的情形或者下列情形之一的人员 / 担任保险公司的董事、监事、高级管理人员 |
| 19 | `external-audit-2c909fdd678bf17901678bf7c4060811-a82-p1-一-251` | 82 | corrected | high | prohibition / 因违法行为或者违纪行为被金融监督管理机构取消任职资格的金融机构的董事、监事、高级管理人员 / 担任保险公司的董事、监事、高级管理人员 |
| 20 | `external-audit-2c909fdd678bf17901678bf7c4060811-a82-p2-二-252` | 82 | corrected | high | prohibition / 因违法行为或者违纪行为被吊销执业资格的律师、注册会计师或者资产评估机构、验证机构等机构的专业人员 / 担任保险公司的董事、监事、高级管理人员 |
| 21 | `external-audit-2c909fdd678bf17901678bf7c4060811-a83-p0-root-253` | 83 | corrected | high | liability / 保险公司的董事、监事、高级管理人员 / 执行公司职务时违反法律、行政法规或者公司章程的规定并给公司造成损失 |
| 22 | `external-audit-2c909fdd678bf17901678bf7c4060811-a84-p0-root-254` | 84 | confirmed_correct | high | 维持原实例 |
| 23 | `external-audit-2c909fdd678bf17901678bf7c4060811-a84-p1-一-255` | 84 | corrected | high | duty / 保险公司 / 经保险监督管理机构批准变更名称 |
| 24 | `external-audit-2c909fdd678bf17901678bf7c4060811-a84-p2-二-256` | 84 | corrected | high | duty / 保险公司 / 经保险监督管理机构批准变更注册资本 |
| 25 | `external-audit-2c909fdd678bf17901678bf7c4060811-a84-p3-三-257` | 84 | corrected | high | duty / 保险公司 / 经保险监督管理机构批准变更公司或者分支机构的营业场所 |
| 26 | `external-audit-2c909fdd678bf17901678bf7c4060811-a84-p4-四-258` | 84 | corrected | high | duty / 保险公司 / 经保险监督管理机构批准撤销分支机构 |
| 27 | `external-audit-2c909fdd678bf17901678bf7c4060811-a84-p5-五-259` | 84 | corrected | high | duty / 保险公司 / 经保险监督管理机构批准公司分立或者合并 |
| 28 | `external-audit-2c909fdd678bf17901678bf7c4060811-a84-p6-六-260` | 84 | corrected | high | duty / 保险公司 / 经保险监督管理机构批准修改公司章程 |
| 29 | `external-audit-2c909fdd678bf17901678bf7c4060811-a84-p7-七-261` | 84 | corrected | high | duty / 保险公司 / 经保险监督管理机构批准变更股东 |
| 30 | `external-audit-2c909fdd678bf17901678bf7c4060811-a84-p8-八-262` | 84 | corrected | high | duty / 保险公司 / 经保险监督管理机构批准 |
| 31 | `external-audit-2c909fdd678bf17901678bf7c4060811-a85-p0-root-263` | 85 | confirmed_correct | high | 维持原实例 |
| 32 | `external-audit-2c909fdd678bf17901678bf7c4060811-a86-p0-root-264` | 86 | confirmed_correct | high | 维持原实例 |
| 33 | `external-audit-2c909fdd678bf17901678bf7c4060811-a86-p1-root-265` | 86 | corrected | high | duty / 保险公司 / 如实记录保险业务事项 |
| 34 | `external-audit-2c909fdd678bf17901678bf7c4060811-a86-p1-root-266` | 86 | corrected | high | prohibition / 保险公司 / 在有关报告、报表、文件和资料中作虚假记载、误导性陈述或者重大遗漏 |
| 35 | `external-audit-2c909fdd678bf17901678bf7c4060811-a87-p0-root-267` | 87 | confirmed_correct | high | 维持原实例 |
| 36 | `external-audit-2c909fdd678bf17901678bf7c4060811-a87-p1-root-268` | 87 | corrected | high | prohibition / 保险公司 / 将账簿、原始凭证和有关资料的保管期限缩短至五年以下 |
| 37 | `external-audit-2c909fdd678bf17901678bf7c4060811-a87-p1-root-269` | 87 | corrected | high | prohibition / 保险公司 / 将账簿、原始凭证和有关资料的保管期限缩短至十年以下 |
| 38 | `external-audit-2c909fdd678bf17901678bf7c4060811-a88-p0-root-270` | 88 | corrected | high | duty / 保险公司 / 向保险监督管理机构报告 |
| 39 | `external-audit-2c909fdd678bf17901678bf7c4060811-a88-p0-root-271` | 88 | corrected | high | duty / 保险公司 / 说明理由 |
| 40 | `external-audit-2c909fdd678bf17901678bf7c4060811-a89-p0-root-272` | 89 | corrected | high | procedure / 保险公司 / 经国务院保险监督管理机构批准后解散 |
| 41 | `external-audit-2c909fdd678bf17901678bf7c4060811-a89-p1-root-273` | 89 | corrected | high | prohibition / 经营有人寿保险业务的保险公司 / 解散 |
| 42 | `external-audit-2c909fdd678bf17901678bf7c4060811-a89-p2-root-274` | 89 | corrected | high | duty / 保险公司 / 依法成立清算组进行清算 |
| 43 | `external-audit-2c909fdd678bf17901678bf7c4060811-a90-p0-root-275` | 90 | corrected | high | permission / 保险公司或者其债权人 / 依法向人民法院申请重整、和解或者破产清算 |
| 44 | `external-audit-2c909fdd678bf17901678bf7c4060811-a90-p0-root-276` | 90 | corrected | high | permission / 国务院保险监督管理机构 / 依法向人民法院申请对该保险公司进行重整或者破产清算 |
| 45 | `external-audit-2c909fdd678bf17901678bf7c4060811-a91-p0-root-277` | 91 | corrected | medium | procedure / 破产管理人 / 优先清偿破产费用和共益债务后，按照下列顺序清偿破产财产 |
| 46 | `external-audit-2c909fdd678bf17901678bf7c4060811-a91-p1-一-278` | 91 | corrected | medium | procedure / 破产管理人 / 第一顺位清偿所欠职工工资和医疗、伤残补助、抚恤费用、职工个人账户基本养老保险和基本医疗保险费用以及法定职工补偿金 |
| 47 | `external-audit-2c909fdd678bf17901678bf7c4060811-a91-p1-一-279` | 91 | rejected | high | 与 root-278 的 norm_id 不同但 span、quote 与规范内容完全相同，均抽取第91条第一项；属于重复实例，拒绝并并入 root-278，不生成第二套模板。 |
| 48 | `external-audit-2c909fdd678bf17901678bf7c4060811-a91-p2-二-280` | 91 | corrected | medium | procedure / 破产管理人 / 第二顺位赔偿或者给付保险金 |
| 49 | `external-audit-2c909fdd678bf17901678bf7c4060811-a91-p3-三-281` | 91 | corrected | medium | procedure / 破产管理人 / 第三顺位清偿保险公司欠缴的除第（一）项规定以外的社会保险费用和所欠税款 |
| 50 | `external-audit-2c909fdd678bf17901678bf7c4060811-a91-p4-四-282` | 91 | corrected | medium | procedure / 破产管理人 / 第四顺位清偿普通破产债权 |
| 51 | `external-audit-2c909fdd678bf17901678bf7c4060811-a91-p5-root-283` | 91 | corrected | medium | procedure / 破产管理人 / 按照比例分配 |
| 52 | `external-audit-2c909fdd678bf17901678bf7c4060811-a91-p6-root-284` | 91 | corrected | medium | procedure / 破产管理人 / 按照该公司职工的平均工资计算破产保险公司董事、监事和高级管理人员的工资 |
| 53 | `external-audit-2c909fdd678bf17901678bf7c4060811-a92-p0-root-285` | 92 | corrected | high | duty / 经营有人寿保险业务的保险公司 / 将人寿保险合同及责任准备金转让给其他经营有人寿保险业务的保险公司 |
| 54 | `external-audit-2c909fdd678bf17901678bf7c4060811-a92-p0-root-286` | 92 | corrected | high | procedure / 国务院保险监督管理机构 / 指定经营有人寿保险业务的保险公司接受转让 |
| 55 | `external-audit-2c909fdd678bf17901678bf7c4060811-a92-p1-root-287` | 92 | corrected | high | duty / 转让或者接受转让人寿保险合同及责任准备金的保险公司 / 维护被保险人、受益人的合法权益 |
| 56 | `external-audit-2c909fdd678bf17901678bf7c4060811-a93-p0-root-288` | 93 | confirmed_correct | high | 维持原实例 |
| 57 | `external-audit-2c909fdd678bf17901678bf7c4060811-a94-p0-root-289` | 94 | corrected | high | other / 保险公司 / 适用《中华人民共和国公司法》的规定 |
| 58 | `external-audit-2c909fdd678bf17901678bf7c4060811-a95-p0-root-290` | 95 | rejected | high | 第95条“保险公司的业务范围：”仅为列表标题，缺少独立行为或法律效果；拒绝独立成例，清单内容由 root-291、root-292、root-293 承载。 |
| 59 | `external-audit-2c909fdd678bf17901678bf7c4060811-a95-p1-一-291` | 95 | corrected | high | definition / 保险公司 / 人身保险业务包括人寿保险、健康保险、意外伤害保险等保险业务 |
| 60 | `external-audit-2c909fdd678bf17901678bf7c4060811-a95-p2-二-292` | 95 | corrected | high | definition / 保险公司 / 财产保险业务包括财产损失保险、责任保险、信用保险、保证保险等保险业务 |
| 61 | `external-audit-2c909fdd678bf17901678bf7c4060811-a95-p3-三-293` | 95 | corrected | high | permission / 保险公司 / 经营与保险有关的其他业务 |
| 62 | `external-audit-2c909fdd678bf17901678bf7c4060811-a95-p4-root-294` | 95 | corrected | high | prohibition / 保险人 / 兼营人身保险业务和财产保险业务 |
| 63 | `external-audit-2c909fdd678bf17901678bf7c4060811-a95-p4-root-295` | 95 | corrected | high | permission / 经营财产保险业务的保险公司 / 经营短期健康保险业务和意外伤害保险业务 |
| 64 | `external-audit-2c909fdd678bf17901678bf7c4060811-a95-p5-root-296` | 95 | corrected | high | duty / 保险公司 / 在国务院保险监督管理机构依法批准的业务范围内从事保险经营活动 |
| 65 | `external-audit-2c909fdd678bf17901678bf7c4060811-a96-p0-root-297` | 96 | corrected | high | permission / 保险公司 / 经营本法第九十五条规定的保险业务的下列再保险业务 |
| 66 | `external-audit-2c909fdd678bf17901678bf7c4060811-a96-p1-一-298` | 96 | corrected | high | permission / 保险公司 / 分出保险 |
| 67 | `external-audit-2c909fdd678bf17901678bf7c4060811-a96-p2-二-299` | 96 | corrected | high | permission / 保险公司 / 分入保险 |
| 68 | `external-audit-2c909fdd678bf17901678bf7c4060811-a97-p0-root-300` | 97 | corrected | high | duty / 保险公司 / 按照其注册资本总额的百分之二十提取保证金，存入国务院保险监督管理机构指定的银行 |
| 69 | `external-audit-2c909fdd678bf17901678bf7c4060811-a97-p0-root-301` | 97 | corrected | high | prohibition / 保险公司 / 动用保证金 |
| 70 | `external-audit-2c909fdd678bf17901678bf7c4060811-a98-p0-root-302` | 98 | confirmed_correct | high | 维持原实例 |
| 71 | `external-audit-2c909fdd678bf17901678bf7c4060811-a98-p1-root-303` | 98 | corrected | high | right / 国务院保险监督管理机构 / 制定保险公司提取和结转责任准备金的具体办法 |
| 72 | `external-audit-2c909fdd678bf17901678bf7c4060811-a99-p0-root-304` | 99 | confirmed_correct | high | 维持原实例 |
| 73 | `external-audit-2c909fdd678bf17901678bf7c4060811-a100-p0-root-305` | 100 | confirmed_correct | high | 维持原实例 |
| 74 | `external-audit-2c909fdd678bf17901678bf7c4060811-a100-p1-root-306` | 100 | corrected | medium | duty / 保险保障基金管理机构 / 集中管理保险保障基金，并在法定情形下统筹使用 |
| 75 | `external-audit-2c909fdd678bf17901678bf7c4060811-a100-p2-一-307` | 100 | corrected | medium | duty / 保险保障基金管理机构 / 向投保人、被保险人或者受益人提供救济 |
| 76 | `external-audit-2c909fdd678bf17901678bf7c4060811-a100-p3-二-308` | 100 | corrected | medium | duty / 保险保障基金管理机构 / 向依法接受其人寿保险合同的保险公司提供救济 |
| 77 | `external-audit-2c909fdd678bf17901678bf7c4060811-a100-p4-三-309` | 100 | rejected | high | 第100条第三款第三项仅规定“国务院规定的其他情形”，没有独立动作或主体；作为开放条件并入 root-306，不单独成规范。 |
| 78 | `external-audit-2c909fdd678bf17901678bf7c4060811-a100-p5-root-310` | 100 | corrected | high | right / 国务院 / 制定保险保障基金筹集、管理和使用的具体办法 |
| 79 | `external-audit-2c909fdd678bf17901678bf7c4060811-a101-p0-root-311` | 101 | confirmed_correct | high | 维持原实例 |
| 80 | `external-audit-2c909fdd678bf17901678bf7c4060811-a101-p0-root-312` | 101 | corrected | high | prohibition / 保险公司 / 使认可资产减去认可负债的差额低于国务院保险监督管理机构规定的数额 |
| 81 | `external-audit-2c909fdd678bf17901678bf7c4060811-a101-p0-root-313` | 101 | corrected | high | duty / 保险公司 / 按照国务院保险监督管理机构的要求采取相应措施达到规定的数额 |
| 82 | `external-audit-2c909fdd678bf17901678bf7c4060811-a102-p0-root-314` | 102 | corrected | high | prohibition / 经营财产保险业务的保险公司 / 当年自留保险费超过其实有资本金加公积金总和的四倍 |
| 83 | `external-audit-2c909fdd678bf17901678bf7c4060811-a103-p0-root-315` | 103 | corrected | high | prohibition / 保险公司 / 对每一危险单位，即对一次保险事故可能造成的最大损失范围所承担的责任，超过其实有资本金加公积金总和的百分之十 |
| 84 | `external-audit-2c909fdd678bf17901678bf7c4060811-a103-p0-root-316` | 103 | corrected | high | duty / 保险公司 / 对超过其实有资本金加公积金总和百分之十的部分办理再保险 |
| 85 | `external-audit-2c909fdd678bf17901678bf7c4060811-a103-p1-root-317` | 103 | corrected | high | duty / 保险公司 / 按照国务院保险监督管理机构的规定划分危险单位 |
| 86 | `external-audit-2c909fdd678bf17901678bf7c4060811-a104-p0-root-318` | 104 | confirmed_correct | high | 维持原实例 |
| 87 | `external-audit-2c909fdd678bf17901678bf7c4060811-a105-p0-root-319` | 105 | confirmed_correct | high | 维持原实例 |
| 88 | `external-audit-2c909fdd678bf17901678bf7c4060811-a106-p0-root-320` | 106 | confirmed_correct | high | 维持原实例 |
| 89 | `external-audit-2c909fdd678bf17901678bf7c4060811-a106-p1-root-321` | 106 | corrected | high | prohibition / 保险公司 / 采用下列形式以外的形式运用资金 |
| 90 | `external-audit-2c909fdd678bf17901678bf7c4060811-a106-p2-一-322` | 106 | corrected | high | permission / 保险公司 / 将资金用于银行存款 |
| 91 | `external-audit-2c909fdd678bf17901678bf7c4060811-a106-p3-二-323` | 106 | corrected | high | permission / 保险公司 / 买卖债券、股票、证券投资基金份额等有价证券 |
| 92 | `external-audit-2c909fdd678bf17901678bf7c4060811-a106-p4-三-324` | 106 | corrected | high | permission / 保险公司 / 投资不动产 |
| 93 | `external-audit-2c909fdd678bf17901678bf7c4060811-a106-p5-四-325` | 106 | corrected | high | permission / 保险公司 / 采用国务院规定的其他资金运用形式 |
| 94 | `external-audit-2c909fdd678bf17901678bf7c4060811-a106-p6-root-326` | 106 | corrected | high | right / 国务院保险监督管理机构 / 依照前两款的规定制定保险公司资金运用的具体管理办法 |
| 95 | `external-audit-2c909fdd678bf17901678bf7c4060811-a107-p0-root-327` | 107 | corrected | high | permission / 保险公司 / 设立保险资产管理公司 |
| 96 | `external-audit-2c909fdd678bf17901678bf7c4060811-a107-p1-root-328` | 107 | corrected | high | duty / 保险资产管理公司 / 遵守《中华人民共和国证券法》等法律、行政法规的规定 |
| 97 | `external-audit-2c909fdd678bf17901678bf7c4060811-a107-p2-root-329` | 107 | corrected | high | right / 国务院保险监督管理机构会同国务院有关部门 / 制定保险资产管理公司的管理办法 |
| 98 | `external-audit-2c909fdd678bf17901678bf7c4060811-a108-p0-root-330` | 108 | confirmed_correct | high | 维持原实例 |
| 99 | `external-audit-2c909fdd678bf17901678bf7c4060811-a109-p0-root-331` | 109 | corrected | high | prohibition / 保险公司的控股股东、实际控制人、董事、监事、高级管理人员 / 利用关联交易损害公司的利益 |
| 100 | `external-audit-2c909fdd678bf17901678bf7c4060811-a110-p0-root-332` | 110 | confirmed_correct | high | 维持原实例 |

## 七、校验与限制

- JSONL 共100行，norm_id 100/100唯一且与输入顺序一致；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- corrected 行的 template 与 applicability 成对且字段完整，actor_role、stage、priority 一致；confirmed_correct/rejected 行的修正对象均为 null。
- 所有非空 `corrected_inherited_from` 均为 inventory 中存在的完整 norm_id，无自引用，且不指向被拒实例。
- 本轮只复核分配的100个实例，不推断全库同类缺陷发生率；未修改 inventory、黄金集、源码、normalized 或 Lean 文件。所有可落地修正以 `norm-c172.jsonl` 的完整字段为准。
