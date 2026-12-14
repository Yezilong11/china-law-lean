# 民事诉讼法规范实例复核：norm-c058

## 一、范围、依据与口径

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c058.jsonl` 全部 **100** 个实例，覆盖《中华人民共和国民事诉讼法》（2021）第244—275条，尾号748—847。
- 原文核对：逐条比对 `data/normalized/civil-procedure-law-2021.json` 第244—275条；100/100原引文均为对应条文连续原文。
- inventory核对：逐条读取 `data/semantic/inventory_v2.json` 对应100条norm；100/100的template、applicability、span与compact切片一致。inventory中本法 `skipped_fragments=[]`。
- 交叉资料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两项major分别针对劳动合同法赔偿责任和立法法第111条备案审查，本片无直接重叠；但本片重复出现对象/法源冒充主体、连接词残片、条件污染、模态误判和错误继承，按“主体＋触发条件＋动作/法律效果＋阶段＋例外”逐条重建。
- 碎片情况：本片100条均为 `region=main`、`table={}`，不涉及附件三、税率表、事故等级表或表格碎片恢复。第263、264条情形清单是正文条件清单，按清单合并处理；第274条八种送达方式是实体权限/程序清单，保留主干并逐项建模。
- 官方法源：[国家法律法规数据库《中华人民共和国民事诉讼法》（2021）](https://flk.npc.gov.cn/detail?id=ff8081817ed766ea017ee6ab99ad1cbc)。本轮以仓内官方来源快照为准，未另行联网改写原文。
- 判定口径：同句多主体动作优先拆分；同span重复抽取拒绝；纯条件清单成员拒绝并并入主干；独立但书义务保留为exception优先规则；schema只能给一条corrected_template时在本行保留主要规则，其余列入工程缺口。
- 只写本报告及 `norm-c058.jsonl`，未修改inventory、黄金集、源码、normalized原文或Lean文件。

## 二、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 86 | 86% |
| rejected | 14 | 14% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 92 |
| medium | 8 |
| low | 0 |

- 原引文100/100准确；12条因同句拆分或清单合并而扩展/收窄 `corrected_quote`，其余为null。
- 本片无 `confirmed_correct`：即便模态、主体或阶段正确的实例，也普遍存在主体残留、动作整句复述、条件污染、自继承或清单不完整等实质字段问题。
- 无 `needs_legal_review`；medium表示隐含主体、程序效果主体或管辖/兜底送达建模口径需首席复核，不是实体法疑义。

### corrected行纠正后模态分布

| modality | 数量 |
|---|---:|
| duty | 37 |
| permission | 22 |
| procedure | 12 |
| right | 5 |
| effect | 5 |
| definition | 4 |
| prohibition | 1 |

### corrected行纠正后阶段分布

| stage | 数量 |
|---|---:|
| execution | 54 |
| service | 12 |
| review | 9 |
| decision | 8 |
| general | 3 |

## 三、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 同句拆分 | `a245-p0-root-750` | 本行保留对方当事人申请执行权限；受申请法院应当执行另拆。 |
| 同句拆分 | `a249-p1-root-765/766` | 765保留法院裁定、通知义务；766改为有关单位办理义务。 |
| 同句拆分 | `a250-p1-root-770/771` | 770保留法院裁定、通知义务；771改为银行等单位办理义务。 |
| 同句拆分 | `a256-p0-root-790`、`a256-p1-root-791` | 本行分别保留执行员交付和单位转交；被交付人签收另拆。 |
| 同句拆分 | `a258-p0-root-804/805` | 804保留法院发通知权限；805改为有关单位办理义务。 |
| 重复抽取拒绝 | `a249-p0-root-763/764` | 同span禁止规范，764误标duty，并入763。 |
| 重复抽取拒绝 | `a250-p0-root-767/768` | 同span权利规范，768误标duty，并入767。 |
| 重复抽取拒绝 | `a251-p0-root-772/773` | 同span权利规范，773误标duty，并入772。 |
| 条件清单合并 | `a263-p0-root-812`及`813—817` | 812扩展为完整五项中止情形；五个清单成员拒绝独立成例。 |
| 条件清单合并 | `a264-p0-root-819`及`820—825` | 819扩展为完整六项终结情形；六个清单成员拒绝独立成例。 |
| 方式清单双层建模 | `a274-p0-root-837`及`838—845` | 837扩展完整八种方式；各项作为具体权限/兜底程序保留并继承837。 |

## 四、主要工程修复清单

| 字段/问题 | 典型实例与修复 |
|---|---|
| modality | other改为definition/effect/duty/procedure；禁止误判改为执行处置程序；送达方式项由procedure/right统一为permission。 |
| actor_role | 清除“法律”“国家”等伪主体；补全执行员、院长、被执行人、债权人、有关单位、外国当事人等真实主体。 |
| action_key | 去除条号、项号、整句复述和“也”“有关单位”等残片；补足对象、范围及法律效果。 |
| stage | 执行措施由service改execution；仲裁/诉讼启动、涉外审判、管辖改review；法律适用和期间口径归general/execution。 |
| conditions | 删除主体和动作残留；补全触发条件、清单条件、送达对象及程序前提。 |
| exceptions | 第250、251条保留生活必需费用/必需品但书义务并设priority=exception；第267条完整保留声明保留条款例外。 |
| time_scope | 第246条保留二年及三种起算点；第248、260、274、275条保留完整回溯期间、迟延期间、三个月和三十日起算点。 |
| inherited_from | 删除root-757自继承；纠正root-754误继承root-753；补全前款措施、清单主干、替代执行和送达方式依赖。 |
| quote | 12条扩展/收窄引文；全部通过对应normalized条文连续子串校验。 |

### 抽取缺口（不改变本片100行覆盖）

1. 第245条“受申请的人民法院应当执行”应新增法院执行义务实例。
2. 第252条“由在场人签名或者盖章”可另建在场人签名/盖章义务。
3. 第256条“由被交付人签收”应新增被交付人义务。
4. 第259条“费用由被执行人承担”宜另建费用负担效果实例。
5. 第269条“费用由当事人承担”宜另建费用负担效果实例。
6. 第274条邮寄送达的“视为送达”和公告送达的三个月视为送达可进一步拆为独立送达效果实例。

## 五、与两份历史缺陷报告的交叉核对

- **major-defects**：本片无劳动合同法赔偿责任或立法法第111条直接实例；但第249—251、256、258、261、274条再次出现同类问题，包括对象/法源作主体、条件清单被误当独立动作、连接词残片、条件污染、模态误判与错误继承。本稿按“主体—触发—动作/效果—阶段—例外”逐条重建。
- **skipped-fragments**：该报告统计的1,009个碎片不包含本片；本片全部为正文、table为空，无需恢复附件或表格规范。第263、264条为条件清单合并，第274条为送达方式清单，均不是skipped fragment。

## 六、逐条裁决索引

| 行 | norm_id | 条 | verdict | confidence | 纠正后模态/主体/动作/阶段 | 证据与理由 |
|---:|---|---:|---|---|---|---|
| 1 | civil-procedure-law-2021-a244-p10-root-748 | 244 | corrected | high | permission / 当事人 / 根据双方达成的书面仲裁协议重新申请仲裁 / review | 重新申请仲裁的权限成立；删除action_key尾词“也”，阶段应为启动仲裁/诉讼的review，条件去除主体残留。 |
| 2 | civil-procedure-law-2021-a244-p10-root-749 | 244 | corrected | high | permission / 当事人 / 向人民法院起诉 / review | 起诉权限成立；阶段应为review而非decision，条件仅保留裁决被裁定不予执行。 |
| 3 | civil-procedure-law-2021-a245-p0-root-750 | 245 | corrected | high | permission / 对方当事人 / 向有管辖权的人民法院申请执行 / execution | 本行保留对方当事人的执行申请权限并收窄引文；原action吞入“受申请的人民法院”，该法院的应当执行义务应另拆。 |
| 4 | civil-procedure-law-2021-a245-p1-root-751 | 245 | corrected | high | procedure / 人民法院 / 裁定不予执行，并将裁定书送达双方当事人和公证机关 / decision | 法院裁定不予执行并送达的程序规则成立；原action和conditions整句复述，应仅保留确有错误这一触发条件。 |
| 5 | civil-procedure-law-2021-a246-p0-root-752 | 246 | corrected | high | definition / 未标明 / 申请执行的期间为二年 / execution | 这是申请执行期间的定义，不是other；去除条号，且定义本身不应再作为条件复述。 |
| 6 | civil-procedure-law-2021-a246-p0-root-753 | 246 | corrected | high | procedure / 未标明 / 适用法律有关诉讼时效中止、中断的规定 / execution | 中止、中断转适用诉讼时效规定的程序规则成立；“法律”是规范来源不是行为主体，条件与动作应分离。 |
| 7 | civil-procedure-law-2021-a246-p1-root-754 | 246 | corrected | high | definition / 未标明 / 从法律文书规定履行期间的最后一日起计算 / execution | 期间起算定义应继承第246条二年期间root-752，而非中止/中断规则root-753；time_scope保留完整起算点。 |
| 8 | civil-procedure-law-2021-a246-p1-root-755 | 246 | corrected | high | definition / 未标明 / 从最后一期履行期限届满之日起计算 / execution | 分期履行的起算口径是定义；条件只保留分期履行，time_scope保留最后一期届满日。 |
| 9 | civil-procedure-law-2021-a246-p1-root-756 | 246 | corrected | high | definition / 未标明 / 从法律文书生效之日起计算 / execution | 未规定履行期间的起算口径是定义；条件与起算点应分离，并依赖二年期间规则root-752。 |
| 10 | civil-procedure-law-2021-a247-p0-root-757 | 247 | corrected | high | duty / 执行员 / 向被执行人发出执行通知 / service | 义务主体是执行员；补入接到申请执行书或移交执行书的条件，删除自继承。 |
| 11 | civil-procedure-law-2021-a247-p0-root-758 | 247 | corrected | high | permission / 执行员 / 立即采取强制执行措施 / execution | 立即采取强制执行措施是执行员的权限，阶段应为execution而非service，并继承同一触发语境root-757。 |
| 12 | civil-procedure-law-2021-a248-p0-root-759 | 248 | corrected | high | duty / 被执行人 / 报告当前以及收到执行通知之日前一年的财产情况 / execution | 报告义务主体是被执行人；“法律”不是主体，阶段为执行，time_scope应覆盖当前及通知日前一年。 |
| 13 | civil-procedure-law-2021-a248-p0-root-760 | 248 | corrected | high | permission / 人民法院 / 根据情节轻重对被执行人或者其法定代理人、有关单位的主要负责人或者直接责任人员予以罚款、拘留 / execution | 罚款、拘留权限成立；条件删除法院残留，并继承财产报告义务root-759。 |
| 14 | civil-procedure-law-2021-a249-p0-root-761 | 249 | corrected | high | right / 人民法院 / 向有关单位查询被执行人的存款、债券、股票、基金份额等财产情况 / execution | 查询权主体和动作正确；阶段应为execution，条件删除法院主体残留。 |
| 15 | civil-procedure-law-2021-a249-p0-root-762 | 249 | corrected | high | right / 人民法院 / 根据不同情形扣押、冻结、划拨、变价被执行人的财产 / execution | 扣押、冻结、划拨、变价权正确；条件删除法院残留，并继承同段执行措施语境root-761。 |
| 16 | civil-procedure-law-2021-a249-p0-root-763 | 249 | corrected | high | prohibition / 人民法院 / 超出被执行人应当履行义务的范围 / execution | 禁止超出义务范围成立；原action截断为“超出被执行人”，应补完整范围，并依赖两类执行措施权限。 |
| 17 | civil-procedure-law-2021-a249-p0-root-764 | 249 | rejected | high | 拒绝独立实例 | 与root-763同span、同一条“不得超出”禁止规范；root-764把同一禁止又标为duty且动作仅“履行义务的范围”，属重复抽取，并入root-763。 |
| 18 | civil-procedure-law-2021-a249-p1-root-765 | 249 | corrected | high | duty / 人民法院 / 作出裁定，并发出协助执行通知书 / decision | 本行保留法院作出裁定、发出通知书的义务并收窄引文；有关单位办理另由root-766承载，条件改为法院决定采取措施。 |
| 19 | civil-procedure-law-2021-a249-p1-root-766 | 249 | corrected | high | duty / 有关单位 / 办理 / execution | “必须办理”的义务主体是有关单位而非人民法院；补入收到协助执行通知书条件，继承root-765并收窄引文。 |
| 20 | civil-procedure-law-2021-a250-p0-root-767 | 250 | corrected | high | right / 人民法院 / 扣留、提取被执行人应当履行义务部分的收入 / execution | 扣留、提取收入权正确；阶段应为execution，动作补足“应当履行义务部分的收入”，条件删除法院残留。 |
| 21 | civil-procedure-law-2021-a250-p0-root-768 | 250 | rejected | high | 拒绝独立实例 | 与root-767同span、同一“有权扣留、提取”规范；root-768把权利误标为duty且动作仅“履行义务部分的收入”，并入root-767。 |
| 22 | civil-procedure-law-2021-a250-p0-root-769 | 250 | corrected | high | duty / 人民法院 / 保留被执行人及其所扶养家属的生活必需费用 / execution | 这是扣留、提取收入规则的生活必需费用保留义务，应作为exception优先项继承root-767，而非无优先级的普通义务。 |
| 23 | civil-procedure-law-2021-a250-p1-root-770 | 250 | corrected | high | duty / 人民法院 / 作出裁定，并发出协助执行通知书 / decision | 本行保留法院裁定、通知义务并收窄引文；有关单位的必须办理另由root-771承载。 |
| 24 | civil-procedure-law-2021-a250-p1-root-771 | 250 | corrected | high | duty / 被执行人所在单位、银行、信用合作社和其他有储蓄业务的单位 / 办理 / execution | 办理义务主体是被执行人所在单位、银行、信用合作社和其他有储蓄业务的单位，不是人民法院；补通知条件并继承root-770。 |
| 25 | civil-procedure-law-2021-a251-p0-root-772 | 251 | corrected | high | right / 人民法院 / 查封、扣押、冻结、拍卖、变卖被执行人应当履行义务部分的财产 / execution | 执行措施权正确；阶段应为execution，动作补足财产范围，条件删除法院残留。 |
| 26 | civil-procedure-law-2021-a251-p0-root-773 | 251 | rejected | high | 拒绝独立实例 | 与root-772同span、同一“有权查封、扣押、冻结、拍卖、变卖”规范；root-773把权利误标为duty且动作仅“履行义务部分的财产”，并入root-772。 |
| 27 | civil-procedure-law-2021-a251-p0-root-774 | 251 | corrected | high | duty / 人民法院 / 保留被执行人及其所扶养家属的生活必需品 / execution | 这是查封、扣押等措施的生活必需品保留义务，作为exception继承root-772，不能丢失其但书限制功能。 |
| 28 | civil-procedure-law-2021-a251-p1-root-775 | 251 | corrected | high | duty / 人民法院 / 作出裁定 / decision | 作出裁定义务正确；“前款措施”应具体化为第251条执行措施，并继承root-772。 |
| 29 | civil-procedure-law-2021-a252-p0-root-776 | 252 | corrected | high | duty / 人民法院 / 通知被执行人或者他的成年家属到场 / execution | 通知义务主体是法院；阶段为现场执行而非文书送达，条件拆分查封/扣押时与被执行人为公民。 |
| 30 | civil-procedure-law-2021-a252-p0-root-777 | 252 | corrected | high | duty / 人民法院 / 通知其法定代表人或者主要负责人到场 / execution | 义务主体是人民法院，不是作为被执行人的组织；补入查封、扣押语境并按被执行人类型分列条件。 |
| 31 | civil-procedure-law-2021-a252-p0-root-778 | 252 | corrected | medium | effect / 被通知到场的被执行人、成年家属、法定代表人或者主要负责人 / 不影响执行 / execution | 拒不到场不影响执行是程序效果，不是other；主体为两类被通知到场人员，条件删除动作复述并继承root-776/777。 |
| 32 | civil-procedure-law-2021-a252-p0-root-779 | 252 | corrected | high | duty / 被执行人的工作单位或者财产所在地的基层组织 / 派人参加 / execution | 义务主体应具体为被执行人的工作单位或财产所在地基层组织；条件去除主体残留并补查封、扣押语境。 |
| 33 | civil-procedure-law-2021-a252-p1-root-780 | 252 | corrected | high | duty / 执行员 / 造具清单，由在场人签名或者盖章后，交被执行人一份 / execution | 义务主体是执行员而非组织；条件仅保留查封、扣押财产语境，动作保留造清单、签名盖章、交付的连续程序。 |
| 34 | civil-procedure-law-2021-a252-p1-root-781 | 252 | corrected | high | permission / 执行员 / 将清单交给被执行人的成年家属一份 / execution | “也可以交”是执行员的交付方式权限，不是公民权限；删除条件尾词“也”，并继承root-780的清单程序。 |
| 35 | civil-procedure-law-2021-a253-p0-root-782 | 253 | corrected | high | permission / 执行员 / 指定被执行人负责保管 / execution | 指定保管权限主体是执行员；条件仅保留财产被查封，删除主体残留。 |
| 36 | civil-procedure-law-2021-a253-p0-root-783 | 253 | corrected | high | effect / 被执行人 / 承担损失 / execution | 过错造成损失由被执行人承担是法律效果，不是other；主体、触发条件与后果应分离，并继承保管语境root-782。 |
| 37 | civil-procedure-law-2021-a254-p0-root-784 | 254 | corrected | high | duty / 执行员 / 责令被执行人在指定期间履行法律文书确定的义务 / execution | 义务主体是执行员；条件仅保留财产被查封、扣押后，删除主体残留。 |
| 38 | civil-procedure-law-2021-a254-p0-root-785 | 254 | corrected | high | duty / 人民法院 / 拍卖被查封、扣押的财产 / execution | 拍卖义务正确；条件删除法院残留，并继承root-784的责令履行程序。 |
| 39 | civil-procedure-law-2021-a254-p0-root-786 | 254 | corrected | high | permission / 人民法院 / 委托有关单位变卖或者自行变卖 / execution | 变卖权限正确；条件删除法院残留，并作为root-785拍卖义务的替代权限。 |
| 40 | civil-procedure-law-2021-a254-p0-root-787 | 254 | corrected | medium | procedure / 人民法院 / 将国家禁止自由买卖的物品交有关单位按照国家规定的价格收购 / execution | 本条不是“国家禁止自由买卖”的独立禁止规范，而是特殊物品的执行处置程序；主体按上下文为法院，原条件错误继承拍卖/变卖前提。 |
| 41 | civil-procedure-law-2021-a255-p0-root-788 | 255 | corrected | high | right / 人民法院 / 发出搜查令，对被执行人及其住所或者财产隐匿地进行搜查 / execution | 搜查权正确；不履行义务与隐匿财产是并列必备条件，条件删除法院残留。 |
| 42 | civil-procedure-law-2021-a255-p1-root-789 | 255 | corrected | high | duty / 院长 / 签发搜查令 / decision | 签发搜查令是院长的义务/授权程序，不是other；条件具体化为采取搜查措施并继承root-788。 |
| 43 | civil-procedure-law-2021-a256-p0-root-790 | 256 | corrected | medium | procedure / 执行员 / 传唤双方当事人当面交付，或者转交 / execution | 本行保留执行员当面交付或转交的执行程序并收窄引文；被交付人签收应另拆，阶段为execution而非service。 |
| 44 | civil-procedure-law-2021-a256-p1-root-791 | 256 | corrected | high | duty / 有关单位 / 根据人民法院的协助执行通知书转交 / execution | 转交义务主体是有关单位；本行收窄引文，将被交付人签收另拆，阶段为execution并继承root-790。 |
| 45 | civil-procedure-law-2021-a256-p2-root-792 | 256 | corrected | high | procedure / 人民法院 / 通知有关公民交出财物或者票证 / execution | 这是法院通知公民交出的程序，不是以公民为行为主体的other；动作提取“通知”，并继承root-790。 |
| 46 | civil-procedure-law-2021-a256-p2-root-793 | 256 | corrected | high | duty / 人民法院 / 强制执行 / execution | 公民拒不交出时法院强制执行是后续执行义务；条件删除动作复述并继承root-792。 |
| 47 | civil-procedure-law-2021-a257-p0-root-794 | 257 | corrected | high | procedure / 院长 / 签发公告，责令被执行人在指定期间履行 / execution | 这是强制迁出/退出土地的公告与责令程序；主体是院长，动作去除条号和整句复述。 |
| 48 | civil-procedure-law-2021-a257-p0-root-795 | 257 | corrected | high | duty / 执行员 / 强制执行 / execution | 逾期不履行时由执行员强制执行是义务；主体不应未标明，条件仅保留逾期不履行并继承root-794。 |
| 49 | civil-procedure-law-2021-a257-p1-root-796 | 257 | corrected | high | duty / 人民法院 / 通知被执行人或者他的成年家属到场 / execution | 通知义务主体是法院而非公民；阶段为强制执行，条件拆分执行时与公民身份。 |
| 50 | civil-procedure-law-2021-a257-p1-root-797 | 257 | corrected | high | duty / 人民法院 / 通知其法定代表人或者主要负责人到场 / execution | 通知义务主体是法院而非组织；补入强制执行语境并按被执行人类型分列条件。 |
| 51 | civil-procedure-law-2021-a257-p1-root-798 | 257 | corrected | medium | effect / 被通知到场的被执行人、成年家属、法定代表人或者主要负责人 / 不影响执行 / execution | 拒不到场不影响执行是程序效果；主体为被通知人员，条件删除动作复述并继承root-796/797。 |
| 52 | civil-procedure-law-2021-a257-p1-root-799 | 257 | corrected | high | duty / 被执行人的工作单位或者房屋、土地所在地的基层组织 / 派人参加 / execution | 义务主体应具体为工作单位或房屋、土地所在地基层组织；条件去除主体残留并补强制执行语境。 |
| 53 | civil-procedure-law-2021-a257-p1-root-800 | 257 | corrected | high | duty / 执行员 / 将强制执行情况记入笔录，由在场人签名或者盖章 / execution | 义务主体是执行员；原条件错误继承root-799的基层组织派人参加，应回到强制执行时这一独立语境。 |
| 54 | civil-procedure-law-2021-a257-p2-root-801 | 257 | corrected | high | duty / 人民法院 / 派人运至指定处所，交给被执行人 / execution | 搬出财物的运送、交付是法院义务，不是other；条件与动作分离，动作去除整句复述。 |
| 55 | civil-procedure-law-2021-a257-p2-root-802 | 257 | corrected | high | permission / 人民法院 / 将财物交给被执行人的成年家属 / execution | 也可以交给成年家属是法院的替代交付权限，不是公民权限；删除条件尾词“也”并继承root-801。 |
| 56 | civil-procedure-law-2021-a257-p2-root-803 | 257 | corrected | high | effect / 被执行人 / 承担损失 / execution | 拒绝接收造成的损失由被执行人承担是法律效果；主体不应泛称公民，条件与后果分离并依赖两种交付方式。 |
| 57 | civil-procedure-law-2021-a258-p0-root-804 | 258 | corrected | high | permission / 人民法院 / 向有关单位发出协助执行通知书 / execution | 本行保留法院发出协助执行通知书的权限并收窄引文；阶段为execution，有关单位办理另由root-805承载。 |
| 58 | civil-procedure-law-2021-a258-p0-root-805 | 258 | corrected | high | duty / 有关单位 / 办理 / execution | 必须办理的义务主体是有关单位而非人民法院；补入协助执行通知书条件，继承root-804并收窄引文。 |
| 59 | civil-procedure-law-2021-a259-p0-root-806 | 259 | corrected | high | permission / 人民法院 / 强制执行或者委托有关单位或者其他人完成 / execution | 法院代为完成权限成立；阶段应为execution，动作删除费用后果，费用由被执行人承担放入consequence。 |
| 60 | civil-procedure-law-2021-a260-p0-root-807 | 260 | corrected | high | duty / 被执行人 / 加倍支付迟延履行期间的债务利息 / execution | 金钱债务迟延履行义务主体是被执行人而非法律；阶段为execution，time_scope保留迟延履行期间。 |
| 61 | civil-procedure-law-2021-a260-p0-root-808 | 260 | corrected | high | duty / 被执行人 / 支付迟延履行金 / execution | 其他义务迟延履行金义务主体是被执行人；阶段为execution并保留迟延履行期间。 |
| 62 | civil-procedure-law-2021-a261-p0-root-809 | 261 | corrected | high | duty / 被执行人 / 继续履行义务 / execution | 继续履行义务主体是被执行人而非人民法院；条件保留采取执行措施后与仍不能偿债两项。 |
| 63 | civil-procedure-law-2021-a261-p0-root-810 | 261 | corrected | high | permission / 债权人 / 随时请求人民法院执行 / execution | 请求执行权限主体是债权人而非人民法院；time_scope保留“随时”，条件去除动作复述。 |
| 64 | civil-procedure-law-2021-a262-p0-root-811 | 262 | corrected | high | permission / 人民法院 / 采取或者通知有关单位协助采取限制出境，在征信系统记录、通过媒体公布不履行义务信息以及法律规定的其他措施 / execution | 限制出境、征信记录、媒体公布等权限正确；阶段应为execution，条件删除法院残留。 |
| 65 | civil-procedure-law-2021-a263-p0-root-812 | 263 | corrected | high | duty / 人民法院 / 裁定中止执行 / decision | 中止执行义务正确，但原引文只有清单主干；扩展为完整五项情形，并将root-813至817并入，避免孤立other碎片。 |
| 66 | civil-procedure-law-2021-a263-p1-一-813 | 263 | rejected | high | 拒绝独立实例 | 仅第263条中止执行情形清单第一项，不是独立动作；已并入root-812的完整中止执行规则。 |
| 67 | civil-procedure-law-2021-a263-p2-二-814 | 263 | rejected | high | 拒绝独立实例 | 仅第263条中止执行情形清单第二项，不是独立动作；已并入root-812。 |
| 68 | civil-procedure-law-2021-a263-p3-三-815 | 263 | rejected | high | 拒绝独立实例 | 仅第263条中止执行情形清单第三项，不是独立动作；已并入root-812。 |
| 69 | civil-procedure-law-2021-a263-p4-四-816 | 263 | rejected | high | 拒绝独立实例 | 仅第263条中止执行情形清单第四项，不是独立动作；已并入root-812。 |
| 70 | civil-procedure-law-2021-a263-p5-五-817 | 263 | rejected | high | 拒绝独立实例 | 仅第263条中止执行情形清单第五项，不是独立动作；已并入root-812。 |
| 71 | civil-procedure-law-2021-a263-p6-root-818 | 263 | corrected | high | duty / 人民法院 / 恢复执行 / execution | 中止情形消失后恢复执行是法院义务，不是other；条件仅保留情形消失，并继承root-812。 |
| 72 | civil-procedure-law-2021-a264-p0-root-819 | 264 | corrected | high | duty / 人民法院 / 裁定终结执行 / decision | 终结执行虽未明写“应当”，结合执行程序为强制性的裁定职责；扩展完整六项情形并将root-820至825并入，原other和整句动作不准确。 |
| 73 | civil-procedure-law-2021-a264-p1-一-820 | 264 | rejected | high | 拒绝独立实例 | 仅第264条终结执行情形清单第一项，不是独立动作；已并入root-819完整规则。 |
| 74 | civil-procedure-law-2021-a264-p2-二-821 | 264 | rejected | high | 拒绝独立实例 | 仅第264条终结执行情形清单第二项，不是独立动作；已并入root-819。 |
| 75 | civil-procedure-law-2021-a264-p3-三-822 | 264 | rejected | high | 拒绝独立实例 | 仅第264条终结执行情形清单第三项，不是独立动作；已并入root-819。 |
| 76 | civil-procedure-law-2021-a264-p4-四-823 | 264 | rejected | high | 拒绝独立实例 | 仅第264条终结执行情形清单第四项，不是独立动作；已并入root-819。 |
| 77 | civil-procedure-law-2021-a264-p5-五-824 | 264 | rejected | high | 拒绝独立实例 | 仅第264条终结执行情形清单第五项，不是独立动作；已并入root-819。 |
| 78 | civil-procedure-law-2021-a264-p6-六-825 | 264 | rejected | high | 拒绝独立实例 | 仅第264条终结执行情形清单第六项，不是独立动作；已并入root-819。 |
| 79 | civil-procedure-law-2021-a265-p0-root-826 | 265 | corrected | medium | effect / 未标明 / 送达当事人后立即生效 / decision | 这是裁定送达后生效的法律效果，不是当事人程序；原文未明示效果主体，暂记未标明，并继承中止/终结裁定规则。 |
| 80 | civil-procedure-law-2021-a266-p0-root-827 | 266 | corrected | high | procedure / 未标明 / 适用本编规定 / general | 涉外民事诉讼适用本编的规定是法律适用程序；动作去除条号，条件删除动作复述，阶段为general。 |
| 81 | civil-procedure-law-2021-a266-p0-root-828 | 266 | corrected | high | procedure / 未标明 / 适用本法其他有关规定 / general | 本编缺位时适用本法其他规定的程序成立；条件仅保留本编没有规定，并继承root-827。 |
| 82 | civil-procedure-law-2021-a267-p0-root-829 | 267 | corrected | high | procedure / 未标明 / 适用该国际条约的规定 / general | 国际条约优先适用规则成立；动作和条件不得吞入但书，例外应完整保留，priority不应把基础规则本身改成exception。 |
| 83 | civil-procedure-law-2021-a268-p0-root-830 | 268 | corrected | high | duty / 人民法院 / 依照中华人民共和国有关法律和中华人民共和国缔结或者参加的国际条约的规定办理 / review | 办理义务主体按上下文为人民法院，不是享有特权的组织；条件保留涉外民事诉讼，阶段为review。 |
| 84 | civil-procedure-law-2021-a269-p0-root-831 | 269 | corrected | high | duty / 人民法院 / 使用中华人民共和国通用的语言、文字 / review | 法院使用通用语言文字义务正确；补入审理涉外民事案件条件，阶段应为review而非general。 |
| 85 | civil-procedure-law-2021-a269-p0-root-832 | 269 | corrected | high | permission / 人民法院 / 提供翻译 / review | 提供翻译的权限主体是人民法院而非当事人；动作只保留提供翻译，费用承担放入consequence，并继承root-831。 |
| 86 | civil-procedure-law-2021-a270-p0-root-833 | 270 | corrected | high | duty / 外国人、无国籍人、外国企业和组织 / 委托中华人民共和国的律师 / review | 必须委托中国律师的义务主体是外国人、无国籍人、外国企业和组织，不是人民法院；条件拆分起诉/应诉与需要律师代理。 |
| 87 | civil-procedure-law-2021-a271-p0-root-834 | 271 | corrected | high | duty / 在中华人民共和国领域内没有住所的外国人、无国籍人、外国企业和组织 / 经所在国公证机关证明，并经中华人民共和国驻该国使领馆认证，或者履行中华人民共和国与该所在国订立的有关条约中规定的证明手续 / review | 境外寄交授权委托书的证明/认证义务主体是上述外国主体；阶段为review，动作与“才具有效力”后果分离。 |
| 88 | civil-procedure-law-2021-a272-p0-root-835 | 272 | corrected | medium | procedure / 人民法院 / 由合同签订地、合同履行地、诉讼标的物所在地、可供扣押财产所在地、侵权行为地或者代表机构住所地人民法院管辖 / review | 这是涉外地域管辖配置，不是私人权限；主体为有管辖权的人民法院，阶段为review，条件拆分案件类型与选择性连接点。 |
| 89 | civil-procedure-law-2021-a273-p0-root-836 | 273 | corrected | medium | procedure / 中华人民共和国人民法院 / 行使管辖权 / review | 三类特定合同纠纷由中华人民共和国人民法院管辖是专属管辖程序；主体不是企业，动作去除条号整句复述，阶段为review。 |
| 90 | civil-procedure-law-2021-a274-p0-root-837 | 274 | corrected | high | permission / 人民法院 / 采用下列方式送达诉讼文书 / service | 法院对无住所当事人可选择送达方式的权限正确；原条件“下列”无效，扩展引文纳入八种方式，具体方式由root-838至845分别承载。 |
| 91 | civil-procedure-law-2021-a274-p1-一-838 | 274 | corrected | high | permission / 人民法院 / 依照受送达人所在国与中华人民共和国缔结或者共同参加的国际条约中规定的方式送达 / service | 国际条约方式送达是清单项权限，不是孤立procedure；动作去项号，条件补无住所当事人并继承root-837。 |
| 92 | civil-procedure-law-2021-a274-p2-二-839 | 274 | corrected | high | permission / 人民法院 / 通过外交途径送达 / service | 外交途径送达是清单项权限；动作去项号，条件补无住所当事人并继承root-837。 |
| 93 | civil-procedure-law-2021-a274-p3-三-840 | 274 | corrected | high | permission / 人民法院 / 委托中华人民共和国驻受送达人所在国的使领馆代为送达 / service | 使领馆代为送达权限正确；条件补无住所当事人和中国国籍，动作去项号并继承root-837。 |
| 94 | civil-procedure-law-2021-a274-p4-四-841 | 274 | corrected | high | permission / 人民法院 / 向受送达人委托的有权代其接受送达的诉讼代理人送达 / service | 向诉讼代理人送达是清单项权限，不是right；动作补完整对象，条件去除残片并继承root-837。 |
| 95 | civil-procedure-law-2021-a274-p5-五-842 | 274 | corrected | high | permission / 人民法院 / 向受送达人在中华人民共和国领域内设立的代表机构或者有权接受送达的分支机构、业务代办人送达 / service | 向代表机构、分支机构或业务代办人送达的权限主体是法院，不是机构；补完整动作和条件并继承root-837。 |
| 96 | civil-procedure-law-2021-a274-p6-六-843 | 274 | corrected | high | permission / 人民法院 / 邮寄送达 / service | 邮寄送达权限主体是法院而非法律；条件补所在国法律允许，动作只保留邮寄送达，三个月及视为送达效果分列。 |
| 97 | civil-procedure-law-2021-a274-p7-七-844 | 274 | corrected | high | permission / 人民法院 / 采用传真、电子邮件等能够确认受送达人收悉的方式送达 / service | 传真、电子邮件送达是清单项权限；主体不是法律，动作去项号，条件补无住所当事人和可确认收悉。 |
| 98 | civil-procedure-law-2021-a274-p8-八-845 | 274 | corrected | medium | duty / 人民法院 / 公告送达 / service | 其他方式不能用时的公告送达是兜底强制程序；主体不是法律，动作与三个月视为送达效果分离，并继承root-837及前七种方式。 |
| 99 | civil-procedure-law-2021-a275-p0-root-846 | 275 | corrected | high | duty / 人民法院 / 将起诉状副本送达被告，并通知被告在收到起诉状副本后三十日内提出答辩状 / service | 送达起诉状副本并通知答辩义务正确；条件删除法院残留，time_scope保留完整起算点和三十日。 |
| 100 | civil-procedure-law-2021-a275-p0-root-847 | 275 | corrected | high | procedure / 人民法院 / 决定是否准许延期 / service | 法院决定是否准许延期的程序正确；动作去除整句复述，条件仅保留被告申请延期并继承root-846。 |

## 七、校验结论

- 输出JSONL共100行，norm_id与输入100/100一致、无重复、无遗漏。
- 所有原引文及非null `corrected_quote` 均通过对应normalized条文连续子串校验。
- 所有corrected行均给出完整template与applicability；rejected行的修正字段为null。
- 本片未修改inventory、黄金集、源码、normalized原文或Lean文件。
