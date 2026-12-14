# norm-c189 规范实例逐条复核报告

## 一、范围、依据与判定口径

- 复核对象：[norm-c189.jsonl](<../slices-compact/norm-c189.jsonl>) 全部 **100** 个实例，覆盖《规划环境影响评价条例》第19—36条（50条）和《中国公民往来台湾地区管理办法》第1—16条（50条）。
- 原文依据：[规划环境影响评价条例 normalized](<../../../../data/normalized/external-audit-ff8080816f3cbb3c016f40dd0536080e.json>)、[中国公民往来台湾地区管理办法 normalized](<../../../../data/normalized/external-audit-ff8080816f3cbb3c016f40dd9c260826.json>)。程序校验结果：**100/100 quote 与对应条文逐字一致，100/100 inventory span 偏移一致，compact 与 inventory 字段零差异**；所有 `corrected_quote` 均为 null。
- 语义基线：已逐条比对 [inventory_v2.json](<../../../../data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。100条均为 `region=main`、`table={}`，无表格 metadata 错误。
- 专家意见：已读取 [major-defects.md](<../../../legal-experts/major-defects.md>)、[major-defects.json](<../../../legal-experts/major-defects.json>)、[skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../../legal-experts/skipped-fragments.json>)。两份报告不直接覆盖本片文档；沿用其“主体不得由对象/依据替代、动作不得为条号或连接词残片、责任规则须保留触发行为、例外须回指主规则、不得自继承或链式误继承”的口径。skipped-fragments 文档清单不含本片两部法规，无隔离碎片恢复问题。
- 官方法源：[规划环境影响评价条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40dd0536080e)；[中国公民往来台湾地区管理办法](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40dd9c260826)。本轮以仓内 normalized 官方文本为审查基准，未修改 inventory、黄金集、源码或 normalized。
- 修正模板的 `id` 保留 inventory 原值以便追溯；语义校正体现在完整 template/applicability 字段。`action_text` 与修正后的 `action_key` 保持一致。

## 二、总体统计

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 98 |
| rejected | 1 |
| needs_legal_review | 0 |
| 合计 | 100 |

| confidence | 数量 |
|---|---:|
| high | 98 |
| medium | 2 |
| low | 0 |

修正字段数量（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 49 |
| actor_role | 88 |
| action_key | 74 |
| stage | 38 |
| conditions | 95 |
| exceptions | 2 |
| time_scope | 6 |
| inherited_from | 49 |
| quote | 0 |
| table | 0 |

## 三、主要结论与工程修复清单

1. **审查清单项还原为义务**：第19条六项、第25条四项均为“应当包括”的必备内容，主体分别是审查小组、规划编制机关；清除 other/procedure 误标、部门/未标明主体和自指条件，统一继承同条真实引领句。
2. **审查决定触发条件重建**：第20条七项、第21条两项分别直接继承本条引领句，不再链式继承前一项目；第20条第（三）项禁止模态和“确、不深入”残片必须修复。
3. **第22条例外合并**：74“依法需要保密除外”拒绝独立成例，作为73申请查阅权的 exception；73主体还原则为单位、专家和公众。
4. **责任规则主客体分离**：第31—34条区分违法主体、责任对象和制裁实施者；处分、取消专家资格、通报罚款、刑责进入 consequence，触发行为与结果进入 conditions。第33条“上述行为”回指前段，95继承94。
5. **台湾地区申请手续归属申请人**：第6—8、13—16条中公安机关、人民法院、国务院、主管机关、机构等不得替代大陆居民/台湾居民成为行为主体；第7、14条各项直接继承引领句，清除链式误继承。
6. **期限和例外精确化**：第9条30日默认规则与60日偏远交通不便规则分开；第11条“除定居的以外”仅作用于按期返回义务；第8条各项条件分别回到定居、探亲访友、旅游、财产、婚姻、丧事、活动，不再错承“前往定居”。
7. **定义、目的、施行条款去噪**：第1条保留 purpose 元数据但主体未标明；第2条范围规则、第8条定义引领句清除条号整句动作和自指条件；第36条 time_scope 使用完整日期“2009年10月1日”。

## 四、需仲裁清单

**无 `needs_legal_review` 实例。** 两条 medium 置信度仅为复合权限/主体表达的项目内把握：第8条第（八）项按主管机关裁量权限处理；第16条临时住宿登记表按住宿的台湾居民填写处理。二者原文和上下文均支持当前修正；如项目另设双主体或机关填写义务模型，可另行仲裁。

## 五、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见同目录 [norm-c189.jsonl](<norm-c189.jsonl>)。

| # | norm_id | 判定 | 修正后模态/主体/阶段 | confidence | 核心证据 |
|---:|---|---|---|---|---|
| 1 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a19-p1-root-51 | corrected | duty / 审查小组 / general | high | 第19条第一款明确审查小组成员提出书面审查意见，第二款以“审查意见应当包括”承接；原主体“部门”过泛，动作仅“包括下列内容”未说明审查意见对象。原文“审查意见应当包括下列内容：”。 |
| 2 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a19-p2-一-52 | corrected | duty / 审查小组 / general | high | 第19条第（一）项是审查意见的必备内容，受同条“应当包括”支配；原other、主体部门及把名词性内容当条件均不准确。原文“(一)基础资料、数据的真实性；”。 |
| 3 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a19-p3-二-53 | corrected | duty / 审查小组 / general | high | 第19条第（二）项要求审查意见包含评价方法适当性，是必备审查内容而非中立other。原文“(二)评价方法的适当性；”。 |
| 4 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a19-p4-三-54 | corrected | duty / 审查小组 / general | high | 第19条第（三）项是必备审查内容；原procedure虽接近程序，但未表达“应当包括”的义务，且主体应为审查小组。原文“(三)环境影响分析、预测和评估的可靠性；”。 |
| 5 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a19-p5-四-55 | corrected | duty / 审查小组 / general | high | 第19条第（四）项为审查意见必备内容，原other及部门主体不能表达审查小组的义务。原文“(四)预防或者减轻不良环境影响的对策和措施的合理性和有效性；”。 |
| 6 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a19-p6-五-56 | corrected | duty / 审查小组 / general | high | 第19条第（五）项要求审查公众意见说明的合理性，属于必备审查内容。原文“(五)公众意见采纳与不采纳情况及其理由的说明的合理性；”。 |
| 7 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a19-p7-六-57 | corrected | duty / 审查小组 / general | high | 第19条第（六）项为审查意见必备内容，原other、部门主体及自指条件均应修正。原文“(六)环境影响评价结论的科学性。”。 |
| 8 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a19-p8-root-58 | corrected | duty / 审查小组 / general | high | 第19条末款第一句是审查意见生效的签字同意规则；原条件错承第（六）项，主体应为审查小组，四分之三以上是表决阈值。原文“审查意见应当经审查小组四分之三以上成员签字同意。”。 |
| 9 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a19-p8-root-59 | corrected | duty / 审查小组 / general | high | 第19条末款第二句要求如实记录和反映不同意见；原主体“部门”不如“审查小组”准确，动作应明确对象。原文“审查小组成员有不同意见的，应当如实记录和反映。”。 |
| 10 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a20-p0-root-60 | corrected | duty / 审查小组 / general | high | 第20条引领句主体明示为审查小组；原“未标明”错误，“有下列情形之一”应明确为第二十条所列七项情形。原文“有下列情形之一的，审查小组应当提出对环境影响报告书进行修改并重新审查的意见：”。 |
| 11 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a20-p1-一-61 | corrected | duty / 审查小组 / general | high | 第20条第（一）项是修改并重新审查意见的触发情形，不是无动作other；应继承引领句主体和效果。原文“(一)基础资料、数据失实的；”。 |
| 12 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a20-p2-二-62 | corrected | duty / 审查小组 / general | high | 第20条第（二）项应继承引领句，而不是继承第（一）项；原other未表达修改并重新审查效果。原文“(二)评价方法选择不当的；”。 |
| 13 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a20-p3-三-63 | corrected | duty / 审查小组 / general | high | 第20条第（三）项是审查小组提出修改并重新审查意见的触发情形；原prohibition及“确、不深入”动作残片均错误。原文“(三)对不良环境影响的分析、预测和评估不准确、不深入，需要进一步论证的；”。 |
| 14 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a20-p4-四-64 | corrected | duty / 审查小组 / general | high | 第20条第（四）项应继承引领句并保留严重缺陷条件；原other及链式继承前一项目均不准确。原文“(四)预防或者减轻不良环境影响的对策和措施存在严重缺陷的；”。 |
| 15 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a20-p5-五-65 | corrected | duty / 审查小组 / general | high | 第20条第（五）项是修改并重新审查意见的触发情形，应直接继承引领句。原文“(五)环境影响评价结论不明确、不合理或者错误的；”。 |
| 16 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a20-p6-六-66 | corrected | duty / 审查小组 / general | high | 第20条第（六）项含两项择一触发条件，应完整保留并继承引领句；原other及继承第（五）项错误。原文“(六)未附具对公众意见采纳与不采纳情况及其理由的说明，或者不采纳公众意见的理由明显不合理的；”。 |
| 17 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a20-p7-七-67 | corrected | duty / 审查小组 / general | high | 第20条第（七）项是兜底触发情形，应继承引领句而非第（六）项。原文“(七)内容存在其他重大缺陷或者遗漏的。”。 |
| 18 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a21-p0-root-68 | corrected | duty / 审查小组 / general | high | 第21条引领句主体明示为审查小组；原未标明及空泛“有下列情形之一”应修正。原文“有下列情形之一的，审查小组应当提出不予通过环境影响报告书的意见：”。 |
| 19 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a21-p1-一-69 | corrected | duty / 审查小组 / general | high | 第21条第（一）项是不予通过意见的触发情形，应继承引领句；原other未表达法律效果。原文“(一)依据现有知识水平和技术条件，对规划实施可能产生的不良环境影响的程度或者范围不能作出科学判断的；”。 |
| 20 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a21-p2-二-70 | corrected | duty / 审查小组 / general | high | 第21条第（二）项两项条件必须同时满足；应继承引领句而非第（一）项。原文“(二)规划实施可能造成重大不良环境影响，并且无法提出切实可行的预防或者减轻对策和措施的。”。 |
| 21 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a22-p0-root-71 | corrected | duty / 规划审批机关 / decision | high | 第22条第一款主体明示为规划审批机关，原未标明错误；审批专项规划草案是适用条件，阶段应为decision。原文“规划审批机关在审批专项规划草案时，应当将环境影响报告书结论以及审查意见作为决策的重要依据。”。 |
| 22 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a22-p1-root-72 | corrected | duty / 规划审批机关 / decision | high | 第22条第二款首句主体为规划审批机关；不予采纳是触发条件，动作完整，阶段为decision。原文“规划审批机关对环境影响报告书结论以及审查意见不予采纳的，应当逐项就不予采纳的理由作出书面说明，并存档备查。”。 |
| 23 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a22-p1-root-73 | corrected | permission / 有关单位、专家和公众 / general | high | 第22条第二款第二句权利主体是有关单位、专家和公众，查阅对象为前句书面说明；原未标明及动作缺对象。原文“有关单位、专家和公众可以申请查阅；”。 |
| 24 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a22-p1-root-74 | rejected | 拒绝独立实例；并入73的例外 | high | 第22条第二款末句“但是，依法需要保密的除外”不是独立行为规范，而是对73申请查阅权的例外；已并入73的corrected_applicability.exceptions，拒绝独立成例。原文“但是，依法需要保密的除外。”。 |
| 25 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a23-p0-root-75 | corrected | duty / 未标明 / general | high | 第23条第一分句义务主体未明示，保留未标明；动作应只保留“作为重要依据”，不得混入第二分句简化内容，并清除自继承。原文“规划的环境影响评价结论应当作为建设项目环境影响评价的重要依据”。 |
| 26 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a23-p0-root-76 | corrected | permission / 未标明 / general | high | 第23条第二分句是“可以”许可；条件应为规划包含具体建设项目，而不是第一分句的评价结论。原文“建设项目环境影响评价的内容可以根据规划环境影响评价的分析论证情况予以简化。”。 |
| 27 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a24-p0-root-77 | corrected | duty / 规划编制机关 / general | high | 第24条主体明示为规划编制机关；原未标明及把主体混入条件错误。应及时组织、报告、通报三项义务完整保留。原文“对环境有重大影响的规划实施后，规划编制机关应当及时组织规划环境影响的跟踪评价，将评价结果报告规划审批机关，并通报环境保护等有关部门。”。 |
| 28 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a25-p0-root-78 | corrected | duty / 规划编制机关 / general | high | 第25条承接第24条，跟踪评价义务主体为规划编制机关；原未标明及空泛“下列”应修正。原文“规划环境影响的跟踪评价应当包括下列内容：”。 |
| 29 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a25-p1-一-79 | corrected | duty / 规划编制机关 / general | high | 第25条第（一）项是跟踪评价必备内容，应继承主干并补全比较分析动作。原文“(一)规划实施后实际产生的环境影响与环境影响评价文件预测可能产生的环境影响之间的比较分析和评估；”。 |
| 30 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a25-p2-二-80 | corrected | duty / 规划编制机关 / general | high | 第25条第（二）项为必备内容，原procedure未表达义务且错误继承第（一）项。原文“(二)规划实施中所采取的预防或者减轻不良环境影响的对策和措施有效性的分析和评估；”。 |
| 31 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a25-p3-三-81 | corrected | duty / 规划编制机关 / general | high | 第25条第（三）项要求把公众意见纳入跟踪评价，不是中立other。原文“(三)公众对规划实施所产生的环境影响的意见；”。 |
| 32 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a25-p4-四-82 | corrected | duty / 规划编制机关 / general | high | 第25条第（四）项为必备内容，应继承主干而非第（三）项。原文“(四)跟踪评价的结论。”。 |
| 33 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a26-p0-root-83 | corrected | duty / 规划编制机关 / general | high | 第26条主体明示为规划编制机关；跟踪评价是适用条件。该条是跟踪评价中的公众征求意见，不宜标为调查执法阶段。原文“规划编制机关对规划环境影响进行跟踪评价，应当采取调查问卷、现场走访、座谈会等形式征求有关单位、专家和公众的意见。”。 |
| 34 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a27-p0-root-84 | corrected | duty / 规划编制机关 / general | high | 第27条主体明示为规划编制机关；原未标明及条件混入主体错误，三项义务完整。原文“规划实施过程中产生重大不良环境影响的，规划编制机关应当及时提出改进措施，向规划审批机关报告，并通报环境保护等有关部门。”。 |
| 35 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a28-p0-root-85 | corrected | duty / 环境保护主管部门 / investigation | high | 第28条第一款主体明示为环境保护主管部门；核查属调查处置环节，stage应为investigation。原文“环境保护主管部门发现规划实施过程中产生重大不良环境影响的，应当及时进行核查。”。 |
| 36 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a28-p0-root-86 | corrected | duty / 环境保护主管部门 / investigation | high | 第28条第二款承接第一款主体和核查程序；原procedure虽接近，但缺主体继承且把动作复制进条件。原文“经核查属实的，向规划审批机关提出采取改进措施或者修订规划的建议。”。 |
| 37 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a29-p0-root-87 | corrected | duty / 规划审批机关 / decision | high | 第29条主体明示为规划审批机关；原部门过泛，接到报告或建议是触发条件，后续论证处置属decision阶段。原文“规划审批机关在接到规划编制机关的报告或者环境保护主管部门的建议后，应当及时组织论证，并根据论证结果采取改进措施或者对规划进行修订。”。 |
| 38 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a30-p0-root-88 | corrected | duty / 未标明 / decision | high | 第30条义务主体未在句文明示，不能凭“国家或者地方规定”标为国家；暂停审批属decision阶段。原文“规划实施区域的重点污染物排放总量超过国家或者地方规定的总量控制指标的，应当暂停审批该规划实施区域内新增该重点污染物排放总量的建设项目的环境影响评价文件。”。 |
| 39 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a31-p0-root-89 | corrected | liability / 直接负责的主管人员和其他直接责任人员 / general | high | 第31条责任对象是直接负责的主管人员和其他直接责任人员，不是泛称组织；触发行为与严重失实结果须分别保留，处分属于consequence。原文“规划编制机关在组织环境影响评价时弄虚作假或者有失职行为，造成环境影响评价严重失实的，对直接负责的主管人员和其他直接责任人员，依法给予处分。”。 |
| 40 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a32-p0-root-90 | corrected | liability / 直接负责的主管人员和其他直接责任人员 / general | high | 第32条引领句配置违法批准行为的处分责任，原procedure、人员主体及整句动作均未表达责任结构。原文“规划审批机关有下列行为之一的，对直接负责的主管人员和其他直接责任人员，依法给予处分：”。 |
| 41 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a32-p1-一-91 | corrected | liability / 直接负责的主管人员和其他直接责任人员 / general | high | 第32条第（一）项是处分触发行为，不是duty；条件被截成“(一)对依法”，且遗漏引领句继承。原文“(一)对依法应当编写而未编写环境影响篇章或者说明的综合性规划草案和专项规划中的指导性规划草案，予以批准的；”。 |
| 42 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a32-p2-二-92 | corrected | liability / 直接负责的主管人员和其他直接责任人员 / general | high | 第32条第（二）项含两项择一违法批准情形，应完整保留并继承处分引领句；原duty及残片条件错误。原文“(二)对依法应当附送而未附送环境影响报告书的专项规划草案，或者对环境影响报告书未经审查小组审查的专项规划草案，予以批准的。”。 |
| 43 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a33-p0-root-93 | corrected | liability / 直接负责的主管人员和其他直接责任人员 / general | high | 第33条第一款责任对象为直接负责的主管人员和其他直接责任人员；原部门主体和整句动作混淆违法主体与责任对象。原文“审查小组的召集部门在组织环境影响报告书审查时弄虚作假或者滥用职权，造成环境影响评价严重失实的，对直接负责的主管人员和其他直接责任人员，依法给予处分。”。 |
| 44 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a33-p1-root-94 | corrected | liability / 审查小组的专家 / general | high | 第33条第二款前段的专家是责任主体，环境保护主管部门是制裁实施者；取消专家库资格并公告应入consequence，原other/部门主客体颠倒。原文“审查小组的专家在环境影响报告书审查中弄虚作假或者有失职行为，造成环境影响评价严重失实的，由设立专家库的环境保护主管部门取消其入选专家库的资格并予以公告；”。 |
| 45 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a33-p1-root-95 | corrected | liability / 审查小组的部门代表 / general | high | 第33条第二款后段“上述行为”回指前段专家违法行为，责任主体是部门代表；原部门主体错误且未建立回指继承。原文“审查小组的部门代表有上述行为的，依法给予处分。”。 |
| 46 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a34-p0-root-96 | corrected | penalty / 规划环境影响评价技术机构 / execution | high | 第34条前段是行政处罚规则；技术机构是受罚主体，通报和罚款应入consequence，原动作整句复制不符合责任粒度。原文“规划环境影响评价技术机构弄虚作假或者有失职行为，造成环境影响评价文件严重失实的，由国务院环境保护主管部门予以通报，处所收费用1倍以上3倍以下的罚款；”。 |
| 47 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a34-p0-root-97 | corrected | liability / 规划环境影响评价技术机构 / execution | high | 第34条后段以“构成犯罪”为新增条件，追究刑责；不应把前段通报罚款条件混入，且应继承前段主体和基础事实。原文“构成犯罪的，依法追究刑事责任。”。 |
| 48 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a35-p0-root-98 | corrected | permission / 省、自治区、直辖市人民政府 / general | high | 第35条第一句主体和权限正确，但“根据本地实际情况”是权限行使条件，不应留空。原文“省、自治区、直辖市人民政府可以根据本地的实际情况，要求本行政区域内的县级人民政府对其组织编制的规划进行环境影响评价。”。 |
| 49 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a35-p0-root-99 | corrected | permission / 省、自治区、直辖市人民政府 / general | high | 第35条第二句是省级政府制定具体办法的授权，不是中立other；以上级政府要求评价为适用背景。原文“具体办法由省、自治区、直辖市参照《中华人民共和国环境影响评价法》和本条例的规定制定。”。 |
| 50 | external-audit-ff8080816f3cbb3c016f40dd0536080e-a36-p0-root-100 | corrected | other / 未标明 / general | high | 第36条是施行日期规范；原动作含条号，time_scope拆成“2009年\|10月\|1日”不如完整日期。原文“本条例自2009年10月1日起施行。”。 |
| 51 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a1-p0-root-1 | corrected | purpose / 未标明 / general | high | 第1条是立法目的和制定依据，没有行为义务主体；应保留purpose元数据，动作仅为制定本办法，不能把“人员”当主体。原文“为保障台湾海峡两岸人员往来，促进各方交流，维护社会秩序，制定本办法。”。 |
| 52 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a2-p0-root-2 | corrected | other / 大陆居民和台湾居民 / general | high | 第2条第一款是适用范围规则，不是公民的procedure；主体应为两类往来人员，并保留两项适用条件。原文“居住在大陆的中国公民(以下简称大陆居民)往来台湾地区(以下简称台湾)以及居住在台湾地区的中国公民(以下简称台湾居民)来往大陆，适用本办法。”。 |
| 53 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a2-p1-root-3 | corrected | procedure / 未标明 / general | high | 第2条第二款是法律适用规则，法律、法规是适用依据而非主体；两项条件须并列。原文“本办法未规定的事项，其他有关法律、法规有规定的，适用其他法律、法规。”。 |
| 54 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a3-p0-root-4 | corrected | duty / 大陆居民 / service | high | 第3条行为主体是大陆居民，公安机关是签证机关；属出入境通行服务规则。原文“大陆居民前往台湾，凭公安机关出入境管理部门签发的旅行证件，从开放的或者指定的出入境口岸通行。”。 |
| 55 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a4-p0-root-5 | corrected | duty / 台湾居民 / service | high | 第4条行为主体是台湾居民，不是国家；国家主管机关是签证机关。原文“台湾居民来大陆，凭国家主管机关签发的旅行证件，从开放的或者指定的入出境口岸通行。”。 |
| 56 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a5-p0-root-6 | corrected | prohibition / 中国公民 / general | high | 第5条主体和禁止模态正确，但“往来台湾与大陆之间”是禁止行为适用范围，应进入conditions。原文“中国公民往来台湾与大陆之间，不得有危害国家安全、荣誉和利益的行为。”。 |
| 57 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a6-p0-root-7 | corrected | duty / 大陆居民 / service | high | 第6条义务主体是大陆居民，不是未标明；申请属行政服务阶段。原文“大陆居民前往台湾定居、探亲、访友、旅游、接受和处理财产、处理婚丧事宜或者参加经济、科技、文化、教育、体育、学术等活动，须向户口所在地的市、县公安局提出申请。”。 |
| 58 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a7-p0-root-8 | corrected | duty / 大陆居民 / execution | high | 第7条引领句主体为大陆居民；原未标明及空泛“下列”应改为申请前往台湾这一实质范围。原文“大陆居民申请前往台湾，须履行下列手续：”。 |
| 59 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a7-p1-一-9 | corrected | duty / 大陆居民 / execution | high | 第7条第（一）项是申请手续义务，原other/未标明错误；应继承引领句。原文“(一)交验身份、户口证明；”。 |
| 60 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a7-p2-二-10 | corrected | duty / 大陆居民 / execution | high | 第7条第（二）项应继承引领句而非第（一）项；原other及自指条件错误。原文“(二)填写前往台湾申请表；”。 |
| 61 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a7-p3-三-11 | corrected | duty / 在职、在学的大陆居民申请人 / execution | high | 第7条第（三）项前句义务主体是在职、在学申请人，不是泛称人员；应继承申请手续引领句。原文“(三)在职、在学人员须提交所在单位对申请人前往台湾的意见；”。 |
| 62 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a7-p3-三-12 | corrected | duty / 非在职、在学的大陆居民申请人 / execution | high | 第7条第（三）项后句是另一类申请人的义务，原人员主体过泛且未继承引领句。原文“非在职、在学人员须提交户口所在地公安派出所对申请人前往台湾的意见；”。 |
| 63 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a7-p4-四-13 | corrected | duty / 大陆居民 / execution | high | 第7条第（四）项为申请手续义务，不是other；应继承引领句。原文“(四)提交与申请事由相应的证明。”。 |
| 64 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a8-p0-root-14 | corrected | definition / 未标明 / general | high | 第8条是定义引领句，无行为主体；动作应去除条号，定义内容不应复制为条件。原文“本办法第七条第四项所称的证明是指：”。 |
| 65 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a8-p1-一-15 | corrected | duty / 前往台湾定居的大陆居民申请人 / execution | high | 第8条第（一）项含独立“须提交”义务，主体为定居申请人；原未标明及一般阶段应修正。原文“(一)前往定居，须提交确能在台湾定居的证明；”。 |
| 66 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a8-p2-二-16 | corrected | duty / 探亲、访友的大陆居民申请人 / execution | high | 第8条第（二）项原条件错承“前往定居”，且未继承定义引领句；应改为探亲、访友。原文“(二)探亲、访友，须提交台湾亲友关系的证明；”。 |
| 67 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a8-p3-三-17 | corrected | duty / 旅游的大陆居民申请人 / execution | high | 第8条第（三）项原条件错承“前往定居”，应改为旅游并继承定义引领句。原文“(三)旅游，须提交旅行所需费用的证明；”。 |
| 68 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a8-p4-四-18 | corrected | duty / 接受、处理财产的大陆居民申请人 / execution | high | 第8条第（四）项原条件错承“前往定居”，应改为接受、处理财产。原文“(四)接受、处理财产，须提交经过公证的对该项财产有合法权利的有关证明；”。 |
| 69 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a8-p5-五-19 | corrected | duty / 处理婚姻事务的大陆居民申请人 / execution | high | 第8条第（五）项原条件错承“前往定居”，应改为处理婚姻事务。原文“(五)处理婚姻事务，须提交经过公证的有关婚姻状况的证明；”。 |
| 70 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a8-p6-六-20 | corrected | duty / 处理亲友丧事的大陆居民申请人 / execution | high | 第8条第（六）项原条件错承“前往定居”，阶段service也不如申请执行阶段准确。原文“(六)处理亲友丧事，须提交有关的函件或者通知；”。 |
| 71 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a8-p7-七-21 | corrected | duty / 参加经济、科技、文化、教育、体育、学术等活动的大陆居民申请人 / execution | high | 第8条第（七）项义务主体是参加活动的大陆居民申请人；原未标明及service阶段应修正。原文“(七)参加经济、科技、文化、教育、体育、学术等活动，须提交台湾相应机构、团体、个人邀请或者同意参加该项活动的证明；”。 |
| 72 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a8-p8-八-22 | corrected | permission / 主管机关 / execution | medium | 第8条第（八）项通过定义清单配置主管机关要求其他证明的判断权，不是主管机关自身提交证明；原other及自指条件不表达权限。原文“(八)主管机关认为需要提交的其他证明。”。 |
| 73 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a9-p0-root-23 | corrected | duty / 公安机关 / decision | high | 第9条第一分句是30日默认决定期限；原动作截成“在30日内，地处偏僻、交通不便的”，须补全决定和通知动作。原文“应当在30日内……作出批准或者不予批准的决定，通知申请人。”。 |
| 74 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a9-p0-root-24 | corrected | duty / 公安机关 / decision | high | 第9条第二分句是地处偏僻、交通不便申请的60日特别期限；原time_scope同时含30日和60日，条件未保留特别适用情形。原文“地处偏僻、交通不便的应当在60日内，作出批准或者不予批准的决定，通知申请人。”。 |
| 75 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a9-p0-root-25 | confirmed_correct | 维持原实例 | high | 第9条末句主体公安机关、义务模态、decision阶段及“紧急的申请”条件均正确；“随时办理”已完整表达随时处理，time_scope无需另列日期。原文“紧急的申请，应当随时办理。”。 |
| 76 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a10-p0-root-26 | corrected | duty / 公安机关 / decision | high | 第10条是批准后的签发或签注程序，原other及整句动作未突出核心行为。原文“经批准前往台湾的大陆居民，由公安机关签发或者签注旅行证件。”。 |
| 77 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a11-p0-root-27 | corrected | duty / 经批准前往台湾的大陆居民 / service | high | 第11条第一分句要求经批准居民在签注有效期内前往；“除定居的以外”属于下一分句返回义务，不应混入本动作，原自继承须清除。原文“应当在所持旅行证件签注的有效期内前往”。 |
| 78 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a11-p0-root-28 | corrected | duty / 经批准前往台湾的大陆居民 / service | high | 第11条第一分句后段是返回义务，“除定居的以外”是仅作用于返回义务的例外；原exceptions为空且time_scope遗漏。原文“除定居的以外，应当按期返回。”。 |
| 79 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a11-p1-root-29 | corrected | permission / 大陆居民 / service | high | 第11条第二款前段是符合特殊情况的延期申请许可；原未标明及错承返回义务28，三项条件须完整保留。原文“大陆居民前往台湾后，因病或者其他特殊情况，旅行证件到期不能按期返回的，可以向原发证的公安机关或者公安部出入境管理局派出的或者委托的有关机构申请办理延期手续；”。 |
| 80 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a11-p1-root-30 | corrected | permission / 大陆居民 / service | high | 第11条第二款后段是有特殊原因的替代申请渠道；原条件残留“也”，主体未标明。原文“有特殊原因的也可以在入境口岸的公安机关申请办理入境手续。”。 |
| 81 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a12-p0-root-31 | corrected | procedure / 公安机关 / decision | high | 第12条引领句衔接第9条公安机关受理审批，是不予批准决定规则；原other/未标明/一般阶段不准确。原文“申请前往台湾的大陆居民有下列情形之一的，不予批准：”。 |
| 82 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a12-p1-一-32 | corrected | procedure / 公安机关 / decision | high | 第12条第（一）项是不予批准触发情形，不是独立行为other；公安机关主体由第9条审批语境确定。原文“(一)刑事案件的被告人或者犯罪嫌疑人；”。 |
| 83 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a12-p2-二-33 | corrected | procedure / 公安机关 / decision | high | 第12条第（二）项中人民法院是通知主体，不是批准决定主体；原service阶段及缺继承错误。原文“(二)人民法院通知有未了结诉讼事宜不能离境的；”。 |
| 84 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a12-p3-三-34 | corrected | procedure / 公安机关 / decision | high | 第12条第（三）项是刑罚未执行完毕的拒绝批准情形，人民法院不是本规范行为主体。原文“(三)被判处刑罚尚未执行完毕的；”。 |
| 85 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a12-p4-四-35 | corrected | procedure / 公安机关 / decision | high | 第12条第（四）项是拒绝批准情形；原文未规定人民法院为本项行为主体，原主体和execution阶段错误。原文“(四)正在被劳动教养的；”。 |
| 86 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a12-p5-五-36 | corrected | procedure / 公安机关 / decision | high | 第12条第（五）项是主管部门判断触发的拒绝批准情形，不是国务院的execution行为。原文“(五)国务院有关主管部门认为出境后将对国家安全造成危害或者对国家利益造成重大损失的；”。 |
| 87 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a12-p6-六-37 | corrected | procedure / 公安机关 / decision | high | 第12条第（六）项是欺骗行为触发的拒绝批准情形，不是国务院的行为；应继承引领句。原文“(六)有编造情况、提供假证明等欺骗行为的。”。 |
| 88 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a13-p0-root-38 | corrected | duty / 台湾居民 / service | high | 第13条引领句义务主体是台湾居民，有关机关是申请接收对象；原other/有关机关主体错误。原文“台湾居民要求来大陆的，向下列有关机关申请办理旅行证件：”。 |
| 89 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a13-p1-一-39 | corrected | duty / 台湾居民 / service | high | 第13条第（一）项前段主体是直接来大陆的台湾居民，不是机构；应继承引领句。原文“(一)从台湾地区要求直接来大陆的，向公安部出入境管理局派出的或者委托的有关机构申请；”。 |
| 90 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a13-p1-一-40 | corrected | permission / 台湾居民 / service | high | 第13条第（一）项后段是特殊事由的替代申请许可；原机构主体错误，条件残留“也”。原文“有特殊事由的，也可以向指定口岸的公安机关申请；”。 |
| 91 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a13-p2-二-41 | corrected | duty / 台湾居民 / service | high | 第13条第（二）项主体是经香港、澳门来大陆的台湾居民，不是机构。原文“(二)到香港、澳门地区后要求来大陆的，向公安部出入境管理局派出的机构或者委托的在香港、澳门地区的有关机构申请；”。 |
| 92 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a13-p3-三-42 | corrected | duty / 台湾居民 / service | high | 第13条第（三）项主体是经由外国来大陆的台湾居民；护照法是依据，不是主体。原文“(三)经由外国来大陆的，依据《中华人民共和国护照法》，向中华人民共和国驻外国的外交代表机关、领事机关或者外交部授权的其他驻外机关申请。”。 |
| 93 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a14-p0-root-43 | corrected | duty / 台湾居民 / execution | high | 第14条引领句主体明示为台湾居民；原未标明及空泛“下列”应修正。原文“台湾居民申请来大陆，须履行下列手续：”。 |
| 94 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a14-p1-一-44 | corrected | duty / 台湾居民 / execution | high | 第14条第（一）项是申请手续义务，不是other；应继承引领句。原文“(一)交验表明在台湾居住的有效身份证明和出境入境证件；”。 |
| 95 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a14-p2-二-45 | corrected | duty / 台湾居民 / execution | high | 第14条第（二）项应直接引领句继承，而不是继承第（一）项；原other及“下列”条件无实质内容。原文“(二)填写申请表；”。 |
| 96 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a14-p3-三-46 | corrected | duty / 台湾居民 / execution | high | 第14条第（三）项为申请手续义务，不是other；应继承引领句而非第（二）项。原文“(三)提交符合规定的照片。”。 |
| 97 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a14-p4-root-47 | corrected | permission / 国家主管机关 / execution | high | 第14条末段是国家主管机关的裁量权限，不是台湾居民义务；原条件错承照片项。原文“国家主管机关可以根据具体情况要求台湾居民提交其他申请材料。”。 |
| 98 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a15-p0-root-48 | corrected | duty / 国家主管机关 / decision | high | 第15条是批准后的证件签发规则，原other及整句动作应改为明确签发行为。原文“对批准来大陆的台湾居民，由国家主管机关签发旅行证件。”。 |
| 99 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a16-p0-root-49 | corrected | duty / 台湾居民 / service | high | 第16条首句主体明示为台湾居民，不是未标明；属来大陆后的登记服务义务。原文“台湾居民来大陆，应当按照户口管理规定，办理暂住登记。”。 |
| 100 | external-audit-ff8080816f3cbb3c016f40dd9c260826-a16-p0-root-50 | corrected | duty / 台湾居民 / service | medium | 第16条第二句“住宿的”承接台湾居民，所列宾馆、学校等是场所而非填写义务主体；原机构主体错误。原文“在宾馆、饭店、招待所、旅店、学校等企业、事业单位或者机关、团体和其他机构内住宿的，应当填写临时住宿登记表；”。 |

## 六、结论

本切片100条全部覆盖：确认正确 1 条，修正 98 条，拒绝 1 条，待法律复核 0 条。100条引文和表格元数据均准确；问题集中于主体错绑、模态/阶段误判、动作残片、条件污染或遗漏、错误继承及独立例外误升格。本轮仅写本报告与 [norm-c189.jsonl](<norm-c189.jsonl>)。
