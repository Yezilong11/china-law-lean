# norm-c157 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c157.jsonl](<reviews/round2/norm-review/slices-compact/norm-c157.jsonl>) 全部 **100** 个实例，norm_id 尾号 **146—245**，覆盖《中华人民共和国澳门特别行政区基本法》第 **56—90** 条中本切片所含全部分句、款项和枚举项。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5d0280195.json](<data/normalized/external-audit-2c909fdd678bf17901678bf5d0280195.json>)；逐条程序校验确认 **100/100 quote 与对应条文连续原文逐字一致，且与 inventory span 一致**，因此所有 `corrected_quote` 均为 `null`。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`；100/100 norm_id 唯一匹配，compact 切片与 inventory 的 template、applicability、span、inherited_from、table 一致（conditions/exceptions 的存储形式不同）。本片100条均为 `region=main`、`table={}`。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法和立法法第111条，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、权限不得误作义务、枚举项不得错误串联”的口径。skipped-fragments 所列澳门基本法问题集中于附件三第144/145条及表格误命中，本片56—90条均为正文，无附件或表格恢复问题。
- 官方法源：国家法律法规数据库 [《中华人民共和国澳门特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5d0280195>)，URL 取自 normalized 元数据，未猜造。
- 总体结论：**confirmed_correct 0，corrected 95，rejected 5，needs_legal_review 0**。置信度 **high 97，medium 3，low 0**。全部100条已覆盖。

## 二、判定口径

1. **模态**：机构定位、资格配置与组织规模用 `other`；职权及组织程序用 `procedure`；“须/必须/应”用 `duty`；“可”用 `permission`；“有权”用 `right`；“不得”用 `prohibition`；任期、人数、资格丧失、制度保留等法律效果用 `effect`；言论、逮捕、履职豁免用 `liability`。
2. **主体**：只把实际义务、权限、权利、程序或法律效果承受主体写入 `actor_role`。法律文件、行政法规、组织、公民泛称不得替代机关或职位主体；省略主体仅在上下文可靠时继承。
3. **动作**：`action_key` 去除条号、项号、主体尾巴和连接词残片，保留可验证行为及对象；`action_text` 保留当前库存的完整原文引文。
4. **条件与继承**：真实触发要件和资格条件分列；“下列”不作为条件。职权列表项直接继承条主干，不在枚举项之间串联。但书和排除情形完整进入 `exceptions`，主规则 `priority` 一般为空。
5. **时间与阶段**：任职十五年、监禁三十日、缺席次数等是资格/刑罚/次数阈值，不是 `time_scope`；任期、会议频率、就任时、解散后九十日等进入 `time_scope`。任命、选举、通过、签署、资格丧失归 `decision`；决定前征询、议案提出前同意归 `pre_decision`；调查归 `investigation`；上诉和审判归 `review`；报全国人大常委会备案归 `record_review`；一般机构配置归 `general`。
6. **拆分/合并/拒绝**：第八十一条五个枚举项均是纯触发条件，拒绝独立成例并并入root-216；第八十九条第二款同span的两项禁止行为保留分例。root-172和root-245含复合义务/程序，受现有实例身份限制单行完整保留，并在证据中注明工程上可继续拆分。
7. **quote/table**：100/100引文准确，全部 `table={}` 且正确；无 `corrected_quote` 非空行。

## 三、裁决与字段统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 95 |
| rejected | 5 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **97**，medium **3**，low **0**。

修正后模态分布（仅95条 corrected）：duty=12、effect=5、liability=3、other=26、permission=9、procedure=36、prohibition=2、right=2。

修正后阶段分布（仅95条 corrected）：decision=14、execution=1、general=69、investigation=3、pre_decision=2、record_review=2、review=4。

| 字段 | 修正实例数 | 主要问题 |
|---|---:|---|
| conditions | 79 | “下列”占位、整句自指、资格/触发条件缺失或错承 |
| actor_role | 95 | 未标明、法律/组织/行政法规/公民泛称替代实际主体 |
| action_key | 92 | 条号/项号、条件整句、对象缺失或连接词残片 |
| inherited_from | 33 | 错误跨句继承、列表主干依赖遗漏 |
| stage | 35 | general/execution与decision/pre_decision/review/record_review混用 |
| modality | 50 | other/procedure/duty/permission/effect/liability等情态不精确 |
| time_scope | 14 | 期限、频率、时点遗漏；实体阈值误作期间 |
| exceptions | 6 | 但书仅剩“除外”或剩余规则误入例外 |
| priority | 4 | 主规则误标exception |
| consequence | 8 | 独立工作、生效、记录在案、豁免等结果未分离 |
| quote | 0 | 100/100逐字准确 |
| table | 0 | 全部为空且正确 |

### 3.1 拒绝（5条）

- `external-audit-2c909fdd678bf17901678bf5d0280195-a81-p1-一-217` 至 `...-a81-p5-五-221`：均为第八十一条“丧失立法会议员资格”的触发情形，不是独立行为规范；已并入root-216的conditions。原 `other/prohibition`、`execution`、`time_scope=三十日` 等均不能成立。

## 四、关键法律裁决

1. **机构定位与资格**：第56—68、72、82—86、88—90条的机构性质、任职资格和组织规模按 `other/general` 处理；十五年以上通常居住是资格条件，不是规范期间。
2. **权限与义务**：第57、66、71、74、75、85、87条中的“可”恢复为 `permission`；第58、63、65、68、75、78、87、88条的“须/必须/应”恢复为相应义务或程序。
3. **列表继承**：第64条166—171、第65条173—174、第71条184—193、第74条200—205均直接继承各自条主干，不在枚举项之间串联。
4. **第八十一条合并**：root-216承载“有第（一）至（五）项情况之一，经立法会决定，即丧失资格”的完整法律效果；217—221拒绝独立成例。连续五次/间断十五次是次数阈值，监禁三十日是刑罚阈值。
5. **司法与检察**：第83、89、90条的独立原则主体分别为法院、法官、检察院；第87、88条任命和免职报全国人大常委会备案的阶段必须为 `record_review`。
6. **同span分例**：第89条第二款root-242与root-243分别禁止兼任公职/私人职务和在政治性团体任职，两项独立禁止均保留。
7. **复合规则**：root-172保留政府遵守法律、对立法会负责与执行法律的首项复合义务；root-245保留检察长资格、提名与任命的复合程序。二者置信度为medium，建议后续工程按主体/动作继续拆分。

## 五、拆分、合并与拒绝结论

- **拒绝并合并**：217—221→216。五个枚举项只提供适用条件，不产生独立动作。
- **保留同span分例**：242/243。同一原文句包含两项独立禁止，动作和规范身份不同。
- **保留列表主干**：165、183、199及165→166—171、183→184—193、199→200—205。列表项直接继承主干。
- **复合程序单行保留**：172、245。受100个输入实例身份约束，在一行内完整保留，并标记medium。
- **quote不窄化**：所有保留实例的引文均与normalized/inventory一致；合并条件通过各条件对象自身的scope指向217—221，无需改写quote。

## 六、工程修复与回归断言

1. 第56—90条不得把“法律”“组织”“行政法规”“公民”等对象或泛称当作实际行为主体。
2. 第64、71、74条职权枚举项必须直接继承条主干，action_key不得含条号、项号或“下列”。
3. 第81条只保留资格丧失效果主干；217—221不得作为独立规范，也不得把三十日写入time_scope。
4. 第87条第三款、第88条第三款备案实例stage必须为record_review，主体为行政长官。
5. 第89条第二款两项禁止必须保留两个实例，actor均为法官，action_key不得以“也”结尾。
6. 所有corrected_template的scope必须使用当前inventory span；列表项scope格式为`#条/p款/项:start-end`，无列表项为`#条/p款/root:start-end`。

## 七、逐条覆盖索引

下表列出全部100条；完整修正模板、适用条件、例外、继承、证据和官方链接见 [norm-c157.jsonl](<reviews/round2/norm-review/results/norm-c157.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 模态 | 主体 | 阶段 | action_key | 置信度 |
|---:|---|---|---|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf5d0280195-a56-p0-root-146` | 56/p0 | corrected | other | 澳门特别行政区行政会 | general | 协助行政长官决策 | high |
| 2 | `external-audit-2c909fdd678bf17901678bf5d0280195-a57-p0-root-147` | 57/p0 | corrected | procedure | 行政长官 | decision | 从政府主要官员、立法会议员和社会人士中委任行政会委员并决定其任免 | high |
| 3 | `external-audit-2c909fdd678bf17901678bf5d0280195-a57-p0-root-148` | 57/p0 | corrected | effect | 行政会委员 | general | 任期不超过委任他的行政长官的任期 | high |
| 4 | `external-audit-2c909fdd678bf17901678bf5d0280195-a57-p1-root-149` | 57/p1 | corrected | other | 澳门特别行政区行政会委员 | general | 由澳门特别行政区永久性居民中的中国公民担任 | high |
| 5 | `external-audit-2c909fdd678bf17901678bf5d0280195-a57-p2-root-150` | 57/p2 | corrected | other | 澳门特别行政区行政会 | general | 委员人数为七至十一人 | high |
| 6 | `external-audit-2c909fdd678bf17901678bf5d0280195-a57-p2-root-151` | 57/p2 | corrected | permission | 行政长官 | general | 邀请有关人士列席行政会会议 | high |
| 7 | `external-audit-2c909fdd678bf17901678bf5d0280195-a58-p0-root-152` | 58/p0 | corrected | procedure | 行政长官 | general | 主持澳门特别行政区行政会 | high |
| 8 | `external-audit-2c909fdd678bf17901678bf5d0280195-a58-p0-root-153` | 58/p0 | corrected | duty | 澳门特别行政区行政会 | general | 举行会议 | high |
| 9 | `external-audit-2c909fdd678bf17901678bf5d0280195-a58-p0-root-154` | 58/p0 | corrected | duty | 行政长官 | pre_decision | 征询行政会的意见 | high |
| 10 | `external-audit-2c909fdd678bf17901678bf5d0280195-a58-p1-root-155` | 58/p1 | corrected | duty | 行政长官 | decision | 将不采纳行政会多数委员意见的具体理由记录在案 | high |
| 11 | `external-audit-2c909fdd678bf17901678bf5d0280195-a59-p0-root-156` | 59/p0 | corrected | other | 澳门特别行政区 | general | 设立廉政公署 | high |
| 12 | `external-audit-2c909fdd678bf17901678bf5d0280195-a59-p0-root-157` | 59/p0 | corrected | other | 廉政专员 | general | 对行政长官负责 | high |
| 13 | `external-audit-2c909fdd678bf17901678bf5d0280195-a60-p0-root-158` | 60/p0 | corrected | other | 澳门特别行政区 | general | 设立审计署 | high |
| 14 | `external-audit-2c909fdd678bf17901678bf5d0280195-a60-p0-root-159` | 60/p0 | corrected | other | 审计长 | general | 对行政长官负责 | high |
| 15 | `external-audit-2c909fdd678bf17901678bf5d0280195-a61-p0-root-160` | 61/p0 | corrected | other | 澳门特别行政区政府 | general | 作为澳门特别行政区的行政机关 | high |
| 16 | `external-audit-2c909fdd678bf17901678bf5d0280195-a62-p0-root-161` | 62/p0 | corrected | other | 澳门特别行政区政府 | general | 由澳门特别行政区行政长官担任首长 | high |
| 17 | `external-audit-2c909fdd678bf17901678bf5d0280195-a62-p0-root-162` | 62/p0 | corrected | other | 澳门特别行政区政府 | general | 设司、局、厅、处 | high |
| 18 | `external-audit-2c909fdd678bf17901678bf5d0280195-a63-p0-root-163` | 63/p0 | corrected | other | 澳门特别行政区政府的主要官员 | general | 由在澳门通常居住连续满十五年的澳门特别行政区永久性居民中的中国公民担任 | high |
| 19 | `external-audit-2c909fdd678bf17901678bf5d0280195-a63-p1-root-164` | 63/p1 | corrected | duty | 澳门特别行政区主要官员 | decision | 向澳门特别行政区终审法院院长申报财产 | high |
| 20 | `external-audit-2c909fdd678bf17901678bf5d0280195-a64-p0-root-165` | 64/p0 | corrected | procedure | 澳门特别行政区政府 | general | 行使下列职权 | high |
| 21 | `external-audit-2c909fdd678bf17901678bf5d0280195-a64-p1-一-166` | 64/p1/一 | corrected | procedure | 澳门特别行政区政府 | general | 制定并执行政策 | high |
| 22 | `external-audit-2c909fdd678bf17901678bf5d0280195-a64-p2-二-167` | 64/p2/二 | corrected | procedure | 澳门特别行政区政府 | general | 管理各项行政事务 | high |
| 23 | `external-audit-2c909fdd678bf17901678bf5d0280195-a64-p3-三-168` | 64/p3/三 | corrected | procedure | 澳门特别行政区政府 | general | 办理本法规定的中央人民政府授权的对外事务 | high |
| 24 | `external-audit-2c909fdd678bf17901678bf5d0280195-a64-p4-四-169` | 64/p4/四 | corrected | procedure | 澳门特别行政区政府 | general | 编制并提出财政预算、决算 | high |
| 25 | `external-audit-2c909fdd678bf17901678bf5d0280195-a64-p5-五-170` | 64/p5/五 | corrected | procedure | 澳门特别行政区政府 | general | 提出法案、议案，草拟行政法规 | high |
| 26 | `external-audit-2c909fdd678bf17901678bf5d0280195-a64-p6-六-171` | 64/p6/六 | corrected | procedure | 澳门特别行政区政府 | general | 委派官员列席立法会会议听取意见或代表政府发言 | high |
| 27 | `external-audit-2c909fdd678bf17901678bf5d0280195-a65-p0-root-172` | 65/p0 | corrected | duty | 澳门特别行政区政府 | execution | 遵守法律、对澳门特别行政区立法会负责并执行立法会通过并已生效的法律 | medium |
| 28 | `external-audit-2c909fdd678bf17901678bf5d0280195-a65-p0-root-173` | 65/p0 | corrected | duty | 澳门特别行政区政府 | general | 向立法会作施政报告 | high |
| 29 | `external-audit-2c909fdd678bf17901678bf5d0280195-a65-p0-root-174` | 65/p0 | corrected | duty | 澳门特别行政区政府 | general | 答复立法会议员的质询 | high |
| 30 | `external-audit-2c909fdd678bf17901678bf5d0280195-a66-p0-root-175` | 66/p0 | corrected | permission | 澳门特别行政区行政机关 | general | 设立咨询组织 | high |
| 31 | `external-audit-2c909fdd678bf17901678bf5d0280195-a67-p0-root-176` | 67/p0 | corrected | other | 澳门特别行政区立法会 | general | 作为澳门特别行政区的立法机关 | high |
| 32 | `external-audit-2c909fdd678bf17901678bf5d0280195-a68-p0-root-177` | 68/p0 | corrected | other | 澳门特别行政区立法会议员 | general | 由澳门特别行政区永久性居民担任 | high |
| 33 | `external-audit-2c909fdd678bf17901678bf5d0280195-a68-p1-root-178` | 68/p1 | corrected | procedure | 澳门特别行政区立法会 | general | 通过选举产生多数议员 | high |
| 34 | `external-audit-2c909fdd678bf17901678bf5d0280195-a68-p2-root-179` | 68/p2 | corrected | other | 澳门特别行政区立法会 | general | 依照附件二《澳门特别行政区立法会的产生办法》产生 | high |
| 35 | `external-audit-2c909fdd678bf17901678bf5d0280195-a68-p3-root-180` | 68/p3 | corrected | duty | 澳门特别行政区立法会议员 | decision | 依法申报经济状况 | high |
| 36 | `external-audit-2c909fdd678bf17901678bf5d0280195-a69-p0-root-181` | 69/p0 | corrected | effect | 澳门特别行政区立法会 | general | 每届任期四年 | high |
| 37 | `external-audit-2c909fdd678bf17901678bf5d0280195-a70-p0-root-182` | 70/p0 | corrected | duty | 澳门特别行政区立法会 | general | 依照本法第六十八条的规定重新产生 | high |
| 38 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p0-root-183` | 71/p0 | corrected | procedure | 澳门特别行政区立法会 | general | 行使下列职权 | high |
| 39 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p1-一-184` | 71/p1/一 | corrected | procedure | 澳门特别行政区立法会 | general | 依照本法规定和法定程序制定、修改、暂停实施和废除法律 | high |
| 40 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p2-二-185` | 71/p2/二 | corrected | procedure | 澳门特别行政区立法会 | general | 审核、通过政府提出的财政预算案 | high |
| 41 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p2-二-186` | 71/p2/二 | corrected | procedure | 澳门特别行政区立法会 | general | 审议政府提出的预算执行情况报告 | high |
| 42 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p3-三-187` | 71/p3/三 | corrected | procedure | 澳门特别行政区立法会 | general | 根据政府提案决定税收并批准由政府承担的债务 | high |
| 43 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p4-四-188` | 71/p4/四 | corrected | procedure | 澳门特别行政区立法会 | general | 听取行政长官的施政报告并进行辩论 | high |
| 44 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p5-五-189` | 71/p5/五 | corrected | procedure | 澳门特别行政区立法会 | general | 就公共利益问题进行辩论 | high |
| 45 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p6-六-190` | 71/p6/六 | corrected | procedure | 澳门特别行政区立法会 | general | 接受澳门居民申诉并作出处理 | high |
| 46 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p7-七-191` | 71/p7/七 | corrected | permission | 澳门特别行政区立法会 | investigation | 委托终审法院院长组成独立的调查委员会进行调查 | high |
| 47 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p7-七-192` | 71/p7/七 | corrected | permission | 澳门特别行政区立法会 | investigation | 提出弹劾案并报请中央人民政府决定 | high |
| 48 | `external-audit-2c909fdd678bf17901678bf5d0280195-a71-p8-八-193` | 71/p8/八 | corrected | permission | 澳门特别行政区立法会 | investigation | 传召和要求有关人士作证和提供证据 | high |
| 49 | `external-audit-2c909fdd678bf17901678bf5d0280195-a72-p0-root-194` | 72/p0 | corrected | other | 澳门特别行政区立法会 | general | 设主席、副主席各一人 | high |
| 50 | `external-audit-2c909fdd678bf17901678bf5d0280195-a72-p0-root-195` | 72/p0 | corrected | procedure | 澳门特别行政区立法会议员 | general | 互选产生主席、副主席 | high |
| 51 | `external-audit-2c909fdd678bf17901678bf5d0280195-a72-p1-root-196` | 72/p1 | corrected | other | 澳门特别行政区立法会主席、副主席 | general | 由在澳门通常居住连续满十五年的澳门特别行政区永久性居民中的中国公民担任 | high |
| 52 | `external-audit-2c909fdd678bf17901678bf5d0280195-a73-p0-root-197` | 73/p0 | corrected | procedure | 澳门特别行政区立法会副主席 | general | 代理立法会主席 | high |
| 53 | `external-audit-2c909fdd678bf17901678bf5d0280195-a73-p1-root-198` | 73/p1 | corrected | procedure | 澳门特别行政区立法会 | decision | 另行选举主席或副主席 | high |
| 54 | `external-audit-2c909fdd678bf17901678bf5d0280195-a74-p0-root-199` | 74/p0 | corrected | procedure | 澳门特别行政区立法会主席 | general | 行使下列职权 | high |
| 55 | `external-audit-2c909fdd678bf17901678bf5d0280195-a74-p1-一-200` | 74/p1/一 | corrected | procedure | 澳门特别行政区立法会主席 | general | 主持会议 | high |
| 56 | `external-audit-2c909fdd678bf17901678bf5d0280195-a74-p2-二-201` | 74/p2/二 | corrected | procedure | 澳门特别行政区立法会主席 | general | 决定议程并应行政长官的要求将政府提出的议案优先列入议程 | high |
| 57 | `external-audit-2c909fdd678bf17901678bf5d0280195-a74-p3-三-202` | 74/p3/三 | corrected | procedure | 澳门特别行政区立法会主席 | general | 决定开会日期 | high |
| 58 | `external-audit-2c909fdd678bf17901678bf5d0280195-a74-p4-四-203` | 74/p4/四 | corrected | permission | 澳门特别行政区立法会主席 | general | 召开特别会议 | high |
| 59 | `external-audit-2c909fdd678bf17901678bf5d0280195-a74-p5-五-204` | 74/p5/五 | corrected | procedure | 澳门特别行政区立法会主席 | general | 召开紧急会议或应行政长官的要求召开紧急会议 | high |
| 60 | `external-audit-2c909fdd678bf17901678bf5d0280195-a74-p6-六-205` | 74/p6/六 | corrected | procedure | 澳门特别行政区立法会主席 | general | 行使立法会议事规则规定的其他职权 | high |
| 61 | `external-audit-2c909fdd678bf17901678bf5d0280195-a75-p0-root-206` | 75/p0 | corrected | procedure | 澳门特别行政区立法会议员 | general | 依照本法规定和法定程序提出议案 | high |
| 62 | `external-audit-2c909fdd678bf17901678bf5d0280195-a75-p0-root-207` | 75/p0 | corrected | permission | 澳门特别行政区立法会议员 | general | 个别或联名提出议案 | high |
| 63 | `external-audit-2c909fdd678bf17901678bf5d0280195-a75-p0-root-208` | 75/p0 | corrected | duty | 澳门特别行政区立法会议员 | pre_decision | 取得行政长官的书面同意 | high |
| 64 | `external-audit-2c909fdd678bf17901678bf5d0280195-a76-p0-root-209` | 76/p0 | corrected | right | 澳门特别行政区立法会议员 | general | 对政府的工作提出质询 | high |
| 65 | `external-audit-2c909fdd678bf17901678bf5d0280195-a77-p0-root-210` | 77/p0 | corrected | effect | 澳门特别行政区立法会 | general | 举行会议的法定人数为不少于全体议员的二分之一 | high |
| 66 | `external-audit-2c909fdd678bf17901678bf5d0280195-a77-p0-root-211` | 77/p0 | corrected | procedure | 澳门特别行政区立法会 | decision | 由全体议员过半数通过法案、议案 | high |
| 67 | `external-audit-2c909fdd678bf17901678bf5d0280195-a77-p1-root-212` | 77/p1 | corrected | procedure | 澳门特别行政区立法会 | general | 自行制定立法会议事规则 | high |
| 68 | `external-audit-2c909fdd678bf17901678bf5d0280195-a78-p0-root-213` | 78/p0 | corrected | procedure | 行政长官 | decision | 签署、公布立法会通过的法案 | high |
| 69 | `external-audit-2c909fdd678bf17901678bf5d0280195-a79-p0-root-214` | 79/p0 | corrected | liability | 澳门特别行政区立法会议员 | general | 在立法会会议上的发言和表决 | high |
| 70 | `external-audit-2c909fdd678bf17901678bf5d0280195-a80-p0-root-215` | 80/p0 | corrected | liability | 澳门特别行政区立法会议员 | general | 非经立法会许可不受逮捕 | high |
| 71 | `external-audit-2c909fdd678bf17901678bf5d0280195-a81-p0-root-216` | 81/p0 | corrected | effect | 澳门特别行政区立法会议员 | decision | 丧失立法会议员资格 | high |
| 72 | `external-audit-2c909fdd678bf17901678bf5d0280195-a81-p1-一-217` | 81/p1/一 | rejected | — | — | — | 并入root-216 | high |
| 73 | `external-audit-2c909fdd678bf17901678bf5d0280195-a81-p2-二-218` | 81/p2/二 | rejected | — | — | — | 并入root-216 | high |
| 74 | `external-audit-2c909fdd678bf17901678bf5d0280195-a81-p3-三-219` | 81/p3/三 | rejected | — | — | — | 并入root-216 | high |
| 75 | `external-audit-2c909fdd678bf17901678bf5d0280195-a81-p4-四-220` | 81/p4/四 | rejected | — | — | — | 并入root-216 | high |
| 76 | `external-audit-2c909fdd678bf17901678bf5d0280195-a81-p5-五-221` | 81/p5/五 | rejected | — | — | — | 并入root-216 | high |
| 77 | `external-audit-2c909fdd678bf17901678bf5d0280195-a82-p0-root-222` | 82/p0 | corrected | other | 澳门特别行政区法院 | general | 行使审判权 | high |
| 78 | `external-audit-2c909fdd678bf17901678bf5d0280195-a83-p0-root-223` | 83/p0 | corrected | other | 澳门特别行政区法院 | general | 独立进行审判，只服从法律，不受任何干涉 | high |
| 79 | `external-audit-2c909fdd678bf17901678bf5d0280195-a84-p0-root-224` | 84/p0 | corrected | other | 澳门特别行政区 | general | 设立初级法院、中级法院和终审法院 | high |
| 80 | `external-audit-2c909fdd678bf17901678bf5d0280195-a84-p1-root-225` | 84/p1 | corrected | other | 澳门特别行政区终审法院 | general | 行使澳门特别行政区终审权 | high |
| 81 | `external-audit-2c909fdd678bf17901678bf5d0280195-a84-p2-root-226` | 84/p2 | corrected | other | 澳门特别行政区法院 | general | 由法律规定组织、职权和运作 | high |
| 82 | `external-audit-2c909fdd678bf17901678bf5d0280195-a85-p0-root-227` | 85/p0 | corrected | permission | 澳门特别行政区初级法院 | general | 设立若干专门法庭 | high |
| 83 | `external-audit-2c909fdd678bf17901678bf5d0280195-a85-p1-root-228` | 85/p1 | corrected | effect | 原刑事起诉法庭 | general | 制度继续保留 | high |
| 84 | `external-audit-2c909fdd678bf17901678bf5d0280195-a86-p0-root-229` | 86/p0 | corrected | other | 澳门特别行政区 | general | 设立行政法院 | high |
| 85 | `external-audit-2c909fdd678bf17901678bf5d0280195-a86-p0-root-230` | 86/p0 | corrected | other | 行政法院 | review | 管辖行政诉讼和税务诉讼 | high |
| 86 | `external-audit-2c909fdd678bf17901678bf5d0280195-a86-p0-root-231` | 86/p0 | corrected | right | 不服行政法院裁决者 | review | 向中级法院上诉 | high |
| 87 | `external-audit-2c909fdd678bf17901678bf5d0280195-a87-p0-root-232` | 87/p0 | corrected | procedure | 行政长官 | decision | 任命澳门特别行政区各级法院的法官 | high |
| 88 | `external-audit-2c909fdd678bf17901678bf5d0280195-a87-p0-root-233` | 87/p0 | corrected | permission | 行政长官 | decision | 聘用符合标准的外籍法官 | medium |
| 89 | `external-audit-2c909fdd678bf17901678bf5d0280195-a87-p1-root-234` | 87/p1 | corrected | procedure | 行政长官 | decision | 根据审议庭的建议免职法官 | high |
| 90 | `external-audit-2c909fdd678bf17901678bf5d0280195-a87-p2-root-235` | 87/p2 | corrected | procedure | 行政长官 | decision | 根据审议委员会的建议决定终审法院法官的免职 | high |
| 91 | `external-audit-2c909fdd678bf17901678bf5d0280195-a87-p3-root-236` | 87/p3 | corrected | duty | 行政长官 | record_review | 将终审法院法官的任命和免职报全国人民代表大会常务委员会备案 | high |
| 92 | `external-audit-2c909fdd678bf17901678bf5d0280195-a88-p0-root-237` | 88/p0 | corrected | procedure | 行政长官 | decision | 从法官中选任澳门特别行政区各级法院的院长 | high |
| 93 | `external-audit-2c909fdd678bf17901678bf5d0280195-a88-p1-root-238` | 88/p1 | corrected | other | 终审法院院长 | general | 由澳门特别行政区永久性居民中的中国公民担任 | high |
| 94 | `external-audit-2c909fdd678bf17901678bf5d0280195-a88-p2-root-239` | 88/p2 | corrected | duty | 行政长官 | record_review | 将终审法院院长的任命和免职报全国人民代表大会常务委员会备案 | high |
| 95 | `external-audit-2c909fdd678bf17901678bf5d0280195-a89-p0-root-240` | 89/p0 | corrected | other | 澳门特别行政区法官 | review | 依法进行审判，不听从任何命令或指示 | high |
| 96 | `external-audit-2c909fdd678bf17901678bf5d0280195-a89-p1-root-241` | 89/p1 | corrected | liability | 澳门特别行政区法官 | review | 履行审判职责的行为 | high |
| 97 | `external-audit-2c909fdd678bf17901678bf5d0280195-a89-p2-root-242` | 89/p2 | corrected | prohibition | 澳门特别行政区法官 | general | 兼任其他公职或任何私人职务 | high |
| 98 | `external-audit-2c909fdd678bf17901678bf5d0280195-a89-p2-root-243` | 89/p2 | corrected | prohibition | 澳门特别行政区法官 | general | 在政治性团体中担任任何职务 | high |
| 99 | `external-audit-2c909fdd678bf17901678bf5d0280195-a90-p0-root-244` | 90/p0 | corrected | other | 澳门特别行政区检察院 | general | 独立行使法律赋予的检察职能，不受任何干涉 | high |
| 100 | `external-audit-2c909fdd678bf17901678bf5d0280195-a90-p1-root-245` | 90/p1 | corrected | procedure | 行政长官、中央人民政府 | decision | 提名并任命澳门特别行政区检察长 | medium |

## 八、完整性与非修改声明

- JSONL共 **100行**，norm_id与输入100个一一对应，唯一性校验通过；95条corrected均含完整 `corrected_template` 与 `corrected_applicability`，5条rejected的修正对象均为null。
- 程序校验：100/100引文与normalized及inventory一致；所有corrected的scope均存在于当前inventory；继承id均存在且无自引用；所有保留实例table均为空。
- 本轮仅写入 [norm-c157.jsonl](<reviews/round2/norm-review/results/norm-c157.jsonl>) 与本报告 [norm-c157.md](<reviews/round2/norm-review/results/norm-c157.md>)，未修改 inventory、黄金集、normalized、源码或 Lean 文件。
