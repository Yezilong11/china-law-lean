# norm-c100 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c100.jsonl](<reviews/round2/norm-review/slices-compact/norm-c100.jsonl>) 全部 **100** 个实例，均为《中华人民共和国宪法》2018年修正文本第99—143条。
- 逐条比对 [constitution-2018.json](<data/normalized/constitution-2018.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖本片宪法条文；本片仍按其揭示的“对象冒充主体、条件丢失、动作残片、错误继承、清单碎片”同类风险逐条检查。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；全部 region=main、table={}。第124条组成规则扩展 corrected_quote 以合并3个清单成员，扩展引文亦为条文连续子串。constitution-2018 的 skipped_fragments=0。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%AE%AA%E6%B3%95%EF%BC%882018%E5%B9%B4%E4%BF%AE%E6%AD%A3%E6%96%87%E6%9C%AC%EF%BC%89&id=2c909fdd678bf17901678bf5a483004b)。
- 版本提示：normalized 元数据为 official_status=有效、published=2018-03-11、effective=2018-03-11；本报告按仓内2018年修正文本复核。
- 未修改 inventory、黄金集、源码或 normalized 数据；仅写入本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 95 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 79 |
| medium | 21 |
| low | 0 |

修正模板ID共 95 个且全部唯一；所有非空 corrected_inherited_from 引用均为仓库已存在 norm_id，无自引用。

## 三、主要缺陷与处理

1. **主体错配**：地方人大、人大常委、审计机关、监察机关、法院、检察院、自治机关、居民等真实主体，被“法律”“国家”“政府”“组织”“人员”“未标明”等泛称或对象替代，均按条文主语、职权主体或被动句施事者改正。
2. **模态重分层**：宪法职权归 power；明确“可以”归 permission；“有权”归 right；“应当/负责/协助”归 duty；“不得”归 prohibition；机关地位、组成、任期、组织以及国旗、国歌、国徽、首都宣示保留 other。
3. **动作与条件分离**：删除“第X条”污染、整句自指条件、“选举并且”“下列”“委员若干人”等残片；将法定权限、不抵触、闭会期间、不适当、国家计划指导、国务院批准、语言不通晓、办理刑事案件等真实前提移入 conditions。
4. **例外与时间范围**：第130条“法律规定的特别情况”进入 exceptions 并置 priority=exception；第106、124、129、135条补足任期参照或连续任职上限。
5. **继承清理**：第99条第二分句、第104条各职权、第109条审计权、第116条报批备案、第139条第二款等补足上下文继承；第101、102、113、141条等独立句清除错误继承。
6. **拆分、合并与拒绝**：第124条“主任/副主任/委员”3个清单碎片无独立谓语，拒绝独立成例并并入组成规则；其他复合职权在现有100行内保全完整内容，并在证据中注明工程上可进一步拆分。
7. **表格与碎片**：本片无表格规范或 skipped_fragments 恢复问题，table 均确认空对象；附件、税率表误隔离结论不适用于本片。

## 四、需工程修复清单

1. **上下文主体继承**：第99条第1款第2分句、第104条同段后续职权、第109条审计机关句、第116条报批句、第139条第2款需从句法主语而非末个名词解析主体。
2. **复合规范拆分**：第100条制定地方性法规与备案/报批、第101条选举与罢免、第103条组成与负责报告、第107条多项行政职权、第109条独立审计与负责、第115条地方职权与自治权、第116条报批与备案、第124/129/135条任期与连续任职禁止、第127/131/136条独立权与不受干涉、第132/137条两组领导/监督关系，宜在后续工程中一行为一模态。
3. **条件/例外结构化**：不得把整句规范复制为 condition；第113条“除……外”是范围限定而非例外，第130条“除法律规定的特别情况外”才是例外。
4. **清单合并**：第124条组成人员清单应与“监察委员会由下列人员组成”合并，成员不得独立生成 norm。
5. **阶段枚举**：第104、107条决定/任免、第116条批准、第129/135条任期禁止、第139条诉讼语言、第140条刑事办理等需统一 decision/review/investigation/execution 的边界。

## 五、需仲裁清单

- 无 `needs_legal_review` 实例；本片未发现必须提交外部法律仲裁的疑点。
- 以下为 schema/工程策略而非法律实体争议，建议项目层面仲裁：复合规范是否强制“一实体一模态”；声明性宪法规则的 actor_role 是否继续记录实体主语；decision 与 review 在批准、诉讼文书和审判活动上的边界。

## 六、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `constitution-2018-a99-p0-root-335` | constitution-2018 / 99 | corrected | high | duty / 地方各级人民代表大会 / 保证宪法、法律、行政法规的遵守和执行 / execution |
| 2 | `constitution-2018-a99-p0-root-336` | constitution-2018 / 99 | corrected | medium | power / 地方各级人民代表大会 / 通过和发布决议审查和决定地方的经济建设、文化建设和公共事业建设的计划 / general |
| 3 | `constitution-2018-a99-p1-root-337` | constitution-2018 / 99 | corrected | high | power / 县级以上的地方各级人民代表大会 / 审查和批准本行政区域内的国民经济和社会发展计划、预算以及它们的执行情况的报告 / decision |
| 4 | `constitution-2018-a99-p1-root-338` | constitution-2018 / 99 | corrected | high | right / 县级以上的地方各级人民代表大会 / 改变或者撤销本级人民代表大会常务委员会的决定 / decision |
| 5 | `constitution-2018-a99-p2-root-339` | constitution-2018 / 99 | corrected | high | permission / 民族乡的人民代表大会 / 采取适合民族特点的具体措施 / general |
| 6 | `constitution-2018-a100-p0-root-340` | constitution-2018 / 100 | corrected | medium | permission / 省、直辖市的人民代表大会和它们的常务委员会 / 制定地方性法规报全国人民代表大会常务委员会备案 / general |
| 7 | `constitution-2018-a100-p1-root-341` | constitution-2018 / 100 | corrected | medium | permission / 设区的市的人民代表大会和它们的常务委员会 / 制定地方性法规报本省、自治区人民代表大会常务委员会批准后施行 / general |
| 8 | `constitution-2018-a101-p0-root-342` | constitution-2018 / 101 | corrected | medium | power / 地方各级人民代表大会 / 分别选举并且有权罢免本级人民政府的省长和副省长、市长和副市长、县长和副县长、区长和副区长、乡长和副乡长、镇长和副镇长 / decision |
| 9 | `constitution-2018-a101-p1-root-343` | constitution-2018 / 101 | corrected | high | power / 县级以上的地方各级人民代表大会 / 选举并且有权罢免本级监察委员会主任、本级人民法院院长和本级人民检察院检察长 / decision |
| 10 | `constitution-2018-a101-p1-root-344` | constitution-2018 / 101 | corrected | medium | duty / 县级以上的地方各级人民代表大会、上级人民检察院检察长 / 报上级人民检察院检察长提请该级人民代表大会常务委员会批准 / decision |
| 11 | `constitution-2018-a102-p0-root-345` | constitution-2018 / 102 | corrected | high | other / 省、直辖市、设区的市的人民代表大会代表 / 受原选举单位的监督 / general |
| 12 | `constitution-2018-a102-p0-root-346` | constitution-2018 / 102 | corrected | high | other / 县、不设区的市、市辖区、乡、民族乡、镇的人民代表大会代表 / 受选民的监督 / general |
| 13 | `constitution-2018-a102-p1-root-347` | constitution-2018 / 102 | corrected | high | right / 地方各级人民代表大会代表的选举单位和选民 / 罢免由他们选出的代表 / decision |
| 14 | `constitution-2018-a103-p0-root-348` | constitution-2018 / 103 | corrected | medium | other / 县级以上的地方各级人民代表大会常务委员会 / 由主任、副主任若干人和委员若干人组成对本级人民代表大会负责并报告工作 / general |
| 15 | `constitution-2018-a103-p1-root-349` | constitution-2018 / 103 | corrected | high | power / 县级以上的地方各级人民代表大会 / 选举并有权罢免本级常务委员会的组成人员 / decision |
| 16 | `constitution-2018-a103-p2-root-350` | constitution-2018 / 103 | corrected | high | prohibition / 县级以上的地方各级人民代表大会常务委员会的组成人员 / 担任国家行政机关、监察机关、审判机关和检察机关的职务 / general |
| 17 | `constitution-2018-a104-p0-root-351` | constitution-2018 / 104 | corrected | high | power / 县级以上的地方各级人民代表大会常务委员会 / 讨论、决定本行政区域内各方面工作的重大事项 / decision |
| 18 | `constitution-2018-a104-p0-root-352` | constitution-2018 / 104 | corrected | high | power / 县级以上的地方各级人民代表大会常务委员会 / 监督本级人民政府、监察委员会、人民法院和人民检察院的工作 / general |
| 19 | `constitution-2018-a104-p0-root-353` | constitution-2018 / 104 | corrected | high | power / 县级以上的地方各级人民代表大会常务委员会 / 撤销本级人民政府的决定和命令 / decision |
| 20 | `constitution-2018-a104-p0-root-354` | constitution-2018 / 104 | corrected | high | power / 县级以上的地方各级人民代表大会常务委员会 / 撤销下一级人民代表大会的决议 / decision |
| 21 | `constitution-2018-a104-p0-root-355` | constitution-2018 / 104 | corrected | high | power / 县级以上的地方各级人民代表大会常务委员会 / 决定国家机关工作人员的任免 / decision |
| 22 | `constitution-2018-a104-p0-root-356` | constitution-2018 / 104 | corrected | high | power / 县级以上的地方各级人民代表大会常务委员会 / 罢免和补选上一级人民代表大会的个别代表 / decision |
| 23 | `constitution-2018-a105-p0-root-357` | constitution-2018 / 105 | corrected | high | other / 地方各级人民政府 / 是地方各级国家权力机关的执行机关是地方各级国家行政机关 / general |
| 24 | `constitution-2018-a105-p1-root-358` | constitution-2018 / 105 | corrected | high | other / 地方各级人民政府 / 实行省长、市长、县长、区长、乡长、镇长负责制 / general |
| 25 | `constitution-2018-a106-p0-root-359` | constitution-2018 / 106 | corrected | high | other / 地方各级人民政府 / 每届任期同本级人民代表大会每届任期相同 / general |
| 26 | `constitution-2018-a107-p0-root-360` | constitution-2018 / 107 | corrected | medium | power / 县级以上地方各级人民政府 / 管理本行政区域内的经济、教育、科学、文化、卫生、体育事业、城乡建设事业和财政、民政、公安、民族事务、司法行政、计划生育等行政工作发布决定和命令任免、培训、考核和奖惩行政工作人员 / execution |
| 27 | `constitution-2018-a107-p1-root-361` | constitution-2018 / 107 | corrected | high | power / 乡、民族乡、镇的人民政府 / 执行本级人民代表大会的决议和上级国家行政机关的决定和命令管理本行政区域内的行政工作 / execution |
| 28 | `constitution-2018-a107-p2-root-362` | constitution-2018 / 107 | corrected | high | power / 省、直辖市的人民政府 / 决定乡、民族乡、镇的建置和区域划分 / decision |
| 29 | `constitution-2018-a108-p0-root-363` | constitution-2018 / 108 | corrected | medium | right / 县级以上地方各级人民政府 / 改变或者撤销所属各工作部门和下级人民政府的决定 / decision |
| 30 | `constitution-2018-a109-p0-root-364` | constitution-2018 / 109 | corrected | high | power / 县级以上地方各级人民政府 / 设立审计机关 / general |
| 31 | `constitution-2018-a109-p0-root-365` | constitution-2018 / 109 | corrected | medium | power / 地方各级审计机关 / 独立行使审计监督权 / execution |
| 32 | `constitution-2018-a110-p0-root-366` | constitution-2018 / 110 | corrected | high | duty / 地方各级人民政府 / 对本级人民代表大会负责并报告工作 / general |
| 33 | `constitution-2018-a110-p0-root-367` | constitution-2018 / 110 | corrected | high | duty / 县级以上的地方各级人民政府 / 对本级人民代表大会常务委员会负责并报告工作 / general |
| 34 | `constitution-2018-a110-p1-root-368` | constitution-2018 / 110 | corrected | high | duty / 地方各级人民政府 / 对上一级国家行政机关负责并报告工作 / general |
| 35 | `constitution-2018-a110-p1-root-369` | constitution-2018 / 110 | corrected | high | other / 地方各级人民政府 / 都是国务院统一领导下的国家行政机关都服从国务院 / general |
| 36 | `constitution-2018-a111-p0-root-370` | constitution-2018 / 111 | corrected | high | other / 居民委员会或者村民委员会 / 是基层群众性自治组织 / general |
| 37 | `constitution-2018-a111-p0-root-371` | constitution-2018 / 111 | corrected | medium | power / 居民 / 选举居民委员会、村民委员会的主任、副主任和委员 / decision |
| 38 | `constitution-2018-a111-p0-root-372` | constitution-2018 / 111 | corrected | high | other / 居民委员会、村民委员会 / 同基层政权的相互关系由法律规定 / general |
| 39 | `constitution-2018-a111-p1-root-373` | constitution-2018 / 111 | corrected | high | duty / 居民委员会、村民委员会 / 设人民调解、治安保卫、公共卫生等委员会办理本居住地区的公共事务和公益事业调解民间纠纷协助维护社会治安并且向人民政府反映群众的意见、要求和提出建议 / general |
| 40 | `constitution-2018-a112-p0-root-374` | constitution-2018 / 112 | corrected | high | other / 民族自治地方的自治机关 / 是自治区、自治州、自治县的人民代表大会和人民政府 / general |
| 41 | `constitution-2018-a113-p0-root-375` | constitution-2018 / 113 | corrected | medium | duty / 自治区、自治州、自治县的人民代表大会 / 使其他居住在本行政区域内的民族有适当名额的代表 / general |
| 42 | `constitution-2018-a113-p1-root-376` | constitution-2018 / 113 | corrected | high | duty / 自治区、自治州、自治县的人民代表大会常务委员会 / 有实行区域自治的民族的公民担任主任或者副主任 / general |
| 43 | `constitution-2018-a114-p0-root-377` | constitution-2018 / 114 | corrected | medium | other / 自治区主席、自治州州长、自治县县长 / 由实行区域自治的民族的公民担任 / general |
| 44 | `constitution-2018-a115-p0-root-378` | constitution-2018 / 115 | corrected | medium | power / 自治区、自治州、自治县的自治机关 / 行使宪法第三章第五节规定的地方国家机关的职权行使自治权贯彻执行国家的法律、政策 / execution |
| 45 | `constitution-2018-a116-p0-root-379` | constitution-2018 / 116 | corrected | high | right / 民族自治地方的人民代表大会 / 制定自治条例和单行条例 / general |
| 46 | `constitution-2018-a116-p0-root-380` | constitution-2018 / 116 | corrected | medium | duty / 自治区的人民代表大会 / 将自治区的自治条例和单行条例报全国人民代表大会常务委员会批准后生效 / decision |
| 47 | `constitution-2018-a116-p0-root-381` | constitution-2018 / 116 | corrected | medium | duty / 自治州、自治县的人民代表大会 / 将自治州、自治县的自治条例和单行条例报省或者自治区的人民代表大会常务委员会批准后生效并报全国人民代表大会常务委员会备案 / decision |
| 48 | `constitution-2018-a117-p0-root-382` | constitution-2018 / 117 | corrected | high | right / 民族自治地方的自治机关 / 管理地方财政 / general |
| 49 | `constitution-2018-a117-p0-root-383` | constitution-2018 / 117 | corrected | high | duty / 民族自治地方的自治机关 / 自主地安排使用财政收入 / execution |
| 50 | `constitution-2018-a118-p0-root-384` | constitution-2018 / 118 | corrected | high | power / 民族自治地方的自治机关 / 自主地安排和管理地方性的经济建设事业 / execution |
| 51 | `constitution-2018-a118-p1-root-385` | constitution-2018 / 118 | confirmed_correct | high | 原模态、主体、动作、阶段、条件、例外、时间、继承及table均正确。 |
| 52 | `constitution-2018-a119-p0-root-386` | constitution-2018 / 119 | corrected | high | power / 民族自治地方的自治机关 / 自主地管理本地方的教育、科学、文化、卫生、体育事业保护和整理民族的文化遗产发展和繁荣民族文化 / execution |
| 53 | `constitution-2018-a120-p0-root-387` | constitution-2018 / 120 | corrected | high | permission / 民族自治地方的自治机关 / 组织本地方维护社会治安的公安部队 / general |
| 54 | `constitution-2018-a121-p0-root-388` | constitution-2018 / 121 | corrected | high | duty / 民族自治地方的自治机关 / 使用当地通用的一种或者几种语言文字 / execution |
| 55 | `constitution-2018-a122-p0-root-389` | constitution-2018 / 122 | corrected | high | duty / 国家 / 从财政、物资、技术等方面帮助各少数民族加速发展经济建设和文化建设事业 / general |
| 56 | `constitution-2018-a122-p1-root-390` | constitution-2018 / 122 | corrected | high | duty / 国家 / 帮助民族自治地方从当地民族中大量培养各级干部、各种专业人才和技术工人 / general |
| 57 | `constitution-2018-a123-p0-root-391` | constitution-2018 / 123 | corrected | high | other / 中华人民共和国各级监察委员会 / 是国家的监察机关 / general |
| 58 | `constitution-2018-a124-p0-root-392` | constitution-2018 / 124 | corrected | high | other / 中华人民共和国 / 设立国家监察委员会和地方各级监察委员会 / general |
| 59 | `constitution-2018-a124-p1-root-393` | constitution-2018 / 124 | corrected | high | other / 监察委员会 / 由主任、副主任若干人和委员若干人组成 / general |
| 60 | `constitution-2018-a124-p2-root-394` | constitution-2018 / 124 | rejected | high | 仅为“主任”清单成员，无独立规范谓语；已并入constitution-2018-a124-p1-root-393的action_key和corrected_quote。 |
| 61 | `constitution-2018-a124-p3-root-395` | constitution-2018 / 124 | rejected | high | 仅为“副主任若干人”清单成员，无独立规范谓语；已并入constitution-2018-a124-p1-root-393的action_key和corrected_quote。 |
| 62 | `constitution-2018-a124-p4-root-396` | constitution-2018 / 124 | rejected | high | 仅为“委员若干人”清单成员，无独立规范谓语；已并入constitution-2018-a124-p1-root-393的action_key和corrected_quote。 |
| 63 | `constitution-2018-a124-p5-root-397` | constitution-2018 / 124 | corrected | high | other / 监察委员会主任 / 每届任期同本级人民代表大会每届任期相同 / general |
| 64 | `constitution-2018-a124-p5-root-398` | constitution-2018 / 124 | corrected | high | prohibition / 国家监察委员会主任 / 连续任职超过两届 / general |
| 65 | `constitution-2018-a124-p6-root-399` | constitution-2018 / 124 | corrected | high | other / 监察委员会 / 组织和职权由法律规定 / general |
| 66 | `constitution-2018-a125-p0-root-400` | constitution-2018 / 125 | corrected | high | other / 中华人民共和国国家监察委员会 / 是最高监察机关 / general |
| 67 | `constitution-2018-a125-p1-root-401` | constitution-2018 / 125 | corrected | high | power / 国家监察委员会、上级监察委员会 / 国家监察委员会领导地方各级监察委员会的工作上级监察委员会领导下级监察委员会的工作 / general |
| 68 | `constitution-2018-a126-p0-root-402` | constitution-2018 / 126 | corrected | high | duty / 国家监察委员会 / 对全国人民代表大会和全国人民代表大会常务委员会负责 / general |
| 69 | `constitution-2018-a126-p0-root-403` | constitution-2018 / 126 | corrected | high | duty / 地方各级监察委员会 / 对产生它的国家权力机关和上一级监察委员会负责 / general |
| 70 | `constitution-2018-a127-p0-root-404` | constitution-2018 / 127 | corrected | medium | power / 监察委员会 / 独立行使监察权 / general |
| 71 | `constitution-2018-a127-p1-root-405` | constitution-2018 / 127 | corrected | medium | duty / 监察机关 / 与审判机关、检察机关、执法部门互相配合互相制约 / investigation |
| 72 | `constitution-2018-a128-p0-root-406` | constitution-2018 / 128 | corrected | high | other / 中华人民共和国人民法院 / 是国家的审判机关 / general |
| 73 | `constitution-2018-a129-p0-root-407` | constitution-2018 / 129 | corrected | high | other / 中华人民共和国 / 设立最高人民法院、地方各级人民法院和军事法院等专门人民法院 / general |
| 74 | `constitution-2018-a129-p1-root-408` | constitution-2018 / 129 | corrected | medium | prohibition / 最高人民法院院长 / 每届任期同全国人民代表大会每届任期相同连续任职不得超过两届 / general |
| 75 | `constitution-2018-a129-p2-root-409` | constitution-2018 / 129 | corrected | high | other / 人民法院 / 组织由法律规定 / general |
| 76 | `constitution-2018-a130-p0-root-410` | constitution-2018 / 130 | corrected | high | duty / 人民法院 / 审理案件一律公开进行 / review |
| 77 | `constitution-2018-a130-p0-root-411` | constitution-2018 / 130 | corrected | high | right / 被告人 / 获得辩护 / review |
| 78 | `constitution-2018-a131-p0-root-412` | constitution-2018 / 131 | corrected | high | power / 人民法院 / 独立行使审判权 / review |
| 79 | `constitution-2018-a132-p0-root-413` | constitution-2018 / 132 | corrected | high | other / 最高人民法院 / 是最高审判机关 / general |
| 80 | `constitution-2018-a132-p1-root-414` | constitution-2018 / 132 | corrected | high | power / 最高人民法院、上级人民法院 / 最高人民法院监督地方各级人民法院和专门人民法院的审判工作上级人民法院监督下级人民法院的审判工作 / review |
| 81 | `constitution-2018-a133-p0-root-415` | constitution-2018 / 133 | corrected | high | duty / 最高人民法院 / 对全国人民代表大会和全国人民代表大会常务委员会负责 / general |
| 82 | `constitution-2018-a133-p0-root-416` | constitution-2018 / 133 | corrected | high | duty / 地方各级人民法院 / 对产生它的国家权力机关负责 / general |
| 83 | `constitution-2018-a134-p0-root-417` | constitution-2018 / 134 | corrected | high | other / 中华人民共和国人民检察院 / 是国家的法律监督机关 / general |
| 84 | `constitution-2018-a135-p0-root-418` | constitution-2018 / 135 | corrected | high | other / 中华人民共和国 / 设立最高人民检察院、地方各级人民检察院和军事检察院等专门人民检察院 / general |
| 85 | `constitution-2018-a135-p1-root-419` | constitution-2018 / 135 | corrected | medium | prohibition / 最高人民检察院检察长 / 每届任期同全国人民代表大会每届任期相同连续任职不得超过两届 / general |
| 86 | `constitution-2018-a135-p2-root-420` | constitution-2018 / 135 | corrected | high | other / 人民检察院 / 组织由法律规定 / general |
| 87 | `constitution-2018-a136-p0-root-421` | constitution-2018 / 136 | corrected | high | power / 人民检察院 / 独立行使检察权 / general |
| 88 | `constitution-2018-a137-p0-root-422` | constitution-2018 / 137 | corrected | high | other / 最高人民检察院 / 是最高检察机关 / general |
| 89 | `constitution-2018-a137-p1-root-423` | constitution-2018 / 137 | corrected | high | power / 最高人民检察院、上级人民检察院 / 最高人民检察院领导地方各级人民检察院和专门人民检察院的工作上级人民检察院领导下级人民检察院的工作 / general |
| 90 | `constitution-2018-a138-p0-root-424` | constitution-2018 / 138 | corrected | high | duty / 最高人民检察院 / 对全国人民代表大会和全国人民代表大会常务委员会负责 / general |
| 91 | `constitution-2018-a138-p0-root-425` | constitution-2018 / 138 | corrected | high | duty / 地方各级人民检察院 / 对产生它的国家权力机关和上级人民检察院负责 / general |
| 92 | `constitution-2018-a139-p0-root-426` | constitution-2018 / 139 | corrected | high | right / 各民族公民 / 用本民族语言文字进行诉讼 / review |
| 93 | `constitution-2018-a139-p0-root-427` | constitution-2018 / 139 | corrected | high | duty / 人民法院和人民检察院 / 为诉讼参与人翻译 / review |
| 94 | `constitution-2018-a139-p1-root-428` | constitution-2018 / 139 | corrected | medium | duty / 人民法院 / 用当地通用的语言进行审理 / review |
| 95 | `constitution-2018-a139-p1-root-429` | constitution-2018 / 139 | confirmed_correct | high | 原模态、主体、动作、阶段、条件、例外、时间、继承及table均正确。 |
| 96 | `constitution-2018-a140-p0-root-430` | constitution-2018 / 140 | corrected | medium | duty / 人民法院、人民检察院和公安机关 / 分工负责互相配合互相制约以保证准确有效地执行法律 / execution |
| 97 | `constitution-2018-a141-p0-root-431` | constitution-2018 / 141 | corrected | high | other / 中华人民共和国国旗 / 是五星红旗 / general |
| 98 | `constitution-2018-a141-p1-root-432` | constitution-2018 / 141 | corrected | high | other / 中华人民共和国国歌 / 是《义勇军进行曲》 / general |
| 99 | `constitution-2018-a142-p0-root-433` | constitution-2018 / 142 | corrected | high | other / 中华人民共和国国徽 / 中间是五星照耀下的天安门周围是谷穗和齿轮 / general |
| 100 | `constitution-2018-a143-p0-root-434` | constitution-2018 / 143 | corrected | high | other / 中华人民共和国首都 / 是北京 / general |
