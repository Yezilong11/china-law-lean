# norm-c195 规范实例逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c195.jsonl](<../slices-compact/norm-c195.jsonl>) 全部 **100** 个规范实例。前99条为《放射性物品运输安全管理条例》第40—68条，第100条为《乡村医生从业管理条例》第1条。
- 原文依据：[放射性物品运输安全管理条例.json](<../../../../data/normalized/external-audit-ff8080816f3cbb3c016f40e063d508c7.json>)、[乡村医生从业管理条例.json](<../../../../data/normalized/external-audit-ff8080816f3cbb3c016f40e3cfa70969.json>)。100/100 输入引文与 normalized 对应偏移逐字一致，quote SHA-256 与 inventory 一致。
- 语义依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。100个 `norm_id` 唯一对应；模板、span、applicability、继承和 table 字段已逐项比对。两份文档的 `skipped_fragments` 均为0，全部实例为 `region=main`、`table={}`。
- 交叉核对：[major-defects.md](<../../../legal-experts/major-defects.md>)、[major-defects.json](<../../../legal-experts/major-defects.json>)、[skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../../legal-experts/skipped-fragments.json>)。两份报告未直接覆盖本片文档，但其揭示的“主体错标、动作残片、条件丢失、列表项未继承主干、法律效果泛化”同型问题在本片普遍存在。
- 官方文本来源：[国家法律法规数据库《放射性物品运输安全管理条例》](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40e063d508c7>)、[国家法律法规数据库《乡村医生从业管理条例》](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40e3cfa70969>)。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；处罚对象与处罚机关分离，列表分项继承主干，条号、序号、连接词和占位条件不构成动作。
- 本轮只写入本报告和 [norm-c195.jsonl](<norm-c195.jsonl>)，未修改 inventory、黄金集、源码、normalized 数据或 Lean 文件。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 100 | 100% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 97，medium 3，low 0**。100条均在至少一个实质字段上需要修正，故无 `confirmed_correct`；原引文100/100准确，所有 `corrected_quote` 均为 `null`。

修正后模态分布：duty 22、effect 1、liability 13、penalty 57、procedure 3、prohibition 3、purpose 1。

修正后阶段分布：execution 70、general 12、investigation 18。

## 三、主要缺陷与修正

1. **主体错位**：处罚实例常把“国务院”“公安机关”“省级人民政府”等处罚机关当作受影响主体；现已改为设计/制造/使用单位、托运人、承运人、道路运输行为人等。第40条资质条件主体改为申请单位，第45条改为监督检查人员，第44条改为被检查单位。
2. **模态泛化**：第46、52、54、56、57、59条的行政处置由 `procedure/other` 改为 `penalty`；第49条列表分项改为 `liability`；第68条施行日期改为 `effect`；乡村医生条例第1条保留 `purpose` 但主体改为未标明。
3. **动作残片**：清除“第四十九条”“第五十条”“一/二/三”等条号序号，去除混入动作的条件和主体；罚款动作保留法定幅度，责令改正、没收、吊证、退运、治安处罚、刑责分别表达。
4. **条件与后果混杂**：删除“下列”占位和整句自指条件；第41条第三句补回“向海关办理有关手续”，并继承第一类批准和第二三类备案两种证明文件语境；第62、64、65、66条的刑责条件均补回具体违法语境及“构成犯罪”。
5. **继承链错误**：第41条第二句不再错误继承第一句审查程序；第44条后续实例不再错误继承上一款机关清单；第49—56、62—63条列表分项直接继承本条主干，不再串联上一分项；第53条吊证仅继承第（三）至（五）项。
6. **时间范围**：第41条转致第35条第三款补入45个工作日；第53条许可证届满后、第54/56/57/59条限期届满后逾期罚款及第68条施行日期已结构化。

## 四、拆分、合并与拒绝决定

- **保留拆分**：第44条 `root-129/130` 的配合义务与禁止拒绝阻碍；第45条 `root-131/132` 的两人最低人数禁止与出示证件义务；第49条处分与刑责；第50/51/53/55条罚款与没收违法所得；第52/54/56/57/59条责令改正与逾期罚款；第62/64/65/66条行政、治安与刑事责任，均为不同模态或法律效果，不合并。
- **保留列表分项并继承主干**：第40条资质条件六项中的本片四项；第49条五项；第50条两项；第51条两项；第52条三项；第53条五项及吊证；第55条两项；第56条三项；第62条三项；第63条三项。分项不是纯结构噪声，均构成可适用规则。
- **无拒绝项**：本片没有纯标题、连接词或重复切分；所有保留实例均有独立规范价值或作为列表触发条件。
- **复合义务/后果处理**：受每行一个 `corrected_template` 的 schema 限制，第43条现场处置、第64条退运与处罚、第66条罚款/治安/刑责等复合规范由 `consequence` 完整保全，并在证据中提示下游可进一步拆分。
- **引文不扩展**：原引文均准确，跨句条件通过 `corrected_inherited_from` 和条件 `scope` 指向来源实例，无需改写 quote。

## 五、逐条结果

| # | norm_id | 判定 | 置信度 | 修正后模态/主体/动作 | 证据要点 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a40-p4-三-112` | corrected | high | duty / 申请放射性物品非营业性道路危险货物运输资质的单位 / 有具备辐射防护与安全防护知识的专业技术人员和经考试合格的驾驶人员 | 《放射性物品运输安全管理条例》第40条；inventory span 206-242，region=main、table={}。第40条资质申请条件分项，不是人员独立义务；主体应为申请单位，模态继承“应当具备”的duty，动作去除序号，条件补回申请资质语境。 |
| 2 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a40-p5-四-113` | corrected | high | duty / 申请放射性物品非营业性道路危险货物运输资质的单位 / 有符合放射性物品运输安全防护要求，并经检测合格的运输工具、设施和设备 | 《放射性物品运输安全管理条例》第40条；inventory span 243-281，region=main、table={}。第40条资质条件分项；运输工具、设施和设备是申请单位应具备的法定条件，不是“人员”规范，原other及整句自指条件均须修正。 |
| 3 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a40-p6-五-114` | corrected | high | duty / 申请放射性物品非营业性道路危险货物运输资质的单位 / 配备必要的防护用品和依法经定期检定合格的监测仪器 | 《放射性物品运输安全管理条例》第40条；inventory span 282-310，region=main、table={}。第40条资质条件分项；义务主体为申请单位，动作保留防护用品和监测仪器两项要求，并继承资质申请主干。 |
| 4 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a40-p7-六-115` | corrected | high | duty / 申请放射性物品非营业性道路危险货物运输资质的单位 / 有运输安全和辐射防护管理规章制度以及核与辐射事故应急措施 | 《放射性物品运输安全管理条例》第40条；inventory span 311-343，region=main、table={}。第40条最后一项资质条件；原条件“下列”无实质内容，应补申请资质语境，主体和模态分别修正为申请单位、duty。 |
| 5 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a40-p8-root-116` | corrected | high | duty / 国务院交通运输主管部门会同国务院核安全监管部门 / 制定放射性物品非营业性道路危险货物运输资质的具体条件 | 《放射性物品运输安全管理条例》第40条；inventory span 344-396，region=main、table={}。“由……会同……制定”是法定的规则制定职责，不是泛化other；主体应完整保留两个会同机关，动作仅保留制定对象。 |
| 6 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a41-p0-root-117` | corrected | high | duty / 托运人 / 编制放射性物品运输的核与辐射安全分析报告书，报国务院核安全监管部门审查批准 | 《放射性物品运输安全管理条例》第41条；inventory span 0-88，region=main、table={}。第41条首句主体明定为托运人，原未标明错误；条件只保留一类放射性物品跨境运输语境，不重复主体。 |
| 7 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a41-p0-root-118` | corrected | high | procedure / 国务院核安全监管部门 / 依照本条例第三十五条第三款的规定执行审查批准程序 | 《放射性物品运输安全管理条例》第41条；inventory span 88-113，region=main、table={}。审查批准主体是国务院核安全监管部门；本条转入第35条第三款，应同时继承第41条首句的跨境语境和第35条第三款的45个工作日审查程序。 |
| 8 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a41-p1-root-119` | corrected | high | duty / 托运人 / 编制放射性物品运输的辐射监测报告，报国务院核安全监管部门备案 | 《放射性物品运输安全管理条例》第41条；inventory span 114-192，region=main、table={}。第二类、第三类境外运输的备案义务主体是托运人；本句独立于第一类审查批准程序，原继承root-118属跨规则串联，应清空。 |
| 9 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a41-p2-root-120` | corrected | high | duty / 托运人、承运人或者其代理人 / 提交国务院核安全监管部门颁发的放射性物品运输的核与辐射安全分析报告批准书或者放射性物品运输的辐射监测报告备案证明 | 《放射性物品运输安全管理条例》第41条；inventory span 193-275，region=main、table={}。报关义务主体包括托运人、承运人或者其代理人；条件是向海关办理手续，证明文件按第一类、第二三类分别承接两项前句规则，不能仅继承第二、三类备案。 |
| 10 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a42-p0-root-121` | corrected | high | duty / 县级以上人民政府 / 包括放射性物品运输中可能发生的核与辐射事故应急响应的内容 | 《放射性物品运输安全管理条例》第42条；inventory span 0-61，region=main、table={}。应急预案内容义务主体是县级以上人民政府，不是泛称“组织”；条件保留编制突发环境事件应急预案的语境。 |
| 11 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a43-p0-root-122` | corrected | high | duty / 承运人、托运人 / 按照核与辐射事故应急响应指南的要求，做好事故应急工作，并立即报告事故发生地的县级以上人民政府环境保护主管部门 | 《放射性物品运输安全管理条例》第43条；inventory span 0-88，region=main、table={}。第43条首句明确承运人、托运人为义务主体；条件只保留事故发生语境，立即报告义务已完整进入动作。 |
| 12 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a43-p0-root-123` | corrected | high | duty / 接到报告的环境保护主管部门 / 立即派人赶赴现场，进行现场调查，采取有效措施控制事故影响，并及时向本级人民政府报告，通报同级公安、卫生、交通运输等有关主管部门 | 《放射性物品运输安全管理条例》第43条；inventory span 88-167，region=main、table={}。现场处置主体是接到报告的环境保护主管部门，不是泛称部门；条件补回接到事故报告，调查与应急阶段investigation成立。 |
| 13 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a43-p1-root-124` | corrected | high | duty / 接到报告的县级以上人民政府及其有关主管部门 / 按照应急预案做好应急工作，并按照国家突发事件分级报告的规定及时上报核与辐射事故信息 | 《放射性物品运输安全管理条例》第43条；inventory span 168-233，region=main、table={}。主体应为接到报告的县级以上人民政府及其有关主管部门；条件不应重复主体，调查上报阶段可保留。 |
| 14 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a43-p2-root-125` | corrected | high | duty / 未标明 / 遵守国家核应急的有关规定 | 《放射性物品运输安全管理条例》第43条；inventory span 234-271，region=main、table={}。本句未明示遵守主体，保留未标明而不臆造部门；条件去除残片“还”，阶段覆盖应急准备与响应，general比仅调查更完整。 |
| 15 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a44-p0-root-126` | corrected | high | duty / 国务院核安全监管部门和其他依法履行放射性物品运输安全监督管理职责的部门 / 依据各自职责对放射性物品运输安全实施监督检查 | 《放射性物品运输安全管理条例》第44条；inventory span 0-67，region=main、table={}。监督检查主体是国务院核安全监管部门和其他依法履行监督管理职责的部门，不是泛称国务院；主体已入actor_role，条件不再重复。 |
| 16 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a44-p1-root-127` | corrected | high | duty / 国务院核安全监管部门 / 将一类、二类、三类放射性物品运输容器的设计、制造情况和放射性物品运输情况通报设计、制造单位所在地和运输途经地的省、自治区、直辖市人民政府环境保护主管部门 | 《放射性物品运输安全管理条例》第44条；inventory span 68-166，region=main、table={}。通报主体仅为国务院核安全监管部门；原条件错抄上一款其他部门，应改为本句“已批准或者备案”的适用语境。 |
| 17 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a44-p1-root-128` | corrected | high | duty / 省、自治区、直辖市人民政府环境保护主管部门 / 加强对本行政区域放射性物品运输安全的监督检查和监督性监测 | 《放射性物品运输安全管理条例》第44条；inventory span 166-218，region=main、table={}。主体应为省级环境保护主管部门，不是人民政府本身；原条件错误继承root-126的机关清单，本句无另列触发条件。 |
| 18 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a44-p2-root-129` | corrected | high | duty / 被检查单位 / 予以配合，如实反映情况，提供必要的资料 | 《放射性物品运输安全管理条例》第44条；inventory span 219-254，region=main、table={}。配合义务主体是被检查单位；条件只保留接受监督检查语境，动作完整保留配合、反映情况、提供资料三项要求。 |
| 19 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a44-p2-root-130` | corrected | high | prohibition / 被检查单位 / 拒绝和阻碍监督检查 | 《放射性物品运输安全管理条例》第44条；inventory span 219-254，region=main、table={}。与root-129同引文但模态不同，禁止拒绝和阻碍监督检查应保留为独立实例；主体改为被检查单位，条件清理错误机关继承。 |
| 20 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a45-p0-root-131` | corrected | high | prohibition / 监督检查人员 / 少于2人进行监督检查 | 《放射性物品运输安全管理条例》第45条；inventory span 0-99，region=main、table={}。“不得少于2人”禁止的是监督检查人员少于两人执法；主体应为监督检查人员，动作补足“进行监督检查”，与出示证件义务保留拆分。 |
| 21 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a45-p0-root-132` | corrected | high | duty / 监督检查人员 / 出示有效的行政执法证件 | 《放射性物品运输安全管理条例》第45条；inventory span 0-99，region=main、table={}。出示证件义务主体是监督检查人员，不是国务院；条件保留有关部门开展监督检查的语境，investigation阶段正确。 |
| 22 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a45-p1-root-133` | corrected | high | duty / 国务院核安全监管部门和省、自治区、直辖市人民政府环境保护主管部门以及其他依法履行放射性物品运输安全监督管理职责的部门的工作人员 / 对监督检查中知悉的商业秘密保密 | 《放射性物品运输安全管理条例》第45条；inventory span 100-184，region=main、table={}。保密义务主体是有关部门的工作人员，不是国务院；义务模态应为duty，动作去除主体和“负有义务”的冗余表述。 |
| 23 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a46-p0-root-134` | corrected | medium | penalty / 一类放射性物品运输容器设计单位 / 被责令停止该型号运输容器的制造或者使用，并被撤销一类放射性物品运输容器设计批准书 | 《放射性物品运输安全管理条例》第46条；inventory span 0-91，region=main、table={}。本条是重大设计安全缺陷触发的行政处置，不是普通procedure；受影响主体为设计批准书持有单位，处罚机关写入consequence，主体推定置信度medium。 |
| 24 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a47-p0-root-135` | corrected | medium | duty / 国务院核安全监管部门和其他依法履行放射性物品运输安全监督管理职责的部门 / 责令限期整改 | 《放射性物品运输安全管理条例》第47条；inventory span 0-86，region=main、table={}。责令整改主体由本章监督检查条款推定为有权监督部门，不能标“国家”；两类违法情形以“或者”连接，保留在一个条件中。 |
| 25 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a47-p0-root-136` | corrected | medium | duty / 国务院核安全监管部门和其他依法履行放射性物品运输安全监督管理职责的部门 / 责令停止运输 | 《放射性物品运输安全管理条例》第47条；inventory span 86-126，region=main、table={}。停止运输命令与上一句同属监督机关职责；主体承接root-135，条件仅保留可能造成核与辐射危害的法定情形。 |
| 26 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a48-p0-root-137` | corrected | high | prohibition / 国务院核安全监管部门和省、自治区、直辖市人民政府环境保护主管部门以及其他依法履行放射性物品运输安全监督管理职责的部门 / 收取监测费用 | 《放射性物品运输安全管理条例》第48条；inventory span 0-89，region=main、table={}。不得收费主体是实施监测的国务院及省级有关部门，不是国务院；监测属监管活动，阶段由execution调整为investigation。 |
| 27 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a48-p1-root-138` | corrected | high | duty / 国务院核安全监管部门和省、自治区、直辖市人民政府环境保护主管部门以及其他依法履行放射性物品运输安全监督管理职责的部门 / 加强对监督管理人员辐射防护与安全防护知识的培训 | 《放射性物品运输安全管理条例》第48条；inventory span 90-175，region=main、table={}。培训义务主体是国务院核安全监管部门、省级环境保护主管部门及其他有权部门；原actor=国务院过窄，条件不应重复主体。 |
| 28 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a49-p0-root-139` | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 对直接负责的主管人员和其他直接责任人员依法给予处分 | 《放射性物品运输安全管理条例》第49条；inventory span 0-99，region=main、table={}。第49条主干是部门违法履职引发的人员处分和刑责，不是条号拼接动作；受影响主体为直接负责的主管人员和其他直接责任人员，部门违法行为作为条件，条件以本条列表消除“下列”占位。 |
| 29 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a49-p0-root-140` | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 依法追究刑事责任 | 《放射性物品运输安全管理条例》第49条；inventory span 99-132，region=main、table={}。刑责对象是直接负责的主管人员和其他直接责任人员；条件应同时具备部门所列违法行为和构成犯罪，并继承root-139，原条件自指刑责后果。 |
| 30 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a49-p1-一-141` | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 依法给予处分；构成犯罪的，依法追究刑事责任 | 《放射性物品运输安全管理条例》第49条；inventory span 133-160，region=main、table={}。本项是第49条处分与刑责的触发行为，不是独立procedure/other；受影响主体为直接负责的主管人员和其他直接责任人员，部门违法行为进入条件，动作保留法律责任并直接继承主干。 |
| 31 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a49-p2-二-142` | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 依法给予处分；构成犯罪的，依法追究刑事责任 | 《放射性物品运输安全管理条例》第49条；inventory span 161-194，region=main、table={}。本项是第49条处分与刑责的触发行为，不是独立procedure/other；受影响主体为直接负责的主管人员和其他直接责任人员，部门违法行为进入条件，动作保留法律责任并直接继承主干。 |
| 32 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a49-p3-三-143` | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 依法给予处分；构成犯罪的，依法追究刑事责任 | 《放射性物品运输安全管理条例》第49条；inventory span 195-222，region=main、table={}。本项是第49条处分与刑责的触发行为，不是独立procedure/other；受影响主体为直接负责的主管人员和其他直接责任人员，部门违法行为进入条件，动作保留法律责任并直接继承主干。 |
| 33 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a49-p4-四-144` | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 依法给予处分；构成犯罪的，依法追究刑事责任 | 《放射性物品运输安全管理条例》第49条；inventory span 223-248，region=main、table={}。本项是第49条处分与刑责的触发行为，不是独立procedure/other；受影响主体为直接负责的主管人员和其他直接责任人员，部门违法行为进入条件，动作保留法律责任并直接继承主干。 |
| 34 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a49-p5-五-145` | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 依法给予处分；构成犯罪的，依法追究刑事责任 | 《放射性物品运输安全管理条例》第49条；inventory span 249-269，region=main、table={}。本项是第49条处分与刑责的触发行为，不是独立procedure/other；受影响主体为直接负责的主管人员和其他直接责任人员，部门违法行为进入条件，动作保留法律责任并直接继承主干。 |
| 35 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a50-p0-root-146` | corrected | high | penalty / 放射性物品运输容器设计、制造单位 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第50条；inventory span 0-68，region=main、table={}。第50条罚款的受影响主体是设计、制造单位，不是国务院核安全监管部门；动作只保留罚款，条件以本条列表消除“下列”占位。 |
| 36 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a50-p0-root-147` | corrected | high | penalty / 放射性物品运输容器设计、制造单位 / 没收违法所得 | 《放射性物品运输安全管理条例》第50条；inventory span 68-82，region=main、table={}。没收违法所得是附条件制裁，不能把“有违法所得的，没收违法所得”整句同时写进动作和条件；须继承本条违法列表。 |
| 37 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a50-p1-一-148` | corrected | high | penalty / 放射性物品运输容器设计、制造单位 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第50条；inventory span 83-115，region=main、table={}。列表分项是罚款触发条件，不是other/procedure；主体为设计、制造单位，动作统一为法定罚款，条件保留本项违法行为，并继承主干和没收违法所得规则。 |
| 38 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a50-p2-二-149` | corrected | high | penalty / 放射性物品运输容器设计、制造单位 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第50条；inventory span 116-163，region=main、table={}。列表分项是罚款触发条件，不是other/procedure；主体为设计、制造单位，动作统一为法定罚款，条件保留本项违法行为，并继承主干和没收违法所得规则。 |
| 39 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a51-p0-root-150` | corrected | high | penalty / 放射性物品运输容器设计、制造单位 / 处5万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第51条；inventory span 0-67，region=main、table={}。第51条罚款的受影响主体是设计、制造单位，不是国务院核安全监管部门；动作只保留罚款，条件以本条列表消除“下列”占位。 |
| 40 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a51-p0-root-151` | corrected | high | penalty / 放射性物品运输容器设计、制造单位 / 没收违法所得 | 《放射性物品运输安全管理条例》第51条；inventory span 67-81，region=main、table={}。没收违法所得是附条件制裁，不能把“有违法所得的，没收违法所得”整句同时写进动作和条件；须继承本条违法列表。 |
| 41 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a51-p1-一-152` | corrected | high | penalty / 放射性物品运输容器设计、制造单位 / 处5万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第51条；inventory span 82-125，region=main、table={}。列表分项是罚款触发条件，不是other/procedure；主体为设计、制造单位，动作统一为法定罚款，条件保留本项违法行为，并继承主干和没收违法所得规则。 |
| 42 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a51-p2-二-153` | corrected | high | penalty / 放射性物品运输容器设计、制造单位 / 处5万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第51条；inventory span 126-153，region=main、table={}。列表分项是罚款触发条件，不是other/procedure；主体为设计、制造单位，动作统一为法定罚款，条件保留本项违法行为，并继承主干和没收违法所得规则。 |
| 43 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a52-p0-root-154` | corrected | high | penalty / 放射性物品运输容器设计单位 / 被责令限期改正 | 《放射性物品运输安全管理条例》第52条；inventory span 0-46，region=main、table={}。第52条是责任章的行政处置，不是一般procedure；受影响主体为设计单位，动作采用被动改正，条件以本条列表消除占位，阶段改为execution。 |
| 44 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a52-p0-root-155` | corrected | high | penalty / 放射性物品运输容器设计单位 / 处1万元以上5万元以下的罚款 | 《放射性物品运输安全管理条例》第52条；inventory span 46-68，region=main、table={}。逾期罚款主体是设计单位；条件须同时保留逾期不改正和本条所列违法，继承root-154，不再复制罚款后果为条件。 |
| 45 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a52-p1-一-156` | corrected | high | penalty / 放射性物品运输容器设计单位 / 被责令限期改正 | 《放射性物品运输安全管理条例》第52条；inventory span 69-101，region=main、table={}。本项是第52条责令改正及逾期罚款的触发条件；模态应为penalty，主体为设计单位，条件去除序号并保留本项违法行为，直接继承主干而不串联上一分项。 |
| 46 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a52-p2-二-157` | corrected | high | penalty / 放射性物品运输容器设计单位 / 被责令限期改正 | 《放射性物品运输安全管理条例》第52条；inventory span 102-137，region=main、table={}。本项是第52条责令改正及逾期罚款的触发条件；模态应为penalty，主体为设计单位，条件去除序号并保留本项违法行为，直接继承主干而不串联上一分项。 |
| 47 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a52-p3-三-158` | corrected | high | penalty / 放射性物品运输容器设计单位 / 被责令限期改正 | 《放射性物品运输安全管理条例》第52条；inventory span 138-184，region=main、table={}。本项是第52条责令改正及逾期罚款的触发条件；模态应为penalty，主体为设计单位，条件去除序号并保留本项违法行为，直接继承主干而不串联上一分项。 |
| 48 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a53-p0-root-159` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第53条；inventory span 0-66，region=main、table={}。第53条罚款对象是制造单位，不是国务院；动作仅保留罚款，条件以本条列表替代“下列”，consequence保全责令停止违法行为。 |
| 49 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a53-p0-root-160` | corrected | high | penalty / 放射性物品运输容器制造单位 / 没收违法所得 | 《放射性物品运输安全管理条例》第53条；inventory span 66-80，region=main、table={}。没收违法所得须以存在违法所得及本条违法列表为条件；主体为制造单位，原整句自指条件应拆解。 |
| 50 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a53-p1-一-161` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第53条；inventory span 81-111，region=main、table={}。本项是第53条罚款触发条件，不是other/procedure；主体为制造单位，动作统一为法定罚款，条件保留本项违法行为，并继承罚款与没收规则。 |
| 51 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a53-p2-二-162` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第53条；inventory span 112-159，region=main、table={}。本项是第53条罚款触发条件，不是other/procedure；主体为制造单位，动作统一为法定罚款，条件保留本项违法行为，并继承罚款与没收规则。 |
| 52 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a53-p3-三-163` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第53条；inventory span 160-194，region=main、table={}。本项是第53条罚款触发条件，不是other/procedure；主体为制造单位，动作统一为法定罚款，条件保留本项违法行为，并继承罚款与没收规则。 |
| 53 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a53-p4-四-164` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第53条；inventory span 195-233，region=main、table={}。本项是第53条罚款触发条件，不是other/procedure；主体为制造单位，动作统一为法定罚款，条件保留本项违法行为，并继承罚款与没收规则。 |
| 54 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a53-p5-五-165` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第53条；inventory span 234-270，region=main、table={}。本项是第53条罚款触发条件，不是other/procedure；主体为制造单位，动作统一为法定罚款，条件保留本项违法行为，并继承罚款与没收规则。 |
| 55 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a53-p6-root-166` | corrected | high | penalty / 放射性物品运输容器制造单位 / 吊销制造许可证 | 《放射性物品运输安全管理条例》第53条；inventory span 271-310，region=main、table={}。情节严重时吊销许可证是加重制裁，不是other；仅适用于第（三）至（五）项，条件保留择一关系和情节严重，继承三个实际触发分项，阶段改为execution。 |
| 56 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a54-p0-root-167` | corrected | high | penalty / 放射性物品运输容器制造单位 / 被责令限期改正 | 《放射性物品运输安全管理条例》第54条；inventory span 0-72，region=main、table={}。第54条是变更登记违法的行政处置，不是一般procedure；主体为一类容器制造单位，条件去除条号和处罚结果，动作保留被动改正。 |
| 57 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a54-p0-root-168` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处2万元的罚款 | 《放射性物品运输安全管理条例》第54条；inventory span 72-87，region=main、table={}。逾期不改正的罚款对象仍是制造单位；须继承root-167的变更登记违法条件，并补限期届满后的时间范围。 |
| 58 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a55-p0-root-169` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处5万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第55条；inventory span 0-64，region=main、table={}。第55条罚款对象是制造单位，不是国务院；条件以本条列表替代“下列”，动作和后果分离。 |
| 59 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a55-p0-root-170` | corrected | high | penalty / 放射性物品运输容器制造单位 / 没收违法所得 | 《放射性物品运输安全管理条例》第55条；inventory span 64-78，region=main、table={}。没收违法所得是附加制裁，条件为存在违法所得且实施本条所列行为；主体改为制造单位并继承root-169。 |
| 60 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a55-p1-一-171` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处5万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第55条；inventory span 79-131，region=main、table={}。首次制造前未备案是第55条罚款触发条件，不是独立程序；时点进入time_scope，动作保留罚款并继承主干与没收规则。 |
| 61 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a55-p2-二-172` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处5万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第55条；inventory span 132-171，region=main、table={}。交付未检或不合格容器是第55条第二项违法情形；模态由other改为penalty，阶段由service改为execution，并继承本条制裁。 |
| 62 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a56-p0-root-173` | corrected | high | penalty / 放射性物品运输容器制造单位 / 被责令限期改正 | 《放射性物品运输安全管理条例》第56条；inventory span 0-46，region=main、table={}。第56条是编码、备案违法的行政处置，不是一般procedure；主体为制造单位，条件以本条列表替代“下列”，阶段改为execution。 |
| 63 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a56-p0-root-174` | corrected | high | penalty / 放射性物品运输容器制造单位 / 处1万元以上5万元以下的罚款 | 《放射性物品运输安全管理条例》第56条；inventory span 46-68，region=main、table={}。逾期罚款主体是制造单位；条件须同时保留逾期不改正和本条所列违法，继承root-173并补时间范围。 |
| 64 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a56-p1-一-175` | corrected | high | penalty / 放射性物品运输容器制造单位 / 被责令限期改正 | 《放射性物品运输安全管理条例》第56条；inventory span 69-101，region=main、table={}。本项是第56条整改及逾期罚款的触发条件，不是独立procedure；主体为制造单位，条件去序号并保留本项违法行为，直接继承主干。 |
| 65 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a56-p2-二-176` | corrected | high | penalty / 放射性物品运输容器制造单位 / 被责令限期改正 | 《放射性物品运输安全管理条例》第56条；inventory span 102-147，region=main、table={}。本项是第56条整改及逾期罚款的触发条件，不是独立procedure；主体为制造单位，条件去序号并保留本项违法行为，直接继承主干。 |
| 66 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a56-p3-三-177` | corrected | high | penalty / 放射性物品运输容器制造单位 / 被责令限期改正 | 《放射性物品运输安全管理条例》第56条；inventory span 148-192，region=main、table={}。本项是第56条整改及逾期罚款的触发条件，不是独立procedure；主体为制造单位，条件去序号并保留本项违法行为，直接继承主干。 |
| 67 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a57-p0-root-178` | corrected | high | penalty / 放射性物品运输容器使用单位 / 被责令限期改正 | 《放射性物品运输安全管理条例》第57条；inventory span 0-89，region=main、table={}。第57条受影响主体是容器使用单位，不是国务院；两种违法情形以“或者”连接，行政处置阶段应为execution。 |
| 68 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a57-p0-root-179` | corrected | high | penalty / 放射性物品运输容器使用单位 / 处1万元以上5万元以下的罚款 | 《放射性物品运输安全管理条例》第57条；inventory span 89-111，region=main、table={}。逾期罚款主体仍是使用单位；条件补回root-178的安全性能评价或备案违法，并保留逾期不改正和限期届满时点。 |
| 69 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a58-p0-root-180` | corrected | high | penalty / 使用境外单位制造的一类放射性物品运输容器的单位 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第58条；inventory span 0-78，region=main、table={}。第58条首句罚款对象是使用境外一类容器的单位，不是国务院；条件只保留未取得使用批准书，动作去除条号与条件。 |
| 70 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a58-p1-root-181` | corrected | high | penalty / 使用境外单位制造的二类放射性物品运输容器的单位 / 处5万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第58条；inventory span 79-148，region=main、table={}。第二类境外容器未备案使用是独立罚款规则，主体为使用单位；不能继承第一类批准书规则，条件清理整句后果。 |
| 71 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a59-p0-root-182` | corrected | high | penalty / 托运人 / 被责令限期改正 | 《放射性物品运输安全管理条例》第59条；inventory span 0-73，region=main、table={}。第59条首句受影响主体是托运人，不是国务院；未编制四类文件是触发条件，行政处置阶段改为execution。 |
| 72 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a59-p0-root-183` | corrected | high | penalty / 托运人 / 处1万元以上5万元以下的罚款 | 《放射性物品运输安全管理条例》第59条；inventory span 73-95，region=main、table={}。逾期罚款主体是托运人；条件补回未编制文件违法并保留逾期不改正，继承root-182。 |
| 73 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a59-p1-root-184` | corrected | high | penalty / 托运人 / 被责令限期改正 | 《放射性物品运输安全管理条例》第59条；inventory span 96-170，region=main、table={}。第59条第二句主体是托运人，处罚机关是启运地省级环境保护主管部门；条件只保留未备案违法，后果保全责令改正与逾期罚款。 |
| 74 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a59-p1-root-185` | corrected | high | penalty / 托运人 / 处1万元以上5万元以下的罚款 | 《放射性物品运输安全管理条例》第59条；inventory span 170-192，region=main、table={}。逾期罚款对象仍是托运人，不是省级主管部门；须继承root-184的未备案违法并保留逾期条件。 |
| 75 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a60-p0-root-186` | corrected | high | penalty / 托运人或者承运人 / 被依法予以处罚 | 《放射性物品运输安全管理条例》第60条；inventory span 0-78，region=main、table={}。第60条是转致处罚规则，不是other；“法律、行政法规”是适用依据而非主体，受影响主体为托运人或者承运人，阶段为execution。 |
| 76 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a60-p1-root-187` | corrected | high | penalty / 邮寄人 / 被依法予以处罚 | 《放射性物品运输安全管理条例》第60条；inventory span 79-120，region=main、table={}。邮寄放射性物品的违法主体是邮寄人，不是“法律”；动作保留被动处罚，条件仅保留违法邮寄行为。 |
| 77 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a60-p1-root-188` | corrected | high | procedure / 海关 / 依照有关法律、行政法规的规定处理 | 《放射性物品运输安全管理条例》第60条；inventory span 120-157，region=main、table={}。处理主体是海关，不是“法律”；条件是邮寄进境物品中发现放射性物品，程序阶段为execution。 |
| 78 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a61-p0-root-189` | corrected | high | penalty / 托运人 / 处50万元以上100万元以下的罚款 | 《放射性物品运输安全管理条例》第61条；inventory span 0-82，region=main、table={}。第61条罚款对象是托运人，不是国务院；条件保留未取得批准书而托运一类物品，动作只保留罚款。 |
| 79 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a62-p0-root-190` | corrected | high | penalty / 通过道路运输放射性物品的行为人 / 处2万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第62条；inventory span 0-55，region=main、table={}。第62条罚款对象是道路运输行为人，不是公安机关；条件以本条列表替代“下列”，consequence保全责令改正、罚款和刑责。 |
| 80 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a62-p0-root-191` | corrected | high | liability / 通过道路运输放射性物品的行为人 / 依法追究刑事责任 | 《放射性物品运输安全管理条例》第62条；inventory span 55-70，region=main、table={}。刑责对象是实施本条所列行为且构成犯罪的行为人，不是公安机关；条件补回违法列表并继承root-190。 |
| 81 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a62-p1-一-192` | corrected | high | penalty / 通过道路运输放射性物品的行为人 / 处2万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第62条；inventory span 71-95，region=main、table={}。本项是第62条罚款触发条件，不是other/procedure；主体为道路运输行为人，动作统一为法定罚款，条件保留本项违法并继承主干与刑责规则。 |
| 82 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a62-p2-二-193` | corrected | high | penalty / 通过道路运输放射性物品的行为人 / 处2万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第62条；inventory span 96-130，region=main、table={}。本项是第62条罚款触发条件，不是other/procedure；主体为道路运输行为人，动作统一为法定罚款，条件保留本项违法并继承主干与刑责规则。 |
| 83 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a62-p3-三-194` | corrected | high | penalty / 通过道路运输放射性物品的行为人 / 处2万元以上10万元以下的罚款 | 《放射性物品运输安全管理条例》第62条；inventory span 131-158，region=main、table={}。本项是第62条罚款触发条件，不是other/procedure；主体为道路运输行为人，动作统一为法定罚款，条件保留本项违法并继承主干与刑责规则。 |
| 84 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a63-p0-root-195` | corrected | high | penalty / 托运人 / 处5万元以上20万元以下的罚款 | 《放射性物品运输安全管理条例》第63条；inventory span 0-69，region=main、table={}。第63条罚款对象是托运人，不是省级人民政府；条件以本条列表替代“下列”，动作与后果分离。 |
| 85 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a63-p1-一-196` | corrected | high | penalty / 托运人 / 处5万元以上20万元以下的罚款 | 《放射性物品运输安全管理条例》第63条；inventory span 70-102，region=main、table={}。本项是第63条罚款触发条件，不是other/procedure；主体为托运人，阶段统一为execution，条件去序号并继承主干。 |
| 86 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a63-p2-二-197` | corrected | high | penalty / 托运人 / 处5万元以上20万元以下的罚款 | 《放射性物品运输安全管理条例》第63条；inventory span 103-138，region=main、table={}。本项是第63条罚款触发条件，不是other/procedure；主体为托运人，阶段统一为execution，条件去序号并继承主干。 |
| 87 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a63-p3-三-198` | corrected | high | penalty / 托运人 / 处5万元以上20万元以下的罚款 | 《放射性物品运输安全管理条例》第63条；inventory span 139-154，region=main、table={}。本项是第63条罚款触发条件，不是other/procedure；主体为托运人，阶段统一为execution，条件去序号并继承主干。 |
| 88 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a64-p0-root-199` | corrected | high | penalty / 将境外放射性物品运抵中华人民共和国境内或者途经中华人民共和国境内运输的托运人 / 被责令退运该放射性物品并依法受到处罚 | 《放射性物品运输安全管理条例》第64条；inventory span 0-123，region=main、table={}。第64条是海关退运和处罚规则，不是一般procedure；“法律”不是主体，受影响主体为跨境托运人，未取得证明与跨境运输分别进入条件。 |
| 89 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a64-p0-root-200` | corrected | high | liability / 将境外放射性物品运抵中华人民共和国境内或者途经中华人民共和国境内运输的托运人 / 依法追究刑事责任 | 《放射性物品运输安全管理条例》第64条；inventory span 123-138，region=main、table={}。刑责对象是实施第64条违法跨境运输且构成犯罪的行为人，不是“法律”；条件补回无证明和跨境运输，继承root-199。 |
| 90 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a64-p0-root-201` | corrected | high | liability / 承运人 / 承担退运该放射性物品的责任，或者承担该放射性物品的处置费用 | 《放射性物品运输安全管理条例》第64条；inventory span 138-179，region=main、table={}。托运人不明时由承运人承担退运或处置费用，是责任分配规范，不是other；主体为承运人，条件仅保留托运人不明，并承接root-199的退运语境。 |
| 91 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a65-p0-root-202` | corrected | high | penalty / 违反本条例规定在放射性物品运输中造成核与辐射事故的行为人 / 处以罚款，罚款数额按照核与辐射事故造成的直接损失的20%计算 | 《放射性物品运输安全管理条例》第65条；inventory span 0-83，region=main、table={}。第65条罚款对象是违规造成事故的行为人，不是地方人民政府；动作保留20%计算基准，条件拆分违法与事故两项，consequence保全处罚机关和刑责。 |
| 92 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a65-p0-root-203` | corrected | high | liability / 违反本条例规定在放射性物品运输中造成核与辐射事故的行为人 / 依法追究刑事责任 | 《放射性物品运输安全管理条例》第65条；inventory span 83-98，region=main、table={}。刑责对象是违规造成核与辐射事故且构成犯罪的行为人，不是地方人民政府；条件补回违法事故语境并继承root-202。 |
| 93 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a65-p1-root-204` | corrected | high | penalty / 托运人、承运人 / 处5万元以上20万元以下的罚款 | 《放射性物品运输安全管理条例》第65条；inventory span 99-175，region=main、table={}。第65条第二款罚款对象是托运人、承运人，不是地方人民政府；条件保留未按指南应急和报告事故，动作仅保留罚款。 |
| 94 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a65-p2-root-205` | corrected | high | liability / 未标明 / 依法承担民事责任 | 《放射性物品运输安全管理条例》第65条；inventory span 176-200，region=main、table={}。本款是民事赔偿责任，法条未明示具体责任主体，保留未标明；条件只保留事故造成他人损害，阶段由行政执行改为general。 |
| 95 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a66-p0-root-206` | corrected | high | penalty / 拒绝、阻碍监督检查或者在接受监督检查时弄虚作假的行为人 / 处1万元以上2万元以下的罚款 | 《放射性物品运输安全管理条例》第66条；inventory span 0-97，region=main、table={}。第66条受影响主体是拒绝、阻碍检查或弄虚作假的行为人，不是国务院；动作只保留罚款，条件保留两类择一违法，consequence保全三类法律后果。 |
| 96 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a66-p0-root-207` | corrected | high | penalty / 拒绝、阻碍监督检查或者在接受监督检查时弄虚作假的行为人 / 受到治安管理处罚 | 《放射性物品运输安全管理条例》第66条；inventory span 97-125，region=main、table={}。治安管理处罚对象是实施本条违法行为的行为人，不是公安机关；须同时满足违法列表和构成违反治安管理行为，继承root-206。 |
| 97 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a66-p0-root-208` | corrected | high | liability / 拒绝、阻碍监督检查或者在接受监督检查时弄虚作假的行为人 / 依法追究刑事责任 | 《放射性物品运输安全管理条例》第66条；inventory span 125-140，region=main、table={}。刑责对象是实施本条违法行为且构成犯罪的行为人，不是公安机关；条件排除无关的治安处罚结果，仅保留违法列表与构成犯罪。 |
| 98 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a67-p0-root-209` | corrected | high | procedure / 未标明 / 依照《中华人民共和国放射性污染防治法》第六十条的规定执行军用放射性物品运输安全的监督管理 | 《放射性物品运输安全管理条例》第67条；inventory span 0-52，region=main、table={}。第67条是军用运输安全监督管理的转致程序，不是条号拼接动作；主体法条未明示，保留未标明，阶段体现监督管理为investigation。 |
| 99 | `external-audit-ff8080816f3cbb3c016f40e063d508c7-a68-p0-root-210` | corrected | high | effect / 未标明 / 本条例自2010年1月1日起施行 | 《放射性物品运输安全管理条例》第68条；inventory span 0-23，region=main、table={}。第68条是施行日期法律效果，不是other；动作去除条号，time_scope应为完整起始日而非拆分的年月日。 |
| 100 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a1-p0-root-1` | corrected | high | purpose / 未标明 / 根据《中华人民共和国执业医师法》的规定，制定本条例 | 《乡村医生从业管理条例》第1条；inventory span 0-97，region=main、table={}。第1条是立法目的和依据，不是乡村医生行为规范；actor应为未标明，立法目的与依据不构成适用条件，动作仅保留制定条例。 |

## 六、校验与限制

- JSONL 共100行，`norm_id` 与输入切片一一对应、顺序一致且无重复；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 100个 `corrected_template` 与 `corrected_applicability` 均完整；100个模板ID唯一；所有非空继承目标和条件 scope 均存在于 inventory，且无自引用。
- `corrected_quote` 全为 `null`；`exceptions` 均为空，因为本片无独立但书例外，择一条件保留在 `conditions` 中。
- 第46、47条存在依法条语境推定监督主体的情形，置信度标为 `medium`；其余字段可按文本确定。未对文档外条文或全库错误率作推断。
- 完整可执行修正以 [norm-c195.jsonl](<norm-c195.jsonl>) 为准。
