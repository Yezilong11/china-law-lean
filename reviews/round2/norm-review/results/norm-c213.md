# norm-c213 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c213.jsonl` 全部 **100** 个实例，覆盖《放射性同位素与射线装置安全和防护条例》第37—61条。
- 原文依据：逐条读取 `data/normalized/external-audit-ff8080816f3cbb3c016f412c3e031b23.json` 对应条文；程序校验确认 **100/100 quote 均为对应条文连续原文**，故所有 `corrected_quote` 均为 null。
- 库存核对：逐条比对 `data/semantic/inventory_v2.json` 的 template、applicability、span、inherited_from、table；compact 切片除将 conditions 对象压成文本外，与 inventory 语义一致。100条均为 `region=main`、`table={}`。
- 专家意见：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。两项 major 针对劳动合同法、立法法，不直接涉及本切片；沿用其“复合主体不得泛化、动作不得为条号/连接词残片、责任触发条件不得丢失、定义不得复作条件”的口径。skipped-fragments 的15份文档不含本切片，故无 skipped fragment 需恢复。
- 官方链接：全部使用 normalized 文件记录的国家法律法规数据库详情页；未猜造URL，未以外部网页改写仓内版本。

## 二、判定口径

1. **主体**：义务/禁止主体为实际义务人，权利主体为权利人，程序主体为执行机关；处罚/刑责实例的 `actor_role` 表示为责任承担者，处罚执行机关保留在动作或后果中。复合机关保留完整名称。
2. **动作与后果**：`action_key` 去除条号、项号和整句条件/处罚拼接；完整原文留在 `action_text`。罚款、没收、处分、刑责等写入 `consequence`。
3. **条件与继承**：主体短语不再机械复作条件；行为情境、违法触发、情节和期限入 conditions/time_scope。后续制裁直接继承真正前置程序，不把前序处罚动作堆成后续刑责条件。
4. **阶段**：放射诊疗服务用 `service`，预案编制用 `planning`，事故处置/报告/救援用 `emergency_response`，监督检查/立案侦查用 `investigation`，处罚和责任追究用 `execution`。
5. **拆分/合并/拒绝**：同句不同模态或不同主体动作已在现有实例间拆分；纯枚举项保留为继承主规则的条件实例，不拒绝为噪声。第58条复合制裁须工程另拆权限部分。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 100 | 100% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **95**，medium **5**，low **0**。需要修正继承关系的实例 **65** 条。

## 四、重点修复

- **主体错绑**：第39条金属冶炼厂、第42条事故单位/三部门/地方政府、第44条三部门与国务院指定部门、第46条被检查单位、第47条监督员、第49条任何单位和个人、第50—51条直接责任人员、第52—61条违法单位等均已纠正。
- **定义与分类**：第40条四项定义的 conditions 全部清空；重大/较大定义不再错抄特别重大定义，一般定义不再把受照人员当主体。
- **条件污染**：第42条禁止缓报不再继承“特殊情况”；第44条相互通报不再继承医疗应急；第50—51条刑责不再把行政处分当条件；第54—55、60条刑责不再把逾期/罚款/吊销当条件。
- **继承修复**：第41条内容项直接继承内容义务；第43条措施项继承临时控制权力；第44条职责项继承职责总述；第46条配合/禁止分别继承监督检查；第50—60条后续制裁和枚举项直接继承对应主干。
- **模态与阶段**：第44条“负责”职责改 duty；第50—51条分项改 liability；第52—60条分项作为程序触发条件；第41条规划、第42—45条应急响应、第38条诊疗服务阶段均已调整。
- **复合规则**：第58条 root-198 原仅抽“可以暂扣/吊销”，丢失强制收缴和罚款；本结果保留强制制裁并明确要求另拆权限实例。第59条 root-204 的复合后果保留在一条 penalty 中，建议后续再拆费用承担。

## 五、需工程修复清单

| 优先级 | 问题 | 涉及实例/条文 | 建议 |
|---|---|---|---|
| P0 | 主体泛化或对象作主体 | 第38—49条多数实例 | 按结果中的完整 actor_role 重建；禁止把“部门/政府/机构/人员/国家”等泛称替代明文复合主体。 |
| P0 | 条号/项号进入动作 | 第40、50—61条大量实例 | action_key 仅保留规范动作；条号留在 span/quote，项号留在 item。 |
| P0 | 定义和后续规则条件污染 | 第40条 root-118/119/120/121，第42条 root-134，第44条 root-143，第54—55、60条刑责 | 清空定义条件；刑责条件仅保留触发行为与构成犯罪；禁止链式复制无关前句。 |
| P0 | 复合模态丢失 | 第58条 root-198 | 强制收缴/罚款与“可以”暂扣/吊销必须拆为 penalty 与 permission 两例。 |
| P1 | 枚举项未继承主干 | 第41、43、44、50—52、56—60条分项 | 直接 inherited_from 对应总述主干，不继承上一枚举项；条件保留本项行为。 |
| P1 | 处罚主体与执行机关混淆 | 第50—61条 | penalty/liability 的 actor_role 用责任承担者；执行机关写入 action/consequence。 |
| P1 | 阶段词汇不足 | 第38、41—45条 | 建议正式纳入 service/planning/emergency_response，并保持与现有 investigation/execution 的边界。 |
| P2 | 复合义务粒度 | 第38、42、44、45、59条 | 按“主体+动作+模态”继续细分；第45条送医与请求现场救治可保留为择一方式。 |

## 六、需仲裁清单

- **schema口径**：本报告将 penalty/liability 的 actor_role 定义为责任承担者，procedure 的 actor_role 定义为程序执行主体。若项目统一采用“动作发出者”口径，第50—61条需在汇总层做一致性映射。
- **阶段枚举**：本报告使用 `planning`、`emergency_response` 两个细分阶段；若下游只接受现有枚举，应映射为 general/investigation，但会损失应急规划与事故响应的区分。
- **分类/资格模态**：第40条分类规则用 other，第47条任职资格用 other；若项目设 classification/qualification 模态，可在不改变主体和条件的前提下映射。
- **主体推断**：第55条未明列行为人类别，本报告用“实施……行为的主体”；第61条用“造成辐射事故的主体”，不擅自缩窄为“单位”。如项目要求仅使用明文主体，可改为“未标明”。
- 无需外部法律事实仲裁的实例；本切片没有 `needs_legal_review`。

## 七、逐条覆盖索引

| # | norm_id | 条/项 | verdict | 置信度 | 核心判断 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a37-p0-root-113` | 37/p0 | corrected | high | 禁令主体原文省略，保留未标明；动作和“不合格的产品”对象条件正确，但本句是独立禁止，不应继承上一句产品符合辐射防护要求的义务。 |
| 2 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a38-p0-root-114` | 38/p0 | corrected | high | 主体应为使用放射性同位素和射线装置进行放射诊疗的医疗卫生机构，不能泛称机构；本条贯穿放射诊疗服务过程，非一般决定前阶段。动作完整，但工程上宜按质量保证方案、监测规范、避免不必要照射、告知义务拆分。 |
| 3 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a39-p0-root-115` | 39/p0 | corrected | high | “金属冶炼厂”是明文义务主体，原未标明错误；“回收冶炼废旧金属时”是适用情境，不应与主体合并重复。 |
| 4 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a39-p0-root-116` | 39/p0 | corrected | high | 通知义务承接同条金属冶炼厂的监测义务，主体应为金属冶炼厂；条件应仅保留监测中发现问题，及时已入time_scope。 |
| 5 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a40-p0-root-117` | 40/p0 | corrected | medium | 本条是法定事故分类规则，未指明分类机关，主体保留未标明；action_key不得带“第四十条”，分类因素应单列为条件而非复述整句。分类规则用other，若项目将法定分类统一归definition可在schema层映射。 |
| 6 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a40-p1-root-118` | 40/p1 | corrected | high | 定义模态正确；定义命题不是适用条件，conditions应清空；本定义不依赖上一款分类规则的程序性继承。 |
| 7 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a40-p2-root-119` | 40/p2 | corrected | high | 原conditions错抄特别重大辐射事故定义，必须清空；重大辐射事故定义独立，不应链式继承特别重大定义。 |
| 8 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a40-p3-root-120` | 40/p3 | corrected | high | 原conditions错抄特别重大辐射事故定义，必须清空；较大辐射事故定义独立，不应继承重大或特别重大定义。 |
| 9 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a40-p4-root-121` | 40/p4 | corrected | high | “人员”是定义中的受照对象，不是规范主体，actor_role应为未标明；定义全文不应复作conditions。 |
| 10 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a41-p0-root-122` | 41/p0 | corrected | high | 义务主体是县级以上人民政府生态环境主管部门，不能仅标部门；编制并报批应急预案属应急规划阶段。 |
| 11 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a41-p0-root-123` | 41/p0 | corrected | high | 内容义务主体承继应急预案编制机关，不能泛称部门；“下列”不是实质条件，四项内容由后续实例展开。 |
| 12 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a41-p1-一-124` | 41/p1/一 | corrected | high | 本项是应急预案必备内容，继承内容义务root-123；应急机构是内容对象，不是义务主体，动作不得以项号开头。 |
| 13 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a41-p2-二-125` | 41/p2/二 | corrected | high | 本项是应急预案必备内容，主体为编制机关；“应急人员”是内容对象，原conditions整句重复动作，应清空。 |
| 14 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a41-p3-三-126` | 41/p3/三 | corrected | high | 本项是应急预案必备内容，主体为编制机关；人员不是主体，“下列”不是可独立适用条件。 |
| 15 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a41-p4-四-127` | 41/p4/四 | corrected | high | 本项是应急预案内容要求，阶段应为planning而非investigation；调查处理只是预案须载明的程序内容。 |
| 16 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a41-p5-root-128` | 41/p5 | corrected | high | 主体是生产、销售、使用放射性同位素和射线装置的单位，不是人员；本款是事前应急方案制定和准备，阶段应为planning。 |
| 17 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a42-p0-root-129` | 42/p0 | corrected | high | 主体明文列明，原未标明错误；启动应急方案、处置和报告均属辐射事故应急响应，非general。 |
| 18 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a42-p1-root-130` | 42/p1 | corrected | high | 三部门是并列义务主体，不能泛称部门；条件应只保留接到报告，现场调查、控制影响和上报属事故应急响应。 |
| 19 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a42-p2-root-131` | 42/p2 | corrected | high | 主体包括县级以上地方人民政府及其有关部门，原遗漏有关部门；本款为事故信息报告，阶段应为应急响应。 |
| 20 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a42-p2-root-132` | 42/p2 | corrected | high | 主体是省级人民政府和国务院有关部门的复合主体，不能仅标部门；4小时期限正确，并应继承同款一般报告义务root-131。 |
| 21 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a42-p2-root-133` | 42/p2 | corrected | high | “可以”赋予特殊情况下越级直接报告权，主体为事故发生地人民政府及其有关部门；本款继承一般报告义务，但不是其必经程序。 |
| 22 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a42-p3-root-134` | 42/p3 | corrected | high | 本款是独立普遍禁止，不能继承上一款“特殊情况”条件；主体原文省略，保留未标明。 |
| 23 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a43-p0-root-135` | 43/p0 | corrected | high | 权力主体是县级以上人民政府生态环境主管部门；触发条件包括事故发生与有证据证明可能发生两种情形，“下列”不是条件。 |
| 24 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a43-p1-一-136` | 43/p1/一 | corrected | high | 本项是第43条临时控制权力之一，应继承root-135的right模态和触发条件；主体不是泛称部门，动作不得以项号开头。 |
| 25 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a43-p2-二-137` | 43/p2/二 | corrected | high | “组织”是谓语动词，不是主体；本项为临时控制权力，应继承root-135，主体为县级以上生态环境主管部门。 |
| 26 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a44-p0-root-138` | 44/p0 | corrected | high | 主体应保留“有关”限定，不能泛称政府；启动并组织实施预案属事故应急响应。 |
| 27 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a44-p1-root-139` | 44/p1 | corrected | high | 三部门是并列法定职责主体，不是政府；本款为应急职责总述，模态应为duty而非procedure。 |
| 28 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a44-p2-一-140` | 44/p2/一 | corrected | high | 本项主体为生态环境主管部门；“负责”表明法定职责，模态应为duty，动作不得以项号开头，并直接继承职责总述root-139。 |
| 29 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a44-p3-二-141` | 44/p3/二 | corrected | high | 本项主体为公安部门；立案侦查和追缴是法定职责，模态duty，阶段investigation，直接继承root-139。 |
| 30 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a44-p4-三-142` | 44/p4/三 | corrected | high | 本项主体为卫生主管部门；医疗应急属法定职责，非一般other，直接继承root-139。 |
| 31 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a44-p5-root-143` | 44/p5 | corrected | high | 主体为三部门；原conditions错抄卫生主管部门医疗应急，应改为应急工作情境；相互通报属应急响应职责。 |
| 32 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a44-p5-root-144` | 44/p5 | corrected | high | 主体是国务院指定的部门，不是国务院；根据已确定性质和级别是程序条件，国际信息通报属应急职责。 |
| 33 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a45-p0-root-145` | 45/p0 | corrected | high | 主体是发生辐射事故的单位，原未标明错误；送医治疗与请求现场救治是择一履行方式，立即义务应保留。 |
| 34 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a46-p0-root-146` | 46/p0 | corrected | high | 监督检查主体包括生态环境主管部门和其他有关部门，不能泛称部门；本条阶段investigation正确。 |
| 35 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a46-p1-root-147` | 46/p1 | corrected | high | 义务主体是被检查单位，不是部门；本句正向配合义务应继承监督检查主干root-146。 |
| 36 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a46-p1-root-148` | 46/p1 | corrected | high | 禁止对象是被检查单位，不是部门；拒绝和阻碍的客体是监督检查，应直接继承root-146而非与正向配合实例互相继承。 |
| 37 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a47-p0-root-149` | 47/p0 | corrected | high | 配备义务主体为县级以上人民政府生态环境主管部门，不能仅标部门。 |
| 38 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a47-p0-root-150` | 47/p0 | corrected | medium | 本条是监督员任职资格规则，主体应为辐射防护安全监督员；三项资格应结构化保留。原将政府当主体并将整句复作条件均不正确。模态用other；若项目设qualification可统一映射。 |
| 39 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a47-p0-root-151` | 47/p0 | corrected | high | 义务主体是辐射防护安全监督员，不是政府；任职资格规则是身份前提，定期义务应保留并继承root-150。 |
| 40 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a48-p0-root-152` | 48/p0 | corrected | high | 本条是行政机关责令整改程序，主体为县级以上生态环境主管部门；触发条件为监督检查中发现不符合原发证条件，不应复述整句。 |
| 41 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a48-p1-root-153` | 48/p1 | corrected | high | 主体为监督检查人员；原“人员”过泛，条件准确，义务内容包括出示证件和保密。 |
| 42 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a49-p0-root-154` | 49/p0 | corrected | high | 检举权主体是任何单位和个人，不能仅标个人；本款为权利配置，阶段general正确。 |
| 43 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a49-p0-root-155` | 49/p0 | corrected | high | 本款检举权同样由任何单位和个人享有，原部门是举报对象而非权利主体；与上一款是并列举报权，无继承关系。 |
| 44 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a49-p0-root-156` | 49/p0 | corrected | high | 义务主体是接到举报的有关人民政府和部门；条件应仅保留接到举报，核实处理属举报调查阶段而非一般execution。 |
| 45 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a50-p0-root-157` | 50/p0 | corrected | high | 行政处分对象是直接负责的主管人员和其他直接责任人员，不是政府；第五十条所列行为是触发枚举，action_key不得带条号或整句处罚全文。 |
| 46 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a50-p0-root-158` | 50/p0 | corrected | high | 刑责主体为本条直接责任人员，条件应为列举行为+构成犯罪；行政处分不是刑责条件，应继承行政责任主干root-157。 |
| 47 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a50-p1-一-159` | 50/p1/一 | corrected | high | 本项是第50条处分/刑责的触发行为，不是独立other；主体为直接责任人员，直接继承root-157。 |
| 48 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a50-p2-二-160` | 50/p2/二 | corrected | high | 本项是第50条责任触发枚举；政府不是受处分主体，动作不得以项号开头，应继承root-157。 |
| 49 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a50-p3-三-161` | 50/p3/三 | corrected | high | 本项是第50条责任触发枚举；主体为直接责任人员，条件保留违法进口转让及不查处/不处理两项择一情形。 |
| 50 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a50-p4-四-162` | 50/p4/四 | corrected | high | 本项是第50条责任触发枚举，非独立执行规范；应继承root-157，主体为直接责任人员。 |
| 51 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a50-p5-五-163` | 50/p5/五 | corrected | high | 本项为第50条兜底责任触发情形；主体为直接责任人员，动作不应以项号开头，直接继承root-157。 |
| 52 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a51-p0-root-164` | 51/p0 | corrected | high | 本条处分对象是生态环境主管部门和其他有关部门的直接责任人员，不能标政府；行为枚举和责任阶段须分别表达。 |
| 53 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a51-p0-root-165` | 51/p0 | corrected | high | 刑责条件应为列举行为+构成犯罪；行政处分不是刑责条件，主体为直接责任人员并继承root-164。 |
| 54 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a51-p1-一-166` | 51/p1/一 | corrected | high | 本项是第51条责任触发行为，不是独立other；主体为直接责任人员并继承root-164。 |
| 55 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a51-p2-二-167` | 51/p2/二 | corrected | high | 本项是第51条责任触发行为，非一般procedure；主体为直接责任人员并继承root-164。 |
| 56 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a52-p0-root-168` | 52/p0 | corrected | high | 本款为行政机关责令停止违法和限期改正程序，主体应为县级以上生态环境主管部门；条件应保留单位及行为枚举。 |
| 57 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a52-p0-root-169` | 52/p0 | corrected | high | 这是逾期不改正后的制裁，责任主体是实施列举行为的单位，不是政府；应继承root-168。 |
| 58 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a52-p0-root-170` | 52/p0 | corrected | high | 没收违法所得是制裁后果，主体为违法单位；条件应同时保留列举违法行为和违法所得，不能整句复述。 |
| 59 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a52-p0-root-171` | 52/p0 | corrected | high | 罚款门槛为违法所得10万元以上，并处关系表明其承接没收违法所得规则；主体为违法单位。 |
| 60 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a52-p0-root-172` | 52/p0 | corrected | high | 本项与root-171是违法所得的择一罚款档次，不能继承没收违法所得；主体为违法单位，条件保留10万元分界。 |
| 61 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a52-p1-一-173` | 52/p1/一 | corrected | high | 本项是第52条责令停止违法程序的适用条件，不是独立other；主体为处罚执行机关并直接继承root-168。 |
| 62 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a52-p2-二-174` | 52/p2/二 | corrected | high | 本项是第52条责任触发枚举；主体为处罚执行机关，动作继承root-168，不能以项号开头。 |
| 63 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a52-p3-三-175` | 52/p3/三 | corrected | high | 本项是第52条责任触发枚举；主体为处罚执行机关，直接继承root-168。 |
| 64 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a52-p4-四-176` | 52/p4/四 | corrected | high | 本项是第52条责任触发枚举；许可证期满未延续是条件，不是独立程序义务，直接继承root-168。 |
| 65 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a52-p5-五-177` | 52/p5/五 | corrected | high | 本项是第52条责任触发枚举；主体为处罚执行机关，直接继承root-168。 |
| 66 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a53-p0-root-178` | 53/p0 | corrected | high | 本款为责令改正并警告的处罚程序，主体为县级以上生态环境主管部门；条件应剥离处罚动作，仅保留变更未办手续行为。 |
| 67 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a53-p0-root-179` | 53/p0 | corrected | high | 逾期不改正后的暂扣/吊销是制裁，责任主体为违法单位；原发证机关是执行机关，不能把政府当受罚主体。 |
| 68 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a54-p0-root-180` | 54/p0 | corrected | high | 本款为责令停止违法和限期改正程序，主体为县级以上生态环境主管部门；触发条件应仅保留终止活动未办变更/注销手续。 |
| 69 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a54-p0-root-181` | 54/p0 | corrected | high | 罚款责任主体为违法单位；条件是逾期不改正，不能复述整句，直接继承root-180。 |
| 70 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a54-p0-root-182` | 54/p0 | corrected | high | 刑责条件为违法行为+造成辐射事故+构成犯罪；逾期不改正和罚款不是刑责要件，应仅继承root-180。 |
| 71 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a55-p0-root-183` | 55/p0 | corrected | medium | 本款是制裁规范，责任主体为实施伪造、变造、转让许可证行为的主体；收缴/吊销/罚款应入action和consequence，不能以条号拼接整句。 |
| 72 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a55-p0-root-184` | 55/p0 | corrected | high | 刑责主体为实施本款违法行为的主体；行政制裁不是刑责条件，直接继承root-183。 |
| 73 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a55-p1-root-185` | 55/p1 | corrected | medium | 本款制裁对象是伪造、变造、转让批准文件的行为主体；处罚动作与条件不应混为整句，主体按行为身份表达。 |
| 74 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a55-p1-root-186` | 55/p1 | corrected | high | “可以”赋予原发证机关在情节严重时吊销许可证的裁量权，主体应为原发证机关；本款不是违法者的义务。 |
| 75 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a55-p1-root-187` | 55/p1 | corrected | high | 刑责只要求本款违法行为+构成犯罪；情节严重和吊销许可证不是刑责要件，不能作为条件堆入。 |
| 76 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a56-p0-root-188` | 56/p0 | corrected | high | 本款为责令改正并警告程序，主体为县级以上生态环境主管部门；条件应保留单位及三项行为枚举。 |
| 77 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a56-p0-root-189` | 56/p0 | corrected | high | 逾期不改正后的暂扣/吊销是制裁，责任主体为违法单位；原发证机关是执行机关。 |
| 78 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a56-p1-一-190` | 56/p1/一 | corrected | high | 本项是第56条责令改正程序的触发条件，不是独立备案程序；主体为处罚执行机关，直接继承root-188。 |
| 79 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a56-p2-二-191` | 56/p2/二 | corrected | high | 本项是第56条责任触发枚举；主体为处罚执行机关，直接继承root-188。 |
| 80 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a56-p3-三-192` | 56/p3/三 | corrected | high | 本项是第56条责任触发枚举；三种交回/贮存方式均为备案义务触发情境，直接继承root-188。 |
| 81 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a57-p0-root-193` | 57/p0 | corrected | high | 本款为责令停止违法和限期改正程序，主体为县级以上生态环境主管部门；条件应保留单位及两项行为枚举。 |
| 82 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a57-p0-root-194` | 57/p0 | corrected | high | 罚款责任主体为违法单位；条件为逾期不改正，不能整句复述，直接继承root-193。 |
| 83 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a57-p1-一-195` | 57/p1/一 | corrected | high | 本项是第57条责任触发枚举；国家有关标准是行为依据，不是主体，直接继承root-193。 |
| 84 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a57-p2-二-196` | 57/p2/二 | corrected | high | 本项是第57条责任触发枚举；国家不是主体，直接继承root-193。 |
| 85 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a58-p0-root-197` | 58/p0 | corrected | high | 本款为责令改正并警告程序，主体为县级以上生态环境主管部门；条件应保留生产单位及四项行为枚举。 |
| 86 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a58-p0-root-198` | 58/p0 | corrected | medium | 原quote同时含强制收缴/罚款与“可以”暂扣/吊销许可证，原实例仅抽权限部分而丢失强制制裁。本实例保留强制收缴和罚款；工程上须另拆原发证机关的裁量权限实例。 |
| 87 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a58-p1-一-199` | 58/p1/一 | corrected | high | 本项是第58条责任触发枚举；主体为处罚执行机关，直接继承root-197。 |
| 88 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a58-p2-二-200` | 58/p2/二 | corrected | high | 本项是第58条责任触发枚举；国务院生态环境主管部门是编码规则制定者，不是义务主体。 |
| 89 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a58-p3-三-201` | 58/p3/三 | corrected | high | 本项是第58条责任触发枚举；国务院生态环境主管部门是备案接收机关，不是受处罚主体。 |
| 90 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a58-p4-四-202` | 58/p4/四 | corrected | high | 本项是第58条责任触发枚举；国务院不是主体，直接继承root-197。 |
| 91 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a59-p0-root-203` | 59/p0 | corrected | high | 本款为责令停止违法和限期改正程序，主体为县级以上生态环境主管部门；条件应保留单位及两项行为枚举。 |
| 92 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a59-p0-root-204` | 59/p0 | corrected | high | 本款是代处理/退役、费用承担和罚款的复合制裁，责任主体为违法单位；条件只为逾期不改正，直接继承root-203。工程上可再将费用承担与罚款分例。 |
| 93 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a59-p1-一-205` | 59/p1/一 | corrected | high | 本项是第59条责任触发枚举；主体为处罚执行机关，直接继承root-203。 |
| 94 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a59-p2-二-206` | 59/p2/二 | corrected | high | 本项是第59条责任触发枚举；政府不是主体，直接继承root-203。 |
| 95 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a60-p0-root-207` | 60/p0 | corrected | high | 本款为责令停止违法和限期改正程序，主体为县级以上生态环境主管部门；条件应保留单位及两项行为枚举。 |
| 96 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a60-p0-root-208` | 60/p0 | corrected | high | 停产停业和罚款是逾期不改正后的制裁，责任主体为违法单位，不能标政府；直接继承root-207。 |
| 97 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a60-p0-root-209` | 60/p0 | corrected | high | 刑责条件为列举行为+构成犯罪；逾期不改正、停产停业和罚款不是刑责要件，直接继承root-207。 |
| 98 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a60-p1-一-210` | 60/p1/一 | corrected | high | 本项是第60条责任触发枚举；主体为处罚执行机关，直接继承root-207。 |
| 99 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a60-p2-二-211` | 60/p2/二 | corrected | high | 本项是第60条责任触发枚举；场所不是义务主体，政府不是主体，直接继承root-207。 |
| 100 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a61-p0-root-212` | 61/p0 | corrected | high | 本句是造成辐射事故后的制裁，责任主体为造成辐射事故的主体，原发证机关是执行机关；action_key不得带条号，条件应剥离制裁动作。 |

## 八、结论

本切片100条全部覆盖：0条确认正确、100条修正、0条拒绝、0条待法律审查。所有引文准确；问题集中在主体泛化/错绑、动作残片、定义与责任条件污染、继承缺失及阶段过粗。本轮仅写 `norm-c213.jsonl` 与 `norm-c213.md`，未修改 inventory、黄金集、源码或 normalized 原文。
