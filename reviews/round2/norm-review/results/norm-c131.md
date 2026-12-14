# norm-c131 规范实例复核报告

复核对象：`criminal-procedure-law-2012`（《中华人民共和国刑事诉讼法》2012年修正文本）第三十条至第五十四条，共 **100** 个规范实例。

## 一、复核范围、版本与证据

- 逐条比对 `reviews/round2/norm-review/slices-compact/norm-c131.jsonl`、`data/normalized/criminal-procedure-law-2012.json` 对应条文及 `data/semantic/inventory_v2.json` 的100条规范。
- normalized元数据：2012-03-14公布，2013-01-01施行，`official_status=已修改`。本报告复核的是该版本化语料，不把2012年文本当作现行有效文本的断言。
- 100/100条quote均为对应条文的逐字连续引文；100/100条span与inventory一致；无quote修正。
- 100条均为`region=main`，`table`均为空；本片不涉及 skipped-fragments 报告所涉附件、税率表或事故等级表。
- 官方文本链接取自normalized来源元数据：国家法律法规数据库（2026-12-11取得）。未使用二手来源或猜造URL。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 94 |
| rejected | 5 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 80 |
| medium | 20 |
| low | 0 |

修正字段分布（同一实例可涉及多个字段；仅统计corrected）：

| 字段 | 修正数 |
|---|---:|
| modality | 31 |
| actor_role | 69 |
| action_key | 70 |
| action_text | 65 |
| stage | 52 |
| conditions | 68 |
| exceptions | 2 |
| time_scope | 11 |
| priority | 17 |
| consequence | 0 |
| inherited_from | 34 |
| quote | 94 |
| table | 0 |

## 三、主要缺陷与工程修复清单

### P0：主体、动作与重复实例

1. **决定/义务主体错标**：回避决定主体应为同级人民检察院检察委员会；告知、转达、保密、排除证据等主体应分别落实到侦查机关、人民检察院、人民法院、看守所、辩护人、辩护律师或办案机关，不能以“人员”“国家”“法律”“个人”代替。
2. **action_key残片**：修复“及时安排会见至迟”“向他们收集与本案有关的材料也”“拒绝辩护人继续为他辩护也”等连接词/状语残片，并补全告知、调取、排除、举证责任等行为对象。
3. **拒绝5个告知义务内嵌权利实例**：`a33-p1-root-81/83/85`、`a44-p1-root-125/127`。这些实例把“告知……有权……”的内容另抽为right，既与同条实体权利重复，又错误地以告知时限为权利条件。

### P1：模态与阶段

- `other`泛化应分别改为definition、prohibition、duty或法律责任效果；尤其是第三十二条资格清单、第四十八条证据种类、第五十三条证明标准。
- “不能停止”“只能委托律师”“不被监听”“不能认定”应改为prohibition；“必须经过查证属实”“重证据、重调查研究”等应落到具体办案主体。
- 阶段修正：侦查期间权限/取证→investigation；告知、转达、安排会见、通知→service；申诉控告、审查起诉阅卷→review；回避决定、审判中拒绝辩护、裁判证明→decision；资格、定义、跨阶段权利→general。

### P1：条件、例外与继承

- 删除整句、主体短语、“下列”等伪条件；把三日、四十八小时、侦查期间、审查起诉起算点等分别放入conditions/time_scope。
- 修复跨句条件泄漏：`a33-p1-root-84/85`错用人民检察院条件，`a44-p1-root-126/127`错用人民检察院条件，`a53-p4-三-163`错用第（二）项条件。
- 第四十六条保密权的but句应写入`a46-p0-root-129.exceptions`，`a46-p0-root-130`作为例外义务保留。
- 列表成员应直接继承chapeau：第三十二条资格项→root-72；第四十八条证据种类→root-134；第五十三条证明标准项→root-160，不能逐项串联。
- 第四十五条转适用第三十二条，`a45-p0-root-128.inherited_from`应链接第三十二条6条规范；第三十七条第五款转适用第一款、第三款、第四款，应链接对应实例。

### P2：建议拆分或结构化

1. `a49-p0-root-144`应拆为“公诉案件由人民检察院承担举证责任”和“自诉案件由自诉人承担举证责任”两例；本报告暂以复合主体保留。
2. `a47-p0-root-132`宜拆为“及时审查”和“情况属实时通知纠正”两例；本报告暂保留复合动作，避免把“情况属实”错误设为审查义务前提。
3. `a42-p1-root-117/118/119`分别承担法律责任、异地侦查管辖、律师通知三项功能，工程上应保持三例并建立依赖。
4. `a37-p1-root-100/101`保留“及时安排会见”义务与“不得超过四十八小时”禁止两例；若建模体系要求单一义务，可合并并把时限放入time_scope。
5. `a53-p1-root-160`与三项分项宜采用“证明标准chapeau + 三个条件成员”的结构。

## 四、已确认正确

| 实例 | 依据 |
|---|---|
| `a52-p0-root-152` | 权力主体、调取证据动作、侦查取证阶段及空条件均与原文一致，quote逐字准确。 |

## 五、已拒绝清单

| 实例 | 原文 | 拒绝依据 |
|---|---|---|
| `a33-p1-root-81` | 侦查机关在第一次讯问犯罪嫌疑人或者对犯罪嫌疑人采取强制措施的时候，应当告知犯罪嫌疑人有权委托辩护人。 | 本实例把告知义务内容中的“有权委托辩护人”另抽为right，与root-77重复且错误地以第一次讯问或采取强制措施为权利条件；真正规范是root-80的告知义务。 |
| `a33-p1-root-83` | 人民检察院自收到移送审查起诉的案件材料之日起三日以内，应当告知犯罪嫌疑人有权委托辩护人。 | 本实例是root-82告知义务所引用权利的重复抽取；犯罪嫌疑人的委托权已由root-77独立规定，不能附加上人民检察院三日内告知的条件。 |
| `a33-p1-root-85` | 人民法院自受理案件之日起三日以内，应当告知被告人有权委托辩护人。 | 本实例把root-84告知义务中的权利内容重复抽出，并错误继承人民检察院条件；被告人的委托权已由root-79独立规定。 |
| `a44-p1-root-125` | 人民检察院自收到移送审查起诉的案件材料之日起三日以内，应当告知被害人及其法定代理人或者其近亲属、附带民事诉讼的当事人及其法定代理人有权委托诉讼代理人。 | 本实例把root-124告知义务中的“有权委托诉讼代理人”重复抽为right；真实权利已由root-122规定，不能附加上人民检察院三日内告知条件。 |
| `a44-p1-root-127` | 人民法院自受理自诉案件之日起三日以内，应当告知自诉人及其法定代理人、附带民事诉讼的当事人及其法定代理人有权委托诉讼代理人。 | 本实例把root-126告知义务中的权利内容重复抽出，并错误继承人民检察院条件；真实权利已由root-123规定。 |

## 六、需仲裁清单

| # | 争点 | 本轮暂定处理 | 备选 | 涉及实例 |
|---:|---|---|---|---|
| 1 | “由……决定”是procedure还是power/duty | procedure，actor为决定机关 | 若体系有competence字段，改为power/competence | a30-p0-root-66 |
| 2 | 第三十二条资格引导句及分项是definition还是permission | 引导句汇总为definition，分项逐项definition | 合并为一条资格定义，分项作sub-items | a32-p0-root-72至a32-p3-三-75 |
| 3 | “只能委托律师”是prohibition还是right限制 | prohibition，禁止委托非律师 | 保留right并在applicability中限制辩护人资格 | a33-p0-root-78 |
| 4 | 四十八小时上限是否独立成禁止规范 | 保留root-100义务与root-101禁止两例 | 合并为一例，时限仅放time_scope | a37-p1-root-100/101 |
| 5 | 第四十二条法律责任是other还是duty | other法律责任效果，actor为责任人 | duty，actor为有权追究的国家机关 | a42-p1-root-117、a51-p0-root-151、a52-p3-root-156 |
| 6 | 第四十七条审查与纠正是否拆分 | 暂保留复合动作，建议工程拆分 | 审查、纠正各一例 | a47-p0-root-132 |
| 7 | 第四十九条举证责任是否拆分 | 暂以复合主体保留，建议拆为两例 | 公诉、自诉各一例 | a49-p0-root-144 |
| 8 | 第五十三条证明标准是definition还是duty | definition chapeau + 三个definition成员 | duty + 三个conditions | a53-p1-root-160至a53-p4-三-163 |
| 9 | 第五十四条不能补正时排除如何放置 | 放入root-165.consequence | 另建排除规范并链接root-165 | a54-p0-root-165 |

以上均为建模粒度或字段归属争议，不构成需要外部法律仲裁的实体法疑问，因此`needs_legal_review=0`。置信度为medium的实例已在JSONL evidence中说明推断或结构选择。

## 七、与两份历史缺陷报告的交叉核对

- `major-defects.md/json`直接涉及劳动合同法与立法法，本片无直接重叠；但本片同样出现条件误继承、动作在连接词处截断、对象/主体倒置、`other`泛化和告知义务内嵌权利重复抽取，说明这些是系统性工程问题。
- `skipped-fragments.md/json`未列出刑事诉讼法；inventory中该文档无skipped_fragments，100条均为main且table为空。本片无需恢复附件或表格碎片。

## 八、逐条裁决索引

| # | norm_id | verdict | confidence | 关键依据 |
|---:|---|---|---|---|
| 1 | `criminal-procedure-law-2012-a30-p0-root-66` | corrected | medium | 决定主体是同级人民检察院检察委员会，不是被回避的公安机关负责人；本条是回避决定权限配置，action_key应保留决定行为与对象。 |
| 2 | `criminal-procedure-law-2012-a30-p1-root-67` | corrected | high | “不能停止”是禁止性规范，不是一般程序；主体是侦查人员，时间条件应单列，原条件重复整句。 |
| 3 | `criminal-procedure-law-2012-a30-p2-root-68` | corrected | high | 主体漏掉法定代理人，条件混入主体；action_text应补全为“申请复议一次”。 |
| 4 | `criminal-procedure-law-2012-a31-p0-root-69` | corrected | high | 这是回避规则的适用条款，主体是书记员、翻译人员和鉴定人；action_key残留条号，整句不应重复作为条件。 |
| 5 | `criminal-procedure-law-2012-a31-p1-root-70` | corrected | high | 主体不是泛称人员；原条件错误继承上一款关于书记员等的规定，本款仅以本章规定为法律依据。 |
| 6 | `criminal-procedure-law-2012-a32-p0-root-71` | corrected | high | 委托主体是犯罪嫌疑人、被告人；“除自己行使辩护权以外”不是独立适用条件。 |
| 7 | `criminal-procedure-law-2012-a32-p0-root-72` | corrected | medium | 本句是辩护人资格清单的引导句，具有“可以被委托”的规范内容；按定义保留并汇总三类人员，避免“下列”占位条件。 |
| 8 | `criminal-procedure-law-2012-a32-p1-一-73` | corrected | medium | 律师是辩护人资格清单成员，不是义务或许可动作；去掉序号，继承清单引导句而不是作为独立条件。 |
| 9 | `criminal-procedure-law-2012-a32-p2-二-74` | corrected | medium | 该分项定义一类可被委托的辩护人；原action_key残留序号，条件重复成员本身，且不应继承第（一）项。 |
| 10 | `criminal-procedure-law-2012-a32-p3-三-75` | corrected | high | 该分项是资格定义；actor不是监护人，条件不应重复成员本身，应继承清单引导句。 |
| 11 | `criminal-procedure-law-2012-a32-p4-root-76` | corrected | high | 禁止主体是正在被执行刑罚或者被剥夺、限制人身自由的人，不是监护人；资格禁止适用于全部诉讼阶段，stage不应为execution。 |
| 12 | `criminal-procedure-law-2012-a33-p0-root-77` | corrected | high | 主体是犯罪嫌疑人；原conditions遗漏权利起算点，stage不是刑罚执行。 |
| 13 | `criminal-procedure-law-2012-a33-p0-root-78` | corrected | medium | “只能委托律师”是对委托范围的限制，宜建模为禁止委托非律师；主体是犯罪嫌疑人，阶段为侦查。 |
| 14 | `criminal-procedure-law-2012-a33-p0-root-79` | corrected | high | 主体是被告人；原条件错误继承“侦查期间只能委托律师”，该句独立规定随时委托权。 |
| 15 | `criminal-procedure-law-2012-a33-p1-root-80` | corrected | high | 义务主体是侦查机关；action_key漏掉“有权委托辩护人”，inherited_from含自引用应删除。 |
| 16 | `criminal-procedure-law-2012-a33-p1-root-81` | rejected | high | 本实例把告知义务内容中的“有权委托辩护人”另抽为right，与root-77重复且错误地以第一次讯问或采取强制措施为权利条件；真正规范是root-80的告知义务。 |
| 17 | `criminal-procedure-law-2012-a33-p1-root-82` | corrected | high | 义务主体和三日时限正确，但action_key未完整表达告知内容；告知行为阶段宜为service。 |
| 18 | `criminal-procedure-law-2012-a33-p1-root-83` | rejected | high | 本实例是root-82告知义务所引用权利的重复抽取；犯罪嫌疑人的委托权已由root-77独立规定，不能附加上人民检察院三日内告知的条件。 |
| 19 | `criminal-procedure-law-2012-a33-p1-root-84` | corrected | high | 原条件错误沿用人民检察院收到审查起诉材料的三日，应改为人民法院受理案件之日起三日；action_key补全告知内容。 |
| 20 | `criminal-procedure-law-2012-a33-p1-root-85` | rejected | high | 本实例把root-84告知义务中的权利内容重复抽出，并错误继承人民检察院条件；被告人的委托权已由root-79独立规定。 |
| 21 | `criminal-procedure-law-2012-a33-p1-root-86` | corrected | high | 主体正确，但条件末尾混入义务主体，action_key未明确转达对象；转达行为属service。 |
| 22 | `criminal-procedure-law-2012-a33-p2-root-87` | corrected | high | 许可主体是监护人、近亲属，不是办案机关；条件应仅保留“在押”。 |
| 23 | `criminal-procedure-law-2012-a33-p3-root-88` | corrected | high | 义务主体是辩护人，不是办理案件的机关；action_key补全接受委托后的告知义务。 |
| 24 | `criminal-procedure-law-2012-a34-p0-root-89` | corrected | high | 申请主体是犯罪嫌疑人、被告人本人及其近亲属；条件不应混入主体。 |
| 25 | `criminal-procedure-law-2012-a34-p0-root-90` | corrected | high | 义务主体是法律援助机构，不是“法律”；条件应仅保留符合法律援助条件。 |
| 26 | `criminal-procedure-law-2012-a34-p1-root-91` | corrected | high | 主体和动作正确；条件应拆分身份状况与未委托辩护人两项，并删除条件中的义务主体。 |
| 27 | `criminal-procedure-law-2012-a34-p2-root-92` | corrected | high | 条件应拆分可能判处无期徒刑、死刑与未委托辩护人，并删除条件中的义务主体。 |
| 28 | `criminal-procedure-law-2012-a35-p0-root-93` | corrected | high | 这是辩护人的职责义务，主体是辩护人；action_key残留条号，整句职责不应重复作为条件，stage不是特定审查阶段。 |
| 29 | `criminal-procedure-law-2012-a36-p0-root-94` | corrected | high | 主体是辩护律师；侦查期间权限的阶段应为investigation，不是general。 |
| 30 | `criminal-procedure-law-2012-a36-p0-root-95` | corrected | high | 本分项继承“辩护律师在侦查期间可以”的模态和条件；原other及未标明主体错误。 |
| 31 | `criminal-procedure-law-2012-a36-p0-root-96` | corrected | high | 本分项是侦查期间辩护律师的权限，不是执行阶段义务；应继承清单引导句root-94。 |
| 32 | `criminal-procedure-law-2012-a36-p0-root-97` | corrected | high | 主体是辩护律师，原条件误把动作本身作为条件；应继承侦查期间权限引导句。 |
| 33 | `criminal-procedure-law-2012-a37-p0-root-98` | corrected | high | 许可主体是辩护律师，不是未标明；本项跨阶段适用，general可保留。 |
| 34 | `criminal-procedure-law-2012-a37-p0-root-99` | corrected | high | 许可主体是其他辩护人，不是人民检察院；条件应仅为法院、检察院许可，并继承同条会见通信规则。 |
| 35 | `criminal-procedure-law-2012-a37-p1-root-100` | corrected | high | 义务主体是看守所；action_key原为止于“至迟”的残片，条件不应混入主体。 |
| 36 | `criminal-procedure-law-2012-a37-p1-root-101` | corrected | medium | 保留“不得超过四十八小时”的禁止规范，但主体应为看守所，动作应明确为超过时限安排会见；与root-100共享条件。 |
| 37 | `criminal-procedure-law-2012-a37-p2-root-102` | corrected | high | 义务主体是辩护律师，不是国家；动作应明确会见须经侦查机关许可，条件保留三类案件与侦查期间。 |
| 38 | `criminal-procedure-law-2012-a37-p2-root-103` | corrected | high | 主体是侦查机关；“上述案件”应具体化为三类案件及侦查期间会见情形，通知行为属service。 |
| 39 | `criminal-procedure-law-2012-a37-p3-root-104` | corrected | high | 许可主体是辩护律师，不是国家；会见场景条件正确。 |
| 40 | `criminal-procedure-law-2012-a37-p3-root-105` | corrected | high | 主体是辩护律师；必须保留“自案件移送审查起诉之日起”的起算条件，阶段应为review而非service。 |
| 41 | `criminal-procedure-law-2012-a37-p3-root-106` | corrected | medium | “不被监听”是禁止规范，禁止主体是可能实施监听的有关机关及其工作人员，不是国家或辩护律师。 |
| 42 | `criminal-procedure-law-2012-a37-p4-root-107` | corrected | medium | 主体是辩护律师；本条是会见通信规则的转适用，应保留被监视居住条件并链接第一款、第三款、第四款的具体规范。 |
| 43 | `criminal-procedure-law-2012-a38-p0-root-108` | corrected | high | 许可主体是辩护律师，不是人民检察院；原conditions遗漏审查起诉起算点。 |
| 44 | `criminal-procedure-law-2012-a38-p0-root-109` | corrected | high | 主体是其他辩护人；应保留许可条件和同条审查起诉起算点，并继承root-108的阅卷规则。 |
| 45 | `criminal-procedure-law-2012-a39-p0-root-110` | corrected | high | 权利主体是辩护人，不是人民检察院；action_key补全调取证据对象。 |
| 46 | `criminal-procedure-law-2012-a40-p0-root-111` | corrected | high | 义务主体是辩护人；动作补全告知对象，证据告知发生于侦查证据活动阶段。 |
| 47 | `criminal-procedure-law-2012-a41-p0-root-112` | corrected | high | 许可主体是辩护律师；原action_key以“也”结尾，是连接词残片。 |
| 48 | `criminal-procedure-law-2012-a41-p0-root-113` | corrected | high | 主体是辩护律师，不是个人；本项与root-112共享句首同意条件，动作完整。 |
| 49 | `criminal-procedure-law-2012-a41-p1-root-114` | corrected | high | 许可主体是辩护律师；两项同意或许可条件应并列保留，actor不是人民法院。 |
| 50 | `criminal-procedure-law-2012-a42-p0-root-115` | corrected | high | 禁止主体是辩护人或者其他任何人；删除自引用，禁止适用于整个刑事诉讼而非仅review。 |
| 51 | `criminal-procedure-law-2012-a42-p0-root-116` | corrected | high | 禁止主体是辩护人或者其他任何人；与root-115共享主体，阶段应为general。 |
| 52 | `criminal-procedure-law-2012-a42-p1-root-117` | corrected | medium | 这是违反禁止规范的法律责任效果，不是可由“未标明”主体执行的普通义务；动作应补全追究对象。 |
| 53 | `criminal-procedure-law-2012-a42-p1-root-118` | corrected | high | 义务主体是原承办案件侦查机关以外的侦查机关，不是法律；条件应同时保留违反前款与辩护人涉嫌犯罪。 |
| 54 | `criminal-procedure-law-2012-a42-p1-root-119` | corrected | medium | 承前句，通知义务由办理辩护人涉嫌犯罪案件的侦查机关履行；actor不是法律，阶段为service。 |
| 55 | `criminal-procedure-law-2012-a43-p0-root-120` | corrected | high | 许可主体是被告人；删除自引用，action_key去掉尾部“也”，阶段为审判决定程序。 |
| 56 | `criminal-procedure-law-2012-a43-p0-root-121` | corrected | high | 许可主体是被告人；与root-120共享审判过程中条件，动作完整。 |
| 57 | `criminal-procedure-law-2012-a44-p0-root-122` | corrected | high | 权利主体不是泛称当事人；应保留公诉案件和审查起诉起算点。 |
| 58 | `criminal-procedure-law-2012-a44-p0-root-123` | corrected | high | 主体不是泛称当事人；条件应明确自诉案件，time_scope为随时。 |
| 59 | `criminal-procedure-law-2012-a44-p1-root-124` | corrected | high | 主体正确，action_key补全告知内容；告知义务阶段为service。 |
| 60 | `criminal-procedure-law-2012-a44-p1-root-125` | rejected | high | 本实例把root-124告知义务中的“有权委托诉讼代理人”重复抽为right；真实权利已由root-122规定，不能附加上人民检察院三日内告知条件。 |
| 61 | `criminal-procedure-law-2012-a44-p1-root-126` | corrected | high | 原条件错误沿用人民检察院审查起诉材料，应改为人民法院受理自诉案件之日起三日；action_key补全告知内容。 |
| 62 | `criminal-procedure-law-2012-a44-p1-root-127` | rejected | high | 本实例把root-126告知义务中的权利内容重复抽出，并错误继承人民检察院条件；真实权利已由root-123规定。 |
| 63 | `criminal-procedure-law-2012-a45-p0-root-128` | corrected | medium | 这是委托诉讼代理人对第三十二条的转适用；action_key去条号，inherited_from应链接第三十二条的委托与资格规范。 |
| 64 | `criminal-procedure-law-2012-a46-p0-root-129` | corrected | high | 权利主体是辩护律师；but句构成保密权的例外，应写入exceptions而非仅孤立为另一实例。 |
| 65 | `criminal-procedure-law-2012-a46-p0-root-130` | corrected | high | 义务主体是辩护律师，不是国家；条件去掉“但是”，本句是保密权的例外并应priority=exception。 |
| 66 | `criminal-procedure-law-2012-a47-p0-root-131` | corrected | high | 权利主体是辩护人、诉讼代理人，不是被申诉的工作人员；条件保留阻碍诉讼权利事实。 |
| 67 | `criminal-procedure-law-2012-a47-p0-root-132` | corrected | medium | 条件应是收到申诉控告，而不是root-131的实体主张；审查与纠正宜拆分为两个工程实例，本行暂保留复合动作。 |
| 68 | `criminal-procedure-law-2012-a48-p0-root-133` | corrected | high | 这是证据定义，不是许可；action_key完整，conditions为空。 |
| 69 | `criminal-procedure-law-2012-a48-p1-root-134` | corrected | high | 这是证据种类目录定义；action_key不应止于“证据包括”，应汇总八类证据。 |
| 70 | `criminal-procedure-law-2012-a48-p2-一-135` | corrected | high | 证据种类成员是定义，不是other；去掉序号，继承目录定义。 |
| 71 | `criminal-procedure-law-2012-a48-p3-二-136` | corrected | high | 证据种类成员是定义；不应继承第（一）项，阶段为general。 |
| 72 | `criminal-procedure-law-2012-a48-p4-三-137` | corrected | high | 证据种类成员是定义；去掉序号并直接继承目录定义。 |
| 73 | `criminal-procedure-law-2012-a48-p5-四-138` | corrected | high | 证据种类成员是定义，stage不是pre_decision；去掉序号并直接继承目录定义。 |
| 74 | `criminal-procedure-law-2012-a48-p6-五-139` | corrected | high | 证据种类成员是定义，stage不是pre_decision；去掉序号并直接继承目录定义。 |
| 75 | `criminal-procedure-law-2012-a48-p7-六-140` | corrected | high | 证据种类成员是定义，stage不是pre_decision；去掉序号并直接继承目录定义。 |
| 76 | `criminal-procedure-law-2012-a48-p8-七-141` | corrected | high | 证据种类成员是定义，stage不是investigation；去掉序号并直接继承目录定义。 |
| 77 | `criminal-procedure-law-2012-a48-p9-八-142` | corrected | high | 证据种类成员是定义，stage不是investigation；去掉序号并直接继承目录定义。 |
| 78 | `criminal-procedure-law-2012-a48-p10-root-143` | corrected | medium | “必须经过查证属实”是办案人员的证据审查义务；原inherited_from错误继承证据种类末项，阶段宜general。 |
| 79 | `criminal-procedure-law-2012-a49-p0-root-144` | corrected | medium | 本条分配两种举证责任，工程上应拆为公诉由检察院承担、自诉由自诉人承担两例；本行暂以复合主体保留，去条号并删除整句重复条件。 |
| 80 | `criminal-procedure-law-2012-a50-p0-root-145` | corrected | high | 主体不是泛称人员；收集证据阶段应为investigation，动作完整。 |
| 81 | `criminal-procedure-law-2012-a50-p0-root-146` | corrected | high | 禁止主体是审判、检察、侦查人员；动作补全“或者”，阶段为investigation。 |
| 82 | `criminal-procedure-law-2012-a50-p0-root-147` | corrected | high | 禁止主体是审判、检察、侦查人员，不是泛称人员；阶段为investigation。 |
| 83 | `criminal-procedure-law-2012-a50-p0-root-148` | corrected | high | 义务主体是办案人员；action_key去掉“除特殊情况外”残片，该但书属于下一项吸收协助调查的权限。 |
| 84 | `criminal-procedure-law-2012-a50-p0-root-149` | corrected | medium | 许可主体是办案人员，不是公民；特殊情况是吸收协助调查的例外，并与root-148共享主体。 |
| 85 | `criminal-procedure-law-2012-a51-p0-root-150` | corrected | high | 义务主体包括公安机关、人民检察院和人民法院，不能仅标公安机关；动作补全三类法律文书。 |
| 86 | `criminal-procedure-law-2012-a51-p0-root-151` | corrected | medium | 这是故意隐瞒事实的责任效果，主体是责任人员；暂按other法律责任建模，而不是由公安机关承担追究义务。 |
| 87 | `criminal-procedure-law-2012-a52-p0-root-152` | confirmed_correct | high | 权力主体、调取证据动作、侦查取证阶段及空条件均与原文一致，quote逐字准确。 |
| 88 | `criminal-procedure-law-2012-a52-p0-root-153` | corrected | high | 义务主体是有关单位和个人，不能仅标个人；与root-152的取证权力对应。 |
| 89 | `criminal-procedure-law-2012-a52-p1-root-154` | corrected | medium | 可以使用证据的主体是刑事诉讼办案机关，不是行政机关；条件应保留证据来源与刑事诉讼场景。 |
| 90 | `criminal-procedure-law-2012-a52-p2-root-155` | corrected | high | 保密主体宜界定为接触证据的有关单位和个人；动作补全保密对象，阶段为证据处理而非review。 |
| 91 | `criminal-procedure-law-2012-a52-p3-root-156` | corrected | high | 这是任何一方伪造、隐匿、毁灭证据的法律责任效果，主体是实施者；不是由“个人”承担普遍义务。 |
| 92 | `criminal-procedure-law-2012-a53-p0-root-157` | corrected | medium | 这是办案机关的裁判证据原则；去条号，阶段为decision，原整句不应重复作为条件。 |
| 93 | `criminal-procedure-law-2012-a53-p0-root-158` | corrected | high | “不能认定”是禁止规范，不是other；条件单列，阶段为decision。 |
| 94 | `criminal-procedure-law-2012-a53-p0-root-159` | corrected | high | 许可主体是办案人员；两项认定条件应并列，阶段为decision而非investigation。 |
| 95 | `criminal-procedure-law-2012-a53-p1-root-160` | corrected | medium | 本句定义“证据确实、充分”的法定标准，不是普通义务；条件错误继承“没有被告人供述”，应汇总三项标准。 |
| 96 | `criminal-procedure-law-2012-a53-p2-一-161` | corrected | high | 这是证明标准的一项条件，宜按定义成员保留；去序号，不把成员本身重复写入conditions。 |
| 97 | `criminal-procedure-law-2012-a53-p3-二-162` | corrected | high | 这是证明标准成员；去序号并直接继承root-160，不应串联第（一）项。 |
| 98 | `criminal-procedure-law-2012-a53-p4-三-163` | corrected | high | 这是证明标准成员；原条件错误继承第（二）项，应直接继承root-160。 |
| 99 | `criminal-procedure-law-2012-a54-p0-root-164` | corrected | high | 非法证据排除义务主体是办案机关；action_key补全排除对象，条件准确。 |
| 100 | `criminal-procedure-law-2012-a54-p0-root-165` | corrected | medium | 本句是独立的物证、书证补正义务，不应继承root-164；同段后句“不能补正或合理解释则排除”应作为后果保留。 |

## 九、完整性自检

- 输出JSONL共100行，norm_id与输入100/100一一对应且无重复。
- corrected行均提供完整template与applicability；confirmed_correct/rejected行的对应修正字段为null。
- corrected_quote全部为null，因为100条原文引文均逐字准确。
- 所有official_url均为normalized元数据中的国家法律法规数据库链接。
- 未修改inventory、黄金集、源码或其他报告。
