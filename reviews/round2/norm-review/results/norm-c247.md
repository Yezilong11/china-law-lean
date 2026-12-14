# norm-c247 规范实例复核报告

## 一、范围与方法

- 复核 `reviews/round2/norm-review/slices-compact/norm-c247.jsonl` 的 **100/100** 个实例：军队选举办法第38—40条4个实例，湿地保护法第1—34条96个实例。
- 逐条对照两份 `data/normalized/<document-id>.json` 的条文，以及 `data/semantic/inventory_v2.json` 中对应模板、span、适用条件、例外、继承和table字段。
- 已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。本片两份文档的 `skipped_fragments` 均为0；历史major缺陷文档不直接覆盖本片，但其“对象不得作主体、动作不得为残片、触发条件不得丢、例外须完整、继承不得自指”的复核标准已适用。
- 100/100条quote均为对应normalized条文的连续原文；100/100条`region=main`、`table={}`，因此本报告所有`corrected_quote`均为`null`。
- 官方URL取自normalized文档的国家法律法规数据库元数据，未猜造URL。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 6 |
| corrected | 94 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 87 |
| medium | 13 |
| low | 0 |

## 三、关键结论

1. **主体错误集中**：`国务院`、`政府`、`部门`、`个人`等泛称或错误主体覆盖了具体主管部门、复合主体、权利人、义务人。 尤其 `全国人民代表大会`、`国务院`、`地方各级人民政府`在适用范围或被动句中被误当行为主体。
2. **动作残片与条号/项号污染**：如“同应选代表的名额相等”“超过二年”“避让湿地无法避让的”“除外”“一/二/三……”等，已补全为可独立识别的规范动作。
3. **条件错承与自指**：多款条件来自上一款甚至上一并列项，或把整句复制为条件；已按本句触发条件重写。
4. **例外与时间范围**：第19条国家重要湿地占用例外、第21条恢复义务例外、第30条外来物种例外、第34条红树林占用例外均补全；第20条二年期限与永久性建筑禁止被错误共享时间范围，已分离。
5. **第28条列表**：列表主干保留为prohibition母规则并提炼动作，五项全部改为prohibition且直接继承主干，消除并列项之间的链式误继承。
6. **拆分/合并**：选举办法第38条root-120/121应合并为一条许可；第4条乡镇政府与村委会义务、第26条政府职责与鼓励政策宜拆分；第11条还需补抽一般保护湿地义务。

## 四、需工程修复清单

| 优先级 | 修复项 | 代表实例/条文 |
|---|---|---|
| P0 | 禁止把审查/适用对象、批准对象、被动句对象当作actor；复合主体不得缩成国务院/政府/部门/个人 | 第40条武警选举；第5、12—17、22、31—33条湿地法 |
| P0 | action_key去除条号、项号、连接词残片；禁止动作与例外/条件分字段 | 第38条补选；第19条避让；第20条期限；第28条五项 |
| P0 | exceptions保留完整但书范围并设置priority=exception；条件不得整句自指 | 第2条湿地定义；第19、21、30、34条 |
| P0 | inherited_from禁止自引用和并列项链式继承；列表项直接继承主干母规则 | root-53自引用；第28条root-74→78链 |
| P1 | 合并同句被连接词切开的许可选项；拆分不同主体/模态 | 选举办法root-120/121；湿地法第4条第二款、第26条首款 |
| P1 | 监测/评估阶段由general细分为investigation | 第22条四款 |
| P1 | 补抽第11条“任何单位和个人都有保护湿地的义务” | 湿地法第11条首句 |

## 五、需仲裁清单

无。所有裁决均能由normalized条文直接支持；被动句未明示主体者一律保留`未标明`，未以外部解释补造主体。

## 六、逐条裁决索引

| # | norm_id | 条 | verdict | confidence | 要点 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a38-p2-root-121` | 38 | corrected | high | 第38条同句两个“可以”选项被切成root-120/121；本条只保留第二选项，动作不完整，且继承链含root-120自引用。应与root-120合并为一条差额补选许可，条件仅保留“补选代表时”，不继承第119条资格终止规则。 |
| 2 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a38-p3-root-122` | 38 | corrected | high | “本级选举委员会”是补选权限主体，不是未标明；条件为执行任务等原因无法召开军人代表大会。该替代程序独立于上款候选人名额许可，原继承root-121不当。 |
| 3 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a39-p0-root-123` | 39 | corrected | high | 这是选举经费财政安排，未明示拨款义务人，actor保持未标明；action_key不应含“第三十九条”，整句安排也不应复制为适用条件。 |
| 4 | `external-audit-ff8081817ab22e0c017abd51fda1054a-a40-p0-root-124` | 40 | corrected | high | 本条是武警部队选举适用本办法的范围条款；“全国人民代表大会”是选举对象，不是行为主体。action_key应去掉条号并保留完整适用规则。 |
| 5 | `external-audit-ff8081817d99a651017deb6fd24533af-a1-p0-root-1` | 1 | corrected | high | 目的条款的立法主体是全国人大常委会；action_key不应把条号和目的全文当作动作，立法目的也不构成适用条件。 |
| 6 | `external-audit-ff8081817d99a651017deb6fd24533af-a2-p0-root-2` | 2 | corrected | high | 这是域内及管辖海域从事湿地保护、利用、修复和相关管理活动的适用范围条款；条件应保留地域与活动范围，不应把“适用本法”动作本身写入条件，action_key不应含条号。 |
| 7 | `external-audit-ff8081817d99a651017deb6fd24533af-a2-p1-root-3` | 2 | corrected | high | 定义内容不是适用条件；水田及用于养殖的人工水域、滩涂的排除项应完整保留在exceptions并标记exception。定义款不需继承上款适用范围。 |
| 8 | `external-audit-ff8081817d99a651017deb6fd24533af-a2-p1-root-4` | 2 | corrected | high | action_key不应含条号；前句湿地定义不是本句制度的适用条件，conditions应为空。 |
| 9 | `external-audit-ff8081817d99a651017deb6fd24533af-a2-p2-root-5` | 2 | corrected | high | 这是相关法律并行适用的指引，不是“国家”承担的义务；actor应为未标明，modality应为procedure，条件只保留江河、湖泊、海域等湿地活动，去掉残句“还”。 |
| 10 | `external-audit-ff8081817d99a651017deb6fd24533af-a3-p0-root-6` | 3 | confirmed_correct | high | 第3条是湿地保护原则条款，duty/未标明/general均符合原文；action_key覆盖原则与生态功能，quote准确，无条件、例外或表格。 |
| 11 | `external-audit-ff8081817d99a651017deb6fd24533af-a4-p0-root-7` | 4 | corrected | high | 义务主体应精确为“县级以上人民政府”，不宜仅用泛称“政府”；动作完整，quote准确。 |
| 12 | `external-audit-ff8081817d99a651017deb6fd24533af-a4-p1-root-8` | 4 | corrected | high | “负责……采取措施”构成地方政府的湿地保护职责，other宜改为duty；整句自指条件应删除，动作保留职责与两项措施。 |
| 13 | `external-audit-ff8081817d99a651017deb6fd24533af-a4-p2-root-9` | 4 | corrected | medium | 本款有两个义务主体和两个动作：乡镇政府组织群众、村委会协助。原actor仅“政府”且条件错承上款；应至少标复合主体，工程上宜拆为两条duty。 |
| 14 | `external-audit-ff8081817d99a651017deb6fd24533af-a5-p0-root-10` | 5 | corrected | high | 主体是国务院林业草原主管部门而非泛称国务院；“负责”多项职责宜标duty，action_key去条号，整句职责不得复制为条件。 |
| 15 | `external-audit-ff8081817d99a651017deb6fd24533af-a5-p0-root-11` | 5 | corrected | high | 主体是国务院自然资源、水行政、住房城乡建设、生态环境、农业农村等其他有关部门，不是国务院本身；“按照职责分工承担”是职责义务，procedure误标，前句林业草原职责不是本句条件。 |
| 16 | `external-audit-ff8081817d99a651017deb6fd24533af-a5-p1-root-12` | 5 | corrected | high | 主体应保留会同部门的完整复合表述；建立协作机制是法定职责，other改duty，前款职责分配不是本款条件。 |
| 17 | `external-audit-ff8081817d99a651017deb6fd24533af-a6-p0-root-13` | 6 | confirmed_correct | high | 第6条首句主体、duty、动作和general阶段均正确；quote准确，无条件、例外、时间范围或表格。 |
| 18 | `external-audit-ff8081817d99a651017deb6fd24533af-a6-p0-root-14` | 6 | corrected | high | “有关部门按照职责分工负责”是职责义务，不是程序；actor应精确为县级以上地方人民政府有关部门，action_key可保留完整职责表述。 |
| 19 | `external-audit-ff8081817d99a651017deb6fd24533af-a7-p0-root-15` | 7 | corrected | high | 义务主体是各级人民政府，泛称“政府”不够精确；duty与动作正确，quote准确。 |
| 20 | `external-audit-ff8081817d99a651017deb6fd24533af-a7-p0-root-16` | 7 | corrected | high | “鼓励”的政策主体未明示，基层群众性自治组织、社会组织、志愿者是被鼓励对象，不能作为actor；other可保留，整句鼓励内容不应复制为条件。 |
| 21 | `external-audit-ff8081817d99a651017deb6fd24533af-a7-p1-root-17` | 7 | corrected | high | 义务主体是教育主管部门和学校，不是泛称部门；上款鼓励宣传不是本款条件，conditions应清空。 |
| 22 | `external-audit-ff8081817d99a651017deb6fd24533af-a7-p2-root-18` | 7 | corrected | high | 义务主体是新闻媒体，不是部门；上款鼓励宣传不是本款条件，conditions应清空，动作完整。 |
| 23 | `external-audit-ff8081817d99a651017deb6fd24533af-a8-p0-root-19` | 8 | corrected | high | action_key不应含“第八条”；鼓励条款不是条件自指，conditions应清空，other与国家主体可保留。 |
| 24 | `external-audit-ff8081817d99a651017deb6fd24533af-a8-p1-root-20` | 8 | corrected | medium | 成绩显著的单位和个人是奖励对象，不是给予奖励的主体；原文未明示奖励机关，actor应为未标明。给予表彰、奖励是法律效果，条件仅保留成绩显著情形。 |
| 25 | `external-audit-ff8081817d99a651017deb6fd24533af-a9-p0-root-21` | 9 | corrected | high | action_key不应含条号；国家支持条款没有独立适用条件，other可保留。 |
| 26 | `external-audit-ff8081817d99a651017deb6fd24533af-a10-p0-root-22` | 10 | corrected | high | action_key不应含条号；整句支持政策不应复制为条件，other与国家主体正确。 |
| 27 | `external-audit-ff8081817d99a651017deb6fd24533af-a11-p0-root-23` | 11 | corrected | high | 举报控告权主体是任何单位和个人，不是仅“个人”；action_key混入下一分句机关主体，应截断为举报控告权。条件为破坏湿地的行为。另需补抽本句前半“任何单位和个人都有保护湿地的义务”。 |
| 28 | `external-audit-ff8081817d99a651017deb6fd24533af-a11-p0-root-24` | 11 | corrected | high | 义务主体是接到举报或者控告的机关，不是个人；触发条件是接到举报或控告，不是任何单位和个人的保护湿地义务。 |
| 29 | `external-audit-ff8081817d99a651017deb6fd24533af-a12-p0-root-25` | 12 | corrected | high | action_key不应含“第十二条”；调查评价制度条款没有独立条件，investigation阶段正确。 |
| 30 | `external-audit-ff8081817d99a651017deb6fd24533af-a12-p1-root-26` | 12 | corrected | high | 主体是国务院自然资源主管部门，不能只用国务院；action_key应保留会同部门、定期调查和统一信息机制，investigation阶段正确。 |
| 31 | `external-audit-ff8081817d99a651017deb6fd24533af-a13-p0-root-27` | 13 | corrected | high | action_key不应含条号；制度条款没有独立条件，other可保留。 |
| 32 | `external-audit-ff8081817d99a651017deb6fd24533af-a13-p1-root-28` | 13 | corrected | high | 主体是两个国务院主管部门，不是国务院本身；确定目标并报批准是法定职责，other改duty。条件应是三项确定依据，而非整句自指。 |
| 33 | `external-audit-ff8081817d99a651017deb6fd24533af-a13-p1-root-29` | 13 | corrected | high | 主体与duty正确；上句确定目标并报批准不是本句适用条件，conditions应清空，动作完整。 |
| 34 | `external-audit-ff8081817d99a651017deb6fd24533af-a14-p0-root-30` | 14 | corrected | medium | 本句法定分类具有定义性质，procedure误标；action_key去条号，条件只保留分类标准，不应整句自指。 |
| 35 | `external-audit-ff8081817d99a651017deb6fd24533af-a14-p0-root-31` | 14 | corrected | high | 这是湿地等级定义，国家不是定义行为主体，actor应为未标明；定义内容不应复制为条件。 |
| 36 | `external-audit-ff8081817d99a651017deb6fd24533af-a14-p0-root-32` | 14 | corrected | high | “重要湿地依法划入”是被动法律义务，未明示划入主体，国家不宜充当actor；duty较other准确，整句义务不应复制为条件。 |
| 37 | `external-audit-ff8081817d99a651017deb6fd24533af-a14-p1-root-33` | 14 | corrected | high | 主体是国务院林业草原主管部门及会同部门，不是国务院；发布名录和设标志是法定职责，other改duty，上句红线要求不是本句条件。 |
| 38 | `external-audit-ff8081817d99a651017deb6fd24533af-a14-p1-root-34` | 14 | corrected | high | 本句被动要求国际重要湿地列入国家名录，未明示列名主体；国务院不能直接充当actor，上句红线要求也不是条件。 |
| 39 | `external-audit-ff8081817d99a651017deb6fd24533af-a14-p2-root-35` | 14 | corrected | high | 主体包括省级政府或其授权部门，原actor遗漏授权部门；“负责发布并备案”是职责义务，procedure改duty，整句不能复制为条件。 |
| 40 | `external-audit-ff8081817d99a651017deb6fd24533af-a14-p3-root-36` | 14 | corrected | high | 主体包括县级以上地方政府或其授权部门，原actor遗漏授权部门；“由……发布”是名录发布职责，other改duty，整句不能复制为条件。 |
| 41 | `external-audit-ff8081817d99a651017deb6fd24533af-a15-p0-root-37` | 15 | corrected | high | 主体是国务院林业草原主管部门，不是国务院；action_key应保留会同部门、规划依据、报批和组织实施，不能仅从“会同”开始。 |
| 42 | `external-audit-ff8081817d99a651017deb6fd24533af-a15-p1-root-38` | 15 | corrected | high | 主体是县级以上地方政府林业草原主管部门，不是地方政府本身；action_key应保留会同、依据、编制、报批和实施全过程。 |
| 43 | `external-audit-ff8081817d99a651017deb6fd24533af-a15-p2-root-39` | 15 | corrected | high | 本句是规划内容要求，未明示编制主体，不能把上款地方政府当作actor；duty正确，action_key完整。 |
| 44 | `external-audit-ff8081817d99a651017deb6fd24533af-a15-p2-root-40` | 15 | corrected | high | 本句要求规划调整按原批准程序办理，未明示具体办理机关；不能固定为地方政府。条件应仅为“经批准的湿地保护规划需要调整”，不应包含动作本身。 |
| 45 | `external-audit-ff8081817d99a651017deb6fd24533af-a15-p3-root-41` | 15 | corrected | high | 本句约束湿地保护规划编制，但未明示编制主体；原actor过窄，条件错承上句规划调整。条件应为“编制湿地保护规划”。 |
| 46 | `external-audit-ff8081817d99a651017deb6fd24533af-a16-p0-root-42` | 16 | corrected | high | 主体是国务院林业草原、标准化主管部门及会同部门，不是国务院；组织制定国家标准是法定职责，other改duty，action_key去条号。 |
| 47 | `external-audit-ff8081817d99a651017deb6fd24533af-a16-p0-root-43` | 16 | corrected | high | “国家标准未作规定的”是许可条件，正确；但地方标准制定主体未明示，国家不能直接作为actor。permission与动作可保留。 |
| 48 | `external-audit-ff8081817d99a651017deb6fd24533af-a17-p0-root-44` | 17 | corrected | high | 主体是县级以上地方政府林业草原主管部门，不是泛称政府；建立专家咨询机制并提供论证服务是职责，procedure改duty，action_key去条号。 |
| 49 | `external-audit-ff8081817d99a651017deb6fd24533af-a18-p0-root-45` | 18 | confirmed_correct | high | 第18条duty、未标明主体、登记涉及湿地的条件和记载信息动作均正确；quote准确，阶段general，无例外、时间范围或表格。 |
| 50 | `external-audit-ff8081817d99a651017deb6fd24533af-a19-p0-root-46` | 19 | corrected | high | action_key不应含条号；严格控制占用湿地的政策宣示没有独立条件，other可保留。 |
| 51 | `external-audit-ff8081817d99a651017deb6fd24533af-a19-p1-root-47` | 19 | corrected | high | 这是一般禁止占用国家重要湿地的规则，未明示特定被命令主体，国家不是actor；action_key不应混入例外。exception必须完整列出四类项目，不能仅写“除外”。 |
| 52 | `external-audit-ff8081817d99a651017deb6fd24533af-a19-p2-root-48` | 19 | corrected | high | 建设项目的选址选线义务未明示具体义务人，国家不是actor；action_key不应以“无法避让的”残句结尾，应与下一条关于不得已减少占用的条件规则分开。 |
| 53 | `external-audit-ff8081817d99a651017deb6fd24533af-a19-p2-root-49` | 19 | corrected | high | 本规则以选址选线无法避让湿地为触发条件，原conditions为空；义务主体仍未明示，不能标国家。动作应保留减少占用和减轻影响两项要求。 |
| 54 | `external-audit-ff8081817d99a651017deb6fd24533af-a19-p3-root-50` | 19 | corrected | high | 义务主体是办理建设项目规划选址、选线审批或核准的机关，不是国家；涉及国家重要湿地及审批核准时点的条件正确。 |
| 55 | `external-audit-ff8081817d99a651017deb6fd24533af-a19-p3-root-51` | 19 | corrected | high | 主体仍是审批或核准机关，不是国家；条件应继承上句“审批或者核准时”的时点，不能只写涉及省级或一般湿地。 |
| 56 | `external-audit-ff8081817d99a651017deb6fd24533af-a20-p0-root-52` | 20 | confirmed_correct | high | 第20条首句duty、未标明主体、确需临时占用湿地的条件及依法办理动作均正确；quote准确，无例外、时间范围或表格。 |
| 57 | `external-audit-ff8081817d99a651017deb6fd24533af-a20-p0-root-53` | 20 | corrected | high | action_key“超过二年”缺少主体与“不得超过”规范含义；条件应为临时占用湿地，时间范围应保留“一般不得超过二年”。原inherited_from含本条自身root-53，必须删除自引用。 |
| 58 | `external-audit-ff8081817d99a651017deb6fd24533af-a20-p0-root-54` | 20 | corrected | high | 本项是不得修建永久性建筑物的独立禁止，条件应为临时占用湿地；二年期限不适用于本项，time_scope应清空。原继承含自身root-53，应删除。 |
| 59 | `external-audit-ff8081817d99a651017deb6fd24533af-a20-p1-root-55` | 20 | corrected | high | 义务主体是用地单位或者个人，不是仅个人；条件应仅保留临时占用期满后一年内，actor不应混入条件，time_scope保留该期间。 |
| 60 | `external-audit-ff8081817d99a651017deb6fd24533af-a21-p0-root-56` | 21 | corrected | high | 义务主体是经依法批准占用重要湿地的单位；除因防洪、航道、港口或其他水工程占用河道管理范围及蓄滞洪区内湿地的情形是完整例外，必须写入exceptions并标priority=exception。 |
| 61 | `external-audit-ff8081817d99a651017deb6fd24533af-a21-p0-root-57` | 21 | corrected | high | 缴纳主体应继承上句“经依法批准占用重要湿地的单位”，不是未标明；没有条件恢复重建的条件正确，execution阶段与继承root-56正确。 |
| 62 | `external-audit-ff8081817d99a651017deb6fd24533af-a21-p0-root-58` | 21 | corrected | medium | 这是缴纳湿地恢复费产生的法律效果，other宜标effect；主体为承担恢复义务的单位，条件仅“缴纳湿地恢复费”，不能整句自指。 |
| 63 | `external-audit-ff8081817d99a651017deb6fd24533af-a21-p1-root-59` | 21 | corrected | high | 主体是国务院财政部门（会同林业草原等部门），不是国务院；制定管理办法是职责，other改duty。上句不再重复缴费不是本款条件，阶段应为一般规范制定而非费用执行。 |
| 64 | `external-audit-ff8081817d99a651017deb6fd24533af-a22-p0-root-60` | 22 | corrected | medium | 主体是国务院林业草原主管部门，不是国务院；动态监测与掌握变化信息属于调查监测阶段，stage由general调整为investigation。 |
| 65 | `external-audit-ff8081817d99a651017deb6fd24533af-a22-p1-root-61` | 22 | corrected | medium | 主体是国务院林业草原主管部门，不是国务院；生态状况评估属于调查监测阶段，stage由general调整为investigation，动作完整。 |
| 66 | `external-audit-ff8081817d99a651017deb6fd24533af-a22-p2-root-62` | 22 | corrected | medium | 主体是省级政府林业草原主管部门，不是省级政府本身；动态监测评估属于调查监测阶段，stage由general调整为investigation。 |
| 67 | `external-audit-ff8081817d99a651017deb6fd24533af-a22-p3-root-63` | 22 | corrected | medium | 主体是县级以上地方政府林业草原主管部门，不是地方政府本身；动态监测属于调查监测阶段，stage由general调整为investigation。 |
| 68 | `external-audit-ff8081817d99a651017deb6fd24533af-a23-p0-root-64` | 23 | corrected | high | action_key不应含条号；政策原则条款没有独立适用条件，conditions应清空，other可保留。 |
| 69 | `external-audit-ff8081817d99a651017deb6fd24533af-a24-p0-root-65` | 24 | corrected | high | 主体是省级以上人民政府及其有关部门，泛称政府不精确；“依法将湿地纳入”是法定职责，other改duty。条件应是规划与保护需要，而非整句自指，action_key去条号。 |
| 70 | `external-audit-ff8081817d99a651017deb6fd24533af-a25-p0-root-66` | 25 | corrected | high | 义务主体包括地方各级政府及其有关部门，原actor遗漏部门；duty与动作完整。 |
| 71 | `external-audit-ff8081817d99a651017deb6fd24533af-a25-p1-root-67` | 25 | corrected | high | 义务主体是从事湿地利用活动的单位和个人，不是地方各级政府；利用活动条件正确，动作完整。 |
| 72 | `external-audit-ff8081817d99a651017deb6fd24533af-a25-p2-root-68` | 25 | corrected | high | 主体应精确为县级以上人民政府有关部门，不是泛称部门；办理相关行政许可的时点条件正确，duty与动作完整。 |
| 73 | `external-audit-ff8081817d99a651017deb6fd24533af-a26-p0-root-69` | 26 | corrected | medium | 本款包含政府分类指导、控制规模的职责和鼓励单位个人的政策两句，原other过粗。本行先修政府职责为duty；“鼓励单位和个人开展……”宜另立other规范。action_key去条号，条件限定省级重要湿地和一般湿地。 |
| 74 | `external-audit-ff8081817d99a651017deb6fd24533af-a26-p1-root-70` | 26 | corrected | high | 主体、duty和动作正确；上款分类指导与鼓励政策不是本款条件，conditions应清空。 |
| 75 | `external-audit-ff8081817d99a651017deb6fd24533af-a27-p0-root-71` | 27 | confirmed_correct | high | 第27条首句duty、县级以上地方人民政府主体、优化产业布局动作和general阶段均正确；quote准确，无条件、例外或表格。 |
| 76 | `external-audit-ff8081817d99a651017deb6fd24533af-a27-p1-root-72` | 27 | confirmed_correct | high | 第27条第二款permission、县级以上地方人民政府主体、扶持推动绿色发展动作和general阶段均正确；quote准确，无条件、例外或表格。 |
| 77 | `external-audit-ff8081817d99a651017deb6fd24533af-a28-p0-root-73` | 28 | corrected | high | 第28条首句“禁止下列……”是规范列表主干，不是纯标题，不能作为非规范拒绝；但action_key以“下列”开头不够完整，条件“下列”也无实质内容。应保留为禁止母规则，由五项具体行为继承。 |
| 78 | `external-audit-ff8081817d99a651017deb6fd24533af-a28-p1-一-74` | 28 | corrected | high | 本项是第28条禁止列表项，模态应继承主干的prohibition，不能标other；action_key去掉项号“一”，条件“下列”无实际内容，应清空。 |
| 79 | `external-audit-ff8081817d99a651017deb6fd24533af-a28-p2-二-75` | 28 | corrected | high | 本项应继承第28条主干的禁止模态；action_key去项号“二”，条件清空。继承应直接指向主干root-73，而非上一并列项root-74。 |
| 80 | `external-audit-ff8081817d99a651017deb6fd24533af-a28-p3-三-76` | 28 | corrected | high | 本项应继承主干的禁止模态；action_key去项号“三”，禁止行为本身不应复制为条件。继承直接指向主干root-73，不是上一并列项。 |
| 81 | `external-audit-ff8081817d99a651017deb6fd24533af-a28-p4-四-77` | 28 | corrected | high | 本项应继承主干的禁止模态；action_key去项号“四”，禁止行为本身不应复制为条件。继承直接指向主干root-73。 |
| 82 | `external-audit-ff8081817d99a651017deb6fd24533af-a28-p5-五-78` | 28 | corrected | high | 本项应继承主干的禁止模态；action_key去项号“五”，兜底禁止行为本身不应复制为条件。继承直接指向主干root-73。 |
| 83 | `external-audit-ff8081817d99a651017deb6fd24533af-a29-p0-root-79` | 29 | corrected | high | 主体是县级以上人民政府有关部门，不是泛称部门；duty及监测、防控动作完整。 |
| 84 | `external-audit-ff8081817d99a651017deb6fd24533af-a30-p0-root-80` | 30 | corrected | high | 主体应精确为县级以上人民政府，不宜仅用政府；duty和动作正确。 |
| 85 | `external-audit-ff8081817d99a651017deb6fd24533af-a30-p0-root-81` | 30 | corrected | high | 禁止义务主体是任何单位和个人，不是仅个人；prohibition与动作正确。 |
| 86 | `external-audit-ff8081817d99a651017deb6fd24533af-a30-p1-root-82` | 30 | corrected | high | 本句未明示特定被命令主体，actor不宜固定为个人；地点范围应进入条件，禁止动作完整。 |
| 87 | `external-audit-ff8081817d99a651017deb6fd24533af-a30-p1-root-83` | 30 | corrected | medium | 义务主体是开展观鸟、科研、科普等活动的单位和个人，不是所有个人；条件应为开展相关活动，动作完整。 |
| 88 | `external-audit-ff8081817d99a651017deb6fd24533af-a30-p2-root-84` | 30 | corrected | high | 本句是被动保护措施要求，未明示实施主体，个人是误标；重要水生生物栖息地条件正确。 |
| 89 | `external-audit-ff8081817d99a651017deb6fd24533af-a30-p2-root-85` | 30 | corrected | high | 义务主体明确是建设单位，不是个人；条件应保留依法批准建闸筑坝且可能影响洄游，删除条件中混入的actor。 |
| 90 | `external-audit-ff8081817d99a651017deb6fd24533af-a30-p3-root-86` | 30 | corrected | high | 本句未明示特定禁止对象，个人误标；action_key不应把“确需引进的”条件性后续动作混入禁止动作。条件错承上句建闸筑坝，应清空；确需引进的评估批准作为例外条件完整保留。 |
| 91 | `external-audit-ff8081817d99a651017deb6fd24533af-a30-p3-root-87` | 30 | corrected | medium | 这是确需引进外来物种时的独立评估批准义务，不是上句建闸筑坝义务；actor不宜仅标个人，条件应为确需引进外来物种，并继承禁止规则root-86形成例外关系。 |
| 92 | `external-audit-ff8081817d99a651017deb6fd24533af-a31-p0-root-88` | 31 | corrected | high | 主体是国务院水行政主管部门和地方各级政府的复合主体，不是仅国务院；duty和动作完整。 |
| 93 | `external-audit-ff8081817d99a651017deb6fd24533af-a32-p0-root-89` | 32 | corrected | high | 主体是国务院自然资源主管部门和沿海地方各级政府的复合主体，不是仅国务院；duty和动作完整。 |
| 94 | `external-audit-ff8081817d99a651017deb6fd24533af-a32-p0-root-90` | 32 | corrected | medium | 本句要求经依法批准的项目同步修复，未明示具体实施主体，国务院是误标；经依法批准的项目作为条件正确，动作完整。 |
| 95 | `external-audit-ff8081817d99a651017deb6fd24533af-a33-p0-root-91` | 33 | corrected | high | 主体是国务院住房城乡建设主管部门和地方各级政府的复合主体，不是仅国务院；duty和动作完整。 |
| 96 | `external-audit-ff8081817d99a651017deb6fd24533af-a34-p0-root-92` | 34 | corrected | high | 主体与duty正确，但“红树林湿地所在地县级以上地方人民政府”是actor而不是适用条件，conditions应清空；动作完整。 |
| 97 | `external-audit-ff8081817d99a651017deb6fd24533af-a34-p1-root-93` | 34 | corrected | high | 本句是被动列入名录要求，未明示列名主体；上款红树林所在地政府不是本款主体，原actor与条件均错。条件应保留红树林湿地这一对象。 |
| 98 | `external-audit-ff8081817d99a651017deb6fd24533af-a34-p1-root-94` | 34 | corrected | high | 本句继续规定红树林湿地的名录处理，未明示列名主体，国家不是actor；条件“符合国家重要湿地标准”正确，并应继承root-93的红树林对象范围。 |
| 99 | `external-audit-ff8081817d99a651017deb6fd24533af-a34-p2-root-95` | 34 | corrected | high | 本句未明示特定被命令主体，国家不是actor；条件“符合国家重要湿地标准”错承上款，应清空。后句经评估且因国家重大项目、防灾减灾等需要占用的办理与修复规则是完整例外，应写入exceptions。 |
| 100 | `external-audit-ff8081817d99a651017deb6fd24533af-a34-p2-root-96` | 34 | corrected | medium | 本句是前述禁止的例外条件规则，义务主体为确需占用的单位，不是国家；条件应保留经评估、项目或防灾需要及红树林湿地对象，并继承root-95的禁止语境。 |

## 七、证据来源

- [军队选举办法 normalized](<../../../data/normalized/external-audit-ff8081817ab22e0c017abd51fda1054a.json>)；[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff8081817ab22e0c017abd51fda1054a>)。
- [湿地保护法 normalized](<../../../data/normalized/external-audit-ff8081817d99a651017deb6fd24533af.json>)；[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff8081817d99a651017deb6fd24533af>)。
- [inventory_v2.json](<../../../data/semantic/inventory_v2.json>)、[major-defects.md](<../../../legal-experts/major-defects.md>)、[major-defects.json](<../../../legal-experts/major-defects.json>)、[skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../../legal-experts/skipped-fragments.json>)。

本报告仅写入 `reviews/round2/norm-review/results/norm-c247.jsonl` 与本文件，未修改inventory、黄金集、源码或其他审查结果。
