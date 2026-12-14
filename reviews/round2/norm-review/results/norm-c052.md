# 民事诉讼法规范实例复核：norm-c052

## 一、范围、依据与口径

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c052.jsonl` 全部 **100** 个实例，覆盖《中华人民共和国民事诉讼法》（2021）第58—87条，尾号148—247。
- 原文核对：逐条比对 `data/normalized/civil-procedure-law-2021.json` 第58—87条；100/100原引文均为对应条文连续原文。
- inventory核对：逐条读取 `data/semantic/inventory_v2.json` 中对应100条norm，100/100的template、applicability、span、inherited_from、table与compact切片一致；本文修正项以inventory现值为基线。
- 交叉资料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两项major分别针对劳动合同法赔偿责任和立法法第111条备案审查，本片无直接重叠；但本片同样存在对象/法源冒充主体、连接词残片、条件污染、模态误判和错误继承，按“主体＋触发条件＋动作/法律效果＋阶段＋例外”逐条重建。
- 碎片情况：inventory中 `civil-procedure-law-2021` 的 `skipped_fragments=[]`；本片100条均为 `region=main`、`table={}`，不涉及附件三、税率表、事故等级表或表格碎片恢复。第66条证据清单和第76条情形清单是正文定义/条件清单，不是skipped fragment。
- 官方法源：[国家法律法规数据库《中华人民共和国民事诉讼法》（2021）](https://flk.npc.gov.cn/detail?id=ff8081817ed766ea017ee6ab99ad1cbc)。本轮以仓内官方来源快照为准，未另行联网改写原文。
- 判定口径：条件清单并入主干，独立处置动作保留，纯但书不独立成例；同句多主体动作优先拆分，schema只能给一条corrected_template时在本行保留主要规则，其余列入工程缺口。
- 只写本报告及 `norm-c052.jsonl`，未修改inventory、黄金集、源码、normalized原文或Lean文件。

## 二、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 5 | 5% |
| corrected | 78 | 78% |
| rejected | 17 | 17% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 83 |
| medium | 17 |
| low | 0 |

- 原引文100/100准确；8条因合并清单或拆分同句而扩展/收窄 `corrected_quote`，其余为null。
- 无 `needs_legal_review`；medium仅表示同句拆分、被动句主体范围、复合规则模态等建模口径需首席复核，不是实体法疑义。

### corrected行纠正后模态分布

| modality | 数量 |
|---|---:|
| definition | 6 |
| duty | 33 |
| effect | 5 |
| permission | 18 |
| procedure | 9 |
| prohibition | 3 |
| right | 4 |

### corrected行纠正后阶段分布

| stage | 数量 |
|---|---:|
| decision | 3 |
| execution | 3 |
| general | 15 |
| investigation | 17 |
| pre_decision | 4 |
| review | 34 |
| service | 2 |

## 三、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 重复抽取拒绝 | `a59-p2-root-153/154` | 154与153同span且把“可以”误为duty，拒绝并并入153。 |
| 同句拆分 | `a59-p1-root-151` | 本行保留第三人申请参加权限；人民法院通知参加另拆。 |
| 代理人资格清单合并 | `a61-p1-root-160`及`161—163` | 160扩展为完整资格规则，三项清单成员拒绝独立成例。 |
| 同句拆分 | `a63-p0-root-169` | 本行保留当事人书面告知义务；人民法院通知对方另拆。 |
| 证据定义清单合并 | `a66-p0-root-175`及`176—183` | 175扩展为八类证据完整定义，八个清单成员拒绝。 |
| 同句拆分 | `a68-p1-root-190` | 本行保留当事人申请延期权限；人民法院适当延长另拆。 |
| 替代作证情形清单合并 | `a76-p0-root-210`及`211—214` | 210扩展为含四项情形的完整权限，四个情形成员拒绝。 |
| 同句拆分 | `a83-p0-root-232` | 本行保留到场义务；拒不到场不影响勘验的效果另拆。 |
| 虚假禁止拒绝 | `a86-p0-root-244/245` | 244由“不可抗拒”误触prohibition，拒绝并并入245的真实申请权限。 |
| 同句拆分 | `a87-p0-root-246` | 本行保留送达回证义务；受送达人记明日期、签名盖章义务另拆。 |

## 四、主要工程修复清单

| 字段/问题 | corrected行数 | 典型实例与修复 |
|---|---:|---|
| modality | 23 | 第59、60、66、75、77、78、81、83、85、87条将other/liability/prohibition误标改为effect、procedure、duty、prohibition或definition。 |
| actor_role | 53 | 第59、61、62、64、65、70、71、75、76、79、80、81、83、84、87条补全第三人、委托人、诉讼代理人、证人、鉴定人、勘验人、利害关系人、受送达人等，清除“法律”“个人”“人员”等伪主体。 |
| action_key | 51 | 去除条号、项号、整句复述及“人民法院也”“必要时”“自知道或者”等残片；补足指定、驳回、协商确定、参照适用、顺延期限等动作。 |
| stage | 32 | 公益诉讼、第三人参加、举证质证、鉴定作证归review；证据收集/鉴定/勘验归investigation；证据评价归pre_decision；送达归service；费用负担归execution。 |
| conditions | 72 | 清除主体残留和跨句错误继承；补全公益诉讼前置条件、第三人撤销之诉四要件、特别授权、延期困难、证据风险等。 |
| exceptions | 2 | 第65条“不能表达意思”和第72条“相反证据足以推翻公证证明”完整进入exceptions；原“除外”残片清除。 |
| time_scope | 10 | 第59条六个月完整起算点、第84条诉前/仲裁前、第85条期间计算端点、第86条障碍消除后十日等。 |
| inherited_from | 37 | 删除root-170/224自继承、root-149错误“前款”继承、root-204错误困难条件继承；补153→155/156、190→192、209→210、227→228/229、235/236/237→238等真实依赖。 |
| quote | 8 | 160、175、210扩展清单；151、169、190、232、246收窄拆分后的本行引文。全部修正引文通过normalized连续子串校验。 |

### 抽取缺口（不改变本片100行覆盖）

1. 第59条第一款第二动作“人民法院通知无独立请求权第三人参加诉讼”应新增程序实例。
2. 第63条“由人民法院通知对方当事人”应新增通知义务实例。
3. 第68条“人民法院根据当事人的申请适当延长”应新增法院延长程序实例。
4. 第83条“拒不到场的，不影响勘验的进行”应新增程序效果实例。
5. 第86条“是否准许，由人民法院决定”应新增法院决定程序实例。
6. 第87条“由受送达人在送达回证上记明收到日期，签名或者盖章”应新增受送达人义务实例。
7. 第71条证据出示与质证、第85条在途时间与交邮时效、第77条最终负担与先行垫付虽在本稿保留复合规则，后续可按schema支持情况进一步拆分。

## 五、需仲裁清单

| norm_id | 争点 | 本稿处理 |
|---|---|---|
| `civil-procedure-law-2021-a59-p1-root-151` | 同句两主体是否必须拆行 | 保留第三人申请权限，法院通知列入缺口 |
| `civil-procedure-law-2021-a59-p1-root-152` | 判决后诉讼权利义务的效果主体是法院还是第三人 | 取被判决承担民事责任的第三人 |
| `civil-procedure-law-2021-a61-p1-root-160` | 资格清单合并还是保留成员实例 | 合并为160，成员拒绝 |
| `civil-procedure-law-2021-a62-p1-root-166` | 特别授权建模为duty还是合法性条件 | 保留duty，条件单列特别授权 |
| `civil-procedure-law-2021-a63-p0-root-169` | 同句告知与通知的拆分 | 本行保留当事人义务 |
| `civil-procedure-law-2021-a66-p0-root-175` | 八类证据是定义主干还是八个定义 | 合并为175完整定义 |
| `civil-procedure-law-2021-a66-p9-root-184` | 查证属实是法院义务还是证据采用条件 | 取procedure并单列条件 |
| `civil-procedure-law-2021-a71-p0-root-198` | 保密义务被动句主体范围 | 暂记未标明，不伪标个人 |
| `civil-procedure-law-2021-a71-p0-root-199` | 公开出示禁止的主体范围 | 暂记未标明并继承198 |
| `civil-procedure-law-2021-a76-p0-root-210` | 四项情形作为条件成员还是独立实例 | 合并入210，成员拒绝 |
| `civil-procedure-law-2021-a77-p0-root-215` | 费用负担模态取effect还是duty | 取effect |
| `civil-procedure-law-2021-a81-p0-root-228` | 鉴定意见排除取prohibition还是effect | 取effect |
| `civil-procedure-law-2021-a83-p0-root-232` | 到场义务与不到场效果拆分 | 本行保留义务 |
| `civil-procedure-law-2021-a84-p2-root-238` | 参照适用是否继承三种保全途径 | 继承235/236/237 |
| `civil-procedure-law-2021-a85-p3-root-243` | 复合期间规则是否进一步拆分 | 暂保留复合definition |
| `civil-procedure-law-2021-a87-p0-root-246` | 送达回证与受送达人签收义务拆分 | 本行保留法院送达回证义务 |

## 六、与两份历史缺陷报告的交叉核对

- **major-defects**：本片无劳动合同法赔偿责任或立法法第111条直接实例；但第59、64、68、70、76、79、81、84、86条再次出现同类问题，包括对象/法源作主体、条件清单被误当独立动作、连接词残片、条件污染、模态误判与错误继承。本稿按“主体—触发—动作/效果—阶段—例外”逐条重建。
- **skipped-fragments**：该报告统计的1,009个碎片不包含本片；本片全部为正文、table为空，无需恢复附件或表格规范。第66条定义清单和第76条条件清单按正文清单合并，而非以“未 skipped”为理由保留孤立other实例。

## 七、逐条裁决索引

| 行 | norm_id | 条 | verdict | confidence | 纠正后模态/主体/动作/阶段 | 证据与理由 |
|---:|---|---:|---|---|---|---|
| 1 | `civil-procedure-law-2021-a58-p1-root-148` | 58 | corrected | high | permission / 人民检察院 / 向人民法院提起诉讼 / review | 检察公益诉讼的起诉权限成立，但stage应为诉讼review而非execution；条件应拆分为履职发现损害社会公共利益行为与法定机关/组织缺位或不起诉两项，并清除主体残留。 |
| 2 | `civil-procedure-law-2021-a58-p1-root-149` | 58 | corrected | high | permission / 人民检察院 / 支持起诉 / review | 支持起诉权限正确；但“前款”指第58条第一款规定的机关和组织，不是本行root-148，原inherited_from错误；条件末尾“人民检察院”为主语残留。 |
| 3 | `civil-procedure-law-2021-a59-p0-root-150` | 59 | corrected | high | right / 有独立请求权的第三人 / 提起诉讼 / review | 独立请求权第三人的起诉权成立；actor_role应为有独立请求权的第三人，不是泛称当事人。 |
| 4 | `civil-procedure-law-2021-a59-p1-root-151` | 59 | corrected | medium | permission / 第三人 / 申请参加诉讼 / review | 本句含第三人申请参加与人民法院通知参加两个主体/动作。本行保留第三人申请参加的权限，人民法院通知参加应另立程序实例；stage应为review。 |
| 5 | `civil-procedure-law-2021-a59-p1-root-152` | 59 | corrected | medium | effect / 被判决承担民事责任的第三人 / 有当事人的诉讼权利义务 / decision | 这是判决承担民事责任后第三人取得当事人诉讼权利义务的法律效果，不是以人民法院为责任主体的liability；原conditions混入前句参加诉讼碎片。 |
| 6 | `civil-procedure-law-2021-a59-p2-root-153` | 59 | corrected | high | permission / 前两款规定的第三人 / 向作出该判决、裁定、调解书的人民法院提起诉讼 / review | 第三人撤销之诉是“可以”行使的诉讼权限；actor应为前两款规定的第三人，action不得截成“自知道或者”，time_scope应保留完整起算点；其“前两款”真实依赖root-150和root-151。 |
| 7 | `civil-procedure-law-2021-a59-p2-root-154` | 59 | rejected | high | 拒绝独立实例；去向见证据 | 与root-153同一span、同一“可以提起诉讼”的重复抽取，且把权限误标为duty、主体误标为法律；应合并入root-153，不保留第二条例外。 |
| 8 | `civil-procedure-law-2021-a59-p2-root-155` | 59 | corrected | high | duty / 人民法院 / 改变或者撤销原判决、裁定、调解书 / decision | 法院在第三人撤销之诉中改变或撤销原裁判的义务成立；条件应去掉主体残留，并继承root-153的起诉权限。 |
| 9 | `civil-procedure-law-2021-a59-p2-root-156` | 59 | corrected | high | procedure / 人民法院 / 驳回诉讼请求 / decision | 诉讼请求不成立时驳回请求是法院程序处置，不是other；条件不应复述动作，阶段应为decision并继承root-153。 |
| 10 | `civil-procedure-law-2021-a60-p0-root-157` | 60 | corrected | high | procedure / 监护人 / 作为法定代理人代为诉讼 / review | 无诉讼行为能力人由监护人代理是诉讼代理安排；应提取“作为法定代理人代为诉讼”，条件单列无诉讼行为能力，不能整句复述。 |
| 11 | `civil-procedure-law-2021-a60-p0-root-158` | 60 | corrected | high | procedure / 人民法院 / 指定其中一人代为诉讼 / review | 法定代理人推诿时由法院指定代理人是程序处置；原other和整句动作不准确，并继承root-157的法定代理语境。 |
| 12 | `civil-procedure-law-2021-a61-p0-root-159` | 61 | corrected | high | permission / 当事人、法定代理人 / 委托一至二人作为诉讼代理人 / review | 委托诉讼代理人的权限主体包括当事人和法定代理人，原actor仅写当事人，遗漏法定代理人。 |
| 13 | `civil-procedure-law-2021-a61-p1-root-160` | 61 | corrected | medium | permission / 律师、基层法律服务工作者、当事人的近亲属或者工作人员、当事人所在社区、单位以及有关社会团体推荐的公民 / 被委托为诉讼代理人 / review | 本行是第61条代理人资格清单主干。应扩展引文纳入三项清单，actor改为可被委托的完整人员范围，并将root-161至163并入；不是泛称“人员”的孤立权限。 |
| 14 | `civil-procedure-law-2021-a61-p2-一-161` | 61 | rejected | high | 拒绝独立实例；去向见证据 | 仅是第61条可委托诉讼代理人清单第一项，没有独立动作或模态；已并入root-160完整资格规则。 |
| 15 | `civil-procedure-law-2021-a61-p3-二-162` | 61 | rejected | high | 拒绝独立实例；去向见证据 | 仅是第61条可委托诉讼代理人清单第二项，不是独立规范；已并入root-160。 |
| 16 | `civil-procedure-law-2021-a61-p4-三-163` | 61 | rejected | high | 拒绝独立实例；去向见证据 | 仅是第61条可委托诉讼代理人清单第三项，不是独立规范；已并入root-160。 |
| 17 | `civil-procedure-law-2021-a62-p0-root-164` | 62 | corrected | high | duty / 委托人 / 向人民法院提交由委托人签名或者盖章的授权委托书 / review | 提交授权委托书的义务主体是委托人，不是未标明；条件为委托他人代为诉讼。 |
| 18 | `civil-procedure-law-2021-a62-p1-root-165` | 62 | corrected | high | duty / 委托人 / 记明委托事项和权限 / review | 授权委托书必须记明事项和权限，义务主体应为委托人；并继承root-164的提交义务语境。 |
| 19 | `civil-procedure-law-2021-a62-p1-root-166` | 62 | corrected | medium | duty / 诉讼代理人 / 代为承认、放弃、变更诉讼请求，进行和解，提起反诉或者上诉 / review | 特别授权是诉讼代理人实施列举重大诉讼行为的合法条件，不是“有授权”这一残片；主体应为诉讼代理人，条件单列委托人特别授权。 |
| 20 | `civil-procedure-law-2021-a62-p2-root-167` | 62 | corrected | high | duty / 侨居在国外的中华人民共和国公民 / 使授权委托书经中华人民共和国驻该国的使领馆证明 / review | 侨居国外公民寄交/托交授权委托书的使领馆证明要求成立；actor应明确为侨居在国外的中华人民共和国公民。 |
| 21 | `civil-procedure-law-2021-a62-p2-root-168` | 62 | corrected | high | procedure / 侨居在国外的中华人民共和国公民 / 依次经第三国驻该国使领馆和中华人民共和国驻该第三国使领馆证明，或者由当地爱国华侨团体证明 / review | 没有使领馆时的第三国使领馆转证明或爱国华侨团体证明是替代程序，不是other；条件应为“没有使领馆”，并继承root-167。 |
| 22 | `civil-procedure-law-2021-a63-p0-root-169` | 63 | corrected | medium | duty / 当事人 / 书面告知人民法院 / review | 本句前半为当事人书面告知法院义务，后半为法院通知对方义务，主体和动作不同。本行保留当事人义务并收窄引文；法院通知应另拆。 |
| 23 | `civil-procedure-law-2021-a64-p0-root-170` | 64 | corrected | high | right / 代理诉讼的律师和其他诉讼代理人 / 调查收集证据 / investigation | 调查收集证据权利主体是代理诉讼的律师和其他诉讼代理人；原未标明且self-inherited_from应删除。 |
| 24 | `civil-procedure-law-2021-a64-p0-root-171` | 64 | corrected | high | permission / 代理诉讼的律师和其他诉讼代理人 / 查阅本案有关材料 / investigation | 查阅本案材料权限与root-170是并列权限，不是继承关系；主体应补全，self/跨句继承删除。 |
| 25 | `civil-procedure-law-2021-a64-p0-root-172` | 64 | corrected | high | procedure / 最高人民法院 / 规定查阅本案有关材料的范围和办法 / investigation | 查阅范围和办法由最高人民法院规定，是规范制定权限/程序；主体不是人民法院泛称，动作应提取“规定”。 |
| 26 | `civil-procedure-law-2021-a65-p0-root-173` | 65 | corrected | high | duty / 离婚案件当事人 / 出庭 / review | 离婚案件有诉讼代理人时本人仍应出庭是义务；原other、未标明和整句动作错误。“除不能表达意思”应进入exceptions。 |
| 27 | `civil-procedure-law-2021-a65-p0-root-174` | 65 | corrected | high | duty / 离婚案件当事人 / 向人民法院提交书面意见 / review | 特殊原因无法出庭时提交书面意见义务成立；主体应明确为离婚案件当事人，并继承root-173。 |
| 28 | `civil-procedure-law-2021-a66-p0-root-175` | 66 | corrected | medium | definition / 未标明 / 证据包括当事人的陈述、书证、物证、视听资料、电子数据、证人证言、鉴定意见、勘验笔录 / general | “证据包括”是定义主干，但原引文只有清单 stem。应扩展为八类证据完整定义，并将root-176至183并入。 |
| 29 | `civil-procedure-law-2021-a66-p1-一-176` | 66 | rejected | high | 拒绝独立实例；去向见证据 | 仅是“证据”定义清单第一项，不是独立义务或权限；并入root-175。 |
| 30 | `civil-procedure-law-2021-a66-p2-二-177` | 66 | rejected | high | 拒绝独立实例；去向见证据 | 仅是“证据”定义清单第二项；原条件错误复制第一项，应并入root-175。 |
| 31 | `civil-procedure-law-2021-a66-p3-三-178` | 66 | rejected | high | 拒绝独立实例；去向见证据 | 仅是“证据”定义清单第三项；原条件错误复制第一项，应并入root-175。 |
| 32 | `civil-procedure-law-2021-a66-p4-四-179` | 66 | rejected | high | 拒绝独立实例；去向见证据 | 仅是“证据”定义清单第四项；原条件错误复制第一项，应并入root-175。 |
| 33 | `civil-procedure-law-2021-a66-p5-五-180` | 66 | rejected | high | 拒绝独立实例；去向见证据 | 仅是“证据”定义清单第五项；原条件错误复制第一项，应并入root-175。 |
| 34 | `civil-procedure-law-2021-a66-p6-六-181` | 66 | rejected | high | 拒绝独立实例；去向见证据 | 仅是“证据”定义清单第六项；原条件错误复制第一项，应并入root-175。 |
| 35 | `civil-procedure-law-2021-a66-p7-七-182` | 66 | rejected | high | 拒绝独立实例；去向见证据 | 仅是“证据”定义清单第七项；原条件错误复制第一项，应并入root-175。 |
| 36 | `civil-procedure-law-2021-a66-p8-八-183` | 66 | rejected | high | 拒绝独立实例；去向见证据 | 仅是“证据”定义清单第八项；原条件错误复制第一项，应并入root-175。 |
| 37 | `civil-procedure-law-2021-a66-p9-root-184` | 66 | corrected | medium | procedure / 人民法院 / 将查证属实的证据作为认定事实的根据 / pre_decision | “查证属实才能作为认定事实根据”是证据采用程序条件，不是当事人查证义务；主体应为人民法院，条件单列证据查证属实，并清除从第一项继承的污染。 |
| 38 | `civil-procedure-law-2021-a67-p0-root-185` | 67 | corrected | high | duty / 当事人 / 对自己提出的主张提供证据 / general | 当事人对自己主张承担举证责任是duty，不是other；动作应提取“提供证据”，条件只保留主张要件。 |
| 39 | `civil-procedure-law-2021-a67-p1-root-186` | 67 | corrected | high | duty / 人民法院 / 调查收集证据 / investigation | 法院调查收集证据义务成立；两种触发情形是“或者”关系，应合为一个完整条件并清除末尾主体残留。 |
| 40 | `civil-procedure-law-2021-a67-p2-root-187` | 67 | corrected | high | duty / 人民法院 / 按照法定程序全面地、客观地审查核实证据 / investigation | 法院审查核实证据义务成立；原conditions错误继承root-186的调查收集情形，本句并无该前提。 |
| 41 | `civil-procedure-law-2021-a68-p0-root-188` | 68 | confirmed_correct | high | 维持原实例 | 当事人及时提供证据的义务主体、动作、条件及引文均正确；“及时”已完整保留在action_key中。 |
| 42 | `civil-procedure-law-2021-a68-p1-root-189` | 68 | corrected | high | duty / 人民法院 / 确定当事人应当提供的证据及其期限 / general | 法院确定举证范围及期限的义务成立；原action只剩“提供的证据及其期限”，条件含主体残留。 |
| 43 | `civil-procedure-law-2021-a68-p1-root-190` | 68 | corrected | medium | permission / 当事人 / 向人民法院申请延长期限 / general | 同句含当事人申请延期与法院适当延长两个动作。本行保留当事人申请权限并收窄引文，法院延长应另拆；期限依赖root-189。 |
| 44 | `civil-procedure-law-2021-a68-p1-root-191` | 68 | corrected | high | duty / 人民法院 / 责令当事人说明理由 / general | 逾期举证时法院责令说明理由义务正确；条件应只保留“当事人逾期提供证据”，删除主体残留。 |
| 45 | `civil-procedure-law-2021-a68-p1-root-192` | 68 | corrected | high | permission / 人民法院 / 不予采纳该证据，或者采纳该证据但予以训诫、罚款 / review | 拒不说明或理由不成立时法院可不予采纳或采纳并训诫、罚款，权限成立；stage应为证据评价的review而非execution，并继承root-191。 |
| 46 | `civil-procedure-law-2021-a69-p0-root-193` | 69 | confirmed_correct | high | 维持原实例 | 法院收到证据材料后出具收据并记明事项、由经办人员签名盖章的义务完整，条件、动作、主体和引文正确。 |
| 47 | `civil-procedure-law-2021-a70-p0-root-194` | 70 | corrected | high | right / 人民法院 / 向有关单位和个人调查取证 / investigation | 法院调查取证权正确，但action_key混入后句“有关单位和个人”残片，应只保留调查取证动作。 |
| 48 | `civil-procedure-law-2021-a70-p0-root-195` | 70 | corrected | high | prohibition / 有关单位和个人 / 拒绝人民法院调查取证 / investigation | 不得拒绝调查取证的限制主体是有关单位和个人，不是人民法院；动作应明确拒绝对象，并继承root-194。 |
| 49 | `civil-procedure-law-2021-a70-p1-root-196` | 70 | confirmed_correct | high | 维持原实例 | 法院对有关单位和个人提出的证明文书辨别真伪、审查确定效力的义务正确。 |
| 50 | `civil-procedure-law-2021-a71-p0-root-197` | 71 | corrected | high | duty / 当事人 / 在法庭上出示证据并互相质证 / review | 证据出示与当事人质证是同一庭审阶段的复合义务；主体应为当事人，阶段应为review，不是未标明的general。 |
| 51 | `civil-procedure-law-2021-a71-p0-root-198` | 71 | corrected | medium | duty / 未标明 / 对涉及国家秘密、商业秘密和个人隐私的证据保密 / review | 涉及国家秘密、商业秘密和个人隐私的证据负保密义务；原文未明示义务主体，不宜伪标为“个人”，动作应只保留保密。 |
| 52 | `civil-procedure-law-2021-a71-p0-root-199` | 71 | corrected | medium | prohibition / 未标明 / 在公开开庭时出示涉及国家秘密、商业秘密和个人隐私的证据 / review | 公开开庭出示受限证据的禁止成立；主体同样未明示，条件应补“需要在法庭出示”，并继承root-198的保密义务。 |
| 53 | `civil-procedure-law-2021-a72-p0-root-200` | 72 | corrected | high | duty / 人民法院 / 作为认定事实的根据 / pre_decision | 公证证明作为事实根据的义务成立；action_key不应吞入但书，例外应完整写入exceptions，阶段应为pre_decision，priority不应覆盖基础义务。 |
| 54 | `civil-procedure-law-2021-a73-p0-root-201` | 73 | corrected | high | duty / 当事人 / 提交原件 / general | 提交书证原件义务主体是举证当事人，不是未标明；条件单列提交书证。 |
| 55 | `civil-procedure-law-2021-a73-p0-root-202` | 73 | corrected | high | duty / 当事人 / 提交原物 / general | 提交物证原物义务主体是举证当事人；与root-201是并列义务，不应继承为同一规则。 |
| 56 | `civil-procedure-law-2021-a73-p0-root-203` | 73 | corrected | high | permission / 当事人 / 提交复制品、照片、副本、节录本 / general | 确有困难时提交复制件等权限成立；主体应为当事人，并同时作为root-201和root-202原件的替代权限。 |
| 57 | `civil-procedure-law-2021-a73-p1-root-204` | 73 | corrected | high | duty / 当事人 / 附有中文译本 / general | 提交外文书证附中文译本是独立义务，不以提交原件/原物确有困难为条件；原条件与继承均错误，应回到书证义务root-201。 |
| 58 | `civil-procedure-law-2021-a74-p0-root-205` | 74 | corrected | high | duty / 人民法院 / 辨别真伪，并结合本案的其他证据，审查确定能否作为认定事实的根据 / pre_decision | 法院审查视听资料的义务正确；阶段应归pre_decision，条件不应遗漏对视听资料的审查对象。 |
| 59 | `civil-procedure-law-2021-a75-p0-root-206` | 75 | corrected | high | duty / 凡是知道案件情况的单位和个人 / 出庭作证 / review | 知道案件情况的单位和个人负有出庭作证义务，不是other；主体不得缩为个人，动作应提取“出庭作证”。 |
| 60 | `civil-procedure-law-2021-a75-p0-root-207` | 75 | corrected | high | duty / 有关单位的负责人 / 支持证人作证 / review | 单位负责人支持证人作证的义务正确；actor应为有关单位的负责人，不是个人。 |
| 61 | `civil-procedure-law-2021-a75-p1-root-208` | 75 | corrected | high | prohibition / 不能正确表达意思的人 / 作证 / review | 不能正确表达意思的人不能作证是作证资格禁止，不是other；主体和条件应分离。 |
| 62 | `civil-procedure-law-2021-a76-p0-root-209` | 76 | corrected | high | duty / 证人 / 出庭作证 / review | 经法院通知证人出庭作证义务正确；主体应为证人而非人民法院，阶段应为review。 |
| 63 | `civil-procedure-law-2021-a76-p0-root-210` | 76 | corrected | medium | permission / 证人 / 通过书面证言、视听传输技术或者视听资料等方式作证 / review | 替代作证方式须有法定情形并经法院许可，权限主体是证人，不是人民法院；应扩展引文纳入四项情形，并作为root-209的例外权限。 |
| 64 | `civil-procedure-law-2021-a76-p1-一-211` | 76 | rejected | high | 拒绝独立实例；去向见证据 | 仅是第76条替代作证方式的第一项适用情形，不是独立规范；并入root-210。 |
| 65 | `civil-procedure-law-2021-a76-p2-二-212` | 76 | rejected | high | 拒绝独立实例；去向见证据 | 仅是第76条替代作证方式的第二项适用情形；并入root-210。 |
| 66 | `civil-procedure-law-2021-a76-p3-三-213` | 76 | rejected | high | 拒绝独立实例；去向见证据 | 仅是第76条替代作证方式的第三项适用情形；并入root-210。 |
| 67 | `civil-procedure-law-2021-a76-p4-四-214` | 76 | rejected | high | 拒绝独立实例；去向见证据 | 仅是第76条替代作证方式的第四项适用情形；并入root-210。 |
| 68 | `civil-procedure-law-2021-a77-p0-root-215` | 77 | corrected | medium | effect / 败诉一方当事人 / 负担证人因履行出庭作证义务支出的交通、住宿、就餐等必要费用以及误工损失 / execution | 证人费用和误工损失由败诉方负担是法律效果，不是other；主体应为败诉一方当事人，动作提取负担内容。 |
| 69 | `civil-procedure-law-2021-a77-p0-root-216` | 77 | corrected | high | duty / 申请证人作证的当事人 / 先行垫付证人作证费用 / execution | 当事人申请证人作证时由其先行垫付是程序义务，不是other；并继承root-215的最终费用负担规则。 |
| 70 | `civil-procedure-law-2021-a77-p0-root-217` | 77 | corrected | high | duty / 人民法院 / 先行垫付证人作证费用 / execution | 法院通知证人作证时由法院先行垫付；原actor误为当事人、stage误为service，应改为法院执行费用的先行垫付义务。 |
| 71 | `civil-procedure-law-2021-a78-p0-root-218` | 78 | confirmed_correct | high | 维持原实例 | 法院结合其他证据审查当事人陈述能否作为事实根据的义务正确，主体、动作、条件和pre_decision阶段均适当。 |
| 72 | `civil-procedure-law-2021-a78-p1-root-219` | 78 | corrected | high | effect / 人民法院 / 根据证据认定案件事实 / pre_decision | 当事人拒绝陈述不影响法院依证据认定事实是程序法律效果，不是other；主体应为人民法院，条件单列拒绝陈述。 |
| 73 | `civil-procedure-law-2021-a79-p0-root-220` | 79 | confirmed_correct | high | 维持原实例 | 当事人就查明事实的专门性问题申请鉴定的权限正确，主体、动作、条件和引文完整。 |
| 74 | `civil-procedure-law-2021-a79-p0-root-221` | 79 | corrected | high | procedure / 双方当事人 / 协商确定具备资格的鉴定人 / investigation | 当事人申请鉴定后由双方协商确定鉴定人是程序规则，不是other；动作应提取协商确定，并继承root-220。 |
| 75 | `civil-procedure-law-2021-a79-p0-root-222` | 79 | corrected | high | procedure / 人民法院 / 指定鉴定人 / investigation | 协商不成时由法院指定鉴定人是程序规则；条件应为协商不成，动作提取指定，并继承root-221。 |
| 76 | `civil-procedure-law-2021-a79-p1-root-223` | 79 | corrected | high | duty / 人民法院 / 委托具备资格的鉴定人进行鉴定 / investigation | 法院在当事人未申请且认为需要时委托鉴定，义务主体是人民法院，不是当事人；条件应保留两个要件，阶段为investigation。 |
| 77 | `civil-procedure-law-2021-a80-p0-root-224` | 80 | corrected | high | right / 鉴定人 / 了解进行鉴定所需要的案件材料 / investigation | 鉴定人了解鉴定所需案件材料的权利成立；主体应补鉴定人，action删除 trailing“必要时”，self-inherited_from删除。 |
| 78 | `civil-procedure-law-2021-a80-p0-root-225` | 80 | corrected | high | permission / 鉴定人 / 询问当事人、证人 / investigation | 鉴定人必要时询问当事人、证人的权限成立；主体应补鉴定人，条件单列必要时，与root-224是并列权限而非继承。 |
| 79 | `civil-procedure-law-2021-a80-p1-root-226` | 80 | corrected | high | duty / 鉴定人 / 提出书面鉴定意见，在鉴定书上签名或者盖章 / investigation | 鉴定人提出书面意见并签名盖章的义务成立；主体应补鉴定人，原继承root-225错误，应独立成例。 |
| 80 | `civil-procedure-law-2021-a81-p0-root-227` | 81 | corrected | high | duty / 鉴定人 / 出庭作证 / review | 鉴定人出庭作证义务的两种触发情形是“或者”关系；主体应为鉴定人，不是当事人，阶段应为review。 |
| 81 | `civil-procedure-law-2021-a81-p0-root-228` | 81 | corrected | medium | effect / 人民法院 / 将鉴定意见作为认定事实的根据 / review | 鉴定人经通知拒不出庭时鉴定意见不得作为事实根据，是证据可采用性的法律效果，不是以人民法院为行为的prohibition；阶段应为review并继承root-227。 |
| 82 | `civil-procedure-law-2021-a81-p0-root-229` | 81 | corrected | high | permission / 支付鉴定费用的当事人 / 要求返还鉴定费用 / review | 支付鉴定费用当事人要求返还的权限成立；stage应为review而非service，并继承root-228的鉴定意见排除效果。 |
| 83 | `civil-procedure-law-2021-a82-p0-root-230` | 82 | corrected | high | permission / 当事人 / 申请人民法院通知有专门知识的人出庭，就鉴定人作出的鉴定意见或者专业问题提出意见 / review | 当事人申请通知专门知识人出庭的权限正确；出庭作证发生在review而非service。 |
| 84 | `civil-procedure-law-2021-a83-p0-root-231` | 83 | corrected | high | duty / 勘验人 / 出示人民法院的证件，并邀请当地基层组织或者当事人所在单位派人参加 / investigation | 勘验人出示证件并邀请有关人员参加的义务成立；主体应补勘验人，条件单列勘验物证或现场，阶段为investigation。 |
| 85 | `civil-procedure-law-2021-a83-p0-root-232` | 83 | corrected | medium | duty / 当事人或者当事人的成年家属 / 到场 / investigation | 本句前半为当事人/成年家属到场义务，后半为不到场不影响勘验的效果。本行保留义务并收窄引文；效果应另拆。 |
| 86 | `civil-procedure-law-2021-a83-p1-root-233` | 83 | corrected | high | duty / 有关单位和个人 / 保护现场，协助勘验工作 / investigation | 有关单位和个人依法院通知保护现场、协助勘验是义务，不是other；主体不得缩为个人，阶段应为investigation。 |
| 87 | `civil-procedure-law-2021-a83-p2-root-234` | 83 | corrected | high | duty / 勘验人 / 将勘验情况和结果制作笔录，由勘验人、当事人和被邀参加人签名或者盖章 / investigation | 勘验人制作笔录并由有关人员签名盖章的义务成立；主体应为勘验人，原条件错误继承root-233，应回到勘验语境root-231。 |
| 88 | `civil-procedure-law-2021-a84-p0-root-235` | 84 | corrected | high | permission / 当事人 / 在诉讼过程中向人民法院申请保全证据 / review | 当事人申请证据保全权限成立；action混入“人民法院也”残片，应删除并补“在诉讼过程中”条件。 |
| 89 | `civil-procedure-law-2021-a84-p0-root-236` | 84 | corrected | high | permission / 人民法院 / 主动采取保全措施 / review | 法院主动采取证据保全措施权限成立；条件应只保留证据可能灭失或以后难以取得，删除当事人残留。 |
| 90 | `civil-procedure-law-2021-a84-p1-root-237` | 84 | corrected | high | permission / 利害关系人 / 在提起诉讼或者申请仲裁前向证据所在地、被申请人住所地或者对案件有管辖权的人民法院申请保全证据 / review | 诉前/仲裁前证据保全申请主体是利害关系人，不是人民法院；条件应保留情况紧急与证据风险，time_scope保留起诉/仲裁前。 |
| 91 | `civil-procedure-law-2021-a84-p2-root-238` | 84 | corrected | medium | procedure / 人民法院 / 参照适用本法第九章保全的有关规定 / review | 证据保全其他程序参照适用第九章保全规定是法律适用程序；动作应提取“参照适用”，条件单列其他程序，并依赖三种保全途径。 |
| 92 | `civil-procedure-law-2021-a85-p0-root-239` | 85 | corrected | high | definition / 未标明 / 期间包括法定期间和人民法院指定的期间 / general | 期间分类是定义，不是以人民法院为行为主体的规则；actor应为未标明，action去除条号整句复述。 |
| 93 | `civil-procedure-law-2021-a85-p1-root-240` | 85 | corrected | high | definition / 未标明 / 期间以时、日、月、年计算 / general | 期间计算单位是定义性规则，不是other；主体未明示，动作保留计算规则。 |
| 94 | `civil-procedure-law-2021-a85-p1-root-241` | 85 | corrected | high | definition / 未标明 / 期间开始的时和日不计算在期间内 / general | 期间开始时和日不入期间是计算口径定义；actor未明示，动作不应整句复述。 |
| 95 | `civil-procedure-law-2021-a85-p2-root-242` | 85 | corrected | high | definition / 未标明 / 以法定休假日后的第一日为期间届满的日期 / general | 届满日遇法定休假日的顺延是期间计算规则；条件应分离，time_scope保留“法定休假日后的第一日”，不是泛称一日。 |
| 96 | `civil-procedure-law-2021-a85-p3-root-243` | 85 | corrected | medium | definition / 未标明 / 期间不包括在途时间；诉讼文书在期满前交邮的不算过期 / general | 在途时间排除与期满前交邮不算过期是复合期间计算规则；原definition可保留但actor不应为人民法院，动作和条件应结构化。 |
| 97 | `civil-procedure-law-2021-a86-p0-root-244` | 86 | rejected | high | 拒绝独立实例；去向见证据 | “不可抗拒”被误识别为禁止触发词，产生与root-245同span的虚假prohibition；真实规范是当事人申请顺延期限的权限，合并入root-245。 |
| 98 | `civil-procedure-law-2021-a86-p0-root-245` | 86 | corrected | high | permission / 当事人 / 申请顺延期限 / general | 当事人因法定事由耽误期限后可申请顺延，是permission不是prohibition；动作只保留申请顺延，条件补全，time_scope保留障碍消除后十日。法院决定应另拆。 |
| 99 | `civil-procedure-law-2021-a87-p0-root-246` | 87 | corrected | medium | duty / 人民法院 / 以送达回证证明诉讼文书送达 / service | 送达须有回证是法院/送达人的义务，受送达人记明日期并签名盖章是另一义务。本行保留送达回证义务并收窄引文；受送达人义务应另拆。 |
| 100 | `civil-procedure-law-2021-a87-p1-root-247` | 87 | corrected | high | effect / 受送达人 / 以受送达人在送达回证上的签收日期确定送达日期 / service | 签收日期即送达日期是送达法律效果，不是未标明主体的procedure；主体应为受送达人，条件单列签收，并继承root-246。 |

## 八、校验结论

- 输出JSONL共100行，norm_id与输入100/100一致、无重复、无遗漏。
- 所有非null `corrected_quote` 均为对应normalized条文连续子串；所有原引文亦通过连续子串校验。
- 所有corrected行均给出完整template与applicability；rejected/confirmed_correct行的修正字段为null。
- 本片未修改inventory、黄金集、源码、normalized原文或Lean文件。
