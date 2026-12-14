# norm-c042 规范实例复核报告

## 范围与方法

- 复核对象：[norm-c042.jsonl](<reviews/round2/norm-review/slices-compact/norm-c042.jsonl>)，共 **100** 条：1条《民法典》第1260条废止规范，99条《民事诉讼法》（2017）第1—45条实例。
- 逐条对照 [civil-code-2020.json](<data/normalized/civil-code-2020.json>)、[civil-procedure-law-2017.json](<data/normalized/civil-procedure-law-2017.json>) 的条文，以及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 中对应模板、span、applicability、inherited_from 和 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告的直接缺陷对象不包含本切片，但其“主体不得由规范来源/审查对象替代”“条件不得截断或误继承”“复合动作不得留残片”“附件/表格规范优先恢复”等口径已用于本轮判断。
- 100条均为 `region=main`、`table={}`；原始 quote 与 normalized 条文偏移逐字一致。需要修正的是规范语义、粒度、阶段、条件/例外、期间和继承，而非原文真实性。
- 未修改 inventory、黄金集、源码或其他复核切片。

## 统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 5 | 5% |
| corrected | 95 | 95% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 91 |
| medium | 9 |
| low | 0 |

| document | 数量 |
|---|---:|
| civil-code-2020 | 1 |
| civil-procedure-law-2017 | 99 |

| 字段 | 修正数（仅 corrected） | 说明 |
|---|---:|---|
| 模态 | 64 | 同一实例可涉及多个字段 |
| 主体 | 70 | 同一实例可涉及多个字段 |
| 动作 | 78 | 同一实例可涉及多个字段 |
| 阶段 | 50 | 同一实例可涉及多个字段 |
| 条件 | 89 | 同一实例可涉及多个字段 |
| 例外 | 2 | 同一实例可涉及多个字段 |
| 时间范围 | 2 | 同一实例可涉及多个字段 |
| 法律后果 | 6 | 同一实例可涉及多个字段 |
| 优先级 | 0 | 同一实例可涉及多个字段 |
| 引文 | 5 | 同一实例可涉及多个字段 |
| 继承 | 26 | 同一实例可涉及多个字段 |

- 明确修正 `inherited_from` 的 corrected 实例：**26** 条。
- 非空 `corrected_quote`：**5** 条（行号 64, 65, 66, 67, 100）。其中第36条四项为拆分收窄引文，第45条为补全替代期间而扩展引文。
- `rejected=0`：本片未发现纯结构噪声；列表主干和列举项均承载管辖或回避效果，故保留并修正，而非当作非规范拒绝。
- `needs_legal_review=0`：100条均可依仓库内官方文本确定法律含义；medium 仅表示建模口径需统一，不是实体法疑义。

## 确认正确

行号：5, 10, 14, 20, 21。

- 第5行 `civil-procedure-law-2017-a4-p0-root-4`：第四条要求在我国领域内进行民事诉讼的一切主体遵守本法；duty、未标明主体、遵守本法动作、领域内民事诉讼条件、review阶段及空例外/期间均成立。
- 第10行 `civil-procedure-law-2017-a7-p0-root-9`：第七条要求人民法院以事实为根据、以法律为准绳；duty、人民法院、完整动作、general阶段、无条件/例外/期间及引文均正确。
- 第14行 `civil-procedure-law-2017-a9-p0-root-13`：调解不成时人民法院应及时判决；duty、人民法院、及时判决、调解不成条件、decision阶段及引文均正确。
- 第20行 `civil-procedure-law-2017-a13-p0-root-19`：民事诉讼应遵循诚实信用原则；duty、未标明主体、遵循诚实信用原则、review阶段及空条件/例外/期间均正确。
- 第21行 `civil-procedure-law-2017-a13-p1-root-20`：当事人有权在法律规定范围内处分民事权利和诉讼权利；right、当事人、完整处分动作、review阶段及引文均正确。

## 重点修正

1. **模态**：立法目的改 `purpose`；废止、追责改 `effect/liability`；检察院监督、上级法院提审等公权配置改 `power`；管辖、审判组织、移送等改 `procedure/duty/prohibition`。
2. **主体**：纠正“企业/公民/法人/公司/人员”等泛化或错绑主体，补足复合主体、隐式报送主体、合议庭、审判人员、受移送法院等。
3. **动作**：删除条号、序号、尾部“但/当事人”等残片；避免把条件、后果或整句重复当作动作。
4. **阶段**：民事管辖、审理、回避、移送、审判组织统一使用 `review`；判决使用 `decision`；立法目的、机构职权、职业责任使用 `general`；备案使用 `record_review`。
5. **条件/例外**：清理主体残留和效果重复；补全列表择一条件；第17条但书、第34条级别/专属管辖限制进入 exceptions。
6. **继承**：第18/20/22/33/44条列举项继承主干；第21/22/40/43/44条跨句条件显式指向来源实例；第36条拆分后建立移送—受理—报请—禁止再移送的继承链。

## 需工程修复清单

1. **列表与主干建模**：第18、20、22、33条的 chapeau 应保留为完整程序主干，列举项继承主干并只承载具体条件；不得把“下列”当条件，也不得仅以序号加条件作为动作。
2. **回避事由建模**：第44条前三项是回避事由，应同时支持“审判人员自行回避”和“当事人申请回避”；本稿以 duty 实例继承主干，并在证据中说明亦为申请事由。
3. **复合规范拆分**：第16条报送批准与备案、第42条制作笔录与签名、第45条说明理由与提出期间，理想结构化应拆成多个实例；本轮受“一输入行一结果行”限制，以完整复合模板保留，不得丢失任一义务。
4. **引文 span 同步**：第36条四项已分别收窄为 0–40、40–53、53–97、97–105；第45条第一款扩展为 0–64。工程落库必须同步更新 span、quote_sha256 和 template.id 中的 scope。
5. **遗漏规范提示**：本切片未覆盖第45条第二款“被申请回避的人员在人民法院作出是否回避的决定前，应当暂停参与本案工作，但案件需要采取紧急措施的除外”。应另建 duty 与紧急措施 exception，不能在本次100行外静默丢弃。
6. **责任主体口径**：第43条、第44条第5款只规定“应当追究法律责任”，未明示追责机关。当前将追责动作的 actor 记为“未标明”，将审判人员作为责任对象/后果主体；如项目要求 actor 一律表示义务人，应统一改为审判人员并另设追责主体字段。
7. **阶段枚举**：建议为民事诉讼法增加或明确 `jurisdiction`、`trial`、`recusal` 等细分阶段；本轮沿用现有 `review/decision/general/record_review`，避免把“履行”“执行职务”“强制性教育措施”等词误标为 execution。

## 需仲裁清单

- medium confidence 行号：22, 25, 26, 71, 86, 90, 91, 98, 100。
- 第14条检察院监督、第38条上级法院提审：公权力“有权”在本项目应统一映射为 `power` 还是 `right`。本稿按公权职权映射为 `power`。
- 第16条报送批准/备案：批准环节使用 `general`、备案环节使用 `record_review` 的阶段边界需项目统一；主体按省略句语境推为自治区/自治州/自治县人民代表大会。
- 第42条制作笔录并签名、第45条说明理由并提出期间：复合义务是否允许单模板承载，还是必须拆成多条。
- 第43条、第44条第5款追责规范：`actor_role` 表示追责主体还是责任对象；本稿采用“未标明追责主体＋后果指向审判人员”的口径。
- 第18/20/22/33/44条：chapeau 与列举项是否同时保留为规范实例，或仅保留主干并把列举项作为 conditions。本稿保留并继承，以维持100条覆盖和可追溯性。

## 逐条裁决

| 行 | norm_id | verdict | confidence | 关键依据 |
|---:|---|---|---|---|
| 1 | `civil-code-2020-a1260-p0-root-3001` | corrected | high | 本条是九部法律同时废止的法律效果，不是泛化other；废止时点应承接root-3000的施行日期，原条件把废止效果本身重复写入。 |
| 2 | `civil-procedure-law-2017-a1-p0-root-1` | corrected | high | 本条说明立法根据和制定背景，应标purpose而非review阶段的other；宪法与审判经验是立法依据，不是适用条件。 |
| 3 | `civil-procedure-law-2017-a2-p0-root-2` | corrected | high | 本条列举民事诉讼法的任务，主体多元且未明示，应标purpose/未标明；原actor=当事人过窄，整句任务也不是条件。 |
| 4 | `civil-procedure-law-2017-a3-p0-root-3` | corrected | high | 本条是人民法院受理案件并适用本法的程序规范；当事人范围与纠纷类型应进入条件，原动作重复整句。 |
| 5 | `civil-procedure-law-2017-a4-p0-root-4` | confirmed_correct | high | 第四条要求在我国领域内进行民事诉讼的一切主体遵守本法；duty、未标明主体、遵守本法动作、领域内民事诉讼条件、review阶段及空例外/期间均成立。 |
| 6 | `civil-procedure-law-2017-a5-p0-root-5` | corrected | high | 本条确认外国当事人同等的诉讼地位，应标right；原actor=企业遗漏自然人、无国籍人和其他组织，动作不应重复条号。 |
| 7 | `civil-procedure-law-2017-a5-p1-root-6` | corrected | high | 对等原则的实施主体是中华人民共和国人民法院，不是作为限制来源的外国法院或中国公民；外国法院限制中国主体权利是触发条件。 |
| 8 | `civil-procedure-law-2017-a6-p0-root-7` | corrected | high | 民事审判权配置属于国家审判机关的职权，应标power；动作去掉条号并保留审判对象。 |
| 9 | `civil-procedure-law-2017-a6-p1-root-8` | corrected | high | 独立审判是人民法院的法定职责，不受干涉是该职责的保障内容；原procedure和整句条件不够准确。 |
| 10 | `civil-procedure-law-2017-a7-p0-root-9` | confirmed_correct | high | 第七条要求人民法院以事实为根据、以法律为准绳；duty、人民法院、完整动作、general阶段、无条件/例外/期间及引文均正确。 |
| 11 | `civil-procedure-law-2017-a8-p0-root-10` | corrected | high | 平等的诉讼权利是当事人权利，应标right；原other、条号动作及把权利内容本身作为条件均不妥。 |
| 12 | `civil-procedure-law-2017-a8-p0-root-11` | corrected | high | 人民法院的保障与平等适用义务正确，但条件应是审理民事案件的语境，不能重复前款权利原则。 |
| 13 | `civil-procedure-law-2017-a9-p0-root-12` | corrected | high | 调解是民事审判程序中的职责，stage应由general改为review；自愿和合法是调解原则，保留在动作中。 |
| 14 | `civil-procedure-law-2017-a9-p0-root-13` | confirmed_correct | high | 调解不成时人民法院应及时判决；duty、人民法院、及时判决、调解不成条件、decision阶段及引文均正确。 |
| 15 | `civil-procedure-law-2017-a10-p0-root-14` | corrected | high | 本条确立审判程序制度，procedure和人民法院主体正确；动作应去条号，阶段应反映民事审判而非一般阶段。 |
| 16 | `civil-procedure-law-2017-a11-p0-root-15` | corrected | high | 使用本民族语言文字进行诉讼是公民诉讼权利，应标right；原other和整句动作不准确。 |
| 17 | `civil-procedure-law-2017-a11-p1-root-16` | corrected | high | 少数民族聚居或多民族共同居住地区是适用条件，人民法院不是条件；原动作与模态正确。 |
| 18 | `civil-procedure-law-2017-a11-p2-root-17` | corrected | high | 翻译义务的触发条件是诉讼参与人不通晓当地通用语言文字；原条件错误承袭上一款地域和主体，且本款自身已含完整触发条件。 |
| 19 | `civil-procedure-law-2017-a12-p0-root-18` | corrected | high | 辩论权主体与动作正确；条件应只保留人民法院审理民事案件的时点，stage应标识诉讼审理。 |
| 20 | `civil-procedure-law-2017-a13-p0-root-19` | confirmed_correct | high | 民事诉讼应遵循诚实信用原则；duty、未标明主体、遵循诚实信用原则、review阶段及空条件/例外/期间均正确。 |
| 21 | `civil-procedure-law-2017-a13-p1-root-20` | confirmed_correct | high | 当事人有权在法律规定范围内处分民事权利和诉讼权利；right、当事人、完整处分动作、review阶段及引文均正确。 |
| 22 | `civil-procedure-law-2017-a14-p0-root-21` | corrected | medium | 人民检察院的民事诉讼监督是公权力职权，宜标power而非一般right；动作、主体和review阶段正确。 |
| 23 | `civil-procedure-law-2017-a15-p0-root-22` | corrected | high | 支持起诉的权限主体是机关、社会团体、企业事业单位，不是个人；损害国家、集体或者个人民事权益的行为是触发条件，阶段属诉讼支持。 |
| 24 | `civil-procedure-law-2017-a16-p0-root-23` | corrected | high | 制定变通或者补充规定的权限主体是民族自治地方的人民代表大会；原未标明主体，且条件混入主体。 |
| 25 | `civil-procedure-law-2017-a16-p0-root-24` | corrected | medium | “报……批准”设定自治区人民代表大会的报送批准程序，全国人大常委会是批准机关而非报送主体；应承接第一款变通立法语境。 |
| 26 | `civil-procedure-law-2017-a16-p0-root-25` | corrected | medium | 报送主体是自治州、自治县的人民代表大会，批准与备案是复合程序；备案环节应标识record_review，而非把全国人大常委会误作唯一主体。 |
| 27 | `civil-procedure-law-2017-a17-p0-root-26` | corrected | high | 基层法院管辖是程序规范；但书应进入exceptions并由priority=exception标示，不能混入动作和条件。 |
| 28 | `civil-procedure-law-2017-a18-p0-root-27` | corrected | high | 本条是中级人民法院级别管辖主干，“下列”不是可验证条件；应列明三项择一范围，具体项由后续实例继承。 |
| 29 | `civil-procedure-law-2017-a18-p1-一-28` | corrected | high | 重大涉外案件是中级人民法院级别管辖的具体情形，不是独立动作；应继承第18条主干。 |
| 30 | `civil-procedure-law-2017-a18-p2-二-29` | corrected | high | 本辖区重大影响案件是级别管辖情形；动作补足管辖，条件去除序号，继承主干。 |
| 31 | `civil-procedure-law-2017-a18-p3-三-30` | corrected | high | 最高人民法院确定由中级法院管辖的案件是独立级别管辖情形；原other仅列条件，缺少管辖动作和继承。 |
| 32 | `civil-procedure-law-2017-a19-p0-root-31` | corrected | high | 高级法院对辖区内重大影响第一审案件的管辖应标procedure；原other、条号动作和整句条件均需修正。 |
| 33 | `civil-procedure-law-2017-a20-p0-root-32` | corrected | high | 本条是最高人民法院级别管辖主干；应把两项择一情形写入条件，不能只保留“下列”。 |
| 34 | `civil-procedure-law-2017-a20-p1-一-33` | corrected | high | 全国重大影响案件是最高人民法院管辖情形；原other和序号动作不是完整规范。 |
| 35 | `civil-procedure-law-2017-a20-p2-二-34` | corrected | high | “认为应当由本院审理”是最高法院自行判断的管辖情形，不是duty；应继承第20条主干并补足管辖动作。 |
| 36 | `civil-procedure-law-2017-a21-p0-root-35` | corrected | high | 对公民诉讼的被告住所地法院管辖是程序规范；公民是被告类型，不是管辖主体，动作不应含条号。 |
| 37 | `civil-procedure-law-2017-a21-p0-root-36` | corrected | high | 被告住所地与经常居住地不一致时改由经常居住地法院管辖；应继承对公民诉讼的语境并清理条件中的效果重复。 |
| 38 | `civil-procedure-law-2017-a21-p1-root-37` | corrected | high | 对法人或者其他组织诉讼由被告住所地法院管辖；法人是被告类型，不是管辖主体。 |
| 39 | `civil-procedure-law-2017-a21-p2-root-38` | corrected | high | 几个被告住所地、经常居住地分属两个以上法院辖区时各法院均有管辖权；原整句动作应改为管辖权效果。 |
| 40 | `civil-procedure-law-2017-a22-p0-root-39` | corrected | high | 本条是原告住所地法院管辖主干；应列明四类择一诉讼，不能以“下列”作为条件。 |
| 41 | `civil-procedure-law-2017-a22-p0-root-40` | corrected | high | 原告住所地与经常居住地不一致时由经常居住地法院管辖；应继承第22条案件范围，条件只保留不一致事实。 |
| 42 | `civil-procedure-law-2017-a22-p1-一-41` | corrected | high | 对不在领域内居住者提起的有关身份关系诉讼是原告住所地管辖情形；应继承第22条主干，经常居住地替代由root-40独立承载。 |
| 43 | `civil-procedure-law-2017-a22-p2-二-42` | corrected | high | 对下落不明或者宣告失踪者提起的有关身份关系诉讼是独立管辖情形；原序号动作和单句条件需继承主干。 |
| 44 | `civil-procedure-law-2017-a22-p3-三-43` | corrected | high | 对被采取强制性教育措施者提起的诉讼属于原告住所地管辖；强制性教育措施不是执行阶段，stage应为review。 |
| 45 | `civil-procedure-law-2017-a22-p4-四-44` | corrected | high | 对被监禁者提起的诉讼属于原告住所地管辖；应补足管辖动作并继承主干，经常居住地替代由root-40独立承载。 |
| 46 | `civil-procedure-law-2017-a23-p0-root-45` | corrected | high | 合同纠纷的地域管辖应标procedure；合同履行不是execution阶段，原动作含条号且条件重复整句。 |
| 47 | `civil-procedure-law-2017-a24-p0-root-46` | corrected | high | 保险合同纠纷的管辖法院与动作应分开表达；原other和整句动作不够精确。 |
| 48 | `civil-procedure-law-2017-a25-p0-root-47` | corrected | high | 票据纠纷由票据支付地或被告住所地法院管辖；应标procedure并清理条号动作。 |
| 49 | `civil-procedure-law-2017-a26-p0-root-48` | corrected | high | 公司相关纠纷由公司住所地法院专属地域管辖；公司是纠纷关联主体，不是管辖主体。 |
| 50 | `civil-procedure-law-2017-a27-p0-root-49` | corrected | high | 运输合同纠纷的多个管辖连接点应保留在actor中，动作只表达管辖；原other不准确。 |
| 51 | `civil-procedure-law-2017-a28-p0-root-50` | corrected | high | 侵权诉讼地域管辖是程序规范；应把侵权行为地或被告住所地作为管辖主体。 |
| 52 | `civil-procedure-law-2017-a29-p0-root-51` | corrected | high | 本条只规定事故损害赔偿诉讼的管辖，不直接设定赔偿责任的liability；原动作被截断且consequence重复整句。 |
| 53 | `civil-procedure-law-2017-a30-p0-root-52` | corrected | high | 船舶碰撞或其他海事损害事故赔偿诉讼的管辖应标procedure；原liability、截断动作和整句后果均错误。 |
| 54 | `civil-procedure-law-2017-a31-p0-root-53` | corrected | high | 海难救助费用诉讼的管辖是程序规范；原other和条号动作应修正。 |
| 55 | `civil-procedure-law-2017-a32-p0-root-54` | corrected | high | 共同海损诉讼的多个管辖连接点应保留，动作只表达管辖；原other不准确。 |
| 56 | `civil-procedure-law-2017-a33-p0-root-55` | corrected | high | 本条是专属管辖主干；应列明不动产、港口作业和继承遗产三类择一案件，不能只保留“下列”。 |
| 57 | `civil-procedure-law-2017-a33-p1-一-56` | corrected | high | 不动产纠纷由不动产所在地法院专属管辖；原other仅含条件，应继承专属管辖主干。 |
| 58 | `civil-procedure-law-2017-a33-p2-二-57` | corrected | high | 港口作业纠纷由港口所在地法院专属管辖；应补足专属管辖动作并继承主干。 |
| 59 | `civil-procedure-law-2017-a33-p3-三-58` | corrected | high | 继承遗产纠纷的专属管辖连接点包括被继承人死亡时住所地或主要遗产所在地；原序号动作应修正。 |
| 60 | `civil-procedure-law-2017-a34-p0-root-59` | corrected | high | 协议管辖是当事人的程序权限；动作尾部的“但”应删除，级别管辖和专属管辖限制进入exceptions，stage不应为execution。 |
| 61 | `civil-procedure-law-2017-a34-p0-root-60` | corrected | high | 禁止的是当事人违反级别管辖和专属管辖的协议选择，不是人民法院；应继承协议管辖权限并清理条件。 |
| 62 | `civil-procedure-law-2017-a35-p0-root-61` | corrected | high | 两个以上法院均有管辖权时原告可选择起诉法院；actor应是原告而非人民法院。 |
| 63 | `civil-procedure-law-2017-a35-p0-root-62` | corrected | high | 原告向两个以上有管辖权法院起诉时由最先立案法院管辖；这是立案后的管辖确定，不是investigation。 |
| 64 | `civil-procedure-law-2017-a36-p0-root-63` | corrected | high | 发现受理案件不属本院管辖时负有移送义务；原动作混入受移送法院，且与root-64的受理义务共享过宽引文，应收窄引文。 |
| 65 | `civil-procedure-law-2017-a36-p0-root-64` | corrected | high | 受移送法院的受理义务是独立规范，不应与移送义务共用整句动作；引文收窄后继承移送规范。 |
| 66 | `civil-procedure-law-2017-a36-p0-root-65` | corrected | high | 受移送法院认为不属本院管辖时应报请上级法院指定管辖；动作正确，阶段应由general改为review并收窄引文。 |
| 67 | `civil-procedure-law-2017-a36-p0-root-66` | corrected | high | 不得再自行移送是独立禁止规范；其触发条件在前一分句中，应继承报请指定管辖规范并收窄引文。 |
| 68 | `civil-procedure-law-2017-a37-p0-root-67` | corrected | high | 有管辖权的法院因特殊原因不能行使管辖权时由上级法院指定管辖；原other和整句动作应改为程序规范。 |
| 69 | `civil-procedure-law-2017-a37-p1-root-68` | corrected | high | 法院间管辖权争议应先由争议双方协商；动作与条件应分离，阶段属管辖程序。 |
| 70 | `civil-procedure-law-2017-a37-p1-root-69` | corrected | high | 协商不成时由争议双方报请共同上级法院指定管辖；应继承协商语境，条件只保留协商不成。 |
| 71 | `civil-procedure-law-2017-a38-p0-root-70` | corrected | medium | 上级法院审理下级法院管辖的第一审案件是审判职权，宜标power；原right与general阶段不够精确。 |
| 72 | `civil-procedure-law-2017-a38-p0-root-71` | corrected | high | 确有必要将本院第一审案件交下级法院审理时负有报请批准义务；动作正确，阶段应由general改为review。 |
| 73 | `civil-procedure-law-2017-a38-p1-root-72` | corrected | high | 下级法院认为需要由上级法院审理时可报请；主体应限定为下级人民法院，并保留两项条件。 |
| 74 | `civil-procedure-law-2017-a39-p0-root-73` | corrected | high | 第一审合议庭组成是审判组织程序；原other和整句动作应修正，两种组成方式应保留为择一。 |
| 75 | `civil-procedure-law-2017-a39-p0-root-74` | corrected | high | 合议庭成员人数必须为单数是强制性组成要求，应标duty而非other；条件是组成合议庭。 |
| 76 | `civil-procedure-law-2017-a39-p1-root-75` | corrected | high | 简易程序由审判员一人独任审理是程序规范；原动作重复条件，阶段应为review。 |
| 77 | `civil-procedure-law-2017-a39-p2-root-76` | corrected | high | 陪审员与审判员同等权利义务是诉讼地位确认；原actor=人民法院错误，execution阶段也不符合陪审职务。 |
| 78 | `civil-procedure-law-2017-a40-p0-root-77` | corrected | high | 第二审案件由审判员组成合议庭是程序规范；动作去条号并保留第二审条件。 |
| 79 | `civil-procedure-law-2017-a40-p0-root-78` | corrected | high | 第二审合议庭成员人数同样必须为单数；应标duty并保留组成合议庭条件。 |
| 80 | `civil-procedure-law-2017-a40-p1-root-79` | corrected | high | 发回重审案件原审法院应按第一审程序另行组成合议庭；动作正确，阶段应由general改为review，条件清理主体残留。 |
| 81 | `civil-procedure-law-2017-a40-p2-root-80` | corrected | high | 再审案件原为第一审时另行组成第一审合议庭是强制性程序义务；原procedure过泛，条件重复动作。 |
| 82 | `civil-procedure-law-2017-a40-p2-root-81` | corrected | high | 原为第二审或上级法院提审的再审案件应按第二审程序另行组成合议庭；应标duty并引用root-80的再审语境，但不继承其“原来是第一审”的替代分支条件。 |
| 83 | `civil-procedure-law-2017-a41-p0-root-82` | corrected | high | 审判长指定主体是院长或者庭长，不是未标明；动作应去条号并明确指定对象。 |
| 84 | `civil-procedure-law-2017-a41-p0-root-83` | corrected | high | 院长或者庭长参加审判时由其担任审判长；主体与条件应分离，并继承审判长设置语境。 |
| 85 | `civil-procedure-law-2017-a42-p0-root-84` | corrected | high | 合议庭评议实行少数服从多数是审判组织程序；原未标明主体和general阶段应修正。 |
| 86 | `civil-procedure-law-2017-a42-p0-root-85` | corrected | medium | 制作笔录与成员签名是复合义务；原未标明主体、条件误承少数服从多数，理想结构化应拆为两条。 |
| 87 | `civil-procedure-law-2017-a42-p0-root-86` | corrected | high | 评议中的不同意见必须如实记入笔录；主体应为合议庭，条件只保留存在不同意见，并继承笔录义务。 |
| 88 | `civil-procedure-law-2017-a43-p0-root-87` | corrected | high | 审判人员依法秉公办案是职业义务；原actor=人员过于泛化，应精确到审判人员。 |
| 89 | `civil-procedure-law-2017-a43-p1-root-88` | corrected | high | 禁止收受请客送礼的主体是审判人员；原actor=人员过泛，动作与模态正确。 |
| 90 | `civil-procedure-law-2017-a43-p2-root-89` | corrected | medium | 本条设定违法审判行为的法律后果，应标liability；条文未明示追责主体，原actor=人员易与责任对象混淆，后果单列。 |
| 91 | `civil-procedure-law-2017-a43-p2-root-90` | corrected | medium | 构成犯罪时依法追究刑事责任是独立法律后果；条件应保留违法行为与构成犯罪，删除“应当追究法律责任”和后果自身等污染条件。 |
| 92 | `civil-procedure-law-2017-a44-p0-root-91` | corrected | high | 审判人员具备法定回避情形时应自行回避；原动作混入当事人，条件应完整列明三项择一情形。 |
| 93 | `civil-procedure-law-2017-a44-p0-root-92` | corrected | high | 当事人申请回避权与审判人员自行回避义务并列；原right正确，但动作对象应明确为审判人员，条件补全三项择一情形。 |
| 94 | `civil-procedure-law-2017-a44-p1-一-93` | corrected | high | 本项是自行回避的法定情形，不是以当事人为主体的独立other；应继承第44条主干，同时构成当事人申请回避的事由。 |
| 95 | `civil-procedure-law-2017-a44-p2-二-94` | corrected | high | 与本案有利害关系是回避事由；actor应是审判人员，动作补足自行回避并继承主干。 |
| 96 | `civil-procedure-law-2017-a44-p3-三-95` | corrected | high | 与本案当事人、诉讼代理人有其他关系且可能影响公正审理是回避事由；原actor=当事人错误。 |
| 97 | `civil-procedure-law-2017-a44-p4-root-96` | corrected | high | 审判人员接受请客送礼或违反规定会见当事人、诉讼代理人时，当事人有权要求回避；原条件末尾混入当事人，应清理。 |
| 98 | `civil-procedure-law-2017-a44-p5-root-97` | corrected | medium | 有前款禁止行为时依法追究责任是法律后果；前款指root-96的请客送礼/违规会见，应显式继承，追责主体条文未明示。 |
| 99 | `civil-procedure-law-2017-a44-p6-root-98` | corrected | high | 本条是回避规范对其他诉讼参与人的范围延伸；actor不能泛称人员，应继承前三款的义务、权利和责任规范。 |
| 100 | `civil-procedure-law-2017-a45-p0-root-99` | corrected | medium | 本条同时规定说明理由义务和提出期间；原引文遗漏“回避事由在审理后知道可在法庭辩论终结前提出”的替代期间，应扩展引文并写入time_scope。 |

## 校验与限制

- [norm-c042.jsonl](<reviews/round2/norm-review/results/norm-c042.jsonl>) 共100行，norm_id 100/100唯一且与输入顺序一致；每行均含要求的9个字段。
- corrected 行均提供完整 `corrected_template` 与 `corrected_applicability`；confirmed_correct 行修正字段为 null。所有非空继承目标均存在且无自引用。
- 原始引文100/100与 normalized 条文偏移一致；5条 corrected_quote 均为对应条文的精确连续子串。
- 本轮未访问外网；`official_url` 使用 normalized 文档登记的国家法律法规数据库详情页，结论以仓库内官方来源快照为准。
- 本报告只复核分配的100个实例，不推断全库同类缺陷发生率，也未修改 inventory、黄金集、源码或 Lean 文件。
