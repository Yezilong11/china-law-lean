# norm-c177 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c177.jsonl` 全部 **100** 个实例，覆盖《中华人民共和国中医药法》第29—63条（73条实例）与《中华人民共和国环境保护税法》第1—11条中本切片所含实例（27条实例）。
- 原文依据：逐条读取 `data/normalized/external-audit-2c909fdd678bf17901678bf8382809ab.json` 与 `data/normalized/external-audit-6bae366fd9f94fbf9450c48a68bfc68a.json`。程序校验确认 **100/100 quote 与 inventory span 及 normalized 条文逐字一致**，因此所有 `corrected_quote` 均为 null。
- 库存核对：逐条比对 `data/semantic/inventory_v2.json` 的 template、applicability、span、inherited_from、table；compact 切片与 inventory 的对应字段 **0 处不一致**。100条均为 `region=main`、`table={}`。
- 专家意见：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。major 两项缺陷不直接涉及本切片，但沿用其“责任主体不得由执法/规制对象替代、动作不得为条号或整句残片、触发条件不得丢失、条件与后果分离”的口径。skipped-fragments 中中医药法无隔离碎片；环境保护税法319个隔离碎片均在附表附录，不在本切片第1—11条正文范围，故本切片无需恢复 skipped fragment 或重建 table。
- 版本边界：仅复核仓内 normalized 版本。中医药法第60条仍引用《执业医师法》，本报告不把后续法律名称或内容倒灌入该版本。
- 官方来源：全国人大法律法规数据库 [中医药法](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf8382809ab)、[环境保护税法](https://flk.npc.gov.cn/detail?id=6bae366fd9f94fbf9450c48a68bfc68a)。

## 二、判定口径

1. **模态**：鼓励/支持/发展/建立等国家政策保留 `other`；“可以”为 `permission`；“由某机关制定”为 `power`；“享有权利”为 `right`；“是/所称/是指”为 `definition`；施行日期为 `effect`；责令改正视程序性质保留 `procedure`，罚款、吊证、停产、假药处罚等记 `penalty`，处分/民事/刑事责任记 `liability`。
2. **主体**：责任规范记录违法/责任主体，不把处罚机关、法律依据或规制对象当作主体。未明示行为主体且不能安全拟制时保留“未标明”。
3. **动作与后果**：action_key 去除条号、项号、主体和制裁后果；完整原文保留在 action_text。触发行为入 action/conditions，制裁或法律效果入 consequence。
4. **条件与例外**：属地、资格、备案、标准、情节严重、期间等适用限制进入 conditions；第32条传统工艺但书同时写入主规则 exceptions 并独立建模；第4条枚举免税项分别建模，不复述整句。
5. **阶段**：税款缴纳、处罚执行记 `execution`；监督检查记 `investigation`；立法目的、定义、计算规则、授权和一般管理职责记 `general`。
6. **拆分/合并/拒绝**：第4条root-4引领实例拒绝，其免税效果合并至两项；第56条root-128保留人员禁令并建议另拆行政停止活动分支；第6条税额确定复合程序在现有100行内保留完整动作，并在证据中注明可原子化拆分。
7. **继承**：只继承真正的上位触发或同条引领上下文。水污染物第9条不得继承大气污染物，第10条四项不得链式继承，定义“前款所称”应指向许可句而非制定办法句。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| 复核实例 | 100 | 100% |
| confirmed_correct | 2 | 2% |
| corrected | 97 | 97% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |

置信度：high **84**，medium **16**，low **0**。medium主要见于权力/义务/豁免模态的边界与复合规范粒度，均有明确条文依据。

## 四、重点修复

- **主体错绑**：中医药法第30、34、42、43、44、46、47、48、49、51、53—59条普遍存在把国家、政府、部门、法律、行政法规或规制对象当作主体的问题；环境保护税第5、10条亦把国家或制定机关当作纳税人/计算主体。
- **动作整句与条号**：大量action_key保留“第某条”或整句，已去除条号并分离主体、条件与后果。
- **条件污染与遗漏**：国家政策句复述为条件、跨款错误继承、资格/备案/期限/“符合条件”遗漏等已系统修正。
- **模态与阶段**：权利、权力、生效效果、处罚、责任、程序及investigation/execution已重新判定；第57、58条法律责任由general改为execution；第59条民事/刑事责任的实体归责保持general。
- **例外与拆分**：第32条但书进入主规则例外并独立成权限实例；第4条引领句拒绝并合并免税效果；第56条同句双分支仅保留人员禁令，另建议拆行政停止活动。
- **quote/table**：100/100引文准确，全部正文region=main、table={}；引用附表不等于实例本身是表格。

## 五、逐条覆盖索引

下表列出全部100条。完整修正模板、适用条件、继承、证据和官方链接见同目录 `norm-c177.jsonl`。

| # | norm_id | 条/款/项 | verdict | confidence | 核心判定 |
|---:|---|---|---|---|---|
| 1 | external-audit-2c909fdd678bf17901678bf8382809ab-a29-p0-root-68 | 29/p0 | corrected | high | other；国家；鼓励和支持中药新药的研制和生产 |
| 2 | external-audit-2c909fdd678bf17901678bf8382809ab-a29-p1-root-69 | 29/p1 | corrected | high | other；国家；保护传统中药加工技术和工艺；支持传统剂型中成药的生产；鼓励运用现代科学技术研究开发传统中成药 |
| 3 | external-audit-2c909fdd678bf17901678bf8382809ab-a30-p0-root-70 | 30/p0 | corrected | high | permission；中药复方制剂生产企业；仅提供非临床安全性研究资料；条件=生产符合国家规定条件的来源于古代经典名方的中药复方制剂；在申请药品批准文号时 |
| 4 | external-audit-2c909fdd678bf17901678bf8382809ab-a30-p0-root-71 | 30/p0 | corrected | medium | power；国务院药品监督管理部门（会同中医药主管部门）；制定具体管理办法 |
| 5 | external-audit-2c909fdd678bf17901678bf8382809ab-a30-p1-root-72 | 30/p1 | corrected | high | definition；未标明；古代经典名方是指至今仍广泛应用、疗效确切、具有明显特色与优势的古代中医典籍所记载的方剂；继承=root-70 |
| 6 | external-audit-2c909fdd678bf17901678bf8382809ab-a30-p1-root-73 | 30/p1 | corrected | medium | power；国务院中医药主管部门（会同药品监督管理部门）；制定古代经典名方具体目录 |
| 7 | external-audit-2c909fdd678bf17901678bf8382809ab-a31-p0-root-74 | 31/p0 | corrected | high | other；国家；鼓励医疗机构根据本医疗机构临床用药需要配制和使用中药制剂；支持应用传统工艺配制中药制剂；支持以中药制剂为基础研制中药新药 |
| 8 | external-audit-2c909fdd678bf17901678bf8382809ab-a31-p1-root-75 | 31/p1 | corrected | high | duty；医疗机构；依照《中华人民共和国药品管理法》的规定取得医疗机构制剂许可证，或者委托取得药品生产许可证的药品生产企业、取得医疗机构制剂许可证的其他医疗机构配制中药制剂；条件=医疗机构配制中药制剂 |
| 9 | external-audit-2c909fdd678bf17901678bf8382809ab-a31-p1-root-76 | 31/p1 | corrected | high | duty；委托方；向委托方所在地省、自治区、直辖市人民政府药品监督管理部门备案；条件=委托配制中药制剂 |
| 10 | external-audit-2c909fdd678bf17901678bf8382809ab-a31-p2-root-77 | 31/p2 | corrected | high | duty；医疗机构；对其配制的中药制剂的质量负责；条件=配制中药制剂 |
| 11 | external-audit-2c909fdd678bf17901678bf8382809ab-a31-p2-root-78 | 31/p2 | corrected | medium | liability；委托方和受托方；对所配制的中药制剂的质量分别承担相应责任；条件=委托配制中药制剂 |
| 12 | external-audit-2c909fdd678bf17901678bf8382809ab-a32-p0-root-79 | 32/p0 | corrected | high | duty；医疗机构；依法取得制剂批准文号；条件=医疗机构配制的中药制剂品种；例外=仅应用传统工艺配制的中药制剂品种，向医疗机构所在地省、自治区、直辖市人民政府药品监督管理部门备案后即可配制，不需要取得制剂批准文号 |
| 13 | external-audit-2c909fdd678bf17901678bf8382809ab-a32-p0-root-80 | 32/p0 | corrected | medium | permission；医疗机构；备案后即可配制中药制剂，不需要取得制剂批准文号；条件=仅应用传统工艺配制的中药制剂品种；已向医疗机构所在地省、自治区、直辖市人民政府药品监督管理部门备案；优先级=exception；继承=root-79 |
| 14 | external-audit-2c909fdd678bf17901678bf8382809ab-a32-p1-root-81 | 32/p1 | corrected | high | duty；医疗机构；加强对备案的中药制剂品种的不良反应监测，并按照国家有关规定进行报告；条件=备案的中药制剂品种 |
| 15 | external-audit-2c909fdd678bf17901678bf8382809ab-a32-p1-root-82 | 32/p1 | corrected | high | duty；药品监督管理部门；加强对备案的中药制剂品种配制、使用的监督检查；条件=备案的中药制剂品种的配制、使用；阶段=investigation |
| 16 | external-audit-2c909fdd678bf17901678bf8382809ab-a33-p0-root-83 | 33/p0 | confirmed_correct | high | 字段均正确；quote逐字命中 |
| 17 | external-audit-2c909fdd678bf17901678bf8382809ab-a34-p0-root-84 | 34/p0 | corrected | high | other；国家；完善中医药学校教育体系；支持专门实施中医药教育的高等学校、中等职业学校和其他教育机构的发展 |
| 18 | external-audit-2c909fdd678bf17901678bf8382809ab-a34-p1-root-85 | 34/p1 | corrected | high | duty；未标明；体现中医药学科特色，符合中医药学科发展规律；条件=中医药学校教育的培养目标、修业年限、教学形式、教学内容、教学评价及学术水平评价标准等 |
| 19 | external-audit-2c909fdd678bf17901678bf8382809ab-a35-p0-root-86 | 35/p0 | corrected | high | other；国家；发展中医药师承教育；支持有丰富临床经验和技术专长、在执业和业务活动中带徒授业的中医医师、中药专业技术人员传授中医药理论和技术方法，培养中医药专业技术人员 |
| 20 | external-audit-2c909fdd678bf17901678bf8382809ab-a36-p0-root-87 | 36/p0 | corrected | high | other；国家；加强对中医医师和城乡基层中医药专业技术人员的培养和培训 |
| 21 | external-audit-2c909fdd678bf17901678bf8382809ab-a36-p1-root-88 | 36/p1 | corrected | high | other；国家；发展中西医结合教育，培养高层次的中西医结合人才 |
| 22 | external-audit-2c909fdd678bf17901678bf8382809ab-a37-p0-root-89 | 37/p0 | corrected | high | duty；县级以上地方人民政府中医药主管部门；组织开展中医药继续教育，加强对医务人员特别是城乡基层医务人员中医药基本知识和技能的培训 |
| 23 | external-audit-2c909fdd678bf17901678bf8382809ab-a37-p1-root-90 | 37/p1 | corrected | high | duty；中医药专业技术人员；按照规定参加继续教育 |
| 24 | external-audit-2c909fdd678bf17901678bf8382809ab-a37-p1-root-91 | 37/p1 | corrected | high | duty；所在机构；为其接受继续教育创造条件；条件=中医药专业技术人员接受继续教育 |
| 25 | external-audit-2c909fdd678bf17901678bf8382809ab-a38-p0-root-92 | 38/p0 | corrected | high | other；国家；鼓励科研机构、高等学校、医疗机构和药品生产企业等运用现代科学技术和传统中医药研究方法开展中医药科学研究，加强中西医结合研究，促进中医药理论和技术方法的继承和创新 |
| 26 | external-audit-2c909fdd678bf17901678bf8382809ab-a39-p0-root-93 | 39/p0 | corrected | high | other；国家；采取措施支持对中医药古籍文献、著名中医药专家的学术思想和诊疗经验以及民间中医药技术方法的整理、研究和利用 |
| 27 | external-audit-2c909fdd678bf17901678bf8382809ab-a39-p1-root-94 | 39/p1 | corrected | high | other；国家；鼓励组织和个人捐献有科学研究和临床应用价值的中医药文献、秘方、验方、诊疗方法和技术 |
| 28 | external-audit-2c909fdd678bf17901678bf8382809ab-a40-p0-root-95 | 40/p0 | corrected | high | other；国家；建立和完善符合中医药特点的科学技术创新体系、评价体系和管理体制，推动中医药科学技术进步与创新 |
| 29 | external-audit-2c909fdd678bf17901678bf8382809ab-a41-p0-root-96 | 41/p0 | corrected | high | other；国家；采取措施加强对中医药基础理论和辨证论治方法、常见病、多发病、慢性病和重大疑难疾病、重大传染病的中医药防治以及其他对中医药理论和实践发展有重大促进作用的项目的科学研究 |
| 30 | external-audit-2c909fdd678bf17901678bf8382809ab-a42-p0-root-97 | 42/p0 | corrected | high | duty；省级以上人民政府中医药主管部门；组织遴选本行政区域内的中医药学术传承项目和传承人，并为传承活动提供必要的条件；条件=对具有重要学术价值的中医药理论和技术方法 |
| 31 | external-audit-2c909fdd678bf17901678bf8382809ab-a42-p0-root-98 | 42/p0 | corrected | high | duty；传承人；开展传承活动，培养后继人才，收集整理并妥善保存相关的学术资料 |
| 32 | external-audit-2c909fdd678bf17901678bf8382809ab-a42-p0-root-99 | 42/p0 | corrected | high | procedure；传承人；依照《中华人民共和国非物质文化遗产法》的有关规定开展传承活动；条件=属于非物质文化遗产代表性项目；继承=root-98 |
| 33 | external-audit-2c909fdd678bf17901678bf8382809ab-a43-p0-root-100 | 43/p0 | corrected | high | other；国家；建立中医药传统知识保护数据库、保护名录和保护制度 |
| 34 | external-audit-2c909fdd678bf17901678bf8382809ab-a43-p1-root-101 | 43/p1 | corrected | high | right；中医药传统知识持有人；传承使用其持有的中医药传统知识；对他人获取、利用其持有的中医药传统知识享有知情同意和利益分享等权利；条件=持有中医药传统知识 |
| 35 | external-audit-2c909fdd678bf17901678bf8382809ab-a43-p2-root-102 | 43/p2 | corrected | high | other；国家；对经依法认定属于国家秘密的传统中药处方组成和生产工艺实行特殊保护；条件=经依法认定属于国家秘密的传统中药处方组成和生产工艺 |
| 36 | external-audit-2c909fdd678bf17901678bf8382809ab-a44-p0-root-103 | 44/p0 | corrected | high | other；国家；发展中医养生保健服务；支持社会力量举办规范的中医养生保健机构 |
| 37 | external-audit-2c909fdd678bf17901678bf8382809ab-a44-p0-root-104 | 44/p0 | corrected | medium | power；国务院中医药主管部门；制定中医养生保健服务规范、标准 |
| 38 | external-audit-2c909fdd678bf17901678bf8382809ab-a45-p0-root-105 | 45/p0 | corrected | high | duty；县级以上人民政府；加强中医药文化宣传，普及中医药知识，鼓励组织和个人创作中医药文化和科普作品 |
| 39 | external-audit-2c909fdd678bf17901678bf8382809ab-a46-p0-root-106 | 46/p0 | corrected | high | duty；未标明；遵守国家有关规定；条件=开展中医药文化宣传和知识普及活动 |
| 40 | external-audit-2c909fdd678bf17901678bf8382809ab-a46-p0-root-107 | 46/p0 | corrected | high | prohibition；任何组织或者个人；对中医药作虚假、夸大宣传 |
| 41 | external-audit-2c909fdd678bf17901678bf8382809ab-a46-p0-root-108 | 46/p0 | corrected | high | prohibition；任何组织或者个人；冒用中医药名义牟取不正当利益 |
| 42 | external-audit-2c909fdd678bf17901678bf8382809ab-a46-p1-root-109 | 46/p1 | corrected | high | duty；广播、电视、报刊、互联网等媒体；聘请中医药专业技术人员进行；条件=开展中医药知识宣传 |
| 43 | external-audit-2c909fdd678bf17901678bf8382809ab-a47-p0-root-110 | 47/p0 | corrected | high | duty；县级以上人民政府；为中医药事业发展提供政策支持和条件保障，将中医药事业发展经费纳入本级财政预算 |
| 44 | external-audit-2c909fdd678bf17901678bf8382809ab-a47-p1-root-111 | 47/p1 | corrected | high | duty；县级以上人民政府及其有关部门；有中医药主管部门参加，注重发挥中医药的优势，支持提供和利用中医药服务；条件=制定基本医疗保险支付政策、药物政策等医药卫生政策 |
| 45 | external-audit-2c909fdd678bf17901678bf8382809ab-a48-p0-root-112 | 48/p0 | corrected | high | duty；县级以上人民政府及其有关部门；合理确定中医医疗服务的收费项目和标准，体现中医医疗服务成本和专业技术价值；条件=按照法定价格管理权限 |
| 46 | external-audit-2c909fdd678bf17901678bf8382809ab-a49-p0-root-113 | 49/p0 | corrected | high | duty；县级以上地方人民政府有关部门；按照国家规定，将符合条件的中医医疗机构纳入基本医疗保险定点医疗机构范围，将符合条件的中医诊疗项目、中药饮片、中成药和医疗机构中药制剂纳入基本医疗保险基金支付范围；条件=按照国家规定；相关中医医疗机构、诊疗项目、药品和制剂符合条件 |
| 47 | external-audit-2c909fdd678bf17901678bf8382809ab-a50-p0-root-114 | 50/p0 | corrected | high | other；国家；加强中医药标准体系建设，根据中医药特点对需要统一的技术要求制定标准并及时修订 |
| 48 | external-audit-2c909fdd678bf17901678bf8382809ab-a50-p1-root-115 | 50/p1 | corrected | medium | duty；国务院有关部门；依据职责制定或者修订中医药国家标准、行业标准，并在其网站上公布，供公众免费查阅；条件=中医药国家标准、行业标准 |
| 49 | external-audit-2c909fdd678bf17901678bf8382809ab-a50-p2-root-116 | 50/p2 | corrected | high | other；国家；推动建立中医药国际标准体系 |
| 50 | external-audit-2c909fdd678bf17901678bf8382809ab-a51-p0-root-117 | 51/p0 | corrected | high | duty；评审、评估、鉴定活动的组织者；成立中医药评审、评估、鉴定的专门组织，或者有中医药专家参加；条件=开展法律、行政法规规定的与中医药有关的评审、评估、鉴定活动 |
| 51 | external-audit-2c909fdd678bf17901678bf8382809ab-a52-p0-root-118 | 52/p0 | corrected | high | other；国家；采取措施加大对少数民族医药传承创新、应用发展和人才培养的扶持力度，加强少数民族医疗机构和医师队伍建设，促进和规范少数民族医药事业发展 |
| 52 | external-audit-2c909fdd678bf17901678bf8382809ab-a53-p0-root-119 | 53/p0 | corrected | medium | procedure；县级以上人民政府中医药主管部门及其他有关部门；未履行本法规定的职责；条件=县级以上人民政府中医药主管部门及其他有关部门未履行本法规定的职责；后果=由本级人民政府或者上级人民政府有关部门责令改正；阶段=execution |
| 53 | external-audit-2c909fdd678bf17901678bf8382809ab-a53-p0-root-120 | 53/p0 | corrected | high | liability；直接负责的主管人员和其他直接责任人员；未履行本法规定的职责；条件=县级以上人民政府中医药主管部门及其他有关部门未履行本法规定的职责；情节严重；后果=依法给予处分；阶段=execution；继承=root-119 |
| 54 | external-audit-2c909fdd678bf17901678bf8382809ab-a54-p0-root-121 | 54/p0 | corrected | high | penalty；中医诊所；超出备案范围开展医疗活动；条件=违反本法规定；中医诊所超出备案范围开展医疗活动；后果=由所在地县级人民政府中医药主管部门责令改正，没收违法所得，并处一万元以上三万元以下罚款；阶段=execution |
| 55 | external-audit-2c909fdd678bf17901678bf8382809ab-a54-p0-root-122 | 54/p0 | corrected | high | penalty；中医诊所；超出备案范围开展医疗活动；条件=违反本法规定；中医诊所超出备案范围开展医疗活动；情节严重；后果=责令停止执业活动；阶段=execution；继承=root-121 |
| 56 | external-audit-2c909fdd678bf17901678bf8382809ab-a54-p1-root-123 | 54/p1 | corrected | high | prohibition；中医诊所直接负责的主管人员；在医疗机构内从事管理工作；条件=中医诊所被责令停止执业活动；自处罚决定作出之日起五年内；时间=五年；阶段=execution；继承=root-122 |
| 57 | external-audit-2c909fdd678bf17901678bf8382809ab-a54-p1-root-124 | 54/p1 | corrected | high | penalty；医疗机构；聘用上述不得从事管理工作的人员从事管理工作；条件=医疗机构聘用上述不得从事管理工作的人员从事管理工作；该人员处于自处罚决定作出之日起五年内的禁业期；后果=由原发证部门吊销执业许可证或者由原备案部门责令停止执业活动；时间=五年；阶段=execution；继承=root-123 |
| 58 | external-audit-2c909fdd678bf17901678bf8382809ab-a55-p0-root-125 | 55/p0 | corrected | high | penalty；经考核取得医师资格的中医医师；超出注册的执业范围从事医疗活动；条件=违反本法规定；经考核取得医师资格的中医医师超出注册的执业范围从事医疗活动；后果=由县级以上人民政府中医药主管部门责令暂停六个月以上一年以下执业活动，并处一万元以上三万元以下罚款；时间=六个月以上一年以下；阶段=execution |
| 59 | external-audit-2c909fdd678bf17901678bf8382809ab-a55-p0-root-126 | 55/p0 | corrected | high | penalty；经考核取得医师资格的中医医师；超出注册的执业范围从事医疗活动；条件=违反本法规定；经考核取得医师资格的中医医师超出注册的执业范围从事医疗活动；情节严重；后果=吊销执业证书；阶段=execution；继承=root-125 |
| 60 | external-audit-2c909fdd678bf17901678bf8382809ab-a56-p0-root-127 | 56/p0 | corrected | high | penalty；举办中医诊所、炮制中药饮片、委托配制中药制剂的主体；应当备案而未备案，或者备案时提供虚假材料；条件=举办中医诊所、炮制中药饮片、委托配制中药制剂；应当备案而未备案或者备案时提供虚假材料；后果=由中医药主管部门和药品监督管理部门按照各自职责分工责令改正，没收违法所得，并处三万元以下罚款，向社会公告相关信息；阶段=execution |
| 61 | external-audit-2c909fdd678bf17901678bf8382809ab-a56-p0-root-128 | 56/p0 | corrected | medium | prohibition；直接责任人员；从事中医药相关活动；条件=拒不改正；被责令停止执业活动或者停止炮制中药饮片、委托配制中药制剂活动；时间=五年；阶段=execution；继承=root-127 |
| 62 | external-audit-2c909fdd678bf17901678bf8382809ab-a56-p1-root-129 | 56/p1 | corrected | high | penalty；医疗机构；应用传统工艺配制中药制剂未依照本法规定备案，或者未按照备案材料载明的要求配制中药制剂；条件=医疗机构应用传统工艺配制中药制剂；未依照本法规定备案或者未按照备案材料载明的要求配制中药制剂；后果=按生产假药给予处罚；阶段=execution |
| 63 | external-audit-2c909fdd678bf17901678bf8382809ab-a57-p0-root-130 | 57/p0 | corrected | high | penalty；医疗机构；发布的中医医疗广告内容与经审查批准的内容不相符；条件=违反本法规定；发布的中医医疗广告内容与经审查批准的内容不相符；后果=由原审查部门撤销该广告的审查批准文件，一年内不受理该医疗机构的广告审查申请；时间=一年；阶段=execution |
| 64 | external-audit-2c909fdd678bf17901678bf8382809ab-a57-p1-root-131 | 57/p1 | corrected | high | penalty；医疗机构；发布中医医疗广告有前款规定以外违法行为；条件=违反本法规定；发布中医医疗广告有前款规定以外违法行为；后果=依照《中华人民共和国广告法》的规定给予处罚；阶段=execution |
| 65 | external-audit-2c909fdd678bf17901678bf8382809ab-a58-p0-root-132 | 58/p0 | corrected | high | penalty；中药材种植者；在中药材种植过程中使用剧毒、高毒农药；条件=违反本法规定；在中药材种植过程中使用剧毒、高毒农药；后果=依照有关法律、法规规定给予处罚；阶段=execution |
| 66 | external-audit-2c909fdd678bf17901678bf8382809ab-a58-p0-root-133 | 58/p0 | corrected | medium | permission；公安机关；对直接负责的主管人员和其他直接责任人员处五日以上十五日以下拘留；条件=违反本法规定；在中药材种植过程中使用剧毒、高毒农药；情节严重；时间=五日以上十五日以下；阶段=execution；继承=root-132 |
| 67 | external-audit-2c909fdd678bf17901678bf8382809ab-a59-p0-root-134 | 59/p0 | corrected | high | liability；违法主体；造成人身、财产损害；条件=违反本法规定；造成人身、财产损害；后果=依法承担民事责任 |
| 68 | external-audit-2c909fdd678bf17901678bf8382809ab-a59-p0-root-135 | 59/p0 | corrected | high | liability；违法主体；构成犯罪；条件=违反本法规定；造成人身、财产损害；构成犯罪；后果=依法追究刑事责任；继承=root-134 |
| 69 | external-audit-2c909fdd678bf17901678bf8382809ab-a60-p0-root-136 | 60/p0 | corrected | medium | procedure；中医药管理机关；适用《中华人民共和国执业医师法》、《中华人民共和国药品管理法》等相关法律、行政法规的规定；条件=中医药的管理；本法未作规定 |
| 70 | external-audit-2c909fdd678bf17901678bf8382809ab-a60-p1-root-137 | 60/p1 | corrected | medium | duty；军队卫生主管部门；依照本法和军队有关规定组织实施军队的中医药管理；条件=军队的中医药管理 |
| 71 | external-audit-2c909fdd678bf17901678bf8382809ab-a61-p0-root-138 | 61/p0 | corrected | high | permission；民族自治地方；根据《中华人民共和国民族区域自治法》和本法的有关规定，结合实际，制定促进和规范本地方少数民族医药事业发展的办法；条件=根据《中华人民共和国民族区域自治法》和本法的有关规定；结合实际 |
| 72 | external-audit-2c909fdd678bf17901678bf8382809ab-a62-p0-root-139 | 62/p0 | corrected | high | permission；取得盲人医疗按摩人员资格的盲人；以个人开业的方式或者在医疗机构内提供医疗按摩服务；条件=按照国家有关规定取得盲人医疗按摩人员资格 |
| 73 | external-audit-2c909fdd678bf17901678bf8382809ab-a63-p0-root-140 | 63/p0 | corrected | high | effect；未标明；本法自2017年7月1日起施行；时间=自2017年7月1日起 |
| 74 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a1-p0-root-1 | 1/p0 | corrected | high | purpose；未标明；制定本法；条件=为了保护和改善环境；减少污染物排放；推进生态文明建设 |
| 75 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a2-p0-root-2 | 2/p0 | confirmed_correct | high | 字段均正确；quote逐字命中 |
| 76 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a3-p0-root-3 | 3/p0 | corrected | high | definition；未标明；应税污染物是指本法所附《环境保护税税目税额表》、《应税污染物和当量值表》规定的大气污染物、水污染物、固体废物和噪声 |
| 77 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a4-p0-root-4 | 4/p0 | rejected | high | 拒绝引领句；法律效果合并至第4条两项 |
| 78 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a4-p1-一-5 | 4/p1/一 | corrected | medium | procedure；企业事业单位和其他生产经营者；不缴纳相应污染物的环境保护税；条件=不属于直接向环境排放污染物；向依法设立的污水集中处理、生活垃圾集中处理场所排放应税污染物；阶段=execution；优先级=exception |
| 79 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a4-p2-二-6 | 4/p2/二 | corrected | medium | procedure；企业事业单位和其他生产经营者；不缴纳相应污染物的环境保护税；条件=不属于直接向环境排放污染物；在符合国家和地方环境保护标准的设施、场所贮存或者处置固体废物；阶段=execution；优先级=exception |
| 80 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a5-p0-root-7 | 5/p0 | corrected | high | duty；依法设立的城乡污水集中处理、生活垃圾集中处理场所；缴纳环境保护税；条件=超过国家和地方规定的排放标准向环境排放应税污染物；阶段=execution |
| 81 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a5-p1-root-8 | 5/p1 | corrected | high | duty；企业事业单位和其他生产经营者；缴纳环境保护税；条件=贮存或者处置固体废物不符合国家和地方环境保护标准；阶段=execution |
| 82 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a6-p0-root-9 | 6/p0 | corrected | high | procedure；未标明；依照本法所附《环境保护税税目税额表》执行；条件=环境保护税的税目、税额；阶段=execution |
| 83 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a6-p1-root-10 | 6/p1 | corrected | medium | procedure；省、自治区、直辖市人民政府；统筹考虑本地区环境承载能力、污染物排放现状和经济社会生态发展目标要求，在税额幅度内提出具体适用税额，报同级人民代表大会常务委员会决定，并报全国人民代表大会常务委员会和国务院备案；条件=应税大气污染物和水污染物的具体适用税额的确定和调整 |
| 84 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a7-p0-root-11 | 7/p0 | corrected | high | procedure；未标明；按照下列方法确定应税污染物的计税依据；条件=应税污染物 |
| 85 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a7-p1-一-12 | 7/p1/一 | corrected | high | procedure；未标明；按照污染物排放量折合的污染当量数确定应税大气污染物的计税依据；条件=应税大气污染物 |
| 86 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a7-p2-二-13 | 7/p2/二 | corrected | high | procedure；未标明；按照污染物排放量折合的污染当量数确定应税水污染物的计税依据；条件=应税水污染物；继承=root-11 |
| 87 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a7-p3-三-14 | 7/p3/三 | corrected | high | procedure；未标明；按照固体废物的排放量确定应税固体废物的计税依据；条件=应税固体废物；继承=root-11 |
| 88 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a7-p4-四-15 | 7/p4/四 | corrected | high | procedure；未标明；按照超过国家规定标准的分贝数确定应税噪声的计税依据；条件=应税噪声；超过国家规定标准的分贝数；继承=root-11 |
| 89 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a8-p0-root-16 | 8/p0 | corrected | high | procedure；未标明；以该污染物的排放量除以该污染物的污染当量值计算污染当量数；条件=应税大气污染物、水污染物 |
| 90 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a8-p0-root-17 | 8/p0 | corrected | high | procedure；未标明；依照本法所附《应税污染物和当量值表》执行；条件=每种应税大气污染物、水污染物的具体污染当量值；阶段=execution；继承=空 |
| 91 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a9-p0-root-18 | 9/p0 | corrected | medium | procedure；未标明；按照污染当量数从大到小排序，对前三项污染物征收环境保护税；条件=每一排放口或者没有排放口的应税大气污染物 |
| 92 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a9-p1-root-19 | 9/p1 | corrected | medium | procedure；未标明；区分第一类水污染物和其他类水污染物，按照污染当量数从大到小排序，对第一类水污染物按照前五项、对其他类水污染物按照前三项征收环境保护税；条件=每一排放口的应税水污染物；依照本法所附《应税污染物和当量值表》；继承=空 |
| 93 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a9-p2-root-20 | 9/p2 | corrected | high | permission；省、自治区、直辖市人民政府；增加同一排放口征收环境保护税的应税污染物项目数，报同级人民代表大会常务委员会决定，并报全国人民代表大会常务委员会和国务院备案；条件=根据本地区污染物减排的特殊需要 |
| 94 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a10-p0-root-21 | 10/p0 | corrected | high | procedure；未标明；按照下列方法和顺序计算应税大气污染物、水污染物、固体废物的排放量和噪声的分贝数；条件=应税大气污染物、水污染物、固体废物的排放量和噪声的分贝数 |
| 95 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a10-p1-一-22 | 10/p1/一 | corrected | high | procedure；纳税人；按照污染物自动监测数据计算；条件=安装使用符合国家规定和监测规范的污染物自动监测设备；继承=root-21 |
| 96 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a10-p2-二-23 | 10/p2/二 | corrected | high | procedure；纳税人；按照监测机构出具的符合国家有关规定和监测规范的监测数据计算；条件=未安装使用污染物自动监测设备；继承=root-21 |
| 97 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a10-p3-三-24 | 10/p3/三 | corrected | high | procedure；纳税人；按照国务院生态环境主管部门规定的排污系数、物料衡算方法计算；条件=因排放污染物种类多等原因不具备监测条件；继承=root-21 |
| 98 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a10-p4-四-25 | 10/p4/四 | corrected | high | procedure；纳税人；按照省、自治区、直辖市人民政府生态环境主管部门规定的抽样测算的方法核定计算；条件=不能按照本条第一项至第三项规定的方法计算；继承=root-21 |
| 99 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a11-p0-root-26 | 11/p0 | corrected | high | procedure；未标明；按照下列方法计算环境保护税应纳税额；条件=环境保护税应纳税额 |
| 100 | external-audit-6bae366fd9f94fbf9450c48a68bfc68a-a11-p1-一-27 | 11/p1/一 | corrected | high | procedure；未标明；以污染当量数乘以具体适用税额计算应税大气污染物的应纳税额；条件=应税大气污染物 |

## 六、结论

本切片100条全部覆盖：确认正确 **2**、修正 **97**、拒绝 **1**、待法律复核 **0**。所有引文逐字准确；问题集中在主体、动作键、条件/例外、模态/阶段和继承。本轮仅写本报告与 `norm-c177.jsonl`，未修改 inventory、黄金集、源码或 normalized 原文。
