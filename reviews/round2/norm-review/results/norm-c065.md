# 民事诉讼法规范实例复核：norm-c065

## 一、范围、依据与口径

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c065.jsonl` 全部 **100** 个实例，覆盖《中华人民共和国民事诉讼法》（2023）第179—218条，尾号561—660。
- 原文核对：逐条比对 `data/normalized/civil-procedure-law-2023.json` 第179—218条；100/100原引文均为对应条文连续原文，`corrected_quote` 因此均为null。
- inventory核对：逐条读取 `data/semantic/inventory_v2.json` 中对应100条norm；100/100的template、applicability、span、inherited_from、table与compact切片一致。inventory中本法 `skipped_fragments=[]`。
- 交叉资料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两项major分别针对劳动合同法赔偿责任和立法法第111条备案审查，本片无直接重叠；但本片同样出现对象/法源冒充主体、连接词残片、条件污染、模态误判和错误继承，按“主体＋触发条件＋动作/法律效果＋阶段＋例外”逐条重建。
- 碎片情况：本片100条均为 `region=main`、`table={}`，不涉及附件三、税率表、事故等级表或表格碎片恢复。第211条十三项再审事由是正文规范条件，按“成员＋主干继承”保留。
- 官方法源：[国家法律法规数据库《中华人民共和国民事诉讼法》（2023）](https://flk.npc.gov.cn/detail?id=ff8081818a21dc13018b425303b7086d)。本轮以仓内官方来源快照为准，未另行联网改写原文。
- 判定口径：同句异主体/异动作保留现有拆分行并分别修正；同主体同模态的替代选项可合并表达；纯条件成员不当然拒绝，凡可独立检验的法定事由均保留并继承主干；纯噪声、重复span且同动作才拒绝。本片无此类拒绝对象。
- 只写本报告及 `norm-c065.jsonl`，未修改inventory、黄金集、源码、normalized原文或Lean文件。

## 二、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 4 | 4% |
| corrected | 96 | 96% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 91 |
| medium | 9 |
| low | 0 |

- 原引文100/100准确，无引文改写。
- 无rejected、无needs_legal_review；medium仅表示未明示行为主体的法律效果/例外规则或第217条隐含裁定主体的建模口径需首席复核，不是实体法疑义。

### corrected行纠正后模态分布

| modality | 数量 |
|---|---:|
| duty | 48 |
| effect | 9 |
| permission | 15 |
| procedure | 21 |
| prohibition | 1 |
| right | 2 |

### corrected行纠正后阶段分布

| stage | 数量 |
|---|---:|
| decision | 12 |
| execution | 3 |
| general | 2 |
| review | 77 |
| service | 2 |

## 三、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 同句拆分 | `a179-root-561/562` | 561保留法院制作调解书义务；562保留送达后撤销原判的法律效果。 |
| 同句拆分 | `a186-root-574/575` | 574保留法院终结特别程序并告知义务；575改为利害关系人另行起诉权限。 |
| 同句拆分 | `a204-root-611/612` | 611保留原所有人/继承人请求权；612保留法院审查属实后撤销原判义务。 |
| 同句拆分 | `a206-root-617/618/619`、`a208-root-621/622` | 分别保留申请执行、变更/重新调解、提起诉讼等不同主体或动作权限。 |
| 同句拆分 | `a210-root-625/626/627` | 分别保留向上级法院申请、向原审法院申请、申请不停止执行三种规范。 |
| 清单成员保留 | `a211-root-628`及`629—641` | 主干与十三项法定再审事由均保留；各项补全法院再审义务并继承628。 |
| 同句拆分 | `a212-root-642/643`、`a214-root-645—649`、`a215-root-650—654`、`a216-root-655/656`、`a218-root-658—660` | 按申请、审查、裁定、期限、审理程序分别保留并修正。 |
| 合并 | `a192-root-588` | 宣告失踪三个月与宣告死亡一年属同构期间规则，合于一行的time_scope分别标注。 |
| 合并 | `a217-root-657` | 原行只抽到但书；corrected_template合并中止执行主干与特定案件可不中止的例外，避免遗漏主规则。 |
| 合并 | `a215-root-654` | 本院再审、交其他法院再审、交原审法院再审为同主体同模态替代选项，合并表达。 |
| 拒绝 | 0 | 100条均有规范内容或规范主干/法定事由功能；无纯噪声、纯标题或同span同动作重复。 |

## 四、主要工程修复清单

| 字段/问题 | corrected行数 | 典型实例与修复 |
|---|---:|---|
| modality | 39 | other改为duty/procedure/effect/right；‘不可能生存’误判prohibition、终审/期限/不停止执行等效果误判other均纠正。 |
| actor_role | 53 | 清除‘法律’‘国家’‘组织’等伪主体；补全院长、利害关系人、双方当事人、对方当事人、中级以上法院等。 |
| action_key | 61 | 去除条号、项号、整句复述和‘也’‘但’等残片；补足申请、裁定、审理、法律效果及例外动作。 |
| stage | 77 | 特别程序案件审理、上诉、申请再审统一为review；判决/裁定为decision；执行申请为execution；送达通知为service。 |
| conditions | 96 | 删除主体/动作残留，补全起诉、申请、审查、驳回、时效及十三项再审事由。 |
| exceptions | 7 | 第181条本章优先、第187条选民资格例外、第200条申请人例外、第215条基层法院选择、第217条特定案件不中止执行均进入exceptions。 |
| time_scope | 18 | 保留第二审立案、选举日、公告期满、调解协议生效、收到申请书、裁判生效、知道或应当知道等起算点。 |
| inherited_from | 54 | 补全特别程序范围、申请材料、管辖路径、公告期间、再审事由、审查期限等真实依赖；删除错抄条件形成的继承。 |

### 抽取缺口（不改变本片100行覆盖）

1. 第179条首句‘第二审人民法院审理上诉案件，可以进行调解’的调解许可未进入本片。
2. 第206、208条中法院裁定调解协议有效/驳回申请、裁定拍卖变卖/驳回申请的职责未单独立例；本片保留的是当事人后续权限。
3. 第218条第二款‘人民法院审理再审案件，应当另行组成合议庭’未进入本片。
4. 第187条但书已作为578独立exception规则保留，同时在576、577的exceptions中复现；工程上需避免三处重复计数。

## 五、逐条裁决索引

| 行 | norm_id | 条 | verdict | confidence | 纠正后模态/主体/动作/阶段 | 证据与理由 |
|---:|---|---:|---|---|---|---|
| 1 | `civil-procedure-law-2023-a179-p0-root-561` | 179 | corrected | high | duty / 人民法院 / 制作调解书并由审判人员、书记员署名和加盖人民法院印章 / review | 制作调解书义务成立，但原条件为空且阶段应为第二审程序review；动作应保留署名、盖章两项法定要求。 |
| 2 | `civil-procedure-law-2023-a179-p0-root-562` | 179 | corrected | medium | effect / 未标明 / 原审人民法院的判决视为撤销 / decision | 这是调解书送达后的法律效果，不是人民法院的procedure动作；条件只应保留送达触发点，效果本身移至consequence。 |
| 3 | `civil-procedure-law-2023-a180-p0-root-563` | 180 | corrected | high | procedure / 第二审人民法院 / 裁定是否准许撤回上诉 / decision | 本条规范第二审法院对撤诉申请的裁定权，不是other；动作应去除条号和全句复述，并补齐两项时间/申请条件。 |
| 4 | `civil-procedure-law-2023-a181-p0-root-564` | 181 | corrected | high | procedure / 第二审人民法院 / 适用第一审普通程序 / review | 程序适用规则正确，但动作混入条号、条件为空；‘除依照本章规定外’是本章优先适用的例外，阶段应为上诉审review。 |
| 5 | `civil-procedure-law-2023-a182-p0-root-565` | 182 | corrected | medium | effect / 未标明 / 第二审人民法院的判决、裁定具有终审效力 / decision | 终审效力是法律效果，不是other；主体未实施独立行为，记未标明，条件应限定为第二审法院作出判决、裁定。 |
| 6 | `civil-procedure-law-2023-a183-p0-root-566` | 183 | corrected | high | duty / 人民法院 / 在第二审立案之日起三个月内审结 / review | 义务主体和动作正确，但上诉审理不是investigation；time_scope应保留第二审立案日起算点。 |
| 7 | `civil-procedure-law-2023-a183-p0-root-567` | 183 | corrected | high | procedure / 本院院长 / 批准延长审理期限 / review | 批准主体是本院院长而非人民法院；这是延长审理期限的审批程序，不是other，应继承第183条第一款审理期限规则。 |
| 8 | `civil-procedure-law-2023-a183-p1-root-568` | 183 | corrected | high | duty / 人民法院 / 在第二审立案之日起三十日内作出终审裁定 / review | 对裁定上诉的审理期限属于上诉审review，不是investigation；time_scope应保留第二审立案日起算点。 |
| 9 | `civil-procedure-law-2023-a184-p0-root-569` | 184 | corrected | high | procedure / 人民法院 / 适用本章规定 / general | 本章适用范围是程序规则；动作应去除条号，七类案件应逐项进入条件而非整句复述。 |
| 10 | `civil-procedure-law-2023-a184-p0-root-570` | 184 | corrected | high | procedure / 人民法院 / 适用本法和其他法律的有关规定 / general | ‘法律’是适用依据不是行为主体；主体应为审理特别程序案件的人民法院，条件只保留本章无规定，并继承本章适用范围。 |
| 11 | `civil-procedure-law-2023-a185-p0-root-571` | 185 | corrected | medium | effect / 未标明 / 依照本章程序审理的案件实行一审终审 / review | 一审终审是审级法律效果，不是单纯procedure；动作应去除条号，主体未实施独立行为，记未标明。 |
| 12 | `civil-procedure-law-2023-a185-p0-root-572` | 185 | corrected | high | duty / 人民法院 / 由审判员组成合议庭审理 / review | 合议庭组成是法院的审判组织义务，不是other；条件应仅保留案件类型，并继承特别程序一审终审语境。 |
| 13 | `civil-procedure-law-2023-a185-p0-root-573` | 185 | corrected | high | duty / 人民法院 / 由审判员一人独任审理 / review | 动作补足‘其他’并删除错抄的合议庭条件；‘其他案件’是排除前类案件的独任审理条件，继承特别程序语境而非继承前项动作。 |
| 14 | `civil-procedure-law-2023-a186-p0-root-574` | 186 | corrected | high | duty / 人民法院 / 裁定终结特别程序并告知利害关系人可以另行起诉 / decision | 法院终结特别程序并告知可另行起诉的义务完整，但动作应保留告知内容，条件去除主语残留，阶段为裁定decision。 |
| 15 | `civil-procedure-law-2023-a186-p0-root-575` | 186 | corrected | high | permission / 利害关系人 / 另行起诉 / review | 可以另行起诉的权利主体是利害关系人，不是人民法院；本行与574是同句拆分的不同主体规范，阶段应为另行起诉的review。 |
| 16 | `civil-procedure-law-2023-a187-p0-root-576` | 187 | corrected | high | duty / 人民法院 / 在立案之日起三十日内或者公告期满后三十日内审结 / review | 特别程序审理期限不是investigation；应补公告期满起算路径，并将选民资格案件但书纳入exceptions。 |
| 17 | `civil-procedure-law-2023-a187-p0-root-577` | 187 | corrected | high | procedure / 本院院长 / 批准延长审理期限 / review | 批准主体是本院院长而非人民法院；这是延长特别程序审理期限的审批程序，应继承576并保留选民资格案件例外。 |
| 18 | `civil-procedure-law-2023-a187-p0-root-578` | 187 | corrected | medium | effect / 未标明 / 不适用本条审理期限及延长规定 / review | 但书是选民资格案件的期限制外规则，不是无动作的other；保留为独立exception规则，并同时反映在576、577的exceptions中。 |
| 19 | `civil-procedure-law-2023-a188-p0-root-579` | 188 | corrected | high | permission / 公民 / 在选举日的五日以前向选区所在地基层人民法院起诉 / review | 起诉权限成立，但阶段应为选民资格案件review，time_scope应保留选举日这一锚点。 |
| 20 | `civil-procedure-law-2023-a189-p0-root-580` | 189 | corrected | high | duty / 人民法院 / 在选举日前审结 / review | 选民资格案件审结义务不是一般阶段；应补选举日前的时间范围。 |
| 21 | `civil-procedure-law-2023-a189-p1-root-581` | 189 | corrected | high | duty / 起诉人、选举委员会的代表和有关公民 / 参加审理 / review | 参加义务主体包括起诉人、选举委员会代表和有关公民，不能缩为公民；动作补足‘审理’语境。 |
| 22 | `civil-procedure-law-2023-a189-p2-root-582` | 189 | corrected | high | duty / 人民法院 / 在选举日前向选举委员会和起诉人送达判决书并通知有关公民 / service | 判决书送达和通知属于service阶段；条件不应只写判决书主体，time_scope应保留选举日前。 |
| 23 | `civil-procedure-law-2023-a190-p0-root-583` | 190 | corrected | high | procedure / 利害关系人 / 向下落不明人住所地基层人民法院提出宣告失踪申请 / review | 提出申请的主体是利害关系人而非下落不明公民；这是宣告失踪案件的程序规则，不是other，动作应去除条号。 |
| 24 | `civil-procedure-law-2023-a190-p1-root-584` | 190 | corrected | high | duty / 利害关系人 / 写明失踪的事实、时间和请求并附有公安机关或者其他有关机关关于该公民下落不明的书面证明 / review | 申请书义务主体是利害关系人而非公民；条件应保留申请语境和二年要件，并继承583的管辖路径。 |
| 25 | `civil-procedure-law-2023-a191-p0-root-585` | 191 | corrected | high | procedure / 利害关系人 / 向下落不明人住所地基层人民法院提出宣告死亡申请 / review | ‘不可能生存’被误拆为prohibition；本条是宣告死亡申请程序，主体为利害关系人，三种替代要件应完整保留。 |
| 26 | `civil-procedure-law-2023-a191-p1-root-586` | 191 | corrected | high | duty / 利害关系人 / 写明下落不明的事实、时间和请求并附有公安机关或者其他有关机关关于该公民下落不明的书面证明 / review | 申请书义务主体是利害关系人；三种死亡宣告要件不能被截断，并应继承585的申请程序。 |
| 27 | `civil-procedure-law-2023-a192-p0-root-587` | 192 | corrected | high | duty / 人民法院 / 发出寻找下落不明人的公告 / review | 受理后发出寻找公告的义务，主体、动作和条件正确，但阶段应由general改为特别程序审理review。 |
| 28 | `civil-procedure-law-2023-a192-p0-root-588` | 192 | corrected | medium | effect / 未标明 / 确定宣告失踪和宣告死亡的公告期间 / review | 本条是公告期间的法律效果，不是other；两类期间应分别保留在time_scope，并继承587的公告义务。 |
| 29 | `civil-procedure-law-2023-a192-p0-root-589` | 192 | corrected | medium | effect / 未标明 / 宣告死亡的公告期间为三个月 / review | ‘不可能生存’不是禁止触发词；本行是特殊情形下三个月公告期间的效果规则，主体记未标明并继承一般公告规则。 |
| 30 | `civil-procedure-law-2023-a192-p1-root-590` | 192 | corrected | high | duty / 人民法院 / 根据被宣告失踪、宣告死亡的事实是否得到确认作出宣告失踪、宣告死亡的判决或者驳回申请的判决 / decision | 原条件错抄上一句意外事件；本行应以公告期间届满为触发点，并继承587至589的公告期间规则。 |
| 31 | `civil-procedure-law-2023-a193-p0-root-591` | 193 | corrected | high | duty / 人民法院 / 作出新判决撤销原判决 / decision | 义务主体和动作正确，但条件末尾的‘人民法院’是主语残留，应拆为重新出现与申请两项条件。 |
| 32 | `civil-procedure-law-2023-a194-p0-root-592` | 194 | corrected | high | procedure / 利害关系人 / 向被继承人死亡时住所地或者主要遗产所在地基层人民法院提出指定遗产管理人申请 / review | 申请主体是利害关系人而非人民法院；这是指定遗产管理人案件的程序规则，动作应去除条号。 |
| 33 | `civil-procedure-law-2023-a194-p1-root-593` | 194 | corrected | high | duty / 利害关系人 / 写明被继承人死亡的时间、申请事由和具体请求并附有被继承人死亡的相关证据 / review | 申请书义务主体是利害关系人而非人民法院；应继承592的申请语境并保留争议条件。 |
| 34 | `civil-procedure-law-2023-a195-p0-root-594` | 195 | confirmed_correct | high | 维持原实例：duty / 人民法院 / 审查核实并按照有利于遗产管理的原则判决指定遗产管理人 / decision | 受理后审查核实并依有利于遗产管理原则判决指定的义务，主体、动作、条件和decision阶段均正确。 |
| 35 | `civil-procedure-law-2023-a196-p0-root-595` | 196 | corrected | high | permission / 人民法院 / 根据利害关系人或者本人的申请另行指定遗产管理人 / decision | 另行指定是审判中的decision而非execution；条件应去除法院主语残留并保留两类替代情形。 |
| 36 | `civil-procedure-law-2023-a197-p0-root-596` | 197 | corrected | high | permission / 人民法院 / 根据利害关系人的申请撤销其遗产管理人资格并依法指定新的遗产管理人 / decision | 撤销资格并另行指定属于decision；条件应去除法院残留，违法失职与严重侵害分列。 |
| 37 | `civil-procedure-law-2023-a198-p0-root-597` | 198 | corrected | high | procedure / 利害关系人或者有关组织 / 向该公民住所地基层人民法院提出认定公民无民事行为能力或者限制民事行为能力的申请 / review | 申请主体是利害关系人或者有关组织，不是被申请公民；应为程序规则并去除条号。 |
| 38 | `civil-procedure-law-2023-a198-p1-root-598` | 198 | corrected | high | duty / 利害关系人或者有关组织 / 写明该公民无民事行为能力或者限制民事行为能力的事实和根据 / review | 申请书义务主体是利害关系人或者有关组织；阶段应为review，并继承597的申请程序。 |
| 39 | `civil-procedure-law-2023-a199-p0-root-599` | 199 | corrected | high | duty / 人民法院 / 对被请求认定为无民事行为能力或者限制民事行为能力的公民进行鉴定 / review | 必要时进行鉴定的义务正确，但特别程序案件审理应归review而非一般阶段。 |
| 40 | `civil-procedure-law-2023-a199-p0-root-600` | 199 | corrected | high | duty / 人民法院 / 对鉴定意见进行审查 / review | 审查鉴定意见的义务正确，但特别程序案件审理阶段应为review。 |
| 41 | `civil-procedure-law-2023-a200-p0-root-601` | 200 | corrected | high | duty / 人民法院 / 由该公民的近亲属为代理人 / review | 近亲属代理义务正确，但‘但申请人除外’应进入exceptions而非action_key，阶段应为review。 |
| 42 | `civil-procedure-law-2023-a200-p0-root-602` | 200 | corrected | high | duty / 人民法院 / 指定其中一人为代理人 / review | 推诿时法院指定代理人是义务，不是other；条件只保留近亲属互相推诿，并继承601的代理框架。 |
| 43 | `civil-procedure-law-2023-a200-p0-root-603` | 200 | corrected | high | duty / 人民法院 / 询问本人的意见 / review | 询问义务主体是人民法院而非该公民；条件应补全健康情况许可，阶段为review。 |
| 44 | `civil-procedure-law-2023-a200-p1-root-604` | 200 | corrected | high | effect / 人民法院 / 判决该公民为无民事行为能力人或者限制民事行为能力人 / decision | 这是法院判决形成的法律效果，不是other；动作应去除条号和全句复述，仅保留事实根据条件。 |
| 45 | `civil-procedure-law-2023-a200-p1-root-605` | 200 | confirmed_correct | high | 维持原实例：duty / 人民法院 / 判决予以驳回 / decision | 无事实根据时判决驳回的义务，主体、动作、条件和decision阶段均正确。 |
| 46 | `civil-procedure-law-2023-a201-p0-root-606` | 201 | corrected | high | duty / 人民法院 / 作出新判决撤销原判决 / decision | 义务正确，但条件应去除法院主语残留，并将申请主体与原因消除两项要件分列。 |
| 47 | `civil-procedure-law-2023-a202-p0-root-607` | 202 | corrected | high | procedure / 公民、法人或者其他组织 / 向财产所在地基层人民法院提出认定财产无主申请 / review | 申请主体包括公民、法人或者其他组织，不能缩为公民；应为程序规则并去除条号。 |
| 48 | `civil-procedure-law-2023-a202-p0-root-608` | 202 | corrected | high | duty / 公民、法人或者其他组织 / 写明财产的种类、数量以及要求认定财产无主的根据 / review | 申请书义务主体应为公民、法人或者其他组织；阶段为review，并继承607的申请程序。 |
| 49 | `civil-procedure-law-2023-a203-p0-root-609` | 203 | corrected | high | duty / 人民法院 / 发出财产认领公告 / review | 受理并审查核实后发出认领公告的义务正确，但特别程序审理阶段应归review。 |
| 50 | `civil-procedure-law-2023-a203-p0-root-610` | 203 | corrected | high | procedure / 人民法院 / 判决认定财产无主 / decision | 判决主体是人民法院而非国家；应拆分判决动作与收归国有的法律后果，并继承609的认领公告程序。 |
| 51 | `civil-procedure-law-2023-a204-p0-root-611` | 204 | corrected | high | permission / 原财产所有人或者继承人 / 对财产提出请求 / review | 请求权主体是原财产所有人或者继承人，不是未标明；动作不应混入法院审查，time_scope应指向民法典诉讼时效。 |
| 52 | `civil-procedure-law-2023-a204-p0-root-612` | 204 | corrected | high | duty / 人民法院 / 作出新判决撤销原判决 / decision | 法院义务的条件不完整；应补请求权行使、时效及审查属实，并继承610、611。 |
| 53 | `civil-procedure-law-2023-a205-p0-root-613` | 205 | corrected | high | procedure / 双方当事人 / 自调解协议生效之日起三十日内共同向有管辖权的人民法院提出司法确认申请 / review | 申请主体是双方当事人而非调解组织；动作应去除条号，条件不能只有‘下列’，并保留三十日共同申请期间。 |
| 54 | `civil-procedure-law-2023-a205-p1-一-614` | 205 | corrected | high | procedure / 双方当事人 / 向作出邀请的人民法院提出司法确认申请 / review | 提出申请的主体是双方当事人；本项是先行调解的管辖路径，应继承613并补三十日条件。 |
| 55 | `civil-procedure-law-2023-a205-p2-二-615` | 205 | corrected | high | procedure / 双方当事人 / 向当事人住所地、标的物所在地、调解组织所在地的基层人民法院提出司法确认申请 / review | 申请主体是双方当事人而非调解组织；本项为自行调解的基层法院管辖路径，应继承613。 |
| 56 | `civil-procedure-law-2023-a205-p2-二-616` | 205 | corrected | high | procedure / 双方当事人 / 向相应的中级人民法院提出司法确认申请 / review | 申请主体是双方当事人而非调解组织；这是中级法院管辖的特别路径，条件不应错抄基层法院路径，应继承613、615。 |
| 57 | `civil-procedure-law-2023-a206-p0-root-617` | 206 | corrected | high | permission / 对方当事人 / 向人民法院申请执行 / execution | 申请执行主体是对方当事人而非人民法院；阶段应为execution，条件应保留协议有效和不履行两项触发要件。 |
| 58 | `civil-procedure-law-2023-a206-p0-root-618` | 206 | corrected | high | permission / 当事人 / 通过调解方式变更原调解协议或者达成新的调解协议 / review | 变更或重新达成调解协议是驳回后的可选权限；动作末尾‘也’应删除，阶段为review，条件去除主语残留。 |
| 59 | `civil-procedure-law-2023-a206-p0-root-619` | 206 | corrected | high | permission / 当事人 / 向人民法院提起诉讼 / review | 提起诉讼是驳回后的另一可选权限；阶段应为review，条件应完整保留不符合法律规定与裁定驳回。 |
| 60 | `civil-procedure-law-2023-a207-p0-root-620` | 207 | corrected | high | right / 担保物权人以及其他有权请求实现担保物权的人 / 依照民法典等法律向担保财产所在地或者担保物权登记地基层人民法院提出实现担保物权申请 / review | 权利主体是担保物权人及其他有权请求人，不是未标明；动作应补申请对象与管辖连接点，阶段为review。 |
| 61 | `civil-procedure-law-2023-a208-p0-root-621` | 208 | corrected | high | permission / 当事人 / 依据裁定向人民法院申请执行 / execution | 依据拍卖变卖裁定申请执行属于execution而非decision；条件应去除当事人主语残留并保留裁定前提。 |
| 62 | `civil-procedure-law-2023-a208-p0-root-622` | 208 | corrected | high | permission / 当事人 / 向人民法院提起诉讼 / review | 驳回后提起诉讼属于review；条件不应只保留主语残留，应继承620的申请语境。 |
| 63 | `civil-procedure-law-2023-a209-p0-root-623` | 209 | corrected | high | duty / 各级人民法院院长 / 提交审判委员会讨论决定 / review | 义务主体是各级人民法院院长而非‘法律’；审判监督程序应归review，条件分列生效裁判、确有错误和需要再审。 |
| 64 | `civil-procedure-law-2023-a209-p1-root-624` | 209 | corrected | high | right / 最高人民法院、上级人民法院 / 提审或者指令下级人民法院再审 / review | 提审和指令再审权主体是最高人民法院及上级人民法院，不是‘法律’；阶段应为review。 |
| 65 | `civil-procedure-law-2023-a210-p0-root-625` | 210 | corrected | high | permission / 当事人 / 向上一级人民法院申请再审 / review | 申请再审权限正确，但阶段应为审判监督review而非decision。 |
| 66 | `civil-procedure-law-2023-a210-p0-root-626` | 210 | corrected | high | permission / 当事人 / 向原审人民法院申请再审 / review | 向原审法院申请是替代管辖路径；条件末尾‘也’应删除，并继承625的申请再审语境。 |
| 67 | `civil-procedure-law-2023-a210-p0-root-627` | 210 | corrected | medium | effect / 未标明 / 不停止判决、裁定的执行 / review | 这是申请再审对执行效力的法律效果，不是other；主体未实施独立行为，条件只保留当事人申请再审。 |
| 68 | `civil-procedure-law-2023-a211-p0-root-628` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 主干义务正确，但条件应明确‘当事人的申请符合’，十三项事由由629至641分别具体化。 |
| 69 | `civil-procedure-law-2023-a211-p1-一-629` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（一）项是新的证据足以推翻原裁判的再审事由；本行补全法院再审义务并继承628。 |
| 70 | `civil-procedure-law-2023-a211-p2-二-630` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（二）项是基本事实缺乏证据证明的再审事由；不是孤立other，应继承628。 |
| 71 | `civil-procedure-law-2023-a211-p3-三-631` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（三）项是主要证据伪造的再审事由；不是孤立other，应继承628。 |
| 72 | `civil-procedure-law-2023-a211-p4-四-632` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（四）项是主要证据未经质证的再审事由；不是孤立other，应继承628。 |
| 73 | `civil-procedure-law-2023-a211-p5-五-633` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（五）项是客观不能收集主要证据、书面申请而法院未调查收集的再审事由；主体应为人民法院，阶段为review。 |
| 74 | `civil-procedure-law-2023-a211-p6-六-634` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（六）项是原裁判适用法律确有错误的再审事由；‘法律’不是行为主体，应继承628。 |
| 75 | `civil-procedure-law-2023-a211-p7-七-635` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（七）项是审判组织不合法或应回避而未回避的再审事由；条件被截断，主体不是组织，应继承628。 |
| 76 | `civil-procedure-law-2023-a211-p8-八-636` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（八）项是无诉讼行为能力人未由法定代理人代理或当事人因不可归责事由未参诉的再审事由；条件不能截断。 |
| 77 | `civil-procedure-law-2023-a211-p9-九-637` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（九）项是违法剥夺辩论权的再审事由；‘法律’不是行为主体，应继承628。 |
| 78 | `civil-procedure-law-2023-a211-p10-十-638` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（十）项是未经传票传唤而缺席判决的再审事由；‘法律’不是行为主体，应继承628。 |
| 79 | `civil-procedure-law-2023-a211-p11-十一-639` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（十一）项是遗漏或超出诉讼请求的再审事由；‘法律’不是行为主体，应继承628。 |
| 80 | `civil-procedure-law-2023-a211-p12-十二-640` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（十二）项是据以裁判的法律文书被撤销或变更的再审事由；‘法律’不是行为主体，应继承628。 |
| 81 | `civil-procedure-law-2023-a211-p13-十三-641` | 211 | corrected | high | duty / 人民法院 / 再审 / review | 第（十三）项是审判人员贪污受贿、徇私舞弊、枉法裁判的再审事由；主体应为人民法院而非审判人员，应继承628。 |
| 82 | `civil-procedure-law-2023-a212-p0-root-642` | 212 | confirmed_correct | high | 维持原实例：permission / 当事人 / 申请再审 / review | 调解书再审申请权限的主体、动作、条件、review阶段和引文均正确。 |
| 83 | `civil-procedure-law-2023-a212-p0-root-643` | 212 | corrected | high | duty / 人民法院 / 再审 / review | 应当再审义务正确，但‘审查属实’须绑定当事人对调解书申请再审的语境，不能孤立表述。 |
| 84 | `civil-procedure-law-2023-a213-p0-root-644` | 213 | corrected | high | prohibition / 当事人 / 申请再审 / review | 禁止再审的模态和主体正确，但阶段应为审判监督review而非decision。 |
| 85 | `civil-procedure-law-2023-a214-p0-root-645` | 214 | confirmed_correct | high | 维持原实例：duty / 当事人 / 提交再审申请书等材料 / review | 申请再审时提交材料的义务，主体、动作、条件和review阶段均正确。 |
| 86 | `civil-procedure-law-2023-a214-p0-root-646` | 214 | corrected | high | duty / 人民法院 / 自收到再审申请书之日起五日内将再审申请书副本发送对方当事人 / service | 发送副本是service行为；条件应为收到再审申请书，time_scope应保留收到起算点，并继承645。 |
| 87 | `civil-procedure-law-2023-a214-p0-root-647` | 214 | corrected | high | duty / 对方当事人 / 自收到再审申请书副本之日起十五日内提交书面意见 / review | 义务主体是对方当事人而非泛称当事人；条件应保留收到副本，time_scope应保留起算点，并继承646。 |
| 88 | `civil-procedure-law-2023-a214-p0-root-648` | 214 | corrected | medium | effect / 未标明 / 不影响人民法院审查 / review | 这是不提交意见对法院审查的法律效果，不是other；主体记未标明，条件去除动作残留并继承647。 |
| 89 | `civil-procedure-law-2023-a214-p0-root-649` | 214 | corrected | high | permission / 人民法院 / 要求申请人和对方当事人补充有关材料并询问有关事项 / review | 法院补充材料、询问事项的权限正确，但条件错抄‘不提交书面意见’；应改为审查再审申请并继承645。 |
| 90 | `civil-procedure-law-2023-a215-p0-root-650` | 215 | corrected | high | duty / 人民法院 / 自收到再审申请书之日起三个月内审查并依法裁定是否再审 / review | 三个月审查义务属于review；动作应区分审查与符合法律规定时裁定再审，条件补收到申请书，time_scope保留起算点。 |
| 91 | `civil-procedure-law-2023-a215-p0-root-651` | 215 | corrected | high | duty / 人民法院 / 裁定驳回申请 / review | 不符合法律规定时驳回是法院义务，不是other；条件只保留不符合法律规定，阶段为review并继承650。 |
| 92 | `civil-procedure-law-2023-a215-p0-root-652` | 215 | corrected | high | procedure / 本院院长 / 批准延长审查期限 / review | 批准主体是本院院长而非人民法院；这是审查期限延长审批程序，应继承650。 |
| 93 | `civil-procedure-law-2023-a215-p1-root-653` | 215 | corrected | high | procedure / 中级人民法院以上的人民法院 / 审理因当事人申请裁定再审的案件 / review | 审理主体是中级以上法院而非当事人；动作应去除全句复述，但书完整进入exceptions，阶段为review。 |
| 94 | `civil-procedure-law-2023-a215-p1-root-654` | 215 | corrected | high | permission / 最高人民法院、高级人民法院 / 由本院再审或者交其他人民法院再审或者交原审人民法院再审 / review | 本行遗漏本院再审和交其他法院再审两种方式；三种同主体同模态选项合并表达，条件去除‘也’残片，阶段为review。 |
| 95 | `civil-procedure-law-2023-a216-p0-root-655` | 216 | corrected | high | duty / 当事人 / 在判决、裁定发生法律效力后六个月内提出再审申请 / review | 申请期限属于review；动作应明确提出再审申请，条件不能为空，time_scope保留裁判生效起算点。 |
| 96 | `civil-procedure-law-2023-a216-p0-root-656` | 216 | corrected | high | duty / 当事人 / 自知道或者应当知道之日起六个月内提出再审申请 / review | 动作和条件被截断；应保留知道或应当知道起算点，并继承一般申请期限及四项特别事由。 |
| 97 | `civil-procedure-law-2023-a217-p0-root-657` | 217 | corrected | medium | procedure / 人民法院 / 裁定中止原判决、裁定、调解书的执行并对特定案件可以不中止执行 / execution | 原行只保留但书而漏掉中止执行主干；本行合并主规则与例外，主体按裁定主体补为人民法院，阶段为execution。 |
| 98 | `civil-procedure-law-2023-a218-p0-root-658` | 218 | corrected | high | permission / 当事人 / 上诉 / review | 上诉权正确，但条件末尾‘当事人’是主语残留；应完整保留第一审法院再审及一审程序条件，阶段为review。 |
| 99 | `civil-procedure-law-2023-a218-p0-root-659` | 218 | corrected | high | procedure / 人民法院 / 按照第二审程序审理 / review | ‘法律’不是行为主体；本行是第二审法院裁判再审后的二审程序及生效效果，动作与效果应分开，阶段为review。 |
| 100 | `civil-procedure-law-2023-a218-p0-root-660` | 218 | corrected | high | procedure / 上级人民法院 / 按照第二审程序审理 / review | 动作不应复述全句；应提取按二审程序审理，并将生效效果放入consequence，阶段为review并继承659的二审程序语境。 |

## 六、校验结论

- 输出JSONL共100行，norm_id与输入100/100一致、无重复、无遗漏。
- 所有原引文均为对应normalized条文连续子串；本片无需改写引文，故corrected_quote均为null。
- 所有corrected行均给出完整template与applicability；confirmed_correct行的修正字段为null。
- 所有inherited_from均指向本片存在的norm_id，无自继承、无跨文档错误继承。
- 本片未修改inventory、黄金集、源码、normalized原文或Lean文件。
