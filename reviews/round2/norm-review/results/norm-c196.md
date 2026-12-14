# norm-c196 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c196.jsonl](<../slices-compact/norm-c196.jsonl>) 全部 **100** 个实例，norm_id 尾号 **2—101**，对应《乡村医生从业管理条例》第2—39条中本切片包含的全部分句、款项和枚举项。
- 原文依据：[external-audit-ff8080816f3cbb3c016f40e3cfa70969.json](<../../../../data/normalized/external-audit-ff8080816f3cbb3c016f40e3cfa70969.json>)。程序校验确认 **100/100 quote 与对应条文逐字连续一致**；compact切片与 [inventory_v2.json](<../../../../data/semantic/inventory_v2.json>) 的模态、主体、动作、阶段、条件文本、例外、期间、继承、引文和table字段 **100/100一致**。
- 专家材料：已读取 [major-defects.md](<../../../../reviews/legal-experts/major-defects.md>)/[major-defects.json](<../../../../reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<../../../../reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<../../../../reviews/legal-experts/skipped-fragments.json>)。major两项针对劳动合同法、立法法，不直接涉及本片；沿用其“不得以规制对象冒充主体、不得以条号/连接词/整句残片充当动作、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments的15份文档不含本片文档，inventory中本片 `skipped_fragments=0`。
- 版本边界：仅复核仓内 normalized 文本（`version=2026-12-10`，metadata记载2003-08-05公布、现行有效），不把后续规范倒灌入本版本。
- 官方来源：国家法律法规数据库《乡村医生从业管理条例》<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40e3cfa70969>。
- 本轮只写本报告和 [norm-c196.jsonl](<norm-c196.jsonl>)，未修改inventory、黄金集、源码或normalized原文。

## 二、判定口径

1. **模态**：职责配置用power；“应当/必须”作为用duty；“不得”禁止用prohibition；“可以/允许”用permission；权利清单用right；注册、审核、注销等程序用procedure；证书有效期、不予注册、注销等法律效果用effect；行政处罚用penalty；未出现法定模态标记的鼓励/奖励保留other。
2. **主体**：actor_role只写实际职权/义务/权利主体。乡村医生在处罚条款中是违法情形承载者，不能代替县级卫生行政主管部门；法律、法规、村医疗卫生机构、省级规划机关也不得因出现在对象或依据位置而成为主体。条文省略且不能确定时保留“未标明”。
3. **动作**：action_key去条号、项号、主语和整句自指，保留行为对象、法定方式和结果；action_text保留完整规范句。第27、28条同句双动作由现有两实例分担，并将corrected_quote收窄到各自分句。
4. **条件与继承**：删除“下列”占位、主体残留和整句复写；第10、14、18、38条枚举项是无独立动作的择一条件，拒绝独立实例并合并入主干。只有真实语义前句才写入inherited_from。
5. **阶段与期间**：注册申请为pre_decision，审核/注册/处罚决定为decision，实际执业为execution，考核/调查为investigation或review；起算点、频率和幅度保留在time_scope。
6. **例外**：第2条第二款为适用范围排除，第12条第二款为资格要求的地区例外，分别标 `priority=exception`；其本身是例外规则，exceptions不再重复整句。其余各条无独立但书例外。

## 三、总体统计

| 判定 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 4 | 4% |
| corrected | 82 | 82% |
| rejected | 14 | 14% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| 置信度 | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

82个corrected实例的字段修正数（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 36 |
| actor_role | 46 |
| action_key | 61 |
| stage | 37 |
| conditions | 69 |
| exceptions | 0 |
| time_scope | 12 |
| inherited_from | 35 |
| consequence | 7 |
| priority | 2 |
| quote | 8 |
| table | 0 |

修正后模态分布（仅82条corrected）：duty=43、effect=3、other=6、penalty=4、permission=7、power=3、procedure=4、prohibition=5、right=7。

修正后阶段分布（仅82条corrected）：decision=12、execution=24、general=34、investigation=6、pre_decision=5、review=1。

## 四、重点修复

- **主体错绑**：第3、9、13、16、19—22、30—35、37—39条中“机构/政府/部门/国家/人员/法律/乡村医生”等泛称或对象错绑，分别补全为国务院卫生行政主管部门、县级人民政府卫生行政主管部门、原注册部门、原发证部门、设区的市级以上地方人民政府、乡镇人民政府以及村民委员会等实际主体。
- **模态与阶段**：第9条注册制度、第16条证书有效期、第18条注销、第35条考核内容等other/procedure重新定性，第31条培训与经费安排由other改为duty；第14、38、39条等错误execution/general改为decision；执业行为统一为execution，调查考核为investigation，再次考核申请为review。
- **动作残片**：清除第3、7、9、31、32、34、35条action_key中的条号；补足第20条“办理……注册”、第26条“处置使用过的一次性医疗器械和卫生材料”、第38条“责令限期改正”等行为对象。
- **条件污染与遗漏**：第6、31、32条存在前款条件错误继承；第10、14、18、38条“下列”占位展开为完整择一条件；第27条转诊的两项触发、第30条公共卫生服务补助条件、第36条六个月申请期间等予以恢复。
- **时间与继承**：第11条六个月起算点、第13/16条15日期限、第16条有效期满前3个月、第31/34条每2年一次、第38条3—6个月幅度均精确化；仅保留真实前款语境，删除错误条件继承。
- **quote与table**：100条原quote均为连续原文，table均为空且正确；4条主干因合并枚举而扩展quote，4条因同句动作拆分而收窄quote，其余corrected_quote=null。

## 五、拆分、合并与拒绝

### 5.1 拒绝并合并的14条枚举条件

| norm_id | 并入主干 | 理由 |
|---|---|---|
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p1-一-16` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p0-root-15` | 第（一）项只是第十条注册许可的择一资格条件，没有独立动作或法律效果 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p2-二-17` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p0-root-15` | 第（二）项只是“连续工作20年以上”的择一资格条件，村医疗卫生机构不是行为主体 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p3-三-18` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p0-root-15` | 第（三）项只是按培训规划取得合格证书的择一资格条件，省级卫生主管部门不是本项规范主体 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p1-一-31` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p0-root-30` | 第（一）项只是不予注册的民事行为能力情形，无独立动作或法律效果 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p2-二-32` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p0-root-30` | 第（二）项只是刑罚执行完毕后不满2年的注册禁止情形，stage不是刑罚execution |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p3-三-33` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p0-root-30` | 第（三）项只是吊证处罚后不满2年的注册禁止情形，无独立程序动作 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p1-一-43` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p0-root-42` | 第（一）项只是死亡或被宣告失踪的注销事由，无独立注销动作 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p2-二-44` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p0-root-42` | 第（二）项只是受刑事处罚的注销事由，无独立规范动作 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p3-三-45` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p0-root-42` | 第（三）项只是中止执业满2年的注销事由，2年是条件期间而非独立规范期限 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p4-四-46` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p0-root-42` | 第（四）项只是考核不合格相关注销事由，应作为择一条件并入主干 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p1-一-97` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-94` | 第（一）项只是第三十八条处罚事由，无独立处罚动作，部门不是本项主体 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p2-二-98` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-94` | 第（二）项只是违反基本用药目录的处罚事由，应并入主干择一条件 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p3-三-99` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-94` | 第（三）项只是违法出具证明或伪造资料的处罚事由，无独立法律效果 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p4-四-100` | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-94` | 第（四）项只是不按规定报告疫情或中毒事件的处罚事由，应并入主干 |

### 5.2 已由现有实例分担的拆分

- 第27条：root-69=如实介绍病情；root-70=及时转诊；root-71=紧急不能转诊时先行抢救并求助。root-69/70的corrected_quote分别收窄。
- 第28条：root-72=禁止出具无关或不相符医学证明；root-73=禁止实验性临床医疗活动。两条corrected_quote分别收窄。
- 第25、31、32、34、35、36条原有同条多实例分别承载不同作为义务、培训/考核安排或法律效果，保留其拆分，不合并为整条。
- 第19条为县级公告→市级汇总→省级备案的连续程序，保留一条复合程序并补全三级主体；如工程侧要求按机关拆为三条，应以本行完整actor/action为语义基准。

### 5.3 引文调整（8条）

| norm_id | 调整 |
|---|---|
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p0-root-15` | 扩展为第10条完整条文，覆盖全部枚举项 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p0-root-30` | 扩展为第14条完整条文，覆盖全部枚举项 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p0-root-42` | 扩展为第18条完整条文，覆盖全部枚举项 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a27-p0-root-69` | 收窄到本实例承载的分句 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a27-p0-root-70` | 收窄到本实例承载的分句 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a28-p0-root-72` | 收窄到本实例承载的分句 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a28-p0-root-73` | 收窄到本实例承载的分句 |
| `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-94` | 扩展为第38条完整条文，覆盖全部枚举项 |

## 六、逐条覆盖索引

全部100条均在下表列出；完整修正模板、适用条件、继承、证据和官方链接见 [norm-c196.jsonl](<norm-c196.jsonl>)。

| # | norm_id | 条/款/项 | verdict | confidence | 核心判断 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a2-p0-root-2` | 2/p0 | corrected | high | 适用范围条款的义务承载者是符合条件的乡村医生，不是泛称“机构”；资格与执业语境应进入conditions，action_key不应保留条号和整句。 |
| 2 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a2-p1-root-3` | 2/p1 | corrected | high | 本款是明确的适用范围排除规则，主体是村医疗卫生机构中的执业医师或者执业助理医师；应标exception优先级，不能把“机构”当作主体，也不应把整句重复写入conditions。 |
| 3 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a3-p0-root-4` | 3/p0 | corrected | high | “负责全国乡村医生的管理工作”配置的是行政管理职权，不是other；主体应完整写为国务院卫生行政主管部门，conditions不应重复整句。 |
| 4 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a3-p1-root-5` | 3/p1 | corrected | high | 本款配置县级以上地方人民政府卫生行政主管部门的行政管理职权；原主体漏掉“卫生行政主管部门”，整句自指条件应删除。 |
| 5 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a4-p0-root-6` | 4/p0 | corrected | medium | 奖励条款未用“应当/必须”，保留other而不贸然升格为duty；真正适用条件是突出成绩，原conditions只是整句复写。 |
| 6 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a5-p0-root-7` | 5/p0 | confirmed_correct | high | 模态、主体、动作、阶段、条件、例外、期间、继承、引文及table均与条文语义一致。 |
| 7 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a6-p0-root-8` | 6/p0 | corrected | high | 义务主体是“具有学历教育资格的医学教育机构”，不是泛称“机构”；主体资格已由actor_role承载，不应再复制为condition。 |
| 8 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a6-p1-root-9` | 6/p1 | corrected | high | 本款是国家鼓励条款，原conditions错误继承上一款“具有学历教育资格的医学教育机构”，应清空；action_key去除主语后仍保留完整鼓励内容。 |
| 9 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a7-p0-root-10` | 7/p0 | corrected | high | 国家鼓励条款的actor和modality可保留，但action_key不得残留“第七条”。 |
| 10 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a7-p0-root-11` | 7/p0 | corrected | high | 第二分句承前省略主语“国家”，乡村医生是被鼓励对象而非规范主体；conditions应保留“符合条件”，不能把整句鼓励动作作为条件。 |
| 11 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a8-p0-root-12` | 8/p0 | corrected | high | 国家鼓励条款的actor可保留；action_key去条号，资格条件单独进入conditions，避免整句自指。 |
| 12 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a9-p0-root-13` | 9/p0 | corrected | high | 本句确立乡村医生执业注册制度，属于registration procedure；action_key不应残留“第九条”。 |
| 13 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a9-p1-root-14` | 9/p1 | corrected | high | 本款配置县级人民政府卫生行政主管部门的注册管理职权，应由other改为power并补全主体。 |
| 14 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p0-root-15` | 10/p0 | corrected | high | 本条是过渡期注册许可，原conditions仅“下列”必须展开；三项枚举是无独立动作的择一条件，拒绝独立实例并把完整条文并入本主干，corrected_quote扩展至第（三）项。 |
| 15 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p1-一-16` | 10/p1/一 | rejected | high | 第（一）项只是第十条注册许可的择一资格条件，没有独立动作或法律效果；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p0-root-15。 |
| 16 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p2-二-17` | 10/p2/二 | rejected | high | 第（二）项只是“连续工作20年以上”的择一资格条件，村医疗卫生机构不是行为主体；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p0-root-15。 |
| 17 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p3-三-18` | 10/p3/三 | rejected | high | 第（三）项只是按培训规划取得合格证书的择一资格条件，省级卫生主管部门不是本项规范主体；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a10-p0-root-15。 |
| 18 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a11-p0-root-19` | 11/p0 | corrected | high | 义务主体是县级人民政府卫生行政主管部门；原conditions混入主体且遗漏“不符合第十条规定条件”，应拆成两项真实前提。 |
| 19 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a11-p1-root-20` | 11/p1 | corrected | high | 培训并考试合格后申请注册的许可主体是乡村医生；继承前款培训考试语境正确，阶段应为注册决定前的pre_decision。 |
| 20 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a11-p1-root-21` | 11/p1 | corrected | high | 再次培训考试的义务主体是县级人民政府卫生行政主管部门，不是泛称“部门”；本句承前款同一不合格群体，应继承root-19。 |
| 21 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a11-p1-root-22` | 11/p1 | corrected | high | “不得申请”禁止的是乡村医生申请注册，不是部门；应继承前款再次培训考试流程，保留两种禁止触发情形。 |
| 22 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a11-p2-root-23` | 11/p2 | corrected | high | 六个月期限约束本条培训、考试，责任主体承县级卫生行政主管部门；time_scope应保留“本条例施行后”起算点，conditions不再放主体或整句。 |
| 23 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a12-p0-root-24` | 12/p0 | corrected | high | 主体是条例公布后进入村医疗卫生机构从事相关服务的人员，不是泛称“人员”；“本条例公布之日起”是时间适用边界。 |
| 24 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a12-p1-root-25` | 12/p1 | corrected | medium | 本款是前款资格要求的地区例外许可；批准主体从句省略，由同款“具体办法由省、自治区、直辖市人民政府制定”可在语境上确定为省级人民政府，故置信度为medium。 |
| 25 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a12-p1-root-26` | 12/p1 | corrected | high | “具体办法由省级人民政府制定”是制定义务，不是other；适用语境承前款地区例外，不应把整句条件重复入conditions。 |
| 26 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a13-p0-root-27` | 13/p0 | corrected | high | 申请主体是符合条件的人员，不是泛称“人员”；动作必须保留拟聘用证明、学历证明证书和受理机关，阶段为注册决定前。 |
| 27 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a13-p1-root-28` | 13/p1 | corrected | high | 审核、准予注册和发证主体是县级卫生行政主管部门；15日期限起算点为受理申请之日，符合条件应独立成条件，阶段为decision。 |
| 28 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a13-p1-root-29` | 13/p1 | corrected | high | 不予注册并书面说明理由是对机关的法定作为义务，不是other；同款15日审核期限覆盖本分支，conditions应只保留申请与不符合条件。 |
| 29 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p0-root-30` | 14/p0 | corrected | high | “不予注册”是注册机关作出的法律效果，乡村医生是条件承载者而非动作主体；注册机关由第13条县级卫生行政主管部门执业注册职责确定，三项情形合并为本条择一条件。 |
| 30 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p1-一-31` | 14/p1/一 | rejected | high | 第（一）项只是不予注册的民事行为能力情形，无独立动作或法律效果；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p0-root-30。 |
| 31 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p2-二-32` | 14/p2/二 | rejected | high | 第（二）项只是刑罚执行完毕后不满2年的注册禁止情形，stage不是刑罚execution；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p0-root-30。 |
| 32 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p3-三-33` | 14/p3/三 | rejected | high | 第（三）项只是吊证处罚后不满2年的注册禁止情形，无独立程序动作；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a14-p0-root-30。 |
| 33 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a15-p0-root-34` | 15/p0 | corrected | high | 注册取证后可在聘用机构执业是许可，不是other；条件只保留注册取证，阶段为实际执业execution。 |
| 34 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a15-p1-root-35` | 15/p1 | corrected | high | 未经注册不得执业的主体是乡村医生；原模态正确，阶段应由general改为execution。 |
| 35 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a16-p0-root-36` | 16/p0 | corrected | high | 本条是证书有效期法律效果，不是other；action_key去条号，5年保留在time_scope并进入法律效果。 |
| 36 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a16-p1-root-37` | 16/p1 | corrected | high | 再注册申请是决定前程序义务；time_scope应明确“有效期满前3个月”，不能只写3个月。 |
| 37 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a16-p2-root-38` | 16/p2 | corrected | high | 审核再注册主体是县级卫生行政主管部门；应保留省级规定条件、15日期限和换证动作，并继承前款再注册申请语境。 |
| 38 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a16-p2-root-39` | 16/p2 | corrected | high | 不予再注册与收证涉及县级审核机关和发证部门两个动作主体；不符合条件应具体化为省级规定条件，同款15日期限继续覆盖。 |
| 39 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a17-p0-root-40` | 17/p0 | corrected | high | 在聘用机构执业是乡村医生的作为义务，原模态与主体正确；阶段应为实际执业execution。 |
| 40 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a17-p0-root-41` | 17/p0 | corrected | high | 变更注册义务主体是乡村医生，不是村医疗卫生机构；条件保留变更执业机构，阶段为注册decision。 |
| 41 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p0-root-42` | 18/p0 | corrected | high | 注销注册和收证主体是原注册卫生行政主管部门，乡村医生只是情形承载者；四项枚举无独立效果，合并为本主干条件并扩展corrected_quote。 |
| 42 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p1-一-43` | 18/p1/一 | rejected | high | 第（一）项只是死亡或被宣告失踪的注销事由，无独立注销动作；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p0-root-42。 |
| 43 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p2-二-44` | 18/p2/二 | rejected | high | 第（二）项只是受刑事处罚的注销事由，无独立规范动作；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p0-root-42。 |
| 44 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p3-三-45` | 18/p3/三 | rejected | high | 第（三）项只是中止执业满2年的注销事由，2年是条件期间而非独立规范期限；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p0-root-42。 |
| 45 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p4-四-46` | 18/p4/四 | rejected | high | 第（四）项只是考核不合格相关注销事由，应作为择一条件并入主干；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a18-p0-root-42。 |
| 46 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a19-p0-root-47` | 19/p0 | corrected | high | 本条是县级公告、市级汇总、省级备案的连续程序，原“部门”过泛；保留一条复合程序而不硬拆，actor_role补全三级机关。 |
| 47 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a20-p0-root-48` | 20/p0 | corrected | high | 本条义务主体是县级卫生行政主管部门，不是乡村医生；action_key补足“办理……注册”的行为对象。 |
| 48 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a21-p0-root-49` | 21/p0 | corrected | high | 反映权主体包括村民和乡村医生，原actor_role遗漏村民；条件保留发现违法办理注册等情形。 |
| 49 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a21-p0-root-50` | 21/p0 | corrected | high | 核实、调查处理和公布结果的主体是有关卫生行政主管部门；conditions不应混入主体，且本句承前句反映程序。 |
| 50 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a22-p0-root-51` | 22/p0 | corrected | high | 监督检查主体是上级卫生行政主管部门，不是泛称“部门”；动作和调查监督阶段原本基本准确，仅补全主体。 |
| 51 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a23-p0-root-52` | 23/p0 | corrected | high | “享有下列权利”是权利总则，应由other改为right；“下列”不是条件，真实适用语境是执业活动中。 |
| 52 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a23-p1-一-53` | 23/p1/一 | corrected | high | 第（一）项是乡村医生的一般医学处置和出具证明权，不是other；去项号并继承权利总则。 |
| 53 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a23-p2-二-54` | 23/p2/二 | corrected | high | 第（二）项是参与交流和参加学术团体权，模态应为right，原conditions整句复写应改为执业语境。 |
| 54 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a23-p3-三-55` | 23/p3/三 | corrected | high | 第（三）项是参加培训教育权，不是other；“下列”占位条件应替换为执业活动语境。 |
| 55 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a23-p4-四-56` | 23/p4/四 | corrected | high | 第（四）项是人格尊严和人身安全受保护的权利，模态应为right；动作内容去项号并保留执业语境。 |
| 56 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a23-p5-五-57` | 23/p5/五 | corrected | high | 第（五）项是获取报酬权，不是other；“下列”不是适用条件，应继承权利总则。 |
| 57 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a23-p6-六-58` | 23/p6/六 | corrected | high | 提出意见建议的主体是乡村医生，卫生行政主管部门是意见建议的对象，不能充当actor_role。 |
| 58 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a24-p0-root-59` | 24/p0 | corrected | high | 义务总则的模态正确，但“下列”不是条件；适用语境应写为执业活动中，action_key去条号。 |
| 59 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a24-p1-一-60` | 24/p1/一 | corrected | high | 遵守法律规范和义务主体是乡村医生，法律、法规、规章是遵守对象而非主体；本项承义务总则。 |
| 60 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a24-p2-二-61` | 24/p2/二 | corrected | high | 本项是职业道德和职责义务，不是other；去项号并继承义务总则。 |
| 61 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a24-p3-三-62` | 24/p3/三 | corrected | high | 本项是尊重患者和保护隐私义务，模态应为duty；原conditions整句复写应改为执业语境。 |
| 62 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a24-p4-四-63` | 24/p4/四 | corrected | high | 本项是提高业务水平的义务，不是other；“下列”占位条件应清除并继承义务总则。 |
| 63 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a24-p5-五-64` | 24/p5/五 | corrected | high | 本项是卫生宣传和健康教育义务，模态应为duty；去项号并继承义务总则。 |
| 64 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a25-p0-root-65` | 25/p0 | confirmed_correct | high | 模态、主体、动作、阶段、条件、例外、期间、继承、引文及table均与条文语义一致。 |
| 65 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a25-p0-root-66` | 25/p0 | corrected | high | “按照规定”是履行方式，不使本条成为procedure；报告、填报上报和保管是同一主体的复合作为义务，原conditions整句复写应清空。 |
| 66 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a26-p0-root-67` | 26/p0 | corrected | high | 禁止重复使用一次性医疗器械和卫生材料的主体与模态正确；阶段应为执业活动execution。 |
| 67 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a26-p0-root-68` | 26/p0 | corrected | high | 处置义务的action_key遗漏行为对象，原conditions中的对象应移入动作；本句与前一禁止同属执业活动，继承其语境。 |
| 68 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a27-p0-root-69` | 27/p0 | corrected | high | 原实例quote覆盖全条但action_key只到病人对象，介绍病情与转诊应由root-69/root-70分担；本行corrected_quote收窄为介绍病情分句。 |
| 69 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a27-p0-root-70` | 27/p0 | corrected | high | 转诊义务的两项触发条件必须保留，原conditions为空；corrected_quote收窄为转诊分句，避免与介绍病情实例重复。 |
| 70 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a27-p0-root-71` | 27/p0 | corrected | high | 情况紧急不能转诊时先行抢救并求助是转诊义务的替代性作为义务，应继承转诊语境；原模态、主体和条件基本正确。 |
| 71 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a28-p0-root-72` | 28/p0 | corrected | high | 本实例只承载第一项禁止，corrected_quote收窄为出具医学证明分句；阶段为执业execution。 |
| 72 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a28-p0-root-73` | 28/p0 | corrected | high | 本实例只承载第二项禁止，主语“乡村医生”承同句前分句；corrected_quote收窄为实验性临床医疗分句，阶段为execution。 |
| 73 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a29-p0-root-74` | 29/p0 | corrected | high | 制定基本用药目录的主体是省级卫生行政主管部门，不是省级人民政府；action_key保留“按照一般医疗服务范围”的限定。 |
| 74 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a29-p0-root-75` | 29/p0 | confirmed_correct | high | 模态、主体、动作、阶段、条件、例外、期间、继承、引文及table均与条文语义一致。 |
| 75 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a30-p0-root-76` | 30/p0 | corrected | high | 补助义务主体是县级人民政府，不是国家；conditions应保留乡村医生开展国家规定公共卫生服务的触发语境。 |
| 76 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a31-p0-root-77` | 31/p0 | corrected | high | 组织制定培训规划并保证培训频率是省级人民政府的作为义务，不是other；time_scope应保留“至少每2年一次”。 |
| 77 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a31-p0-root-78` | 31/p0 | corrected | high | 制定本地区培训计划是县级人民政府义务，不是other；条件明确培训规划来源并继承省级规划主干。 |
| 78 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a31-p1-root-79` | 31/p1 | corrected | medium | 经费列入预算是对县级财政的刚性安排，按duty处理；条文省略主语，由“县级财政预算”可确定县级人民政府为责任主体，故置信度medium。 |
| 79 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a31-p1-root-80` | 31/p1 | corrected | high | 经费支持主体是设区的市级以上地方人民政府，不是泛称“政府”；conditions只保留边远贫困地区，不混入主体。 |
| 80 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a31-p2-root-81` | 31/p2 | corrected | high | 国家鼓励条款的conditions错误继承上一款边远贫困地区经费支持，应清空；action_key去主语后保留完整鼓励内容。 |
| 81 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a32-p0-root-82` | 32/p0 | corrected | high | 组织培训是县级卫生行政主管部门的作为义务，不是other；条件保留培训计划依据并继承县级计划制定主干。 |
| 82 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a32-p1-root-83` | 32/p1 | corrected | high | 提供条件义务主体是乡镇人民政府和村民委员会复合主体，不是泛称“政府”；原conditions错误复制上一款，应清空并继承培训组织语境。 |
| 83 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a33-p0-root-84` | 33/p0 | confirmed_correct | high | 模态、主体、动作、阶段、条件、例外、期间、继承、引文及table均与条文语义一致。 |
| 84 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a34-p0-root-85` | 34/p0 | corrected | high | 组织考核是县级卫生行政主管部门的作为义务，不是other；主体应补全，conditions不应重复整句。 |
| 85 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a34-p0-root-86` | 34/p0 | corrected | high | 每2年组织考核的义务主体承前款县级卫生行政主管部门，不是乡村医生；time_scope保留频率，conditions清空。 |
| 86 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a34-p1-root-87` | 34/p1 | corrected | high | 客观公正考核并听取意见的主体是县级卫生行政主管部门，不是乡村医生；阶段为考核调查investigation。 |
| 87 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a35-p0-root-88` | 35/p0 | corrected | high | 检查、收集、受理投诉和汇总分析是县级卫生行政主管部门的复合作为义务，不是other；conditions整句复写应清空。 |
| 88 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a35-p0-root-89` | 35/p0 | corrected | medium | 本句规定考核内容，不是以乡村医生为actor；考核主体承县级卫生行政主管部门，且依赖汇总分析结果与考核语境，故按procedure处理。 |
| 89 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a36-p0-root-90` | 36/p0 | corrected | high | 考核合格后继续执业的许可主体和条件正确；阶段应由general改为execution。 |
| 90 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a36-p0-root-91` | 36/p0 | corrected | high | 再次考核申请是考核不合格后的许可，阶段为review；6个月是申请期间，应同时保留在conditions和time_scope。 |
| 91 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a36-p0-root-92` | 36/p0 | corrected | high | 注销注册和收证主体是原注册部门；conditions不应混入主体，两种注销触发情形保留，并继承再次考核语境。 |
| 92 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a37-p0-root-93` | 37/p0 | corrected | high | 调查处理和告知结果的主体是有关卫生行政主管部门，不是乡村医生；conditions只保留意见、建议和投诉的提出。 |
| 93 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-94` | 38/p0 | corrected | high | 本条是行政处罚主干，actor应为县级卫生行政主管部门，乡村医生是违法情形承载者；四项枚举无独立处罚动作，合并为择一条件并扩展corrected_quote。 |
| 94 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-95` | 38/p0 | corrected | high | 逾期不改正的暂停执业是递进处罚，主体承县级卫生行政主管部门；time_scope保留3至6个月幅度，conditions须继承列举违法行为。 |
| 95 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-96` | 38/p0 | corrected | high | 情节严重时暂扣证书的处罚主体是原发证部门，不是泛称“部门”；应标penalty并继承同条违法情形。 |
| 96 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p1-一-97` | 38/p1/一 | rejected | high | 第（一）项只是第三十八条处罚事由，无独立处罚动作，部门不是本项主体；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-94。 |
| 97 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p2-二-98` | 38/p2/二 | rejected | high | 第（二）项只是违反基本用药目录的处罚事由，应并入主干择一条件；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-94。 |
| 98 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p3-三-99` | 38/p3/三 | rejected | high | 第（三）项只是违法出具证明或伪造资料的处罚事由，无独立法律效果；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-94。 |
| 99 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p4-四-100` | 38/p4/四 | rejected | high | 第（四）项只是不按规定报告疫情或中毒事件的处罚事由，应并入主干；拒绝独立实例并合并入 external-audit-ff8080816f3cbb3c016f40e3cfa70969-a38-p0-root-94。 |
| 100 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a39-p0-root-101` | 39/p0 | corrected | high | “可以并处”是处罚裁量，不使整条成为permission；处罚主体是县级卫生行政主管部门，两类违法触发须保留，阶段为处罚decision。 |

## 七、结论

本切片100条全部覆盖：4条确认正确、82条修正、14条拒绝、0条待法律仲裁。所有原引文准确，核心问题集中在主体错绑、模态/阶段、动作整句或残片、条件污染/遗漏、继承错误以及枚举条件误升格。本轮仅写指定结果与报告，未修改inventory、黄金集、源码或normalized原文。
