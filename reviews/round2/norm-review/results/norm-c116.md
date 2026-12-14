# norm-c116 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c116.jsonl](<reviews/round2/norm-review/slices-compact/norm-c116.jsonl>) 全部 **100** 个实例，均为《中华人民共和国刑法》2020年修正文本第69—102条。
- 逐条比对 [criminal-law-2020.json](<data/normalized/criminal-law-2020.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。切片100条的模板字段、quote和inherited_from与inventory完全一致。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖本片条文；本片仍按其所揭示的“对象冒充主体、条件丢失、动作残片、错误继承、清单碎片”同类风险逐条检查。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；全部 region=main、table={}。6 条因合并条件/定义清单而扩展 corrected_quote，扩展引文均经程序化连续子串校验。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92)。
- 版本提示：normalized 元数据为 official_status=有效、published=2020-12-26、effective=2021-03-01；本报告按仓内2020年修正文本复核。
- 未修改 inventory、黄金集、源码或 normalized 数据；仅写入本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 79 |
| rejected | 20 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 86 |
| medium | 14 |
| low | 0 |

修正字段分布（同一实例可涉及多个字段）：

| 字段 | 修正数 | 说明 |
|---|---:|---|
| 模态 | 36 | other泛化、效果/义务/禁止/定义/刑罚误判 |
| 主体角色 | 58 | 机关、义务人、被定义角色补足；对象冒充主体纠正 |
| 动作键 | 73 | 去条号/序号污染，补足行为对象，去状语残片 |
| 法律后果 | 1 | 第102条刑罚移入consequence |
| 阶段 | 37 | 决定、执行、调查、一般阶段重分层 |
| 优先级/例外标记 | 6 | 但书、免除、追诉期限例外标记 |
| 条件 | 75 | 去“下列”占位与整句自指，补足触发条件 |
| 例外 | 3 | 但书/特别规定进入例外 |
| 时间范围 | 27 | 补足程序窗口、起算点、法定期限 |
| 继承关系 | 34 | 删除自引用、错误串联，补足引导句/上下文继承 |
| 扩展引文 | 6 | 合并条件或定义清单，扩展为完整连续引文 |

## 三、主要缺陷与处理

1. **主体错配**：第69—71、74、77—89条补足人民法院、刑罚执行机关、执行机关、社区矫正机构等真实主体；第75、84、100条改列被宣告缓刑/假释者、受刑人员；第91—99条把“国家”“组织”“公司”“法律”等对象/泛称改为被定义角色或“未标明”。
2. **模态重分层**：数罪并罚执行与追诉期限规则归 effect/duty；第74、78条最低刑期、第81条不得假释、第82条非经程序不得假释归 prohibition；第91—99条定义归 definition；第102条归 penalty并把刑罚写入 consequence。
3. **动作与条件分离**：清除“第X条”“一/（一）”污染和“根据犯罪情况”等状语残片；第72条四项缓刑条件、第78条六项重大立功条件并入各自引导规范；第70、71、77、81、86条保留时间窗口、行为种类和情节要求。
4. **时间与例外**：第70、71、77、86条把程序窗口写入 time_scope；第73、78、81、83、87、89、100条保留期限、起算点或刑度条件；第81条特殊核准、第87条二十年后核准、第88条不受期限限制、第100条免除报告义务、第101条特别规定除外分别标注例外/优先结构。
5. **继承清理**：第75、84条各分项直接继承本条引导句，不再串联前一分项；第72条自引用清除；第83、86、89条独立句清除无关继承；第70、78、79、81、82、91、93、98、100条按实际上下文补足继承。
6. **拆分、合并与拒绝**：第72条4项条件、第78条6项重大立功表现、第91条3项公共财产、第92条4项私人财产、第95条3项重伤情形共20个清单成员无独立规范谓语，拒绝独立成例并并入引导规范；其他含独立义务/禁止/定义谓语的清单项保留。
7. **表格与碎片**：本片100条全部 region=main、table={}，无表格规范。skipped-fragments报告涉及的刑法附件一/二第452条不在本片范围；当前 inventory 的 criminal-law-2020.skipped_fragments 为0，未触发附件恢复分支。

## 四、已确认正确清单

| norm_id | 理由 |
|---|---|
| `criminal-law-2020-a79-p0-root-225` | normalized L1132（第79条）；inventory span 74-85；原quote逐字一致、region=main、table={}。prohibition/人民法院/减刑/decision与conditions“非经法定程序”均正确；quote逐字一致，table为空，无需修正。 |

## 五、已拒绝/合并清单

| norm_id | 原文片段 | 处理理由 |
|---|---|---|
| `criminal-law-2020-a72-p1-一-192` | （一）犯罪情节较轻； | “犯罪情节较轻”只是第七十二条缓刑条件的第（一）项，没有独立规范谓语；已并入root-190/191的conditions，不应独立成规范。 |
| `criminal-law-2020-a72-p2-二-193` | （二）有悔罪表现； | “有悔罪表现”只是缓刑条件的第（二）项，已并入root-190/191的conditions，不是独立义务、许可或定义。 |
| `criminal-law-2020-a72-p3-三-194` | （三）没有再犯罪的危险； | “没有再犯罪的危险”只是缓刑条件的第（三）项，已并入root-190/191的conditions；原实例把整项复制为条件，不能独立成规范。 |
| `criminal-law-2020-a72-p4-四-195` | （四）宣告缓刑对所居住社区没有重大不良影响。 | “宣告缓刑对所居住社区没有重大不良影响”只是缓刑条件的第（四）项，已并入root-190/191的conditions，不应独立成规范。 |
| `criminal-law-2020-a78-p1-一-213` | （一）阻止他人重大犯罪活动的； | “阻止他人重大犯罪活动”只是重大立功表现的第（一）项，已并入root-212的conditions，不是独立规范。 |
| `criminal-law-2020-a78-p2-二-214` | （二）检举监狱内外重大犯罪活动，经查证属实的； | “检举监狱内外重大犯罪活动，经查证属实”只是重大立功表现的第（二）项，已并入root-212的conditions。 |
| `criminal-law-2020-a78-p3-三-215` | （三）有发明创造或者重大技术革新的； | “有发明创造或者重大技术革新”只是重大立功表现的第（三）项，已并入root-212的conditions。 |
| `criminal-law-2020-a78-p4-四-216` | （四）在日常生产、生活中舍己救人的； | “在日常生产、生活中舍己救人”只是重大立功表现的第（四）项，已并入root-212的conditions。 |
| `criminal-law-2020-a78-p5-五-217` | （五）在抗御自然灾害或者排除重大事故中，有突出表现的； | “在抗御自然灾害或者排除重大事故中，有突出表现”只是重大立功表现的第（五）项，已并入root-212的conditions。 |
| `criminal-law-2020-a78-p6-六-218` | （六）对国家和社会有其他重大贡献的。 | “对国家和社会有其他重大贡献”只是重大立功表现的第（六）项，已并入root-212的conditions；actor不应为“国家”。 |
| `criminal-law-2020-a91-p1-一-258` | （一）国有财产； | “国有财产”只是公共财产定义的第（一）项，已并入root-257，不是独立规范。 |
| `criminal-law-2020-a91-p2-二-259` | （二）劳动群众集体所有的财产； | “劳动群众集体所有的财产”只是公共财产定义的第（二）项，已并入root-257。 |
| `criminal-law-2020-a91-p3-三-260` | （三）用于扶贫和其他公益事业的社会捐助或者专项基金的财产。 | “用于扶贫和其他公益事业的社会捐助或者专项基金的财产”只是公共财产定义的第（三）项，已并入root-257。 |
| `criminal-law-2020-a92-p1-一-263` | （一）公民的合法收入、储蓄、房屋和其他生活资料； | “公民的合法收入、储蓄、房屋和其他生活资料”只是私人财产定义的第（一）项，已并入root-262。 |
| `criminal-law-2020-a92-p2-二-264` | （二）依法归个人、家庭所有的生产资料； | “依法归个人、家庭所有的生产资料”只是私人财产定义的第（二）项，已并入root-262。 |
| `criminal-law-2020-a92-p3-三-265` | （三）个体户和私营企业的合法财产； | “个体户和私营企业的合法财产”只是私人财产定义的第（三）项，已并入root-262；actor不应为“企业”。 |
| `criminal-law-2020-a92-p4-四-266` | （四）依法归个人所有的股份、股票、债券和其他财产。 | “依法归个人所有的股份、股票、债券和其他财产”只是私人财产定义的第（四）项，已并入root-262。 |
| `criminal-law-2020-a95-p1-一-271` | （一）使人肢体残废或者毁人容貌的； | “使人肢体残废或者毁人容貌”只是重伤定义的第（一）项，已并入root-270。 |
| `criminal-law-2020-a95-p2-二-272` | （二）使人丧失听觉、视觉或者其他器官机能的； | “使人丧失听觉、视觉或者其他器官机能”只是重伤定义的第（二）项，已并入root-270。 |
| `criminal-law-2020-a95-p3-三-273` | （三）其他对于人身健康有重大伤害的。 | “其他对于人身健康有重大伤害”只是重伤定义的第（三）项，已并入root-270。 |

## 六、需工程/建模口径确认

- 无 `needs_legal_review` 实例；本片未发现必须提交外部法律仲裁的实体疑点。
- 中置信度项主要涉及阶段枚举与主体补足：第76、85条复合社区矫正/法院宣告主体；第78、79、81—82条把减刑、假释裁定归 decision；第87—88条追诉期限规则归 investigation；第91—95条定义清单采用“引导规范合并成员”的粒度。上述处理已在JSONL给出完整可落地修正。
- 清单成员一律拒绝独立成例是本次建模口径；若项目要求保留 sub-items，应将本报告拒绝的20条改为父规范的结构化子项，而不是独立norm。

## 七、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `criminal-law-2020-a69-p1-root-184` | criminal-law-2020 / 69 | corrected | high | effect / 刑罚执行机关 / 数罪并罚中有有期徒刑和拘役时执行有期徒刑 / execution |
| 2 | `criminal-law-2020-a69-p1-root-185` | criminal-law-2020 / 69 | corrected | high | duty / 刑罚执行机关 / 有期徒刑、拘役执行完毕后继续执行管制 / execution |
| 3 | `criminal-law-2020-a69-p2-root-186` | criminal-law-2020 / 69 | corrected | high | duty / 刑罚执行机关 / 执行附加刑，种类相同的合并执行，种类不同的分别执行 / execution |
| 4 | `criminal-law-2020-a70-p0-root-187` | criminal-law-2020 / 70 | corrected | high | duty / 人民法院 / 对新发现的罪作出判决，并依照第六十九条决定前后两个判决的执行刑罚 / decision |
| 5 | `criminal-law-2020-a70-p0-root-188` | criminal-law-2020 / 70 | corrected | high | duty / 人民法院 / 将已经执行的刑期计算在新判决决定的刑期以内 / decision |
| 6 | `criminal-law-2020-a71-p0-root-189` | criminal-law-2020 / 71 | corrected | high | duty / 人民法院 / 对新犯的罪作出判决，并依照第六十九条决定前罪未执行刑罚与后罪刑罚的执行刑罚 / decision |
| 7 | `criminal-law-2020-a72-p0-root-190` | criminal-law-2020 / 72 | corrected | high | permission / 人民法院 / 宣告缓刑 / decision |
| 8 | `criminal-law-2020-a72-p0-root-191` | criminal-law-2020 / 72 | corrected | high | duty / 人民法院 / 对符合条件的不满十八周岁者、怀孕妇女和已满七十五周岁者宣告缓刑 / decision |
| 9 | `criminal-law-2020-a72-p1-一-192` | criminal-law-2020 / 72 | rejected | high | “犯罪情节较轻”只是第七十二条缓刑条件的第（一）项，没有独立规范谓语；已并入root-190/191的conditions，不应独立成规范。 |
| 10 | `criminal-law-2020-a72-p2-二-193` | criminal-law-2020 / 72 | rejected | high | “有悔罪表现”只是缓刑条件的第（二）项，已并入root-190/191的conditions，不是独立义务、许可或定义。 |
| 11 | `criminal-law-2020-a72-p3-三-194` | criminal-law-2020 / 72 | rejected | high | “没有再犯罪的危险”只是缓刑条件的第（三）项，已并入root-190/191的conditions；原实例把整项复制为条件，不能独立成规范。 |
| 12 | `criminal-law-2020-a72-p4-四-195` | criminal-law-2020 / 72 | rejected | high | “宣告缓刑对所居住社区没有重大不良影响”只是缓刑条件的第（四）项，已并入root-190/191的conditions，不应独立成规范。 |
| 13 | `criminal-law-2020-a72-p5-root-196` | criminal-law-2020 / 72 | corrected | high | permission / 人民法院 / 根据犯罪情况在宣告缓刑时禁止犯罪分子在缓刑考验期限内从事特定活动、进入特定区域场所、接触特定的人 / decision |
| 14 | `criminal-law-2020-a72-p5-root-197` | criminal-law-2020 / 72 | corrected | high | prohibition / 被宣告缓刑的犯罪分子 / 在缓刑考验期限内从事被禁止的特定活动、进入被禁止的特定区域场所、接触被禁止的特定的人 / execution |
| 15 | `criminal-law-2020-a72-p6-root-198` | criminal-law-2020 / 72 | corrected | high | duty / 刑罚执行机关 / 执行被宣告缓刑犯罪分子的附加刑 / execution |
| 16 | `criminal-law-2020-a73-p0-root-199` | criminal-law-2020 / 73 | corrected | high | other / 未标明 / 拘役的缓刑考验期限为原判刑期以上一年以下且不少于二个月 / general |
| 17 | `criminal-law-2020-a73-p1-root-200` | criminal-law-2020 / 73 | corrected | high | other / 未标明 / 有期徒刑的缓刑考验期限为原判刑期以上五年以下且不少于一年 / general |
| 18 | `criminal-law-2020-a73-p2-root-201` | criminal-law-2020 / 73 | corrected | high | effect / 未标明 / 缓刑考验期限从判决确定之日起计算 / decision |
| 19 | `criminal-law-2020-a74-p0-root-202` | criminal-law-2020 / 74 | corrected | high | prohibition / 人民法院 / 对累犯和犯罪集团的首要分子适用缓刑 / decision |
| 20 | `criminal-law-2020-a75-p0-root-203` | criminal-law-2020 / 75 | corrected | high | duty / 被宣告缓刑的犯罪分子 / 遵守本法第七十五条各项规定 / execution |
| 21 | `criminal-law-2020-a75-p1-一-204` | criminal-law-2020 / 75 | corrected | high | duty / 被宣告缓刑的犯罪分子 / 遵守法律、行政法规并服从监督 / execution |
| 22 | `criminal-law-2020-a75-p2-二-205` | criminal-law-2020 / 75 | corrected | high | duty / 被宣告缓刑的犯罪分子 / 按照考察机关的规定报告自己的活动情况 / execution |
| 23 | `criminal-law-2020-a75-p3-三-206` | criminal-law-2020 / 75 | corrected | high | duty / 被宣告缓刑的犯罪分子 / 遵守考察机关关于会客的规定 / execution |
| 24 | `criminal-law-2020-a75-p4-四-207` | criminal-law-2020 / 75 | corrected | high | duty / 被宣告缓刑的犯罪分子 / 离开所居住的市、县或者迁居时报经考察机关批准 / execution |
| 25 | `criminal-law-2020-a76-p0-root-208` | criminal-law-2020 / 76 | corrected | medium | effect / 社区矫正机构、人民法院 / 实行社区矫正；无第七十七条规定情形时缓刑考验期满不再执行原判刑罚并公开宣告 / execution |
| 26 | `criminal-law-2020-a77-p0-root-209` | criminal-law-2020 / 77 | corrected | high | duty / 人民法院 / 撤销缓刑，对新犯或者新发现的罪作出判决并依照第六十九条数罪并罚 / decision |
| 27 | `criminal-law-2020-a77-p1-root-210` | criminal-law-2020 / 77 | corrected | high | duty / 人民法院 / 撤销缓刑并执行原判刑罚 / decision |
| 28 | `criminal-law-2020-a78-p0-root-211` | criminal-law-2020 / 78 | corrected | medium | permission / 人民法院 / 减刑 / decision |
| 29 | `criminal-law-2020-a78-p0-root-212` | criminal-law-2020 / 78 | corrected | high | duty / 人民法院 / 对具有重大立功表现的犯罪分子减刑 / decision |
| 30 | `criminal-law-2020-a78-p1-一-213` | criminal-law-2020 / 78 | rejected | high | “阻止他人重大犯罪活动”只是重大立功表现的第（一）项，已并入root-212的conditions，不是独立规范。 |
| 31 | `criminal-law-2020-a78-p2-二-214` | criminal-law-2020 / 78 | rejected | high | “检举监狱内外重大犯罪活动，经查证属实”只是重大立功表现的第（二）项，已并入root-212的conditions。 |
| 32 | `criminal-law-2020-a78-p3-三-215` | criminal-law-2020 / 78 | rejected | high | “有发明创造或者重大技术革新”只是重大立功表现的第（三）项，已并入root-212的conditions。 |
| 33 | `criminal-law-2020-a78-p4-四-216` | criminal-law-2020 / 78 | rejected | high | “在日常生产、生活中舍己救人”只是重大立功表现的第（四）项，已并入root-212的conditions。 |
| 34 | `criminal-law-2020-a78-p5-五-217` | criminal-law-2020 / 78 | rejected | high | “在抗御自然灾害或者排除重大事故中，有突出表现”只是重大立功表现的第（五）项，已并入root-212的conditions。 |
| 35 | `criminal-law-2020-a78-p6-六-218` | criminal-law-2020 / 78 | rejected | high | “对国家和社会有其他重大贡献”只是重大立功表现的第（六）项，已并入root-212的conditions；actor不应为“国家”。 |
| 36 | `criminal-law-2020-a78-p7-root-219` | criminal-law-2020 / 78 | corrected | medium | prohibition / 人民法院 / 将减刑以后实际执行的刑期确定少于法定期限 / decision |
| 37 | `criminal-law-2020-a78-p8-一-220` | criminal-law-2020 / 78 | corrected | high | prohibition / 人民法院 / 将判处管制、拘役、有期徒刑的减刑后实际执行刑期确定少于原判刑期二分之一 / decision |
| 38 | `criminal-law-2020-a78-p9-二-221` | criminal-law-2020 / 78 | corrected | high | prohibition / 人民法院 / 将判处无期徒刑的减刑后实际执行刑期确定少于十三年 / decision |
| 39 | `criminal-law-2020-a78-p10-三-222` | criminal-law-2020 / 78 | corrected | high | prohibition / 人民法院 / 将限制减刑的死刑缓期执行犯罪分子的实际执行刑期确定少于法定最低期限 / decision |
| 40 | `criminal-law-2020-a79-p0-root-223` | criminal-law-2020 / 79 | corrected | medium | procedure / 执行机关 / 向中级以上人民法院提出减刑建议书 / decision |
| 41 | `criminal-law-2020-a79-p0-root-224` | criminal-law-2020 / 79 | corrected | high | duty / 中级以上人民法院 / 组成合议庭审理减刑建议，对确有悔改或者立功事实的裁定予以减刑 / decision |
| 42 | `criminal-law-2020-a79-p0-root-225` | criminal-law-2020 / 79 | confirmed_correct | high | 原模态、主体、动作、阶段、条件、继承及table均正确。 |
| 43 | `criminal-law-2020-a80-p0-root-226` | criminal-law-2020 / 80 | corrected | high | effect / 未标明 / 无期徒刑减为有期徒刑的刑期从裁定减刑之日起计算 / decision |
| 44 | `criminal-law-2020-a81-p0-root-227` | criminal-law-2020 / 81 | corrected | medium | permission / 人民法院 / 假释 / decision |
| 45 | `criminal-law-2020-a81-p0-root-228` | criminal-law-2020 / 81 | corrected | medium | permission / 最高人民法院 / 核准特殊情况下的假释不受上述执行刑期限制 / decision |
| 46 | `criminal-law-2020-a81-p1-root-229` | criminal-law-2020 / 81 | corrected | high | prohibition / 人民法院 / 对累犯以及因特定暴力性犯罪被判处十年以上有期徒刑、无期徒刑的犯罪分子适用假释 / decision |
| 47 | `criminal-law-2020-a81-p2-root-230` | criminal-law-2020 / 81 | corrected | high | duty / 人民法院 / 决定假释时考虑犯罪分子假释后对所居住社区的影响 / decision |
| 48 | `criminal-law-2020-a82-p0-root-231` | criminal-law-2020 / 82 | corrected | medium | procedure / 执行机关、中级以上人民法院 / 依照本法第七十九条规定的程序进行假释 / decision |
| 49 | `criminal-law-2020-a82-p0-root-232` | criminal-law-2020 / 82 | corrected | high | prohibition / 人民法院 / 未经法定程序假释 / decision |
| 50 | `criminal-law-2020-a83-p0-root-233` | criminal-law-2020 / 83 | corrected | high | effect / 未标明 / 有期徒刑的假释考验期限为没有执行完毕的刑期 / decision |
| 51 | `criminal-law-2020-a83-p0-root-234` | criminal-law-2020 / 83 | corrected | high | effect / 未标明 / 无期徒刑的假释考验期限为十年 / decision |
| 52 | `criminal-law-2020-a83-p1-root-235` | criminal-law-2020 / 83 | corrected | high | effect / 未标明 / 假释考验期限从假释之日起计算 / execution |
| 53 | `criminal-law-2020-a84-p0-root-236` | criminal-law-2020 / 84 | corrected | high | duty / 被宣告假释的犯罪分子 / 遵守本法第八十四条各项规定 / execution |
| 54 | `criminal-law-2020-a84-p1-一-237` | criminal-law-2020 / 84 | corrected | high | duty / 被宣告假释的犯罪分子 / 遵守法律、行政法规并服从监督 / execution |
| 55 | `criminal-law-2020-a84-p2-二-238` | criminal-law-2020 / 84 | corrected | high | duty / 被宣告假释的犯罪分子 / 按照监督机关的规定报告自己的活动情况 / execution |
| 56 | `criminal-law-2020-a84-p3-三-239` | criminal-law-2020 / 84 | corrected | high | duty / 被宣告假释的犯罪分子 / 遵守监督机关关于会客的规定 / execution |
| 57 | `criminal-law-2020-a84-p4-四-240` | criminal-law-2020 / 84 | corrected | high | duty / 被宣告假释的犯罪分子 / 离开所居住的市、县或者迁居时报经监督机关批准 / execution |
| 58 | `criminal-law-2020-a85-p0-root-241` | criminal-law-2020 / 85 | corrected | medium | effect / 社区矫正机构、人民法院 / 实行社区矫正；无第八十六条规定情形时假释考验期满认为原判刑罚已经执行完毕并公开宣告 / execution |
| 59 | `criminal-law-2020-a86-p0-root-242` | criminal-law-2020 / 86 | corrected | high | duty / 人民法院 / 撤销假释并依照第七十一条数罪并罚 / decision |
| 60 | `criminal-law-2020-a86-p1-root-243` | criminal-law-2020 / 86 | corrected | high | duty / 人民法院 / 撤销假释并依照第七十条数罪并罚 / decision |
| 61 | `criminal-law-2020-a86-p2-root-244` | criminal-law-2020 / 86 | corrected | high | duty / 人民法院 / 依照法定程序撤销假释并收监执行未执行完毕的刑罚 / decision |
| 62 | `criminal-law-2020-a87-p0-root-245` | criminal-law-2020 / 87 | corrected | high | effect / 未标明 / 犯罪经过法定期限不再追诉 / general |
| 63 | `criminal-law-2020-a87-p1-一-246` | criminal-law-2020 / 87 | corrected | high | effect / 未标明 / 法定最高刑不满五年有期徒刑的犯罪经过五年不再追诉 / general |
| 64 | `criminal-law-2020-a87-p2-二-247` | criminal-law-2020 / 87 | corrected | high | effect / 未标明 / 法定最高刑五年以上不满十年有期徒刑的犯罪经过十年不再追诉 / general |
| 65 | `criminal-law-2020-a87-p3-三-248` | criminal-law-2020 / 87 | corrected | high | effect / 未标明 / 法定最高刑十年以上有期徒刑的犯罪经过十五年不再追诉 / general |
| 66 | `criminal-law-2020-a87-p4-四-249` | criminal-law-2020 / 87 | corrected | high | effect / 未标明 / 法定最高刑为无期徒刑、死刑的犯罪经过二十年不再追诉 / general |
| 67 | `criminal-law-2020-a87-p4-四-250` | criminal-law-2020 / 87 | corrected | medium | duty / 人民检察院 / 报请最高人民检察院核准追诉 / investigation |
| 68 | `criminal-law-2020-a88-p0-root-251` | criminal-law-2020 / 88 | corrected | medium | effect / 犯罪嫌疑人、被告人 / 逃避侦查或者审判的不受追诉期限限制 / investigation |
| 69 | `criminal-law-2020-a88-p1-root-252` | criminal-law-2020 / 88 | corrected | medium | effect / 人民法院、人民检察院、公安机关 / 被害人在追诉期限内提出控告而应当立案不予立案的不受追诉期限限制 / investigation |
| 70 | `criminal-law-2020-a89-p0-root-253` | criminal-law-2020 / 89 | corrected | high | effect / 未标明 / 追诉期限从犯罪之日起计算 / investigation |
| 71 | `criminal-law-2020-a89-p0-root-254` | criminal-law-2020 / 89 | corrected | high | effect / 未标明 / 连续或者继续状态的犯罪追诉期限从犯罪行为终了之日起计算 / investigation |
| 72 | `criminal-law-2020-a89-p1-root-255` | criminal-law-2020 / 89 | corrected | high | effect / 犯罪分子 / 前罪追诉期限从犯后罪之日起计算 / investigation |
| 73 | `criminal-law-2020-a90-p0-root-256` | criminal-law-2020 / 90 | corrected | high | permission / 自治区或者省的人民代表大会 / 根据当地民族政治、经济、文化特点和本法基本原则制定变通或者补充规定，报请全国人民代表大会常务委员会批准施行 / general |
| 74 | `criminal-law-2020-a91-p0-root-257` | criminal-law-2020 / 91 | corrected | high | definition / 未标明 / 公共财产包括国有财产、劳动群众集体所有的财产、用于扶贫和其他公益事业的社会捐助或者专项基金的财产 / general |
| 75 | `criminal-law-2020-a91-p1-一-258` | criminal-law-2020 / 91 | rejected | high | “国有财产”只是公共财产定义的第（一）项，已并入root-257，不是独立规范。 |
| 76 | `criminal-law-2020-a91-p2-二-259` | criminal-law-2020 / 91 | rejected | high | “劳动群众集体所有的财产”只是公共财产定义的第（二）项，已并入root-257。 |
| 77 | `criminal-law-2020-a91-p3-三-260` | criminal-law-2020 / 91 | rejected | high | “用于扶贫和其他公益事业的社会捐助或者专项基金的财产”只是公共财产定义的第（三）项，已并入root-257。 |
| 78 | `criminal-law-2020-a91-p4-root-261` | criminal-law-2020 / 91 | corrected | high | definition / 未标明 / 国家机关、国有公司、企业、集体企业和人民团体管理、使用或者运输中的私人财产以公共财产论 / general |
| 79 | `criminal-law-2020-a92-p0-root-262` | criminal-law-2020 / 92 | corrected | high | definition / 未标明 / 公民私人所有的财产包括公民合法收入、储蓄、房屋和其他生活资料，依法归个人、家庭所有的生产资料，个体户和私营企业的合法财产，以及依法归个人所有的股份、股票、债券和其他财产 / general |
| 80 | `criminal-law-2020-a92-p1-一-263` | criminal-law-2020 / 92 | rejected | high | “公民的合法收入、储蓄、房屋和其他生活资料”只是私人财产定义的第（一）项，已并入root-262。 |
| 81 | `criminal-law-2020-a92-p2-二-264` | criminal-law-2020 / 92 | rejected | high | “依法归个人、家庭所有的生产资料”只是私人财产定义的第（二）项，已并入root-262。 |
| 82 | `criminal-law-2020-a92-p3-三-265` | criminal-law-2020 / 92 | rejected | high | “个体户和私营企业的合法财产”只是私人财产定义的第（三）项，已并入root-262；actor不应为“企业”。 |
| 83 | `criminal-law-2020-a92-p4-四-266` | criminal-law-2020 / 92 | rejected | high | “依法归个人所有的股份、股票、债券和其他财产”只是私人财产定义的第（四）项，已并入root-262。 |
| 84 | `criminal-law-2020-a93-p0-root-267` | criminal-law-2020 / 93 | corrected | high | definition / 国家工作人员 / 国家工作人员是指国家机关中从事公务的人员 / general |
| 85 | `criminal-law-2020-a93-p1-root-268` | criminal-law-2020 / 93 | corrected | medium | definition / 国家工作人员 / 国有公司、企业、事业单位、人民团体中从事公务的人员，委派到非国有单位从事公务的人员，以及其他依照法律从事公务的人员以国家工作人员论 / general |
| 86 | `criminal-law-2020-a94-p0-root-269` | criminal-law-2020 / 94 | corrected | high | definition / 司法工作人员 / 司法工作人员是指有侦查、检察、审判、监管职责的工作人员 / general |
| 87 | `criminal-law-2020-a95-p0-root-270` | criminal-law-2020 / 95 | corrected | high | definition / 未标明 / 重伤是指使人肢体残废或者毁人容貌、使人丧失听觉视觉或者其他器官机能、其他对人身健康有重大伤害的伤害 / general |
| 88 | `criminal-law-2020-a95-p1-一-271` | criminal-law-2020 / 95 | rejected | high | “使人肢体残废或者毁人容貌”只是重伤定义的第（一）项，已并入root-270。 |
| 89 | `criminal-law-2020-a95-p2-二-272` | criminal-law-2020 / 95 | rejected | high | “使人丧失听觉、视觉或者其他器官机能”只是重伤定义的第（二）项，已并入root-270。 |
| 90 | `criminal-law-2020-a95-p3-三-273` | criminal-law-2020 / 95 | rejected | high | “其他对于人身健康有重大伤害”只是重伤定义的第（三）项，已并入root-270。 |
| 91 | `criminal-law-2020-a96-p0-root-274` | criminal-law-2020 / 96 | corrected | high | definition / 未标明 / 违反国家规定是指违反全国人民代表大会及其常务委员会制定的法律和决定，国务院制定的行政法规、规定的行政措施、发布的决定和命令 / general |
| 92 | `criminal-law-2020-a97-p0-root-275` | criminal-law-2020 / 97 | corrected | high | definition / 首要分子 / 首要分子是指在犯罪集团或者聚众犯罪中起组织、策划、指挥作用的犯罪分子 / general |
| 93 | `criminal-law-2020-a98-p0-root-276` | criminal-law-2020 / 98 | corrected | high | definition / 未标明 / 告诉才处理是指被害人告诉才处理 / general |
| 94 | `criminal-law-2020-a98-p0-root-277` | criminal-law-2020 / 98 | corrected | medium | permission / 人民检察院和被害人的近亲属 / 告诉 / investigation |
| 95 | `criminal-law-2020-a99-p0-root-278` | criminal-law-2020 / 99 | corrected | high | definition / 未标明 / 以上、以下、以内包括本数 / general |
| 96 | `criminal-law-2020-a100-p0-root-279` | criminal-law-2020 / 100 | corrected | high | duty / 依法受过刑事处罚的人 / 在入伍、就业时如实向有关单位报告自己曾受过刑事处罚 / general |
| 97 | `criminal-law-2020-a100-p0-root-280` | criminal-law-2020 / 100 | corrected | high | prohibition / 依法受过刑事处罚的人 / 在入伍、就业时隐瞒自己曾受过刑事处罚 / general |
| 98 | `criminal-law-2020-a100-p1-root-281` | criminal-law-2020 / 100 | corrected | high | effect / 犯罪时不满十八周岁且被判处五年有期徒刑以下刑罚的人 / 免除前款规定的报告义务 / general |
| 99 | `criminal-law-2020-a101-p0-root-282` | criminal-law-2020 / 101 | corrected | medium | procedure / 未标明 / 本法总则适用于其他有刑罚规定的法律 / general |
| 100 | `criminal-law-2020-a102-p0-root-283` | criminal-law-2020 / 102 | corrected | high | penalty / 犯罪分子 / 勾结外国，危害中华人民共和国的主权、领土完整和安全 / general |

## 八、与两份历史缺陷报告的交叉核对

### 8.1 major-defects

major-defects报告的两项历史缺陷分别涉及劳动合同法赔偿责任模板和立法法第111条备案审查，本片无直接重叠；但本片出现同型失败模式：条件/主体残片、对象冒充主体、动作在连接词处截断、清单成员被误作独立规范、不同阶段/模态被错误继承。本轮已逐条纠正。

### 8.2 skipped-fragments

skipped-fragments报告指出刑法附件一/二第452条包含废止、保留、继续有效和转适用规范，列名文件应仅作证据；这些条文不在本片69—102条范围。本片无附件、附表或表格，不需要恢复碎片。

## 九、置信度与限制

- 高置信度 86 条：文本逐字核对，语义错误可由同句、同段或条文结构直接证明。
- 中置信度 14 条：主要涉及actor补足、decision/execution/investigation阶段映射和定义清单合并粒度；已在第六节列明。
- 低置信度0条。限制：本轮只复核分配的100个实例，不对该法其他条文或全库同类缺陷发生率作推断；所有修正建议以 [norm-c116.jsonl](<reviews/round2/norm-review/results/norm-c116.jsonl>) 的 corrected_template / corrected_applicability 为准。
