# norm-c239 法律规范逐条复核报告

## 一、范围、资料与结论

- 复核输入：[norm-c239.jsonl](<reviews/round2/norm-review/slices-compact/norm-c239.jsonl>)，共100条，顺序为本报告及结果JSONL顺序。
- 对应条文：[对外国籍船舶管理规则](<data/normalized/external-audit-ff8080816f3e98bd016f4241e4b20407.json>)第28—53条40条、[行政区域界线管理条例](<data/normalized/external-audit-ff8080816f3e98bd016f42477b640455.json>)第1—20条42条、[军服管理条例](<data/normalized/external-audit-ff8080816f3e98bd016f424db73c049c.json>)第1—7条18条。
- 规范底稿：[inventory_v2.json](<data/semantic/inventory_v2.json>)中对应100个实例；100/100 ID匹配，100/100原quote与normalized条文逐字一致，100/100为region=main且table={}。
- 专家材料：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)均已读取。两份报告未直接点名本片三部法规；本片适用其一般原则：不得以“根据/按照/并”等残片作动作、不得把审查对象或处罚对象当主体、触发条件与后果分离、但书例外须完整、正文规范优先于表格隔离。
- 官方链接均取自对应normalized文档source.detail_url，未猜造URL。

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 99 | 99% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |

| document | confirmed_correct | corrected | rejected | needs_legal_review | 合计 |
|---|---:|---:|---:|---:|---:|
| 中华人民共和国对外国籍船舶管理规则 | 1 | 39 | 0 | 0 | 40 |
| 行政区域界线管理条例 | 0 | 42 | 0 | 0 | 42 |
| 军服管理条例 | 0 | 18 | 0 | 0 | 18 |

置信度：high=84，medium=16，low=0。

原引文100/100准确；为拆分复合规则而收窄引文4条：`external-audit-ff8080816f3e98bd016f4241e4b20407-a31-p0-root-62`、`external-audit-ff8080816f3e98bd016f4241e4b20407-a44-p0-root-80`、`external-audit-ff8080816f3e98bd016f4241e4b20407-a45-p0-root-81`、`external-audit-ff8080816f3e98bd016f424db73c049c-a7-p0-root-18`。其余corrected_quote均为null。confirmed_correct行的修正模板、适用性、引文和继承均为null。

## 二、主要工程修复清单

1. **动作残片/条号污染**：凡action_key以“第X条”开头、以“也/才/并”结尾、只保留“遵守/根据/按照”等孤立动词，或把整句正文复制为action_key的，按结果JSONL替换为完整动作。典型：D1第28—30、33—34、41—43、46—48、52—53条；D2第1—2、5、10—11、14—16、18—20条；D3第1—2、4、7条。
2. **主体错标或过泛**：D1第28条“公司”、第31条“组织”、第36条“部门”、第47—48条“人员”、第50条“司法机关”；D2第2条“国务院”、第3/14/16—18条把机关概称或国家作为主体；D3第4条“企业”、第6条“部门”等均须改为实际义务/权限/责任主体。复合主体须保留“或者”“毗邻各方”等限定。
3. **触发条件与后果分离**：删除整句复写式conditions；把事故、申请、违法行为、损失等触发单独列入conditions，把处分、罚款、许可后行为、无效、废止等写入consequence。D2第16条主干与四项必须形成“主体+行为+两类后果”的继承链。
4. **继承修复**：D1第28条root-57补继承root-56解析“上述危险货物”；第36条root-68不再继承root-67；第42条root-77删除自引用；第46条root-85改继承root-83而非并列的root-84。D2第7条root-17保留对root-16的对象继承并补全但书；D2第16条四项继承root-32/33；D3第7条root-17继承root-16解析“其”。
5. **模态与阶段**：将“应/必须/不得/可视/才可以/仍为有效/自……施行/从严处理”等分别映射为duty、prohibition、permission、effect、penalty；事故报告、联合检查、争议处理用investigation，许可申请用service，申诉用review，处罚和责任用execution，施工安全和界线管理执行用execution。
6. **期间**：补D1第28条“开始装载三天以前”、第29条“开始装载三天之前”、第46条root-84“进入第一港口后四十八小时内”；删D1第53条误取的1957年旧法颁发日期；D2第12条保留“每5年一次”和“随时”，第20条保留“2002年7月1日起”。
7. **拆分建议**：D1第30条一般航行/事故应急，第31条权限/费用承担，第34条一般爱护/损坏处理，第44条动员权限/被动员船舶义务，第45条船长报告义务/建议权限，第53条批准施行/旧法废止；D2第4条公布/共同管理，第16条行政处分/刑事责任（已通过主干+四项表达，仍可物理拆实例），第17条修复费用/罚款/治安处罚，第18条处罚动作可再分责令/没收/罚款；D3第7条履约义务/工作人员保密禁止。上述拆分是建模粒度建议，不构成实体法疑义。
8. **表格与隔离**：本片100条全部为正文main、table={}，无需恢复表格碎片，也无附件/附表误隔离问题。

## 三、需仲裁清单（无needs_legal_review）

本片三部法规的规范含义均可由现行条文确定，故没有needs_legal_review。以下为表示口径仲裁，不影响JSONL中已给出的可执行修正：

| 争点 | 涉及实例 | 本稿处理 |
|---|---|---|
| 复合duty是否必须原子化 | D1第30、34条；D2第4条 | 本稿保留完整复合规则，证据中建议后续拆实例。 |
| “方可”句的模态 | D1第36条root-69、第42条root-78 | 按附条件许可permission处理；若建模规范把“应经鉴定/完成前置义务”一律视duty，应保持前置条件不变。 |
| 审批/监制/接收条款的模态 | D3第3条root-3、第4条root-6/7、第6条root-13 | 分别用procedure/duty；核心是主体与条件不得错位。 |
| 省略主体的补足 | D2第4条root-7、第8条root-18、第14条root-28；D3第6条root-14 | 法条未明示时保留未标明；root-14根据军服承制企业定义推定为承制企业，置信度medium。 |
| 效力/责任效果模态 | D1第51条root-94、第53条root-96；D2第6条root-12 | 使用effect；若枚举不允许effect，可映射为legal_effect但不得映射为程序。 |

## 四、逐条裁决表

| # | norm_id | 条 | verdict | confidence | 裁决与关键证据 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a28-p0-root-57` | 28 | corrected | high | “公司”不是本条规范主体；条文主体是出口船舶，义务为装载前申请签证并经许可后装运。“上述危险货物”须继承同条root-56的危险货物清单；三天以前是法定期限，不应留空。核对normalized第28条与inventory对应span，引文准确，region=main，table={}。 |
| 2 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a29-p0-root-58` | 29 | corrected | high | “应”构成义务，不是other；action_key混入条号且未结构化。主体是船舶，港务监督是申请对象。应保留书面申请事项和指定泊位装载两项关联义务。核对normalized第29条及inventory span，quote准确，table={}。 |
| 3 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a30-p0-root-59` | 30 | corrected | medium | 原other、未标明及全文条件均不准确。一般航行义务与事故应急义务同属duty，本行先完整保留复合规则；工程上宜再拆为“一般航行义务”和“沉没危险应急义务”，避免把事故条件误用于一般义务。核对normalized第30条，quote准确，table={}。 |
| 4 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a30-p0-root-60` | 30 | corrected | high | 主体明确为船方，不是未标明；“及时设置临时信号标志”是duty。本句条件、主体、动作均自足，不需从root-59继承模态或主体，故清除不必要的继承。核对normalized第30条及inventory span，quote准确，table={}。 |
| 5 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a31-p0-root-61` | 31 | corrected | high | 这是打捞事项的法规指引，procedure可保留；action_key不应含条号，条件应仅为打捞对象范围，不能复写完整句。核对normalized第31条及inventory span，quote准确，table={}。 |
| 6 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a31-p0-root-62` | 31 | corrected | medium | “可视”授予港务监督处分权限，主体不是“组织”，stage应为execution。原句后半“全部责任和费用应由所有人承担”是另一主体的义务，本行收窄引文先保留权限主干，并建议另拆所有人费用承担实例。核对normalized第31条，收窄引文为连续原文，table={}。 |
| 7 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a32-p0-root-63` | 32 | corrected | high | “应报告或送交”是船舶义务，原conditions为空遗漏触发情形；奖励是港务监督的酌定法律效果，不应混入action_key。核对normalized第32条及inventory span，quote准确，table={}。 |
| 8 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a33-p0-root-64` | 33 | corrected | high | 主体是船舶，义务是显示信号并招用垃圾船（车）；原other、未标明、条号残片及整句条件均需修正。核对normalized第33条，quote准确，table={}。 |
| 9 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a34-p0-root-65` | 34 | corrected | medium | 一般爱护义务与损坏后的报告、修复义务均为duty，主体是船舶。原整句条件不能区分一般义务与损坏触发；本行保留复合规则，工程上建议拆为一般爱护义务和损坏事故义务。核对normalized第34条，quote准确，table={}。 |
| 10 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a35-p0-root-66` | 35 | corrected | high | 禁止句已明确船舶为被禁止行为主体，actor_role不宜为未标明；地域条件正确，禁止动作完整。核对normalized第35条及inventory span，quote准确，table={}。 |
| 11 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a36-p0-root-67` | 36 | corrected | high | duty正确，但主体是船舶，且排放事项是义务触发条件，原conditions为空不完整。核对normalized第36条及inventory span，quote准确，table={}。 |
| 12 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a36-p0-root-68` | 36 | corrected | high | 本句是来自疫情港口船舶的卫生处理义务，不是root-67排水批准义务的继承；主体、条件均自足，应清除错误继承。核对normalized第36条，quote准确，table={}。 |
| 13 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a36-p0-root-69` | 36 | corrected | medium | “部门”是鉴定主体，不是排放规范主体；规范主体是船舶。“经鉴定合格后方可”表达附条件许可，故为permission而非other。核对normalized第36条，quote准确，table={}。 |
| 14 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a37-p0-root-70` | 37 | corrected | high | “应备有……记载”是记录保存义务，duty比procedure准确；主体为油轮和使用燃油的船舶，不能未标明。原条件整句复写应删除。核对normalized第37条，quote准确，table={}。 |
| 15 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a38-p0-root-71` | 38 | corrected | high | 原action_key只取最后一项，conditions还被截断。完整义务包括记日志、立即报告和防止扩散，主体是船舶，触发条件是港口和沿海水域污染事故。核对normalized第38条，quote准确，table={}。 |
| 16 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a38-p0-root-72` | 38 | corrected | high | 本句是污染事故处理中采用化学剂时的申请义务，主体船舶由root-71语境继承；条件只需“需采用化学剂处理”，不应整句复写。核对normalized第38条，quote准确，table={}。 |
| 17 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a39-p0-root-73` | 39 | corrected | high | procedure可保留；action_key应去除条号，条件应仅为“本章未列事项”，不能把办理动作也写入条件。核对normalized第39条，quote准确，table={}。 |
| 18 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a40-p0-root-74` | 40 | confirmed_correct | high | 严禁构成prohibition；条文未明示具体行为人，保留未标明恰当；禁止动作、场所、一般阶段、空条件/例外及quote均正确。核对normalized第40条与inventory span，region=main，table={}。 |
| 19 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a41-p0-root-75` | 41 | corrected | high | “应采取”是duty而非other；主体为作业中的船舶/油船，条件应为两类作业，不应复写整句。核对normalized第41条，quote准确，table={}。 |
| 20 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a42-p0-root-76` | 42 | corrected | high | 这是施工安全义务，stage应为execution而非investigation；主体是船舶，动作应完整去除条号。核对normalized第42条，quote准确，table={}。 |
| 21 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a42-p0-root-77` | 42 | corrected | high | 原action_key以“才”残片结尾，且inherited_from含自身，必须删除自引用。义务主体船舶由root-76继承，条件须同时保留港内烧焊和油舱/邻近部位。核对normalized第42条，quote准确，table={}。 |
| 22 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a42-p0-root-78` | 42 | corrected | high | “才可以烧焊”是附条件许可，permission正确；但action_key仅“烧焊”丢失全部前提，conditions也未包含本句全部前置条件。继承root-76、root-77合理且无自引用。核对normalized第42条，quote准确，table={}。 |
| 23 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a43-p0-root-79` | 43 | corrected | high | “应立即报告”是duty，主体船舶明确；action_key不应含条号，条件应为失火或海难。核对normalized第43条，quote准确，table={}。 |
| 24 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a44-p0-root-80` | 44 | corrected | medium | “可动员和指挥”是港务监督权限，不是未标明主体的other。后句“被动员船舶有责任尽力救助”是另一主体的义务，本行收窄引文保留权限主干，建议另拆被动员船舶救助义务。核对normalized第44条，收窄引文连续准确，table={}。 |
| 25 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a45-p0-root-81` | 45 | corrected | medium | 原permission只取“提出建议”，遗漏同句强制报告和提供资料义务，且主体不是泛称人员。本行收窄引文保留duty主干；尾部“可以提出有关救助的建议”应另拆为船长的permission。核对normalized第45条，收窄引文连续准确，table={}。 |
| 26 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a45-p0-root-82` | 45 | corrected | high | 义务主体是“有关方面”，不是人员；action_key不应仅为“遵守”，应完整指向港务监督的安全秩序决定。遵守决定属执行阶段。核对normalized第45条，quote准确，table={}。 |
| 27 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a46-p0-root-83` | 46 | corrected | high | 原other、未标明及空条件均不准确；主体船舶、触发海损事故、duty和investigation阶段可确定。核对normalized第46条，quote准确，table={}。 |
| 28 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a46-p0-root-84` | 46 | corrected | high | 主体明确为船长，不是未标明；条件应为港区以外发生，time_scope应保留起算点。继承root-83仅用于海损事故语境。核对normalized第46条，quote准确，table={}。 |
| 29 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a46-p0-root-85` | 46 | corrected | high | 港区内与港区以外是并列情形，不应继承root-84；应回到海损事故主规范root-83。主体船长、duty、二十四小时期间正确。核对normalized第46条，quote准确，table={}。 |
| 30 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a47-p0-root-86` | 47 | corrected | high | 主体是肇事船舶，不是“人员”；other应改为duty。条件应保留地域和事故触发，动作须完整。核对normalized第47条，quote准确，table={}。 |
| 31 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a47-p0-root-87` | 47 | corrected | high | “从严处理”是法律责任后果，不应写入action_key；主体是肇事者，不是泛称人员。触发行为是见危不救、隐匿逃遁，故用penalty并将后果单列。核对normalized第47条，quote准确，table={}。 |
| 32 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a48-p0-root-88` | 48 | corrected | high | 主体船舶明确，other应改duty；空conditions遗漏船员死亡事故触发。核对normalized第48条，quote准确，table={}。 |
| 33 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a48-p0-root-89` | 48 | corrected | high | 主体应为船方或者港方人员，不是泛称人员；duty、保留现场和双方报告动作应完整，条件不应复写动作。核对normalized第48条，quote准确，table={}。 |
| 34 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a48-p0-root-90` | 48 | corrected | high | 申请调查处理权主体是当事的任何一方；刑事管辖句是独立法律效果，不应拼进action_key。条件只需“发生纠纷”。核对normalized第48条，quote准确，table={}。 |
| 35 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a49-p0-root-91` | 49 | corrected | high | procedure与investigation阶段可保留；action_key应去条号，条件只需“本章未列事项”。核对normalized第49条，quote准确，table={}。 |
| 36 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a50-p0-root-92` | 50 | corrected | high | 司法机关是移送对象，不是处分规范主体；主体应为违法者。处罚触发行为与警告、罚款、移送后果必须分离，不能全文复写为条件和动作。核对normalized第50条，quote准确，table={}。 |
| 37 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a51-p0-root-93` | 51 | corrected | high | 申诉主体明确为受处分者，不是未标明；permission正确，申诉属review阶段，十五日期间应保留起算点。核对normalized第51条，quote准确，table={}。 |
| 38 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a51-p0-root-94` | 51 | corrected | medium | 本句是申诉期间原处分效力持续的效果规则，不是procedure；主体承接受处分者，条件为没有变更决定，stage为review。核对normalized第51条，quote准确，table={}。 |
| 39 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a52-p0-root-95` | 52 | corrected | high | procedure可保留；action_key应去条号，条件应仅保留避碰未列事项范围。核对normalized第52条，quote准确，table={}。 |
| 40 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a53-p0-root-96` | 53 | corrected | high | 本条同时包含批准施行和旧法废止两个法律效果，other不足以表达；主体为国务院。1957年日期是被废法规的颁发日期，不是本规则time_scope，应删除。建议工程上将废止效果另拆。核对normalized第53条，quote准确，table={}。 |
| 41 | `external-audit-ff8080816f3e98bd016f42477b640455-a1-p0-root-1` | 1 | corrected | high | 目的条款的立法主体是国务院；action_key混入条号和目的全文，应仅为“制定本条例”。目的本身不是适用条件。核对normalized第1条及inventory span，quote准确，table={}。 |
| 42 | `external-audit-ff8080816f3e98bd016f42477b640455-a2-p0-root-2` | 2 | corrected | high | 定义中的国务院及省级政府是批准机关，不是定义规范主体；actor_role应为未标明。定义内容不应复写为conditions，action_key应去条号。核对normalized第2条，quote准确，table={}。 |
| 43 | `external-audit-ff8080816f3e98bd016f42477b640455-a2-p1-root-3` | 2 | corrected | high | duty、主体和执行阶段正确；原conditions误把第2条定义复制到本款，且scope指向本款却包含不存在的前句文本，应清空。核对normalized第2条第二款，quote准确，table={}。 |
| 44 | `external-audit-ff8080816f3e98bd016f42477b640455-a2-p1-root-4` | 2 | corrected | high | 禁止主体是“任何组织或者个人”，仅标个人不完整；定义不是本句条件，应删除。核对normalized第2条第二款，quote准确，table={}。 |
| 45 | `external-audit-ff8080816f3e98bd016f42477b640455-a3-p0-root-5` | 3 | corrected | high | “负责”确立管理职责，主体是国务院民政部门而非国务院本身；action_key不应含条号。核对normalized第3条，quote准确，table={}。 |
| 46 | `external-audit-ff8080816f3e98bd016f42477b640455-a3-p0-root-6` | 3 | corrected | high | 主体应为县级以上地方各级人民政府民政部门，不能泛称地方各级人民政府；管理职责用duty表达。核对normalized第3条，quote准确，table={}。 |
| 47 | `external-audit-ff8080816f3e98bd016f42477b640455-a4-p0-root-7` | 4 | corrected | high | 本句未明示公布主体，保留未标明；duty、公布方式及勘定后条件均正确，stage宜为execution。核对normalized第4条首句，quote准确，table={}。 |
| 48 | `external-audit-ff8080816f3e98bd016f42477b640455-a4-p1-root-8` | 4 | corrected | medium | 原actor仅国务院、action为整句，遗漏共同管理主体。公布主体是国务院民政部门，管理主体是毗邻省级人民政府；本行保留复合duty，工程上宜拆为公布义务和共同管理义务。核对normalized第4条第二款，quote准确，table={}。 |
| 49 | `external-audit-ff8080816f3e98bd016f42477b640455-a4-p1-root-9` | 4 | corrected | medium | 原actor遗漏毗邻共同管理政府，整句条件也不当。本行完整保留公布与共同管理复合duty，建议工程上拆分。核对normalized第4条第二款，quote准确，table={}。 |
| 50 | `external-audit-ff8080816f3e98bd016f42477b640455-a5-p0-root-10` | 5 | corrected | medium | 本条界定实地位置的法定标定标准，definition比other更准确；主体未标明，定义全文不是适用条件。核对normalized第5条，quote准确，table={}。 |
| 51 | `external-audit-ff8080816f3e98bd016f42477b640455-a6-p0-root-11` | 6 | corrected | high | 禁止主体包括任何组织和个人，仅标个人过窄；界桩保护属界线管理执行阶段。核对normalized第6条首句，quote准确，table={}。 |
| 52 | `external-audit-ff8080816f3e98bd016f42477b640455-a6-p0-root-12` | 6 | corrected | high | “其行为无效”是法律效果，不是other；主体为非法移动界桩的组织或个人，不能仅为个人。效果应与触发行为分列。核对normalized第6条首句，quote准确，table={}。 |
| 53 | `external-audit-ff8080816f3e98bd016f42477b640455-a6-p1-root-13` | 6 | corrected | high | duty正确，但actor应精确到毗邻各有关人民政府；“行政区域界线毗邻的各有关人民政府”是主体而非额外条件，应移出conditions。核对normalized第6条第二款，quote准确，table={}。 |
| 54 | `external-audit-ff8080816f3e98bd016f42477b640455-a6-p1-root-14` | 6 | corrected | high | 修复主体是分工管理该界桩的一方，不是泛称政府；“由……修复”确立义务，other应改duty。条件只需界桩损坏。核对normalized第6条第二款，quote准确，table={}。 |
| 55 | `external-audit-ff8080816f3e98bd016f42477b640455-a6-p2-root-15` | 6 | corrected | high | duty正确；actor应精确，条件应只保留建设、开发等需移动或增设界桩的触发，不能夹带主体。核对normalized第6条第三款，quote准确，table={}。 |
| 56 | `external-audit-ff8080816f3e98bd016f42477b640455-a7-p0-root-16` | 7 | corrected | high | 禁止主体明确为毗邻任何一方，不是未标明；该主体不是条件。stage应为界线管理执行阶段。核对normalized第7条首句，quote准确，table={}。 |
| 57 | `external-audit-ff8080816f3e98bd016f42477b640455-a7-p0-root-17` | 7 | corrected | high | “除外”前的完整例外是“行政区域界线协议书中另有约定”，不能只抽“除外”。主体承接毗邻有关政府，改变对象由root-16继承；动作不应包含除外文本。核对normalized第7条，quote准确，table={}。 |
| 58 | `external-audit-ff8080816f3e98bd016f42477b640455-a8-p0-root-18` | 8 | corrected | high | duty正确，但action_key仅“维持原貌”丢失标志物范围；条文未明示义务主体，保留未标明。核对normalized第8条首句，quote准确，table={}。 |
| 59 | `external-audit-ff8080816f3e98bd016f42477b640455-a8-p0-root-19` | 8 | corrected | high | 主体应精确为有关县级以上人民政府民政部门，不是泛称部门；条件只保留自然/其他原因导致标志物变化。核对normalized第8条次句，quote准确，table={}。 |
| 60 | `external-audit-ff8080816f3e98bd016f42477b640455-a9-p0-root-20` | 9 | corrected | high | duty正确；actor应精确到毗邻各有关人民政府，条件只保留经批准变更界线，不能夹带主体。核对normalized第9条，quote准确，table={}。 |
| 61 | `external-audit-ff8080816f3e98bd016f42477b640455-a10-p0-root-21` | 10 | corrected | high | duty及触发条件正确；法条未明示申请用地主体，保留未标明，动作完整。核对normalized第10条及inventory span，quote准确，table={}。 |
| 62 | `external-audit-ff8080816f3e98bd016f42477b640455-a11-p0-root-22` | 11 | corrected | high | procedure可保留，但actor不是政府；条文未列明实际使用管理主体。条件应区分两类地域，action_key去条号并不复写全文。核对normalized第11条，quote准确，table={}。 |
| 63 | `external-audit-ff8080816f3e98bd016f42477b640455-a12-p0-root-23` | 12 | corrected | high | duty、investigation和5年期间正确；actor应精确，主体不是额外条件。核对normalized第12条首句，quote准确，table={}。 |
| 64 | `external-audit-ff8080816f3e98bd016f42477b640455-a12-p0-root-24` | 12 | corrected | high | “由……共同安排”是duty而非other；主体为毗邻各有关人民政府，条件应为特殊情形，期间为随时。核对normalized第12条次句，quote准确，table={}。 |
| 65 | `external-audit-ff8080816f3e98bd016f42477b640455-a12-p0-root-25` | 12 | corrected | high | procedure可保留；主体是参加检查的各地方人民政府，不是泛称政府；条件应仅指向联合检查结果，action_key去整句复写。核对normalized第12条末句，quote准确，table={}。 |
| 66 | `external-audit-ff8080816f3e98bd016f42477b640455-a13-p0-root-26` | 13 | corrected | high | duty正确，归档保管属执行阶段而非一般阶段；材料清单是适用范围条件，主体法条未明示。核对normalized第13条，quote准确，table={}。 |
| 67 | `external-audit-ff8080816f3e98bd016f42477b640455-a14-p0-root-27` | 14 | corrected | high | 这是详图的法定定义，definition比other准确；“国家”修饰专题地图，不是规范主体。定义不应写入conditions。核对normalized第14条首句，quote准确，table={}。 |
| 68 | `external-audit-ff8080816f3e98bd016f42477b640455-a14-p0-root-28` | 14 | corrected | medium | “国家”不是绘图义务主体；法条未明示绘图者，保留未标明。本条确立强制绘图标准，duty比other准确。核对normalized第14条首句，quote准确，table={}。 |
| 69 | `external-audit-ff8080816f3e98bd016f42477b640455-a14-p1-root-29` | 14 | corrected | high | 主体应为国务院民政部门，不是国务院；原conditions误用上一句地图画法规则，应清空。编制职责用duty表达。核对normalized第14条第二款，quote准确，table={}。 |
| 70 | `external-audit-ff8080816f3e98bd016f42477b640455-a14-p1-root-30` | 14 | corrected | high | 主体应精确到省级政府民政部门；编制职责是duty，整句不是适用条件。核对normalized第14条第二款，quote准确，table={}。 |
| 71 | `external-audit-ff8080816f3e98bd016f42477b640455-a15-p0-root-31` | 15 | corrected | high | 处理主体明确为界线批准机关，不是未标明；procedure与争议处理条件正确，action_key应去条号。核对normalized第15条，quote准确，table={}。 |
| 72 | `external-audit-ff8080816f3e98bd016f42477b640455-a16-p0-root-32` | 16 | corrected | high | 责任主体是有关国家机关工作人员，不是国家；liability比空泛动作更准确，行政处分应入consequence。条件“下列”过残，应明确管理行为和列举结构。核对normalized第16条主干，quote准确，table={}。 |
| 73 | `external-audit-ff8080816f3e98bd016f42477b640455-a16-p0-root-33` | 16 | corrected | high | 这是刑事责任效果，不是procedure；主体承接root-32的有关国家机关工作人员，并须继承列举行为。重大损失是刑事触发条件，不能整句复写。核对normalized第16条主干，quote准确，table={}。 |
| 74 | `external-audit-ff8080816f3e98bd016f42477b640455-a16-p1-一-34` | 16 | corrected | high | 第（一）项不是独立程序，而是第16条行政处分与刑事责任的具体触发行为。应继承主干主体及两类后果，不能仅把“不……”抽成other/procedure；本行展开为完整liability。核对normalized第16条对应项，quote准确，table={}。 |
| 75 | `external-audit-ff8080816f3e98bd016f42477b640455-a16-p2-二-35` | 16 | corrected | high | 第（二）项不是独立程序，而是第16条行政处分与刑事责任的具体触发行为。应继承主干主体及两类后果，不能仅把“不……”抽成other/procedure；本行展开为完整liability。核对normalized第16条对应项，quote准确，table={}。 |
| 76 | `external-audit-ff8080816f3e98bd016f42477b640455-a16-p3-三-36` | 16 | corrected | high | 第（三）项不是独立程序，而是第16条行政处分与刑事责任的具体触发行为。应继承主干主体及两类后果，不能仅把“不……”抽成other/procedure；本行展开为完整liability。核对normalized第16条对应项，quote准确，table={}。 |
| 77 | `external-audit-ff8080816f3e98bd016f42477b640455-a16-p4-四-37` | 16 | corrected | high | 第（四）项不是独立程序，而是第16条行政处分与刑事责任的具体触发行为。应继承主干主体及两类后果，不能仅把“不……”抽成other/procedure；本行展开为完整liability。核对normalized第16条对应项，quote准确，table={}。 |
| 78 | `external-audit-ff8080816f3e98bd016f42477b640455-a17-p0-root-38` | 17 | corrected | high | 原duty把修复费用义务和行政机关罚款混为一个动作，主体也未标明。应以违法责任主体为actor，修复费用与罚款分别作为法律后果；工程上可再拆民事修复费用与行政罚款。核对normalized第17条，quote准确，table={}。 |
| 79 | `external-audit-ff8080816f3e98bd016f42477b640455-a17-p0-root-39` | 17 | corrected | high | 治安管理处罚是penalty，不是other；主体和基础行为由root-38继承，本句新增条件为构成违反治安管理行为。后果不应写入action_key。核对normalized第17条，quote准确，table={}。 |
| 80 | `external-audit-ff8080816f3e98bd016f42477b640455-a18-p0-root-40` | 18 | corrected | high | penalty可保留，但actor应为违法者而非政府；政府民政部门是处罚机关。action_key应去条号，条件只保留两项违法行为，处罚全文入consequence。核对normalized第18条，quote准确，table={}。 |
| 81 | `external-audit-ff8080816f3e98bd016f42477b640455-a19-p0-root-41` | 19 | corrected | medium | 这是参照适用/适用范围规则，procedure比other准确；主体法条未明示，action_key应去条号，条件为乡镇界线管理。核对normalized第19条，quote准确，table={}。 |
| 82 | `external-audit-ff8080816f3e98bd016f42477b640455-a20-p0-root-42` | 20 | corrected | high | 施行日期是法律效果，effect比other准确；action_key应去条号，time_scope应保留完整起算日期。核对normalized第20条，quote准确，table={}。 |
| 83 | `external-audit-ff8080816f3e98bd016f424db73c049c-a1-p0-root-1` | 1 | corrected | high | 立法主体是国务院；action_key混入条号和目的全文，目的不是适用条件。核对normalized第1条及inventory span，quote准确，table={}。 |
| 84 | `external-audit-ff8080816f3e98bd016f424db73c049c-a2-p0-root-2` | 2 | corrected | high | definition和未标明主体正确；action_key应去条号，定义内容不应复写为conditions。核对normalized第2条，quote准确，table={}。 |
| 85 | `external-audit-ff8080816f3e98bd016f424db73c049c-a3-p0-root-3` | 3 | corrected | medium | 批准主体是中央军事委员会，不是未标明；“由……批准”是审批权限配置，procedure比other准确。核对normalized第3条首句，quote准确，table={}。 |
| 86 | `external-audit-ff8080816f3e98bd016f424db73c049c-a3-p1-root-4` | 3 | corrected | high | 主体是军队军需主管部门，不是泛称部门；监制职责用duty表达。原conditions误复制前句中央军委批准内容，应清空。核对normalized第3条次句，quote准确，table={}。 |
| 87 | `external-audit-ff8080816f3e98bd016f424db73c049c-a4-p0-root-5` | 4 | corrected | high | duty正确；actor应限定为生产军服、军服专用材料的企业，不能泛称企业。企业身份是主体限定，不是conditions。核对normalized第4条首款，quote准确，table={}。 |
| 88 | `external-audit-ff8080816f3e98bd016f424db73c049c-a4-p1-root-6` | 4 | corrected | high | 企业是申请/被查验对象，不是名录列入决定主体；主体应为军队军需主管部门或其授权机构。“前款规定条件”须继承root-5，不能整句复写。核对normalized第4条第二款，quote准确，table={}。 |
| 89 | `external-audit-ff8080816f3e98bd016f424db73c049c-a4-p2-root-7` | 4 | corrected | high | procedure可保留；actor应精确到军队军需主管部门或其授权机构，不能泛称部门。条件只需存在生产任务，确定和签约动作应完整。核对normalized第4条第三款，quote准确，table={}。 |
| 90 | `external-audit-ff8080816f3e98bd016f424db73c049c-a5-p0-root-8` | 5 | corrected | high | duty和执行阶段正确；actor应限定为军服承制企业，而非所有企业。合同约定时间不是固定time_scope。核对normalized第5条首款，quote准确，table={}。 |
| 91 | `external-audit-ff8080816f3e98bd016f424db73c049c-a5-p1-root-9` | 5 | corrected | high | prohibition正确；action_key残留连接词“也”，必须删除。主体应限定为军服承制企业。核对normalized第5条第二款，quote准确，table={}。 |
| 92 | `external-audit-ff8080816f3e98bd016f424db73c049c-a5-p1-root-10` | 5 | corrected | high | 动作完整，但actor_role“企业”未体现军服承制企业身份限定；在空conditions下会不当扩张到所有企业。核对normalized第5条第二款，quote准确，table={}。 |
| 93 | `external-audit-ff8080816f3e98bd016f424db73c049c-a5-p2-root-11` | 5 | corrected | high | prohibition、工作人员主体和动作正确；主体限定已由actor_role表达，conditions不必重复主体。核对normalized第5条第三款，quote准确，table={}。 |
| 94 | `external-audit-ff8080816f3e98bd016f424db73c049c-a5-p2-root-12` | 5 | corrected | high | prohibition、主体和动作正确；与root-11为同句并列禁止，不需相互继承，主体限定不应重复写入conditions。核对normalized第5条第三款，quote准确，table={}。 |
| 95 | `external-audit-ff8080816f3e98bd016f424db73c049c-a6-p0-root-13` | 6 | corrected | medium | 试制品接收是附检验条件的程序/效果，主体是检验接收的军队军需主管部门或其授权机构，不是泛称部门。本行用procedure保留程序主干。核对normalized第6条首句，quote准确，table={}。 |
| 96 | `external-audit-ff8080816f3e98bd016f424db73c049c-a6-p0-root-14` | 6 | corrected | medium | 禁止销售/转让的主体是生产残次品的军服承制企业，不是部门；主体由第4条军服承制企业定义和第6条生产语境确定。条件“未经改制、染色等处理”正确。核对normalized第6条次句，quote准确，table={}。 |
| 97 | `external-audit-ff8080816f3e98bd016f424db73c049c-a6-p0-root-15` | 6 | corrected | high | 义务主体是军服承制企业，不是部门；部门是提出保管移交要求的一方。duty正确，条件应仅指向剩余材料。核对normalized第6条末句，quote准确，table={}。 |
| 98 | `external-audit-ff8080816f3e98bd016f424db73c049c-a7-p0-root-16` | 7 | corrected | high | duty正确；actor应限定为承运军服、军服专用材料的企业，主体限定不应重复作为conditions。核对normalized第7条首句，quote准确，table={}。 |
| 99 | `external-audit-ff8080816f3e98bd016f424db73c049c-a7-p0-root-17` | 7 | corrected | high | duty正确；actor应精确到军队军需主管部门或其授权机构。“其”指root-16的承运企业，必须继承，不能把义务主体本身作为条件。核对normalized第7条次句，quote准确，table={}。 |
| 100 | `external-audit-ff8080816f3e98bd016f424db73c049c-a7-p0-root-18` | 7 | corrected | medium | 原action_key截断为“承运企业工作人员”，conditions误抄上一句主体。本句前半是承运企业履约duty，后半是工作人员保密prohibition；本行收窄引文保留履约义务，建议另拆工作人员保密禁止。核对normalized第7条末句，收窄引文连续准确，table={}。 |

## 五、校验与限制

- 结果JSONL共100行，norm_id 100/100唯一且与输入顺序一致；每条均含norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected行的template与applicability成对且字段完整；所有非空继承目标均存在于inventory，且无自引用。
- 只写入本报告及[norm-c239.jsonl](<reviews/round2/norm-review/results/norm-c239.jsonl>)，未修改inventory、黄金集、源码或Lean文件。
- 本轮只复核分配的100个实例，不推断三部法规未分配条文或全库同类缺陷发生率。
