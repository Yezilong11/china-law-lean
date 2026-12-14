# 民事诉讼法规范实例复核：norm-c060

## 范围与依据

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c060.jsonl`，共100条，覆盖《中华人民共和国民事诉讼法》（2023）第35—61条相关实例，尾号61—160。
- 原文依据：`data/normalized/civil-procedure-law-2023.json`；100/100输入引文均为对应条文的逐字连续子串。
- 语义基线：逐条对照 `data/semantic/inventory_v2.json` 的模板、适用性、span、继承和table字段；100条输入与inventory对应字段完全一致，无缺失。本片100条均为 `region=main`、`table={}`。
- 同时读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两份报告的直接对象为劳动合同法、立法法第111条及其他15份文档的隔离碎片，对本片无直接覆盖；本复核沿用其“主体—动作—触发—例外—阶段”粒度、反对对象冒充主体、反对介词/连接词残片、反对自引用和同span虚假模态的原则。
- 官方法源：[中华人民共和国民事诉讼法（2023）国家法律法规数据库](https://flk.npc.gov.cn/detail?id=ff8081818a21dc13018b425303b7086d)。URL取自normalized文档的官方来源元数据，未猜造。
- 未修改 inventory、黄金集、源码或 normalized 原文。

## 结论汇总

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 11 |
| corrected | 79 |
| rejected | 10 |
| needs_legal_review | 0 |
| 合计 | 100 |

| confidence | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

修正字段分布（仅统计79个corrected实例，同一实例可涉及多字段）：

| 字段 | 修正数 | 说明 |
|---|---:|---|
| modality | 29 | other泛化、权限/义务/效果/责任混用 |
| actor_role | 53 | 对象、法律、人员等冒充主体，复合主体缺失 |
| action_key | 58 | 条号/项号残留、连接词尾缀、动作截断或整句重复 |
| stage | 25 | execution误用于管辖和诉讼权利，review/decision/service/general混用 |
| conditions | 68 | 整句重复、主体混入条件、触发要件缺失或错误继承 |
| exceptions | 2 | 但书例外仅存“除外”或未完整结构化 |
| time_scope | 8 | 提出期间、复议时点、诉讼时效及六个月起算口径 |
| inherited_from | 27 | 自引用、错误前款指向、遗漏同句/同条语境 |
| quote | 4 | 扩展主干引文以承载完整清单 |
| priority | 4 | 但书和替代期间的例外边界 |
| consequence | 13 | 法律效果、责任后果未与动作分离 |

## 主要发现

1. **主体错位严重**：第35、36、40、41、46、47、48、49、51、58、59条多处把义务主体标为“人民法院”“法律”“人员”“当事人”或“未标明”。已分别归位为当事人、原告、受移送法院、人民陪审员、中级人民法院、被申请回避人员、审判委员会、院长、法律规定的机关和有关组织、第三人等。
2. **动作残片与整句重复并存**：第61条动作以“但”结尾，第75/80/157条动作含条号，第95/126/153条出现粘连或残片，第64/69/70/71/75/80/125/126/136—138/157/158条重复整句。已统一去除条号、项号和连接词尾缀。
3. **阶段不能按关键词机械归类**：协议管辖、审判组织、规则授权和贯穿诉讼全过程的义务归general；起诉、参加诉讼、异议、回避审查归review；裁定、判决、复议决定归decision；公告通知归service；回避决定前暂停工作保留pre_decision。原execution误用于第35、52、58条等非执行规范。
4. **条件与继承错误具有传播性**：第123条错误沿用122的“不停止工作”，第131条错误沿用130的查阅复制规则，第149条把“前款”错指为148，第134/135条inherited_from含自身。均已清除或重指。
5. **列表项不应独立成例**：第42条六类禁止独任案件并入86；第47条三类回避事由同时并入106自行回避义务和107申请回避权；第61条三类代理人资格并入160，并与norm-c061协调拒绝161—163独立成例。
6. **同句复合规则需要拆分**：第37条65/66已按移送—接收拆分；第55条136暂合并必要共同诉讼认定与普通共同诉讼合并许可；第56/57条140/144保留被代表当事人同意义务并把一般效力写入consequence；第59条151暂合并第三人申请参加与法院通知参加。136、151为medium置信度，工程上应拆行。
7. **期间与例外必须完整**：第48条115恢复法庭辩论终结前的替代期间，116恢复“案件需要采取紧急措施”例外；第50条121明确接到决定时申请复议，122明确复议期间不停止工作；第59条153明确自知道或应当知道权益受损之日起六个月。

## 拆分、合并与拒绝边界

| 实例 | 处理 | 目标/说明 |
|---|---|---|
| 65—66 | 同句拆分 | 65保留受理法院移送义务；66保留受移送法院受理义务并继承65。 |
| 87—92 | 拒绝独立实例 | 六项均为第42条禁止独任审理的案件类别；并入86，86引文扩展至第（六）项。 |
| 108—110 | 拒绝独立实例 | 三项均为第47条回避事由；同时并入106、107条件，两主干引文扩展至第（三）项。 |
| 134—135 | 清除错误继承 | 删除自引用及无关133；承认/反驳请求与反诉权各自独立。 |
| 136 | 部分拆分 | 必要共同诉讼认定与普通共同诉讼合并许可应拆为两条；本行暂以procedure合并。 |
| 140、144 | 部分拆分 | 一般诉讼行为效力与特别行为同意义务应拆；本行保留义务，效力写入consequence。 |
| 151 | 部分拆分 | 第三人申请参加诉讼与法院通知参加诉讼应拆；本行暂以复合procedure表达。 |
| 154 | 拒绝重复实例 | 与153同文同span，“可以起诉”被误判为duty；合并至153。 |
| 160 ← 161—163 | 跨切片合并 | 160已扩展引文并纳入三类资格条件；norm-c061的161—163应拒绝独立成例。 |

## 需工程修复清单

| 优先级 | 问题 | 涉及实例 | 修复建议 |
|---|---|---|---|
| P0 | 列表项被误作独立规范 | 87—92、108—110、160（跨切片161—163） | 以主干承载完整清单；条件保留各项source scope，禁止把裸项名当action。 |
| P0 | 跨切片主干未同步 | 160与norm-c061的161—163 | 整合时确认160的完整引文和资格条件，拒绝161—163独立实例。 |
| P0 | 自引用与虚假模态重复 | 134、135、154 | 禁止inherited_from包含自身；同span同动作的权限不得再生成duty。 |
| P1 | 主体词典与句法主语缺失 | 62—64、67—72、79、82—83、97—101、102—107、112—113、116—119、124—126、130、133—135、145—152、157—160 | 增加当事人、原告、受移送法院、院长/庭长、合议庭、被申请回避人员、审判委员会、第三人、法定代理人等角色；区分责任承担者与追究机关。 |
| P1 | 动作残片与整句重复 | 61、64、69—71、75—77、80—81、95、106、126、136—138、153、157—158 | 去除条号/项号/连接词尾缀；动作只保留行为核心，条件另存。 |
| P1 | 条件错继承和漏触发 | 95—96、112—115、121—123、131、136、140、144、148—149、152—156 | “前款”按条款层级解析；错误跨句继承应清除；复合触发条件逐项保留。 |
| P1 | 阶段误分类 | 61—64、72、76、79—86、94、99—101、114—115、117—119、124—138、145—158 | 建立general/review/decision/service/pre_decision/execution的句法—场景映射，不能仅凭“审理/决定/通知”关键词定位。 |
| P2 | 开放时间与例外表达 | 79、115—116、121—122、146、153 | 保留起算点、终点和但书全文；开放期间不虚填具体期限。 |

## 需法律仲裁清单

- `needs_legal_review=0`。本片无需要补充官方释义或法律仲裁才能确定的实体法争议。
- medium置信度共4条：104、112的actor_role按“责任承担者”建模，条文未明示具体追究机关；136、151因单实例schema无法自然表达同句两个规范分支。法律结论本身明确，需工程/建模口径确认。
- 若系统不支持复合actor或复合procedure，应将136、151拆行；140、144宜另拆“一般效力”规则。

## 逐条复核

| norm_id | 判定 | 纠正后模态/主体/动作/阶段 | 置信度 | 证据与理由 |
|---|---|---|---:|---|
| civil-procedure-law-2023-a35-p0-root-61 | corrected | permission / 当事人 / 书面协议选择被告住所地、合同履行地、合同签订地、原告住所地、标的物所在地等与争议有实际联系的地点的人民法院管辖 / general | high | 第35条：协议管辖主体是当事人，不是执行阶段；原action以“但”结尾，把后半句禁止规范残留在许可动作中。阶段改为general，条件只保留纠纷类型。 |
| civil-procedure-law-2023-a35-p0-root-62 | corrected | prohibition / 当事人 / 协议选择管辖法院时违反本法对级别管辖和专属管辖的规定 / general | high | 第35条但书约束的是当事人协议选择管辖，不是人民法院“违反”规定；原actor=人民法院错误。该禁止是第61条许可的边界，故priority=exception。 |
| civil-procedure-law-2023-a36-p0-root-63 | corrected | permission / 原告 / 向其中一个有管辖权的人民法院起诉 / review | high | 第36条第一句主体是原告，原actor=人民法院错误；条件不应再混入主体。 |
| civil-procedure-law-2023-a36-p0-root-64 | corrected | procedure / 最先立案的人民法院 / 管辖原告向两个以上有管辖权的人民法院提起的诉讼 / general | high | 第36条第二句是管辖分配规则，不是调查阶段；actor应为最先立案的人民法院，动作不应重复整句。 |
| civil-procedure-law-2023-a37-p0-root-65 | corrected | duty / 人民法院 / 将受理的案件移送有管辖权的人民法院 / general | high | 第37条第一句含两个不同义务主体。本实例保留受理法院的移送义务，移除混入的“受移送的人民法院”；受理义务由66单独承载。 |
| civil-procedure-law-2023-a37-p0-root-66 | corrected | duty / 受移送的人民法院 / 受理受移送的案件 / general | high | 第37条第一句后半段主体是受移送的人民法院，不是泛称人民法院；本实例与65按移送—受理顺序拆分，并继承65。 |
| civil-procedure-law-2023-a37-p0-root-67 | corrected | duty / 受移送的人民法院 / 报请上级人民法院指定管辖 / general | high | 第37条第二句主体明确为受移送的人民法院；原actor=人民法院过宽，动作和条件可保留。 |
| civil-procedure-law-2023-a37-p0-root-68 | corrected | prohibition / 受移送的人民法院 / 再自行移送受移送的案件 / general | high | 第37条第二句禁止再移送的主体是受移送的人民法院；原actor=人民法院过宽，条件与67相同。 |
| civil-procedure-law-2023-a38-p0-root-69 | corrected | procedure / 上级人民法院 / 指定有管辖权的人民法院管辖 / general | high | 第38条第一款是特殊原因下的指定管辖规则；actor应是上级人民法院，原other和整句动作/条件需重构。 |
| civil-procedure-law-2023-a38-p1-root-70 | corrected | procedure / 争议双方人民法院 / 协商解决管辖权争议 / general | high | 第38条第二款第一句主体是争议双方人民法院；动作应保留“协商解决管辖权争议”，不能重复整句。 |
| civil-procedure-law-2023-a38-p1-root-71 | corrected | procedure / 争议双方人民法院 / 报请共同上级人民法院指定管辖 / general | high | 第38条第二款第二句以协商不成作为触发条件，报请主体是争议双方人民法院；应继承70的协商语境。 |
| civil-procedure-law-2023-a39-p0-root-72 | corrected | right / 上级人民法院 / 审理下级人民法院管辖的第一审民事案件 / general | high | 第39条第一句“有权”主体是上级人民法院，原actor=人民法院过宽；动作、阶段正确。 |
| civil-procedure-law-2023-a39-p0-root-73 | confirmed_correct | 维持原实例 | high | 第39条第一句后半段：确有必要将本院第一审民事案件交下级审理时，报请上级法院批准；duty/人民法院、动作、general阶段及条件均与原文一致。 |
| civil-procedure-law-2023-a39-p1-root-74 | confirmed_correct | 维持原实例 | high | 第39条第二款：下级法院认为需要由上级法院审理时可以报请；permission/人民法院、动作、general阶段及条件均与原文一致。 |
| civil-procedure-law-2023-a40-p0-root-75 | corrected | procedure / 人民法院 / 由审判员、人民陪审员共同组成合议庭或者由审判员组成合议庭 / general | high | 第40条第一款第一句是第一审合议庭组成规则；原动作含条号，条件重复整句，改为程序规则。 |
| civil-procedure-law-2023-a40-p0-root-76 | corrected | procedure / 人民法院 / 组成成员人数为单数的合议庭 / general | high | 第40条第一款第二句“必须是单数”是合议庭组成的强制程序规则，不是other；条件不应只重复名词，继承75的合议庭语境。 |
| civil-procedure-law-2023-a40-p1-root-77 | corrected | procedure / 人民法院 / 由审判员一人独任审理 / general | high | 第40条第二款第一句是简易程序独任审理规则；原动作、条件重复整句，净化为程序规则。 |
| civil-procedure-law-2023-a40-p1-root-78 | confirmed_correct | 维持原实例 | high | 第40条第二款第二句：基层法院审理事实清楚、权利义务关系明确的第一审案件，可以由审判员一人适用普通程序独任审理；permission/人民法院及条件、阶段均正确。 |
| civil-procedure-law-2023-a40-p2-root-79 | corrected | procedure / 人民陪审员 / 与审判员享有同等的权利义务 / general | high | 第40条第三款主体是人民陪审员，不是“法律”；原exceptions只存“除外”，必须恢复“法律另有规定”的完整例外。 |
| civil-procedure-law-2023-a41-p0-root-80 | corrected | procedure / 人民法院 / 由审判员组成合议庭审理第二审民事案件 / general | high | 第41条第一款第一句是第二审合议庭组成规则；原动作含条号，条件重复整句。 |
| civil-procedure-law-2023-a41-p0-root-81 | corrected | procedure / 人民法院 / 组成成员人数为单数的合议庭 / general | high | 第41条第一款第二句是第二审合议庭人数要求；原other不准确，条件应承接80而非只写名词。 |
| civil-procedure-law-2023-a41-p1-root-82 | corrected | permission / 中级人民法院 / 由审判员一人独任审理 / review | high | 第41条第二款许可主体是中级人民法院，当事人同意只是条件；原actor=当事人、stage=decision错误。 |
| civil-procedure-law-2023-a41-p2-root-83 | corrected | duty / 原审人民法院 / 按照第一审程序另行组成合议庭 / review | high | 第41条第三款义务主体是原审人民法院；组成合议庭属于审判组织阶段，stage应为review而非decision。 |
| civil-procedure-law-2023-a41-p3-root-84 | corrected | procedure / 审理再审案件的人民法院 / 按照第一审程序另行组成合议庭 / review | high | 第41条第四款第一分句是再审合议庭组成规则；原动作重复整句，主体和条件需净化。 |
| civil-procedure-law-2023-a41-p3-root-85 | corrected | procedure / 审理再审案件的人民法院 / 按照第二审程序另行组成合议庭 / review | high | 第41条第四款第二分句与84是再审程序的两个分支；动作应去除整句重复，并继承84的再审语境。 |
| civil-procedure-law-2023-a42-p0-root-86 | corrected | prohibition / 人民法院 / 由审判员一人独任审理 / general | high | 第42条主干是禁止独任审理，六项只是触发案件类别。本实例合并87—92并把引文扩展至第（六）项；原条件“下列”不能独立表达适用边界。 |
| civil-procedure-law-2023-a42-p1-一-87 | rejected | 拒绝独立实例；合并目标见证据 | high | 第42条第（一）项只是禁止独任审理的案件类别，没有独立行为规范；并入86的条件并扩展86引文。合并目标：civil-procedure-law-2023-a42-p0-root-86。 |
| civil-procedure-law-2023-a42-p2-二-88 | rejected | 拒绝独立实例；合并目标见证据 | high | 第42条第（二）项只是禁止独任审理的案件类别，没有独立行为规范；并入86的条件并扩展86引文。合并目标：civil-procedure-law-2023-a42-p0-root-86。 |
| civil-procedure-law-2023-a42-p3-三-89 | rejected | 拒绝独立实例；合并目标见证据 | high | 第42条第（三）项只是禁止独任审理的案件类别，没有独立行为规范；并入86的条件并扩展86引文。合并目标：civil-procedure-law-2023-a42-p0-root-86。 |
| civil-procedure-law-2023-a42-p4-四-90 | rejected | 拒绝独立实例；合并目标见证据 | high | 第42条第（四）项只是禁止独任审理的案件类别，没有独立行为规范；并入86的条件并扩展86引文。合并目标：civil-procedure-law-2023-a42-p0-root-86。 |
| civil-procedure-law-2023-a42-p5-五-91 | rejected | 拒绝独立实例；合并目标见证据 | high | 第42条第（五）项虽引用其他法律的合议庭要求，仍是本条禁止独任审理的案件类别，不是独立义务；并入86条件。合并目标：civil-procedure-law-2023-a42-p0-root-86。 |
| civil-procedure-law-2023-a42-p6-六-92 | rejected | 拒绝独立实例；合并目标见证据 | high | 第42条第（六）项是禁止独任审理的兜底案件类别，不是独立行为规范；并入86条件并扩展86引文。合并目标：civil-procedure-law-2023-a42-p0-root-86。 |
| civil-procedure-law-2023-a43-p0-root-93 | confirmed_correct | 维持原实例 | high | 第43条第一款：法院在审理中发现不宜独任审理时应裁定转由合议庭；duty/人民法院、动作、decision阶段及条件均正确。 |
| civil-procedure-law-2023-a43-p1-root-94 | corrected | permission / 当事人 / 向人民法院提出独任审理异议 / review | high | 第43条第二款异议权属于当事人；提出异议属于review，原stage=decision不准确，动作补足“独任审理”语境。 |
| civil-procedure-law-2023-a43-p1-root-95 | corrected | duty / 人民法院 / 审查当事人提出的独任审理异议；异议成立时裁定转由合议庭审理 / decision | high | 第43条第二款同句包含审查义务和异议成立后的裁定义务；原动作粘连且遗漏“异议成立”条件，应继承94。 |
| civil-procedure-law-2023-a43-p1-root-96 | corrected | duty / 人民法院 / 裁定驳回独任审理异议 / decision | high | 第43条第二款异议不成立时裁定驳回是法院义务，不是other；条件不应重复整句，继承94的异议权语境。 |
| civil-procedure-law-2023-a44-p0-root-97 | corrected | procedure / 院长或者庭长 / 指定审判员一人担任合议庭的审判长 / general | high | 第44条第一句指定主体是院长或者庭长，原actor=未标明；动作应去除条号并明确指定对象。 |
| civil-procedure-law-2023-a44-p0-root-98 | corrected | procedure / 院长或者庭长 / 担任合议庭的审判长 / general | high | 第44条第二句是院长、庭长参加审判时的特别组成规则；主体不是未标明，继承97的审判长配置语境。 |
| civil-procedure-law-2023-a45-p0-root-99 | corrected | procedure / 合议庭 / 评议案件时实行少数服从多数 / review | high | 第45条第一句评议主体是合议庭，不是未标明；评议属于review，动作不应重复条号。 |
| civil-procedure-law-2023-a45-p0-root-100 | corrected | duty / 合议庭 / 制作评议笔录并由合议庭成员签名 / review | high | 第45条第二句记录和签名主体是合议庭；原actor=未标明，动作应完整保留签名要求并继承99。 |
| civil-procedure-law-2023-a45-p0-root-101 | corrected | duty / 合议庭 / 将评议中的不同意见如实记入笔录 / review | high | 第45条第三句记录不同意见的主体是合议庭，不是未标明；条件应表达“存在不同意见”，继承100的笔录义务。 |
| civil-procedure-law-2023-a46-p0-root-102 | corrected | duty / 审判人员 / 依法秉公办案 / general | high | 第46条第一款主体明确为审判人员；原actor=人员不完整，其他字段正确。 |
| civil-procedure-law-2023-a46-p1-root-103 | corrected | prohibition / 审判人员 / 接受当事人及其诉讼代理人请客送礼 / review | high | 第46条第二款主体是审判人员；原actor=人员不完整，动作和禁止模态正确。 |
| civil-procedure-law-2023-a46-p2-root-104 | corrected | liability / 审判人员 / 承担法律责任 / review | medium | 第46条第三款前段是审判人员法律责任规则；原actor=人员且“追究”动作混淆追究主体与责任承担者。本模板按责任承担者建模，条文未明示具体追究机关。 |
| civil-procedure-law-2023-a46-p2-root-105 | corrected | liability / 审判人员 / 被依法追究刑事责任 / review | high | 第46条第三款后段以“构成犯罪”为追加触发条件，责任主体仍是审判人员；原条件混入动作和后果，且未继承104的行为语境。 |
| civil-procedure-law-2023-a47-p0-root-106 | corrected | duty / 审判人员 / 自行回避 / review | high | 第47条第一款前段是审判人员自行回避义务，原动作混入“当事人”。本实例合并108—110三类事由并扩展引文；stage改为review。 |
| civil-procedure-law-2023-a47-p0-root-107 | corrected | right / 当事人 / 用口头或者书面方式申请审判人员回避 / review | high | 第47条第一款后段是当事人申请回避权；原条件“有下列情形之一”未承载108—110事由，动作应明确回避对象为审判人员，并扩展引文。 |
| civil-procedure-law-2023-a47-p1-一-108 | rejected | 拒绝独立实例；合并目标见证据 | high | 第47条第（一）项只是自行回避义务和申请回避权的共同事由，没有独立行为；并入106、107条件并扩展其引文。合并目标：civil-procedure-law-2023-a47-p0-root-106；civil-procedure-law-2023-a47-p0-root-107。 |
| civil-procedure-law-2023-a47-p2-二-109 | rejected | 拒绝独立实例；合并目标见证据 | high | 第47条第（二）项只是自行回避义务和申请回避权的共同事由，没有独立行为；并入106、107条件并扩展其引文。合并目标：civil-procedure-law-2023-a47-p0-root-106；civil-procedure-law-2023-a47-p0-root-107。 |
| civil-procedure-law-2023-a47-p3-三-110 | rejected | 拒绝独立实例；合并目标见证据 | high | 第47条第（三）项只是自行回避义务和申请回避权的共同事由，没有独立行为；并入106、107条件并扩展其引文。合并目标：civil-procedure-law-2023-a47-p0-root-106；civil-procedure-law-2023-a47-p0-root-107。 |
| civil-procedure-law-2023-a47-p4-root-111 | confirmed_correct | 维持原实例 | high | 第47条第四款：审判人员接受请客送礼或违反规定会见当事人、诉讼代理人时，当事人有权要求回避；right/当事人、动作、review阶段及条件均正确。 |
| civil-procedure-law-2023-a47-p5-root-112 | corrected | liability / 审判人员 / 承担法律责任 / review | medium | 第47条第五款责任主体是审判人员，不是泛称人员；“前款”必须解析为111的行为。按责任承担者建模，条文未明示具体追究机关。 |
| civil-procedure-law-2023-a47-p6-root-113 | corrected | procedure / 法官助理、书记员、司法技术人员、翻译人员、鉴定人、勘验人 / 适用第47条前三款关于回避事由、自行回避、申请回避及法律责任的规定 / review | high | 第47条第六款是回避规范的适用扩展，不是泛称“人员”的行为；应明确七类适用主体，并继承106、107、111、112（108—110已并入106、107）。 |
| civil-procedure-law-2023-a48-p0-root-114 | corrected | duty / 当事人 / 说明理由并在案件开始审理时提出回避申请 / review | high | 第48条第一款前段是申请人的说明理由和提出期间义务；原stage=general且time_scope遗漏“案件开始审理时”。 |
| civil-procedure-law-2023-a48-p0-root-115 | corrected | permission / 当事人 / 在法庭辩论终结前提出回避申请 / review | high | 第48条第一款后段是知悉事由较晚时的替代期间；原条件残留“也”，time_scope未单列，应作为114的例外边界。 |
| civil-procedure-law-2023-a48-p1-root-116 | corrected | duty / 被申请回避的人员 / 暂停参与本案的工作 / pre_decision | high | 第48条第二款义务主体是被申请回避的人员，不是人民法院；动作不应混入但书，例外必须完整保留“案件需要采取紧急措施”。 |
| civil-procedure-law-2023-a49-p0-root-117 | corrected | procedure / 审判委员会 / 决定院长的回避 / decision | high | 第49条第一句决定主体是审判委员会，不是未标明；回避决定属于decision阶段。 |
| civil-procedure-law-2023-a49-p0-root-118 | corrected | procedure / 院长 / 决定审判人员的回避 / decision | high | 第49条第二句决定主体是院长，不是“人员”；阶段应为decision。 |
| civil-procedure-law-2023-a49-p0-root-119 | corrected | procedure / 审判长或者独任审判员 / 决定其他人员的回避 / decision | high | 第49条第三句决定主体是审判长或者独任审判员，不是“人员”；阶段应为decision。 |
| civil-procedure-law-2023-a50-p0-root-120 | confirmed_correct | 维持原实例 | high | 第50条第一句：法院应在申请提出三日内以口头或书面形式作出回避决定；duty/人民法院、动作、decision阶段、条件及“三日”期间均正确。 |
| civil-procedure-law-2023-a50-p0-root-121 | corrected | permission / 申请人 / 在接到决定时申请复议一次 / review | high | 第50条第二句复议权主体是申请人，不是人民法院；time_scope应明确“接到决定时”，并继承120的回避决定。 |
| civil-procedure-law-2023-a50-p0-root-122 | corrected | effect / 被申请回避的人员 / 在复议期间不停止参与本案的工作 / review | high | 第50条第三句是复议期间的法律效果，不是other；主体应明确为被申请回避的人员，时间范围为复议期间。 |
| civil-procedure-law-2023-a50-p0-root-123 | corrected | duty / 人民法院 / 作出复议决定并通知复议申请人 / decision | high | 第50条第四句条件错误沿用122的“不停止工作”；应为收到复议申请，动作保留作出决定和通知两项，继承121。 |
| civil-procedure-law-2023-a51-p0-root-124 | corrected | permission / 公民、法人和其他组织 / 作为民事诉讼的当事人 / review | high | 第51条第一款主体包括公民、法人和其他组织；原actor=公民、法人遗漏其他组织。 |
| civil-procedure-law-2023-a51-p1-root-125 | corrected | procedure / 法人 / 由其法定代表人进行诉讼 / review | high | 第51条第二款第一句是法人诉讼代表规则；原other和整句动作需净化为procedure，条件为法人参加民事诉讼。 |
| civil-procedure-law-2023-a51-p1-root-126 | corrected | procedure / 其他组织 / 由其主要负责人进行诉讼 / review | high | 第51条第二款第二句是其他组织诉讼代表规则；原actor=组织不完整，动作含残片“他组织”。 |
| civil-procedure-law-2023-a52-p0-root-127 | corrected | right / 当事人 / 委托代理人，提出回避申请，收集、提供证据，进行辩论，请求调解，提起上诉，申请执行 / general | high | 第52条第一款是贯穿诉讼全过程的当事人权利清单，不是执行阶段；stage改为general。工程上如需精细阶段，应按动作拆分，但本条不宜拒绝。 |
| civil-procedure-law-2023-a52-p1-root-128 | corrected | permission / 当事人 / 查阅本案有关材料 / review | high | 第52条第二款查阅材料是诉讼中的权限，不是执行阶段；stage改为review。 |
| civil-procedure-law-2023-a52-p1-root-129 | corrected | permission / 当事人 / 复制本案有关材料和法律文书 / review | high | 第52条第二款复制材料是诉讼中的权限，不是执行阶段；stage改为review，与128为同句并列权限。 |
| civil-procedure-law-2023-a52-p1-root-130 | corrected | procedure / 最高人民法院 / 规定查阅、复制本案有关材料的范围和办法 / general | high | 第52条第二款第三句是最高人民法院的授权性程序规则，不是人民法院的执行行为；actor和stage均需纠正。 |
| civil-procedure-law-2023-a52-p2-root-131 | corrected | duty / 当事人 / 依法行使诉讼权利，遵守诉讼秩序，履行发生法律效力的判决书、裁定书和调解书 / general | high | 第52条第三款是贯穿诉讼及执行的一般义务；原条件错误沿用130，stage=decision过窄，改为general并清除错误条件。 |
| civil-procedure-law-2023-a53-p0-root-132 | confirmed_correct | 维持原实例 | high | 第53条：双方当事人可以自行和解；permission/当事人、动作、general阶段及双方条件均正确。 |
| civil-procedure-law-2023-a54-p0-root-133 | corrected | permission / 原告 / 放弃或者变更诉讼请求 / review | high | 第54条第一句主体是原告，不是未标明；动作和阶段正确。 |
| civil-procedure-law-2023-a54-p0-root-134 | corrected | permission / 被告 / 承认或者反驳诉讼请求 / review | high | 第54条第二句前半段主体是被告；原actor=未标明，inherited_from含自身和无关的133，应清空。 |
| civil-procedure-law-2023-a54-p0-root-135 | corrected | right / 被告 / 提起反诉 / review | high | 第54条第二句后半段是被告反诉权；原actor=未标明，inherited_from含自身和无关的133，应清空。 |
| civil-procedure-law-2023-a55-p0-root-136 | corrected | procedure / 人民法院 / 认定共同诉讼并依法合并审理 / review | medium | 第55条第一款同时包含必要共同诉讼的构成与普通共同诉讼的合并许可。原permission只覆盖后一分支，条件还被截断；本模板暂合并表达，工程上应拆成“共同诉讼认定”和“合并审理许可”两条。 |
| civil-procedure-law-2023-a55-p1-root-137 | corrected | effect / 共同诉讼人 / 其中一人的诉讼行为经其他共同诉讼人承认后，对其他共同诉讼人发生效力 / review | high | 第55条第二款前段是共同诉讼行为效力规则；原other和整句动作不精确，条件只保留共同权利义务要件。 |
| civil-procedure-law-2023-a55-p1-root-138 | corrected | effect / 共同诉讼人 / 其中一人的诉讼行为对其他共同诉讼人不发生效力 / review | high | 第55条第二款后段是无共同权利义务时的效力规则；原other和整句动作需净化为effect。 |
| civil-procedure-law-2023-a56-p0-root-139 | confirmed_correct | 维持原实例 | high | 第56条第一款：人数众多的共同诉讼可以由当事人推选代表人；permission/当事人、动作、review阶段及条件均正确。 |
| civil-procedure-law-2023-a56-p0-root-140 | corrected | duty / 被代表的当事人 / 对代表人变更、放弃诉讼请求、承认对方当事人的诉讼请求或者进行和解表示同意 / review | high | 第56条第二款但书义务主体是被代表的当事人，不是泛称当事人；原action只是“经……同意”的残片。本实例保留同意义务，首句一般效力写入consequence，工程上宜另拆一般效力规则。 |
| civil-procedure-law-2023-a57-p0-root-141 | confirmed_correct | 维持原实例 | high | 第57条第一款：人数尚未确定时法院可以公告并通知登记；permission/人民法院、动作、service阶段及条件均正确；“一定期间”为开放期间，不虚填具体期限。 |
| civil-procedure-law-2023-a57-p1-root-142 | confirmed_correct | 维持原实例 | high | 第57条第二款第一句：登记权利人可以推选代表人；permission/权利人、动作、review阶段及条件均正确。 |
| civil-procedure-law-2023-a57-p1-root-143 | confirmed_correct | 维持原实例 | high | 第57条第二款第二句：推选不出代表人时法院可以与登记权利人商定；permission/人民法院、动作、review阶段及条件均正确。 |
| civil-procedure-law-2023-a57-p2-root-144 | corrected | duty / 被代表的当事人 / 对代表人变更、放弃诉讼请求、承认对方当事人的诉讼请求或者进行和解表示同意 / review | high | 第57条第三款与140同型；原actor=当事人、action=经……同意不完整。本实例保留被代表当事人同意义务，一般效力写入consequence，并继承142、143。 |
| civil-procedure-law-2023-a57-p3-root-145 | corrected | effect / 参加登记的全体权利人 / 受人民法院作出的判决、裁定约束 / decision | high | 第57条第四款第一句是判决、裁定对登记权利人的法律效果；原actor=人民法院是制作主体，不是效力承受主体，modality应为effect。 |
| civil-procedure-law-2023-a57-p3-root-146 | corrected | effect / 未参加登记并在诉讼时效期间提起诉讼的权利人 / 适用人民法院对参加登记权利人作出的判决、裁定 / decision | high | 第57条第四款第二句是未登记权利人的转适用效果；原procedure和整句动作不准确，time_scope应明确诉讼时效期间并继承145。 |
| civil-procedure-law-2023-a58-p0-root-147 | corrected | permission / 法律规定的机关和有关组织 / 向人民法院提起诉讼 / review | high | 第58条第一款主体是法律规定的机关和有关组织，不是“法律”；条件只保留公共利益受损害的行为。 |
| civil-procedure-law-2023-a58-p1-root-148 | corrected | permission / 人民检察院 / 向人民法院提起诉讼 / review | high | 第58条第二款是检察公益诉讼起诉权，不是执行阶段；条件应保留履职发现和补充起诉前提，并继承147。 |
| civil-procedure-law-2023-a58-p1-root-149 | corrected | permission / 人民检察院 / 支持起诉 / review | high | 第58条第三款“前款”指第一款机关/组织，不是148的检察起诉；原inherited_from=[148]错误，应改为147。 |
| civil-procedure-law-2023-a59-p0-root-150 | corrected | right / 第三人 / 提起诉讼 / review | high | 第59条第一款主体是有独立请求权的第三人，不是当事人；动作、阶段正确。 |
| civil-procedure-law-2023-a59-p1-root-151 | corrected | procedure / 第三人；人民法院 / 第三人申请参加诉讼，或者由人民法院通知第三人参加诉讼 / review | medium | 第59条第二款同句包含第三人申请参加诉讼的权限和法院通知参加诉讼的程序，原actor=法律、permission/service均不能覆盖两支。本模板暂合并，工程上应拆为“第三人申请参加”和“法院通知参加”两条。 |
| civil-procedure-law-2023-a59-p1-root-152 | corrected | effect / 人民法院判决承担民事责任的第三人 / 享有当事人的诉讼权利义务 / decision | high | 第59条第二款第二句是诉讼地位效果，不是民事责任；原actor=人民法院错误，条件混入151整句，应继承151。 |
| civil-procedure-law-2023-a59-p2-root-153 | corrected | permission / 前两款规定的第三人 / 向作出该判决、裁定、调解书的人民法院提起诉讼 / review | high | 第59条第三款是第三人撤销之诉的起诉权；原actor=法律、action=自知道或者均为错误/残片。应继承150、151的第三人范围，补全四项要件和六个月起算口径。 |
| civil-procedure-law-2023-a59-p2-root-154 | rejected | 拒绝独立实例；合并目标见证据 | high | 第59条第三款与153同文同span；“可以……提起诉讼”是权限，不是duty。154是153的虚假模态重复，应拒绝并合并至153。合并目标：civil-procedure-law-2023-a59-p2-root-153。 |
| civil-procedure-law-2023-a59-p2-root-155 | corrected | duty / 人民法院 / 改变或者撤销原判决、裁定、调解书 / decision | high | 第59条第三款后段是第三人撤销之诉的成立结果；原动作正确，但条件应明确诉讼类型并继承153。 |
| civil-procedure-law-2023-a59-p2-root-156 | corrected | duty / 人民法院 / 驳回第三人的诉讼请求 / decision | high | 第59条第三款末句是法院驳回义务，不是other；stage应为decision，条件不应重复整句，继承153。 |
| civil-procedure-law-2023-a60-p0-root-157 | corrected | procedure / 监护人 / 作为法定代理人代为诉讼 / review | high | 第60条第一句是法定代理程序规则；原actor=监护人正确，但动作含条号、条件重复整句，modality宜为procedure。 |
| civil-procedure-law-2023-a60-p0-root-158 | corrected | procedure / 人民法院 / 指定其中一名法定代理人代为诉讼 / review | high | 第60条第二句是法院指定代理人的程序规则；原动作、条件重复整句，净化为procedure。 |
| civil-procedure-law-2023-a61-p0-root-159 | corrected | permission / 当事人、法定代理人 / 委托一至二人作为诉讼代理人 / review | high | 第61条第一款委托主体包括当事人和法定代理人；原actor=当事人遗漏法定代理人。 |
| civil-procedure-law-2023-a61-p1-root-160 | corrected | permission / 律师、基层法律服务工作者、当事人的近亲属或者工作人员、当事人所在社区、单位以及有关社会团体推荐的公民 / 被委托为诉讼代理人 / review | high | 第61条第二款是诉讼代理人资格范围，不是空泛“下列”。本实例合并161—163三类人员并扩展引文，继承159的委托权限。跨切片提醒：161—163若在norm-c061成例，应拒绝独立实例并并入160。 |

## 校验说明

- 输出JSONL共100行，norm_id与输入顺序完全一致，100/100唯一且全覆盖。
- 79个corrected均包含完整template和applicability；模板id按文档、模态、主体、阶段、条件/例外签名和动作依inventory生成规则确定性重建。
- 所有corrected_inherited_from均已使用完整norm_id，目标存在于inventory且不含自引用。
- 4条扩展引文（86、106、107、160）均为normalized对应条文的逐字连续子串；其余输入引文原本即准确。
- 所有official_url均取自normalized文档的官方来源元数据。
