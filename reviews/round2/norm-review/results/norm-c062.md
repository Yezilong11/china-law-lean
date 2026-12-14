# 民事诉讼法规范实例复核：norm-c062

## 一、范围、依据与口径

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c062.jsonl` 全部 **100** 个实例，覆盖《中华人民共和国民事诉讼法》（2023）第92—121条，尾号261—360。
- 原文核对：逐条比对 `data/normalized/civil-procedure-law-2023.json`；100/100原引文均为对应条文连续原文。仅第101、109、110条主干因合并纯条件清单而扩展 `corrected_quote`，扩展引文同样通过连续子串校验。
- inventory核对：逐条读取 `data/semantic/inventory_v2.json` 中对应100条norm；将conditions/exceptions由对象还原为文本后，100/100的模态、主体、动作、阶段、条件、例外、期间、继承、table、region及span元数据与compact切片一致。该文书共943条规范，`skipped_fragments=[]`。
- 交叉资料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两项major分别针对劳动合同法赔偿责任和立法法第111条备案审查，本片无直接重叠；但本片同样存在对象/法源冒充主体、动作残片、条件污染、模态误判和错误继承，按“主体＋触发条件＋动作/法律效果＋阶段＋例外”逐条重建。
- 碎片情况：本片100条均为 `region=main`、`table={}`，不涉及附件三、税率表、事故等级表或表格碎片恢复。
- 官方法源：[国家法律法规数据库《中华人民共和国民事诉讼法》（2023）](https://flk.npc.gov.cn/detail?id=ff8081818a21dc13018b425303b7086d)。本轮以仓内官方来源快照为准。
- 判定口径：同句异主体/异模态保留现有拆分行并分别修正；纯条件清单成员并入主干后拒绝独立成例；有独立行为内容的处罚事由清单保留为具体禁止规范并继承主干；不为凑修正率而确认。纯重复span且动作退化的实例拒绝。
- 只写本报告及 `norm-c062.jsonl`，未修改inventory、黄金集、源码、normalized原文或Lean文件。

## 二、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 3 | 3% |
| corrected | 87 | 87% |
| rejected | 10 | 10% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 95 |
| medium | 5 |
| low | 0 |

- 原引文100/100准确；3条因清单合并而扩展引文，其余 `corrected_quote=null`。
- 无 `needs_legal_review`。medium仅表示复合程序承载、未明示效果主体或未明示办法制定机关等建模口径需首席复核，不是实体法疑义。

### 有效实例（confirmed+corrected）模态分布

| modality | 数量 |
|---|---:|
| duty | 31 |
| permission | 22 |
| prohibition | 15 |
| procedure | 8 |
| effect | 4 |
| liability | 6 |
| penalty | 3 |
| definition | 1 |

### 有效实例阶段分布

| stage | 数量 |
|---|---:|
| service | 10 |
| review | 22 |
| decision | 18 |
| execution | 38 |
| investigation | 1 |
| general | 1 |

## 三、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 同句拆分 | `a97-p0-root-269/270` | 保留审判员一人主持与合议庭主持两项并列权限；就地进行要求列为后续可拆程序义务。 |
| 同句拆分 | `a99-p0-root-274/275` | 自愿达成协议义务与法院不得强迫分别建模，删除自继承。 |
| 同句拆分 | `a103-p0-root-288/289` | 288保留保全/责令/禁止裁定权限；289专承载禁止当事人作出一定行为，主体由法院改为当事人。 |
| 重复抽取拒绝 | `a112-p0-root-316` | 与root-317同span，316把拘传条件当作动作并误标duty；拒绝316，保留并修正317。 |
| 替代条件清单合并 | `a101-p0-root-281`及`282—285` | 四项并入“可以不制作调解书”的完整替代条件，扩展主干引文；四个成员行拒绝独立成例。 |
| 替代条件清单合并 | `a109-p0-root-305`及`306—308` | 三类案件并入先予执行权限，扩展主干引文；三个成员行拒绝独立成例。 |
| 累积条件清单合并 | `a110-p0-root-309`及`310—311` | 两项并入必须先予执行裁定满足的累积条件，扩展主干引文；两个成员行拒绝独立成例。 |
| 处罚事由清单保留 | `a114`六项、`a117`四项 | 每项均有独立可检验的禁止行为，保留为具体prohibition并继承主干，不合并、不拒绝。 |
| 不当合并 | 0 | 未将不同主体、不同动作或不同法定事由合并成一条；仅合并无独立动作的纯条件清单。 |
| 拒绝 | 10 | 1条重复退化抽取＋9条纯条件清单成员；全部在证据中指明并入主干。 |

## 四、主要工程修复清单

| 字段/问题 | 典型实例与修复 |
|---|---|
| modality | other改为procedure/definition/effect；“可以拘传”由duty改permission；法院追刑条款的liability主体改为行为人；处罚幅度保留penalty。 |
| actor_role | 补送达法院、代为转交机关、被邀请单位、申请人、调解书效果主体；清除“法律”“机构”“工作人员”等伪主体；追刑与罚款责任主体与制裁机关分离。 |
| action_key | 去条号、项号、整句复述及“也”“或者”残片；补足转交、调解、保全、先予执行、复议和收费动作。 |
| stage | 送达归service，调解/复议/起诉收费归review，裁定与批准归decision，处罚和保全执行归execution，调查取证妨碍归investigation。 |
| conditions | 清除主体残留和跨句错误继承；补军人/监禁/强制教育、保全必要性、先予执行累积条件、恶意串通、协助执行等真实触发条件。 |
| exceptions | 第121条缓交、减交、免交申请作为诉讼费用义务的救济性例外，priority=exception。 |
| time_scope | 保留立即、及时、公告三十日、诉前、四十八小时、措施后三十日、复议期间、拘留十五日以下等期间与起算点。 |
| inherited_from | 删除第99条自继承；纠正第95条记录义务、第119条罚款拘留决定书、第103条担保条件等错误继承；补清单主干与具体事由的真实依赖。 |
| quote | 第101、109、110条主干扩展为含完整清单的连续原文；其余引文不改写。 |

## 五、抽取缺口与需首席复核事项

1. 第97条root-270保留合议庭主持权限；“尽可能就地进行”宜另拆为法院的附加程序要求。
2. 第100条root-279是署名、盖章、送达复合程序；如需分别验证审判人员、书记员与法院动作，可继续拆分。
3. 第113条root-320、第114条root-323/331、第115条root-333、第116条root-336的追究刑事责任，本稿以行为人为liability主体；若schema要求制裁机关字段，应另增enforcer而不改变责任主体。
4. 第117条root-337同时含责令履行义务与可罚款，本行以duty承载前置义务、罚款入consequence；后续可新增独立罚款permission。
5. medium共5条：第100条root-279的复合程序承载，第111条root-315、第119条root-354的未明示效果主体，第117条root-337的复合模态承载，以及第121条root-360未明示收费办法制定机关。
6. 第101、109、110条纯条件成员已并入主干并拒绝；若下游必须保留逐项证据，应在主干conditions中保留各项，而非把成员伪装成独立动作。

## 六、与两份历史缺陷报告的交叉核对

- **major-defects**：本片无劳动合同法赔偿责任或立法法第111条直接实例；但第92—94、97、99、103、112、114—117条再次出现同类主体错标、连接词残片、条件污染和错误继承。本稿逐条重建，未以审计候选数替代语义正确性。
- **skipped-fragments**：该报告统计的1,009个碎片不包含本片；本片全部为正文、table为空。第101、109、110条清单是正文规范条件，第114、117条清单是有独立行为内容的处罚事由，均不属skipped fragment。

## 七、逐条裁决索引

| 行 | norm_id | 条 | verdict | confidence | 纠正后模态/主体/动作/阶段 | 证据与理由 |
|---:|---|---:|---|---|---|---|
| 1 | `civil-procedure-law-2023-a92-p0-root-261` | 92 | corrected | high | procedure / 人民法院 / 通过其所在部队团以上单位的政治机关转交 / service | 第92条（normalized L1251）：军人为受送达人时，转交机关是部队团以上单位的政治机关；送达行为主体应依本节语境补为人民法院。原actor=未标明、action含条号且conditions复述全句。 |
| 2 | `civil-procedure-law-2023-a93-p0-root-262` | 93 | corrected | high | procedure / 人民法院 / 通过其所在监所转交 / service | 第93条（normalized L1265）：监禁人员送达的转交途径是其所在监所；行为主体是送达法院，不是受送达人或监所。原动作含条号并复述全句。 |
| 3 | `civil-procedure-law-2023-a93-p1-root-263` | 93 | corrected | high | procedure / 人民法院 / 通过其所在强制性教育机构转交 / service | 第93条（normalized L1265）：强制性教育机构只是转交途径，不是送达行为主体；actor=机构错误。动作补足转交语境，条件只保留受送达人状态。 |
| 4 | `civil-procedure-law-2023-a94-p0-root-264` | 94 | corrected | high | duty / 代为转交的机关、单位 / 立即交受送达人签收 / service | 第94条（normalized L1279）：义务主体是代为转交的机关、单位；立即交付签收与送达日期确定是两个字段。原actor未标明，动作混入日期效果。 |
| 5 | `civil-procedure-law-2023-a95-p0-root-265` | 95 | corrected | high | duty / 人民法院 / 公告送达 / service | 第95条（normalized L1293）：满足下落不明或其他方式无法送达时，公告送达是法定兜底程序；原procedure过弱，动作含条号，两个替代条件应分开。 |
| 6 | `civil-procedure-law-2023-a95-p0-root-266` | 95 | corrected | high | effect / 未标明 / 视为送达 / service | 第95条（normalized L1293）：这是公告期间届满的送达效果，不是程序动作；time_scope应保留发出公告之日起三十日，并继承公告送达规则root-265。 |
| 7 | `civil-procedure-law-2023-a95-p1-root-267` | 95 | corrected | high | duty / 人民法院 / 在案卷中记明公告送达的原因和经过 / service | 第95条（normalized L1293）：记明原因和经过是法院的案卷记录义务；其条件是采用公告送达，不是已经经过三十日。原inherited_from错指root-266，应回到root-265。 |
| 8 | `civil-procedure-law-2023-a96-p0-root-268` | 96 | corrected | high | duty / 人民法院 / 分清是非，进行调解 / review | 第96条（normalized L1307）：本条是法院在自愿、事实清楚基础上分清是非并调解的审判程序义务，不是other；阶段应为调解/审判review，条件须保留自愿与事实清楚。 |
| 9 | `civil-procedure-law-2023-a97-p0-root-269` | 97 | corrected | high | permission / 人民法院 / 由审判员一人主持调解 / review | 第97条（normalized L1320）：审判员一人主持是法院的调解方式权限；原action以“也”残片结尾，conditions漏掉调解语境，stage应由general改review。 |
| 10 | `civil-procedure-law-2023-a97-p0-root-270` | 97 | corrected | high | permission / 人民法院 / 由合议庭主持调解 / review | 第97条（normalized L1320）：合议庭主持是与root-269并列的调解方式权限，不是重复；动作去掉连接残片并补调解对象，阶段改review。“尽可能就地进行”宜另拆为附加程序要求。 |
| 11 | `civil-procedure-law-2023-a97-p1-root-271` | 97 | corrected | high | permission / 人民法院 / 用简便方式通知当事人、证人到庭 / review | 第97条（normalized L1320）：简便通知是调解中的法院权限，不是独立送达阶段；补调解条件，stage由service改review。 |
| 12 | `civil-procedure-law-2023-a98-p0-root-272` | 98 | corrected | high | permission / 人民法院 / 邀请有关单位和个人协助 / review | 第98条（normalized L1333）：邀请协助的权限主体是法院；补人民法院进行调解条件，阶段由general改review。 |
| 13 | `civil-procedure-law-2023-a98-p0-root-273` | 98 | corrected | high | duty / 被邀请的单位和个人 / 协助人民法院进行调解 / review | 第98条（normalized L1333）：义务主体包括被邀请的单位和个人，原actor=个人遗漏单位；条件是受到邀请，阶段为review，并真实继承邀请权限root-272。 |
| 14 | `civil-procedure-law-2023-a99-p0-root-274` | 99 | corrected | high | duty / 调解双方当事人 / 自愿达成调解协议 / review | 第99条（normalized L1346）：“必须双方自愿”约束调解双方当事人；原actor未标明、action仅“双方自愿”不成动作，且inherited_from自继承应删除。 |
| 15 | `civil-procedure-law-2023-a99-p0-root-275` | 99 | corrected | high | prohibition / 人民法院 / 强迫当事人达成调解协议 / review | 第99条（normalized L1346）：“不得强迫”的禁止主体是主持调解的人民法院，不是未标明；动作补强迫对象，并作为自愿达成协议规则的边界继承root-274。 |
| 16 | `civil-procedure-law-2023-a99-p0-root-276` | 99 | corrected | high | prohibition / 调解当事人 / 约定违反法律规定的调解协议内容 / review | 第99条（normalized L1346）：禁止的是当事人在调解协议中约定违法内容；原actor未标明、action仅“违反法律规定”。该句可独立适用，删除对root-275的错误继承。 |
| 17 | `civil-procedure-law-2023-a100-p0-root-277` | 100 | corrected | high | duty / 人民法院 / 制作调解书 / review | 第100条（normalized L1359）：制作调解书义务正确，但触发条件“调解达成协议”不能丢失；阶段为调解review而非general。 |
| 18 | `civil-procedure-law-2023-a100-p0-root-278` | 100 | corrected | high | duty / 人民法院 / 写明诉讼请求、案件的事实和调解结果 / review | 第100条（normalized L1359）：本句规定调解书内容义务；补制作调解书条件并继承root-277，stage=review原本正确。 |
| 19 | `civil-procedure-law-2023-a100-p1-root-279` | 100 | corrected | medium | procedure / 人民法院 / 由审判人员、书记员署名，加盖人民法院印章，送达双方当事人 / service | 第100条（normalized L1359）：这是法院主导、审判人员与书记员参与的署名—盖章—送达复合程序；原actor=人员过窄，整句不应同时充当action和condition。复合主体暂由法院规则承载。 |
| 20 | `civil-procedure-law-2023-a100-p2-root-280` | 100 | corrected | high | effect / 调解书 / 经双方当事人签收后具有法律效力 / service | 第100条（normalized L1359）：效力承受主体是调解书，不是作为签收人的当事人；模态应为effect，条件是双方签收，阶段为service并继承root-279。 |
| 21 | `civil-procedure-law-2023-a101-p0-root-281` | 101 | corrected | high | permission / 人民法院 / 不制作调解书 / review | 第101条（normalized L1372）：四项是“可以不制作调解书”的替代条件，不是四个独立动作；本行扩展引文纳入完整清单，root-282至285拒绝独立成例并并入本规则。 |
| 22 | `civil-procedure-law-2023-a101-p1-一-282` | 101 | rejected | high | 拒绝独立实例 | 第101条（normalized L1372）：仅列第101条第一款第（一）项“调解和好的离婚案件”，是不制作调解书权限的替代条件，没有独立动作；已并入root-281扩展后的完整规则。 |
| 23 | `civil-procedure-law-2023-a101-p2-二-283` | 101 | rejected | high | 拒绝独立实例 | 第101条（normalized L1372）：仅列第101条第一款第（二）项“调解维持收养关系的案件”，是不制作调解书权限的替代条件；已并入root-281。 |
| 24 | `civil-procedure-law-2023-a101-p3-三-284` | 101 | rejected | high | 拒绝独立实例 | 第101条（normalized L1372）：仅列第101条第一款第（三）项“能够即时履行的案件”，不是独立执行规则；已并入root-281的不制作调解书权限。 |
| 25 | `civil-procedure-law-2023-a101-p4-四-285` | 101 | rejected | high | 拒绝独立实例 | 第101条（normalized L1372）：仅列第101条第一款第（四）项“其他不需要制作调解书的案件”，是不制作调解书权限的兜底条件；已并入root-281。 |
| 26 | `civil-procedure-law-2023-a101-p5-root-286` | 101 | corrected | high | duty / 人民法院 / 将不需要制作调解书的协议记入笔录 / review | 第101条（normalized L1372）：记入笔录是法院义务，签名盖章后的效力是法律效果；原execution阶段错误，动作不应吞入效力结果，条件应继承第101条免制调解书情形。 |
| 27 | `civil-procedure-law-2023-a102-p0-root-287` | 102 | corrected | high | duty / 人民法院 / 及时判决 / decision | 第102条（normalized L1385）：调解未成或送达前反悔时法院应及时判决；两个替代触发条件应分开，条件去除法院主语残留，time_scope保留“及时”。 |
| 28 | `civil-procedure-law-2023-a103-p0-root-288` | 103 | corrected | high | permission / 人民法院 / 裁定对其财产进行保全、责令其作出一定行为或者禁止其作出一定行为 / decision | 第103条（normalized L1398）：原action以“或者”截断；本条是法院在申请和保全必要性下的裁定权限，条件应分开保留危险要件与申请要件，阶段为decision。 |
| 29 | `civil-procedure-law-2023-a103-p0-root-289` | 103 | corrected | high | prohibition / 当事人 / 作出被人民法院禁止的一定行为 / decision | 第103条（normalized L1398）：同句“禁止其作出一定行为”分支的被禁止主体是当事人，不是人民法院；模态应为prohibition，并继承root-288的保全裁定权限。 |
| 30 | `civil-procedure-law-2023-a103-p0-root-290` | 103 | corrected | high | permission / 人民法院 / 裁定采取保全措施 / decision | 第103条（normalized L1398）：无申请时法院在必要时仍可裁定保全；条件删除法院残留并保留无申请、必要时两项，继承root-288的保全语境。 |
| 31 | `civil-procedure-law-2023-a103-p1-root-291` | 103 | corrected | high | permission / 人民法院 / 责令申请人提供担保 / decision | 第103条（normalized L1398）：原conditions错误沿用root-290的无申请条件；本条适用于法院采取保全措施，担保权限与不提供担保的驳回结果应分字段，并覆盖有申请和无申请两条路径。 |
| 32 | `civil-procedure-law-2023-a103-p2-root-292` | 103 | confirmed_correct | high | 维持原实例 | 第103条（normalized L1398）：紧急情况下法院接受申请后四十八小时内作出裁定的义务，duty/人民法院、动作、decision阶段、条件及time_scope均与原文一致。 |
| 33 | `civil-procedure-law-2023-a103-p2-root-293` | 103 | corrected | high | duty / 人民法院 / 立即开始执行 / execution | 第103条（normalized L1398）：裁定采取保全后立即开始执行是执行阶段义务，不是decision；条件正确，继承root-292的裁定规则。 |
| 34 | `civil-procedure-law-2023-a104-p0-root-294` | 104 | corrected | high | permission / 利害关系人 / 在提起诉讼或者申请仲裁前，向被保全财产所在地、被申请人住所地或者对案件有管辖权的人民法院申请采取保全措施 / review | 第104条（normalized L1411）：诉前保全申请权主体是利害关系人，不是未标明；time_scope应保留起诉或申请仲裁前，法院地点选择与申请动作合并保留。 |
| 35 | `civil-procedure-law-2023-a104-p0-root-295` | 104 | corrected | high | duty / 申请人 / 提供担保 / decision | 第104条（normalized L1411）：提供担保义务主体是申请人；原action混入驳回结果，条件应回到诉前保全申请，继承root-294。 |
| 36 | `civil-procedure-law-2023-a104-p1-root-296` | 104 | confirmed_correct | high | 维持原实例 | 第104条（normalized L1411）：诉前保全中法院接受申请后四十八小时内作出裁定的义务，主体、动作、条件、decision阶段及time_scope均正确。 |
| 37 | `civil-procedure-law-2023-a104-p1-root-297` | 104 | corrected | high | duty / 人民法院 / 立即开始执行 / execution | 第104条（normalized L1411）：诉前保全裁定后的立即执行属于execution，不是decision；继承root-296的裁定规则。 |
| 38 | `civil-procedure-law-2023-a104-p2-root-298` | 104 | corrected | high | duty / 人民法院 / 解除保全 / decision | 第104条（normalized L1411）：未在三十日内依法起诉或申请仲裁时法院应解除保全；阶段为decision，条件去除法院主语残留，time_scope保留措施后三十日并继承诉前保全root-294。 |
| 39 | `civil-procedure-law-2023-a105-p0-root-299` | 105 | corrected | high | prohibition / 人民法院 / 保全超出请求的范围或者与本案有关的财物 / execution | 第105条（normalized L1424）：本条是保全范围的禁止性界限，不是other；被限制主体是采取保全的法院，动作应表达“超出”，阶段为execution。 |
| 40 | `civil-procedure-law-2023-a106-p0-root-300` | 106 | corrected | high | procedure / 人民法院 / 采取查封、扣押、冻结或者法律规定的其他方法进行财产保全 / execution | 第106条（normalized L1437）：“法律”是财产保全方法的规范来源，不是行为主体；本条是法院采取法定保全方法的执行程序，原other及整句动作不准确。 |
| 41 | `civil-procedure-law-2023-a106-p0-root-301` | 106 | confirmed_correct | high | 维持原实例 | 第106条（normalized L1437）：法院保全财产后立即通知被保全财产的人，duty/人民法院、动作、service阶段及条件均正确。 |
| 42 | `civil-procedure-law-2023-a106-p1-root-302` | 106 | corrected | high | prohibition / 人民法院 / 重复查封、冻结 / execution | 第106条（normalized L1437）：禁止重复查封、冻结属于保全执行措施，不是service；条件正确，继承root-300的保全方法规则。 |
| 43 | `civil-procedure-law-2023-a107-p0-root-303` | 107 | corrected | high | duty / 人民法院 / 裁定解除保全 / decision | 第107条（normalized L1450）：解除保全义务的主体、动作和decision阶段正确，但原conditions末尾残留“人民法院”；应拆为财产纠纷案件与被申请人提供担保两项。 |
| 44 | `civil-procedure-law-2023-a108-p0-root-304` | 108 | corrected | high | duty / 申请人 / 赔偿被申请人因保全所遭受的损失 / execution | 第108条（normalized L1463）：赔偿责任主体是申请人，不是未标明；原general阶段不能体现保全责任，应归execution，条件只保留申请有错误。 |
| 45 | `civil-procedure-law-2023-a109-p0-root-305` | 109 | corrected | high | permission / 人民法院 / 裁定先予执行 / decision | 第109条（normalized L1476）：三项是法院依申请裁定先予执行的替代案件范围，不是独立other动作；本行扩展完整引文，root-306至308拒绝独立成例并并入。 |
| 46 | `civil-procedure-law-2023-a109-p1-一-306` | 109 | rejected | high | 拒绝独立实例 | 第109条（normalized L1476）：仅列第109条第（一）项追索费用的案件范围，是先予执行权限的替代条件；已并入root-305完整规则。 |
| 47 | `civil-procedure-law-2023-a109-p2-二-307` | 109 | rejected | high | 拒绝独立实例 | 第109条（normalized L1476）：仅列第109条第（二）项追索劳动报酬的案件范围，没有独立动作；已并入root-305。 |
| 48 | `civil-procedure-law-2023-a109-p3-三-308` | 109 | rejected | high | 拒绝独立实例 | 第109条（normalized L1476）：仅列第109条第（三）项情况紧急的案件范围，不是独立执行义务；已并入root-305。 |
| 49 | `civil-procedure-law-2023-a110-p0-root-309` | 110 | corrected | high | duty / 人民法院 / 裁定先予执行 / decision | 第110条（normalized L1489）：两款是先予执行裁定必须同时满足的累积条件，不是独立other；本行扩展引文并合并root-310、311，动作补为法院裁定先予执行。 |
| 50 | `civil-procedure-law-2023-a110-p1-一-310` | 110 | rejected | high | 拒绝独立实例 | 第110条（normalized L1489）：仅列第110条第（一）项权利义务明确及严重影响生活生产经营的条件，是累积条件之一；已并入root-309。 |
| 51 | `civil-procedure-law-2023-a110-p2-二-311` | 110 | rejected | high | 拒绝独立实例 | 第110条（normalized L1489）：仅列第110条第（二）项被申请人有履行能力的条件，是累积条件之一；已并入root-309。 |
| 52 | `civil-procedure-law-2023-a110-p3-root-312` | 110 | corrected | high | permission / 人民法院 / 责令申请人提供担保 / decision | 第110条（normalized L1489）：原conditions仅为“下列”，未承接先予执行语境；担保权限与不提供担保的驳回结果应分字段，并继承root-309。 |
| 53 | `civil-procedure-law-2023-a110-p3-root-313` | 110 | corrected | high | duty / 申请人 / 赔偿被申请人因先予执行遭受的财产损失 / execution | 第110条（normalized L1489）：赔偿义务主体是申请人，不是人民法院；条件申请人败诉正确，阶段为execution并继承先予执行规则root-309。 |
| 54 | `civil-procedure-law-2023-a111-p0-root-314` | 111 | corrected | high | permission / 当事人 / 申请复议一次 / review | 第111条（normalized L1502）：复议权主体和动作正确，但复议属于review而非decision；条件保留不服裁定，原文“一次”已进入动作。 |
| 55 | `civil-procedure-law-2023-a111-p0-root-315` | 111 | corrected | medium | effect / 未标明 / 复议期间不停止裁定的执行 / review | 第111条（normalized L1502）：这是复议期间裁定继续执行的法律效果，不是当事人的程序动作；效果主体原文未明示，暂记未标明，阶段为review并继承root-314。 |
| 56 | `civil-procedure-law-2023-a112-p0-root-316` | 112 | rejected | high | 拒绝独立实例 | 第112条（normalized L1515）：与root-317同span、同一“可以拘传”规范；本行把拘传条件误作action并标为duty，属重复且退化抽取，拒绝独立实例。 |
| 57 | `civil-procedure-law-2023-a112-p0-root-317` | 112 | corrected | high | permission / 人民法院 / 拘传 / execution | 第112条（normalized L1515）：“可以拘传”是法院权限，不是duty；三项法定前提须全部保留，阶段为强制措施execution。root-316的重复误抽取已拒绝。 |
| 58 | `civil-procedure-law-2023-a113-p0-root-318` | 113 | corrected | high | duty / 诉讼参与人和其他人 / 遵守法庭规则 / review | 第113条（normalized L1528）：义务主体原文明确为诉讼参与人和其他人，不是未标明；遵守法庭规则发生于审判review阶段，动作正确。 |
| 59 | `civil-procedure-law-2023-a113-p1-root-319` | 113 | corrected | high | permission / 人民法院 / 予以训诫，责令退出法庭或者予以罚款、拘留 / execution | 第113条（normalized L1528）：处罚权限的主体、动作和execution阶段正确，但原conditions“人民法院对违反法庭规则的人”是缺少谓语的残片；条件应改为有人违反法庭规则。 |
| 60 | `civil-procedure-law-2023-a113-p2-root-320` | 113 | corrected | high | liability / 严重扰乱法庭秩序的行为人 / 依法追究刑事责任 / execution | 第113条（normalized L1528）：刑事责任承受者是严重扰乱法庭秩序的行为人，不是人民法院；原conditions复述全句，应只保留违法情形，动作与 consequence 分离。 |
| 61 | `civil-procedure-law-2023-a113-p2-root-321` | 113 | corrected | high | penalty / 人民法院 / 予以罚款、拘留 / execution | 第113条（normalized L1528）：情节较轻时罚款、拘留是法院适用的轻缓处罚；条件不应复述全句，动作只保留处罚，继承root-320的严重扰乱法庭秩序语境。 |
| 62 | `civil-procedure-law-2023-a114-p0-root-322` | 114 | corrected | high | permission / 人民法院 / 予以罚款、拘留 / execution | 第114条（normalized L1541）：主干是法院按情节裁量罚款、拘留的权限；“下列”必须具体化为六项行为之一，具体行为由root-324至329分别承载。 |
| 63 | `civil-procedure-law-2023-a114-p0-root-323` | 114 | corrected | high | liability / 构成犯罪的诉讼参与人或者其他人 / 依法追究刑事责任 / execution | 第114条（normalized L1541）：构成犯罪时被追责的是行为人，不是人民法院；条件须同时保留六项行为之一和构成犯罪，继承root-322。 |
| 64 | `civil-procedure-law-2023-a114-p1-一-324` | 114 | corrected | high | prohibition / 诉讼参与人或者其他人 / 伪造、毁灭重要证据，妨碍人民法院审理案件 / execution | 第114条（normalized L1541）：第（一）项是受制裁的具体禁止行为，不是孤立other；主体是行为人和人民法院，原actor=人民法院错误，动作去项号并继承主干。 |
| 65 | `civil-procedure-law-2023-a114-p2-二-325` | 114 | corrected | high | prohibition / 诉讼参与人或者其他人 / 以暴力、威胁、贿买方法阻止证人作证，或者指使、贿买、胁迫他人作伪证 / execution | 第114条（normalized L1541）：第（二）项具体禁止阻止作证和指使他人作伪证；主体是违法行为人，动作去项号并完整保留两类行为。 |
| 66 | `civil-procedure-law-2023-a114-p3-三-326` | 114 | corrected | high | prohibition / 诉讼参与人或者其他人 / 隐藏、转移、变卖、毁损已被查封、扣押的财产或者已被清点并责令其保管的财产，转移已被冻结的财产 / execution | 第114条（normalized L1541）：第（三）项是禁止非法处置已被保全财产的具体规范，不是procedure；主体是行为人，动作须覆盖查封扣押财产、清点保管财产和冻结财产三类对象。 |
| 67 | `civil-procedure-law-2023-a114-p4-四-327` | 114 | corrected | high | prohibition / 诉讼参与人或者其他人 / 对司法工作人员、诉讼参加人、证人、翻译人员、鉴定人、勘验人、协助执行的人进行侮辱、诽谤、诬陷、殴打或者打击报复 / execution | 第114条（normalized L1541）：第（四）项主体是实施侮辱、诽谤、诬陷、殴打或报复的行为人，不是“工作人员”；动作去项号并保留完整对象清单。 |
| 68 | `civil-procedure-law-2023-a114-p5-五-328` | 114 | corrected | high | prohibition / 诉讼参与人或者其他人 / 以暴力、威胁或者其他方法阻碍司法工作人员执行职务 / execution | 第114条（normalized L1541）：第（五）项是禁止阻碍司法工作人员执行职务的具体规则；主体是行为人，不是工作人员，动作去项号并继承主干。 |
| 69 | `civil-procedure-law-2023-a114-p6-六-329` | 114 | corrected | high | prohibition / 诉讼参与人或者其他人 / 拒不履行人民法院已经发生法律效力的判决、裁定 / execution | 第114条（normalized L1541）：第（六）项是拒不履行生效裁判的具体禁止规范；阶段为execution而非decision，主体是行为人，动作去项号。 |
| 70 | `civil-procedure-law-2023-a114-p7-root-330` | 114 | corrected | high | permission / 人民法院 / 对其主要负责人或者直接责任人员予以罚款、拘留 / execution | 第114条（normalized L1541）：对单位主要负责人或直接责任人处罚的条件是单位有前款行为；原条件混入法院主体，补具体前款范围并继承root-322。 |
| 71 | `civil-procedure-law-2023-a114-p7-root-331` | 114 | corrected | high | liability / 构成犯罪的单位主要负责人或者直接责任人员 / 依法追究刑事责任 / execution | 第114条（normalized L1541）：本句刑事责任主体是单位的主要负责人或直接责任人员，不是人民法院；条件补前款单位行为与构成犯罪，继承root-330。 |
| 72 | `civil-procedure-law-2023-a115-p0-root-332` | 115 | corrected | high | duty / 人民法院 / 驳回其请求 / decision | 第115条（normalized L1554）：本行保留法院驳回请求的裁判义务，阶段为decision；罚款、拘留是并行的制裁后果，放入consequence，条件去除法院主语残留。 |
| 73 | `civil-procedure-law-2023-a115-p0-root-333` | 115 | corrected | high | liability / 恶意串通的当事人 / 依法追究刑事责任 / execution | 第115条（normalized L1554）：刑事责任主体是恶意串通的当事人，不是人民法院；条件须保留恶意串通、侵害目的及构成犯罪，继承root-332。 |
| 74 | `civil-procedure-law-2023-a115-p1-root-334` | 115 | corrected | high | procedure / 人民法院 / 适用前款规定 / decision | 第115条（normalized L1554）：捏造事实起诉的当事人是违法行为人，不是适用法律的主体；人民法院适用前款，阶段为decision，并继承root-332、333。 |
| 75 | `civil-procedure-law-2023-a116-p0-root-335` | 116 | corrected | high | duty / 人民法院 / 根据情节轻重予以罚款、拘留 / execution | 第116条（normalized L1567）：罚款、拘留义务主体和动作正确；条件只保留恶意串通逃避履行义务，删除末尾法院主语残留。 |
| 76 | `civil-procedure-law-2023-a116-p0-root-336` | 116 | corrected | high | liability / 恶意串通逃避履行义务的被执行人或者他人 / 依法追究刑事责任 / execution | 第116条（normalized L1567）：被追责主体是恶意串通的被执行人或他人，不是人民法院；条件补构成犯罪并继承root-335。 |
| 77 | `civil-procedure-law-2023-a117-p0-root-337` | 117 | corrected | medium | duty / 人民法院 / 责令其履行协助义务 / execution | 第117条（normalized L1580）：原permission只覆盖罚款，遗漏“除责令其履行协助义务外”的强制前置义务；本行以duty承载责令履行，罚款权限入consequence，具体行为由root-338至341承载。 |
| 78 | `civil-procedure-law-2023-a117-p1-一-338` | 117 | corrected | high | prohibition / 有义务协助调查、执行的单位 / 拒绝或者妨碍人民法院调查取证 / investigation | 第117条（normalized L1580）：第（一）项是单位拒绝或妨碍调查取证的禁止规范，主体不是人民法院；阶段为investigation，继承root-337。 |
| 79 | `civil-procedure-law-2023-a117-p2-二-339` | 117 | corrected | high | prohibition / 有关单位 / 接到人民法院协助执行通知书后，拒不协助查询、扣押、冻结、划拨、变价财产 / execution | 第117条（normalized L1580）：第（二）项主体是负有协助执行义务的单位，不是人民法院；stage应由service改execution，动作去项号并保留通知后拒不协助的完整对象。 |
| 80 | `civil-procedure-law-2023-a117-p3-三-340` | 117 | corrected | high | prohibition / 有关单位 / 接到人民法院协助执行通知书后，拒不协助扣留被执行人的收入、办理有关财产权证照转移手续、转交有关票证、证照或者其他财产 / execution | 第117条（normalized L1580）：第（三）项是协助执行单位收到通知后拒不办理的禁止规范；原service阶段错误，主体应为有关单位，动作去项号。 |
| 81 | `civil-procedure-law-2023-a117-p4-四-341` | 117 | corrected | high | prohibition / 有义务协助调查、执行的单位 / 实施其他拒绝协助执行的行为 / execution | 第117条（normalized L1580）：第（四）项是拒绝协助执行的兜底禁止规范，不是孤立other；主体是负有义务的单位，动作补“实施行为”，继承root-337。 |
| 82 | `civil-procedure-law-2023-a117-p5-root-342` | 117 | corrected | high | permission / 人民法院 / 对其主要负责人或者直接责任人员予以罚款 / execution | 第117条（normalized L1580）：对单位主要负责人或直接责任人员罚款的权限正确；条件须具体化为单位有前款行为，去除法院主语残留并继承root-337。 |
| 83 | `civil-procedure-law-2023-a117-p5-root-343` | 117 | corrected | high | permission / 人民法院 / 予以拘留 / execution | 第117条（normalized L1580）：仍不履行协助义务时法院可以拘留；动作只保留拘留，条件正确，继承root-342的升级制裁语境。 |
| 84 | `civil-procedure-law-2023-a117-p5-root-344` | 117 | corrected | high | permission / 人民法院 / 向监察机关或者有关机关提出予以纪律处分的司法建议 / execution | 第117条（normalized L1580）：司法建议权限主体是人民法院；条件仍为不履行协助义务，原conditions只有该条件并不错误，但应继承前句制裁语境root-343。 |
| 85 | `civil-procedure-law-2023-a118-p0-root-345` | 118 | corrected | high | penalty / 受罚款处罚的个人 / 对个人处以十万元以下罚款 / execution | 第118条（normalized L1593）：这是个人罚款幅度规则；actor应明确为受罚个人，动作去除条号并与罚款幅度后果分离，原整句复述不构成精炼动作。 |
| 86 | `civil-procedure-law-2023-a118-p0-root-346` | 118 | corrected | high | penalty / 受罚款处罚的单位 / 对单位处以五万元以上一百万元以下罚款 / execution | 第118条（normalized L1593）：本条对象是单位，原actor=个人错误；动作补对单位罚款，罚款幅度放入consequence。 |
| 87 | `civil-procedure-law-2023-a118-p1-root-347` | 118 | corrected | high | definition / 被拘留人 / 拘留期限为十五日以下 / execution | 第118条（normalized L1593）：这是拘留期限的定义/上限，不是other；主体为被拘留人，time_scope保留十五日以下，阶段为execution。 |
| 88 | `civil-procedure-law-2023-a118-p2-root-348` | 118 | corrected | high | procedure / 人民法院 / 将被拘留的人交公安机关看管 / execution | 第118条（normalized L1593）：这是法院交付公安机关看管的执行程序；动作去除整句复述，条件只保留被拘留事实。 |
| 89 | `civil-procedure-law-2023-a118-p2-root-349` | 118 | corrected | high | permission / 人民法院 / 决定提前解除拘留 / execution | 第118条（normalized L1593）：提前解除拘留权限正确；条件去除法院主语残留并保留承认、改正两项，time_scope补拘留期间，继承root-348。 |
| 90 | `civil-procedure-law-2023-a119-p0-root-350` | 119 | corrected | high | duty / 人民法院 / 经院长批准后采取拘传、罚款或者拘留 / decision | 第119条（normalized L1606）：本条要求强制措施经院长批准，行为主体是采取措施的法院，批准者是院长；阶段为approval/decision，动作补完整措施对象。 |
| 91 | `civil-procedure-law-2023-a119-p1-root-351` | 119 | corrected | high | duty / 人民法院 / 发拘传票 / execution | 第119条（normalized L1606）：发拘传票义务主体是法院，不是未标明；补拘传条件并继承root-350的批准程序。 |
| 92 | `civil-procedure-law-2023-a119-p2-root-352` | 119 | corrected | high | duty / 人民法院 / 用决定书作出罚款或者拘留 / decision | 第119条（normalized L1606）：罚款、拘留决定书义务主体是法院；原inherited_from错指拘传票root-351，本句只依赖批准规则root-350，阶段为decision。 |
| 93 | `civil-procedure-law-2023-a119-p2-root-353` | 119 | corrected | high | permission / 受罚款、拘留决定约束的当事人 / 向上一级人民法院申请复议一次 / review | 第119条（normalized L1606）：复议权主体是受决定约束的当事人，不是未标明；条件明确罚款、拘留决定，阶段为review并继承root-352。 |
| 94 | `civil-procedure-law-2023-a119-p2-root-354` | 119 | corrected | medium | effect / 未标明 / 复议期间不停止执行 / review | 第119条（normalized L1606）：这是复议期间继续执行的法律效果，不是other；效果主体原文未明示，暂记未标明，阶段为review并继承root-353。 |
| 95 | `civil-procedure-law-2023-a120-p0-root-355` | 120 | corrected | high | duty / 人民法院 / 决定采取对妨害民事诉讼的强制措施 / decision | 第120条（normalized L1619）：强制措施决定权专属于人民法院；原actor未标明，动作应补决定对象，阶段为decision。 |
| 96 | `civil-procedure-law-2023-a120-p0-root-356` | 120 | corrected | high | liability / 实施非法拘禁他人或者非法私自扣押他人财产追索债务的单位或者个人 / 被依法追究刑事责任，或者被予以拘留、罚款 / execution | 第120条（normalized L1619）：违法追债者是责任承受主体，不是泛称个人；追刑、拘留、罚款是法律后果，模态应为liability，动作用被动表述避免把追诉当作违法者义务。 |
| 97 | `civil-procedure-law-2023-a121-p0-root-357` | 121 | corrected | high | duty / 当事人 / 按照规定交纳案件受理费 / review | 第121条（normalized L1632）：交纳受理费义务正确；条件补当事人进行民事诉讼，阶段为review。 |
| 98 | `civil-procedure-law-2023-a121-p0-root-358` | 121 | corrected | high | duty / 当事人 / 按照规定交纳其他诉讼费用 / review | 第121条（normalized L1632）：财产案件当事人还须交纳其他诉讼费用，是义务而非单纯procedure；动作去除“除交纳案件受理费外”的连接结构，条件保留财产案件并继承root-357。 |
| 99 | `civil-procedure-law-2023-a121-p1-root-359` | 121 | corrected | high | permission / 当事人 / 按照规定向人民法院申请缓交、减交或者免交 / review | 第121条（normalized L1632）：确有困难时申请缓、减、免交是诉讼费用义务的救济性例外；补priority=exception并继承root-357、358。 |
| 100 | `civil-procedure-law-2023-a121-p2-root-360` | 121 | corrected | medium | procedure / 未标明 / 另行制定收取诉讼费用的办法 / general | 第121条（normalized L1632）：这是授权另行制定收费办法的结构性程序条款；当事人不是制定主体，原文未明示制定机关，actor暂记未标明，阶段为general。 |

## 八、校验结论

- 输出JSONL共100行，norm_id与输入100/100一致、无重复、无遗漏。
- 100条原引文均为对应normalized条文连续子串；3条非null `corrected_quote` 亦通过连续子串校验。
- 所有corrected行均给出完整template与applicability；confirmed_correct与rejected行的修正字段为null。
- 所有inherited_from均指向本片存在的norm_id，无自继承、无跨文档错误继承。
- 本片未修改inventory、黄金集、源码、normalized原文或Lean文件。
