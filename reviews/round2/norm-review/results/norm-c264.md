# norm-c264 规范实例逐条复核报告

## 一、范围、依据与版本边界

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c264.jsonl` 全部 **100** 个实例，norm_id 唯一且顺序完整，覆盖《中华人民共和国立法法》2015年文本第15—61条。
- 原文依据：逐条核对 `data/normalized/legislation-law-2015.json`。程序校验确认 **100/100 原 quote 均为对应条文连续子串**，且与 inventory span.quote 逐字一致，因此全部 `corrected_quote=null`。
- 库存基线：逐条读取 `data/semantic/inventory_v2.json` 中该文档294个规范实例，定位本片100条的 template、applicability、span、inherited_from、table。compact 切片仅将 conditions/exceptions 的对象包装摊平为文本，语义内容与 inventory 一致。
- 交叉材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。major 报告直接个案为劳动合同法赔偿责任及2023年《立法法》第111条，不在本片；本轮沿用其“真实主体、完整动作、触发条件、阶段、例外、不得对象冒充主体”的口径。skipped-fragments 报告未列出本片文档，inventory 中本片100条均为 `region=main`、`table={}`，无需恢复隔离碎片。
- 版本边界：normalized 元数据为2015年文本、`official_status=已修改`。本轮只复核仓内2015年条文，不用2023年修正内容倒灌。
- 官方法源：[国家法律法规数据库《中华人民共和国立法法》](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E7%AB%8B%E6%B3%95%E6%B3%95&id=2c909fdd678bf17901678bf783fc0767)。
- 未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件；仅写入本报告与 `norm-c264.jsonl`。

## 二、裁决统计

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 3 |
| corrected | 96 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 85 |
| medium | 15 |
| low | 0 |


96 个 corrected 实例的字段修正分布（同一实例可涉及多个字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 29 |
| actor_role | 84 |
| action_key | 74 |
| consequence | 13 |
| stage | 26 |
| conditions | 81 |
| exceptions | 3 |
| time_scope | 8 |
| inherited_from | 24 |
| quote | 0 |
| table | 0 |

修正模板ID共 96 个且全部唯一；所有 `corrected_inherited_from` 目标均存在于 inventory，无自引用。

## 三、主要缺陷与处理

1. **主体错绑**：“法律”“全国人民代表大会”“人员”等法源、对象或截断名词大量替代真实主体。已分别恢复提案人、常务委员会、国家主席、法律委员会、委员长会议、有关专门委员会、常委会工作机构等；法条未明示主体者保守记为“未标明”并标 medium。
2. **动作整句与残片**：删除条号污染和整句自指，清除“也”“根据需要”“必要时”等连接/条件残片；第20、33、41、47、49、52条等恢复完整程序链，并将过半数通过、终止审议等法律效果放入 consequence。
3. **模态与阶段**：权力配置、程序、义务、许可、权利和法律效果分别使用 power、procedure、duty、permission、right、effect；原 service 在撤回、表决、重新提出场景改为 decision，征求意见、评估、公布征求意见场景改为 pre_decision。
4. **条件与例外**：第28条“特殊情况”、第37条“经委员长会议决定不公布”、第59条“由其他法律规定废止”进入 exceptions 并置 priority=exception；第36条末款清除错误“听证情况”，第52、54、56、60条清除前句污染并补足真实触发条件。
5. **继承关系**：第16、21、33、36、39、52、54、56、60条等分句补足父规则继承；并列选择（第23、41、43条）不串行继承；第45条两项解释事由直接继承引领句 root-105。
6. **拆分、合并与拒绝**：root-125 是纯触发条件碎片，拒绝独立成例并并入 root-126；对含不同主体/模态或不同程序阶段的复合规则给出 split_note，在保持100行输入映射的前提下不擅自新增 norm_id。
7. **引文与表格**：100/100引文准确，全部为正文区、空 table metadata；本轮无 corrected_quote、无 corrected_table。

## 四、需工程修复清单

- **上下文主体恢复**：第16条先行提出主体为提案人；第25、44、59条公布主体为国家主席；第33条反馈主体为法律委员会；第36条论证/听证报告主体依组织机关恢复；第52条规划通过主体为委员长会议。
- **未明示主体策略**：第17、28、37、57、58、59条部分分句未明示具体发送/公布/刊载主体，结果保留“未标明”并标 medium，需项目统一决定是否按职能上下文补全。
- **复合规范拆分**：至少落实本报告 split_required=true 的规则，尤其第20、24、33、38、41、47、49、52、58、60条，避免一条模板混合多个行为主体或程序阶段。
- **条件/例外结构化**：不得将主体清单、报告内容或整句规范复制为条件；“除……外”与“但是……除外”须区分真正例外和正向限定。
- **阶段枚举**：本片使用 general、pre_decision、decision；建议项目固化立法提案、审议、表决、公布、解释等更细阶段，但不得把撤回/表决归为 service。

## 五、需仲裁清单

- 无 `needs_legal_review` 实例；本片实体规范均可由仓内官方法源确定。
- medium 项主要涉及法条未明示主体或复合程序建模，属于工程口径选择，建议首席复核统一“未标明 vs 职能推断”和“一行为一模态”的拆分强度。

## 六、拆分、合并与拒绝汇总

- 建议拆分：17 条，详见 JSONL 的 `split_required` / `split_note`。
- 合并：1 条拒绝碎片并入目标规则。
- 拒绝：1 条。
  - `legislation-law-2015-a56-p0-root-125` → legislation-law-2015-a56-p0-root-126：“如果提案人认为必须制定该法律”只是第56条重新提出权限的触发条件，没有独立规范动作或后果；应拒绝独立实例并并入root-126的conditions。
- 同span但不同模态/选择的 root-79/80、root-98/99、root-101/102 均保留为独立实例，不按重复删除。

## 七、100条逐条覆盖索引

| # | norm_id | 判定 | 置信度 | 修正后语义/处理 |
|---:|---|---|---|---|
| 1 | `legislation-law-2015-a15-p1-root-40` | confirmed_correct | high | 维持原实例；第15条第二款许可主体为专门委员会，动作是邀请提案人列席会议并发表意见；条件仅限定审议场合，阶段、引文及空table均正确。 |
| 2 | `legislation-law-2015-a16-p0-root-41` | corrected | high | permission / 提案人 / 先向常务委员会提出法律案 / general。原主体“全国人民代表大会”是法律案的审议机关，不是先行提出主体；本条规范提案人在闭会期间先向常委会提出的权限，后续审议和说明程序应保留为后果/程序链。 |
| 3 | `legislation-law-2015-a16-p1-root-42` | corrected | high | duty / 常务委员会 / 通过多种形式征求全国人民代表大会代表的意见，并将有关情况予以反馈 / general；继承=1条。原主体“法律”错误；主语是常务委员会，义务包含征求意见和反馈两项动作，并应继承第16条前款的审议语境。 |
| 4 | `legislation-law-2015-a16-p1-root-43` | corrected | high | permission / 专门委员会和常务委员会工作机构 / 邀请有关的全国人民代表大会代表参加立法调研 / general。本条是独立调研邀请权限，原条件错承前款“常务委员会依照前款规定审议法律案”；条件应回到本句立法调研场合。 |
| 5 | `legislation-law-2015-a17-p0-root-44` | corrected | medium | duty / 未标明 / 在会议举行的一个月前将法律草案发给代表 / general。法条未明示发送草案的义务主体，保守记为未标明；时间范围应保留“会议举行的一个月前”，不能仅写“一个月”。 |
| 6 | `legislation-law-2015-a18-p0-root-45` | corrected | high | procedure / 大会全体会议、各代表团 / 听取提案人的说明后，由各代表团进行审议 / general。这是法定审议程序而非other；动作应删除条号和整句自指，主体分别覆盖听取说明的大会全体会议与进行审议的各代表团。 |
| 7 | `legislation-law-2015-a18-p1-root-46` | corrected | high | duty / 提案人 / 派人听取意见，回答询问 / general。义务主体是提案人，不是“法律”；条件只保留审议场合，主体名称不应混入条件。 |
| 8 | `legislation-law-2015-a18-p2-root-47` | corrected | high | duty / 有关机关、组织 / 派人介绍情况 / general。主体和动作正确，但原条件尾部混入主体“有关机关、组织”；应保留审议场合和代表团要求两项前提。 |
| 9 | `legislation-law-2015-a19-p0-root-48` | corrected | high | procedure / 有关的专门委员会 / 进行审议，向主席团提出审议意见，并印发会议 / general。本条配置专门委员会的审议程序，不是全国人民代表大会的other；动作须去除条号并保留审议、提出意见、印发会议完整链条。 |
| 10 | `legislation-law-2015-a20-p0-root-49` | corrected | high | duty / 法律委员会 / 根据各代表团和有关的专门委员会的审议意见进行统一审议，向主席团提出审议结果报告和法律草案修改稿，说明重要的不同意见，并在主席团会议审议通过后印发会议 / general；建议拆分。原动作只截取“说明”及后续印发，丢失统一审议和提出报告/修改稿；主体应为法律委员会，重要不同意见是说明义务的触发条件。 |
| 11 | `legislation-law-2015-a21-p0-root-50` | corrected | high | permission / 主席团常务主席 / 召开各代表团团长会议，就法律案中的重大问题听取各代表团的审议意见，进行讨论，并将讨论的情况和意见向主席团报告 / general。许可主体是主席团常务主席，不是“法律”；“必要时”是权限启动条件，动作应完整保留会议、听取意见、讨论和报告。 |
| 12 | `legislation-law-2015-a21-p1-root-51` | corrected | high | permission / 主席团常务主席 / 就法律案中的重大的专门性问题，召集代表团推选的有关代表进行讨论，并将讨论的情况和意见向主席团报告 / general；继承=1条。第二款“也可以”承前款主席团常务主席的权限和审议语境；原主体“法律”错误，动作中的专门性问题及报告对象须完整保留。 |
| 13 | `legislation-law-2015-a22-p0-root-52` | corrected | high | duty / 提案人 / 说明理由，并向大会报告 / decision；建议拆分。撤回规范的主体是提案人，不是“法律”；说明和报告是提案人义务，主席团同意是前置条件，终止审议是法律效果，阶段应为交付表决前的decision而非service。 |
| 14 | `legislation-law-2015-a23-p0-root-53` | corrected | high | permission / 大会全体会议 / 授权常务委员会根据代表的意见进一步审议、作出决定，并将决定情况向全国人民代表大会下次会议报告 / decision。授权主体是大会全体会议，不是“法律”；须保留重大问题和主席团提出两项前提，大会全体会议的身份已由actor_role表达，并保留下次会议报告的后续程序。 |
| 15 | `legislation-law-2015-a23-p0-root-54` | corrected | high | permission / 大会全体会议 / 授权常务委员会根据代表的意见进一步审议、提出修改方案，提请全国人民代表大会下次会议审议决定 / decision。本项是第23条另一种授权路径，与root-53并列而非继承；主体应为大会全体会议，条件保留重大问题和主席团提出，动作保留修改方案和下次会议审议决定。 |
| 16 | `legislation-law-2015-a24-p0-root-55` | corrected | high | procedure / 法律委员会、主席团、大会全体会议 / 根据各代表团的审议意见修改法律草案并提出表决稿，由主席团提请大会全体会议表决 / decision；建议拆分。本条是表决程序链，不是other；原动作整句复述并含条号，应分离修改提案、提请表决和过半数通过效果。 |
| 17 | `legislation-law-2015-a25-p0-root-56` | corrected | high | duty / 国家主席 / 签署主席令予以公布 / general。公布义务主体是国家主席，不是全国人民代表大会；全国人大通过是适用条件，动作应去除条号。 |
| 18 | `legislation-law-2015-a26-p0-root-57` | corrected | high | permission / 委员长会议 / 向常务委员会提出法律案 / general。原主体“未标明”错误；委员长会议是提案主体，常务委员会会议审议是后续程序，应分字段保留。 |
| 19 | `legislation-law-2015-a26-p1-root-58` | corrected | high | permission / 国务院、中央军事委员会、最高人民法院、最高人民检察院、全国人民代表大会各专门委员会 / 向常务委员会提出法律案 / general；建议拆分。原主体仅保留“国务院”，遗漏其他并列提案主体；提案权限与列入议程程序应分别表示。 |
| 20 | `legislation-law-2015-a26-p1-root-59` | corrected | high | permission / 委员长会议 / 建议提案人修改完善法律案后再向常务委员会提出 / general。主体应是委员长会议，不是“法律”；条件是委员长会议对重大问题的判断，动作应完整表达建议修改完善后重新提出。 |
| 21 | `legislation-law-2015-a27-p0-root-60` | corrected | high | permission / 常务委员会组成人员十人以上联名 / 向常务委员会提出法律案 / general；建议拆分。原主体“人员”丢失常务委员会组成人员及十人以上联名限定；提案权限和议程决定程序不能混为同一动作。 |
| 22 | `legislation-law-2015-a27-p0-root-61` | corrected | high | duty / 委员长会议 / 向常务委员会会议报告或者向提案人说明法律案不列入常务委员会会议议程 / general；继承=1条。“不列入议程”后的报告或说明义务由作出议程决定的委员长会议承担，不是“人员”；应继承root-60的提案议程语境。 |
| 23 | `legislation-law-2015-a27-p1-root-62` | confirmed_correct | high | 维持原实例；第27条第二款与第15条第二款同型，许可主体、邀请动作、审议条件、阶段、引文及空table均正确；两条分属不同条文，不应作为重复实例删除。 |
| 24 | `legislation-law-2015-a28-p0-root-63` | corrected | medium | duty / 未标明 / 在会议举行的七日前将法律草案发给常务委员会组成人员 / general。法条未明示发稿主体，保守记为未标明；“除特殊情况外”是真正例外，不应混入条件，时间应保留“会议举行的七日前”。 |
| 25 | `legislation-law-2015-a28-p1-root-64` | corrected | high | duty / 常务委员会 / 邀请有关的全国人民代表大会代表列席会议 / general。邀请列席的主体是常务委员会，不是“法律”；条件只保留审议场合。 |
| 26 | `legislation-law-2015-a29-p0-root-65` | corrected | high | duty / 常务委员会 / 一般经三次常务委员会会议审议后交付表决 / general。三次审议是法定一般程序，主体为常务委员会；“一般”是义务的柔性限定，应保留在动作中而非列为独立条件，原stage=service不适宜。 |
| 27 | `legislation-law-2015-a29-p1-root-66` | corrected | high | procedure / 常务委员会 / 在全体会议上听取提案人的说明，由分组会议进行初步审议 / general；建议拆分。本条是第一次审议程序，不是other；动作应去除整句复述，保留全体会议听取说明和分组会议初步审议两阶段。 |
| 28 | `legislation-law-2015-a29-p2-root-67` | corrected | high | procedure / 常务委员会 / 在全体会议上听取法律委员会关于法律草案修改情况和主要问题的汇报，由分组会议进一步审议 / general；建议拆分。第二次审议程序应保留听取汇报和进一步审议两阶段，主体是常务委员会，不是“法律”。 |
| 29 | `legislation-law-2015-a29-p3-root-68` | corrected | high | procedure / 常务委员会 / 在全体会议上听取法律委员会关于法律草案审议结果的报告，由分组会议对法律草案修改稿进行审议 / general；建议拆分。第三次审议程序不是other；动作须去除条号并完整保留报告听取和修改稿审议。 |
| 30 | `legislation-law-2015-a29-p4-root-69` | corrected | high | permission / 常务委员会 / 召开联组会议或者全体会议，对法律草案中的主要问题进行讨论 / general。许可主体是常务委员会，不是“法律”；“根据需要”是条件，动作应保留会议形式和讨论对象。 |
| 31 | `legislation-law-2015-a30-p0-root-70` | corrected | high | permission / 常务委员会 / 经两次常务委员会会议审议后交付表决 / decision。这是意见一致时减少审议次数并交付表决的权限，主体为常务委员会；阶段应体现交付表决的decision。 |
| 32 | `legislation-law-2015-a30-p0-root-71` | corrected | high | permission / 常务委员会 / 经一次常务委员会会议审议即交付表决 / decision。原条件尾部“也”是连接残片；应保留单一调整/部分修改与意见一致两项前提，阶段为decision。 |
| 33 | `legislation-law-2015-a31-p0-root-72` | corrected | high | duty / 提案人 / 派人听取意见，回答询问 / general。义务主体是提案人，不是“法律”；条件不应混入主体名称。 |
| 34 | `legislation-law-2015-a31-p1-root-73` | corrected | high | duty / 有关机关、组织 / 派人介绍情况 / general。主体和动作正确，但条件尾部混入主体；应仅保留审议场合和小组要求。 |
| 35 | `legislation-law-2015-a32-p0-root-74` | corrected | high | procedure / 有关的专门委员会 / 进行审议，提出审议意见，印发常务委员会会议 / general。本条是专门委员会的法定审议程序，不是“法律”的other；动作应去除条号并保留完整程序链。 |
| 36 | `legislation-law-2015-a32-p1-root-75` | corrected | high | permission / 有关的专门委员会 / 邀请其他专门委员会的成员列席会议，发表意见 / general。许可主体是有关的专门委员会，不是“法律”；动作和条件基本正确，仅需纠正主体。 |
| 37 | `legislation-law-2015-a33-p0-root-76` | corrected | high | duty / 法律委员会 / 根据常务委员会组成人员、有关的专门委员会的审议意见和各方面提出的意见进行统一审议，提出修改情况的汇报或者审议结果报告和法律草案修改稿，并对重要的不同意见予以说明 / general；建议拆分。原动作只保留“说明”，丢失统一审议和提出报告/修改稿；主体应为法律委员会，重要不同意见是说明义务条件。 |
| 38 | `legislation-law-2015-a33-p0-root-77` | corrected | high | duty / 法律委员会 / 向有关的专门委员会反馈 / general；继承=1条。反馈义务主体是法律委员会，不是“专门委员会”；条件是未采纳有关专门委员会意见，应继承root-76的统一审议语境。 |
| 39 | `legislation-law-2015-a33-p1-root-78` | corrected | high | duty / 法律委员会 / 邀请有关的专门委员会的成员列席会议，发表意见 / general。义务主体是法律委员会，不是“法律”；动作和条件正确。 |
| 40 | `legislation-law-2015-a34-p0-root-79` | corrected | high | duty / 专门委员会 / 召开全体会议审议法律案 / general。本条前半句是召开全体会议的强制义务，动作不应吞入下一分句“根据需要”；主体正确。 |
| 41 | `legislation-law-2015-a34-p0-root-80` | corrected | high | permission / 专门委员会 / 要求有关机关、组织派有关负责人说明情况 / general。同句后半句是独立许可，主体为专门委员会；“根据需要”应入条件，不能丢失。 |
| 42 | `legislation-law-2015-a35-p0-root-81` | confirmed_correct | high | 维持原实例；第35条专门委员会之间对重要问题意见不一致时向委员长会议报告：duty、主体、动作、条件、阶段、引文及空table均正确。 |
| 43 | `legislation-law-2015-a36-p0-root-82` | corrected | high | duty / 法律委员会、有关的专门委员会和常务委员会工作机构 / 听取各方面的意见 / pre_decision。义务主体是三个并列机构，不是“法律”；听取各方面意见属于表决前决策准备，阶段应为pre_decision，条件不应混入主体清单。 |
| 44 | `legislation-law-2015-a36-p0-root-83` | corrected | high | permission / 法律委员会、有关的专门委员会和常务委员会工作机构 / 采取座谈会、论证会、听证会等多种形式听取意见 / pre_decision；继承=1条。听取意见形式许可的主体承前款三个机构，不是“法律”；阶段应为决策前征求意见，且应继承root-82。 |
| 45 | `legislation-law-2015-a36-p1-root-84` | corrected | high | duty / 法律委员会、有关的专门委员会和常务委员会工作机构 / 召开论证会，听取有关专家、部门和全国人民代表大会代表等方面的意见 / pre_decision；继承=1条。论证会义务主体承第36条首款三个机构，不是“法律”；专业性强和需要可行性评价是累积条件，阶段为pre_decision。 |
| 46 | `legislation-law-2015-a36-p1-root-85` | corrected | medium | duty / 法律委员会、有关的专门委员会和常务委员会工作机构 / 向常务委员会报告论证情况 / pre_decision；继承=1条。报告义务主体依上下文为组织论证会的机构，法条未另列主体；条件应是已召开论证会，不能只写“论证情况”。 |
| 47 | `legislation-law-2015-a36-p2-root-86` | corrected | high | duty / 法律委员会、有关的专门委员会和常务委员会工作机构 / 召开听证会，听取有关基层和群体代表、部门、人民团体、专家、全国人民代表大会代表和社会有关方面的意见 / pre_decision；继承=1条。听证会义务主体承第36条首款三个机构，不是“法律”；两项触发条件为择一关系加上“需要听证”，阶段为pre_decision。 |
| 48 | `legislation-law-2015-a36-p2-root-87` | corrected | medium | duty / 法律委员会、有关的专门委员会和常务委员会工作机构 / 向常务委员会报告听证情况 / pre_decision；继承=1条。报告主体依上下文为组织听证会的机构；条件应是已召开听证会，原“听证情况”只是报告内容而非完整适用条件。 |
| 49 | `legislation-law-2015-a36-p3-root-88` | corrected | high | duty / 常务委员会工作机构 / 将法律草案发送相关领域的全国人民代表大会代表、地方人民代表大会常务委员会以及有关部门、组织和专家征求意见 / pre_decision；继承=1条。原条件“听证情况”与本款无关；本款是列入议程法律案的草案征求意见义务，应继承第36条首款议程语境。 |
| 50 | `legislation-law-2015-a37-p0-root-89` | corrected | medium | duty / 未标明 / 在常务委员会会议后将法律草案及其起草、修改的说明等向社会公布，征求意见 / pre_decision。公布义务主体法条未明示，保守记为未标明；但书是真正例外，应从动作中剥离并置priority=exception，阶段为pre_decision。 |
| 51 | `legislation-law-2015-a37-p0-root-90` | corrected | medium | duty / 未标明 / 向社会公布征求意见 / pre_decision；继承=1条。这是征求意见期间的最低限度规则，不是other；主体承前款未明示，时间应保留“一般不少于三十日”。 |
| 52 | `legislation-law-2015-a37-p0-root-91` | corrected | medium | duty / 未标明 / 向社会通报征求意见的情况 / pre_decision；继承=1条。通报义务主体法条未明示；条件应是已经公布征求意见，原“征求意见的情况”是通报内容而非条件。 |
| 53 | `legislation-law-2015-a38-p0-root-92` | corrected | high | duty / 常务委员会工作机构 / 收集整理分组审议的意见和各方面提出的意见以及其他有关资料，分送法律委员会和有关的专门委员会，并根据需要印发常务委员会会议 / pre_decision；建议拆分。主体正确，但原条件混入主体名称；收集、分送和按需印发是不同程序颗粒，阶段应为pre_decision。 |
| 54 | `legislation-law-2015-a39-p0-root-93` | corrected | high | permission / 常务委员会工作机构 / 对法律草案中主要制度规范的可行性、法律出台时机、法律实施的社会效果和可能出现的问题等进行评估 / pre_decision。评估权限主体正确，但条件不应混入主体；两个时间/事项前提应完整保留，阶段为审议结果报告前的pre_decision。 |
| 55 | `legislation-law-2015-a39-p0-root-94` | corrected | high | duty / 法律委员会 / 在审议结果报告中说明评估情况 / pre_decision；继承=1条。说明义务主体是法律委员会，不是“法律”；条件应覆盖已开展评估，并继承root-93的评估语境。 |
| 56 | `legislation-law-2015-a40-p0-root-95` | corrected | high | duty / 提案人 / 说明理由，并向常务委员会报告 / decision；建议拆分。撤回规范主体是提案人，不是“法律”；说明和报告是提案人义务，委员长会议同意是前置条件，终止审议是效果，阶段应为decision而非service。 |
| 57 | `legislation-law-2015-a41-p0-root-96` | corrected | high | procedure / 法律委员会、委员长会议、常务委员会 / 根据常务委员会组成人员的审议意见修改法律草案并提出表决稿，由委员长会议提请常务委员会全体会议表决 / decision；建议拆分。本条是表决程序链，不是other；动作应去除条号并分离修改提案、提请表决和过半数通过效果。 |
| 58 | `legislation-law-2015-a41-p1-root-97` | corrected | high | permission / 委员长会议 / 决定将个别意见分歧较大的重要条款提请常务委员会会议单独表决 / decision。许可主体是委员长会议，不是“法律”；条件应保留表决前、审议情况和条款重大分歧，主体名称不应混入条件，阶段为decision。 |
| 59 | `legislation-law-2015-a41-p2-root-98` | corrected | high | permission / 委员长会议 / 决定将法律草案表决稿交付表决 / decision。原动作以“也”结尾，是连接残片；主体应为委员长会议，条件只保留单独表决后的判断依据，动作只保留交付表决这一选择。 |
| 60 | `legislation-law-2015-a41-p2-root-99` | corrected | high | permission / 委员长会议 / 决定暂不付表决，交法律委员会和有关的专门委员会进一步审议 / decision。本项是暂不付表决并交有关委员会进一步审议的独立选择，主体应为委员长会议；条件只保留单独表决后的判断依据，与root-98并列且不相互继承。 |
| 61 | `legislation-law-2015-a42-p0-root-100` | corrected | high | procedure / 委员长会议 / 向常务委员会报告 / decision；建议拆分。本条是条件触发后的报告及终止程序，不是other；两类两年期间为择一关系，已合并为一个完整条件，报告主体为委员长会议。 |
| 62 | `legislation-law-2015-a43-p0-root-101` | corrected | high | permission / 委员长会议 / 决定合并表决 / decision。原动作“合并表决也”含连接残片；许可主体是委员长会议，动作应只保留合并表决，条件保留多部法律同类条款一并提案。 |
| 63 | `legislation-law-2015-a43-p0-root-102` | corrected | high | permission / 委员长会议 / 决定分别表决 / decision。本项是分别表决的独立许可，主体应为委员长会议；与root-101为并列选择，不应相互继承。 |
| 64 | `legislation-law-2015-a44-p0-root-103` | corrected | high | duty / 国家主席 / 签署主席令予以公布 / general。公布义务主体是国家主席，不是“法律”；常务委员会通过是适用条件，动作应去除条号。 |
| 65 | `legislation-law-2015-a45-p0-root-104` | corrected | high | power / 全国人民代表大会常务委员会 / 行使法律解释权 / general。本条配置法律解释权，不是“法律”的other；主体为全国人大常委会，动作应去除条号。 |
| 66 | `legislation-law-2015-a45-p1-root-105` | corrected | high | power / 全国人民代表大会常务委员会 / 解释法律 / general；继承=1条。本条是解释权的适用引领句，包含完整“解释法律”动作，不应拒绝；主体为全国人大常委会，并继承root-104的解释权配置。 |
| 67 | `legislation-law-2015-a45-p2-一-106` | corrected | high | power / 全国人民代表大会常务委员会 / 解释法律 / general；继承=1条。本项是第45条解释权的第一种触发情形，不是孤立other；应去除项号，继承root-105并将明确含义需求放入条件。 |
| 68 | `legislation-law-2015-a45-p3-二-107` | corrected | high | power / 全国人民代表大会常务委员会 / 解释法律 / general；继承=1条。本项是解释权的第二种触发情形，不是procedure；应继承root-105，保留新情况与明确适用依据两项要件。 |
| 69 | `legislation-law-2015-a46-p0-root-108` | corrected | high | permission / 国务院、中央军事委员会、最高人民法院、最高人民检察院、全国人民代表大会各专门委员会、省、自治区、直辖市的人民代表大会常务委员会 / 向全国人民代表大会常务委员会提出法律解释要求 / general。原主体仅标“国务院”，遗漏全部并列要求主体；主体清单不应同时复制为条件。 |
| 70 | `legislation-law-2015-a47-p0-root-109` | corrected | high | procedure / 常务委员会工作机构 / 研究拟订法律解释草案 / general；建议拆分。原动作整句复述并含条号；本句主体是常委会工作机构，委员长会议决定列入议程是后续程序，应分字段保留。 |
| 71 | `legislation-law-2015-a48-p0-root-110` | corrected | high | procedure / 法律委员会 / 根据常务委员会组成人员的审议意见进行审议、修改，提出法律解释草案表决稿 / general。本条是法律委员会的审议修改程序，不是other；动作应去除条号，条件保留已经常委会会议审议。 |
| 72 | `legislation-law-2015-a49-p0-root-111` | corrected | high | procedure / 常务委员会 / 表决法律解释草案表决稿并发布公告予以公布 / general；建议拆分。本条是解释草案的表决和公布程序，不是other；动作与过半数通过效果应分离。 |
| 73 | `legislation-law-2015-a50-p0-root-112` | corrected | high | effect / 全国人民代表大会常务委员会 / 其法律解释同法律具有同等效力 / general。本条确认法律解释与法律同等效力，属于法律效果；动作不应整句复述，条件限定为常委会作出解释。 |
| 74 | `legislation-law-2015-a51-p0-root-113` | corrected | high | duty / 全国人民代表大会及其常务委员会 / 加强对立法工作的组织协调，发挥在立法工作中的主导作用 / general。这是两个立法机关的组织协调职责，不是other；原主体遗漏常务委员会，动作应去除条号。 |
| 75 | `legislation-law-2015-a52-p0-root-114` | corrected | high | duty / 全国人民代表大会常务委员会 / 通过立法规划、年度立法计划等形式，加强对立法工作的统筹安排 / general。通过规划和计划加强统筹是常委会职责，不是other；动作应去除条号，方式保留在动作中。 |
| 76 | `legislation-law-2015-a52-p0-root-115` | corrected | high | duty / 全国人民代表大会常务委员会 / 认真研究代表议案和建议，广泛征集意见，科学论证评估，根据经济社会发展和民主法治建设的需要确定立法项目，提高立法的及时性、针对性和系统性 / general；继承=1条。原条件错承上一句统筹安排；本句条件应是编制立法规划和年度立法计划，主体为常委会，动作基本完整。 |
| 77 | `legislation-law-2015-a52-p0-root-116` | corrected | high | duty / 委员长会议 / 通过立法规划和年度立法计划并向社会公布 / general；继承=1条。通过并公布规划计划的主体是委员长会议，不是全国人大常委会；应继承root-115的编制语境。 |
| 78 | `legislation-law-2015-a52-p1-root-117` | corrected | high | duty / 全国人民代表大会常务委员会工作机构 / 编制立法规划和拟订年度立法计划，并按照全国人民代表大会常务委员会的要求督促立法规划和年度立法计划的落实 / general；继承=1条；建议拆分。原主体遗漏“工作机构”；本款包含编制拟订和督促落实两项职责，应分别保留并按常委会要求督促。 |
| 79 | `legislation-law-2015-a53-p0-root-118` | corrected | high | duty / 全国人民代表大会有关的专门委员会、常务委员会工作机构 / 提前参与有关方面的法律草案起草工作 / general。义务主体是两个并列机构，不是仅“全国人民代表大会”；动作和应当模态正确。 |
| 80 | `legislation-law-2015-a53-p0-root-119` | corrected | high | permission / 有关的专门委员会或者常务委员会工作机构 / 组织起草综合性、全局性、基础性的重要法律草案 / general。许可主体是有关专门委员会或常委会工作机构，不是“法律”；条件保留重要法律草案的三项限定。 |
| 81 | `legislation-law-2015-a53-p1-root-120` | corrected | medium | permission / 有关的专门委员会或者常务委员会工作机构 / 吸收相关领域的专家参与起草工作，或者委托有关专家、教学科研单位、社会组织起草 / general；继承=1条；建议拆分。起草主体依上下文承前款有关专门委员会或常委会工作机构，法条本款未重述；两种参与/委托方式为择一关系。 |
| 82 | `legislation-law-2015-a54-p0-root-121` | corrected | high | duty / 提案人 / 同时提出法律草案文本及其说明，并提供必要的参阅资料 / general。义务主体是提案人，不是“法律”；条件应明确提出法律案的场合，动作完整。 |
| 83 | `legislation-law-2015-a54-p0-root-122` | corrected | high | duty / 提案人 / 提交修改前后的对照文本 / general；继承=1条。原条件“修改法律的，还”含连接残片；义务主体为提案人，条件只保留修改法律，并继承root-121。 |
| 84 | `legislation-law-2015-a54-p0-root-123` | corrected | high | duty / 提案人 / 在法律草案的说明中包括制定或者修改法律的必要性、可行性和主要内容，以及起草过程中对重大分歧意见的协调处理情况 / general；继承=1条。说明内容义务主体是提案人，不是“法律”；动作应补“在法律草案的说明中”，并继承提出法律案语境。 |
| 85 | `legislation-law-2015-a55-p0-root-124` | corrected | high | right / 提案人 / 撤回法律案 / general。撤回权主体是提案人，不是“法律”；动作应补对象，条件保留提出机关和列入议程前两个时点/范围限定。 |
| 86 | `legislation-law-2015-a56-p0-root-125` | rejected | high | 拒绝；“如果提案人认为必须制定该法律”只是第56条重新提出权限的触发条件，没有独立规范动作或后果；应拒绝独立实例并并入root-126的conditions。 |
| 87 | `legislation-law-2015-a56-p0-root-126` | corrected | high | permission / 提案人 / 按照法律规定的程序重新提出法律案 / decision。原实例错误设为duty且动作仅为“制定该法律”；本条是提案人的重新提出权限，应吸收root-125的触发条件并保留议程决定程序。 |
| 88 | `legislation-law-2015-a56-p0-root-127` | corrected | medium | duty / 提案人 / 提请全国人民代表大会审议决定 / decision；继承=1条。本句承重新提出程序，主体按上下文为提案人；条件是未获全国人大通过，动作应为提请全国人大审议决定。 |
| 89 | `legislation-law-2015-a57-p0-root-128` | corrected | medium | duty / 未标明 / 明确规定施行日期 / general。这是立法文本应载明施行日期的形式义务，法条未明示具体义务主体；“法律”不是行为主体，保守记为未标明。 |
| 90 | `legislation-law-2015-a58-p0-root-129` | corrected | medium | duty / 国家主席 / 在签署公布法律的主席令中载明该法律的制定机关、通过和施行日期 / general。本条为主席令内容要求，不是other；按主席令签署主体国家主席建模，动作应去除条号并保留三项载明内容。 |
| 91 | `legislation-law-2015-a58-p1-root-130` | corrected | medium | duty / 未标明 / 及时在全国人民代表大会常务委员会公报、中国人大网以及在全国范围内发行的报纸上刊载 / general。刊载义务主体法条未明示，保守记为未标明；条件是法律已签署公布，时间范围应保留“及时”。 |
| 92 | `legislation-law-2015-a58-p2-root-131` | corrected | high | effect / 在常务委员会公报上刊登的法律文本 / 为标准文本 / general。本条确认公报所登法律文本的标准效力，不是other；受效果约束的主体是公报所登法律文本，常务委员会公报是载体而非行为主体。 |
| 93 | `legislation-law-2015-a59-p0-root-132` | corrected | high | procedure / 法律修改和废止机关 / 适用本章的有关规定 / general。本条是修改和废止程序的准用规则，不是“法律”的procedure；主体应为实施修改或废止的机关，动作应去除条号。 |
| 94 | `legislation-law-2015-a59-p1-root-133` | corrected | medium | duty / 未标明 / 公布新的法律文本 / general。公布新文本的义务主体法条未明示，保守记为未标明；条件只保留法律被修改，动作完整。 |
| 95 | `legislation-law-2015-a59-p2-root-134` | corrected | high | duty / 国家主席 / 签署主席令予以公布 / general。公布义务主体是国家主席，不是“法律”；“除由其他法律规定废止该法律的以外”是真正例外，应从动作剥离并置priority=exception。 |
| 96 | `legislation-law-2015-a60-p0-root-135` | corrected | high | duty / 提案人 / 予以说明并提出处理意见 / general。义务主体是提案人，不是“法律”；动作不应以“必要时”残片结尾，必要时条件属于下一分句root-136。 |
| 97 | `legislation-law-2015-a60-p0-root-136` | corrected | high | duty / 提案人 / 同时提出修改或者废止其他法律相关规定的议案 / general；继承=1条。本项是必要时提出修废议案义务，主体为提案人；应继承root-135的不一致语境并单独保留“必要时”。 |
| 98 | `legislation-law-2015-a60-p1-root-137` | corrected | high | duty / 法律委员会和有关的专门委员会 / 提出处理意见 / general。义务主体是法律委员会和有关专门委员会，不是“法律”；两项条件应完整保留。 |
| 99 | `legislation-law-2015-a61-p0-root-138` | corrected | medium | permission / 法律制定机关 / 分编、章、节、条、款、项、目 / general。本条许可立法编排结构，主体应为法律制定机关而非“法律”；条件保留内容需要，动作完整。 |
| 100 | `legislation-law-2015-a61-p1-root-139` | corrected | medium | duty / 法律制定机关 / 编、章、节、条的序号用中文数字依次表述，款不编序号，项的序号用中文数字加括号依次表述，目的序号用阿拉伯数字依次表述 / general。本条是法律结构编号的强制形式规则，不是other；主体按立法制定机关建模，条件只保留结构编排场合。 |

## 八、保护性校验

- 输出 JSONL 共100行，norm_id 与输入100/100一致、顺序一致且无重复。
- 96条 corrected 均含完整 corrected_template 与 corrected_applicability；confirmed_correct/rejected 的修正对象为 null。
- corrected_quote 全部为 null；corrected_table 全部为 null。
- 所有非空 corrected_inherited_from 引用均为仓库已存在 norm_id，无自引用。
- 仅写入本报告与 `norm-c264.jsonl`；未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。
