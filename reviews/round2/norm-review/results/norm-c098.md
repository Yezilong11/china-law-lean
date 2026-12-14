# norm-c098 规范实例复核报告

复核对象：[norm-c098.jsonl](<china-law-lean/reviews/round2/norm-review/slices-compact/norm-c098.jsonl>) 的 **100** 个实例，全部属于 [constitution-2018.json](<china-law-lean/data/normalized/constitution-2018.json>)《中华人民共和国宪法（2018年修正文本）》第42—67条。

## 一、范围、方法与总体结论

- 逐条读取 normalized 条文，并与 [inventory_v2.json](<china-law-lean/data/semantic/inventory_v2.json>)（schema_version=3，宪法文档共434条规范）中的 template、span、applicability、inherited_from、table 对应字段比对。compact 切片将 exceptions 对象展平为文本；除这一表示差异外，目标字段无差异。
- 100/100 原 quote 均为对应条文的逐字连续子串，quote_sha256 全部匹配；100/100 为 region=main、table={}。宪法文档 skipped_fragments=0。
- 已读取 [major-defects.md](<china-law-lean/reviews/legal-experts/major-defects.md>)、[major-defects.json](<china-law-lean/reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<china-law-lean/reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<china-law-lean/reviews/legal-experts/skipped-fragments.json>)。两份报告不直接涉及宪法，但其“对象不得替代主体、动作不得为连接词/整句残片、条件不得污染、枚举与但书须正确归并”的口径直接适用。
- 官方文本来源：国家法律法规数据库 [《中华人民共和国宪法（2018年修正文本）》](<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%AE%AA%E6%B3%95%EF%BC%882018%E5%B9%B4%E4%BF%AE%E6%AD%A3%E6%96%87%E6%9C%AC%EF%BC%89&id=2c909fdd678bf17901678bf5a483004b>)。URL 直接取自 normalized 文档 source.detail_url，未猜造。
- 判定粒度：以“主体＋触发条件＋动作/法律效果＋阶段＋例外”为最小规则。第62、67条职权总起保留为父规范，具体职权分项继承；第63条罢免对象清单和第65条常委会组成清单并入各自父规范，拒绝对象/成员碎片。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 2 | 2% |
| corrected | 88 | 88% |
| rejected | 10 | 10% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| 置信度 | 数量 |
|---|---:|
| high | 94 |
| medium | 6 |
| low | 0 |

88 个 corrected 实例的字段修正分布（同一实例可涉及多项）：

| 字段 | 修正数 |
|---|---:|
| modality | 72 |
| actor_role | 61 |
| action_key | 81 |
| stage | 27 |
| conditions | 83 |
| exceptions | 2 |
| time_scope | 6 |
| priority | 2 |
| inherited_from | 39 |
| quote | 3 |

confirmed_correct：`constitution-2018-a51-p0-root-159`、`constitution-2018-a53-p0-root-161`。

rejected：`constitution-2018-a63-p1-一-200`、`constitution-2018-a63-p2-二-201`、`constitution-2018-a63-p3-三-202`、`constitution-2018-a63-p4-四-203`、`constitution-2018-a63-p5-五-204`、`constitution-2018-a63-p6-六-205`、`constitution-2018-a65-p1-root-209`、`constitution-2018-a65-p2-root-210`、`constitution-2018-a65-p3-root-211`、`constitution-2018-a65-p4-root-212`。

corrected_quote 非空：`constitution-2018-a63-p0-root-199`、`constitution-2018-a65-p0-root-208`、`constitution-2018-a67-p13-十三-231`。其中 root-199/root-208 为并入清单而扩展引文，root-231 为拆分而收窄引文；三者均为 normalized 对应条文的连续原文。

## 三、主要缺陷

1. **模态泛化与误判**：基本权利、义务、宪法权力大量标为 other；权利未标 right，国家义务未标 duty，职权配置未标 power；程序规则与执行阶段混用。
2. **主体错绑**：国家、法律、人民法院、国务院、人民检察院、人员等被当作规范主体；应分别为国家/社会、公民/劳动者/夫妻/父母子女、全国人大及其常委会、被禁行为的未标明主体。
3. **动作残片**：条号和项号残留；“有适当名额的代表”“作的部分调整方案”“超过两届”“罢免下列人员”等缺动作核心或对象；被动保障句把保障主体写成退休人员。
4. **条件污染与跨句继承**：上一句义务、主体短语、整句规范被写入 conditions；“下列”成为空转条件；第60、62、65、67条尤甚。
5. **例外与期限丢失**：第67条第（二）项“除……以外”和第（三）项但书未正确进入 exceptions；第60、66条期限方向、任职届数未完整保存。
6. **列表粒度**：第63条六个罢免对象、第65条四个组成成员不是独立规范；第62、67条具体职权分项则应以父规范为主体重建主体和语境。

## 四、需工程修复清单

### P0：语义与规范身份

1. 应用90条完整 corrected_template/corrected_applicability；确认2条；拒绝10条清单碎片。
2. 第63条 root-199 扩展为包含六类人员的完整罢免权；root-200—205 拒绝并并入 root-199。
3. 第65条 root-208 扩展为包含委员长、副委员长若干人、秘书长、委员若干人的完整组成定义；root-209—212 拒绝并并入 root-208。
4. 第62条 root-181—198、第67条 root-219—234 分别直接继承 root-180、root-218；不得继承相邻分项。
5. root-167 继承 root-166；root-144 继承 root-143；root-170 继承 root-169；root-176 继承 root-175；root-175 继承 root-174。
6. root-231 收窄为任免规则；另新增“批准省、自治区、直辖市人民检察院检察长任免”的 power 实例，不得附加最高人民检察院检察长提请条件。

### P1：需新增的拆分规范

- root-147：受教育的 right 与 duty 拆分。
- root-155：父母抚养教育未成年子女、成年子女赡养扶助父母拆为两条 duty。
- root-162：另增公民维护祖国安全、荣誉和利益的 duty；本行保留禁止危害行为。
- root-177：会议每年举行一次与常委会召集拆为两条 procedure。
- root-214：选举常委会组成人员与罢免常委会组成人员拆为两条 power。
- root-219：解释宪法与监督宪法实施拆为两条 power。
- root-231：任免最高人民检察院有关人员与批准省级检察院检察长任免拆为两条 power。

### P2：字段与元数据

- 将宪法权力统一映射为 power，基本权利映射为 right，国家义务映射为 duty；不要再以 other 代替可识别模态。
- 第62、67条中的人事选举、决定、审查批准使用 decision；宪法地位、立法权、监督权、组成和期限规则使用 general，不使用 execution。
- 清理“下列”、条号、项号、整句义务和跨句主体污染；root-175、root-220、root-221 的 priority=exception。
- 引文只需改 root-199、root-208、root-231；其余 corrected_quote=null。table 全部保持 {}。

## 五、需仲裁清单（无 needs_legal_review）

本轮没有实体法疑义，故 needs_legal_review=0。medium 置信度来自以下建模口径，建议首席复核统一：

| 争点 | 本稿处理 | 备选 | 涉及实例 |
|---|---|---|---|
| 第62、67条职权总起是否独立成规范 | 保留为 power 父规范，分项继承 | 拒绝总起，由分项直接携带主体 | root-180、root-218 |
| 第63、65条清单粒度 | 并入一条完整罢免权/组成定义，拒绝碎片 | 每个对象/成员各成一条继承规则 | root-199—205、root-208—212 |
| 权利和义务同句 | root-147 以 right 为主并保留义务文本，工程拆分 | schema 增加复合模态字段 | root-147 |
| 同句复合义务/权力 | 本稿保留复合动作并列出拆分建议 | 立即全部拆成独立实例 | root-155、root-177、root-214、root-219 |
| 国家“提倡”条款 | 视为 duty | 视为政策宣示 other | root-136、root-137 |
| 人事决定阶段 | decision | general | 第62、67条人事分项 |

## 六、与历史缺陷报告的交叉核对

- major-defects 两项案例（劳动合同责任、立法法备案审查）不在本片，但本片存在同型失败：审查/规制对象替代主体（如国务院、人民法院、人民检察院、法律被当作主体）、“根据/依照”引发程序误判、动作在连接词处截断、条件丢失或污染。
- skipped-fragments 报告涉及的15个文档不含宪法；inventory 中宪法 skipped_fragments=0，本片100条均在 main 且 table={}。因此无需恢复附件/表格碎片，也不存在表号正则误命中。
- 本片所有 quote_sha256 与 inventory 匹配；未修改 inventory、黄金集、normalized、源码或 Lean 文件。

## 七、逐条裁决表

完整 corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、evidence 和 official_url 见 [norm-c098.jsonl](<china-law-lean/reviews/round2/norm-review/results/norm-c098.jsonl>)。

| # | norm_id（去文档前缀） | verdict | confidence | 关键依据 |
|---:|---|---|---|---|
| 1 | `a42-p2-root-135` | corrected | high | 义务主体应限定为国有企业和城乡集体经济组织的劳动者，不能泛化为所有劳动者；主体短语不是适用条件。模态、动作和一般阶段正确。 原引文逐字准确，region=main、table={} 正确。 |
| 2 | `a42-p2-root-136` | corrected | high | 这是国家倡导并奖励的宪法义务，other 过泛；action_key 不应重复主体，且不得继承上一句劳动者条件。 原引文逐字准确，region=main、table={} 正确。 |
| 3 | `a42-p2-root-137` | corrected | high | 国家承担提倡义务劳动的规范义务，other 应改为 duty；上一句劳动者条件与本句无关。 原引文逐字准确，region=main、table={} 正确。 |
| 4 | `a42-p3-root-138` | corrected | high | 国家对就业前公民负有训练义务；整句义务被重复写入 conditions，仅保留适用对象“就业前的公民”。 原引文逐字准确，region=main、table={} 正确。 |
| 5 | `a43-p0-root-139` | corrected | high | “有休息的权利”是基本权利，other 应改为 right；action_key 不得含条号和权利宣告全文，条件不应重复整句。 原引文逐字准确，region=main、table={} 正确。 |
| 6 | `a43-p1-root-140` | corrected | high | 国家发展休息休养设施、规定工时和休假制度是义务性规范；动作应保留两个并列行为，整句不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 7 | `a44-p0-root-141` | corrected | high | “依照法律规定”是行为方式而非独立程序模态；国家实行退休制度应标 duty，action_key 去掉条号，整句不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 8 | `a44-p0-root-142` | corrected | high | 被动保障句的义务主体是国家和社会，不是退休人员；other 应改为 duty，conditions 仅保留退休人员这一适用对象。 原引文逐字准确，region=main、table={} 正确。 |
| 9 | `a45-p0-root-143` | corrected | high | 这是公民取得物质帮助的基本权利，不是 other；三个法定触发事由应完整保留为择一条件，action_key 去条号。 原引文逐字准确，region=main、table={} 正确。 |
| 10 | `a45-p0-root-144` | corrected | high | 国家负有发展相关事业的义务；“这些权利”指第45条前句物质帮助权，应通过 inherited_from 关联 root-143，而不是把整句义务当作条件。 原引文逐字准确，region=main、table={} 正确。 |
| 11 | `a45-p1-root-145` | corrected | high | 义务主体是“国家和社会”，不能仅标国家；三个并列保障义务应完整保留，整句不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 12 | `a45-p2-root-146` | corrected | high | 义务主体应补“社会”；适用对象为盲、聋、哑和其他有残疾的公民，不能把整句义务重复作为条件。 原引文逐字准确，region=main、table={} 正确。 |
| 13 | `a46-p0-root-147` | corrected | medium | 本条同时确认受教育权利和义务。单模态 schema 下以 right 为主并在 action_text 保留义务成分；工程上应拆成 right 与 duty 两条。action_key 去条号，整句权利宣告不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 14 | `a46-p1-root-148` | corrected | high | 国家培养青少年全面发展的义务不应标 other；动作完整，conditions 不得重复整句。 原引文逐字准确，region=main、table={} 正确。 |
| 15 | `a47-p0-root-149` | corrected | high | 这是公民进行科学研究、文学艺术创作和其他文化活动的自由权，other 应改为 right；去条号并清除整句条件。 原引文逐字准确，region=main、table={} 正确。 |
| 16 | `a47-p0-root-150` | corrected | high | 国家鼓励帮助的对象须同时满足“从事相关文化事业”和“创造性工作有益于人民”；other 应改为 duty，条件不能吞入“给以鼓励和帮助”这一动作。 原引文逐字准确，region=main、table={} 正确。 |
| 17 | `a48-p0-root-151` | corrected | high | 妇女平等权主体明确，原未标明错误；模态应为 right，action_key 去条号，权利全文不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 18 | `a48-p1-root-152` | corrected | high | 国家保护妇女权益、实行同工同酬、培养选拔妇女干部均属义务；other 过泛，三个动作须完整保留。 原引文逐字准确，region=main、table={} 正确。 |
| 19 | `a49-p0-root-153` | corrected | high | 被动保护句的义务主体是国家，动作是保护婚姻、家庭、母亲和儿童；other 应改为 duty，清除条号与整句条件。 原引文逐字准确，region=main、table={} 正确。 |
| 20 | `a49-p1-root-154` | corrected | high | 义务主体是夫妻双方，不是国家；“有……义务”应标 duty，整句不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 21 | `a49-p2-root-155` | corrected | medium | 同句包含两个义务主体和两个不同对象：父母对未成年子女、成年子女对父母。原国家主体错误；本行以复合 duty 保留，工程上应拆成两条独立义务。 原引文逐字准确，region=main、table={} 正确。 |
| 22 | `a49-p3-root-156` | corrected | high | 一般禁止规范未列明具体被禁止主体，不能标国家；破坏婚姻自由是完整禁止对象。上一款抚养赡养义务不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 23 | `a49-p3-root-157` | corrected | high | 一般禁止规范未列明具体被禁止主体，不能标国家；虐待老人、妇女和儿童是完整禁止对象，且与 root-156 是同句平行禁止而非继承。 原引文逐字准确，region=main、table={} 正确。 |
| 24 | `a50-p0-root-158` | corrected | high | 保护主体是中华人民共和国，不是未标明；这是国家保护义务，other 应改为 duty，action_key 去条号并保留两类保护对象。 原引文逐字准确，region=main、table={} 正确。 |
| 25 | `a51-p0-root-159` | confirmed_correct | high | 第51条禁止公民在行使自由和权利时损害国家、社会、集体利益和其他公民合法自由权利；prohibition、公民主体、完整禁止对象、行使自由权利的条件、general 阶段、空例外/期间/继承及准确引文均正确。 原引文逐字准确，region=main、table={} 正确。 |
| 26 | `a52-p0-root-160` | corrected | high | “有维护……的义务”应标 duty；action_key 去条号，义务全文不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 27 | `a53-p0-root-161` | confirmed_correct | high | 第53条公民必须遵守宪法和法律、保守国家秘密、爱护公共财产、遵守劳动纪律、遵守公共秩序、尊重社会公德；duty、公民主体、六项义务完整、general 阶段、空条件/例外/期间/继承及准确引文均正确。 原引文逐字准确，region=main、table={} 正确。 |
| 28 | `a54-p0-root-162` | corrected | high | 禁止模态和公民主体正确，但“有维护……的义务”是同句前一个独立义务，不是本禁止规范的条件；本行仅保留禁止危害行为，工程上应另增维护安全、荣誉和利益的 duty。 原引文逐字准确，region=main、table={} 正确。 |
| 29 | `a55-p0-root-163` | corrected | high | “神圣职责”构成公民义务，other 应改为 duty；action_key 去条号，职责宣告不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 30 | `a55-p1-root-164` | corrected | high | “光荣义务”应标 duty，主体是公民而不是法律；“依照法律”是行为方式，不是程序模态，整句不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 31 | `a56-p0-root-165` | corrected | high | 纳税是公民法定义务，procedure 应改为 duty；action_key 去条号，conditions 不得重复义务全文。 原引文逐字准确，region=main、table={} 正确。 |
| 32 | `a57-p0-root-166` | corrected | high | 这是国家机构地位宣示，other 可保留；action_key 应去条号和国家全称，conditions 为空正确。 原引文逐字准确，region=main、table={} 正确。 |
| 33 | `a57-p0-root-167` | corrected | high | “它”指全国人民代表大会，actor_role 应为全国人民代表大会而非常务委员会；定义性机构关系不是条件，应继承 root-166 解决指代。 原引文逐字准确，region=main、table={} 正确。 |
| 34 | `a58-p0-root-168` | corrected | high | 这是国家立法权配置，other 应改为 power；复合主体必须完整，action_key 去条号。 原引文逐字准确，region=main、table={} 正确。 |
| 35 | `a59-p0-root-169` | corrected | high | 本句定义全国人民代表大会的代表组成，宜标 definition；action_key 去条号，组成内容不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 36 | `a59-p0-root-170` | corrected | medium | 这是全国人民代表大会代表组成中的少数民族名额保障要求，不能仅以“有适当名额的代表”残片作动作；主体和代表组成语境承接 root-169，故补继承。 原引文逐字准确，region=main、table={} 正确。 |
| 37 | `a59-p1-root-171` | corrected | high | 选举主持机关是全国人大常委会，不是全国人民代表大会；这是程序安排，action_key 应去掉宾语化整句并保留“主持”动作。 原引文逐字准确，region=main、table={} 正确。 |
| 38 | `a59-p2-root-172` | corrected | high | “由法律规定”是立法权限配置，不是全国人大自身的组成规则；actor 不得为全国人大或法律文本，action_key 去条号并保留完整对象。 原引文逐字准确，region=main、table={} 正确。 |
| 39 | `a60-p0-root-173` | corrected | high | 这是任期规则，other 可保留；action_key 去条号，time_scope 应明确“每届五年”。 原引文逐字准确，region=main、table={} 正确。 |
| 40 | `a60-p1-root-174` | corrected | high | 义务主体和动作正确；conditions 不应混入主体，time_scope 不能只写“两个月”而丢失“任期届满以前”的截止方向。 原引文逐字准确，region=main、table={} 正确。 |
| 41 | `a60-p1-root-175` | corrected | high | 许可主体是全国人大常委会，不是“人员”；不能选举的非常情况和三分之二多数通过均为法定前提。该规则是 root-174 正常选举期限的例外安排，应标 priority=exception 并继承正常期限规则。 原引文逐字准确，region=main、table={} 正确。 |
| 42 | `a60-p1-root-176` | corrected | high | 义务主体承前为全国人大常委会；非常情况结束是触发条件，一年是自结束起算的期限。应继承 root-175 的非常情况语境。 原引文逐字准确，region=main、table={} 正确。 |
| 43 | `a61-p0-root-177` | corrected | medium | 同句包含会议每年举行一次和常委会召集两个程序规则；原 other、整句动作和缺期间均不妥。本行以复合 procedure 保留，工程上可拆为会议频率与召集义务两条。 原引文逐字准确，region=main、table={} 正确。 |
| 44 | `a61-p0-root-178` | corrected | high | 临时召集主体是全国人大常委会；五分之一以上代表只是提议触发条件，不是召集主体。两个触发条件为或者关系，必须保留择一语义。 原引文逐字准确，region=main、table={} 正确。 |
| 45 | `a61-p1-root-179` | corrected | high | 这是会议程序安排，other 应改为 procedure；conditions 仅保留会议举行时，不得重复动作全文。 原引文逐字准确，region=main、table={} 正确。 |
| 46 | `a62-p0-root-180` | corrected | medium | 保留为职权列举的父规范，power 比 other 准确；action_key 去条号并不再以“下列”占位作条件。各分项继承本父规范，具体可执行内容由分项承载。 原引文逐字准确，region=main、table={} 正确。 |
| 47 | `a62-p1-一-181` | corrected | high | 第62条总起主体是全国人民代表大会；修改宪法是其宪法权力，不是 other。去序号，conditions 不得为“下列”。 原引文逐字准确，region=main、table={} 正确。 |
| 48 | `a62-p2-二-182` | corrected | high | 监督宪法实施是全国人民代表大会的宪法权力；去序号，监督对象不是适用条件。 原引文逐字准确，region=main、table={} 正确。 |
| 49 | `a62-p3-三-183` | corrected | high | 主体是全国人民代表大会而不是国家；这是立法权力，other 应改为 power，去序号并保留完整基本法律范围。 原引文逐字准确，region=main、table={} 正确。 |
| 50 | `a62-p4-四-184` | corrected | high | 选举主体是全国人民代表大会，不是国家；这是宪法配置的人事决定权力，去序号并清除“下列”条件。 原引文逐字准确，region=main、table={} 正确。 |
| 51 | `a62-p5-五-185` | corrected | high | 决定主体是全国人民代表大会，不是国务院；主席提名是法定程序条件，动作去序号并保留决定对象。 原引文逐字准确，region=main、table={} 正确。 |
| 52 | `a62-p5-五-186` | corrected | high | 决定主体是全国人民代表大会，不是国务院；总理提名是条件，动作对象完整，不得把整句作为条件。 原引文逐字准确，region=main、table={} 正确。 |
| 53 | `a62-p6-六-187` | corrected | high | 选举主体是全国人民代表大会，不是国务院；这是宪法人事权力，去序号并清除“下列”条件。 原引文逐字准确，region=main、table={} 正确。 |
| 54 | `a62-p6-六-188` | corrected | high | 决定主体是全国人民代表大会，不是“人员”；中央军委主席提名是条件，动作去序号并保留完整对象。 原引文逐字准确，region=main、table={} 正确。 |
| 55 | `a62-p7-七-189` | corrected | high | 选举主体是全国人民代表大会，不是国家；去序号并清除“下列”条件。 原引文逐字准确，region=main、table={} 正确。 |
| 56 | `a62-p8-八-190` | corrected | high | 选举主体是全国人民代表大会，最高人民法院只是被选举职务所在机关；去序号并清除“下列”条件。 原引文逐字准确，region=main、table={} 正确。 |
| 57 | `a62-p9-九-191` | corrected | high | 选举主体是全国人民代表大会，最高人民检察院只是被选举职务所在机关；去序号并清除“下列”条件。 原引文逐字准确，region=main、table={} 正确。 |
| 58 | `a62-p10-十-192` | corrected | high | 主体是全国人民代表大会而不是人民检察院；审查批准是宪法决定权力，不是 execution；去序号并清除整句条件。 原引文逐字准确，region=main、table={} 正确。 |
| 59 | `a62-p11-十一-193` | corrected | high | 主体是全国人民代表大会而不是国家；预算审查批准是决定阶段而非执行阶段，去序号并清除整句条件。 原引文逐字准确，region=main、table={} 正确。 |
| 60 | `a62-p12-十二-194` | corrected | high | 主体是全国人民代表大会，全国人大常委会是决定作出者/监督对象；这是宪法监督与决定权力，不是 procedure 或 execution。 原引文逐字准确，region=main、table={} 正确。 |
| 61 | `a62-p13-十三-195` | corrected | high | 批准主体是全国人民代表大会而不是全国人大常委会；去序号，建置对象不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 62 | `a62-p14-十四-196` | corrected | high | 决定主体是全国人民代表大会而不是全国人大常委会；这是宪法决定权力，去序号并清除整句条件。 原引文逐字准确，region=main、table={} 正确。 |
| 63 | `a62-p15-十五-197` | corrected | high | 决定主体是全国人民代表大会而不是全国人大常委会；这是宪法决定权力，去序号并清除整句条件。 原引文逐字准确，region=main、table={} 正确。 |
| 64 | `a62-p16-十六-198` | corrected | high | “应当由”是职权归属限定，不产生 duty；主体是全国人民代表大会而非全国人大常委会，模态应为 power，去序号。 原引文逐字准确，region=main、table={} 正确。 |
| 65 | `a63-p0-root-199` | corrected | high | 这是全国人民代表大会的罢免权。原父实例动作仅“罢免下列人员”且以“下列”为条件，未保留完整对象；现将六项人员清单并入本规范，六个对象碎片拒绝并指向本实例。 原引文逐字准确；为正确合并/拆分，corrected_quote 调整为对应连续原文。region=main、table={} 正确。 |
| 66 | `a63-p1-一-200` | rejected | high | 第63条第（一）项仅列罢免对象“中华人民共和国主席、副主席”，没有独立动作或模态；应并入 root-199 的完整罢免权规范。 合并目标：constitution-2018-a63-p0-root-199。原引文逐字准确，region=main、table={} 正确。 |
| 67 | `a63-p2-二-201` | rejected | high | 第63条第（二）项仅列国务院有关人员的罢免对象；原 actor=国务院 亦错误。应并入 root-199，由全国人民代表大会作为罢免权主体。 合并目标：constitution-2018-a63-p0-root-199。原引文逐字准确，region=main、table={} 正确。 |
| 68 | `a63-p3-三-202` | rejected | high | 第63条第（三）项仅列中央军事委员会主席和其他组成人员的罢免对象，不能独立成规范；并入 root-199。 合并目标：constitution-2018-a63-p0-root-199。原引文逐字准确，region=main、table={} 正确。 |
| 69 | `a63-p4-四-203` | rejected | high | 第63条第（四）项仅列国家监察委员会主任的罢免对象，不能独立成规范；并入 root-199。 合并目标：constitution-2018-a63-p0-root-199。原引文逐字准确，region=main、table={} 正确。 |
| 70 | `a63-p5-五-204` | rejected | high | 第63条第（五）项仅列最高人民法院院长的罢免对象，不能独立成规范；并入 root-199。 合并目标：constitution-2018-a63-p0-root-199。原引文逐字准确，region=main、table={} 正确。 |
| 71 | `a63-p6-六-205` | rejected | high | 第63条第（六）项仅列最高人民检察院检察长的罢免对象，不能独立成规范；并入 root-199。 合并目标：constitution-2018-a63-p0-root-199。原引文逐字准确，region=main、table={} 正确。 |
| 72 | `a64-p0-root-206` | corrected | high | 宪法修改包含提案和通过两个程序阶段。本行聚焦全国人民代表大会的三分之二多数通过程序；提议权是前置条件，不能把全国人大常委会单一化为全规范主体。提案权宜另增一条 power。 原引文逐字准确，region=main、table={} 正确。 |
| 73 | `a64-p1-root-207` | corrected | high | 通过主体是全国人民代表大会，法律和其他议案是对象而不是主体；这是表决程序，other 应改为 procedure，整句不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 74 | `a65-p0-root-208` | corrected | high | 本条定义全国人大常委会的法定组成。原父实例仅“由下列人员组成”且以“下列”为条件；现将四个组成成员片段并入一条完整 definition，成员碎片拒绝并指向本实例。 原引文逐字准确；为正确合并/拆分，corrected_quote 调整为对应连续原文。region=main、table={} 正确。 |
| 75 | `a65-p1-root-209` | rejected | high | “委员长，”仅是组成清单成员，缺少规范谓语，不能独立成规范；并入 root-208 的常委会组成定义。 合并目标：constitution-2018-a65-p0-root-208。原引文逐字准确，region=main、table={} 正确。 |
| 76 | `a65-p2-root-210` | rejected | high | “副委员长若干人，”仅是组成清单成员，不能独立成规范；并入 root-208。 合并目标：constitution-2018-a65-p0-root-208。原引文逐字准确，region=main、table={} 正确。 |
| 77 | `a65-p3-root-211` | rejected | high | “秘书长，”仅是组成清单成员，且原条件错误继承“副委员长若干人”；并入 root-208。 合并目标：constitution-2018-a65-p0-root-208。原引文逐字准确，region=main、table={} 正确。 |
| 78 | `a65-p4-root-212` | rejected | high | “委员若干人。”仅是组成清单成员，不能独立成规范；并入 root-208。 合并目标：constitution-2018-a65-p0-root-208。原引文逐字准确，region=main、table={} 正确。 |
| 79 | `a65-p5-root-213` | corrected | high | 这是常委会组成中的少数民族代表名额要求；动作不能仅“有适当名额的少数民族代表”，条件不得错误继承“委员若干人”。 原引文逐字准确，region=main、table={} 正确。 |
| 80 | `a65-p6-root-214` | corrected | high | 原 right/罢免遗漏了同句“选举”权力；这是宪法配置的权力，宜用 power 并完整保留两个动作。工程上可拆为选举权与罢免权两条。 原引文逐字准确，region=main、table={} 正确。 |
| 81 | `a65-p7-root-215` | corrected | high | 被禁止主体是常委会组成人员，不是常委会机构本身；禁止职务范围完整，主体短语不应重复作为条件。 原引文逐字准确，region=main、table={} 正确。 |
| 82 | `a66-p0-root-216` | corrected | high | 这是常委会任期与职权连续规则，other 可保留；action_key 去条号，time_scope 应保留“同人大任期”和“至新常委会选出为止”两个时间维度，整句不是条件。 原引文逐字准确，region=main、table={} 正确。 |
| 83 | `a66-p1-root-217` | corrected | high | 主体是委员长、副委员长，不是常委会机构；动作须保留“连续任职”，time_scope 为两届。本款独立于 root-216，不得继承其条件。 原引文逐字准确，region=main、table={} 正确。 |
| 84 | `a67-p0-root-218` | corrected | medium | 保留为第67条职权列举父规范，power 比 other 准确；action_key 去条号并避免“下列”条件占位，各分项继承本父规范。 原引文逐字准确，region=main、table={} 正确。 |
| 85 | `a67-p1-一-219` | corrected | high | 解释宪法和监督宪法实施都是常委会宪法权力；去序号，监督对象不是条件。工程上可将两个权力拆开。 原引文逐字准确，region=main、table={} 正确。 |
| 86 | `a67-p2-二-220` | corrected | high | “除……以外”限定常委会立法权范围，不是 duty；动作必须完整，全国人大制定的法律应进入 exceptions 而非残片条件。 原引文逐字准确，region=main、table={} 正确。 |
| 87 | `a67-p3-三-221` | corrected | high | 主规则是常委会在人大闭会期间的部分补充修改权，不是以法律为主体的 prohibition；闭会期间是条件，不得抵触基本原则是但书限制，应入 exceptions。 原引文逐字准确，region=main、table={} 正确。 |
| 88 | `a67-p4-四-222` | corrected | high | 解释法律主体是常委会，不是法律文本；模态应为 power，去序号并清除“下列”条件。 原引文逐字准确，region=main、table={} 正确。 |
| 89 | `a67-p5-五-223` | corrected | high | 主体是常委会而不是国家；“所必须作的”触发的是“部分调整方案”，不能截成“作的部分调整方案”。审查批准属于决定阶段，闭会期间和执行过程为条件。 原引文逐字准确，region=main、table={} 正确。 |
| 90 | `a67-p6-六-224` | corrected | high | 监督主体是常委会，国务院等只是监督对象；这是宪法监督权力，不是 execution，去序号并清除整句条件。 原引文逐字准确，region=main、table={} 正确。 |
| 91 | `a67-p7-七-225` | corrected | high | 撤销主体是常委会而不是国务院；这是宪法监督权力，对象与抵触标准构成适用条件，去序号。 原引文逐字准确，region=main、table={} 正确。 |
| 92 | `a67-p8-八-226` | corrected | high | 撤销主体是常委会而不是国家；适用对象及抵触标准应保留为条件，去序号。 原引文逐字准确，region=main、table={} 正确。 |
| 93 | `a67-p9-九-227` | corrected | high | 决定主体是常委会而不是全国人民代表大会；闭会期间和总理提名是两项条件，去序号并保留完整人事对象。 原引文逐字准确，region=main、table={} 正确。 |
| 94 | `a67-p10-十-228` | corrected | high | 决定主体是常委会而不是全国人民代表大会；闭会期间和中央军委主席提名是条件，去序号并保留完整对象。 原引文逐字准确，region=main、table={} 正确。 |
| 95 | `a67-p11-十一-229` | corrected | high | 任免主体是常委会而不是国家；监察委员会主任提请是程序条件，去序号并保留任免对象。 原引文逐字准确，region=main、table={} 正确。 |
| 96 | `a67-p12-十二-230` | corrected | high | 任免主体是常委会而不是人民法院；最高人民法院院长提请是条件，去序号并保留完整任免范围。 原引文逐字准确，region=main、table={} 正确。 |
| 97 | `a67-p13-十三-231` | corrected | high | 本项含两个独立权力。本行收窄为“任免”规则，保留最高人民检察院检察长提请条件；原文后半“并且批准省、自治区、直辖市的人民检察院检察长的任免”应新增一条 power，且不受该提请条件限制。 原引文逐字准确；为正确合并/拆分，corrected_quote 调整为对应连续原文。region=main、table={} 正确。 |
| 98 | `a67-p14-十四-232` | corrected | high | 决定主体是常委会而不是人民检察院；这是驻外代表任免决定权，去序号并清除整句条件。 原引文逐字准确，region=main、table={} 正确。 |
| 99 | `a67-p15-十五-233` | corrected | high | 决定主体是常委会而不是人民检察院；这是条约和重要协定批准、废除决定权，去序号并清除整句条件。 原引文逐字准确，region=main、table={} 正确。 |
| 100 | `a67-p16-十六-234` | corrected | high | 规定主体是常委会而不是“人员”；这是宪法配置的规范制定权力，other 应改为 power，去序号并清除整句条件。 原引文逐字准确，region=main、table={} 正确。 |

## 八、校验与限制

- JSONL 共100行，norm_id 唯一且顺序与输入一致；每条含 norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected 行的 template/applicability 成对且字段完整；confirmed_correct 行修正字段为 null；rejected 行修正模板/适用性/引文为 null，并以 corrected_inherited_from 记录合并目标。
- 所有 corrected_template.id 唯一；所有继承目标均存在于 inventory，无自引用；corrected_quote 均为对应条文连续原文。
- 限制：本轮只复核分配的100个实例，不推断全库错误率；第42条以前和第67条以后条文不在本轮范围。未修改 inventory、黄金集、源码或 Lean 文件。
