# norm-c148 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c148.jsonl](<reviews/round2/norm-review/slices-compact/norm-c148.jsonl>) 全部 **100** 个实例，编号尾号798—897，覆盖《中华人民共和国刑事诉讼法》（2018）第236—263条。
- 原文依据：[criminal-procedure-law-2018.json](<data/normalized/criminal-procedure-law-2018.json>) 第236—263条（L3172—3528）。100/100原引文均为对应条文逐字连续子串，且与 inventory span、quote_sha256 一致；本轮 `corrected_quote` 均为 null。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、文档数107、规范总数 **26,878**。100/100 `norm_id` 唯一匹配；compact 的 template、applicability、span、inherited_from、table 与 inventory 一致。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、权限不得误作义务、例外不得自指”的复核口径。skipped-fragments 的15个文档不含刑事诉讼法，本片100条均为 `region=main`、`table={}`。
- 官方法源：国家法律法规数据库 [《中华人民共和国刑事诉讼法》](<https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d1b81b01351>)，URL 取自 normalized 元数据。
- 本片核心问题：主体错绑或遗漏、条号/项号/整句自指、枚举项缺主干继承、程序阶段误判、但书例外遗漏、刑责与处分条件混串、死刑执行条件跨句污染，以及把刑罚“二年”误作程序时限。

## 二、裁决与字段统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 4 |
| corrected | 96 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **85**、medium **15**、low **0**。96条 corrected 均给出完整 corrected_template/applicability；4条 confirmed_correct 保持原实例；无 rejected、无 needs_legal_review。

修正后模态分布（96条 corrected）：definition=4、duty=57、effect=1、liability=2、permission=11、power=6、procedure=8、prohibition=6、right=1。

修正后阶段分布（96条 corrected）：decision=33、execution=19、general=5、review=39。

| 字段 | 修正实例数 | 主要问题 |
|---|---:|---|
| modality | 31 | other/procedure/penalty 等未精确表达义务、权限、权力、权利、效果或责任 |
| actor_role | 87 | 法律、个人、人员、人民检察院等泛称或错绑 |
| action_key | 67 | 条号、项号、条件整句、连接词残尾或对象缺失 |
| stage | 48 | 一般/服务/执行与二审裁判、复核、再审、死刑执行混用 |
| conditions | 95 | “下列”占位、主体尾巴、跨句污染、条件截断或遗漏 |
| exceptions | 5 | 但书未入例外，或把整句义务误作自身例外 |
| time_scope | 12 | 漏“以内/以后”，或把刑罚“二年”当作程序时限 |
| priority | 5 | 独立禁止或原则/例外关系未标识 |
| consequence | 4 | 刑责、处分、终审效果、期限准用未单列 |
| inherited_from | 43 | 枚举/回指遗漏主干、逐项串联或错指相邻项 |
| quote | 0 | 100/100逐字准确，保留原span |
| table | 0 | 本片无表格 |

## 三、关键法律裁决

1. **第236—238条二审处理**：root-798为二审法院处理主干，第（一）至（三）项及第（三）项第二分句分别成例并直接继承主干；第236条末款义务与禁止保留为803/804两例。第237条“不受前款限制”是上诉不加刑的例外，不是检察院/自诉人的行为义务。
2. **第239—244条程序与期限**：上诉/抗诉主体不是法院；第241条重新计算期限的起算点进入time_scope；第242条“除本章已有规定以外”进入例外；第243条两个月基础期限、两个月延长和最高法院批准分别保留；第244条是终审法律效果。
3. **第245条涉案财物与责任**：三机关保管、返还、处理、实物移送按同款上下文补足主体；任何单位和个人不得挪用；上缴国库的“除依法返还”进入例外。司法工作人员的刑责与处分分为833/834，触发违法行为与后果分离，834直接继承833。
4. **第246—251条死刑复核**：核准权配置用power；复核、提审、改判、讯问、听取律师意见、检察意见和结果通报分别保持独立规范。第251条第二句通报条件不再错抄第一句的“复核过程中”。
5. **第252—258条审判监督**：申诉为right；第253条五项均为“重新审判”条件分支并直接继承848。第254条法院/检察监督权用power；第255条原审法院审理为例外权限；第256条第一审再审的上诉/抗诉主体不是法院；第258条三个月、六个月、一个月期限各自归属正确。
6. **第259—263条执行**：第259条是生效裁判范围定义；第260条释放义务补在押与宣判后条件；第261条减刑意见主体为执行机关，核准主体为高级人民法院；第262条停止执行三项直接继承884，888只继承885/886，889继承887；第263条公布与示众分别成例，原“发现可能有错误”跨句污染全部清除。

## 四、拆分、合并与拒绝决定

- **拒绝0条**：本片没有同 span 的纯重复残片；所有枚举项均可作为可继承主干的规范分支保留。
- **同句分例保留**：803/804（判决义务与禁止再发回）、869/870（三个月审结与六个月上限）、895/896（公布与禁止示众）、833/834（刑责与处分）均为不同模态或不同法律后果，不合并删除。
- **同段分例保留**：第243条四句、第247条三句、第251条两款、第254条四款、第257—258条各句均有不同主体、动作或条件，保持分列。
- **列表项保留并还原语义**：第238条五项、第253条五项、第259条三项、第262条三项均去项号并直接继承本条主干，不在枚举项之间串联。
- **单实例内保留的复合规则**：第238/262项保留“停止执行+立即报告+最高法院裁定”的复合程序，第261条882保留“重算期间+备案”，第263条893保留“验明正身+讯问+交付执行”；本轮不改变100个 norm_id，工程侧可在schema支持子动作后再细分。
- **quote不窄化**：同一 source span 支持多个分句实例时保留完整原文引文；动作键与条件已分句，未用改写文本替换 quote。

## 五、需工程修复清单

1. **主体词典与上下文补足**：增加第二审人民法院、原审人民法院、执行机关、指挥执行的审判人员、在场书记员、上诉权人/抗诉权人等角色；第245、261、263条省略主体按明确同款/同段上下文补足。
2. **动作清洗**：去条号、项号、尾部“也/都/的/才能执行”，拆分“参照…”“但是…”“除…以外”等连接结构。
3. **条件与继承**：第238、253、259、262条列表项直接继承主干；第262条888/889按第一二项/第三项分别继承；清除第251、263条跨句条件污染。
4. **模态与阶段**：核准/监督/强制措施决定配置用power，申诉与上诉抗诉用right/permission，终审与生效范围用effect/definition，刑责处分用liability；二审裁判=decision，复核/再审=review，跨阶段财物保管=general，死刑执行与判决后财物处理=execution，临场监督通知=service。
5. **期间与例外**：第243、258条期限补“以内”，第241条保留起算点；第248、259、261条“死刑缓期二年执行”的“二年”是刑罚种类，清出time_scope；第237、242、245、252、262条但书按实际例外关系归并。
6. **责任粒度**：第245条833/834已分离违法行为条件与刑责/处分后果；不得把通用“追究刑事责任/给予处分”单独作为规则身份。

## 六、需仲裁/口径确认清单

本轮 **无 needs_legal_review**。medium 项已给出可执行修正，主要属于省略主体的上下文补足或复合规范表示口径：

- root-807：第237条第二款以法院为受限主体、procedure/exception 表达；若schema支持独立Exception类型，可从805/806拆出。
- root-815、863：第239、256条上诉/抗诉主体以“上诉权人、抗诉权人”角色表达，具体成员见第227—229条；若要求枚举主体可再展开。
- root-821、826—829、873、878、891—892、895—896：主体在原文中省略，按同款、同段或执行编上下文补足；medium不表示实体法结论不确定。
- root-847：不能停止执行是申诉权的效果限制，本片无独立norm_id，暂存exceptions/priority=exception；工程侧可另拆禁止规范。

## 七、逐条覆盖索引

完整 corrected_template、corrected_applicability、继承与证据见 [norm-c148.jsonl](<reviews/round2/norm-review/results/norm-c148.jsonl>)。

| # | norm_id | 条 | verdict | modality | actor_role | action_key | confidence | 核心理由 |
|---:|---|---:|---|---|---|---|---|---|
| 1 | `criminal-procedure-law-2018-a236-p0-root-798` | 236 | corrected | duty | 第二审人民法院 | 分别处理上诉、抗诉案件 | high | 主语应为第二审人民法院；条件删除“下列”占位，恢复上诉/抗诉案件和审理前提。 |
| 2 | `criminal-procedure-law-2018-a236-p1-一-799` | 236 | corrected | duty | 第二审人民法院 | 裁定驳回上诉或者抗诉，维持原判 | high | 第（一）项是第236条主干的处理分支；补第二审人民法院主体、去项号并直接继承主干。 |
| 3 | `criminal-procedure-law-2018-a236-p2-二-800` | 236 | corrected | duty | 第二审人民法院 | 改判 | high | 第（二）项主体应为第二审人民法院；去项号并保留事实无错误、法律错误或量刑不当的择一条件。 |
| 4 | `criminal-procedure-law-2018-a236-p3-三-801` | 236 | corrected | permission | 第二审人民法院 | 在查清事实后改判 | high | 第（三）项第一处分句是改判权限；补主体、去项号并继承主干。 |
| 5 | `criminal-procedure-law-2018-a236-p3-三-802` | 236 | corrected | permission | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high | 第（三）项第二处分句是发回重审权限，不是孤立残片；去“也”并恢复主体和事实不清/证据不足条件。 |
| 6 | `criminal-procedure-law-2018-a236-p4-root-803` | 236 | corrected | duty | 第二审人民法院 | 依法作出判决或者裁定 | high | 条件中的第二审人民法院是主体尾巴，应拆出主体；保留发回重审判决后再次上诉/抗诉两项前提。 |
| 7 | `criminal-procedure-law-2018-a236-p4-root-804` | 236 | corrected | prohibition | 第二审人民法院 | 再发回原审人民法院重新审判 | high | 与root-803同句但模态不同，禁止再发回重审；主体和条件须与义务句一致。 |
| 8 | `criminal-procedure-law-2018-a237-p0-root-805` | 237 | corrected | prohibition | 第二审人民法院 | 加重被告人的刑罚 | high | 禁止主体应明确为第二审人民法院，阶段为二审裁判；条件去除主体前缀。 |
| 9 | `criminal-procedure-law-2018-a237-p0-root-806` | 237 | corrected | prohibition | 原审人民法院 | 加重被告人的刑罚 | high | 发回重审后禁止加重刑罚的主体是原审人民法院；“新的犯罪事实+补充起诉”但书须进入例外。 |
| 10 | `criminal-procedure-law-2018-a237-p1-root-807` | 237 | corrected | procedure | 第二审人民法院、原审人民法院 | 不受前款上诉不加刑规定的限制 | medium | 本款是前款禁止规范的例外，不是人民检察院或自诉人的独立行为义务；以法院为受限主体并继承两项禁止。 |
| 11 | `criminal-procedure-law-2018-a238-p0-root-808` | 238 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high | 补第二审人民法院主体；以“下列”占位改为可验证的发现程序违法情形条件。 |
| 12 | `criminal-procedure-law-2018-a238-p1-一-809` | 238 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high | 本项是第238条撤销原判、发回重审义务的法定情形分支；去项号、补法院主体并直接继承root-808。 |
| 13 | `criminal-procedure-law-2018-a238-p2-二-810` | 238 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high | 本项是第238条撤销原判、发回重审义务的法定情形分支；去项号、补法院主体并直接继承root-808。 |
| 14 | `criminal-procedure-law-2018-a238-p3-三-811` | 238 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high | 本项是第238条撤销原判、发回重审义务的法定情形分支；去项号、补法院主体并直接继承root-808。 |
| 15 | `criminal-procedure-law-2018-a238-p4-四-812` | 238 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high | 本项是第238条撤销原判、发回重审义务的法定情形分支；去项号、补法院主体并直接继承root-808。 |
| 16 | `criminal-procedure-law-2018-a238-p5-五-813` | 238 | corrected | duty | 第二审人民法院 | 裁定撤销原判，发回原审人民法院重新审判 | high | 本项是第238条撤销原判、发回重审义务的法定情形分支；去项号、补法院主体并直接继承root-808。 |
| 17 | `criminal-procedure-law-2018-a239-p0-root-814` | 239 | corrected | duty | 原审人民法院 | 另行组成合议庭，依照第一审程序进行审判 | high | 主体应明确为原审人民法院；阶段为重审程序而非一般阶段。 |
| 18 | `criminal-procedure-law-2018-a239-p0-root-815` | 239 | corrected | permission | 上诉权人、抗诉权人 | 对重新审判后的判决提出上诉或者抗诉 | medium | 上诉/抗诉主体不是人民法院；按第227—229条的交叉引用以诉权角色表达，并保留重审判决前提。 |
| 19 | `criminal-procedure-law-2018-a240-p0-root-816` | 240 | corrected | duty | 第二审人民法院 | 分别情形用裁定驳回上诉、抗诉，或者撤销、变更原裁定 | high | 动作中的参照条款应转为适用条件；主体明确为第二审人民法院，保留审查前提和三类裁定处理。 |
| 20 | `criminal-procedure-law-2018-a241-p0-root-817` | 241 | corrected | procedure | 原审人民法院 | 重新计算审理期限 | high | 删除条号和整句自指；主体为原审人民法院，起算点进入time_scope，阶段为重审程序。 |
| 21 | `criminal-procedure-law-2018-a242-p0-root-818` | 242 | corrected | procedure | 第二审人民法院 | 参照第一审程序的规定进行审判 | high | 这是程序准用规范；“除本章已有规定以外”应进入例外，动作去条号并保留二审案件条件。 |
| 22 | `criminal-procedure-law-2018-a243-p0-root-819` | 243 | corrected | duty | 第二审人民法院 | 审结受理的上诉、抗诉案件 | high | 补受理案件条件，期限补“以内”，主体明确为第二审人民法院，阶段为裁判。 |
| 23 | `criminal-procedure-law-2018-a243-p0-root-820` | 243 | corrected | permission | 第二审人民法院 | 延长审理期限二个月 | high | 延长权限主体为二审法院；三类案件条件与高院批准/决定条件分列，阶段为二审裁判。 |
| 24 | `criminal-procedure-law-2018-a243-p0-root-821` | 243 | corrected | duty | 第二审人民法院 | 报请最高人民法院批准延长审理期限 | medium | 原动作混入条件；恢复报请批准动作。省略主体按第243条二审法院上下文补足。 |
| 25 | `criminal-procedure-law-2018-a243-p1-root-822` | 243 | corrected | procedure | 最高人民法院 | 决定受理的上诉、抗诉案件的审理期限 | high | 主体应为最高人民法院，动作只保留决定审理期限，条件删除整句自指。 |
| 26 | `criminal-procedure-law-2018-a244-p0-root-823` | 244 | corrected | effect | 未标明 | 确定第二审的判决、裁定和最高人民法院的判决、裁定为终审 | high | 本条是终审法律效果，不是法院行为义务；去条号并以效果规范表达。 |
| 27 | `criminal-procedure-law-2018-a245-p0-root-824` | 245 | confirmed_correct | duty | 公安机关、人民检察院和人民法院 | 妥善保管，以供核查，并制作清单，随案移送 | high | 主体、模态、动作、条件与阶段均符合原文。 |
| 28 | `criminal-procedure-law-2018-a245-p0-root-825` | 245 | corrected | prohibition | 任何单位和个人 | 挪用或者自行处理 | high | 禁止主体漏“单位”；涉案财物条件继承root-824，跨阶段保管禁止保留general。 |
| 29 | `criminal-procedure-law-2018-a245-p0-root-826` | 245 | corrected | duty | 公安机关、人民检察院和人民法院 | 及时返还 | medium | 返还义务主体按同款前三机关上下文补足，不是个人；条件只留被害人合法财产。 |
| 30 | `criminal-procedure-law-2018-a245-p0-root-827` | 245 | corrected | duty | 公安机关、人民检察院和人民法院 | 依照国家有关规定处理 | medium | 处理义务主体按同款前三机关上下文补足；条件去除“对”字并保留物品种类。 |
| 31 | `criminal-procedure-law-2018-a245-p1-root-828` | 245 | corrected | duty | 公安机关、人民检察院和人民法院 | 将作为证据使用的实物随案移送 | medium | 移送主体按第245条上下文补足；动作去除“对不宜移送的”残尾。 |
| 32 | `criminal-procedure-law-2018-a245-p1-root-829` | 245 | corrected | duty | 公安机关、人民检察院和人民法院 | 将不宜移送的实物之清单、照片或者其他证明文件随案移送 | medium | 本句是实物不宜移送时的替代义务；主体补足，条件恢复“不宜移送”，动作对象完整。 |
| 33 | `criminal-procedure-law-2018-a245-p2-root-830` | 245 | confirmed_correct | duty | 人民法院 | 对查封、扣押、冻结的财物及其孳息作出处理 | high | 主体、模态、动作、条件与阶段均符合原文。 |
| 34 | `criminal-procedure-law-2018-a245-p3-root-831` | 245 | corrected | duty | 有关机关 | 根据判决对查封、扣押、冻结的财物及其孳息进行处理 | high | 条件尾部“有关机关”是主体而非条件；实际处理发生在判决生效后，阶段应为执行。 |
| 35 | `criminal-procedure-law-2018-a245-p3-root-832` | 245 | corrected | duty | 有关机关 | 一律上缴国库 | high | “除依法返还被害人以外”须进入例外；动作只保留上缴国库，主体承前为有关机关。 |
| 36 | `criminal-procedure-law-2018-a245-p4-root-833` | 245 | corrected | liability | 司法工作人员 | 贪污、挪用或者私自处理查封、扣押、冻结的财物及其孳息 | high | 主体补“司法”；触发违法行为与刑责后果分离，通用后果不再充当唯一动作。 |
| 37 | `criminal-procedure-law-2018-a245-p4-root-834` | 245 | corrected | liability | 司法工作人员 | 贪污、挪用或者私自处理查封、扣押、冻结的财物及其孳息 | high | 处分主体是司法工作人员；恢复同段违法行为条件并新增“不构成犯罪”分支，去除错误刑责条件。 |
| 38 | `criminal-procedure-law-2018-a246-p0-root-835` | 246 | corrected | power | 最高人民法院 | 核准死刑 | high | “由最高人民法院核准”是核准权配置，不是泛化other；去条号并明确复核阶段。 |
| 39 | `criminal-procedure-law-2018-a247-p0-root-836` | 247 | corrected | duty | 高级人民法院 | 复核后报请最高人民法院核准 | high | “应当由高级人民法院复核后”表明义务主体是高级人民法院；条件拆为案件类型与不上诉。 |
| 40 | `criminal-procedure-law-2018-a247-p0-root-837` | 247 | corrected | permission | 高级人民法院 | 提审或者发回重新审判 | high | 主体明确为高级人民法院；条件去除主体尾巴，保留不同意判处死刑的复核语境。 |
| 41 | `criminal-procedure-law-2018-a247-p1-root-838` | 247 | corrected | duty | 高级人民法院 | 报请最高人民法院核准 | high | 主体为高级人民法院；两类案件以“或者”连接，去掉尾部“都”，避免被误读为并列必要条件。 |
| 42 | `criminal-procedure-law-2018-a248-p0-root-839` | 248 | corrected | power | 高级人民法院 | 核准死刑缓期二年执行的判决 | high | 本条配置高院核准权；“二年”是刑罚种类而非程序时限，阶段为复核。 |
| 43 | `criminal-procedure-law-2018-a249-p0-root-840` | 249 | corrected | duty | 最高人民法院、高级人民法院 | 由审判员三人组成合议庭进行复核 | high | 补复合法院主体，动作明确为组成合议庭复核；两类复核以“或者”连接，阶段由执行改为复核。 |
| 44 | `criminal-procedure-law-2018-a250-p0-root-841` | 250 | corrected | duty | 最高人民法院 | 作出核准或者不核准死刑的裁定 | high | 补复核死刑案件条件，主体明确为最高人民法院，阶段为复核。 |
| 45 | `criminal-procedure-law-2018-a250-p0-root-842` | 250 | corrected | permission | 最高人民法院 | 发回重新审判或者予以改判 | high | 条件去除主体尾巴，保留不核准死刑前提；主体明确为最高人民法院。 |
| 46 | `criminal-procedure-law-2018-a251-p0-root-843` | 251 | corrected | duty | 最高人民法院 | 讯问被告人 | high | 动作误并入下一分句条件；本实例只承载讯问被告人义务，并补复核案件条件。 |
| 47 | `criminal-procedure-law-2018-a251-p0-root-844` | 251 | corrected | duty | 最高人民法院 | 听取辩护律师的意见 | high | 本实例是律师要求时的听取意见义务；补两项条件并继承同一复核语境。 |
| 48 | `criminal-procedure-law-2018-a251-p1-root-845` | 251 | corrected | permission | 最高人民检察院 | 向最高人民法院提出意见 | high | 条件尾部混入主体；主体明确为最高人民检察院，条件只留复核过程中。 |
| 49 | `criminal-procedure-law-2018-a251-p1-root-846` | 251 | corrected | duty | 最高人民法院 | 将死刑复核结果通报最高人民检察院 | high | 原条件错抄上一句“在复核…最高人民检察院”；通报义务应以复核结果作出后为条件。 |
| 50 | `criminal-procedure-law-2018-a252-p0-root-847` | 252 | corrected | right | 当事人及其法定代理人、近亲属 | 向人民法院或者人民检察院提出申诉 | medium | 申诉是诉讼权利；动作去除执行限制残尾。不能停止执行作为申诉效果限制保留在例外字段。 |
| 51 | `criminal-procedure-law-2018-a253-p0-root-848` | 253 | corrected | duty | 人民法院 | 重新审判 | high | 以“有下列情形之一”占位改为明确申诉主体与法定情形条件，阶段为审判监督。 |
| 52 | `criminal-procedure-law-2018-a253-p1-一-849` | 253 | corrected | duty | 人民法院 | 重新审判 | high | 第（一）项是重新审判义务的条件分支；去项号、补法院主体并直接继承主干。 |
| 53 | `criminal-procedure-law-2018-a253-p2-二-850` | 253 | corrected | duty | 人民法院 | 重新审判 | high | 第（二）项原条件截断且动作错置；按原文保留证据缺陷及主要证据矛盾的择一结构，直接继承主干。 |
| 54 | `criminal-procedure-law-2018-a253-p3-三-851` | 253 | corrected | duty | 人民法院 | 重新审判 | high | 第（三）项不是独立程序规则，而是重新审判的法定情形；去项号并继承主干。 |
| 55 | `criminal-procedure-law-2018-a253-p4-四-852` | 253 | corrected | duty | 人民法院 | 重新审判 | high | 第（四）项为重新审判条件分支；补法院主体、去项号并继承主干。 |
| 56 | `criminal-procedure-law-2018-a253-p5-五-853` | 253 | corrected | duty | 人民法院 | 重新审判 | high | 第（五）项为重新审判条件分支；补法院主体、去项号并继承主干。 |
| 57 | `criminal-procedure-law-2018-a254-p0-root-854` | 254 | corrected | duty | 各级人民法院院长 | 提交审判委员会处理 | high | 主体错标为法律；应为各级人民法院院长，条件拆出生效裁判与发现错误。 |
| 58 | `criminal-procedure-law-2018-a254-p1-root-855` | 254 | corrected | power | 最高人民法院、上级人民法院 | 提审或者指令下级人民法院再审 | high | “有权”配置法院监督权力；补复合法院主体，条件去除对象与主体混杂。 |
| 59 | `criminal-procedure-law-2018-a254-p2-root-856` | 254 | corrected | power | 最高人民检察院、上级人民检察院 | 按照审判监督程序向同级人民法院提出抗诉 | high | “有权”配置检察监督权力；补复合检察院主体，条件只留生效裁判和发现错误。 |
| 60 | `criminal-procedure-law-2018-a254-p3-root-857` | 254 | corrected | duty | 接受抗诉的人民法院 | 组成合议庭重新审理 | high | 义务主体错标为人民检察院；应为接受抗诉的人民法院，动作只保留组成合议庭重新审理。 |
| 61 | `criminal-procedure-law-2018-a254-p3-root-858` | 254 | corrected | permission | 接受抗诉的人民法院 | 指令下级人民法院再审 | high | 指令再审权限主体是接受抗诉的法院；补事实不清/证据不足条件并继承抗诉案件语境。 |
| 62 | `criminal-procedure-law-2018-a255-p0-root-859` | 255 | corrected | duty | 上级人民法院 | 指令原审人民法院以外的下级人民法院审理 | high | 主体明确为上级人民法院；条件只留指令再审，动作保留原审法院以外要求。 |
| 63 | `criminal-procedure-law-2018-a255-p0-root-860` | 255 | corrected | permission | 上级人民法院 | 指令原审人民法院审理 | high | 这是原审法院以外原则的例外权限；去尾部“也”，补主体并继承指令再审语境。 |
| 64 | `criminal-procedure-law-2018-a256-p0-root-861` | 256 | corrected | duty | 原审人民法院 | 另行组成合议庭进行审判 | high | 主体明确为原审人民法院，动作补“审判”，阶段为再审。 |
| 65 | `criminal-procedure-law-2018-a256-p0-root-862` | 256 | corrected | duty | 审理再审案件的人民法院 | 依照第一审程序进行审判 | high | 动作去除“所作的判决、裁定”残尾；不错误继承仅适用于原审法院的root-861。 |
| 66 | `criminal-procedure-law-2018-a256-p0-root-863` | 256 | corrected | permission | 上诉权人、抗诉权人 | 对再审作出的判决、裁定提出上诉或者抗诉 | medium | 上诉/抗诉主体不是人民法院；按诉权角色表达，并恢复原一审案件及再审判决前提。 |
| 67 | `criminal-procedure-law-2018-a256-p0-root-864` | 256 | corrected | duty | 审理再审案件的人民法院 | 依照第二审程序进行审判 | high | 动作只保留二审程序审判；终审效果单列consequence，条件保留两类择一案件。 |
| 68 | `criminal-procedure-law-2018-a256-p1-root-865` | 256 | corrected | duty | 同级人民检察院 | 派员出席法庭 | high | 义务主体错标为人民法院；应为同级人民检察院，条件去除主体尾巴。 |
| 69 | `criminal-procedure-law-2018-a257-p0-root-866` | 257 | corrected | power | 人民法院 | 依法决定对被告人采取强制措施 | high | “由人民法院依法决定”是决定权配置；去条号并拆分案件与措施需要条件，阶段为决定。 |
| 70 | `criminal-procedure-law-2018-a257-p0-root-867` | 257 | corrected | power | 人民检察院 | 依法决定对被告人采取强制措施 | high | “由人民检察院依法决定”是决定权配置；去整句自指并保留抗诉再审案件条件。 |
| 71 | `criminal-procedure-law-2018-a257-p1-root-868` | 257 | confirmed_correct | permission | 人民法院 | 决定中止原判决、裁定的执行 | high | 主体、模态、动作、条件与阶段均符合原文。 |
| 72 | `criminal-procedure-law-2018-a258-p0-root-869` | 258 | corrected | duty | 人民法院 | 在作出提审、再审决定之日起三个月以内审结 | high | 动作去除“需要延长期限的”残尾；期限补“以内”，阶段为再审。 |
| 73 | `criminal-procedure-law-2018-a258-p0-root-870` | 258 | corrected | prohibition | 人民法院 | 延长审理期限超过六个月 | high | 六个月是延长后的总上限，不应与三个月并列；动作补“延长审理期限”，条件补“需要延长”。 |
| 74 | `criminal-procedure-law-2018-a258-p1-root-871` | 258 | corrected | procedure | 接受抗诉的人民法院 | 适用前款审理期限 | high | 动作删除整句自指；直接继承前款三个月期限与六个月上限，主体明确为接受抗诉法院。 |
| 75 | `criminal-procedure-law-2018-a258-p1-root-872` | 258 | corrected | duty | 接受抗诉的人民法院 | 自接受抗诉之日起一个月以内作出指令下级人民法院再审的决定 | high | 动作与下级法院期限准用拆开；期限补“以内”，下级法院期限作为consequence并继承前款。 |
| 76 | `criminal-procedure-law-2018-a259-p0-root-873` | 259 | corrected | procedure | 执行机关 | 执行已发生法律效力的判决和裁定 | medium | 去条号，主体按执行编上下文补为执行机关；生效时点进入time_scope，阶段为执行。 |
| 77 | `criminal-procedure-law-2018-a259-p1-root-874` | 259 | corrected | definition | 未标明 | 界定发生法律效力的判决和裁定的范围 | high | 本款是生效裁判范围的定义主干，不是法律主体行为；去“下列”占位并保留范围定义。 |
| 78 | `criminal-procedure-law-2018-a259-p2-一-875` | 259 | corrected | definition | 未标明 | 认定为发生法律效力的判决和裁定 | high | 第（一）项是生效裁判定义分支；去项号并直接继承定义主干。 |
| 79 | `criminal-procedure-law-2018-a259-p3-二-876` | 259 | corrected | definition | 未标明 | 认定为发生法律效力的判决和裁定 | high | 第（二）项是生效裁判定义分支；去项号并直接继承定义主干。 |
| 80 | `criminal-procedure-law-2018-a259-p4-三-877` | 259 | corrected | definition | 未标明 | 认定为发生法律效力的判决和裁定 | high | 第（三）项是生效裁判定义分支；两类判决以“或者”连接，“二年”为刑罚种类不是程序时限。 |
| 81 | `criminal-procedure-law-2018-a260-p0-root-878` | 260 | corrected | duty | 第一审人民法院 | 立即释放 | medium | 条件拆分判决类型、在押和宣判后；主体按条文明确为第一审人民法院，阶段为执行。 |
| 82 | `criminal-procedure-law-2018-a261-p0-root-879` | 261 | corrected | duty | 最高人民法院院长 | 签发执行死刑的命令 | high | 义务主体是最高人民法院院长而非泛称法院；条件补“或者”，动作明确签发命令。 |
| 83 | `criminal-procedure-law-2018-a261-p1-root-880` | 261 | corrected | duty | 执行机关、高级人民法院 | 提出书面意见，报请高级人民法院裁定减刑 | high | 主体错标为人民法院；减刑程序涉及执行机关提出意见和高级人民法院裁定，补复合主体并拆条件。 |
| 84 | `criminal-procedure-law-2018-a261-p1-root-881` | 261 | corrected | duty | 高级人民法院 | 报请最高人民法院核准执行死刑 | high | 主体明确为高级人民法院；动作去“执行死刑的”残尾，阶段为核准复核。 |
| 85 | `criminal-procedure-law-2018-a261-p1-root-882` | 261 | corrected | procedure | 高级人民法院 | 重新计算死刑缓期执行期间，并报最高人民法院备案 | high | 动作去除条件整句；主体按同款上下文补为高级人民法院，保留重算期间与备案复合程序。 |
| 86 | `criminal-procedure-law-2018-a262-p0-root-883` | 262 | corrected | duty | 下级人民法院 | 交付执行死刑 | high | 主体明确为下级人民法院；期限补“以内”，交付执行阶段应为执行而非服务。 |
| 87 | `criminal-procedure-law-2018-a262-p0-root-884` | 262 | corrected | duty | 下级人民法院 | 停止执行，立即报告最高人民法院，由最高人民法院作出裁定 | high | “但是”标记的是七日交付义务的例外；整句不应成为自身例外。主体为下级法院，阶段为执行。 |
| 88 | `criminal-procedure-law-2018-a262-p1-一-885` | 262 | corrected | duty | 下级人民法院 | 停止执行，立即报告最高人民法院，由最高人民法院作出裁定 | high | 第（一）项是停止执行义务分支；去项号并直接继承root-884。 |
| 89 | `criminal-procedure-law-2018-a262-p2-二-886` | 262 | corrected | duty | 下级人民法院 | 停止执行，立即报告最高人民法院，由最高人民法院作出裁定 | high | 第（二）项是停止执行义务分支；去项号、保留可能改判条件并直接继承主干。 |
| 90 | `criminal-procedure-law-2018-a262-p3-三-887` | 262 | corrected | duty | 下级人民法院 | 停止执行，立即报告最高人民法院，由最高人民法院作出裁定 | high | 第（三）项是停止执行义务分支；去项号并直接继承主干。 |
| 91 | `criminal-procedure-law-2018-a262-p4-root-888` | 262 | corrected | duty | 下级人民法院 | 报请最高人民法院院长再签发执行死刑的命令 | high | 原继承错指第三项怀孕；本句只涉及第一、二项，改为直接继承885、886，动作去“才能执行”残尾。 |
| 92 | `criminal-procedure-law-2018-a262-p4-root-889` | 262 | corrected | duty | 下级人民法院 | 报请最高人民法院依法改判 | high | 补回对前款第三项（怀孕）的实际继承；主体明确为下级人民法院。 |
| 93 | `criminal-procedure-law-2018-a263-p0-root-890` | 263 | confirmed_correct | duty | 人民法院 | 通知同级人民检察院派员临场监督 | high | 主体、模态、动作、条件与阶段均符合原文。 |
| 94 | `criminal-procedure-law-2018-a263-p1-root-891` | 263 | corrected | procedure | 执行机关 | 采用枪决或者注射等方法执行死刑 | medium | 执行方法条不是泛化other；条件错抄上一款通知义务，改回执行死刑语境，主体按执行编上下文补足。 |
| 95 | `criminal-procedure-law-2018-a263-p2-root-892` | 263 | corrected | permission | 执行机关 | 在刑场或者指定的羁押场所内执行死刑 | medium | 执行地点权限不是一般法院通知义务；条件改为执行死刑，主体按执行编上下文补足。 |
| 96 | `criminal-procedure-law-2018-a263-p3-root-893` | 263 | corrected | duty | 指挥执行的审判人员 | 验明正身，讯问有无遗言、信札，然后交付执行人员执行死刑 | high | 主体补为指挥执行的审判人员；条件去除主体尾巴，阶段为死刑执行。 |
| 97 | `criminal-procedure-law-2018-a263-p3-root-894` | 263 | corrected | duty | 指挥执行的审判人员 | 暂停执行，报请最高人民法院裁定 | high | 主体补为指挥执行的审判人员；动作与条件分离，阶段为执行。 |
| 98 | `criminal-procedure-law-2018-a263-p4-root-895` | 263 | corrected | duty | 交付执行的人民法院 | 公布执行死刑 | medium | 公布义务主体按死刑执行程序补为交付执行法院；原条件错抄上一句发现错误。 |
| 99 | `criminal-procedure-law-2018-a263-p4-root-896` | 263 | corrected | prohibition | 交付执行的人民法院 | 示众 | medium | 禁止示众主体按执行程序补为交付执行法院；原条件错抄上一句发现错误。 |
| 100 | `criminal-procedure-law-2018-a263-p5-root-897` | 263 | corrected | duty | 在场书记员 | 写成笔录 | high | 主体补为在场书记员；条件去除主体尾巴，只留执行死刑后。 |

## 八、校验与写入边界

- 输入校验：100行、100个唯一norm_id；100/100 inventory匹配；100/100 quote为对应normalized条文连续子串；100/100 span切片与quote一致；100/100 quote_sha256一致。
- 输出校验：100行、100个唯一norm_id；每条含norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url；96条corrected的模板与适用性完整，4条confirmed的修正对象为null。
- 本轮只写 [norm-c148.jsonl](<reviews/round2/norm-review/results/norm-c148.jsonl>) 与本报告，未修改 inventory、黄金集、normalized、源码或 Lean 文件。
