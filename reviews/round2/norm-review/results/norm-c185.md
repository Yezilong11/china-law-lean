# 城镇集体所有制企业条例规范实例复核：norm-c185

## 范围与依据

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c185.jsonl`，共100条，覆盖《中华人民共和国城镇集体所有制企业条例》第13条第（十二）项至第35条第（一）项，实例尾号42—141。
- 原文依据：`data/normalized/external-audit-ff8080816f3cbb3c016f40d73bfc06b1.json`。100/100输入引文与对应条文及 `data/semantic/inventory_v2.json` 的 span.quote 一致，均为连续原文。
- 语义基线：本片100条均为 `region=main`、`table={}`；本文件不在 skipped-fragments 报告文档清单中，不涉及附件/表格恢复。
- 已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。报告未直接覆盖本条例；沿用其主体—动作—触发—例外—阶段粒度、反对对象冒充主体、反对条号/介词/连接词残片、反对自引用条件和虚假继承的原则。
- 官方法源：[中华人民共和国城镇集体所有制企业条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40d73bfc06b1)。
- 未修改 inventory、黄金集、源码或 normalized 原文。

## 结论汇总

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 96 |
| rejected | 4 |
| needs_legal_review | 0 |
| 合计 | 100 |

| confidence | 数量 |
|---|---:|
| high | 100 |
| medium | 0 |
| low | 0 |

修正字段数量（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 71 |
| actor_role | 63 |
| action_key | 87 |
| stage | 8 |
| conditions | 95 |
| exceptions | 1 |
| time_scope | 1 |
| inherited_from | 71 |
| quote | 1 |

## 主要复核结论

1. **权利、义务、效果与程序分层**：第13、17、21—22、25—28、33—35条清单项按主干分别改为 duty/right/effect，纠正法律、国家、组织、消费者等被误识为规范主体的问题。
2. **清偿顺序合并**：第18条第（一）至（四）项仅列清偿顺位，不独立成规范，四条拒绝并合并入 root-56；扩展 root-56 的 corrected_quote 覆盖完整顺序。比例分配另为程序规范。
3. **主体与条件清理**：第19条偿还义务主体是企业、禁止挪用主体是上级管理机构；第27条选举主体是职工、资格主体是代表；第29条会议频次写入 time_scope；第30条许可主体是职工代表大会。
4. **继承关系重建**：条款清单项仅继承同条真实主干，清除第14条第2款错承、第27条末段误承人数条件、第35条职责清单缺继承等缺陷；不跨条拼接无关条件。
5. **例外与时间**：第34条第（四）项“法律、法规另有规定的，从其规定”保留为 exceptions；第29条“每年不得少于两次”保留为 time_scope。无表内规范、无 quote 偏移错误。

## 逐条复核

| norm_id | 判定 | 纠正后模态/主体/动作/阶段 | 置信度 | 证据与理由 |
|---|---|---|---:|---|
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a13-p12-十二-42 | corrected | duty / 企业 / 载明章程订立日期 / general | high | 第13条主干规定章程必须载明事项；本项是章程应载明的日期事项，不是无动作的 other，主体是企业，应继承第十三条主干。 原文“(十二)章程订立日期；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a13-p13-十三-43 | corrected | duty / 企业 / 载明需要明确的其他事项 / general | high | 第13条主干规定章程必须载明事项；本项是开放性必备记载事项，应标义务并继承第十三条主干。 原文“(十三)需要明确的其他事项。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a14-p0-root-44 | corrected | duty / 企业 / 报经省、自治区、直辖市人民政府规定的审批部门批准 / general | high | 第14条第一款是设立企业的报批义务；主体是企业，动作应突出报批，设立是适用条件。 原文“第十四条　设立集体企业应当经省、自治区、直辖市人民政府规定的审批部门批准。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a14-p1-root-45 | corrected | procedure / 企业 / 适用法律、法规专门规定的审批部门 / general | high | 第14条第二款是审批部门的法律适用规则，不是企业行为程序；保留企业作为设立申请主体并明确专门规定条件。 原文“设立集体企业的审批部门，法律、法规有专门规定的，从其规定。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a14-p2-root-46 | corrected | duty / 企业 / 在核准登记的经营范围内从事生产经营活动 / general | high | 第14条第三款主体、义务和动作基本正确，但原条件错承上一款专门规定，应改为核准经营范围。 原文“集体企业应当在核准登记的经营范围内从事生产经营活动。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a15-p0-root-47 | corrected | duty / 企业 / 提出申请报经原审批部门批准 / general | high | 第15条是变更前申请报批义务，适用事项与国家规定两项条件均须保留；原动作混杂条件。 原文“第十五条　集体企业的合并、分立、停业、迁移或者主要登记事项的变更，必须符合国家的有关规定，由企业提出申请，报经原审批部门批准。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a16-p0-root-48 | corrected | duty / 企业 / 遵照自愿平等原则依法签订协议处理债权债务和其他财产关系及遗留问题并安置企业人员 / general | high | 第16条第一款是合并分立各方义务，动作应覆盖签约、债务处理、遗留问题和人员安置。 原文“第十六条　集体企业的合并和分立，应当遵照自愿平等的原则，由有关各方依法签订协议，处理好债权债务、其他财产关系和遗留问题，妥善安置企业人员。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a16-p1-root-49 | corrected | effect / 合并、分立后的法人 / 享有和承担合并、分立前集体企业的权利和义务 / general | high | 第16条第二款是权利义务概括承继效果，主体是合并分立后的法人，不是泛称企业。 原文“合并、分立前的集体企业的权利和义务，由合并、分立后的法人享有和承担。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a17-p0-root-50 | corrected | duty / 企业 / 予以终止 / general | high | 第17条主干是法定终止事由触发的主体终止义务；应避免仅留下无所指的“下列”。 原文“第十七条　集体企业有下列原因之一的，应当予以终止：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a17-p1-一-51 | corrected | duty / 企业 / 申请解散并经原审批部门批准后终止 / general | high | 第17条第（一）项是终止事由和程序条件，不是独立的审批程序；应继承终止主干。 原文“(一)企业无法继续经营而申请解散，经原审批部门批准；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a17-p2-二-52 | corrected | effect / 企业 / 依法被撤销后终止 / general | high | 第17条第（二）项是法定终止事由，应表达撤销触发终止的效果并继承主干。 原文“(二)依法被撤销；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a17-p3-三-53 | corrected | effect / 企业 / 依法宣告破产后终止 / general | high | 第17条第（三）项是法定终止事由，应表达破产宣告触发终止的效果并继承主干。 原文“(三)依法宣告破产；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a17-p4-四-54 | corrected | effect / 企业 / 因其他原因终止 / general | high | 第17条第（四）项是兜底终止事由，应与“下列”主干连接，不能只剩无所指条件。 原文“(四)其他原因。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a18-p0-root-55 | corrected | duty / 企业 / 依照国家有关规定清算企业财产 / general | high | 第18条第一句是终止后的清算义务；原文没有在实例条件中保留终止触发条件。 原文“第十八条　集体企业终止，应当依照国家有关规定清算企业财产。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a18-p0-root-56 | corrected | duty / 企业 / 按照法定顺序清偿各种债务和费用 / general | high | 第18条清偿顺序是清算义务的操作规则；本主干应表达按顺序清偿，四项为顺序成员，扩展引文后由成员实例合并。 原文“企业财产按下列顺序清偿各种债务和费用：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a18-p1-一-57 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第18条第（一）项仅列第一顺位费用，不独立设立义务；已合并入同条 root-56 并扩展引文，不再作为孤立 other 实例。 被拒原文“(一)清算工作所需各项费用；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a18-p2-二-58 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第18条第（二）项仅列第二顺位工资和劳动保险费用，已合并入同条 root-56 的清偿顺序规则并扩展引文。 被拒原文“(二)所欠职工工资和劳动保险费用；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a18-p3-三-59 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第18条第（三）项仅列第三顺位所欠税款，已合并入同条 root-56 的清偿顺序规则并扩展引文。 被拒原文“(三)所欠税款；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a18-p4-四-60 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第18条第（四）项仅列第四顺位贷款及其他债务，且银行是债权对象而非义务主体；已合并入同条 root-56 并扩展引文。 被拒原文“(四)所欠银行和信用合作社贷款以及其他债务。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a18-p5-root-61 | corrected | procedure / 企业 / 对同一顺序不足清偿的债权按照比例分配 / general | high | 第18条末句是同一顺位不足时的比例分配规则；主体是企业，不是银行；条件就是不足清偿同一顺序。 原文“不足清偿同一顺序的清偿要求的，按照比例分配。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a19-p0-root-62 | corrected | procedure / 企业 / 处理财产清算后的剩余财产 / general | high | 第19条主干是清算后剩余财产处理程序，不是仅泛称“按照下列办法处理”，应保留清算后剩余财产条件。 原文“第十九条　集体企业财产清算后的剩余财产，按照下列办法处理：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a19-p1-一-63 | corrected | duty / 企业 / 按照投资入股金额占企业总资产的比例从剩余财产中偿还投资人 / general | high | 第19条第（一）项义务主体是企业，不是个人；动作是按相同比例偿还，投资入股情形是条件。 原文“(一)有国家、本企业外的单位和个人以及本企业职工个人投资入股的，应当依照其投资入股金额占企业总资产的比例，从企业剩余财产中按相同的比例偿还；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a19-p2-二-64 | corrected | prohibition / 企业上级管理机构 / 挪作他用 / general | high | 第19条第（二）项主体是上级管理机构；核心禁止是挪作他用，指定用途和专款专用应保留为条件。 原文“(二)其余财产，由企业上级管理机构作为该企业职工待业和养老救济、就业安置和职业培训等费用，专款专用，不得挪作他用。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a20-p0-root-65 | corrected | duty / 企业 / 办理注销登记并公告 / general | high | 第20条是终止后的注销登记公告义务；原实例遗漏终止条件。 原文“第二十条　集体企业终止，必须依照《中华人民共和国企业法人登记管理条例》的规定办理注销登记并公告。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p0-root-66 | corrected | right / 企业 / 享有下列权利 / general | high | 第21条主干确认集体企业权利能力范围；应标 right 并保留法律法规范围条件。 原文“第二十一条　集体企业在国家法律、法规的规定范围内享有下列权利：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p1-一-67 | corrected | right / 企业 / 对全部财产享有占有、使用、收益和处分权利并拒绝任何形式的平调 / general | high | 第21条第（一）项是财产权及拒绝平调，非 liability；应删除 consequences 对原文的重复并继承权利主干。 原文“(一)对其全部财产享有占有、使用、收益和处分的权利，拒绝任何形式的平调；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p2-二-68 | corrected | right / 企业 / 自主安排生产、经营、服务活动 / general | high | 第21条第（二）项是自主经营权利，非无模态 other；原条件只是动作自引用。 原文“(二)自主安排生产、经营、服务活动；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p3-三-69 | corrected | right / 企业 / 自行确定产品价格、劳务价格 / general | high | 第21条第（三）项是定价权；除外部分是适用边界，应写入条件，而非混在条件句中。 原文“(三)除国家规定由物价部门和有关主管部门控制价格的以外，企业有权自行确定产品价格、劳务价格；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p4-四-70 | corrected | right / 企业 / 依照国家规定与外商谈判并签订合同提取和使用分成的外汇收入 / general | high | 第21条第（四）项是企业对外经济活动权利；应继承第21条权利主干。 原文“(四)企业有权依照国家规定与外商谈判并签订合同，提取和使用分成的外汇收入；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p5-五-71 | corrected | right / 企业 / 依照国家信贷政策的规定向有关专业银行申请贷款 / general | high | 第21条第（五）项是企业申请贷款的权利，国家不是行为主体；应继承权利主干。 原文“(五)依照国家信贷政策的规定向有关专业银行申请贷款；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p6-六-72 | corrected | right / 企业 / 依照国家规定确定经济责任制形式工资形式和奖金分红办法 / general | high | 第21条第（六）项是企业自主管理权利，不是国家程序；应继承权利主干。 原文“(六)依照国家规定确定适合本企业情况的经济责任制形式、工资形式和奖金、分红办法；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p7-七-73 | corrected | right / 企业 / 享受国家政策规定的各种优惠待遇 / general | high | 第21条第（七）项是集体企业享受优惠待遇的权利，国家不是主体。 原文“(七)享受国家政策规定的各种优惠待遇；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p8-八-74 | corrected | right / 企业 / 吸收集资入股联营投资并持有其他企业的股份 / general | high | 第21条第（八）项是投资联营权利，应标 right 并继承权利主干。 原文“(八)吸收职工和其他企业、事业单位、个人集资入股，与其他企业、事业单位联营，向其他企业、事业单位投资，持有其他企业的股份；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p9-九-75 | corrected | right / 企业 / 按照国家规定决定机构设置人员编制劳动组织形式和用工办法录用和辞退职工 / general | high | 第21条第（九）项是企业用工管理权，不是国家程序；应继承权利主干。 原文“(九)按照国家规定决定本企业的机构设置、人员编制、劳动组织形式和用工办法，录用和辞退职工；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a21-p10-十-76 | corrected | right / 企业 / 奖惩职工 / general | high | 第21条第（十）项是企业管理权，主体应为企业并继承权利主干。 原文“(十)奖惩职工。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a22-p0-root-77 | corrected | duty / 企业 / 承担下列义务 / general | high | 第22条主干是集体企业义务，应保留为企业义务主干。 原文“第二十二条　集体企业应当承担下列义务：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a22-p1-一-78 | corrected | duty / 企业 / 遵守国家法律法规接受国家计划指导 / general | high | 第22条第（一）项义务主体是企业，不是国家；应继承第22条义务主干。 原文“(一)遵守国家法律、法规，接受国家计划指导；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a22-p2-二-79 | corrected | duty / 企业 / 依法缴纳税金和交纳费用 / general | high | 第22条第（二）项是纳税交费义务，不是 other；主体是企业。 原文“(二)依法缴纳税金和交纳费用；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a22-p3-三-80 | corrected | duty / 企业 / 依法履行合同 / general | high | 第22条第（三）项是合同履行义务，不是 other；主体是企业。 原文“(三)依法履行合同；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a22-p4-四-81 | corrected | duty / 企业 / 改善经营管理推进技术进步提高经济效益 / general | high | 第22条第（四）项是经营管理义务，不是 other；主体是企业。 原文“(四)改善经营管理，推进技术进步，提高经济效益；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a22-p5-五-82 | corrected | duty / 企业 / 保证产品质量和服务质量并对用户和消费者负责 / general | high | 第22条第（五）项义务主体是企业，消费者是负责对象；应标 duty。 原文“(五)保证产品质量和服务质量，对用户和消费者负责；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a22-p6-六-83 | corrected | duty / 企业 / 贯彻安全生产制度落实劳动保护和环境保护措施 / general | high | 第22条第（六）项义务主体是企业，不是消费者；应标 duty。 原文“(六)贯彻安全生产制度，落实劳动保护和环境保护措施；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a22-p7-七-84 | corrected | duty / 企业 / 做好企业内部的安全保卫工作 / general | high | 第22条第（七）项是企业内部安保义务；虽主体正确，仍须将 other 改为 duty 并继承义务主干。 原文“(七)做好企业内部的安全保卫工作；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a22-p8-八-85 | corrected | duty / 企业 / 维护职工合法权益尊重民主管理权利改善劳动条件做好计划生育工作提高职工物质文化生活水平 / general | high | 第22条第（八）项是系列职工权益保障义务；应标 duty 并继承第22条。 原文“(八)维护职工合法权益，尊重职工的民主管理权利，改善劳动条件，做好计划生育工作，提高职工物质文化生活水平；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a22-p9-九-86 | corrected | duty / 企业 / 加强职工各项教育培训并提高职工队伍素质 / general | high | 第22条第（九）项是教育培训义务；应标 duty 并继承第22条。 原文“(九)加强对职工的思想政治教育、法制教育、国防教育、科学文化教育和技术业务培训，提高职工队伍素质。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a23-p0-root-87 | corrected | right / 企业 / 按照国家规定自愿组建参加和退出联合经济组织并依章程享受权利承担义务 / general | high | 第23条是企业结社与组织参与权，权利主体、动作及国家规定和章程依据均应保留。 原文“第二十三条　集体企业有权按照国家规定自愿组建、参加和退出集体企业的联合经济组织，并依照该联合经济组织的章程规定，享受权利，承担义务。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a24-p0-root-88 | corrected | effect / 个人 / 成为该集体企业的职工 / general | high | 第24条是职工身份取得效果，三条件须同时满足；主体是申请人个人，不是企业。 原文“第二十四条　凡本人提出申请，承认并遵守集体企业章程，被企业招收，即可成为该集体企业的职工。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a25-p0-root-89 | corrected | right / 职工 / 享有下列权利 / general | high | 第25条主干是职工权利，不是法律程序；主体应为职工并保留法律法规范围。 原文“第二十五条　职工依照法律、法规的规定，在集体企业内享有下列权利：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a25-p1-一-90 | corrected | right / 职工 / 享有企业各级管理职务的选举权和被选举权 / general | high | 第25条第（一）项是职工选举权和被选举权，不是企业事项；应继承职工权利主干。 原文“(一)企业各级管理职务的选举权和被选举权；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a25-p2-二-91 | corrected | right / 职工 / 参加企业民主管理并监督企业活动和管理人员工作 / general | high | 第25条第（二）项是职工民主管理监督权；主体应为职工并继承主干。 原文“(二)参加企业民主管理，监督企业各项活动和管理人员的工作；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a25-p3-三-92 | corrected | right / 职工 / 参加劳动并享受劳动报酬劳动保护劳动保险医疗保健和休息休假 / general | high | 第25条第（三）项是职工劳动权益，非其他；应继承职工权利主干。 原文“(三)参加劳动并享受劳动报酬、劳动保护、劳动保险、医疗保健和休息、休假的权利；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a25-p4-四-93 | corrected | right / 职工 / 接受职业技术教育和培训并按照国家规定评定业务技术职称 / general | high | 第25条第（四）项是职工教育培训与职称评定权，国家不是主体；应继承主干。 原文“(四)接受职业技术教育和培训，按照国家规定评定业务技术职称；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a25-p5-五-94 | corrected | right / 职工 / 辞职 / general | high | 第25条第（五）项是职工辞职权；主体应为职工并继承职工权利主干。 原文“(五)辞职；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a25-p6-六-95 | corrected | right / 职工 / 享受退休养老待遇 / general | high | 第25条第（六）项是职工退休养老待遇权；主体应为职工并继承主干。 原文“(六)享受退休养老待遇；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a25-p7-七-96 | corrected | right / 职工 / 享有其他权利 / general | high | 第25条第（七）项是开放性职工权利兜底，应连接职工权利主干而非无所指的“下列”。 原文“(七)其他权利。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a26-p0-root-97 | corrected | duty / 职工 / 履行下列义务 / execution | high | 第26条主干义务主体明确为职工，不应标未标明；履行义务阶段为执行。 原文“第二十六条　职工应当履行下列义务：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a26-p1-一-98 | corrected | duty / 职工 / 遵守法律法规和集体企业规章制度劳动纪律以主人态度从事劳动做好本职工作 / execution | high | 第26条第（一）项是职工守法守纪和劳动义务，国家不是主体；应继承第26条。 原文“(一)遵守国家的法律、法规和集体企业的规章制度、劳动纪律，以企业主人的态度从事劳动，做好本职工作；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a26-p2-二-99 | corrected | duty / 职工 / 执行职工代表大会决议并完成任务 / execution | high | 第26条第（二）项是职工执行决议和完成任务义务，国家不是主体；应继承第26条。 原文“(二)执行职工(代表)大会决议，完成任务；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a26-p3-三-100 | corrected | duty / 职工 / 维护企业的集体利益 / execution | high | 第26条第（三）项是职工义务，企业不是主体；应标 duty 并继承第26条。 原文“(三)维护企业的集体利益；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a26-p4-四-101 | corrected | duty / 职工 / 努力学习政治文化和科技知识不断提高自身素质 / execution | high | 第26条第（四）项是职工学习义务，企业不是主体；应标 duty 并继承第26条。 原文“(四)努力学习政治、文化和科技知识，不断提高自身素质；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a26-p5-五-102 | corrected | duty / 职工 / 履行法律法规和企业章程规定的其他义务 / execution | high | 第26条第（五）项是职工其他义务的兜底，法律不是主体；应继承第26条。 原文“(五)法律、法规和企业章程规定的其他义务。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a27-p0-root-103 | corrected | duty / 企业 / 建立健全职工代表大会制度 / general | high | 第27条主干是建立健全职工（代表）大会制度的强制义务，应作为三项规模规则的主干。 原文“第二十七条　集体企业必须建立、健全职工(代表)大会制度：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a27-p1-一-104 | corrected | duty / 企业 / 建立职工大会制度 / general | high | 第27条第（一）项是100人以下企业的强制制度义务，非 other；应继承第27条。 原文“(一)100人以下的集体企业，建立职工大会制度；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a27-p2-二-105 | corrected | duty / 企业 / 建立职工代表大会制度 / general | high | 第27条第（二）项是300人以上企业的强制制度义务，非 other；应继承第27条。 原文“(二)300人以上的集体企业建立职工代表大会制度；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a27-p3-三-106 | corrected | duty / 企业 / 建立职工大会或者职工代表大会制度 / general | high | 第27条第（三）项是中间规模企业的强制制度义务，具体形式由企业自定；应继承主干。 原文“(三)100人以上300人以下的集体企业，建立职工大会或者职工代表大会制度，由企业自定。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a27-p4-root-107 | corrected | procedure / 职工 / 选举职工代表大会代表 / general | high | 第27条末段第一句是代表选举程序；职工是选举主体，不应误承第（三）项规模条件。 原文“职工代表大会代表由职工选举产生。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a27-p4-root-108 | corrected | duty / 职工代表大会代表 / 具备思想进步工作积极联系群众和有参加民主管理能力的资格 / general | high | 第27条末段第二句是代表资格要求，不是企业身份；应删除错误规模条件继承。 原文“代表应当是思想进步、工作积极、联系群众、有参加民主管理能力的职工。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a28-p0-root-109 | corrected | right / 集体企业职工代表大会 / 行使下列职权 / general | high | 第28条主干配置职工（代表）大会职权，应标 right 并明确大会主体。 原文“第二十八条　集体企业的职工(代表)大会在国家法律、法规的规定范围内行使下列职权：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a28-p1-一-110 | corrected | right / 集体企业职工代表大会 / 制定修改集体企业章程 / general | high | 第28条第（一）项是大会章程制定修改权，非 other；应继承第28条。 原文“(一)制定、修改集体企业章程；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a28-p2-二-111 | corrected | right / 集体企业职工代表大会 / 按照国家规定选举罢免聘用解聘厂长经理和副厂长副经理 / general | high | 第28条第（二）项是大会人事职权，国家不是主体；应标 right 并继承主干。 原文“(二)按照国家规定选举、罢免、聘用、解聘厂长(经理)、副厂长(副经理)；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a28-p3-三-112 | corrected | right / 集体企业职工代表大会 / 审议厂长提交议案并决定经营管理重大问题 / general | high | 第28条第（三）项是大会审议决定权；应明确议案提交条件并继承主干。 原文“(三)审议厂长(经理)提交的各项议案，决定企业经营管理的重大问题；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a28-p4-四-113 | corrected | right / 集体企业职工代表大会 / 审议并决定职工工资奖金分红住宅分配和职工生活福利重大事项 / general | high | 第28条第（四）项是大会重大事项审议决定权，应标 right 并继承主干。 原文“(四)审议并决定企业职工工资形式、工资调整方案、奖金和分红方案、职工住宅分配方案和其他有关职工生活福利的重大事项；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a28-p5-五-114 | corrected | right / 集体企业职工代表大会 / 审议并决定职工奖惩办法和其他重要规章制度 / general | high | 第28条第（五）项是大会规章制度审议决定权，应标 right 并继承主干。 原文“(五)审议并决定企业的职工奖惩办法和其他重要规章制度；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a28-p6-六-115 | corrected | right / 集体企业职工代表大会 / 行使法律法规和企业章程规定的其他职权 / general | high | 第28条第（六）项是大会其他职权兜底，法律不是主体；应继承主干。 原文“(六)法律、法规和企业章程规定的其他职权。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a29-p0-root-116 | corrected | duty / 集体企业职工代表大会 / 依照企业章程规定定期召开大会 / general | high | 第29条是会议定期召开义务和最低频次，不是仅“少于两次”的禁止残片；频次应进入 time_scope。 原文“第二十九条　职工(代表)大会依照企业章程规定定期召开，但每年不得少于两次。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a30-p0-root-117 | corrected | permission / 集体企业职工代表大会 / 设立常设机构负责大会闭会期间的工作 / general | high | 第30条第一款许可主体是职工代表大会，不是企业；动作及闭会期间职责正确。 原文“第三十条　集体企业的职工代表大会，可以设立常设机构，负责职工代表大会闭会期间的工作。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a30-p1-root-118 | corrected | procedure / 集体企业职工代表大会 / 规定常设机构的人员组成产生方式职权范围及名称并报上级管理机构备案 / general | high | 第30条第二款规定大会确定常设机构事项并报备案；主体不是泛称机构，条件是已设常设机构。 原文“常设机构的人员组成、产生方式、职权范围及名称，由集体企业职工代表大会规定，报上级管理机构备案。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a31-p0-root-119 | corrected | other / 企业 / 实行厂长经理负责制 / general | high | 第31条第一句是组织治理规则，其他模态可保留；动作应去除条号并仅保留实行负责制。 原文“第三十一条　集体企业实行厂长(经理)负责制。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a31-p0-root-120 | corrected | duty / 厂长（经理） / 对职工代表大会负责 / general | high | 第31条第二句前段是厂长对大会负责的义务，后段是法定代表人身份效果；主体不是企业，身份效果应入 consequence。 原文“厂长(经理)对企业职工(代表)大会负责，是集体企业的法定代表人。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a32-p0-root-121 | corrected | procedure / 集体企业职工代表大会 / 选举或者招聘产生厂长经理 / general | high | 第32条第一句是厂长产生程序，主体是大会；原 other 与条号整句动作应重构。 原文“第三十二条　厂长(经理)由企业职工代表大会选举或者招聘产生。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a32-p0-root-122 | corrected | duty / 省、自治区、直辖市人民政府 / 规定选举和招聘的具体办法 / general | high | 第32条第二句是省级政府制定具体办法的职权义务，不是 other；应保留主体并将办法制定作为动作。 原文“选举和招聘的具体办法，由省、自治区、直辖市人民政府规定。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a32-p1-root-123 | corrected | permission / 集体企业联合经济组织 / 任免厂长经理 / general | high | 第32条第三款许可主体是联合经济组织，不是企业；投资开办情形是条件。 原文“由集体企业联合经济组织投资开办的集体企业，其厂长(经理)可以由该联合经济组织任免。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a32-p2-root-124 | corrected | permission / 上级管理机构 / 按照国家有关规定任免厂长经理 / general | high | 第32条第四款许可主体是上级管理机构，不是国家；应保留投资主体和国家投资比例条件。 原文“投资主体多元化的集体企业，其中国家投资达到一定比例的，其厂长(经理)可以由上级管理机构按照国家有关规定任免。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a33-p0-root-125 | corrected | duty / 厂长（经理） / 具备下列条件 / general | high | 第33条主干是厂长任职资格义务，主体明确，不应标未标明。 原文“第三十三条　厂长(经理)应当具备下列条件：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a33-p1-一-126 | corrected | duty / 厂长（经理） / 懂得法律法规方针政策并坚持社会主义经营方向 / general | high | 第33条第（一）项是厂长资格条件，不是法律主体的 other；应继承第33条。 原文“(一)懂得有关法律、法规和方针、政策，坚持企业的社会主义经营方向；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a33-p2-二-127 | corrected | duty / 厂长（经理） / 熟悉本行业业务善于经营管理并有组织领导能力 / general | high | 第33条第（二）项是厂长业务能力资格，组织不是主体；应继承主干。 原文“(二)熟悉本行业业务，善于经营管理，有组织领导能力；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a33-p3-三-128 | corrected | duty / 厂长（经理） / 热爱集体廉洁奉公联系群众并有民主作风 / general | high | 第33条第（三）项是厂长政治作风资格，组织不是主体；应继承主干。 原文“(三)热爱集体、廉洁奉公，联系群众，有民主作风；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a33-p4-四-129 | corrected | duty / 厂长（经理） / 具备法律法规规定的其他条件 / general | high | 第33条第（四）项是厂长其他法定资格，法律不是主体；应继承主干。 原文“(四)法律、法规规定的其他条件。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a34-p0-root-130 | corrected | right / 厂长（经理） / 行使下列职权 / general | high | 第34条主干配置厂长职权，应标 right 并明确厂长主体。 原文“第三十四条　厂长(经理)在法律、法规的规定范围内行使下列职权：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a34-p1-一-131 | corrected | right / 厂长（经理） / 领导和组织企业日常生产经营和行政工作 / general | high | 第34条第（一）项是厂长日常领导组织职权，不是组织主体的 other；应继承主干。 原文“(一)领导和组织企业日常生产经营和行政工作；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a34-p2-二-132 | corrected | right / 厂长（经理） / 主持编制并向职工代表大会提出中长期发展规划年度生产经营计划和固定资产投资方案 / general | high | 第34条第（二）项是厂长规划计划职权；应标 right、明确主体并继承主干。 原文“(二)主持编制并向职工(代表)大会提出企业的中长期发展规划、年度生产经营计划、固定资产投资方案；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a34-p3-三-133 | corrected | right / 厂长（经理） / 主持编制并提出机构设置方案并决定劳动组织调整方案 / general | high | 第34条第（三）项是厂长机构与劳动组织职权，应标 right 并继承主干。 原文“(三)主持编制并向职工(代表)大会提出企业机构设置的方案，决定劳动组织的调整方案；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a34-p4-四-134 | corrected | right / 厂长（经理） / 按照国家规定任免聘任解聘企业中层行政领导干部 / general | high | 第34条第（四）项是厂长人事职权，国家不是主体；但书是明确例外，应分别放入 exceptions。 原文“(四)按照国家规定任免或者聘任、解聘企业中层行政领导干部，但法律、法规另有规定的，从其规定；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a34-p5-五-135 | corrected | right / 厂长（经理） / 提出年度财务预算决算方案和利润分配方案 / general | high | 第34条第（五）项是厂长提案职权，应标 right 并继承主干。 原文“(五)提出企业年度财务预算、决算方案和利润分配方案；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a34-p6-六-136 | corrected | right / 厂长（经理） / 提出经济责任制工资调整劳动保护奖惩办法等重要方案和规章制度 / general | high | 第34条第（六）项是厂长提案职权，应标 right 并继承主干。 原文“(六)提出企业的经济责任制方案、工资调整方案、劳动保护措施方案、奖惩办法和其他重要的规章制度；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a34-p7-七-137 | corrected | right / 厂长（经理） / 奖惩职工 / general | high | 第34条第（七）项是厂长奖惩职权，应标 right 并继承主干。 原文“(七)奖惩职工；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a34-p8-八-138 | corrected | right / 厂长（经理） / 提出召开职工代表大会的建议 / general | high | 第34条第（八）项是厂长特殊情况下会议建议权；特殊情况应作为条件，并继承主干。 原文“(八)遇到特殊情况时，提出召开职工(代表)大会的建议；”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a34-p9-九-139 | corrected | right / 厂长（经理） / 行使企业章程规定的其他职权 / general | high | 第34条第（九）项是厂长其他章程职权兜底，应继承主干。 原文“(九)企业章程规定的其他职权。”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a35-p0-root-140 | corrected | duty / 厂长（经理） / 履行下列职责 / general | high | 第35条主干是厂长职责义务，主体明确，不应标未标明或 other。 原文“第三十五条　厂长(经理)有下列职责：”。 |
| external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a35-p1-一-141 | corrected | duty / 厂长（经理） / 贯彻执行方针政策遵守法律法规并执行职工代表大会决议 / execution | high | 第35条第（一）项是厂长执行职责，国家不是主体；应标 duty 并继承第35条。 原文“(一)贯彻执行党和国家的方针、政策，遵守国家的法律、法规，执行职工(代表)大会的决议；”。 |
