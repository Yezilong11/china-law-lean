# norm-c230 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c230.jsonl](<reviews/round2/norm-review/slices-compact/norm-c230.jsonl>) 全部 **100** 个实例：`d1`《中国公民出国旅游管理办法》70条（第7—33条），`d2`《废弃电器电子产品回收处理管理条例》30条（第1—14条）。
- 原文依据：[中国公民出国旅游管理办法](<data/normalized/external-audit-ff8080816f3e9784016f424816c20464.json>)、[废弃电器电子产品回收处理管理条例](<data/normalized/external-audit-ff8080816f3e9784016f424f1b4a04d9.json>)。逐条核对条文全文上下文。
- 清单交叉核对：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、规范总数 **26,878**；`d1` 有90个规范、1个定义，`d2` 有67个规范、1个定义，两份文档 `skipped_fragments` 均为 **0**。100/100 `norm_id` 唯一匹配，100/100 `quote` 与 inventory `span.quote` 及 normalized 条文连续子串一致。
- 专家报告交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)/[major-defects.json](<reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告不直接覆盖本片文档，但本片重复出现其揭示的系统模式：对象/规范文本误作主体、动作残片、条件污染、自引用或跨款错误继承、列表项被误升格为独立规范。`skipped-fragments` 报告不涉及本片文档，本片也无需附件/表格恢复。
- 官方文本来源：[国家法律法规数据库 d1](<https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f424816c20464>)、[国家法律法规数据库 d2](<https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f424f1b4a04d9>)。URL 直接取自两份 normalized 文档的 `source.detail_url`。

判定口径：以“主体＋触发条件＋动作/法律效果＋阶段＋例外”为最小规则粒度。纯条件碎片、同span重复残片、无独立动作的列表触发项不独立成规范；复合句能在同一主体、同一阶段下表达的保留为一条，须跨模态或跨主体拆分的在 `evidence` 中明确记录。`corrected_inherited_from` 在 corrected 行记录语义 antecedent，在 rejected 行记录并入目标。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 91 | 91% |
| rejected | 9 | 9% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **87**，medium **13**，low **0**。

- 原引文 100/100 准确，故 `corrected_quote` 全部为 `null`；原 `table` 100/100 为空且正确。
- 本片没有 `confirmed_correct`：每个保留实例至少在主体、模态、动作、阶段、条件、例外、期间或继承之一需要修正。
- 本片没有 `needs_legal_review`：100条均可依仓库内官方文本确定法律含义；medium 仅表示省略主体或复合规范的建模口径需统一。

### 修正字段分布（仅统计 corrected，可多字段重叠）

| 字段 | 修正数 |
|---|---:|
| modality | 21 |
| actor_role | 77 |
| action_key | 60 |
| stage | 21 |
| conditions | 71 |
| exceptions | 1 |
| time_scope | 9 |
| inherited_from | 25 |

## 三、需工程修复清单

### P0：规范身份、主体与动作

1. **对象/规范文本误作主体**：`d1` 的国务院、部门、国家、组织、经营者等大量错标，应分别还原为组团社、旅游团队领队、旅游团队、旅游者、旅游行政部门、公安机关或具体主管部门；`d2` 的国务院、政府、生产者、机构、事业单位等亦需精确到条文中的实际主体。
2. **效果、职责、处罚与程序混同**：施行/废止改 `effect`；部门管理职责改 `duty`；行政处置和吊证、罚款改 `penalty`；资格审批改 `procedure/decision`；许可性暂停、暂扣保留 `permission`。
3. **动作残片/拼接**：清除条号、序号、主体尾巴、条件碎片和连接词残片；补足“提供信息”“要求境外接待社不得”“审批资格”“制定具体管理办法”等行为对象。
4. **重复/碎片拒绝**：`d1:a11-p3-root-34` 是条件碎片；`d1:a30-p0-root-82` 与root-81同span重复；`d2:a9-p0-root-17` 与root-16同span重复。
5. **列表项合并**：第25条六项不是独立规范，已并入 `d1:a25-p0-root-66` 的六项 conditions；root-67 在此基础上增加“情节严重”。

### P1：条件、例外、时间与继承

6. **条件去污染**：清除“国务院”“组团社”“领队”“生产者”等主体尾巴和处罚结果自身；补足“可能危及旅游者人身安全”“未要求境外接待社不得……”等真正触发要件。
7. **例外结构化**：`d2` 第2条“不包括产品维修、翻新以及经维修、翻新后作为旧货再使用”移入 `exceptions`，不再混在定义动作中。
8. **time_scope 完整化**：第33条施行/废止统一为“2002年7月1日起”；1997年日期是旧办法批准、发布 metadata。带团、出入境、出境前/后等时点从 conditions 移至 time_scope。
9. **inherited_from 清理/补全**：清除root-21以外的自引用、跨分支继承和错误主体继承；为省略主体的第14条第二款、第16条后续要求、第19条第二句、第29—31条加重档、`d2` 第7/10/12条后续句补全 antecedent。
10. **stage 修正**：一般服务、定义、目的、权利、责任、效果使用 `general`；资格审批使用 `decision`；基金缴纳和处罚使用 `execution`；删除把边防检查、旅游服务、合同内容误标 `investigation`/`execution` 的阶段。

## 四、拆分、合并与拒绝决定

| 涉及实例 | 处理 | 说明 |
|---|---|---|
| `d1:a7-p1-root-20/21` | 拆分保留 | root-20（不在本切片）承载填写《名单表》义务；root-21 仅承载审核后不得增添人员的禁止，并继承root-20。 |
| `d1:a11-p3-root-34/35/36` | 拒绝碎片、保留两项义务 | root-34 是触发条件碎片；root-35 为领队及时通知，root-36 为组团社立即备案。 |
| `d1:a16-p0-root-48—51` | 统一为direct duty | 同句“要求其不得”的直接义务主体是组团社及其领队，不把境外接待社另设为直接禁止主体。 |
| `d1:a25-p1-一-68` 至 `a25-p6-六-73` | 合并后拒绝独立项 | 六项均为暂停/取消资格的择一触发，并入root-66；root-67 继承root-66并增加情节严重。 |
| `d1:a27-p0-root-75` | 本行保留裁量权限 | “可以暂停”保留permission；同句强制责令改正和罚款应另立penalty实例。 |
| `d1:a29-p0-root-79/80` | 部分拆分 | root-79 仅承载领队导游证的裁量处置；root-80 的刑事责任与民事赔偿宜再拆，本行先完整保留复合后果。 |
| `d1:a30-p0-root-81/82/83` | 合并重复、保留加重档 | root-81 恢复完整处罚，root-82 拒绝并入root-81，root-83 为恶劣影响加重档。 |
| `d2:a7-p1-root-13/14` | 同主体复合职责 | root-13 承载预算管理和办法制订，root-14 承载听取意见；如后续细化，root-13可再拆为预算义务与规范制订义务。 |
| `d2:a9-p0-root-16/17` | 拒绝重复 | root-17 并入root-16，只保留一个完整进口禁止规范。 |

## 五、rejected 清单

| # | norm_id | 并入目标 | 理由 |
|---:|---|---|---|
| 1 | `external-audit-ff8080816f3e9784016f424816c20464-a11-p3-root-34` | `external-audit-ff8080816f3e9784016f424816c20464-a11-p3-root-35`, `external-audit-ff8080816f3e9784016f424816c20464-a11-p3-root-36` | 这是“因不可抗力或者其他特殊原因确需分团入境”的条件碎片，被误判为prohibition；同句实际由root-35的领队通知义务和root-36的组团社备案义务构成，本实例拒绝并并入二者。 |
| 2 | `external-audit-ff8080816f3e9784016f424816c20464-a25-p1-一-68` | `external-audit-ff8080816f3e9784016f424816c20464-a25-p0-root-66` | 第25条列表项“入境旅游业绩下降”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 3 | `external-audit-ff8080816f3e9784016f424816c20464-a25-p2-二-69` | `external-audit-ff8080816f3e9784016f424816c20464-a25-p0-root-66` | 第25条列表项“因自身原因，在1年内未能正常开展出国旅游业务”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 4 | `external-audit-ff8080816f3e9784016f424816c20464-a25-p3-三-70` | `external-audit-ff8080816f3e9784016f424816c20464-a25-p0-root-66` | 第25条列表项“因出国旅游服务质量问题被投诉并经查实”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 5 | `external-audit-ff8080816f3e9784016f424816c20464-a25-p4-四-71` | `external-audit-ff8080816f3e9784016f424816c20464-a25-p0-root-66` | 第25条列表项“有逃汇、非法套汇行为”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 6 | `external-audit-ff8080816f3e9784016f424816c20464-a25-p5-五-72` | `external-audit-ff8080816f3e9784016f424816c20464-a25-p0-root-66` | 第25条列表项“以旅游名义弄虚作假，骗取护照、签证等出入境证件或者送他人出境”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 7 | `external-audit-ff8080816f3e9784016f424816c20464-a25-p6-六-73` | `external-audit-ff8080816f3e9784016f424816c20464-a25-p0-root-66` | 第25条列表项“国务院旅游行政部门认定的影响中国公民出国旅游秩序的其他行为”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 8 | `external-audit-ff8080816f3e9784016f424816c20464-a30-p0-root-82` | `external-audit-ff8080816f3e9784016f424816c20464-a30-p0-root-81` | 与root-81同一引文、同一span、同一处罚后果，只是动作被切成另一残片；不存在独立禁止规范，拒绝并并入root-81。 |
| 9 | `external-audit-ff8080816f3e9784016f424f1b4a04d9-a9-p0-root-17` | `external-audit-ff8080816f3e9784016f424f1b4a04d9-a9-p0-root-16` | 与root-16同一引文、同一span、同一禁止规范，只是动作被截成“进口”；拒绝重复碎片并并入root-16。 |

## 六、逐条覆盖索引

> 完整 `corrected_template`、`corrected_applicability`、`corrected_inherited_from`、`evidence` 与 `official_url` 见 [norm-c230.jsonl](<reviews/round2/norm-review/results/norm-c230.jsonl>)。下表覆盖全部100条，顺序与输入一致。`d1`/`d2` 定义见第一节。

| # | norm_id（省略文档全名） | 条 | 裁决 | 置信度 | 关键处理 |
|---:|---|---:|---|---|---|
| 1 | `d1/a7-p1-root-21` | 7 | corrected | high | 原actor=国务院错误。本条实例只承载“经审核后的《名单表》不得增添人员”这一禁止；同句前半段填写义务由root-20承载，不应并入本禁止规范。 |
| 2 | `d1/a8-p0-root-22` | 8 | corrected | high | 这是《名单表》联次的法定定义，不是有关部门在调查阶段实施的行为；改为definition、未标明主体、general阶段，并删除条号。 |
| 3 | `d1/a8-p1-root-23` | 8 | corrected | high | 义务主体是组团社，不是部门；交表、查验、留存是旅游服务程序，不是investigation。时间点移入time_scope，条件仅保留“按照有关规定”。 |
| 4 | `d1/a8-p2-root-24` | 8 | corrected | high | 办理主体是旅游者个人，不是泛称个人；动作去除“由旅游者个人”主体拼接，阶段改为general。 |
| 5 | `d1/a9-p0-root-25` | 9 | corrected | high | 许可主体是条文明示的旅游者，原未标明；条件“持有有效普通护照”正确，动作和一般阶段可保留。 |
| 6 | `d1/a9-p0-root-26` | 9 | corrected | high | 义务主体是旅游者；这是root-25的替代情形而非继承其许可条件，清除跨分支继承，保留“没有有效普通护照”。 |
| 7 | `d1/a9-p1-root-27` | 9 | corrected | high | 义务主体是组团社；原文没有“没有有效普通护照”的限定，该条件系错误继承，应清除且不再继承root-26。 |
| 8 | `d1/a10-p0-root-28` | 10 | corrected | high | 义务主体是组团社，原未标明；动作、无条件、空例外及general阶段正确。 |
| 9 | `d1/a10-p1-root-29` | 10 | corrected | high | 义务主体是领队；root-28的安排义务不是本规范语义 antecedents，清除继承。“带团时”是适用时间，移入time_scope。 |
| 10 | `d1/a11-p0-root-30` | 11 | corrected | high | 义务主体是旅游团队，原未标明；动作完整，阶段general正确，无条件和例外。 |
| 11 | `d1/a11-p1-root-31` | 11 | corrected | high | 义务主体是旅游团队；接受边防检查不是调查阶段，改为general。时间点移入time_scope，无需继承root-30。 |
| 12 | `d1/a11-p1-root-32` | 11 | corrected | high | 许可主体是旅游团队，不是部门；批准机关只是条件中的批准主体。动作完整，阶段改为general。 |
| 13 | `d1/a11-p2-root-33` | 11 | corrected | high | 义务主体是组团社，不是部门；条件保留“已确定分团入境”，时间点单列，阶段改为general。 |
| 14 | `d1/a11-p3-root-34` | 11 | rejected | high | 这是“因不可抗力或者其他特殊原因确需分团入境”的条件碎片，被误判为prohibition；同句实际由root-35的领队通知义务和root-36的组团社备案义务构成，本实例拒绝并并入二者。 |
| 15 | `d1/a11-p3-root-35` | 11 | corrected | high | 义务主体是领队，不是部门；动作仅保留“及时通知组团社”，触发条件与出境后时点完整保留。 |
| 16 | `d1/a11-p3-root-36` | 11 | corrected | high | 义务主体是组团社，不是部门；动作保留“立即备案”，与领队通知义务并列，不互相继承。 |
| 17 | `d1/a12-p0-root-37` | 12 | corrected | high | 义务主体是组团社，原未标明；动作、一般阶段及空条件/例外均正确。 |
| 18 | `d1/a12-p1-root-38` | 12 | corrected | high | 义务主体是组团社；动作不应只余“真实可靠”，需补“提供出国旅游服务信息”。原自引用和跨分支继承全部清除。 |
| 19 | `d1/a12-p1-root-39` | 12 | corrected | high | 禁止主体是组团社；动作去掉误拼的“报价”，条件保留服务信息提供语境，清除自引用和跨分支继承。 |
| 20 | `d1/a12-p1-root-40` | 12 | corrected | high | 禁止主体是组团社；动作限于“低于成本报价”，条件改为报价语境，清除自引用和跨分支继承。 |
| 21 | `d1/a13-p0-root-41` | 13 | corrected | high | 义务主体是组团社，原未标明；动作及“经营出国旅游业务”条件正确。 |
| 22 | `d1/a13-p1-root-42` | 13 | corrected | medium | 合同必备内容对缔约双方均有约束，主体补为组团社和旅游者；条件只保留订立书面旅游合同，并继承root-41的缔约语境。 |
| 23 | `d1/a13-p1-root-43` | 13 | corrected | medium | 这是双方各持一份的义务，不是other；主体补为组团社和旅游者，条件清空，继承缔约规范root-41而非必备内容规范root-42。 |
| 24 | `d1/a14-p0-root-44` | 14 | corrected | high | 义务主体是组团社，原未标明；动作已完整包含合同约定条件，conditions无需重复。 |
| 25 | `d1/a14-p1-root-45` | 14 | corrected | high | 义务主体是组团社；这是独立服务安全义务，无需继承root-44，动作和一般阶段正确。 |
| 26 | `d1/a14-p1-root-46` | 14 | corrected | high | 义务主体由同款前句承接为组团社；条件补“可能危及旅游者人身安全”，继承root-45以补足省略主体。 |
| 27 | `d1/a15-p0-root-47` | 15 | corrected | high | 义务主体是组团社，不是“组织”；动作补足选择、订立书面合同和委托接待的完整顺序，保留组织出国旅游条件。 |
| 28 | `d1/a16-p0-root-48` | 16 | corrected | high | 义务主体是组团社及其旅游团队领队；动作删除尾部“并要求其”残片，清除自引用。 |
| 29 | `d1/a16-p0-root-49` | 16 | corrected | medium | 本条直接命令的是组团社及领队“要求境外接待社不得”，不是对境外接待社另设独立禁止；改为duty并继承root-48的共同主体。 |
| 30 | `d1/a16-p0-root-50` | 16 | corrected | medium | 同句“不得”受“要求其”支配，直接义务主体仍是组团社及其领队；改为duty，动作补足“要求境外接待社不得”。 |
| 31 | `d1/a16-p0-root-51` | 16 | corrected | medium | 直接义务主体是组团社及其旅游团队领队，不是“组织”；改为duty并继承root-48的共同主体。 |
| 32 | `d1/a16-p1-root-52` | 16 | corrected | high | 义务主体是组团社及其旅游团队领队；条件保留违反前款要求，继承root-48至root-51作为被违反的要求，而非空泛general。 |
| 33 | `d1/a17-p0-root-53` | 17 | corrected | high | 义务主体是旅游团队领队；动作完整保留介绍与尊重两项义务，无条件和例外。 |
| 34 | `d1/a18-p0-root-54` | 18 | corrected | high | 义务主体是旅游团队领队；原条件只有过程语境，需补“可能危及旅游者人身安全”，过程时间移入time_scope。 |
| 35 | `d1/a19-p0-root-55` | 19 | corrected | high | 义务主体是旅游团队领队；条件去除主体尾巴，保留境外特殊困难和安全问题触发语境。 |
| 36 | `d1/a19-p0-root-56` | 19 | corrected | high | 义务主体是组团社，不是未标明；条件错误承接种“领队”，应恢复为root-55的同一事件并继承该触发语境。 |
| 37 | `d1/a20-p0-root-57` | 20 | corrected | high | 禁止主体是旅游团队领队，原未标明；动作完整，阶段general正确。 |
| 38 | `d1/a20-p0-root-58` | 20 | corrected | high | 禁止主体是旅游团队领队，不是经营者；动作完整，空条件/例外及general阶段正确。 |
| 39 | `d1/a21-p0-root-59` | 21 | corrected | high | 义务主体是旅游者；动作完整保留守法、尊重风俗和服从管理三项内容。 |
| 40 | `d1/a22-p0-root-60` | 22 | corrected | high | 禁止主体是旅游者；动作删除重复主体“旅游者”，保留完整禁止行为。 |
| 41 | `d1/a22-p1-root-61` | 22 | corrected | high | 义务主体是旅游团队领队；动作删除误拼的“组团社”尾巴，条件保留滞留不归，并继承root-60的触发语境。 |
| 42 | `d1/a22-p1-root-62` | 22 | corrected | high | 义务主体是组团社，不是国家；条件恢复为旅游者滞留不归，不再混入领队主体。 |
| 43 | `d1/a22-p1-root-63` | 22 | corrected | high | “有义务”表明modality=duty，主体是组团社而非有关部门；动作仅保留“予以协助”，条件保留有关部门处理事项时。 |
| 44 | `d1/a23-p0-root-64` | 23 | corrected | high | 权利主体是旅游者，原未标明；条件保留被投诉违法行为，动作和一般阶段正确。 |
| 45 | `d1/a24-p0-root-65` | 24 | corrected | high | 责任主体是组团社；动作键纳入违约与损害触发，条件删除重复整句和主体尾巴。民事赔偿阶段宜为general而非含制裁意味的execution。 |
| 46 | `d1/a25-p0-root-66` | 25 | corrected | high | 暂停经营是旅游行政部门的许可性制裁权；原“有下列情形之一”空转，现将root-68至root-73六项完整并入条件，阶段改为execution。 |
| 47 | `d1/a25-p0-root-67` | 25 | corrected | high | “情节严重的，取消”是加重处罚而非other；主体是旅游行政部门，条件须同时满足列举情形与情节严重，并继承root-66。 |
| 48 | `d1/a25-p1-一-68` | 25 | rejected | high | 第25条列表项“入境旅游业绩下降”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 49 | `d1/a25-p2-二-69` | 25 | rejected | high | 第25条列表项“因自身原因，在1年内未能正常开展出国旅游业务”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 50 | `d1/a25-p3-三-70` | 25 | rejected | high | 第25条列表项“因出国旅游服务质量问题被投诉并经查实”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 51 | `d1/a25-p4-四-71` | 25 | rejected | high | 第25条列表项“有逃汇、非法套汇行为”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 52 | `d1/a25-p5-五-72` | 25 | rejected | high | 第25条列表项“以旅游名义弄虚作假，骗取护照、签证等出入境证件或者送他人出境”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 53 | `d1/a25-p6-六-73` | 25 | rejected | high | 第25条列表项“国务院旅游行政部门认定的影响中国公民出国旅游秩序的其他行为”只是暂停/取消资格的触发情形，没有独立动作或后果；拒绝独立成例并并入root-66的conditions。 |
| 54 | `d1/a26-p0-root-74` | 26 | corrected | high | 这是旅游行政部门对违法经营者的处罚，主体不是个人；动作去条号并分离处罚后果，条件保留未经批准及变相经营行为，阶段execution。 |
| 55 | `d1/a27-p0-root-75` | 27 | corrected | medium | 本实例只承载“可以暂停”的裁量权限；条件删除同句强制改正和罚款后果。责令改正及罚款应另立penalty实例，阶段execution。 |
| 56 | `d1/a27-p0-root-76` | 27 | corrected | high | “多次不安排”导致取消资格是加重处罚，不是other；主体是旅游行政部门，条件保留多次不安排并继承root-75的基本违法语境。 |
| 57 | `d1/a28-p0-root-77` | 28 | corrected | high | 处罚主体是工商行政管理部门，不是泛称部门；modality应为penalty而非procedure，动作去条号，阶段改为execution。 |
| 58 | `d1/a29-p0-root-78` | 29 | corrected | high | 这是旅游行政部门的强制处罚，不是程序；动作去条号并分离后果，条件保留未说明警示或未采取措施的择一触发，阶段execution。 |
| 59 | `d1/a29-p0-root-79` | 29 | corrected | medium | 对领队导游证“可以暂扣直至吊销”是裁量权限；条件补基本违法与情节严重。组团社暂停资格并罚款应另列强制处罚，阶段execution。 |
| 60 | `d1/a29-p0-root-80` | 29 | corrected | medium | 责任主体是组团社或者旅游团队领队，不是部门；动作键纳入人身伤亡触发，条件清除处罚自身。刑事责任与民事赔偿宜再拆分，本行先完整保留复合后果。 |
| 61 | `d1/a30-p0-root-81` | 30 | corrected | high | 这是旅游行政部门对违反第16条的处罚，不是prohibition；本行恢复完整处罚规则，三项违法情形作为择一条件，root-82作为同句重复碎片拒绝。 |
| 62 | `d1/a30-p0-root-82` | 30 | rejected | high | 与root-81同一引文、同一span、同一处罚后果，只是动作被切成另一残片；不存在独立禁止规范，拒绝并并入root-81。 |
| 63 | `d1/a30-p0-root-83` | 30 | corrected | high | 这是造成恶劣影响后的加重处罚，主体是旅游行政部门而非“组织”；条件补 antecedent 违法与恶劣影响，继承root-81。 |
| 64 | `d1/a31-p0-root-84` | 31 | corrected | high | 处罚主体是旅游行政部门，不是经营者；动作去条号并分离后果，条件恢复第20条违法行为，阶段execution。 |
| 65 | `d1/a31-p0-root-85` | 31 | corrected | high | 情节严重时吊销导游证是加重处罚，不是other；主体是旅游行政部门，条件补基本违法并继承root-84。 |
| 66 | `d1/a32-p0-root-86` | 32 | corrected | high | 暂扣导游证是旅游行政部门的裁量权限；动作删除误拼的“对组团社”，条件补全滞留不归及不报告情形，阶段改为execution。 |
| 67 | `d1/a32-p0-root-87` | 32 | corrected | high | 暂停经营资格是旅游行政部门对组团社的裁量权限；条件与root-86相同，阶段改为execution，两者是并列制裁而非继承。 |
| 68 | `d1/a32-p1-root-88` | 32 | corrected | high | 这是公安机关对滞留不归被遣返旅游者的处罚，不是other；动作去主体拼接并分离后果，阶段execution，继承root-60的滞留语境。 |
| 69 | `d1/a33-p0-root-89` | 33 | corrected | high | 施行日期是法律效果，不是other；动作去条号，生效时间完整写入time_scope，不再拆成“2002年\|7月\|1日”。 |
| 70 | `d1/a33-p0-root-90` | 33 | corrected | high | 这是旧办法同时废止的法律效果，国务院是旧办法批准主体而非废止行为人；1997年日期只是旧办法 metadata，time_scope应为本办法施行日2002年7月1日。 |
| 71 | `d2/a1-p0-root-1` | 1 | corrected | high | 立法目的是purpose，但action_key不应是条号加整段；主体为制定该行政法规的国务院，动作限于“制定本条例”，目的与立法依据入conditions。 |
| 72 | `d2/a2-p0-root-2` | 2 | corrected | high | 定义主体保留未标明；动作去条号并概括处理活动范围，“不包括”的排除范围移入exceptions，conditions不再重复定义全文。 |
| 73 | `d2/a3-p0-root-3` | 3 | corrected | high | 这是适用范围规范，不是整句程序；动作限于“适用本条例”，条件保留列入《目录》的限定，阶段general。 |
| 74 | `d2/a3-p1-root-4` | 3 | corrected | high | 这是目录制订、调整及报批的法定职责，不是other；主体补全会同部门，动作去整句拼接，阶段general。 |
| 75 | `d2/a4-p0-root-5` | 4 | corrected | high | 主体是国务院生态环境主管部门及会同部门，不是泛称国务院；modality改为duty，动作去条号并完整保留拟策、协调实施和监督管理。 |
| 76 | `d2/a4-p0-root-6` | 4 | corrected | high | 主体精确为国务院商务主管部门；这是管理职责，modality=duty，动作去整句条件污染。 |
| 77 | `d2/a4-p0-root-7` | 4 | corrected | high | 主体是财政、市场监督管理、税务、海关等主管部门，不是泛称国务院；modality=duty，动作完整。 |
| 78 | `d2/a5-p0-root-8` | 5 | corrected | high | 制度宣示可保留other，但动作去除条号，conditions不再重复整句；主体国家与一般阶段正确。 |
| 79 | `d2/a6-p0-root-9` | 6 | corrected | high | 资格许可制度宣示可保留other；动作去条号，空条件/例外及一般阶段正确。 |
| 80 | `d2/a6-p0-root-10` | 6 | corrected | high | 审批主体是设区的市级人民政府生态环境主管部门，不是泛称政府；动作补足“审批”对象，资格审批阶段宜为decision并继承root-9制度语境。 |
| 81 | `d2/a7-p0-root-11` | 7 | corrected | high | 动作去条号并限于建立基金，基金用途入consequence；conditions不再重复整句，主体国家正确。 |
| 82 | `d2/a7-p0-root-12` | 7 | corrected | high | 义务主体遗漏进口电器电子产品收货人及其代理人；主体短语不应同时充当conditions，动作与execution阶段正确。 |
| 83 | `d2/a7-p1-root-13` | 7 | corrected | medium | 原生产者主体及条件是错误继承；本款主体是财政部门及会同部门，动作应恢复预算管理和办法制订两项内容，阶段改为general。若需更细粒度可拆为预算义务与规范制订义务。 |
| 84 | `d2/a7-p2-root-14` | 7 | corrected | medium | 听取意见的义务主体是前款规范制订机关，不是生产者；继承root-13补足省略主体，条件保留制订征收标准和补贴标准。 |
| 85 | `d2/a8-p0-root-15` | 8 | corrected | high | 鼓励支持政策可保留other；动作去条号并完整保留科研、标准、示范推广和应用，conditions清空。 |
| 86 | `d2/a9-p0-root-16` | 9 | corrected | high | “国家禁止进口”是物品属性，不是行为主体；条文未明示进口人，保留未标明。动作补足禁止对象，条件保留禁止进口属性。 |
| 87 | `d2/a9-p0-root-17` | 9 | rejected | high | 与root-16同一引文、同一span、同一禁止规范，只是动作被截成“进口”；拒绝重复碎片并并入root-16。 |
| 88 | `d2/a10-p0-root-18` | 10 | corrected | high | 义务主体遗漏收货人及其代理人；动作补足“使产品符合”并完整保留设计方案和材料要求，conditions不再重复主体。 |
| 89 | `d2/a10-p1-root-19` | 10 | corrected | high | 本款省略主体，应继承root-18的生产者、收货人及代理人；动作补“在电器电子产品上或者产品说明书中”，conditions清空。 |
| 90 | `d2/a11-p0-root-20` | 11 | corrected | high | 鼓励政策保留other；动作去条号并保留完整鼓励对象和回收方式，conditions清空。 |
| 91 | `d2/a11-p0-root-21` | 11 | corrected | high | 义务主体是销售者、维修机构、售后服务机构，不是泛称机构；主体短语从conditions移至actor_role，动作正确。 |
| 92 | `d2/a11-p1-root-22` | 11 | corrected | medium | 条文未明示承担交付/处理义务的具体主体，原actor=机构缺乏依据，改为未标明；动作补足处理对象，有条件解释为回收者，故置信度medium。 |
| 93 | `d2/a12-p0-root-23` | 12 | corrected | high | 模态和主体正确；conditions不应重复actor“废弃电器电子产品回收经营者”，动作及一般阶段完整。 |
| 94 | `d2/a12-p1-root-24` | 12 | corrected | high | 模态、主体和动作正确；条件保留回收经营者自行处理这一适用语境，不含结果自身。 |
| 95 | `d2/a12-p1-root-25` | 12 | corrected | high | 这是未取得资格时的替代义务；条件保留“未取得处理资格”，继承root-24的自行处理主规则以明确例外关系。 |
| 96 | `d2/a12-p2-root-26` | 12 | corrected | high | 模态、主体和条件正确；修复后销售属于一般市场经营合规，stage应由execution改为general，动作完整。 |
| 97 | `d2/a12-p2-root-27` | 12 | corrected | medium | 规范制订主体是国务院商务主管部门，不是泛称国务院；这是法定制订职责，动作补“具体管理办法”，阶段general并继承root-26的事项范围。 |
| 98 | `d2/a13-p0-root-28` | 13 | corrected | high | 主体包括机关、团体、企事业单位，不是仅事业单位；动作去条号并限于办理资产核销手续，条件保留交由有资格企业处理。 |
| 99 | `d2/a13-p1-root-29` | 13 | corrected | medium | “国家保密规定”是规范依据，不是行为主体；条文未明示处理人，保留未标明。动作补“处理”对象，条件仅保留涉及国家秘密。 |
| 100 | `d2/a14-p0-root-30` | 14 | corrected | high | 鼓励政策保留other；动作去条号并完整保留合作对象、长期合作关系和回收处理目的，conditions清空。 |

## 七、校验与限制

- JSONL 共100行，`norm_id` 100/100唯一且与输入顺序一致；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 91个 corrected 行的模板与 applicability 成对且字段完整；9个 rejected 行的修正对象为 null。所有非空继承目标均存在于 inventory，且无自引用。
- `corrected_template.id` 已按新模态、主体、阶段、条件、例外和原 span 重建，100/100唯一；conditions/exceptions 的 scope 指向实际来源实例。
- 本轮只复核分配的100个实例，不推断全库错误率；未修改 inventory、黄金集、源码或 Lean 文件。所有拆分建议均记录在 evidence/本报告，未直接向 inventory 写入新实例。
