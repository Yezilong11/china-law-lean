# norm-c005 规范实例逐条复核报告

## 一、范围、来源与判定口径

- 复核对象：[norm-c005.jsonl](../../slices-compact/norm-c005.jsonl) 的全部 **100** 个实例，均属《中华人民共和国行政许可法》（`administrative-licensing-law-2003`）第四十二条至第七十条。
- 原文核对：逐条读取 [normalized 文档](../../../../data/normalized/administrative-licensing-law-2003.json) 对应条文，并与 [inventory_v2.json](../../../../data/semantic/inventory_v2.json) 的 template、applicability、span、inherited_from 比对。100/100 原 quote 均为对应条文的逐字连续子串；仅 `root-125` 需要把同款但书补入 corrected_quote。
- 官方来源：国家法律法规数据库，<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf616a602c1>。normalized 元数据标记本版本为“已修改”、effective=2004-07-01；本报告复核的是仓内 2003 年 normalized 文本的抽取语义，不把版本状态字段当作现行效力结论。
- 交叉读取 [major-defects.md](../../../legal-experts/major-defects.md)/[major-defects.json](../../../legal-experts/major-defects.json) 与 [skipped-fragments.md](../../../legal-experts/skipped-fragments.md)/[skipped-fragments.json](../../../legal-experts/skipped-fragments.json)。两份报告均未直接涉及行政许可法；本片仍出现同型问题：条件中的情态词被升格为规范、法律文本被当作主体、动作残留条号/连接词/下一分句主语、枚举条件项被误作独立规范、“但是”被误当例外。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中该文档 `skipped_fragments=0`，与 skipped-fragments 报告一致，不涉及表格或附件恢复。
- 判定粒度：以“主体＋触发条件＋动作＋程序阶段＋例外”为最小规则；纯标题、条件/主体残片、孤立但书和枚举条件项不独立成规范，分别拒绝或并入主干。复合义务跨阶段时在 evidence 中明确拆分建议。

## 二、总体统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 6 | 6% |
| corrected | 73 | 73% |
| rejected | 21 | 21% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **91**，medium **9**，low **0**。

- confirmed_correct：`root-132`、`root-169`、`root-178`、`root-184`、`root-187`、`root-204`。
- corrected：`root-122`、`root-123`、`root-125`、`root-127`、`root-128`、`root-129`、`root-131`、`root-133`、`root-134`、`root-136`、`root-137`、`root-138`、`root-139`、`root-140`、`root-141`、`root-142`、`root-143`、`root-144`、`root-145`、`root-146`、`root-147`、`root-149`、`root-150`、`root-151`、`root-152`、`root-153`、`root-154`、`root-156`、`root-157`、`root-158`、`root-159`、`root-160`、`root-162`、`root-163`、`root-164`、`root-165`、`root-166`、`root-167`、`root-168`、`root-170`、`root-171`、`root-172`、`root-174`、`root-176`、`root-177`、`root-179`、`root-180`、`root-181`、`root-182`、`root-183`、`root-185`、`root-186`、`root-188`、`root-189`、`root-190`、`root-191`、`root-192`、`root-193`、`root-194`、`root-195`、`root-196`、`root-197`、`root-198`、`root-199`、`root-200`、`root-201`、`root-202`、`root-203`、`root-205`、`root-211`、`root-213`、`root-214`、`root-215`。
- rejected：`root-124`、`root-126`、`root-130`、`root-135`、`root-148`、`root-155`、`root-161`、`root-173`、`root-175`、`root-206`、`root-207`、`root-208`、`root-209`、`root-210`、`root-212`、`root-216`、`root-217`、`root-218`、`root-219`、`root-220`、`root-221`。

### 字段修正分布

仅统计 corrected 实例；同一实例可涉及多个字段。

| 字段 | 修正数 | 实例 |
|---|---:|---|
| modality | 8 | `root-128`、`root-141`、`root-150`、`root-158`、`root-160`、`root-162`、`root-190`、`root-214` |
| actor_role | 31 | `root-122`、`root-123`、`root-125`、`root-128`、`root-134`、`root-139`、`root-140`、`root-141`、`root-142`、`root-143`、`root-145`、`root-147`、`root-150`、`root-158`、`root-159`、`root-160`、`root-162`、`root-163`、`root-164`、`root-165`、`root-166`、`root-177`、`root-180`、`root-182`、`root-185`、`root-189`、`root-195`、`root-200`、`root-201`、`root-205`、`root-214` |
| action_key | 31 | `root-122`、`root-125`、`root-128`、`root-134`、`root-137`、`root-138`、`root-140`、`root-142`、`root-143`、`root-150`、`root-151`、`root-152`、`root-153`、`root-156`、`root-159`、`root-160`、`root-162`、`root-166`、`root-171`、`root-174`、`root-176`、`root-177`、`root-179`、`root-190`、`root-196`、`root-197`、`root-198`、`root-199`、`root-211`、`root-213`、`root-214` |
| stage | 24 | `root-125`、`root-127`、`root-144`、`root-145`、`root-147`、`root-162`、`root-163`、`root-164`、`root-165`、`root-166`、`root-167`、`root-170`、`root-171`、`root-174`、`root-176`、`root-177`、`root-183`、`root-195`、`root-196`、`root-197`、`root-201`、`root-203`、`root-213`、`root-215` |
| conditions | 65 | `root-122`、`root-123`、`root-125`、`root-128`、`root-129`、`root-131`、`root-133`、`root-134`、`root-136`、`root-137`、`root-138`、`root-139`、`root-140`、`root-141`、`root-142`、`root-143`、`root-144`、`root-146`、`root-147`、`root-149`、`root-150`、`root-151`、`root-152`、`root-153`、`root-154`、`root-156`、`root-157`、`root-158`、`root-159`、`root-160`、`root-162`、`root-163`、`root-164`、`root-165`、`root-166`、`root-168`、`root-170`、`root-171`、`root-172`、`root-174`、`root-176`、`root-177`、`root-179`、`root-180`、`root-181`、`root-185`、`root-186`、`root-188`、`root-189`、`root-190`、`root-191`、`root-192`、`root-193`、`root-194`、`root-195`、`root-197`、`root-198`、`root-199`、`root-200`、`root-202`、`root-203`、`root-205`、`root-213`、`root-214`、`root-215` |
| exceptions | 11 | `root-125`、`root-147`、`root-154`、`root-159`、`root-160`、`root-164`、`root-165`、`root-172`、`root-174`、`root-205`、`root-211` |
| time_scope | 8 | `root-149`、`root-150`、`root-163`、`root-168`、`root-170`、`root-198`、`root-199`、`root-202` |
| priority | 11 | `root-125`、`root-147`、`root-154`、`root-159`、`root-160`、`root-164`、`root-165`、`root-172`、`root-174`、`root-205`、`root-211` |
| quote | 1 | `root-125` |
| inherited_from | 0 | 无 |
| table | 0 | 无 |

`inherited_from` 非空仅有 `root-152`，其继承 `root-151` 的互补适用关系正确，保留；其余实例原字段均为空，无需修正。所有 `table` 为空且正确。

## 三、主要缺陷

### 3.1 主体错绑或缺失

- `root-122/123` 将延长许可办理期限的主体泛标为“政府”，漏掉本法第二十六条统一/联合/集中办理的行政机关前提。
- `root-125/145/147/200/201` 漏标下级行政机关、被许可人等真实主体；`root-139/141/158/185/189/201` 把权利或义务主体错标为“人员”“工作人员”“行政机关”。
- `root-159/160/162–165` 将公民、法人、行业组织等对象或组织者错标为决定/考试义务主体；`root-180` 遗漏“任何机关或者个人”的复合禁止主体。
- `root-182/195` 应分别限定为上级行政机关、违法行为发生地的行政机关；`root-177` 的预算与财政保障核拨涉及两类主体。

### 3.2 动作残片、整句复用与跨阶段合并

- `root-124/130/135` 是条件加主语残片或纯列表标题，不能独立成规范。
- `root-128/138/140/142/151/153/156/179/196` 的 action_key 残留条号、整句、下一分句主语或对象缺失。
- `root-157` 合并“作出准予决定”和“颁发证件”，横跨 decision/service；`root-166` 合并检验义务与决定义务；`root-177` 合并预算列入与财政核拨。报告给出暂定修正，但工程层应拆条。
- `root-150/214` 是“视为准予延续”“利益不受保护”的法律效果，不应标 procedure；`root-128` 的期间不计算亦为 effect。

### 3.3 条件、例外与枚举项

- `root-131` 漏掉两类听证触发条件；`root-136–144` 多处把“下列”当作条件，未落实听证程序前提。
- `root-147/154/159/160/172/174/205/211` 的但书或公共利益例外未进入主干；对应孤立例外实例 `root-148/155/161/173/175/212` 应拒绝。
- `root-149/176` 错误继承上一款但书；`root-186` 错误继承上一款“监督检查时”条件。
- `root-206–210`、`root-216–221` 是撤销/注销的择一条件项，不应独立升格为规范；已分别并入 `root-205`、`root-215`。

### 3.4 阶段与模态

- 许可申请、审查、听证、检验、考试公布等决定前事项应由 `pre_decision` 标识；许可证件颁发/送达应由 `service` 标识；监督检查由 `investigation` 标识。
- `root-141/158` 的听证参与和复议诉讼是程序性权利，修正为 right；`root-159/160/190` 的强制性决定或检验程序修正为 duty；`root-162` 的考试组织公开义务由 other 修正为 duty。
- `root-164/165` 的“但是”引入附加禁止，不是对上文义务的例外，priority/exceptions 已清空。

## 四、需修复清单

### P0：规范身份与主体

1. **拒绝 21 个非独立实例**：`root-124`、`root-126`、`root-130`、`root-135`、`root-148`、`root-155`、`root-161`、`root-173`、`root-175`、`root-206`、`root-207`、`root-208`、`root-209`、`root-210`、`root-212`、`root-216`、`root-217`、`root-218`、`root-219`、`root-220`、`root-221`。
2. **合并例外**：`root-126→125`；`root-148→147`；`root-155→154`；`root-161→159/160`；`root-173→172`；`root-175→174`；`root-212→205/211`。
3. **合并枚举条件**：`root-206–210→205`；`root-216–221→215`。纯标题 `root-135` 直接拒绝，不合并。
4. **主体绑定修复**：`root-122`、`root-123`、`root-125`、`root-128`、`root-134`、`root-139`、`root-140`、`root-141`、`root-142`、`root-143`、`root-145`、`root-147`、`root-150`、`root-158`、`root-159`、`root-160`、`root-162`、`root-163`、`root-164`、`root-165`、`root-166`、`root-177`、`root-180`、`root-182`、`root-185`、`root-189`、`root-195`、`root-200`、`root-201`、`root-205`、`root-214`。
5. **复合规则拆条**：
   - `root-157`：拆为“作出准予许可决定”（decision）与“向中标人、买受人颁发许可证件”（service）。
   - `root-166`：本行暂保留检验义务；新增“根据检验、检测、检疫结果作出行政许可决定”（decision）。
   - `root-177`：拆为行政机关将经费列入预算，以及本级财政保障并核拨经费。

### P1：模态、阶段与作用域

6. **模态修正**：`root-128`、`root-141`、`root-150`、`root-158`、`root-160`、`root-162`、`root-190`、`root-214`。
7. **阶段修正**：`root-125`、`root-127`、`root-144`、`root-145`、`root-147`、`root-162`、`root-163`、`root-164`、`root-165`、`root-166`、`root-167`、`root-170`、`root-171`、`root-174`、`root-176`、`root-177`、`root-183`、`root-195`、`root-196`、`root-197`、`root-201`、`root-203`、`root-213`、`root-215`。
8. **条件重建**：`root-122`、`root-123`、`root-125`、`root-128`、`root-129`、`root-131`、`root-133`、`root-134`、`root-136`、`root-137`、`root-138`、`root-139`、`root-140`、`root-141`、`root-142`、`root-143`、`root-144`、`root-146`、`root-147`、`root-149`、`root-150`、`root-151`、`root-152`、`root-153`、`root-154`、`root-156`、`root-157`、`root-158`、`root-159`、`root-160`、`root-162`、`root-163`、`root-164`、`root-165`、`root-166`、`root-168`、`root-170`、`root-171`、`root-172`、`root-174`、`root-176`、`root-177`、`root-179`、`root-180`、`root-181`、`root-185`、`root-186`、`root-188`、`root-189`、`root-190`、`root-191`、`root-192`、`root-193`、`root-194`、`root-195`、`root-197`、`root-198`、`root-199`、`root-200`、`root-202`、`root-203`、`root-205`、`root-213`、`root-214`、`root-215`。
9. **例外补录**：`root-125`、`root-147`、`root-154`、`root-159`、`root-160`、`root-164`、`root-165`、`root-172`、`root-174`、`root-205`、`root-211`。
10. **time_scope 补录**：`root-149`、`root-150`、`root-163`、`root-168`、`root-170`、`root-198`、`root-199`、`root-202`。
11. **action_key 去残片**：`root-122`、`root-125`、`root-128`、`root-134`、`root-137`、`root-138`、`root-140`、`root-142`、`root-143`、`root-150`、`root-151`、`root-152`、`root-153`、`root-156`、`root-159`、`root-160`、`root-162`、`root-166`、`root-171`、`root-174`、`root-176`、`root-177`、`root-179`、`root-190`、`root-196`、`root-197`、`root-198`、`root-199`、`root-211`、`root-213`、`root-214`。

### P2：文本与元数据

12. `root-125` 的 corrected_quote 补入“但是，法律、法规另有规定的，依照其规定”；应用时须同步扩展 span.end 和 quote_sha256。
13. 其余 99 条原 quote 均为逐字连续引文，无需改 quote；所有 table 为空且正确；`root-152` 的 inherited_from 正确。

## 五、建议回归断言

1. 第四十二条统一/联合/集中办理的延长主体必须是办理许可的行政机关，条件须含本法第二十六条办理方式、四十五日不能办结和本级政府负责人批准。
2. 第四十三条审查义务主体必须为下级行政机关，stage=pre_decision，time_scope=二十日，例外为法律、法规另有规定。
3. 第四十四条颁发、送达证件 stage=service，time_scope=十日。
4. 第四十五条期间不计算为 effect；书面告知义务条件只保留需要听证等程序事项，不重复期间计算效果。
5. 第四十六条公告听证条件必须覆盖两类听证事项；第四十八条“下列”不得作为有效条件。
6. 第四十八条回避申请和听证参与主体为申请人、利害关系人；根据笔录作决定 stage=decision。
7. 第五十条延续申请主体为被许可人，例外只作用于申请期限；逾期未决为 effect，不得继承上款但书。
8. 第五十三条复议诉讼为 right/申请人/review；第五十四条考试组织主体为行政机关或者行业组织，附加禁止不得标 exception。
9. 第五十五条检验义务为 pre_decision，根据结果作决定应另立 decision 实例；第五十六条当场登记 stage=decision；第五十七条数量限制决定须保留法律、行政法规另有规定例外。
10. 第五十八条禁止收费范围须含实施许可与监督检查，格式文本免费规则不得继承第一款但书。
11. 第五十九条截留挪用私分主体必须为任何机关或者个人；第六十一条查阅记录权利主体必须为公众。
12. 第六十二条如实提供材料义务主体必须为被许可人；第六十三条三项禁止均须带实施监督检查范围。
13. 第六十七条停业歇业禁止主体必须为被许可人且 stage=execution。
14. 第六十九条撤销权限主体含上级行政机关，五项情形并入条件，公共利益重大损害例外同时覆盖第一、二款；补偿 stage=execution，利益不受保护为 effect。
15. 第七十条注销义务 stage=execution，六项情形全部并入条件，不产生独立枚举规范。

## 六、需工程/建模口径确认（无 needs_legal_review）

| # | 口径问题 | 本轮处理 | 涉及实例 |
|---:|---|---|---|
| 1 | 复合义务是否允许一条跨 decision/service | 暂按复合 duty 修正，但清单要求拆条 | root-157、root-166、root-177 |
| 2 | 程序中的“可以”在参与/救济场景用 right 还是 permission | 使用 right | root-141、root-158 |
| 3 | 法律效果条款 actor 如何表示 | 使用未标明，效果写入 action_key | root-128、root-150、root-214 |
| 4 | 撤销与注销的阶段枚举 | 撤销相关作决定用 decision，注销及撤销后赔偿用 execution | root-205/211/213、root-215 |

以上均为建模粒度问题，不构成实体法疑义，因此 `needs_legal_review=0`。

## 七、结论

本片 100 条全部覆盖：**6 条确认正确、73 条修正、21 条拒绝、0 条需法律复核**。最高优先级是拒绝并合并枚举条件/孤立但书、修复主体绑定、清除动作残片，以及拆分跨阶段复合义务。所有修正均以 normalized 原文和 inventory 实例为依据，未修改 inventory、黄金集、源码或其他复核文件。
