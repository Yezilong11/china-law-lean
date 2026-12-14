# norm-c210 规范实例复核报告

## 一、范围与方法

- 复核 100/100 个实例，覆盖《财政违法行为处罚处分条例》第33—35条、《中国人民解放军实施〈中华人民共和国执业医师法〉办法》第1—23条、《畜禽规模养殖污染防治条例》第1—11条。
- 已逐条对照 normalized 原文、inventory_v2 的 template/applicability/span/inherited_from/table，并读取 major-defects 与 skipped-fragments 的 md/json。后两份报告的对象不包含本组三个文档，故未直接套用其个案例结论，仅采用其“主体/触发条件/阶段必须逐项核对、列表项不得丢失继承、表格与附件不能整体误隔离”的复核原则。
- 100/100 quote 均与对应 normalized 条文逐字匹配，故本组 `corrected_quote` 均为 null；所有实例 region=main、table={}，无表格元数据错误。
- `official_url` 使用 normalized 文件记录的国家法律法规数据库详情页，未猜造 URL。

## 二、统计

| 判决 | 数量 |
|---|---:|
| confirmed_correct | 5 |
| corrected | 94 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 93 |
| medium | 7 |
| low | 0 |

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review |
|---|---:|---:|---:|---:|
| 财政违法行为处罚处分条例 | 0 | 4 | 0 | 0 |
| 中国人民解放军实施《中华人民共和国执业医师法》办法 | 1 | 71 | 1 | 0 |
| 畜禽规模养殖污染防治条例 | 4 | 19 | 0 | 0 |

## 三、主要法律判断

1. **主体错认**：军队办法中大量把考试对象、被任命人员、地方政府、法律规范当主体；已分别改为国务院卫生行政部门、总政治部干部部/总后勤部卫生部、军区级单位政治机关干部部门和后勤（联勤）卫生部门、军队有任免权的单位等实际主体。
2. **条件与继承污染**：第2条定义误继承管理职责；第12条存在自继承和残片；第13条各项链式继承上一项；畜禽条例第2、5、7、9、10条把上一款无关条件复制到本款。已改为直接继承条文主干或清空无关条件。
3. **复合动作未拆**：军队办法第3条第二款、第5条第二款/第三款、第7条主干、第17条第一款均含多个主体或多个模态。结果中对现有实例保留其最先/最明确的规范动作，并在 evidence 标明应另拆的工程动作；未把处分、暂停执业、吊销、刑责混为同一模态。
4. **列表项模态**：第7、12、13、15、17条列举项已按总述的注销程序、义务、禁止、表彰条件、制裁条件分别修正，不再把条件项当独立义务/责任。
5. **例外与时效**：军队办法第5条第三款“《执业医师法》第十五条情形”已进入 exceptions 与 priority=exception；财政条例第35条废止日期承继2005年2月1日；军队办法第11、17、19、23条补全年度期限、六个月至一年、1998年6月26日前和公布之日。
6. **阶段**：考试、注册/发证、资格认定、处分/制裁、规划编制、监督等已分别标识，避免因“检查”“通知”等词误标为调查或执行。

## 四、需工程修复清单

| 优先级 | 问题 | 本组实例/条文 | 建议 |
|---|---|---|---|
| P0 | 自继承、重复与残片 | 军队办法第12条 root-28/root-29 | 拒绝 root-28；禁止 inherited_from 自指；动作不以“外还”等连接词收尾。 |
| P0 | 复合主体/多模态未拆 | 军队办法第3条第2款、第5条第2/3款、第7条、第17条第1款 | 以“主体+动作+模态”拆例；报告义务、机关注销、发证、处分、暂停执业、吊销、刑责不得互相继承模态。 |
| P0 | 责任触发条件丢失 | 军队办法第16—18、21条 | 责任条件保留违法/违约触发行为，再分别加入损害、构成犯罪；不得把前序处分/处罚动作当条件。 |
| P1 | 列举项继承错误 | 军队办法第7、12、13、15、17条 | 列表项直接继承总述主干，禁止链式继承上一项；条件项不得因引用“应当”而变成duty。 |
| P1 | 条件跨款污染 | 畜禽条例第2、5、7、9、10条 | 每款独立重建条件；仅在同条明文引用或同义适用时继承。 |
| P1 | 例外未结构化 | 军队办法第5条第3款 | “除……外”应同时生成 negative condition 与 exception，并设置 priority=exception。 |
| P1 | time_scope误取发布日期/丢期限 | 财政条例第35条；军队办法第11、17、19、23条 | 区分规范生效日、被废止文件发布日期、行为期限和主体资格截止日。 |
| P2 | 阶段词汇过粗 | 全组 | 建议固定 examination/registration/qualification/sanction/supervision/planning/legislation 等枚举，并保留 general。 |

## 五、需仲裁清单

- **schema口径**：penalty/liability 的 `actor_role` 建议表示责任/制裁承担者，permission/power 的 `actor_role` 表示权力享有者，procedure 的 `actor_role` 表示程序义务/执行主体。本报告按此口径修正，需项目统一确认。
- **规范粒度**：第7、15、17条列举项建议保留为“继承总述主干的条件实例”，而非完全拒绝或各自独立成完整规则；本报告已按此修正。
- **模态选择**：财政条例第34条是处分类规范的转适用，本报告用 procedure（medium confidence）；若项目只允许用 liability 表示所有处分关联规则，可在不改变主体和条件的前提下统一映射。
- 无需要外部法律事实仲裁的 `needs_legal_review` 实例。

## 六、逐条结果索引

| # | norm_id | verdict | confidence | 依据摘要 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f4115a6ee1622-a33-p0-root-166` | corrected | high | 《财政违法行为处罚处分条例》第33条；quote与normalized条文逐字一致。定义模态、主体与引文正确；但定义命题被整体复制作适用条件，条件应清空，定义内容保留在action_key/action_text。 |
| 2 | `external-audit-ff8080816f3cbb3c016f4115a6ee1622-a34-p0-root-167` | corrected | medium | 《财政违法行为处罚处分条例》第34条；quote与normalized条文逐字一致。“法律”是规范依据不是主体；主体是条款列明的有关人员。该条是处分类规范的转适用，宜用procedure而非把整句当liability后果；两项触发条件应分别保留。 |
| 3 | `external-audit-ff8080816f3cbb3c016f4115a6ee1622-a35-p0-root-168` | corrected | high | 《财政违法行为处罚处分条例》第35条；quote与normalized条文逐字一致。施行条款是法律效果（effect），不是一般other；生效日期应完整保留。 |
| 4 | `external-audit-ff8080816f3cbb3c016f4115a6ee1622-a35-p0-root-169` | corrected | high | 《财政违法行为处罚处分条例》第35条；quote与normalized条文逐字一致。1987年6月16日是被废止文件的发布日期，不是本规范的time_scope；“同时”承继第三十五条的2005年2月1日。废止主体不是国务院，actor_role应为未标明，并继承施行条款。 |
| 5 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a1-p0-root-1` | confirmed_correct | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第1条；quote与normalized条文逐字一致。模态、主体、动作、阶段、条件/例外、时效、继承及table={}均与条文和inventory一致。 |
| 6 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a2-p0-root-2` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第2条；quote与normalized条文逐字一致。“由……主管”是职责配置，主语为总政治部、总后勤部，不是未标明；阶段为监督管理。 |
| 7 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a2-p1-root-3` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第2条第2款；quote与normalized条文逐字一致。主体是军队各级政治机关、后勤(联勤)机关；本款独立规定管理职责，不应继承上一款作为适用条件。 |
| 8 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a2-p2-root-4` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第2条第3款；quote与normalized条文逐字一致。定义正确，但conditions误用上一款管理职责，inherited_from亦错误；定义命题应进入action_key，条件清空且不继承。 |
| 9 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a3-p0-root-5` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第3条；quote与normalized条文逐字一致。“军队人员”是权利主体，不是泛称人员；资格条件是《执业医师法》第九、十条条件，阶段为资格考试。 |
| 10 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a3-p1-root-6` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第3条第2款；quote与normalized条文逐字一致。动作完整，但阶段应为资格考试；“在规定的时间内”是期限条件，应进入time_scope。 |
| 11 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a3-p1-root-7` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第3条第2款；quote与normalized条文逐字一致。审核机关是条件中的程序参与者，实际集体报名和组织考试主体是团级后勤（联勤）卫生部门或团级医疗、预防、保健机构医务部门。工程上应将审核与集体报名/组织考试拆成两例。 |
| 12 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a3-p2-root-8` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第3条第3款；quote与normalized条文逐字一致。“军队参加医师资格考试人员”是考试对象，不是实施主体；实施主体为军区级单位政治机关干部部门和后勤（联勤）卫生部门。 |
| 13 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a4-p0-root-9` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第4条；quote与normalized条文逐字一致。“军队人员”是成绩信息涉及对象，通报主体是国务院卫生行政部门；阶段为考试信息处理。 |
| 14 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a4-p1-root-10` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第4条第2款；quote与normalized条文逐字一致。国务院卫生行政部门只是分数线确定者，名单确定与通知主体是总政治部干部部、总后勤部卫生部；两项依据应拆为条件。 |
| 15 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a4-p2-root-11` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第4条第3款；quote与normalized条文逐字一致。核发主体应为军区级单位后勤（联勤）机关卫生部门；继承名单确定规范作为程序前提，阶段为注册发证。 |
| 16 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a5-p0-root-12` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第5条；quote与normalized条文逐字一致。申请主体是取得医师资格的军队医师，不是未标明；阶段为执业注册。 |
| 17 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a5-p1-root-13` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第5条第2款；quote与normalized条文逐字一致。本模态只覆盖“军队医师应当填写申请表”；其后逐级上报和共同审核是机关程序，工程上应另拆实例，不能把多个主体动作并入同一duty。 |
| 18 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a5-p2-root-14` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第5条第3款；quote与normalized条文逐字一致。原conditions误用“申请医师执业注册的军队医师”；本款条件是“本机构中的医师”，主体是军队医疗、预防、保健机构。 |
| 19 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a5-p3-root-15` | corrected | medium | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第5条第4款；quote与normalized条文逐字一致。准予注册主体是军区级单位政治机关干部部门和后勤（联勤）卫生部门；原例外被错误放进conditions且exceptions为空。发证是另一主体的后续动作，工程上应拆分；本实例保留30日准予注册义务。 |
| 20 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a5-p4-root-16` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第5条第5款；quote与normalized条文逐字一致。主体应明确为受理注册的军区级单位后勤（联勤）卫生部门；条件是审核不符合注册条件并不予注册，阶段为通知。 |
| 21 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a6-p0-root-17` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第6条；quote与normalized条文逐字一致。禁止的是未经注册取证人员在军队执业，主体应明确为军队人员；原未标明过宽。 |
| 22 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a6-p1-root-18` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第6条第2款；quote与normalized条文逐字一致。禁令主体是军队有任免权的单位，不是被任命的人员；对象条件应保留。 |
| 23 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a7-p0-root-19` | corrected | medium | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第7条；quote与normalized条文逐字一致。原动作把所在单位报告与机关注销、收证揉在一起。工程上应拆分：本实例保留所在单位30日报告义务，机关注销/收证由后续条件实例表达。 |
| 24 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a7-p1-一-20` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第7条第一项；quote与normalized条文逐字一致。该项是第七条注销规范的条件，不是独立liability；主体应为准予注册的机关，并直接继承第七条主干而非标成处分责任。 |
| 25 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a7-p2-二-21` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第7条第二项；quote与normalized条文逐字一致。该项是注销条件；地方人民政府只是安置地点/层级描述，不是规范主体。应继承第七条主干。 |
| 26 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a7-p3-三-22` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第7条第三项；quote与normalized条文逐字一致。该项是注销条件；政府不是主体，应继承第七条主干。 |
| 27 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a8-p0-root-23` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第8条；quote与normalized条文逐字一致。主体应为军队医师；条件是军区级单位内变更执业类别和范围，阶段为变更注册。 |
| 28 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a8-p1-root-24` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第8条第2款；quote与normalized条文逐字一致。本款是跨军区级单位变更，不是上一款的继承关系；inherited_from应清空，并保留第五条程序依据。 |
| 29 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a9-p0-root-25` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第9条；quote与normalized条文逐字一致。义务主体是转业、复员、离休、退休后仍从业的军队医师，不是地方人民政府。 |
| 30 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a10-p0-root-26` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第10条；quote与normalized条文逐字一致。主体是入伍后继续从业的地方医师，不是未标明；阶段为变更注册。 |
| 31 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a11-p0-root-27` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第11条；quote与normalized条文逐字一致。time_scope漏掉“每年”和“以前”；完整期限是每年十二月底以前，主体应保留两个并列部门。 |
| 32 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a12-p0-root-28` | rejected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第12条；quote与normalized条文逐字一致。与第33行（a12-p0-root-29）同源重复；action_key以“外还”结尾且inherited_from自指，不是可保留的独立规范。保留root-29并修正，拒绝本实例。 |
| 33 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a12-p0-root-29` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第12条；quote与normalized条文逐字一致。删除自继承和残片“外还”；本条是义务总述，主体为军队医师，动作应完整覆盖法定义务与列举义务。 |
| 34 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a12-p1-一-30` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第12条第一项；quote与normalized条文逐字一致。列举项继承第十二条义务总述的duty模态和军队医师主体，不应标为other/未标明。 |
| 35 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a12-p2-二-31` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第12条第二项；quote与normalized条文逐字一致。列举项是义务，应直接继承第十二条主干，而不是继承上一列举项。 |
| 36 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a12-p3-三-32` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第12条第三项；quote与normalized条文逐字一致。列举项是义务；动作不应重复放入conditions，主体为军队医师，直接继承主干。 |
| 37 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a12-p4-四-33` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第12条第四项；quote与normalized条文逐字一致。列举项是军队医师义务，不是泛称人员的other规范；直接继承主干。 |
| 38 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a13-p0-root-34` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第13条；quote与normalized条文逐字一致。禁令主体是军队医师；action_key应保留“不得”，不能退化为“有下列行为”。列举项另行继承本主干。 |
| 39 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a13-p1-一-35` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第13条第一项；quote与normalized条文逐字一致。该项继承第十三条禁止模态和军队医师主体，不是other。 |
| 40 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a13-p2-二-36` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第13条第二项；quote与normalized条文逐字一致。该项是禁止行为，直接继承第十三条主干，不应链式继承上一项。 |
| 41 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a13-p3-三-37` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第13条第三项；quote与normalized条文逐字一致。该项是禁止行为；以牟利为目的是动作构成要件，不应把整句重复作conditions。 |
| 42 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a13-p4-四-38` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第13条第四项；quote与normalized条文逐字一致。该项是禁止行为，直接继承第十三条主干。 |
| 43 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a13-p5-五-39` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第13条第五项；quote与normalized条文逐字一致。该项是禁止行为，直接继承第十三条主干；整句是动作而非条件。 |
| 44 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a14-p0-root-40` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第14条；quote与normalized条文逐字一致。主体是军区级单位政治机关干部部门和后勤（联勤）卫生部门；阶段为考核培训监督，不是一般阶段。 |
| 45 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a15-p0-root-41` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第15条；quote与normalized条文逐字一致。主干动作完整，但conditions不应仅为“有下列情形之一”，应明确是军队医师的表彰条件；表彰执行主体原文未明，保留未标明。 |
| 46 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a15-p1-一-42` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第15条第一项；quote与normalized条文逐字一致。该项是表彰触发条件，不是独立义务；主体为符合条件的军队医师，动作继承第十五条主干。 |
| 47 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a15-p2-二-43` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第15条第二项；quote与normalized条文逐字一致。该项是表彰触发条件，应直接继承主干而非上一列举项。 |
| 48 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a15-p3-三-44` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第15条第三项；quote与normalized条文逐字一致。该项是表彰触发条件，不是other；直接继承主干。 |
| 49 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a15-p4-四-45` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第15条第四项；quote与normalized条文逐字一致。该项是表彰触发条件，人员仅是条件中的受益/救治对象，不是规范主体。 |
| 50 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a15-p5-五-46` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第15条第五项；quote与normalized条文逐字一致。该项是表彰触发条件，直接继承主干；原conditions整句重复动作，inherited_from缺失。 |
| 51 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a15-p6-六-47` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第15条第六项；quote与normalized条文逐字一致。该项是表彰触发条件，不是人员义务；直接继承主干。 |
| 52 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a15-p7-七-48` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第15条第七项；quote与normalized条文逐字一致。“应当予以表彰”出现在条件所引用的其他规范中，不是本条模态；国家不是主体。应作为表彰条件继承主干。 |
| 53 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a16-p0-root-49` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第16条；quote与normalized条文逐字一致。这是吊销证书的制裁效果，主体为以不正当手段取证的军队人员，不是一般other；发证部门是执行主体。 |
| 54 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a16-p0-root-50` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第16条；quote与normalized条文逐字一致。处分对象是负有直接责任的主管人员和其他直接责任人员；给予处分是制裁而非一般procedure，触发行为应从前句继承。 |
| 55 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a17-p0-root-51` | corrected | medium | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第17条；quote与normalized条文逐字一致。“可以”授予军队团级以上后勤（联勤）卫生部门暂停执业权，不是医师义务。前半句“给予处分”是另一强制制裁，工程上应拆分；本实例保留暂停执业权限。 |
| 56 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a17-p0-root-52` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第17条；quote与normalized条文逐字一致。“情节严重”是加重条件；吊销是制裁效果。执行机关原文未明确，不能沿用部门作为责任主体。 |
| 57 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a17-p0-root-53` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第17条；quote与normalized条文逐字一致。刑事责任主体是实施列举行为的军队医师，不是部门；条件只保留触发行为与构成犯罪，前面处分、暂停执业、吊销不是刑事条件。 |
| 58 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a17-p1-一-54` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第17条第一项；quote与normalized条文逐字一致。该项是第十七条制裁规范的条件，不是部门行为；作为条件实例直接继承主干。 |
| 59 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a17-p2-二-55` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第17条第二项；quote与normalized条文逐字一致。该项是制裁触发条件，主体为军队医师；直接继承主干而非把部门当主体。 |
| 60 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a17-p3-三-56` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第17条第三项；quote与normalized条文逐字一致。该项是制裁触发条件，直接继承主干；恶劣影响是该项构成要件。 |
| 61 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a17-p4-四-57` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第17条第四项；quote与normalized条文逐字一致。该项是制裁触发条件，主体为军队医师；人员是条件中的保护对象，不是主体。 |
| 62 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a17-p5-五-58` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第17条第五项；quote与normalized条文逐字一致。该项是制裁触发条件，国家不是主体；直接继承主干。 |
| 63 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a17-p6-root-59` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第17条第7款；quote与normalized条文逐字一致。“法律”是处理依据，主体是造成事故的军队医师；本款是事故处理规则，不是法律主体。 |
| 64 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a18-p0-root-60` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第18条；quote与normalized条文逐字一致。非医师行医是触发行为，给予处分是纪律制裁；不是一般procedure。 |
| 65 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a18-p0-root-61` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第18条；quote与normalized条文逐字一致。赔偿责任主体是非医师行医的军队人员；条件应仅保留非医师行医与损害，前面的纪律处分不是民事赔偿条件。action_key不得由处分动作拼出。 |
| 66 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a18-p0-root-62` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第18条；quote与normalized条文逐字一致。刑事责任主体是非医师行医的军队人员；条件应保留构成犯罪，不能把民事赔偿等前段全部堆入。 |
| 67 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a19-p0-root-63` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第19条；quote与normalized条文逐字一致。国家不是认定主体；认定主体是军区级单位政治机关干部部门和后勤（联勤）卫生部门。1998年6月26日是主体资格取得的截止时点。 |
| 68 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a19-p0-root-64` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第19条；quote与normalized条文逐字一致。主体是军区级单位政治机关干部部门和后勤（联勤）卫生部门；条件是仍在军队相关机构或岗位从业，继承上款资格认定。 |
| 69 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a20-p0-root-65` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第20条；quote与normalized条文逐字一致。“由总后勤部另行制定”是规则制定职责，主体是总后勤部，不是未标明；阶段为立法/规章制定。 |
| 70 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a21-p0-root-66` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第21条；quote与normalized条文逐字一致。主体是聘用地方医师的军队医疗、预防、保健机构；审核机关是动作中的程序主体，条件应明确“聘用地方医师”。 |
| 71 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a21-p0-root-67` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第21条；quote与normalized条文逐字一致。主体是所聘用人员；条件是其受聘于军队医疗、预防、保健机构。后半句发证/注册机关动作可另拆程序实例。 |
| 72 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a21-p1-root-68` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第21条第2款；quote与normalized条文逐字一致。处分对象是聘用单位负有直接责任的主管人员和其他直接责任人员，不是一般人员；给予处分是制裁效果。 |
| 73 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a21-p1-root-69` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第21条第2款；quote与normalized条文逐字一致。处罚对象是所聘用的地方非医师；县级以上地方人民政府卫生行政部门是处罚执行机关，不应把政府层级当主体。 |
| 74 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a21-p1-root-70` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第21条第2款；quote与normalized条文逐字一致。赔偿责任主体是所聘用的地方非医师，不是政府；条件应保留非医师行医与患者损害，不能继承前项处罚动作作为条件。 |
| 75 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a21-p1-root-71` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第21条第2款；quote与normalized条文逐字一致。刑事责任主体是所聘用的地方非医师；条件为构成犯罪，不是政府，也不是前面全部处罚动作的堆叠。 |
| 76 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a22-p0-root-72` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第22条；quote与normalized条文逐字一致。这是适用范围规范，主体为中国人民武装警察部队的医师工作，不是未标明；procedure可用，table为空。 |
| 77 | `external-audit-ff8080816f3cbb3c016f41168ef4165f-a23-p0-root-73` | corrected | high | 《中国人民解放军实施《中华人民共和国执业医师法》办法》第23条；quote与normalized条文逐字一致。施行规范应标为effect；time_scope应保留“公布之日”，并按normalized的published字段补为2000年9月14日，不能留空。 |
| 78 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a1-p0-root-1` | confirmed_correct | high | 《畜禽规模养殖污染防治条例》第1条；quote与normalized条文逐字一致。模态、主体、动作、阶段、条件/例外、时效、继承及table={}均与条文和inventory一致。 |
| 79 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a2-p0-root-2` | corrected | high | 《畜禽规模养殖污染防治条例》第2条；quote与normalized条文逐字一致。适用范围规范的主体是畜禽养殖场、养殖小区，不是未标明；适用对象为养殖污染防治。 |
| 80 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a2-p1-root-3` | corrected | medium | 《畜禽规模养殖污染防治条例》第2条第2款；quote与normalized条文逐字一致。规模标准确定条款主体原文未明，保留未标明；两项考虑因素应进入conditions。与上一款适用范围无继承关系。 |
| 81 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a2-p2-root-4` | corrected | high | 《畜禽规模养殖污染防治条例》第2条第3款；quote与normalized条文逐字一致。这是适用范围排除，不是上一款规模标准确定规范的条件；适用主体原文未明，保留未标明，conditions改为牧区放牧养殖污染防治，并清空错误inherited_from。 |
| 82 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a3-p0-root-5` | confirmed_correct | high | 《畜禽规模养殖污染防治条例》第3条；quote与normalized条文逐字一致。模态、主体、动作、阶段、条件/例外、时效、继承及table={}均与条文和inventory一致。 |
| 83 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a4-p0-root-6` | confirmed_correct | high | 《畜禽规模养殖污染防治条例》第4条；quote与normalized条文逐字一致。模态、主体、动作、阶段、条件/例外、时效、继承及table={}均与条文和inventory一致。 |
| 84 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a5-p0-root-7` | corrected | high | 《畜禽规模养殖污染防治条例》第5条；quote与normalized条文逐字一致。“负责”表明法定监管职责，主体为县级以上人民政府环境保护主管部门，不是一般other。 |
| 85 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a5-p1-root-8` | corrected | high | 《畜禽规模养殖污染防治条例》第5条第2款；quote与normalized条文逐字一致。指导和服务是法定职责，主体为县级以上人民政府农牧主管部门，模态应为duty。 |
| 86 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a5-p2-root-9` | corrected | high | 《畜禽规模养殖污染防治条例》第5条第3款；quote与normalized条文逐字一致。组织协调是法定职责，主体为循环经济发展综合管理部门，模态应为duty。 |
| 87 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a5-p3-root-10` | corrected | high | 《畜禽规模养殖污染防治条例》第5条第4款；quote与normalized条文逐字一致。原conditions误用上一款循环经济职责；本款条件应是本条例规定和各自职责，主体为其他有关部门。 |
| 88 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a5-p4-root-11` | corrected | high | 《畜禽规模养殖污染防治条例》第5条第5款；quote与normalized条文逐字一致。原conditions误用循环经济部门职责；乡镇协助职责无该前置条件，应清空。 |
| 89 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a6-p0-root-12` | corrected | high | 《畜禽规模养殖污染防治条例》第6条；quote与normalized条文逐字一致。主体是从事相关活动的人员/单位；阶段为合规与监督，不是因“监督检查”四字而标investigation。 |
| 90 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a7-p0-root-13` | confirmed_correct | high | 《畜禽规模养殖污染防治条例》第7条；quote与normalized条文逐字一致。模态、主体、动作、阶段、条件/例外、时效、继承及table={}均与条文和inventory一致。 |
| 91 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a7-p0-root-14` | corrected | high | 《畜禽规模养殖污染防治条例》第7条；quote与normalized条文逐字一致。原conditions误用国家鼓励科研政策；本级政府的推广支持义务无此前置条件，应清空。 |
| 92 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a8-p0-root-15` | corrected | high | 《畜禽规模养殖污染防治条例》第8条；quote与normalized条文逐字一致。举报权主体是任何单位和个人，不能仅标个人；条件是发现违反本条例行为。 |
| 93 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a8-p0-root-16` | corrected | high | 《畜禽规模养殖污染防治条例》第8条；quote与normalized条文逐字一致。条件应是“接到举报”，不是把部门名称当前置条件；阶段investigation正确。 |
| 94 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a8-p1-root-17` | corrected | medium | 《畜禽规模养殖污染防治条例》第8条第2款；quote与normalized条文逐字一致。该项是奖励规范，执行主体原文未明；单位和个人是贡献条件对象，不是给予奖励的主体。阶段不是investigation。 |
| 95 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a9-p0-root-18` | corrected | high | 《畜禽规模养殖污染防治条例》第9条；quote与normalized条文逐字一致。编制并报批是规划程序，主体为县级以上人民政府农牧主管部门；阶段应为planning，不是一般other。 |
| 96 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a9-p0-root-19` | corrected | high | 《畜禽规模养殖污染防治条例》第9条；quote与normalized条文逐字一致。主体继承规划编制机关；原conditions把整个上一句程序当条件，宜改为“编制畜牧业发展规划”这一适用情境。 |
| 97 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a10-p0-root-20` | corrected | high | 《畜禽规模养殖污染防治条例》第10条；quote与normalized条文逐字一致。规划编制报批主体是环境保护主管部门会同农牧主管部门，阶段为planning；不是一般other。 |
| 98 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a10-p0-root-21` | corrected | high | 《畜禽规模养殖污染防治条例》第10条；quote与normalized条文逐字一致。主体为污染防治规划编制机关；条件应为编制污染防治规划，不是重复整个上一款报批程序。 |
| 99 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a11-p0-root-22` | corrected | high | 《畜禽规模养殖污染防治条例》第11条；quote与normalized条文逐字一致。禁令主体为一般建设行为人（任何单位和个人）；“下列”不是可独立验证条件，具体区域由列举项表达。 |
| 100 | `external-audit-ff8080816f3cbb3c016f41202fec18bf-a11-p1-一-23` | corrected | medium | 《畜禽规模养殖污染防治条例》第11条第一项；quote与normalized条文逐字一致。列举项应继承第十一条禁止模态和一般建设行为人主体；两个区域是并列适用条件，不是孤立other片段。 |
