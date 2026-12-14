# norm-c222 规范实例复核报告

复核对象：`norm-c222.jsonl` 的 **100** 个规范实例，涉及《高等教育自学考试暂行条例》第8—42条（78条实例）与《中华人民共和国资源税法》第1—6条（22条实例）。

## 一、范围、依据与方法

- 逐条比对 `reviews/round2/norm-review/slices-compact/norm-c222.jsonl`、`data/semantic/inventory_v2.json` 对应实例及两份 `data/normalized/<document-id>.json` 条文。
- 读取并对照 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两份报告未直接点名本片两部法律，但本片存在同型问题：主体错标、条号/序号残留、整句重复入条件、错误继承、义务/权限/效果模态混淆。资源税法第17条税率表属于 skipped-fragments 报告确认应恢复的表格规范，本片实例均在第1—6条正文，未混入表内单元格。
- 程序化校验结果：100/100 引文均为 normalized 对应条文的逐字连续子串；100/100 与 inventory `span.quote` 一致；100/100 span 偏移回切原文一致；norm_id 无重复。
- 本片全部 `region=main`、`table={}`，无附件/表格区域误隔离问题。官方文本 URL 取自 normalized 文档元数据，未使用二手来源。
- 本报告是抽取语义复核，不替代具体案件法律意见；对条文省略主体依据同条上下文补全时，置信度标为 medium 并在 evidence 说明。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 76 |
| rejected | 23 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 93 |
| medium | 7 |
| low | 0 |

修正后阶段分布：{'general': 41, 'investigation': 1, 'execution': 24, 'service': 1, 'pre_decision': 4, 'decision': 5}。

修正后模态分布：{'duty': 35, 'other': 5, 'procedure': 11, 'permission': 9, 'definition': 4, 'prohibition': 2, 'effect': 7, 'penalty': 1, 'liability': 2}。

## 三、主要缺陷与处理

1. **主体错标**：省考委、地市考委、主考学校、国家教育委员会、省级人民政府、同级人大常委会、公安机关/司法机关等被泛标为“国家”“组织”“部门”“人员”或“未标明”；第31—35条还把权利义务相对方误作主体。
2. **动作残片**：大量 action_key 保留“第X条”“（一）”等条号序号，或把整句规范/条件/后果拼成动作。修正后动作去掉标签，保留行为核心和必要对象。
3. **模态混淆**：职责“负责/应当”由 other 改为 duty；“可以”权限与条件从句中的“可以”区分；奖励、处罚、责任、免税/减征、学历承认和废止分别归 permission、penalty、liability、effect。
4. **条件与例外**：“下列”占位、整句自指条件、跨句错误继承普遍存在。第13、25、36、38、39条及资源税法第6条的列表项不是独立规范，已拒绝并合并入主干，主干 conditions 完整保留各项条件。第20条职业限制、第5条连续生产自用例外完整进入 exceptions。
5. **时间范围**：第16条每年一次、6月底前、第三季度、次年/开考前半年，第17条启用前，第18条3—4年/4—5年，第27条6月/12月，第32条取得毕业证书之日起，第37条停考1—3年等均已单列。
6. **阶段**：机构职责、定义、立法/执行细则使用 general；教学质量检查、考试实施使用 investigation/execution；发证、公布使用 service；处罚、毕业、学位、奖励使用 decision；资金列支和工资执行使用 execution。
7. **拆分/合并/拒绝**：同句含并列主体/复合动作且受一实例一行限制时，保留复合主体和完整动作；纯列表标题拒绝；列表条件项拒绝并合并到主干；第10、16、19、23、33条及资源税法第4、5条通过 inherited_from 建立明确的上下文依赖，并清除原有错误串联。

## 四、逐条复核结果

| # | norm_id | verdict | confidence | 复核证据 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a8-p6-五-26` | corrected | high | 第八条第（五）项是省考委职责中的义务；原actor=组织过泛，action残留序号，整句被重复写入conditions，stage=execution不如general贴合机构职责。 |
| 2 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a8-p7-六-27` | corrected | high | 第八条第（六）项主体是省考委而非国家；委托和已批准建校招生是两项独立条件，动作应去除序号，教学质量检查属investigation。 |
| 3 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a8-p8-root-28` | corrected | high | 本句主体是省自治区直辖市教育行政部门；设立机构和确定日常办事机构地位是复合义务，原investigation阶段不准确。 |
| 4 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a9-p0-root-29` | corrected | high | 本条规定地市考委的组织领导关系，主体是地市考委而非政府；action应去除条号并保留完整关系，stage=general适当。 |
| 5 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a9-p1-root-30` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a9-p2-一-31。“地市考委的职责是：”仅为列表标题，无独立规范谓语；拒绝独立成例，职责内容由第（一）至（三）项承载。 |
| 6 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a9-p2-一-31` | corrected | high | 第九条第（一）项是地市考委职责义务；去序号、去整句自指条件，主体改为地市考委。 |
| 7 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a9-p3-二-32` | corrected | high | 第九条第（二）项是地市考委职责义务；原actor=组织过泛，action残留序号，整句不应作为条件。 |
| 8 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a9-p4-三-33` | corrected | high | 第九条第（三）项是地市考委职责义务；主体、动作去序号后完整，stage=general。 |
| 9 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a9-p5-root-34` | corrected | high | 第九条末句主体是当地教育行政部门而非抽象部门；负责日常工作是义务，动作不应保留“由”字被动残片。 |
| 10 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a10-p0-root-35` | corrected | high | 第十条首句是省考委选任主考学校的义务；原主体未标明，action混入条号，应提取遴选并保留任职资格。 |
| 11 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a10-p0-root-36` | corrected | high | 第十条第二句主体是主考学校而非未标明；接受领导、参与命题评卷、实践考核、副署和交办事项是复合职责，继承首句选任语境。 |
| 12 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a10-p1-root-37` | corrected | high | 第十条第二款主体是主考学校；设立机构、配员、编制列入和主管部门解决是复合义务。原conditions错误取自上句，且没有inherited_from。 |
| 13 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a11-p0-root-38` | corrected | high | 第十一条首分句是省考委确定专科新专业的职权义务；原未标明主体、action含条号、条件为空但动作本身完整。 |
| 14 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a11-p0-root-39` | corrected | high | 第十一条次分句是本科新专业论证、申请和审批的复合程序；省考委与全国考委分别实施论证申请和审批，不能仅标组织。 |
| 15 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a12-p0-root-40` | corrected | medium | 第十二条“可以”是省际协作开考权限；条文省略主体，按第十一条省考委开考职权的上下文补为省考委，置信度中。 |
| 16 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a13-p0-root-41` | corrected | high | 第十三条主干是开考新专业的积极义务；原conditions仅“下列”。四项法定条件应全部并入主干，故扩展引文至完整条文，主体按第十一条上下文为省考委。 |
| 17 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a13-p1-一-42` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a13-p0-root-41。第十三条该项只是“开考新专业必须具备下列条件”的法定条件，不是以工作机构为主体的独立行为规范；拒绝并合并入a13-p0-root-41。 |
| 18 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a13-p2-二-43` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a13-p0-root-41。第十三条该项只是“开考新专业必须具备下列条件”的法定条件，不是以工作机构为主体的独立行为规范；拒绝并合并入a13-p0-root-41。 |
| 19 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a13-p3-三-44` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a13-p0-root-41。第十三条该项只是“开考新专业必须具备下列条件”的法定条件，不是以工作机构为主体的独立行为规范；拒绝并合并入a13-p0-root-41。 |
| 20 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a13-p4-四-45` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a13-p0-root-41。第十三条该项只是“开考新专业必须具备下列条件”的法定条件，不是以工作机构为主体的独立行为规范；拒绝并合并入a13-p0-root-41。 |
| 21 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a14-p0-root-46` | corrected | high | 第十四条“一般应”是默认性义务而非other；主体按第十一条开考职权承前为省考委，action去除条号并保留目录选择要求，“一般”留在action_text中不作例外。 |
| 22 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a15-p0-root-47` | corrected | high | 第十五条权限主体是国务院各部委、各直属机构和军队系统，不是国务院；委托省考委办理或由全国考委协调办理是两种可选路径。 |
| 23 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a16-p0-root-48` | corrected | high | 第十六条首句主体是全国考委；专业审批是程序规范，action应去条号，每年一次单列time_scope。 |
| 24 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a16-p0-root-49` | corrected | high | 第十六条第二句主体是省考委；报送申报材料是义务，6月底前是期限，逾期下一年度重新申报是后果，不应全部混入conditions。 |
| 25 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a16-p0-root-50` | corrected | high | 第十六条第三句主体是全国考委；下达审批结果是义务，当年第三季度内应入time_scope，不能错误继承省考委报送义务作为条件。 |
| 26 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a16-p0-root-51` | corrected | medium | 第十六条末句是批准后的报考和公布程序；原文省略公布主体，按上下文暂并列省考委与全国考委，置信度中。次年与首次开考前半年应入time_scope。 |
| 27 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a17-p0-root-52` | corrected | high | 第十七条首句主体是全国考委；统筹安排命题和三种命题办法是复合职权义务，action不应含条号。 |
| 28 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a17-p0-root-53` | corrected | high | 第十七条第二句承前由全国考委逐步建立题库并实现命题标准化；原other泛化，整句条件自指，“逐步”应入time_scope。 |
| 29 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a17-p1-root-54` | corrected | high | 第十七条第二款是材料密级定义而非普通程序；定义全文不应重复入conditions，“启用前”是时间范围，且不应继承建立题库义务。 |
| 30 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a18-p0-root-55` | corrected | high | 第十八条是专业考试计划安排年限标准；主体按第六条全国考委制定审定专业考试计划职权补全，3至4年和4至5年应完整入time_scope。 |
| 31 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a19-p0-root-56` | corrected | medium | 第十九条首句是每门课程一次性考试规则；原文省略实施主体，以高等教育自学考试机构概括，置信度中；阶段应为考试执行而非general。 |
| 32 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a19-p0-root-57` | corrected | high | 第十九条第二句主体按第八条职权为省考委；发证和计学分是合格后的复合义务，条件应是课程考试合格，发证阶段宜为service。 |
| 33 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a19-p0-root-58` | corrected | high | 第十九条第三句是不及格者的参考权限而非other；条件只保留不及格，不应继承发证计学分规则。 |
| 34 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a20-p0-root-59` | corrected | high | 第二十条首句是报考人员选择专业权限；原other、priority=exception和exceptions仅“除外”均不准确。应保留完整职业限制例外，基础规则priority为空。 |
| 35 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a20-p1-root-60` | corrected | high | 第二十条第二款是提倡性规范而非procedure；主体是在职人员，动作保留学用一致原则，整句不应作为条件。 |
| 36 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a20-p2-root-61` | corrected | high | 第二十条第三款禁止全日制在校生报考；原actor=人员过泛，应保留主体限定，阶段为报名决定前。 |
| 37 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a21-p0-root-62` | corrected | high | 第二十一条是报考人员报名义务；“应”不是other，action去除条号并保留指定单位，本地区有关规定单列条件。 |
| 38 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a22-p0-root-63` | corrected | high | 第二十二条免考权限成立；主体应保留已取得相应学历的限定，参加自考是适用条件，stage应为报名决定前。 |
| 39 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a23-p0-root-64` | corrected | medium | 第二十三条首句是考场设置规则；主体按第九条地市考委组织考试职权及次句语境补为地市考委，置信度中；action去除条号。 |
| 40 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a23-p0-root-65` | corrected | high | 第二十三条次句是地市考委在县设考场的许可；“有条件”和“经省考委批准”是两项条件，原other和未标明主体错误。 |
| 41 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a24-p0-root-66` | corrected | high | 第二十四条首句主体是省考委；取得单科合格证书是触发条件，建立档案是义务，action不应包含条号和整句条件。 |
| 42 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a24-p1-root-67` | corrected | high | 第二十四条第二款是应考者办理转考手续的义务；原未标明主体、整句条件自指，且不应继承省考委建档义务。 |
| 43 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a25-p0-root-68` | corrected | high | 第二十五条主干是应考者取得毕业证书的权限；原条件仅“下列”，三项毕业条件应全部并入并扩展引文，阶段为毕业决定。 |
| 44 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a25-p1-一-69` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a25-p0-root-68。第二十五条该项只是取得毕业证书的法定条件，不是独立行为规范；拒绝并合并入a25-p0-root-68。 |
| 45 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a25-p2-二-70` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a25-p0-root-68。第二十五条该项只是取得毕业证书的法定条件，不是独立行为规范；拒绝并合并入a25-p0-root-68。 |
| 46 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a25-p3-三-71` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a25-p0-root-68。第二十五条该项只是取得毕业证书的法定条件，不是独立行为规范；拒绝并合并入a25-p0-root-68。 |
| 47 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a25-p4-root-72` | corrected | high | 第二十五条末句是国家承认学历的法律效果，不是other；原conditions“下列”错误，动作应避免把获得者误作主体。 |
| 48 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a26-p0-root-73` | corrected | high | 第二十六条授予主体是有学位授予权的主考学校而非毕业人员；符合学位条件是适用前提，授予学位属决定阶段。 |
| 49 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a27-p0-root-74` | corrected | high | 第二十七条是毕业时间定义；action不应混入条号，6月和12月应完整入time_scope，definition比other准确。 |
| 50 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a28-p0-root-75` | corrected | high | 第二十八条是国家鼓励社会助学的规范；主体国家正确，但动作应提取鼓励并保留条件和多种助学形式，不能以整句作为条件。 |
| 51 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a29-p0-root-76` | corrected | high | 第二十九条主体是各种社会助学活动的举办者而非未标明；“应当”表明义务，动作完整，stage=general。 |
| 52 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a30-p0-root-77` | corrected | high | 第三十条主体是辅导材料出版发行者而非国家；“应遵守”是义务，action去除条号并提取遵守行为。 |
| 53 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a31-p0-root-78` | corrected | high | 第三十一条第一分句义务主体是所在单位或上级主管部门，不是在职人员；调整工作是用工执行义务，对象条件应保留。 |
| 54 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a31-p0-root-79` | corrected | high | 第三十一条第二分句是劳动人事部门录用聘用义务而非definition；主体、编制指标条件和择优程序均应保留。 |
| 55 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a32-p0-root-80` | corrected | medium | 第三十二条第一分句是工资待遇等同效果；原文省略支付主体，按用工关系补为用人单位，置信度中；动作不应粘连条号。 |
| 56 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a32-p0-root-81` | corrected | high | 第三十二条第二分句是用人单位工资调整义务；原actor=人员错误，条件应保留待遇比较，获得毕业证书之日起入time_scope。 |
| 57 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a33-p0-root-82` | corrected | medium | 第三十三条首句是经费列支规则；主体按次句补为地方各级人民政府，置信度中。动作应去条号，经费范围单列条件，阶段为执行。 |
| 58 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a33-p0-root-83` | corrected | high | 第三十三条次句主体地方各级人民政府正确；“应”表明义务，动作补足保证经费，条件应承前句经费语境并建立inherited_from。 |
| 59 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a34-p0-root-84` | corrected | high | 第三十四条主体是各业务部门和军队系统而非泛称部门；须提供补助费是义务，条件保留要求开考本部门本系统专业。 |
| 60 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a35-p0-root-85` | corrected | medium | 第三十五条禁止报名费挪作他用；主体原文省略，按收费管理语境补为高等教育自学考试机构，置信度中。条件应是报名费而非整句义务。 |
| 61 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a36-p0-root-86` | corrected | high | 第三十六条奖励权限主体是全国考委或省考委，不是个人或单位；三类奖励情形应并入条件并扩展引文，阶段为奖励决定。 |
| 62 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a36-p1-一-87` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a36-p0-root-86。第三十六条该项只是奖励适用情形，不是独立奖励规范；拒绝并合并入a36-p0-root-86。 |
| 63 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a36-p2-二-88` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a36-p0-root-86。第三十六条该项只是奖励适用情形，不是独立奖励规范；拒绝并合并入a36-p0-root-86。 |
| 64 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a36-p3-三-89` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a36-p0-root-86。第三十六条该项只是奖励适用情形，不是独立奖励规范；拒绝并合并入a36-p0-root-86。 |
| 65 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a37-p0-root-90` | corrected | high | 第三十七条是省考委对作弊应考者的行政处罚，不是other；条件是法定舞弊或违规行为，处罚为consequence，停考期间入time_scope。 |
| 66 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a38-p0-root-91` | corrected | high | 第三十八条责任主体是省考委或其所在单位，不是工作人员；三类违法行为应并入条件并扩展引文，取消资格或行政处分为法律后果。 |
| 67 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a38-p1-一-92` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a38-p0-root-91。第三十八条该项只是责任触发行为，不是独立处罚规范；拒绝并合并入a38-p0-root-91。 |
| 68 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a38-p2-二-93` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a38-p0-root-91。第三十八条该项只是责任触发行为，不是独立处罚规范；拒绝并合并入a38-p0-root-91。 |
| 69 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a38-p3-三-94` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a38-p0-root-91。第三十八条该项只是责任触发行为，不是独立处罚规范；拒绝并合并入a38-p0-root-91。 |
| 70 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a39-p0-root-95` | corrected | high | 第三十九条追究责任主体是公安机关或司法机关，不是个人；三类破坏行为应并入条件并扩展引文，依法追究责任为consequence。 |
| 71 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a39-p1-一-96` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a39-p0-root-95。第三十九条该项只是追究法律责任的触发情形，不是独立责任规范；拒绝并合并入a39-p0-root-95。 |
| 72 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a39-p2-二-97` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a39-p0-root-95。第三十九条该项只是追究法律责任的触发情形，不是独立责任规范；拒绝并合并入a39-p0-root-95。 |
| 73 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a39-p3-三-98` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f415d64e5236d-a39-p0-root-95。第三十九条该项只是追究法律责任的触发情形，不是独立责任规范；拒绝并合并入a39-p0-root-95。 |
| 74 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a40-p0-root-99` | corrected | high | 第四十条首句主体是国家教育委员会而非国家；制定实施细则是义务，action去除条号并保留根据本条例。 |
| 75 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a40-p1-root-100` | corrected | high | 第四十条第二款权限主体和动作基本正确；但根据条例和实施细则应列为条件，不能完全留空。 |
| 76 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a41-p0-root-101` | corrected | high | 第四十一条解释主体是国家教育委员会而非国家；负责解释是职权义务，action去除条号。 |
| 77 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a42-p0-root-102` | corrected | high | 第四十二条首句是施行时间法律效果，不是other；action去除条号，发布之日起入time_scope，stage=general。 |
| 78 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a42-p1-root-103` | corrected | high | 第四十二条第二款是两份旧文件同时废止的法律效果；国务院是旧文件发布者而非本条行为主体，stage=service错误，应改general并明确施行时点。 |
| 79 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a1-p0-root-1` | confirmed_correct | high | 第一条纳税义务主体、开发应税资源条件、依照本法缴纳资源税动作、execution阶段、空例外和引文均正确；quote与normalized及inventory span一致。 |
| 80 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a1-p1-root-2` | corrected | high | 第一条第二款是应税资源范围的定义/确定规则，主体不是纳税人；原execution阶段不准确，整句不应重复入conditions。 |
| 81 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a2-p0-root-3` | corrected | high | 第二条首句是税目税率适用规则；按纳税义务上下文主体为纳税人，action去除条号并保留依照税目税率表，stage=execution。 |
| 82 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a2-p1-root-4` | corrected | high | 第二条第二款是幅度税率确定与备案程序；原仅标省级政府不完整，应同时体现同级人大决定及全国人大常委会和国务院备案，条件只保留幅度税率。 |
| 83 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a2-p1-root-5` | corrected | high | 第二条第三款主体和动作正确，但stage=execution不如general贴合税率确定规则；条件已准确，去条号影响不存在。 |
| 84 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a3-p0-root-6` | corrected | high | 第三条首句是计征方式适用规则；主体按纳税义务上下文为纳税人，action去除条号，阶段应为execution。 |
| 85 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a3-p1-root-7` | corrected | high | 第三条第二款“可以选择”修饰税目表规定的计征方式，不是省级机关的权限；主规范是提出、决定和备案程序，原permission和未标明主体错误。 |
| 86 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a3-p2-root-8` | corrected | high | 第三条第三款第一句主体是纳税人；条件只保留实行从价计征，动作提取计算公式，不能继承计征方式选择程序。 |
| 87 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a3-p2-root-9` | corrected | high | 第三条第三款第二句与从价计征是并列替代规则，不应继承前句；条件只保留实行从量计征，主体为纳税人。 |
| 88 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a3-p3-root-10` | corrected | high | 第三条第四款是应税产品范围定义；定义全文不应重复入conditions，也不应继承从量计征公式，stage=general。 |
| 89 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a4-p0-root-11` | corrected | high | 第四条前句主体、义务和条件正确，但stage=general不如execution贴合纳税核算履行。 |
| 90 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a4-p0-root-12` | corrected | high | 第四条后句是未依法分别核算的法律后果，不是procedure；条件应只保留违法核算事实，动作是从高适用税率，并继承分别核算义务。 |
| 91 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a5-p0-root-13` | corrected | high | 第五条主义务主体和动作正确；应将但书“自用于连续生产应税产品”完整纳入exceptions，扩展引文至含但书的完整条文，避免例外孤立。 |
| 92 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a5-p0-root-14` | corrected | high | 第五条但书是自用于连续生产应税产品的免税例外，不是与主义务并列的普通other；条件应去“但是”并保留连续生产，priority=exception并继承主义务。 |
| 93 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p0-root-15` | corrected | high | 第六条首段是两类法定免税情形；原other、未标明主体和“有下列情形之一”残条件应改为纳税人免税效果，并扩展引文、并入两项条件。 |
| 94 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p1-一-16` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p0-root-15。第六条第（一）项只是免税适用情形，不是独立规范；拒绝并合并入a6-p0-root-15。 |
| 95 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p2-二-17` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p0-root-15。第六条第（二）项只是免税适用情形，企业是条件中的主体而非独立义务主体；拒绝并合并入a6-p0-root-15。 |
| 96 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p3-root-18` | corrected | high | 第六条第二段是四类法定减征规则；原other、企业主体和“有下列情形之一”残条件应改为纳税人减征效果，四项比例完整并入条件并扩展引文。 |
| 97 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p4-一-19` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p3-root-18。第六条该项只是特定减征比例适用情形，不是独立于减征主干的规范；拒绝并合并入a6-p3-root-18。 |
| 98 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p5-二-20` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p3-root-18。第六条该项只是特定减征比例适用情形，不是独立于减征主干的规范；拒绝并合并入a6-p3-root-18。 |
| 99 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p6-三-21` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p3-root-18。第六条该项只是特定减征比例适用情形，不是独立于减征主干的规范；拒绝并合并入a6-p3-root-18。 |
| 100 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p7-四-22` | rejected | high | 合并目标：external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p3-root-18。第六条该项只是特定减征比例适用情形，不是独立于减征主干的规范；拒绝并合并入a6-p3-root-18。 |

## 五、官方文本来源

- 高等教育自学考试暂行条例：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f415d64e5236d
- 中华人民共和国资源税法：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f4635be1b2873
