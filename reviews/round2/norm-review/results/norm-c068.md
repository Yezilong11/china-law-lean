# norm-c068 规范实例复核报告

- 输入：`reviews/round2/norm-review/slices-compact/norm-c068.jsonl`（100条，norm_id唯一）。
- 输出：`reviews/round2/norm-review/results/norm-c068.jsonl`（100行）。
- 核对材料：对应 normalized 条文、`data/semantic/inventory_v2.json`、`reviews/legal-experts/major-defects.md/json`、`reviews/legal-experts/skipped-fragments.md/json`。
- 官方链接取自 normalized 文档的 `source.detail_url`（国家法律法规数据库），未另行访问或猜测URL。

## 一、统计

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 97 |
| rejected | 1 |
| needs_legal_review | 0 |

| 置信度 | 数量 |
|---|---:|
| high | 93 |
| medium | 7 |
| low | 0 |

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review |
|---|---:|---:|---:|---:|
| civil-procedure-law-2023 | 2 | 80 | 1 | 0 |
| company-law-2013 | 0 | 17 | 0 | 0 |

## 二、总体结论

1. **引文和表格：** 100/100条引文与normalized对应条文逐字一致，且与inventory span一致；100/100条 `table={}` 正确，本切片无表格或附件碎片。
2. **确认无误：** 仅第295条第二款（请求书译本义务）和第303条（裁定复议许可）2条可原样确认。
3. **主要缺陷：** 主体错标（对象、法律、仲裁机构、公司股东等）、许可/禁止/义务模态误判、动作残片（“的除外”“也”“但”）、条件抄整句或丢失累积前提、程序阶段泛化、跨句继承缺失或错链。
4. **拒绝：** 第284条第二款主干被重复抽取为 prohibition（878）和 permission（879）；878与879同span，且“不禁止”是许可前提，拒绝878。
5. **本切片与历史major缺陷的关系：** major-defects针对劳动合同法和立法法，不直接覆盖本切片；skipped-fragments中公司法被误隔离的是第43/62/110/123条，也不在本切片。本切片仍呈现同类“条件/例外误作主规范、对象作主体、动作残片”机制，但未把历史报告结论冒称为本100条的直接证据。

## 三、需工程修复清单

| 优先级 | 问题 | 本切片实例 | 修复要求 |
|---|---|---|---|
| P0 | 同span重复/前提误作禁止 | 878、879 | 同一条件句不得同时生成prohibition与permission；先判定语义极性。 |
| P0 | 主体识别 | 283条五至十项；284条二/三项；286条；289条；294条；295条一款；297/298条；公司法第3—7条 | 区分裁判/执行主体与对象、权利人；不得把“法律”“机构”“公司”等泛词当主体。 |
| P0 | 模态与但书 | 283条九/十项；294条三款；296条二句 | “可以……但……除外”主规范为permission，但书进入exceptions；不得生成action=“的除外”。 |
| P1 | 动作残片 | 292条前句；297条两款；298条两款；283条九/十项；294条二款；296条二句 | 禁止以“也”“但”“的除外”等连接词/残片结尾；动作须带完整对象。 |
| P1 | 累积条件与继承 | 282条三至五项；283条各方式；284条各方式；291/300/301条各事由 | 子项继承主干；累积条件不得只剩“下列”；事由项须保留举证、审查等前提。 |
| P1 | 条件与结论分离 | 285—306条大量实例；公司法第3/6/7条 | conditions只放适用前提，不把动作、法律效果或整句结论放入条件。 |
| P1 | 阶段 | 286—290条；292—305条；公司法一般条款 | 区分service、investigation、review、decision、execution；承认执行不宜一律标decision。 |
| P2 | 复合规范拆分 | 283条八项；306条；公司法第3条首句 | 许可+视为送达、施行+废止、法人资格+财产权可在后续工程中拆分；本轮以完整复合模板修正，未新增norm_id。 |

## 四、需仲裁清单

本轮无必须交由法律仲裁的条文事实或版本冲突。以下为 schema/工程口径选择，相关实例置信度详见JSONL，不构成法律争议：

| 实例 | 议题 | 本轮采用口径 |
|---|---|---|
| 283条第八项 873 | 邮寄许可与三个月视为送达是否拆例 | 保留一条完整复合规范，consequence记视为送达；建议工程后续拆分。 |
| 283条末句 876 | 公告送达是duty还是procedure | 采用duty，因系前述方式不能用后的法定后续程序。 |
| 286条三句 885—887 | 上诉/答辩阶段枚举 | 采用review，不用第一审decision。 |
| 294条第一款 904—905 | 未点名义务主体如何表示 | 采用“请求和提供司法协助的机关”，不强行指定为某一法院。 |
| 306条 943 | 施行与废止是否拆例 | 本轮复合修正，consequence记废止；建议工程拆分。 |
| 公司法第3条首句 86 | 法人资格与财产权是否拆例 | 本轮复合修正；建议工程拆分。 |
| 公司法第6条 93/96 | 设立登记/批准义务主体 | 采用“设立公司的发起人”，系条旨和公司设立制度的解释。 |

## 五、逐条覆盖索引

下表列出100条输入顺序、判定和核心理由；完整修正字段见同名JSONL。

| # | norm_id | 判定 | 核心理由 |
|---:|---|---|---|
| 1 | `civil-procedure-law-2023-a282-p3-三-861` | corrected | 第282条主干要求“被告提出管辖异议，且同时有下列情形”，本项只是五项累积条件之一，不是独立诉讼行为；原conditions仅“下列”，且遗漏父规则858。 |
| 2 | `civil-procedure-law-2023-a282-p4-四-862` | corrected | 第282条第一项至第五项必须同时满足；本项为驳回起诉的累积条件，原“下列”不能表达适用前提，且未继承主干858。 |
| 3 | `civil-procedure-law-2023-a282-p5-五-863` | corrected | 第282条第五项与其余四项共同构成裁定驳回起诉的条件；原文不是“其他”一般行为，原conditions仅“下列”且缺父规则。 |
| 4 | `civil-procedure-law-2023-a282-p6-root-864` | corrected | 第282条后段以驳回起诉后外国法院拒绝管辖、未采取必要措施或未在合理期限审结为触发条件；原action仅“受理”，conditions把触发条件、再次起诉和主体混在一起。 |
| 5 | `civil-procedure-law-2023-a283-p0-root-865` | corrected | 第283条主干是人民法院对领域内无住所当事人可采用的送达方式；原action“采用下列方式”缺“送达”对象，conditions仅“下列”。 |
| 6 | `civil-procedure-law-2023-a283-p1-一-866` | corrected | 本项继承主干的许可，不是独立程序义务；原action带项号“一”，conditions误将整项动作当作条件，并遗漏领域内无住所这一共同前提。 |
| 7 | `civil-procedure-law-2023-a283-p2-二-867` | corrected | 第283条主干“可以采用下列方式”赋予许可，本项为外交途径送达；原conditions仅“下列”，未继承865。 |
| 8 | `civil-procedure-law-2023-a283-p3-三-868` | corrected | 原模态、主体和动作正确，但conditions只有国籍条件，遗漏主干的“领域内无住所”前提，且未继承865。 |
| 9 | `civil-procedure-law-2023-a283-p4-四-869` | corrected | 本项是主干许可下的送达方式；原procedure未体现“可以”，conditions误抄完整动作，遗漏共同前提和父规则。 |
| 10 | `civil-procedure-law-2023-a283-p5-五-870` | corrected | 送达主体是人民法院，受送达对象不是义务或权利主体；原right/机构及“接受送达的业务代办人送达”均错，且条件被截断。 |
| 11 | `civil-procedure-law-2023-a283-p6-六-871` | corrected | 第283条第六项规范人民法院向共同被告法人或其他组织送达；原actor“法人”错把送达对象当主体，长action实为条件堆叠。 |
| 12 | `civil-procedure-law-2023-a283-p7-七-872` | corrected | 本项主体应为人民法院；外国法人是受送达人，其法定代表人或主要负责人是送达对象。原actor和长action均误。 |
| 13 | `civil-procedure-law-2023-a283-p8-八-873` | corrected | 第283条第八项包含邮寄许可、累积认定条件和视为送达效果；原actor“法律”错误，conditions仅截取“所在国的法律”，time_scope缺起算点。 |
| 14 | `civil-procedure-law-2023-a283-p9-九-874` | corrected | “但是……除外”是本项许可的例外，不是独立的禁止规范；原prohibition/法律/的除外完全误判，priority不应为主规则标记exception。 |
| 15 | `civil-procedure-law-2023-a283-p10-十-875` | corrected | 第283条第十项为主干许可下的其他送达方式，但书限制其适用；原prohibition/法律/的除外误将例外当主规范。 |
| 16 | `civil-procedure-law-2023-a283-p11-root-876` | corrected | 前述方式不能用时，公告送达是法定后续程序并产生六十日视为送达效果；原actor“法律”错误，action混入条件和效果。 |
| 17 | `civil-procedure-law-2023-a284-p0-root-877` | corrected | 第284条第一款的许可、主体和方式基本正确；原conditions尾部多出主体“人民法院”，应拆成“当事人申请”和“证据在领域外”两个适用前提。 |
| 18 | `civil-procedure-law-2023-a284-p1-root-878` | rejected | 与879同article、同paragraph、同span（92-123）重复。“在所在国法律不禁止的情况下”是可以采用调查方式的肯定前提，不是独立禁止规范；应拒绝该误提取，不另留模板。 |
| 19 | `civil-procedure-law-2023-a284-p1-root-879` | corrected | 第284条第二款主干为许可；原conditions仅“下列”，遗漏“所在国法律不禁止”这一关键前提。 |
| 20 | `civil-procedure-law-2023-a284-p2-一-880` | corrected | 委托取证的主体是人民法院，中国国籍是适用对象条件而非主体；原actor“当事人”错误，且遗漏所在国法律不禁止和父规则879。 |
| 21 | `civil-procedure-law-2023-a284-p3-二-881` | corrected | 本项继承第二款许可，并经双方当事人同意；原other/当事人未表达许可模态和真实主体，conditions整项误抄。 |
| 22 | `civil-procedure-law-2023-a284-p4-三-882` | corrected | 本项是人民法院在所在国法律不禁止且双方同意时可采用的其他取证方式；原other/当事人错误。 |
| 23 | `civil-procedure-law-2023-a285-p0-root-883` | corrected | 第285条主体、义务和三十日期间正确，但原conditions尾部混入“人民法院”，time_scope缺“收到起诉状副本后”的起算事件。 |
| 24 | `civil-procedure-law-2023-a285-p0-root-884` | corrected | 本句是人民法院对答辩期限延期申请的程序决定；原action为整句引文，conditions亦混入动作，未表明延期针对883的答辩期限。 |
| 25 | `civil-procedure-law-2023-a286-p0-root-885` | corrected | 上诉权主体是领域内无住所的当事人，不是人民法院；上诉阶段应为review，而非第一审decision。 |
| 26 | `civil-procedure-law-2023-a286-p0-root-886` | corrected | 第286条第二句义务主体是被上诉人；原actor“人民法院”错误，且time_scope缺收到上诉状副本的起算点。 |
| 27 | `civil-procedure-law-2023-a286-p0-root-887` | corrected | 是否准许延期由人民法院决定，当事人仅为申请人；原actor误为当事人，action抄整句，conditions未拆分“不能在法定期间”和“申请延期”。 |
| 28 | `civil-procedure-law-2023-a287-p0-root-888` | corrected | 第287条是涉外民事案件审理期间不受限制的法律效果，不是一般性“其他”；原action含条号且conditions混入结论，time_scope漏记。 |
| 29 | `civil-procedure-law-2023-a288-p0-root-889` | corrected | 第288条第一款禁止当事人起诉的条件包括纠纷类型、仲裁条款/协议和提交仲裁；原conditions尾部混入“当事人”，stage general未体现诉讼阶段。 |
| 30 | `civil-procedure-law-2023-a288-p1-root-890` | corrected | 无仲裁条款或书面仲裁协议时当事人可起诉；原条件缺纠纷类型这一共同前提，stage应为诉讼review。 |
| 31 | `civil-procedure-law-2023-a289-p0-root-891` | corrected | 第289条义务主体是涉外仲裁机构，不是申请保全的当事人；原actor错，action未保留“人民法院裁定”的程序归属。 |
| 32 | `civil-procedure-law-2023-a290-p0-root-892` | corrected | 第290条第一款是裁决后禁止再行起诉；原stage general不能体现诉讼/仲裁审查阶段。 |
| 33 | `civil-procedure-law-2023-a290-p0-root-893` | corrected | 申请执行权主体是对方当事人，不是泛称当事人；原动作和阶段正确，但主体可进一步精确。 |
| 34 | `civil-procedure-law-2023-a291-p0-root-894` | corrected | 第291条主干是人民法院经合议庭审查核实后裁定不予执行；原other/机构误把仲裁机构当主体，且条件遗漏被申请人举证和合议庭审查。 |
| 35 | `civil-procedure-law-2023-a291-p1-一-895` | corrected | 本项是第291条不予执行的事由，不是当事人独立行为规范；应继承主干894并保留举证、合议庭审查前提，去掉项号。 |
| 36 | `civil-procedure-law-2023-a291-p2-二-896` | corrected | 本项为不予执行事由；原stage pre_decision错误，actor虽为当事人但未体现人民法院裁判主体，且遗漏父规则和举证/审查前提。 |
| 37 | `civil-procedure-law-2023-a291-p3-三-897` | corrected | 本项是仲裁裁决不予执行事由，阶段应为execution；原pre_decision和孤立条件均不能表达其法律作用。 |
| 38 | `civil-procedure-law-2023-a291-p4-四-898` | corrected | 本项为不予执行事由，裁判主体是人民法院；原actor“机构”错误，stage pre_decision错误，缺父规则。 |
| 39 | `civil-procedure-law-2023-a291-p5-root-899` | corrected | 第291条后段规定人民法院认定违背社会公共利益时裁定不予执行；原other未体现强制法律后果，conditions混入动作。 |
| 40 | `civil-procedure-law-2023-a292-p0-root-900` | corrected | 第292条前句赋予重新申请仲裁的许可；原action以“也”结尾，是连接词残片，不是完整动作。 |
| 41 | `civil-procedure-law-2023-a292-p0-root-901` | corrected | 第292条后句是并列的起诉许可，不是重复规范；原stage decision宜标为争议解决review。 |
| 42 | `civil-procedure-law-2023-a293-p0-root-902` | corrected | 第293条是中外法院相互请求司法协助的许可，主体为双方法院；原actor仅“人民法院”且stage investigation不能覆盖送达及其他诉讼行为。 |
| 43 | `civil-procedure-law-2023-a293-p1-root-903` | corrected | 第293条后段是人民法院不予执行的强制后果；原other未表达义务模态，conditions混入动作。 |
| 44 | `civil-procedure-law-2023-a294-p0-root-904` | corrected | 第294条主干约束请求和提供司法协助的机关；原文未点名机关，但“未标明”不如按条旨标明请求方/提供方，action应补“司法协助”对象。 |
| 45 | `civil-procedure-law-2023-a294-p0-root-905` | corrected | “没有条约关系”是适用外交途径的条件，承接904的条约途径义务；原other/未标明、整句条件均不妥，继承904正确。 |
| 46 | `civil-procedure-law-2023-a294-p1-root-906` | corrected | 第294条第二款主体是外国使领馆；原action以“但”结尾，且错误继承905。使领馆条款与条约/外交途径条款不是同一条继承链。 |
| 47 | `civil-procedure-law-2023-a294-p1-root-907` | corrected | 本句禁止的是外国使领馆送达和取证时违反中国法律；原actor“公民”错误，并应继承同句许可906而非905。 |
| 48 | `civil-procedure-law-2023-a294-p1-root-908` | corrected | 本句禁止外国使领馆采取强制措施；原actor“法律”错误，并应继承同句许可906。 |
| 49 | `civil-procedure-law-2023-a294-p2-root-909` | corrected | 第294条第三款主体为任何外国机关或者个人；“除前款规定的情况外”和“经主管机关准许”是两项例外，不应混成positive条件。 |
| 50 | `civil-procedure-law-2023-a295-p0-root-910` | corrected | 第295条第一款要求外国法院提出的请求书及附件附中文或条约规定文字译本；义务主体是请求方外国法院，不是收受协助的人民法院。 |
| 51 | `civil-procedure-law-2023-a295-p1-root-911` | confirmed_correct | 逐项核对normalized条文、inventory模板及适用字段：引文、模态、主体、动作、阶段、条件、期间、继承和table均相符；无需修正。 |
| 52 | `civil-procedure-law-2023-a296-p0-root-912` | corrected | 第296条第一句为程序规范；原action含条号“第二百九十六条”，conditions把整句结论当条件，应拆出主体适用前提。 |
| 53 | `civil-procedure-law-2023-a296-p0-root-913` | corrected | 第296条第二句允许按外国法院请求的特殊方式协助，但以不违反中国法律为限；原action混入“但请求采用的特殊方式”，条件截断。 |
| 54 | `civil-procedure-law-2023-a296-p0-root-914` | corrected | 本句是特殊方式的禁止边界，主体仍是人民法院；原action仅“违反中华人民共和国法律”缺动作对象，且未继承913。 |
| 55 | `civil-procedure-law-2023-a297-p0-root-915` | corrected | 第297条第一款前句是当事人直接向外国法院申请的许可；原actor“人民法院”错误，action以“也”结尾，stage decision错置。 |
| 56 | `civil-procedure-law-2023-a297-p0-root-916` | corrected | 第297条第一款后句是人民法院请求外国法院承认和执行；原stage decision应为execution，条件应去掉混入的主体。 |
| 57 | `civil-procedure-law-2023-a297-p1-root-917` | corrected | 第297条第二款原条件基本完整但尾部混入“当事人”；应把裁决领域、效力、执行请求和对象在领域外拆成独立前提。 |
| 58 | `civil-procedure-law-2023-a298-p0-root-918` | corrected | 第298条前句是当事人向中国中级法院申请的许可；原actor“人民法院”错误，action以“也”结尾，stage decision应为execution。 |
| 59 | `civil-procedure-law-2023-a298-p0-root-919` | corrected | 第298条后句请求主体是外国法院；原actor“人民法院”错误，stage decision应为execution。 |
| 60 | `civil-procedure-law-2023-a299-p0-root-920` | corrected | 第299条前句包含审查依据和承认条件；原action含条号且把整句前提抄成动作，conditions亦混入“裁定承认”结论。 |
| 61 | `civil-procedure-law-2023-a299-p0-root-921` | corrected | “需要执行”以先行承认裁定为前提；原procedure未体现强制后续义务，conditions混入动作，且漏继承920。 |
| 62 | `civil-procedure-law-2023-a300-p0-root-922` | corrected | 第300条主干是人民法院在五项事由成立时裁定不予承认和执行；原other/法律错误，action含条号并抄完整句。 |
| 63 | `civil-procedure-law-2023-a300-p1-一-923` | corrected | 第300条第一项是不予承认和执行的事由；原actor“法律”错误，未继承主干922。 |
| 64 | `civil-procedure-law-2023-a300-p2-二-924` | corrected | 本项是承认审查中的程序保障事由，不是pre_decision独立义务；原actor“当事人”不表达裁判主体，且缺父规则。 |
| 65 | `civil-procedure-law-2023-a300-p3-三-925` | corrected | 本项为第300条不予承认和执行事由；原conditions仅“有下列情形之一”丢失欺诈事由，actor“当事人”错误。 |
| 66 | `civil-procedure-law-2023-a300-p4-四-926` | corrected | 本项是平行/重复判决承认事由；原actor虽为人民法院，但未继承主干，且条件不能脱离第300条审查背景。 |
| 67 | `civil-procedure-law-2023-a300-p5-五-927` | corrected | 本项是拒绝承认和执行的法律基本原则/公共利益事由；原actor“法律”错误，缺父规则。 |
| 68 | `civil-procedure-law-2023-a301-p0-root-928` | corrected | 第301条主干义务正确，但stage general未体现承认审查中的管辖权判断，应为decision。 |
| 69 | `civil-procedure-law-2023-a301-p1-一-929` | corrected | 第301条第一项是管辖权认定事由；原procedure/法律错误，conditions仅“有下列情形之一”丢失本项内容。 |
| 70 | `civil-procedure-law-2023-a301-p2-二-930` | corrected | 第301条第二项为专属管辖事由；原actor“法律”错误，stage general错误，未继承928。 |
| 71 | `civil-procedure-law-2023-a301-p3-三-931` | corrected | 第301条第三项为排他性选择法院管辖协议事由；裁判主体是人民法院，原actor“当事人”和stage general均误。 |
| 72 | `civil-procedure-law-2023-a302-p0-root-932` | corrected | 第302条首句原模态、主体和动作正确；conditions尾部混入“人民法院”，应拆成申请承认执行和同一纠纷两个前提。 |
| 73 | `civil-procedure-law-2023-a302-p1-root-933` | corrected | 不符合承认条件时，人民法院应拒绝承认执行并恢复已中止诉讼；原other/法律错误，conditions抄整句，漏继承932。 |
| 74 | `civil-procedure-law-2023-a302-p1-root-934` | corrected | 符合承认条件时应裁定承认；原other未表达法律后果模态，conditions抄整句，漏继承932。 |
| 75 | `civil-procedure-law-2023-a302-p1-root-935` | corrected | 执行令以承认裁定和“需要执行”为前提；原procedure/整句条件不能表达该依赖，应继承932和934。 |
| 76 | `civil-procedure-law-2023-a302-p1-root-936` | corrected | 末句处理已中止诉讼，承接承认其效力的分支；原other未体现强制后果，条件抄动作，漏继承932/934。 |
| 77 | `civil-procedure-law-2023-a303-p0-root-937` | confirmed_correct | 逐项核对normalized条文、inventory模板及适用字段：引文、模态、主体、动作、阶段、条件、期间、继承和table均相符；无需修正。 |
| 78 | `civil-procedure-law-2023-a304-p0-root-938` | corrected | 第304条首句原主体、模态和阶段正确；action仅“申请”缺承认和执行对象，conditions尾部混入“当事人”。 |
| 79 | `civil-procedure-law-2023-a304-p0-root-939` | corrected | 本句是第304条的替代管辖地许可，应继承938的域外裁决背景；原action缺承认和执行对象，conditions尾部混入主体。 |
| 80 | `civil-procedure-law-2023-a304-p0-root-940` | corrected | 末句是人民法院办理义务；原conditions错误继承自前句当事人申请管辖地，应改为域外仲裁裁决承认执行案件，并关联938/939。 |
| 81 | `civil-procedure-law-2023-a305-p0-root-941` | corrected | 第305条第一句是人民法院对涉外民事诉讼适用外国国家豁免法；原actor“国家”错误，stage general应为review。 |
| 82 | `civil-procedure-law-2023-a305-p0-root-942` | corrected | “有关法律没有规定”是补充适用本法的条件；原actor“法律”错误，conditions抄整句，漏继承941。 |
| 83 | `civil-procedure-law-2023-a306-p0-root-943` | corrected | 第306条同时规定施行日期和试行法废止；原action含条号并混合两个法律效果，time_scope为空，stage review错误。建议工程上拆为施行与废止两例。 |
| 84 | `company-law-2013-a1-p0-root-1` | corrected | 第1条是立法目的，不是公司行为规范；原actor“公司”错误，action抄整条，conditions又混入“制定本法”。 |
| 85 | `company-law-2013-a2-p0-root-2` | corrected | 第2条模态definition正确；原action含条号，conditions把定义内容误作适用条件，定义规范无需附加条件。 |
| 86 | `company-law-2013-a3-p0-root-3` | corrected | 第3条首句确认公司法人地位、独立财产和财产权；原conditions抄整句，action含条号。可保留复合法律地位规则，工程上宜再拆法人资格与财产权。 |
| 87 | `company-law-2013-a3-p0-root-4` | corrected | 第3条第二句为公司财产责任；原conditions混入前句法人地位并把本句结论作为条件，应清空条件。 |
| 88 | `company-law-2013-a3-p1-root-5` | corrected | 第3条第三款前句责任主体是有限责任公司股东；原actor“公司”错误，conditions抄责任结论。 |
| 89 | `company-law-2013-a3-p1-root-6` | corrected | 第3条第三款后句主体是股份有限公司股东；原actor“公司”错误，conditions错误继承前句有限责任公司股东责任。 |
| 90 | `company-law-2013-a4-p0-root-7` | corrected | 第4条“享有……权利”是right，不是other；原actor“公司”应为公司股东，conditions抄权利内容。 |
| 91 | `company-law-2013-a5-p0-root-8` | corrected | 第5条第一款“必须”构成义务，不是liability；consequence应为空，原条件“公司从事经营活动”正确。 |
| 92 | `company-law-2013-a5-p1-root-9` | corrected | 第5条第二款是公司合法权益的保护规则；原conditions抄整句结论，不是适用条件。 |
| 93 | `company-law-2013-a6-p0-root-10` | corrected | 第6条首句申请设立登记义务由设立行为实施者承担，宜标为设立公司的发起人；原actor“公司”过泛，conditions漏“设立公司”。 |
| 94 | `company-law-2013-a6-p0-root-11` | corrected | 第6条第二句登记主体是公司登记机关；原actor“公司”错误，conditions抄完整动作。 |
| 95 | `company-law-2013-a6-p0-root-12` | corrected | 第6条第三句禁止登记的主体是公司登记机关；原actor“公司”错误。 |
| 96 | `company-law-2013-a6-p1-root-13` | corrected | 第6条第二款义务主体是设立公司的发起人；原actor“法律、行政法规”错误，conditions错误沿用前句“不符合设立条件”。 |
| 97 | `company-law-2013-a6-p2-root-14` | corrected | 第6条第三款前句公众享有查询申请许可；原actor“法律、行政法规”错误，action混入后句主体，conditions沿用错误设立条件。 |
| 98 | `company-law-2013-a6-p2-root-15` | corrected | 第6条第三款后句义务主体是公司登记机关；原actor“公司”错误，conditions沿用错误设立条件，应继承同句公众申请14。 |
| 99 | `company-law-2013-a7-p0-root-16` | corrected | 第7条首句发照主体是公司登记机关；原actor“公司”错误，action含条号并混入条件。 |
| 100 | `company-law-2013-a7-p0-root-17` | corrected | 第7条第二句以营业执照签发日确定公司成立日；原conditions是前句发照动作，宜改为“营业执照已经签发”并继承发照规则16。 |

## 六、校验

- JSONL行数：100；norm_id集合与输入完全一致且无重复。
- 每条均含规定字段；confirmed_correct与rejected的corrected_template/corrected_applicability为null。
- corrected记录给出完整template和applicability；需变更继承时另给corrected_inherited_from。
- corrected_quote均为null：100条原quote无需修正。
- 仅写本报告与同名JSONL，未修改inventory、黄金集、源码或其他复核文件。
