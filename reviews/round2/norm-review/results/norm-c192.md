# norm-c192 规范实例逐条复核报告

## 一、范围、依据与判定口径

- 复核对象：[norm-c192.jsonl](<../slices-compact/norm-c192.jsonl>) 全部 **100** 个唯一实例，覆盖《医疗废物管理条例》第55—57条（3条）和《防治船舶污染海洋环境管理条例》第1—41条（97条）。
- 原文依据：[医疗废物管理条例 normalized](<../../../../data/normalized/external-audit-ff8080816f3cbb3c016f40dea19f087a.json>)、[防治船舶污染海洋环境管理条例 normalized](<../../../../data/normalized/external-audit-ff8080816f3cbb3c016f40df32460884.json>)。程序校验结果：**100/100 norm_id 唯一且在 inventory 命中，100/100 quote 与对应条文及 inventory span 逐字一致，compact 与 inventory 字段零差异**。
- 语义基线：已逐条比对 [inventory_v2.json](<../../../../data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。100条均为 `region=main`、`table={}`；两份文档在 inventory 中均无 `skipped_fragments`。
- 专家意见：已读取 [major-defects.md](<../../../legal-experts/major-defects.md>)、[major-defects.json](<../../../legal-experts/major-defects.json>)、[skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../../legal-experts/skipped-fragments.json>)。两项major不直接覆盖本片文档；沿用其“真实主体＋触发条件＋动作/法律效果＋阶段＋例外”的粒度，纠正对象/法源冒充主体、条号项号残片、自指条件、自引用和跨款虚假继承。skipped-fragments 文档清单不含本片两部法规，无附件或表格规范恢复问题。
- 官方法源：[医疗废物管理条例](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40dea19f087a>)；[防治船舶污染海洋环境管理条例](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40df32460884>)。链接取自 normalized 元数据，本轮以仓内官方文本为审查基准。
- 修正模板的 `id` 保留 inventory 原值以便追溯；语义校正体现在完整 template/applicability 字段。`action_text` 使用修正后引文并去除条号/项号。只写本报告与同名 JSONL，未修改 inventory、黄金集、源码或 normalized。

## 二、总体统计

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 99 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| confidence | 数量 |
|---|---:|
| high | 95 |
| medium | 5 |
| low | 0 |

修正字段数量（仅统计 corrected，同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 16 |
| actor_role | 80 |
| action_key | 76 |
| stage | 71 |
| conditions | 86 |
| exceptions | 0 |
| time_scope | 21 |
| inherited_from | 32 |
| quote | 8 |
| consequence | 0 |
| priority | 0 |

修正后模态分布：definition=6、duty=77、effect=1、other=1、permission=5、power=1、procedure=2、prohibition=5、purpose=1。
修正后阶段分布：decision=3、execution=45、general=21、investigation=7、pre_decision=4、service=19。

## 三、主要结论

1. **主体归位**：国务院交通运输主管部门、沿海设区的市级以上地方人民政府、海事管理机构、船舶污染物接收单位、船舶所有人/经营人/管理人、货物所有人/代理人、承运人、污染清除作业单位等取代“国务院/政府/机构/部门/个人/未标明”等错绑或过泛角色。条文真正未明示主体的适用范围、地点合规和报告引领句保留“未标明”，不猜造主体。
2. **动作去噪**：清除条号、项号、主体残留和“申报而未申报”等条件残片；第21条root-36不得把两个禁止主体拼入同一动作，第25条root-46不得把权限主体与配合义务主体拼接。
3. **条件与期间分离**：定义全文、原则全文、主体短语和“下列”占位不再自指为条件；真实触发如审核合格、发现隐患、事故等级、受理申请、认为必要、沉没危险等进入 conditions。立即、及时、定期、每月、2/3年、2/5个工作日、作业前、返港后、开航前等进入 time_scope。
4. **阶段精确化**：申请备案和预开航条件归 pre_decision/service，许可决定归 decision，监督检查查验归 investigation，设备维护、装卸、拆解、应急、征用和费用承担归 execution，报告通报归 service，定义、目的和一般管理归 general。
5. **继承重建**：第16条第二款两项直接继承记录主干；第35条四项直接继承分类主干；第37条八项直接继承报告内容主干；第40条返还/补偿继承征用权限；第41条费用承担和开航前义务逐级继承真实前款。清除第21条root-36自引用及第38条末款错承较大/一般事故条件。
6. **表格与引文**：100条 table metadata 均正确，无表格/附件误标。原引文100/100准确；仅为8条同span拆分实例收窄 corrected_quote，未改动原文。

## 四、拆分、合并与拒绝决定

### 4.1 拒绝并合并（1条）

| # | norm_id | 处理 |
|---:|---|---|
| 46 | `external-audit-ff8080816f3cbb3c016f40df32460884-a25-p0-root-43` | 第25条第一款条件名词短语与root-44同span，无独立动作；拒绝独立成例，完整触发条件并入root-44。 |

### 4.2 已保留的合理拆分（8组）

| 条文 | 实例 | 处理 |
|---|---|---|
| 第21条 | root-36/root-37 | 船舶不得载运 / 码头装卸站不得装载，分属两个禁止主体；均收窄引文。 |
| 第25条 | root-46/root-47 | 海事管理机构查验权 / 有关单位和个人配合义务；均收窄引文。 |
| 第25条 | root-48 | 货物所有人或代理人到场、搬移、开拆、重封义务，独立于查验权。 |
| 第27条 | root-51/root-52 | 监督检查职责 / 发现不符后的制止义务；均收窄引文。 |
| 第40条 | root-91/root-92 | 征用权限 / 配合义务；均收窄引文。 |
| 第40条 | root-93/root-94 | 返还义务 / 补偿义务，分别保留。 |
| 第41条 | root-95/root-96 | 处置权限 / 费用承担义务，分别保留。 |
| 第16条 | root-26/root-27 | 垃圾记录簿2年 / 含油及有毒有害污水记录簿3年，并列义务分别保留。 |

### 4.3 清单与定义

- 第35条四项事故等级定义均保留为 definition，并直接继承分类主干，不逐项链式继承。
- 第37条八项是“应当包括”的报告必备内容，不是“有下列情形之一”的纯触发事由；保留为 duty 内容实例并直接继承报告引领句。第（八）项另保留“国务院交通运输主管部门规定应当报告”的条件。
- 第38条四款分别配置特别重大、重大、较大/一般事故的指挥机构成立职责及统一指挥下的部门应急处置，不合并不同等级和主体。

## 五、引文调整与置信度限制

- 收窄 `corrected_quote` 的实例共 **8** 条，行号：39, 40, 49, 50, 55, 56, 94, 95。均为同一 original span 内不同主体/动作的拆分，新引文仍是 normalized 条文连续原文。
- medium 共5条：《医疗废物管理条例》第56条军队卫生主管部门的规范制定权限；《防治船舶污染海洋环境管理条例》第29条义务主体未明示、第37条报告引领句主体未明示、第40条返还与补偿义务的主体由前款征用关系推定。五者原文和上下文均支持当前处理，无实体法争议。
- 无 `needs_legal_review`。本片未发现需要外部法律意见才能确定的实体法疑义。

## 六、100条逐条覆盖索引

完整修正模板、applicability、继承、证据和官方链接见同目录 [norm-c192.jsonl](<norm-c192.jsonl>)。

| # | norm_id | 判定 | 修正后模态/主体/阶段 | confidence | 核心理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a55-p0-root-150` | corrected | procedure / 未标明 / execution | high | 第55条是将特定活动产生的危害性废物纳入本条例管理的转致适用规则，不是监管调查程序；条文未明示单一行为主体，保留未标明，阶段应为管理执行。 |
| 2 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a56-p0-root-151` | corrected | power / 中国人民解放军卫生主管部门 / general | medium | 第56条由军队卫生主管部门参照本条例制定管理办法，属于规范制定权限配置，不能标为中立other；军队医疗卫生机构是规制对象，不是制定主体。 |
| 3 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a57-p0-root-152` | corrected | effect / 未标明 / general | high | 第57条是施行日期法律效果，不是other；动作去除条号，公布之日起这一时间口径应进入time_scope。 |
| 4 | `external-audit-ff8080816f3cbb3c016f40df32460884-a1-p0-root-1` | corrected | purpose / 国务院 / general | high | 第1条是立法目的和依据，purpose可保留；行政法规立法主体为国务院，目的全文不应进入action_key。 |
| 5 | `external-audit-ff8080816f3cbb3c016f40df32460884-a2-p0-root-2` | corrected | procedure / 未标明 / general | high | 第2条是适用范围规则，procedure和未标明主体可保留；action_key去除条号，适用事项已进入动作，不再自指为条件。 |
| 6 | `external-audit-ff8080816f3cbb3c016f40df32460884-a3-p0-root-3` | corrected | other / 未标明 / general | high | 第3条是防治原则，other可保留；动作去除条号，原则全文不应重复作为条件。 |
| 7 | `external-audit-ff8080816f3cbb3c016f40df32460884-a4-p0-root-4` | corrected | duty / 国务院交通运输主管部门 / general | high | 第4条第一款主体是国务院交通运输主管部门，不是国务院；主管防治工作是法定职责，整句不应复制为条件。 |
| 8 | `external-audit-ff8080816f3cbb3c016f40df32460884-a4-p1-root-5` | corrected | duty / 海事管理机构 / general | high | 第4条第二款主体明示为海事管理机构，具体监督管理职责宜记duty而非泛化procedure；条件清空。 |
| 9 | `external-audit-ff8080816f3cbb3c016f40df32460884-a5-p0-root-6` | corrected | duty / 国务院交通运输主管部门 / general | high | 第5条第一款主体是国务院交通运输主管部门，不是国务院；根据需要是规划编制条件，报批后公布实施须保留在动作中。 |
| 10 | `external-audit-ff8080816f3cbb3c016f40df32460884-a5-p1-root-7` | corrected | duty / 沿海设区的市级以上地方人民政府 / general | high | 第5条第二款主体应为沿海设区的市级以上地方人民政府；原条件只是主体残留，本地区实际情况才是适用条件。 |
| 11 | `external-audit-ff8080816f3cbb3c016f40df32460884-a6-p0-root-8` | corrected | duty / 国务院交通运输主管部门、沿海设区的市级以上地方人民政府 / general | high | 第6条是两个主体共同承担的应急机制和预案义务，不能仅标国务院；主体不应重复进入条件。 |
| 12 | `external-audit-ff8080816f3cbb3c016f40df32460884-a7-p0-root-9` | corrected | duty / 海事管理机构 / general | high | 第7条主体是海事管理机构，海洋主管部门是协同主体；原条件缺失，应补防治需要。 |
| 13 | `external-audit-ff8080816f3cbb3c016f40df32460884-a8-p0-root-10` | corrected | duty / 国务院交通运输主管部门、沿海设区的市级以上地方人民政府 / general | high | 第8条主体是国务院交通运输主管部门与沿海设区的市级以上地方人民政府，不能以国务院代替；主体残留条件应清除。 |
| 14 | `external-audit-ff8080816f3cbb3c016f40df32460884-a9-p0-root-11` | corrected | duty / 任何单位和个人 / service | high | 第9条义务主体是任何单位和个人，不是个人；发现污染或污染风险是触发条件，立即报告属service。 |
| 15 | `external-audit-ff8080816f3cbb3c016f40df32460884-a10-p0-root-12` | corrected | duty / 船舶 / execution | high | 第10条第一款义务对象是船舶的结构、设备、器材，主体应概括为船舶；不能保留未标明。 |
| 16 | `external-audit-ff8080816f3cbb3c016f40df32460884-a10-p1-root-13` | corrected | duty / 船舶 / execution | high | 第10条第二款主体是船舶；原条件错承第一款结构设备器材，且本款可独立适用，清除错误继承。 |
| 17 | `external-audit-ff8080816f3cbb3c016f40df32460884-a11-p0-root-14` | corrected | duty / 中国籍船舶的所有人、经营人或者管理人 / general | high | 第11条第一款主体明示为中国籍船舶的所有人、经营人或者管理人，不能标未标明；主体不应进入条件。 |
| 18 | `external-audit-ff8080816f3cbb3c016f40df32460884-a11-p1-root-15` | corrected | duty / 海事管理机构 / decision | high | 第11条第二款主体是海事管理机构；审核合格是发证条件，原条件错承船舶所有人等主体，阶段应为decision。 |
| 19 | `external-audit-ff8080816f3cbb3c016f40df32460884-a12-p0-root-16` | corrected | duty / 港口、码头、装卸站以及从事船舶修造的单位 / execution | high | 第12条主体是港口、码头、装卸站及修造单位，不是未标明；配备与保持良好状态是运行义务。 |
| 20 | `external-audit-ff8080816f3cbb3c016f40df32460884-a13-p0-root-17` | corrected | duty / 港口、码头、装卸站以及从事船舶修造、打捞、拆解等作业活动的单位 / execution | high | 第13条第一款主体明确，动作完整；主体残留条件应清除，配备设备器材属execution。 |
| 21 | `external-audit-ff8080816f3cbb3c016f40df32460884-a13-p1-root-18` | corrected | duty / 港口、码头、装卸站以及从事船舶修造、打捞、拆解等作业活动的单位 / execution | high | 第13条第二款是单位对自有设备的定期检查维护，不是行政investigation；应清理主体条件并提取定期。 |
| 22 | `external-audit-ff8080816f3cbb3c016f40df32460884-a14-p0-root-19` | corrected | duty / 船舶所有人、经营人或者管理人 / general | high | 第14条第一款主体是船舶所有人、经营人或者管理人；主体不应进入条件，预案制定备案属一般管理。 |
| 23 | `external-audit-ff8080816f3cbb3c016f40df32460884-a14-p1-root-20` | corrected | duty / 港口、码头、装卸站的经营人以及有关作业单位 / general | high | 第14条第二款主体是港口、码头、装卸站经营人及有关作业单位，与第一款不同；本款主体和备案对象均已明示，不需继承第一款。 |
| 24 | `external-audit-ff8080816f3cbb3c016f40df32460884-a14-p2-root-21` | corrected | duty / 船舶、港口、码头、装卸站以及其他有关作业单位 / execution | high | 第14条第三款主体是船舶、港口、码头、装卸站及其他作业单位；应急预案来自前两款，应同时继承两个来源，不能错承第二款主体条件。 |
| 25 | `external-audit-ff8080816f3cbb3c016f40df32460884-a15-p0-root-22` | corrected | duty / 船舶 / execution | high | 第15条第一款主体是船舶；排放海域和污染物范围是适用条件，不是主体本身。 |
| 26 | `external-audit-ff8080816f3cbb3c016f40df32460884-a15-p1-root-23` | corrected | duty / 船舶 / execution | high | 第15条第二款触发条件是污染物不符合前款排放要求，不是重复第一款排放范围；义务是排入接收设施或由接收单位接收。 |
| 27 | `external-audit-ff8080816f3cbb3c016f40df32460884-a15-p2-root-24` | corrected | prohibition / 船舶 / execution | high | 第15条第三款是独立禁止规范，主体为船舶；特别保护海域已进入动作，原条件错承第一款且错误继承第二款，应予清除。 |
| 28 | `external-audit-ff8080816f3cbb3c016f40df32460884-a16-p0-root-25` | corrected | duty / 船舶 / execution | high | 第16条第一款主体是船舶，处置污染物是记录义务适用语境；不能标未标明。 |
| 29 | `external-audit-ff8080816f3cbb3c016f40df32460884-a16-p1-root-26` | corrected | duty / 船舶 / execution | high | 第16条第二款第一项是船舶垃圾记录簿保留义务，主体应补为船舶，2年期限保留。 |
| 30 | `external-audit-ff8080816f3cbb3c016f40df32460884-a16-p1-root-27` | corrected | duty / 船舶 / execution | high | 第16条第二款第二项与垃圾记录簿义务并列，模态应为duty；应直接继承同款记录主干，而不是继承前一2年义务。 |
| 31 | `external-audit-ff8080816f3cbb3c016f40df32460884-a17-p0-root-28` | corrected | duty / 船舶污染物接收单位 / execution | high | 第17条第一句主体是船舶污染物接收单位；接收作业范围是条件，原未标明和空条件均应修正。 |
| 32 | `external-audit-ff8080816f3cbb3c016f40df32460884-a17-p0-root-29` | corrected | duty / 船舶污染物接收单位 / service | high | 第17条第二句仍是接收单位的报告义务，主体不能未标明；报告属service，继承同条接收作业语境。 |
| 33 | `external-audit-ff8080816f3cbb3c016f40df32460884-a18-p0-root-30` | corrected | duty / 船舶污染物接收单位 / execution | high | 第18条第一句主体是接收单位；接收污染物是适用条件，至少2年是单证留存期间。 |
| 34 | `external-audit-ff8080816f3cbb3c016f40df32460884-a18-p0-root-31` | corrected | duty / 船舶污染物接收单位 / service | high | 第18条第二句规定接收单证内容，主体承前为接收单位；内容要求不是中立other，也不应自指为条件。 |
| 35 | `external-audit-ff8080816f3cbb3c016f40df32460884-a18-p0-root-32` | corrected | duty / 船舶 / execution | high | 第18条第三句主体变为船舶，不是接收单位；保存单证属execution，继承单证内容语境。 |
| 36 | `external-audit-ff8080816f3cbb3c016f40df32460884-a19-p0-root-33` | corrected | duty / 船舶污染物接收单位 / execution | high | 第19条主体是船舶污染物接收单位；处理和每月备案是复合义务，不能标未标明，月度期间应提取。 |
| 37 | `external-audit-ff8080816f3cbb3c016f40df32460884-a20-p0-root-34` | corrected | duty / 从事船舶清舱、洗舱、油料供受、装卸、过驳、修造、打捞、拆解等作业活动的单位或者个人 / execution | high | 第20条第一款以从事列举作业活动者为义务主体，不能标未标明；作业范围应保留为条件。 |
| 38 | `external-audit-ff8080816f3cbb3c016f40df32460884-a20-p1-root-35` | corrected | duty / 从事前款规定的作业活动的人员 / execution | high | 第20条第二款人员义务以前款作业活动为条件，应继承root-34；原条件只是主体残留。 |
| 39 | `external-audit-ff8080816f3cbb3c016f40df32460884-a21-p0-root-36` | corrected | prohibition / 船舶 / execution | high | 第21条第一款第一分支禁止不适载船舶载运污染危害性货物；原动作混入码头、装卸站且自继承，必须拆分并清除自引用。 |
| 40 | `external-audit-ff8080816f3cbb3c016f40df32460884-a21-p0-root-37` | corrected | prohibition / 码头、装卸站 / execution | high | 第21条第一款第二分支主体是码头、装卸站，义务是不得为不适载船舶装载；与root-36同引文但主体动作不同，属合理拆分。 |
| 41 | `external-audit-ff8080816f3cbb3c016f40df32460884-a21-p1-root-38` | corrected | duty / 国家海事管理机构 / service | high | 第21条第二款由国家海事管理机构承担公布名录职责，不是国家这一泛称或中立other。 |
| 42 | `external-audit-ff8080816f3cbb3c016f40df32460884-a22-p0-root-39` | corrected | duty / 承运人、货物所有人或者代理人 / pre_decision | high | 第22条义务主体是承运人、货物所有人或者代理人；载运污染危害性货物是条件，申请审批属pre_decision。 |
| 43 | `external-audit-ff8080816f3cbb3c016f40df32460884-a23-p0-root-40` | corrected | duty / 载运污染危害性货物的船舶 / execution | high | 第23条主体是载运污染危害性货物的船舶；指定码头装卸站是履行义务的方式，不是主体。 |
| 44 | `external-audit-ff8080816f3cbb3c016f40df32460884-a24-p0-root-41` | corrected | duty / 货物所有人或者代理人 / service | high | 第24条第一款主体是货物所有人或者代理人；交付载运是条件，包装标志合规和单证记载是复合义务。 |
| 45 | `external-audit-ff8080816f3cbb3c016f40df32460884-a24-p1-root-42` | corrected | duty / 货物所有人或者代理人 / service | high | 第24条第二款针对危害性不明货物，主体仍是货物所有人或者代理人；评估并明确要求是交付前条件，继承同条交付语境。 |
| 46 | `external-audit-ff8080816f3cbb3c016f40df32460884-a25-p0-root-43` | rejected | 拒绝独立实例；并入root-44条件 | high | 第25条第一款root-43与root-44同span，root-43动作仅是“应当申报而未申报或者申报内容不符”的条件名词短语，不是独立行为；拒绝独立成例，完整触发条件已并入root-44的corrected_applicability.conditions。 |
| 47 | `external-audit-ff8080816f3cbb3c016f40df32460884-a25-p0-root-44` | corrected | permission / 海事管理机构 / investigation | high | 第25条第一款是海事管理机构的查验权限，不是duty；条件须完整保留未申报或申报不实两种择一触发情形。 |
| 48 | `external-audit-ff8080816f3cbb3c016f40df32460884-a25-p1-root-45` | corrected | duty / 货物所有人或者代理人 / investigation | high | 第25条第二款第一句义务主体是货物所有人或者代理人，不是海事管理机构；查验货物是触发条件。 |
| 49 | `external-audit-ff8080816f3cbb3c016f40df32460884-a25-p1-root-46` | corrected | permission / 海事管理机构 / investigation | high | 第25条第二款第二句前段是海事管理机构在认为必要时的查验权限；原动作拼入有关单位和个人，必须与配合义务拆分。 |
| 50 | `external-audit-ff8080816f3cbb3c016f40df32460884-a25-p1-root-47` | corrected | duty / 有关单位和个人 / investigation | high | 第25条第二款第二句后段是有关单位和个人的配合义务，不是个人单方义务；继承前段查验权限语境。 |
| 51 | `external-audit-ff8080816f3cbb3c016f40df32460884-a26-p0-root-48` | corrected | duty / 承运人、货物所有人或者代理人 / pre_decision | high | 第26条第一款主体是承运人、货物所有人或者代理人；过驳作业是适用条件，申请和附送材料属pre_decision。 |
| 52 | `external-audit-ff8080816f3cbb3c016f40df32460884-a26-p1-root-49` | corrected | duty / 海事管理机构 / decision | high | 第26条第二款是受理申请后的决定义务，主体正确；原条件只是申请主体残留，应改为受理申请并继承root-48。 |
| 53 | `external-audit-ff8080816f3cbb3c016f40df32460884-a26-p1-root-50` | corrected | permission / 海事管理机构 / decision | high | 第26条第二款后段是附两项条件的延期权限；2个工作日是条件，延长5个工作日才是本实例time_scope。 |
| 54 | `external-audit-ff8080816f3cbb3c016f40df32460884-a27-p0-root-51` | corrected | duty / 依法获得船舶油料供受作业资质的单位 / service | high | 第27条第一句主体是已获资质的单位，不能标未标明；资质是备案义务适用条件。 |
| 55 | `external-audit-ff8080816f3cbb3c016f40df32460884-a27-p0-root-52` | corrected | duty / 海事管理机构 / investigation | high | 第27条第二句前段是监督检查职责，应与发现不符后的制止义务拆分；原条件错承备案单位。 |
| 56 | `external-audit-ff8080816f3cbb3c016f40df32460884-a27-p0-root-53` | corrected | duty / 海事管理机构 / investigation | high | 第27条第二句后段以发现不符为触发条件，主体承前为海事管理机构；制止属investigation。 |
| 57 | `external-audit-ff8080816f3cbb3c016f40df32460884-a28-p0-root-54` | corrected | duty / 船舶燃油供给单位 / service | high | 第28条第一款主体明示为船舶燃油供给单位，不能标未标明；供受单证和样品提供属service。 |
| 58 | `external-audit-ff8080816f3cbb3c016f40df32460884-a28-p1-root-55` | corrected | duty / 船舶和船舶燃油供给单位 / execution | high | 第28条第二款主体是船舶和供油单位；单证3年与样品1年两个期间应分别保留，保存义务属execution。 |
| 59 | `external-audit-ff8080816f3cbb3c016f40df32460884-a29-p0-root-56` | corrected | duty / 未标明 / execution | medium | 第29条约束修造、水上拆解地点，但未明示责任主体；保留未标明，不强行推定为修造单位，动作补足地点合规。 |
| 60 | `external-audit-ff8080816f3cbb3c016f40df32460884-a30-p0-root-57` | corrected | duty / 从事船舶拆解的单位 / execution | high | 第30条第一款主体是从事船舶拆解的单位；拆解作业前是时间条件，不应与主体一起混入conditions。 |
| 61 | `external-audit-ff8080816f3cbb3c016f40df32460884-a30-p1-root-58` | corrected | duty / 从事船舶拆解的单位 / execution | high | 第30条第二款主体承前为拆解单位；及时是期间要求，清理和处理污染物属execution。 |
| 62 | `external-audit-ff8080816f3cbb3c016f40df32460884-a30-p2-root-59` | corrected | prohibition / 从事船舶拆解的单位 / execution | high | 第30条第三款禁止冲滩拆解，主体承前为拆解单位；原条件只是主体残留，继承第二款拆解语境。 |
| 63 | `external-audit-ff8080816f3cbb3c016f40df32460884-a31-p0-root-60` | corrected | prohibition / 船舶 / execution | high | 第31条第一款禁止主体是船舶，内水、领海是禁止行为地域范围；不能标未标明。 |
| 64 | `external-audit-ff8080816f3cbb3c016f40df32460884-a31-p1-root-61` | corrected | duty / 船舶 / execution | high | 第31条第二款承接船舶转移危险废物语境，但适用海域是其他管辖海域，不是内水领海禁止的例外；同意、航线、定时报告义务须完整保留。 |
| 65 | `external-audit-ff8080816f3cbb3c016f40df32460884-a32-p0-root-62` | corrected | duty / 船舶 / execution | high | 第32条第一句主体是船舶，倾倒废弃物是记录义务条件；不能标未标明。 |
| 66 | `external-audit-ff8080816f3cbb3c016f40df32460884-a32-p0-root-63` | corrected | duty / 船舶 / service | high | 第32条第二句主体承前为船舶；返港后是time_scope，提交报告属service。 |
| 67 | `external-audit-ff8080816f3cbb3c016f40df32460884-a33-p0-root-64` | corrected | duty / 船舶经营人 / pre_decision | high | 第33条第一款主体是船舶经营人；船舶类别是适用条件，作业前或进出港口前是签约期间。 |
| 68 | `external-audit-ff8080816f3cbb3c016f40df32460884-a33-p1-root-65` | corrected | duty / 污染清除作业单位 / execution | high | 第33条第二款主体是签约的污染清除作业单位；事故发生后及时清除是义务，原条件混入主体。 |
| 69 | `external-audit-ff8080816f3cbb3c016f40df32460884-a34-p0-root-66` | corrected | definition / 未标明 / general | high | 第34条是定义，definition保留；action_key去除条号，定义全文不应重复作为条件。 |
| 70 | `external-audit-ff8080816f3cbb3c016f40df32460884-a35-p0-root-67` | corrected | definition / 未标明 / general | high | 第35条引领句是事故等级分类，宜记definition；动作去除条号，下列四项分别继承本主干。 |
| 71 | `external-audit-ff8080816f3cbb3c016f40df32460884-a35-p1-一-68` | corrected | definition / 未标明 / general | high | 第35条第（一）项定义特别重大事故，应去除项号并直接继承分类主干；阈值属于定义内容，不整句自指为条件。 |
| 72 | `external-audit-ff8080816f3cbb3c016f40df32460884-a35-p2-二-69` | corrected | definition / 未标明 / general | high | 第35条第（二）项定义重大事故，应直接继承分类主干而非第（一）项；定义阈值保留在动作中。 |
| 73 | `external-audit-ff8080816f3cbb3c016f40df32460884-a35-p3-三-70` | corrected | definition / 未标明 / general | high | 第35条第（三）项定义较大事故，应直接继承分类主干而非第（二）项；定义阈值保留在动作中。 |
| 74 | `external-audit-ff8080816f3cbb3c016f40df32460884-a35-p4-四-71` | corrected | definition / 未标明 / general | high | 第35条第（四）项定义一般事故，应直接继承分类主干而非第（三）项；定义阈值保留在动作中。 |
| 75 | `external-audit-ff8080816f3cbb3c016f40df32460884-a36-p0-root-72` | corrected | duty / 船舶 / execution | high | 第36条第一款主体是船舶；两种事故地域情形应完整保留为择一条件，立即启动、控制清除和报告属应急处置。 |
| 76 | `external-audit-ff8080816f3cbb3c016f40df32460884-a36-p1-root-73` | corrected | duty / 船舶、码头、装卸站 / execution | high | 第36条第二款主体是船舶、码头、装卸站；发现可能污染是触发条件，原条件混入主体，且本款可独立适用。 |
| 77 | `external-audit-ff8080816f3cbb3c016f40df32460884-a36-p2-root-74` | corrected | duty / 海事管理机构 / investigation | high | 第36条第三款主体是接到报告的海事管理机构；核实和上报属investigation/service衔接，本稿按核实主导阶段记investigation。 |
| 78 | `external-audit-ff8080816f3cbb3c016f40df32460884-a37-p0-root-75` | corrected | duty / 未标明 / service | medium | 第37条引领句规定报告必备内容，但未明示报告主体；保留未标明，八项内容分别继承本主干，不再使用“下列”占位条件。 |
| 79 | `external-audit-ff8080816f3cbb3c016f40df32460884-a37-p1-一-76` | corrected | duty / 未标明 / service | high | 第37条第（一）项是报告必备内容，受引领句“应当包括”支配，不是中立other；主体继承报告主干。 |
| 80 | `external-audit-ff8080816f3cbb3c016f40df32460884-a37-p2-二-77` | corrected | duty / 未标明 / service | high | 第37条第（二）项是报告必备内容，应直接继承引领句而非第（一）项；删除自指条件。 |
| 81 | `external-audit-ff8080816f3cbb3c016f40df32460884-a37-p3-三-78` | corrected | duty / 未标明 / service | high | 第37条第（三）项是报告必备内容，应直接继承引领句而非第（二）项；时间地点气象水文是记载内容。 |
| 82 | `external-audit-ff8080816f3cbb3c016f40df32460884-a37-p4-四-79` | corrected | duty / 未标明 / service | high | 第37条第（四）项是报告必备内容，应直接继承引领句而非第（三）项；原因及初步判断应完整保留。 |
| 83 | `external-audit-ff8080816f3cbb3c016f40df32460884-a37-p5-五-80` | corrected | duty / 未标明 / service | high | 第37条第（五）项是报告必备内容，应直接继承引领句而非第（四）项；污染物概况应完整保留。 |
| 84 | `external-audit-ff8080816f3cbb3c016f40df32460884-a37-p6-六-81` | corrected | duty / 未标明 / service | high | 第37条第（六）项是报告必备内容，应直接继承引领句；原“下列”条件无实质内容。 |
| 85 | `external-audit-ff8080816f3cbb3c016f40df32460884-a37-p7-七-82` | corrected | duty / 未标明 / service | high | 第37条第（七）项是报告必备内容，应直接继承引领句而非第（六）项；措施、情况和救助要求须完整。 |
| 86 | `external-audit-ff8080816f3cbb3c016f40df32460884-a37-p8-八-83` | corrected | duty / 未标明 / service | high | 第37条第（八）项是开放性报告内容，主体不是国务院交通运输主管部门；该部门规定是适用条件，报告主体继承引领句。 |
| 87 | `external-audit-ff8080816f3cbb3c016f40df32460884-a37-p9-root-84` | corrected | duty / 船舶、有关单位 / service | high | 第37条末款主体是船舶、有关单位，不是部门；新情况出现是补报触发条件，及时补报属service。 |
| 88 | `external-audit-ff8080816f3cbb3c016f40df32460884-a38-p0-root-85` | corrected | duty / 国务院或者国务院授权国务院交通运输主管部门 / execution | high | 第38条第一款配置特别重大事故应急指挥机构成立职责，主体是国务院或其授权部门，不是中立other；事故等级是条件。 |
| 89 | `external-audit-ff8080816f3cbb3c016f40df32460884-a38-p1-root-86` | corrected | duty / 有关省、自治区、直辖市人民政府 / execution | high | 第38条第二款主体和动作正确，但遗漏重大事故触发条件，阶段应为execution。 |
| 90 | `external-audit-ff8080816f3cbb3c016f40df32460884-a38-p2-root-87` | corrected | duty / 有关设区的市级人民政府 / execution | high | 第38条第三款主体是有关设区的市级人民政府；较大、一般事故是择一触发条件，不能把主体混入条件。 |
| 91 | `external-audit-ff8080816f3cbb3c016f40df32460884-a38-p3-root-88` | corrected | duty / 有关部门、单位 / execution | high | 第38条第四款适用于各等级事故，不得继承第三款较大、一般事故条件；本款主体和指挥条件已明示。 |
| 92 | `external-audit-ff8080816f3cbb3c016f40df32460884-a39-p0-root-89` | corrected | duty / 船员 / execution | high | 第39条第一款义务主体是船员；沉没危险是条件，离船前是时间要求，不能标未标明。 |
| 93 | `external-audit-ff8080816f3cbb3c016f40df32460884-a39-p1-root-90` | corrected | duty / 船舶所有人、经营人或者管理人 / execution | high | 第39条第二款主体是船舶所有人、经营人或者管理人；沉没是触发条件，报告和清除义务应完整保留。 |
| 94 | `external-audit-ff8080816f3cbb3c016f40df32460884-a40-p0-root-91` | corrected | permission / 有关沿海设区的市级以上地方人民政府、海事管理机构 / execution | high | 第40条第一款前段是两类主体的征用权限，不能仅标机构；应与后段配合义务拆分，原动作拼入有关单位和个人。 |
| 95 | `external-audit-ff8080816f3cbb3c016f40df32460884-a40-p0-root-92` | corrected | duty / 有关单位和个人 / execution | high | 第40条第一款后段是有关单位和个人的配合义务，不是个人单方义务；继承前段征用权限语境。 |
| 96 | `external-audit-ff8080816f3cbb3c016f40df32460884-a40-p1-root-93` | corrected | duty / 有关沿海设区的市级以上地方人民政府、海事管理机构 / execution | medium | 第40条第二款第一句被动省略返还主体，依前款征用关系归为征用机关；条文未直接点名，故置信度medium。 |
| 97 | `external-audit-ff8080816f3cbb3c016f40df32460884-a40-p1-root-94` | corrected | duty / 有关沿海设区的市级以上地方人民政府、海事管理机构 / execution | medium | 第40条第二款第二句补偿主体被动省略，依前款征用关系归为征用机关；被征用或征用后毁损灭失是补偿条件。 |
| 98 | `external-audit-ff8080816f3cbb3c016f40df32460884-a41-p0-root-95` | corrected | permission / 海事管理机构 / execution | high | 第41条第一款前段是海事管理机构的事故处置权限，主体正确；原条件缺失，应补发生船舶污染事故。 |
| 99 | `external-audit-ff8080816f3cbb3c016f40df32460884-a41-p0-root-96` | corrected | duty / 造成海洋环境污染的船舶、有关作业单位 / execution | high | 第41条第一款后段是费用承担义务，责任主体是造成海洋环境污染的船舶、有关作业单位，不是海事管理机构；继承前款处置措施语境。 |
| 100 | `external-audit-ff8080816f3cbb3c016f40df32460884-a41-p1-root-97` | corrected | duty / 船舶 / pre_decision | high | 第41条第二款义务主体是需要承担费用的船舶，不是机构；开航前是期间要求，缴清或担保属开航前decision条件。 |

## 七、交付校验

- JSONL 共100行，norm_id 100/100唯一且与输入顺序一致；每条均含用户指定的9个字段。
- 99个 corrected 的模板与 applicability 均完整；1个 rejected 的修正对象为 null。所有非空继承目标均存在，且无自引用。
- 所有 corrected_quote 均为对应 normalized 条文的连续子串；所有 official_url 均取自 normalized 官方来源。
- 本轮只写 `reviews/round2/norm-review/results/norm-c192.jsonl` 与本报告，未修改 inventory、黄金集、源码或 Lean 文件。
