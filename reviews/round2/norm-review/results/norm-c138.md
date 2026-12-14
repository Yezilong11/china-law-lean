# norm-c138 规范实例复核报告

复核对象：[norm-c138.jsonl](<reviews/round2/norm-review/slices-compact/norm-c138.jsonl>) 全部 **100** 个实例，均为 `criminal-procedure-law-2012`《中华人民共和国刑事诉讼法》第232—257条。

## 一、范围、依据与校验

- 原文依据：[criminal-procedure-law-2012.json](<data/normalized/criminal-procedure-law-2012.json#L3114-L3440>) 第232—257条。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 中100个同名实例的 template、applicability、span、inherited_from、table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项major针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments报告不涉及本片正文，100条均为 `region=main`、`table={}`。
- 100/100 `norm_id` 唯一且存在于inventory；100/100 quote与normalized条文连续子串及inventory span逐字一致，quote_sha256亦一致。因此所有 `corrected_quote=null`，无引文或表格元数据错误。
- 官方来源：国家法律法规数据库[《中华人民共和国刑事诉讼法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf73b09063b>)，URL取自normalized元数据（2026-12-11取得）。本复核以仓内2012年文本为准，不回填2018年修正内容。

## 二、判定口径

1. 职权配置用 `power`，义务用 `duty`，诉讼权利/权限用 `right`/`permission`，禁止用 `prohibition`，程序规则用 `procedure`，终审、核准等法律效果用 `effect`，生效裁判范围用 `definition`，违法后果用 `liability`。
2. 第232—247条属于第二审、死刑复核、审判监督程序，阶段为 `review`；第248—257条属于执行程序，阶段为 `execution`。第234条财物保管跨侦查、检察、审判，保留 `general`；第234条判决处理义务保留 `decision`。
3. `action_key` 去条号、项号、连接词残片和法律后果；完整原文保留在 `action_text`，刑事责任、处分、终审效果等进入 `consequence`。
4. 并列分项直接继承条主干，不串联上一项；同span但动作、主体或模态不同的分句保留为不同实例。
5. “除……以外”“但是不能……”“但是发现有……情形”等排除性限制进入 `exceptions` 并设置 `priority=exception`；普通条件留在 `conditions`。
6. 刑期、死缓“二年”、剩余刑期等是刑罚种类或适用条件，不作为规范适用 `time_scope`；真正审结、送达、报告、核查期间保留完整起算点。
7. 一行一个输入实例的约束下，跨主体复合规则以完整复合主体和动作承载，并在报告中列出工程拆分建议；未擅自增加或删除输出行。

## 三、总体统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 98 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **92**、medium **8**、low **0**。

修正后模态分布（含confirmed_correct行）：

| modality | 数量 |
|---|---:|
| definition | 4 |
| duty | 59 |
| effect | 1 |
| liability | 2 |
| permission | 13 |
| power | 4 |
| procedure | 11 |
| prohibition | 4 |
| right | 2 |

| 字段 | 修正实例数 |
|---|---:|
| modality | 30 |
| actor_role | 80 |
| action_key | 69 |
| consequence | 5 |
| stage | 51 |
| conditions | 97 |
| exceptions | 3 |
| time_scope | 16 |
| inherited_from | 47 |
| priority | 1 |

## 四、关键缺陷与修复

1. **主体错标**：第234条返还、处理、证据移送义务原标为个人，已改为三机关；第243条“法律”、第245条“人民法院派员出席”等主体错配已纠正；暂予监外执行各机关已分别明确。
2. **动作残片**：第234条“随案移送对不宜移送的”、第240条“讯问被告人辩护律师提出要求的”、第243条“对于原判决……”、第247条及第256条拼接残片均已重建。
3. **模态与效果**：第233条终审效果、第235—237条核准权、第241条申诉权、第242条再审分支、第248条生效裁判定义分别改为effect/power/right/duty/definition；第234条刑事责任与处分分离触发行为和后果。
4. **阶段**：第237—238条复核、第246—247条审判监督、第248—257条执行原execution/service/decision混用，已按程序语境统一；第234条执行处置与判决处理分开。
5. **条件与例外**：第240条听取意见条件、第242条五项再审条件、第247条延长期限条件、第251条停止执行但书、第254条保外就医禁止条件、第256条重新核查条件均已补齐；第234条返还被害人、第241条不停止执行进入exceptions，第251条但书以priority=exception标识而不再把动作自身列为exception。
6. **时间范围**：第237、248、250、253条中的“二年”是死缓刑期，已从time_scope清除；第247、251、253、256条审结、交付、送达、送交、核查期间保留完整起算点或“立即/及时”。
7. **继承关系**：第251条root-832原仅继承怀孕项，已改为继承但书及第一、二项；root-833补继承怀孕项；第254条无期徒刑权限直接指向第二项而非第三项；并列分项均直接继承主干。

## 五、拆分、合并与拒绝清单

| norm_id / 条文 | 处理 | 理由 |
|---|---|---|
| 全片 | rejected=0 | 100条均有独立规范价值；未发现同span同主体同模态同动作的重复实例。 |
| 第234条 root-773/root-774 | 保留两条 | 同span，但分别为实物随案移送与不宜移送时的证明文件移送，条件不同。 |
| 第240条 root-788/root-789 | 保留两条 | 同span，但讯问被告人与听取律师意见的条件、动作不同。 |
| 第243条 root-802/root-803 | 保留两条 | 同span，但组成合议庭重新审理义务与指令下级再审权限的模态不同。 |
| 第245条 root-807/root-808 | 保留两条 | 同span，但按第一审程序审判义务与上诉/抗诉权利主体不同。 |
| 第247条 root-814/root-815 | 保留两条 | 同span，但三个月审结义务与延长不超过六个月禁止不同。 |
| 第252条 root-839/root-840 | 保留两条 | 同span，但公布义务与示众禁止的模态相反。 |
| 第256条 root-863/root-864 | 保留两条 | 同span，但检察院送交意见与决定机关立即核查的主体、期间不同。 |
| 第247条 root-817 | 建议工程拆分 | 同句含接受抗诉法院一个月内作决定、下级法院适用前款期限两个主体/动作；当前一行完整承载。 |
| 第250条 root-825 | 建议工程拆分 | 同句含减刑效果、执行机关书面意见、高级法院裁定；当前一行完整承载。 |
| 第254条 root-859 | 建议工程拆分 | 同句含监狱/看守所提出意见与监狱管理机关/公安机关批准；当前一行完整承载。 |
| 第245条 root-808 | 建议工程拆分 | 上诉与抗诉分属不同诉讼主体；当前一行以复合主体承载。 |

## 六、需仲裁清单与限制

- `needs_legal_review=0`：100条均可依仓内normalized条文确定法律含义。medium置信度用于第232条报请主体、第245条上诉/抗诉复合主体、第247/250/254条跨主体复合规则及第252/253/257条隐含执行主体的建模，不是实体法疑义。
- 第232条root-766的报请主体按上下文解释为省、自治区、直辖市高级人民法院；若下游要求严格区分“第二审人民法院提出、高级人民法院转报”，应在工程层再拆分，而不改变本句须报最高人民法院批准的效果。
- 第248—257条部分义务主体为条文隐含的执行机关；本稿按同条上下文补足，未把对象、罪犯或家属误作义务主体。
- 本片只复核分配的100个实例，不推断全库错误率；未修改inventory、黄金集、源码或Lean文件。

## 七、逐条覆盖索引（100/100）

完整修正模板、适用性、继承、证据与官方链接见同目录 [norm-c138.jsonl](<reviews/round2/norm-review/results/norm-c138.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 修正后模态 / 主体 | action_key | 置信度 |
|---:|---|---|---|---|---|---|
| 1 | `criminal-procedure-law-2012-a232-p0-root-766` | 232/p0/root | corrected | duty / 省、自治区、直辖市高级人民法院 | 报请最高人民法院批准延长审理期限 | medium |
| 2 | `criminal-procedure-law-2012-a232-p1-root-767` | 232/p1/root | corrected | procedure / 最高人民法院 | 决定最高人民法院受理上诉、抗诉案件的审理期限 | high |
| 3 | `criminal-procedure-law-2012-a233-p0-root-768` | 233/p0/root | corrected | effect / 未标明 | 第二审的判决、裁定和最高人民法院的判决、裁定属于终审的判决、裁定 | high |
| 4 | `criminal-procedure-law-2012-a234-p0-root-769` | 234/p0/root | confirmed_correct | duty / 公安机关、人民检察院和人民法院 | 妥善保管以供核查并制作清单随案移送 | high |
| 5 | `criminal-procedure-law-2012-a234-p0-root-770` | 234/p0/root | corrected | prohibition / 任何单位和个人 | 挪用或者自行处理查封、扣押、冻结的犯罪嫌疑人、被告人的财物及其孳息 | high |
| 6 | `criminal-procedure-law-2012-a234-p0-root-771` | 234/p0/root | corrected | duty / 公安机关、人民检察院和人民法院 | 及时返还被害人的合法财产 | high |
| 7 | `criminal-procedure-law-2012-a234-p0-root-772` | 234/p0/root | corrected | duty / 公安机关、人民检察院和人民法院 | 依照国家有关规定处理违禁品或者不宜长期保存的物品 | high |
| 8 | `criminal-procedure-law-2012-a234-p1-root-773` | 234/p1/root | corrected | duty / 公安机关、人民检察院和人民法院 | 将作为证据使用的实物随案移送 | high |
| 9 | `criminal-procedure-law-2012-a234-p1-root-774` | 234/p1/root | corrected | duty / 公安机关、人民检察院和人民法院 | 将不宜移送的实物的清单、照片或者其他证明文件随案移送 | high |
| 10 | `criminal-procedure-law-2012-a234-p2-root-775` | 234/p2/root | confirmed_correct | duty / 人民法院 | 对查封、扣押、冻结的财物及其孳息作出处理 | high |
| 11 | `criminal-procedure-law-2012-a234-p3-root-776` | 234/p3/root | corrected | duty / 有关机关 | 根据生效判决处理查封、扣押、冻结的财物及其孳息 | high |
| 12 | `criminal-procedure-law-2012-a234-p3-root-777` | 234/p3/root | corrected | duty / 有关机关 | 将查封、扣押、冻结的赃款赃物及其孳息上缴国库 | high |
| 13 | `criminal-procedure-law-2012-a234-p4-root-778` | 234/p4/root | corrected | liability / 司法工作人员 | 贪污、挪用或者私自处理查封、扣押、冻结的财物及其孳息 | high |
| 14 | `criminal-procedure-law-2012-a234-p4-root-779` | 234/p4/root | corrected | liability / 司法工作人员 | 贪污、挪用或者私自处理查封、扣押、冻结的财物及其孳息 | high |
| 15 | `criminal-procedure-law-2012-a235-p0-root-780` | 235/p0/root | corrected | power / 最高人民法院 | 核准死刑 | high |
| 16 | `criminal-procedure-law-2012-a236-p0-root-781` | 236/p0/root | corrected | duty / 高级人民法院 | 复核中级人民法院判处的死刑案件并报请最高人民法院核准 | high |
| 17 | `criminal-procedure-law-2012-a236-p0-root-782` | 236/p0/root | corrected | permission / 高级人民法院 | 提审或者发回重新审判 | high |
| 18 | `criminal-procedure-law-2012-a236-p1-root-783` | 236/p1/root | corrected | duty / 高级人民法院 | 报请最高人民法院核准 | high |
| 19 | `criminal-procedure-law-2012-a237-p0-root-784` | 237/p0/root | corrected | power / 高级人民法院 | 核准中级人民法院判处死刑缓期二年执行的案件 | high |
| 20 | `criminal-procedure-law-2012-a238-p0-root-785` | 238/p0/root | corrected | duty / 最高人民法院、高级人民法院 | 由审判员三人组成合议庭复核死刑案件 | high |
| 21 | `criminal-procedure-law-2012-a239-p0-root-786` | 239/p0/root | corrected | duty / 最高人民法院 | 作出核准或者不核准死刑的裁定 | high |
| 22 | `criminal-procedure-law-2012-a239-p0-root-787` | 239/p0/root | corrected | permission / 最高人民法院 | 发回重新审判或者予以改判 | high |
| 23 | `criminal-procedure-law-2012-a240-p0-root-788` | 240/p0/root | corrected | duty / 最高人民法院 | 讯问被告人 | high |
| 24 | `criminal-procedure-law-2012-a240-p0-root-789` | 240/p0/root | corrected | duty / 最高人民法院 | 听取辩护律师的意见 | high |
| 25 | `criminal-procedure-law-2012-a240-p1-root-790` | 240/p1/root | corrected | permission / 最高人民检察院 | 向最高人民法院提出意见 | high |
| 26 | `criminal-procedure-law-2012-a240-p1-root-791` | 240/p1/root | corrected | duty / 最高人民法院 | 将死刑复核结果通报最高人民检察院 | high |
| 27 | `criminal-procedure-law-2012-a241-p0-root-792` | 241/p0/root | corrected | right / 当事人及其法定代理人、近亲属 | 向人民法院或者人民检察院提出申诉 | high |
| 28 | `criminal-procedure-law-2012-a242-p0-root-793` | 242/p0/root | corrected | duty / 人民法院 | 重新审判 | high |
| 29 | `criminal-procedure-law-2012-a242-p1-一-794` | 242/p1/一 | corrected | duty / 人民法院 | 重新审判 | high |
| 30 | `criminal-procedure-law-2012-a242-p2-二-795` | 242/p2/二 | corrected | duty / 人民法院 | 重新审判 | high |
| 31 | `criminal-procedure-law-2012-a242-p3-三-796` | 242/p3/三 | corrected | duty / 人民法院 | 重新审判 | high |
| 32 | `criminal-procedure-law-2012-a242-p4-四-797` | 242/p4/四 | corrected | duty / 人民法院 | 重新审判 | high |
| 33 | `criminal-procedure-law-2012-a242-p5-五-798` | 242/p5/五 | corrected | duty / 人民法院 | 重新审判 | high |
| 34 | `criminal-procedure-law-2012-a243-p0-root-799` | 243/p0/root | corrected | duty / 各级人民法院院长 | 提交审判委员会处理 | high |
| 35 | `criminal-procedure-law-2012-a243-p1-root-800` | 243/p1/root | corrected | power / 最高人民法院、上级人民法院 | 提审或者指令下级人民法院再审 | high |
| 36 | `criminal-procedure-law-2012-a243-p2-root-801` | 243/p2/root | corrected | power / 最高人民检察院、上级人民检察院 | 按照审判监督程序向同级人民法院提出抗诉 | high |
| 37 | `criminal-procedure-law-2012-a243-p3-root-802` | 243/p3/root | corrected | duty / 接受抗诉的人民法院 | 组成合议庭重新审理 | high |
| 38 | `criminal-procedure-law-2012-a243-p3-root-803` | 243/p3/root | corrected | permission / 接受抗诉的人民法院 | 指令下级人民法院再审 | high |
| 39 | `criminal-procedure-law-2012-a244-p0-root-804` | 244/p0/root | corrected | duty / 上级人民法院 | 指令原审人民法院以外的下级人民法院审理 | high |
| 40 | `criminal-procedure-law-2012-a244-p0-root-805` | 244/p0/root | corrected | permission / 上级人民法院 | 指令原审人民法院审理 | high |
| 41 | `criminal-procedure-law-2012-a245-p0-root-806` | 245/p0/root | corrected | duty / 人民法院 | 另行组成合议庭进行审判 | high |
| 42 | `criminal-procedure-law-2012-a245-p0-root-807` | 245/p0/root | corrected | duty / 人民法院 | 依照第一审程序进行审判 | high |
| 43 | `criminal-procedure-law-2012-a245-p0-root-808` | 245/p0/root | corrected | right / 当事人及其法定代理人、人民检察院 | 上诉或者抗诉 | medium |
| 44 | `criminal-procedure-law-2012-a245-p0-root-809` | 245/p0/root | corrected | duty / 人民法院 | 依照第二审程序进行审判 | high |
| 45 | `criminal-procedure-law-2012-a245-p1-root-810` | 245/p1/root | corrected | duty / 同级人民检察院 | 派员出席法庭 | high |
| 46 | `criminal-procedure-law-2012-a246-p0-root-811` | 246/p0/root | corrected | procedure / 人民法院 | 依法决定对被告人采取强制措施 | high |
| 47 | `criminal-procedure-law-2012-a246-p0-root-812` | 246/p0/root | corrected | procedure / 人民检察院 | 依法决定对被告人采取强制措施 | high |
| 48 | `criminal-procedure-law-2012-a246-p1-root-813` | 246/p1/root | corrected | permission / 人民法院 | 决定中止原判决、裁定的执行 | high |
| 49 | `criminal-procedure-law-2012-a247-p0-root-814` | 247/p0/root | corrected | duty / 人民法院 | 在作出提审、再审决定之日起三个月以内审结 | high |
| 50 | `criminal-procedure-law-2012-a247-p0-root-815` | 247/p0/root | corrected | prohibition / 人民法院 | 延长审理期限超过六个月 | high |
| 51 | `criminal-procedure-law-2012-a247-p1-root-816` | 247/p1/root | corrected | procedure / 接受抗诉的人民法院 | 适用前款规定的审理期限 | high |
| 52 | `criminal-procedure-law-2012-a247-p1-root-817` | 247/p1/root | corrected | duty / 接受抗诉的人民法院、下级人民法院 | 接受抗诉的人民法院自接受抗诉之日起一个月以内作出再审决定；下级人民法院审理案件适用前款审理期限 | medium |
| 53 | `criminal-procedure-law-2012-a248-p0-root-818` | 248/p0/root | corrected | procedure / 执行机关 | 执行已发生法律效力的判决和裁定 | high |
| 54 | `criminal-procedure-law-2012-a248-p1-root-819` | 248/p1/root | corrected | definition / 未标明 | 下列判决和裁定属于发生法律效力的判决和裁定 | high |
| 55 | `criminal-procedure-law-2012-a248-p2-一-820` | 248/p2/一 | corrected | definition / 未标明 | 已过法定期限没有上诉、抗诉的判决和裁定属于发生法律效力的判决和裁定 | high |
| 56 | `criminal-procedure-law-2012-a248-p3-二-821` | 248/p3/二 | corrected | definition / 未标明 | 终审的判决和裁定属于发生法律效力的判决和裁定 | high |
| 57 | `criminal-procedure-law-2012-a248-p4-三-822` | 248/p4/三 | corrected | definition / 未标明 | 最高人民法院核准的死刑判决和高级人民法院核准的死刑缓期二年执行的判决属于发生法律效力的判决和裁定 | high |
| 58 | `criminal-procedure-law-2012-a249-p0-root-823` | 249/p0/root | corrected | duty / 第一审人民法院 | 在宣判后立即释放被告人 | high |
| 59 | `criminal-procedure-law-2012-a250-p0-root-824` | 250/p0/root | corrected | duty / 最高人民法院院长 | 签发执行死刑的命令 | high |
| 60 | `criminal-procedure-law-2012-a250-p1-root-825` | 250/p1/root | corrected | duty / 执行机关、高级人民法院 | 予以减刑，由执行机关提出书面意见报请高级人民法院裁定 | medium |
| 61 | `criminal-procedure-law-2012-a250-p1-root-826` | 250/p1/root | corrected | duty / 高级人民法院 | 报请最高人民法院核准执行死刑 | high |
| 62 | `criminal-procedure-law-2012-a251-p0-root-827` | 251/p0/root | corrected | duty / 下级人民法院 | 在七日以内交付执行死刑 | high |
| 63 | `criminal-procedure-law-2012-a251-p0-root-828` | 251/p0/root | corrected | duty / 下级人民法院 | 停止执行死刑，立即报告最高人民法院，由最高人民法院作出裁定 | high |
| 64 | `criminal-procedure-law-2012-a251-p1-一-829` | 251/p1/一 | corrected | duty / 下级人民法院 | 停止执行死刑并报告最高人民法院 | high |
| 65 | `criminal-procedure-law-2012-a251-p2-二-830` | 251/p2/二 | corrected | duty / 下级人民法院 | 停止执行死刑并报告最高人民法院 | high |
| 66 | `criminal-procedure-law-2012-a251-p3-三-831` | 251/p3/三 | corrected | duty / 下级人民法院 | 停止执行死刑并报告最高人民法院 | high |
| 67 | `criminal-procedure-law-2012-a251-p4-root-832` | 251/p4/root | corrected | duty / 下级人民法院 | 报请最高人民法院院长再签发执行死刑的命令 | high |
| 68 | `criminal-procedure-law-2012-a251-p4-root-833` | 251/p4/root | corrected | duty / 下级人民法院 | 报请最高人民法院依法改判 | high |
| 69 | `criminal-procedure-law-2012-a252-p0-root-834` | 252/p0/root | corrected | duty / 人民法院 | 通知同级人民检察院派员临场监督 | high |
| 70 | `criminal-procedure-law-2012-a252-p1-root-835` | 252/p1/root | corrected | procedure / 执行机关 | 采用枪决或者注射等方法执行死刑 | high |
| 71 | `criminal-procedure-law-2012-a252-p2-root-836` | 252/p2/root | corrected | permission / 执行机关 | 在刑场或者指定的羁押场所内执行死刑 | high |
| 72 | `criminal-procedure-law-2012-a252-p3-root-837` | 252/p3/root | corrected | duty / 指挥执行的审判人员 | 验明正身，讯问有无遗言、信札，然后交付执行人员执行死刑 | high |
| 73 | `criminal-procedure-law-2012-a252-p3-root-838` | 252/p3/root | corrected | duty / 指挥执行的审判人员 | 暂停执行，报请最高人民法院裁定 | high |
| 74 | `criminal-procedure-law-2012-a252-p4-root-839` | 252/p4/root | corrected | duty / 人民法院 | 公布执行死刑情况 | medium |
| 75 | `criminal-procedure-law-2012-a252-p4-root-840` | 252/p4/root | corrected | prohibition / 人民法院 | 示众 | high |
| 76 | `criminal-procedure-law-2012-a252-p5-root-841` | 252/p5/root | corrected | duty / 在场书记员 | 写成执行死刑笔录 | high |
| 77 | `criminal-procedure-law-2012-a252-p5-root-842` | 252/p5/root | corrected | duty / 交付执行的人民法院 | 将执行死刑情况报告最高人民法院 | high |
| 78 | `criminal-procedure-law-2012-a252-p6-root-843` | 252/p6/root | corrected | duty / 交付执行的人民法院 | 通知罪犯家属 | high |
| 79 | `criminal-procedure-law-2012-a253-p0-root-844` | 253/p0/root | corrected | duty / 交付执行的人民法院 | 在判决生效后十日以内将有关法律文书送达公安机关、监狱或者其他执行机关 | high |
| 80 | `criminal-procedure-law-2012-a253-p1-root-845` | 253/p1/root | corrected | duty / 公安机关 | 依法将被判处死刑缓期二年执行、无期徒刑、有期徒刑的罪犯送交监狱执行刑罚 | high |
| 81 | `criminal-procedure-law-2012-a253-p1-root-846` | 253/p1/root | corrected | procedure / 看守所 | 代为执行刑罚 | high |
| 82 | `criminal-procedure-law-2012-a253-p1-root-847` | 253/p1/root | corrected | procedure / 公安机关 | 执行被判处拘役罪犯的刑罚 | high |
| 83 | `criminal-procedure-law-2012-a253-p2-root-848` | 253/p2/root | corrected | duty / 执行机关 | 在未成年犯管教所执行刑罚 | medium |
| 84 | `criminal-procedure-law-2012-a253-p3-root-849` | 253/p3/root | corrected | duty / 执行机关 | 及时收押罪犯并通知罪犯家属 | high |
| 85 | `criminal-procedure-law-2012-a253-p4-root-850` | 253/p4/root | corrected | duty / 执行机关 | 发给释放证明书 | high |
| 86 | `criminal-procedure-law-2012-a254-p0-root-851` | 254/p0/root | corrected | permission / 决定或者批准暂予监外执行的机关 | 暂予监外执行 | high |
| 87 | `criminal-procedure-law-2012-a254-p1-一-852` | 254/p1/一 | corrected | permission / 决定或者批准暂予监外执行的机关 | 暂予监外执行 | high |
| 88 | `criminal-procedure-law-2012-a254-p2-二-853` | 254/p2/二 | corrected | permission / 决定或者批准暂予监外执行的机关 | 暂予监外执行 | high |
| 89 | `criminal-procedure-law-2012-a254-p3-三-854` | 254/p3/三 | corrected | permission / 决定或者批准暂予监外执行的机关 | 暂予监外执行 | high |
| 90 | `criminal-procedure-law-2012-a254-p4-root-855` | 254/p4/root | corrected | permission / 决定或者批准暂予监外执行的机关 | 暂予监外执行 | high |
| 91 | `criminal-procedure-law-2012-a254-p5-root-856` | 254/p5/root | corrected | prohibition / 决定或者批准暂予监外执行的机关 | 保外就医 | high |
| 92 | `criminal-procedure-law-2012-a254-p6-root-857` | 254/p6/root | corrected | procedure / 省级人民政府指定的医院 | 诊断并开具证明文件 | high |
| 93 | `criminal-procedure-law-2012-a254-p7-root-858` | 254/p7/root | corrected | procedure / 交付执行的人民法院 | 决定暂予监外执行 | high |
| 94 | `criminal-procedure-law-2012-a254-p7-root-859` | 254/p7/root | corrected | procedure / 监狱或者看守所、省级以上监狱管理机关或者设区的市一级以上公安机关 | 提出书面意见并报请批准暂予监外执行 | medium |
| 95 | `criminal-procedure-law-2012-a255-p0-root-860` | 255/p0/root | corrected | duty / 监狱、看守所 | 将书面意见的副本抄送人民检察院 | high |
| 96 | `criminal-procedure-law-2012-a255-p0-root-861` | 255/p0/root | corrected | permission / 人民检察院 | 向决定或者批准机关提出书面意见 | high |
| 97 | `criminal-procedure-law-2012-a256-p0-root-862` | 256/p0/root | corrected | duty / 决定或者批准暂予监外执行的机关 | 将暂予监外执行决定抄送人民检察院 | high |
| 98 | `criminal-procedure-law-2012-a256-p0-root-863` | 256/p0/root | corrected | duty / 人民检察院 | 自接到通知之日起一个月以内将书面意见送交决定或者批准暂予监外执行的机关 | high |
| 99 | `criminal-procedure-law-2012-a256-p0-root-864` | 256/p0/root | corrected | duty / 决定或者批准暂予监外执行的机关 | 立即重新核查暂予监外执行决定 | high |
| 100 | `criminal-procedure-law-2012-a257-p0-root-865` | 257/p0/root | corrected | duty / 执行机关 | 及时收监 | medium |

## 八、校验与限制

- JSONL共100行，`norm_id` 100/100唯一且与输入顺序一致；每条均含要求的9个字段。
- 98个corrected行的模板与applicability成对且字段完整；2个confirmed_correct行修正对象为null。所有非空继承目标均存在于inventory，且无自引用。
- 100/100引文准确、100/100 table={}；无需corrected_quote或表格修正。
- 本轮只写入本报告和同名JSONL。
