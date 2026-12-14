# 公司法规范实例复核：norm-c084

## 一、范围、依据与口径

- 复核对象：[norm-c084.jsonl](<reviews/round2/norm-review/slices-compact/norm-c084.jsonl>) 全部 **100** 个实例，均为《中华人民共和国公司法》（`company-law-2023`，2023-12-29公布，2024-07-01施行）第13—47条，实例尾号32—131。
- 逐条比对：[company-law-2023.json](<data/normalized/company-law-2023.json>) 对应条文全文、[inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template/applicability/span/inherited_from/table，以及 [major-defects.md](<reviews/legal-experts/major-defects.md>)/[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。
- 引文与跨度：**100/100** 输入引文与 normalized 条文及 inventory `span.quote` 逐字一致，偏移切片无 mismatch；compact切片字段与inventory一致。9处因拆分/合并而收窄或扩展 `corrected_quote`，均为对应条文连续子串。
- 区域与表格：100条均为 `region=main`、`table={}`。当前inventory的 `company-law-2023.skipped_fragments=[]`；专家报告统计的该公司法5个历史表号误隔离不在本片第13—47条，本片无碎片恢复或表格元数据问题。
- 官方法源：[国家法律法规数据库《中华人民共和国公司法》（2023）](https://flk.npc.gov.cn/detail?id=ff8081818c9108eb018cb6922f750c07)。
- 粒度口径：同句异主体/异模态保留现有拆分行并分别修正；纯条件清单、定义范围清单、公示/章程内容清单并入主干后拒绝独立实例；但书并入主规则例外；受“100个输入实例”边界约束，不新增行。
- 本轮只写入本目录的 [norm-c084.jsonl](<reviews/round2/norm-review/results/norm-c084.jsonl>) 与 [norm-c084.md](<reviews/round2/norm-review/results/norm-c084.md>)，未修改inventory、黄金集、源码、normalized原文或Lean文件。

## 二、结论汇总

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 6 |
| corrected | 70 |
| rejected | 24 |
| needs_legal_review | 0 |
| **合计** | **100** |

| confidence | 数量 |
|---|---:|
| high | 94 |
| medium | 6 |
| low | 0 |

### 保留实例的模态分布

| modality | 数量 |
|---|---:|
| definition | 1 |
| duty | 32 |
| effect | 13 |
| liability | 5 |
| other | 2 |
| permission | 8 |
| power | 1 |
| procedure | 6 |
| prohibition | 6 |
| right | 2 |

### 保留实例的阶段分布

| stage | 数量 |
|---|---:|
| decision | 10 |
| execution | 1 |
| general | 58 |
| pre_decision | 1 |
| review | 6 |

## 三、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 轻微瑕疵但书合并 | `a26-p0-root-64/65` | root-64保留撤销权并吸收轻微瑕疵例外；root-65拒绝独立实例。 |
| 同句重复误抽 | `a26-p1-root-66/67` | root-66的duty残片与root-67同span，拒绝root-66，保留root-67的permission。 |
| 决议不成立条件清单合并 | `a27-p0-root-69`、`a27-p1~p4-70~73` | root-69保留“决议不成立”效果并吸收四项或选情形；70—73拒绝独立实例。 |
| 登记事项定义范围合并 | `a32-p0-root-83`、`a32-p1~p6-84~89` | root-83保留定义并吸收六项登记事项；84—89拒绝独立实例。 |
| 公示内容清单合并 | `a40-p0-root-105`、`a40-p1~p4-106~109` | root-105保留公示义务并吸收四项内容；106—109拒绝独立实例。 |
| 章程内容清单合并 | `a46-p0-root-121`、`a46-p1~p8-122~129` | root-121保留载明义务并吸收八项内容；122—129拒绝独立实例。 |
| 同句异动作保留 | `a21-p0-root-54/55`、`a30-p0-root-78/79` | 守法行权与禁止滥用、提交文件与材料质量分别保留并收窄quote。 |
| 复合义务/效果单行处理 | `a37-root-102`、`a40-root-105`、`a46-root-121` | 公司义务与登记机关公告分别进入action/consequence；内容清单并入单行，不新增输入外实例。 |
| 无依据新增 | 0 | 100个输入实例全部覆盖，不新增行；24个拒绝均有明确合并或去重去向。 |

## 四、主要修复事项

1. **主体纠偏**：清除把“法律”“人民法院”“国家”等法源或程序机关当规范主体的误标；补全股东、股东会、董事会、公司登记机关、国务院市场监督管理部门、公司工会、设立时的股东、第三人等真实主体。
2. **模态重分层**：法人资格、决议无效/不成立、撤销权消灭、营业执照效力、注册资本计算、设立后果承受等改为effect；股东诉权、第三人选择权、职工组织工会权改为right/permission；赔偿责任与连带责任保留liability并把通用后果移入consequence。
3. **条件去污染**：删除整句自指、主体清单、条号/项号残片和“下列”占位；补足设立公司、投资担保、关联担保、决议违法、材料不齐、变更登记等真实触发事实。
4. **例外与期限**：第24条章程例外、第26条轻微瑕疵例外进入exceptions；第26条六十日/一年期限补起算点，第29条批准手续补“公司登记前”。
5. **阶段纠偏**：投资担保决议、会议表决、决议成立归decision；撤销诉讼及决议被司法宣告后的登记纠偏归review；登记机关告知补正材料保持pre_decision；追偿权归execution；组织法内容和一般法律效果保持general。
6. **继承链清理**：列表项不再错误继承上一项；主干、但书、后续义务按实际语义回指。跨切片引用root-31已核实存在；所有继承目标均存在于inventory。
7. **原文边界**：第47条同条还有root-132“五年内缴足”和root-133“特别规定从其规定”，均不在本100条切片；本稿只纠正root-131的注册资本计算规则，并在证据中提示后续切片复核，不擅自新增行。

## 五、与两份历史缺陷报告的交叉核对

- **major-defects**：本片无劳动合同法赔偿责任或立法法第111条直接实例；但同样出现法源/对象冒充主体、连接词或条号残片、整句复述、条件丢失和错误继承。本稿按“主体＋触发条件＋动作/法律效果＋阶段＋例外”重建，未以审计候选数替代语义正确性。
- **skipped-fragments**：本片100条均正文且table为空，不涉及附件三、税率表、事故等级表或表格碎片恢复。专家报告统计的公司法5个表误隔离不在第13—47条；本片清单合并是规范粒度处理，不是碎片恢复。

## 六、逐条复核

| # | norm_id | 判定 | 纠正后模态 / 主体 / 动作 / 阶段 | 置信度 | 证据与理由 |
|---:|---|---|---|---:|---|
| 1 | `company-law-2023-a13-p0-root-32` | corrected | effect / 子公司 / 具有法人资格，依法独立承担民事责任 / general | high | normalized L168；inventory span 15-36。本句是子公司法人资格与独立责任的法律效果，不是公司自身的liability；删除自指条件，补公司设立子公司这一触发事实并继承root-31。 |
| 2 | `company-law-2023-a13-p1-root-33` | corrected | permission / 公司 / 设立分公司 / general | high | normalized L168；inventory span 37-47。permission、主体和动作正确，但conditions错误继承子公司独立责任；删除该无关条件，保留general阶段和空例外/期间/继承。 |
| 3 | `company-law-2023-a13-p1-root-34` | corrected | effect / 分公司 / 不具有法人资格，其民事责任由公司承担 / general | high | normalized L168；inventory span 47-69。这是分公司法律地位及责任归属的效果规范，不是other；主体改为分公司，条件改为公司设立分公司并继承root-33。 |
| 4 | `company-law-2023-a14-p0-root-35` | confirmed_correct | permission / 公司 / 向其他企业投资 / general | high | normalized L180；inventory span 0-17。permission/公司/向其他企业投资，general阶段、无条件、空例外/期间/继承及准确quote均正确。 |
| 5 | `company-law-2023-a14-p1-root-36` | corrected | effect / 公司 / 适用法律关于不得成为对所投资企业债务承担连带责任出资人的禁止规定 / general | high | normalized L180；inventory span 18-54。“法律”是法源不是行为主体；本款是以法律存在禁止规定为条件的特别适用指引，不是无条件禁止，故改为effect/公司并标exception优先级。 |
| 6 | `company-law-2023-a15-p0-root-37` | corrected | procedure / 董事会或者股东会 / 按照公司章程的规定，对公司向其他企业投资或者为他人提供担保作出决议 / decision | high | normalized L192；inventory span 0-46。决议主体是董事会或者股东会，不是泛称公司；action删除条号并补决议对象，条件只保留投资或担保行为，阶段改为decision。 |
| 7 | `company-law-2023-a15-p0-root-38` | corrected | prohibition / 公司 / 超过公司章程规定的投资或者担保总额及单项投资或者担保数额限额 / decision | high | normalized L192；inventory span 46-89。禁止主体公司正确，但action“超过规定的限额”缺对象；补足章程限额对象，保留章程设限条件并继承同条决议语境。 |
| 8 | `company-law-2023-a15-p1-root-39` | corrected | duty / 股东会 / 对公司为公司股东或者实际控制人提供担保的事项作出决议 / decision | high | normalized L192；inventory span 90-119。“应当经股东会决议”的义务主体是股东会；action补作出决议的对象，条件删除句末语气词并继承一般投资担保决议规则。 |
| 9 | `company-law-2023-a15-p2-root-40` | corrected | prohibition / 前款规定的股东或者受前款规定的实际控制人支配的股东 / 参加前款规定事项的表决 / decision | high | normalized L192；inventory span 120-160。禁止主体是关联股东及受实际控制人支配的股东，不是公司；主体清单移出conditions，条件回指root-39的关联担保事项。 |
| 10 | `company-law-2023-a15-p2-root-41` | corrected | procedure / 出席会议的其他股东 / 以所持表决权的过半数通过该项表决 / decision | high | normalized L192；inventory span 160-186。这是关联担保事项的过半通过程序，不是other；主体为出席会议的其他股东，action补完整，删除整句自指条件并继承root-39/40。 |
| 11 | `company-law-2023-a16-p0-root-42` | confirmed_correct | duty / 公司 / 保护职工的合法权益依法与职工签订劳动合同参加社会保险加强劳动保护实现安全生产 / general | high | normalized L204；inventory span 0-52。duty/公司/保护职工合法权益、签订劳动合同、参加社会保险、加强劳动保护、实现安全生产，general阶段及空条件/例外/期间/继承均正确。 |
| 12 | `company-law-2023-a16-p1-root-43` | confirmed_correct | duty / 公司 / 采用多种形式加强公司职工的职业教育和岗位培训提高职工素质 / general | high | normalized L204；inventory span 53-88。duty/公司/采用多种形式加强职业教育和岗位培训提高职工素质，general阶段及空条件/例外/期间/继承均正确。 |
| 13 | `company-law-2023-a17-p0-root-44` | corrected | right / 公司职工 / 依照《中华人民共和国工会法》组织工会，开展工会活动，维护职工合法权益 / general | high | normalized L216；inventory span 0-44。主体是公司职工而非公司；该句确认职工组织工会、开展活动、维护权益的权利，宜标right；action删除条号。 |
| 14 | `company-law-2023-a17-p0-root-45` | confirmed_correct | duty / 公司 / 为本公司工会提供必要的活动条件 / general | high | normalized L216；inventory span 44-64。duty/公司/为本公司工会提供必要的活动条件，general阶段、空条件/例外/期间/继承及准确quote均正确。 |
| 15 | `company-law-2023-a17-p0-root-46` | corrected | duty / 公司工会 / 代表职工就职工的劳动报酬、工作时间、休息休假、劳动安全卫生和保险福利等事项依法与公司签订集体合同 / general | high | normalized L216；inventory span 64-117。主体是公司工会而非公司；签订集体合同是法定职责，宜标duty；整句不是适用条件，删除自指conditions。 |
| 16 | `company-law-2023-a17-p1-root-47` | corrected | duty / 公司 / 依照宪法和有关法律的规定，建立健全以职工代表大会为基本形式的民主管理制度，通过职工代表大会或者其他形式实行民主管理 / general | high | normalized L216；inventory span 118-179。民主管理是公司义务而非一般procedure；action去条号并完整保留制度、渠道和民主管理内容，删除整句复述条件。 |
| 17 | `company-law-2023-a17-p2-root-48` | corrected | duty / 公司 / 听取公司工会的意见，并通过职工代表大会或者其他形式听取职工的意见和建议 / decision | high | normalized L216；inventory span 180-257。模态、主体、动作和条件均正确，但阶段应为company decision而非general；听取意见发生在研究决定重大事项时。 |
| 18 | `company-law-2023-a18-p0-root-49` | corrected | other / 公司 / 根据中国共产党章程的规定设立中国共产党的组织，开展党的活动 / general | medium | normalized L228；inventory span 0-41。这是公司中党组织设立与活动的组织规则；action删除条号，条件只保留“在公司中”，不重复整句。模态保留other以避免把未明示“应当”的组织条款过度义务化。 |
| 19 | `company-law-2023-a18-p0-root-50` | corrected | duty / 公司 / 为党组织的活动提供必要条件 / general | medium | normalized L228；inventory span 41-59。义务主体公司正确；条件应回指root-49的公司党组织，而不是把“开展党的活动”也列为条件，补继承root-49。 |
| 20 | `company-law-2023-a19-p0-root-51` | confirmed_correct | duty / 公司 / 遵守法律法规遵守社会公德、商业道德诚实守信接受政府和社会公众的监督 / general | high | normalized L240；inventory span 0-53。duty/公司/遵守法律法规、社会公德、商业道德、诚实守信并接受监督，条件“公司从事经营活动”准确，general阶段及空例外/期间/继承均正确。 |
| 21 | `company-law-2023-a20-p0-root-52` | corrected | duty / 公司 / 充分考虑公司职工、消费者等利益相关者的利益以及生态环境保护等社会公共利益，承担社会责任 / general | high | normalized L252；inventory span 0-60。“应当”表达公司经营中的社会责任义务，不是liability；consequence清空，action删除条号并保留利益相关者与公共利益对象。 |
| 22 | `company-law-2023-a20-p1-root-53` | corrected | other / 国家 / 鼓励公司参与社会公益活动，公布社会责任报告 / general | high | normalized L252；inventory span 61-85。主体国家正确，但action含主体复述且条件错误继承上款“公司从事经营活动”；本款是独立鼓励政策，删除该条件并保留other。 |
| 23 | `company-law-2023-a21-p0-root-54` | corrected | duty / 公司股东 / 遵守法律、行政法规和公司章程，依法行使股东权利 / general | high | normalized L264；inventory span 0-58。义务主体是公司股东而非公司；action去条号，quote收窄到本条义务分句，与root-55的禁止分句分离。 |
| 24 | `company-law-2023-a21-p0-root-55` | corrected | prohibition / 公司股东 / 滥用股东权利损害公司或者其他股东的利益 / general | high | normalized L264；inventory span 0-58。禁止主体是公司股东而非公司；action内容完整，quote收窄到“不得”禁止分句，避免与root-54共享过宽引文。 |
| 25 | `company-law-2023-a21-p1-root-56` | corrected | liability / 公司股东 / 承担赔偿责任 / general | high | normalized L264；inventory span 59-93。责任主体是滥用权利的公司股东；触发行为与损害结果分列conditions，通用后果进入consequence，不再把整句当action_key；继承root-55。 |
| 26 | `company-law-2023-a22-p0-root-57` | corrected | prohibition / 公司的控股股东、实际控制人、董事、监事、高级管理人员 / 利用关联关系损害公司利益 / general | high | normalized L276；inventory span 0-47。禁止主体是五类公司人员而非公司；主体清单不是conditions，删除该条件，action保留完整禁止内容。 |
| 27 | `company-law-2023-a22-p1-root-58` | corrected | liability / 公司的控股股东、实际控制人、董事、监事、高级管理人员 / 承担赔偿责任 / general | high | normalized L276；inventory span 48-73。责任主体承前款为五类公司人员；条件删除重复全句，保留违法利用关联关系和公司损失，后果进入consequence并继承root-57。 |
| 28 | `company-law-2023-a23-p0-root-59` | corrected | liability / 公司股东 / 对公司债务承担连带责任 / general | high | normalized L288；inventory span 0-60。刺破公司面纱的责任主体是公司股东；删除重复全句条件，保留滥用、逃债、严重损害三项累积要件，consequence只保留责任后果。 |
| 29 | `company-law-2023-a23-p1-root-60` | corrected | liability / 各公司 / 对任一公司的债务承担连带责任 / general | high | normalized L288；inventory span 61-105。责任主体是各公司而非股东或泛称公司；删除带主体尾巴的重复条件，保留股东控制两个以上公司并实施前款行为，继承root-59。 |
| 30 | `company-law-2023-a23-p2-root-61` | corrected | liability / 股东 / 对公司债务承担连带责任 / general | high | normalized L288；inventory span 106-152。一人公司财产混同责任的主体是股东；删除重复全句条件，保留一人公司及不能证明财产独立两项要件，consequence单列。 |
| 31 | `company-law-2023-a24-p0-root-62` | corrected | permission / 公司股东会、董事会、监事会 / 召开会议和表决采用电子通信方式 / decision | high | normalized L300；inventory span 0-49。权限主体是股东会、董事会、监事会三类组织，不是泛称公司；action删除但书，章程例外进入exceptions，主规则priority不再误标exception。 |
| 32 | `company-law-2023-a25-p0-root-63` | corrected | effect / 公司股东会、董事会 / 决议无效 / general | high | normalized L312；inventory span 0-33。本条确认决议内容违法的无效法律效果，不是other；actor取决议机关，action去条号，条件只保留违法内容，后果进入consequence。 |
| 33 | `company-law-2023-a26-p0-root-64` | corrected | permission / 股东 / 自决议作出之日起六十日内请求人民法院撤销决议 / review | high | normalized L324；inventory span 0-83。撤销权主体是股东，阶段为review；条件去除主体和期限尾巴，轻微瑕疵但书并入exceptions，time_scope补起算点，quote扩展到完整主规则及例外。 |
| 34 | `company-law-2023-a26-p0-root-65` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L324；inventory span 83-127。本句只是root-64撤销权的轻微瑕疵例外，不是独立other规范；已并入company-law-2023-a26-p0-root-64的exceptions并扩展其quote。 |
| 35 | `company-law-2023-a26-p1-root-66` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L324；inventory span 128-177。本行与root-67同span同句，duty及“知道……六十日内”动作均为误抽；保留root-67的permission/请求人民法院撤销，拒绝本重复残片。 |
| 36 | `company-law-2023-a26-p1-root-67` | corrected | permission / 股东 / 自知道或者应当知道股东会决议作出之日起六十日内请求人民法院撤销决议 / review | high | normalized L324；inventory span 128-177。未被通知股东享有撤销权，模态permission、主体股东；条件补完整，action补撤销对象，期限补起算点并继承一般撤销权root-64。 |
| 37 | `company-law-2023-a26-p1-root-68` | corrected | effect / 股东 / 撤销权消灭 / review | high | normalized L324；inventory span 177-203。这是逾期不行权的法律效果，不是other；主体为股东，action/consequence分离，条件删除效果复述，期限补起算点并继承root-67。 |
| 38 | `company-law-2023-a27-p0-root-69` | corrected | effect / 公司股东会、董事会 / 决议不成立 / decision | high | normalized L336；inventory span 0-31。主干是决议不成立法律效果；四项或选情形全部并入conditions，删除“有下列情形之一”占位，quote扩展到完整清单。 |
| 39 | `company-law-2023-a27-p1-一-70` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L336；inventory span 32-52。第（一）项只是root-69决议不成立的触发情形，不是独立行为规范；已并入company-law-2023-a27-p0-root-69的conditions。 |
| 40 | `company-law-2023-a27-p2-二-71` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L336；inventory span 53-76。第（二）项只是root-69决议不成立的触发情形，不是独立行为规范；已并入company-law-2023-a27-p0-root-69的conditions。 |
| 41 | `company-law-2023-a27-p3-三-72` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L336；inventory span 77-120。第（三）项只是root-69决议不成立的出席人数/表决权不足情形；已并入company-law-2023-a27-p0-root-69的conditions。 |
| 42 | `company-law-2023-a27-p4-四-73` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L336；inventory span 121-166。第（四）项只是root-69决议不成立的同意人数/表决权不足情形；已并入company-law-2023-a27-p0-root-69的conditions。 |
| 43 | `company-law-2023-a28-p0-root-74` | corrected | duty / 公司 / 向公司登记机关申请撤销根据该决议已办理的登记 / review | high | normalized L348；inventory span 0-65。公司撤销登记义务正确；条件删除主语残留，阶段改为review，并继承无效、撤销、不成立三类决议规则。 |
| 44 | `company-law-2023-a28-p1-root-75` | corrected | effect / 公司 / 根据该决议与善意相对人形成的民事法律关系不受影响 / review | high | normalized L348；inventory span 66-123。人民法院是宣告机关而非本规范主体；本条确认善意相对人民事法律关系不受影响，actor改为公司，条件与效果分离并继承三类决议规则。 |
| 45 | `company-law-2023-a29-p0-root-76` | corrected | duty / 公司 / 依法向公司登记机关申请设立登记 / general | high | normalized L360；inventory span 0-29。duty、主体和动作正确，但quote中的“设立公司”是适用触发事实，应进入conditions；阶段保持general。 |
| 46 | `company-law-2023-a29-p1-root-77` | corrected | duty / 公司 / 在公司登记前依法办理批准手续 / general | high | normalized L360；inventory span 30-68。“法律、行政法规”是批准义务的法源不是主体；主体改为公司，条件补法律行政法规要求报批，期限单列并继承设立登记root-76。 |
| 47 | `company-law-2023-a30-p0-root-78` | corrected | duty / 公司 / 提交设立登记申请书、公司章程等文件 / general | high | normalized L372；inventory span 0-50。提交文件义务主体公司正确；action与材料质量义务拆分，条件补申请设立公司，quote收窄到提交文件分句。 |
| 48 | `company-law-2023-a30-p0-root-79` | corrected | duty / 公司 / 确保提交的相关材料真实、合法和有效 / general | high | normalized L372；inventory span 0-50。本行是材料真实性、合法性、有效性义务，不是残缺动作“真实、合法和有效”；补动词和对象，quote收窄并继承提交文件root-78。 |
| 49 | `company-law-2023-a30-p1-root-80` | corrected | duty / 公司登记机关 / 一次性告知需要补正的材料 / pre_decision | high | normalized L372；inventory span 51-90。义务主体是公司登记机关而非公司；条件删除机关主语尾巴，保留材料不齐或形式违法，pre_decision阶段正确并继承申请材料语境。 |
| 50 | `company-law-2023-a31-p0-root-81` | corrected | procedure / 公司登记机关 / 分别登记为有限责任公司或者股份有限公司 / decision | high | normalized L384；inventory span 0-53。登记主体是公司登记机关；action去条号并补登记对象，条件删除整句复述，阶段由general改为decision。 |
| 51 | `company-law-2023-a31-p0-root-82` | corrected | prohibition / 公司登记机关 / 登记为有限责任公司或者股份有限公司 / decision | high | normalized L384；inventory span 53-87。不得登记的主体是公司登记机关而非公司；条件准确，阶段改为decision并继承符合条件登记规则root-81。 |
| 52 | `company-law-2023-a32-p0-root-83` | corrected | definition / 公司登记事项 / 包括名称、住所、注册资本、经营范围、法定代表人的姓名、有限责任公司股东或者股份有限公司发起人的姓名或者名称 / general | high | normalized L396；inventory span 0-15。definition正确，但actor应为被定义术语“公司登记事项”；六项内容全部并入action，quote扩展到完整清单，删除条号残片。 |
| 53 | `company-law-2023-a32-p1-一-84` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L396；inventory span 16-22。“名称”只是root-83公司登记事项定义的范围成员；已并入company-law-2023-a32-p0-root-83，不独立成other规范。 |
| 54 | `company-law-2023-a32-p2-二-85` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L396；inventory span 23-29。“住所”只是root-83公司登记事项定义的范围成员；已并入company-law-2023-a32-p0-root-83。 |
| 55 | `company-law-2023-a32-p3-三-86` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L396；inventory span 30-38。“注册资本”只是root-83公司登记事项定义的范围成员；已并入company-law-2023-a32-p0-root-83。 |
| 56 | `company-law-2023-a32-p4-四-87` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L396；inventory span 39-47。“经营范围”只是root-83公司登记事项定义的范围成员；原整句条件自指，已并入company-law-2023-a32-p0-root-83。 |
| 57 | `company-law-2023-a32-p5-五-88` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L396；inventory span 48-60。“法定代表人的姓名”只是root-83公司登记事项定义的范围成员；已并入company-law-2023-a32-p0-root-83。 |
| 58 | `company-law-2023-a32-p6-六-89` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L396；inventory span 61-90。股东/发起人姓名或名称只是root-83公司登记事项定义的范围成员；已并入company-law-2023-a32-p0-root-83。 |
| 59 | `company-law-2023-a32-p7-root-90` | corrected | duty / 公司登记机关 / 将前款规定的公司登记事项通过国家企业信用信息公示系统向社会公示 / general | high | normalized L396；inventory span 91-131。公示义务主体是公司登记机关而非公司；原条件误承第（六）项，删除并继承root-83的登记事项定义。 |
| 60 | `company-law-2023-a33-p0-root-91` | corrected | procedure / 公司登记机关 / 发给公司营业执照 / general | high | normalized L408；inventory span 0-30。发照主体是公司登记机关；action去条号，条件只保留公司依法设立，阶段保持general。 |
| 61 | `company-law-2023-a33-p0-root-92` | corrected | effect / 公司 / 公司营业执照签发日期为公司成立日期 / general | high | normalized L408；inventory span 30-48。这是公司成立日期的法律效果，不是other；条件改为营业执照已经签发，效果进入consequence并继承发照root-91。 |
| 62 | `company-law-2023-a33-p1-root-93` | corrected | duty / 未标明 / 在公司营业执照中载明公司的名称、住所、注册资本、经营范围、法定代表人姓名等事项 / general | medium | normalized L408；inventory span 49-89。本句未明示载明义务人，保守记“未标明”，不臆造公司或登记机关；action补“在公司营业执照中”，删除错误发照条件并继承root-91。 |
| 63 | `company-law-2023-a33-p2-root-94` | corrected | permission / 公司登记机关 / 发给电子营业执照 / general | high | normalized L408；inventory span 90-107。发照权限主体是公司登记机关而非公司；条件改为公司依法设立，继承root-91的营业执照语境。 |
| 64 | `company-law-2023-a33-p2-root-95` | corrected | effect / 电子营业执照 / 与纸质营业执照具有同等法律效力 / general | medium | normalized L408；inventory span 107-129。“法律”不是主体；本条确认电子营业执照的效力等同性，actor取电子营业执照，条件回指发照权限并继承root-94。 |
| 65 | `company-law-2023-a34-p0-root-96` | confirmed_correct | duty / 公司 / 依法办理变更登记 / general | high | normalized L420；inventory span 0-29。duty/公司/依法办理变更登记，条件“公司登记事项发生变更”准确，general阶段及空例外/期间/继承均正确。 |
| 66 | `company-law-2023-a34-p1-root-97` | corrected | prohibition / 公司 / 对抗善意相对人 / general | high | normalized L420；inventory span 30-59。禁止规范的主体、动作和条件正确；为明确未经登记/变更登记的适用语境，补继承root-96，其余字段保持。 |
| 67 | `company-law-2023-a35-p0-root-98` | corrected | duty / 公司 / 向公司登记机关提交公司法定代表人签署的变更登记申请书、依法作出的变更决议或者决定等文件 / general | high | normalized L432；inventory span 0-61。duty、主体和动作正确；补“公司申请变更登记”条件，阶段由decision改为general，因本条是登记申请文件义务而非机关决定。 |
| 68 | `company-law-2023-a35-p1-root-99` | corrected | duty / 公司 / 提交修改后的公司章程 / general | high | normalized L432；inventory span 62-93。义务主体、动作和条件正确；阶段改为general并继承变更登记申请root-98。 |
| 69 | `company-law-2023-a35-p2-root-100` | corrected | procedure / 变更后的法定代表人 / 签署变更登记申请书 / general | high | normalized L432；inventory span 94-125。签署主体是变更后的法定代表人，不是泛称公司；action与条件分离，阶段改为general并继承变更登记申请root-98。 |
| 70 | `company-law-2023-a36-p0-root-101` | corrected | procedure / 公司登记机关 / 换发营业执照 / general | high | normalized L444；inventory span 0-47。换发主体是公司登记机关；action去条号，两个累积前提分列conditions，删除整句复述并继承变更登记规则。 |
| 71 | `company-law-2023-a37-p0-root-102` | corrected | duty / 公司 / 依法向公司登记机关申请注销登记 / general | high | normalized L456；inventory span 0-63。公司负注销申请义务，公告是登记机关的并行法律效果；action只保留公司义务，公告移入consequence，条件删除主体尾巴。 |
| 72 | `company-law-2023-a38-p0-root-103` | corrected | duty / 公司 / 向公司登记机关申请登记，领取营业执照 / general | high | normalized L468；inventory span 0-35。duty、主体和动作正确；补“公司设立分公司”条件，并继承root-33的设立分公司权限语境。 |
| 73 | `company-law-2023-a39-p0-root-104` | corrected | duty / 公司登记机关 / 依照法律、行政法规的规定予以撤销 / review | high | normalized L480；inventory span 0-70。撤销主体是公司登记机关而非公司；条件删除机关主语尾巴，并把欺诈手段与取得登记两项要件分开，阶段改为review。 |
| 74 | `company-law-2023-a40-p0-root-105` | corrected | duty / 公司 / 按照规定通过国家企业信用信息公示系统公示有限责任公司股东认缴和实缴的出资额、出资方式和出资日期，股份有限公司发起人认购的股份数，有限责任公司股东和股份有限公司发起人的股权、股份变更信息，行政许可取得、变更、注销等信息，以及法律、行政法规规定的其他信息 / general | high | normalized L492；inventory span 0-34。duty/公司正确；删除“下列”占位条件，四项公示内容全部并入action，quote扩展到完整清单。 |
| 75 | `company-law-2023-a40-p1-一-106` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L492；inventory span 35-82。第（一）项只是root-105公示义务的内容成员；已并入company-law-2023-a40-p0-root-105的action和quote。 |
| 76 | `company-law-2023-a40-p2-二-107` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L492；inventory span 83-115。第（二）项只是root-105公示义务的内容成员；已并入company-law-2023-a40-p0-root-105的action和quote。 |
| 77 | `company-law-2023-a40-p3-三-108` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L492；inventory span 116-135。第（三）项只是root-105公示义务的内容成员；已并入company-law-2023-a40-p0-root-105的action和quote。 |
| 78 | `company-law-2023-a40-p4-四-109` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L492；inventory span 136-154。第（四）项只是root-105公示义务的内容成员，“法律、行政法规”不是主体；已并入company-law-2023-a40-p0-root-105。 |
| 79 | `company-law-2023-a40-p5-root-110` | corrected | duty / 公司 / 确保前款公示信息真实、准确、完整 / general | high | normalized L492；inventory span 155-176。duty、主体和动作正确；原条件误承第（四）项，改为公司依照前款公示信息并继承root-105。 |
| 80 | `company-law-2023-a41-p0-root-111` | corrected | duty / 公司登记机关 / 优化公司登记办理流程，提高公司登记效率，加强信息化建设，推行网上办理等便捷方式，提升公司登记便利化水平 / general | high | normalized L504；inventory span 0-66。义务主体是公司登记机关而非公司；action删除条号并保留流程、效率、信息化、网上办理和便利化五项内容。 |
| 81 | `company-law-2023-a41-p1-root-112` | corrected | power / 国务院市场监督管理部门 / 根据本法和有关法律、行政法规的规定，制定公司登记注册的具体办法 / general | medium | normalized L504；inventory span 67-110。主体应为国务院市场监督管理部门，不是泛称国务院；本条授予制定登记注册具体办法的规范制定权，宜标power；action去主体复述，删除整句自指条件。 |
| 82 | `company-law-2023-a42-p0-root-113` | corrected | duty / 有限责任公司 / 由一个以上五十个以下股东出资设立 / general | medium | normalized L516；inventory span 0-29。本条是有限责任公司设立的人数条件义务，不是other；主体为有限责任公司，action去条号并保留完整人数范围。 |
| 83 | `company-law-2023-a43-p0-root-114` | corrected | permission / 有限责任公司设立时的股东 / 签订设立协议，明确各自在公司设立过程中的权利和义务 / general | high | normalized L529；inventory span 0-46。权限主体是有限责任公司设立时的股东而非公司；action完整，条件改为设立有限责任公司，删除主体清单重复。 |
| 84 | `company-law-2023-a44-p0-root-115` | corrected | effect / 公司 / 承受有限责任公司设立时的股东为设立公司从事的民事活动的法律后果 / general | high | normalized L542；inventory span 0-42。这是设立中民事活动后果由公司承受的法律效果，不是other；actor为公司，action去条号，条件删除效果复述。 |
| 85 | `company-law-2023-a44-p1-root-116` | corrected | effect / 公司设立时的股东 / 承受公司未成立时设立活动的法律后果 / general | high | normalized L542；inventory span 43-67。公司未成立时后果承受主体是设立时的股东；action与条件分离，效果进入consequence并继承root-115。 |
| 86 | `company-law-2023-a44-p1-root-117` | corrected | effect / 设立时的股东 / 享有连带债权，承担连带债务 / general | high | normalized L542；inventory span 67-94。主体是设立时的股东；条件保留公司未成立和股东二人以上，不以整句作action，继承root-116的未成立语境。 |
| 87 | `company-law-2023-a44-p2-root-118` | corrected | right / 第三人 / 选择请求公司或者公司设立时的股东承担民事责任 / general | high | normalized L542；inventory span 95-150。权利主体是第三人而非公司；action补“民事责任”对象，条件删除主体尾巴，继承root-115的设立活动语境。 |
| 88 | `company-law-2023-a44-p3-root-119` | corrected | permission / 公司或者无过错的股东 / 向有过错的股东追偿 / execution | high | normalized L542；inventory span 151-204。追偿权限主体是公司或者无过错的股东，不是泛称公司；两项累积条件保留，执行阶段execution正确并继承root-115。 |
| 89 | `company-law-2023-a45-p0-root-120` | corrected | duty / 股东 / 共同制定公司章程 / general | high | normalized L555；inventory span 0-29。制定章程义务主体是股东而非公司；action去“由”并补共同制定，条件补设立有限责任公司。 |
| 90 | `company-law-2023-a46-p0-root-121` | corrected | duty / 有限责任公司 / 在公司章程中载明公司名称和住所、公司经营范围、公司注册资本、股东的姓名或者名称、股东的出资额、出资方式和出资日期、公司的机构及其产生办法、职权、议事规则、公司法定代表人的产生和变更办法，以及股东会认为需要规定的其他事项 / general | high | normalized L568；inventory span 0-23。duty/有限责任公司正确；删除“下列”占位条件，八项法定内容全部并入action，quote扩展到完整清单。 |
| 91 | `company-law-2023-a46-p1-一-122` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L568；inventory span 24-35。第（一）项只是root-121章程应载事项的内容成员；已并入company-law-2023-a46-p0-root-121的action和quote。 |
| 92 | `company-law-2023-a46-p2-二-123` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L568；inventory span 36-46。第（二）项只是root-121章程应载事项的内容成员；原整句条件自指，已并入company-law-2023-a46-p0-root-121。 |
| 93 | `company-law-2023-a46-p3-三-124` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L568；inventory span 47-57。第（三）项只是root-121章程应载事项的内容成员；已并入company-law-2023-a46-p0-root-121。 |
| 94 | `company-law-2023-a46-p4-四-125` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L568；inventory span 58-71。第（四）项只是root-121章程应载事项的内容成员；已并入company-law-2023-a46-p0-root-121。 |
| 95 | `company-law-2023-a46-p5-五-126` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L568；inventory span 72-92。第（五）项只是root-121章程应载事项的内容成员；已并入company-law-2023-a46-p0-root-121。 |
| 96 | `company-law-2023-a46-p6-六-127` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L568；inventory span 93-116。第（六）项只是root-121章程应载事项的内容成员；已并入company-law-2023-a46-p0-root-121。 |
| 97 | `company-law-2023-a46-p7-七-128` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L568；inventory span 117-136。第（七）项只是root-121章程应载事项的内容成员；已并入company-law-2023-a46-p0-root-121。 |
| 98 | `company-law-2023-a46-p8-八-129` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L568；inventory span 137-155。第（八）项只是root-121章程应载事项的兜底内容成员；已并入company-law-2023-a46-p0-root-121。 |
| 99 | `company-law-2023-a46-p9-root-130` | corrected | duty / 股东 / 在公司章程上签名或者盖章 / general | high | normalized L568；inventory span 156-173。签名盖章义务主体是股东而非公司；原条件误承第（八）项，改为章程制定语境并继承root-120/121。 |
| 100 | `company-law-2023-a47-p0-root-131` | corrected | effect / 有限责任公司 / 以在公司登记机关登记的全体股东认缴的出资额确定注册资本 / general | high | normalized L581；inventory span 0-39。本条是注册资本法定计算规则，属effect而非procedure；actor为有限责任公司，action去条号，删除整句复述条件，后果单列。同条root-132“五年内缴足”和root-133“特别规定从其规定”不在本切片，需由后续切片复核。 |
