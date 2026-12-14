# norm-c103 规范实例逐条复核报告

## 一、范围、依据与版本边界

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c103.jsonl` 全部 **100** 条，norm_id 为 `criminal-law-2009-a81-p0-root-201` 至 `criminal-law-2009-a120-p0-root-300`，覆盖《中华人民共和国刑法》第81—120条中本切片所含全部分句、款项和枚举项。
- 原文依据：逐条读取 `data/normalized/criminal-law-2009.json` 第81—120条；程序校验确认 **100/100 原始 quote 与 inventory span 逐字一致**。仅4条因合并定义/犯罪列举而扩展 `corrected_quote`，扩展引文均为对应条文连续原文。
- 库存核对：逐条比对 `data/semantic/inventory_v2.json` 的 template、applicability、span、inherited_from、table。100条均为 `region=main`、`table={}`，无表格元数据错误或附件误隔离。
- 专家意见：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。major 两项缺陷针对劳动合同法、立法法，不直接涉及本切片；沿用其“主体不得由规制对象替代、动作不得为连接词/整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 中刑法27个隔离碎片均位于第452条附件一、二，**不在第81—120条，本切片无需恢复 skipped fragment**。
- 版本边界：仅复核仓内2009年 normalized 文本，不把后续修正案内容倒灌入本版本；例如第100条不补入仓内2009年文本未载的后续报告义务豁免。
- 官方来源：国家法律法规数据库《中华人民共和国刑法》<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=2c909fdd678bf17901678bf6922504bf>。本轮未访问外网，URL 取自 normalized 文档登记来源。

## 二、判定口径

1. **模态**：犯罪构成与刑罚档为 `penalty`；假释、追诉期限、考验期限等法律效果为 `effect`；第82、86条假释程序/撤销义务按 `procedure` 或 `duty`；第90条授权、第98条例外许可按 `permission`；第91—99条定义按 `definition`。
2. **主体**：仅将实际义务人、受刑人、被定义人员或授权机关写入 actor_role。法律、国家、组织、机构、受暴力/被策动人员、境外机构等若只是规范来源或行为对象，不得充当主体。
3. **动作与后果**：action_key 去条号、项号、序号和刑罚，保留完整构成行为或法律效果；处刑、罚金、没收财产等写入 consequence。
4. **条件与继承**：基本犯、主观/身份条件、危害结果、加重或减轻情节分别入 conditions；加重/减轻档继承基本犯，平行替代档不串行继承；明确援引前款/条款时补齐 inherited_from。
5. **时间与阶段**：刑期、无期徒刑、死刑及追诉/考验期限写入 time_scope；量刑门槛（如十年以上有期徒刑作为暴力性犯罪条件）不混入时间范围。第81—86条归 execution，第87—89条归 investigation，分则犯罪与刑罚归 general。
6. **拆分/合并**：第85条复合句建议工程拆分；第91、92、95条纯定义列举及第110条间谍行为列举拒绝独立成例并并入主干。为保持本文件100行覆盖，拆分建议写入 evidence，不额外新增行。

## 三、统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 88 | 88% |
| rejected | 12 | 12% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

| 字段 | 修正数（仅 corrected） | 说明 |
|---|---:|---|
| 模态 | 61 | 同一实例可涉及多个字段 |
| 主体 | 57 | 同一实例可涉及多个字段 |
| 动作 | 80 | 同一实例可涉及多个字段 |
| 阶段 | 23 | 同一实例可涉及多个字段 |
| 条件 | 84 | 同一实例可涉及多个字段 |
| 例外 | 2 | 同一实例可涉及多个字段 |
| 时间范围 | 63 | 同一实例可涉及多个字段 |
| 法律后果 | 45 | 同一实例可涉及多个字段 |
| 优先级 | 4 | 同一实例可涉及多个字段 |
| 引文 | 4 | 均为合并列举后的连续原文扩展 |
| inherited_from | 39 | 含清除自引用、平行档错误继承和补齐援引 |

## 四、拒绝独立实例并合并（12条）

行号：30, 31, 32, 35, 36, 37, 38, 43, 44, 45, 80, 81。

- 第30—32行：第91条公共财产定义的三项列举并入 `criminal-law-2009-a91-p0-root-229`。
- 第35—38行：第92条公民私人财产定义的四项列举并入 `criminal-law-2009-a92-p0-root-234`。
- 第43—45行：第95条重伤定义的三项情形并入 `criminal-law-2009-a95-p0-root-242`。
- 第80—81行：第110条两项间谍行为并入 `criminal-law-2009-a110-p0-root-278`，并由root-279继承。

## 五、需工程修复清单

1. **分则刑罚结构化**：第102—120条原 `other/procedure` 与整句动作混杂，应按 `penalty` + 构成行为 + consequence + 刑期 time_scope 重建；参照第103—105条从重处罚保持 `procedure`。
2. **主体错绑**：第84条“法律”、第88—89条立案机关、第91—97条“国家/组织/公司/工作人员”、第102—112条“机构/国家/组织”等多为规范来源或行为对象，应按本报告 corrected_template 改写。
3. **动作残片**：清除条号、项号、序号及“并/依照/下列”等残片；第120条root-300原动作“他参加的…”须补“其他”。
4. **条件污染与遗漏**：第83条root-207错承无期徒刑十年；第86条root-215不应继承新罪档；第87条各档不应串行继承；第91—95条“下列”不应作条件；第110条列举须并入主干。
5. **时间范围**：第81条“十年以上”是禁止假释的暴力性犯罪量刑门槛，不是时间范围；第87—89条应保留追诉期限及起算点；分则各档应保留完整刑期并区分无期/死刑。
6. **阶段**：第82—86条 general/decision 改为 execution；第87—89条 general 改为 investigation；第109条 execution 改为 general。
7. **继承关系**：清除第100条root-251自引用；第83条root-206清除平行档继承；第89条root-227改为继承root-225；第106—107条补齐被援引条款；第111条情节较轻档不得继承特别严重档。
8. **第85条拆分**：现root-213应保留“考验期满且无第86条情形视为执行完毕”的效果；另增公安机关监督、公开宣告两条工程实例，公开宣告主体需按机关口径统一。
9. **引文扩展**：第91、92、95、110条主干在合并列举后使用连续原文扩展 quote；原始100条quote本身无逐字错误。

## 六、需仲裁清单

- **实体法律争议：无**。本切片无 `needs_legal_review`，所有拒绝或修正均能由仓内2009年条文确定。
- **角色/工程口径待统一（4条 medium）**：
  - 第3行 `criminal-law-2009-a82-p0-root-203`：第82条第一句是假释程序规则，经第79条可确定人民法院为程序主体；action_key不得保留条号，stage应由general改为execution。
  - 第4行 `criminal-law-2009-a82-p0-root-204`：第82条第二句禁止未经法定程序假释；主体由第79条程序可知为人民法院，stage应为execution，继承root-203正确。
  - 第13行 `criminal-law-2009-a85-p0-root-213`：第85条含公安机关监督、期满视为执行完毕和公开宣告三个规则，工程上应拆分；本行保留期满法律效果，条件两项分列，不能把全句塞入action_key。
  - 第22行 `criminal-law-2009-a87-p4-四-222`：第87条第（四）项后句是二十年期满后追诉的例外；原条件截断为“如果二十年以后认为”，应补“必须追诉”，并继承root-221。
- 上述第203/204行涉及第82条程序主体是仅写人民法院还是写“执行机关、人民法院”复合主体；第213行涉及第85条公开宣告的主体和拆分粒度；第222行涉及第87条报请核准的检察机关层级表述。均不影响本报告对模态、动作、条件和阶段的核心修正。

## 七、逐条覆盖索引

下表列出全部100条；完整修正模板、适用条件、继承、证据和官方链接见同目录 `norm-c103.jsonl`。

| # | norm_id | 条/款/项 | verdict | confidence | 核心裁决 |
|---:|---|---|---|---|---|
| 1 | `criminal-law-2009-a81-p0-root-201` | 81/p0 | corrected | high | 第81条第二句是第一条假释执行刑期要求的例外，应继承root-200；actor=人民法院正确，但action_key须补“假释”语境，priority应标例外，不能把“上述执行刑期”丢成空时间范围。 |
| 2 | `criminal-law-2009-a81-p1-root-202` | 81/p1 | corrected | high | 第81条第二款禁止对两类犯罪分子假释；十年以上是暴力性犯罪的量刑门槛，不是禁止规范的时间范围，原time_scope=十年应清空，两类禁止对象分列条件。 |
| 3 | `criminal-law-2009-a82-p0-root-203` | 82/p0 | corrected | medium | 第82条第一句是假释程序规则，经第79条可确定人民法院为程序主体；action_key不得保留条号，stage应由general改为execution。 |
| 4 | `criminal-law-2009-a82-p0-root-204` | 82/p0 | corrected | medium | 第82条第二句禁止未经法定程序假释；主体由第79条程序可知为人民法院，stage应为execution，继承root-203正确。 |
| 5 | `criminal-law-2009-a83-p0-root-205` | 83/p0 | corrected | high | 第83条第一句确定考验期限，是法律效果而非other；action_key去条号，期限移入time_scope，conditions不应重复整句。 |
| 6 | `criminal-law-2009-a83-p0-root-206` | 83/p0 | corrected | high | 第83条第二句与root-205是有期徒刑/无期徒刑的并列替代规则，不是对root-205的条件继承；modality=effect，conditions清空，十年为期限。 |
| 7 | `criminal-law-2009-a83-p1-root-207` | 83/p1 | corrected | high | 第83条第二款的起算规则同时适用于root-205和root-206；原conditions错承无期徒刑十年，应清空并同时继承两种考验期限。 |
| 8 | `criminal-law-2009-a84-p0-root-208` | 84/p0 | corrected | high | 第84条主干义务主体是“被宣告假释的犯罪分子”，不是未标明；“下列”不是条件，stage应为execution。 |
| 9 | `criminal-law-2009-a84-p1-一-209` | 84/p1/一 | corrected | high | 第84条第（一）项承接主干“应当遵守”，modal应为duty；actor不是“法律”，action_key去项号，并继承root-208。 |
| 10 | `criminal-law-2009-a84-p2-二-210` | 84/p2/二 | corrected | high | 第84条第（二）项是强制报告义务，主体为被宣告假释的犯罪分子；action_key去项号，conditions不重复整句，继承root-208。 |
| 11 | `criminal-law-2009-a84-p3-三-211` | 84/p3/三 | corrected | high | 第84条第（三）项为会客遵守义务，不是other；actor不是“法律”，action_key去项号并继承root-208。 |
| 12 | `criminal-law-2009-a84-p4-四-212` | 84/p4/四 | corrected | high | 第84条第（四）项义务主体为被宣告假释的犯罪分子；离开/迁居是触发条件，批准动作完整，stage=execution并继承root-208。 |
| 13 | `criminal-law-2009-a85-p0-root-213` | 85/p0 | corrected | medium | 第85条含公安机关监督、期满视为执行完毕和公开宣告三个规则，工程上应拆分；本行保留期满法律效果，条件两项分列，不能把全句塞入action_key。 |
| 14 | `criminal-law-2009-a86-p0-root-214` | 86/p0 | corrected | high | 第86条第一款撤销假释和数罪并罚的义务主体为人民法院；stage应由general改为execution，条件保留考验期内犯新罪。 |
| 15 | `criminal-law-2009-a86-p1-root-215` | 86/p1 | corrected | high | 第86条第二款是漏罪型撤销假释的独立适用事由，不是root-214新罪条件的加重档；actor=人民法院，stage=execution，清除对root-214的条件继承。 |
| 16 | `criminal-law-2009-a86-p2-root-216` | 86/p2 | corrected | high | 第86条第三款主体是人民法院，不是“部门”；国务院公安部门只是监管规范来源。两项条件须分别保留，stage=execution。 |
| 17 | `criminal-law-2009-a87-p0-root-217` | 87/p0 | corrected | high | 第87条主干是追诉期限届满的法律效果，不是other；“下列”不是可执行条件，stage应归investigation，具体期限由各项承载。 |
| 18 | `criminal-law-2009-a87-p1-一-218` | 87/p1/一 | corrected | high | 第87条第（一）项为五年追诉期限档；action_key去项号，条件只保留法定最高刑区间，期限入time_scope，继承主干root-217。 |
| 19 | `criminal-law-2009-a87-p2-二-219` | 87/p2/二 | corrected | high | 第87条第（二）项是独立刑档，不应继承第（一）项；action_key去项号，time_scope只保留十年，继承主干root-217。 |
| 20 | `criminal-law-2009-a87-p3-三-220` | 87/p3/三 | corrected | high | 第87条第（三）项为十五年追诉期限档；十年是法定最高刑条件，不是时间范围，原time_scope=十年\|十五年应改为十五年，并直接继承root-217。 |
| 21 | `criminal-law-2009-a87-p4-四-221` | 87/p4/四 | corrected | high | 第87条第（四）项为二十年追诉期限档；action_key去项号，条件保留无期徒刑/死刑，直接继承主干root-217而非上一档。 |
| 22 | `criminal-law-2009-a87-p4-四-222` | 87/p4/四 | corrected | medium | 第87条第（四）项后句是二十年期满后追诉的例外；原条件截断为“如果二十年以后认为”，应补“必须追诉”，并继承root-221。 |
| 23 | `criminal-law-2009-a88-p0-root-223` | 88/p0 | corrected | high | 第88条第一款是追诉期限例外效果；人民检察院等是立案/受理主体，不是本规范actor。两项条件分列，action_key去条号，继承root-217。 |
| 24 | `criminal-law-2009-a88-p1-root-224` | 88/p1 | corrected | high | 第88条第二款不是机关立案义务，而是机关不立案时追诉期限不受限制的法律效果；actor不能写三机关，条件须包含控告和不立案。 |
| 25 | `criminal-law-2009-a89-p0-root-225` | 89/p0 | corrected | high | 第89条第一句是追诉期限起算效果；action_key去条号，起算点移入time_scope，stage=investigation。 |
| 26 | `criminal-law-2009-a89-p0-root-226` | 89/p0 | corrected | high | 第89条第一句后段是连续/继续状态的特殊起算规则；条件只保留状态要件，action_key去整句重复，继承root-225正确。 |
| 27 | `criminal-law-2009-a89-p1-root-227` | 89/p1 | corrected | high | 第89条第二款是前罪期限重新起算规则，与root-226的连续/继续状态无关；应直接继承root-225，条件删除效果重复。 |
| 28 | `criminal-law-2009-a90-p0-root-228` | 90/p0 | corrected | high | 第90条授权主体是“自治区或者省的人民代表大会”，不是未标明；action_key去引导词并保留制定、报批两项动作，全国人大常委会是批准机关。 |
| 29 | `criminal-law-2009-a91-p0-root-229` | 91/p0 | corrected | high | 第91条主干是公共财产定义；action_key去条号并把三项列举并入定义，“下列”不是条件。项230—232应拒绝独立成例，quote扩展为连续原文。 |
| 30 | `criminal-law-2009-a91-p1-一-230` | 91/p1/一 | rejected | high | 第91条第（一）项“国有财产”只是公共财产定义的列举成员，无独立行为或法律效果；应并入root-229，原other和项号动作不成立。 |
| 31 | `criminal-law-2009-a91-p2-二-231` | 91/p2/二 | rejected | high | 第91条第（二）项“劳动群众集体所有的财产”只是定义成员；应并入root-229，且不应继承第（一）项root-230。 |
| 32 | `criminal-law-2009-a91-p3-三-232` | 91/p3/三 | rejected | high | 第91条第（三）项只是公共财产定义的列举成员；应并入root-229，原整句条件与序号动作均不构成独立规范。 |
| 33 | `criminal-law-2009-a91-p4-root-233` | 91/p4 | corrected | high | 第91条末款是公共财产定义的扩展规则；actor不是“国家”，条件只保留私人财产所处管理/使用/运输状态，继承root-229。 |
| 34 | `criminal-law-2009-a92-p0-root-234` | 92/p0 | corrected | high | 第92条主干是定义；“公民”是定义对象不是义务actor，action_key去条号并合并四项列举，quote扩展为完整条文。 |
| 35 | `criminal-law-2009-a92-p1-一-235` | 92/p1/一 | rejected | high | 第92条第（一）项是公民私人财产定义的列举成员，不是独立规范；应并入root-234，原actor=公民、序号动作和整句条件均不适当。 |
| 36 | `criminal-law-2009-a92-p2-二-236` | 92/p2/二 | rejected | high | 第92条第（二）项是定义列举成员，应并入root-234；个人、家庭是财产归属对象，不是独立规范主体。 |
| 37 | `criminal-law-2009-a92-p3-三-237` | 92/p3/三 | rejected | high | 第92条第（三）项是定义列举成员，应并入root-234；企业只是财产所有者类型，不能独立成规范。 |
| 38 | `criminal-law-2009-a92-p4-四-238` | 92/p4/四 | rejected | high | 第92条第（四）项是定义列举成员，应并入root-234；原other、个人主体及序号动作均不成立。 |
| 39 | `criminal-law-2009-a93-p0-root-239` | 93/p0 | corrected | high | 第93条第一款定义国家工作人员；actor应为定义所指人员类别而非“国家”，action_key去条号，定义内容不应重复作conditions。 |
| 40 | `criminal-law-2009-a93-p1-root-240` | 93/p1 | corrected | high | 第93条第二款是“以国家工作人员论”的定义扩展，不是procedure；actor不是“公司”，三类人员须完整保留，并继承root-239。 |
| 41 | `criminal-law-2009-a94-p0-root-241` | 94/p0 | corrected | high | 第94条定义司法工作人员；actor应体现职责限定而非泛称工作人员，action_key去条号，conditions清空。 |
| 42 | `criminal-law-2009-a95-p0-root-242` | 95/p0 | corrected | high | 第95条主干是重伤定义；三项是定义成员，应并入本行而非独立成规范，action_key去条号并展开完整定义，quote扩展为连续原文。 |
| 43 | `criminal-law-2009-a95-p1-一-243` | 95/p1/一 | rejected | high | 第95条第（一）项只是重伤定义的构成情形，无独立刑罚或义务；应并入root-242，原other与序号动作不成立。 |
| 44 | `criminal-law-2009-a95-p2-二-244` | 95/p2/二 | rejected | high | 第95条第（二）项只是重伤定义成员，应并入root-242；不应继承第（一）项root-243。 |
| 45 | `criminal-law-2009-a95-p3-三-245` | 95/p3/三 | rejected | high | 第95条第（三）项只是重伤定义成员，应并入root-242；原整句条件重复且无独立规范效果。 |
| 46 | `criminal-law-2009-a96-p0-root-246` | 96/p0 | corrected | high | 第96条定义“违反国家规定”；全国人大、国务院是规范制定主体，不是本定义actor。action_key去条号，定义内容移出conditions。 |
| 47 | `criminal-law-2009-a97-p0-root-247` | 97/p0 | corrected | high | 第97条定义首要分子；actor应为被定义的首要分子而非“组织”，action_key去条号，conditions清空。 |
| 48 | `criminal-law-2009-a98-p0-root-248` | 98/p0 | corrected | high | 第98条第一句是定义；action_key去条号即可，modality=definition、actor=未标明、conditions为空均适当。 |
| 49 | `criminal-law-2009-a98-p0-root-249` | 98/p0 | corrected | high | 第98条第二句是告诉才处理的例外许可；actor必须完整包含人民检察院和被害人的近亲属，条件补足“无法告诉”，stage=investigation并继承root-248。 |
| 50 | `criminal-law-2009-a99-p0-root-250` | 99/p0 | corrected | high | 第99条是计数口径定义；原字段仅action_key残留条号，应去条号，其余modality、actor、stage、空条件均正确。 |
| 51 | `criminal-law-2009-a100-p0-root-251` | 100/p0 | corrected | high | 第100条报告义务主体是依法受过刑事处罚的人；原inherited_from自引用应清除，条件删除主体冗余，时间范围补入伍/就业时。 |
| 52 | `criminal-law-2009-a100-p0-root-252` | 100/p0 | corrected | high | 第100条后段禁止隐瞒曾受刑事处罚；主体应为依法受过刑事处罚的人，action_key补隐瞒对象，继承root-251正确。 |
| 53 | `criminal-law-2009-a101-p0-root-253` | 101/p0 | corrected | high | 第101条是刑法总则的适用/冲突规则，不是procedure；actor“法律”错误，主规则priority不应标exception，但书进入exceptions。 |
| 54 | `criminal-law-2009-a102-p0-root-254` | 102/p0 | corrected | high | 第102条第一款是刑罚规范；action_key去条号并分离刑罚，两项构成要件分列，无期与十年以上入时间范围。 |
| 55 | `criminal-law-2009-a102-p1-root-255` | 102/p1 | corrected | high | 第102条第二款是参照前款处罚规则，不是机构自身的程序；境外机构等是勾结对象，条件两项分列并继承root-254。 |
| 56 | `criminal-law-2009-a103-p0-root-256` | 103/p0 | corrected | high | 第103条第一款首档处罚首要分子/罪行重大者；actor不能写“组织”，action_key去条号并分离刑罚，两类条件分列。 |
| 57 | `criminal-law-2009-a103-p0-root-257` | 103/p0 | corrected | high | 第103条首款第二档是积极参加者刑罚；应继承基本犯罪行为而非首要分子身份，action_key去条号/刑罚，时间保留三年以上十年以下。 |
| 58 | `criminal-law-2009-a103-p0-root-258` | 103/p0 | corrected | high | 第103条首款第三档是其他参加者刑罚；直接继承基本犯罪root-256，不继承积极参加档，actor与动作补全。 |
| 59 | `criminal-law-2009-a103-p1-root-259` | 103/p1 | corrected | high | 第103条第二款首段是独立煽动类犯罪；actor“国家”是危害对象不是主体，action_key去刑罚，时间保留五年以下。 |
| 60 | `criminal-law-2009-a103-p1-root-260` | 103/p1 | corrected | high | 第103条第二款后段是煽动犯罪加重档；应继承root-259的煽动行为，actor不是国家，条件补主体身份。 |
| 61 | `criminal-law-2009-a104-p0-root-261` | 104/p0 | corrected | high | 第104条首款首档；actor应为首要分子/罪行重大者，动作去条号并分离刑罚，条件分列。 |
| 62 | `criminal-law-2009-a104-p0-root-262` | 104/p0 | corrected | high | 第104条首款第二档；积极参加者继承基本武装叛乱/暴乱行为，不继承首要分子身份，动作与时间修正。 |
| 63 | `criminal-law-2009-a104-p0-root-263` | 104/p0 | corrected | high | 第104条首款第三档；其他参加者直接继承root-261基本行为，不继承积极参加档，actor和动作补全。 |
| 64 | `criminal-law-2009-a104-p1-root-264` | 104/p1 | corrected | high | 第104条第二款是依前款各档从重处罚规则；国家不是主体，被策动人员是行为对象，应继承前款三档并按参加程度适用。 |
| 65 | `criminal-law-2009-a105-p0-root-265` | 105/p0 | corrected | high | 第105条首款首档；actor应为首要分子/罪行重大者而非组织，动作去条号并分离刑罚。 |
| 66 | `criminal-law-2009-a105-p0-root-266` | 105/p0 | corrected | high | 第105条首款第二档；积极参加者继承root-265基本行为，不继承首要分子身份，动作与时间修正。 |
| 67 | `criminal-law-2009-a105-p0-root-267` | 105/p0 | corrected | high | 第105条首款第三档；其他参加者直接继承root-265基本行为，不继承积极参加档。 |
| 68 | `criminal-law-2009-a105-p1-root-268` | 105/p1 | corrected | high | 第105条第二款首段是独立煽动类犯罪；国家是颠覆对象不是主体，动作去刑罚，时间保留五年以下。 |
| 69 | `criminal-law-2009-a105-p1-root-269` | 105/p1 | corrected | high | 第105条第二款后段是煽动犯罪加重档；继承root-268基本行为，actor不是国家，补首要分子/罪行重大条件。 |
| 70 | `criminal-law-2009-a106-p0-root-270` | 106/p0 | corrected | high | 第106条是参照第103—105条各档从重处罚；境外机构是勾结对象不是actor，action_key去条号，inherited_from应覆盖被援引各档。 |
| 71 | `criminal-law-2009-a107-p0-root-271` | 107/p0 | corrected | high | 第107条首段处罚直接责任人员；资助机构是条件主体而非受罚actor，动作去条号/刑罚，并继承被资助的四类基本犯罪。 |
| 72 | `criminal-law-2009-a107-p0-root-272` | 107/p0 | corrected | high | 第107条后段是情节严重加重档；actor仍为直接责任人员，应继承root-271基本资助犯罪及被援引四罪，时间只保留五年以上。 |
| 73 | `criminal-law-2009-a108-p0-root-273` | 108/p0 | corrected | high | 第108条首段是投敌叛变刑罚；动作去条号并分离刑罚，conditions仅保留构成行为，时间保留三年以上十年以下。 |
| 74 | `criminal-law-2009-a108-p0-root-274` | 108/p0 | corrected | high | 第108条后段是加重档；被带领人员是行为对象不是actor，应继承root-273基本投敌叛变并保留两类加重情形。 |
| 75 | `criminal-law-2009-a109-p0-root-275` | 109/p0 | corrected | high | 第109条首段主体是国家机关工作人员，不是国家；动作去条号/刑罚，履职期间、叛逃行为和危害安全三项条件分列，stage=general。 |
| 76 | `criminal-law-2009-a109-p0-root-276` | 109/p0 | corrected | high | 第109条第二档是情节严重加重刑；应继承root-275基本叛逃行为，actor仍为国家机关工作人员，stage由execution改general。 |
| 77 | `criminal-law-2009-a109-p1-root-277` | 109/p1 | corrected | high | 第109条第二款是依前款两档从重处罚；actor应完整包含掌握国家秘密的国家工作人员，继承root-275、276，不能仅标国家。 |
| 78 | `criminal-law-2009-a110-p0-root-278` | 110/p0 | corrected | high | 第110条主档是间谍犯罪刑罚；actor“国家”是危害对象，动作去条号。两项列举为择一构成行为，应并入本行，quote扩展为连续原文。 |
| 79 | `criminal-law-2009-a110-p0-root-279` | 110/p0 | corrected | high | 第110条情节较轻档应继承root-278的间谍行为与危害安全条件，不能只保留“情节较轻”；actor不是国家，动作去刑罚。 |
| 80 | `criminal-law-2009-a110-p1-一-280` | 110/p1/一 | rejected | high | 第110条第（一）项只是“有下列间谍行为之一”的择一构成情形，无独立刑罚；应并入root-278，并由root-279继承，原other/组织/序号动作不成立。 |
| 81 | `criminal-law-2009-a110-p2-二-281` | 110/p2/二 | rejected | high | 第110条第（二）项只是间谍行为列举成员，应并入root-278；敌人是行为对象，不是actor，且不应继承第（一）项。 |
| 82 | `criminal-law-2009-a111-p0-root-282` | 111/p0 | corrected | high | 第111条首档中境外机构是服务对象不是actor；动作去条号/刑罚，目的/对象与行为分列，时间保留五年以上十年以下。 |
| 83 | `criminal-law-2009-a111-p0-root-283` | 111/p0 | corrected | high | 第111条特别严重档应继承root-282基本行为；actor不能标机构，动作去刑罚，时间区分十年以上与无期。 |
| 84 | `criminal-law-2009-a111-p0-root-284` | 111/p0 | corrected | high | 第111条情节较轻档应回到root-282基本犯，不能继承特别严重档；actor不是机构，时间只保留五年以下。 |
| 85 | `criminal-law-2009-a112-p0-root-285` | 112/p0 | corrected | high | 第112条首档是资敌刑罚；动作去条号并分离刑罚，战时与资敌行为分列条件，时间区分十年以上/无期。 |
| 86 | `criminal-law-2009-a112-p0-root-286` | 112/p0 | corrected | high | 第112条情节较轻档应继承root-285基本资敌行为；原继承方向正确，但动作去条号/刑罚并补战时条件。 |
| 87 | `criminal-law-2009-a113-p0-root-287` | 113/p0 | corrected | high | 第113条首句是死刑裁量刑罚规范，actor为人民法院；四个排除条款应进入exceptions而非混入正面条件，stage=general。 |
| 88 | `criminal-law-2009-a113-p1-root-288` | 113/p1 | corrected | high | 第113条第二句是本章犯罪的可选没收财产刑；actor为人民法院，不是国家，action_key去引导词并保留本章罪条件，stage=general。 |
| 89 | `criminal-law-2009-a114-p0-root-289` | 114/p0 | corrected | high | 第114条是危险方法犯罪刑罚；动作去条号/刑罚，行为、危害公共安全、尚未造成严重后果三项条件分列。 |
| 90 | `criminal-law-2009-a115-p0-root-290` | 115/p0 | corrected | high | 第115条首款是实害结果加重刑罚；动作去条号并分离刑罚，行为与实害结果分列，时间范围保留十年以上/无期/死刑。 |
| 91 | `criminal-law-2009-a115-p1-root-291` | 115/p1 | corrected | high | 第115条第二款首段是过失犯罪刑罚；应继承root-290前款行为，但条件展开为过失实害犯，动作去条号/刑罚。 |
| 92 | `criminal-law-2009-a115-p1-root-292` | 115/p1 | corrected | high | 第115条第二款后段是过失犯情节较轻档；继承root-291，不直接跳回前款，动作去条号并保留减轻情节。 |
| 93 | `criminal-law-2009-a116-p0-root-293` | 116/p0 | corrected | high | 第116条是破坏交通工具危险犯刑罚；动作去条号/刑罚，破坏对象、具体危险、未造成严重后果三项条件分列。 |
| 94 | `criminal-law-2009-a117-p0-root-294` | 117/p0 | corrected | high | 第117条是破坏交通设施危险犯刑罚；动作去条号/刑罚，破坏行为、具体危险、未造成严重后果三项条件分列。 |
| 95 | `criminal-law-2009-a118-p0-root-295` | 118/p0 | corrected | high | 第118条是破坏易燃易爆设备危险犯刑罚；动作去条号/刑罚，三项条件完整保留，stage=general。 |
| 96 | `criminal-law-2009-a119-p0-root-296` | 119/p0 | corrected | high | 第119条首款是实害结果刑罚；动作去条号并分离刑罚，破坏对象与严重后果分列，时间范围保留十年以上/无期/死刑。 |
| 97 | `criminal-law-2009-a119-p1-root-297` | 119/p1 | corrected | high | 第119条第二款首段是过失犯罪；继承root-296前款行为，条件展开为过失破坏并造成严重后果，动作去条号/刑罚。 |
| 98 | `criminal-law-2009-a119-p1-root-298` | 119/p1 | corrected | high | 第119条第二款后段是过失犯情节较轻档；继承root-297，动作去条号/刑罚并保留减轻情节。 |
| 99 | `criminal-law-2009-a120-p0-root-299` | 120/p0 | corrected | high | 第120条首档主体是组织、领导和积极参加者，不是抽象“组织”；动作去条号/刑罚，时间保留三年以上十年以下。 |
| 100 | `criminal-law-2009-a120-p0-root-300` | 120/p0 | corrected | high | 第120条后档是其他参加者刑罚；actor不能写组织，action_key补“其他”并去条号/刑罚，继承root-299的恐怖活动组织语境。 |

## 八、校验与限制

- JSONL 共100行、100个唯一 norm_id，顺序与输入一致；88条 corrected 均含完整 template/applicability，12条 rejected 的修正字段均为 null。
- 所有 corrected_quote 均为 normalized 对应条文的连续子串；official_url 全部使用同一国家法律法规数据库详情页。
- 只写入本报告与 `norm-c103.jsonl`，未修改 inventory、黄金集、源码或其他复核切片。
