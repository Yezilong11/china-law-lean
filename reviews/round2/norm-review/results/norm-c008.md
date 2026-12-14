# norm-c008 规范实例逐条复核报告

## 一、范围、方法与总体结论

复核对象为 [norm-c008.jsonl](<reviews/round2/norm-review/slices-compact/norm-c008.jsonl>) 的 **100/100** 个实例，均属《中华人民共和国行政许可法》（`administrative-licensing-law-2019`，2019 年修正，现行有效）第五十三条至第八十条。逐条对照了：

- [administrative-licensing-law-2019.json](<data/normalized/administrative-licensing-law-2019.json>) 第五十三条至第八十条条文；
- [inventory_v2.json](<data/semantic/inventory_v2.json>) 中对应 100 个 `NormInstance` 的 template、applicability、span、inherited_from 与 table；
- [major-defects.md](<reviews/legal-experts/major-defects.md>) / [major-defects.json](<reviews/legal-experts/major-defects.json>)；
- [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) / [skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。

程序化校验结果：

- 输入、输出各 **100 行**，`norm_id` 顺序一致、无重复、无遗漏；
- 100/100 条 slice quote 与 inventory span.quote 一致，且均为对应 normalized 条文的逐字连续子串；本轮 `corrected_quote` 全部为 `null`；
- 100/100 条 `region=main`、`table={}`；该文档 `skipped_fragments=[]`，无需恢复表格或附件碎片；
- 原 inventory 的 100 条 `inherited_from` 均为空；本片发现少量省略主体/“前款”指代应补继承，已在对应 evidence 和本报告第五节记录；
- 官方文本来源采用 normalized 文档记录的国家法律法规数据库页面：<https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f216bf96b1ae6>。本轮未另行联网改写条文，未猜造法条或 URL。

**总体结论：70 条需修正，26 条应拒绝为独立规范，4 条确认正确，0 条留待法律仲裁。** 主要问题不是引文错误，而是主体错绑、条件/责任碎片被误升格为独立规范、动作键拼接、阶段误标，以及但书和列举项未正确合并。

## 二、统计

### 2.1 裁决分布

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 4 | 4% |
| corrected | 70 | 70% |
| rejected | 26 | 26% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

### 2.2 置信度分布

| 置信度 | 数量 | 说明 |
|---|---:|---|
| high | 78 | 文本、主体、条件或拆分可由同句/同款直接证明 |
| medium | 22 | 主要涉及 duty/procedure/penalty/right 的建模口径、复合主体、阶段枚举或拆分粒度 |
| low | 0 | 无 |

### 2.3 70 条 corrected 的字段修正数

同一实例可涉及多个字段，故本表不可直接相加为 70。

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| actor_role | 37 | 法规文本/许可对象/被监督者被当作义务主体；复合主体或责任主体缺失 |
| action_key | 33 | 条号、序号、整句、条件与动作拼接、连接词残片、宾语缺失 |
| conditions | 61 | 整句重复入条件、“有下列情形之一/下列”空转、跨款污染、真正触发事实缺失 |
| stage | 18 | general、decision、investigation、execution、pre_decision 混用 |
| modality | 15 | other 泛化；procedure/duty/permission 与 right/penalty/liability/effect 混淆 |
| consequence | 13 | 责任结果未入 consequence，或把结果自身写入 conditions |
| exceptions | 8 | 但书未并入主规范，或把独立禁止误标为 exception |
| time_scope | 3 | “自受理申请之日起五日内”被截为“五日”、“当场”和“规定期限内”未录 |
| priority | 3 | 独立禁止误标 exception；完整“不予撤销”例外未标 exception |
| quote | 0 | 100/100 原文准确 |
| table | 0 | 100/100 空 table 正确 |

## 三、确认正确清单

| 实例 | 确认依据 |
|---|---|
| `a63-p0-root-196` | 禁止行政机关妨碍被许可人正常生产经营活动；主体、动作、investigation 阶段、空条件及 quote 均正确。 |
| `a63-p0-root-197` | 同句第二个禁止“索取或者收受被许可人的财物”拆分正确，字段均正确。 |
| `a63-p0-root-198` | 同句第三个禁止“谋取其他利益”拆分正确，字段均正确。 |
| `a68-p1-root-208` | 发现安全隐患时责令停止建造、安装和使用并责令相关单位立即改正；主体、复合动作、条件及 investigation 阶段正确。“立即”仅修饰改正动作，保留在 action_text 中即可。 |

## 四、拒绝清单与合并去向

### 4.1 纯但书片段（4 条）

| 实例 | 处理 |
|---|---|
| `a53-p0-root-159` | 并入第五十三条第一款主规范的 exceptions；该主规范不在本片。 |
| `a54-p0-root-165` | 同时并入 `a54-p0-root-163`、`a54-p0-root-164` 的 exceptions。 |
| `a57-p0-root-177` | 并入 `a57-p0-root-176` 的 exceptions。 |
| `a58-p0-root-179` | 仅并入 `a58-p0-root-178` 的 exceptions，不得继承到第二款 `root-180`。 |

理由：均为“法律、行政法规另有规定的，依照其规定”这一纯但书，没有独立行为；`actor_role=法律` 错误。

### 4.2 列举条件/违法情形被误升格为独立规范（22 条）

| 实例 | 合并去向 |
|---|---|
| `a69-p1-一-210` 至 `a69-p5-五-214` | 并入 `a69-p0-root-209` 的择一撤销条件。 |
| `a70-p1-一-220` 至 `a70-p6-六-225` | 并入 `a70-p0-root-219` 的择一注销条件。 |
| `a72-p1-一-229` 至 `a72-p8-八-236` | 并入 `a72-p0-root-227` / `a72-p0-root-228` 的违法情形条件。 |
| `a74-p1-一-241` 至 `a74-p3-三-243` | 并入 `a74-p0-root-239` / `a74-p0-root-240` 的违法情形条件。 |

理由：这些项目本身只是主干规范的条件或责任触发事实，没有独立于主干的完整“主体＋动作”。保留为独立实例会产生 `other/procedure/duty/prohibition` 等伪规范，并带有序号残片。

## 五、需工程修复清单

以下 ID 均为 slice 内短 ID，完整 ID 加前缀 `administrative-licensing-law-2019-`。

### P0：会改变规范身份或法律效果

1. **拒绝并合并 26 个碎片实例**
   - 纯但书：`a53-p0-root-159`、`a54-p0-root-165`、`a57-p0-root-177`、`a58-p0-root-179`。
   - 列举项：`a69-p1-一-210` 至 `a69-p5-五-214`；`a70-p1-一-220` 至 `a70-p6-六-225`；`a72-p1-一-229` 至 `a72-p8-八-236`；`a74-p1-一-241` 至 `a74-p3-三-243`。
   - 合并后的完整择一条件已写入各 chapeau 的 `corrected_applicability.conditions`。

2. **修正主体错绑（37 条）**
   - 法规文本、许可对象、被监督者误作主体：`a53-p3-root-162`、`a54-p0-root-163/164`、`a54-p1-root-166/167/168/169`、`a59-p0-root-184`、`a61-p1-root-189`、`a62-p0-root-193`、`a67-p0-root-204/205`、`a69-p8-root-218`、`a78-p0-root-253`、`a79-p0-root-255/256`、`a80-p0-root-258` 等。
   - 复合主体补全：`a54-p1-root-167/168/169`（行政机关或者行业组织）、`a58-p2-root-181`（行政机关和本级财政）、`a59-p0-root-184`（任何机关或者个人）、`a69-p0-root-209` / `a69-p6-root-215` / `a69-p7-root-216`（作出许可决定的机关或者其上级机关）。
   - 责任主体补全：`a72-p0-root-228`、`a73-p0-root-237/238`、`a74-p0-root-240`、`a75-p0-root-245`、`a75-p1-root-247/248`、`a77-p0-root-251` 等，不得泛标“人员”或“行政机关”。

3. **拆分被拼接的复合规范**
   - `a55-p0-root-170`：保留“按照技术标准、技术规范依法进行检验、检测、检疫”义务；同句“行政机关根据检验、检测、检疫结果作出行政许可决定”应另立 procedure 实例。
   - `a59-p0-root-183` / `a59-p0-root-184`：费用全部上缴国库与禁止截留挪用已正确拆为两条，需清除动作键串联。
   - `a74-p0-root-239`：仅保留上级/监察机关责令改正；对人员的行政处分应另立 liability 实例。
   - `a77-p0-root-250`：仅保留上级/监察机关责令改正；对人员的行政处分应另立 liability 实例。
   - `a58-p2-root-181`：若数据模型不接受复合主体，应拆为“行政机关预算列入与核拨”和“本级财政保障”两条义务。

4. **清理动作键残片与拼接（33 条）**
   - 去条号/序号：`a72-p0-root-227`、`a73-p0-root-237`、`a74-p0-root-239`、`a75-p0-root-244`、`a77-p0-root-250`、`a78-p0-root-252` 及所有已拒绝列举项。
   - 去整句/条件重复：`a53-p1-root-160`、`a54-p0-root-164`、`a56-p0-root-175`、`a62-p1-root-194`、`a69-p7-root-216`、`a69-p8-root-218` 等。
   - 补宾语/对象：`a59-p0-root-183`（全部上缴国库）、`a65-p0-root-200`（向行政机关举报）、`a69-p6-root-215`（撤销行政许可）、`a69-p8-root-217`（向被许可人赔偿）。

### P1：模态、阶段与适用条件

5. **模态修正（15 条）**
   - `other` → `duty/procedure/penalty/liability/effect`：`a54-p1-root-166`、`a55-p0-root-170`、`a62-p1-root-194`、`a69-p8-root-218`、`a75-p1-root-246`、`a78-p0-root-252`、`a79-p0-root-254`、`a80-p0-root-257` 等。
   - `permission` → `right`：`a53-p3-root-162`。
   - `procedure` → `prohibition`：`a69-p7-root-216`。
   - `duty` → `liability`：`a76-p0-root-249`。

6. **阶段修正（18 条）**
   - 许可决定/决定前：`a56-p0-root-174/175`。
   - 监督检查：`a61-p0-root-187`、`a64-p0-root-199`、`a65-p0-root-200/201`、`a68-p0-root-207`。
   - 许可后履行/执行：`a67-p0-root-205`。
   - 法律责任总则阶段：`a73-p0-root-237/238`、`a77-p0-root-250/251` 等由 execution 改 general。
   - 跨许可与监督的费用禁止：`a58-p0-root-178` 由 investigation 改 general。

7. **条件重建（61 条）**
   - 删除整句重复与主体尾巴：`a53-p2-root-161`、`a55-p1-root-172`、`a55-p2-root-173`、`a57-p0-root-176`、`a66-p0-root-202/203`、`a67-p1-root-206`、`a68-p0-root-207`、`a71-p0-root-226`、`a79-p0-root-254` 等。
   - 清除跨款/跨句污染：`a58-p1-root-180` 误承第一款但书；`a61-p1-root-189`、`a61-p2-root-190` 误承“监督检查时”；`a73-p0-root-238` 把“构成犯罪”误作正面条件。
   - 补真正触发事实：`a65-p0-root-201` 改为“向行政机关举报”；`a78-p0-root-253`、`a79-p0-root-255` 补前句隐瞒/虚假或不正当取得许可；`a80-p0-root-257/258` 展开第80条四项行为。

8. **例外与优先级（8 条 exceptions、3 条 priority）**
   - 将 `root-165` 并入 `root-163/164`，`root-177` 并入 `root-176`，`root-179` 并入 `root-178`，`root-216` 并入 `root-209/215` 的 exceptions。
   - `a54-p1-root-168/169` 的“但是”引入独立禁止，priority 应由 exception 清空。
   - `a69-p7-root-216` 本身是完整“不予撤销”例外规则，priority 应标 exception。

9. **time_scope 补录（3 条）**
   - `a55-p1-root-171`：`自受理申请之日起五日内`；
   - `a55-p1-root-172`：`当场`；
   - `a66-p0-root-203`：`规定期限内`。
   - `a78-p0-root-253` 的“一年”、`a79-p0-root-255` 的“三年”原值正确，保留。

### P2：继承、引用与元数据

10. **inherited_from / 引用关系**
    - 原 100 条均为空。建议至少补充：`a67-p0-root-205` → `a67-p0-root-204`（省略主体）；`a67-p1-root-206` → `a67-p0-root-204/205`（“前款”）；`a69-p7-root-216` → `a69-p0-root-209` / `a69-p6-root-215`（“前两款”）。
    - `a69-p8-root-217/218` 的“本条第一款/第二款”建议建立显式 reference 到 `root-209/root-215`。
    - 本轮输出 schema 没有 `corrected_inherited_from` 字段，相关建议已写入 evidence，未擅自在结果 JSONL 中增加字段。

11. **quote 与 table**
    - quote 修正 0 条；100/100 逐字准确。
    - table 修正 0 条；100/100 `{}` 正确。该文档无 skipped fragments，与 [skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>) 一致。

### 修正实例索引（70 条）

| 条文 | 需修正的短 ID |
|---|---|
| 53 | `a53-p1-root-160`、`a53-p2-root-161`、`a53-p3-root-162` |
| 54 | `a54-p0-root-163/164`、`a54-p1-root-166/167/168/169` |
| 55 | `a55-p0-root-170`、`a55-p1-root-171/172`、`a55-p2-root-173` |
| 56 | `a56-p0-root-174/175` |
| 57 | `a57-p0-root-176` |
| 58 | `a58-p0-root-178`、`a58-p1-root-180`、`a58-p2-root-181` |
| 59 | `a59-p0-root-182/183/184/185` |
| 60 | `a60-p0-root-186` |
| 61 | `a61-p0-root-187`、`a61-p1-root-188/189`、`a61-p2-root-190` |
| 62 | `a62-p0-root-191/192/193`、`a62-p1-root-194/195` |
| 64 | `a64-p0-root-199` |
| 65 | `a65-p0-root-200/201` |
| 66 | `a66-p0-root-202/203` |
| 67 | `a67-p0-root-204/205`、`a67-p1-root-206` |
| 68 | `a68-p0-root-207` |
| 69 | `a69-p0-root-209`、`a69-p6-root-215`、`a69-p7-root-216`、`a69-p8-root-217/218` |
| 70 | `a70-p0-root-219` |
| 71 | `a71-p0-root-226` |
| 72 | `a72-p0-root-227/228` |
| 73 | `a73-p0-root-237/238` |
| 74 | `a74-p0-root-239/240` |
| 75 | `a75-p0-root-244/245`、`a75-p1-root-246/247/248` |
| 76 | `a76-p0-root-249` |
| 77 | `a77-p0-root-250/251` |
| 78 | `a78-p0-root-252/253` |
| 79 | `a79-p0-root-254/255/256` |
| 80 | `a80-p0-root-257/258` |

## 六、需仲裁清单

本轮没有 `needs_legal_review` 裁决；以下为已给出可落地修正、但需法律/建模小组确认口径的争点。

| # | 争点 | 本轮处理 | 备选 | 涉及实例 |
|---:|---|---|---|---|
| 1 | 列举条件/违法情形是否可独立成规范 | 拒绝独立实例，并入 chapeau 择一条件 | 若系统要求保留 item，则只能作为 chapeau 的 sub-items，并继承主干 modality/actor/stage | 210–214、220–225、229–236、241–243 |
| 2 | 纯但书是否独立成 exception 规范 | 拒绝独立实例，并入主规范 exceptions | 保留独立 exception 实例但与主规范建立双向关联 | 159、165、177、179 |
| 3 | 第58条第3款复合主体 | 暂用“行政机关和本级财政” | 拆为行政机关预算义务与本级财政保障义务 | `a58-p2-root-181` |
| 4 | 第55条第1款、第74/77条复合规范拆分 | 本实例保留第一动作/责令改正，其余另立实例 | 若系统支持一个实例多动作，可保留 compound duty，但必须明确子动作主体 | `a55-p0-root-170`、`a74-p0-root-239`、`a77-p0-root-250` |
| 5 | 处罚规范的 modality | `a78/a79/a80` 使用 penalty；人员处分/刑责/赔偿使用 liability | 若 taxonomy 只允许规范动作模态，可改 duty，但 consequence 必须保留处罚/责任 | `a78-p0-root-252`、`a79-p0-root-254`、`a80-p0-root-257` |
| 6 | 程序性决定规则使用 procedure 还是 duty | 第54条决定程序、第56条核实程序用 procedure；考试组织公开用 duty | 全部统一为 duty，或增加独立 procedural_duty 子类型 | `a54-p0-root-163/164`、`a54-p1-root-166`、`a56-p0-root-175` |
| 7 | 跨阶段规范的 stage | 第58条收费禁止、第73条责任、第70条注销分别暂用 general/general/decision | 若允许多阶段，应拆为许可阶段与监督阶段，或增加 multi_stage | `a58-p0-root-178`、`a73-p0-root-237/238`、`a70-p0-root-219` |

## 七、与两份历史缺陷报告的交叉核对

### 7.1 major-defects

[major-defects.md](<reviews/legal-experts/major-defects.md>) / [major-defects.json](<reviews/legal-experts/major-defects.json>) 的两项 major 分别涉及劳动合同法赔偿责任模板和立法法第111条备案审查，本片无直接重叠。但本片重复出现同型失败模式：

- **对象/法规文本作主体**：如“法律”作但书主体、“法人”作许可决定主体、“行政机关”作举报权主体；
- **条件词触发伪动作**：如第70条“因不可抗力”被标 prohibition，第72/74条列举违法情形被标 duty/procedure；
- **动作在连接词/主体处拼接**：如第59条“全部上缴国库任何机关或者个人”、第65条“向行政机关举报行政机关”；
- **责任身份过粗或条件含结果自身**：第72至80条多处把行政处分、刑事责任、行政处罚本身写入 conditions。

### 7.2 skipped-fragments

[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) / [skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>) 报告的是附件/附表误隔离。本片 100 条全部 `region=main`、`table={}`，且该文档 `skipped_fragments=[]`，因此**无需触发碎片恢复分支**；但报告中“规范优先于隔离、条款内 region 不无限继承”的原则，可作为后续防止但书/列举项被错误隔离的回归要求。

## 八、建议回归断言

1. 第53、54、57、58条的“法律、行政法规另有规定”但书不得作为独立规范，也不得把“法律”作为 actor。
2. 第54条考试组织与公开义务主体必须为“行政机关或者行业组织”。
3. 第59条“任何机关或者个人不得截留、挪用、私分”主体不得仅为“个人”。
4. 第61条公众查阅权主体必须为“公众”；第62条如实提供义务主体必须为“被许可人”。
5. 第67条停业歇业禁止主体必须为“被许可人”，不是行政机关。
6. 第69条撤销主体必须为“作出行政许可决定的行政机关或者其上级行政机关”；第（一）至（五）项只能作为择一条件。
7. 第70条注销主体必须为行政机关；第（一）至（六）项只能作为择一条件。
8. 第72、74条列举违法情形不得独立成 duty/procedure/other 规范。
9. 第73、74、75、77、79、80条刑事责任主体不得泛标行政机关；应分别为工作人员、直接责任人员或被许可人。
10. 第78条一年禁申、第79条三年禁申主体必须为申请人，time_scope 分别为“一年”“三年”。
11. 第80条处罚与刑责条件必须展开第（一）至（四）项，不得仅保留“下列”。
12. 所有 action_key 不得残留条号、序号、单独“根据/按照/依照/并/的”，不得把下一分句主体拼入上一动作。

## 九、置信度与限制

- **高置信度 78 条**：引文、主体、条件、列举合并或拆分可由条文直接证明。
- **中置信度 22 条**：主要为模态分类、复合主体表示、阶段枚举和拆分粒度，已在第六节列出。
- **低置信度 0 条**。
- 限制：本轮只复核分配的 100 个实例，不对该法其他条文、其他文档或全库缺陷率作推断；未修改 inventory、黄金集、源码或 Lean 文件。所有可落地修正以 [norm-c008.jsonl](<reviews/round2/norm-review/results/norm-c008.jsonl>) 的 `corrected_template` / `corrected_applicability` 为准。
