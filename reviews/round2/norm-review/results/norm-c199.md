# norm-c199 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c199.jsonl](<../slices-compact/norm-c199.jsonl>) 全部 **100** 个实例：第1—28条对应《安全生产许可证条例》第13—24条，第29—100条对应《中华人民共和国海洋石油勘探开发环境保护管理条例》第1—22条。
- 原文依据：[安全生产许可证条例 normalized](<../../../../data/normalized/external-audit-ff8080816f3cbb3c016f40ee9ee50c0f.json>)、[海洋石油勘探开发环境保护管理条例 normalized](<../../../../data/normalized/external-audit-ff8080816f3cbb3c016f40f31d430d8b.json>)。程序校验确认 **100/100 quote 与对应条文逐字连续一致**，compact切片与 [inventory_v2.json](<../../../../data/semantic/inventory_v2.json>) 的语义字段 **100/100一致**。
- 专家材料：已读取 [major-defects.md](<../../../../reviews/legal-experts/major-defects.md>)/[major-defects.json](<../../../../reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<../../../../reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<../../../../reviews/legal-experts/skipped-fragments.json>)。major两项针对劳动合同法、立法法，不直接涉及本片；沿用其“主体不得由规制对象冒充、动作不得为条号/连接词/整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments的15份文档不含本片两法，inventory中两法 `skipped_fragments=0`。
- 版本边界：仅复核仓内 normalized 文本（`version=2026-12-10`，metadata分别记载2014-07-29、1983-12-29公布且现行有效），不把后续机构改革或修法内容倒灌入本版本。
- 官方来源：国家法律法规数据库[《安全生产许可证条例》](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40ee9ee50c0f)、[《中华人民共和国海洋石油勘探开发环境保护管理条例》](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40f31d430d8b)。
- 本轮只写本报告和 [norm-c199.jsonl](<norm-c199.jsonl>)，未修改inventory、黄金集、源码或normalized原文。

## 二、判定口径

1. **模态**：职责配置用power；应当/必须作为用duty；不得禁止用prohibition；准许/可以许可用permission；有权及权利清单用right；审批、报送、转适用等程序用procedure；行政处罚用penalty；刑事责任用liability；立法目的、施行日期保留purpose/other。
2. **主体**：actor_role只写实际义务、职权、权利或责任主体。企业在工作人员违法事由中是规制对象，主管部门在报告义务中是接收/核准者，均不得冒充行为主体。条文被动且未明确追诉机关时保留“未标明”。
3. **动作**：action_key去条号、项号、主语和整句自指，保留行为对象、法定方式与结果；action_text保留完整规范句。
4. **条件与继承**：删除“下列”占位、主体残留和整句复写；报告书内容、记录事项、违法事由枚举并入主干。只有真实语义前句才写入inherited_from，错误跨项继承予以清除。
5. **阶段与期间**：持续生产/设施运行/事故应急处置为execution，监督检查和监测检查为investigation，审批/处罚决定为decision；立即、经常、季度末后十五日、施行后三年等进入time_scope。
6. **例外**：第十七条第（三）项是对第（二）项数量和报告程序的紧急例外许可，标 `priority=exception`；其本身是例外规则，exceptions不再重复整句。

## 三、总体统计

| 判定 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 73 | 73% |
| rejected | 26 | 26% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| 置信度 | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

## 四、重点修复

- **主体错绑**：安全生产许可证条例第14—23条中“企业/工作人员/未标明”分别纠正为许可证颁发管理机关、监察机关、任何单位或者个人等实际主体；海洋条例第4—22条中“国家/部门/人员/未标明”分别纠正为报告编制者、审批部门、作业者、主管部门、被检查者等。
- **模态与阶段**：大量“应”条款由other改为duty；权利清单由other改为right；第十七条第（二）项由definition改为power；转引处罚由procedure改为penalty。设施运行、应急处置、处罚决定、审批决定和调查检查阶段分别纠正。
- **动作与条件**：清除所有action_key中的条号、项号和整句复写；补齐第18条五项违法事由、第5条六项报告内容、第18条七项记录事项、第22条四项索赔报告内容及第17条紧急例外四项要件。
- **时间与继承**：第22条过渡期补全“自本条例施行之日起1年内”；海洋条例第8条保留“颁布后三年内”，第16条保留“立即”，第19条保留季度报告期限和“及时”；错误跨项继承和自继承均删除。
- **quote与table**：100条原quote均为连续原文，table均为空且正确；7条因合并枚举/拆分同句而调整quote，其余corrected_quote=null。

## 五、拆分、合并与拒绝

本轮拒绝 **26** 个非独立规范片段：

| 行 | norm_id | 处理 | 理由 |
|---:|---|---|---|
| 12 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p1-一-46` | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44`；`external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45` | 第（一）项只是工作人员违法行为的择一触发条件，无独立处分或刑责动作；拒绝独立实例并并入第十八条行政处分、刑事责任两个主干 |
| 13 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p2-二-47` | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44`；`external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45` | 第（二）项只是发现无证生产而不依法处理的处罚事由；企业是规制对象，不是本项规范主体，应并入两个责任主干 |
| 14 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p3-三-48` | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44`；`external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45` | 第（三）项只是发现获证企业不再具备条件而不依法处理的处罚事由，无独立法律效果，应并入两个责任主干 |
| 15 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p4-四-49` | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44`；`external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45` | 第（四）项只是接到举报后不及时处理的处罚事由，不能把企业当作主体，应并入两个责任主干 |
| 16 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p5-五-50` | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44`；`external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45` | 第（五）项只是工作人员索取财物、谋取利益的处罚事由，无独立处分动作，应并入两个责任主干 |
| 35 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p1-一-7` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | 第（一）项只是海洋环境影响报告书应载明的数据内容，无独立行为或法律效果，拒绝独立实例并并入第五条主干 |
| 36 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p2-二-8` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | 第（二）项只是报告书应载明的海域环境和资源内容，不是独立规范，应并入第五条主干 |
| 37 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p3-三-9` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | 第（三）项只是报告书应载明的废弃物排放内容，不是独立规范，应并入第五条主干 |
| 38 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p4-四-10` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | 第（四）项“对海洋环境影响的评价”只是报告书内容类目，不是独立动作，应并入第五条主干 |
| 39 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p4-四-11` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | 本句只是第（四）项下对自然环境、资源可能影响的说明内容，无独立规范动作，应并入第五条主干 |
| 40 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p4-四-12` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | 本句只是第（四）项下对渔业、航运和其他海上活动影响的说明内容，应并入第五条主干 |
| 41 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p4-四-13` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | 本句只是第（四）项下拟采取环保措施的内容，不是独立义务实例，应并入第五条主干 |
| 42 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p5-五-14` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | 第（五）项只是报告书应载明的最终影响、程度和原因，原prohibition系误判，应作为内容并入第五条主干 |
| 43 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p6-六-15` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | 第（六）项只是防范重大油污染事故措施的内容清单，“组织”不是规范主体，应并入第五条主干 |
| 46 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a7-p0-root-18` | 不并入具体实例（结构标题） | 第七条主干只是“防污设备的要求”列表标题，不含独立作为义务；拒绝该结构标题，具体设备义务由第（一）至（六）项实例承担 |
| 58 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a12-p0-root-30` | 不并入具体实例（结构标题） | 第十二条主干只是“其他废弃物的管理要求”列表标题，无独立义务；拒绝结构标题，第（一）至（三）项分别成规范 |
| 71 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a17-p0-root-43` | 不并入具体实例（结构标题） | 第十七条主干只是“化学消油剂要控制使用”的列表引语，具体规则均由第（一）至（四）项承载；拒绝该结构片段 |
| 79 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p1-一-51` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50` | 第（一）项只是应记载事项，无独立记载动作，拒绝独立实例并并入第十八条记录义务主干 |
| 80 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p2-二-52` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50` | 第（二）项只是含油污水处理和排放情况的内容项目，应并入记录义务主干 |
| 81 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p3-三-53` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50` | 第（三）项只是其他废弃物处理、排放和投弃情况的内容项目，应并入记录义务主干 |
| 82 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p4-四-54` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50` | 第（四）项只是油污染事故及处理情况的内容项目，应并入记录义务主干 |
| 83 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p5-五-55` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50` | 第（五）项只是爆破作业情况的内容项目，应并入记录义务主干 |
| 84 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p6-六-56` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50` | 第（六）项只是使用化学消油剂情况的内容项目，应并入记录义务主干 |
| 85 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p7-七-57` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50` | 第（七）项只是主管部门规定其他事项的兜底记载内容，无独立动作，应并入记录义务主干 |
| 89 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p0-root-61` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p0-root-60` | “包括：”只是列举连接语，不是定义或独立规范；拒绝该片段，列举权利直接继承第二十条主权利 |
| 95 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p6-六-67` | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p0-root-60` | 第（六）项“其他有关的事项”只是监测检查权范围的兜底，没有独立动作；拒绝独立实例并并入第二十条主权利 |

### 5.1 已保留或补足的拆分

- 安全生产许可证条例第14条：root-38承担监督检查，root-39承担暂扣/吊销；两条quote分别收窄到各自分句。
- 安全生产许可证条例第18条：root-44承担行政处分，root-45承担刑事责任；五项违法事由作为共同择一条件，不再独立成例。
- 安全生产许可证条例第19—22条：行政处罚、刑事责任和转引处罚分别保留，转引规则的inherited_from回到相应处罚主干。
- 海洋条例第11条：禁止直接或稀释排放与处理后达标义务分别保留；第12条回收与禁止排放同句拆分；第15—17条各分句按义务/许可/例外分别保留。
- 海洋条例第17条第（一）项本实例按条件许可修正；“应采取回收措施”宜在允许新增实例的工程扩展中另拆duty，本100条框架内已将其作为许可前提完整保留。

## 六、引文调整

| 行 | norm_id | 调整 |
|---:|---|---|
| 4 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a14-p1-root-38` | 收窄至本实例承担的分句 |
| 5 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a14-p1-root-39` | 收窄至本实例承担的分句 |
| 10 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44` | 扩展至本条全文，覆盖全部枚举内容 |
| 11 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45` | 扩展至本条全文，覆盖全部枚举内容 |
| 34 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | 扩展至本条全文，覆盖全部枚举内容 |
| 78 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50` | 扩展至本条全文，覆盖全部枚举内容 |
| 100 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a22-p0-root-72` | 扩展至本条全文，覆盖全部枚举内容 |

## 七、100条覆盖清单

| 行 | norm_id | 判定 | 置信度 | 修正后模态/主体/阶段或拒绝去向 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a13-p0-root-35` | confirmed_correct | high | 原字段确认正确 |
| 2 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a14-p0-root-36` | corrected | high | prohibition / 企业 / execution |
| 3 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a14-p0-root-37` | corrected | high | duty / 企业 / execution |
| 4 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a14-p1-root-38` | corrected | high | duty / 安全生产许可证颁发管理机关 / investigation |
| 5 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a14-p1-root-39` | corrected | high | duty / 安全生产许可证颁发管理机关 / investigation |
| 6 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a15-p0-root-40` | corrected | high | prohibition / 安全生产许可证颁发管理机关工作人员 / investigation |
| 7 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a15-p0-root-41` | corrected | high | prohibition / 安全生产许可证颁发管理机关工作人员 / investigation |
| 8 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a16-p0-root-42` | corrected | high | power / 监察机关 / investigation |
| 9 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a17-p0-root-43` | corrected | high | right / 任何单位或者个人 / general |
| 10 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44` | corrected | high | liability / 安全生产许可证颁发管理机关 / decision |
| 11 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45` | corrected | high | liability / 未标明 / execution |
| 12 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p1-一-46` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44；external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45 |
| 13 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p2-二-47` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44；external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45 |
| 14 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p3-三-48` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44；external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45 |
| 15 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p4-四-49` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44；external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45 |
| 16 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p5-五-50` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-44；external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a18-p0-root-45 |
| 17 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a19-p0-root-51` | corrected | high | penalty / 安全生产许可证颁发管理机关 / decision |
| 18 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a19-p0-root-52` | corrected | high | liability / 未标明 / execution |
| 19 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a20-p0-root-53` | corrected | high | penalty / 安全生产许可证颁发管理机关 / decision |
| 20 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a20-p0-root-54` | corrected | high | penalty / 安全生产许可证颁发管理机关 / decision |
| 21 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a21-p0-root-55` | corrected | high | penalty / 安全生产许可证颁发管理机关 / decision |
| 22 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a21-p0-root-56` | corrected | high | liability / 未标明 / execution |
| 23 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a21-p0-root-57` | corrected | high | penalty / 安全生产许可证颁发管理机关 / decision |
| 24 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a21-p1-root-58` | corrected | high | penalty / 安全生产许可证颁发管理机关 / decision |
| 25 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a22-p0-root-59` | corrected | high | duty / 企业 / general |
| 26 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a22-p0-root-60` | corrected | high | penalty / 安全生产许可证颁发管理机关 / decision |
| 27 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a23-p0-root-61` | corrected | high | power / 安全生产许可证颁发管理机关 / decision |
| 28 | `external-audit-ff8080816f3cbb3c016f40ee9ee50c0f-a24-p0-root-62` | corrected | high | other / 未标明 / general |
| 29 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a1-p0-root-1` | corrected | high | purpose / 未标明 / general |
| 30 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a2-p0-root-2` | corrected | high | procedure / 企业、事业单位、作业者和个人 / general |
| 31 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a3-p0-root-3` | corrected | high | definition / 未标明 / general |
| 32 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a4-p0-root-4` | corrected | high | duty / 企业或作业者 / general |
| 33 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a4-p0-root-5` | corrected | high | procedure / 城乡建设环境保护部会同国家海洋局和石油工业部 / decision |
| 34 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6` | corrected | medium | duty / 企业或作业者 / general |
| 35 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p1-一-7` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6 |
| 36 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p2-二-8` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6 |
| 37 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p3-三-9` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6 |
| 38 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p4-四-10` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6 |
| 39 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p4-四-11` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6 |
| 40 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p4-四-12` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6 |
| 41 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p4-四-13` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6 |
| 42 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p5-五-14` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6 |
| 43 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p6-六-15` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a5-p0-root-6 |
| 44 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a6-p0-root-16` | corrected | high | duty / 企业、事业单位、作业者 / general |
| 45 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a6-p1-root-17` | corrected | high | duty / 企业、事业单位、作业者 / general |
| 46 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a7-p0-root-18` | rejected | high | 并入：结构标题，无独立规范 |
| 47 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a7-p1-一-19` | corrected | high | duty / 作业者 / general |
| 48 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a7-p2-二-20` | corrected | high | duty / 作业者 / general |
| 49 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a7-p3-三-21` | corrected | high | duty / 作业者 / general |
| 50 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a7-p4-四-22` | corrected | high | duty / 作业者 / general |
| 51 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a7-p5-五-23` | corrected | high | duty / 作业者 / general |
| 52 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a7-p6-六-24` | corrected | high | duty / 作业者 / general |
| 53 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a8-p0-root-25` | corrected | medium | duty / 企业、事业单位、作业者 / general |
| 54 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a9-p0-root-26` | corrected | high | duty / 企业、事业单位和作业者 / general |
| 55 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a10-p0-root-27` | corrected | high | duty / 作业者 / general |
| 56 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a11-p0-root-28` | corrected | high | prohibition / 作业者 / general |
| 57 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a11-p0-root-29` | corrected | high | duty / 作业者 / general |
| 58 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a12-p0-root-30` | rejected | high | 并入：结构标题，无独立规范 |
| 59 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a12-p1-一-31` | corrected | high | duty / 作业者 / general |
| 60 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a12-p1-一-32` | corrected | high | prohibition / 作业者 / general |
| 61 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a12-p2-二-33` | corrected | high | procedure / 作业者 / general |
| 62 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a12-p2-二-34` | corrected | high | prohibition / 作业者 / general |
| 63 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a12-p3-三-35` | corrected | high | duty / 作业者 / general |
| 64 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a13-p0-root-36` | corrected | high | duty / 作业者 / general |
| 65 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a13-p1-root-37` | corrected | high | duty / 主管部门 / general |
| 66 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a14-p0-root-38` | corrected | high | duty / 作业者 / execution |
| 67 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a15-p0-root-39` | corrected | high | duty / 作业者 / execution |
| 68 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a15-p0-root-40` | corrected | high | duty / 作业者 / execution |
| 69 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a16-p0-root-41` | corrected | high | duty / 企业、事业单位及作业者 / execution |
| 70 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a16-p1-root-42` | corrected | high | duty / 企业、事业单位及作业者 / execution |
| 71 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a17-p0-root-43` | rejected | high | 并入：结构标题，无独立规范 |
| 72 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a17-p1-一-44` | corrected | medium | permission / 作业者 / general |
| 73 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a17-p2-二-45` | corrected | high | power / 主管部门 / general |
| 74 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a17-p2-二-46` | corrected | high | duty / 作业者 / general |
| 75 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a17-p3-三-47` | corrected | high | permission / 作业者 / general |
| 76 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a17-p3-三-48` | corrected | high | duty / 作业者 / general |
| 77 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a17-p4-四-49` | corrected | high | duty / 作业者 / general |
| 78 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50` | corrected | high | duty / 作业者 / general |
| 79 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p1-一-51` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50 |
| 80 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p2-二-52` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50 |
| 81 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p3-三-53` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50 |
| 82 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p4-四-54` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50 |
| 83 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p5-五-55` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50 |
| 84 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p6-六-56` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50 |
| 85 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p7-七-57` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a18-p0-root-50 |
| 86 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a19-p0-root-58` | corrected | high | duty / 企业和作业者 / general |
| 87 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a19-p1-root-59` | corrected | high | duty / 作业者 / general |
| 88 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p0-root-60` | corrected | high | right / 主管部门的公务人员或指派的人员 / investigation |
| 89 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p0-root-61` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p0-root-60 |
| 90 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p1-一-62` | corrected | high | right / 主管部门的公务人员或指派的人员 / investigation |
| 91 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p2-二-63` | corrected | high | right / 主管部门的公务人员或指派的人员 / investigation |
| 92 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p3-三-64` | corrected | high | right / 主管部门的公务人员或指派的人员 / investigation |
| 93 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p4-四-65` | corrected | high | right / 主管部门的公务人员或指派的人员 / investigation |
| 94 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p5-五-66` | corrected | high | right / 主管部门的公务人员或指派的人员 / investigation |
| 95 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p6-六-67` | rejected | high | 并入：external-audit-ff8080816f3cbb3c016f40f31d430d8b-a20-p0-root-60 |
| 96 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a21-p0-root-68` | corrected | high | duty / 主管部门 / execution |
| 97 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a21-p0-root-69` | corrected | high | duty / 公务人员或指派的人员 / execution |
| 98 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a21-p1-root-70` | corrected | high | duty / 被检查者 / investigation |
| 99 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a22-p0-root-71` | corrected | high | procedure / 受到海洋石油勘探开发污染损害并要求赔偿的单位和个人 / general |
| 100 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a22-p0-root-72` | corrected | medium | duty / 受损害一方 / general |
