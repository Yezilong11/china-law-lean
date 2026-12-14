# norm-c174 规范实例逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c174.jsonl](<reviews/round2/norm-review/slices-compact/norm-c174.jsonl>) 全部 **100** 个实例，均为《中华人民共和国保险法》第150—182条，norm_id 编号433—532。
- 原文依据：[normalized 文档](<data/normalized/external-audit-2c909fdd678bf17901678bf7c4060811.json>) 第150—182条；程序校验确认 **100/100 quote 与对应条文连续子串逐字一致**。全部 `region=main`、`table={}`。
- 库存核对：[inventory_v2.json](<data/semantic/inventory_v2.json>) 中对应 template、applicability、span、inherited_from、table。该文档 `skipped_fragments=0`；本片无需恢复附件/表格碎片。
- 专家意见：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 不直接涉及保险法，但本片复现了对象/机关误作主体、整句自指条件、动作拼接、阶段误标和继承缺失；碎片报告的表/附件隔离问题不适用于本片。
- 官方来源：全国人大国家法律法规数据库《中华人民共和国保险法》https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7c4060811。normalized 元数据为 `official_status=有效`、`published=2015-04-24`、`effective=2015-04-24`；本报告按仓内该版本复核。
- 未修改 inventory、黄金集、源码或 normalized 数据；仅输出本切片结果。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 99 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 97 |
| medium | 3 |
| low | 0 |

修正模板ID共 99 个且全部唯一；非空 `corrected_inherited_from` 均引用仓内已有 norm_id，无自引用。仅1条扩展 `corrected_quote`（第182条补足第二句），其余原引文无需改写。

## 三、复核口径与重点修复

1. **主体**：监管机关实施责令改正、检查、查询、申请冻结/查封、限制权利等行为时，actor 为监管机关；被检查公司、被询问当事人、被聘任人员、外国保险机构代表机构等对象不得替代真正主体。条文未列明主体时保留“未标明”，不推造主体。
2. **模态**：监管“可以”为 permission，“有权”为 right，“应当”为 duty，“不得”为 prohibition；责令改正等法定监管职权为 power；直接处罚为 penalty，人员依法处分为 liability；第181、182条为法律适用的 procedure。
3. **动作与后果**：清除条号、项号和整句拼接；action_key 保留可验证行为，罚款、没收、停业、吊证、处分、民事责任等进入 consequence。
4. **条件与继承**：第151、153、158—174、178条中“或者”“有下列行为之一”的择一关系在条件文本中保留；具体列举事由直接继承本条主干，不串联上一项。第154条批准条款分别指向所批准的具体措施。
5. **时间与阶段**：第150条“指定的期限内”、第151条“按照要求改正前”、第177条“一定期限直至终身”进入 time_scope；检查调查为 investigation，处罚和责任为 execution，一般职权/组织义务为 general。
6. **拆分与拒绝**：第154条第（五）项拆为446查阅复制与447封存，二者直接继承441；第156条同span的456/457/458及第154条同span的452/453分别是不同模态，不能误去重。第180条第三款530为组织性质定义，拒绝为 norm，建议转 definitions。
7. **表格与引文**：100条均非表格；第182条原quote遗漏补充适用规则，扩展为完整条文，其余 corrected_quote 均为 null。

## 四、100条逐条覆盖索引

| # | norm_id | 条/款/项 | verdict | 置信度 | 修正后模态/主体/动作或拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf7c4060811-a150-p0-root-433` | 150/p0/root | corrected | high | right / 国务院保险监督管理机构 / 要求保险公司股东、实际控制人在指定的期限内提供有关信息和资料 / general |
| 2 | `external-audit-2c909fdd678bf17901678bf7c4060811-a151-p0-root-434` | 151/p0/root | corrected | high | power / 国务院保险监督管理机构 / 责令改正 / execution |
| 3 | `external-audit-2c909fdd678bf17901678bf7c4060811-a151-p0-root-435` | 151/p0/root | corrected | high | permission / 国务院保险监督管理机构 / 限制其股东权利 / execution |
| 4 | `external-audit-2c909fdd678bf17901678bf7c4060811-a151-p0-root-436` | 151/p0/root | corrected | high | permission / 国务院保险监督管理机构 / 责令其转让所持的保险公司股权 / execution |
| 5 | `external-audit-2c909fdd678bf17901678bf7c4060811-a152-p0-root-437` | 152/p0/root | corrected | high | permission / 保险监督管理机构 / 与保险公司董事、监事和高级管理人员进行监督管理谈话，并要求其就公司的业务活动和风险管理的重大事项作出说明 / investigation |
| 6 | `external-audit-2c909fdd678bf17901678bf7c4060811-a153-p0-root-438` | 153/p0/root | corrected | medium | permission / 国务院保险监督管理机构 / 对该公司直接负责的董事、监事、高级管理人员和其他直接责任人员采取以下措施 / investigation |
| 7 | `external-audit-2c909fdd678bf17901678bf7c4060811-a153-p1-一-439` | 153/p1/一 | corrected | high | permission / 国务院保险监督管理机构 / 通知出境管理机关依法阻止其出境 / investigation |
| 8 | `external-audit-2c909fdd678bf17901678bf7c4060811-a153-p2-二-440` | 153/p2/二 | corrected | high | permission / 国务院保险监督管理机构 / 申请司法机关禁止其转移、转让或者以其他方式处分财产，或者在财产上设定其他权利 / investigation |
| 9 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p0-root-441` | 154/p0/root | corrected | high | permission / 保险监督管理机构 / 依法采取下列监督管理措施 / investigation |
| 10 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p1-一-442` | 154/p1/一 | corrected | high | permission / 保险监督管理机构 / 对保险公司、保险代理人、保险经纪人、保险资产管理公司、外国保险机构的代表机构进行现场检查 / investigation |
| 11 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p2-二-443` | 154/p2/二 | corrected | high | permission / 保险监督管理机构 / 进入涉嫌违法行为发生场所调查取证 / investigation |
| 12 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p3-三-444` | 154/p3/三 | corrected | high | permission / 保险监督管理机构 / 询问当事人及与被调查事件有关的单位和个人，并要求其对与被调查事件有关的事项作出说明 / investigation |
| 13 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p4-四-445` | 154/p4/四 | corrected | high | permission / 保险监督管理机构 / 查阅、复制与被调查事件有关的财产权登记等资料 / investigation |
| 14 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p5-五-446` | 154/p5/五 | corrected | high | permission / 保险监督管理机构 / 查阅、复制保险公司、保险代理人、保险经纪人、保险资产管理公司、外国保险机构的代表机构以及与被调查事件有关的单位和个人的财务会计资料及其他相关文件和资料 / investigation |
| 15 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p5-五-447` | 154/p5/五 | corrected | high | permission / 保险监督管理机构 / 对可能被转移、隐匿或者毁损的文件和资料予以封存 / investigation |
| 16 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p6-六-448` | 154/p6/六 | corrected | high | permission / 保险监督管理机构 / 查询涉嫌违法经营的保险公司、保险代理人、保险经纪人、保险资产管理公司、外国保险机构的代表机构以及与涉嫌违法事项有关的单位和个人的银行账户 / investigation |
| 17 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p7-七-449` | 154/p7/七 | corrected | high | permission / 保险监督管理机构 / 申请人民法院予以冻结或者查封 / investigation |
| 18 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p8-root-450` | 154/p8/root | corrected | high | duty / 保险监督管理机构 / 经保险监督管理机构负责人批准 / investigation |
| 19 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p8-root-451` | 154/p8/root | corrected | high | duty / 保险监督管理机构 / 经国务院保险监督管理机构负责人批准 / investigation |
| 20 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p9-root-452` | 154/p9/root | corrected | high | prohibition / 保险监督管理机构监督检查、调查人员 / 以少于二人的人员进行监督检查或者调查 / investigation |
| 21 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p9-root-453` | 154/p9/root | corrected | high | duty / 保险监督管理机构监督检查、调查人员 / 出示合法证件和监督检查、调查通知书 / investigation |
| 22 | `external-audit-2c909fdd678bf17901678bf7c4060811-a154-p9-root-454` | 154/p9/root | corrected | high | right / 被检查、调查的单位和个人 / 拒绝监督检查、调查 / investigation |
| 23 | `external-audit-2c909fdd678bf17901678bf7c4060811-a155-p0-root-455` | 155/p0/root | corrected | high | duty / 被检查、调查的单位和个人 / 配合保险监督管理机构依法履行职责 / investigation |
| 24 | `external-audit-2c909fdd678bf17901678bf7c4060811-a156-p0-root-456` | 156/p0/root | corrected | high | duty / 保险监督管理机构工作人员 / 忠于职守，依法办事，公正廉洁 / general |
| 25 | `external-audit-2c909fdd678bf17901678bf7c4060811-a156-p0-root-457` | 156/p0/root | corrected | high | prohibition / 保险监督管理机构工作人员 / 利用职务便利牟取不正当利益 / general |
| 26 | `external-audit-2c909fdd678bf17901678bf7c4060811-a156-p0-root-458` | 156/p0/root | corrected | high | prohibition / 保险监督管理机构工作人员 / 泄露所知悉的有关单位和个人的商业秘密 / general |
| 27 | `external-audit-2c909fdd678bf17901678bf7c4060811-a157-p0-root-459` | 157/p0/root | corrected | high | duty / 国务院保险监督管理机构 / 与中国人民银行、国务院其他金融监督管理机构建立监督管理信息共享机制 / general |
| 28 | `external-audit-2c909fdd678bf17901678bf7c4060811-a157-p1-root-460` | 157/p1/root | corrected | high | duty / 有关部门 / 予以配合保险监督管理机构依法履行职责、进行监督检查、调查 / investigation |
| 29 | `external-audit-2c909fdd678bf17901678bf7c4060811-a158-p0-root-461` | 158/p0/root | corrected | high | penalty / 擅自设立保险公司、保险资产管理公司或者非法经营商业保险业务的单位或者个人 / 擅自设立保险公司、保险资产管理公司或者非法经营商业保险业务 / execution |
| 30 | `external-audit-2c909fdd678bf17901678bf7c4060811-a158-p0-root-462` | 158/p0/root | corrected | high | penalty / 擅自设立保险公司、保险资产管理公司或者非法经营商业保险业务的单位或者个人 / 擅自设立保险公司、保险资产管理公司或者非法经营商业保险业务 / execution |
| 31 | `external-audit-2c909fdd678bf17901678bf7c4060811-a159-p0-root-463` | 159/p0/root | corrected | high | penalty / 擅自设立保险专业代理机构、保险经纪人或者无证经营保险代理业务、保险经纪业务的单位或者个人 / 擅自设立保险专业代理机构、保险经纪人，或者未取得经营保险代理业务许可证、保险经纪业务许可证从事保险代理业务、保险经纪业务 / execution |
| 32 | `external-audit-2c909fdd678bf17901678bf7c4060811-a159-p0-root-464` | 159/p0/root | corrected | high | penalty / 擅自设立保险专业代理机构、保险经纪人或者无证经营保险代理业务、保险经纪业务的单位或者个人 / 擅自设立保险专业代理机构、保险经纪人，或者未取得经营保险代理业务许可证、保险经纪业务许可证从事保险代理业务、保险经纪业务 / execution |
| 33 | `external-audit-2c909fdd678bf17901678bf7c4060811-a160-p0-root-465` | 160/p0/root | corrected | high | penalty / 保险公司 / 超出批准的业务范围经营 / execution |
| 34 | `external-audit-2c909fdd678bf17901678bf7c4060811-a160-p0-root-466` | 160/p0/root | corrected | high | penalty / 保险公司 / 超出批准的业务范围经营 / execution |
| 35 | `external-audit-2c909fdd678bf17901678bf7c4060811-a160-p0-root-467` | 160/p0/root | corrected | high | penalty / 保险公司 / 超出批准的业务范围经营 / execution |
| 36 | `external-audit-2c909fdd678bf17901678bf7c4060811-a161-p0-root-468` | 161/p0/root | corrected | high | penalty / 保险公司 / 实施本法第一百一十六条规定行为之一 / execution |
| 37 | `external-audit-2c909fdd678bf17901678bf7c4060811-a161-p0-root-469` | 161/p0/root | corrected | high | penalty / 保险公司 / 实施本法第一百一十六条规定行为之一 / execution |
| 38 | `external-audit-2c909fdd678bf17901678bf7c4060811-a162-p0-root-470` | 162/p0/root | corrected | high | penalty / 保险公司 / 违反本法第八十四条规定 / execution |
| 39 | `external-audit-2c909fdd678bf17901678bf7c4060811-a163-p0-root-471` | 163/p0/root | corrected | high | penalty / 保险公司 / 实施本法第一百六十三条第（一）项、第（二）项行为之一 / execution |
| 40 | `external-audit-2c909fdd678bf17901678bf7c4060811-a163-p1-一-472` | 163/p1/一 | corrected | high | penalty / 保险公司 / 超额承保 / execution |
| 41 | `external-audit-2c909fdd678bf17901678bf7c4060811-a163-p2-二-473` | 163/p2/二 | corrected | high | penalty / 保险公司 / 为无民事行为能力人承保以死亡为给付保险金条件的保险 / execution |
| 42 | `external-audit-2c909fdd678bf17901678bf7c4060811-a164-p0-root-474` | 164/p0/root | corrected | high | penalty / 保险公司 / 实施本法第一百六十四条第（一）项至第（七）项行为之一 / execution |
| 43 | `external-audit-2c909fdd678bf17901678bf7c4060811-a164-p0-root-475` | 164/p0/root | corrected | high | permission / 保险监督管理机构 / 限制其业务范围、责令停止接受新业务或者吊销业务许可证 / execution |
| 44 | `external-audit-2c909fdd678bf17901678bf7c4060811-a164-p1-一-476` | 164/p1/一 | corrected | high | penalty / 保险公司 / 未按照规定提存保证金或者违反规定动用保证金 / execution |
| 45 | `external-audit-2c909fdd678bf17901678bf7c4060811-a164-p2-二-477` | 164/p2/二 | corrected | high | penalty / 保险公司 / 未按照规定提取或者结转各项责任准备金 / execution |
| 46 | `external-audit-2c909fdd678bf17901678bf7c4060811-a164-p3-三-478` | 164/p3/三 | corrected | high | penalty / 保险公司 / 未按照规定缴纳保险保障基金或者提取公积金 / execution |
| 47 | `external-audit-2c909fdd678bf17901678bf7c4060811-a164-p4-四-479` | 164/p4/四 | corrected | high | penalty / 保险公司 / 未按照规定办理再保险 / execution |
| 48 | `external-audit-2c909fdd678bf17901678bf7c4060811-a164-p5-五-480` | 164/p5/五 | corrected | high | penalty / 保险公司 / 未按照规定运用保险公司资金 / execution |
| 49 | `external-audit-2c909fdd678bf17901678bf7c4060811-a164-p6-六-481` | 164/p6/六 | corrected | high | penalty / 保险公司 / 未经批准设立分支机构 / execution |
| 50 | `external-audit-2c909fdd678bf17901678bf7c4060811-a164-p7-七-482` | 164/p7/七 | corrected | high | penalty / 保险公司 / 未按照规定申请批准保险条款、保险费率 / execution |
| 51 | `external-audit-2c909fdd678bf17901678bf7c4060811-a165-p0-root-483` | 165/p0/root | corrected | high | penalty / 保险代理机构、保险经纪人 / 实施本法第一百三十一条规定行为之一 / execution |
| 52 | `external-audit-2c909fdd678bf17901678bf7c4060811-a165-p0-root-484` | 165/p0/root | corrected | high | penalty / 保险代理机构、保险经纪人 / 实施本法第一百三十一条规定行为之一 / execution |
| 53 | `external-audit-2c909fdd678bf17901678bf7c4060811-a166-p0-root-485` | 166/p0/root | corrected | high | penalty / 保险代理机构、保险经纪人 / 实施本法第一百六十六条第（一）项、第（二）项行为之一 / execution |
| 54 | `external-audit-2c909fdd678bf17901678bf7c4060811-a166-p0-root-486` | 166/p0/root | corrected | high | penalty / 保险代理机构、保险经纪人 / 实施本法第一百六十六条第（一）项、第（二）项行为之一 / execution |
| 55 | `external-audit-2c909fdd678bf17901678bf7c4060811-a166-p1-一-487` | 166/p1/一 | corrected | high | penalty / 保险代理机构、保险经纪人 / 未按照规定缴存保证金或者投保职业责任保险 / execution |
| 56 | `external-audit-2c909fdd678bf17901678bf7c4060811-a166-p2-二-488` | 166/p2/二 | corrected | high | penalty / 保险代理机构、保险经纪人 / 未按照规定设立专门账簿记载业务收支情况 / execution |
| 57 | `external-audit-2c909fdd678bf17901678bf7c4060811-a167-p0-root-489` | 167/p0/root | corrected | high | penalty / 未标明 / 聘任不具有任职资格的人员 / execution |
| 58 | `external-audit-2c909fdd678bf17901678bf7c4060811-a168-p0-root-490` | 168/p0/root | corrected | high | penalty / 未标明 / 转让、出租、出借业务许可证 / execution |
| 59 | `external-audit-2c909fdd678bf17901678bf7c4060811-a168-p0-root-491` | 168/p0/root | corrected | high | penalty / 未标明 / 转让、出租、出借业务许可证 / execution |
| 60 | `external-audit-2c909fdd678bf17901678bf7c4060811-a169-p0-root-492` | 169/p0/root | corrected | high | penalty / 保险公司 / 实施本法第一百六十九条第（一）项至第（三）项行为之一 / execution |
| 61 | `external-audit-2c909fdd678bf17901678bf7c4060811-a169-p0-root-493` | 169/p0/root | corrected | high | penalty / 保险公司 / 实施本法第一百六十九条第（一）项至第（三）项行为之一 / execution |
| 62 | `external-audit-2c909fdd678bf17901678bf7c4060811-a169-p1-一-494` | 169/p1/一 | corrected | high | penalty / 保险公司 / 未按照规定报送或者保管报告、报表、文件、资料，或者未按照规定提供有关信息、资料 / execution |
| 63 | `external-audit-2c909fdd678bf17901678bf7c4060811-a169-p2-二-495` | 169/p2/二 | corrected | high | penalty / 保险公司 / 未按照规定报送保险条款、保险费率备案 / execution |
| 64 | `external-audit-2c909fdd678bf17901678bf7c4060811-a169-p3-三-496` | 169/p3/三 | corrected | high | penalty / 保险公司 / 未按照规定披露信息 / execution |
| 65 | `external-audit-2c909fdd678bf17901678bf7c4060811-a170-p0-root-497` | 170/p0/root | corrected | high | penalty / 保险公司 / 实施本法第一百七十条第（一）项至第（三）项行为之一 / execution |
| 66 | `external-audit-2c909fdd678bf17901678bf7c4060811-a170-p0-root-498` | 170/p0/root | corrected | high | permission / 保险监督管理机构 / 限制其业务范围、责令停止接受新业务或者吊销业务许可证 / execution |
| 67 | `external-audit-2c909fdd678bf17901678bf7c4060811-a170-p1-一-499` | 170/p1/一 | corrected | high | penalty / 保险公司 / 编制或者提供虚假的报告、报表、文件、资料 / execution |
| 68 | `external-audit-2c909fdd678bf17901678bf7c4060811-a170-p2-二-500` | 170/p2/二 | corrected | high | penalty / 保险公司 / 拒绝或者妨碍依法监督检查 / execution |
| 69 | `external-audit-2c909fdd678bf17901678bf7c4060811-a170-p3-三-501` | 170/p3/三 | corrected | high | penalty / 保险公司 / 未按照规定使用经批准或者备案的保险条款、保险费率 / execution |
| 70 | `external-audit-2c909fdd678bf17901678bf7c4060811-a171-p0-root-502` | 171/p0/root | corrected | high | penalty / 直接负责的主管人员和其他直接责任人员 / 实施本法第一百六十条至第一百七十条规定的违法行为 / execution |
| 71 | `external-audit-2c909fdd678bf17901678bf7c4060811-a171-p0-root-503` | 171/p0/root | corrected | high | penalty / 直接负责的主管人员和其他直接责任人员 / 实施本法第一百六十条至第一百七十条规定的违法行为 / execution |
| 72 | `external-audit-2c909fdd678bf17901678bf7c4060811-a172-p0-root-504` | 172/p0/root | corrected | high | penalty / 个人保险代理人 / 违反本法规定 / execution |
| 73 | `external-audit-2c909fdd678bf17901678bf7c4060811-a172-p0-root-505` | 172/p0/root | corrected | high | penalty / 个人保险代理人 / 违反本法规定 / execution |
| 74 | `external-audit-2c909fdd678bf17901678bf7c4060811-a173-p0-root-506` | 173/p0/root | corrected | high | penalty / 外国保险机构 / 未经国务院保险监督管理机构批准，擅自在中华人民共和国境内设立代表机构 / execution |
| 75 | `external-audit-2c909fdd678bf17901678bf7c4060811-a173-p1-root-507` | 173/p1/root | corrected | high | penalty / 外国保险机构在中华人民共和国境内设立的代表机构 / 从事保险经营活动 / execution |
| 76 | `external-audit-2c909fdd678bf17901678bf7c4060811-a173-p1-root-508` | 173/p1/root | corrected | high | penalty / 外国保险机构在中华人民共和国境内设立的代表机构 / 从事保险经营活动 / execution |
| 77 | `external-audit-2c909fdd678bf17901678bf7c4060811-a173-p1-root-509` | 173/p1/root | corrected | high | permission / 保险监督管理机构 / 责令其首席代表撤换 / execution |
| 78 | `external-audit-2c909fdd678bf17901678bf7c4060811-a173-p1-root-510` | 173/p1/root | corrected | high | penalty / 外国保险机构在中华人民共和国境内设立的代表机构 / 从事保险经营活动 / execution |
| 79 | `external-audit-2c909fdd678bf17901678bf7c4060811-a174-p0-root-511` | 174/p0/root | corrected | high | penalty / 投保人、被保险人或者受益人 / 进行保险诈骗活动 / execution |
| 80 | `external-audit-2c909fdd678bf17901678bf7c4060811-a174-p1-一-512` | 174/p1/一 | corrected | high | penalty / 投保人 / 故意虚构保险标的，骗取保险金 / execution |
| 81 | `external-audit-2c909fdd678bf17901678bf7c4060811-a174-p2-二-513` | 174/p2/二 | corrected | high | penalty / 投保人、被保险人或者受益人 / 编造未曾发生的保险事故，或者编造虚假的事故原因或者夸大损失程度，骗取保险金 / execution |
| 82 | `external-audit-2c909fdd678bf17901678bf7c4060811-a174-p3-三-514` | 174/p3/三 | corrected | high | penalty / 投保人、被保险人或者受益人 / 故意造成保险事故，骗取保险金 / execution |
| 83 | `external-audit-2c909fdd678bf17901678bf7c4060811-a174-p4-root-515` | 174/p4/root | corrected | high | penalty / 保险事故的鉴定人、评估人、证明人 / 故意提供虚假的证明文件，为投保人、被保险人或者受益人进行保险诈骗提供条件 / execution |
| 84 | `external-audit-2c909fdd678bf17901678bf7c4060811-a175-p0-root-516` | 175/p0/root | corrected | high | liability / 未标明 / 违反本法规定，给他人造成损害 / general |
| 85 | `external-audit-2c909fdd678bf17901678bf7c4060811-a176-p0-root-517` | 176/p0/root | corrected | high | penalty / 未标明 / 拒绝、阻碍保险监督管理机构及其工作人员依法行使监督检查、调查职权 / execution |
| 86 | `external-audit-2c909fdd678bf17901678bf7c4060811-a177-p0-root-518` | 177/p0/root | corrected | high | permission / 国务院保险监督管理机构 / 禁止有关责任人员进入保险业 / execution |
| 87 | `external-audit-2c909fdd678bf17901678bf7c4060811-a178-p0-root-519` | 178/p0/root | corrected | high | liability / 保险监督管理机构从事监督管理工作的人员 / 实施下列情形之一 / execution |
| 88 | `external-audit-2c909fdd678bf17901678bf7c4060811-a178-p1-一-520` | 178/p1/一 | corrected | high | liability / 保险监督管理机构从事监督管理工作的人员 / 违反规定批准机构的设立 / execution |
| 89 | `external-audit-2c909fdd678bf17901678bf7c4060811-a178-p2-二-521` | 178/p2/二 | corrected | high | liability / 保险监督管理机构从事监督管理工作的人员 / 违反规定进行保险条款、保险费率审批 / execution |
| 90 | `external-audit-2c909fdd678bf17901678bf7c4060811-a178-p3-三-522` | 178/p3/三 | corrected | high | liability / 保险监督管理机构从事监督管理工作的人员 / 违反规定进行现场检查 / execution |
| 91 | `external-audit-2c909fdd678bf17901678bf7c4060811-a178-p4-四-523` | 178/p4/四 | corrected | high | liability / 保险监督管理机构从事监督管理工作的人员 / 违反规定查询账户或者冻结资金 / execution |
| 92 | `external-audit-2c909fdd678bf17901678bf7c4060811-a178-p5-五-524` | 178/p5/五 | corrected | high | liability / 保险监督管理机构从事监督管理工作的人员 / 泄露其知悉的有关单位和个人的商业秘密 / execution |
| 93 | `external-audit-2c909fdd678bf17901678bf7c4060811-a178-p6-六-525` | 178/p6/六 | corrected | high | liability / 保险监督管理机构从事监督管理工作的人员 / 违反规定实施行政处罚 / execution |
| 94 | `external-audit-2c909fdd678bf17901678bf7c4060811-a178-p7-七-526` | 178/p7/七 | corrected | high | liability / 保险监督管理机构从事监督管理工作的人员 / 滥用职权、玩忽职守 / execution |
| 95 | `external-audit-2c909fdd678bf17901678bf7c4060811-a179-p0-root-527` | 179/p0/root | corrected | high | liability / 未标明 / 违反本法规定，构成犯罪 / general |
| 96 | `external-audit-2c909fdd678bf17901678bf7c4060811-a180-p0-root-528` | 180/p0/root | corrected | high | duty / 保险公司 / 加入保险行业协会 / general |
| 97 | `external-audit-2c909fdd678bf17901678bf7c4060811-a180-p0-root-529` | 180/p0/root | corrected | high | permission / 保险代理人、保险经纪人、保险公估机构 / 加入保险行业协会 / general |
| 98 | `external-audit-2c909fdd678bf17901678bf7c4060811-a180-p1-root-530` | 180/p1/root | rejected | high | 拒绝：组织性质定义，不构成独立行为规范；建议转definitions |
| 99 | `external-audit-2c909fdd678bf17901678bf7c4060811-a181-p0-root-531` | 181/p0/root | corrected | medium | procedure / 保险公司以外的其他依法设立的保险组织 / 经营商业保险业务 / general |
| 100 | `external-audit-2c909fdd678bf17901678bf7c4060811-a182-p0-root-532` | 182/p0/root | corrected | medium | procedure / 未标明 / 海上保险适用《中华人民共和国海商法》的有关规定；海商法未规定的，适用本法的有关规定 / general |

## 五、建议回归断言

1. 第151条434—436主体均为国务院保险监督管理机构；435、436须继承434的三项触发事实。
2. 第153条439、440直接继承438，440条件不得误抄439。
3. 第154条442—449均为监管机关 permission；447直接继承441而非446；450覆盖446、447，451只覆盖448。
4. 第154条452为数量禁止、453为出示证件义务、454为拒绝权，三者同span或相邻span但不得误去重。
5. 第158—170条处罚动作不得含条号、项号或罚款全文；无违法所得/不足阈值为择一条件，加重档须继承对应基本档。
6. 第171条502、503主体为直接负责的主管人员和其他直接责任人员，不得为公司。
7. 第173条509适用条件为507的违法经营，不得继承508的固定罚款条件。
8. 第174条512—515继承511的行政处罚；515主体为鉴定人、评估人、证明人。
9. 第177条为监管机关 permission，time_scope 为“一定期限直至终身”。
10. 第180条529主体必须含保险公估机构；530不得作为norm；第182条532必须保留海商法未规定时适用本法的补充规则。
