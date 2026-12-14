# norm-c260 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c260.jsonl` 全部 **100** 个实例，norm_id 唯一、无缺漏。
- 文档分布：《中华人民共和国个人所得税法》（individual-income-tax-law-2018）52条，《中华人民共和国劳动合同法》（labor-contract-law-2012）48条。
- 原文依据：`data/normalized/individual-income-tax-law-2018.json` 与 `data/normalized/labor-contract-law-2012.json`；100/100 原引文与对应条文及 inventory span 逐字一致。
- 语义基线：`data/semantic/inventory_v2.json` 中对应100条实例，逐项核对 template、applicability、span、inherited_from 与 table。
- 交叉材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。major报告关于责任主体/触发条件及立法法第111条的原则已用于避免对象冒充主体、条件丢失和残片动作；本片不含第80—95条赔偿责任或立法法第111条。碎片报告明确个税表注1应恢复为定义、注2应恢复为规范；当前 inventory 仅将8个表标题/表头作为结构噪声隔离，本片17个表格相关实例中15个为表注/税率规范、2个为闭括号噪声。
- 官方法源：[个人所得税法](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf724bd0609)、[劳动合同法](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf74d7106b3)。本轮以 normalized 版本为准，未以其他版本替换条文。

## 2. 结论汇总

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 5 |
| corrected | 92 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度分布：high=97，medium=3，low=0。

### 关键发现

1. **主体纠偏**：个税第11—16条多处把义务主体写成‘个人’或‘部门’，已分别改为居民个人、非居民个人、扣缴义务人、税务机关、登记机构及完整部门清单；劳动合同法第4、6、10、14、17条纠正工会、双方义务主体及定义主体。
2. **模态与阶段**：个税计算、授权立法、施行日期、手续费效果分别使用 procedure/power/effect；劳动合同法生效、劳动关系建立和视为订立使用 effect/procedure，民主协商与公示使用 pre_decision。
3. **条件、例外与期间**：清除第10条第二款沿用第七项、第11条办法沿用汇算条件、劳动合同法第4/17条串行污染条件；第14条但书进入 exceptions；所有次年、次月、月度/季度终了后起算点均补全。
4. **拆分/合并/拒绝**：个税第11条第二款、第12条两款及第18条提出拆分建议；第11条‘不得拒绝’与两个孤立闭括号共拒绝3条，分别并入 root-78、root-107、root-109。
5. **表格与引文**：15个表注/税率行均补正表一/表二 section，2个孤立闭括号拒绝；两条表注引文吸收闭括号。税率行动作不再混入级数，条件保留所得类型与区间，并分别继承表注1或表二注释的‘全年应纳税所得额’定义。
6. **专家报告对应**：本片未直接覆盖 major-defects 的个案，但复现同类‘对象/法源作主体、条件污染、动作整句化、阶段关键词误判’；skipped-fragments 对个税表注的恢复要求已落实。

## 3. 需工程修复清单

- **条件状态机**：禁止把上一列表项条件无差别继承到下一款/下一独立句；重点回归个税第10条第二款、第11条办法句、劳动合同法第4条第三款、第17条各项。
- **主体复合与角色**：完整保留‘公安、人民银行、金融监督管理等相关部门’、‘用人单位与劳动者’、‘工会或者职工’等复合主体；不得用对象（个人/劳动者/法律）替代义务主体。
- **动作残片**：清除条号、注号、项号及下一主体尾巴；禁止以‘拒绝’‘予以扣除’‘具备以下条款’等缺少对象的动作独立成例。
- **期间抽取**：time_scope 应保留完整相对起算点，如‘取得所得的次年三月一日至六月三十日内’‘次月十五日内’，不能只抽取数字。
- **表格作用域**：税率行必须保存 section=表一/表二；表头、标题可隔离，但表注与税率行不得拒绝。闭括号应并入表注引文。
- **拆分**：对同句复合规范建立拆分机制，至少覆盖个税第11条第二款（代扣代缴/不办理汇算）、第12条（按年计算/申报预缴/汇算）、第18条（规范制定/备案）。

## 4. 需仲裁清单

- `individual-income-tax-law-2018-a16-p0-root-99`：外币所得折算缴税义务主体原文未明示，本稿保守保留‘未标明’；如建模组允许从上文税务语境推断，可改为‘纳税人’。
- `individual-income-tax-law-2018-a17-p0-root-100`：第17条未明示付款机关。本稿以扣缴义务人作为手续费法律效果的受益主体，不把付款机关臆造为税务机关。
- `individual-income-tax-law-2018-a20-p0-root-103`：第20条是征收管理法适用指引，未列单一行为主体；本稿保留‘未标明’。
- 复合规范的一行表示与后续拆分数量需首席复核确定；本稿已在 corrected_template 中给出可落地主规范，并在 split_note 中保留拆分建议。

## 5. 逐条覆盖索引

| # | norm_id | 判定 | 置信度 | 核心证据/处理 |
|---:|---|---|---|---|
| 1 | `individual-income-tax-law-2018-a10-p6-六-71` | corrected | high | 第十条主干规定纳税人申报义务，本项只是第六种触发情形；原other、个人主体及整句复述条件不能独立表达义务。改为继承root-65的duty，主体为纳税人，并保留非居民个人两处以上工资薪金情形。 |
| 2 | `individual-income-tax-law-2018-a10-p7-七-72` | corrected | high | 本项是第十条申报义务的兜底触发情形；国务院是规定机关，不是申报义务主体。改为继承root-65，主体纳税人，条件保留国务院规定的其他情形。 |
| 3 | `individual-income-tax-law-2018-a10-p8-root-73` | corrected | high | 原条件错误沿用第七项‘国务院规定的其他情形’，与第二款扣缴申报义务无关。删除污染条件；主体、义务动作和一般阶段保留。 |
| 4 | `individual-income-tax-law-2018-a11-p0-root-74` | corrected | high | 这是综合所得按年计税的计算规则，不是泛化other；主体应为居民个人，动作应去除条号，并补入所得类型与按年计算期间。 |
| 5 | `individual-income-tax-law-2018-a11-p0-root-75` | corrected | high | ‘由扣缴义务人……预扣预缴’设定法定扣缴程序义务，原other不准；动作应去掉整句条件，补入综合所得语境及扣缴义务人存在条件。 |
| 6 | `individual-income-tax-law-2018-a11-p0-root-76` | corrected | high | 汇算清缴义务主体是居民个人，不是扣缴义务人；应承接综合所得语境，时间范围须完整保留次年三月一日至六月三十日。 |
| 7 | `individual-income-tax-law-2018-a11-p0-root-77` | corrected | high | 本条授予国务院税务主管部门制定预扣预缴办法的规范制定权，不是other，也不能泛化为国务院；原‘需要办理汇算清缴’条件与本办法无关。 |
| 8 | `individual-income-tax-law-2018-a11-p1-root-78` | corrected | high | 原动作‘按照规定予以扣除’缺少扣除对象，条件把主体杂入。应明确扣除专项附加扣除，并将信息提供与按月预扣分别列为条件。 |
| 9 | `individual-income-tax-law-2018-a11-p1-root-79` | rejected | high | 与root-78同span的‘不得拒绝’只是扣除义务的同义强调，不能形成对象完整的独立禁止规范；并入root-78，避免虚假模态重复。 |
| 10 | `individual-income-tax-law-2018-a11-p2-root-80` | corrected | high | 主规范是扣缴义务人的代扣代缴义务，原other/个人/整句动作均不准；所得类型与存在扣缴义务人应进入条件。 |
| 11 | `individual-income-tax-law-2018-a12-p0-root-81` | corrected | high | 这是经营所得预缴申报义务，不是仅因‘报送’而成立的程序描述；动作应去条号并完整保留申报和预缴，时间范围应含月度或季度终了后。 |
| 12 | `individual-income-tax-law-2018-a12-p0-root-82` | corrected | high | 本句承接经营所得申报义务，主体应继承纳税人；动作不应复述时间，时间范围须完整保留次年三月三十一日前。 |
| 13 | `individual-income-tax-law-2018-a12-p1-root-83` | corrected | high | 主规范是扣缴义务人的代扣代缴义务，原other/纳税人/整句动作混淆了计算规则与扣缴义务；应拆分计算与扣缴两层。 |
| 14 | `individual-income-tax-law-2018-a13-p0-root-84` | corrected | high | 原主体、动作、条件及execution阶段正确，但time_scope仅‘十五日’丢失次月起算点，故补全。 |
| 15 | `individual-income-tax-law-2018-a13-p1-root-85` | corrected | high | 原条件尾部杂入主体‘纳税人’，时间范围仅‘六月|三十日’丢失次年及起算关系；补正条件与完整期间。 |
| 16 | `individual-income-tax-law-2018-a13-p1-root-86` | corrected | high | 本条是通知后的缴税义务，不是service阶段；条件应去除主体尾巴，动作和time_scope应明确依照通知期限。 |
| 17 | `individual-income-tax-law-2018-a13-p2-root-87` | corrected | high | 主体应是居民个人而非泛称个人；本项为申报纳税义务，阶段应为execution，期间应完整保留。 |
| 18 | `individual-income-tax-law-2018-a13-p3-root-88` | corrected | high | 主体应明确为非居民个人；本项为申报纳税义务而非service，期间应保留次月起算点。 |
| 19 | `individual-income-tax-law-2018-a13-p4-root-89` | corrected | high | 原主体、动作和条件正确，但stage=service不符合税款清算义务，且遗漏‘注销中国户籍前’期间。 |
| 20 | `individual-income-tax-law-2018-a14-p0-root-90` | corrected | high | 缴纳入库和报送申报表属于征收执行义务，原general阶段过泛；条件应去除‘的税款’残尾，时间范围保留次月。 |
| 21 | `individual-income-tax-law-2018-a14-p1-root-91` | corrected | high | 退税办理主体是税务机关，不是纳税人；动作应去除申请情形和审核条件的整句复述，分别保留为适用条件。 |
| 22 | `individual-income-tax-law-2018-a15-p0-root-92` | corrected | high | 原actor=部门过度泛化，应保留条文列明的公安、人民银行、金融监督管理等相关部门；义务动作正确。 |
| 23 | `individual-income-tax-law-2018-a15-p0-root-93` | corrected | high | 原actor=部门丢失法定职责主体范围，应完整保留九类相关部门；提供信息义务及动作正确。 |
| 24 | `individual-income-tax-law-2018-a15-p1-root-94` | corrected | high | 本条是税务机关的核验职责，不是个人义务；原动作还混入下一主体‘登记机构办理转移登记时’，应截断并改为investigation。 |
| 25 | `individual-income-tax-law-2018-a15-p1-root-95` | corrected | high | 本条是登记机构的查验义务，不是个人义务；应承接不动产转让语境并保留办理转移登记时点。 |
| 26 | `individual-income-tax-law-2018-a15-p1-root-96` | corrected | high | 本条义务主体是市场主体登记机关，不是个人；条件应去除主体尾巴，保留股权转让变更登记语境。 |
| 27 | `individual-income-tax-law-2018-a15-p2-root-97` | corrected | high | ‘应当依法’由条文本段隐含的法定职责表达为duty较other准确；动作应保留完整，不再把整句复述为条件。 |
| 28 | `individual-income-tax-law-2018-a16-p0-root-98` | corrected | high | 本条是所得计算单位的定义性规则，不是other；动作应去除条号并明确人民币计算单位，主体未明示可保留未标明。 |
| 29 | `individual-income-tax-law-2018-a16-p0-root-99` | corrected | medium | 原procedure不能体现强制折算缴税义务；动作应完整，条件只保留外币所得，继承root-98的人民币计算单位语境。原文未明示义务人，保留未标明。 |
| 30 | `individual-income-tax-law-2018-a17-p0-root-100` | corrected | medium | 本条是扣缴义务人取得手续费的法律效果，不是程序；扣缴义务人是权利受益人，原文未明示付款机关，故不臆造付款主体。 |
| 31 | `individual-income-tax-law-2018-a18-p0-root-101` | corrected | high | 本条核心是授权国务院规定开征、减征、停征及具体办法，原procedure/个人均不准；动作应去条号并保留备案要求。 |
| 32 | `individual-income-tax-law-2018-a19-p0-root-102` | corrected | high | 这是法律责任转致规范，不是程序；主体应保留纳税人、扣缴义务人、税务机关及其工作人员全体，触发条件为违反本法，后果进入consequence。 |
| 33 | `individual-income-tax-law-2018-a20-p0-root-103` | corrected | medium | 本条是征收管理法的适用/执行指引，不是个人义务；原文未明示单一行为主体，保留未标明，动作应去条号并明确两部法源。 |
| 34 | `individual-income-tax-law-2018-a21-p0-root-104` | corrected | high | 本条是国务院制定实施条例的授权规范，应为power而非other；动作应去除条号，条件为空。 |
| 35 | `individual-income-tax-law-2018-a22-p0-root-105` | corrected | high | 这是法律施行日期法律效果，不是other；动作应去除条号，并把‘自公布之日起’写入time_scope。 |
| 36 | `individual-income-tax-law-2018-a22-p26-root-106` | corrected | high | 表注1定义综合所得税率表的‘全年应纳税所得额’，主体应限定居民个人；定义内容不应复述为条件，并补入表一section元数据。skipped-fragments报告亦明确本注应恢复为定义。 |
| 37 | `individual-income-tax-law-2018-a22-p27-root-107` | corrected | high | 表注2是非居民个人按月换算计税规则，不是泛化个人程序；条件应保留四类所得，动作去除注号，补入表一section，并把右括号并入完整引文。 |
| 38 | `individual-income-tax-law-2018-a22-p27-root-108` | rejected | high | 仅含闭括号‘）’，是表注2的标点结构噪声，不是独立规范；并入root-107的完整引文。 |
| 39 | `individual-income-tax-law-2018-a22-p47-root-109` | corrected | high | 表注定义经营所得税率表的‘全年应纳税所得额’，不是个人条件；定义内容不应复述为条件，补入表二section，并把右括号并入完整引文。 |
| 40 | `individual-income-tax-law-2018-a22-p47-root-110` | rejected | high | 仅含闭括号‘）’，是表注的标点结构噪声，不是独立规范；并入root-109的完整引文。 |
| 41 | `individual-income-tax-law-2018-a22-row-111` | corrected | high | 税率表一第1行是综合所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入居民个人、所得区间、3%税率，并继承表注1的应纳税所得额定义。 |
| 42 | `individual-income-tax-law-2018-a22-row-112` | corrected | high | 税率表一第2行是综合所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入居民个人、所得区间、10%税率，并继承表注1的应纳税所得额定义。 |
| 43 | `individual-income-tax-law-2018-a22-row-113` | corrected | high | 税率表一第3行是综合所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入居民个人、所得区间、20%税率，并继承表注1的应纳税所得额定义。 |
| 44 | `individual-income-tax-law-2018-a22-row-114` | corrected | high | 税率表一第4行是综合所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入居民个人、所得区间、25%税率，并继承表注1的应纳税所得额定义。 |
| 45 | `individual-income-tax-law-2018-a22-row-115` | corrected | high | 税率表一第5行是综合所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入居民个人、所得区间、30%税率，并继承表注1的应纳税所得额定义。 |
| 46 | `individual-income-tax-law-2018-a22-row-116` | corrected | high | 税率表一第6行是综合所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入居民个人、所得区间、35%税率，并继承表注1的应纳税所得额定义。 |
| 47 | `individual-income-tax-law-2018-a22-row-117` | corrected | high | 税率表一第7行是综合所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入居民个人、所得区间、45%税率，并继承表注1的应纳税所得额定义。 |
| 48 | `individual-income-tax-law-2018-a22-row-118` | corrected | high | 税率表二第1行是经营所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入纳税人、经营所得、所得区间、5%税率，并继承表注的应纳税所得额定义。 |
| 49 | `individual-income-tax-law-2018-a22-row-119` | corrected | high | 税率表二第2行是经营所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入纳税人、经营所得、所得区间、10%税率，并继承表注的应纳税所得额定义。 |
| 50 | `individual-income-tax-law-2018-a22-row-120` | corrected | high | 税率表二第3行是经营所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入纳税人、经营所得、所得区间、20%税率，并继承表注的应纳税所得额定义。 |
| 51 | `individual-income-tax-law-2018-a22-row-121` | corrected | high | 税率表二第4行是经营所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入纳税人、经营所得、所得区间、30%税率，并继承表注的应纳税所得额定义。 |
| 52 | `individual-income-tax-law-2018-a22-row-122` | corrected | high | 税率表二第5行是经营所得超额累进税率法律效果；原action_key混入级数，条件为空且section丢失。补入纳税人、经营所得、所得区间、35%税率，并继承表注的应纳税所得额定义。 |
| 53 | `labor-contract-law-2012-a1-p0-root-1` | corrected | high | 立法目的规范不是由劳动合同当事人实施的行为，原actor=当事人不当；目的内容应留在动作，删除条号和整句复述条件，主体保留未标明。 |
| 54 | `labor-contract-law-2012-a2-p0-root-2` | corrected | high | 本条是劳动合同法的适用范围规范，不是执行程序；主体应概括为依法定义的用人单位与劳动者，动作去除条号，阶段覆盖合同全周期而非仅execution。 |
| 55 | `labor-contract-law-2012-a2-p1-root-3` | corrected | high | 本条是第二款的适用延伸，不是程序；原actor=国家过度泛化，应保留完整复合主体，阶段应为一般适用而非execution。 |
| 56 | `labor-contract-law-2012-a3-p0-root-4` | corrected | high | 订立劳动合同的双方是原则义务主体，原未标明过保守；动作正确，补入订立劳动合同的适用条件。 |
| 57 | `labor-contract-law-2012-a3-p1-root-5` | corrected | high | 原主体和动作正确，但条件把‘具有约束力’及主体尾巴杂入；应精简为劳动合同依法订立，明确约束力是履行义务的基础。 |
| 58 | `labor-contract-law-2012-a4-p0-root-6` | corrected | high | 原duty、主体和动作正确；建立完善规章制度属于持续性内部治理，general比execution更能覆盖其适用范围。 |
| 59 | `labor-contract-law-2012-a4-p1-root-7` | corrected | high | 这是涉及劳动者切身利益规则制定中的民主讨论协商义务，主体、动作和触发条件正确；阶段应为pre_decision而非execution。 |
| 60 | `labor-contract-law-2012-a4-p2-root-8` | corrected | high | 有权提出并协商修改完善的主体是工会或者职工，不是用人单位；动作应补明修改完善对象，阶段保留实施过程。 |
| 61 | `labor-contract-law-2012-a4-p3-root-9` | corrected | high | 原主体和动作正确，但条件错误继承上一款‘工会或者职工认为不适当’；本款无此前提，应删除污染条件，保留公示或告知义务。 |
| 62 | `labor-contract-law-2012-a5-p0-root-10` | corrected | high | 这是三方主体共同承担的机制建设职责，不是other；actor=政府丢失工会和企业方面代表，动作应去条号并不再整句复述为条件。 |
| 63 | `labor-contract-law-2012-a6-p0-root-11` | corrected | high | 原文主体明确为工会，原未标明不当；帮助指导、建立协商机制及维护权益动作完整，属于一般性职责。 |
| 64 | `labor-contract-law-2012-a7-p0-root-12` | corrected | high | 本条是用工事实发生劳动关系建立的法律效果，不是other；主体为劳动关系双方，动作去除条号并明确自用工之日起。 |
| 65 | `labor-contract-law-2012-a7-p0-root-13` | confirmed_correct | high | 用人单位建立职工名册备查的义务：duty、主体、动作、general阶段、无条件与例外及引文均正确。 |
| 66 | `labor-contract-law-2012-a8-p0-root-14` | confirmed_correct | high | 用人单位招用劳动者时的如实告知义务：duty、主体、动作、招用条件、pre_decision阶段及引文均正确。 |
| 67 | `labor-contract-law-2012-a8-p0-root-15` | corrected | high | 用人单位了解相关情况的权利主体和模态正确；原动作尾部混入下一主体‘劳动者’，应截断。 |
| 68 | `labor-contract-law-2012-a8-p0-root-16` | corrected | high | 劳动者如实说明义务的主体和模态正确，但动作‘如实说明’缺少对象；应承接用人单位的了解权，补明说明与劳动合同直接相关的基本情况。 |
| 69 | `labor-contract-law-2012-a9-p0-root-17` | corrected | high | 原禁止主体和动作正确，但遗漏‘用人单位招用劳动者’条件，且general阶段过泛；应限定招用情形。 |
| 70 | `labor-contract-law-2012-a9-p0-root-18` | corrected | high | 原禁止主体和动作正确，但遗漏招用条件，阶段应为pre_decision；与root-17是同条并列禁止，不相互继承。 |
| 71 | `labor-contract-law-2012-a10-p0-root-19` | corrected | high | 建立劳动关系后订立书面合同是双方义务，原未标明不当；动作正确，补入建立劳动关系条件。 |
| 72 | `labor-contract-law-2012-a10-p1-root-20` | corrected | high | 原duty、动作、条件和继承正确，但主体未标明且time_scope遗漏‘自用工之日起’起算点；补正主体与完整期间。 |
| 73 | `labor-contract-law-2012-a10-p2-root-21` | corrected | high | 本条是用工前订立合同情况下的劳动关系成立时点法律效果，不是other；动作应去除整句复述，主体为双方。 |
| 74 | `labor-contract-law-2012-a11-p0-root-22` | corrected | high | 本条是劳动报酬约定不明时按集体合同标准执行的确定规则；原动作整句化、条件复述效果，应保留触发事实并由用人单位执行。 |
| 75 | `labor-contract-law-2012-a11-p0-root-23` | corrected | high | 本条是root-22的兜底规则，不是other；应继承报酬约定不明及新招用工语境，主体用人单位，动作明确实行同工同酬。 |
| 76 | `labor-contract-law-2012-a12-p0-root-24` | corrected | high | 本条是劳动合同法定分类定义，不是other；动作应去除条号，分类内容不应复述为条件，主体未明示。 |
| 77 | `labor-contract-law-2012-a13-p0-root-25` | corrected | high | 定义规范的行为主体不是用人单位；原actor不当、动作含条号、定义内容复述为条件。保留未标明并清理字段。 |
| 78 | `labor-contract-law-2012-a13-p1-root-26` | confirmed_correct | high | 双方协商一致订立固定期限劳动合同的许可：permission、复合主体、动作、协商一致条件、general阶段及引文均正确。 |
| 79 | `labor-contract-law-2012-a14-p0-root-27` | corrected | high | 定义规范不是由用人单位实施；动作应去除条号，定义内容不应复述为条件，主体保留未标明。 |
| 80 | `labor-contract-law-2012-a14-p1-root-28` | confirmed_correct | high | 双方协商一致订立无固定期限劳动合同的许可：permission、复合主体、动作、协商一致条件、general阶段及引文均正确。 |
| 81 | `labor-contract-law-2012-a14-p1-root-29` | corrected | high | 强制订立无固定期限劳动合同的义务主体是用人单位，不是劳动者；应完整保留劳动者提出/同意条件，并把但书纳入exceptions。 |
| 82 | `labor-contract-law-2012-a14-p2-一-30` | corrected | high | 本项是root-29义务的适用情形，不是独立other；应继承用人单位义务和但书，主体不能写成劳动者，动作补全并保留十年条件。 |
| 83 | `labor-contract-law-2012-a14-p3-二-31` | corrected | high | 本项是root-29义务的适用情形；主体应继承用人单位，动作补全，保留改制/初次实行、连续工龄与退休年龄双要件及但书。 |
| 84 | `labor-contract-law-2012-a14-p4-三-32` | corrected | high | 本项是root-29义务的适用情形；应继承用人单位义务和但书，保留连续二次固定期限合同、无除外解除情形及续订三要件。 |
| 85 | `labor-contract-law-2012-a14-p5-root-33` | corrected | high | 本条是满一年未订书面合同的法定视为效果，不是other；动作应提取法律效果，触发事实进入条件，主体为双方。 |
| 86 | `labor-contract-law-2012-a15-p0-root-34` | corrected | high | 定义规范不是由用人单位实施；动作应去除条号，定义内容不应复述为条件，主体保留未标明。 |
| 87 | `labor-contract-law-2012-a15-p1-root-35` | confirmed_correct | high | 双方协商一致订立以完成一定工作任务为期限劳动合同的许可：permission、复合主体、动作、协商一致条件、general阶段及引文均正确。 |
| 88 | `labor-contract-law-2012-a16-p0-root-36` | corrected | high | 本条是劳动合同生效要件程序，不是other；主体应包含双方，动作去除条号并把协商一致、签字盖章拆为条件。 |
| 89 | `labor-contract-law-2012-a16-p1-root-37` | corrected | high | 各执一份是双方义务，原actor仅用人单位且条件错误继承生效规则；动作应明确各执一份，删除无关条件。 |
| 90 | `labor-contract-law-2012-a17-p0-root-38` | corrected | high | 具备必备条款是合同双方义务，原未标明不当；动作应避免孤立‘具备以下条款’，明确对象为法定必备条款。 |
| 91 | `labor-contract-law-2012-a17-p1-一-39` | corrected | high | 本项是root-38必备条款义务的内容实例，不是other；主体应继承用人单位与劳动者，动作去除项号并明确载明义务，删除错误或整句复述条件。 |
| 92 | `labor-contract-law-2012-a17-p2-二-40` | corrected | high | 本项是root-38必备条款义务的内容实例，不是other；主体应继承用人单位与劳动者，动作去除项号并明确载明义务，删除错误或整句复述条件。 |
| 93 | `labor-contract-law-2012-a17-p3-三-41` | corrected | high | 本项是root-38必备条款义务的内容实例，不是other；主体应继承用人单位与劳动者，动作去除项号并明确载明义务，删除错误或整句复述条件。 |
| 94 | `labor-contract-law-2012-a17-p4-四-42` | corrected | high | 本项是root-38必备条款义务的内容实例，不是other；主体应继承用人单位与劳动者，动作去除项号并明确载明义务，删除错误或整句复述条件。 |
| 95 | `labor-contract-law-2012-a17-p5-五-43` | corrected | high | 本项是root-38必备条款义务的内容实例，不是other；主体应继承用人单位与劳动者，动作去除项号并明确载明义务，删除错误或整句复述条件。 |
| 96 | `labor-contract-law-2012-a17-p6-六-44` | corrected | high | 本项是root-38必备条款义务的内容实例，不是other；主体应继承用人单位与劳动者，动作去除项号并明确载明义务，删除错误或整句复述条件。 |
| 97 | `labor-contract-law-2012-a17-p7-七-45` | corrected | high | 本项是root-38必备条款义务的内容实例，不是other；主体应继承用人单位与劳动者，动作去除项号并明确载明义务，删除错误或整句复述条件。 |
| 98 | `labor-contract-law-2012-a17-p8-八-46` | corrected | high | 本项是root-38必备条款义务的内容实例，不是other；主体应继承用人单位与劳动者，动作去除项号并明确载明义务，删除错误或整句复述条件。 |
| 99 | `labor-contract-law-2012-a17-p9-九-47` | corrected | high | 本项是必备条款义务的内容实例，不是法律主体的duty；应继承root-38，主体为用人单位与劳动者，条件保留法律、法规的纳入要求，删除第八项污染条件。 |
| 100 | `labor-contract-law-2012-a17-p10-root-48` | corrected | high | 原permission、主体和动作正确；条件应去除主体尾巴，‘前款’要求继承root-38的必备条款框架。 |

## 6. 保护性校验

- JSONL 共 100 行，norm_id 与输入100/100一致且顺序一致；全部具有 required 字段。
- corrected=92 行均含完整 corrected_template 与 corrected_applicability；confirmed_correct/rejected 的修正对象为 null。
- corrected_quote 非空 2 行：individual-income-tax-law-2018-a22-p27-root-107, individual-income-tax-law-2018-a22-p47-root-109；均为对应 normalized 条文的连续原文。
- rejected=3 行，均给出 merge_into；confirmed_correct=5 行。
- corrected_table 非空 15 行，覆盖表注与12个税率行；section 分别为表一/表二。
- 仅写入本报告与 `results/norm-c260.jsonl`；未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。
