# norm-c202 法律规范复核报告

## 一、范围、方法与结论

本轮复核 `reviews/round2/norm-review/slices-compact/norm-c202.jsonl` 的100个实例，涉及《危险废物经营许可证管理办法》第25—33条（21条）和《中华人民共和国海洋倾废管理条例》第1—24条及附件一、二（79条）。已逐条读取 normalized 条文、inventory_v2 对应规范，以及 `major-defects`、`skipped-fragments` 两组法律专家报告；100/100原引文与 normalized/inventory 一致，compact字段与 inventory 一致。

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 86 | 86% |
| rejected | 13 | 13% |
| needs_legal_review | 0 | 0% |
| 合计 | 100 | 100% |

置信度：high 80，medium 20，low 0。corrected_quote 非空 1 条；corrected_inherited_from 非空 32 条。

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review | 合计 |
|---|---:|---:|---:|---:|---:|
| 危险废物经营许可证管理办法 | 0 | 16 | 5 | 0 | 21 |
| 中华人民共和国海洋倾废管理条例 | 1 | 70 | 8 | 0 | 79 |

## 二、主要法律判断

1. **主体错标**：危险废物第25—30条把处罚/责任机关或监管对象当作责任主体；海洋倾废第6、9、12—15、18—19、21、23条亦存在部门、国家、个人等泛化或对象作主体。修正均回到法条明示主体；法条省略且不能可靠确定时保留“未标明”。
2. **模态与阶段**：处罚用 penalty，赔偿责任/刑责用 liability，许可证义务用 duty，吊证/中止用 penalty，施行日期用 effect，目的用 purpose，分类/用语用 definition。许可申请/审批分别归 pre_decision/decision，通知核实归 service/investigation，倾倒执行归 execution，起诉索赔归 review。
3. **动作残片**：清除条号、项号、主体复述和“并处”等连接残片；第21条原 action_key=“并处”已补全为对直接责任人警告/罚款及并处。
4. **条件、例外、期间**：第30条四项渎职行为、第20条各处罚目行为均展开到父规则 conditions；第20条第四项但书进入 exceptions；附件一第一项及附件二第一项但书完整恢复。5年、30个工作日、15天、两个月等期间补足起算点。
5. **继承关系**：同条并列范围项、不同主体义务、被拒结构句不再作为继承目标。附件一各项继承第十一条主禁止 root-28；附件二各项继承第十一条特别许可证 root-30 与附件二类别主干 root-73。
6. **拆分/合并/拒绝**：第二条“倾倒”定义前后两片段合并；第30条四项、第20条各处罚分项并入父规则后拒绝独立实例；第3、20、31条纯引导句拒绝。危险废物第26、27条及海洋倾废第13、15、17条等复合规范保留完整动作并在 evidence 标注工程拆分建议。

## 三、需工程修复清单

- **复合主体/动作拆分**：危险废物第26、27条 root-80/root-82（责令改正+警告）、root-83（强制罚款+酌定吊证）；海洋倾废第13条 root-36（监视监督 duty+随航 permission）、第15条 root-43（举证 duty+确认/责令 procedure）、第17条 root-47（处罚+民事赔偿）。当前 corrected_template 用复合字段避免丢文，后续应生成关联子实例。
- **定义合并**：海洋倾废第2条 root-2 的 corrected_quote 已扩展为完整第一段，root-3 拒绝；应用修正时需按新 quote 重算 span。
- **清单展开**：第30条 root-86/87 的 conditions 使用四个分项 source scope；第20条 root-53/root-59 使用各分项 source scope。被拒分项不再作为独立规范，但 scope 仍指向 normalized 原片段。
- **附件规范**：附件一 root-68—72 全部按 prohibition 恢复，root-68 的但书例外完整保留；附件二 root-73—79 按 duty 恢复，并引用第24条 p20 的无害/迅速无害转化但书。
- **阶段词典**：本片使用的 pre_decision、decision、service、investigation、execution、review 均为仓库现有阶段枚举；未新造阶段。

## 四、需仲裁清单

本轮没有 `needs_legal_review`：100条均可依仓库内条文文义裁决。medium 仅表示主体补足或复合规范建模口径需统一，不是实体法疑义。

- `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a25-p1-root-79`：原actor_role把县级以上地方人民政府当作刑事责任主体；本条责任主体是实施第十五条第四款违法行为的单位或者个人。条件应分解为违法行为与构成犯罪，原引文准确。 normalized第25条；inventory原span 144-159，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a27-p0-root-83`：原实例只保留可以暂扣/吊销，漏掉并处1万元以上5万元以下罚款；主体亦漏处罚机关。此处以复合penalty保留强制罚款与酌定吊证，工程上宜拆为两条。 normalized第27条；inventory原span 50-97，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a1-p0-root-1`：本条是立法目的，不是other；国务院为 normalized 记载的制定机关。目的全文不是适用条件，action_key应净化为制定本条例。 normalized第1条；inventory原span 0-81，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a6-p1-root-15`：对同意倾倒者发证是主管部门的强制作为，不是other；主体由同款审批语境补足，阶段为decision，条件为同意倾倒。 normalized第6条；inventory原span 86-104，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a7-p1-root-19`：本条是域外倾倒污染损害转适用第十七条的处罚规则，不是other；主体由第十七条语境补足，两个要件分别列条件，stage=execution。 normalized第7条；inventory原span 90-142，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a10-p0-root-22`：许可证内容要求是签发机关的 duty，不是other；主体由第六条发证语境补足，阶段为decision，定义式内容不应重复写入conditions。 normalized第10条；inventory原span 0-40，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a10-p1-root-23`：严格控制许可证签发是签发机关的义务，不是other；主体承前款主管部门，阶段为decision，清除整句自指条件。 normalized第10条；inventory原span 41-62，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a13-p0-root-36`：主句“应监视和监督”是duty，原other错误；stage=investigation。句中“必要时可派员随航”另有permission模态，工程上应拆分，本行action_text保留原句以免丢文。 normalized第13条；inventory原span 0-34，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a15-p0-root-40`：本条是赔偿责任豁免，action_key不应截断为“赔偿·……海洋环境保护法”；条件保留转致条文情形，priority=exception。具体豁免情形未在本条展开。 normalized第15条；inventory原span 0-73，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a15-p1-root-41`：本条是紧急避险/救助人命情形下的减损与报告义务，不是other；法条省略主体，保留未标明，事后尽快写入time_scope。 normalized第15条；inventory原span 74-138，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a15-p2-root-43`：本句含倾倒单位举证义务与主管部门确认/责令赔偿两个主体动作，原procedure/部门过粗；以复合procedure保留，工程上宜拆为两条。 normalized第15条；inventory原span 175-228，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p5-root-57`：处罚主体是主管部门；条件应去掉处罚后果复述，保留装载不符与情节严重。除吊证外罚款是复合效果，继承第56号实例的吊证语境。 normalized第20条；inventory原span 127-188，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a23-p0-root-66`：个人是表扬/奖励的受益对象，不是履行给予义务的主体；法条未明示给予机关，保留未标明。模态改为duty，条件保留三类有益行为及成绩要求。 normalized第23条；inventory原span 0-71，原quote逐字一致，region=main，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p10-root-73`：附件二本项是特别许可证范围的类别主干，不是other；义务模态来自第十一条第二款，主体未明示。无害/迅速无害转化但书虽在本切片外，已按normalized第24条提取为例外。 normalized第24条；inventory原span 248-263，原quote逐字一致，region=appendix，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p11-一-74`：裸物质名不是独立other；结合附件二标题与第十一条第二款，本项是砷及其化合物的特别许可证义务。条件继承类别主干，但书例外同步保留。 normalized第24条；inventory原span 264-274，原quote逐字一致，region=appendix，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p12-二-75`：裸物质名不是独立other；本项是铅及其化合物的特别许可证义务，条件继承附件二第一项主干，并保留无害/迅速无害转化但书。 normalized第24条；inventory原span 275-285，原quote逐字一致，region=appendix，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p13-三-76`：裸物质名不是独立other；本项是铜及其化合物的特别许可证义务，条件继承附件二第一项主干，并保留但书。 normalized第24条；inventory原span 286-296，原quote逐字一致，region=appendix，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p14-四-77`：裸物质名不是独立other；本项是锌及其化合物的特别许可证义务，条件继承附件二第一项主干，并保留但书。 normalized第24条；inventory原span 297-307，原quote逐字一致，region=appendix，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p15-五-78`：裸物质名不是独立other；本项是有机硅化合物的特别许可证义务，条件继承附件二第一项主干，并保留但书。 normalized第24条；inventory原span 308-318，原quote逐字一致，region=appendix，table={}。
- `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p16-六-79`：裸物质名不是独立other；本项是氰化物的特别许可证义务，条件继承附件二第一项主干，并保留但书。 normalized第24条；inventory原span 319-326，原quote逐字一致，region=appendix，table={}。

## 五、逐条复核表

| # | norm_id | 条/款 | verdict | confidence | 关键依据 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a25-p1-root-79` | 第25条/p1 | corrected | medium | 原actor_role把县级以上地方人民政府当作刑事责任主体；本条责任主体是实施第十五条第四款违法行为的单位或者个人。条件应分解为违法行为与构成犯罪，原引文准确。 normalized第25条；inventory原span 144-159，原quote逐字一致，region=main，table={}。 |
| 2 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a26-p0-root-80` | 第26条/p0 | corrected | high | 处罚主体应为县级以上地方人民政府环境保护主管部门，不是泛称政府；modal应为penalty，stage应为execution。action_key去除条号和整句复述，条件仅保留违反第十八条。责令限期改正与警告宜在工程层拆为关联两条。 normalized第26条；inventory原span 0-50，原quote逐字一致，region=main，table={}。 |
| 3 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a26-p0-root-81` | 第26条/p0 | corrected | high | 原actor错为地方政府；本条处罚机关是原发证机关。逾期不改正是追加处罚条件，应继承第80号实例的违法与责令改正语境。 normalized第26条；inventory原span 50-79，原quote逐字一致，region=main，table={}。 |
| 4 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a27-p0-root-82` | 第27条/p0 | corrected | high | 处罚主体应为县级以上地方人民政府环境保护主管部门；action_key不应含条号，stage由general改为execution，条件仅保留违反第二十条。责令限期改正与警告宜在工程层拆为关联两条。 normalized第27条；inventory原span 0-50，原quote逐字一致，region=main，table={}。 |
| 5 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a27-p0-root-83` | 第27条/p0 | corrected | medium | 原实例只保留可以暂扣/吊销，漏掉并处1万元以上5万元以下罚款；主体亦漏处罚机关。此处以复合penalty保留强制罚款与酌定吊证，工程上宜拆为两条。 normalized第27条；inventory原span 50-97，原quote逐字一致，region=main，table={}。 |
| 6 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a28-p0-root-84` | 第28条/p0 | corrected | high | 原actor未标明且action含条号；处罚机关明示为原发证机关。两项择一触发条件应分别保留，stage改为execution。 normalized第28条；inventory原span 0-65，原quote逐字一致，region=main，table={}。 |
| 7 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a29-p0-root-85` | 第29条/p0 | corrected | high | 禁止主体法条已明示，不能未标明；5年应单列time_scope，条件只保留被吊销或收缴许可证。 normalized第29条；inventory原span 0-48，原quote逐字一致，region=main，table={}。 |
| 8 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a30-p0-root-86` | 第30条/p0 | corrected | high | 原actor泛化为政府；责任主体是县级以上环境保护主管部门工作人员。下列四项是行政处分的触发条件，不能只写“下列”，也不应把处分后果重复写入条件。 normalized第30条；inventory原span 0-45，原quote逐字一致，region=main，table={}。 |
| 9 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a30-p0-root-87` | 第30条/p0 | corrected | high | 刑事责任主体不是政府，而是实施第（一）至（四）项行为的工作人员；条件应继承四项违法行为并增加构成犯罪。行政处分与刑事责任已分为两个实例。 normalized第30条；inventory原span 45-60，原quote逐字一致，region=main，table={}。 |
| 10 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a30-p1-一-88` | 第30条/p1/一 | rejected | high | 本项只是第三十条行政处分/刑事责任的触发行为，已完整并入第86、87号实例的conditions；单独作为other会重复规范身份。 normalized第30条；inventory原span 61-91，原quote逐字一致，region=main，table={}。 |
| 11 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a30-p2-二-89` | 第30条/p2/二 | rejected | high | 本项只是第三十条行政处分/刑事责任的触发行为，已完整并入第86、87号实例的conditions；“单位和个人”是监管对象，不是责任主体。 normalized第30条；inventory原span 92-147，原quote逐字一致，region=main，table={}。 |
| 12 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a30-p3-三-90` | 第30条/p3/三 | rejected | high | 本项只是第三十条行政处分/刑事责任的触发行为，已完整并入第86、87号实例的conditions；不能因出现“单位”“个人”而改标主体。 normalized第30条；inventory原span 148-197，原quote逐字一致，region=main，table={}。 |
| 13 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a30-p4-四-91` | 第30条/p4/四 | rejected | high | 本项只是第三十条行政处分/刑事责任的触发行为，已完整并入第86、87号实例的conditions；不是独立执行规范。 normalized第30条；inventory原span 198-225，原quote逐字一致，region=main，table={}。 |
| 14 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a31-p0-root-92` | 第31条/p0 | rejected | high | 本条是定义清单的结构性引导句，本身不定义任何用语；四个定义项已独立成例，保留会形成无实体内容的other。 normalized第31条；inventory原span 0-17，原quote逐字一致，region=main，table={}。 |
| 15 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a31-p1-一-93` | 第31条/p1/一 | corrected | high | definition正确，但国家是名录/标准的来源，不是定义主体；action_key去除项号，定义全文不应重复写入conditions。 normalized第31条；inventory原span 18-72，原quote逐字一致，region=main，table={}。 |
| 16 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a31-p2-二-94` | 第31条/p2/二 | corrected | high | 定义主体是危险废物经营单位，不是国家；action_key去除项号，定义全文不应重复写入conditions。 normalized第31条；inventory原span 73-105，原quote逐字一致，region=main，table={}。 |
| 17 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a31-p3-三-95` | 第31条/p3/三 | corrected | high | 定义主体是危险废物经营单位，不是国家；5000千克与90个工作日是定义阈值，应保留在action_text/action_key，不应把90个工作日当作规范适用time_scope。 normalized第31条；inventory原span 106-214，原quote逐字一致，region=main，table={}。 |
| 18 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a31-p4-四-96` | 第31条/p4/四 | corrected | high | 定义主体是危险废物经营单位，不是国家；action_key去除项号，定义全文不应重复写入conditions。 normalized第31条；inventory原span 215-368，原quote逐字一致，region=main，table={}。 |
| 19 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a32-p0-root-97` | 第32条/p0 | corrected | high | 义务主体是已取得许可证的单位，不是地方性法规；time_scope应写明起算点，不能仅写30个工作日。 normalized第32条；inventory原span 0-99，原quote逐字一致，region=main，table={}。 |
| 20 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a32-p0-root-98` | 第32条/p0 | corrected | high | 禁止主体承前款为已取得许可证的单位，不是地方性法规；逾期不办理的具体内容应通过继承第97号实例补足。 normalized第32条；inventory原span 99-121，原quote逐字一致，region=main，table={}。 |
| 21 | `external-audit-ff8080816f3cbb3c016f40f93dba0f16-a33-p0-root-99` | 第33条/p0 | corrected | high | 施行日期是法律效果，不是泛化other；action_key去除条号，time_scope应保留完整起算日期。 normalized第33条；inventory原span 0-23，原quote逐字一致，region=main，table={}。 |
| 22 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a1-p0-root-1` | 第1条/p0 | corrected | medium | 本条是立法目的，不是other；国务院为 normalized 记载的制定机关。目的全文不是适用条件，action_key应净化为制定本条例。 normalized第1条；inventory原span 0-81，原quote逐字一致，region=main，table={}。 |
| 23 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a2-p0-root-2` | 第2条/p0 | corrected | high | root-2与root-3是同一款同一定义的连续两部分，应合并；root-2的corrected_quote扩展到完整第一段，action_key去除条号并覆盖两类倾倒行为，定义全文不进入conditions。 normalized第2条；inventory原span 0-49，原quote逐字一致，region=main，table={}。 corrected_quote扩展为同条连续原文，新span 0-120。 |
| 24 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a2-p0-root-3` | 第2条/p0 | rejected | high | 本片段是第二条“倾倒”定义的后半部分，已并入第23号实例的完整定义与扩展引文，不再作为独立other。 normalized第2条；inventory原span 49-120，原quote逐字一致，region=main，table={}。 |
| 25 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a2-p1-root-4` | 第2条/p1 | corrected | high | definition正确，但继承目标应为合并后的root-2而非被拒的root-3；定义排除内容不应重复写入conditions。 normalized第2条；inventory原span 121-158，原quote逐字一致，region=main，table={}。 |
| 26 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a3-p0-root-5` | 第3条/p0 | rejected | high | “本条例适用于：”只是范围清单引导句，实体适用范围由后续四项分别承载；单独作为procedure会形成无完整动作的残片。 normalized第3条；inventory原span 0-11，原quote逐字一致，region=main，table={}。 |
| 27 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a3-p1-root-6` | 第3条/p1 | corrected | high | 本项是独立的空间适用范围规则，不是other；action_key去除项号并补“适用于”，不应继承上一范围项。 normalized第3条；inventory原span 12-50，原quote逐字一致，region=main，table={}。 |
| 28 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a3-p2-root-7` | 第3条/p2 | corrected | high | 本项是独立的装载适用范围规则，不是other；action_key去除项号并补“适用于”，继承目标不应为上一项。 normalized第3条；inventory原span 51-84，原quote逐字一致，region=main，table={}。 |
| 29 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a3-p3-root-8` | 第3条/p3 | corrected | high | 本项是独立的运送适用范围规则，不是other；action_key去除项号并补“适用于”，清除对上一范围项的继承。 normalized第3条；inventory原span 85-126，原quote逐字一致，region=main，table={}。 |
| 30 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a3-p4-root-9` | 第3条/p4 | corrected | high | 本项是独立的焚烧处置适用范围规则，不是other；action_key去除项号并补“适用于”，清除对上一范围项的继承。 normalized第3条；inventory原span 127-154，原quote逐字一致，region=main，table={}。 |
| 31 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a3-p5-root-10` | 第3条/p5 | corrected | high | 这是海洋石油勘探开发废弃物的特别转适用规则，不是上一范围项的继承；条件只保留废弃物来源，动作保留完整转致法源。 normalized第3条；inventory原span 155-206，原quote逐字一致，region=main，table={}。 |
| 32 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a4-p0-root-11` | 第4条/p0 | corrected | high | 本条定义主管部门，不是泛化other；actor_role应精确到国家海洋局及其派出机构，定义内容不应重复写入conditions。 normalized第4条；inventory原span 0-49，原quote逐字一致，region=main，table={}。 |
| 33 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a5-p0-root-12` | 第5条/p0 | corrected | high | 本条是倾倒区划定与报批程序，不是other；主体为主管部门，action_key去除条号并保留协商、划定原则和国务院批准三个环节。 normalized第5条；inventory原span 0-48，原quote逐字一致，region=main，table={}。 |
| 34 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a6-p0-root-13` | 第6条/p0 | corrected | high | 义务主体是需要倾倒废弃物的单位，不是部门；模态应为duty，阶段为许可决定前pre_decision，事先要求写入time_scope。 normalized第6条；inventory原span 0-63，原quote逐字一致，region=main，table={}。 |
| 35 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a6-p1-root-14` | 第6条/p1 | corrected | high | 审批是许可决定阶段，不是general；两个月及起算点写入time_scope，条件去除主体和动作复述，并继承申请语境。 normalized第6条；inventory原span 64-86，原quote逐字一致，region=main，table={}。 |
| 36 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a6-p1-root-15` | 第6条/p1 | corrected | medium | 对同意倾倒者发证是主管部门的强制作为，不是other；主体由同款审批语境补足，阶段为decision，条件为同意倾倒。 normalized第6条；inventory原span 86-104，原quote逐字一致，region=main，table={}。 |
| 37 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a6-p2-root-16` | 第6条/p2 | corrected | high | 禁止主体是任何单位和列举载运工具，不是部门；动作完整，条件保留未依法批准，stage=general成立。 normalized第6条；inventory原span 105-149，原quote逐字一致，region=main，table={}。 |
| 38 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a7-p0-root-17` | 第7条/p0 | confirmed_correct | high | 原实例prohibition/未标明/向海洋倾倒废弃物与第七条首句一致；外国的废弃物作为禁止对象条件、general阶段、空例外/期间/继承、table={}及逐字引文均正确。 normalized第7条；inventory原span 0-54，原quote逐字一致，region=main，table={}。 |
| 39 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a7-p0-root-18` | 第7条/p0 | corrected | high | 处罚主体是主管部门；条件应具体承接第38号实例的禁止行为，不能只写“外国的废弃物”。后果含治理、清除费、赔偿和罚款，stage=execution。 normalized第7条；inventory原span 54-89，原quote逐字一致，region=main，table={}。 |
| 40 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a7-p1-root-19` | 第7条/p1 | corrected | medium | 本条是域外倾倒污染损害转适用第十七条的处罚规则，不是other；主体由第十七条语境补足，两个要件分别列条件，stage=execution。 normalized第7条；inventory原span 90-142，原quote逐字一致，region=main，table={}。 |
| 41 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a8-p0-root-20` | 第8条/p0 | corrected | high | 义务主体是船舶及其他载运工具，不能未标明；15天之前必须写入time_scope，通报报告属service阶段。 normalized第8条；inventory原span 0-110，原quote逐字一致，region=main，table={}。 |
| 42 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a9-p0-root-21` | 第9条/p0 | corrected | high | 义务主体是外国籍船舶、平台，不是部门；模态应为duty，阶段为批准前pre_decision，条件保留海域、废弃物来源和需倾倒三项。 normalized第9条；inventory原span 0-87，原quote逐字一致，region=main，table={}。 |
| 43 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a10-p0-root-22` | 第10条/p0 | corrected | medium | 许可证内容要求是签发机关的 duty，不是other；主体由第六条发证语境补足，阶段为decision，定义式内容不应重复写入conditions。 normalized第10条；inventory原span 0-40，原quote逐字一致，region=main，table={}。 |
| 44 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a10-p1-root-23` | 第10条/p1 | corrected | medium | 严格控制许可证签发是签发机关的义务，不是other；主体承前款主管部门，阶段为decision，清除整句自指条件。 normalized第10条；inventory原span 41-62，原quote逐字一致，region=main，table={}。 |
| 45 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a10-p1-root-24` | 第10条/p1 | corrected | high | permission与动作正确，但stage应为许可证处置的decision；条件应去掉主体“主管部门”，保留两项判断因素。 normalized第10条；inventory原span 62-97，原quote逐字一致，region=main，table={}。 |
| 46 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a11-p0-root-25` | 第11条/p0 | corrected | high | 三类划分是法定分类定义，不是other；action_key去除条号，分类标准说明不应重复写入conditions。 normalized第11条；inventory原span 0-38，原quote逐字一致，region=main，table={}。 |
| 47 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a11-p0-root-26` | 第11条/p0 | corrected | high | “由主管部门制定”是规范制定职权，不是other；power模态准确，继承第46号实例的三类划分语境。 normalized第11条；inventory原span 38-52，原quote逐字一致，region=main，table={}。 |
| 48 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a11-p0-root-27` | 第11条/p0 | corrected | high | 可以修订附件是权限，不是other；action_key去除主体和条件残片，三项因素进入conditions。 normalized第11条；inventory原span 52-97，原quote逐字一致，region=main，table={}。 |
| 49 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a11-p1-root-28` | 第11条/p1 | corrected | high | 禁止主体法条未明示，保留未标明；原条件错误继承附件修订权限。主规则应保留附件一禁止对象，并把第50号实例的紧急许可证设置为例外。 normalized第11条；inventory原span 98-125，原quote逐字一致，region=main，table={}。 |
| 50 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a11-p1-root-29` | 第11条/p1 | corrected | high | 这是附件一禁止的紧急例外权限，不是other；国家海洋局是批准机关而非倾倒主体。四项条件须完整，priority=exception并继承主禁止规则。 normalized第11条；inventory原span 125-183，原quote逐字一致，region=main，table={}。 |
| 51 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a11-p2-root-30` | 第11条/p2 | corrected | high | 义务主体法条未明示，不能标国家；duty正确，阶段应为许可决定前pre_decision，事先要求写入time_scope。附件二第一项的无害/迅速无害转化但书适用于本规则，已补入exceptions。 normalized第11条；inventory原span 184-216，原quote逐字一致，region=main，table={}。 |
| 52 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a11-p3-root-31` | 第11条/p3 | corrected | high | 义务主体法条未明示，不能标国家；duty正确，阶段应为pre_decision，事先要求写入time_scope。 normalized第11条；inventory原span 217-254，原quote逐字一致，region=main，table={}。 |
| 53 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a12-p0-root-32` | 第12条/p0 | corrected | high | 义务主体是获准倾倒单位，不是部门；模态应为duty，装载时通知属service，条件与时间不应混入动作。 normalized第12条；inventory原span 0-38，原quote逐字一致，region=main，table={}。 |
| 54 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a12-p1-root-33` | 第12条/p1 | corrected | high | 核实是调查核验程序，不是other；stage由service改为investigation，动作补“按许可证所载事项”，继承装载通知语境。 normalized第12条；inventory原span 39-55，原quote逐字一致，region=main，table={}。 |
| 55 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a12-p1-root-34` | 第12条/p1 | corrected | high | 发现装载不符时责令停止是强制作为，duty比procedure更准确；stage为execution，条件仅保留不符事实，继承核实语境。 normalized第12条；inventory原span 55-86，原quote逐字一致，region=main，table={}。 |
| 56 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a12-p1-root-35` | 第12条/p1 | corrected | high | 情节严重时中止/吊销许可证是行政处罚，不是other；条件须同时保留装载不符与情节严重，stage=execution。 normalized第12条；inventory原span 86-102，原quote逐字一致，region=main，table={}。 |
| 57 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a13-p0-root-36` | 第13条/p0 | corrected | medium | 主句“应监视和监督”是duty，原other错误；stage=investigation。句中“必要时可派员随航”另有permission模态，工程上应拆分，本行action_text保留原句以免丢文。 normalized第13条；inventory原span 0-34，原quote逐字一致，region=main，table={}。 |
| 58 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a13-p0-root-37` | 第13条/p0 | corrected | high | 义务主体是倾倒单位，不是随航人员；模态应为duty，stage=investigation，条件是主管部门派员随航。 normalized第13条；inventory原span 34-51，原quote逐字一致，region=main，table={}。 |
| 59 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a14-p0-root-38` | 第14条/p0 | corrected | high | duty正确但主体已明示，不能未标明；倾倒、填表、报送复合动作完整，stage=execution，期限条件单列time_scope。 normalized第14条；inventory原span 0-82，原quote逐字一致，region=main，table={}。 |
| 60 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a14-p0-root-39` | 第14条/p0 | corrected | high | 标志信号和航行日志是载运工具一侧的独立义务，不是other；主体已明示，stage=execution，不应继承不同主体的root-38。 normalized第14条；inventory原span 82-130，原quote逐字一致，region=main，table={}。 |
| 61 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a15-p0-root-40` | 第15条/p0 | corrected | medium | 本条是赔偿责任豁免，action_key不应截断为“赔偿·……海洋环境保护法”；条件保留转致条文情形，priority=exception。具体豁免情形未在本条展开。 normalized第15条；inventory原span 0-73，原quote逐字一致，region=main，table={}。 |
| 62 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a15-p1-root-41` | 第15条/p1 | corrected | medium | 本条是紧急避险/救助人命情形下的减损与报告义务，不是other；法条省略主体，保留未标明，事后尽快写入time_scope。 normalized第15条；inventory原span 74-138，原quote逐字一致，region=main，table={}。 |
| 63 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a15-p1-root-42` | 第15条/p1 | corrected | high | 补偿责任主体是倾倒单位和受益者，不是部门；模态应为liability，条件承接第62号实例的紧急避险/救助语境。 normalized第15条；inventory原span 138-174，原quote逐字一致，region=main，table={}。 |
| 64 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a15-p2-root-43` | 第15条/p2 | corrected | medium | 本句含倾倒单位举证义务与主管部门确认/责令赔偿两个主体动作，原procedure/部门过粗；以复合procedure保留，工程上宜拆为两条。 normalized第15条；inventory原span 175-228，原quote逐字一致，region=main，table={}。 |
| 65 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a15-p3-root-44` | 第15条/p3 | corrected | high | “不可抗拒”被误识别为禁止模态；实际是弃置后报告和打捞清理义务。主体为载运工具所有人，条件须补足不可抗拒原因。 normalized第15条；inventory原span 229-297，原quote逐字一致，region=main，table={}。 |
| 66 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a16-p0-root-45` | 第16条/p0 | corrected | high | 定期监测、加强管理是主管部门义务，不是other；stage=investigation，定期写入time_scope，action_key去除条号。 normalized第16条；inventory原span 0-49，原quote逐字一致，region=main，table={}。 |
| 67 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a16-p0-root-46` | 第16条/p0 | corrected | high | 可以决定封闭是权限，不是procedure；stage=decision，条件只保留不宜继续倾倒，动作去除条件复述。 normalized第16条；inventory原span 49-75，原quote逐字一致，region=main，table={}。 |
| 68 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a17-p0-root-47` | 第17条/p0 | corrected | high | penalty正确，但action_key含条号且conditions重复整句；主体为主管部门，条件仅保留违法与污染损害，后果全文进入consequence。复合民事赔偿与处罚宜工程拆分。 normalized第17条；inventory原span 0-93，原quote逐字一致，region=main，table={}。 |
| 69 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a18-p0-root-48` | 第18条/p0 | corrected | high | 提出索赔报告是程序义务，不是liability；主体是要求赔偿的单位和个人，stage=review，尽快写入time_scope。 normalized第18条；inventory原span 0-38，原quote逐字一致，region=main，table={}。 |
| 70 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a18-p0-root-49` | 第18条/p0 | corrected | high | 报告书内容要求是duty，不是definition；主体承前款索赔人，stage=review，继承第69号实例的索赔报告语境。 normalized第18条；inventory原span 38-95，原quote逐字一致，region=main，table={}。 |
| 71 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a19-p0-root-50` | 第19条/p0 | corrected | high | 提交费用报告是义务，不是other；主体是受托清除污染单位，不是部门，stage=review，作业结束后与尽快分别列条件/期间。 normalized第19条；inventory原span 0-43，原quote逐字一致，region=main，table={}。 |
| 72 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a19-p0-root-51` | 第19条/p0 | corrected | high | 报告书内容要求是duty，不是definition；主体是受托清除污染单位，不是组织，继承第71号实例的费用报告语境。 normalized第19条；inventory原span 43-130，原quote逐字一致，region=main，table={}。 |
| 73 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p0-root-52` | 第20条/p0 | rejected | high | “对违法行为的处罚标准如下：”只是第二十条处罚清单的引导句；具体处罚由后续各目承载，保留会形成无独立处罚内容的other。 normalized第20条；inventory原span 0-18，原quote逐字一致，region=main，table={}。 |
| 74 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p1-root-53` | 第20条/p1 | corrected | high | 处罚主体由条例语境补为主管部门；条件不能只写“下列”，应展开第（一）至（三）项。三个分项已并入本实例，不再单独成other。 normalized第20条；inventory原span 19-50，原quote逐字一致，region=main，table={}。 |
| 75 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p2-一-54` | 第20条/p2/一 | rejected | high | 本项已并入第74号实例的conditions，作为2000元以下罚款的触发行为；不另设独立规范身份。 normalized第20条；inventory原span 51-64，原quote逐字一致，region=main，table={}。 |
| 76 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p3-二-55` | 第20条/p3/二 | rejected | high | 本项已并入第74号实例的conditions，作为2000元以下罚款的触发行为；原继承上一分项亦错误。 normalized第20条；inventory原span 65-90，原quote逐字一致，region=main，table={}。 |
| 77 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p4-三-56` | 第20条/p4/三 | rejected | high | 本项已并入第74号实例的conditions，作为2000元以下罚款的触发行为；“主管部门”是报告对象，不是行为主体。 normalized第20条；inventory原span 91-126，原quote逐字一致，region=main，table={}。 |
| 78 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p5-root-57` | 第20条/p5 | corrected | medium | 处罚主体是主管部门；条件应去掉处罚后果复述，保留装载不符与情节严重。除吊证外罚款是复合效果，继承第56号实例的吊证语境。 normalized第20条；inventory原span 127-188，原quote逐字一致，region=main，table={}。 |
| 79 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p6-root-58` | 第20条/p6 | corrected | high | stage=service是把前提中的“通知”误当成本句阶段；本条是罚款执行，stage=execution。条件仅保留未核实通知与擅自倾倒。 normalized第20条；inventory原span 189-242，原quote逐字一致，region=main，table={}。 |
| 80 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p7-root-59` | 第20条/p7 | corrected | high | 条件不能只写“下列”，应展开两项违法行为；第（二）项但书是只适用于该项的例外，必须进入exceptions。两个分项已并入本实例。 normalized第20条；inventory原span 243-276，原quote逐字一致，region=main，table={}。 |
| 81 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p8-一-60` | 第20条/p8/一 | rejected | high | 本项已并入第80号实例的conditions，作为2万元以上10万元以下罚款的触发行为；不是独立other。 normalized第20条；inventory原span 277-294，原quote逐字一致，region=main，table={}。 |
| 82 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a20-p9-二-61` | 第20条/p9/二 | rejected | high | 本项已并入第80号实例的conditions；其但书“本条例第十五条规定的情况不在此限”已提取到第80号实例的exceptions。 normalized第20条；inventory原span 295-332，原quote逐字一致，region=main，table={}。 |
| 83 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a21-p0-root-62` | 第21条/p0 | corrected | high | 原action_key仅为“并处”，是连接残片；本条是主管部门对直接责任人的处罚权限/义务，modal应为penalty，动作补全警告、罚款及并处。 normalized第21条；inventory原span 0-55，原quote逐字一致，region=main，table={}。 |
| 84 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a21-p1-root-63` | 第21条/p1 | corrected | high | 刑事责任主体是直接责任人，不是司法机关；action_key应净化为依法追究刑事责任，条件保留违法、污染损害和重大损失/伤亡。 normalized第21条；inventory原span 56-106，原quote逐字一致，region=main，table={}。 |
| 85 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a22-p0-root-64` | 第22条/p0 | corrected | high | 起诉是救济程序，stage应由service改为review；动作去除期限，15日及收到处罚通知书起算点写入time_scope。 normalized第22条；inventory原span 0-49，原quote逐字一致，region=main，table={}。 |
| 86 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a22-p0-root-65` | 第22条/p0 | corrected | high | 期满不起诉又不履行是两个并列触发条件；动作应净化为申请强制执行，并继承第85号实例的15日起诉期限语境。 normalized第22条；inventory原span 49-80，原quote逐字一致，region=main，table={}。 |
| 87 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a23-p0-root-66` | 第23条/p0 | corrected | medium | 个人是表扬/奖励的受益对象，不是履行给予义务的主体；法条未明示给予机关，保留未标明。模态改为duty，条件保留三类有益行为及成绩要求。 normalized第23条；inventory原span 0-71，原quote逐字一致，region=main，table={}。 |
| 88 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p0-root-67` | 第24条/p0 | corrected | high | 施行日期是法律效果，不是other；action_key去除条号，time_scope保留完整日期。 normalized第24条；inventory原span 0-23，原quote逐字一致，region=main，table={}。 |
| 89 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p3-root-68` | 第24条/p3 | corrected | high | 附件一清单不是普通other；结合附件标题和第十一条主规则，本项是禁止倾倒物质规则。微含量/迅速无害转化是但书例外，不能仅写“除外”，继承主禁止root-28。 normalized第24条；inventory原span 36-89，原quote逐字一致，region=appendix，table={}。 |
| 90 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p4-root-69` | 第24条/p4 | corrected | high | 附件一第二项是禁止物质清单成员，结合主规则应为prohibition；action_key去除项号，继承root-28而非上一清单项。 normalized第24条；inventory原span 90-109，原quote逐字一致，region=appendix，table={}。 |
| 91 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p5-root-70` | 第24条/p5 | corrected | high | 附件一第三项是禁止物质清单成员，结合主规则应为prohibition；action_key去除项号，继承root-28而非上一清单项。 normalized第24条；inventory原span 110-141，原quote逐字一致，region=appendix，table={}。 |
| 92 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p6-root-71` | 第24条/p6 | corrected | high | 附件一第四项是禁止物质清单成员，结合主规则应为prohibition；动作保留漂浮/悬浮及危害限定，继承root-28。 normalized第24条；inventory原span 142-199，原quote逐字一致，region=appendix，table={}。 |
| 93 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p7-root-72` | 第24条/p7 | corrected | high | 附件一第五项是禁止物质清单成员；条件保留两项物质引用，动作去除项号，继承root-28主禁止。 normalized第24条；inventory原span 200-226，原quote逐字一致，region=appendix，table={}。 |
| 94 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p10-root-73` | 第24条/p10 | corrected | medium | 附件二本项是特别许可证范围的类别主干，不是other；义务模态来自第十一条第二款，主体未明示。无害/迅速无害转化但书虽在本切片外，已按normalized第24条提取为例外。 normalized第24条；inventory原span 248-263，原quote逐字一致，region=appendix，table={}。 |
| 95 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p11-一-74` | 第24条/p11/一 | corrected | medium | 裸物质名不是独立other；结合附件二标题与第十一条第二款，本项是砷及其化合物的特别许可证义务。条件继承类别主干，但书例外同步保留。 normalized第24条；inventory原span 264-274，原quote逐字一致，region=appendix，table={}。 |
| 96 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p12-二-75` | 第24条/p12/二 | corrected | medium | 裸物质名不是独立other；本项是铅及其化合物的特别许可证义务，条件继承附件二第一项主干，并保留无害/迅速无害转化但书。 normalized第24条；inventory原span 275-285，原quote逐字一致，region=appendix，table={}。 |
| 97 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p13-三-76` | 第24条/p13/三 | corrected | medium | 裸物质名不是独立other；本项是铜及其化合物的特别许可证义务，条件继承附件二第一项主干，并保留但书。 normalized第24条；inventory原span 286-296，原quote逐字一致，region=appendix，table={}。 |
| 98 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p14-四-77` | 第24条/p14/四 | corrected | medium | 裸物质名不是独立other；本项是锌及其化合物的特别许可证义务，条件继承附件二第一项主干，并保留但书。 normalized第24条；inventory原span 297-307，原quote逐字一致，region=appendix，table={}。 |
| 99 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p15-五-78` | 第24条/p15/五 | corrected | medium | 裸物质名不是独立other；本项是有机硅化合物的特别许可证义务，条件继承附件二第一项主干，并保留但书。 normalized第24条；inventory原span 308-318，原quote逐字一致，region=appendix，table={}。 |
| 100 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p16-六-79` | 第24条/p16/六 | corrected | medium | 裸物质名不是独立other；本项是氰化物的特别许可证义务，条件继承附件二第一项主干，并保留但书。 normalized第24条；inventory原span 319-326，原quote逐字一致，region=appendix，table={}。 |

## 六、完整性与限制

- JSONL共100行，norm_id 100/100唯一且与输入顺序一致；confirmed_correct/rejected 的修正字段均为 null，corrected 的 template/applicability 成对且字段完整。
- 所有 corrected_inherited_from 目标均存在于 inventory，无自引用，且不指向被拒实例；corrected_template.id 全部唯一。
- 唯一 corrected_quote 可在 normalized 对应条文中逐字定位；其余原引文100/100准确。
- 只写入本报告与 [norm-c202.jsonl](<reviews/round2/norm-review/results/norm-c202.jsonl>)，未修改 inventory、黄金集、源码或 Lean 文件。本轮不推断全库同类缺陷率。
