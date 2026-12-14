# norm-c203 规范实例复核报告

## 一、范围与方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c203.jsonl` 的100个实例，顺序与 `norm_id` 均保持不变。
- 来源条文：`data/normalized/external-audit-ff8080816f3cbb3c016f40fe730c106d.json`（《海洋倾废管理条例》第24条附件二）及 `data/normalized/external-audit-ff8080816f3cbb3c016f41037d6c116b.json`（《电力安全事故应急处置和调查处理条例》第1—27条）。
- 交叉核对：`data/semantic/inventory_v2.json` 的模板、span、applicability、inherited_from、table；`reviews/legal-experts/major-defects.md/json`；`reviews/legal-experts/skipped-fragments.md/json`。
- 官方来源：国家法律法规数据库详情页，URL逐行写入结果JSONL。未修改inventory、黄金集、源码或Lean文件。

## 二、统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 95 | 95% |
| rejected | 4 | 4% |
| needs_legal_review | 0 | 0% |

置信度：high 97，medium 3，low 0。

| 文档 | confirmed_correct | corrected | rejected | 合计 |
|---|---:|---:|---:|---:|
| external-audit-ff8080816f3cbb3c016f40fe730c106d | 0 | 6 | 1 | 7 |
| external-audit-ff8080816f3cbb3c016f41037d6c116b | 1 | 89 | 3 | 93 |

## 三、关键法律判断

1. **海洋倾废附件二不是孤立名称清单。** 附件二第一项第（七）—（九）目及第二—四项均须结合第11条第2款，还原为“倾倒附件二所列废弃物应事先取得特别许可证”的义务。义务主体依第6条为需要向海洋倾倒废弃物的单位。
2. **但书作用域限于附件二第一项。** “但无害的或能在海水中迅速转化为无害物质的除外”位于第一项九目之后、第二项之前，覆盖第一项全部物质，不覆盖含弱放射性物质、沉底笨重废弃物及阴沟污泥/疏浚物三类。root-83因此拒绝为独立实例，例外并入各第一项成员。
3. **电力事故报告、应急处置、证据保全、调查与整改归入调查处理阶段；处罚、处分和刑事追责归入执行阶段。** 原抽取大量使用general，掩盖了事故生命周期的阶段差异。
4. **主体、条件、动作必须分离。** 政府/国务院/机构/人员/组织等泛称或介词残片不能代替明文义务主体；主体清单和“下列”不应进入conditions。
5. **列表项应继承主干而不是串行继承上一项。** 第10、17、24条各列表项分别继承报告义务、地方政府应急处置义务、调查报告义务；原链式inherited_from造成条件污染。
6. **第27条列举项是责任触发条件。** 第（一）—（三）项已并入处罚、处分、追刑主干的conditions，不应作为独立other实例；处分不以国家工作人员身份为刑事追责前提。

## 四、需工程修复清单

- **附件二许可义务重建**：将附件二各项与第11条第2款 `a11-p2-root-30` 关联；第一项九目统一挂接 `a24-p20-root-83` 的例外，第二至四项不得挂接。
- **第15条拆分**：`a15-p0-root-42` 保留电力调度机构发布命令的权限；需新增“发电企业、电力用户应当执行电力调度命令”的duty实例，不能把执行义务塞入权限action_key。
- **第27条条件合并**：将 `a27-p1-一-91`、`a27-p2-二-92`、`a27-p3-三-93` 的触发文字并入 `a27-p0-root-88` 至 `a27-p0-root-90` 的conditions，删除三条独立other实例。
- **阶段批量修正**：第6—11、14—26条事故报告/应急/调查/整改实例由general改为investigation；第25条责任处理及第27条责任后果由investigation改为execution。
- **继承关系重建**：第10、17、24条列表项直接继承各自主干；第8条热力/大坝报告继承本企业负责人前句；第18条电网企业支援继承重要电力用户供电中断条件。
- **模板ID**：corrected_template.id已纳入文档、模态、主体、阶段、source span、条件和例外，避免同条不同条件/动作共享模板键。

## 五、需仲裁清单

- 本轮 `needs_legal_review=0`。所有疑点均可在条文文义及上下文中确定。
- medium置信度3项，均属表示/建模口径而非实体法疑义：第12条第3款预案内容义务的主体表示（`a12-p2-root-36`）、第15条权限与执行义务的拆分方式（`a15-p0-root-42`）、第18条第2款无主语义务的主体表示（`a18-p1-root-53`）。

## 六、逐条裁决

| # | norm_id | verdict | confidence | 关键依据 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p17-七-80` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f40fe730c106d 第24条；inventory span 327-334，原引文逐字一致，region=appendix，table={}。附件二第一项第（七）目不是孤立物质名称；结合第十一条第二款，倾倒附件二所列废弃物应事先取得特别许可证。主体依第六条“需要向海洋倾倒废弃物的单位”，并继承附件二第一项“大量物质”及第二十段但书例外。 |
| 2 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p18-八-81` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f40fe730c106d 第24条；inventory span 335-351，原引文逐字一致，region=appendix，table={}。附件二第一项第（八）目应接入特别许可证义务，不能保留为other/名称残片；例外适用于第一项全部九目。 |
| 3 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p19-九-82` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f40fe730c106d 第24条；inventory span 352-371，原引文逐字一致，region=appendix，table={}。第（九）目既含“未列入附件一”的范围限定，也受附件二第一项“大量物质”及随后但书约束；模态应还原为事先取得特别许可证的义务。 |
| 4 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p20-root-83` | rejected | high | normalized external-audit-ff8080816f3cbb3c016f40fe730c106d 第24条；inventory span 372-395，原引文逐字一致，region=appendix，table={}。该句是附件二第一项九种物质共用的但书例外，不是独立行为规范；本切片第1—3条已挂接该例外，同项其他成员也应同样挂接，不应作为root-83单独成例，也不能错误继承给第二至四项。skipped-fragments报告亦要求其随特别许可证主规则恢复。 |
| 5 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p21-root-84` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f40fe730c106d 第24条；inventory span 396-410，原引文逐字一致，region=appendix，table={}。附件二第二项是独立类别，应接入第十一条第二款特别许可证义务；它位于第一项但书之后，不受该但书例外覆盖。 |
| 6 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p22-root-85` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f40fe730c106d 第24条；inventory span 411-448，原引文逐字一致，region=appendix，table={}。附件二第三项为特别许可证范围，不是other名称清单；不得继承第一项末尾但书。 |
| 7 | `external-audit-ff8080816f3cbb3c016f40fe730c106d-a24-p23-root-86` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f40fe730c106d 第24条；inventory span 449-475，原引文逐字一致，region=appendix，table={}。附件二第四项为特别许可证范围，应保留对第一、二项的内部引用；不得继承第一项末尾但书。 |
| 8 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a1-p0-root-1` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第1条；inventory span 0-59，原引文逐字一致，region=main，table={}。目的条款的立法主体是行政法规制定机关国务院；action_key不应混入条号和目的全文，立法目的也不是适用条件，阶段应为general而非investigation。 |
| 9 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a2-p0-root-2` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第2条；inventory span 0-81，原引文逐字一致，region=main，table={}。定义内容应进入action_key，不能把整句定义复述为conditions；删除条号残片。 |
| 10 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a3-p0-root-3` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第3条；inventory span 0-76，原引文逐字一致，region=main，table={}。该条设定事故等级的法定分类，属于定义/分类规范；条件只保留分级衡量因素，不复述整句。skipped-fragments报告明确要求恢复该分类。 |
| 11 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a3-p0-root-4` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第3条；inventory span 76-93，原引文逐字一致，region=main，table={}。该句是附表适用指引，本身不附加上一款分类作为条件，也无须继承root-3；region=main、table={}正确。 |
| 12 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a3-p0-root-5` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第3条；inventory span 93-134，原引文逐字一致，region=main，table={}。规范主体是提出方案的国务院电力监管机构，国务院是批准机关；动作和条件应分开，模态为procedure。 |
| 13 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a3-p1-root-6` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第3条；inventory span 135-253，原引文逐字一致，region=main，table={}。城市和电网供电形态是适用对象/条件，不是行为主体；主体应为国务院电力监管机构，国务院为批准机关。 |
| 14 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a4-p0-root-7` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第4条；inventory span 0-63，原引文逐字一致，region=main，table={}。主体应为国务院电力监管机构而非国务院；动作完整，调查处理阶段保留。 |
| 15 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a4-p1-root-8` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第4条；inventory span 64-136，原引文逐字一致，region=main，table={}。复合主体不能被压缩为国务院；主体清单不应进入action_key或conditions，“按照国家规定的权限和程序”是行为方式。应急处置归入事故处理阶段，采用investigation。 |
| 16 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a5-p0-root-9` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第5条；inventory span 0-57，原引文逐字一致，region=main，table={}。义务主体是电力企业、电力用户以及其他有关单位和个人，不能仅标为个人。 |
| 17 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a5-p1-root-10` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第5条；inventory span 58-117，原引文逐字一致，region=main，table={}。重要电力用户是义务主体；政府有关部门只是确定主体资格的条件，不是义务人。 |
| 18 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a6-p0-root-11` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第6条；inventory span 0-62，原引文逐字一致，region=main，table={}。主体应为电力企业和其他有关单位；事故报告与应急处置归入事故处理阶段，条件只保留“事故发生后”。 |
| 19 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a6-p0-root-12` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第6条；inventory span 62-93，原引文逐字一致，region=main，table={}。主体是电力企业；“事故发生后”来自同条前句，不应把“其他有关单位”混入条件。 |
| 20 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a7-p0-root-13` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第7条；inventory span 0-37，原引文逐字一致，region=main，table={}。禁止主体包括任何单位和个人，不能仅标为个人；行为覆盖报告、应急处置和调查处理。 |
| 21 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a8-p0-root-14` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第8条；inventory span 0-60，原引文逐字一致，region=main，table={}。主体应明确为事故现场有关人员；立即报告属于事故报告阶段。 |
| 22 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a8-p0-root-15` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第8条；inventory span 60-94，原引文逐字一致，region=main，table={}。主体、条件与动作原旨正确，阶段应由general细化为investigation。 |
| 23 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a8-p0-root-16` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第8条；inventory span 94-167，原引文逐字一致，region=main，table={}。义务人是本企业负责人而不是企业泛称；报告对象中的简称定义不应残入动作条件。 |
| 24 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a8-p0-root-17` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第8条；inventory span 167-195，原引文逐字一致，region=main，table={}。“还应当”的主语承前为本企业负责人；条件应去掉连接词“还”，并继承前句报告主体。 |
| 25 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a8-p0-root-18` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第8条；inventory span 195-240，原引文逐字一致，region=main，table={}。“还应当同时”的主语承前为本企业负责人；条件只保留大坝安全情形。 |
| 26 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a8-p1-root-19` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第8条；inventory span 241-270，原引文逐字一致，region=main，table={}。本款独立禁止迟报、漏报、瞒报、谎报，不受上一句水电厂大坝安全条件限制；主体应为电力企业及其有关人员。 |
| 27 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a9-p0-root-20` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第9条；inventory span 0-47，原引文逐字一致，region=main，table={}。主体应明确为事故发生地电力监管机构；核实和上报属于事故报告阶段。 |
| 28 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a9-p0-root-21` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第9条；inventory span 47-81，原引文逐字一致，region=main，table={}。通报主体承前为事故发生地电力监管机构；条件只保留供电用户停电。 |
| 29 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a9-p1-root-22` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第9条；inventory span 82-153，原引文逐字一致，region=main，table={}。主体是国务院电力监管机构，不是国务院；特别重大/重大事故与接到报告是两项适用条件。 |
| 30 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a10-p0-root-23` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第10条；inventory span 0-17，原引文逐字一致，region=main，table={}。“下列”是列表引导，不是适用条件；动作不应止于“包括下列内容”，主体依第六、八、九条概括为事故报告义务人。 |
| 31 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a10-p1-一-24` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第10条；inventory span 18-44，原引文逐字一致，region=main，table={}。列表项是报告内容义务，不是other物质/事项清单；主体承前，动作补全为在事故报告中说明。 |
| 32 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a10-p2-二-25` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第10条；inventory span 45-105，原引文逐字一致，region=main，table={}。列表项应继承报告义务主体和阶段，不能串行继承上一项作为条件；动作需保留完整报告内容。 |
| 33 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a10-p3-三-26` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第10条；inventory span 106-119，原引文逐字一致，region=main，table={}。列表项为报告内容义务；主体和阶段承前，删除项号，并不应继承上一项内容作为条件。 |
| 34 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a10-p4-四-27` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第10条；inventory span 120-158，原引文逐字一致，region=main，table={}。列表项为报告内容义务；主体和阶段承前，动作完整，不应把整项复述为条件。 |
| 35 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a10-p5-五-28` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第10条；inventory span 159-172，原引文逐字一致，region=main，table={}。原action_key“报告的情况”不完整；应补全为在事故报告中说明其他应当报告的情况，并继承报告义务主体。 |
| 36 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a10-p6-root-29` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第10条；inventory span 173-192，原引文逐字一致，region=main，table={}。补报义务独立于上一列表项，不应继承item五；主体为事故报告义务人，条件完整。 |
| 37 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a11-p0-root-30` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第11条；inventory span 0-115，原引文逐字一致，region=main，table={}。主体应保留“有关单位和人员”复合结构；动作完整，调查阶段正确。 |
| 38 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a11-p1-root-31` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第11条；inventory span 116-198，原引文逐字一致，region=main，table={}。本款主体承前为有关单位和人员；紧急处置改变现场的条件完整，调查阶段正确。 |
| 39 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a11-p2-root-32` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第11条；inventory span 199-233，原引文逐字一致，region=main，table={}。本句独立禁止故意破坏现场，不受上一款抢救/紧急措施条件限制；主体为任何单位和个人。与root-33按两个行为拆分正确。 |
| 40 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a11-p2-root-33` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第11条；inventory span 199-233，原引文逐字一致，region=main，table={}。本句独立禁止伪造、隐匿、毁灭证据，不应继承紧急改变现场条件；主体为任何单位和个人。 |
| 41 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a12-p0-root-34` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第12条；inventory span 0-79，原引文逐字一致，region=main，table={}。主体是国务院电力监管机构而非国务院；删除条号，保留编制依据和报批程序。 |
| 42 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a12-p1-root-35` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第12条；inventory span 80-143，原引文逐字一致，region=main，table={}。主体应为有关地方人民政府；动作完整，general阶段正确。 |
| 43 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a12-p2-root-36` | corrected | medium | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第12条；inventory span 144-209，原引文逐字一致，region=main，table={}。本句主语是预案，但义务实际由前两款编制主体承担；按上下文补全为国务院电力监管机构和有关地方人民政府，需工程/建模口径确认。 |
| 44 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a13-p0-root-37` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第13条；inventory span 0-32，原引文逐字一致，region=main，table={}。主体应明确为电力企业，不能泛称企业；其余字段正确。 |
| 45 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a13-p1-root-38` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第13条；inventory span 33-71，原引文逐字一致，region=main，table={}。主体应明确为电力监管机构；动作和一般阶段正确。 |
| 46 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a14-p0-root-39` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第14条；inventory span 0-55，原引文逐字一致，region=main，table={}。主体为有关电力企业；紧急处置属于事故处理阶段，条件只保留事故发生后。 |
| 47 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a14-p0-root-40` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第14条；inventory span 55-114，原引文逐字一致，region=main，table={}。权限主体是发电厂、变电站运行值班人员，不是一般人员；条件只保留危及人身和设备安全。 |
| 48 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a14-p1-root-41` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第14条；inventory span 115-145，原引文逐字一致，region=main，table={}。主体为有关电力企业；条件完整，抢修属于事故应急处置阶段。 |
| 49 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a15-p0-root-42` | corrected | medium | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第15条；inventory span 0-89，原引文逐字一致，region=main，table={}。本实例保留电力调度机构发布命令的权限；原action把“发电企业、电力用户应当执行”混入权限动作，应另拆一条执行义务，具体表示需建模口径确认。 |
| 50 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a15-p1-root-43` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第15条；inventory span 90-148，原引文逐字一致，region=main，table={}。主体应明确为电力调度机构；条件只保留事故风险情形，有权决定措施的动作完整。 |
| 51 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a16-p0-root-44` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第16条；inventory span 0-107，原引文逐字一致，region=main，table={}。复合主体不能被压缩为国务院；条件只保留大面积停电，动作完整。 |
| 52 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a17-p0-root-45` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第17条；inventory span 0-48，原引文逐字一致，region=main，table={}。主体为有关地方人民政府及有关部门；“下列”不是条件，大面积停电才是触发条件。 |
| 53 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a17-p1-一-46` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第17条；inventory span 49-105，原引文逐字一致，region=main，table={}。列表项为法定义务而非other；主体和触发条件承前，删除项号，动作完整。 |
| 54 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a17-p2-二-47` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第17条；inventory span 106-124，原引文逐字一致，region=main，table={}。列表项为应急处置义务；主体和条件承前，不应把整项复述为条件。 |
| 55 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a17-p3-三-48` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第17条；inventory span 125-172，原引文逐字一致，region=main，table={}。列表项为义务；主体承前，并保留本项重大伤亡或紧急转移安置人员的特别条件。 |
| 56 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a17-p4-四-49` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第17条；inventory span 173-210，原引文逐字一致，region=main，table={}。列表项为义务；主体承前，“下列”应替换为实际触发条件，动作完整。 |
| 57 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a17-p5-五-50` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第17条；inventory span 211-254，原引文逐字一致，region=main，table={}。列表项为义务；主体和条件承前，不能把“组织”作为主体。 |
| 58 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a18-p0-root-51` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第18条；inventory span 0-48，原引文逐字一致，region=main，table={}。主体明文为重要电力用户，不是未标明；条件只保留供电中断。 |
| 59 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a18-p0-root-52` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第18条；inventory span 48-74，原引文逐字一致，region=main，table={}。主体是电网企业；本句承前重要电力用户供电中断情形，并以自备应急电源无效为追加条件。 |
| 60 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a18-p1-root-53` | corrected | medium | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第18条；inventory span 75-132，原引文逐字一致，region=main，table={}。法条使用无主语“应当”，未明确义务人；保留未标明比泛称“人员”更忠实，具体主体建模需口径确认。 |
| 61 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a19-p0-root-54` | confirmed_correct | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第19条；inventory span 0-76，原引文逐字一致，region=main，table={}。恢复电网运行和电力供应的优先顺序是一般性行为规则；法条未明示主体，duty/未标明/general、完整动作、无条件例外期间、quote及table均正确。 |
| 62 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a20-p0-root-55` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第20条；inventory span 0-68，原引文逐字一致，region=main，table={}。主体应保留“事故应急指挥机构或者电力监管机构”复合选择结构；信息发布属于事故处置阶段。 |
| 63 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a21-p0-root-56` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第21条；inventory span 0-38，原引文逐字一致，region=main，table={}。这是法定调查职责分配，不是other；主体为国务院或者国务院授权的部门，条件为特别重大事故。 |
| 64 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a21-p1-root-57` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第21条；inventory span 39-65，原引文逐字一致，region=main，table={}。主体为国务院电力监管机构；不得继承特别重大事故条件，条件应为重大事故。 |
| 65 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a21-p2-root-58` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第21条；inventory span 66-99，原引文逐字一致，region=main，table={}。主体为事故发生地电力监管机构；不得继承特别重大事故条件，条件应为较大或一般事故。 |
| 66 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a21-p2-root-59` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第21条；inventory span 99-133，原引文逐字一致，region=main，table={}。权限主体应明确为国务院电力监管机构；“认为必要”和“较大事故”均为条件。 |
| 67 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a21-p3-root-60` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第21条；inventory span 134-176，原引文逐字一致，region=main，table={}。主体应明确为事故发生地电力监管机构；条件去掉连接词“也”，保留未造成停电的一般事故。 |
| 68 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a22-p0-root-61` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第22条；inventory span 0-71，原引文逐字一致，region=main，table={}。这是调查组组成程序；派人主体是四类机关，不是“机构”泛称或事故调查组本身。 |
| 69 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a22-p0-root-62` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第22条；inventory span 71-114，原引文逐字一致，region=main，table={}。“应当邀请”的主语承前为事故调查组，不是涉嫌人员；条件完整。 |
| 70 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a22-p1-root-63` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第22条；inventory span 115-145，原引文逐字一致，region=main，table={}。权限主体是事故调查组，不是一般人员；条件只保留调查工作需要。 |
| 71 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a22-p2-root-64` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第22条；inventory span 146-167，原引文逐字一致，region=main，table={}。这是指定组长的程序；主体是组织事故调查组的机关，“组织”不是主体残片，也不应把整句作为条件。 |
| 72 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a23-p0-root-65` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第23条；inventory span 0-55，原引文逐字一致，region=main，table={}。主体是事故调查组；“下列”不是条件，具体期限由后续两项分别规定。 |
| 73 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a23-p1-一-66` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第23条；inventory span 56-80，原引文逐字一致，region=main，table={}。该项是60日期限义务，不是other；主体承前，条件限定特别重大或重大事故。 |
| 74 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a23-p1-一-67` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第23条；inventory span 80-121，原引文逐字一致，region=main，table={}。延长权限主体是事故调查组，批准机关是条件；原action_key截断为“适当延长但延长的期限”，应补全并保留60日上限。 |
| 75 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a23-p1-一-68` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第23条；inventory span 80-121，原引文逐字一致，region=main，table={}。这是与延长权限并列的期限禁令；义务主体是事故调查组，不是批准机关，动作应完整表达“延长超过60日”。 |
| 76 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a23-p2-二-69` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第23条；inventory span 122-144，原引文逐字一致，region=main，table={}。该项是45日期限义务；主体承前，条件为较大或一般事故，不能继承特殊延长条件。 |
| 77 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a23-p2-二-70` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第23条；inventory span 144-185，原引文逐字一致，region=main，table={}。延长权限主体是事故调查组；动作补全，保留45日期限上限及批准条件。 |
| 78 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a23-p2-二-71` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第23条；inventory span 144-185，原引文逐字一致，region=main，table={}。期限禁令主体是事故调查组；动作应完整，条件与45日上限正确。 |
| 79 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a23-p3-root-72` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第23条；inventory span 186-203，原引文逐字一致，region=main，table={}。这是期限起算程序，不受“特殊情况经批准延长”条件限制；主体为事故调查组，原条件属于错误继承。 |
| 80 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a24-p0-root-73` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第24条；inventory span 0-21，原引文逐字一致，region=main，table={}。主体是事故调查组；“下列”不是条件，动作应补全为制作包括法定内容的调查报告。 |
| 81 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a24-p1-一-74` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第24条；inventory span 22-41，原引文逐字一致，region=main，table={}。列表项为报告内容义务；主体承前，删除项号，不把整项复述为条件。 |
| 82 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a24-p2-二-75` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第24条；inventory span 42-81，原引文逐字一致，region=main，table={}。列表项为报告内容义务；主体承前，动作完整，不应串行继承上一项。 |
| 83 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a24-p3-三-76` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第24条；inventory span 82-98，原引文逐字一致，region=main，table={}。列表项为报告内容义务；主体承前，删除项号。 |
| 84 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a24-p4-四-77` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第24条；inventory span 99-124，原引文逐字一致，region=main，table={}。列表项为报告内容义务；主体承前，动作完整。 |
| 85 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a24-p5-五-78` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第24条；inventory span 125-152，原引文逐字一致，region=main，table={}。列表项为报告内容义务；主体承前，动作完整。 |
| 86 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a24-p6-六-79` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第24条；inventory span 153-166，原引文逐字一致，region=main，table={}。列表项为报告内容义务；主体承前，“下列”不是条件。 |
| 87 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a24-p7-root-80` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第24条；inventory span 167-191，原引文逐字一致，region=main，table={}。主体是事故调查组；本句独立于列表，不应继承item六或“下列”条件。 |
| 88 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a24-p7-root-81` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第24条；inventory span 191-211，原引文逐字一致，region=main，table={}。主体是事故调查组成员；本句独立，不应继承“下列”条件。 |
| 89 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a25-p0-root-82` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第25条；inventory span 0-38，原引文逐字一致，region=main，table={}。这是同意报告后调查终止的法律效果，不是other；条件与后果应分开，主体为事故调查组。 |
| 90 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a25-p0-root-83` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第25条；inventory span 38-78，原引文逐字一致，region=main，table={}。义务主体是受委托调查的事故发生单位；条件完整，不能把“组织”作为主体。 |
| 91 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a25-p1-root-84` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第25条；inventory span 79-123，原引文逐字一致，region=main，table={}。本款独立适用，不受委托调查一般事故条件限制；处罚和处分属于调查后责任执行阶段。 |
| 92 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a25-p2-root-85` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第25条；inventory span 124-150，原引文逐字一致，region=main，table={}。义务主体是事故发生单位，不是有关机关；条件为本单位人员负有事故责任，阶段为责任处理执行。 |
| 93 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a26-p0-root-86` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第26条；inventory span 0-49，原引文逐字一致，region=main，table={}。主体应保留事故发生单位和有关人员；整改防止再发属于事故后续处理阶段。 |
| 94 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a26-p1-root-87` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第26条；inventory span 50-120，原引文逐字一致，region=main，table={}。主体是三类监管机关，不是“部门”泛称；主体清单不是适用条件，调查整改监督阶段正确。 |
| 95 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a27-p0-root-88` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第27条；inventory span 0-55，原引文逐字一致，region=main，table={}。处罚主体是电力监管机构，受罚对象是发生事故的电力企业主要负责人；条件应指向三个列举行为，后果单列。“上一年”是罚款计算基准，不是一年期限。 |
| 96 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a27-p0-root-89` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第27条；inventory span 55-73，原引文逐字一致，region=main，table={}。本句是并处处分责任，不是“国家”这一主体；法条未明示处分机关，保留未标明，条件应同时保留违法行为和国家工作人员身份。 |
| 97 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a27-p0-root-90` | corrected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第27条；inventory span 73-88，原引文逐字一致，region=main，table={}。本句是刑事责任后果；不能把“属于国家工作人员”作为追刑前提，条件应为列举行为＋构成犯罪，主体法条未明示。 |
| 98 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a27-p1-一-91` | rejected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第27条；inventory span 89-103，原引文逐字一致，region=main，table={}。第（一）项“不立即组织事故抢救”只是第27条处罚/处分/追刑共同适用的触发行为，已并入root-88至root-90的条件；它不是独立other规范，“组织”也不是主体。 |
| 99 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a27-p2-二-92` | rejected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第27条；inventory span 104-117，原引文逐字一致，region=main，table={}。第（二）项“迟报或者漏报事故”只是第27条责任主干列举的触发行为，已并入root-88至root-90的条件；不应作为独立other实例。 |
| 100 | `external-audit-ff8080816f3cbb3c016f41037d6c116b-a27-p3-三-93` | rejected | high | normalized external-audit-ff8080816f3cbb3c016f41037d6c116b 第27条；inventory span 118-136，原引文逐字一致，region=main，table={}。第（三）项“在事故调查处理期间擅离职守”只是第27条责任主干列举的触发行为，已并入root-88至root-90的条件；其阶段不能脱离处罚主干另设为investigation规范。 |

## 七、校验

- JSONL共100行，norm_id 100/100唯一且与输入顺序一致；每条含norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- 95个corrected均提供完整template/applicability；1个confirmed_correct与4个rejected的修正对象为null。
- 原引文100/100与inventory span逐字一致，故corrected_quote均为null；100个实例的table均为{}，无需table修正。
- 所有非空corrected_inherited_from目标均存在，无自引用；完整修正以 [norm-c203.jsonl](<reviews/round2/norm-review/results/norm-c203.jsonl>) 为准。
