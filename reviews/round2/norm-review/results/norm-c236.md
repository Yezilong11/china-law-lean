# norm-c236 规范实例复核报告

## 一、范围与方法

- 复核输入：[norm-c236.jsonl](<reviews/round2/norm-review/slices-compact/norm-c236.jsonl>)，共 **100** 条，顺序与 norm_id 均唯一。
- 对应三部 normalized 条文：《学校体育工作条例》34条、《外国籍非军用船舶通过琼州海峡管理规则》26条、《结汇、售汇及付汇管理规定》40条。
- 已逐条对照 `data/semantic/inventory_v2.json` 的 template/span/applicability/inherited_from，并读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。本片没有表格/附件区域，100 条均为 `region=main`、`table={}`。
- 100/100 原引文均为对应 normalized 条文的连续原文，且与 inventory span 的 quote 一致，因此本片 **无 corrected_quote**。
- 官方链接取自 normalized 文档的国家法律法规数据库 `source.detail_url`；未访问或猜造其他 URL。

## 二、统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 2 | 2% |
| corrected | 97 | 97% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 87 |
| medium | 13 |
| low | 0 |

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review | 合计 |
|---|---:|---:|---:|---:|---:|
| 学校体育工作条例 | 1 | 33 | 0 | 0 | 34 |
| 外国籍非军用船舶通过琼州海峡管理规则 | 0 | 26 | 0 | 0 | 26 |
| 结汇、售汇及付汇管理规定 | 1 | 38 | 1 | 0 | 40 |

## 三、关键结论

1. **确认正确 2 条**：第10行《学校体育工作条例》第22条第2款、第62行《结汇、售汇及付汇管理规定》第2条。二者模态、主体角色、动作、阶段及适用条件均能成立。
2. **修正 97 条**：主要问题不是引文，而是主体遗漏/错标、列表项未继承主干、`other` 掩盖义务或权限、动作残留条号/序号、条件重复整句、例外与时间范围遗漏，以及串联继承。
3. **拒绝 1 条**：第93行与第94行同文同 span；第93行把主语当作动作并误标 permission，应合并至第94行，不能作为独立规范保留。
4. **无 needs_legal_review**：100 条均可依所给条文确定法律含义；medium 表示省略主体、复合规范粒度或阶段表示需要建模口径确认，不是实体法疑义。
5. **两个自引用已清除**：第16行 root-56、第44行 root-10 原 inherited_from 指向自身；修正后分别为空列表。

## 四、需工程修复清单

1. **列表主干继承**：学校条例第27条四项应直接继承 root-64；琼州规则第4条两项直接继承 root-6，第12条两项直接继承 root-23；结汇规定第6条十三项直接继承 root-6，第7条四项直接继承 root-21。不得串联前一项。
2. **重复/残片合并**：删除或合并结汇规定第12条 root-33 至 root-34；root-33 的 action_key 是主语片段，且与 root-34 同 span。
3. **复合义务拆分**：第13行（健全管理机构/指导检查）、第55行（紧急使用雷达权限/事后报告义务）、第68行（两种结算方式结汇）、第91行（额度内保留权限/超出部分卖出义务）、第92行（结汇人证明义务/银行登记备案义务）建议在工程层拆为独立实例；本报告已在单行中给出不丢语义的完整修正。
4. **主体继承而非对象作主体**：第25—28、67—80、82—86、89—90等列表项的主体应来自主干，不能取收入类型、单位名称或“国家规定”中的国家机关。
5. **例外与期间**：第48、54—55、63、66—86、91条的但书/排除项应进入 exceptions；第26、41—42、46、54—55、63、86条的时序应进入 time_scope。
6. **动作残片治理**：去除条号、序号、“赔偿·”“下列”“还”等残片；动作键保留完整谓语和必要对象，法律后果放 consequence。
7. **阶段校正**：第29、33—34、57—60、92、94—100等条分别属于适用范围、法律效果、违法处理、service 程序，不能一律 general/execution。

## 五、需仲裁清单（已给暂定修正，无 needs_legal_review）

| 行 | norm_id | 争点 | 暂定处理 | confidence |
|---:|---|---|---|---|
| 3 | `external-audit-ff8080816f3e98bd016f420639130314-a20-p0-root-43` | 第20条第1款第2句省略主语，按同款首句继承配齐器材的管理主体；原 actor=部门且 conditions 错承首句主体。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 4 | `external-audit-ff8080816f3e98bd016f420639130314-a20-p0-root-44` | 第20条第1款第3句：'新建、改建学校'是触发情形而非义务主体；主体按同款语境继承首句，原 conditions 只写前句主体。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 5 | `external-audit-ff8080816f3e98bd016f420639130314-a20-p1-root-45` | 第20条第2款首句是规范性指令，'逐步建立'不宜降为 other；地点是条件，原文未明示执行主体，保留未标明而不臆造地方政府。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 6 | `external-audit-ff8080816f3e98bd016f420639130314-a20-p1-root-46` | 第20条第2款末句：体育场(馆)和体育设施是适用对象，实际义务主体（管理者/经营者）条文未明示；'一定时间'须进入 time_scope。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 14 | `external-audit-ff8080816f3e98bd016f420639130314-a23-p1-root-54` | 第23条第2款首句：条文未明示考核主体，不能泛称部门；'考核学校工作'是适用语境，stage=investigation 可保留。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 15 | `external-audit-ff8080816f3e98bd016f420639130314-a23-p1-root-55` | 第23条第2款末句：督导主体条文未明示，保留未标明；对象范围与 investigation 阶段正确。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 37 | `external-audit-ff8080816f3e98bd016f420698f00316-a2-p0-root-3` | 第2条第1款是机构设立的法律效果；设立主体条文未明示，保留未标明，目的短语不应混入动作键。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 57 | `external-audit-ff8080816f3e98bd016f420698f00316-a12-p0-root-23` | 第12条主干是违法处理程序，不是 other；处理机关由第2条监督执行主体及第5条管理处权限语境确定，故继承root-4并标 investigation。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 61 | `external-audit-ff8080816f3e98bd016f420808e70339-a1-p0-root-1` | 《结汇、售汇及付汇管理规定》第1条是立法目的条款，不是 other；条文本身未明示制定机关，normalized authority 元数据不足以确定本条 actor，故保留未标明，目的全文留在 action_text。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 68 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p1-一-8` | 第6条第（一）项后段含两种结算方式及对应结汇单据，动作粘连且条件只覆盖第一种；本行合并为择一权限，建议后续按结算方式拆分。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 87 | `external-audit-ff8080816f3e98bd016f420808e70339-a8-p0-root-27` | 第8条是附批准条件的保留权限，不是 other；主体按第7条同一境内机构语境暂定，批准是条件而非例外。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 88 | `external-audit-ff8080816f3e98bd016f420808e70339-a9-p0-root-28` | 第9条主干：权限主体条文未点名，按权利性质记为外汇持有人；'下列'应改为可验证的范围条件，具体主体由两项列明。 | 见 JSONL 完整 corrected_template/applicability | medium |
| 92 | `external-audit-ff8080816f3e98bd016f420808e70339-a11-p0-root-32` | 第11条包含结汇人提供证明与银行登记备案两项义务，主体和动作被合并；本行暂以复合 duty 承载，建议拆分为两条，阶段为 service。 | 见 JSONL 完整 corrected_template/applicability | medium |

## 六、100条逐条裁决

| 行 | norm_id | 条 | verdict | 修正后模态/主体/动作 | confidence | 证据与要点 |
|---:|---|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3e98bd016f420639130314-a19-p2-root-41` | 19 | corrected | duty / 学校 / 依照《女职工劳动保护规定》给予相应的照顾 | high | 《学校体育工作条例》第19条第3款：义务主体是学校，妊娠、产后的女体育教师是照顾对象；原 actor=组织、conditions 混入主体与对象，均应分离。 |
| 2 | `external-audit-ff8080816f3e98bd016f420639130314-a20-p0-root-42` | 20 | corrected | duty / 学校的上级主管部门和学校 / 按照国家或者地方制订的各类学校体育场地、器材、设备标准有计划地逐步配齐 | high | 第20条第1款首句：主体为学校的上级主管部门和学校，不是泛称部门；主体不应重复写入 conditions，'逐步'是实施方式/进度。 |
| 3 | `external-audit-ff8080816f3e98bd016f420639130314-a20-p0-root-43` | 20 | corrected | duty / 学校的上级主管部门和学校 / 纳入教学仪器供应计划 | medium | 第20条第1款第2句省略主语，按同款首句继承配齐器材的管理主体；原 actor=部门且 conditions 错承首句主体。 |
| 4 | `external-audit-ff8080816f3e98bd016f420639130314-a20-p0-root-44` | 20 | corrected | duty / 学校的上级主管部门和学校 / 按照有关场地、器材的规定进行规划、设计和建设 | medium | 第20条第1款第3句：'新建、改建学校'是触发情形而非义务主体；主体按同款语境继承首句，原 conditions 只写前句主体。 |
| 5 | `external-audit-ff8080816f3e98bd016f420639130314-a20-p1-root-45` | 20 | corrected | duty / 未标明 / 建立中小学体育活动中心并纳入城市建设规划 | medium | 第20条第2款首句是规范性指令，'逐步建立'不宜降为 other；地点是条件，原文未明示执行主体，保留未标明而不臆造地方政府。 |
| 6 | `external-audit-ff8080816f3e98bd016f420639130314-a20-p1-root-46` | 20 | corrected | duty / 未标明 / 安排一定时间免费向学生开放 | medium | 第20条第2款末句：体育场(馆)和体育设施是适用对象，实际义务主体（管理者/经营者）条文未明示；'一定时间'须进入 time_scope。 |
| 7 | `external-audit-ff8080816f3e98bd016f420639130314-a21-p0-root-47` | 21 | corrected | duty / 学校 / 制定体育场地、器材、设备的管理维修制度并由专人负责管理 | high | 第21条第1款：主语'学校'明确，原 actor=未标明错误；动作完整，阶段 general 正确。 |
| 8 | `external-audit-ff8080816f3e98bd016f420639130314-a21-p1-root-48` | 21 | corrected | prohibition / 任何单位或者个人 / 侵占、破坏学校体育场地或者破坏体育器材、设备 | high | 第21条第2款：禁止主体包括任何单位或者个人，原仅标个人遗漏单位。 |
| 9 | `external-audit-ff8080816f3e98bd016f420639130314-a22-p0-root-49` | 22 | corrected | duty / 各级教育行政部门和学校 / 根据学校体育工作的实际需要把学校体育经费纳入核定的年度教育经费预算内予以妥善安排 | high | 第22条第1款：主体应完整保留各级教育行政部门和学校；'实际需要'是拨款安排条件，'年度'是预算周期。 |
| 10 | `external-audit-ff8080816f3e98bd016f420639130314-a22-p1-root-50` | 22 | confirmed_correct | 维持原实例 | high | 第22条第2款：主体、义务动作、'安排年度学校教育经费时'条件及 general 阶段均正确；年度已由条件完整承载，time_scope 留空不损语义。 |
| 11 | `external-audit-ff8080816f3e98bd016f420639130314-a22-p2-root-51` | 22 | corrected | duty / 国家和地方各级体育行政部门 / 尽可能对学校体育工作给予支持 | high | 第22条第3款：主体包括国家和地方各级体育行政部门，不能仅标国家；'在经费上'是支持范围条件。 |
| 12 | `external-audit-ff8080816f3e98bd016f420639130314-a22-p3-root-52` | 22 | corrected | other / 国家 / 鼓励各种社会力量以及个人自愿捐资支援学校体育工作 | high | 第22条第4款：动作键应去掉主语'国家'，仅保留鼓励行为；原 conditions 错承第3款'在经费上'。鼓励性规范保留 other。 |
| 13 | `external-audit-ff8080816f3e98bd016f420639130314-a23-p0-root-53` | 23 | corrected | duty / 各级教育行政部门 / 健全学校体育管理机构并加强对学校体育工作的指导和检查 | high | 第23条第1款含机构建设与指导检查两个并联动作；原 stage=investigation 不能覆盖机构建设，暂以 general 承载完整复合义务，并建议后续拆分。 |
| 14 | `external-audit-ff8080816f3e98bd016f420639130314-a23-p1-root-54` | 23 | corrected | duty / 未标明 / 把学校体育工作作为考核学校工作的一项基本内容 | medium | 第23条第2款首句：条文未明示考核主体，不能泛称部门；'考核学校工作'是适用语境，stage=investigation 可保留。 |
| 15 | `external-audit-ff8080816f3e98bd016f420639130314-a23-p1-root-55` | 23 | corrected | duty / 未标明 / 列入督导计划 | medium | 第23条第2款末句：督导主体条文未明示，保留未标明；对象范围与 investigation 阶段正确。 |
| 16 | `external-audit-ff8080816f3e98bd016f420639130314-a24-p0-root-56` | 24 | corrected | duty / 学校 / 由一位副校(院)长主管体育工作 | high | 第24条首项义务：主体是学校；动作只应承载'由一位副校(院)长主管体育工作'，原动作混入后项时间状语，且 inherited_from 自引用。 |
| 17 | `external-audit-ff8080816f3e98bd016f420639130314-a24-p0-root-57` | 24 | corrected | duty / 学校 / 把体育工作列为重要内容 | high | 第24条后项义务与root-56拆分正确；主体、第二动作及三项时间语境应完整，原 actor=未标明且条件缺失。 |
| 18 | `external-audit-ff8080816f3e98bd016f420639130314-a25-p0-root-58` | 25 | corrected | permission / 普通高等学校、中等专业学校和规模较大的普通中学 / 建立相应的体育管理部门并配备专职干部和管理人员 | high | 第25条第1款：permission 与动作正确；学校范围已由 actor_role 承载，conditions 不应重复主体。 |
| 19 | `external-audit-ff8080816f3e98bd016f420639130314-a25-p1-root-59` | 25 | corrected | duty / 班主任、辅导员 / 把学校体育工作作为一项工作内容并教育和督促学生积极参加体育活动 | high | 第25条第2款首句：主体是班主任、辅导员；原 conditions 错承第1款学校范围，且 inherited_from 指向不同段落没有语义依据。 |
| 20 | `external-audit-ff8080816f3e98bd016f420639130314-a25-p1-root-60` | 25 | corrected | duty / 学校的卫生部门 / 与体育管理部门互相配合搞好体育卫生工作 | high | 第25条第2款第2句：主体应为学校的卫生部门，不能仅标部门；主体不应重复作为条件。 |
| 21 | `external-audit-ff8080816f3e98bd016f420639130314-a25-p1-root-61` | 25 | corrected | duty / 总务部门 / 搞好学校体育工作的后勤保障 | high | 第25条第2款末句：主体是总务部门；原 conditions 错用前句学校卫生部门。 |
| 22 | `external-audit-ff8080816f3e98bd016f420639130314-a25-p2-root-62` | 25 | corrected | duty / 学校 / 充分发挥共青团、少先队、学生会以及大、中学生体育协会等组织在学校体育工作中的作用 | high | 第25条第3款：主体是学校，不是部门；原 conditions 错承第2款卫生部门。 |
| 23 | `external-audit-ff8080816f3e98bd016f420639130314-a26-p0-root-63` | 26 | corrected | duty / 各级教育、体育行政部门或者学校 / 对在学校体育工作中成绩显著的单位和个人给予表彰、奖励 | high | 第26条：表彰主体包括教育、体育行政部门或者学校；'成绩显著'是触发条件，单位和个人是奖励对象，不能混成主体条件。 |
| 24 | `external-audit-ff8080816f3e98bd016f420639130314-a27-p0-root-64` | 27 | corrected | liability / 单位或者个人 / 被责令限期改正且直接责任人员被给予批评教育或者行政处分 | high | 第27条主干：责任主体是违法单位或者个人，当地教育行政部门是处理机关；action_key 不应复述条号，consequence 应仅载法定处理后果。 |
| 25 | `external-audit-ff8080816f3e98bd016f420639130314-a27-p1-一-65` | 27 | corrected | liability / 单位或者个人 / 被责令限期改正且直接责任人员被给予批评教育或者行政处分 | high | 第27条第（一）项是第27条责任主干的触发情形，不是 other；主体与后果继承root-64，条件去掉序号。 |
| 26 | `external-audit-ff8080816f3e98bd016f420639130314-a27-p2-二-66` | 27 | corrected | liability / 单位或者个人 / 被责令限期改正且直接责任人员被给予批评教育或者行政处分 | high | 第27条第（二）项：应继承责任主干；'每天1小时'是频率与时长，不能仅保留'1小时'。 |
| 27 | `external-audit-ff8080816f3e98bd016f420639130314-a27-p3-三-67` | 27 | corrected | liability / 单位或者个人 / 被责令限期改正且直接责任人员被给予批评教育或者行政处分 | high | 第27条第（三）项：违法行为是责任触发条件，主体与后果继承root-64；原 other、个人主体均错误。 |
| 28 | `external-audit-ff8080816f3e98bd016f420639130314-a27-p4-四-68` | 27 | corrected | liability / 单位或者个人 / 被责令限期改正且直接责任人员被给予批评教育或者行政处分 | high | 第27条第（四）项：'国家规定'是行为依据不是责任主体；本项仍受'单位或者个人'责任主干约束。 |
| 29 | `external-audit-ff8080816f3e98bd016f420639130314-a28-p0-root-69` | 28 | corrected | liability / 单位或者个人 / 被责令限期清退和修复场地、赔偿或者修复器材、设备 | high | 第28条：责任主体是侵占、破坏的单位或者个人；action_key 是'赔偿·...'残片，conditions 重复全句，'限期'应保留。 |
| 30 | `external-audit-ff8080816f3e98bd016f420639130314-a29-p0-root-70` | 29 | corrected | applicability / 高等体育院校和普通高等学校的体育专业 / 不适用本条例 | high | 第29条第1款是明确的法律适用范围排除，不是程序；主体为被排除的院校/专业，priority=exception。 |
| 31 | `external-audit-ff8080816f3e98bd016f420639130314-a29-p1-root-71` | 29 | corrected | applicability / 技工学校、工读学校、特殊教育学校、成人学校 / 参照本条例执行 | high | 第29条第2款是参照适用规则，不是 execution；与第1款不适用规则是并列范围条款，不应继承root-70。 |
| 32 | `external-audit-ff8080816f3e98bd016f420639130314-a30-p0-root-72` | 30 | corrected | permission / 国家教育委员会、国家体育运动委员会 / 根据本条例制定实施办法 | high | 第30条：'可'表示制定实施办法的权限；主体是两个委员会，不能泛称国家，action_key 不应含条号。 |
| 33 | `external-audit-ff8080816f3e98bd016f420639130314-a31-p0-root-73` | 31 | corrected | effect / 未标明 / 本条例自发布之日起施行 | high | 第31条首句是施行时间法律效果，不是 other；time_scope 应明确'自发布之日起'。 |
| 34 | `external-audit-ff8080816f3e98bd016f420639130314-a31-p0-root-74` | 31 | corrected | effect / 未标明 / 废止《高等学校体育工作暂行规定(试行草案)》和《中、小学体育工作暂行规定(试行草案)》 | high | 第31条后句：1979年10月5日是被废止文件发布日期，不是本规范 time_scope；废止时点继承首句'自发布之日起'。 |
| 35 | `external-audit-ff8080816f3e98bd016f420698f00316-a1-p0-root-1` | 1 | corrected | prohibition / 一切外国籍军用船舶 / 通过琼州海峡 | high | 《外国籍非军用船舶通过琼州海峡管理规则》第1条前段：禁止主体是外国籍军用船舶，不是政府；'琼州海峡是内海'是法律状态说明。 |
| 36 | `external-audit-ff8080816f3e98bd016f420698f00316-a1-p0-root-2` | 1 | corrected | duty / 一切外国籍非军用船舶 / 按照本规则的规定申请批准 | high | 第1条后段：义务主体是外国籍非军用船舶；条件是如需通过，原 actor=政府错误。 |
| 37 | `external-audit-ff8080816f3e98bd016f420698f00316-a2-p0-root-3` | 2 | corrected | effect / 未标明 / 设立中华人民共和国琼州海峡管理处 | medium | 第2条第1款是机构设立的法律效果；设立主体条文未明示，保留未标明，目的短语不应混入动作键。 |
| 38 | `external-audit-ff8080816f3e98bd016f420698f00316-a2-p1-root-4` | 2 | corrected | duty / 琼州海峡管理处 / 监督执行本规则 | high | 第2条第2款：监督执行主体是琼州海峡管理处，原未标明错误；机构身份继承root-3，阶段 execution 正确。 |
| 39 | `external-audit-ff8080816f3e98bd016f420698f00316-a3-p0-root-5` | 3 | corrected | definition / 琼州海峡管理处 / 管理区暂定为东线以西、西线以东的水域 | high | 第3条是管理区范围定义，不是 other；完整坐标保留在 action_text，定义全文不应重复写入 conditions，table 仍为空对象。 |
| 40 | `external-audit-ff8080816f3e98bd016f420698f00316-a4-p0-root-6` | 4 | corrected | duty / 外国籍非军用船舶 / 办理过峡手续 | high | 第4条主干：义务主体是外国籍非军用船舶，原未标明错误；'以下手续'由两项具体化。 |
| 41 | `external-audit-ff8080816f3e98bd016f420698f00316-a4-p1-一-7` | 4 | corrected | duty / 外国籍非军用船舶 / 详细电报琼州海峡管理处请求过峡 | high | 第4条第（一）项：是强制过峡手续，不是 other；主体继承主干，两个择一时点进入 time_scope，报告内容留在 action_text。 |
| 42 | `external-audit-ff8080816f3e98bd016f420698f00316-a4-p2-二-8` | 4 | corrected | duty / 外国籍非军用船舶 / 向琼州海峡管理处确报进入管理区的时间 | high | 第4条第（二）项：义务主体继承主干，不是第（一）项；stage 不应为 service，时间条件与 time_scope 应完整。 |
| 43 | `external-audit-ff8080816f3e98bd016f420698f00316-a4-p3-root-9` | 4 | corrected | duty / 中国外轮代理公司海口分公司 / 代转请求过峡和批准过峡等的来往电报 | high | 第4条末句：代转义务主体是中国外轮代理公司海口分公司；'以上来往电报'是动作对象，不应整句重复为条件。 |
| 44 | `external-audit-ff8080816f3e98bd016f420698f00316-a5-p0-root-10` | 5 | corrected | permission / 琼州海峡管理处 / 临时通知禁止通过 | high | 第5条：权限主体是琼州海峡管理处，原未标明且自引用；'临时'须保留，两个适用条件应拆分。 |
| 45 | `external-audit-ff8080816f3e98bd016f420698f00316-a5-p0-root-11` | 5 | corrected | prohibition / 已经批准通过海峡的外国籍非军用船舶 / 通过琼州海峡 | high | 第5条拆出的禁止规范：义务主体是已获准船舶，动作必须带'琼州海峡'；禁止触发条件是管理处临时通知。 |
| 46 | `external-audit-ff8080816f3e98bd016f420698f00316-a6-p0-root-12` | 6 | corrected | duty / 外国籍非军用船舶 / 在日出后进入管理区并在日落前全部通过管理区 | high | 第6条首句：'应'构成义务，不是 other；主体明确，昼夜边界须进入 time_scope。 |
| 47 | `external-audit-ff8080816f3e98bd016f420698f00316-a6-p0-root-13` | 6 | corrected | duty / 琼州海峡管理处 / 根据申请过峡外国籍非军用船舶的航速核准其进出海峡的具体时间 | high | 第6条次句：核准主体是琼州海峡管理处，不是未标明；航速是核准依据，申请过峡是条件。 |
| 48 | `external-audit-ff8080816f3e98bd016f420698f00316-a7-p0-root-14` | 7 | corrected | duty / 外国籍非军用船舶 / 进出琼州海峡一律走中水道 | high | 第7条：'一律走中水道'是义务；但书是明确例外，原 exceptions 空、modality=other 均错误。 |
| 49 | `external-audit-ff8080816f3e98bd016f420698f00316-a8-p0-root-15` | 8 | corrected | duty / 外国籍非军用船舶 / 在下列规定的航区范围内航行 | high | 第8条：主体是外国籍非军用船舶；'下列'不是可执行条件，应改为通过管理区时，航区坐标保留在 action_text。 |
| 50 | `external-audit-ff8080816f3e98bd016f420698f00316-a9-p0-root-16` | 9 | corrected | duty / 外国籍非军用船舶 / 严格按照所报时间及规定的航区通行 | high | 第9条首句：义务主体明确，原未标明且 conditions 空，需补通过琼州海峡语境。 |
| 51 | `external-audit-ff8080816f3e98bd016f420698f00316-a9-p0-root-17` | 9 | corrected | duty / 外国籍非军用船舶 / 立即回答并无条件地执行信号要求 | high | 第9条次句：'应'是义务，不是 other；主体继承首句，两个累积条件应分别保留。 |
| 52 | `external-audit-ff8080816f3e98bd016f420698f00316-a9-p0-root-18` | 9 | corrected | liability / 船方 / 自行承担不遵守上述规定所发生的后果 | high | 第9条末句是后果自负责任；'上述规定'同时指第9条前两句，原仅继承root-17遗漏root-16，actor 应为船方。 |
| 53 | `external-audit-ff8080816f3e98bd016f420698f00316-a10-p0-root-19` | 10 | corrected | prohibition / 外国籍非军用船舶 / 使用雷达 | high | 第10条首句：禁止主体是外国籍非军用船舶，原未标明错误；其余字段正确。 |
| 54 | `external-audit-ff8080816f3e98bd016f420698f00316-a10-p0-root-20` | 10 | corrected | duty / 外国籍非军用船舶 / 向琼州海峡管理处提出报告说明理由以及当时的船位和航速等经批准后使用雷达 | high | 第10条次句是雷达禁止的附条件例外：主体继承首句，报告与批准是条件，priority=exception；不能标 other。 |
| 55 | `external-audit-ff8080816f3e98bd016f420698f00316-a10-p0-root-21` | 10 | corrected | permission / 外国籍非军用船舶 / 一面申报一面使用雷达并在事后将使用起迄时间和经过情况详细报告琼州海峡管理处备案 | high | 第10条末句：紧急安全例外允许同步申报使用，但附事后报告义务；本行保留复合规则，建议后续拆为权限与报告义务两条。 |
| 56 | `external-audit-ff8080816f3e98bd016f420698f00316-a11-p0-root-22` | 11 | corrected | prohibition / 外国籍非军用船舶 / 进行照像、测量以及其他违反中华人民共和国法令的行为 | high | 第11条：禁止主体是外国籍非军用船舶，原未标明错误；动作与条件完整。 |
| 57 | `external-audit-ff8080816f3e98bd016f420698f00316-a12-p0-root-23` | 12 | corrected | procedure / 琼州海峡管理处 / 按照下列规定处理违反本规则的外国籍非军用船舶 | medium | 第12条主干是违法处理程序，不是 other；处理机关由第2条监督执行主体及第5条管理处权限语境确定，故继承root-4并标 investigation。 |
| 58 | `external-audit-ff8080816f3e98bd016f420698f00316-a12-p1-一-24` | 12 | corrected | permission / 琼州海峡管理处 / 命令其停止进入管理区由原路返航绕海南岛航行或者俟其办妥过峡手续并经批准后再行过峡 | high | 第12条第（一）项：处理权限主体是管理处；未进入管理区与违法是条件，阶段应为 investigation 而非 general。 |
| 59 | `external-audit-ff8080816f3e98bd016f420698f00316-a12-p2-二-25` | 12 | corrected | permission / 琼州海峡管理处 / 命令其停航并监送至海口港进行检查根据检查情况给予处分 | high | 第12条第（二）项首句：应直接继承处理主干root-23，不能串联第（一）项；主体为管理处，阶段 investigation 正确。 |
| 60 | `external-audit-ff8080816f3e98bd016f420698f00316-a12-p2-二-26` | 12 | corrected | permission / 琼州海峡管理处 / 准其通过管理区或者令其退出管理区直到押送其退出海峡 | high | 第12条第（二）项后句：主体继承同项首句，'在处理后'与'视情况'是两项条件；不直接继承第（一）项。 |
| 61 | `external-audit-ff8080816f3e98bd016f420808e70339-a1-p0-root-1` | 1 | corrected | purpose / 未标明 / 制定本规定 | medium | 《结汇、售汇及付汇管理规定》第1条是立法目的条款，不是 other；条文本身未明示制定机关，normalized authority 元数据不足以确定本条 actor，故保留未标明，目的全文留在 action_text。 |
| 62 | `external-audit-ff8080816f3e98bd016f420808e70339-a2-p0-root-2` | 2 | confirmed_correct | 维持原实例 | high | 第2条：duty、银行角色、完整办理动作、general 阶段及'经营外汇业务的银行'适用条件均正确；quote 与 inventory span 一致。 |
| 63 | `external-audit-ff8080816f3e98bd016f420808e70339-a3-p0-root-3` | 3 | corrected | duty / 境内机构 / 及时调回境内 | high | 第3条：义务主体是境内机构，不是国家；'国家另有规定'是例外，'及时'是履行时限。 |
| 64 | `external-audit-ff8080816f3e98bd016f420808e70339-a4-p0-root-4` | 4 | corrected | duty / 境内机构、居民个人、驻华机构及来华人员 / 按照本规定办理结汇、购汇、开立外汇账户及对外支付 | high | 第4条：义务主体包括四类主体，原仅标人员过窄；动作完整。 |
| 65 | `external-audit-ff8080816f3e98bd016f420808e70339-a5-p0-root-5` | 5 | corrected | duty / 境内机构和居民个人 / 按照《国际收支统计申报办法》及有关规定办理国际收支统计申报 | high | 第5条：申报义务主体是境内机构和居民个人，银行只是收付汇渠道，原 actor=银行错误。 |
| 66 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p0-root-6` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条主干：'下列'是占位残片；第7、8、10条范围和数量是主规则例外，必须进入 exceptions 与 priority。 |
| 67 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p1-一-7` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条第（一）项是应当结汇的收入类型，不是 other；主体、主规则及例外继承root-6。 |
| 68 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p1-一-8` | 6 | corrected | permission / 境内机构 / 凭有效商业单据或者出口收汇核销单结汇 | medium | 第6条第（一）项后段含两种结算方式及对应结汇单据，动作粘连且条件只覆盖第一种；本行合并为择一权限，建议后续按结算方式拆分。 |
| 69 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p2-二-9` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条第（二）项是结汇义务的收入类型；原 other 与序号动作错误，继承root-6。 |
| 70 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p3-三-10` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条第（三）项是结汇义务范围，不是 other；主体与例外继承root-6。 |
| 71 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p4-四-11` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条第（四）项是收入类型列举，不是 definition；括号内的排除范围保留在条件文本，主规则例外继承root-6。 |
| 72 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p5-五-12` | 6 | corrected | duty / 行政、司法机关 / 结汇 | high | 第6条第（五）项：主体同时包括行政机关和司法机关，原仅标司法机关；本项是结汇义务类型。 |
| 73 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p6-六-13` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条第（六）项：主规则主体是境内机构，不是个人；'个人所有可不结汇'是但书例外，必须进入 exceptions。 |
| 74 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p7-七-14` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条第（七）项：主体是境内机构，不是境外投资企业；本项是结汇义务类型。 |
| 75 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p8-八-15` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条第（八）项：主体是境内机构，不能仅标企业；本项是结汇义务类型。 |
| 76 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p9-九-16` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条第（九）项：主体是境内机构，不能仅标企业；本项是结汇义务类型。 |
| 77 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p10-十-17` | 6 | corrected | duty / 境内保险机构 / 结汇 | high | 第6条第（十）项：主体为保险机构，受主干限定为境内机构；原 other 错误。 |
| 78 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p11-十一-18` | 6 | corrected | duty / 境内金融机构 / 结汇 | high | 第6条第（十一）项：主体是境内金融机构，不能泛称机构；本项是结汇义务类型。 |
| 79 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p12-十二-19` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条第（十二）项：主体是境内机构；本项是结汇义务类型，不是 other。 |
| 80 | `external-audit-ff8080816f3e98bd016f420808e70339-a6-p13-十三-20` | 6 | corrected | duty / 境内机构 / 结汇 | high | 第6条第（十三）项：国家外汇管理局是规则制定机关，不是结汇主体；主体继承root-6，动作补足为结汇。 |
| 81 | `external-audit-ff8080816f3e98bd016f420808e70339-a7-p0-root-21` | 7 | corrected | permission / 境内机构（不含外商投资企业） / 向国家外汇管理局及其分支局申请在经营外汇业务的银行开立外汇账户按照规定办理结汇 | high | 第7条主干：主体是境内机构且明确排除外商投资企业，不是企业；'下列'应具体化，排除项进入 exceptions。 |
| 82 | `external-audit-ff8080816f3e98bd016f420808e70339-a7-p1-一-22` | 7 | corrected | permission / 境内机构（不含外商投资企业） / 申请开立外汇账户并按照规定办理结汇 | high | 第7条第（一）项是许可范围，不是 other；公司是条件中的特定主体，权限主体仍继承不含外商投资企业的境内机构。 |
| 83 | `external-audit-ff8080816f3e98bd016f420808e70339-a7-p2-二-23` | 7 | corrected | permission / 境内机构（不含外商投资企业） / 申请开立外汇账户并按照规定办理结汇 | high | 第7条第（二）项是许可范围；主体与外商投资企业排除继承root-21，不再标 other。 |
| 84 | `external-audit-ff8080816f3e98bd016f420808e70339-a7-p3-三-24` | 7 | corrected | permission / 境内机构（不含外商投资企业） / 申请开立外汇账户并按照规定办理结汇 | high | 第7条第（三）项在'可以申请'主干下是许可范围，不是 definition；列举的暂收待付/待结外汇保留为条件。 |
| 85 | `external-audit-ff8080816f3e98bd016f420808e70339-a7-p4-四-25` | 7 | corrected | permission / 境内机构（不含外商投资企业） / 申请开立外汇账户并按照规定办理结汇 | high | 第7条第（四）项是许可范围；主体与排除项继承root-21，原 other 错误。 |
| 86 | `external-audit-ff8080816f3e98bd016f420808e70339-a7-p5-root-26` | 7 | corrected | duty / 境内机构（不含外商投资企业） / 按照规定的时间全部卖给外汇指定银行 | high | 第7条末句：主体应继承不含外商投资企业的境内机构，不能串联第（四）项；'按照规定的时间'进入 time_scope。 |
| 87 | `external-audit-ff8080816f3e98bd016f420808e70339-a8-p0-root-27` | 8 | corrected | permission / 境内机构 / 保留捐赠、资助及援助合同规定用于境外支付的外汇 | medium | 第8条是附批准条件的保留权限，不是 other；主体按第7条同一境内机构语境暂定，批准是条件而非例外。 |
| 88 | `external-audit-ff8080816f3e98bd016f420808e70339-a9-p0-root-28` | 9 | corrected | permission / 外汇持有人 / 保留外汇 | medium | 第9条主干：权限主体条文未点名，按权利性质记为外汇持有人；'下列'应改为可验证的范围条件，具体主体由两项列明。 |
| 89 | `external-audit-ff8080816f3e98bd016f420808e70339-a9-p1-一-29` | 9 | corrected | permission / 外国驻华使领馆、国际组织及其他境外法人驻华机构 / 保留外汇 | high | 第9条第（一）项：主体是外国驻华使领馆、国际组织及其他境外法人驻华机构，不能仅标组织；保留权限继承root-28。 |
| 90 | `external-audit-ff8080816f3e98bd016f420808e70339-a9-p2-二-30` | 9 | corrected | permission / 居民个人及来华人员 / 保留外汇 | high | 第9条第（二）项：主体包括居民个人及来华人员，保留权限继承root-28；原 other 错误。 |
| 91 | `external-audit-ff8080816f3e98bd016f420808e70339-a10-p0-root-31` | 10 | corrected | duty / 外商投资企业 / 将超出外汇局核定最高金额的外汇卖给外汇指定银行或者通过外汇调剂中心卖出 | high | 第10条同句含核定金额内保留权限与超出部分卖出义务；本行承载义务，建议另建保留权限实例，条件与例外须分离。 |
| 92 | `external-audit-ff8080816f3e98bd016f420808e70339-a11-p0-root-32` | 11 | corrected | duty / 结汇人、外汇指定银行 / 结汇人提供真实的身份证明和外汇来源证明外汇指定银行予以结汇登记后报外汇局备案 | medium | 第11条包含结汇人提供证明与银行登记备案两项义务，主体和动作被合并；本行暂以复合 duty 承载，建议拆分为两条，阶段为 service。 |
| 93 | `external-audit-ff8080816f3e98bd016f420808e70339-a12-p0-root-33` | 12 | rejected | 拒绝并合并至 root-34 | high | 第12条与root-34为同文同span；root-33把主语'开立外汇账户的境内机构和居民个人、驻华机构及来华人员'当作 action_key 并误标 permission，是抽取残片/重复实例，应合并至root-34。 |
| 94 | `external-audit-ff8080816f3e98bd016f420808e70339-a12-p0-root-34` | 12 | corrected | duty / 境内机构和居民个人、驻华机构及来华人员 / 按照外汇账户管理的有关规定到经营外汇业务的银行办理开户手续 | high | 第12条：义务主体不能仅标人员；第7至10条是开户资格来源，应显式继承；开户手续属于 service，不是 permission。 |
| 95 | `external-audit-ff8080816f3e98bd016f420808e70339-a13-p0-root-35` | 13 | corrected | procedure / 境内机构 / 持与支付方式相应的有效商业单据和所列有效凭证从其外汇账户中支付或者到外汇指定银行兑付 | high | 第13条主干是付汇凭证与办理程序，不是 other；'下列'应具体化为本条贸易及非贸易经营性对外支付用汇，阶段为 service。 |
| 96 | `external-audit-ff8080816f3e98bd016f420808e70339-a13-p1-一-36` | 13 | corrected | procedure / 境内机构 / 持进口合同、进口付汇核销单、开证申请书从其外汇账户中支付或者到外汇指定银行兑付 | high | 第13条第（一）项首句是付汇程序；动作应保留凭证和支付/兑付路径，原 other、general 及整句条件错误。 |
| 97 | `external-audit-ff8080816f3e98bd016f420808e70339-a13-p1-一-37` | 13 | corrected | duty / 境内机构 / 提供信用证结算方式要求的有效商业单据 | high | 第13条第（一）项第2句：主体与信用证进口语境继承root-36；条件去掉残字'还'，阶段改为 service。 |
| 98 | `external-audit-ff8080816f3e98bd016f420808e70339-a13-p1-一-38` | 13 | corrected | duty / 境内机构 / 凭正本进口货物报关单办理核销 | high | 第13条第（一）项第3句：动作应明确'办理核销'，进口信用证语境继承root-36，阶段为 service。 |
| 99 | `external-audit-ff8080816f3e98bd016f420808e70339-a13-p2-二-39` | 13 | corrected | procedure / 境内机构 / 持进口合同、进口付汇核销单、进口付汇通知书及跟单托收结算方式要求的有效商业单据从其外汇账户中支付或者到外汇指定银行兑付 | high | 第13条第（二）项首句是付汇程序，不是 other；动作、条件及 service 阶段应完整。 |
| 100 | `external-audit-ff8080816f3e98bd016f420808e70339-a13-p2-二-40` | 13 | corrected | duty / 境内机构 / 凭正本进口货物报关单办理核销 | high | 第13条第（二）项第2句：主体与跟单托收进口语境继承root-39，动作补足'办理核销'，阶段 service 正确。 |

## 七、输出校验

- JSONL 共 100 行，norm_id 100/100 唯一且与输入顺序一致。
- 97 个 corrected 行均含完整 corrected_template 与 corrected_applicability；confirmed_correct/rejected 行的修正对象为 null。
- corrected_inherited_from 在 corrected 行均为完整列表（可为空），无自引用，所有目标 norm_id 均存在于本切片。
- 全部 corrected_quote 为 null；原引文 100/100 准确。
- 本报告与 JSONL 是唯一写入的仓库文件；未修改 inventory、黄金集、源码或 Lean 文件。
