# norm-c166 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c166.jsonl` 全部 **100** 个唯一规范实例，覆盖《中华人民共和国税收征收管理法》第54—94条（92条）和《中华人民共和国邮政法》第1—3条（8条）。
- 原文依据：逐条读取两份 `data/normalized/<document-id>.json` 对应条文，并逐条比对 `data/semantic/inventory_v2.json` 的 template、applicability、span、inherited_from 与 table。compact 切片与 inventory 仅邮政法第3条第二款 exceptions 的文本形式有差异，语义问题以下列裁决为准。
- 引文校验：100/100 条原 quote 均为对应条文的逐字连续子串，span.quote 与 slice.quote 一致，故全部 `corrected_quote=null`。100条均为 `region=main`、`table={}`，无表格或附件元数据错误。
- 专家材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。两项major针对劳动合同法和立法法，本片无直接重叠；但本片同样出现法规文本/对象冒充主体、条件从句误作动作、动作在连接词处截断、责任条件丢失和错误继承，按“主体＋触发条件＋动作/后果＋阶段＋例外”口径重建。两部法律在 skipped-fragments 报告中均无隔离碎片，本片无需恢复附件或表格规范。
- 官方文本来源：国家法律法规数据库页面元数据，税收征收管理法 <https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf78cff0785>；邮政法 <https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7bb6307f3>。未使用二手来源，未猜造法条或URL。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 93 |
| rejected | 5 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 87 |
| medium | 13 |
| low | 0 |

修正字段分布（同一实例可涉及多个字段；仅统计 corrected 行）：

| 字段 | 修正数 |
|---|---:|
| modality | 30 |
| actor_role | 76 |
| action_key | 78 |
| stage | 42 |
| conditions | 86 |
| exceptions | 2 |
| time_scope | 3 |
| inherited_from | 21 |
| consequence | 45 |
| priority | 1 |
| quote | 0 |

## 三、主要缺陷与处理

1. **权力主体与规制对象倒置**：第54条六项检查权、第55条保全/执行权限、第58—59条检查权限和义务，原实例大量把纳税人、扣缴义务人、企业或人员当作主体，均按条文明示的税务机关、检查人员或被检查人重建。
2. **处罚规范的主体、动作和后果混同**：第60—76条原实例常把受处罚人写成处罚权主体，或把条号、违法条件、处罚结果拼成 action_key。本报告将处罚权主体统一为税务机关等法定处置机关，将触发事实放入 conditions，将追缴、罚款、没收、处分等放入 consequence；实际强制执行（第68条、第88条第三款）保留 execution。
3. **枚举情形不独立升格**：第60条第（一）至（五）项只是“下列行为之一”的择一条件，5条全部拒绝独立成规范，并完整并入第60条引领句及情节严重档。
4. **条件丢失、污染与错误继承**：第63、65、66、67、70、71、78—82、84条的下位责任档均补全基础违法事实；第78条刑事责任直接继承200，不再经过201赔偿责任串联；邮政法第2条第三款清除错误继承的上一款条件。
5. **救济阶段与复合主体**：第88条申请复议、起诉统一为 review；纳税担保人补入第一款三项实例主体；第二款复议与起诉已由225/226分载，225尾部“也”残片清除。
6. **但书例外作用域**：邮政法第3条中段法定通信检查移入 exceptions，后段仅保留“法律另有规定”为例外，并删除错误继承的通信检查条件。
7. **法律效果与施行衔接**：第92条改为 effect 并补本法施行前颁布的时间范围；第94条改为 effect，time_scope 由拆分日期修正为“2001年5月1日起”。

## 四、需工程修复清单

### P0：规则身份与主体

- 第54—59条：以“税务机关有权进行下列税务检查”为引领，六项均不得继承纳税人、企业等对象作为主体；第59条拒绝权主体必须为被检查人。
- 第60—76条：处罚/处分实例的 actor_role 与 action_key 必须一致；不得把法律、行政法规、国家、纳税人等法源或对象自动填为处罚权主体。
- 第78—87条：刑事责任与行政处分必须分别成例；“尚不构成犯罪”档不得继承“构成犯罪”结果作为条件。
- 邮政法第2—3条：定义主体不为国家；禁止主体必须保留“任何组织或者个人”完整复合表达。

### P0：拒绝与合并

- 拒绝 `a60-p1-一-160`、`a60-p2-二-161`、`a60-p3-三-162`、`a60-p4-四-163`、`a60-p5-五-164`，将五项择一违法情形完整并入 `a60-p0-root-158` 和 `a60-p0-root-159`。

### P1：拆分建议

- 第57条 `a57-p0-root-154`：本行仅承载税务机关调查权；应另建 duty 实例承载“有关单位和个人有义务向税务机关如实提供有关资料及证明材料”，主体为有关单位和个人。
- 第73条 `a73-p0-root-194`：机构罚款与直接责任人员罚款处罚对象不同，建议拆成两条 penalty。
- 第76条 `a76-p0-root-197`：责令限期改正与对责任人员的行政处分建议拆成机关纠正义务和人员处分两条。
- 第84条 `a84-p0-root-217`：撤销决定、补征税款、退还不应征税款、追究人员行政责任建议按可执行后果拆条，或在结构化 consequence 中分项保存。

### P1：条件、例外与继承

- 所有加重档、刑事责任档必须继承基础违法事实，不得只保留“情节严重”“构成犯罪”或处罚结果。
- `a78-p0-root-202` 应直接继承200，禁止经201串联；`a88-p0-root-224` 应继承223的复议语境并补纳税担保人。
- 邮政法 `a3-p0-root-7` 与 `a3-p1-root-8` 的例外必须使用 exceptions，且不得把整句禁止规范写进例外文本。

## 五、需仲裁清单

| # | 争点 | 本轮暂定处理 | 备选 | 涉及实例 |
|---:|---|---|---|---|
| 1 | 行政处罚实例的 actor_role 取处置机关还是受处罚人 | 取税务机关等处置机关，动作与主体一致；受处罚人进入条件 | 取受处罚人，将处罚写入 consequence | 第60—76条多数 corrected 行 |
| 2 | 法律责任章节的 stage | 一般责任用 general；实际强制执行、上缴国库用 execution | 全部责任档统一 execution | 第60—87条 |
| 3 | 第60条枚举项是否保留独立实例 | 拒绝5条，合并为择一条件 | 保留为 chapeau 下的 sub-items，不单独生成规范 | 160—164 |
| 4 | 第57条后段是否必须新增实例 | 必须新增有关单位和个人如实提供资料义务 | 暂以复合规范保存，但会混合 right 与 duty | 154 |
| 5 | 第73、76、84条复合后果粒度 | 本轮保留复合 consequence，另列拆分建议 | 立即拆为多条规范 | 194、197、217 |
| 6 | 条文省略主体时是否补推定角色 | 第66、78、84、90条等暂用未标明 | 按体系推定骗税人、未经授权征税人、作出决定的机关、海关 | 183、200—202、217—218、230 |
| 7 | 目的、定义、法律效果是否保留为规范 | 保留 purpose/definition/effect | 仅作元数据，不生成规范 | 邮政法1；税收法63、92、94 |

以上均为建模口径或工程粒度争点，条文本身无导致无法裁决的法律不确定性，故本轮 `needs_legal_review=0`。

## 六、与历史缺陷报告的交叉核对

- major-defects 指出“对象/法源作主体、动作残片、条件丢失、需要误作义务”等系统性问题。本片第54—59条的对象作主体、第84条行政法规作主体、第88条尾部连接词残片、第60条“下列”空条件均属同型，已逐条修复。
- skipped-fragments 强调规范优先、表格先重建行、附件清单不得整体丢弃。本片两部法律均无 skipped_fragments，100条全部为正文，故不触发恢复分支；但所有 table={} 已核对无误。

## 七、逐条覆盖索引

| # | norm_id | 裁决 | 纠正后模态/主体/阶段 | 置信度 | 核心依据 |
|---:|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf78cff0785-a54-p1-一-143` | corrected | right / 税务机关 / investigation | high | 第54条引领句明确权力主体为税务机关；纳税人、扣缴义务人是检查对象。原other、主体错绑、序号残留及整句重复入条件均须修正。 |
| 2 | `external-audit-2c909fdd678bf17901678bf78cff0785-a54-p2-二-144` | corrected | right / 税务机关 / investigation | high | 第54条第二项仍是税务机关的检查权；经营场所、货物存放地和扣缴义务人经营情况均为行为对象或地点，不是主体。 |
| 3 | `external-audit-2c909fdd678bf17901678bf78cff0785-a54-p3-三-145` | corrected | right / 税务机关 / investigation | high | 第54条第三项由税务机关责成提供资料，权力主体不是纳税人；动作应保留完整对象并去除项号。 |
| 4 | `external-audit-2c909fdd678bf17901678bf78cff0785-a54-p4-四-146` | corrected | right / 税务机关 / investigation | high | 第54条第四项为税务机关的询问权；纳税人、扣缴义务人被询问，不是询问主体。 |
| 5 | `external-audit-2c909fdd678bf17901678bf78cff0785-a54-p5-五-147` | corrected | right / 税务机关 / investigation | high | 第54条第五项中车站、码头、机场、邮政企业等是检查地点或协助单位，权力主体仍为税务机关。 |
| 6 | `external-audit-2c909fdd678bf17901678bf78cff0785-a54-p6-六-148` | corrected | right / 税务机关 / investigation | high | 第54条第六项前段为税务机关查询存款帐户的权力；批准主体和许可证明是两项并列程序条件，不应混入动作或设为整句条件。 |
| 7 | `external-audit-2c909fdd678bf17901678bf78cff0785-a54-p6-六-149` | corrected | permission / 税务机关 / investigation | high | 第54条第六项后段明确可以查询案件涉嫌人员储蓄存款；权限主体是税务机关，不是纳税人，且须同时满足调查案件和较高级别局长批准。 |
| 8 | `external-audit-2c909fdd678bf17901678bf78cff0785-a54-p6-六-150` | corrected | prohibition / 税务机关 / investigation | high | 第54条第六项末段禁止税务机关将查询资料用于税收以外用途；原主体纳税人错误，查询所得资料是行为对象而非适用条件。 |
| 9 | `external-audit-2c909fdd678bf17901678bf78cff0785-a55-p0-root-151` | corrected | permission / 税务机关 / investigation | high | 第55条权限主体为税务机关；以前纳税期检查、逃避纳税义务和明显转移隐匿迹象须分别保留，纳税人不是措施实施主体。 |
| 10 | `external-audit-2c909fdd678bf17901678bf78cff0785-a56-p0-root-152` | confirmed_correct | 维持原实例 | high | 第56条前段义务主体纳税人、扣缴义务人正确，接受检查、如实反映情况、提供资料三项动作完整，investigation阶段及空条件、空例外、空继承均与原文一致。 |
| 11 | `external-audit-2c909fdd678bf17901678bf78cff0785-a56-p0-root-153` | corrected | prohibition / 纳税人、扣缴义务人 / investigation | high | 第56条后段禁止主体正确，但action_key仅写拒绝、隐瞒，缺少税务检查对象；应补足为拒绝或者隐瞒税务机关依法进行的税务检查。 |
| 12 | `external-audit-2c909fdd678bf17901678bf78cff0785-a57-p0-root-154` | corrected | right / 税务机关 / investigation | medium | 第57条前段是税务机关的调查权，后段是有关单位和个人如实提供资料的另一义务。本实例暂修正为前段；工程侧应另建duty实例承载后段，避免继续合并两种模态。 |
| 13 | `external-audit-2c909fdd678bf17901678bf78cff0785-a58-p0-root-155` | corrected | permission / 税务机关 / investigation | high | 第58条权限主体是税务机关；记录、录音、录像、照相和复制的对象是与案件有关的情况和资料，原动作缺对象且主体未标明。 |
| 14 | `external-audit-2c909fdd678bf17901678bf78cff0785-a59-p0-root-156` | corrected | duty / 税务机关派出的人员 / investigation | high | 第59条前段义务主体为税务机关派出的人员；保守秘密与出示证件通知书同属检查人员的紧密复合义务，原泛称人员须补全。 |
| 15 | `external-audit-2c909fdd678bf17901678bf78cff0785-a59-p0-root-157` | corrected | right / 被检查人 / investigation | high | 第59条后段权利主体是被检查人，不是人员；未出示证件和通知书是行使拒绝权的条件，条件中的主体尾巴应删除。 |
| 16 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p0-root-158` | corrected | permission / 税务机关 / general | high | 第60条引领句主体为税务机关；下列五项是择一的违法情形，应并入本实例条件，不能仅留下列。责令改正与可处罚款属同一处罚权限，阶段为法律责任一般阶段。 |
| 17 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p0-root-159` | corrected | penalty / 税务机关 / general | high | 第60条情节严重加重档须继承引领句及五项择一情形；处罚主体为税务机关，原整句条件、主体和阶段均错误。 |
| 18 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p1-一-160` | rejected | 拒绝独立实例 | high | 第60条第（一）项只是引领句下列行为之一的择一条件，没有独立处罚或完整规范谓语；应并入a60-p0-root-158/159的条件，不独立成规范。 |
| 19 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p2-二-161` | rejected | 拒绝独立实例 | high | 第60条第（二）项是账簿、凭证保管违法情形，属于引领句的择一条件；应并入a60-p0-root-158/159，不能作为独立procedure规范。 |
| 20 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p3-三-162` | rejected | 拒绝独立实例 | high | 第60条第（三）项是财务、会计制度等报送备查的违法情形，属于引领句的择一条件；应并入a60-p0-root-158/159。 |
| 21 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p4-四-163` | rejected | 拒绝独立实例 | high | 第60条第（四）项是未报告全部银行帐号的违法情形；银行是帐号持有人语境而非义务主体，且该项只是处罚条件，应并入a60-p0-root-158/159。 |
| 22 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p5-五-164` | rejected | 拒绝独立实例 | high | 第60条第（五）项是税控装置违法情形，属于引领句的择一条件；原主体银行错误，应并入a60-p0-root-158/159而不独立成规范。 |
| 23 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p6-root-165` | corrected | duty / 税务机关 / general | high | 第60条第二款前段是税务机关责令改正的法定处置，主体不是纳税人；条件仅保留纳税人不办理税务登记，动作去掉条号式拼接。 |
| 24 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p6-root-166` | corrected | penalty / 工商行政管理机关 / general | high | 第60条第二款后段吊销执照的主体是工商行政管理机关；须承接不办理登记、逾期不改正和税务机关提请三项条件，原other及纳税人主体错误。 |
| 25 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p7-root-167` | corrected | penalty / 税务机关 / general | high | 第60条第三款前段为处罚规范；动作应从条号、主体和整句条件中分离，条件保留税务登记证件的违法使用或伪造等情形。 |
| 26 | `external-audit-2c909fdd678bf17901678bf78cff0785-a60-p7-root-168` | corrected | penalty / 税务机关 / general | high | 第60条第三款后段情节严重加重档须继承前段违法行为；处罚主体为税务机关，stage应为法律责任一般阶段。 |
| 27 | `external-audit-2c909fdd678bf17901678bf78cff0785-a61-p0-root-169` | corrected | permission / 税务机关 / general | high | 第61条前段处置主体为税务机关；扣缴义务人的账簿凭证违法是适用条件，不应把受处罚人写成权限主体。 |
| 28 | `external-audit-2c909fdd678bf17901678bf78cff0785-a61-p0-root-170` | corrected | penalty / 税务机关 / general | high | 第61条后段情节严重加重档须继承扣缴义务人的基础违法情形；原条件只剩处罚结果，主体与阶段亦须修正。 |
| 29 | `external-audit-2c909fdd678bf17901678bf78cff0785-a62-p0-root-171` | corrected | permission / 税务机关 / general | high | 第62条前段包含纳税人和扣缴义务人两类择一违法情形；处置权限主体为税务机关，原仅标纳税人且条件混入责令改正结果。 |
| 30 | `external-audit-2c909fdd678bf17901678bf78cff0785-a62-p0-root-172` | corrected | permission / 税务机关 / general | high | 第62条后段可以处加重罚款，仍属税务机关的裁量权限；须继承两类基础违法情形并另加情节严重条件。 |
| 31 | `external-audit-2c909fdd678bf17901678bf78cff0785-a63-p0-root-173` | corrected | definition / 未标明 / general | high | 第63条第一款前段以是偷税界定法定违法类型，应为definition；定义全文不是适用条件，条号不应进入动作，stage不是service。 |
| 32 | `external-audit-2c909fdd678bf17901678bf78cff0785-a63-p0-root-174` | corrected | penalty / 税务机关 / general | high | 第63条第一款后段处罚主体为税务机关；动作应分离追缴、滞纳金和罚款，条件仅保留纳税人偷税，而非重复整句处罚结果。 |
| 33 | `external-audit-2c909fdd678bf17901678bf78cff0785-a63-p0-root-175` | corrected | liability / 纳税人 / general | high | 第63条第一款末段刑事责任以偷税且构成犯罪为前提；应继承偷税规则，不能把构成犯罪和追究结果同时堆入条件。 |
| 34 | `external-audit-2c909fdd678bf17901678bf78cff0785-a63-p1-root-176` | corrected | penalty / 税务机关 / general | high | 第63条第二款前段主体为税务机关；前款所列手段须通过继承第63条第一款定义补足，条件保留不缴或少缴已扣已收税款。 |
| 35 | `external-audit-2c909fdd678bf17901678bf78cff0785-a63-p1-root-177` | corrected | liability / 扣缴义务人 / general | high | 第63条第二款末段刑事责任须承接扣缴义务人的违法事实；原缺少继承且把追究结果写入条件，阶段不应为execution。 |
| 36 | `external-audit-2c909fdd678bf17901678bf78cff0785-a64-p0-root-178` | corrected | penalty / 税务机关 / general | high | 第64条第一款处罚主体为税务机关；纳税人、扣缴义务人是共同违法主体，不应遗漏扣缴义务人，动作和条件须去条号及整句重复。 |
| 37 | `external-audit-2c909fdd678bf17901678bf78cff0785-a64-p1-root-179` | corrected | penalty / 税务机关 / general | high | 第64条第二款为追缴和罚款规范；条件应保留不申报与不缴少缴税款两项要件，动作去除条号并分离法律后果。 |
| 38 | `external-audit-2c909fdd678bf17901678bf78cff0785-a65-p0-root-180` | corrected | penalty / 税务机关 / general | high | 第65条前段处罚主体为税务机关；欠缴税款、转移隐匿手段和妨碍追缴须分别保留，原动作整句且阶段误标。 |
| 39 | `external-audit-2c909fdd678bf17901678bf78cff0785-a65-p0-root-181` | corrected | liability / 纳税人 / general | high | 第65条后段刑事责任须继承前段妨碍追缴欠税行为；原无继承，条件重复处罚结果，阶段应为一般法律责任。 |
| 40 | `external-audit-2c909fdd678bf17901678bf78cff0785-a66-p0-root-182` | corrected | penalty / 税务机关 / general | high | 第66条前段处罚主体为税务机关，国家是退税款归属对象而非主体；动作应去条号并保留骗税手段和结果条件。 |
| 41 | `external-audit-2c909fdd678bf17901678bf78cff0785-a66-p0-root-183` | corrected | liability / 未标明 / general | medium | 第66条中段刑事责任承接骗税行为；条文未明示行为主体，暂保留未标明而非错误标国家，并补继承基础骗税规则。 |
| 42 | `external-audit-2c909fdd678bf17901678bf78cff0785-a66-p1-root-184` | corrected | permission / 税务机关 / general | high | 第66条第二款权限主体为税务机关；国家不是行为主体，规定期间内应进入time_scope，条件删除主体尾巴。 |
| 43 | `external-audit-2c909fdd678bf17901678bf78cff0785-a67-p0-root-185` | corrected | liability / 未标明 / general | medium | 第67条前段界定抗税并配置刑责；条文省略行为主体，暂保留未标明。动作应去掉条号和结果拼接，阶段为法律责任一般阶段。 |
| 44 | `external-audit-2c909fdd678bf17901678bf78cff0785-a67-p0-root-186` | corrected | penalty / 税务机关 / general | high | 第67条后段是情节轻微且未构成犯罪时的处罚；须继承抗税基础行为，原继承方向虽对但条件整句重复、主体和动作不完整。 |
| 45 | `external-audit-2c909fdd678bf17901678bf78cff0785-a68-p0-root-187` | corrected | permission / 税务机关 / execution | high | 第68条权限主体为税务机关；本条规定实际强制执行和罚款，stage=execution可保留，但动作须包含第40条强制执行并拆分三项触发条件。 |
| 46 | `external-audit-2c909fdd678bf17901678bf78cff0785-a69-p0-root-188` | corrected | penalty / 税务机关 / general | high | 第69条处置主体为税务机关；向纳税人追缴与对扣缴义务人罚款是两个法律效果，原动作整句且把扣缴义务人当作处罚主体。 |
| 47 | `external-audit-2c909fdd678bf17901678bf78cff0785-a70-p0-root-189` | corrected | permission / 税务机关 / general | high | 第70条前段处置主体为税务机关；阻挠检查是适用条件，原纳税人、扣缴义务人主体错绑且条件混入责令改正。 |
| 48 | `external-audit-2c909fdd678bf17901678bf78cff0785-a70-p0-root-190` | corrected | penalty / 税务机关 / general | high | 第70条后段情节严重加重档须继承阻挠检查行为；原条件仅余处罚结果，主体应为税务机关。 |
| 49 | `external-audit-2c909fdd678bf17901678bf78cff0785-a71-p0-root-191` | corrected | penalty / 税务机关 / general | high | 第71条前段处罚主体为税务机关；第22条违法与非法印制发票是条件，销毁、没收、罚款是复合后果，原动作整句。 |
| 50 | `external-audit-2c909fdd678bf17901678bf78cff0785-a71-p0-root-192` | corrected | liability / 未标明 / general | high | 第71条后段刑事责任以非法印制发票且构成犯罪为前提；原继承基础正确，但动作仅余追究结果且条件重复。 |
| 51 | `external-audit-2c909fdd678bf17901678bf78cff0785-a72-p0-root-193` | corrected | permission / 税务机关 / general | high | 第72条权限主体为税务机关；纳税人和扣缴义务人是适用对象，拒不接受处理是另一条件，原主体仅标扣缴义务人错误。 |
| 52 | `external-audit-2c909fdd678bf17901678bf78cff0785-a73-p0-root-194` | corrected | penalty / 税务机关 / general | high | 第73条处罚主体为税务机关；纳税人不是受罚主体。条件须保留三类择一违法行为及税款流失结果；机构与个人两档罚款建议工程侧拆分。 |
| 53 | `external-audit-2c909fdd678bf17901678bf78cff0785-a74-p0-root-195` | corrected | permission / 税务所 / general | high | 第74条决定主体是税务所；原未标明且动作仅写由税务所决定，缺少决定对象，阶段应为权限配置一般阶段。 |
| 54 | `external-audit-2c909fdd678bf17901678bf78cff0785-a75-p0-root-196` | corrected | duty / 税务机关和司法机关 / execution | high | 第75条义务主体为税务机关和司法机关，原遗漏税务机关；上缴国库属于财政执行，execution阶段可保留。 |
| 55 | `external-audit-2c909fdd678bf17901678bf78cff0785-a76-p0-root-197` | corrected | penalty / 税务机关 / general | high | 第76条是税务机关违法责任规范，不是普通程序；人员是责任人员而非违法主体。责令改正与人员处分建议工程侧拆分，阶段为一般法律责任。 |
| 56 | `external-audit-2c909fdd678bf17901678bf78cff0785-a77-p0-root-198` | corrected | duty / 税务机关 / investigation | high | 第77条第一款义务主体为税务机关；纳税人、扣缴义务人的涉罪行为是条件，原主体错绑且条件截断。 |
| 57 | `external-audit-2c909fdd678bf17901678bf78cff0785-a77-p1-root-199` | corrected | liability / 税务人员 / general | high | 第77条第二款规定税务人员徇私舞弊且情节严重时的刑事责任，不是duty；原动作残片、条件截断，须补全主体和三项要件。 |
| 58 | `external-audit-2c909fdd678bf17901678bf78cff0785-a78-p0-root-200` | corrected | penalty / 未标明 / general | medium | 第78条前段为未经授权征税的法律责任，非普通程序；条文省略行为主体，暂保留未标明，动作与后果应分离。 |
| 59 | `external-audit-2c909fdd678bf17901678bf78cff0785-a78-p0-root-201` | corrected | liability / 未标明 / general | medium | 第78条中段赔偿责任须继承未经授权征税事实并增加他人合法权益受损条件；原action_key为拼接残片，主体暂保留未标明。 |
| 60 | `external-audit-2c909fdd678bf17901678bf78cff0785-a78-p0-root-202` | corrected | liability / 未标明 / general | medium | 第78条后段刑事责任直接承接未经授权征税，不应经过赔偿责任实例串联；原继承指向201错误，条件亦混入其他后果。 |
| 61 | `external-audit-2c909fdd678bf17901678bf78cff0785-a79-p0-root-203` | corrected | penalty / 税务机关、税务人员 / general | high | 第79条前段责任主体为税务机关、税务人员，原仅标人员；动作应保留违法查封扣押行为，退还和行政处分进入后果。 |
| 62 | `external-audit-2c909fdd678bf17901678bf78cff0785-a79-p0-root-204` | corrected | liability / 税务机关、税务人员 / general | high | 第79条后段刑事责任须继承违法查封扣押行为；原遗漏继承，主体仅标人员不完整。 |
| 63 | `external-audit-2c909fdd678bf17901678bf78cff0785-a80-p0-root-205` | corrected | liability / 税务人员 / general | high | 第80条前段刑事责任主体为税务人员；动作应去条号并保留勾结、唆使或协助行为，构成犯罪是独立条件。 |
| 64 | `external-audit-2c909fdd678bf17901678bf78cff0785-a80-p0-root-206` | corrected | penalty / 税务人员 / general | high | 第80条后段是尚不构成犯罪时的行政处分，不是liability；须继承同一违法行为，原条件错误包含构成犯罪的结果。 |
| 65 | `external-audit-2c909fdd678bf17901678bf78cff0785-a81-p0-root-207` | corrected | liability / 税务人员 / general | high | 第81条前段刑事责任主体为税务人员；动作去条号，利用职务便利、收受索取或谋取利益、构成犯罪应分列。 |
| 66 | `external-audit-2c909fdd678bf17901678bf78cff0785-a81-p0-root-208` | corrected | penalty / 税务人员 / general | high | 第81条后段为尚不构成犯罪时的行政处分；原模态、动作和条件均需修正，并应继承207的违法事实。 |
| 67 | `external-audit-2c909fdd678bf17901678bf78cff0785-a82-p0-root-209` | corrected | liability / 税务人员 / general | high | 第82条第一款前段刑事责任应保留徇私舞弊或玩忽职守、不征少征、重大损失和构成犯罪四项要件；原动作整句。 |
| 68 | `external-audit-2c909fdd678bf17901678bf78cff0785-a82-p0-root-210` | corrected | penalty / 税务人员 / general | high | 第82条第一款后段为尚不构成犯罪时的行政处分；应继承209的违法事实，原liability模态和条件错误。 |
| 69 | `external-audit-2c909fdd678bf17901678bf78cff0785-a82-p1-root-211` | corrected | penalty / 税务人员 / general | high | 第82条第二款是行政处分责任规范；动作应保留滥用职权和故意刁难，调离岗位与行政处分进入后果。 |
| 70 | `external-audit-2c909fdd678bf17901678bf78cff0785-a82-p2-root-212` | corrected | penalty / 税务人员 / general | high | 第82条第三款前段为打击报复的行政处分规范；原动作整句，且未区分本段与下一段刑事责任。 |
| 71 | `external-audit-2c909fdd678bf17901678bf78cff0785-a82-p2-root-213` | corrected | liability / 税务人员 / general | high | 第82条第三款后段刑事责任须继承打击报复行为；原遗漏继承且动作仅余追究结果。 |
| 72 | `external-audit-2c909fdd678bf17901678bf78cff0785-a82-p3-root-214` | corrected | liability / 税务人员 / general | high | 第82条第四款前段刑事责任须完整保留违法前提、故意高估低估、多征少征、权益损害和构成犯罪；原动作整句。 |
| 73 | `external-audit-2c909fdd678bf17901678bf78cff0785-a82-p3-root-215` | corrected | penalty / 税务人员 / general | high | 第82条第四款后段为尚不构成犯罪时的行政处分；应继承214的违法事实，原模态、动作和条件错误。 |
| 74 | `external-audit-2c909fdd678bf17901678bf78cff0785-a83-p0-root-216` | corrected | penalty / 税务机关 / general | high | 第83条是违法征收的行政责任，不是procedure；法律、行政法规是行为依据而非主体，主体应为税务机关，后果另行分离。 |
| 75 | `external-audit-2c909fdd678bf17901678bf78cff0785-a84-p0-root-217` | corrected | prohibition / 未标明 / general | medium | 第84条前段禁止擅自作出抵触税收法规范的决定；行政法规不是主体，条文省略具体机关，暂保留未标明。原动作在退还处截断，阶段decision改为一般法律责任。 |
| 76 | `external-audit-2c909fdd678bf17901678bf78cff0785-a84-p0-root-218` | corrected | liability / 未标明 / general | medium | 第84条后段刑事责任须继承擅自作出违法决定行为；原主体行政法规错误、无继承，并把撤销、补征、退还等前置后果堆入条件。 |
| 77 | `external-audit-2c909fdd678bf17901678bf78cff0785-a85-p0-root-219` | corrected | penalty / 税务人员 / general | high | 第85条是未回避的行政处分责任，不是procedure；主体为税务人员，动作去条号并保留业务阶段和未回避事实。 |
| 78 | `external-audit-2c909fdd678bf17901678bf78cff0785-a86-p0-root-220` | corrected | prohibition / 税务机关 / general | high | 第86条规定五年追责时效，不是duty；行政法规不是主体。禁止主体应为税务机关，动作和三项适用要件须完整，time_scope保留五年。 |
| 79 | `external-audit-2c909fdd678bf17901678bf78cff0785-a87-p0-root-221` | corrected | penalty / 税务机关工作人员 / general | high | 第87条是违反保密义务的行政处分规范；纳税人是受保护对象而非责任主体，主体应为税务机关工作人员，原procedure和整句动作错误。 |
| 80 | `external-audit-2c909fdd678bf17901678bf78cff0785-a88-p0-root-222` | corrected | duty / 纳税人、扣缴义务人、纳税担保人 / review | high | 第88条第一款前段是申请复议前的法定前置义务；主体遗漏纳税担保人，动作尾部然后是残片，阶段应为review而非execution。 |
| 81 | `external-audit-2c909fdd678bf17901678bf78cff0785-a88-p0-root-223` | corrected | permission / 纳税人、扣缴义务人、纳税担保人 / review | high | 第88条第一款中段复议权限主体应含纳税担保人；其以完成前置缴纳或担保为条件，stage=review，原主体和阶段错误。 |
| 82 | `external-audit-2c909fdd678bf17901678bf78cff0785-a88-p0-root-224` | corrected | permission / 纳税人、扣缴义务人、纳税担保人 / review | high | 第88条第一款后段起诉权限承接前款复议主体，故应含纳税担保人并继承复议语境；原主体遗漏且无继承。 |
| 83 | `external-audit-2c909fdd678bf17901678bf78cff0785-a88-p1-root-225` | corrected | permission / 当事人 / review | high | 第88条第二款包含复议与起诉两个并列权限；本实例承载复议，原action_key尾部也是连接词残片，阶段应为review。 |
| 84 | `external-audit-2c909fdd678bf17901678bf78cff0785-a88-p1-root-226` | corrected | permission / 当事人 / review | high | 第88条第二款起诉权限独立于复议权限；动作正确，但stage应由execution改为review，条件保持不变。 |
| 85 | `external-audit-2c909fdd678bf17901678bf78cff0785-a88-p2-root-227` | corrected | permission / 作出处罚决定的税务机关 / execution | high | 第88条第三款权限主体是作出处罚决定的税务机关，不是当事人；stage为强制执行execution，条件应去掉主体尾巴并保留逾期不救济和不履行两项要件。 |
| 86 | `external-audit-2c909fdd678bf17901678bf78cff0785-a89-p0-root-228` | confirmed_correct | 维持原实例 | high | 第89条委托税务代理人办理税务事宜的权限主体、动作、general阶段、空条件/例外/时间/继承及准确引文均正确。 |
| 87 | `external-audit-2c909fdd678bf17901678bf78cff0785-a90-p0-root-229` | corrected | power / 国务院 / general | high | 第90条第一款是国务院制定配套办法的立法权限，不是other；动作应去条号并保留四类税种对象，条件不应重复整句。 |
| 88 | `external-audit-2c909fdd678bf17901678bf78cff0785-a90-p1-root-230` | corrected | procedure / 未标明 / general | medium | 第90条第二款是征收管理的法律适用指引；法律、行政法规是依据而非主体，条文未明示执行主体，暂保留未标明，stage改为一般适用规则。 |
| 89 | `external-audit-2c909fdd678bf17901678bf78cff0785-a91-p0-root-231` | corrected | procedure / 未标明 / general | high | 第91条是条约协定与本法冲突时的适用规则；动作应去条号，条件仅保留条约协定与本法不同规定，主体未标明可接受。 |
| 90 | `external-audit-2c909fdd678bf17901678bf78cff0785-a92-p0-root-232` | corrected | effect / 未标明 / general | high | 第92条是施行衔接的法律效果，不是procedure；法律不是主体，动作去条号并补充施行前颁布的时间范围。 |
| 91 | `external-audit-2c909fdd678bf17901678bf78cff0785-a93-p0-root-233` | corrected | power / 国务院 / general | medium | 第93条配置国务院制定实施细则的立法权限，宜power而非other；动作去除条号，空条件和一般阶段正确。 |
| 92 | `external-audit-2c909fdd678bf17901678bf78cff0785-a94-p0-root-234` | corrected | effect / 未标明 / general | high | 第94条是施行日期法律效果，不是other；action_key去条号，time_scope应由拆分日期改为完整起算时间2001年5月1日起。 |
| 93 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a1-p0-root-1` | corrected | purpose / 全国人民代表大会常务委员会 / general | medium | 第1条立法目的条款的立法主体为全国人大常委会；目的全文不是适用条件，action_key不应含条号或整段目的。 |
| 94 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a2-p0-root-2` | corrected | duty / 国家 / general | medium | 第2条第一款国家保障义务宜标duty而非other；动作去条号，地域范围已包含在动作中，不再重复为条件。 |
| 95 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a2-p1-root-3` | corrected | duty / 邮政企业 / general | high | 第2条第二款是邮政企业承担提供普遍服务义务，应为duty而非procedure；主体补全为邮政企业，条件仅保留按照国家规定。 |
| 96 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a2-p2-root-4` | corrected | duty / 国务院和地方各级人民政府及其有关部门 / general | high | 第2条第三款主体应完整包含国务院、地方各级人民政府及其有关部门；原条件错误继承上一款邮政企业义务，本款无另设适用条件。 |
| 97 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a2-p3-root-5` | corrected | definition / 未标明 / general | high | 第2条第四款是邮政普遍服务的定义；国家不是定义主体，定义全文不是适用条件，动作应补全所称并去主体误标。 |
| 98 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a3-p0-root-6` | corrected | right / 公民 / general | medium | 第3条首句确认公民通信自由和通信秘密受法律保护，宜标right而非other；动作去条号，整句权利内容不再重复为条件。 |
| 99 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a3-p0-root-7` | corrected | prohibition / 任何组织或者个人 / general | high | 第3条中段禁止主体应为任何组织或者个人，不是个人；国家安全或追查刑事犯罪的法定检查是例外，应从conditions移入exceptions，禁止规范阶段为general。 |
| 100 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a3-p1-root-8` | corrected | prohibition / 任何组织或者个人 / general | high | 第3条后段主体应为任何组织或者个人；原条件错误继承通信检查例外，exceptions误含整句规则。应仅保留法律另有规定为例外，阶段为general。 |

## 八、限制

- 本报告仅复核分配的100条，不推断两部法律其他条文或全库缺陷率。
- 所有修正以同目录 `norm-c166.jsonl` 的完整 corrected_template、corrected_applicability、corrected_inherited_from 为准；本轮未修改 inventory、黄金集、源码或 normalized 原文。
