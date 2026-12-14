# 民事诉讼法规范实例复核：norm-c059

## 一、范围、依据与口径

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c059.jsonl` 全部 **100** 个实例，覆盖《中华人民共和国民事诉讼法》（2021）第276—291条及（2023）第1—34条。
- 原文核对：逐条比对 `data/normalized/civil-procedure-law-2021.json` 与 `data/normalized/civil-procedure-law-2023.json`；100/100原引文均为对应条文连续原文，`corrected_quote` 因此均为null。
- inventory核对：逐条读取 `data/semantic/inventory_v2.json` 中对应100条norm；100/100的template、applicability、span、inherited_from、table与compact切片一致。
- 交叉资料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两项major分别针对劳动合同法赔偿责任和立法法第111条备案审查，本片无直接重叠；但本片同样出现对象/法源冒充主体、连接词残片、条件污染、模态误判和错误继承，按“主体＋触发条件＋动作/法律效果＋阶段＋例外”逐条重建。
- 碎片情况：inventory中两份文书 `skipped_fragments=[]`；本片100条均为 `region=main`、`table={}`，不涉及附件三、税率表、事故等级表或表格碎片恢复。
- 官方法源：[2021年文本](https://flk.npc.gov.cn/detail?id=ff8081817ed766ea017ee6ab99ad1cbc)、[2023年文本](https://flk.npc.gov.cn/detail?id=ff8081818a21dc13018b425303b7086d)。本轮以仓内官方来源快照为准。
- 判定口径：同句异主体/异动作保留现有拆分行并分别修正；条文清单成员只有与主干共同构成可独立检验规则时才保留，并以inherited_from补全，不为凑修正率而拒绝。纯标题、重复span、无规范内容片段才拒绝；本片经复核没有此类实例。
- 只写本报告及 `norm-c059.jsonl`，未修改inventory、黄金集、源码、normalized原文或Lean文件。

## 二、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 6 | 6% |
| corrected | 94 | 94% |
| rejected | 0 | 0% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 95 |
| medium | 5 |
| low | 0 |

- 原引文100/100准确，无引文改写。
- 无rejected、无needs_legal_review；medium仅表示目的条款立法主体、复合司法协助阶段、未明示主体或版本效力差异的建模口径需首席复核，不是对规范文本的实体法疑义。

### corrected行纠正后模态分布

| modality | 数量 |
|---|---:|
| duty | 22 |
| effect | 4 |
| permission | 14 |
| procedure | 40 |
| prohibition | 6 |
| purpose | 2 |
| right | 6 |

### corrected行纠正后阶段分布

| stage | 数量 |
|---|---:|
| decision | 9 |
| execution | 7 |
| general | 19 |
| review | 59 |

## 三、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 同句拆分 | `a276-root-850` | 本行保留人民法院决定是否准许延期；当事人申请延期权限可作为后续新增实例。 |
| 同句拆分 | `a282-root-863/864` | 保留重新申请仲裁与向法院起诉两项权限，分别修正动作残片和阶段。 |
| 同句拆分 | `a284-p1-root-869/870/871` | 保留使领馆许可及两项禁止，主体分别修正，但书限制进入exceptions。 |
| 同句拆分 | `a286-root-876/877` | 保留特殊方式许可与违反中国法律的禁止，分别继承默认程序和许可语境。 |
| 同句拆分 | `a287-root-878/879`、`a288-root-881/882`、`a290-root-885/886` | 保留当事人申请与法院请求/办理的两条路径，纠正actor和阶段。 |
| 清单成员保留 | `a281`四项、`a19`三项、`a21`两项、`a23`四项、`a34`三项 | 每项均可与主干形成独立可检验的驳回执行或管辖规则；成员行补全动作并继承主干，不合并、不拒绝。 |
| 合并 | 0 | 未将不同主体、不同动作或不同法定事由合并成一条。 |
| 拒绝 | 0 | 100条均具规范内容或规范主干功能；没有纯噪声、纯标题或同span同动作重复。 |

## 四、主要工程修复清单

| 字段/问题 | corrected行数 | 典型实例与修复 |
|---|---:|---|
| modality | 54 | 第277、281、283、284、289、291条及2023年第1、2、5、6、8、11、16、18—34条将other/liability等改为effect、duty、right、purpose或procedure。 |
| actor_role | 69 | 第276、279、283、284、285、287—290条及2023年第4、5、6、15、17、22、27条补全当事人、使领馆、外国法院、具体法院等，清除“法律”“个人”等伪主体。 |
| action_key | 75 | 清除条号、项号、整句复述及“也”“但”“人民法院”等残片，补足裁定、管辖、承认执行、适用本法等动作。 |
| stage | 44 | 上诉、答辩、起诉、承认执行、管辖归review/execution/decision；复合司法协助记general，避免错记单一investigation或execution。 |
| conditions | 93 | 清除主体残留和跨句错误继承，补全仲裁协议、驳回执行事由、级别与地域管辖条件。 |
| exceptions | 4 | 第284条使领馆两项但书限制及“除前款规定的情况外”、第286条特殊方式合法性、第18条另有规定归入exceptions。 |
| time_scope | 3 | 第276条上诉/答辩保留送达或收到副本起算点，第291条保留自公布之日起。 |
| inherited_from | 33 | 删除root-869至871对root-868的错误继承；补第281条四项→主干、第284条前款例外、第286条许可/禁止、第19/21/23/34条成员→主干等真实依赖。 |

### 抽取缺口（不改变本片100行覆盖）

1. 第276条第三句当事人“申请延期”的权限宜从root-850法院决定规则另拆新增。
2. 第283条复合司法协助可按送达、调查取证、其他诉讼行为进一步拆分；当前以general保留完整范围。
3. 第289条root-883的承认裁判与发出执行令可依schema支持情况再拆为decision与execution两行。
4. 第2条目的条款、第17条报批备案复合动作仍是纲领/复合规则，后续若 schema 支持多动作可再细分。

## 五、需仲裁清单

| norm_id | 争点 | 本稿处理 |
|---|---|---|
| `civil-procedure-law-2021-a276-p0-root-850` | 当事人申请延期与法院决定是否同例 | 保留法院决定，申请权限列缺口 |
| `civil-procedure-law-2021-a283-p0-root-865` | 复合司法协助阶段 | 记general，避免固定为调查取证 |
| `civil-procedure-law-2021-a284-p0-root-867` | 未明示请求/提供机关 | 用功能性actor“请求和提供司法协助的机关” |
| `civil-procedure-law-2021-a284-p1-root-869` | 但书限制是否进入exceptions | 进入exceptions，另由870/871保留禁止 |
| `civil-procedure-law-2021-a289-p0-root-883` | 承认与执行令是否拆行 | 暂保留复合procedure，执行令入consequence |
| `civil-procedure-law-2021-a291-p0-root-887` | 条文“公布之日起”与normalized effective=2022-01-01 | 实例按条文保留，版本差异列工程校准 |
| `civil-procedure-law-2023-a1-p0-root-1` | 立法目的条款主体 | 按normalized authority记全国人民代表大会，medium |
| `civil-procedure-law-2023-a2-p0-root-2` | 复合法益任务条款主体 | 记未标明，medium |
| `civil-procedure-law-2023-a16-p0-root-23` | 在线诉讼许可主体 | 当事人仅作为同意条件，行为主体记未标明 |
| `civil-procedure-law-2021-a281`四项及2023年第19/21/23/34条清单 | 成员独立成例还是合并 | 保留成员并继承主干，确保每项可独立检验 |

## 六、与两份历史缺陷报告的交叉核对

- **major-defects**：本片无劳动合同法赔偿责任或立法法第111条直接实例；但第276、279、283、284、285、287—290条再次出现同类主体错标、动作残片、条件污染和阶段误判。本稿逐条重建，未以审计候选数替代语义正确性。
- **skipped-fragments**：该报告统计的1,009个碎片不包含本片；本片全部为正文、table为空。第281条情形清单和2023年管辖清单是正文规范条件，不是skipped fragment，按“成员＋主干继承”保留。

## 七、逐条裁决索引

| 行 | norm_id | 条 | verdict | confidence | 纠正后模态/主体/动作/阶段 | 证据与理由 |
|---:|---|---:|---|---|---|---|
| 1 | `civil-procedure-law-2021-a276-p0-root-848` | 276 | corrected | high | right / 在中华人民共和国领域内没有住所的当事人 / 在判决书、裁定书送达之日起三十日内提起上诉 / review | 上诉权主体是领域内无住所的当事人，不是人民法院；阶段应为上诉审review，time_scope应保留送达起算点。 |
| 2 | `civil-procedure-law-2021-a276-p0-root-849` | 276 | corrected | high | duty / 被上诉人 / 在三十日内提出答辩状 / review | 答辩义务主体是被上诉人，不是人民法院；阶段应为review，条件应去除主体残留并补全收到副本后的起算点。 |
| 3 | `civil-procedure-law-2021-a276-p0-root-850` | 276 | corrected | high | procedure / 人民法院 / 决定是否准许延期 / review | 本句规范人民法院对延期申请的决定权，当事人只是条件中的申请人；action_key不应复述全句。 |
| 4 | `civil-procedure-law-2021-a277-p0-root-851` | 277 | corrected | high | effect / 人民法院 / 不受本法第一百五十二条、第一百八十三条规定的期间限制 / review | 这是涉外审理期间的法律效果，不是other；action_key应去除条号，阶段应为review。 |
| 5 | `civil-procedure-law-2021-a278-p0-root-852` | 278 | corrected | high | prohibition / 当事人 / 向人民法院起诉 / review | 禁止起诉模态和主体正确，但阶段应为review；条件应去除末尾当事人并分成纠纷类型、仲裁协议、提交仲裁三项。 |
| 6 | `civil-procedure-law-2021-a278-p1-root-853` | 278 | corrected | high | permission / 当事人 / 向人民法院起诉 / review | 无法定仲裁协议时起诉权限成立；阶段应为review，条件中的当事人是条件主语而非actor_role。 |
| 7 | `civil-procedure-law-2021-a279-p0-root-854` | 279 | corrected | high | duty / 中华人民共和国的涉外仲裁机构 / 将当事人的申请提交被申请人住所地或者财产所在地的中级人民法院裁定 / decision | 应当提交保全申请的主体是涉外仲裁机构，不是当事人；当事人申请是触发条件，裁定阶段为decision。 |
| 8 | `civil-procedure-law-2021-a280-p0-root-855` | 280 | corrected | high | prohibition / 当事人 / 向人民法院起诉 / review | 禁止再行起诉成立；阶段应为review，条件应删除末尾当事人。 |
| 9 | `civil-procedure-law-2021-a280-p0-root-856` | 280 | corrected | high | permission / 对方当事人 / 向被申请人住所地或者财产所在地的中级人民法院申请执行 / execution | 申请执行主体是对方当事人，不是泛称当事人；条件应只保留对方不履行仲裁裁决。 |
| 10 | `civil-procedure-law-2021-a281-p0-root-857` | 281 | corrected | high | duty / 人民法院 / 裁定不予执行 / decision | 本条主干是人民法院经合议庭审查核实后裁定不予执行的义务，不是机构other；四项情形由root-858至861分别继承本主干。 |
| 11 | `civil-procedure-law-2021-a281-p1-一-858` | 281 | corrected | high | duty / 人民法院 / 裁定不予执行 / decision | 第（一）项是不予执行的具体法定事由，不是独立other动作；本行补全人民法院主体和裁定动作，并继承root-857。 |
| 12 | `civil-procedure-law-2021-a281-p2-二-859` | 281 | corrected | high | duty / 人民法院 / 裁定不予执行 / decision | 第（二）项是程序通知和陈述意见受阻的不予执行事由；阶段应为decision，主体应为人民法院，并继承root-857。 |
| 13 | `civil-procedure-law-2021-a281-p3-三-860` | 281 | corrected | high | duty / 人民法院 / 裁定不予执行 / decision | 第（三）项是仲裁庭组成或程序违反规则的不予执行事由；不是pre_decision的孤立other，应继承root-857。 |
| 14 | `civil-procedure-law-2021-a281-p4-四-861` | 281 | corrected | high | duty / 人民法院 / 裁定不予执行 / decision | 第（四）项是超越仲裁协议范围或仲裁机构无权仲裁的不予执行事由；actor应为人民法院，不是仲裁机构，并继承root-857。 |
| 15 | `civil-procedure-law-2021-a281-p5-root-862` | 281 | corrected | high | duty / 人民法院 / 裁定不予执行 / decision | 社会公共利益事由是人民法院认定后裁定不予执行的独立义务；action_key不应复述全句，条件只保留认定事由。 |
| 16 | `civil-procedure-law-2021-a282-p0-root-863` | 282 | corrected | high | permission / 当事人 / 根据双方达成的书面仲裁协议重新申请仲裁 / review | 重新申请仲裁是当事人权限；action_key末尾也字应删除，阶段应为review，并继承第281条不予执行事由。 |
| 17 | `civil-procedure-law-2021-a282-p0-root-864` | 282 | corrected | high | permission / 当事人 / 向人民法院起诉 / review | 向法院起诉是第282条另一可选权限，与root-863不是重复；阶段应为review，并继承第281条不予执行事由。 |
| 18 | `civil-procedure-law-2021-a283-p0-root-865` | 283 | corrected | high | permission / 人民法院和外国法院 / 相互请求，代为送达文书、调查取证以及进行其他诉讼行为 / general | 主体应包括人民法院和外国法院；本条复合送达、取证和其他诉讼行为，阶段宜记general而非单一investigation。 |
| 19 | `civil-procedure-law-2021-a283-p1-root-866` | 283 | corrected | high | duty / 人民法院 / 不予执行外国法院请求协助的事项 / review | 这是人民法院对损害主权、安全、社会公共利益的协助请求予以拒绝的义务，不是other；阶段应为review并继承root-865。 |
| 20 | `civil-procedure-law-2021-a284-p0-root-867` | 284 | corrected | high | duty / 请求和提供司法协助的机关 / 依照中华人民共和国缔结或者参加的国际条约所规定的途径进行 / general | 司法协助途径义务成立；actor应按“请求和提供司法协助”补为功能性机关主体，而不是未标明，动作和一般阶段保持。 |
| 21 | `civil-procedure-law-2021-a284-p0-root-868` | 284 | corrected | high | duty / 请求和提供司法协助的机关 / 通过外交途径进行 / general | 没有条约关系时通过外交途径是替代性义务，不是other；条件应只保留没有条约关系，并继承root-867。 |
| 22 | `civil-procedure-law-2021-a284-p1-root-869` | 284 | corrected | high | permission / 外国驻中华人民共和国的使领馆 / 向该国公民送达文书和调查取证 / general | 许可主体是外国驻华使领馆，不是未标明；action_key应删除但字，两项但书限制放入exceptions，且不再错误继承root-868。 |
| 23 | `civil-procedure-law-2021-a284-p1-root-870` | 284 | corrected | high | prohibition / 外国驻中华人民共和国的使领馆 / 违反中华人民共和国的法律 / general | 不得违反中国法的主体是外国驻华使领馆，不是公民；动作应配合送达和取证语境，并继承root-869。 |
| 24 | `civil-procedure-law-2021-a284-p1-root-871` | 284 | corrected | high | prohibition / 外国驻中华人民共和国的使领馆 / 采取强制措施 / general | 不得采取强制措施的主体是外国驻华使领馆，不是法律；应继承root-869的许可语境。 |
| 25 | `civil-procedure-law-2021-a284-p2-root-872` | 284 | corrected | high | prohibition / 任何外国机关或者个人 / 在中华人民共和国领域内送达文书、调查取证 / general | 主体应包括任何外国机关或者个人；除前款规定的情况外是例外，未经主管机关准许是条件，并真实继承root-869至871。 |
| 26 | `civil-procedure-law-2021-a285-p0-root-873` | 285 | corrected | high | duty / 外国法院 / 使请求书及其所附文件附有中文译本或者国际条约规定的其他文字文本 / general | 附译本的义务主体是请求方外国法院，不是受理请求的人民法院；条件应去除文件主体残留。 |
| 27 | `civil-procedure-law-2021-a285-p1-root-874` | 285 | confirmed_correct | high | 维持原实例 | 人民法院请求外国法院协助时附该国文字译本或条约规定文本的义务，主体、动作、条件和阶段均正确。 |
| 28 | `civil-procedure-law-2021-a286-p0-root-875` | 286 | corrected | high | procedure / 人民法院 / 依照中华人民共和国法律规定的程序提供司法协助 / general | 程序规则成立，但action_key混入条号和全句；应提取依照中国法律规定程序提供司法协助。 |
| 29 | `civil-procedure-law-2021-a286-p0-root-876` | 286 | corrected | high | permission / 人民法院 / 按照外国法院请求的特殊方式进行 / general | 特殊方式许可成立；action_key应删除但书残片，条件只保留外国法院请求，并继承root-875的默认程序规则。 |
| 30 | `civil-procedure-law-2021-a286-p0-root-877` | 286 | corrected | high | prohibition / 人民法院 / 采用违反中华人民共和国法律的特殊方式 / general | 禁止的是采用违反中国法律的特殊方式，不是抽象违反法律；应继承root-876的许可语境。 |
| 31 | `civil-procedure-law-2021-a287-p0-root-878` | 287 | corrected | high | permission / 当事人 / 直接向有管辖权的外国法院申请承认和执行 / execution | 第一条路径的行为主体是当事人，不是人民法院；action_key应删除也字，阶段应为execution。 |
| 32 | `civil-procedure-law-2021-a287-p0-root-879` | 287 | corrected | high | permission / 人民法院 / 依照中华人民共和国缔结或者参加的国际条约的规定，或者按照互惠原则，请求外国法院承认和执行 / execution | 第二条路径由人民法院请求外国法院承认和执行，模态正确；阶段应为execution，条件应去除主语残留。 |
| 33 | `civil-procedure-law-2021-a287-p1-root-880` | 287 | confirmed_correct | high | 维持原实例 | 涉外仲裁裁决在境外执行时由当事人直接向有管辖权外国法院申请的义务，主体、动作、条件、执行阶段和引文均正确。 |
| 34 | `civil-procedure-law-2021-a288-p0-root-881` | 288 | corrected | high | permission / 当事人 / 直接向中华人民共和国有管辖权的中级人民法院申请承认和执行 / execution | 当事人直接申请路径的主体是当事人，不是人民法院；action_key应删除也字，阶段应为execution。 |
| 35 | `civil-procedure-law-2021-a288-p0-root-882` | 288 | corrected | high | permission / 外国法院 / 依照该国与中华人民共和国缔结或者参加的国际条约的规定，或者按照互惠原则，请求人民法院承认和执行 / execution | 外国法院请求路径的主体是外国法院，不是人民法院；阶段应为execution。 |
| 36 | `civil-procedure-law-2021-a289-p0-root-883` | 289 | corrected | high | procedure / 人民法院 / 审查并裁定承认外国法院判决、裁定的效力 / decision | 承认外国裁判是审查后的程序处置；action_key不应复述条号和全句，执行令效果单列consequence，阶段为decision。 |
| 37 | `civil-procedure-law-2021-a289-p0-root-884` | 289 | corrected | high | duty / 人民法院 / 不予承认和执行 / decision | 拒绝承认和执行的主体是人民法院，不是法律；模态应为duty，条件去除动作残留并继承root-883。 |
| 38 | `civil-procedure-law-2021-a290-p0-root-885` | 290 | corrected | high | duty / 当事人 / 直接向被执行人住所地或者其财产所在地的中级人民法院申请承认和执行 / execution | 申请主体是当事人，不是人民法院；action_key应删除尾部人民法院残片。 |
| 39 | `civil-procedure-law-2021-a290-p0-root-886` | 290 | corrected | high | duty / 人民法院 / 依照中华人民共和国缔结或者参加的国际条约，或者按照互惠原则办理 / execution | 人民法院依条约或互惠原则办理的义务正确；条件应补足当事人申请语境，并继承root-885。 |
| 40 | `civil-procedure-law-2021-a291-p0-root-887` | 291 | corrected | medium | effect / 未标明 / 自公布之日起施行 / general | 这是施行与废止的法律效果，不是review中的other；time_scope按条文保留公布日起算，旧法废止写入consequence。normalized文档effective为2022-01-01，与条文字面存在版本效力差异，建议工程侧以文书元数据另行校准。 |
| 41 | `civil-procedure-law-2023-a1-p0-root-1` | 1 | corrected | medium | purpose / 全国人民代表大会 / 制定中华人民共和国民事诉讼法 / general | 第一条是立法目的条款，不是review中的other；立法主体按normalized文书authority补为全国人民代表大会，目的全文保留在action_text而非conditions。 |
| 42 | `civil-procedure-law-2023-a2-p0-root-2` | 2 | corrected | medium | purpose / 未标明 / 保护当事人诉讼权利，保证人民法院查明事实、分清是非、正确适用法律、及时审理民事案件，确认民事权利义务关系，制裁民事违法行为，保护当事人合法权益，教育公民守法，维护社会秩序、经济秩序，保障社会主义建设事业顺利进行 / general | 第二条是复合法益任务的目的条款，不是以当事人为行为主体的procedure；任务内容保留在action_key/action_text，阶段改为general。 |
| 43 | `civil-procedure-law-2023-a3-p0-root-3` | 3 | corrected | high | procedure / 人民法院 / 适用本法的规定 / review | 人民法院受理特定民事诉讼后适用本法是程序规则；action_key应提取适用本法的规定，案件范围作为条件。 |
| 44 | `civil-procedure-law-2023-a4-p0-root-4` | 4 | corrected | high | duty / 在中华人民共和国领域内进行民事诉讼的主体 / 遵守本法 / general | 遵守本法义务主体是领域内进行民事诉讼的主体，不是未标明；阶段应为general。 |
| 45 | `civil-procedure-law-2023-a5-p0-root-5` | 5 | corrected | high | effect / 外国人、无国籍人、外国企业和组织 / 有同等的诉讼权利义务 / review | 这是外国主体在华起诉应诉时的法律地位效果，不是other；actor不得缩为企业，条件只保留起诉应诉。 |
| 46 | `civil-procedure-law-2023-a5-p1-root-6` | 5 | corrected | high | procedure / 中华人民共和国人民法院 / 对该国公民、企业和组织的民事诉讼权利实行对等原则 / review | 对等原则的实施主体是人民法院，不是公民；action_key应提取实行对等原则，阶段为review。 |
| 47 | `civil-procedure-law-2023-a6-p0-root-7` | 6 | corrected | high | right / 人民法院 / 行使民事案件的审判权 / general | 审判权配置是人民法院的职权，不是other；action_key应去除条号并提取行使审判权。 |
| 48 | `civil-procedure-law-2023-a6-p1-root-8` | 6 | corrected | high | procedure / 人民法院 / 依照法律规定对民事案件独立进行审判 / review | 独立审判是程序原则；action_key不应复述全句，不受干涉的法律效果放入consequence，阶段应为review。 |
| 49 | `civil-procedure-law-2023-a7-p0-root-9` | 7 | confirmed_correct | high | 维持原实例 | 人民法院以事实为根据、以法律为准绳的审判义务，主体、动作、一般阶段和引文均正确。 |
| 50 | `civil-procedure-law-2023-a8-p0-root-10` | 8 | corrected | high | right / 民事诉讼当事人 / 享有平等的诉讼权利 / review | 平等诉讼权利是当事人的权利，不是other；action_key应去除条号并提取享有平等诉讼权利。 |
| 51 | `civil-procedure-law-2023-a8-p0-root-11` | 8 | corrected | high | duty / 人民法院 / 保障和便利当事人行使诉讼权利，对当事人在适用法律上一律平等 / review | 法院保障和便利诉讼权利的义务正确；原条件重复第一条平等原则，不是本句触发条件，应改为审理民事案件。 |
| 52 | `civil-procedure-law-2023-a9-p0-root-12` | 9 | corrected | high | duty / 人民法院 / 根据自愿和合法的原则进行调解 / review | 调解义务正确；阶段应为review，条件补足人民法院审理民事案件，去除主语残留。 |
| 53 | `civil-procedure-law-2023-a9-p0-root-13` | 9 | confirmed_correct | high | 维持原实例 | 调解不成时人民法院及时判决的义务，主体、动作、条件、decision阶段和引文均正确。 |
| 54 | `civil-procedure-law-2023-a10-p0-root-14` | 10 | corrected | high | procedure / 人民法院 / 依照法律规定实行合议、回避、公开审判和两审终审制度 / review | 诉讼制度程序规则正确；action_key不应复述条号全句，阶段应为review并补审理条件。 |
| 55 | `civil-procedure-law-2023-a11-p0-root-15` | 11 | corrected | high | right / 各民族公民 / 用本民族语言、文字进行民事诉讼 / review | 本民族语言文字诉讼权是权利，不是other；actor应明确各民族公民，action_key去除条号。 |
| 56 | `civil-procedure-law-2023-a11-p1-root-16` | 11 | corrected | high | duty / 人民法院 / 用当地民族通用的语言、文字进行审理和发布法律文书 / review | 义务主体和动作正确；条件末尾人民法院是主语残留，应只保留地区条件。 |
| 57 | `civil-procedure-law-2023-a11-p2-root-17` | 11 | corrected | high | duty / 人民法院 / 对不通晓当地民族通用的语言、文字的诉讼参与人提供翻译 / review | 提供翻译义务正确；原条件错误继承上一款的地区限定，本句仅以诉讼参与人不懂当地民族语言文字为条件。 |
| 58 | `civil-procedure-law-2023-a12-p0-root-18` | 12 | corrected | high | right / 当事人 / 进行辩论 / review | 辩论权正确；阶段应为review，条件应去除末尾当事人，只保留法院审理案件时。 |
| 59 | `civil-procedure-law-2023-a13-p0-root-19` | 13 | confirmed_correct | medium | 维持原实例 | 诚信原则作为民事诉讼义务成立；原文未明示具体义务主体，保留未标明适当，动作和阶段正确。 |
| 60 | `civil-procedure-law-2023-a13-p1-root-20` | 13 | corrected | high | right / 当事人 / 处分自己的民事权利和诉讼权利 / review | 处分权正确；在法律规定的范围内是合法性条件，不应混入action_key。 |
| 61 | `civil-procedure-law-2023-a14-p0-root-21` | 14 | confirmed_correct | high | 维持原实例 | 人民检察院对民事诉讼实行法律监督的职权，主体、动作、review阶段和引文均正确。 |
| 62 | `civil-procedure-law-2023-a15-p0-root-22` | 15 | corrected | high | permission / 机关、社会团体、企业事业单位 / 支持受损害的单位或者个人向人民法院起诉 / review | 支持起诉权限主体是机关、社会团体、企业事业单位，不是个人；阶段应为review，条件只保留损害行为。 |
| 63 | `civil-procedure-law-2023-a16-p0-root-23` | 16 | corrected | medium | permission / 未标明 / 通过信息网络平台在线进行民事诉讼活动 / review | 在线诉讼许可成立；当事人同意是条件，不是唯一行为主体，原文未明示完整行为主体，故保留未标明。 |
| 64 | `civil-procedure-law-2023-a16-p1-root-24` | 16 | corrected | high | effect / 未标明 / 与线下诉讼活动具有同等法律效力 / review | 这是在线诉讼与线下诉讼效力等同的法律效果，不是法律主体other；应继承root-23的在线诉讼许可。 |
| 65 | `civil-procedure-law-2023-a17-p0-root-25` | 17 | corrected | high | permission / 民族自治地方的人民代表大会 / 制定变通或者补充的规定 / general | 变通补充规定制定权主体是民族自治地方的人民代表大会，不是未标明；两项立法依据作为条件。 |
| 66 | `civil-procedure-law-2023-a17-p0-root-26` | 17 | corrected | high | duty / 自治区的人民代表大会 / 将自治区的规定报全国人民代表大会常务委员会批准 / general | 本句是自治区人民代表大会的报批义务，不是全国人大常委会的批准行为；应继承root-25。 |
| 67 | `civil-procedure-law-2023-a17-p0-root-27` | 17 | corrected | high | duty / 自治州、自治县的人民代表大会 / 将自治州、自治县的规定报省或者自治区的人民代表大会常务委员会批准，并报全国人民代表大会常务委员会备案 / general | 本句是自治州、自治县人民代表大会的报批备案义务，不是全国人大常委会程序；应继承root-25。 |
| 68 | `civil-procedure-law-2023-a18-p0-root-28` | 18 | corrected | high | procedure / 基层人民法院 / 管辖第一审民事案件 / review | 级别管辖是程序规则，不是other；actor应明确基层人民法院，action_key去除条号，例外写入exceptions。 |
| 69 | `civil-procedure-law-2023-a19-p0-root-29` | 19 | corrected | high | procedure / 中级人民法院 / 管辖第一审民事案件 / review | 级别管辖主干是程序规则；action_key不应复述条号，下列三项由root-30至32具体化。 |
| 70 | `civil-procedure-law-2023-a19-p1-一-30` | 19 | corrected | high | procedure / 中级人民法院 / 管辖第一审民事案件 / review | 重大涉外案件是中级人民法院级别管辖事由；本行补全管辖动作并继承root-29。 |
| 71 | `civil-procedure-law-2023-a19-p2-二-31` | 19 | corrected | high | procedure / 中级人民法院 / 管辖第一审民事案件 / review | 本辖区重大影响案件是中级人民法院级别管辖事由；不是孤立other，应继承root-29。 |
| 72 | `civil-procedure-law-2023-a19-p3-三-32` | 19 | corrected | high | procedure / 中级人民法院 / 管辖第一审民事案件 / review | 最高人民法院确定管辖的案件是中级人民法院级别管辖事由；本行补全动作并继承root-29。 |
| 73 | `civil-procedure-law-2023-a20-p0-root-33` | 20 | corrected | high | procedure / 高级人民法院 / 管辖第一审民事案件 / review | 高级人民法院级别管辖是程序规则；action_key去除条号，重大影响作为条件。 |
| 74 | `civil-procedure-law-2023-a21-p0-root-34` | 21 | corrected | high | procedure / 最高人民法院 / 管辖第一审民事案件 / review | 最高人民法院级别管辖主干是程序规则；下列二项由root-35、36具体化。 |
| 75 | `civil-procedure-law-2023-a21-p1-一-35` | 21 | corrected | high | procedure / 最高人民法院 / 管辖第一审民事案件 / review | 全国重大影响案件是最高人民法院级别管辖事由；补全管辖动作并继承root-34。 |
| 76 | `civil-procedure-law-2023-a21-p2-二-36` | 21 | corrected | high | procedure / 最高人民法院 / 管辖第一审民事案件 / review | 认为应当由本院审理是最高人民法院自行行使级别管辖的事由，不是duty孤立片段；应继承root-34。 |
| 77 | `civil-procedure-law-2023-a22-p0-root-37` | 22 | corrected | high | procedure / 被告住所地人民法院 / 管辖第一审民事案件 / review | 对公民诉讼的被告住所地管辖是程序规则；actor应为被告住所地人民法院，不是公民。 |
| 78 | `civil-procedure-law-2023-a22-p0-root-38` | 22 | corrected | high | procedure / 经常居住地人民法院 / 管辖第一审民事案件 / review | 经常居住地法院管辖是被告住所地管辖的替代规则；action_key补全并继承root-37。 |
| 79 | `civil-procedure-law-2023-a22-p1-root-39` | 22 | corrected | high | procedure / 被告住所地人民法院 / 管辖第一审民事案件 / review | 对法人或其他组织诉讼的被告住所地管辖是程序规则；actor应为法院，不是法人。 |
| 80 | `civil-procedure-law-2023-a22-p2-root-40` | 22 | corrected | high | procedure / 各该人民法院 / 行使管辖权 / review | 多个被告住所地或经常居住地分属辖区时各法院均有管辖权；action_key提取行使管辖权并继承root-37至39。 |
| 81 | `civil-procedure-law-2023-a23-p0-root-41` | 23 | corrected | high | procedure / 原告住所地人民法院 / 管辖第一审民事案件 / review | 原告住所地管辖主干是程序规则；四项由root-43至46具体化，action_key去除条号。 |
| 82 | `civil-procedure-law-2023-a23-p0-root-42` | 23 | corrected | high | procedure / 原告经常居住地人民法院 / 管辖第一审民事案件 / review | 原告经常居住地管辖是替代规则；补全管辖动作并继承root-41。 |
| 83 | `civil-procedure-law-2023-a23-p1-一-43` | 23 | corrected | high | procedure / 原告住所地人民法院或者原告经常居住地人民法院 / 管辖第一审民事案件 / review | 对境外居住者身份关系诉讼适用原告住所地管辖；补全法院主体和动作，并继承root-41、42。 |
| 84 | `civil-procedure-law-2023-a23-p2-二-44` | 23 | corrected | high | procedure / 原告住所地人民法院或者原告经常居住地人民法院 / 管辖第一审民事案件 / review | 对下落不明或宣告失踪者身份关系诉讼适用原告住所地管辖；补全动作并继承root-41、42。 |
| 85 | `civil-procedure-law-2023-a23-p3-三-45` | 23 | corrected | high | procedure / 原告住所地人民法院或者原告经常居住地人民法院 / 管辖第一审民事案件 / review | 对被采取强制性教育措施者诉讼适用原告住所地管辖；原execution阶段错误，应改review并继承root-41、42。 |
| 86 | `civil-procedure-law-2023-a23-p4-四-46` | 23 | corrected | high | procedure / 原告住所地人民法院或者原告经常居住地人民法院 / 管辖第一审民事案件 / review | 对被监禁者诉讼适用原告住所地管辖；补全动作并继承root-41、42。 |
| 87 | `civil-procedure-law-2023-a24-p0-root-47` | 24 | corrected | high | procedure / 被告住所地人民法院或者合同履行地人民法院 / 管辖第一审民事案件 / review | 合同纠纷地域管辖是程序规则；原execution阶段错误，actor应列出两个管辖法院。 |
| 88 | `civil-procedure-law-2023-a25-p0-root-48` | 25 | corrected | high | procedure / 被告住所地人民法院或者保险标的物所在地人民法院 / 管辖第一审民事案件 / review | 保险纠纷地域管辖是程序规则；action_key去除条号，actor列出两个管辖法院。 |
| 89 | `civil-procedure-law-2023-a26-p0-root-49` | 26 | corrected | high | procedure / 票据支付地人民法院或者被告住所地人民法院 / 管辖第一审民事案件 / review | 票据纠纷地域管辖是程序规则；action_key去除条号，actor列出两个管辖法院。 |
| 90 | `civil-procedure-law-2023-a27-p0-root-50` | 27 | corrected | high | procedure / 公司住所地人民法院 / 管辖第一审民事案件 / review | 公司纠纷由公司住所地法院管辖；actor应为公司住所地人民法院，不是公司。 |
| 91 | `civil-procedure-law-2023-a28-p0-root-51` | 28 | corrected | high | procedure / 运输始发地、目的地或者被告住所地人民法院 / 管辖第一审民事案件 / review | 运输合同纠纷地域管辖是程序规则；action_key去除条号，actor列出三个管辖连接点。 |
| 92 | `civil-procedure-law-2023-a29-p0-root-52` | 29 | corrected | high | procedure / 侵权行为地或者被告住所地人民法院 / 管辖第一审民事案件 / review | 侵权纠纷地域管辖是程序规则；action_key去除条号，actor列出两个管辖连接点。 |
| 93 | `civil-procedure-law-2023-a30-p0-root-53` | 30 | corrected | high | procedure / 事故发生地或者车辆、船舶最先到达地、航空器最先降落地或者被告住所地人民法院 / 管辖第一审民事案件 / review | 本条是事故损害赔偿诉讼的地域管辖，不是liability；consequence应清空，action_key提取管辖。 |
| 94 | `civil-procedure-law-2023-a31-p0-root-54` | 31 | corrected | high | procedure / 碰撞发生地、碰撞船舶最先到达地、加害船舶被扣留地或者被告住所地人民法院 / 管辖第一审民事案件 / review | 本条是海事事故损害赔偿诉讼的地域管辖，不是liability；consequence应清空并补全管辖动作。 |
| 95 | `civil-procedure-law-2023-a32-p0-root-55` | 32 | corrected | high | procedure / 救助地或者被救助船舶最先到达地人民法院 / 管辖第一审民事案件 / review | 海难救助费用诉讼地域管辖是程序规则；action_key去除条号，actor列出两个管辖法院。 |
| 96 | `civil-procedure-law-2023-a33-p0-root-56` | 33 | corrected | high | procedure / 船舶最先到达地、共同海损理算地或者航程终止地的人民法院 / 管辖第一审民事案件 / review | 共同海损诉讼地域管辖是程序规则；action_key去除条号，actor列出三个管辖连接点。 |
| 97 | `civil-procedure-law-2023-a34-p0-root-57` | 34 | corrected | high | procedure / 本条规定的人民法院 / 专属管辖 / review | 专属管辖主干是程序规则；action_key去除条号，三项由root-58至60具体化。 |
| 98 | `civil-procedure-law-2023-a34-p1-一-58` | 34 | corrected | high | procedure / 不动产所在地人民法院 / 专属管辖 / review | 不动产纠纷由不动产所在地法院专属管辖；action_key去除项号并继承root-57。 |
| 99 | `civil-procedure-law-2023-a34-p2-二-59` | 34 | corrected | high | procedure / 港口所在地人民法院 / 专属管辖 / review | 港口作业纠纷由港口所在地法院专属管辖；action_key去除项号并继承root-57。 |
| 100 | `civil-procedure-law-2023-a34-p3-三-60` | 34 | corrected | high | procedure / 被继承人死亡时住所地或者主要遗产所在地人民法院 / 专属管辖 / review | 继承遗产纠纷由被继承人死亡时住所地或主要遗产所在地法院专属管辖；action_key去除项号并继承root-57。 |

## 八、校验结论

- 输出JSONL共100行，norm_id与输入100/100一致、无重复、无遗漏。
- 所有原引文均为对应normalized条文连续子串；本片无需改写引文，故corrected_quote均为null。
- 所有corrected行均给出完整template与applicability；confirmed_correct行的修正字段为null。
- 所有inherited_from均指向本片存在的norm_id，无自继承、无跨文档错误继承。
- 本片未修改inventory、黄金集、源码、normalized原文或Lean文件。
