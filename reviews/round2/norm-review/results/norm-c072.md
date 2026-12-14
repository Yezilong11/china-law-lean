# norm-c072 规范实例逐条复核报告

## 一、范围、依据与口径

- 复核对象：[norm-c072.jsonl](<reviews/round2/norm-review/slices-compact/norm-c072.jsonl>) 的全部 **100** 个实例，均属仓内《中华人民共和国公司法》2013 年修正版（`company-law-2013`），覆盖第八十一至第一百零八条中的切片实例。
- 原文核对：逐条比对 [company-law-2013.json](<data/normalized/company-law-2013.json>) 对应条文，并对照 [inventory_v2.json](<data/semantic/inventory_v2.json>) 中同名实例的 template、applicability、span、inherited_from 与 table。
- 交叉读取 [major-defects.md](<reviews/legal-experts/major-defects.md>) / [major-defects.json](<reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) / [skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。
- 官方法源：国家法律法规数据库 [《中华人民共和国公司法》2013年修正版页面](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf76abb070d)。URL 取自 normalized 元数据；本轮以仓内官方快照为准，未另行联网改写条文。
- 版本边界：normalized 标记该版本“已修改”，本报告只复核 2013 年修正版文本，不把 2023 年修订内容倒灌入本版。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋阶段＋例外”为最小规则粒度；纯但书、纯条件列表和同 span 重复残片拒绝独立成例，必备内容清单作为条首义务的继承实例保留。

## 二、程序化校验与统计

- 输入、输出各 **100 行**；`norm_id` 顺序一致、100/100 唯一、无遗漏。
- 100/100 原引文与 inventory span.quote 一致，且均为对应 normalized 条文的连续原文；原引文无需纠错。
- 2 条为合并但书/条件列表而扩展引文：`company-law-2013-a84-p0-root-326`、`company-law-2013-a100-p0-root-383`；扩展引文均已通过 normalized 连续子串校验。
- 100 条均为 `region=main`、`table={}`。skipped-fragments 报告中 `company-law-2013` 的 5 个误隔离表碎片不在本片，故无需恢复表格或修改 table metadata。
- 所有非空 `corrected_inherited_from` 目标均存在于 inventory，且无自引用。

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 91 | 91% |
| rejected | 9 | 9% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **94**，medium **6**，low **0**。本片没有 `confirmed_correct`：每条至少在主体精确性、模态、动作、阶段、条件、例外、期间或继承之一需要修正，或属于应拒绝的碎片；这不是引文错误。

### 91 条 corrected 的字段修正数

同一实例可涉及多个字段，不可直接相加为 91。

| 字段 | 修正数 |
|---|---:|
| modality | 45 |
| actor_role | 89 |
| action_key | 65 |
| stage | 25 |
| conditions | 76 |
| exceptions | 4 |
| time_scope | 22 |
| inherited_from | 49 |
| consequence | 6 |
| priority | 2 |

## 三、主要复核结论

1. **主体精确化**：发起人、认股人、董事会、监事会、创立大会、股东、代理人、银行等具体主体补全；消除“公司”“法人”“法律”“未标明”等泛化或法源主体错绑。
2. **列表项处理**：第81条章程记载事项、第86条招股说明书必备内容、第92条设立登记报送文件保留为条首义务的继承实例；第90条职权清单改为 `power`；第100条六项临时股东大会触发条件是纯条件，拒绝独立成例并并入 `root-383`。
3. **模态重分类**：新增/修正 `power`、`right`、`effect`、`definition`、`liability`；转致适用规则保留 `other`，不再一律视为程序义务。
4. **条件与例外**：第84条但书并入主干并扩展引文；第91条三项抽回股本例外进入 exceptions；第103条特别决议阈值以 priority=exception 表示；清理“下列”“整句复述”“主体残留”等伪条件。
5. **阶段**：会议审议、表决、特别决议归 `decision`；通知、公告、提案、股票交存归 `service`；缴纳、返还归 `execution`；组织法、责任配置和适用规则归 `general`。
6. **拆分建议**：第83条第三款、第85条第二句、第101条首句含复合主体/连续动作，单行暂以复合模板承载，后续应拆分；第86条第（六）项披露义务中嵌入的认股人撤回权限应另立 `permission`。

## 四、拒绝清单与合并去向（9 条）

| norm_id | 拒绝理由 / 合并去向 |
|---|---|
| `company-law-2013-a84-p0-root-327` | 纯但书，并入 `root-326` 的 exceptions；`root-326` 引文扩展至完整条。 |
| `company-law-2013-a90-p8-七-354` | 从“不可抗力”错误抽出的 prohibition，与 `root-355` 同 span 重复；保留并修正 `root-355`。 |
| `company-law-2013-a100-p1-一-384` | 纯触发条件，并入 `root-383` conditions。 |
| `company-law-2013-a100-p2-二-385` | 纯触发条件，并入 `root-383` conditions。 |
| `company-law-2013-a100-p3-三-386` | 纯触发条件，并入 `root-383` conditions。 |
| `company-law-2013-a100-p4-四-387` | 纯触发条件，并入 `root-383` conditions。 |
| `company-law-2013-a100-p5-五-388` | 纯触发条件，并入 `root-383` conditions。 |
| `company-law-2013-a100-p6-六-389` | 纯兜底触发条件，并入 `root-383` conditions。 |
| `company-law-2013-a104-p0-root-407` | “经股东大会作出决议的董事会”为条件/主体残片，与 `root-408` 同 span 重复；由 `root-408` 承载完整义务。 |

## 五、需工程修复清单

### P0：改变规范身份或法律效果

1. **落实 9 条拒绝与合并**：按上表将纯但书、纯条件和重复残片从 norms 移除，并把内容写入主干 applicability；同步扩展 `root-326`、`root-383` 的 span/quote_sha256。
2. **拆分复合规范**：
   - `company-law-2013-a83-p2-root-325`：拆为“发起人选举董事会和监事会”与“董事会报送文件申请设立登记”。
   - `company-law-2013-a85-p0-root-329`：拆为“发起人/发行人保证认股书记载第86条事项”与“认股人填写并签名盖章”。
   - `company-law-2013-a86-p6-六-337`：保留披露义务，另立“认股人在逾期未募足时撤回所认股份”的 permission。
   - `company-law-2013-a101-p0-root-390`：拆为“董事会召集”与“董事长主持”。
3. **修复主体错绑**：重点见 `root-322`—`root-329`、`root-339`、`root-341`、`root-348`—`root-357`、`root-364`、`root-367`—`root-374`、`root-378`、`root-394`、`root-399`—`root-402`、`root-407`、`root-411`—`root-414`。
4. **修复责任触发条件**：第93条两项补缴/补足责任与其他发起人连带责任应共享准确触发条件；第94条第（三）项赔偿责任主体必须是发起人，公司是受损对象。

### P1：字段与结构清理

1. **动作去残片**：删除条号、项号、连接词残片和整句复述；禁止出现以“并”“的”结尾或仅含条件/主体的 action_key。
2. **继承重建**：列表项直接继承各自 chapeau，不串接上一列表项；清除 `root-411`、`root-413` 的自引用；`root-415` 应继承记录作成义务而非签名义务。
3. **期间补全**：保留“自股款缴足之日起三十日内”“创立大会结束后三十日内”“会议召开十五日前”等起算点，不能只录“三十日/十五日”。
4. **模板键重建**：按 corrected_template 的 modality、actor、stage、conditions、exceptions、action_key 重新生成 id，避免沿用旧错误模板身份。
5. **quote/span 同步**：仅 `root-326`、`root-383` 扩展引文；其余保持原 span。所有 table metadata 维持 `{}`。

## 六、需仲裁清单（无 needs_legal_review）

本片 100 条均可依仓内条文确定法律含义，故 `needs_legal_review=0`。以下 6 条为 **medium confidence**，属于复合规范拆分或省略主体/开放动作的建模口径，不是实体法疑义：

| norm_id | 需确认的建模口径 |
|---|---|
| `company-law-2013-a83-p2-root-325` | 单行复合主体/动作与两条独立 duty 的边界。 |
| `company-law-2013-a85-p0-root-329` | 认股书内容义务与认股人填写签章义务的拆分。 |
| `company-law-2013-a86-p6-六-337` | 披露义务与嵌入撤回权限的拆分。 |
| `company-law-2013-a89-p0-root-341` | 首句省略主语按募集设立语境补足为发起人。 |
| `company-law-2013-a95-p0-root-376` | 原文“依法办理”未列明手续，保留开放动作而不臆造程序。 |
| `company-law-2013-a101-p0-root-390` | 董事会召集与董事长主持的拆分。 |

另有一项不影响 verdict 的粒度建议：`company-law-2013-a97-p0-root-378` 的查阅权与建议/质询权可在后续拆为两个 right；本稿单行保留复合权利。

## 七、与两份历史缺陷报告的交叉核对

- **major-defects**：本片无劳动合同法或立法法实例，但复现同类失败模式：审查对象/法源或文件对象误作主体（如“法人”“法律”“公司”）、连接词后动作截断、条件混入整句或主体、责任后果与触发行为混杂。本稿按具体主体和触发行为重建，未把“适用”“依法办理”等直接当作完整程序动作。
- **skipped-fragments**：报告认定 `company-law-2013` 有 5 个应恢复的表碎片，但均不在第八十一至第一百零八条本片；本片 100 条全是正文，未发现需要恢复的附件/表格规范。

## 八、逐条裁决索引（100/100）

完整 `corrected_template`、`corrected_applicability`、`corrected_quote`、`corrected_inherited_from` 与证据见 [norm-c072.jsonl](<reviews/round2/norm-review/results/norm-c072.jsonl>)。

| # | norm_id | 条 | verdict | conf | 纠正后模态/主体/阶段 | 证据摘要 |
|---:|---|---:|---|---|---|---|
| 1 | `company-law-2013-a81-p10-十-318` | 81 | corrected | high | duty / 股份有限公司 / general | 第81条第（十）项是章程法定记载事项，不是独立的other规则；删除项号后应继承条首root-308的载明义务，阶段为一般组织法而非解散清算本身。 |
| 2 | `company-law-2013-a81-p11-十一-319` | 81 | corrected | high | duty / 股份有限公司 / general | 第81条第（十一）项规定章程应记载通知和公告办法，属于章程内容义务；此处尚未实际实施通知或公告，stage不应为service。 |
| 3 | `company-law-2013-a81-p12-十二-320` | 81 | corrected | high | duty / 股份有限公司 / general | 第81条第（十二）项仍是章程法定记载事项的兜底项，应继承条首义务并删除项号；股东大会会议认为需要规定是内容限定，不产生service阶段。 |
| 4 | `company-law-2013-a82-p0-root-321` | 82 | corrected | high | other / 发起人 / general | 第82条是出资方式规范的转致适用规则，不是由未标明主体承担的程序义务；actor应落到发起人，动作去除条号，整句不应重复作为条件。 |
| 5 | `company-law-2013-a83-p0-root-322` | 83 | corrected | high | duty / 发起人 / execution | 第83条首句义务主体明示为发起人，不是公司；条件应只保留发起设立方式，认足与缴纳两项动作完整。 |
| 6 | `company-law-2013-a83-p0-root-323` | 83 | corrected | high | duty / 以非货币财产出资的发起人 / execution | 第83条第二句承接发起人出资语境，主体应为以非货币财产出资的发起人；非货币出资是适用条件，转移手续义务完整。 |
| 7 | `company-law-2013-a83-p1-root-324` | 83 | corrected | high | liability / 不依照前款规定缴纳出资的发起人 / execution | 第83条第二款是未缴纳出资发起人的违约责任，不是公司责任；触发行为、责任主体和后果应分别表示，并继承首款出资义务语境。 |
| 8 | `company-law-2013-a83-p2-root-325` | 83 | corrected | medium | duty / 发起人、董事会 / execution | 第83条第三款包含两项连续义务：发起人选举董事会、监事会，董事会报送文件申请设立登记。单行以复合主体/动作承载，后续应拆成两个duty实例；原公司主体和条件正确但动作主体混淆。 |
| 9 | `company-law-2013-a84-p0-root-326` | 84 | corrected | high | prohibition / 发起人 / general | 第84条主干是发起人认购比例禁止；主体不是公司。同条但书没有独立行为，应并入本行exceptions并扩展引文，root-327随之拒绝。 |
| 10 | `company-law-2013-a84-p0-root-327` | 84 | rejected | high | 拒绝独立实例；合并去向见证据 | 第84条“但是，法律、行政法规另有规定的，从其规定”是纯但书，没有独立主体或行为；已并入root-326的exceptions，不应以actor=法律独立成例。 |
| 11 | `company-law-2013-a85-p0-root-328` | 85 | corrected | high | duty / 发起人 / general | 第85条首句主体明示为发起人，原未标明遗漏主体；公开募集股份是适用条件，公告与制作两项义务完整。 |
| 12 | `company-law-2013-a85-p0-root-329` | 85 | corrected | medium | duty / 发起人、认股人 / general | 第85条第二句复合了发起人/发行人的认股书内容义务与认股人填写、签名、盖章义务；单行暂保留复合动作，后续宜拆为两个duty，并继承公开募集语境。 |
| 13 | `company-law-2013-a85-p0-root-330` | 85 | corrected | high | duty / 认股人 / execution | 第85条末句是认股人缴纳股款的给付义务，不是无主体的程序片段；主体应补为认股人，并继承公开募集股份语境。 |
| 14 | `company-law-2013-a86-p0-root-331` | 86 | corrected | high | duty / 发起人 / general | 第86条条首主体由第85条公开募集股份的发起人语境确定；“下列”是列表引导，不是实质条件。各记载事项由后续实例继承本条。 |
| 15 | `company-law-2013-a86-p1-一-332` | 86 | corrected | high | duty / 发起人 / general | 第86条第（一）项是招股说明书必备内容，不是other；删除项号后继承条首root-331的披露义务，主体为发起人。 |
| 16 | `company-law-2013-a86-p2-二-333` | 86 | corrected | high | duty / 发起人 / general | 第86条第（二）项应继承条首披露义务，而不是继承上一列表项；动作补全招股说明书和记载事项，主体为发起人。 |
| 17 | `company-law-2013-a86-p3-三-334` | 86 | corrected | high | duty / 发起人 / general | 第86条第（三）项是必备披露内容；原other、未标明主体及串接上一项的继承均不正确，应直接继承root-331。 |
| 18 | `company-law-2013-a86-p4-四-335` | 86 | corrected | high | duty / 发起人 / general | 第86条第（四）项规定募集资金用途的强制披露；不是孤立other，主体为发起人，继承条首而非第（三）项。 |
| 19 | `company-law-2013-a86-p5-五-336` | 86 | corrected | high | duty / 发起人 / general | 第86条第（五）项是披露认股人权利义务的义务；原动作只有项号和内容残片，应补全披露动作并直接继承条首。 |
| 20 | `company-law-2013-a86-p6-六-337` | 86 | corrected | medium | duty / 发起人 / general | 第86条第（六）项在条首披露义务下首先是一项强制说明义务，不能把“撤回所认股份的说明”抽成认股人权限；其中嵌入的逾期未募足撤回权限另应拆为认股人permission实例。 |
| 21 | `company-law-2013-a87-p0-root-338` | 87 | corrected | high | duty / 发起人 / general | 第87条主体是向社会公开募集股份的发起人，不是未标明；证券公司是承销对象/履行辅助者，条件应保留公开募集。 |
| 22 | `company-law-2013-a88-p0-root-339` | 88 | corrected | high | duty / 发起人 / general | 第88条首句主体明示为发起人，原未标明不正确；公开募集是适用条件，签订代收股款协议义务完整。 |
| 23 | `company-law-2013-a88-p1-root-340` | 88 | corrected | high | duty / 代收股款的银行 / execution | 第88条第二款主体明确为代收股款的银行，原“代收股款的银行”不是条件而是主体；三项义务完整，conditions应清空。 |
| 24 | `company-law-2013-a89-p0-root-341` | 89 | corrected | medium | duty / 发起人 / general | 第89条首句省略主语，按募集设立语境及同条后句发起人义务补足为发起人；验资机构是验资履行者，不是义务主体。 |
| 25 | `company-law-2013-a89-p0-root-342` | 89 | corrected | high | duty / 发起人 / general | 第89条第二句主体明示为发起人，原未标明遗漏；time_scope应保留“自股款缴足之日起”的起算点，条件可继承股款缴足语境。 |
| 26 | `company-law-2013-a89-p0-root-343` | 89 | corrected | high | effect / 创立大会 / general | 第89条第三句规定创立大会的法定组成，是组织法效果而非other；主体应为创立大会，原“发行股份的股款缴足后”不是本句独立条件。 |
| 27 | `company-law-2013-a89-p1-root-344` | 89 | corrected | high | permission / 认股人 / general | 第89条第二款主体明示为认股人；两项“或者”连接的是择一触发条件，应分别保留，不能把认股人混在条件末尾。 |
| 28 | `company-law-2013-a90-p0-root-345` | 90 | corrected | high | duty / 发起人 / service | 第90条首句主体明示为发起人，原未标明遗漏；通知与公告是择一履行方式，time_scope应保留会议召开起算点。 |
| 29 | `company-law-2013-a90-p0-root-346` | 90 | corrected | high | procedure / 创立大会 / decision | 第90条第二句是创立大会举行的程序要件，不是other；主体为创立大会，过半数为出席条件，整句不应同时作为动作和条件。 |
| 30 | `company-law-2013-a90-p1-root-347` | 90 | corrected | high | power / 创立大会 / decision | 第90条第二款是创立大会的职权配置，应标power而非other；主体明确为创立大会，“下列”只是列表引导，应清空条件。 |
| 31 | `company-law-2013-a90-p2-一-348` | 90 | corrected | high | power / 创立大会 / decision | 第90条第（一）项是创立大会审议职权，不是公司的一般other；删除项号并直接继承职权条首root-347。 |
| 32 | `company-law-2013-a90-p3-二-349` | 90 | corrected | high | power / 创立大会 / decision | 第90条第（二）项是创立大会通过章程的职权；原“下列”不是实质条件，应直接继承职权条首。 |
| 33 | `company-law-2013-a90-p4-三-350` | 90 | corrected | high | power / 创立大会 / decision | 第90条第（三）项为创立大会选举董事会成员的职权；主体不是公司，动作去除项号并继承条首。 |
| 34 | `company-law-2013-a90-p5-四-351` | 90 | corrected | high | power / 创立大会 / decision | 第90条第（四）项为创立大会选举监事会成员的职权；应删除项号、补全主体并直接继承条首。 |
| 35 | `company-law-2013-a90-p6-五-352` | 90 | corrected | high | power / 创立大会 / decision | 第90条第（五）项是创立大会审核设立费用的职权，不是独立other；整句内容不应重复作为条件。 |
| 36 | `company-law-2013-a90-p7-六-353` | 90 | corrected | high | power / 创立大会 / decision | 第90条第（六）项为创立大会审核抵作股款财产作价的职权；主体应为创立大会，动作保留完整审核对象并继承条首。 |
| 37 | `company-law-2013-a90-p8-七-354` | 90 | rejected | high | 拒绝独立实例；合并去向见证据 | 第90条第（七）项文本是“可以作出不设立公司的决议”，原root-354却从条件“不可抗力”抽出prohibition残片；它与root-355同span重复，应拒绝，保留root-355并修正为权限。 |
| 38 | `company-law-2013-a90-p8-七-355` | 90 | corrected | high | power / 创立大会 / decision | 第90条第（七）项是创立大会在特定重大变化下作出不设立决议的职权；原“下列”条件错误，应保留不可抗力或经营条件重大变化且直接影响设立这一触发条件。 |
| 39 | `company-law-2013-a90-p9-root-356` | 90 | corrected | high | procedure / 创立大会 / decision | 第90条末款是决议通过程序，不是公司duty；主体为创立大会，stage应为decision，并继承前款职权语境。 |
| 40 | `company-law-2013-a91-p0-root-357` | 91 | corrected | high | prohibition / 发起人、认股人 / general | 第91条禁止主体是发起人、认股人，不是公司；三项“除……外”事由应进入exceptions，不得混在正向条件中，阶段应为general。 |
| 41 | `company-law-2013-a92-p0-root-358` | 92 | corrected | high | procedure / 董事会 / general | 第92条条首主体明示为董事会，不是公司；动作应去除条号并保留报送对象和申请设立登记目的，time_scope保留起算点。 |
| 42 | `company-law-2013-a92-p1-一-359` | 92 | corrected | high | procedure / 董事会 / general | 第92条第（一）项是设立登记应报送文件，不是孤立procedure残片；主体为董事会，继承条首并补全报送动作。 |
| 43 | `company-law-2013-a92-p2-二-360` | 92 | corrected | high | procedure / 董事会 / general | 第92条第（二）项为应报送的会议记录；原other和整句条件均不准确，应继承条首报送义务。 |
| 44 | `company-law-2013-a92-p3-三-361` | 92 | corrected | high | procedure / 董事会 / general | 第92条第（三）项是应报送的公司章程；动作补全报送行为并继承条首，主体不是泛称公司。 |
| 45 | `company-law-2013-a92-p4-四-362` | 92 | corrected | high | procedure / 董事会 / general | 第92条第（四）项为应报送的验资证明；应作为条首报送程序的组成实例，删除“下列”占位条件。 |
| 46 | `company-law-2013-a92-p5-五-363` | 92 | corrected | high | procedure / 董事会 / general | 第92条第（五）项是任职文件及身份证明的报送要求；主体为董事会，文件清单不是条件，应继承条首。 |
| 47 | `company-law-2013-a92-p6-六-364` | 92 | corrected | high | procedure / 董事会 / general | 第92条第（六）项的原actor=法人错误把文件证明对象当作义务主体；义务主体是董事会，应继承条首报送程序。 |
| 48 | `company-law-2013-a92-p7-七-365` | 92 | corrected | high | procedure / 董事会 / general | 第92条第（七）项为公司住所证明的报送要求；不是other，动作补全报送并继承条首。 |
| 49 | `company-law-2013-a92-p8-root-366` | 92 | corrected | high | procedure / 董事会 / general | 第92条末句主体承接董事会，不是公司；募集方式公开发行股票是新增核准文件报送义务的适用条件，并继承条首期限。 |
| 50 | `company-law-2013-a93-p0-root-367` | 93 | corrected | high | duty / 发起人 / general | 第93条首句义务主体是未缴足出资的发起人，不是公司；公司成立与未按章程缴足应拆为两项条件，动作明确为补缴出资。 |
| 51 | `company-law-2013-a93-p0-root-368` | 93 | corrected | high | liability / 其他发起人 / general | 第93条首款末句是其他发起人的连带责任，不是other；主体、触发条件应承接前句，责任后果进入consequence。 |
| 52 | `company-law-2013-a93-p1-root-369` | 93 | corrected | high | duty / 交付该出资的发起人 / general | 第93条第二款首句义务主体是交付该出资的发起人，不是公司；stage不是service，动作应明确补足差额。 |
| 53 | `company-law-2013-a93-p1-root-370` | 93 | corrected | high | liability / 其他发起人 / general | 第93条第二款末句是其他发起人的连带责任；应继承非货币财产显著低价语境，不能标为other或公司。 |
| 54 | `company-law-2013-a94-p0-root-371` | 94 | corrected | high | liability / 股份有限公司的发起人 / general | 第94条条首主体明示为股份有限公司的发起人，原未标明遗漏；“下列”是责任清单引导，不是实质条件。 |
| 55 | `company-law-2013-a94-p1-一-372` | 94 | corrected | high | liability / 股份有限公司的发起人 / general | 第94条第（一）项是公司不能成立时的设立债务和费用连带责任，不是other；主体继承条首发起人，条件只保留公司不能成立。 |
| 56 | `company-law-2013-a94-p2-二-373` | 94 | corrected | high | liability / 股份有限公司的发起人 / execution | 第94条第（二）项是返还股款及利息的连带责任；主体不是公司，动作应抽取返还行为，后果保留连带责任。 |
| 57 | `company-law-2013-a94-p3-三-374` | 94 | corrected | high | liability / 有过错的发起人 / general | 第94条第（三）项赔偿责任主体是发起人，公司是受损对象；原actor=公司错误，条件应去掉项号和重复整句，保留设立过程与过失致损。 |
| 58 | `company-law-2013-a95-p0-root-375` | 95 | corrected | high | prohibition / 有限责任公司 / general | 第95条首句禁止的是变更中折合实收股本高于净资产；主体应为有限责任公司，条件保留变更事由，动作补全不得折合高于。 |
| 59 | `company-law-2013-a95-p0-root-376` | 95 | corrected | medium | duty / 有限责任公司 / general | 第95条第二句主体承接有限责任公司；原文仅写“依法办理”而未列明具体手续，本稿不臆造程序，保留开放动作并标记medium。 |
| 60 | `company-law-2013-a96-p0-root-377` | 96 | corrected | high | duty / 股份有限公司 / general | 第96条原duty和动作完整，但主体应精确为股份有限公司；无条件、例外、期间和继承，quote准确。 |
| 61 | `company-law-2013-a97-p0-root-378` | 97 | corrected | high | right / 股东 / general | 第97条权利主体明示为股东，原未标明遗漏；查阅与建议/质询均为股东权利，单行保留复合right，后续可拆为两项权利。 |
| 62 | `company-law-2013-a98-p0-root-379` | 98 | corrected | high | effect / 股东大会 / general | 第98条首句是股东大会组成的组织法效果，不是other；主体应为股东大会，动作去除条号。 |
| 63 | `company-law-2013-a98-p0-root-380` | 98 | corrected | high | power / 股东大会 / general | 第98条第二句配置股东大会作为公司权力机构的职权，应标power而非procedure；主体为股东大会，整句不应重复作为条件。 |
| 64 | `company-law-2013-a99-p0-root-381` | 99 | corrected | high | other / 股份有限公司股东大会 / general | 第99条是职权规范的转致适用规则，不是公司承担的程序义务；actor落到股份有限公司股东大会，动作保留准用来源，整句不重复入条件。 |
| 65 | `company-law-2013-a100-p0-root-382` | 100 | corrected | high | duty / 股东大会 / general | 第100条首句主体明示为股东大会，原未标明遗漏；time_scope应记录每年一次的法定频次。 |
| 66 | `company-law-2013-a100-p0-root-383` | 100 | corrected | high | duty / 股东大会 / general | 第100条第二款是临时股东大会召开义务，六项为择一触发条件；应将列表合并入本行conditions并扩展引文，主体补为股东大会，列表项不独立成规范。 |
| 67 | `company-law-2013-a100-p1-一-384` | 100 | rejected | high | 拒绝独立实例；合并去向见证据 | 第100条第（一）项只是“董事人数不足……”这一临时股东大会触发条件，没有独立动作；已并入root-383的择一conditions。 |
| 68 | `company-law-2013-a100-p2-二-385` | 100 | rejected | high | 拒绝独立实例；合并去向见证据 | 第100条第（二）项只是未弥补亏损达到三分之一这一触发条件；已并入root-383，不应作为独立other规范。 |
| 69 | `company-law-2013-a100-p3-三-386` | 100 | rejected | high | 拒绝独立实例；合并去向见证据 | 第100条第（三）项只是达到持股比例的股东请求这一触发条件；已并入root-383，不应独立成例。 |
| 70 | `company-law-2013-a100-p4-四-387` | 100 | rejected | high | 拒绝独立实例；合并去向见证据 | 第100条第（四）项“董事会认为必要”只是临时股东大会召开义务的择一条件；已并入root-383。 |
| 71 | `company-law-2013-a100-p5-五-388` | 100 | rejected | high | 拒绝独立实例；合并去向见证据 | 第100条第（五）项“监事会提议召开”只是触发条件；已并入root-383，不是独立规范。 |
| 72 | `company-law-2013-a100-p6-六-389` | 100 | rejected | high | 拒绝独立实例；合并去向见证据 | 第100条第（六）项“公司章程规定的其他情形”只是兜底触发条件；已并入root-383。 |
| 73 | `company-law-2013-a101-p0-root-390` | 101 | corrected | medium | procedure / 董事会、董事长 / general | 第101条首句包含董事会召集与董事长主持两项程序配置；单行以复合主体/动作承载，后续应拆成两个procedure实例，原other和未标明不准确。 |
| 74 | `company-law-2013-a101-p0-root-391` | 101 | corrected | high | procedure / 副董事长 / general | 第101条第二句是副董事长替代主持的程序规则；主体为副董事长，条件只保留董事长不能或不愿履职，stage不应为execution。 |
| 75 | `company-law-2013-a101-p0-root-392` | 101 | corrected | high | procedure / 半数以上董事共同推举的一名董事 / general | 第101条第三句是副董事长不能履职时的替代主持程序；主体为被推举董事，条件不得混入动作整句。 |
| 76 | `company-law-2013-a101-p1-root-393` | 101 | corrected | high | duty / 监事会 / general | 第101条第二款首句义务主体明示为监事会，不是未标明；触发条件是董事会不能或不愿召集，time_scope记录及时。 |
| 77 | `company-law-2013-a101-p1-root-394` | 101 | corrected | high | permission / 连续九十日以上单独或者合计持有公司百分之十以上股份的股东 / general | 第101条第二款末句主体是满足持股比例和连续期限的股东，不是公司；两项条件应拆分，连续期限进入time_scope并继承监事会召集义务语境。 |
| 78 | `company-law-2013-a102-p0-root-395` | 102 | corrected | high | duty / 董事会 / service | 第102条首句省略主体，按第101条董事会召集股东大会的配置补足为董事会；通知义务、对象和二十日前期限完整。 |
| 79 | `company-law-2013-a102-p0-root-396` | 102 | corrected | high | duty / 董事会 / service | 第102条第二句主体承接董事会；临时股东大会是适用条件，十五日前期限完整，继承一般通知义务。 |
| 80 | `company-law-2013-a102-p0-root-397` | 102 | corrected | high | duty / 董事会 / service | 第102条第三句主体承接董事会；发行无记名股票是公告义务条件，三十日前期限和公告内容完整。 |
| 81 | `company-law-2013-a102-p1-root-398` | 102 | corrected | high | permission / 单独或者合计持有公司百分之三以上股份的股东 / service | 第102条第二款首句主体是达到持股比例的股东，不是公司；持股条件与十日前提案期限应分别表示。 |
| 82 | `company-law-2013-a102-p1-root-399` | 102 | corrected | high | duty / 董事会 / service | 第102条第二款第二句主体明示为董事会，原公司错误；条件应为收到提案，而非股东身份，并继承提案权语境。 |
| 83 | `company-law-2013-a102-p1-root-400` | 102 | corrected | high | duty / 提出临时提案的股东 / service | 第102条第二款第三句是提案股东的内容义务，不是公司duty；主体应落到提案股东，并继承持股条件。 |
| 84 | `company-law-2013-a102-p2-root-401` | 102 | corrected | high | prohibition / 股东大会 / decision | 第102条第三款禁止股东大会审议未列明事项；原条件“临时提案的内容”错误，应为通知未列明，阶段为decision而非service。 |
| 85 | `company-law-2013-a102-p3-root-402` | 102 | corrected | high | duty / 无记名股票持有人 / service | 第102条末款主体是无记名股票持有人，不是公司；条件为出席会议，交存期间应保留起止两端。 |
| 86 | `company-law-2013-a103-p0-root-403` | 103 | corrected | high | right / 股东 / general | 第103条首句是股东表决权配置，应标right而非other；主体为股东，出席股东大会是条件，动作去除条号。 |
| 87 | `company-law-2013-a103-p0-root-404` | 103 | corrected | high | effect / 公司 / general | 第103条但书是公司所持股份无表决权的例外效果，不是独立other；主体为公司，优先标记exception并继承一般表决权规则。 |
| 88 | `company-law-2013-a103-p1-root-405` | 103 | corrected | high | procedure / 股东大会 / decision | 第103条第二款首句是普通决议通过程序，不是公司duty；主体为股东大会，阶段为decision，原但书条件错误。 |
| 89 | `company-law-2013-a103-p1-root-406` | 103 | corrected | high | procedure / 股东大会 / decision | 第103条第二款末句是特别决议的三分之二以上通过程序；priority=exception表示相对普通过半数的特别规则，但exceptions不应复制整句。 |
| 90 | `company-law-2013-a104-p0-root-407` | 104 | rejected | high | 拒绝独立实例；合并去向见证据 | 第104条原root-407只抽出“经股东大会作出决议的董事会”这一条件/主体残片，与root-408同span且无独立行为；应拒绝并由root-408承载完整义务。 |
| 91 | `company-law-2013-a104-p0-root-408` | 104 | corrected | high | duty / 董事会 / decision | 第104条义务主体是董事会，不是公司；条件是法律或章程要求重大资产/担保事项经股东大会决议，动作保留及时召集与表决安排。 |
| 92 | `company-law-2013-a105-p0-root-409` | 105 | corrected | high | permission / 股东大会 / decision | 第105条首句主体为股东大会，原未标明遗漏；选举董事、监事是适用条件，累积投票制为可选择的决议方法。 |
| 93 | `company-law-2013-a105-p1-root-410` | 105 | corrected | high | definition / 未标明 / general | 第105条第二款是“累积投票制”的法定定义，不是只有“集中使用”的permission；definition、未标明主体、空条件，并清除不必要的继承。 |
| 94 | `company-law-2013-a106-p0-root-411` | 106 | corrected | high | permission / 股东 / general | 第106条首句主体明示为股东，原未标明及自引用继承错误；动作只保留委托代理出席，不混入下一义务主体“代理人”。 |
| 95 | `company-law-2013-a106-p0-root-412` | 106 | corrected | high | duty / 代理人 / general | 第106条第二句义务主体是代理人，不是未标明；条件为受股东委托出席，动作保留提交委托书和授权范围内表决。 |
| 96 | `company-law-2013-a107-p0-root-413` | 107 | corrected | high | duty / 股东大会 / general | 第107条首句主体为股东大会，原未标明及自引用错误；动作只保留作成会议记录，不混入签名义务主体。 |
| 97 | `company-law-2013-a107-p0-root-414` | 107 | corrected | high | duty / 主持人、出席会议的董事 / general | 第107条首句后段是主持人和出席董事的签名义务；主体应补全，条件为已作成会议记录，并继承记录义务。 |
| 98 | `company-law-2013-a107-p0-root-415` | 107 | corrected | high | duty / 股东大会 / general | 第107条第二句保存义务主体由股东大会语境确定；应继承记录作成义务而非签名义务，动作补全保存对象。 |
| 99 | `company-law-2013-a108-p0-root-416` | 108 | corrected | high | effect / 股份有限公司 / general | 第108条首句是董事会设置及人数的组织法效果，不是other；主体为股份有限公司，动作去除条号并保留人数范围。 |
| 100 | `company-law-2013-a108-p1-root-417` | 108 | corrected | high | permission / 股份有限公司 / general | 第108条第二款首句是股份有限公司可设职工董事的许可，不是笼统other；动作明确设置职工代表，并继承董事会设置语境。 |

## 九、限制

- 本轮只复核分配的 100 个实例，不推断全库错误率，也不评价其他版本公司法。
- 仅写入 [norm-c072.jsonl](<reviews/round2/norm-review/results/norm-c072.jsonl>) 与本报告 [norm-c072.md](<reviews/round2/norm-review/results/norm-c072.md>)；未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。
