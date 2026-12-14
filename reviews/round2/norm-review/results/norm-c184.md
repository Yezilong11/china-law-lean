# norm-c184 规范实例复核报告

## 一、范围、方法与总体结论

复核对象为 `reviews/round2/norm-review/slices-compact/norm-c184.jsonl` 全部 **100** 个规范实例：`external-audit-ff8080816f3cbb3c016f409700e404e5`（《中华人民共和国邮政法实施细则》）第40—65条 **59** 条，以及 `external-audit-ff8080816f3cbb3c016f40d73bfc06b1`（《中华人民共和国城镇集体所有制企业条例》）第1—13条 **41** 条。

- 已逐条读取两份 `data/normalized/<document-id>.json` 对应条文，并将100条与 `data/semantic/inventory_v2.json` 对应实例逐字段比对；100/100 均能找到，quote 与 inventory span 完全一致。
- 100/100 quote 均为对应 normalized 条文的连续原文，无错字、漏字、拼接或版本差异，故本批 **无 `corrected_quote`**。全部 `region=main`、`table={}`，两文档 `skipped_fragments` 均为0，不涉及表格或附件隔离问题。
- 已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两份报告未直接涉及本批两部法规；本片沿用其不得把对象当主体、不得留下介词/连接词残片、不得丢失触发条件、不得把权限误作义务、责任后果不得替代规则身份等复核标准。
- 官方文本来源为 normalized 元数据所载国家法律法规数据库详情页：邮政法实施细则 <https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f409700e404e5>；城镇集体所有制企业条例 <https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40d73bfc06b1>。未猜造法条或URL。

**裁决统计：confirmed_correct 0，corrected 96，rejected 4，needs_legal_review 0；置信度 high 98、medium 2、low 0。**

## 二、字段修正统计

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 49 | other泛化；处罚/责任/权利/权力/效果/定义误判；条件中的可以误作许可 |
| actor_role | 90 | 未标明、部门、人员、企业、机构等泛称；对象或批准机关误作主体；复合主体不完整 |
| action_key | 69 | 条号或序号残留；条件/主体残片；连接词结尾；动作截断 |
| stage | 17 | 查验、通知、执行、一般治理阶段混用 |
| conditions | 85 | 整句重复入条件、主体混入条件、下列占位、遗漏真实触发条件 |
| exceptions | 4 | 但书/除…外未入例外，或把并列义务误作例外 |
| time_scope | 3 | 变更前三日、四十五日、自发布之日起等时限需完整保留 |
| consequence | 18 | 处罚、责任或法律效果与动作/条件混写 |
| inherited_from | 33 | 自继承、错误继承、遗漏列表引导句或程序前句 |
| quote | 0 | 100/100原文准确 |
| table | 0 | 全部为空且正确 |

## 三、主要缺陷与工程修复清单

### 3.1 主体与动作

1. **泛称主体改为条文主体**：邮电部、邮电管理局、各运输部门、相关运输部门、海关、检疫部门、邮政工作人员、用户、有关单位等均按原文补全；不能以“未标明/部门/人员/企业/机构”代替可识别主体。
2. **对象与主体倒置**：第44条“运输单位承运的邮件”、第47条“带有邮政专用标志的邮政车辆”、第48条“海关依法开拆查验的印刷品”等是对象或条件，不是义务主体。
3. **残片动作**：第46条root-140/142、第49条root-154、第50条root-162均为条件或主体残片，已拒绝；第58条“并处罚款还”补全为“并处罚款”。
4. **条号/序号残留**：第51、53—56、59—65条及城镇集体企业条例大量action_key含“第X条”或“一/（一）”等序号，已去除。

### 3.2 模态与阶段

1. **处罚与责任**：第46条第二款、第48条海关责任、第50条第三款、第54—57条、第59—61条分别改为liability或penalty，不能以duty/procedure/other承载。
2. **权利、权力、效果、定义**：城镇集体企业条例第4条定义及选项、第6条法人资格与权益保护、第8条职工管理权、第9条职工大会权力、第64条解释权、第65条施行日期等已分别归入definition/right/power/effect。
3. **阶段**：海关/检疫查验、邮包开拆、封装、验放等归investigation；通知、交接、保管、签收等归service；处罚、追回、罚款、没收归execution；一般组织治理与定义归general。

### 3.3 条件、例外与继承

1. **真实触发条件**：第42条邮政通信需要、第43条委托运输、第44条临时停运、第46条损害情形、第47条违章、第48条不到场与延误、第50条没收/销毁、第56—58条违法行为等均补入conditions。
2. **例外作用域**：第46条派员押运、不可抗力、海难抛弃货物的“至最后”，以及第2条乡村农民集体举办企业除外，均写入exceptions；第50条“除…发出通知外”是并列义务，不是例外。
3. **错误继承**：删除第40、44、45、49条的自继承或无依据继承；补回第48条查验程序、第50条封存期限、第57条无着邮件效果、第58条授权办法、第4/12/13条列表项对引导句的继承。

### 3.4 拆分、合并与拒绝

- **拒绝4条**：`a46-p1-root-140` 并入root-141；`a46-p2-root-142` 并入root-143；`a49-p0-root-154` 并入root-155；`a50-p1-root-162` 并入root-163。均为同句重复残片，无独立规范内容。
- **同句多主体/多动作**：第45条悬挂邮旗与港口优先放行已分别由root-137/138承载；第48条root-151（海关开拆、邮政人员配合）、root-152（共同封装、加封签）与第58条三项处理规则已在单行内保留完整内容，建议工程层进一步按主体/动作拆分。
- **单行复合保留**：第42条root-133的规划义务与邮政企业费用承担、第4条root-9的主导地位定义/51%标准/特别降低许可，已分别在consequence或conditions中保全全部内容，并建议工程层另拆。
- **列表项不拒绝**：第4条三项定义选项、第12条六项设立条件、第13条十一项章程事项均具有规范意义；已还原为definition或duty并继承引导句。第13条引导句完整列出十三项，包含本切片未分配的第十二、十三项。

## 四、需仲裁清单

| norm_id | 当前修正 | 仲裁理由 | 建议 |
|---|---|---|---|
| `external-audit-ff8080816f3cbb3c016f409700e404e5-a42-p2-root-133` | actor_role=未标明；规划义务入template，费用承担入consequence；confidence=medium | “新建、改建、扩建…应当统一规划”未明示义务主体，不能仅凭前段相关运输部门确定具体建设单位 | 字面抽取优先时保留未标明；语义建模时可另拆建设单位规划义务与邮政企业费用承担 |
| `external-audit-ff8080816f3cbb3c016f40d73bfc06b1-a4-p4-三-9` | actor_role=城镇集体所有制企业；permission；priority=exception；confidence=medium | “特殊情况经过原审批部门批准，可以适当降低”的权限主体未明写，既可能建模为企业申请降低，也可能建模为审批机关批准降低 | 当前按本条集体企业语境补足；若要求字面主体，则改为未标明并保留批准条件 |

## 五、校验记录与限制

- 输出JSONL共100行，norm_id与输入100/100一一对应、顺序一致且唯一；每条含规定字段。
- corrected行均提供完整corrected_template与corrected_applicability；rejected行的修正模板、适用性、引文与继承均为null。
- 所有corrected_template.id按文档、模态、主体、阶段、priority、scope、条件、例外和动作确定性生成，100条内唯一；conditions/exceptions的scope回指inventory实际span。
- 所有非空corrected_inherited_from均为完整norm_id，目标存在于inventory，无自引用；本批无confirmed_correct行。
- 本轮只复核分配的100个实例，不对两部法规其他条文或全库缺陷率作推断；未修改inventory、黄金集、源码、normalized或Lean文件。所有修正以 `reviews/round2/norm-review/results/norm-c184.jsonl` 为准。
