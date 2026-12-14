# norm-c221 规范复核

## 一、范围、依据与方法

- 复核对象：[norm-c221.jsonl](<reviews/round2/norm-review/slices-compact/norm-c221.jsonl>) 的 **100/100** 个规范实例，顺序与 `norm_id` 均保持不变。
- 对照条文：[《防止拆船污染环境管理条例》normalized 文本](<data/normalized/external-audit-ff8080816f3cbb3c016f4159694422d7.json>)（第3—28条，75条）与[《高等教育自学考试暂行条例》normalized 文本](<data/normalized/external-audit-ff8080816f3cbb3c016f415d64e5236d.json>)（第1—8条，25条）。
- 对照语义记录：[inventory_v2.json](<data/semantic/inventory_v2.json>) 中对应模板、applicability、span、继承与 table 元数据。
- 已读取并采用[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接列出本片两份文档；本片适用其中关于动作残片、主体错认、条件污染、继承错误、阶段遗漏及规范优先于结构噪声的复核口径。
- 所有原引文均与 normalized 条文逐字核对；本片无表数据，100个原实例的 `table={}` 均正确。官方链接取自 normalized 的 `source.detail_url`，未猜造URL。

## 二、统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 97 | 97% |
| rejected | 2 | 2% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review | 合计 |
|---|---:|---:|---:|---:|---:|
| 防止拆船污染环境管理条例 | 1 | 74 | 0 | 0 | 75 |
| 高等教育自学考试暂行条例 | 0 | 23 | 2 | 0 | 25 |

- 置信度：high **85**，medium **15**，low **0**。
- `corrected_quote` 非空：**0**。100条原引文均准确，无需改引文。
- 提供非空 `corrected_inherited_from` 的 corrected 行：**34**；其余 corrected 行显式给 `[]`，confirmed_correct/rejected 行为 `null`。

## 三、确认正确与拒绝项

### 3.1 confirmed_correct（1）

- [a14-p0-root-36](<reviews/round2/norm-review/results/norm-c221.jsonl#L33>)：第14条首句禁止投弃或者存放拆下的船舶部件、废弃物于水中；prohibition、未标明主体、动作、对象条件、general阶段、空例外/期间/继承及quote均成立。

### 3.2 rejected（2）

- [a6-p2-root-10](<reviews/round2/norm-review/results/norm-c221.jsonl#L85>)：“全国考委的职责是：”仅是列举标题，无独立规范内容。
- [a8-p1-root-21](<reviews/round2/norm-review/results/norm-c221.jsonl#L96>)：“省考委的职责是：”仅是列举标题，无独立规范内容。

## 四、需工程修复清单

1. **定义与目的条款去残片、去条件重复**：第3条 `root-4/5/6`、第4条 `root-12`、第6条 `root-16`、第23—28条及自学考试条例第1—2条等，应将定义/目的/施行/免责/奖励效果与适用条件分开；定义全文不得机械复制为conditions。
2. **主体从泛称改为法定主体**：第4条各款应分别使用县级以上环保部门、港务监督、国家渔政渔港监督管理部门、军队环保部门等；第7条被检查单位、第9—16条拆船单位/单位和个人、第23条造成污染损害方、第27条工作人员均应纠正。自学考试条例第6、8条应分别使用全国考委、省考委，不能使用“国家”“国务院”“组织”或动词“组织”。
3. **动作去条号、序号和混入主体**：本片大量 `action_key` 含“第X条”“（一）”等残片，或把整句复制为动作； corrected 行已给出可使用的完整动作。第7条 `root-19` 的“被检查单位”尾部、第11条 `root-28/29` 的无关条件、第14条 `root-41` 的错抄条件尤其应优先修复。
4. **清除自引用与无关串联继承**：第11条 `root-28/29`、第14条 `root-39/40` 原继承含自身；第6条 `root-17` 错承报告内容定义；第11条 `root-30` 跨款误承；第14条 `root-37/38` 无关继承。 corrected 行已给出无自引用且目标存在的继承列表。
5. **处罚列举补齐择一条件**：第17条 `root-45` 应展开（一）至（三）项，第18条 `root-51` 应展开（一）至（四）项；列举项 `root-46—48`、`root-52—55` 应作为触发违法/禁止规范并继承处罚主干，不得标为“部门/other”。
6. **责任与制裁后果分离**：第17条转引环保法处罚 `root-50`、第19条罚款上缴 `root-56`、第21条行政处分 `root-61`、第23条赔偿 `root-65`、第27条处分与刑责 `root-76/77` 应分别使用 penalty/duty/liability，不能把后果全文重复为条件。
7. **免责与奖励改为法律效果**：第25条 `root-74` 是赔偿免责例外，三个要件须同时保留并设 `priority=exception`；第26条 `root-75` 是表彰奖励效果，不是other。
8. **阶段纠正**：第6条批准前征求意见 `root-18`、第13条及时审批 `root-35` 宜为 `pre_decision`；第20条停业整顿/关闭 `root-58—60` 为 `decision`；第22条起诉与执行 `root-62/63` 分别为 `review/execution`；第23条赔偿处理与起诉 `root-66—68` 为 `review`；自学考试条例第6条审查 `root-15` 为 `review`。
9. **复合规范拆分**：第4条 `root-9`（主管/监督/事故调查）、第10条 `root-25`（配备设施/验收/进船拆解）、第15条 `root-43`（提交报告/报告内容/接受调查）、第16条 `root-44`（清理/检查验收）、第19条 `root-57`（义务不免除/排除危害）、自学考试条例第6条 `root-13`（规划/审批）、第6条 `root-17` 与第7条 `root-18`（设立机构/机构职责）均建议在工程层拆成多个实例；本结果行先给完整复合模板，避免丢失规范内容。
10. **拒绝标题规范**：删除自学考试条例第6条 `root-10`、第8条 `root-21` 两个纯列举标题；具体职责项直接使用全国考委/省考委主体，不依赖被拒绝标题。

## 五、需仲裁清单

- **无 `needs_legal_review`**：100条均可依仓库内现行条文确定法律含义。以下为表示口径建议，不构成实体法疑义。
- **复合规范的拆分粒度**：第10条 `root-25`、第15条 `root-43`、第16条 `root-44`、第19条 `root-57`、自学考试条例第6条 `root-13/17`、第7条 `root-18` 是保留复合模板还是拆成多个规范，需要首席复核确定schema粒度。
- **省略主体的推断**：第8条 `root-22` 的限期治理义务主体、第12—13条部分拆船主体、自学考试条例第4—5条考试工作机构主体，均依同条/同法上下文推定；建议统一“未标明”与“上下文可确定主体”的边界。
- **处罚列举项的模态**：本稿将第17、18条列举项表示为 prohibition 并继承 penalty 主干；若汇总层要求列举项直接使用 penalty，也应保留相同触发条件与主体，不能回到other。
- **奖励规范的主体表示**：第26条 `root-75` 原文未明示奖励机关，本稿以获奖“单位和个人”为actor、动作改为“获得表扬和奖励”；如schema要求actor必须是行为发出者，可改为“未标明/给予表扬和奖励”，但不得把获奖人误作奖励机关。

## 六、逐条裁决表

| # | norm_id | verdict | confidence | 关键证据 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a3-p0-root-4` | corrected | high | 第3条第一款将“废船在船坞拆解”列为岸边拆船的第三种形态；原other及把定义内容写成条件均不当，应继承本条岸边拆船定义主干root-3。 |
| 2 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a3-p0-root-5` | corrected | high | 第3条第一款末项仍是岸边拆船定义；“不包括海难事故中的船舶冲滩”是定义排除项，应进入exceptions，不应混入action_key或conditions。 |
| 3 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a3-p1-root-6` | corrected | high | 第3条第二款是独立定义，原action_key首字被截为“例所称”，定义全文不应重复写入conditions；本款不承接上一岸边拆船定义，继承应清空。 |
| 4 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a4-p0-root-7` | corrected | high | 第4条第一款配置县级以上环保部门职责；原actor=政府过宽，other未表达法定职责，action_key含条号且conditions重复整句。 |
| 5 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a4-p1-root-8` | corrected | high | 第4条第二款主体是中华人民共和国港务监督（含港航监督），不是泛称部门；主管与协助监督属于法定职责，条件应保留两类水域范围。 |
| 6 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a4-p2-root-9` | corrected | high | 第4条第三款主体明确；原actor=国家过宽，动作重复整句。主管、监督及事故调查可拆列，但本行先保留复合职责并保留事故触发条件。 |
| 7 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a4-p3-root-10` | corrected | high | 第4条第四款主体和动作均可确定；原actor=部门泛称，conditions重复整句，应只保留军港水域适用范围。 |
| 8 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a4-p4-root-11` | corrected | high | 第4条第五款是复合主体协助监督职责；原actor=国家错误，条件应保留职责依据和协助对象，不能重复整句。 |
| 9 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a4-p5-root-12` | corrected | high | 第4条第六款定义“监督拆船污染的主管部门”的简称及范围；原other、政府主体和investigation阶段不当，定义适用各阶段，应为general。 |
| 10 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a5-p0-root-13` | corrected | high | 第5条第一款义务主体是地方人民政府；原actor=政府不够精确，“根据需要和可能”及本地特点、环境状况、技术条件应进入conditions，动作只保留统筹规划、合理设置拆船厂。 |
| 11 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a5-p1-root-14` | corrected | high | 第5条第二款是区域禁设规范；原文未明示设置主体，actor=政府没有依据，应保留未标明。禁止动作、区域条件及general阶段原本正确。 |
| 12 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a6-p0-root-15` | corrected | high | 第6条首句要求设置拆船厂者编制环评报告；原文未明示具体主体，未标明可保留，但“设置拆船厂”是适用条件，原conditions为空遗漏了触发语境。 |
| 13 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a6-p0-root-16` | corrected | high | 第6条第二句定义环评报告内容；definition可保留，但定义全文不是condition，action_key应明确“环境影响报告书（表）的内容”，并继承报告书编制义务root-15。 |
| 14 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a6-p0-root-17` | corrected | high | 第6条第三句是未依法环评的拆船厂禁建规范；原继承到报告内容定义root-16错误，应回到环评编制义务root-15。主体未明示，未标明可接受。 |
| 15 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a6-p1-root-18` | corrected | high | 第6条第二款义务主体是环境保护部门；条件不应重复主体。“批准前”属于决定前程序，stage应为pre_decision而非general。 |
| 16 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a7-p0-root-19` | corrected | high | 第7条首句赋予主管部门检查权；原right正确，但action_key尾部混入“被检查单位”，conditions也不应重复主体，检查对象已进入动作。 |
| 17 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a7-p0-root-20` | corrected | high | 第7条首句后段义务主体是被检查单位，不是主管部门；应继承检查权root-19的语境，条件只保留被检查时。 |
| 18 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a7-p1-root-21` | corrected | high | 第7条第二款“有义务”表明duty而非other；动作不应重复主体，保密义务以检查语境为条件，并继承检查权root-19。 |
| 19 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a8-p0-root-22` | corrected | medium | 第8条首句对严重污染环境的拆船单位设定限期治理义务；原other、未标明及条号残片不当。主语虽省略，但义务对象明确为拆船单位。 |
| 20 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a8-p1-root-23` | corrected | high | 第8条第二款配置提出意见、报送和决定三个程序环节，主体是复合机关；原conditions重复整句，stage=general漏标决定阶段，并应继承root-22。 |
| 21 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a9-p0-root-24` | corrected | high | 第9条义务主体明确为拆船单位；原actor=未标明错误，duty、动作和general阶段可保留。 |
| 22 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a10-p0-root-25` | corrected | medium | 第10条义务主体是拆船单位。配备设施与验收合格是进船拆解的前提；原动作把前提并入超长动作串、条件为空。工程上宜拆为配备义务和进船拆解前提，本行先保留复合。 |
| 23 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a11-p0-root-26` | corrected | high | 第11条首句主体明确为拆船单位；原actor=未标明错误，条件不应重复主体，只保留拆解前时点。 |
| 24 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a11-p0-root-27` | corrected | high | 第11条首句分号后仍承接“拆船单位在废船拆解前”的义务语境；原other、未标明及把动作写成条件均错误，继承root-26正确。 |
| 25 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a11-p0-root-28` | corrected | high | 第11条第二句是废弃物岸上集中处理义务；原条件误抄上一句“关闭海底阀……”且inherited_from含自引用root-28，均应清除。主体由同条语境为拆船单位。 |
| 26 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a11-p0-root-29` | corrected | high | 第11条第二句后段是独立禁止规范；原conditions误承上一动作，inherited_from含自引用并串联无关root-27，应清空。禁止对象应写入动作。 |
| 27 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a11-p1-root-30` | corrected | high | 第11条第二款义务主体由同条为拆船单位；原actor=未标明错误，条件“废油船在拆解前”正确，但不应跨款继承root-29。 |
| 28 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a12-p0-root-31` | corrected | high | 第12条首款主体是拆船单位和个人，不是仅个人；条件不应重复主体，只保留水上作业语境。 |
| 29 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a12-p1-root-32` | corrected | medium | 第12条第二款未重述主体，依同条水上作业语境为拆船单位和个人；原actor=个人过窄，应保留两项触发条件并继承root-31。 |
| 30 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a13-p0-root-33` | corrected | medium | 第13条首句义务主体由本条例适用对象及拆船语境可确定为拆船单位或者个人；原条件为空，遗漏排放对象，动作只保留达标要求。 |
| 31 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a13-p0-root-34` | corrected | medium | 第13条首句后段是未经处理废水排放的批准义务；原条件尾部“还”为残片，应删除并承接root-33。主体同前句。 |
| 32 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a13-p1-root-35` | corrected | high | 第13条第二款主体明确；审批属于决定前程序，stage应为pre_decision。条件不应重复主体，并继承root-34的批准义务语境。 |
| 33 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a14-p0-root-36` | confirmed_correct | high | 确认正确：第14条首句禁止投弃或者存放拆下的船舶部件、废弃物于水中；prohibition、未标明主体、动作、对象条件、general阶段、空例外/期间/继承及quote均成立。 |
| 34 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a14-p0-root-37` | corrected | high | 第14条第二句是独立禁止规范；原继承root-36没有必要，易造成不同禁止对象串联，应清空。其余模态、未标明主体、动作和条件正确。 |
| 35 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a14-p0-root-38` | corrected | high | 第14条第三句要求未清洗干净的船底和油柜上岸拆解；原继承root-37与本体无关，应清空。主体未明示，未标明可保留。 |
| 36 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a14-p1-root-39` | corrected | high | 第14条第二款首句是收集处理义务；原inherited_from包含自引用root-39并错误串联root-38，应清空。动作、对象条件和未标明主体可保留。 |
| 37 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a14-p1-root-40` | corrected | high | 第14条第二款后段是独立禁止规范；原inherited_from含自引用root-40并串联无关root-38，应清空。其余字段正确。 |
| 38 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a14-p2-root-41` | corrected | high | 第14条第三款主体明确为拆船单位和个人；原actor=个人过窄，conditions误抄电石渣废水，应改为“船舶拆解完毕”。 |
| 39 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a15-p0-root-42` | corrected | high | 第15条首句主体是拆船单位或者个人，不是仅个人；条件不应重复主体，只保留事故发生触发条件。复合动作可保留。 |
| 40 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a15-p1-root-43` | corrected | medium | 第15条第二款义务主体明确为拆船单位；原actor=个人错误，条件不应重复主体。提交报告、报告内容和接受调查可拆分，本行保留复合义务。 |
| 41 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a16-p0-root-44` | corrected | high | 第16条义务主体是拆船单位；“由主管部门检查验收”是主管机关的后续程序，不应并入拆船单位的cleanup动作。应另拆主管部门检查验收规范，本行只保留清理义务。 |
| 42 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a17-p0-root-45` | corrected | high | 第17条主干是处罚规范而非一般permission；原conditions仅“有下列情形之一”未展开。三项列举为择一触发条件，应完整保留，actor应为监督拆船污染的主管部门。 |
| 43 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a17-p1-一-46` | corrected | high | 第17条第（一）项是处罚列举的违法触发行为，不是actor=部门的other；主体为拆船单位或者个人，应去除序号并继承处罚主干root-45。 |
| 44 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a17-p2-二-47` | corrected | high | 第17条第（二）项是废油船违法拆解行为；原other、部门主体及序号残片错误，应作为禁止规范并继承root-45。 |
| 45 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a17-p3-三-48` | corrected | high | 第17条第（三）项是任意排放或丢弃污染物的禁止规范，严重后果是触发条件；原other、部门主体及序号残片错误，应继承root-45。 |
| 46 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a17-p4-root-49` | corrected | high | 第17条后段是政府对违法设厂并拆船的法定处置，modality=duty而非空泛procedure；条件应展开第五条第二款区域，并继承root-14。 |
| 47 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a17-p5-root-50` | corrected | high | 第17条末句是转引环保法的处罚规则，不是procedure；原文未明示处罚机关，actor=政府无依据。条件只保留违法建设行为，并继承环评禁建root-17。 |
| 48 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a18-p0-root-51` | corrected | high | 第18条主干是处罚规范；原conditions仅“有下列情形之一”未展开，四项列举为择一触发条件，actor应为监督拆船污染的主管部门。 |
| 49 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a18-p1-一-52` | corrected | high | 第18条第（一）项是处罚列举的检查阻碍行为；原other、部门主体和序号残片错误。stage应随处罚主干为execution，并继承root-51。 |
| 50 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a18-p2-二-53` | corrected | high | 第18条第（二）项是防污设施配备使用违法规范；原other、部门主体及序号残片错误，污染结果为触发条件，应继承root-51。 |
| 51 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a18-p3-三-54` | corrected | high | 第18条第（三）项仍是不报告违法行为；原other、部门主体、序号残片及investigation阶段不当，应作为execution中的禁止规范并继承root-51。 |
| 52 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a18-p4-四-55` | corrected | high | 第18条第（四）项是现场清理不合格的违法情形；原other、部门主体及序号残片错误，应改为禁止规范并继承root-51。 |
| 53 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a19-p0-root-56` | corrected | high | 第19条首句是罚款上缴义务，不是施加罚款的penalty；原action_key含条号，consequence重复整句。原文未明示缴纳主体，未标明保留。 |
| 54 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a19-p1-root-57` | corrected | medium | 第19条第二款主体是拆船单位和个人；原actor=个人过窄，条件混入“并不免除履行义务”的法律效果。工程上宜拆为义务不免除效果与排除危害义务，本行保留复合。 |
| 55 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a20-p0-root-58` | corrected | medium | 第20条首句“可以”表示 discretionary permission；处罚/决定机关由同条第二款确定为作出限期治理决定的人民政府，stage应为decision而非general。 |
| 56 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a20-p1-root-59` | corrected | high | 第20条第二款首句配置停业整顿或关闭的决定权，modality=power比procedure更准确；条件不应重复全句，继承root-58正确。 |
| 57 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a20-p1-root-60` | corrected | high | 第20条第二款后句是国务院环境保护部门会同有关部门的特别批准权；原actor=国务院过宽，conditions重复整句，并应承接root-59。 |
| 58 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a21-p0-root-61` | corrected | high | 第21条是行政处分制裁而非一般permission；处分主体是所在单位或上级主管机关，条件应保留责任人员及两类触发行为，并继承第18条第（一）项root-52。 |
| 59 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a22-p0-root-62` | corrected | high | 第22条首句是当事人诉讼权，right比permission准确；stage应为review而非service，time_scope应保留完整起算点和期限。 |
| 60 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a22-p0-root-63` | corrected | high | 第22条后句是强制执行申请程序；原conditions重复整句、stage=decision不当。两个条件为累积关系，期限承接root-62。 |
| 61 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a23-p0-root-64` | corrected | high | 第23条首句权利主体是单位或者个人，不是仅个人；受害条件应单独保留，动作和general阶段正确。 |
| 62 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a23-p0-root-65` | corrected | high | 第23条第二句责任主体是造成污染损害方，不是个人；原conditions把权利句和责任句全文混入，action_key含触发条件前缀。应继承对应赔偿权root-64。 |
| 63 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a23-p1-root-66` | corrected | high | 第23条第三款首句是主管部门依请求处理赔偿纠纷的程序；原actor=个人错误，conditions遗漏“根据当事人的请求”，stage宜为review并继承root-65。 |
| 64 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a23-p1-root-67` | corrected | high | 第23条第三款后句是当事人对处理决定不服的起诉权；right可保留，但stage应由general改为review，并继承处理程序root-66。 |
| 65 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a23-p2-root-68` | corrected | high | 第23条第四款是直接起诉的替代路径，不以“对处理决定不服”为条件；原条件误抄上一句。应继承处理程序root-66作为替代语境，stage=review。 |
| 66 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a24-p0-root-69` | corrected | high | 第24条首句义务主体是要求赔偿的单位和个人；原actor=个人过窄，条件不应重复主体，应保留受害和索赔两项条件。 |
| 67 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a24-p0-root-70` | corrected | high | 第24条第二句是报告书内容义务的主干，不是纯标题；原actor=个人过窄、action_key空泛，应承接root-69的索赔条件。 |
| 68 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a24-p1-一-71` | corrected | high | 第24条第（一）项是报告书必备内容，模态应为duty而非other；主体是索赔单位和个人，不是内容本身，应去除序号并继承root-70。 |
| 69 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a24-p2-二-72` | corrected | high | 第24条第（二）项在“应当包括以下内容”语境下是必备报告内容，duty比definition准确；主体为索赔单位和个人，应去除序号并继承root-70。 |
| 70 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a24-p3-三-73` | corrected | high | 第24条第（三）项是索赔报告书必备证据内容，不是actor=部门的other；义务主体是索赔单位和个人，应去除序号并继承root-70。 |
| 71 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a25-p0-root-74` | corrected | high | 第25条是第23条赔偿责任的法定免责例外，modality=effect而非prohibition；三个要件须同时保留，priority=exception，并继承赔偿义务root-65。 |
| 72 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a26-p0-root-75` | corrected | medium | 第26条是表彰奖励法律效果，不是other；原文未明示奖励机关，本行以获奖主体“单位和个人”为actor、动作改为“获得表扬和奖励”。两类事由为并列获奖范围。 |
| 73 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a27-p0-root-76` | corrected | high | 第27条前句责任主体是主管部门工作人员，不是部门；原action_key含条号且conditions重复处分后果。行政处分阶段宜为execution。 |
| 74 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a27-p0-root-77` | corrected | high | 第27条后句主体仍是前述工作人员，不是国家；条件应承接违法行为并保留重大损失、犯罪两项增阶要件，不能把行政处分作为前提。 |
| 75 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a28-p0-root-78` | corrected | high | 第28条是施行日期法律效果，modality=effect而非other；action_key去条号，time_scope统一为完整生效起算表述。 |
| 76 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a1-p0-root-1` | corrected | high | 第1条是立法目的和根据，modality=purpose而非other；制定主体依normalized权威字段为国务院，目的全文不应写入conditions，action_key只保留“制定本条例”。 |
| 77 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a2-p0-root-2` | corrected | high | 第2条首款是定义；原actor=国家把“国家考试”误作主体，action_key含条号，定义全文不应重复写入conditions。 |
| 78 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a2-p1-root-3` | corrected | high | 第2条第二款规定自学考试任务，属于purpose而非other；原文未明示任务主体，actor=国家过窄，任务全文不应作为condition。 |
| 79 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a3-p0-root-4` | corrected | high | 第3条确认公民参加自学考试的资格权，right比procedure准确；原action_key重复全句并含条号，条件只保留不受限制的平等范围。 |
| 80 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a4-p0-root-5` | corrected | medium | 第4条首句“应”表达考试工作原则义务，duty比other准确；主体依考试制度语境为工作机构，action_key去条号。 |
| 81 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a4-p0-root-6` | corrected | medium | 第4条后句是设置考试专业的指令；原other、动作重复整句及错误继承root-5不当。主体由第6、8条职责可确定为全国考委或省考委，三个依据应进入conditions。 |
| 82 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a5-p0-root-7` | corrected | medium | 第5条“应相一致”是学历层次水平义务，duty比other准确；原action_key含条号、conditions重复全句，主体依制度语境为工作机构。 |
| 83 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a6-p0-root-8` | corrected | high | 第6条首款主体明确为全国考委；原actor=国家过宽，action_key含条号及简称说明残片，条件应只保留领导关系。 |
| 84 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a6-p1-root-9` | corrected | high | 第6条第二款定义全国考委组成，definition比other准确；原actor=国务院错误，组成内容不是condition。 |
| 85 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a6-p2-root-10` | rejected | high | 拒绝：“全国考委的职责是：”仅是列举标题，没有独立行为、义务或法律效果；后续六项已各自成例，不应把标题当作规范。 |
| 86 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a6-p3-一-11` | corrected | high | 第6条第（一）项是全国考委法定职责，duty比other准确；原actor=国家过宽、action_key含序号，制定依据应进入conditions。 |
| 87 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a6-p4-二-12` | corrected | high | 第6条第（二）项主体是全国考委；原actor=国家过宽、action_key含序号，职责内容不是condition。 |
| 88 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a6-p5-三-13` | corrected | medium | 第6条第（三）项主体是全国考委；原actor=国家过宽、action_key含序号，conditions不应重复整句。工程上宜把制定规划与审批拆为不同阶段，本行保留复合职责。 |
| 89 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a6-p6-四-14` | corrected | high | 第6条第（四）项主体是全国考委；原conditions误抄第（三）项，action_key含序号，actor=国家过宽，均应修正。 |
| 90 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a6-p7-五-15` | corrected | high | 第6条第（五）项是全国考委审查职责；原actor=国家、序号残片及general阶段不当，应改为duty/全国考委/review并保留条例依据。 |
| 91 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a6-p8-六-16` | corrected | high | 第6条第（六）项主体是全国考委；原actor=组织把动词“组织”误作主体，action_key含序号，职责内容不是condition。 |
| 92 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a6-p9-root-17` | corrected | medium | 第6条末款主体是国家教育委员会；原actor=国家过宽，other未表达设立义务，conditions重复整句。设立与机构地位可拆分，本行保留复合。 |
| 93 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a7-p0-root-18` | corrected | medium | 第7条主体是全国考委，不是组织；modality=duty比procedure准确。设立委员会与其职责可拆分，本行保留复合，action_key去条号并保留“根据需要”条件。 |
| 94 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a8-p0-root-19` | corrected | high | 第8条首款主体是省考委，不是省、自治区、直辖市人民政府；原actor错把领导机关当作行为主体，action_key含条号。 |
| 95 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a8-p0-root-20` | corrected | high | 第8条第二句是省考委组成确定程序；原actor=省、自治区、直辖市人民政府错误，conditions重复整句，procedure比other准确。 |
| 96 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a8-p1-root-21` | rejected | high | 拒绝：“省考委的职责是：”仅是列举标题，没有独立规范内容；后续各项已各自成例，不应生成独立规范。 |
| 97 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a8-p2-一-22` | corrected | high | 第8条第（一）项主体是省考委，不是省、自治区、直辖市人民政府；原action_key含序号，conditions重复整句。duty与execution阶段可保留。 |
| 98 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a8-p3-二-23` | corrected | high | 第8条第（二）项主体是省考委；原actor=省、自治区、直辖市人民政府错误，action_key含序号，指导关系和本地实际应进入conditions。 |
| 99 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a8-p4-三-24` | corrected | high | 第8条第（三）项主体是省考委；原actor=组织把动词误作主体，action_key含序号，conditions重复整句。duty与execution阶段正确。 |
| 100 | `external-audit-ff8080816f3cbb3c016f415d64e5236d-a8-p5-四-25` | corrected | high | 第8条第（四）项主体是省考委；原actor=组织错误，action_key含序号，conditions重复整句。duty与execution阶段正确。 |

## 七、校验与限制

- JSONL 共 **100行**，`norm_id` 100/100唯一且与输入顺序一致；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 97个 corrected 行的模板与 applicability 均完整，actor/stage一致；confirmed_correct 与 rejected 行的修正对象均为 null。
- 所有非空继承目标均存在于 inventory，且无自引用；引用第3条定义主干 `root-3` 虽不在本切片，但已核对 inventory 目标存在。
- 100/100原引文均为对应 normalized 条文的连续原文；无 table 元数据错误。
- 本轮只写 [norm-c221.jsonl](<reviews/round2/norm-review/results/norm-c221.jsonl>) 与本报告，未修改 inventory、黄金集、源码或 Lean 文件。
