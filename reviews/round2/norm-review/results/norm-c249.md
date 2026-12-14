# norm-c249 规范实例复核报告

复核对象：`reviews/round2/norm-review/slices-compact/norm-c249.jsonl`，共 **100** 个规范实例，全部来自《中华人民共和国工会法》第10—43条。

## 一、范围、方法与证据

- 逐条比对 slice、`data/semantic/inventory_v2.json` 对应实例及 `data/normalized/external-audit-ff8081817f072a2e017f0ae1a7f600f0.json` 条文；100/100 的 slice 字段与 inventory 对应记录一致。
- 100/100 原 quote 均为对应 normalized 条文的逐字连续子串，span 偏移也全部吻合；故本批 `corrected_quote` 均为 null。
- 100/100 均为 `region=main`、`table={}`，不存在表格元数据错误。两份 legal-experts 报告未直接涉及工会法，但本片复现其揭示的同类问题：主体泛化或倒置、条号/项号残留、整句重复入条件、条件跨句误继承、法律效果混入动作、列表成员误作独立规范。
- 官方文本来源：国家法律法规数据库，<https://flk.npc.gov.cn/detail?id=ff8081817f072a2e017f0ae1a7f600f0>。
- 本报告与同名 JSONL 只写入 `reviews/round2/norm-review/results/`，未修改 inventory、黄金集、normalized 原文、源码或 Lean 文件。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 7 |
| corrected | 85 |
| rejected | 8 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 85 |
| medium | 15 |
| low | 0 |

修正字段分布（仅 corrected，同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 25 |
| actor_role | 79 |
| action_key | 49 |
| stage | 10 |
| conditions | 70 |
| exceptions | 2 |
| time_scope | 4 |
| inherited_from | 20 |
| consequence | 8 |
| quote | 0 |
| table | 0 |

## 三、关键法律判断

1. **工会主体回归**：第10—14、20—34、36—39条大量“有权、应当、可以、帮助、参加、监督、协助”规范的权利/义务主体是工会或特定工会组织，不是企业、政府、法律、部门等被抽取词。
2. **条件不得跨句继承**：第10条近亲属禁忌、第11条乡镇街道条件、第18条工作调动条件、第20条工会纠正条件、第21条协商条件、第39条会议条件均被错误带入无关后续实例，已逐条删除。
3. **但书与清单**：第19条但书是劳动合同期限延长的例外，已并入root-55/56并拒绝root-57独立成例；第23条五项是root-72至root-74的适用条件清单，拒绝五项独立成例；第43条“工会经费的来源：”是纯标题，拒绝root-121。
4. **重复与残片**：第20条root-59与root-60同span同义，root-59主体和动作均残化，予以拒绝；多例action_key残留条号、项号、连接词“也/并”或后句主体，已清理。
5. **阶段**：第21条仲裁与诉讼、第22条仲裁/诉讼支持、第29条仲裁参加归 review；第25条工会撤离建议归 general，企业处理决定归 decision；第36条日常履职归 general，不因“检查、督促”误入 investigation。
6. **法律效果与义务**：第15条法人资格、第16条任期、第19条合同期限延长、第41条非专职委员时间待遇、第42条同等待遇宜按 effect 表达；第14条协商确定人数、第43条拨缴经费等按 procedure/duty 表达。

## 四、拆分、合并与拒绝建议

- **保留现有拆分**：第11条三项许可（root-28/29/30）、第18条会议讨论义务与未经过半数不得罢免（root-53/54）、第22条事先通知与研究答复（root-69/70）、第25条工会建议与企业决定（root-82—85）、第26条调查权与协助义务（root-86/87）、第27条处理意见与追责要求（root-89/90）、第39条双向支持义务（root-113/114）、第41条场外活动与占用时间同意（root-116/117）。
- **合并但书**：root-57 并入 root-55、root-56 的 exceptions；不保留独立 exception 实例。
- **拒绝重复**：root-59 并入 root-60；root-75—79 并入 root-72—74 的条件；root-121 为纯列表标题。
- **需工程拆分**：root-41 同时含工会撤销效果与报告义务，本稿以 duty/consequence 承载，建议工程层拆为 effect 与 duty；root-107 同时含职工代表大会定位与依法行使职权，本稿以 procedure/consequence 承载；root-118 同时含时间上限与工资待遇效果，可拆为时间保障与待遇效果。
- **第43条经费来源**：root-122/123/124 分别修正为会费、拨缴经费、上缴收入规则；root-123 的“每月全部职工工资总额的百分之二”必须保留为计算基数和比例。

## 五、需工程修复清单

1. 重建 actor 识别：优先识别句首工会组织、法定复合主体（任何组织和个人、企业或者主管部门、县级以上各级人民政府及其有关部门等），禁止把审查/处罚/协商对象当主体。
2. 清理 action_key：删除条号、项号及“也、并、任何单位和个人、企业”等连接残片；动作只保留该实例承载的行为。
3. 修复 inherited_from：新增第42行→第41行、第50行→第49行、第63行→第62行、第67行→第66行、第70行→第69行、第73行→第72行、第74行→第72/73行、第87行→第86行、第91行→第89行、第94行→第92行、第100行→第99行、第117行→第116行、第120行→第119行；删除 root-48 的错误继承及 root-53/54 的自引用和跨款调动继承。
4. 条件与例外作用域：第19条例外同时覆盖专职与非专职；第23条主干条件须引用五项清单；第25、27、39、41条不得继承上一句无关条件。
5. 阶段重分类：第42、43、47、72行归入 review；第60行（root-84）归入 general；第84行（root-108）归入 general。
6. 效果/义务边界：第15、16、19、41、42条法律效果不得因陈述句一律标 other；第43条经费来源不得一律标 execution。

## 六、需仲裁清单（无 needs_legal_review）

本批没有需要补充法源或实体法仲裁的 `needs_legal_review`。以下 medium 项属于建模口径，建议首席复核确认：

| norm_id | 仲裁/确认点 | 本稿暂定 |
|---|---|---|
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p1-root-33` | 乡镇、城市街道作为联合会设立主体的表示 | actor=乡镇、城市街道；企业职工较多为条件 |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a12-p0-root-37` | 报送批准义务主体的省略表达 | actor=所列工会组织 |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a13-p1-root-41` | 撤销效果与报告义务是否拆行 | duty=报告；consequence=撤销 |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a13-p2-root-42` | 会籍继续保留的权利主体 | actor=被撤销工会的会员 |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a14-p0-root-44` | 协商确定人数的规范分类 | procedure |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a18-p1-root-53` | 罢免讨论会议主体的省略表达 | actor=会员大会或者会员代表大会 |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a18-p1-root-54` | 未经过半数不得罢免的条件极性 | negative condition + prohibition |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a19-p0-root-55` | 第19条但书是否覆盖专职人员 | 覆盖，纳入exceptions |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a19-p0-root-56` | 第19条但书是否覆盖非专职人员 | 覆盖，纳入exceptions |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a24-p0-root-80` | 工会“三同时”监督的分类 | duty |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a36-p0-root-107` | 职工代表大会定位与行使职权是否拆行 | procedure + consequence |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a41-p1-root-118` | 非专职委员时间与待遇效果的表示 | effect |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p1-一-122` | 会费作为经费来源的模态 | other |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p2-二-123` | 拨缴经费是否直接构成义务 | duty |
| `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p3-三-124` | 上缴收入作为经费来源的模态 | other |

## 七、逐条结果

| # | norm_id | 裁决 | 置信度 | 主要依据 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a10-p3-root-25` | corrected | high | 权利主体是工会会员大会或者会员代表大会，不是企业；原条件来自第十条第二款近亲属禁忌，与本款无关，应删除。 |
| 2 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a10-p4-root-26` | corrected | high | 主体是上级工会组织；该款确立上下级组织关系，不是对企业的规范，原近亲属条件与本款无关。 |
| 3 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p0-root-27` | confirmed_correct | high | 用人单位为义务主体，duty、建立基层工会委员会、二十五人以上条件、general阶段及空例外均正确。 |
| 4 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p0-root-28` | corrected | high | 许可模态和主体正确；action_key末尾连接词“也”是残片，应删除。 |
| 5 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p0-root-29` | corrected | high | 联合建立主体是两个以上单位的会员，不是笼统用人单位；删除action_key末尾“也”。 |
| 6 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p0-root-30` | confirmed_correct | high | 用人单位为许可主体，选举组织员一人并组织会员开展活动的动作完整，不足二十五人条件正确。 |
| 7 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p0-root-31` | confirmed_correct | high | 承接用人单位主体，许可建立工会女职工委员会并在同级工会领导下开展工作的动作与女职工人数较多条件均正确。 |
| 8 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p0-root-32` | confirmed_correct | high | 承接用人单位主体，许可在工会委员会中设女职工委员，女职工人数较少条件正确。 |
| 9 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p1-root-33` | corrected | medium | 可以建立联合会的主体是乡镇、城市街道，企业职工较多是适用条件；原actor“企业”与条件混同。 |
| 10 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p2-root-34` | corrected | high | 主体是县级以上地方，不是企业；本款独立规定地方总工会设置，不继承上一款乡镇、街道条件。 |
| 11 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p3-root-35` | corrected | high | 行业范围是主体限定，根据需要是许可条件；原actor“企业”错误且条件遗漏“根据需要”。 |
| 12 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a11-p4-root-36` | corrected | high | 主体是全国，不是企业；本款是组织设置规则，整句不是适用条件。 |
| 13 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a12-p0-root-37` | corrected | medium | 报送批准的是所列工会组织的设立主体；原actor泛称“组织”，应保留法定组织范围。 |
| 14 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a12-p1-root-38` | corrected | high | 权限主体是上级工会；动作不得吞并后句“任何单位和个人”，本款也不承担上一款组织建立条件。 |
| 15 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a12-p1-root-39` | corrected | high | 禁止主体是任何单位和个人，不能只写个人；阻挠对象是上级工会帮助指导组建工会。 |
| 16 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a13-p0-root-40` | corrected | high | 禁止主体漏掉“任何组织”，应完整保留任何组织和个人。 |
| 17 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a13-p1-root-41` | corrected | medium | 本句含法律效果与报告义务：以基层工会为报告主体，撤销效果放入consequence；原other、用人单位主体及整句条件均不妥。 |
| 18 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a13-p2-root-42` | corrected | medium | 许可对象是被撤销工会的会员会籍，不是用人单位；删除混入动作的全总办法制定内容，并继承前款撤销情形。 |
| 19 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a14-p0-root-43` | corrected | high | 主体是符合条件的工会；职工二百人以上是数量条件，主体短语不应整体重复为条件。 |
| 20 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a14-p0-root-44` | corrected | medium | 这是协商确定专职工作人员人数的组织程序；主体是工会与单位双方，不是工作人员。 |
| 21 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a15-p0-root-45` | corrected | high | 本款确认法人资格，主体是所列工会，不是社会团体泛称；去除action_key中的条号。 |
| 22 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a15-p1-root-46` | corrected | high | 法人条件是真适用条件，取得法人资格是法律效果；主体是基层工会组织。 |
| 23 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a16-p0-root-47` | corrected | high | 任期规范主体是基层工会委员会，不是未标明；模态宜为effect，action_key去除条号。 |
| 24 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a16-p0-root-48` | corrected | high | 主体是两类委员会；本句独立规定任期，无需继承基层工会委员会任期规则，原继承应删除。 |
| 25 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a17-p0-root-49` | corrected | high | 定期召开是工会委员会义务，不是未标明主体的程序；整句不是条件，action_key去除条号。 |
| 26 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a17-p0-root-50` | corrected | high | 临时会议召集主体承接基层工会委员会；提议条件正确，继承前款主体语境。 |
| 27 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a18-p0-root-51` | confirmed_correct | high | 本款未明示调动主体，保留未标明；禁止随意调动、任期未满条件及general阶段均正确。 |
| 28 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a18-p0-root-52` | confirmed_correct | high | 本款未明示调动主体，保留未标明；因工作需要调动时征得两级工会同意的义务及继承root-51正确。 |
| 29 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a18-p1-root-53` | corrected | medium | 召开会议讨论的义务主体是会员大会或会员代表大会；原“因工作需要调动时”属于上一款，且动作混入过半数通过条件。 |
| 30 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a18-p1-root-54` | corrected | medium | 未经法定过半数通过不得罢免；删除无关调动条件、自引用和错误继承，主体为会员大会或会员代表大会。 |
| 31 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a19-p0-root-55` | corrected | medium | 这是劳动合同期限自动延长的法律效果，主体为专职主席、副主席或委员；句末但书适用于本款，应纳入exceptions。 |
| 32 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a19-p0-root-56` | corrected | medium | 非专职人员仅在剩余合同期限短于任期时延长至任期期满；同样受句末但书限制，原整句条件应拆解。 |
| 33 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a19-p0-root-57` | rejected | high | 纯但书例外，无独立行为规范；已并入root-55、root-56的exceptions，不应再以“个人/other”重复成例。 |
| 34 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a20-p0-root-58` | corrected | high | 权利主体是工会；违法违反民主管理制度是条件，保障职工权利是目的/效果，不应混入action_key。 |
| 35 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a20-p1-root-59` | rejected | high | 与root-60同span同义；本行把“法律、法规”误作主体并把义务主体留在动作中，是错误重复/残片，保留root-60。 |
| 36 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a20-p1-root-60` | corrected | high | 义务主体应含社会组织；适用条件来自本句法律、法规规定的审议通过决定事项，不是上一款工会权利条件。 |
| 37 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a21-p0-root-61` | corrected | high | 帮助指导签订劳动合同是工会法定职责，主体不是企业；去除条号及整句条件。 |
| 38 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a21-p1-root-62` | corrected | high | 主体是工会；平等协商并依法签订集体合同是职责义务，整句不是适用条件。 |
| 39 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a21-p1-root-63` | corrected | high | 提交草案主体承接工会；动作应明确对象为集体合同草案，并继承签订集体合同语境。 |
| 40 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a21-p2-root-64` | corrected | high | 义务主体是上级工会，不是企业；条件是工会签订集体合同。 |
| 41 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a21-p3-root-65` | corrected | high | 许可主体是工会；违法违约与侵犯劳动权益是累积条件，原actor错为单位。 |
| 42 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a21-p3-root-66` | corrected | high | 提请仲裁主体是工会；动作不得吞并后续诉讼条件，仲裁属争议审查阶段而非执行。 |
| 43 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a21-p3-root-67` | corrected | high | 诉讼主体仍是工会，不是仲裁机构；须同时满足协商不成及不受理/不服裁决的前置条件。 |
| 44 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a22-p0-root-68` | corrected | high | 权利主体是工会，不是被处分单位；处分且工会认为不适当是适用条件。 |
| 45 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a22-p1-root-69` | corrected | high | 本行只承载事先通知义务；删除吞并的后续工会意见和用人单位残片。 |
| 46 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a22-p1-root-70` | corrected | high | 研究和书面通知以工会要求重新处理为触发条件，并承接单方解除语境；原仅保留基础条件不完整。 |
| 47 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a22-p2-root-71` | corrected | high | 义务主体是工会，不是人民法院；职工申请仲裁或诉讼是条件，阶段为review。 |
| 48 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a23-p0-root-72` | corrected | high | 义务主体是工会；条件不能只写“下列”，应保留违法前提和五项情形引用。 |
| 49 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a23-p0-root-73` | corrected | high | 研究答复义务主体正确但应含社会组织；条件承接root-72的违法侵权清单，而非裸“下列”。 |
| 50 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a23-p0-root-74` | corrected | high | 许可主体是工会；以单位拒不改正为条件，并继承交涉、研究答复的基础违法情形。 |
| 51 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a23-p1-一-75` | rejected | high | 第（一）项“克扣、拖欠职工工资”是root-72至root-74的适用条件清单成员，不是独立义务、禁止或权限；已并入主干条件，拒绝单独成例。 |
| 52 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a23-p2-二-76` | rejected | high | 第（二）项“不提供劳动安全卫生条件”是root-72至root-74的适用条件清单成员，不是独立义务、禁止或权限；已并入主干条件，拒绝单独成例。 |
| 53 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a23-p3-三-77` | rejected | high | 第（三）项“随意延长劳动时间”是root-72至root-74的适用条件清单成员，不是独立义务、禁止或权限；已并入主干条件，拒绝单独成例。 |
| 54 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a23-p4-四-78` | rejected | high | 第（四）项“侵犯女职工和未成年工特殊权益”是root-72至root-74的适用条件清单成员，不是独立义务、禁止或权限；已并入主干条件，拒绝单独成例。 |
| 55 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a23-p5-五-79` | rejected | high | 第（五）项“其他严重侵犯职工劳动权益”是root-72至root-74的适用条件清单成员，不是独立义务、禁止或权限；已并入主干条件，拒绝单独成例。 |
| 56 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a24-p0-root-80` | corrected | medium | 监督主体是工会，不是国家；这是法定监督职责，模态宜为duty，原条号残片必须修正。 |
| 57 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a24-p0-root-81` | corrected | high | 义务主体应完整保留企业或者主管部门；条件是工会提出意见，书面通知阶段为service。 |
| 58 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a25-p0-root-82` | corrected | high | 权利主体是工会；发现违章指挥、冒险作业、重大事故隐患或职业危害是条件，动作不得吞并“企业”。 |
| 59 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a25-p0-root-83` | corrected | high | 企业答复义务正确，但遗漏工会提出建议这一触发条件，应继承root-82。 |
| 60 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a25-p0-root-84` | corrected | high | 建议主体是工会，不是企业；工会建议撤离不是决定阶段，动作删除末尾“企业”。 |
| 61 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a25-p0-root-85` | corrected | high | 企业处理决定以生命安全危险及工会撤离建议为条件，decision阶段正确。 |
| 62 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a26-p0-root-86` | corrected | high | 调查权主体是工会；动作删除末尾“有关单位”，侵权问题是适用条件。 |
| 63 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a26-p0-root-87` | corrected | high | 协助义务主体是有关单位，不是泛称组织；条件是工会依法调查。 |
| 64 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a27-p0-root-88` | confirmed_correct | high | 调查处理主体未在句内明示，保留未标明；必须有工会参加的程序义务、事故调查条件及investigation阶段正确。 |
| 65 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a27-p0-root-89` | corrected | high | 提出处理意见主体是工会，不是未标明；继承事故调查处理语境。 |
| 66 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a27-p0-root-90` | corrected | high | 追责要求主体是工会，不是有关部门；有关部门是要求对象。 |
| 67 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a27-p0-root-91` | corrected | high | 答复主体应明确为有关部门；条件来自工会处理意见，继承root-89。 |
| 68 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a28-p0-root-92` | corrected | high | 义务主体是工会；停工、怠工事件是触发条件，原条件为空且主体错为单位。 |
| 69 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a28-p0-root-93` | corrected | high | 主体应含社会组织；合理要求是条件，主体不应混入条件。 |
| 70 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a28-p0-root-94` | corrected | high | 协助恢复秩序是工会职责，不是other；条件承接停工、怠工事件。 |
| 71 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a29-p0-root-95` | corrected | high | 参加劳动争议调解是工会职责，主体不是企业；去除条号及整句条件。 |
| 72 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a29-p1-root-96` | corrected | high | 主体是地方劳动争议仲裁组织；这是仲裁参加要求，阶段为review，不继承上一款工会调解条件。 |
| 73 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a30-p0-root-97` | corrected | high | 主体是县级以上各级总工会，不是法律；提供法律服务是职责义务，去除条号及整句条件。 |
| 74 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a31-p0-root-98` | corrected | high | 主体是工会；协助与相关工作属于职责义务，不是other，去除条号。 |
| 75 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a32-p0-root-99` | corrected | high | 主体是工会；思想引领和教育是职责义务，整句不是条件，去除条号。 |
| 76 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a32-p0-root-100` | corrected | high | 本句继续履行工会职责，主体不是组织；继承root-99，整句不是条件。 |
| 77 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a33-p0-root-101` | corrected | high | 主体是工会与有关部门，政府委托是条件；删除动作中的条号和“根据政府委托”前缀。 |
| 78 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a34-p0-root-102` | corrected | high | 义务主体是国家机关，不是国家；起草修改直接涉及职工利益的法律法规规章是条件。 |
| 79 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a34-p1-root-103` | corrected | high | 主体应完整保留县级以上各级人民政府；两个条件均来自本句。 |
| 80 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a34-p2-root-104` | corrected | high | 主体漏掉人民政府，不能只写部门；政策措施研究制定是条件。 |
| 81 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a35-p0-root-105` | corrected | high | 许可主体漏掉“县级以上”，应补全；动作内容完整。 |
| 82 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a35-p1-root-106` | corrected | high | 主体应完整保留各级人民政府劳动行政部门；动作完整。 |
| 83 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a36-p0-root-107` | corrected | medium | 主体是国有企业职工代表大会；组织定位放入consequence，程序动作限于依法行使职权，去除条号。 |
| 84 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a36-p1-root-108` | corrected | high | 主体是国有企业工会委员会；这是日常履职义务，不是调查阶段，组织定位放入consequence。 |
| 85 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a37-p0-root-109` | corrected | high | 主体是集体企业工会委员会，不是企业；主体短语不应作为条件。 |
| 86 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a38-p0-root-110` | corrected | high | 主体是限定范围内的工会委员会；参与民主管理是法定职责，去除条号及整句条件。 |
| 87 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a39-p0-root-111` | corrected | high | 主体应含社会组织；研究经营管理和发展重大问题是条件。 |
| 88 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a39-p0-root-112` | corrected | high | 会议组织主体承接企业、事业单位、社会组织；会议讨论事项是条件，继承root-111主体语境。 |
| 89 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a39-p1-root-113` | corrected | high | 本行只承载单位支持工会义务；主体含社会组织，删除动作末尾“工会”，不继承上一款会议条件。 |
| 90 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a39-p1-root-114` | corrected | high | 本行义务主体是工会，不是企业、事业单位、社会组织；删除无关会议条件。 |
| 91 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a40-p0-root-115` | corrected | high | 主体是公司；动作去除条号并明确产生职工代表，整句不是条件。 |
| 92 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a41-p0-root-116` | corrected | high | 义务主体是基层工会委员会，不是组织；动作删除占用时间的条件残片。 |
| 93 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a41-p0-root-117` | corrected | high | 占用生产或工作时间须事先取得单位同意；补足条件并继承基层工会委员会主体。 |
| 94 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a41-p1-root-118` | corrected | medium | 这是非专职委员参会或工会工作的时间保障及待遇效果；主体不是组织，时间范围应完整保留。 |
| 95 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a42-p0-root-119` | corrected | high | 支付义务主体是用人单位所在单位；动作去除条号，工资奖励补贴是支付对象。 |
| 96 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a42-p0-root-120` | corrected | high | 待遇主体是专职工作人员，不是用人单位；继承root-119人员范围，社会保险和福利为效果内容。 |
| 97 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p0-root-121` | rejected | high | “工会经费的来源：”仅是列表标题，无独立规范谓语；拒绝成例，后续三项按内容分别修正且不继承该标题。 |
| 98 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p1-一-122` | corrected | medium | 会费是工会经费来源之一；主体为工会会员，去除项号，阶段不是执行。 |
| 99 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p2-二-123` | corrected | medium | 本项实质为单位按工资总额2%拨缴经费的义务；去除项号，保留计算基数和比例。 |
| 100 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p3-三-124` | corrected | medium | 上缴收入是工会经费来源之一；主体为工会所属企业、事业单位，去除项号，阶段不是执行。 |

## 八、结论

100条全覆盖：confirmed_correct 7，corrected 85，rejected 8，needs_legal_review 0。全部原引文准确、无表格问题；主要缺陷在主体、条件/例外、动作与法律效果边界、阶段及继承关系。
