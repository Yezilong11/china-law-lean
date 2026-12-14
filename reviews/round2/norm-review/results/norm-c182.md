# norm-c182 规范实例复核报告

复核对象：`reviews/round2/norm-review/slices-compact/norm-c182.jsonl`，共 **100** 个规范实例，覆盖三部法律文件：

| 别名 | 文档 | 条次 | 实例数 |
|---|---|---|---:|
| A | 《现役军人和人民武装警察居民身份证申领发放办法》 | 第14—18条 | 13 |
| B | 《中国人民解放军驻铁路、水路沿线交通部门军事代表条例》 | 第1—10条 | 61 |
| C | 《中华人民共和国邮政法实施细则》 | 第1—11条 | 26 |

## 一、范围、方法与证据

- 逐条读取 100 条 slice 记录，并与对应 `data/normalized/<document-id>.json` 条文、`data/semantic/inventory_v2.json` 中同一 `norm_id` 的 template/applicability/span/inherited_from/table 比对。
- 程序化校验结果：100/100 在 inventory 中存在；slice 的 quote、modality、actor_role、action_key、consequence、stage、priority、region 与 inventory 对应字段 **零差异**；100/100 quote 均为对应条文逐字连续子串，且与 inventory span 偏移一致。
- 本片 100 条均为 `region=main`、`table={}`，无表格行或附件规范，故 table 无需修正。三部文档均不在 `skipped-fragments` 的 15 个文档清单中，无须恢复 skipped fragments。
- 已读取 `reviews/legal-experts/major-defects.md/json` 和 `skipped-fragments.md/json`。两份报告未直接判定本片三条，但其揭示的同类问题在本片重复出现：主体误标、动作残片、条件整句重复/错误继承、列表项模态泛化、把法律文本当主体、复合机关/复合义务未拆分。
- 所有 corrected_quote 均为 null：本片无需改引文。所有 official_url 均取自对应 normalized 文档的国家法律法规数据库详情页，未使用二手文本。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 89 |
| rejected | 10 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 98 |
| medium | 2 |
| low | 0 |

corrected 实例的字段修正数（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 60 |
| actor_role | 87 |
| action_key | 83 |
| consequence | 7 |
| stage | 16 |
| conditions | 86 |
| exceptions | 2 |
| time_scope | 1 |
| priority | 1 |
| inherited_from | 12 |

## 三、分文档主要结论

### A. 居民身份证申领发放办法

- 第14条末款“予以收缴”是独立收缴义务，不应继承第（五）项购买、出售、使用伪造变造身份证行为。
- 第15条两款刑事责任须分别保留“伪造、变造”与“第十四条行为之一＋从事犯罪活动”的触发条件；责任主体均为现役军人、人民武装警察。
- 第16条首款纪律处分与构成犯罪后的刑责分开；四个列表项按禁止行为建模，并继承首款履职语境与责任后果。第二款公安机关人民警察的处分与刑责同样分开。
- 第17条是适用范围延伸，退休干部、退休士官不是义务主体；第18条施行日期归一为 `2008年1月1日`。

### B. 军事代表条例

- 拒绝 9 个非规范/重复实例：第1条两句政策定位/目的陈述，以及第4—10条七个纯列表标题。标题下的分项不继承这些被拒绝标题。
- 第4条十项任务统一为军事代表办事处的执行义务，纠正“国务院/组织/部门/政府”等主客颠倒或动词误作主体。
- 第5条机构设置、撤销、职位配置按军区/总部、军区、军事代表办事处等真实主体重建；清除指向纯标题的 inherited_from。
- 第6—10条的关系与要求条款以“应/要/要在”等规范表达为依据改为 duty；第10条第（三）项原 definition 属明显误判。
- 对“请求报告工作”“职业务”等原文疑似讹字，仅在 action_key 作上下文规范化，quote 保持 normalized 原文不变。

### C. 邮政法实施细则

- 第1—3条多为立法目的、职权配置和法定定义，分别改为 purpose/power/definition，避免把管理对象、被定义群体或国务院当行为主体。
- 第4条禁止经营寄递业务：主体补全为任何单位或者个人，条件为未经邮政企业委托，例外为国务院另有规定；主规则 priority 不再标 exception。
- 第7条同一禁止句被抽成 root-16 与 root-17 两条，root-17 仅为“的活动”且主体标为法律，拒绝重复残片。
- 第7条检查扣留禁止的但书进入 exceptions；第8条赔偿规则清除前文程序条件的错误累积，责任主体补全为公安机关、国家安全机关、检察机关。
- 第8条 root-19 同时包含三类机关的程序义务与邮政企业的拣出、登记、交接义务。本轮以复合主体/复合动作保留完整语义，但建议工程侧拆成两条；该条置信度为 medium。
- 第9条海关没收国际邮递物品不得继承人民法院、检察机关没收国内邮件的条件；第10条主体为有关单位，不是法律。
- 第11条 chapeau 与第（一）项均按禁止规范保留，主体均为任何单位或者个人。

## 四、拆分、合并、拒绝与继承

- **拒绝**：10 条。B/a1-p0-root-1、B/a1-p0-root-2 为说明性/目的性陈述；B/a4-p0-root-6、B/a5-p0-root-19、B/a6-p0-root-30、B/a7-p0-root-37、B/a8-p0-root-42、B/a9-p0-root-49、B/a10-p0-root-55 为纯标题；C/a7-p1-root-17 为同句重复残片。
- **拆分**：A/a16 的纪律处分与刑责分别保留在 root-27、root-28；A/a16-p5 的处分与刑责分别保留在 root-33、root-34。C/a8-p0-root-19 已在本轮保留完整复合语义，并明确建议后续拆为机关程序义务与邮政企业交接义务。
- **合并**：C/a8-p0-root-19 在不丢失原文的前提下暂合并为一条复合 duty；没有把不同主体、不同触发条件的责任规则合并成同一模板。
- **inherited_from**：清除 A/a14-p6-root-24、A/a15-p1-root-26、B/a5-p1-一-20、B/a9-p1-一-50 的错误/无谓继承；为 A/a16 列表项补首款责任语境继承，为 A/a16-p5-root-34 补前款处分规则继承，为 C/a11-p1-一-26 补 chapeau 禁止规范继承。所有被拒绝标题均不作为继承源。

## 五、逐条覆盖清单

短ID前缀 A/B/C 对应上文三部文档；完整 norm_id 见 JSONL。

| # | 短ID | verdict | confidence | 关键证据 |
|---:|---|---|---|---|
| 1 | A/a14-p6-root-24 | corrected | high | 末款是独立收缴规范，不是第（五）项购买、出售、使用伪造变造身份证行为的重复；原 conditions 重复动作，inherited_from 错接第（五）项。正文未明示收缴执行主体，actor_role 保守保留“未标明”。 |
| 2 | A/a15-p0-root-25 | corrected | high | 责任主体是现役军人、人民武装警察，不是“未标明”；action_key 应保留触发行为，条号和“依法追究刑事责任”不应混入动作，后果放入 consequence；conditions 不应重复整句。 |
| 3 | A/a15-p1-root-26 | corrected | high | 本款触发条件是“第十四条所列行为之一＋从事犯罪活动”，不能继承上一款“伪造、变造”的特定条件；actor_role 应补全，刑责后果放入 consequence。 |
| 4 | A/a16-p0-root-27 | corrected | high | “给予处分”是纪律责任后果，不是程序；actor_role 应为军队、武装警察部队有关人员。条件以完整款项引用替代“下列”占位，后果写入 consequence。 |
| 5 | A/a16-p0-root-28 | corrected | high | 本句是并列的刑事责任后果，主体和履职语境继承 root-27；“构成犯罪”是触发条件/动作核心，不能仅以“下列”代替前款行为范围。 |
| 6 | A/a16-p1-一-29 | corrected | high | 第（一）项是受禁止的失职行为，不是程序义务；actor_role 应继承首款具体人员范围，严重后果单列为条件，纪律处分与刑责后果由 root-27/28 提供。 |
| 7 | A/a16-p2-二-30 | corrected | high | 第（二）项是禁止性失职行为，原 modality=other 不准确；主体不是泛称“人员”，应为首款军队、武装警察部队有关人员，并继承首款两类责任后果。 |
| 8 | A/a16-p3-三-31 | corrected | high | 第（三）项是故意提供虚假信息的禁止行为，非一般程序；actor_role 应具体化为军队、武装警察部队有关人员，并继承首款责任语境。 |
| 9 | A/a16-p4-四-32 | corrected | high | “国家秘密”是泄露对象，不是行为主体；主体应为军队、武装警察部队有关人员。该项为禁止行为，并承接首款纪律处分和构成犯罪时的刑责。 |
| 10 | A/a16-p5-root-33 | corrected | high | 主体是公安机关人民警察，不是泛称公安机关；动作应指向前款第（四）项的泄露行为，“依法给予处分”是后果而非完整动作。 |
| 11 | A/a16-p5-root-34 | corrected | high | 本句主体承接公安机关人民警察，而非仅标“公安机关”；条件须同时保留前款第（四）项行为和“构成犯罪”，责任后果独立于 root-33 的行政处分。 |
| 12 | A/a17-p0-root-35 | corrected | high | 这是适用范围延伸条款；被适用的退休干部、退休士官不是义务主体，政府也不是执行主体。actor_role 改为“未标明”，动作仅保留“依照本办法执行”，阶段为 general。 |
| 13 | A/a18-p0-root-36 | corrected | high | 施行日期是独立法律效果，modality 宜为 effect；time_scope 应归一为完整日期“2008年1月1日”，不应拆成三个孤立值。 |
| 14 | B/a1-p0-root-1 | rejected | high | “交通运输是国民经济的先行，是国防建设的重要组成部分”是政策定位/说明性陈述，无义务、禁止、权限或法律效果谓语，不独立构成规范。 |
| 15 | B/a1-p0-root-2 | rejected | high | “组织良好的军事运输……具有重要作用”是目的性、评价性陈述，不是可执行规范；actor_role=组织 亦非句法主体。 |
| 16 | B/a1-p0-root-3 | corrected | medium | 全句含实质组织规范“实行派驻军事代表制度，设置军事代表办事处”，不应仅记为 other 泛化或把地点“交通部门”当主体；制定/设置主体未明示，actor_role 保留“未标明”，目的部分入条件。 |
| 17 | B/a2-p0-root-4 | corrected | high | 本条定义军事代表办事处的身份与助手地位，modality 应为 definition；actor_role 不应为泛称“部门”，action_key 应去掉条号并保留完整定义。 |
| 18 | B/a3-p0-root-5 | corrected | high | “要在……领导下……努力做好各项工作”是工作原则性义务，modality 应为 duty；主体是军事代表办事处，不是铁路、水路部门，阶段为 general。 |
| 19 | B/a4-p0-root-6 | rejected | high | “军事代表办事处的任务”是纯列表标题，无规范谓语，应拒绝；各分项自行承载义务，不应把该标题当成可继承规范。 |
| 20 | B/a4-p1-一-7 | corrected | high | 第（一）项是军事代表办事处的执行义务；actor_role 错标为国务院（国务院只是政策发布主体之一），action_key 应去序号，conditions 不应重复整句。 |
| 21 | B/a4-p2-二-8 | corrected | high | 第（二）项前句是独立任务义务；原 conditions 错继承第（一）项政策执行内容，actor_role=组织 是动词误作主体。 |
| 22 | B/a4-p2-二-9 | corrected | high | 第（二）项后句仍是军事代表办事处的协同与完成运输义务，不是对“组织”这一动词的主体标注；整句义务不应重复写入 conditions。 |
| 23 | B/a4-p3-三-10 | corrected | high | 主体是军事代表办事处，不是泛称部门；“根据总部和军区的意图”是行动依据条件，后续研究、提出要求、参与工作均为义务内容。 |
| 24 | B/a4-p4-四-11 | corrected | high | 第（四）项前句为独立协助义务；原 conditions 错继承第（三）项“根据总部和军区的意图”，actor_role 应改为军事代表办事处。 |
| 25 | B/a4-p4-四-12 | corrected | high | 第（四）项后句是独立方案编制与落实义务；不应继承第（三）项条件，主体仍是军事代表办事处。 |
| 26 | B/a4-p5-五-13 | corrected | high | 该项是军事代表办事处的常态工作义务；原 other 泛化、actor_role=部门 不准确，conditions 重复整句应删除。 |
| 27 | B/a4-p6-六-14 | corrected | high | 该项是审核、结算和指导义务；原 conditions 错继承第（五）项交通资料掌握内容，actor_role 应为军事代表办事处。 |
| 28 | B/a4-p7-七-15 | corrected | high | 设计审查、验收和维修管理指导是业务执行义务，不是 investigation；主体是军事代表办事处，原 conditions 重复整句。 |
| 29 | B/a4-p8-八-16 | corrected | high | 地方政府有关部门是协作对象，不是义务主体；主体应为军事代表办事处，阶段为执行而非 investigation。 |
| 30 | B/a4-p9-九-17 | corrected | high | 车站、港口是协同对象，主体是军事代表办事处；原 actor_role=政府、stage=investigation 均不准确。 |
| 31 | B/a4-p10-十-18 | corrected | high | 该项为军事代表办事处的执行义务；actor_role 错标为政府，action_key 应去序号，conditions 不应重复整句。 |
| 32 | B/a5-p0-root-19 | rejected | high | “军事代表办事处的设置”是纯标题，无独立规范谓语；应拒绝，且其下分项不应继承该标题。 |
| 33 | B/a5-p1-一-20 | corrected | high | 这是机构设置规范，主体由同条第（三）项“由军区或总部派出”可确定为军区或者总部；原 inherited_from 指向纯标题 root-19，应清除，conditions 不应重复整句。 |
| 34 | B/a5-p2-二-21 | corrected | high | “根据工作需要”是设置条件，不是动作主体；派设主体为军区或者总部，港航部门是设置地点/对象。 |
| 35 | B/a5-p2-二-22 | corrected | high | 地区设置及驻在安排是独立组织规范；主体为军区或者总部，条件仅为“港航部门较多的地区”，不应重复整句。 |
| 36 | B/a5-p3-三-23 | corrected | high | 本条配置派出主体和机构名称，主体是军区或者总部，不是泛称部门；原 conditions 错继承第（二）项港航地区安排。 |
| 37 | B/a5-p3-三-24 | corrected | high | 这是设置/撤销的建议上报程序，主体是军区；审批机关原文未指明，不能补造。conditions 不应继承第（二）项。 |
| 38 | B/a5-p4-四-25 | corrected | high | 这是师、团级办事处的职位配置规范，不是泛称机构的行为；适用层级应入条件，原 conditions 错继承港航地区设置内容。 |
| 39 | B/a5-p4-四-26 | corrected | high | 师级内部机构设置是独立组织规范；actor_role 应为军事代表办事处，条件应为师级，而非继承第（二）项。 |
| 40 | B/a5-p4-四-27 | corrected | high | 团级办事处的职位配置主体是办事处，不是被配置的工作人员；原 conditions 重复整句，应改为层级条件。 |
| 41 | B/a5-p4-四-28 | corrected | high | 营级办事处的职位配置主体是办事处，不是工作人员；原 conditions 错继承团级配置内容。 |
| 42 | B/a5-p5-五-29 | corrected | high | 主体明确为军队，不是工作人员；后勤保障和军用通信是军队承担的义务，modality 宜为 duty，conditions 不应重复整句。 |
| 43 | B/a6-p0-root-30 | rejected | high | “军事代表办事处的领导关系”是纯标题，无独立规范内容，应拒绝。 |
| 44 | B/a6-p1-一-31 | corrected | high | 这是双重领导关系规范，主体是军事代表办事处；军队派出机关和铁路、水路部门党委是领导主体/对象，不能用泛称“部门”替代受领导主体。 |
| 45 | B/a6-p2-二-32 | corrected | high | 本条确认各级办事处的垂直领导机制；actor_role 应为各级军事代表办事处，原 conditions 重复整句应删除。 |
| 46 | B/a6-p3-三-33 | corrected | high | 兼任义务主体是驻在的铁路、水路部门党委书记，不是泛称部门；师、团级办事处是适用对象，应入条件。 |
| 47 | B/a6-p3-三-34 | corrected | high | “应将”表明义务，modality 应为 duty；主体是铁路、水路部门党委，action_key 不应重复整句，conditions 应清空。 |
| 48 | B/a6-p4-四-35 | corrected | high | 主体是铁路、水路部门党委；“应”表明义务。原 conditions 错继承第（三）项选入党委内容，阶段为执行。 |
| 49 | B/a6-p4-四-36 | corrected | high | 主体是军事代表办事处，义务为请示报告和转达任务。quote 中“请求报告工作”按上下文理解为“请示报告工作”，仅规范 action_key 作此规范化，quote 不改。 |
| 50 | B/a7-p0-root-37 | rejected | high | “军事代表办事处与当地政府的关系”是纯标题，无独立规范谓语，应拒绝。 |
| 51 | B/a7-p1-一-38 | corrected | high | 义务主体是军事代表办事处，当地政府是请示报告对象；原 actor_role=政府 主客颠倒，conditions 不应继承标题。 |
| 52 | B/a7-p1-一-39 | corrected | high | 本句主体是地方政府，“应”表明义务；原 conditions 重复整句，action_key 应去冗余并保留提供资料、吸收参加两项内容。 |
| 53 | B/a7-p2-二-40 | corrected | high | 主体是军事代表办事处，不是政府；供应站是任务送达对象，提出供应任务为执行阶段义务。 |
| 54 | B/a7-p2-二-41 | corrected | high | 主体是军用饮食供应站，不是政府；接受指导并完成供应任务为义务，conditions 不应重复整句。 |
| 55 | B/a8-p0-root-42 | rejected | high | “军事代表办事处与铁路、水路部门的关系”是纯标题，无独立规范内容，应拒绝。 |
| 56 | B/a8-p1-一-43 | corrected | high | 主体是军事代表办事处；“应”表明协作义务，原 actor_role=部门 过泛，conditions 重复整句应删除。 |
| 57 | B/a8-p2-二-44 | corrected | high | 本条全部行为均以军事代表办事处为主体，铁路、水路部门是对象；modality 应为 duty，conditions 不应重复整句。 |
| 58 | B/a8-p3-三-45 | corrected | high | 主体是铁路、水路部门，“应”表明义务；原 other 泛化，action_key 含序号且 conditions 重复整句。 |
| 59 | B/a8-p4-四-46 | corrected | high | 主体是铁路、水路部门；“要”在此为规范性义务表达，modality 应为 duty，conditions 不应重复整句。 |
| 60 | B/a8-p4-四-47 | corrected | high | 本句承前款主体铁路、水路部门，是保障义务的具体化，不是无主体 other；action_key 应保留全部保障内容，conditions 应清空。 |
| 61 | B/a8-p5-五-48 | corrected | high | 主体是车站、港口；“根据……要求”和“紧急或者特殊任务”是适用条件，不应重复整句或仅保留泛化部门。 |
| 62 | B/a9-p0-root-49 | rejected | high | “军事代表办事处与部队的关系”是纯标题，无独立规范内容，应拒绝。 |
| 63 | B/a9-p1-一-50 | corrected | high | 主体是军事代表办事处，不是“未标明”；原 inherited_from 指向纯标题 root-49，应清除，conditions 不应重复整句。 |
| 64 | B/a9-p2-二-51 | corrected | high | 主体是部队，不是动词“组织”；“组织实施军事运输时”是条件，后续接受指导、联系、反映、听取均为义务。 |
| 65 | B/a9-p3-三-52 | corrected | high | 这是复合主体的协同义务，不能仅标“组织”；modality 应为 duty，conditions 不应重复整句。 |
| 66 | B/a9-p4-四-53 | corrected | high | 本条是特定任务下的领导关系，主体是驻车站、港口军事代表办事处；条件应仅保留执行《纪律条》任务，不能重复整句。 |
| 67 | B/a9-p4-四-54 | corrected | high | 主体是执勤分队，不是泛称组织；“应”表明义务，conditions 不应重复整句。 |
| 68 | B/a10-p0-root-55 | rejected | high | “对军事代表办事处的要求”是纯列表标题，无独立规范谓语，应拒绝。 |
| 69 | B/a10-p1-一-56 | corrected | high | 本条是标题“要求”下的政治建设义务，主体是军事代表办事处；原 actor_role=组织 不准确，conditions 不应重复整句。 |
| 70 | B/a10-p2-二-57 | corrected | high | 主体是军事代表办事处，铁路、水路部门和人民群众是学习对象；modality 应为 duty，阶段为一般要求而非 execution。 |
| 71 | B/a10-p3-三-58 | corrected | high | 这是行为要求，不是 definition；主体是军事代表办事处，原 definition 误判应改为 duty，conditions 不应重复整句。 |
| 72 | B/a10-p4-四-59 | corrected | high | 这是工作作风义务，主体是军事代表办事处；原 other 泛化，conditions 重复整句应删除。 |
| 73 | B/a10-p5-五-60 | corrected | high | 这是业务学习与能力提升义务，主体是军事代表办事处；原 actor_role=部门 不准确。quote 中“职业务”按重复字校对为 action_key 的“业务”，quote 不改。 |
| 74 | B/a10-p6-六-61 | corrected | high | “国家军事机密”是保密对象，不是主体；主体应为军事代表办事处，modality 应为 duty，conditions 不应重复整句。 |
| 75 | C/a1-p0-root-1 | corrected | high | 本条是制定实施细则的立法依据/目的条款，actor_role 应为制定机关国务院；action_key 仅保留“制定本实施细则”，依据和简称不应混入动作或 conditions。 |
| 76 | C/a2-p0-root-2 | corrected | high | 本条确认邮电部的国务院邮政主管部门地位并配置全国邮政管理职权，modality 宜为 power；actor_role 不应仅为国务院，action_key 应去条号并突出管理职权。 |
| 77 | C/a2-p1-root-3 | corrected | high | 地区邮政管理职权主体是各省、自治区、直辖市邮电管理局，不是泛称机构；定义性身份与管理职权合并表达，conditions 不应重复整句。 |
| 78 | C/a3-p0-root-4 | corrected | high | 市、县邮电局是邮政企业并经授权管理地区邮政工作；actor_role=企业 过泛，授权是行权条件，身份定义不宜重复入 conditions。 |
| 79 | C/a3-p1-root-5 | corrected | high | 这是“分支机构”的范围定义，modality 应为 definition；不存在行为主体，actor_role 应为未标明，conditions 不应重复定义。 |
| 80 | C/a3-p1-root-6 | corrected | high | 这是服务点的定义，modality 应为 definition；邮政企业是所有/隶属对象而非定义行为主体，conditions 应清空。 |
| 81 | C/a3-p2-root-7 | corrected | high | “视同”是法律拟制定义，不是一般 other；actor_role 不应为邮政企业，conditions 不应重复整句。 |
| 82 | C/a4-p0-root-8 | corrected | high | 禁止主体是任何单位或者个人，不能仅标个人；action_key 不应吞入但书。条件为未经委托，例外为国务院另有规定；主规则不是例外规则，priority 应清空。 |
| 83 | C/a4-p1-root-9 | corrected | high | 这是信函的法定定义，actor_role 不应为个人；定义本身不是适用条件，conditions 应清空。 |
| 84 | C/a4-p1-root-10 | corrected | high | 法定定义主体不是个人；action_key 首字被误截为“他”，应恢复“其他”，conditions 不应重复定义。 |
| 85 | C/a4-p1-root-11 | corrected | high | “由邮电部规定”配置规范制定权，主体是邮电部，不是个人。其承接的具体内容对象原文未展开，action_key 保守保留“规定具体内容”，不补造范围。 |
| 86 | C/a5-p0-root-12 | corrected | high | 义务主体是邮政企业，不是被委托的个人；协商一致和签订合同均属其义务，触发条件为委托代办邮政业务。 |
| 87 | C/a6-p0-root-13 | corrected | high | 这是“邮政用户”的法定定义，modality 应为 definition；被定义群体不是义务行为主体，conditions 不应重复定义。 |
| 88 | C/a7-p0-root-14 | confirmed_correct | high | 邮政企业服务义务的 modality=duty、actor_role=企业、action_key 两项义务、stage=general、conditions/exceptions 为空均与原文一致；quote 逐字准确。 |
| 89 | C/a7-p1-root-15 | corrected | high | “负有……责任”是义务，modality 应为 duty；主体是任何单位或者个人，不能仅标个人，conditions 不应重复整句。 |
| 90 | C/a7-p1-root-16 | corrected | high | 禁止主体是任何单位或者个人；action_key 在“所”处截断，应补足“禁止的活动”。conditions 不应继承上一句保护责任。 |
| 91 | C/a7-p1-root-17 | rejected | high | 与 root-16 为同一句、同一区间的重复实例；action_key 仅剩“的活动”，actor_role=法律 明显错误，应拒绝重复残片，保留 root-16 的完整禁止规范。 |
| 92 | C/a7-p2-root-18 | corrected | high | 禁止对象包括邮件，原 action_key 漏“邮件”；运输、传递过程是条件，国家安全/追查犯罪的法定检查是例外，不应塞入条件或留空 exceptions。主禁止阶段为 general。 |
| 93 | C/a8-p0-root-19 | corrected | medium | 原 actor_role=国家 过泛，且一句包含三类机关的程序义务和邮政企业的拣出、登记、交接义务。本轮以复合主体/复合动作保留完整语义；工程上应拆分为“机关通知与手续”和“邮政企业拣出交接”两条，故置信度 medium。 |
| 94 | C/a8-p0-root-20 | corrected | high | 退还义务主体是进行检查、扣留、冻结的公安机关、国家安全机关、检察机关，不是泛称国家；条件应保留原文的或然关系，不应拆成两个累积条件。 |
| 95 | C/a8-p0-root-21 | corrected | high | 责任主体是相关的公安机关、国家安全机关、检察机关，不能仅标公安机关；action_key 错拼“赔偿·并开列……”，conditions 错继承前文全部程序。触发行为与期间入条件/动作，赔偿写入 consequence。 |
| 96 | C/a9-p0-root-22 | corrected | high | 义务主体包括人民法院和检察机关，原 actor_role 仅标人民法院不完整；条件为依法没收国内邮件、汇款、储蓄存款，阶段为执行。 |
| 97 | C/a9-p0-root-23 | corrected | high | 主体是海关，不是人民法院、检察机关；没收对象为进出口国际邮递物品，不能继承前句国内邮件条件。action_key 应补足“没收……决定”。 |
| 98 | C/a10-p0-root-24 | corrected | high | 义务主体是有关单位，不是“法律”；出具证明的机关是程序环节主体。条件为依法收集、调取证据或查阅档案，action_key 基本完整。 |
| 99 | C/a11-p0-root-25 | corrected | high | 禁止主体是任何单位或者个人，不能仅标个人；chapeau 有独立禁止效力，保留但以完整款项引用替代“下列”占位。 |
| 100 | C/a11-p1-一-26 | corrected | high | 第（一）项在 chapeau 下是禁止行为，不是 other；主体继承任何单位或者个人，并保留“妨害邮政工作正常进行”的限定条件。 |

## 六、需后续法律/建模小组确认

1. **C/a8-p0-root-19 的拆分粒度**：同一 source span 内两类主体、两组程序动作，建议拆成“公安机关/国家安全机关/检察机关出具通知并办理手续”和“邮政企业指派专人拣出、登记、交接”两条。
2. **B/a1-p0-root-3 的设置主体**：原文未明示“实行派驻军事代表制度、设置军事代表办事处”的执行主体，本轮保守记为未标明；可结合军队编制法制确定是否为军区/总部。
3. **A/a14-p6-root-24 的收缴主体**：原文仅写“予以收缴”，未明示公安机关或其他执行机关，本轮保留未标明，避免无文本根据地补全。
4. **C/a4-p1-root-11 的“具体内容”指代**：原文承接“信函”“其他具有信件性质的物品”两项定义，但未明确列举，action_key 保守保留“规定具体内容”。

以上争点均已在 JSONL 给出可落地的暂定修正，不需要把整条留空为 needs_legal_review。

## 七、官方文本来源

- 《现役军人和人民武装警察居民身份证申领发放办法》：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f4052ddb0031e
- 《中国人民解放军驻铁路、水路沿线交通部门军事代表条例》：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f407ec5300375
- 《中华人民共和国邮政法实施细则》：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f409700e404e5

本轮仅写入本报告与同名 JSONL；未修改 inventory、黄金集、源码或 normalized 原文。
