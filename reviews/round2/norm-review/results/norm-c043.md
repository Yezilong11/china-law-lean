# 民事诉讼法规范实例复核：norm-c043

## 范围与依据

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c043.jsonl`，共100条，覆盖《中华人民共和国民事诉讼法》第45—73条，实例尾号100—199。
- 原文依据：`data/normalized/civil-procedure-law-2017.json`；100/100引文与对应条文、inventory span逐字一致。
- 语义基线：`data/semantic/inventory_v2.json` 中本片100条规范；100/100可在inventory中唯一对应，均为`region=main`、`table={}`。
- 同时读取`reviews/legal-experts/major-defects.md/json`与`reviews/legal-experts/skipped-fragments.md/json`。两份报告的直接对象为劳动合同法第80—95条、立法法第111条及其他15份文档的隔离碎片，对本片无直接覆盖；本复核沿用其“主体—动作—触发—例外—阶段”粒度、反对对象冒充主体、反对残片动作及同span虚假模态/重复实例的原则。
- 官方法源：[中华人民共和国民事诉讼法国家法律法规数据库](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf856910a05)。本复核针对normalized的2017年版本，不以其他版本条文替换。
- 未修改inventory、黄金集、源码或normalized原文；仅写入本目录的`norm-c043.jsonl`和`norm-c043.md`。

## 结论汇总

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 6 |
| corrected | 78 |
| rejected | 16 |
| needs_legal_review | 0 |
| 合计 | 100 |

| confidence | 数量 |
|---|---:|
| high | 88 |
| medium | 12 |
| low | 0 |

主要问题与处理：

1. **主体纠偏**：回避决定权分别归于审判委员会、院长、审判长；复议权归申请人；第三人、法定代表人、单位负责人、证人和受法院调查取证约束的有关单位和个人等主体均予以明确。法条真正未明示的保密义务人、查证主体、证据提交者保留“未标明”，不臆造主体。
2. **动作与阶段**：清除条号、丢字和连接词残片；将资格定义、诉讼行为效力、判决对登记权利人的约束、第三人撤销之诉等从笼统other/procedure中区分；证据提交、调查核实和庭审质证分别使用investigation、pre_decision、review等阶段。
3. **条件与例外**：纠正跨句错误继承；第45条紧急措施、第62条不能表达意思、第69条相反证据推翻公证证明均形成完整例外；三年/六个月的起算点与“三日”期限分别写入time_scope。
4. **拆分/合并/拒绝**：第51条被告承认/反驳与反诉、第49条查阅与复制、第61条调查取证与查阅材料保留平行拆分；第58条可委托人员、第63条证据种类、第73条替代作证情形扩展主干引文后拒绝列举项独立成例；第56条139与138同span，duty为虚假模态重复，予以拒绝。
5. **复合规范**：第49条112、第56条136、第60条154、第65条175受一实例一行限制，以复合主体/动作或consequence完整承载，置信度medium；未以丢弃后半句为代价换取字段整洁。
6. **引文与表格**：仅145、160、195为吸收完整列举而扩展corrected_quote，均为normalized对应条文的连续原文；其余引文无需改动。本片无表格或附件规范，table={}全部适当。

## 逐条复核

| norm_id | 判定 | 纠正后模态/主体/动作/阶段 | 置信度 | 证据与理由 |
|---|---|---|---:|---|
| civil-procedure-law-2017-a45-p0-root-100 | corrected | permission / 当事人 / 在法庭辩论终结前提出回避申请 / pre_decision | high | 回避申请权限主体是当事人；原动作未点明“回避申请”，时间范围应单列，条件末尾“也”为残片。 原文“回避事由在案件开始审理后知道的，也可以在法庭辩论终结前提出。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a45-p1-root-101 | corrected | duty / 被申请回避的人员 / 在人民法院作出是否回避的决定前暂停参与本案的工作 / pre_decision | high | 义务主体是被申请回避的人员，不是人民法院；紧急措施是完整例外，原exceptions仅“除外”、动作粘连但书。 原文“被申请回避的人员在人民法院作出是否回避的决定前，应当暂停参与本案的工作，但案件需要采取紧急措施的除外。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a46-p0-root-102 | corrected | procedure / 审判委员会 / 决定院长担任审判长时的回避 / decision | high | 回避决定权主体是审判委员会；院长担任审判长时的回避是适用情形，动作应清除条号并指向决定权。 原文“第四十六条　院长担任审判长时的回避，由审判委员会决定；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a46-p0-root-103 | corrected | procedure / 院长 / 决定审判人员的回避 / decision | high | 审判人员回避的决定主体是院长，不是泛称“人员”；阶段应为decision。 原文“审判人员的回避，由院长决定；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a46-p0-root-104 | corrected | procedure / 审判长 / 决定其他人员的回避 / decision | high | 其他人员回避的决定主体是审判长；原动作“他人员”丢字且主体错标为人员。 原文“其他人员的回避，由审判长决定。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a47-p0-root-105 | confirmed_correct | 维持原实例 | high | 法院对回避申请在三日内以口头或书面形式作决定的义务、主体、条件和decision阶段均正确。 原文“第四十七条　人民法院对当事人提出的回避申请，应当在申请提出的三日内，以口头或者书面形式作出决定。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a47-p0-root-106 | corrected | permission / 申请人 / 申请复议一次 / review | high | 复议权限主体是申请人不服回避决定的当事人，不是人民法院；时间范围“接到决定时”应单列。 原文“申请人对决定不服的，可以在接到决定时申请复议一次。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a47-p0-root-107 | corrected | procedure / 被申请回避的人员 / 复议期间不停止参与本案的工作 / review | high | 这是复议期间继续履职的程序状态，主体是被申请回避的人员；原other、整句条件和泛称人员均不够准确。 原文“复议期间，被申请回避的人员，不停止参与本案的工作。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a47-p0-root-108 | corrected | duty / 人民法院 / 在三日内作出复议决定并通知复议申请人 / decision | high | 复议决定义务的触发是收到复议申请，不是上一句“不停止工作”；原条件错误继承。 原文“人民法院对复议申请，应当在三日内作出复议决定，并通知复议申请人。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a48-p0-root-109 | corrected | permission / 公民、法人和其他组织 / 作为民事诉讼的当事人 / general | high | 当事人能力覆盖公民、法人和其他组织，原主体遗漏“其他组织”；该资格规则宜用general而非review。 原文“第四十八条　公民、法人和其他组织可以作为民事诉讼的当事人。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a48-p1-root-110 | corrected | other / 法定代表人 / 代表法人进行诉讼 / review | high | 实施诉讼行为的是法定代表人，法人是被代表主体；原actor=法人且动作整句化。 原文“法人由其法定代表人进行诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a48-p1-root-111 | corrected | other / 其他组织的主要负责人 / 代表其他组织进行诉讼 / review | high | 实施诉讼行为的是其他组织的主要负责人；原actor=组织、动作“他组织”丢字。 原文“其他组织由其主要负责人进行诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a49-p0-root-112 | corrected | right / 当事人 / 委托代理人，提出回避申请，收集、提供证据，进行辩论，请求调解，提起上诉，申请执行 / general | medium | 同项并列七项诉讼权利，受一实例一行限制以复合动作完整保留；这些权利贯穿诉讼全程，stage=execution过窄，改为general。 原文“第四十九条　当事人有权委托代理人，提出回避申请，收集、提供证据，进行辩论，请求调解，提起上诉，申请执行。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a49-p1-root-113 | corrected | permission / 当事人 / 查阅本案有关材料 / review | high | 查阅本案材料是诉讼中的权限，原stage=execution不准确，改为review。 原文“当事人可以查阅本案有关材料，并可以复制本案有关材料和法律文书。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a49-p1-root-114 | corrected | permission / 当事人 / 复制本案有关材料和法律文书 / review | high | 复制权限与查阅权限同句平行，主体和动作成立；stage应为review，并继承查阅权限语境。 原文“当事人可以查阅本案有关材料，并可以复制本案有关材料和法律文书。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a49-p1-root-115 | corrected | procedure / 最高人民法院 / 规定查阅、复制本案有关材料的范围和办法 / general | high | 规定查阅、复制范围和办法的机关是最高人民法院，不是所有人民法院；这是规范制定权限，原other和整句条件不准。 原文“查阅、复制本案有关材料的范围和办法由最高人民法院规定。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a49-p2-root-116 | corrected | duty / 当事人 / 依法行使诉讼权利，遵守诉讼秩序，履行发生法律效力的判决书、裁定书和调解书 / general | high | 当事人三项义务成立，但原条件错误继承上一款查阅复制规则；义务贯穿诉讼及执行，stage=general更妥。 原文“当事人必须依法行使诉讼权利，遵守诉讼秩序，履行发生法律效力的判决书、裁定书和调解书。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a50-p0-root-117 | confirmed_correct | 维持原实例 | high | 双方可以自行和解，permission、双方主体、动作和general阶段均成立；“双方当事人”作为适用条件可以接受。 原文“第五十条　双方当事人可以自行和解。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a51-p0-root-118 | corrected | permission / 原告 / 放弃或者变更诉讼请求 / review | high | 放弃或变更诉讼请求的权限主体是原告，原未标明。 原文“第五十一条　原告可以放弃或者变更诉讼请求。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a51-p0-root-119 | corrected | permission / 被告 / 承认或者反驳诉讼请求 / review | high | 承认或反驳诉讼请求的权限主体是被告；不应继承原告规则，原inherited_from还包含自引用。 原文“被告可以承认或者反驳诉讼请求，有权提起反诉。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a51-p0-root-120 | corrected | right / 被告 / 提起反诉 / review | high | 提起反诉的权利主体是被告；与119同句平行，仅继承119语境，清除原告及自引用。 原文“被告可以承认或者反驳诉讼请求，有权提起反诉。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a52-p0-root-121 | corrected | definition / 当事人 / 构成共同诉讼 / general | high | 本条界定共同诉讼的构成，不是由当事人直接享有的合并审理权限；原条件在“人民法院认为”处截断，遗漏可合并审理和当事人同意。 原文“第五十二条　当事人一方或者双方为二人以上，其诉讼标的是共同的，或者诉讼标的是同一种类、人民法院认为可以合并审理并经当事人同意的，为共同诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a52-p1-root-122 | corrected | effect / 共同诉讼中的一人 / 经其他共同诉讼人承认的诉讼行为对其他共同诉讼人发生效力 / review | high | 这是诉讼行为效力发生的法律效果，不是笼统other；共同权利义务和承认是两个独立要件，原整句条件混入效果。 原文“共同诉讼的一方当事人对诉讼标的有共同权利义务的，其中一人的诉讼行为经其他共同诉讼人承认，对其他共同诉讼人发生效力；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a52-p1-root-123 | corrected | effect / 共同诉讼中的一人 / 诉讼行为对其他共同诉讼人不发生效力 / review | high | 这是无共同权利义务时诉讼行为不生效的法律效果；条件与效果应分离，主体应明确为共同诉讼中的一人。 原文“对诉讼标的没有共同权利义务的，其中一人的诉讼行为对其他共同诉讼人不发生效力。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a53-p0-root-124 | confirmed_correct | 维持原实例 | high | 人数众多共同诉讼由当事人推选代表人进行诉讼，permission、主体、条件和review阶段均正确。 原文“第五十三条　当事人一方人数众多的共同诉讼，可以由当事人推选代表人进行诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a53-p0-root-125 | corrected | duty / 代表人 / 实施特定诉讼行为前取得被代表的当事人同意 / review | high | 但书限制代表人实施特定诉讼行为，义务主体是代表人；原条件混入一般效力效果，动作只剩“经同意”，应补足同意对象和行为。 原文“代表人的诉讼行为对其所代表的当事人发生效力，但代表人变更、放弃诉讼请求或者承认对方当事人的诉讼请求，进行和解，必须经被代表的当事人同意。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a54-p0-root-126 | corrected | permission / 人民法院 / 发出公告说明案件情况和诉讼请求并通知权利人在一定期间内向人民法院登记 / service | high | 公告通知权限主体是人民法院；原条件截断且遗漏“在起诉时人数尚未确定”，登记期间应进入time_scope。 原文“第五十四条　诉讼标的是同一种类、当事人一方人数众多在起诉时人数尚未确定的，人民法院可以发出公告，说明案件情况和诉讼请求，通知权利人在一定期间向人民法院登记。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a54-p1-root-127 | confirmed_correct | 维持原实例 | high | 向人民法院登记的权利人可以推选代表人进行诉讼，permission、主体、条件和review阶段均正确。 原文“向人民法院登记的权利人可以推选代表人进行诉讼；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a54-p1-root-128 | corrected | permission / 人民法院 / 与参加登记的权利人商定代表人 / review | high | 推选不出代表人是法院商定代表人的触发条件；原条件把主体和动作杂糅。 原文“推选不出代表人的，人民法院可以与参加登记的权利人商定代表人。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a54-p2-root-129 | corrected | duty / 代表人 / 实施特定诉讼行为前取得被代表的当事人同意 / review | high | 第54条但书与第53条同型，义务主体是代表人；应继承第54条推选或商定代表人的语境，而非把一般效力效果塞入条件。 原文“代表人的诉讼行为对其所代表的当事人发生效力，但代表人变更、放弃诉讼请求或者承认对方当事人的诉讼请求，进行和解，必须经被代表的当事人同意。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a54-p3-root-130 | corrected | effect / 参加登记的全体权利人 / 受人民法院判决、裁定约束 / decision | high | 判决、裁定对登记权利人发生效力是法律效果，不是法院的procedure；原动作整句化。 原文“人民法院作出的判决、裁定，对参加登记的全体权利人发生效力。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a54-p3-root-131 | corrected | effect / 未参加登记的权利人 / 适用该判决、裁定 / decision | high | 未登记权利人在诉讼时效内起诉时适用判决、裁定，是法律适用效果；原动作整句化，时间范围应单列。 原文“未参加登记的权利人在诉讼时效期间提起诉讼的，适用该判决、裁定。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a55-p0-root-132 | corrected | permission / 法律规定的机关和有关组织 / 向人民法院提起诉讼 / review | high | 公益诉讼权限主体是法律规定的机关和有关组织，“法律”只是限定语，不能作为actor；原主体错标。 原文“第五十五条　对污染环境、侵害众多消费者合法权益等损害社会公共利益的行为，法律规定的机关和有关组织可以向人民法院提起诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a55-p1-root-133 | corrected | permission / 人民检察院 / 向人民法院提起诉讼 / review | high | 检察院提起公益诉讼是review阶段的权限，不是execution；两类触发条件应完整保留，并继承第55条第一款主体范围。 原文“人民检察院在履行职责中发现破坏生态环境和资源保护、食品药品安全领域侵害众多消费者合法权益等损害社会公共利益的行为，在没有前款规定的机关和组织或者前款规定的机关和组织不提起诉讼的情况下，可以向人民法院提起诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a55-p1-root-134 | corrected | permission / 人民检察院 / 支持起诉 / review | high | “前款规定的机关或者组织”指第55条第一款，而非同一款前句的检察院；原inherited_from指向133不正确。 原文“前款规定的机关或者组织提起诉讼的，人民检察院可以支持起诉。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a56-p0-root-135 | corrected | right / 第三人 / 提起诉讼 / review | high | 有独立请求权的第三人享有起诉权，主体是第三人，不是案件当事人。 原文“第五十六条　对当事人双方的诉讼标的，第三人认为有独立请求权的，有权提起诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a56-p1-root-136 | corrected | permission / 第三人 / 申请参加诉讼或者由人民法院通知其参加诉讼 / review | medium | 无独立请求权但有法律利害关系的第三人可申请参加，法院也可通知参加；受一实例一行限制以复合动作保留两种参加途径，主体是第三人而非“法律”。 原文“对当事人双方的诉讼标的，第三人虽然没有独立请求权，但案件处理结果同他有法律上的利害关系的，可以申请参加诉讼，或者由人民法院通知他参加诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a56-p1-root-137 | corrected | effect / 被判决承担民事责任的第三人 / 取得当事人的诉讼权利义务 / decision | high | 判决承担民事责任后第三人取得当事人诉讼权利义务，是法律效果；原actor=人民法院、liability及整段条件均错误。 原文“人民法院判决承担民事责任的第三人，有当事人的诉讼权利义务。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a56-p2-root-138 | corrected | permission / 前两款规定的第三人 / 向作出该判决、裁定、调解书的人民法院提起诉讼 / review | high | 第三人撤销之诉是权限而非义务；主体为前两款第三人，六个月的起算点必须完整，原action_key截成“自知道或者”，且不应只继承137。 原文“前两款规定的第三人，因不能归责于本人的事由未参加诉讼，但有证据证明发生法律效力的判决、裁定、调解书的部分或者全部内容错误，损害其民事权益的，可以自知道或者应当知道其民事权益受到损害之日起六个月内，向作出该判决、裁定、调解书的人民法院提起诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a56-p2-root-139 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 与138同原文、同span，法条仅规定“可以”提起诉讼，不存在第二项duty；拒绝虚假模态重复，由138承载完整第三人撤销之诉权限。 被拒原文“前两款规定的第三人，因不能归责于本人的事由未参加诉讼，但有证据证明发生法律效力的判决、裁定、调解书的部分或者全部内容错误，损害其民事权益的，可以自知道或者应当知道其民事权益受到损害之日起六个月内，向作出该判决、裁定、调解书的人民法院提起诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a56-p2-root-140 | corrected | duty / 人民法院 / 改变或者撤销原判决、裁定、调解书 / decision | high | 第三人撤销之诉请求成立时法院负有改变或撤销义务；条件应保留“经审理”和“请求成立”，并继承138。 原文“人民法院经审理，诉讼请求成立的，应当改变或者撤销原判决、裁定、调解书；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a56-p2-root-141 | corrected | duty / 人民法院 / 驳回诉讼请求 / decision | high | 请求不成立时法院应驳回诉讼请求，是duty而非other；阶段应为decision，并继承第三人撤销之诉及请求成立规则。 原文“诉讼请求不成立的，驳回诉讼请求。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a57-p0-root-142 | corrected | other / 监护人 / 作为法定代理人代为诉讼 / review | high | 代为诉讼的是监护人，无诉讼行为能力人是被代理主体；原actor=监护人虽对，但动作含条号且未分离适用条件。 原文“第五十七条　无诉讼行为能力人由他的监护人作为法定代理人代为诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a57-p0-root-143 | corrected | procedure / 人民法院 / 指定法定代理人中的一人代为诉讼 / review | high | 法院在法定代理人推诿时指定其中一人代为诉讼，是程序规则；原动作整句化，应继承法定代理人语境。 原文“法定代理人之间互相推诿代理责任的，由人民法院指定其中一人代为诉讼。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a58-p0-root-144 | corrected | permission / 当事人、法定代理人 / 委托一至二人作为诉讼代理人 / review | high | 委托诉讼代理人的权限主体包括当事人和法定代理人，原主体遗漏法定代理人。 原文“第五十八条　当事人、法定代理人可以委托一至二人作为诉讼代理人。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a58-p1-root-145 | corrected | permission / 律师、基层法律服务工作者、当事人的近亲属或者工作人员、当事人所在社区、单位以及有关社会团体推荐的公民 / 被委托为诉讼代理人 / review | high | 列举主干与三项共同构成可委托人员范围；原actor仅“人员”、条件仅“下列”。已扩展corrected_quote覆盖完整列举，三项成员并入本实例。 原文“下列人员可以被委托为诉讼代理人：”。 已扩展corrected_quote为对应条文的连续原文。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a58-p2-一-146 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列“律师、基层法律服务工作者”人员类别，不能独立表达“可以被委托”；并入145扩展后的完整人员范围。 被拒原文“（一）律师、基层法律服务工作者；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a58-p3-二-147 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列当事人的近亲属或者工作人员，无独立规范谓语；并入145扩展后的完整人员范围。 被拒原文“（二）当事人的近亲属或者工作人员；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a58-p4-三-148 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列有关社会团体推荐的公民，无独立规范谓语；并入145扩展后的完整人员范围。 被拒原文“（三）当事人所在社区、单位以及有关社会团体推荐的公民。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a59-p0-root-149 | corrected | duty / 委托人 / 向人民法院提交由委托人签名或者盖章的授权委托书 / review | high | 委托他人诉讼时提交签名或盖章授权委托书的义务主体是委托人，原未标明；条件应保留委托诉讼语境。 原文“第五十九条　委托他人代为诉讼，必须向人民法院提交由委托人签名或者盖章的授权委托书。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a59-p1-root-150 | corrected | duty / 委托人 / 在授权委托书中记明委托事项和权限 / review | high | 记明委托事项和权限的义务主体是授权委托书的委托人；原未标明，应继承149委托诉讼语境。 原文“授权委托书必须记明委托事项和权限。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a59-p1-root-151 | corrected | duty / 诉讼代理人 / 代为实施特定诉讼行为前取得委托人的特别授权 / review | high | 特别授权限制的是诉讼代理人代为实施特定诉讼行为；原主体未标明、动作仅“有委托人的特别授权”，未说明约束对象。 原文“诉讼代理人代为承认、放弃、变更诉讼请求，进行和解，提起反诉或者上诉，必须有委托人的特别授权。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a59-p2-root-152 | corrected | duty / 侨居在国外的中华人民共和国公民 / 使授权委托书经中华人民共和国驻该国的使领馆证明 / review | high | 认证义务主体是侨居国外的中国公民，动作应指向寄交或托交的授权委托书；原actor=公民过泛。 原文“侨居在国外的中华人民共和国公民从国外寄交或者托交的授权委托书，必须经中华人民共和国驻该国的使领馆证明；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a59-p2-root-153 | corrected | duty / 侨居在国外的中华人民共和国公民 / 由与中华人民共和国有外交关系的第三国驻该国的使领馆证明，再转由中华人民共和国驻该第三国使领馆证明，或者由当地的爱国华侨团体证明 / review | high | 无使领馆时的替代证明途径是152认证义务的例外/替代，不是other；主体仍是侨居国外公民，原动作整句化。 原文“没有使领馆的，由与中华人民共和国有外交关系的第三国驻该国的使领馆证明，再转由中华人民共和国驻该第三国使领馆证明，或者由当地的爱国华侨团体证明。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a60-p0-root-154 | corrected | duty / 当事人；人民法院 / 当事人书面告知人民法院，人民法院通知对方当事人 / review | medium | 同句含当事人书面告知和法院通知对方两项义务，以一实例复合主体/动作完整保留；阶段应为review而非pre_decision。 原文“第六十条　诉讼代理人的权限如果变更或者解除，当事人应当书面告知人民法院，并由人民法院通知对方当事人。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a61-p0-root-155 | corrected | right / 代理诉讼的律师和其他诉讼代理人 / 调查收集证据 / investigation | high | 调查取证权主体是代理诉讼的律师和其他诉讼代理人，原未标明且inherited_from自引用，必须清除。 原文“第六十一条　代理诉讼的律师和其他诉讼代理人有权调查收集证据，可以查阅本案有关材料。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a61-p0-root-156 | corrected | permission / 代理诉讼的律师和其他诉讼代理人 / 查阅本案有关材料 / investigation | high | 查阅权限主体与155相同，原未标明且自引用；与155同句平行，继承其诉讼代理人语境。 原文“第六十一条　代理诉讼的律师和其他诉讼代理人有权调查收集证据，可以查阅本案有关材料。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a61-p0-root-157 | corrected | procedure / 最高人民法院 / 规定查阅本案有关材料的范围和办法 / general | high | 规定查阅材料范围办法的机关是最高人民法院，不是泛称人民法院；属于规范制定程序，阶段general，并继承156查阅权限。 原文“查阅本案有关材料的范围和办法由最高人民法院规定。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a62-p0-root-158 | corrected | duty / 离婚案件当事人 / 出庭 / review | high | 离婚案件有诉讼代理人时本人仍应出庭是duty，不是other；“不能表达意思”是完整例外，原exceptions缺失。 原文“第六十二条　离婚案件有诉讼代理人的，本人除不能表达意思的以外，仍应出庭；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a62-p0-root-159 | corrected | duty / 离婚案件当事人 / 向人民法院提交书面意见 / review | high | 提交书面意见义务主体是离婚案件本人，原未标明；应继承158出庭义务语境。 原文“确因特殊情况无法出庭的，必须向人民法院提交书面意见。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a63-p0-root-160 | corrected | definition / 未标明 / 证据包括下列八类证据 / general | high | “证据包括”与八项共同构成完整证据定义；原动作只有条号和“包括”。已扩展corrected_quote覆盖八类证据，成员项并入本实例。 原文“第六十三条　证据包括：”。 已扩展corrected_quote为对应条文的连续原文。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a63-p1-一-161 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列“当事人的陈述”证据种类名称，不能独立表达完整定义；并入160扩展后的八类证据定义。 被拒原文“（一）当事人的陈述；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a63-p2-二-162 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列“书证”证据种类名称，不能独立表达完整定义；并入160扩展后的八类证据定义。 被拒原文“（二）书证；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a63-p3-三-163 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列“物证”证据种类名称，不能独立表达完整定义；并入160扩展后的八类证据定义。 被拒原文“（三）物证；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a63-p4-四-164 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列“视听资料”证据种类名称，不能独立表达完整定义；并入160扩展后的八类证据定义。 被拒原文“（四）视听资料；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a63-p5-五-165 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列“电子数据”证据种类名称，不能独立表达完整定义；并入160扩展后的八类证据定义。 被拒原文“（五）电子数据；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a63-p6-六-166 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列“证人证言”证据种类名称，不能独立表达完整定义；并入160扩展后的八类证据定义。 被拒原文“（六）证人证言；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a63-p7-七-167 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列“鉴定意见”证据种类名称，不能独立表达完整定义；并入160扩展后的八类证据定义。 被拒原文“（七）鉴定意见；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a63-p8-八-168 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅列“勘验笔录”证据种类名称，不能独立表达完整定义；并入160扩展后的八类证据定义。 被拒原文“（八）勘验笔录。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a63-p9-root-169 | corrected | duty / 未标明 / 查证证据属实 / pre_decision | medium | 查证属实是证据作为事实根据的资格条件；原主体“当事人”无依据，法条未明示查证主体，故保留未标明并将认定事实结果放入consequence。 原文“证据必须查证属实，才能作为认定事实的根据。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a64-p0-root-170 | corrected | duty / 当事人 / 对自己提出的主张提供证据 / investigation | high | “有责任提供证据”是duty而非other；动作应完整指向自己的主张，阶段为investigation。 原文“第六十四条　当事人对自己提出的主张，有责任提供证据。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a64-p1-root-171 | corrected | duty / 人民法院 / 调查收集证据 / investigation | high | 法院调查收集义务有两类触发：客观不能自行收集或法院认为审理需要；原条件在“人民法院”处截断。 原文“当事人及其诉讼代理人因客观原因不能自行收集的证据，或者人民法院认为审理案件需要的证据，人民法院应当调查收集。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a64-p2-root-172 | corrected | duty / 人民法院 / 按照法定程序全面地、客观地审查核实证据 / investigation | high | 法院审查核实证据是独立duty，原条件错误继承171调查收集规则，应清空。 原文“人民法院应当按照法定程序，全面地、客观地审查核实证据。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a65-p0-root-173 | corrected | duty / 当事人 / 及时提供证据 / investigation | high | 及时提供证据是duty；时间范围“及时”应单列，阶段为investigation而非general。 原文“第六十五条　当事人对自己提出的主张应当及时提供证据。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a65-p1-root-174 | corrected | duty / 人民法院 / 确定当事人应当提供的证据及其期限 / investigation | high | 动作是确定证据及其期限，不是仅“提供的证据及其期限”；条件应保留当事人主张和案件审理情况。 原文“人民法院根据当事人的主张和案件审理情况，确定当事人应当提供的证据及其期限。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a65-p1-root-175 | corrected | permission / 当事人 / 申请延长期限 / investigation | medium | 当事人享有申请延期权限，法院适当延长是后果；原动作把两主体行为杂糅，受一实例一行限制以consequence保留法院后续行为。 原文“当事人在该期限内提供证据确有困难的，可以向人民法院申请延长期限，人民法院根据当事人的申请适当延长。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a65-p1-root-176 | corrected | duty / 人民法院 / 责令当事人说明理由 / investigation | high | 逾期提供证据时法院应责令说明理由；条件应仅保留逾期触发，并继承174确定的期限语境。 原文“当事人逾期提供证据的，人民法院应当责令其说明理由；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a65-p1-root-177 | corrected | permission / 人民法院 / 不予采纳该证据，或者采纳该证据但予以训诫、罚款 / decision | high | 拒不说明或理由不成立时法院可依不同情形制裁，属于decision而非execution；原条件基本成立，补足“根据不同情形”并继承176。 原文“拒不说明理由或者理由不成立的，人民法院根据不同情形可以不予采纳该证据，或者采纳该证据但予以训诫、罚款。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a66-p0-root-178 | confirmed_correct | 维持原实例 | high | 法院收到证据材料后出具收据并载明法定要素，duty、主体、动作和条件正确；general为可接受的证据收受阶段。 原文“第六十六条　人民法院收到当事人提交的证据材料，应当出具收据，写明证据名称、页数、份数、原件或者复印件以及收到时间等，并由经办人员签名或者盖章。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a67-p0-root-179 | corrected | right / 人民法院 / 向有关单位和个人调查取证 / investigation | high | 法院调查取证权成立，但原action_key尾部多出“有关单位和个人”残片，应清除。 原文“第六十七条　人民法院有权向有关单位和个人调查取证，有关单位和个人不得拒绝。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a67-p0-root-180 | corrected | prohibition / 有关单位和个人 / 拒绝人民法院调查取证 / investigation | high | 不得拒绝的主体是有关单位和个人，不是人民法院；动作应明确拒绝调查取证，并继承179权力语境。 原文“第六十七条　人民法院有权向有关单位和个人调查取证，有关单位和个人不得拒绝。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a67-p1-root-181 | confirmed_correct | 维持原实例 | high | 法院对证明文书辨别真伪、审查确定效力，duty、主体、条件及investigation阶段正确；证明文书对象已由条件完整承载。 原文“人民法院对有关单位和个人提出的证明文书，应当辨别真伪，审查确定其效力。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a68-p0-root-182 | corrected | duty / 当事人 / 在法庭上出示证据并互相质证 / review | medium | 证据出示和质证是庭审义务，主体为当事人；原未标明且stage=general过宽，改为review。 原文“第六十八条　证据应当在法庭上出示，并由当事人互相质证。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a68-p0-root-183 | corrected | duty / 未标明 / 对涉及国家秘密、商业秘密和个人隐私的证据保密 / review | medium | 保密义务主体法条未明示，不能标为个人；保留未标明，动作和条件完整，阶段为review。 原文“对涉及国家秘密、商业秘密和个人隐私的证据应当保密，需要在法庭出示的，不得在公开开庭时出示。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a68-p0-root-184 | corrected | prohibition / 未标明 / 在公开开庭时出示涉及国家秘密、商业秘密和个人隐私的证据 / review | medium | 禁止公开开庭出示涉密证据，主体法条未明示；条件须保留“需要在法庭出示”，原actor=个人无依据。 原文“对涉及国家秘密、商业秘密和个人隐私的证据应当保密，需要在法庭出示的，不得在公开开庭时出示。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a69-p0-root-185 | corrected | duty / 人民法院 / 将经过法定程序公证证明的法律事实和文书作为认定事实的根据 / pre_decision | high | 公证证明作为事实根据的义务主体是法院；相反证据足以推翻是完整例外，原exceptions仅“除外”，动作粘连但书。 原文“第六十九条　经过法定程序公证证明的法律事实和文书，人民法院应当作为认定事实的根据，但有相反证据足以推翻公证证明的除外。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a70-p0-root-186 | corrected | duty / 未标明 / 提交书证原件 / investigation | medium | 提交书证原件是证据提交义务，阶段为investigation；法条未明示提交者，保留未标明，不臆造当事人。 原文“第七十条　书证应当提交原件。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a70-p0-root-187 | corrected | duty / 未标明 / 提交物证原物 / investigation | medium | 提交物证原物是证据提交义务，阶段为investigation；主体法条未明示，保留未标明并继承书证提交语境。 原文“物证应当提交原物。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a70-p0-root-188 | corrected | permission / 未标明 / 提交复制品、照片、副本、节录本 / investigation | medium | 提交复制品等是原件或原物确有困难时的权限；应同时继承书证和物证义务，原仅继承187。 原文“提交原件或者原物确有困难的，可以提交复制品、照片、副本、节录本。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a70-p1-root-189 | corrected | duty / 未标明 / 提交外文书证时附有中文译本 / investigation | medium | 外文书证中文译本义务独立于困难提交规则，不应继承188；条件改为提交外文书证，主体法条未明示。 原文“提交外文书证，必须附有中文译本。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a71-p0-root-190 | corrected | duty / 人民法院 / 辨别视听资料真伪并结合本案其他证据审查确定能否作为认定事实的根据 / investigation | high | 视听资料审查属于证据调查核实，阶段应为investigation；动作保留辨别真伪和结合其他证据两项要求。 原文“第七十一条　人民法院对视听资料，应当辨别真伪，并结合本案的其他证据，审查确定能否作为认定事实的根据。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a72-p0-root-191 | corrected | duty / 知道案件情况的单位和个人 / 出庭作证 / review | high | 知道案件情况的单位和个人有出庭作证义务，是duty而非other；主体不能仅标个人。 原文“第七十二条　凡是知道案件情况的单位和个人，都有义务出庭作证。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a72-p0-root-192 | corrected | duty / 有关单位的负责人 / 支持证人作证 / review | high | 支持证人作证义务主体是有关单位负责人，不是个人。 原文“有关单位的负责人应当支持证人作证。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a72-p1-root-193 | corrected | prohibition / 不能正确表达意思的人 / 作证 / review | high | 不能正确表达意思的人不能作证是prohibition，不是other；主体为上述人员，条件单列并继承证人作证语境。 原文“不能正确表达意思的人，不能作证。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a73-p0-root-194 | corrected | duty / 证人 / 出庭作证 / review | high | 经通知出庭作证义务主体是证人，不是人民法院；行为阶段应为review而非service。 原文“第七十三条　经人民法院通知，证人应当出庭作证。”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a73-p0-root-195 | corrected | permission / 证人 / 通过书面证言、视听传输技术或者视听资料等方式作证 / review | high | 替代作证方式权限主体是证人，须经法院许可并符合四类情形；原actor=人民法院、条件仅“有下列情形之一”。已扩展quote，四项情形并入。 原文“有下列情形之一的，经人民法院许可，可以通过书面证言、视听传输技术或者视听资料等方式作证：”。 已扩展corrected_quote为对应条文的连续原文。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a73-p1-一-196 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅是“因健康原因不能出庭”的法定情形，无独立规范谓语；并入195扩展后的完整条件。 被拒原文“（一）因健康原因不能出庭的；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a73-p2-二-197 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅是“因路途遥远、交通不便不能出庭”的法定情形；并入195扩展后的完整条件。 被拒原文“（二）因路途遥远，交通不便不能出庭的；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a73-p3-三-198 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅是“因自然灾害等不可抗力不能出庭”的法定情形；并入195扩展后的完整条件。 被拒原文“（三）因自然灾害等不可抗力不能出庭的；”。 引文与normalized/inventory一致；region=main、table={}适当。 |
| civil-procedure-law-2017-a73-p4-四-199 | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 仅是“其他有正当理由不能出庭”的兜底情形；并入195扩展后的完整条件。 被拒原文“（四）其他有正当理由不能出庭的。”。 引文与normalized/inventory一致；region=main、table={}适当。 |

## 校验

- JSONL行数：100；norm_id与输入顺序完全一致；无重复、无遗漏。
- corrected_template与corrected_applicability成对提供；corrected_inherited_from仅使用完整norm_id，且无自引用。
- rejected/confirmed_correct的纠正模板、适用性、引文均为null；rejected的corrected_inherited_from亦为null。
- 仅145、160、195扩展corrected_quote；扩展内容分别为第58、63、73条对应连续原文。
- 输出判定统计：confirmed_correct=6，corrected=78，rejected=16，needs_legal_review=0。
