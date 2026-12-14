# norm-c152 合并复核报告

- 总数：100

## norm-c152a
# norm-c152a 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c152a.jsonl](<../slices-compact/norm-c152a.jsonl>) 全部 **50** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第62条第（三）至（六）项及第63—79条（第79条仅第（一）项）。
- 原文依据：逐条读取 [external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>) 第62—79条。程序校验确认 **50/50** 原quote均为对应条文的连续原文，且与库存span及`quote_sha256`一致；本片无需改写引文，故`corrected_quote`均为`null`。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>) 当前`schema_version=3`。50/50实例唯一匹配；compact与inventory的模态、主体、动作、阶段、条件、例外、时间及继承字段一致，所有原继承目标均存在且无自引用。
- 专家材料：已读取 [major-defects.md](<../../../legal-experts/major-defects.md>)、[major-defects.json](<../../../legal-experts/major-defects.json>)、[skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../../legal-experts/skipped-fragments.json>)。两项major分别针对劳动合同法和立法法，不直接涉及本片；本报告沿用其“对象不得替代主体、连接词/依据不得成为动作残片、权限不得误作义务、触发条件不得丢失、条件中的情态词不得独立触发模态”的口径。
- skipped-fragments：当前inventory中该文档仅余 **13** 个skipped_fragments，均为第160条附件标记、附件标题或图案说明，均不在本片50条内。专家报告统计的173是历史库存口径，不能直接视为当前漏抽；本片无需恢复skipped片段。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL取自normalized元数据，未猜造；本轮以仓内2026-12-10 normalized版本为准，不导入外部后续修正。

## 二、判定口径

1. **模态**：机构职权配置用`power`，强制性职责用`duty`，“可以”的选择空间用`permission`，上限/不得用`prohibition`，产生及审议程序用`procedure`，机关性质、组成和资格界定用`definition`，任期及继续效力用`effect`，政策目标用`purpose`，权利保障用`right`。
2. **主体**：只把实际行为人写入`actor_role`。政府、立法会、立法会主席、律政司、调查委员会、立法会议员、行政长官分别归位；“法律”“立法机关”“公民”等泛称或规范对象不得替代具体主体。条文未明示行为人时保留“未标明”，不虚构主体。
3. **动作与后果**：`action_key`去除条号、项号、会议名称和整句自指，保留行为核心；独立性效果、批准后生效、报请中央决定、宣告资格丧失等放入`consequence`或在条件/继承中完整承载。
4. **条件与例外**：删除“下列”占位和整句自指条件；人数、比例、程序前提、授权范围、提案来源、解散、动议、证据门槛等逐项保留。“除……外”进入`exceptions`，不得与一般规则混成时间串。
5. **阶段**：职权行使和执行用`execution`，审批、任免、法案签署和资格宣告用`decision`，法案提出及书面同意用`pre_decision`，调查、传召和弹劾链用`investigation`，宪法性地位、组成、资格和任期用`general`。
6. **继承**：职权列举子项继承统领句；但书许可/比例禁止继承一般组成规则；主席资格继承主席产生程序；调查后续规则继承委托成立及调查职责；法案同意继承议员提案规则。错误跨句继承予以清除。
7. **table/quote**：50条原`table`均为`{}`且适当，均非表格行；50条原quote均准确，无需扩展或重建。

## 三、裁决与字段统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 50 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **50** |

置信度：high **40**、medium **10**、low **0**。50条均给出完整`corrected_template`与`corrected_applicability`，并显式给出`corrected_inherited_from`（无继承为`[]`）。

修正后模态分布：definition=4、duty=13、effect=3、permission=3、power=20、procedure=3、prohibition=1、purpose=1、right=2。

修正后阶段分布：decision=8、execution=7、general=29、investigation=4、pre_decision=2。

| 字段 | 主要问题 |
|---|---|
| modality | other泛化；职权、职责、权利、效果、定义和程序未区分 |
| actor_role | 律政司、立法会、主席、调查委员会、议员、行政长官等主体错绑或遗漏 |
| action_key | 条号项号残留、整句自指、仅余“经立法会批准”等残片 |
| stage | 立法审批、法案提出、资格宣告与一般执行/调查阶段混用 |
| conditions | “下列”占位、整句自指、授权/程序/人数/动议/证据条件丢失、跨句污染 |
| exceptions | 第69条第一届两年任期未进入例外 |
| time_scope | “定期”“三个月内”“提出前”“签署、公布后”等时间语义丢失 |
| inherited_from | 职权子项、但书、资格、调查链和提案链继承缺失或错误 |
| quote/table | 50条quote均准确；50条table均为空且适当 |

## 四、关键法律裁决

1. **第62—64条行政机关**：150—153为政府职权，154为律政司主管刑事检察职责并保留不受干涉效果，155—158为政府义务。158原条件“答复立法会议员的质询”必须清除，正确对象是征税和公共开支须经立法会批准。
2. **第65—68条立法会地位与产生**：159为制度继续保留效果，160—161为机关性质和组成定义，162为但书许可，163为百分之二十组成比例禁止，164为选举产生程序，165为产生办法原则与普选目标，166为附件二适用指引。
3. **第69—72条任期、主席与职权**：167必须区分一般四年任期与第一届两年例外；168保留三个月内重行选举义务；169的互选主体是立法会议员；170的四项资格必须完整；171—177均归立法会主席，172已有父级而173—177原继承缺失。
4. **第73条立法会职权与调查链**：179的“法律”是规范对象，真正主体是立法会。187的立法会委托权、188的调查委员会职责、189的弹劾权构成顺序链；189必须保留足够证据和全体议员三分之二多数两道门槛，中央人民政府只是决定接收者。
5. **第74—79条程序与权利**：191是议员个别或联名提出草案的许可，192是涉及政府政策时提出前取得书面同意的义务；194原继承193及法定人数条件均须清除；195的签署公布主体是行政长官；196—197为议员权利保障，不是liability/other；198—199为主席资格宣告与第一项丧失资格事由。

## 五、拆分、合并与拒绝决定

- **拒绝0条**：本片50条均具有规范内容或独立统领功能，没有纯标题、纯日期或完全重复碎片。
- **保留统领句**：171、178分别配置主席和立法会职权，198设置资格宣告主体及后果，均不拒绝；子项通过继承将其作为语境，不把“下列”当条件。
- **保持分例**：162与163虽同引一句，但分别为但书许可和比例禁止，模态、主体及可验证内容不同，不得合并。187、188、189分别为委托组成、调查报告、弹劾提出，保持三个顺序实例。
- **建议工程侧继续拆分**：154（职责/不受干涉）、155（守法/负责/执行法律）、165（规定原则/普选目标）、173（议程决定/政府议案优先）、187（调查启动/委托组成）、189（提出弹劾/报请决定）、194（制定权/抵触禁止）。受一行一实例及不得新增规范ID约束，本轮以主模态加`consequence`或条件完整承载，不丢规范内容。
- **合并不适用**：没有需要跨条合并的重复实例；第67条同引文分例、第73条同项分句分例均有独立规范身份。

## 六、回归断言

1. 第62条150—153主体均为香港特别行政区政府，模态均为power，动作不得含项号或“下列”。
2. 第64条158条件不得出现“答复立法会议员的质询”；156的time_scope须含“定期”。
3. 第67条162许可与163禁止并存；163须保留百分之二十上限及两类议员范围。
4. 第69条167的exceptions须含“第一届任期为两年”，time_scope不得再把两年与四年无结构拼接。
5. 第70条168须保留解散条件、“三个月内”和第六十八条程序继承。
6. 第72条172—177主体均为立法会主席，并继承171；175为permission，176为duty。
7. 第73条179—190不得再以“政府”或“法律”替代立法会/调查委员会；189须有足够证据和三分之二多数条件。
8. 第74条191为permission，192为duty且time_scope为“提出前”，并继承191。
9. 第75条194不得继承193，也不得保留会议法定人数条件。
10. 第76—79条195—199主体依次为行政长官、议员、议员、主席、议员；196—197为right，199继承198。

## 七、逐条覆盖索引

完整修正模板、适用条件、引文、继承、证据和官方链接见 [norm-c152a.jsonl](<norm-c152a.jsonl>)。下表覆盖全部50条，顺序与输入一致。

| # | norm_id | 条/段/项 | verdict | modality | actor_role | action_key | confidence | 核心理由 |
|---:|---|---|---|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf5c6680131-a62-p3-三-150` | 62/p3/三 | corrected | power | 香港特别行政区政府 | 办理本法规定的中央人民政府授权的对外事务 | high | 本条是第六十二条职权列举中的对外事务权力，不是other；主体应为香港特别行政区政府，动作去除项号，授权范围应成为条件，并继承职权引领句147。 |
| 2 | `external-audit-2c909fdd678bf17901678bf5c6680131-a62-p4-四-151` | 62/p4/四 | corrected | power | 香港特别行政区政府 | 编制并提出财政预算、决算 | high | 本条配置政府编制并提出财政预算、决算的职权，不是other；删除项号和无语义的“下列”条件，继承职权引领句147。 |
| 3 | `external-audit-2c909fdd678bf17901678bf5c6680131-a62-p5-五-152` | 62/p5/五 | corrected | power | 香港特别行政区政府 | 拟定并提出法案、议案、附属法规 | high | 本条配置政府拟定并提出法案、议案、附属法规的职权，不是other；删除项号和“下列”占位条件，继承职权引领句147。 |
| 4 | `external-audit-2c909fdd678bf17901678bf5c6680131-a62-p6-六-153` | 62/p6/六 | corrected | power | 香港特别行政区政府 | 委派官员列席立法会并代表政府发言 | high | 本条配置政府委派官员列席立法会并代表政府发言的职权，不是other；删除项号和“下列”占位条件，继承职权引领句147。 |
| 5 | `external-audit-2c909fdd678bf17901678bf5c6680131-a63-p0-root-154` | 63/p0 | corrected | duty | 香港特别行政区律政司 | 主管刑事检察工作 | medium | “主管刑事检察工作”的主体是香港特别行政区律政司，不是未标明；本行以职责为主模态，以consequence保留“不受任何干涉”的独立性效果。职责与不受干涉宜在工程侧拆分为两个相互关联实例。 |
| 6 | `external-audit-2c909fdd678bf17901678bf5c6680131-a64-p0-root-155` | 64/p0 | corrected | duty | 香港特别行政区政府 | 遵守法律，对香港特别行政区立法会负责，执行立法会通过并已生效的法律 | medium | 义务主体和政府模态正确，但action_key把守法、对立法会负责与执行法律三项义务连成缺少标定的长串；本行完整保留三项义务，建议工程侧后续拆分。 |
| 7 | `external-audit-2c909fdd678bf17901678bf5c6680131-a64-p0-root-156` | 64/p0 | corrected | duty | 香港特别行政区政府 | 定期向立法会作施政报告 | high | 这是政府向立法会作施政报告的持续义务，不是other；“定期”是实质时间要求，应进入time_scope，并继承本条政府的义务语境155。 |
| 8 | `external-audit-2c909fdd678bf17901678bf5c6680131-a64-p0-root-157` | 64/p0 | corrected | duty | 香港特别行政区政府 | 答复立法会议员的质询 | high | 这是政府答复立法会议员质询的义务，不是other；原条件整句自指，应改为“立法会议员提出质询”，并继承155。 |
| 9 | `external-audit-2c909fdd678bf17901678bf5c6680131-a64-p0-root-158` | 64/p0 | corrected | duty | 香港特别行政区政府 | 经立法会批准征税和公共开支 | high | 原条件“答复立法会议员的质询”是跨句污染；正确规则是政府征税和公共开支须经立法会批准。批准属于立法决定阶段，动作须保留征税和公共开支两个对象。 |
| 10 | `external-audit-2c909fdd678bf17901678bf5c6680131-a65-p0-root-159` | 65/p0 | corrected | effect | 未标明 | 继续保留原由行政机关设立咨询组织的制度 | high | 这是咨询组织制度继续保留的法律效果，不是行政机关的other行为；“原由行政机关设立”是适用对象范围，应进入条件，条号不应进入动作。 |
| 11 | `external-audit-2c909fdd678bf17901678bf5c6680131-a66-p0-root-160` | 66/p0 | corrected | definition | 香港特别行政区立法会 | 香港特别行政区立法会是香港特别行政区的立法机关 | high | 本句界定香港特别行政区立法会的机关性质，属于definition；actor应是该立法机关本身，不是泛称“立法机关”，并删除条号和整句自指条件。 |
| 12 | `external-audit-2c909fdd678bf17901678bf5c6680131-a67-p0-root-161` | 67/p0 | corrected | definition | 香港特别行政区立法会 | 由在外国无居留权的香港特别行政区永久性居民中的中国公民组成 | high | 本句规定立法会组成，属于definition；主体应落到香港特别行政区立法会，动作保留完整议员资格限定，删除条号和整句自指条件。 |
| 13 | `external-audit-2c909fdd678bf17901678bf5c6680131-a67-p0-root-162` | 67/p0 | corrected | permission | 非中国籍的香港特别行政区永久性居民和在外国有居留权的香港特别行政区永久性居民 | 当选为香港特别行政区立法会议员 | high | “也可以当选”是对第六十七条一般组成规则的但书许可，权限主体是两类符合条件的永久性居民；动作不应残留“其所占比例”，二十百分比上限须作为许可的约束条件，并继承组成规则161。 |
| 14 | `external-audit-2c909fdd678bf17901678bf5c6680131-a67-p0-root-163` | 67/p0 | corrected | prohibition | 香港特别行政区立法会 | 使非中国籍或在外国有居留权的永久性居民议员所占比例超过立法会全体议员的百分之二十 | medium | 百分之二十是对立法会整体组成比例的禁止性上限，不是单个公民可独立控制的“超过”行为；本行以立法会为义务主体，保留两类议员范围。该主体粒度属组成比例规则建模，建议汇总层确认。 |
| 15 | `external-audit-2c909fdd678bf17901678bf5c6680131-a68-p0-root-164` | 68/p0 | corrected | procedure | 未标明 | 由选举产生香港特别行政区立法会 | high | 本条确立立法会的选举产生程序，不是other；条文未明示具体选举行为人，actor保留未标明，动作去除条号。 |
| 16 | `external-audit-2c909fdd678bf17901678bf5c6680131-a68-p1-root-165` | 68/p1 | corrected | purpose | 未标明 | 规定立法会的产生办法 | medium | 本款包含产生办法的规定原则与普选目标两个规范层；本行以purpose承载目标，以conditions保留实际情况和循序渐进原则，删除整句自指条件。purpose映射及一行复合表示建议汇总层确认。 |
| 17 | `external-audit-2c909fdd678bf17901678bf5c6680131-a68-p2-root-166` | 68/p2 | corrected | procedure | 未标明 | 依照附件二规定立法会产生的具体办法和法案、议案的表决程序 | high | 本条是附件二对立法会产生办法和表决程序的适用指引，不是other；附件二是规范来源而非行为主体，动作不应复述整句，继承选举产生规则164而非政策目标165。 |
| 18 | `external-audit-2c909fdd678bf17901678bf5c6680131-a69-p0-root-167` | 69/p0 | corrected | effect | 香港特别行政区立法会 | 每届任期四年 | high | 这是立法会任期的法律效果，不是other；第一届两年是“除……外”的明确例外，应进入exceptions，不能与一般四年任期并列成无结构时间串。 |
| 19 | `external-audit-2c909fdd678bf17901678bf5c6680131-a70-p0-root-168` | 70/p0 | corrected | duty | 未标明 | 于三个月内依本法第六十八条的规定重行选举产生 | high | 义务模态、未明示主体和解散触发条件正确；原time_scope仅“三个月”丢失期限语气，应明确“三个月内”，并继承第六十八条选举产生规则164。 |
| 20 | `external-audit-2c909fdd678bf17901678bf5c6680131-a71-p0-root-169` | 71/p0 | corrected | procedure | 立法会议员 | 互选产生香港特别行政区立法会主席 | high | 这是立法会议员互选立法会主席的程序，不是other；互选行为主体是立法会议员，主席是产生对象，动作去除条号。 |
| 21 | `external-audit-2c909fdd678bf17901678bf5c6680131-a71-p1-root-170` | 71/p1 | corrected | definition | 香港特别行政区立法会主席 | 担任香港特别行政区立法会主席 | high | 本款界定立法会主席的任职资格，属于definition；年龄、连续居住、无外国居留权、永久性居民及中国公民身份应分列为可验证条件，并继承主席产生程序169。 |
| 22 | `external-audit-2c909fdd678bf17901678bf5c6680131-a72-p0-root-171` | 72/p0 | corrected | power | 香港特别行政区立法会主席 | 行使本法第七十二条规定的职权 | medium | 这是主席职权配置的统领句，具有独立授权功能，应保留为power umbrella而非纯标题；主体是立法会主席，删除条号和“下列”占位，后续各项继承本条。 |
| 23 | `external-audit-2c909fdd678bf17901678bf5c6680131-a72-p1-一-172` | 72/p1/一 | corrected | power | 香港特别行政区立法会主席 | 主持会议 | high | 主持会议是立法会主席的职权，不是未标明主体的other；动作去除项号，继承主席职权统领句171。 |
| 24 | `external-audit-2c909fdd678bf17901678bf5c6680131-a72-p2-二-173` | 72/p2/二 | corrected | duty | 香港特别行政区立法会主席 | 决定议程，政府提出的议案须优先列入议程 | medium | 主体不是政府，而是立法会主席；本项同时包含决定议程的权力和政府议案优先列入的义务。本行以duty完整承载，建议工程侧拆为议程决定与优先列项两个实例。 |
| 25 | `external-audit-2c909fdd678bf17901678bf5c6680131-a72-p3-三-174` | 72/p3/三 | corrected | power | 香港特别行政区立法会主席 | 决定开会时间 | high | 决定开会时间是立法会主席的职权，不是政府行为；原procedure不能准确表达职权配置，动作去除项号和自指条件，继承171。 |
| 26 | `external-audit-2c909fdd678bf17901678bf5c6680131-a72-p4-四-175` | 72/p4/四 | corrected | permission | 香港特别行政区立法会主席 | 召开特别会议 | high | “可召开特别会议”是主席在休会期间的许可，不是other；休会期间是实质条件，动作去除项号，继承171。 |
| 27 | `external-audit-2c909fdd678bf17901678bf5c6680131-a72-p5-五-176` | 72/p5/五 | corrected | duty | 香港特别行政区立法会主席 | 召开紧急会议 | high | “应行政长官的要求”表明主席负有响应要求召开紧急会议的义务，不是other；主体不是政府，动作去除项号，继承171。 |
| 28 | `external-audit-2c909fdd678bf17901678bf5c6680131-a72-p6-六-177` | 72/p6/六 | corrected | power | 香港特别行政区立法会主席 | 行使立法会议事规则规定的其他职权 | high | 这是主席依议事规则享有的剩余职权，不是政府other；主体应归位为主席，以议事规则规定为条件，继承171。 |
| 29 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p0-root-178` | 73/p0 | corrected | power | 香港特别行政区立法会 | 行使本法第七十三条规定的职权 | medium | 这是立法会职权配置的统领句，具有独立授权功能，应保留为power umbrella；主体是香港特别行政区立法会，删除条号和“下列”占位，后续各项继承本条。 |
| 30 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p1-一-179` | 73/p1/一 | corrected | power | 香港特别行政区立法会 | 制定、修改和废除法律 | high | 主体是香港特别行政区立法会，不是“法律”；这是立法权，不是程序模态。动作须保留制定、修改、废除三个行为，条件和阶段分别落实于依法定程序及立法决定。 |
| 31 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p2-二-180` | 73/p2/二 | corrected | power | 香港特别行政区立法会 | 审核、通过财政预算 | high | 审核、通过财政预算的主体是立法会，政府只是提案来源；属于立法会审批权，动作不应以项号开头，政府提案条件须保留。 |
| 32 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p3-三-181` | 73/p3/三 | corrected | power | 香港特别行政区立法会 | 批准税收和公共开支 | high | 批准税收和公共开支是立法会的职权，不是政府other；动作去除项号，阶段为立法审批决定。 |
| 33 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p4-四-182` | 73/p4/四 | corrected | power | 香港特别行政区立法会 | 听取行政长官的施政报告并进行辩论 | high | 听取施政报告并辩论的主体是立法会，不是政府或行政长官；属于立法会职权，动作去除项号，报告条件应独立表达。 |
| 34 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p5-五-183` | 73/p5/五 | corrected | power | 香港特别行政区立法会 | 对政府的工作提出质询 | high | 提出质询的主体是立法会，政府是被质询对象，不能替代主体；属于立法会职权，动作去除项号和自指条件。 |
| 35 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p6-六-184` | 73/p6/六 | corrected | power | 香港特别行政区立法会 | 就有关公共利益问题进行辩论 | high | 公共利益辩论的主体是立法会，不是政府；属于立法会职权，公共利益是辩论范围条件，删除“下列”占位。 |
| 36 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p7-七-185` | 73/p7/七 | corrected | power | 香港特别行政区立法会 | 同意终审法院法官和高等法院首席法官的任免 | high | 同意法官任免的主体是立法会，不是政府；属于任免同意权，动作去除项号和整句自指条件。 |
| 37 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p8-八-186` | 73/p8/八 | corrected | duty | 香港特别行政区立法会 | 接受香港居民申诉并作出处理 | high | 接受并处理居民申诉是立法会对居民承担的处理职责，不是政府other；香港居民申诉是触发条件，动作去除项号。 |
| 38 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p9-九-187` | 73/p9/九 | corrected | power | 香港特别行政区立法会 | 委托终审法院首席法官组成独立的调查委员会并担任主席 | medium | 规范主体是立法会，不是政府；本条包含调查启动与委托组成委员会两个层次。本行以power承载委托权，完整保留四分之一动议、严重违法或渎职、不辞职及立法会通过四项条件，建议工程侧拆分启动与组成规则。 |
| 39 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p9-九-188` | 73/p9/九 | corrected | duty | 调查委员会 | 进行调查，并向立法会提出报告 | high | 行为主体是调查委员会，不是政府；调查和报告是委员会职责，应继承187的委托成立语境及178的立法会职权语境，不能只复制前句整串条件。 |
| 40 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p9-九-189` | 73/p9/九 | corrected | power | 香港特别行政区立法会 | 提出弹劾案 | medium | 主体是立法会，不是政府；“可提出弹劾案”是附条件的权力，不是单纯procedure。须保留足够证据和三分之二多数两道门槛，报请中央人民政府决定作为后果，并继承调查链187、188。 |
| 41 | `external-audit-2c909fdd678bf17901678bf5c6680131-a73-p10-十-190` | 73/p10/十 | corrected | power | 香港特别行政区立法会 | 传召有关人士出席作证和提供证据 | high | 传召作证和提供证据是立法会行使职权时的权力，不是政府other；“上述各项职权时”和“如有需要”是两项真实条件，动作去除项号。 |
| 42 | `external-audit-2c909fdd678bf17901678bf5c6680131-a74-p0-root-191` | 74/p0 | corrected | permission | 香港特别行政区立法会议员 | 个别或联名提出法律草案 | high | 提出法律草案的主体是立法会议员，不是“法律”；“可由”表示许可，不是procedure。须保留依法定程序及不涉及公共开支、政治体制或政府运作的范围条件。 |
| 43 | `external-audit-2c909fdd678bf17901678bf5c6680131-a74-p0-root-192` | 74/p0 | corrected | duty | 香港特别行政区立法会议员 | 在提出涉及政府政策的法律草案前得到行政长官的书面同意 | high | 义务主体是提出法律草案的立法会议员，不是政府；涉及政府政策是触发条件，书面同意须在提出前取得，继承议员提出草案规则191。 |
| 44 | `external-audit-2c909fdd678bf17901678bf5c6680131-a75-p0-root-193` | 75/p0 | corrected | definition | 香港特别行政区立法会 | 举行会议的法定人数为不少于全体议员的二分之一 | high | 本句定义立法会会议法定人数，属于definition；主体应是立法会，动作去除条号，人数比例是定义内容而非整句自指条件。 |
| 45 | `external-audit-2c909fdd678bf17901678bf5c6680131-a75-p1-root-194` | 75/p1 | corrected | power | 香港特别行政区立法会 | 自行制定立法会议事规则 | medium | 主体是立法会，不是未标明；原条件错抄第一款法定人数，继承193错误。本行以power承载自行制定权，以consequence保留不得与本法相抵触的禁止效果，建议工程侧拆分为制定权与抵触禁止两例。 |
| 46 | `external-audit-2c909fdd678bf17901678bf5c6680131-a76-p0-root-195` | 76/p0 | corrected | duty | 行政长官 | 签署、公布立法会通过的法案 | high | 签署、公布的行为主体是行政长官，不是未标明；立法会通过是适用条件，签署公布是生效前提。本行以duty承载行为，以consequence保留生效效果。 |
| 47 | `external-audit-2c909fdd678bf17901678bf5c6680131-a77-p0-root-196` | 77/p0 | corrected | right | 香港特别行政区立法会议员 | 在立法会的会议上发言不受法律追究 | high | 这是立法会议员在立法会会议发言的免责权利，不是“法律”主体的liability；actor应为议员，条件和后果分别保留会议发言场景及不受法律追究。 |
| 48 | `external-audit-2c909fdd678bf17901678bf5c6680131-a78-p0-root-197` | 78/p0 | corrected | right | 香港特别行政区立法会议员 | 在出席会议时和赴会途中不受逮捕 | high | 这是议员在出席会议和赴会途中不受逮捕的权利保障，不是other；主体应是议员，两个时间场景应分列为条件。 |
| 49 | `external-audit-2c909fdd678bf17901678bf5c6680131-a79-p0-root-198` | 79/p0 | corrected | duty | 立法会主席 | 宣告立法会议员丧失立法会议员资格 | high | 本条不是无主体的other：主席是资格宣告行为人，议员丧失资格是法律后果；触发条件须指向第七十九条情况之一，不能仅保留“下列”。 |
| 50 | `external-audit-2c909fdd678bf17901678bf5c6680131-a79-p1-一-199` | 79/p1/一 | corrected | effect | 香港特别行政区立法会议员 | 丧失立法会议员资格 | high | 本项是第七十九条第一项丧失资格事由，不是议员执行职务的other；主体为议员，严重疾病或其他情况无力履行职务是条件，主席宣告后果通过继承198保留。 |

## 八、置信度与限制

- high **40**：条文、库存span及上下文足以直接确定主体、动作、条件、阶段或继承。
- medium **10**：主要为同句复合规范的一行表示、比例禁止的主体粒度及purpose/umbrella映射；已在对应evidence中给出可执行修正和拆分建议，不构成实体法疑义。
- 本轮仅复核分配的50个实例，不修改inventory、黄金集、源码、Lean文件或其他报告。
- 所有修正建议以 [norm-c152a.jsonl](<norm-c152a.jsonl>) 的`corrected_template`、`corrected_applicability`、`corrected_quote`、`corrected_inherited_from`为准。


## c152-micro-01
# c152-micro-01 复核报告

- 条数：5
- 范围：《中华人民共和国香港特别行政区基本法》第79条前言及第（二）至（六）项；第80条仅作边界上下文，不参与裁决。
- 方法：Python `JSONDecoder` 流式按文档 ID、`norm_id` 过滤 `inventory_v2.json`，按 `number=79/80` 提取 normalized 条文；未整读大 JSON。5/5 `norm_id` 唯一命中，切片与 inventory 的模板、applicability、继承、table、region 全部一致；5/5 原 quote 均为 normalized 对应偏移的连续原文，quote SHA-256 复算一致。
- 官方法源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。本报告以仓内 normalized 版本（`2026-12-10`，官方状态“有效”）为准，未导入外部后续修正。

## 统计

- corrected：5；confirmed_correct：0；rejected：0；needs_legal_review：0。

## 总体问题

1. **规范效果遗漏**：五条均未承接第79条前言的‘由立法会主席宣告其丧失立法会议员的资格’，需在 `consequence` 中补足。
2. **主体错标或遗漏**：（二）（三）的议员主体来自前言，（四）的政府只是委任来源，（五）（六）的政府主体错误。实际职责应分别为立法会主席（宣告）或香港特别行政区立法会议员（资格状态事实）。
3. **动作整句化**：动作中夹带项号、条件及效果，需删除项号并区分规范动作与触发事实。
4. **条件自指**：原 `conditions` 基本是 quote 整句复述，应改为可复用的触发要件。
5. **继承错串**：（二）错误继承（一），（三）错误继承（二）；各项的触发事实相互独立，五条 `corrected_inherited_from` 均为 `[]`。
6. **阶段与期间**：（二）主席宣告为 decision；（三）至（五）为资格状态触发的 effect/general；（六）主席宣告为 decision。‘连续三个月’是（二）的触发期间；‘一个月以上’是（六）的刑事监禁刑期门槛，不是程序期限，故（六）的 `time_scope=""`。
7. **quote/table/region**：五条原 quote 均准确，无需 `corrected_quote`；均为正文单句单列表述，`table={}`、`region=main` 保持。

## 逐条结论

## external-audit-2c909fdd678bf17901678bf5c6680131-a79-p2-二-200

- verdict: corrected；confidence: high
- corrected_template: `procedure` / `立法会主席` / `宣告立法会议员丧失立法会议员的资格` / `decision`；consequence=`立法会议员丧失立法会议员的资格`。
- corrected_applicability: conditions=["未得到立法会主席同意，连续三个月不出席会议且无合理解释"]；exceptions=[]；time_scope="连续三个月"；inherited_from=[]。
- corrected_quote: null；table={}；region=main。
- evidence:
  - 第79条前言规定：‘香港特别行政区立法会议员如有下列情况之一，由立法会主席宣告其丧失立法会议员的资格：’；本项原文是‘（二）未得到立法会主席的同意，连续三个月不出席会议而无合理解释者；’。语法主干是立法会主席依触发事实宣告资格丧失，故modality=procedure、actor_role=立法会主席、action_key=宣告立法会议员丧失立法会议员的资格、stage=decision，consequence=立法会议员丧失立法会议员的资格。
  - conditions只保留‘未得到立法会主席同意，连续三个月不出席会议且无合理解释’，不再整句自指；time_scope=连续三个月；exceptions=[]。连续三个月是资格丧失触发事实的期间，不是宣告行为的期限，故不写入time_scope。
  - 依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第79条；data/semantic/inventory_v2.json 对应span 69-102。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
  - 拆分/合并/拒绝：资格宣告与议员缺席事实共同构成一个条件—程序—效果命题，不拆；不与其他六项合并；拒绝=否。inherited_from原指第79条（一）199，但（一）的疾病无力履职并非本项条件，改为[]。

## external-audit-2c909fdd678bf17901678bf5c6680131-a79-p3-三-201

- verdict: corrected；confidence: high
- corrected_template: `effect` / `香港特别行政区立法会议员` / `丧失或放弃香港特别行政区永久性居民的身份` / `general`；consequence=`由立法会主席宣告其丧失立法会议员的资格`。
- corrected_applicability: conditions=[]；exceptions=[]；time_scope=""；inherited_from=[]。
- corrected_quote: null；table={}；region=main。
- evidence:
  - 第79条前言加本项：‘香港特别行政区立法会议员如有下列情况之一，由立法会主席宣告其丧失立法会议员的资格：……（三）丧失或放弃香港特别行政区永久性居民的身份；’。主体是香港特别行政区立法会议员；本项本身不是议员实施资格宣告，而是触发主席宣告资格丧失的身份状态事实，故modality=effect、actor_role=香港特别行政区立法会议员、stage=general。
  - action_key删除项号，保留完整身份事实‘丧失或放弃香港特别行政区永久性居民的身份’；consequence补入前言‘由立法会主席宣告其丧失立法会议员的资格’；conditions=[]、exceptions=[]、time_scope=""。
  - 依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第79条；data/semantic/inventory_v2.json 对应span 103-127。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
  - 拆分/合并/拒绝：身份事实与同一前言的法律后果共同构成一个资格丧失触发命题，不拆；不与（二）的缺席条件合并；拒绝=否。inherited_from原指（二）200，（二）的三个月缺席及主席同意不是本项条件，改为[]。

## external-audit-2c909fdd678bf17901678bf5c6680131-a79-p4-四-202

- verdict: corrected；confidence: high
- corrected_template: `effect` / `香港特别行政区立法会议员` / `接受政府的委任而出任公务人员` / `general`；consequence=`由立法会主席宣告其丧失立法会议员的资格`。
- corrected_applicability: conditions=[]；exceptions=[]；time_scope=""；inherited_from=[]。
- corrected_quote: null；table={}；region=main。
- evidence:
  - 第79条前言规定立法会议员出现列举情形时由立法会主席宣告其丧失资格；本项是‘（四）接受政府的委任而出任公务人员；’。接受委任并出任公务人员的是立法会议员，政府只是委任来源，不是本项规范主体；这是资格丧失的身份/任职触发事实，故modality=effect、actor_role=香港特别行政区立法会议员、stage=general。
  - action_key删除项号，保留‘接受政府的委任而出任公务人员’；consequence补入‘由立法会主席宣告其丧失立法会议员的资格’；conditions=[]、exceptions=[]、time_scope=""、inherited_from=[]。
  - 依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第79条；data/semantic/inventory_v2.json 对应span 128-146。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
  - 拆分/合并/拒绝：公务人员任职事实与同一资格丧失后果构成一个触发命题，不拆；不与（三）的身份条件合并；拒绝=否。原actor_role=政府错误；原整句conditions自指。

## external-audit-2c909fdd678bf17901678bf5c6680131-a79-p5-五-203

- verdict: corrected；confidence: high
- corrected_template: `effect` / `香港特别行政区立法会议员` / `破产或经法庭裁定偿还债务而不履行` / `general`；consequence=`由立法会主席宣告其丧失立法会议员的资格`。
- corrected_applicability: conditions=[]；exceptions=[]；time_scope=""；inherited_from=[]。
- corrected_quote: null；table={}；region=main。
- evidence:
  - 第79条前言规定立法会议员出现列举情形时由立法会主席宣告其丧失资格；本项原文是‘（五）破产或经法庭裁定偿还债务而不履行；’。主体是香港特别行政区立法会议员，不是政府；本条不是法院的裁判程序，故modality=effect、actor_role=香港特别行政区立法会议员、stage=general。
  - action_key删除项号，完整保留两种替代触发事实‘破产或经法庭裁定偿还债务而不履行’；consequence补入‘由立法会主席宣告其丧失立法会议员的资格’；conditions=[]、exceptions=[]、time_scope=""、inherited_from=[]。
  - 依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第79条；data/semantic/inventory_v2.json 对应span 147-167。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
  - 拆分/合并/拒绝：破产与法庭裁定后不履行债务是两个替代触发事实，但主体、模态、阶段及资格丧失后果完全相同，为无损表达保留在本项复合action_key中，不强制拆分；不与相邻项合并；拒绝=否。原actor_role=政府、stage=decision错误。

## external-audit-2c909fdd678bf17901678bf5c6680131-a79-p6-六-204

- verdict: corrected；confidence: high
- corrected_template: `procedure` / `立法会主席` / `宣告立法会议员丧失立法会议员的资格` / `decision`；consequence=`立法会议员丧失立法会议员的资格`。
- corrected_applicability: conditions=["在香港特别行政区区内或区外被判犯有刑事罪行，判处监禁一个月以上", "立法会出席会议的议员三分之二通过解除其职务"]；exceptions=[]；time_scope=""；inherited_from=[]。
- corrected_quote: null；table={}；region=main。
- evidence:
  - 第79条前言的主干是‘由立法会主席宣告其丧失立法会议员的资格’；本项原文为‘（六）在香港特别行政区区内或区外被判犯有刑事罪行，判处监禁一个月以上，并经立法会出席会议的议员三分之二通过解除其职务；’。故modality=procedure、actor_role=立法会主席、action_key=宣告立法会议员丧失立法会议员的资格、stage=decision，consequence=立法会议员丧失立法会议员的资格。
  - conditions拆为两个独立且累积的要件：①在香港特别行政区区内或区外被判犯有刑事罪行，判处监禁一个月以上；②立法会出席会议的议员三分之二通过解除其职务。‘一个月以上’是刑事禁监刑期的门槛，不是资格宣告期限，故time_scope为空；exceptions=[]、inherited_from=[]。
  - 依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第79条；data/semantic/inventory_v2.json 对应span 168-227。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
  - 拆分/合并/拒绝：主席宣告是规范动作，定罪量刑和三分之二表决是两项累积条件，不拆为独立规范；不与（七）的谴责条款合并；拒绝=否。原actor_role=政府错误，原conditions把宣告效果和表决条件整句自指，time_scope=一个月误用。

## 需工程修复清单

- 五条均需重建 `template` 与 `applicability`：恢复前言法律效果、修正主体/模态/阶段/动作、清除整句自指条件和错误继承。
- `corrected_quote` 全部为 `null`；quote 校验全通过，无需修改原文或 span。
- 第79条前言实例 `a79-p0-root-198` 不在本切片，若其模板仍为 `other/未标明/动作含‘下列’残片`，应由负责前言的切片另行修复；本报告不修改它。

## 需仲裁清单

- 第（五）项包含‘破产’与‘法庭裁定偿还债务而不履行’两个替代触发事实。本报告以同一主体、模态、阶段和后果为由保留为复合 `action_key`，不强制拆分；若下游要求一个事实对应一个规范，可再拆为两个 effect，但不能丢失其共同资格丧失后果。
- 无其他需法律仲裁项。

## 输出

- [c152-micro-01.jsonl](<c152-micro-01.jsonl>)：每行一个规范，字段严格为 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。


## c152-micro-02
# c152-micro-02 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[c152-micro-02.jsonl](<../slices-compact/c152-micro-02.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第79条第（七）项、第80条、第81条两款三句。
- 过滤方法：以5个`norm_id`为目标，用Python流式扫描 [inventory_v2.json](<../../../../data/semantic/inventory_v2.json>) 并仅解码命中的规范对象；normalized按文档ID载入后仅读取第79—81条。库存记录 **5/5** 唯一命中，compact与inventory的模态、主体、动作、阶段、条件、例外、时间、继承、table及quote一致。
- 原文校验：5/5原quote均等于对应条文的连续原文，span依次为`228-261`、`0-44`、`0-43`、`43-58`、`59-98`，且与库存`quote_sha256`一致。5条均非表格行，原`table={}`适当，故`corrected_quote`均为`null`。
- 专家材料：已读取 [major-defects.md](<../../../legal-experts/major-defects.md>)、[major-defects.json](<../../../legal-experts/major-defects.json>)、[skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../../legal-experts/skipped-fragments.json>)。两项major分别针对劳动合同法和立法法，不直接涉及本片；本报告沿用其“对象不得替代主体、连接词/依据不得成为动作残片、权限不得误作义务、触发条件不得丢失、条件中的情态词不得独立触发模态”的口径。skipped-fragments所列香港基本法误隔离片段位于附件等区域，本片5条均为正文，无恢复漏抽问题。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL取自normalized元数据，未猜造；本轮以仓内2026-12-10 normalized版本为准。

## 二、判定口径

1. **模态**：机关性质、机构设置和内部组成用`definition`；资格丧失、制度保留等法律效果用`effect`；不以`other`掩盖可由现有模态表达的规范。
2. **主体**：第79条第（七）项的效果主体是丧失资格的议员，不是政府；第80—81条分别落到各级法院、香港特别行政区、高等法院。第81条第二款未明示保留行为人，保留`未标明`，不虚构主体。
3. **动作**：删除条号、项号和整句自指；保留“设立哪些法庭”“高等法院设哪些法庭”“保留什么司法体制”等完整对象。第80条的一行复合表示以定义为主模态，以`consequence`保留审判权。
4. **条件、例外、时间**：第79条第（七）项保留“行为不检或违反誓言”和“三分之二通过谴责”两道条件；第81条第二款的“除……外”进入`exceptions`。本片无独立期限，`time_scope`均为空。
5. **阶段**：资格宣告/丧失效果沿用`decision`；宪法性机构性质、设置和制度保留用`general`。
6. **继承**：第79条第（七）项继承统领句198；第81条第二句208继承法院体系设置207；第81条第三句209亦应直接继承207，而不是错误地只继承208。
7. **table/quote**：5条原`table={}`均适当，quote均准确，无需改写。
8. **拆分、合并、拒绝**：5条均有独立规范内容或统领功能，拒绝0条、合并0条。第80条含“定义+审判权”两个规范层，建议工程侧拆分；本轮受一行一实例及不新增规范ID约束，以主模态加`consequence`完整承载。

## 三、裁决与字段统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 5 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high **4**、medium **1**、low **0**。medium仅用于第80条“定义+审判权”的一行复合表示。

修正后模态分布：definition **3**、effect **2**。修正后阶段分布：decision **1**、general **4**。

| 字段 | 主要问题 |
|---|---|
| modality | 5条均为泛化`other`，未区分机构定义与法律效果 |
| actor_role | 205误绑“政府”；206误用泛称“司法机关”；207遗漏“香港特别行政区”；208遗漏“高等法院” |
| action_key | 205残留项号；206残留条号；207残留条号；209整句自指且未结构化例外 |
| stage | 205的`decision`正确；206—209的`general`正确，本片无需改阶段 |
| conditions | 205、206、209为整句自指；205须拆出行为事由与谴责投票条件，206、209应清除自指条件 |
| exceptions | 209遗漏“因设立终审法院而产生的变化” |
| time_scope | 5条均无独立期限，原值为空且正确 |
| inherited_from | 205遗漏统领句198；208继承207正确；209错误继承208，应改为207 |
| quote/table | 5条quote均准确，5条table均为空且适当 |

## 四、逐条裁决

| # | norm_id | 条/段/项 | verdict | modality | actor_role | action_key | stage | conditions / exceptions | inherited_from | confidence | 核心理由 |
|---:|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf5c6680131-a79-p7-七-205` | 79/p7/七 | corrected | effect | 香港特别行政区立法会议员 | 丧失立法会议员资格 | decision | 条件：行为不检或违反誓言；经立法会出席会议的议员三分之二通过谴责 | `…a79-p0-root-198` | high | 本项是资格丧失事由，不是政府权限；主席宣告由统领句198继承。 |
| 2 | `external-audit-2c909fdd678bf17901678bf5c6680131-a80-p0-root-206` | 80/p0 | corrected | definition | 香港特别行政区各级法院 | 是香港特别行政区的司法机关 | general | 无条件、无例外；审判权放入`consequence` | `[]` | medium | 同时包含司法机关性质与审判权；本轮以definition为主模态，建议工程侧拆分。 |
| 3 | `external-audit-2c909fdd678bf17901678bf5c6680131-a81-p0-root-207` | 81/p0/句1 | corrected | definition | 香港特别行政区 | 设立终审法院、高等法院、区域法院、裁判署法庭和其他专门法庭 | general | 无条件、无例外 | `[]` | high | 规定法院体系设置，主体和五类法庭均须完整。 |
| 4 | `external-audit-2c909fdd678bf17901678bf5c6680131-a81-p0-root-208` | 81/p0/句2 | corrected | definition | 香港特别行政区高等法院 | 设上诉法庭和原讼法庭 | general | 无条件、无例外 | `…a81-p0-root-207` | high | 高等法院内部设置是下一层定义，原继承207正确。 |
| 5 | `external-audit-2c909fdd678bf17901678bf5c6680131-a81-p1-root-209` | 81/p1 | corrected | effect | 未标明 | 继续保留原在香港实行的司法体制 | general | 例外：因设立香港特别行政区终审法院而产生的变化 | `…a81-p0-root-207` | high | 继续保留是法律效果；但书是例外；继承应指向法院体系设置207，而非208。 |

完整修正模板、适用条件、引文、继承、证据和官方链接见 [c152-micro-02.jsonl](<c152-micro-02.jsonl>)。

## 五、关键法律裁决

1. **第79条第（七）项**：条首统领句规定“议员如有下列情况之一，由立法会主席宣告其丧失资格”。第（七）项因此是资格丧失效果事由，不是政府或立法会的独立谴责权。两项条件缺一不可：行为不检/违反誓言，以及出席会议议员三分之二通过谴责。
2. **第80条**：“各级法院是司法机关”界定机构性质，“行使审判权”配置职权。为避免一行丢失第二规范层，本报告将后者放入`consequence`，并明确建议工程侧拆成两个相互关联实例。
3. **第81条第一句**：主语“香港特别行政区”明确，动作是设立五类法庭；属于机构设置定义，不能保持“未标明/other”。
4. **第81条第二句**：主语“高等法院”明确，内容是其内部法庭设置；与第一句存在层级关系，保留208→207继承，但两条规范身份不能合并。
5. **第81条第三款**：“除因设立香港特别行政区终审法院而产生变化外”是保留规则的例外，不是条件或时间串。该款针对司法体制整体，直接继承207；208只涉及高等法院内部设置，不能作为其唯一语境。

## 六、拆分、合并与拒绝决定

- **拒绝0条**：5条均具有规范内容或统领功能，没有纯标题、纯日期、重复碎片或非规范语句。
- **合并0条**：207与208分别为法院体系设置和高等法院内部设置，层级与对象不同；209是制度保留效果，不能与前两句合并。
- **保持分例**：205是第79条独立资格丧失事由，与其余事由平行，不应因同属资格丧失而合并。
- **建议工程侧继续拆分**：206应拆为“各级法院是司法机关”的definition与“各级法院行使审判权”的power；本轮以definition加`consequence`保留完整内容，不新增规范ID。
- **继承纠正**：205新增继承198；208保留继承207；209将继承208改为207。不得形成205→204或209→208的错误链式语境。

## 七、需工程修复清单

1. 将205的`other/政府`改为`effect/香港特别行政区立法会议员`，动作改为“丧失立法会议员资格”，删除项号，补入两道条件及继承198。
2. 将206的`other/司法机关`改为`definition/香港特别行政区各级法院`，动作改为“是香港特别行政区的司法机关”，清除整句自指条件，并以`consequence`保留“行使香港特别行政区的审判权”。
3. 将207的`other/未标明`改为`definition/香港特别行政区`，删除条号，完整保留五类法庭。
4. 将208的`other/未标明`改为`definition/香港特别行政区高等法院`，保留动作“设上诉法庭和原讼法庭”和继承207。
5. 将209改为`effect`，清除整句自指条件，把“除因设立香港特别行政区终审法院而产生变化外”写入`exceptions`，继承由208改为207。
6. 按修正后的模态、主体、阶段、条件、例外、时间和动作重建`template.id`；不得沿用含旧`other`或旧继承语境的模板键。

## 八、需仲裁清单

- **206的一行复合表示（medium）**：定义与审判权在语义上属于两个规范层。本轮采用`definition`为主模态、`consequence`承载审判权；若汇总层要求严格一模态一实例，应拆成两个相互关联的规范，并另行分配规范ID。除此之外，本片无主体、条件或继承上的实体法疑义。

## 九、回归断言

1. 205的`actor_role`不得为“政府”，`modality`须为`effect`，条件须同时包含行为事由和三分之二谴责投票，继承须含198。
2. 206的`actor_role`须为“香港特别行政区各级法院”，动作不得含“第八十条”，条件不得整句自指；审判权内容不得丢失。
3. 207的`actor_role`须为“香港特别行政区”，动作须完整列出终审法院、高等法院、区域法院、裁判署法庭和其他专门法庭。
4. 208的`actor_role`须为“香港特别行政区高等法院”，并继续继承207。
5. 209的`exceptions`须含“因设立香港特别行政区终审法院而产生的变化”，`inherited_from`须为207而非208。
6. 5条`corrected_quote`均为`null`；任何后续改写不得改变已校验的原文span和quote哈希。

## 十、置信度与限制

- high **4**：条文、库存span及上下文足以直接确定主体、动作、条件、例外或继承。
- medium **1**：仅第80条涉及一行同时承载定义与权力的复合映射；修正内容完整，拆分建议已明确。
- 本轮仅复核分配的5个实例，不修改inventory、黄金集、源码、Lean文件或其他报告。
- 所有修正建议以 [c152-micro-02.jsonl](<c152-micro-02.jsonl>) 的`corrected_template`、`corrected_applicability`、`corrected_quote`、`corrected_inherited_from`为准。


## c152-micro-03
# c152-micro-03 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c152-micro-03.jsonl](<../slices-compact/c152-micro-03.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第82—85条。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。使用 Python `mmap` 按5个 `norm_id` 精确定位并只解码对应 `documents[].norms[]` 对象，未整读38MB大JSON；5/5唯一命中。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。同样只按条号提取第82—85条，未整读文件。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL与normalized元数据 `source.detail_url` 一致；本轮以仓内 `version=2026-12-10` 的normalized文本为复核基准。
- 机械核验：5/5 compact记录的模态、主体、动作、阶段、条件、例外、时间、继承和table与inventory对应字段一致；5/5原quote均为normalized对应条文的连续原文，`quote_sha256`复算一致。全部 `region=main`、`table={}`。
- 复核口径：区分权力配置、许可、程序、职责和法律效果；条件不整句自复述；同句不同主体或不同模态且不能无损合并时拆分。

## 二、结论汇总

| 项目 | 结果 |
|---|---:|
| 输入实例 | 5 |
| `confirmed_correct` | 0 |
| `corrected` | 5 |
| `rejected` | 0 |
| `needs_legal_review` | 0 |
| 置信度 `high` | 5 |
| 拆分新增建议实例 | 2 |

主实例修正后模态：`power=1`、`permission=1`、`other=1`、`procedure=1`、`duty=1`；阶段：`general=4`、`decision=1`。5行均包含要求的九个字段；root-213、root-214因拆分需要 narrowed quote，其余3行 `corrected_quote=null`。

| root | 条 | 判定 | 修正后模态 | 修正后主体 | 修正后阶段 | 继承 | 置信度 |
|---:|---:|---|---|---|---|---|---|
| 210 | 82 | corrected | power | 香港特别行政区终审法院 | general | 无 | high |
| 211 | 82 | corrected | permission | 香港特别行政区终审法院 | general | root-210 | high |
| 212 | 83 | corrected | other | 香港特别行政区各级法院 | general | 无 | high |
| 213 | 84 | corrected；拆分 | procedure | 香港特别行政区法院 | decision | 无 | high |
| 214 | 85 | corrected；拆分 | duty | 香港特别行政区法院 | general | 无 | high |

## 三、逐条复核

### 1. root-210：第82条第一句配置终审权

原文：

> 第八十二条　香港特别行政区的终审权属于香港特别行政区终审法院。

- **modality**：由 `other` 改为 `power`。这是把终审权配置给终审法院，不是无主体的事实陈述。
- **actor_role**：由“未标明”改为“香港特别行政区终审法院”。
- **action/stage**：动作去条号，改为“享有香港特别行政区的终审权”；`general` 保留，属于常态权力配置。
- **conditions**：原条件整句自复述，改为 `[]`。
- **exceptions/time_scope/inherited_from**：均为空。
- **table/quote**：非表格，`table={}`；原quote准确，`corrected_quote=null`。
- **拆分/合并**：与第二句分别为权力配置和法官邀请许可，保留既有拆分，不合并。

### 2. root-211：第82条第二句是法官邀请许可

原文：

> 终审法院可根据需要邀请其他普通法适用地区的法官参加审判。

- **modality**：由 `procedure` 改为 `permission`；“可”赋予选择空间。
- **actor_role**：补全为“香港特别行政区终审法院”。
- **action/stage**：动作保留“根据需要邀请其他普通法适用地区的法官参加审判”；`general` 保留。
- **conditions**：仅保留“根据需要”，删除整句自指。
- **exceptions/time_scope**：均为空。
- **inherited_from**：保留 `[root-210]`。第二句使用简称“终审法院”，需要继承上一句确定的完整机构身份；不是继承其终审权动作。
- **table/quote**：`table={}`；原quote准确，`corrected_quote=null`。

### 3. root-212：第83条是法院组织和职权的法律保留

原文：

> 第八十三条　香港特别行政区各级法院的组织和职权由法律规定。

- **modality**：`other` 可保留；这是组织和职权的法律保留/配置宣示。
- **actor_role**：由“组织”改为“香港特别行政区各级法院”。
- **action/stage**：动作去条号后为“组织和职权由法律规定”；`general` 保留。
- **conditions**：删除整句自复述，改为 `[]`。
- **exceptions/time_scope/inherited_from**：均为空。
- **table/quote**：`table={}`；原quote准确，`corrected_quote=null`。

### 4. root-213：第84条应拆为审判程序与判例参考许可

原文：

> 第八十四条　香港特别行政区法院依照本法第十八条所规定的适用于香港特别行政区的法律审判案件，其他普通法适用地区的司法判例可作参考。

- **modality/actor_role**：主例保留 `procedure`，主体由“法律”改为“香港特别行政区法院”。
- **action/stage**：主例动作只保留“依照本法第十八条所规定的适用于香港特别行政区的法律审判案件”；阶段由 `general` 改为 `decision`。
- **conditions/exceptions/time_scope**：主例条件删除整句自指，改为 `[]`；例外和时间均为空。
- **inherited_from**：主例无前款依赖，`[]`。
- **table/quote**：`table={}`；原整条quote本身准确，但拆分后主例引文收窄为前半句连续原文。
- **拆分决定**：后半句“其他普通法适用地区的司法判例可作参考”是同主体的 `permission`，与前半句强制性 `procedure` 模态不同，不能揉成一个动作。新增建议实例 `...-a84-p0-root-213-split1`，动作为“参考其他普通法适用地区的司法判例”，阶段 `decision`，继承 root-213。

### 5. root-214：第85条应拆为法院独立审判职责与司法人员履职免责

原文：

> 第八十五条　香港特别行政区法院独立进行审判，不受任何干涉，司法人员履行审判职责的行为不受法律追究。

- **modality/actor_role**：主例由 `liability/法人` 改为 `duty/香港特别行政区法院`。这是法院独立审判职责，不是责任规范。
- **action/consequence/stage**：主动作保留“独立进行审判”，“不受任何干涉”放入consequence；阶段由 `execution` 改为 `general`。
- **conditions/exceptions/time_scope**：删除整句自指条件，改为 `[]`；例外和时间均为空。
- **inherited_from**：主例无前款依赖，`[]`。
- **table/quote**：`table={}`；原整条quote本身准确，拆分后主例引文收窄为前半句连续原文。
- **拆分决定**：后半句主体变为“司法人员”，内容是履职行为不受法律追究，属于 `effect`（履职免责），不是 `liability`。新增建议实例 `...-a85-p0-root-214-split1`，主体“司法人员”，动作“履行审判职责”，consequence“履行审判职责的行为不受法律追究”，继承 root-214。

## 四、拆分、合并与拒绝决定

1. **拆分2组**：第84条拆为审判程序与判例参考许可；第85条拆为法院独立审判职责与司法人员履职免责。建议实例只写入对应行的 `additional_norms`，未修改inventory，也未擅自占用其他root编号。
2. **保留既有拆分**：第82条两句分别为终审权配置与法官邀请许可，不合并。
3. **不拆分**：第83条只有一个法律保留内容。
4. **合并0组**：没有跨条重复实例需要合并。
5. **拒绝0条**：5条均有独立规范内容；不存在纯标题、纯日期或完全重复碎片。

## 五、引文、表格与继承核验

- 5/5原引文均为normalized对应条文的连续原文，原 `quote_sha256` 均复算一致。
- root-213、root-214因拆分，主实例 `corrected_quote` 分别收窄为第84、85条前半句；两个 `additional_norms` 使用后半句精确引文并复算 `quote_sha256`。
- 5/5主实例及2个建议拆分实例均为 `region=main`、`table={}`。
- root-211 ← root-210 为机构简称的主体继承；两个拆分实例分别 ← root-213、root-214，承接同句主体/程序语境。无自继承、无错误跨条继承。

## 六、需工程修复清单与仲裁清单

- **工程修复**：应用 root-210/211/212/213/214 的完整template、applicability与继承修正；应用 root-213/214 的 narrowed quote；如需保持第84、85条完整覆盖，导入两行 `additional_norms`。
- **需仲裁**：无。所有判定均有仓内normalized原文和inventory字段支持；未使用外部推测条号或URL。

## 七、输出与边界

- JSONL：[c152-micro-03.jsonl](<c152-micro-03.jsonl>)
- 本报告：[c152-micro-03.md](<c152-micro-03.md>)
- 本轮只写上述两个复核结果文件；未修改inventory、normalized、黄金集、源码或Lean文件。


## c152-micro-04
# c152-micro-04 规范复核报告

## 一、范围、依据与总体结论

- 复核对象：[c152-micro-04.jsonl](<../slices-compact/c152-micro-04.jsonl>) 的全部 **5** 个规范实例，覆盖《中华人民共和国香港特别行政区基本法》第86条、第87条两款及第88—89条第一款。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)（38,169,454 字节）。使用 Python 分块扫描并仅对5个目标 `norm_id` 执行对象级 `raw_decode`，未整读大 JSON；5/5 唯一命中。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)（129,153 字节，`version=2026-12-10`）。按文档 ID 定位后仅提取第86—89条对象，未整读 normalized 文档。
- 机械核验：5/5 compact 记录的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from、region、table 与 inventory 对应字段一致；5/5 原 `quote` 均为 normalized 对应条文的连续原文，span 切片及 `quote_sha256` 复算全部一致；5/5 均为 `region=main`、`table={}`。因此本片错误是库存抽取语义问题，不是 compact 转录漂移。
- 专家材料：已读取 [major-defects.md](<../../../legal-experts/major-defects.md>) 与 [skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；沿用其“对象不得替代主体、动作不得为条号或整句自指、触发条件不得丢失、权限/职责/效果不得泛化为 other”的口径。本片无表格或附件碎片。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 取自 normalized 元数据 `source.detail_url`；本轮以仓内 normalized 官方来源快照为准，未导入外部后续变化。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：`high` **4**、`medium` **1**、`low` **0**。全部给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`。

修正后模态：`effect` **2**、`right` **1**、`procedure` **2**。修正后阶段：`general` **2**、`review` **1**、`decision` **2**。

| 字段 | 主要问题 |
|---|---|
| modality | `other` 泛化；制度/原则保留效果、诉讼权利、任免程序未区分 |
| actor_role | “当事人”“司法机关”“法律”错绑；任命和免职主体遗漏 |
| action_key | 第86、88、89条残留条号；第87条动作混入完整自指条件 |
| stage | 任免程序被标为 general/execution；原则保留被标为 review |
| conditions | 整句自指；第87条第二款两项时间条件、第88条推荐条件、第89条三项免职条件未结构化 |
| exceptions | 第89条“只有……才可”不是例外，原 `exceptions=[]` 适当 |
| time_scope | 均无独立期间；第87条第二款时间语义由两项 conditions 承载 |
| inherited_from | 均为独立规范，`[]` 适当 |
| quote/table | 5/5 quote 准确；5/5 `table={}` 适当 |

## 三、逐条裁决

### 1. `external-audit-2c909fdd678bf17901678bf5c6680131-a86-p0-root-215`

- **裁决：corrected；confidence：high。**
- 第86条“原在香港实行的陪审制度的原则予以保留”是制度保留效果，`modality` 由 `other` 改为 `effect`。
- `actor_role` 保持 `未标明`；条文没有明示保留决定主体，不能把“陪审制度”虚构成行为主体。
- `action_key` 改为“保留原在香港实行的陪审制度的原则”，删除条号；原整句自指条件改为对象范围“原在香港实行的陪审制度的原则”。
- `stage=general`；`exceptions=[]`、`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第86条、inventory span 0–25 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：单一保留效果，不拆；不与第87条权利保障合并；拒绝=否。

### 2. `external-audit-2c909fdd678bf17901678bf5c6680131-a87-p0-root-216`

- **裁决：corrected；confidence：high。**
- 第87条第一款是在香港特区刑事诉讼和民事诉讼中保留原在香港适用的原则及当事人权利的法律效果，`modality` 由 `procedure` 改为 `effect`。
- `actor_role` 由“当事人”改为 `未标明`；“当事人”只是权利对象，不是保留行为主体。
- `action_key` 改为“保留原在香港适用的原则和当事人享有的权利”，删除条号；条件改为适用领域“香港特别行政区的刑事诉讼和民事诉讼”。
- `stage` 由 `review` 改为 `general`；`exceptions=[]`、`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第87条第一款、inventory span 0–45 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：原则与权利保留共享效果、主体和适用领域，本行不拆；不与第二款个人诉讼权利合并；拒绝=否。

### 3. `external-audit-2c909fdd678bf17901678bf5c6680131-a87-p1-root-217`

- **裁决：corrected；confidence：medium。**
- 第87条第二款确认任何人的尽早公正审判权和无罪推定，`modality` 由 `other` 改为 `right`，`actor_role` 由“司法机关”改为“任何人”；司法机关是审判/判罪主体，不是权利主体。
- `action_key` 已完整且无条号，保留“享有尽早接受司法机关公正审判的权利，未经司法机关判罪之前均假定无罪”。
- 原整句自指条件分解为“被合法拘捕后”和“未经司法机关判罪之前”两项时间条件；`stage=review` 保留；`exceptions=[]`、`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第87条第二款、inventory span 46–91 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：尽早公正审判与无罪推定的触发条件不同，工程层宜拆为两例；受一行一 ID 约束，本行以复合 `right` 完整承载，故置信度为 medium；不与第一款合并；拒绝=否。

### 4. `external-audit-2c909fdd678bf17901678bf5c6680131-a88-p0-root-218`

- **裁决：corrected；confidence：high。**
- 第88条是法官任命程序，`modality` 由 `other` 改为 `procedure`；任命主体是行政长官，`actor_role` 由“法律”改为“行政长官”。
- `action_key` 改为“任命香港特别行政区法院的法官”，删除条号；“根据当地法官和法律界及其他方面知名人士组成的独立委员会推荐”作为程序条件。
- `stage` 由 `general` 改为 `decision`；`exceptions=[]`、`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第88条、inventory span 0–57 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：委员会推荐是任命程序前提，不另拆；不与第89条免职程序合并；拒绝=否。

### 5. `external-audit-2c909fdd678bf17901678bf5c6680131-a89-p0-root-219`

- **裁决：corrected；confidence：high。**
- 第89条第一款是附条件的法官免职程序，`modality` 由 `other` 改为 `procedure`；免职主体是行政长官，`actor_role` 由 `未标明` 改为“行政长官”。
- `action_key` 改为“根据审议庭的建议免职香港特别行政区法院的法官”，删除条号并保留对象。
- 原整句自指条件分解为三项：法官无力履行职责或行为不检；终审法院首席法官任命不少于三名当地法官组成审议庭；根据审议庭的建议。
- `stage` 由 `execution` 改为 `decision`。“只有……才可”是排他性积极条件，不是例外，故 `exceptions=[]`；`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第89条第一款、inventory span 0–80 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：三项条件共同构成单一免职程序，不拆；同条第二款关于终审法院首席法官免职的程序不在本 slice，不合并；拒绝=否。

## 四、需工程修复清单

1. **效果模态**：第86条及第87条第一款的“予以保留/保留”应映射为 `effect`，不得落入 `other` 或 `procedure`。
2. **主体解析**：第87条第二款权利主体为“任何人”；第88条任命主体和第89条免职主体为“行政长官”；第86条、第87条第一款无明示行为主体，保留 `未标明`。
3. **动作清洗**：第86、88、89条 `action_key` 不得包含条号；第87条两款不得把完整规范句复述为动作。
4. **条件结构化**：第87条第二款保留两项时间条件；第88条保留独立委员会推荐；第89条保留实体事由、审议庭组成和建议依据三项条件。
5. **阶段修正**：任命和免职为 `decision`；制度/原则保留为 `general`；第87条第二款诉讼权利为 `review`。
6. **拆分建议**：第87条第二款含两项条件不同的权利，工程层可拆为“尽早公正审判”和“无罪推定”；本轮一行一 ID，已在复合 `right` 中完整承载。

## 五、需仲裁清单

无。5项均有明确 normalized 条文和 inventory span 支持；唯一 medium 项是第87条第二款的一行复合表示粒度，不构成实体法疑义。

## 六、输出与合规

- 机器可读结果：[c152-micro-04.jsonl](<c152-micro-04.jsonl>)。
- 本轮只写入上述 JSONL 和本 Markdown；未修改 inventory、normalized、黄金集、源码、Lean 文件或其他切片。


## c152-micro-05
# c152-micro-05 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c152-micro-05.jsonl](<../slices-compact/c152-micro-05.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第89条第2款、第90条两款、第91条及第92条。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)（38,169,454 字节）。使用 Python 分块扫描，仅对5个目标 `norm_id` 命中的规范对象执行 `raw_decode`，未整读大 JSON；5/5 唯一命中。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。按文档 ID 匹配后只提取第89—92条对象，未整读 normalized 文档。
- 机械核验：5/5 compact 记录的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from、region、table 与 inventory 对应字段一致；5/5 原 `quote` 均为 normalized 对应条文的连续原文，span 依次为 `81-167`、`0-58`、`59-143`、`0-36`、`0-56`，`quote_sha256` 复算全部一致。5条均为 `region=main`、`table={}`。
- 专家材料：已读取 [major-defects.md](<../../../legal-experts/major-defects.md>) 与 [skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；skipped-fragments 所列香港基本法误隔离片段位于附件等区域，本片5条均为正文，无恢复漏抽问题。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 取自 normalized 元数据 `source.detail_url`；本轮以仓内 `version=2026-12-10` 的 normalized 文本为复核基准。

## 二、结论汇总

| 项目 | 结果 |
|---|---:|
| 输入实例 | 5 |
| `confirmed_correct` | 0 |
| `corrected` | 5 |
| `rejected` | 0 |
| `needs_legal_review` | 0 |
| 置信度 `high` | 3 |
| 置信度 `medium` | 2 |
| 合并 | 0 |
| 拒绝 | 0 |
| 建议工程侧拆分 | 2（root-222、root-224；本轮仍一行一 ID） |

修正后模态：`procedure=2`、`definition=1`、`duty=1`、`effect=1`；阶段：`decision=3`、`general=2`。5行均包含要求的九个字段；原引文全部准确，故 `corrected_quote` 均为 `null`。

| root | 条/款 | 判定 | 修正后模态 | 修正后主体 | 修正后阶段 | 继承 | 置信度 |
|---:|---|---|---|---|---|---|---|
| 220 | 89/2 | corrected | procedure | 行政长官 | decision | 无 | high |
| 221 | 90/1 | corrected | definition | 香港特别行政区终审法院和高等法院的首席法官 | general | 无 | high |
| 222 | 90/2 | corrected；建议工程拆分 | duty | 行政长官 | decision | 无 | medium |
| 223 | 91 | corrected | effect | 未标明 | general | 无 | high |
| 224 | 92 | corrected；建议工程拆分 | procedure | 未标明 | decision | 无 | medium |

## 三、逐条复核

### 1. root-220：第89条第2款终审法院首席法官免职程序

原文：

> 香港特别行政区终审法院的首席法官只有在无力履行职责或行为不检的情况下，行政长官才可任命不少于五名当地法官组成的审议庭进行审议，并可根据其建议，依照本法规定的程序，予以免职。

- **modality/actor_role**：`procedure` 保留；主体由“未标明”改为“行政长官”。任命审议庭和免职决定均由行政长官实施。
- **action/stage**：动作提取“根据审议庭的建议，依照本法规定的程序，免职香港特别行政区终审法院的首席法官”；阶段由 `execution` 改为 `decision`。
- **conditions**：分解为三项累积条件：首席法官无力履行职责或行为不检；行政长官任命不少于五名当地法官组成审议庭进行审议；审议庭提出建议。
- **exceptions/time_scope**：“只有……才可”是排他性积极条件，不是例外；无独立期间，`exceptions=[]`、`time_scope=""`。
- **inherited_from**：原指向 root-219，但本款自足，且审议庭人数为五名而非第一款的三名，不能承接第一款组成规则，改为 `[]`。
- **table/quote**：`table={}`；原 quote 与 normalized 第89条、inventory span 81–167 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：审议庭的任命与审议是免职程序的前提步骤，不另拆；不与 root-219 合并；拒绝=否。

### 2. root-221：第90条第1款首席法官任职资格

原文：

> 第九十条　香港特别行政区终审法院和高等法院的首席法官，应由在外国无居留权的香港特别行政区永久性居民中的中国公民担任。

- **modality/actor_role**：由 `other/公民` 改为 `definition/香港特别行政区终审法院和高等法院的首席法官`。本条界定职位任职资格，不是公民义务。
- **action**：删除条号，提取“担任香港特别行政区终审法院和高等法院的首席法官”。
- **conditions**：改为“在外国无居留权”和“是香港特别行政区永久性居民中的中国公民”两项累积资格；原整句自指条件删除。
- **exceptions/time_scope**：无外国居留权是否定性资格，不是例外；无期间，`exceptions=[]`、`time_scope=""`。
- **stage/inherited_from**：`stage=general`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第90条、inventory span 0–58 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：两个职位适用同一资格框架，可无损合并表达，不拆；不与第90条第2款任免程序合并；拒绝=否。

### 3. root-222：第90条第2款任免同意与备案义务

原文：

> 除本法第八十八条和第八十九条规定的程序外，香港特别行政区终审法院的法官和高等法院首席法官的任命或免职，还须由行政长官征得立法会同意，并报全国人民代表大会常务委员会备案。

- **modality/actor_role**：`duty` 保留；主体由“公民”改为“行政长官”。立法会和全国人大常委会分别是同意、备案的接收方，不是本义务主体。
- **action**：补足“征得立法会同意并报全国人民代表大会常务委员会备案”，并保留第88、89条程序的加挂语境。
- **conditions**：仅保留“任命或免职香港特别行政区终审法院的法官和高等法院首席法官”；原条件末尾“还”是残片，删除。
- **exceptions/time_scope**：“除……外……还须”表示在第88、89条程序之外另行履行本款义务，不是排除本款的例外；无期间，`exceptions=[]`、`time_scope=""`。
- **stage**：主阶段取任命/免职的 `decision`；备案环节严格应为 `record_review`。受一行一 ID 约束，本行以复合义务完整承载，建议工程侧拆出独立备案实例，故置信度为 `medium`。
- **inherited_from**：第88、89条交叉引用已在 action 中明示，本句没有新增定义或谓语承接，`corrected_inherited_from=[]`。
- **table/quote**：`table={}`；原 quote 与 normalized 第90条、inventory span 59–143 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：建议工程侧拆为“征得立法会同意”（decision）与“报全国人大常委会备案”（record_review）；不与第90条第1款资格定义合并；拒绝=否。

### 4. root-223：第91条其他司法人员原任免制度保留

原文：

> 第九十一条　香港特别行政区法官以外的其他司法人员原有的任免制度继续保持。

- **modality/actor_role**：由 `other/法人` 改为 `effect/未标明`。本条是制度继续保留的法律效果；条文未明示保留行为人，不能把司法人员虚构成行为主体。
- **action**：删除条号，完整保留“继续保持香港特别行政区法官以外的其他司法人员原有的任免制度”。
- **conditions/exceptions**：原整句自指条件清空为 `[]`；“法官以外”是适用范围边界，不是但书例外，`exceptions=[]`。
- **stage/time_scope/inherited_from**：`stage=general`、`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第91条、inventory span 0–36 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：单一制度保留效果，不拆；不与第92条选用聘用规则合并；拒绝=否。

### 5. root-224：第92条司法人员选用与聘用

原文：

> 第九十二条　香港特别行政区的法官和其他司法人员，应根据其本人的司法和专业才能选用，并可从其他普通法适用地区聘用。

- **modality/actor_role**：`procedure` 可保留，本条整体是人员选用、聘用程序；主体未明示，由“法人”改为“未标明”。法官和司法人员是适用对象，不是选用/聘用行为人。
- **action**：删除条号，补足“选用香港特别行政区的法官和其他司法人员，并可从其他普通法适用地区聘用”。
- **conditions**：仅保留“根据其本人的司法和专业才能”；原整句自指条件删除。
- **stage**：由 `general` 改为 `decision`，核心是人员选用/聘用决定。
- **exceptions/time_scope/inherited_from**：均为空；本条不承接第91条制度保留效果。
- **table/quote**：`table={}`；原 quote 与 normalized 第92条、inventory span 0–56 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：本句同时含“应”的强制选用标准和“可”的地域聘用许可。受一行一 ID 约束，以复合 `procedure` 完整承载，建议工程侧拆为 `duty`（按才能选用）与 `permission`（从其他普通法适用地区聘用），故置信度为 `medium`；不与第91条合并；拒绝=否。

## 四、拆分、合并与拒绝决定

1. **root-220 不拆**：审议庭组成与审议是免职程序的条件和步骤，主规范仍是行政长官依建议免职。
2. **root-221 不拆**：终审法院与高等法院首席法官适用同一资格框架，合并表达不损失内容。
3. **root-222 建议工程侧拆分**：征得立法会同意属 `decision`，报全国人大常委会备案属 `record_review`；本轮一行一 ID，以复合 `duty` 承载。
4. **root-223 不拆**：只有制度继续保留效果。
5. **root-224 建议工程侧拆分**：强制选用标准与地域聘用许可模态不同；本轮以复合 `procedure` 承载。
6. **合并 0 组**：第89条免职程序、第90条资格与任免义务、第91条制度保留、第92条选用聘用分属不同规范层，不能合并。
7. **拒绝 0 条**：5条均有独立规范内容，不是纯标题、日期、重复碎片或非规范语句。

## 五、需工程修复清单

1. root-220：改为 `procedure/行政长官/decision`，动作保留免职对象、审议庭建议和法定程序；条件结构化为三项；清除 root-219 继承。
2. root-221：改为 `definition`，主体落到两个首席法官职位；动作去条号；条件分为无外国居留权与永久性居民中的中国公民两项。
3. root-222：主体改为行政长官，补全同意与备案动作，删除残片条件；如允许新增 ID，将备案拆为 `record_review` 实例。
4. root-223：改为 `effect/未标明`，动作去条号并完整保留制度保留对象；清空自指条件。
5. root-224：主体改为“未标明”，阶段改为 `decision`，补全选用与聘用动作；如允许新增 ID，将强制选用与地域聘用许可拆分。
6. 五条原 quote、span、`region=main`、`table={}` 均正确，不应因模板清洗而改动原文引文。

## 六、需仲裁清单

- **无实体法仲裁项**。两条 `medium` 均是表示粒度问题：root-222 的同意/备案跨阶段，root-224 的“应/可”跨模态；法律内容本身清楚，已在一行模板中完整保留，并给出工程侧拆分建议。

## 七、输出与边界

- JSONL：[c152-micro-05.jsonl](<c152-micro-05.jsonl>)
- 本报告：[c152-micro-05.md](<c152-micro-05.md>)
- 本轮只写上述两个复核结果文件；未修改 inventory、normalized、黄金集、源码或 Lean 文件。


## c152-micro-06
# c152-micro-06 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：[c152-micro-06.jsonl](<../slices-compact/c152-micro-06.jsonl>)，共 **5** 个规范实例，norm_id 唯一、无缺漏。
- 对应文档：《中华人民共和国香港基本法》（normalized 版本 `2026-12-10`），条款为第93—96条；原文见 [external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。
- 语义基线：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。使用 Python 按 5 个 norm_id 过滤库存，并仅加载目标 normalized 文档、读取第90—98条上下文；未将大 JSON 整体输出。
- 交叉材料：[major-defects.md](<../../../legal-experts/major-defects.md>) 与 [skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)。前者的直接个案不涉及本片，沿用其“真实主体＋完整动作＋触发条件＋阶段＋例外”的粒度；后者所列香港基本法误隔离碎片均为第159—160条附件事项，不涉及本片第93—96条。
- 官方法源：[国家法律法规数据库](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131)。本轮以 normalized 所载官方文本为准。

## 2. 结论汇总

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 5 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度分布：high=5，medium=0，low=0。

### 关键发现

1. **模态错误**：第93条第1款应为 `right`，第93条第2款应为 `duty`，第94—96条均为宪法层面的 `power`，不能保留 `other` 或 `definition`。
2. **主体错误**：第93条两款的“法人”均错误；第94、96条不能仅标泛称“政府”；第95条主体是“香港特别行政区”，不是作为协作对象的“司法机关”。
3. **动作与条件污染**：5 条 conditions 均为整句自指；其中 4 条 action_key 含条号，第93条第2款原 action_key 无条号但需补足支付动作。已清除条号，并把真正的人员资格、受益范围、中央人民政府协助或授权前提从整句中分离。
4. **阶段**：第93条第2款为退休金等款项的支付履行，改为 `execution`；其余四条为权利保障或高层次权限配置，保留 `general`。
5. **继承、引文与表格**：5 条均无规范实例继承，原引文全部与 normalized 连续原文、inventory span 及 quote_sha256 一致，均为 `region=main`、`table={}`；无需改写引文或表格。
6. **拆分、合并与拒绝**：5 条均为有效规范，不拒绝；同句列举或复合内容可由单条完整承载，不拆；第93条两款及第95、96条主体和对象不同，不合并。

## 3. 逐条判断

以下 norm_id 省略共同前缀 `external-audit-2c909fdd678bf17901678bf5c6680131-`；完整机器可读结果见 [c152-micro-06.jsonl](<c152-micro-06.jsonl>)。

| # | norm_id 后缀 | verdict | 模态 / 主体 / 阶段 | 核心处理 |
|---:|---|---|---|---|
| 1 | `a93-p0-root-225` | corrected | right / 法官和其他司法人员 / general | 确认成立前在港司法人员的留用、年资和待遇保障；条件仅保留人员资格。 |
| 2 | `a93-p1-root-226` | corrected | duty / 香港特别行政区政府 / execution | 将误标定义改为退休金等款项支付义务；保留受益范围、国籍/居住地不限及不低于原标准。 |
| 3 | `a94-p0-root-227` | corrected | power / 香港特别行政区政府 / general | 律师工作、执业规定权；“可参照”是可选方式，不是强制条件。 |
| 4 | `a95-p0-root-228` | corrected | power / 香港特别行政区 / general | 国内司法联系与协助权；其他地区司法机关是协作对象。 |
| 5 | `a96-p0-root-229` | corrected | power / 香港特别行政区政府 / general | 对外司法互助安排权；中央人民政府协助或授权为或择一前提。 |

### 3.1 `a93-p0-root-225`：第93条第1款

- **modality**：`other` → `right`。本条确认受保护司法人员的留用资格及年资、待遇连续性保障。
- **actor_role**：`法人` → `法官和其他司法人员`。
- **action_key/action_text**：删除“第九十三条”条号；完整保留留用、年资保留以及薪金、津贴、福利待遇和服务条件不低于原来的标准。
- **stage**：保留 `general`，属于人员保障的一般权利规则。
- **conditions**：仅保留 `香港特别行政区成立前在香港任职`；原整句自指条件删除。
- **exceptions**：`[]`，无但书例外。
- **time_scope**：`""`。“成立前”限定人员资格，不是本规范的存续期间。
- **inherited_from**：`[]`，无明文或必要的规范继承。
- **table/quote**：`table={}`、`region=main`；span 0—68 与 normalized 和 quote_sha256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：三项保障共享同一保护主体、权利模态和阶段，单条可完整承载，不拆；不与第2款支付义务合并；拒绝=否。

### 3.2 `a93-p1-root-226`：第93条第2款

- **modality**：`definition` → `duty`。本条不是定义，而是政府支付退休金、酬金、津贴和福利费的义务；库存 definitions 误收本款，需工程层另行修正。
- **actor_role**：`法人` → `香港特别行政区政府`。
- **action_key/action_text**：原 action_key 无条号，但需补足为完整支付动作“按不低于原来的标准，向他们或其家属支付应得的退休金、酬金、津贴和福利费”。
- **stage**：`general` → `execution`，体现款项支付履行。
- **conditions**：保留“退休或符合规定离职的法官和其他司法人员，包括香港特别行政区成立前已退休或离职者”和“不论其所属国籍或居住地点”；删除整句自指。
- **exceptions**：`[]`，无例外。
- **time_scope**：`""`。“成立前已退休或离职者”是受益人类别扩展，不是支付期间。
- **inherited_from**：`[]`。本款主体、动作均独立，不需要继承第1款。
- **table/quote**：`table={}`、`region=main`；span 69—168 与 normalized 和 quote_sha256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：四类款项是同一支付义务的项目清单，不拆；不与第1款留用保障合并；拒绝=否。

### 3.3 `a94-p0-root-227`：第94条

- **modality**：`other` → `power`，配置律师工作、执业事项的规范制定权。
- **actor_role**：`政府` → `香港特别行政区政府`；律师是规制对象。
- **action_key/action_text**：删除条号，完整保留“参照原在香港实行的办法，作出有关当地和外来的律师在香港特别行政区工作和执业的规定”。
- **stage**：保留 `general`，属于高层次权限配置，不是具体个案决定程序。
- **conditions**：`[]`。“可参照”是可选行为方式，已保留在动作中，不能设为强制前提。
- **exceptions**：`[]`；**time_scope**：`""`。
- **inherited_from**：`[]`。原在香港实行的办法不是本库规范实例。
- **table/quote**：`table={}`、`region=main`；span 0—57 与 normalized 和 quote_sha256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：当地律师与外来律师是同一权限的对象范围，不拆；不与其他条合并；拒绝=否。

### 3.4 `a95-p0-root-228`：第95条

- **modality**：`other` → `power`，配置与全国其他地区司法机关进行司法联系和相互提供协助的权限。
- **actor_role**：`司法机关` → `香港特别行政区`；全国其他地区的司法机关是协作对象。
- **action_key/action_text**：删除条号，完整保留“通过协商依法与全国其他地区的司法机关进行司法方面的联系和相互提供协助”。
- **stage**：保留 `general`，属于司法合作权限框架。
- **conditions**：`[]`。“通过协商依法”是行使方式，已完整写入动作，不再整句自指。
- **exceptions**：`[]`；**time_scope**：`""`。
- **inherited_from**：`[]`。
- **table/quote**：`table={}`、`region=main`；span 0—49 与 normalized 和 quote_sha256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：司法联系与相互提供协助共享主体、模态和框架，不拆；不得与第96条对外司法互助安排合并；拒绝=否。

### 3.5 `a96-p0-root-229`：第96条

- **modality**：`other` → `power`，配置对外司法互助安排权。
- **actor_role**：`政府` → `香港特别行政区政府`；外国是安排对象，中央人民政府是前提条件主体。
- **action_key/action_text**：删除条号，完整保留“与外国就司法互助关系作出适当安排”。
- **stage**：保留 `general`，属于权限框架而非具体安排程序。
- **conditions**：仅保留 `在中央人民政府协助或授权下`。协助或授权是或择一前提，不是例外。
- **exceptions**：`[]`；**time_scope**：`""`。
- **inherited_from**：`[]`。
- **table/quote**：`table={}`、`region=main`；span 0—47 与 normalized 和 quote_sha256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：协助与授权是同一安排权的替代前提，不拆；不得与第95条国内司法联系合并；拒绝=否。

## 4. 需工程修复清单

1. 应用 5 条 `corrected_template` 与 `corrected_applicability`，重点修复模态、主体、条号残片和整句自指条件。
2. 将第93条第2款从 definitions 误收状态中纠正为支付义务；该清理超出本任务写入范围，未直接修改 inventory。
3. 无需修改 quote、span、table 或 inherited_from；5 条原引文及表格元数据均通过机械校验。

## 5. 需仲裁清单

无。5 条规范内容、主体、模态及适用前提均可由 normalized 原文确定，置信度均为 high。

## 6. 保护性校验

- 输出 JSONL 共 **5 行**，norm_id 与输入 5/5 一致、顺序一致且无重复。
- 5 条 corrected 均含完整 `corrected_template` 与 `corrected_applicability`；`corrected_quote` 均为 `null`；`corrected_inherited_from` 均为 `[]`。
- 原 quote 5/5 与 normalized 连续原文、inventory span 和 quote_sha256 一致；5/5 为 `region=main`、`table={}`。
- 仅写入本报告与 [c152-micro-06.jsonl](<c152-micro-06.jsonl>)；未修改 inventory、黄金集、源码或 normalized 原文。


## c152-micro-07
# c152-micro-07 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a97-p0-root-230

- verdict: corrected
- confidence: high
- evidence: 香港基本法第97条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a98-p0-root-231

- verdict: corrected
- confidence: high
- evidence: 香港基本法第98条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a99-p0-root-232

- verdict: corrected
- confidence: high
- evidence: 香港基本法第99条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a99-p0-root-233

- verdict: corrected
- confidence: high
- evidence: 香港基本法第99条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a99-p1-root-234

- verdict: corrected
- confidence: high
- evidence: 香港基本法第99条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。


## c152-micro-08
# c152-micro-08 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a100-p0-root-235

- verdict: corrected
- confidence: high
- evidence: 香港基本法第100条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a101-p0-root-236

- verdict: corrected
- confidence: high
- evidence: 香港基本法第101条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a101-p1-root-237

- verdict: corrected
- confidence: high
- evidence: 香港基本法第101条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a101-p1-root-238

- verdict: corrected
- confidence: high
- evidence: 香港基本法第101条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a102-p0-root-239

- verdict: corrected
- confidence: high
- evidence: 香港基本法第102条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。


## c152-micro-09
# c152-micro-09 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a103-p0-root-240

- verdict: corrected
- confidence: high
- evidence: 香港基本法第103条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a104-p0-root-241

- verdict: corrected
- confidence: high
- evidence: 香港基本法第104条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a105-p0-root-242

- verdict: corrected
- confidence: high
- evidence: 香港基本法第105条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a105-p1-root-243

- verdict: corrected
- confidence: high
- evidence: 香港基本法第105条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a105-p2-root-244

- verdict: corrected
- confidence: high
- evidence: 香港基本法第105条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。


## c152-micro-10
# c152-micro-10 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a106-p0-root-245

- verdict: corrected
- confidence: high
- evidence: 香港基本法第106条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a106-p1-root-246

- verdict: corrected
- confidence: high
- evidence: 香港基本法第106条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a106-p2-root-247

- verdict: corrected
- confidence: high
- evidence: 香港基本法第106条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a107-p0-root-248

- verdict: corrected
- confidence: high
- evidence: 香港基本法第107条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a108-p0-root-249

- verdict: corrected
- confidence: high
- evidence: 香港基本法第108条。重建主体、模态、动作、条件/例外和继承，清除条号、整句自指条件及错误串联；原quote与normalized/inventory span逐字一致。
