# norm-c093 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c093.jsonl](<reviews/round2/norm-review/slices-compact/norm-c093.jsonl>) 全部 **100** 个实例，均为《中华人民共和国宪法（1982年）》仓内文本第10—47条。
- 逐条比对 [constitution-1982.json](<data/normalized/constitution-1982.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖宪法本片；本片存在同型的“对象/法源冒充主体、整句自指条件、条号污染、错误继承、纯但书独立成例”问题。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；本片全部 region=main、table={}。因此所有 corrected_quote 均为 null。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf59eb80037)。
- 版本提示：normalized 标题明确为“中华人民共和国宪法（1982年）”。本报告按仓内1982年历史文本复核，不把后续修正案内容混入；例如第15条“实行计划经济”等表述只在该历史版本意义上确认，不代表现行有效文本。
- skipped-fragments交叉核对：inventory 中 constitution-1982 的 skipped_fragments=[]，专家报告亦未列该文档；本片无附件/附表碎片需要恢复。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 94 |
| rejected | 2 |
| needs_legal_review | 4 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 93 |
| medium | 7 |
| low | 0 |

修正模板ID共 94 个且全部唯一；非空继承引用均为仓库已存在 norm_id，无自引用。

## 三、主要缺陷与处理

1. **主体错配**：将“法律”“国家”“公民”“人员”“企业”等泛称或对象替代真实主体，逐条改为国家、一切国家机关、有关国家机关、任何组织或者个人、外国企业、劳动者、国家和社会等；未明示主体的禁止规范保留“未标明”，不补造义务主体。
2. **模态重分层**：国家保护/发展/实行类宪法义务由 other/procedure 校准为 duty；公民自由、平等、选举、人身、住宅、通信、赔偿等权利改为 right；企业自主权改为 right；特别行政区设立/庇护改为 permission；全国人大对特别行政区制度的配置改为 power；地位宣示保留 other，法律效果改为 effect，区域划分与公民定义改为 definition。
3. **动作与条件**：清除条号、序号、主体拼接和整句自指条件；将“必要时”“在发展生产的基础上”“年老/疾病/丧失劳动能力”等真实前提拆入 conditions。
4. **例外与继承**：第34条纯但书并入选举权规则；第37条逮捕、第40条通信检查、第41条诬告陷害分别作为完整例外；第18、29、41、45条代词或“这些权利”建立指向性继承；第30条清除列表项之间的串行继承。
5. **阶段**：宪法一般性权利义务、国家义务和组织规则保持 general；逮捕与通信检查归 investigation；国家赔偿请求权归 execution；删除仅因“执行”“依照”产生的 execution/procedure 误判。
6. **拆分、合并与拒绝**：第36条两项禁止、第37条两项禁止沿用现有拆分；第30条引导句与第34条纯但书拒绝独立成例；第32、33、42、46条含不同主体或不同模态，列为 needs_legal_review 并给出明确拆分方案。
7. **引文与表格**：原引文100/100准确；无表格错误，无需恢复 skipped_fragments。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `constitution-1982-a10-p4-root-41` | constitution-1982 / 10 | corrected | high | duty / 一切使用土地的组织和个人 / 合理地利用土地 |
| 2 | `constitution-1982-a11-p0-root-42` | constitution-1982 / 11 | corrected | high | definition / 城乡劳动者个体经济 / 城乡劳动者个体经济是社会主义公有制经济的补充 |
| 3 | `constitution-1982-a11-p0-root-43` | constitution-1982 / 11 | corrected | high | duty / 国家 / 保护个体经济的合法的权利和利益 |
| 4 | `constitution-1982-a11-p1-root-44` | constitution-1982 / 11 | corrected | high | duty / 国家 / 通过行政管理指导、帮助和监督个体经济 |
| 5 | `constitution-1982-a12-p0-root-45` | constitution-1982 / 12 | corrected | medium | other / 社会主义的公共财产 / 神圣不可侵犯 |
| 6 | `constitution-1982-a12-p1-root-46` | constitution-1982 / 12 | corrected | high | duty / 国家 / 保护社会主义的公共财产 |
| 7 | `constitution-1982-a12-p1-root-47` | constitution-1982 / 12 | corrected | high | prohibition / 任何组织或者个人 / 用任何手段侵占或者破坏国家的和集体的财产 |
| 8 | `constitution-1982-a13-p0-root-48` | constitution-1982 / 13 | corrected | high | duty / 国家 / 保护公民的合法的收入、储蓄、房屋和其他合法财产的所有权 |
| 9 | `constitution-1982-a13-p1-root-49` | constitution-1982 / 13 | corrected | high | duty / 国家 / 依照法律规定保护公民的私有财产的继承权 |
| 10 | `constitution-1982-a14-p0-root-50` | constitution-1982 / 14 | corrected | high | duty / 国家 / 通过提高劳动者的积极性和技术水平，推广先进的科学技术，完善经济管理体制和企业经营管理制度，实行各种形式的社会主义责任制，改进劳动组织，以不断提高劳动生产率和经济效益，发展社会生产力 |
| 11 | `constitution-1982-a14-p1-root-51` | constitution-1982 / 14 | corrected | high | duty / 国家 / 厉行节约，反对浪费 |
| 12 | `constitution-1982-a14-p2-root-52` | constitution-1982 / 14 | corrected | high | duty / 国家 / 合理安排积累和消费，兼顾国家、集体和个人的利益，逐步改善人民的物质生活和文化生活 |
| 13 | `constitution-1982-a15-p0-root-53` | constitution-1982 / 15 | corrected | high | duty / 国家 / 实行计划经济 |
| 14 | `constitution-1982-a15-p0-root-54` | constitution-1982 / 15 | corrected | high | duty / 国家 / 通过经济计划的综合平衡和市场调节的辅助作用，保证国民经济按比例地协调发展 |
| 15 | `constitution-1982-a15-p1-root-55` | constitution-1982 / 15 | corrected | high | prohibition / 任何组织或者个人 / 扰乱社会经济秩序，破坏国家经济计划 |
| 16 | `constitution-1982-a16-p0-root-56` | constitution-1982 / 16 | corrected | high | right / 国营企业 / 享有经营管理的自主权 |
| 17 | `constitution-1982-a16-p1-root-57` | constitution-1982 / 16 | corrected | medium | duty / 国营企业 / 依照法律规定，通过职工代表大会和其他形式实行民主管理 |
| 18 | `constitution-1982-a17-p0-root-58` | constitution-1982 / 17 | corrected | high | right / 集体经济组织 / 享有独立进行经济活动的自主权 |
| 19 | `constitution-1982-a17-p1-root-59` | constitution-1982 / 17 | corrected | medium | duty / 集体经济组织 / 依照法律规定实行民主管理，由它的全体劳动者选举和罢免管理人员，决定经营管理的重大问题 |
| 20 | `constitution-1982-a18-p0-root-60` | constitution-1982 / 18 | corrected | high | permission / 外国的企业和其他经济组织或者个人 / 在中国投资，同中国的企业或者其他经济组织进行各种形式的经济合作 |
| 21 | `constitution-1982-a18-p1-root-61` | constitution-1982 / 18 | corrected | high | duty / 在中国境内的外国企业和其他外国经济组织以及中外合资经营的企业 / 遵守中华人民共和国的法律 |
| 22 | `constitution-1982-a18-p1-root-62` | constitution-1982 / 18 | corrected | high | effect / 在中国境内的外国企业和其他外国经济组织以及中外合资经营的企业 / 合法的权利和利益受中华人民共和国法律的保护 |
| 23 | `constitution-1982-a19-p0-root-63` | constitution-1982 / 19 | corrected | high | duty / 国家 / 发展社会主义的教育事业，提高全国人民的科学文化水平 |
| 24 | `constitution-1982-a19-p1-root-64` | constitution-1982 / 19 | corrected | high | duty / 国家 / 举办各种学校，普及初等义务教育，发展中等教育、职业教育和高等教育，并且发展学前教育 |
| 25 | `constitution-1982-a19-p2-root-65` | constitution-1982 / 19 | corrected | high | duty / 国家 / 发展各种教育设施，扫除文盲，对工人、农民、国家工作人员和其他劳动者进行政治、文化、科学、技术、业务的教育，鼓励自学成才 |
| 26 | `constitution-1982-a19-p3-root-66` | constitution-1982 / 19 | corrected | high | duty / 国家 / 鼓励集体经济组织、国家企业事业组织和其他社会力量依照法律规定举办各种教育事业 |
| 27 | `constitution-1982-a19-p4-root-67` | constitution-1982 / 19 | corrected | high | duty / 国家 / 推广全国通用的普通话 |
| 28 | `constitution-1982-a20-p0-root-68` | constitution-1982 / 20 | corrected | high | duty / 国家 / 发展自然科学和社会科学事业，普及科学和技术知识，奖励科学研究成果和技术发明创造 |
| 29 | `constitution-1982-a21-p0-root-69` | constitution-1982 / 21 | corrected | high | duty / 国家 / 发展医疗卫生事业，发展现代医药和我国传统医药，鼓励和支持农村集体经济组织、国家企业事业组织和街道组织举办各种医疗卫生设施，开展群众性的卫生活动，保护人民健康 |
| 30 | `constitution-1982-a21-p1-root-70` | constitution-1982 / 21 | corrected | high | duty / 国家 / 发展体育事业，开展群众性的体育活动，增强人民体质 |
| 31 | `constitution-1982-a22-p0-root-71` | constitution-1982 / 22 | corrected | high | duty / 国家 / 发展为人民服务、为社会主义服务的文学艺术事业、新闻广播电视事业、出版发行事业、图书馆博物馆文化馆和其他文化事业，开展群众性的文化活动 |
| 32 | `constitution-1982-a22-p1-root-72` | constitution-1982 / 22 | corrected | high | duty / 国家 / 保护名胜古迹、珍贵文物和其他重要历史文化遗产 |
| 33 | `constitution-1982-a23-p0-root-73` | constitution-1982 / 23 | corrected | high | duty / 国家 / 培养为社会主义服务的各种专业人才，扩大知识分子的队伍，创造条件，充分发挥他们在社会主义现代化建设中的作用 |
| 34 | `constitution-1982-a24-p0-root-74` | constitution-1982 / 24 | corrected | high | duty / 国家 / 通过普及理想教育、道德教育、文化教育、纪律和法制教育，通过在城乡不同范围的群众中制定和执行各种守则、公约，加强社会主义精神文明的建设 |
| 35 | `constitution-1982-a24-p1-root-75` | constitution-1982 / 24 | corrected | high | duty / 国家 / 提倡爱祖国、爱人民、爱劳动、爱科学、爱社会主义的公德，在人民中进行爱国主义、集体主义和国际主义、共产主义的教育，进行辩证唯物主义和历史唯物主义的教育，反对资本主义的、封建主义的和其他的腐朽思想 |
| 36 | `constitution-1982-a25-p0-root-76` | constitution-1982 / 25 | corrected | high | duty / 国家 / 推行计划生育，使人口的增长同经济和社会发展计划相适应 |
| 37 | `constitution-1982-a26-p0-root-77` | constitution-1982 / 26 | corrected | high | duty / 国家 / 保护和改善生活环境和生态环境，防治污染和其他公害 |
| 38 | `constitution-1982-a26-p1-root-78` | constitution-1982 / 26 | corrected | high | duty / 国家 / 组织和鼓励植树造林，保护林木 |
| 39 | `constitution-1982-a27-p0-root-79` | constitution-1982 / 27 | corrected | high | duty / 一切国家机关 / 实行精简的原则，实行工作责任制，实行工作人员的培训和考核制度，不断提高工作质量和工作效率，反对官僚主义 |
| 40 | `constitution-1982-a27-p1-root-80` | constitution-1982 / 27 | corrected | high | duty / 一切国家机关和国家工作人员 / 依靠人民的支持，经常保持同人民的密切联系，倾听人民的意见和建议，接受人民的监督，努力为人民服务 |
| 41 | `constitution-1982-a28-p0-root-81` | constitution-1982 / 28 | corrected | high | duty / 国家 / 维护社会秩序，镇压叛国和其他反革命的活动，制裁危害社会治安、破坏社会主义经济和其他犯罪的活动，惩办和改造犯罪分子 |
| 42 | `constitution-1982-a29-p0-root-82` | constitution-1982 / 29 | corrected | high | other / 中华人民共和国的武装力量 / 属于人民 |
| 43 | `constitution-1982-a29-p0-root-83` | constitution-1982 / 29 | corrected | high | duty / 中华人民共和国的武装力量 / 巩固国防，抵抗侵略，保卫祖国，保卫人民的和平劳动，参加国家建设事业，努力为人民服务 |
| 44 | `constitution-1982-a29-p1-root-84` | constitution-1982 / 29 | corrected | high | duty / 国家 / 加强武装力量的革命化、现代化、正规化的建设，增强国防力量 |
| 45 | `constitution-1982-a30-p0-root-85` | constitution-1982 / 30 | rejected | high | 拒绝独立成例：“中华人民共和国的行政区域划分如下：”只是列表引导句，没有独立可适用的划分规则；实质内容由root-86至root-91承载，拒绝独立成例。 |
| 46 | `constitution-1982-a30-p1-一-86` | constitution-1982 / 30 | corrected | high | definition / 未标明 / 全国分为省、自治区、直辖市 |
| 47 | `constitution-1982-a30-p2-二-87` | constitution-1982 / 30 | corrected | high | definition / 未标明 / 省、自治区分为自治州、县、自治县、市 |
| 48 | `constitution-1982-a30-p3-三-88` | constitution-1982 / 30 | corrected | high | definition / 未标明 / 县、自治县分为乡、民族乡、镇 |
| 49 | `constitution-1982-a30-p4-root-89` | constitution-1982 / 30 | corrected | high | definition / 未标明 / 直辖市和较大的市分为区、县 |
| 50 | `constitution-1982-a30-p4-root-90` | constitution-1982 / 30 | corrected | high | definition / 未标明 / 自治州分为县、自治县、市 |
| 51 | `constitution-1982-a30-p5-root-91` | constitution-1982 / 30 | corrected | high | definition / 自治区、自治州、自治县 / 自治区、自治州、自治县都是民族自治地方 |
| 52 | `constitution-1982-a31-p0-root-92` | constitution-1982 / 31 | corrected | high | permission / 国家 / 设立特别行政区 |
| 53 | `constitution-1982-a31-p0-root-93` | constitution-1982 / 31 | corrected | medium | power / 全国人民代表大会 / 以法律规定在特别行政区内实行的制度 |
| 54 | `constitution-1982-a32-p0-root-94` | constitution-1982 / 32 | needs_legal_review | high | 需拆分复核：同一quote前句是“中华人民共和国保护外国人合法权利利益”的国家义务，后句是“在中国境内的外国人遵守法律”的守法义务，主体与规范内容不同；应拆成两条。固定100行格式下不强行合并，留待法律/建模复核。 |
| 55 | `constitution-1982-a32-p1-root-95` | constitution-1982 / 32 | corrected | high | permission / 中华人民共和国 / 给予受庇护的权利 |
| 56 | `constitution-1982-a33-p0-root-96` | constitution-1982 / 33 | corrected | high | definition / 具有中华人民共和国国籍的人 / 具有中华人民共和国国籍的人都是中华人民共和国公民 |
| 57 | `constitution-1982-a33-p1-root-97` | constitution-1982 / 33 | corrected | high | right / 中华人民共和国公民 / 在法律面前一律平等 |
| 58 | `constitution-1982-a33-p2-root-98` | constitution-1982 / 33 | needs_legal_review | high | 需拆分复核：同句前半“享有宪法和法律规定的权利”是right，后半“必须履行宪法和法律规定的义务”是duty，模态不同；应拆成两条。固定100行格式下不宜把权利降为义务条件，留待法律/建模复核。 |
| 59 | `constitution-1982-a34-p0-root-99` | constitution-1982 / 34 | corrected | high | right / 年满十八周岁的中华人民共和国公民 / 有选举权和被选举权 |
| 60 | `constitution-1982-a34-p0-root-100` | constitution-1982 / 34 | rejected | high | 拒绝独立成例：“但是依照法律被剥夺政治权利的人除外”是纯但书例外，没有独立行为或法律效果；拒绝独立成例，已并入root-99的exceptions。 |
| 61 | `constitution-1982-a35-p0-root-101` | constitution-1982 / 35 | corrected | high | right / 中华人民共和国公民 / 有言论、出版、集会、结社、游行、示威的自由 |
| 62 | `constitution-1982-a36-p0-root-102` | constitution-1982 / 36 | corrected | high | right / 中华人民共和国公民 / 有宗教信仰自由 |
| 63 | `constitution-1982-a36-p1-root-103` | constitution-1982 / 36 | corrected | high | prohibition / 任何国家机关、社会团体和个人 / 强制公民信仰宗教或者不信仰宗教 |
| 64 | `constitution-1982-a36-p1-root-104` | constitution-1982 / 36 | corrected | high | prohibition / 任何国家机关、社会团体和个人 / 歧视信仰宗教的公民和不信仰宗教的公民 |
| 65 | `constitution-1982-a36-p2-root-105` | constitution-1982 / 36 | corrected | high | duty / 国家 / 保护正常的宗教活动 |
| 66 | `constitution-1982-a36-p2-root-106` | constitution-1982 / 36 | corrected | high | prohibition / 任何人 / 利用宗教进行破坏社会秩序、损害公民身体健康、妨碍国家教育制度的活动 |
| 67 | `constitution-1982-a36-p3-root-107` | constitution-1982 / 36 | corrected | medium | effect / 宗教团体和宗教事务 / 不受外国势力的支配 |
| 68 | `constitution-1982-a37-p0-root-108` | constitution-1982 / 37 | corrected | high | right / 中华人民共和国公民 / 人身自由不受侵犯 |
| 69 | `constitution-1982-a37-p1-root-109` | constitution-1982 / 37 | corrected | medium | right / 任何公民 / 不受逮捕 |
| 70 | `constitution-1982-a37-p2-root-110` | constitution-1982 / 37 | corrected | high | prohibition / 未标明 / 非法拘禁和以其他方法非法剥夺或者限制公民的人身自由 |
| 71 | `constitution-1982-a37-p2-root-111` | constitution-1982 / 37 | corrected | high | prohibition / 未标明 / 非法搜查公民的身体 |
| 72 | `constitution-1982-a38-p0-root-112` | constitution-1982 / 38 | corrected | high | right / 中华人民共和国公民 / 人格尊严不受侵犯 |
| 73 | `constitution-1982-a38-p0-root-113` | constitution-1982 / 38 | corrected | high | prohibition / 未标明 / 用任何方法对公民进行侮辱、诽谤和诬告陷害 |
| 74 | `constitution-1982-a39-p0-root-114` | constitution-1982 / 39 | corrected | high | right / 中华人民共和国公民 / 住宅不受侵犯 |
| 75 | `constitution-1982-a39-p0-root-115` | constitution-1982 / 39 | corrected | high | prohibition / 未标明 / 非法搜查或者非法侵入公民的住宅 |
| 76 | `constitution-1982-a40-p0-root-116` | constitution-1982 / 40 | corrected | high | right / 中华人民共和国公民 / 通信自由和通信秘密受法律的保护 |
| 77 | `constitution-1982-a40-p0-root-117` | constitution-1982 / 40 | corrected | high | prohibition / 任何组织或者个人 / 以任何理由侵犯公民的通信自由和通信秘密 |
| 78 | `constitution-1982-a41-p0-root-118` | constitution-1982 / 41 | corrected | high | right / 中华人民共和国公民 / 对任何国家机关和国家工作人员提出批评和建议 |
| 79 | `constitution-1982-a41-p0-root-119` | constitution-1982 / 41 | corrected | medium | right / 中华人民共和国公民 / 向有关国家机关提出申诉、控告或者检举 |
| 80 | `constitution-1982-a41-p1-root-120` | constitution-1982 / 41 | corrected | high | duty / 有关国家机关 / 查清事实，负责处理 |
| 81 | `constitution-1982-a41-p1-root-121` | constitution-1982 / 41 | corrected | high | prohibition / 任何人 / 压制和打击报复 |
| 82 | `constitution-1982-a41-p2-root-122` | constitution-1982 / 41 | corrected | high | right / 因国家机关和国家工作人员侵犯公民权利而受到损失的人 / 依照法律规定取得赔偿 |
| 83 | `constitution-1982-a42-p0-root-123` | constitution-1982 / 42 | needs_legal_review | high | 需拆分复核：同句“有劳动的权利”是right，“有劳动的义务”是duty，模态不同；应拆成两条。固定100行格式下不宜只保留一半，留待法律/建模复核。 |
| 84 | `constitution-1982-a42-p1-root-124` | constitution-1982 / 42 | corrected | high | duty / 国家 / 通过各种途径，创造劳动就业条件，加强劳动保护，改善劳动条件，提高劳动报酬和福利待遇 |
| 85 | `constitution-1982-a42-p2-root-125` | constitution-1982 / 42 | corrected | high | duty / 有劳动能力的公民 / 劳动 |
| 86 | `constitution-1982-a42-p2-root-126` | constitution-1982 / 42 | corrected | high | duty / 国营企业和城乡集体经济组织的劳动者 / 以国家主人翁的态度对待自己的劳动 |
| 87 | `constitution-1982-a42-p2-root-127` | constitution-1982 / 42 | corrected | high | duty / 国家 / 提倡社会主义劳动竞赛，奖励劳动模范和先进工作者 |
| 88 | `constitution-1982-a42-p2-root-128` | constitution-1982 / 42 | corrected | high | duty / 国家 / 提倡公民从事义务劳动 |
| 89 | `constitution-1982-a42-p3-root-129` | constitution-1982 / 42 | corrected | high | duty / 国家 / 对就业前的公民进行必要的劳动就业训练 |
| 90 | `constitution-1982-a43-p0-root-130` | constitution-1982 / 43 | corrected | high | right / 中华人民共和国劳动者 / 有休息的权利 |
| 91 | `constitution-1982-a43-p1-root-131` | constitution-1982 / 43 | corrected | high | duty / 国家 / 发展劳动者休息和休养的设施，规定职工的工作时间和休假制度 |
| 92 | `constitution-1982-a44-p0-root-132` | constitution-1982 / 44 | corrected | high | duty / 国家 / 依照法律规定实行企业事业组织的职工和国家机关工作人员的退休制度 |
| 93 | `constitution-1982-a44-p0-root-133` | constitution-1982 / 44 | corrected | high | duty / 国家和社会 / 保障退休人员的生活 |
| 94 | `constitution-1982-a45-p0-root-134` | constitution-1982 / 45 | corrected | high | right / 中华人民共和国公民 / 从国家和社会获得物质帮助 |
| 95 | `constitution-1982-a45-p0-root-135` | constitution-1982 / 45 | corrected | high | duty / 国家 / 发展为公民享受这些权利所需要的社会保险、社会救济和医疗卫生事业 |
| 96 | `constitution-1982-a45-p1-root-136` | constitution-1982 / 45 | corrected | high | duty / 国家和社会 / 保障残废军人的生活，抚恤烈士家属，优待军人家属 |
| 97 | `constitution-1982-a45-p2-root-137` | constitution-1982 / 45 | corrected | high | duty / 国家和社会 / 帮助安排盲、聋、哑和其他有残疾的公民的劳动、生活和教育 |
| 98 | `constitution-1982-a46-p0-root-138` | constitution-1982 / 46 | needs_legal_review | high | 需拆分复核：同句“有受教育的权利”是right，“有受教育的义务”是duty，模态不同；应拆成两条。固定100行格式下不宜只保留一半，留待法律/建模复核。 |
| 99 | `constitution-1982-a46-p1-root-139` | constitution-1982 / 46 | corrected | high | duty / 国家 / 培养青年、少年、儿童在品德、智力、体质等方面全面发展 |
| 100 | `constitution-1982-a47-p0-root-140` | constitution-1982 / 47 | corrected | high | right / 中华人民共和国公民 / 有进行科学研究、文学艺术创作和其他文化活动的自由 |

## 五、需拆分复核清单

| norm_id | 原文结构 | 应拆分为 |
|---|---|---|
| `constitution-1982-a32-p0-root-94` | 国家保护外国人合法权利利益 + 外国人守法义务 | duty/中华人民共和国/保护在中国境内的外国人的合法权利和利益；duty/在中国境内的外国人/遵守中华人民共和国的法律 |
| `constitution-1982-a33-p2-root-98` | 公民享有权利 + 公民履行义务 | right/任何公民/享有宪法和法律规定的权利；duty/任何公民/履行宪法和法律规定的义务 |
| `constitution-1982-a42-p0-root-123` | 公民有劳动的权利 + 劳动的义务 | right/中华人民共和国公民/劳动；duty/中华人民共和国公民/劳动 |
| `constitution-1982-a46-p0-root-138` | 公民有受教育的权利 + 受教育义务 | right/中华人民共和国公民/受教育；duty/中华人民共和国公民/受教育 |

## 六、校验与限制

- JSONL共100行，norm_id顺序与输入完全一致且100%唯一；每条均含 norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected行的template与applicability成对且字段完整；rejected与needs_legal_review行的修正模板、适用性、引文均为null。
- 本轮只复核分配切片，不推断全库错误率；未修改 inventory、黄金集、源码、normalized原文或Lean文件。完整机器可读修正见 [norm-c093.jsonl](<reviews/round2/norm-review/results/norm-c093.jsonl>)。
