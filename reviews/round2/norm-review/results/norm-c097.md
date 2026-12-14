# norm-c097 规范实例逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c097.jsonl](<reviews/round2/norm-review/slices-compact/norm-c097.jsonl>) 全部 **100** 个实例，对应《中华人民共和国宪法》（`constitution-2018`，2018 年修正文本）第八条至第四十二条，实例序号 35—134。
- 原文依据：[constitution-2018.json](<data/normalized/constitution-2018.json>)；库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>)。100/100 原引文均为对应条文的逐字连续子串；100 个 `norm_id` 均与 inventory 唯一对应。compact slice 的 conditions/exceptions 为字符串，inventory 为带 `polarity`、`scope` 的对象，除表示形式外字段一致。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接涉及宪法本片；本片仍出现其揭示的同型问题：法律/保护对象错作主体、条件整句重复或跨句污染、纯但书独立成例、动作残片及列表错误串联。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中 `constitution-2018` 的 `skipped_fragments=0`，不涉及附件、税率表或事故等级表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5a483004b>)。本轮未修改 inventory、黄金集、源码或 Lean 文件。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋阶段＋例外”为最小规则粒度；所有格、地位、国籍和行政区域划分分别按 `effect`/`definition` 处理，不把权利保护对象或规范来源词当作行为主体。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 2 | 2% |
| corrected | 95 | 95% |
| rejected | 3 | 3% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 94，medium 6，low 0**。medium 主要涉及宪法制度/地位规则的模态映射、特别行政区设立权力的模态，以及第四十二条复合权利义务的单字段建模。

| 修正字段 | 数量 | 主要问题 |
|---|---:|---|
| modality | 68 | other/procedure 泛化，权利、义务、禁止、权力、效果与定义误判 |
| actor_role | 55 | 法律、国家、公民等来源词/保护对象错作主体，复合主体遗漏 |
| action_key | 77 | 条号、序号、主体或整句条件混入动作，对象缺失 |
| stage | 12 | 一般宪法规则误标 execution，逮捕/通信检查应为 investigation |
| conditions | 88 | 整句自指条件、跨句误继承、真实前提缺失 |
| exceptions | 5 | 但书未并入主规则或误作条件 |
| time_scope | 1 | “就职时”未结构化 |
| inherited_from | 9 | 列表错误串联、跨款误继承、代词回指缺失 |
| quote | 5 | 主规则吸收例外或收窄复合引文 |

## 三、主要修正

1. **模态与主体**：国家保护、发展、鼓励、保障等宪法职责由 `other` 改为 `duty`；公民自由、平等、财产、人身、住宅、通信、批评建议、赔偿等改为 `right`；自然资源和土地所有权、武装力量归属、行政区域划分改为 `effect`；国籍规则改为 `definition`；特别行政区设立及制度立法改为 `power`。禁止规范的主体改为实际被禁止的组织、个人、任何人或外国势力，不再一律标为“国家”。
2. **条件与例外**：删除整句自指条件和跨句污染；第九条集体所有法定例外、第十条国家所有土地例外、第三十四条剥夺政治权利例外、第四十条通信检查例外进入 `exceptions`。第四十条原先把但书放在 conditions，现予纠正。
3. **继承关系**：第三十条列表项不再错误串联，也不需要继承被拒绝的列表引导语；第三十二条庇护权不再跨款继承外国人守法义务。仅保留有真实代词回指的第十八条“它们”→root-68、第二十九条“它”→root-90。
4. **阶段**：第二十四条、第三十六条的一般宪法职责由 `execution` 改为 `general`；第三十七条逮捕程序保障由 `execution` 改为 `investigation`；第四十条通信检查保留 `investigation`。
5. **动作**：清除条号、项号、主体残留和条件残片；补足土地使用权转让、外国势力支配、庇护权给予、赔偿取得等动作对象。

## 四、拆分、合并与拒绝

| 实例 | 决定 | 说明 |
|---|---|---|
| root-36 / root-37 | 合并 | 第九条但书并入root-36的exceptions，root-37拒绝独立成例，root-36引文扩展至整款。 |
| root-93 | 拒绝 | “行政区域划分如下”是纯列表引导语；root-94—96各自独立承载划分效果。 |
| root-108 / root-109 | 合并 | 第三十四条剥夺政治权利但书并入root-108，root-109拒绝独立成例，root-108引文扩展至整款。 |
| root-102 | 拆分建议并收窄 | 原引文混合国家保护与外国人守法义务；本实例收窄为duty，保护部分应另拆right/effect。 |
| root-107 | 拆分建议并收窄 | 原引文同时规定权利和义务；本实例收窄为duty，权利部分应另拆right。 |
| root-128 | 拆分建议并收窄 | 原引文同时规定申诉控告检举权和诬告陷害禁止；本实例收窄为prohibition，权利部分应另拆right。 |
| root-132 | 复合规则保留 | 劳动兼具权利与义务；受单模态字段限制以duty承载义务面，建议工程层另拆right。 |

## 五、confirmed_correct 清单

- root-43（第十条第三款）：土地征收/征用补偿权限。
- root-55（第十三条第三款）：私有财产征收/征用补偿权限。
- root-43 与 root-55 的 `permission/国家/general`、动作、公共利益条件、空例外/期间/继承及引文均无需修正。

## 六、100 条逐条裁决

| # | norm_id | 条 | 裁决 | 修正后核心语义 / 拒绝理由 | 置信度 |
|---:|---|---:|---|---|---|
| 1 | `constitution-2018-a8-p2-root-35` | 第八条 | corrected | duty / 国家 / 保护城乡集体经济组织的合法的权利和利益，鼓励、指导和帮助集体经济的发展 | high |
| 2 | `constitution-2018-a9-p0-root-36` | 第九条 | corrected | effect / 国家 / 矿藏、水流、森林、山岭、草原、荒地、滩涂等自然资源属于国家所有，即全民所有；例外=由法律规定属于集体所有的森林和山岭、草原、荒地、滩涂 | high |
| 3 | `constitution-2018-a9-p0-root-37` | 第九条 | rejected | 纯但书例外，无独立行为模态；已并入root-36的exceptions，并由root-36扩展引文覆盖。 | high |
| 4 | `constitution-2018-a9-p1-root-38` | 第九条 | corrected | duty / 国家 / 保障自然资源的合理利用，保护珍贵的动物和植物 | high |
| 5 | `constitution-2018-a9-p1-root-39` | 第九条 | corrected | prohibition / 任何组织或者个人 / 用任何手段侵占或者破坏自然资源 | high |
| 6 | `constitution-2018-a10-p0-root-40` | 第十条 | corrected | effect / 国家 / 城市的土地属于国家所有 | high |
| 7 | `constitution-2018-a10-p1-root-41` | 第十条 | corrected | effect / 集体 / 农村和城市郊区的土地属于集体所有；例外=由法律规定属于国家所有的农村和城市郊区的土地 | high |
| 8 | `constitution-2018-a10-p1-root-42` | 第十条 | corrected | effect / 集体 / 宅基地和自留地、自留山属于集体所有 | high |
| 9 | `constitution-2018-a10-p2-root-43` | 第十条 | confirmed_correct | 维持原实例 | high |
| 10 | `constitution-2018-a10-p3-root-44` | 第十条 | corrected | prohibition / 任何组织或者个人 / 侵占、买卖或者以其他形式非法转让土地 | high |
| 11 | `constitution-2018-a10-p3-root-45` | 第十条 | corrected | permission / 未标明 / 依照法律的规定转让土地的使用权 | high |
| 12 | `constitution-2018-a10-p4-root-46` | 第十条 | corrected | duty / 一切使用土地的组织和个人 / 合理地利用土地 | high |
| 13 | `constitution-2018-a11-p0-root-47` | 第十一条 | corrected | effect / 个体经济、私营经济等非公有制经济 / 是社会主义市场经济的重要组成部分 | medium |
| 14 | `constitution-2018-a11-p1-root-48` | 第十一条 | corrected | duty / 国家 / 保护个体经济、私营经济等非公有制经济的合法的权利和利益 | high |
| 15 | `constitution-2018-a11-p1-root-49` | 第十一条 | corrected | duty / 国家 / 鼓励、支持和引导非公有制经济的发展，并对非公有制经济依法实行监督和管理 | high |
| 16 | `constitution-2018-a12-p0-root-50` | 第十二条 | corrected | prohibition / 未标明 / 侵犯社会主义的公共财产 | medium |
| 17 | `constitution-2018-a12-p1-root-51` | 第十二条 | corrected | duty / 国家 / 保护社会主义的公共财产 | high |
| 18 | `constitution-2018-a12-p1-root-52` | 第十二条 | corrected | prohibition / 任何组织或者个人 / 用任何手段侵占或者破坏国家的和集体的财产 | high |
| 19 | `constitution-2018-a13-p0-root-53` | 第十三条 | corrected | right / 公民 / 合法的私有财产不受侵犯 | high |
| 20 | `constitution-2018-a13-p1-root-54` | 第十三条 | corrected | duty / 国家 / 依照法律规定保护公民的私有财产权和继承权 | high |
| 21 | `constitution-2018-a13-p2-root-55` | 第十三条 | confirmed_correct | 维持原实例 | high |
| 22 | `constitution-2018-a14-p0-root-56` | 第十四条 | corrected | duty / 国家 / 通过提高劳动者的积极性和技术水平，推广先进的科学技术，完善经济管理体制和企业经营管理制度，实行各种形式的社会主义责任制，改进劳动组织，不断提高劳动生产率和经济效益，发展社会生产力 | high |
| 23 | `constitution-2018-a14-p1-root-57` | 第十四条 | corrected | duty / 国家 / 厉行节约，反对浪费 | high |
| 24 | `constitution-2018-a14-p2-root-58` | 第十四条 | corrected | duty / 国家 / 合理安排积累和消费，兼顾国家、集体和个人的利益，逐步改善人民的物质生活和文化生活 | high |
| 25 | `constitution-2018-a14-p3-root-59` | 第十四条 | corrected | duty / 国家 / 建立健全同经济发展水平相适应的社会保障制度 | high |
| 26 | `constitution-2018-a15-p0-root-60` | 第十五条 | corrected | effect / 国家 / 实行社会主义市场经济 | medium |
| 27 | `constitution-2018-a15-p1-root-61` | 第十五条 | corrected | duty / 国家 / 加强经济立法，完善宏观调控 | high |
| 28 | `constitution-2018-a15-p2-root-62` | 第十五条 | corrected | prohibition / 任何组织或者个人 / 扰乱社会经济秩序 | high |
| 29 | `constitution-2018-a16-p0-root-63` | 第十六条 | corrected | right / 国有企业 / 自主经营 | high |
| 30 | `constitution-2018-a16-p1-root-64` | 第十六条 | corrected | duty / 国有企业 / 通过职工代表大会和其他形式实行民主管理 | high |
| 31 | `constitution-2018-a17-p0-root-65` | 第十七条 | corrected | right / 集体经济组织 / 独立进行经济活动 | high |
| 32 | `constitution-2018-a17-p1-root-66` | 第十七条 | corrected | duty / 集体经济组织 / 实行民主管理，依照法律规定选举和罢免管理人员，决定经营管理的重大问题 | high |
| 33 | `constitution-2018-a18-p0-root-67` | 第十八条 | corrected | permission / 外国的企业和其他经济组织或者个人 / 依照中华人民共和国法律的规定在中国投资，同中国的企业或者其他经济组织进行各种形式的经济合作 | high |
| 34 | `constitution-2018-a18-p1-root-68` | 第十八条 | corrected | duty / 在中国境内的外国企业和其他外国经济组织以及中外合资经营的企业 / 遵守中华人民共和国的法律 | high |
| 35 | `constitution-2018-a18-p1-root-69` | 第十八条 | corrected | right / 在中国境内的外国企业和其他外国经济组织以及中外合资经营的企业 / 合法的权利和利益受中华人民共和国法律的保护 | high |
| 36 | `constitution-2018-a19-p0-root-70` | 第十九条 | corrected | duty / 国家 / 发展社会主义的教育事业，提高全国人民的科学文化水平 | high |
| 37 | `constitution-2018-a19-p1-root-71` | 第十九条 | corrected | duty / 国家 / 举办各种学校，普及初等义务教育，发展中等教育、职业教育和高等教育，并且发展学前教育 | high |
| 38 | `constitution-2018-a19-p2-root-72` | 第十九条 | corrected | duty / 国家 / 发展各种教育设施，扫除文盲，对工人、农民、国家工作人员和其他劳动者进行政治、文化、科学、技术、业务的教育，鼓励自学成才 | high |
| 39 | `constitution-2018-a19-p3-root-73` | 第十九条 | corrected | duty / 国家 / 鼓励集体经济组织、国家企业事业组织和其他社会力量依照法律规定举办各种教育事业 | high |
| 40 | `constitution-2018-a19-p4-root-74` | 第十九条 | corrected | duty / 国家 / 推广全国通用的普通话 | high |
| 41 | `constitution-2018-a20-p0-root-75` | 第二十条 | corrected | duty / 国家 / 发展自然科学和社会科学事业，普及科学和技术知识，奖励科学研究成果和技术发明创造 | high |
| 42 | `constitution-2018-a21-p0-root-76` | 第二十一条 | corrected | duty / 国家 / 发展医疗卫生事业，发展现代医药和我国传统医药，鼓励和支持农村集体经济组织、国家企业事业组织和街道组织举办各种医疗卫生设施，开展群众性的卫生活动，保护人民健康 | high |
| 43 | `constitution-2018-a21-p1-root-77` | 第二十一条 | corrected | duty / 国家 / 发展体育事业，开展群众性的体育活动，增强人民体质 | high |
| 44 | `constitution-2018-a22-p0-root-78` | 第二十二条 | corrected | duty / 国家 / 发展为人民服务、为社会主义服务的文学艺术事业、新闻广播电视事业、出版发行事业、图书馆博物馆文化馆和其他文化事业，开展群众性的文化活动 | high |
| 45 | `constitution-2018-a22-p1-root-79` | 第二十二条 | corrected | duty / 国家 / 保护名胜古迹、珍贵文物和其他重要历史文化遗产 | high |
| 46 | `constitution-2018-a23-p0-root-80` | 第二十三条 | corrected | duty / 国家 / 培养为社会主义服务的各种专业人才，扩大知识分子的队伍，创造条件，充分发挥他们在社会主义现代化建设中的作用 | high |
| 47 | `constitution-2018-a24-p0-root-81` | 第二十四条 | corrected | duty / 国家 / 通过普及理想教育、道德教育、文化教育、纪律和法制教育，通过在城乡不同范围的群众中制定和执行各种守则、公约，加强社会主义精神文明的建设 | high |
| 48 | `constitution-2018-a24-p1-root-82` | 第二十四条 | corrected | duty / 国家 / 倡导社会主义核心价值观，提倡爱祖国、爱人民、爱劳动、爱科学、爱社会主义的公德，在人民中进行爱国主义、集体主义和国际主义、共产主义的教育，进行辩证唯物主义和历史唯物主义的教育，反对资本主义的、封建主义的和其他的腐朽思想 | high |
| 49 | `constitution-2018-a25-p0-root-83` | 第二十五条 | corrected | duty / 国家 / 推行计划生育，使人口的增长同经济和社会发展计划相适应 | high |
| 50 | `constitution-2018-a26-p0-root-84` | 第二十六条 | corrected | duty / 国家 / 保护和改善生活环境和生态环境，防治污染和其他公害 | high |
| 51 | `constitution-2018-a26-p1-root-85` | 第二十六条 | corrected | duty / 国家 / 组织和鼓励植树造林，保护林木 | high |
| 52 | `constitution-2018-a27-p0-root-86` | 第二十七条 | corrected | duty / 一切国家机关 / 实行精简的原则，实行工作责任制，实行工作人员的培训和考核制度，不断提高工作质量和工作效率，反对官僚主义 | high |
| 53 | `constitution-2018-a27-p1-root-87` | 第二十七条 | corrected | duty / 一切国家机关和国家工作人员 / 依靠人民的支持，经常保持同人民的密切联系，倾听人民的意见和建议，接受人民的监督，努力为人民服务 | high |
| 54 | `constitution-2018-a27-p2-root-88` | 第二十七条 | corrected | duty / 国家工作人员 / 依照法律规定公开进行宪法宣誓 | high |
| 55 | `constitution-2018-a28-p0-root-89` | 第二十八条 | corrected | duty / 国家 / 维护社会秩序，镇压叛国和其他危害国家安全的犯罪活动，制裁危害社会治安、破坏社会主义经济和其他犯罪的活动，惩办和改造犯罪分子 | high |
| 56 | `constitution-2018-a29-p0-root-90` | 第二十九条 | corrected | effect / 人民 / 武装力量属于人民 | medium |
| 57 | `constitution-2018-a29-p0-root-91` | 第二十九条 | corrected | duty / 武装力量 / 巩固国防，抵抗侵略，保卫祖国，保卫人民的和平劳动，参加国家建设事业，努力为人民服务 | high |
| 58 | `constitution-2018-a29-p1-root-92` | 第二十九条 | corrected | duty / 国家 / 加强武装力量的革命化、现代化、正规化的建设，增强国防力量 | high |
| 59 | `constitution-2018-a30-p0-root-93` | 第三十条 | rejected | “行政区域划分如下”仅为列表引导语，无独立规范谓语；拒绝独立实例，第（一）至（三）项各自直接承载划分效果。 | high |
| 60 | `constitution-2018-a30-p1-一-94` | 第三十条 | corrected | effect / 全国 / 分为省、自治区、直辖市 | high |
| 61 | `constitution-2018-a30-p2-二-95` | 第三十条 | corrected | effect / 省、自治区 / 分为自治州、县、自治县、市 | high |
| 62 | `constitution-2018-a30-p3-三-96` | 第三十条 | corrected | effect / 县、自治县 / 分为乡、民族乡、镇 | high |
| 63 | `constitution-2018-a30-p4-root-97` | 第三十条 | corrected | effect / 直辖市和较大的市 / 分为区、县 | high |
| 64 | `constitution-2018-a30-p4-root-98` | 第三十条 | corrected | effect / 自治州 / 分为县、自治县、市 | high |
| 65 | `constitution-2018-a30-p5-root-99` | 第三十条 | corrected | effect / 自治区、自治州、自治县 / 都是民族自治地方 | high |
| 66 | `constitution-2018-a31-p0-root-100` | 第三十一条 | corrected | power / 国家 / 设立特别行政区 | medium |
| 67 | `constitution-2018-a31-p0-root-101` | 第三十一条 | corrected | power / 全国人民代表大会 / 按照具体情况以法律规定在特别行政区内实行的制度 | high |
| 68 | `constitution-2018-a32-p0-root-102` | 第三十二条 | corrected | duty / 在中国境内的外国人 / 遵守中华人民共和国的法律 | high |
| 69 | `constitution-2018-a32-p1-root-103` | 第三十二条 | corrected | permission / 中华人民共和国 / 给予受庇护的权利 | high |
| 70 | `constitution-2018-a33-p0-root-104` | 第三十三条 | corrected | definition / 具有中华人民共和国国籍的人 / 是中华人民共和国公民 | high |
| 71 | `constitution-2018-a33-p1-root-105` | 第三十三条 | corrected | right / 中华人民共和国公民 / 在法律面前一律平等 | high |
| 72 | `constitution-2018-a33-p2-root-106` | 第三十三条 | corrected | duty / 国家 / 尊重和保障人权 | high |
| 73 | `constitution-2018-a33-p3-root-107` | 第三十三条 | corrected | duty / 公民 / 履行宪法和法律规定的义务 | high |
| 74 | `constitution-2018-a34-p0-root-108` | 第三十四条 | corrected | right / 年满十八周岁的中华人民共和国公民 / 享有选举权和被选举权；例外=依照法律被剥夺政治权利的人 | high |
| 75 | `constitution-2018-a34-p0-root-109` | 第三十四条 | rejected | 纯但书例外，不是程序规范；已并入root-108的exceptions，并由root-108扩展引文覆盖。 | high |
| 76 | `constitution-2018-a35-p0-root-110` | 第三十五条 | corrected | right / 中华人民共和国公民 / 享有言论、出版、集会、结社、游行、示威的自由 | high |
| 77 | `constitution-2018-a36-p0-root-111` | 第三十六条 | corrected | right / 中华人民共和国公民 / 享有宗教信仰自由 | high |
| 78 | `constitution-2018-a36-p1-root-112` | 第三十六条 | corrected | prohibition / 任何国家机关、社会团体和个人 / 强制公民信仰宗教或者不信仰宗教 | high |
| 79 | `constitution-2018-a36-p1-root-113` | 第三十六条 | corrected | prohibition / 任何国家机关、社会团体和个人 / 歧视信仰宗教的公民和不信仰宗教的公民 | high |
| 80 | `constitution-2018-a36-p2-root-114` | 第三十六条 | corrected | duty / 国家 / 保护正常的宗教活动 | high |
| 81 | `constitution-2018-a36-p2-root-115` | 第三十六条 | corrected | prohibition / 任何人 / 利用宗教进行破坏社会秩序、损害公民身体健康、妨碍国家教育制度的活动 | high |
| 82 | `constitution-2018-a36-p3-root-116` | 第三十六条 | corrected | prohibition / 外国势力 / 支配宗教团体和宗教事务 | high |
| 83 | `constitution-2018-a37-p0-root-117` | 第三十七条 | corrected | right / 中华人民共和国公民 / 人身自由不受侵犯 | high |
| 84 | `constitution-2018-a37-p1-root-118` | 第三十七条 | corrected | procedure / 公民 / 不受逮捕 | high |
| 85 | `constitution-2018-a37-p2-root-119` | 第三十七条 | corrected | prohibition / 未标明 / 非法拘禁和以其他方法非法剥夺或者限制公民的人身自由 | high |
| 86 | `constitution-2018-a37-p2-root-120` | 第三十七条 | corrected | prohibition / 未标明 / 非法搜查公民的身体 | high |
| 87 | `constitution-2018-a38-p0-root-121` | 第三十八条 | corrected | right / 中华人民共和国公民 / 人格尊严不受侵犯 | high |
| 88 | `constitution-2018-a38-p0-root-122` | 第三十八条 | corrected | prohibition / 未标明 / 用任何方法对公民进行侮辱、诽谤和诬告陷害 | high |
| 89 | `constitution-2018-a39-p0-root-123` | 第三十九条 | corrected | right / 中华人民共和国公民 / 住宅不受侵犯 | high |
| 90 | `constitution-2018-a39-p0-root-124` | 第三十九条 | corrected | prohibition / 未标明 / 非法搜查或者非法侵入公民的住宅 | high |
| 91 | `constitution-2018-a40-p0-root-125` | 第四十条 | corrected | right / 中华人民共和国公民 / 通信自由和通信秘密受法律的保护 | high |
| 92 | `constitution-2018-a40-p0-root-126` | 第四十条 | corrected | prohibition / 任何组织或者个人 / 以任何理由侵犯公民的通信自由和通信秘密；例外=因国家安全或者追查刑事犯罪的需要，由公安机关或者检察机关依照法律规定的程序对通信进行检查 | high |
| 93 | `constitution-2018-a41-p0-root-127` | 第四十一条 | corrected | right / 中华人民共和国公民 / 对任何国家机关和国家工作人员提出批评和建议 | high |
| 94 | `constitution-2018-a41-p0-root-128` | 第四十一条 | corrected | prohibition / 公民 / 捏造或者歪曲事实进行诬告陷害 | high |
| 95 | `constitution-2018-a41-p1-root-129` | 第四十一条 | corrected | duty / 有关国家机关 / 查清事实，负责处理 | high |
| 96 | `constitution-2018-a41-p1-root-130` | 第四十一条 | corrected | prohibition / 任何人 / 压制和打击报复 | high |
| 97 | `constitution-2018-a41-p2-root-131` | 第四十一条 | corrected | right / 受到损失的人 / 依照法律规定取得赔偿 | high |
| 98 | `constitution-2018-a42-p0-root-132` | 第四十二条 | corrected | duty / 中华人民共和国公民 / 劳动 | medium |
| 99 | `constitution-2018-a42-p1-root-133` | 第四十二条 | corrected | duty / 国家 / 通过各种途径创造劳动就业条件，加强劳动保护，改善劳动条件，提高劳动报酬和福利待遇 | high |
| 100 | `constitution-2018-a42-p2-root-134` | 第四十二条 | corrected | duty / 有劳动能力的公民 / 劳动 | high |

## 七、校验与限制

- JSONL 共 **100 行**，`norm_id` 100/100 唯一且与输入顺序一致；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 95 个 corrected 均含完整模板和 applicability；confirmed_correct 与 rejected 的修正模板、适用性、引文和继承均为 null。corrected 行均显式给出完整 `corrected_inherited_from`（可为空列表）。
- 非空 `corrected_quote` 共 **5** 条：root-36、root-108 扩展引文吸收但书；root-102、root-107、root-128 收窄复合引文。所有非空引文均已校验为对应 normalized 条文的连续子串。
- 非空继承仅 root-69→root-68、root-91→root-90；无自引用，目标均在原切片内。
- 本报告只覆盖分配的 100 个实例，不推断全库错误率。root-102、root-107、root-128、root-132 的补充拆分是工程层建议，本轮仍严格保持输出 100 行，不新增或删除输入 `norm_id`。
- 所有可落地修正以 [norm-c097.jsonl](<reviews/round2/norm-review/results/norm-c097.jsonl>) 的完整字段为准。
