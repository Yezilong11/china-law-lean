# norm-c242 法律规范逐条复核报告

## 一、范围与方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c242.jsonl` 的100个实例，其中《中华人民共和国森林法》91个、《中华人民共和国渔业法实施细则》9个。
- 逐条对照：对应 `data/normalized/<document-id>.json` 条文、`data/semantic/inventory_v2.json` 完整模板/适用性/继承链，以及 `reviews/legal-experts/major-defects.md/json`、`skipped-fragments.md/json`。
- 100/100条引文均与normalized条文逐字匹配；本报告不修正引文，因此所有 `corrected_quote` 均为 `null`。
- 只写本报告与同名JSONL，未修改inventory、黄金集、源码或Lean文件。

## 二、统计

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review | 合计 |
|---|---:|---:|---:|---:|---:|
| 森林法 | 3 | 85 | 2 | 1 | 91 |
| 渔业法实施细则 | 0 | 8 | 1 | 0 | 9 |
| **合计** | **3** | **93** | **3** | **1** | **100** |

置信度分布：high 86，medium 14，low 0。

## 三、主要结论

1. **主体错标普遍**：把国务院、政府、国家、个人、申请对象或规范制定机关当作行为主体，漏掉“国有林业企业事业单位”“省级以上林业主管部门”“审核发证部门”“任何单位和个人”等复合或明确主体。
2. **条件字段污染严重**：大量conditions直接复制整句或误抄上一款，真正触发条件（如公益林、商品林、超过面积/蓄积量、没有违法所得、情节严重、逾期未完成）反而丢失。
3. **清单项继承链错误**：第55、60、67、81条清单项应继承本条引导规范，而不是继承上一兄弟项；第52条工程设施项原inherited为空。
4. **动作残片与后果漏抽**：第61条“少于采伐的面积更新造林”、第70条“作出行政处罚决定而未作出的上级主管部门”、第80条“处五万元以下的罚款情节严重的”等不是完整动作；多处处罚只截取“可以罚款”，遗漏停止违法、补种、恢复、没收等mandatory后果。
5. **模态与阶段需重判**：定义分类误为permission，处分/刑责误为procedure或公安机关，施行条款误为other；许可核发属decision、办证便利属service、审计监督属review、处罚执行属execution。
6. **例外作用域必须局部化**：第55条两项但书分别只限制公益林采伐和自然保护区林木采伐；第56条免申请许可是许可证义务的例外；渔业实施细则第3条“国家另有规定”只修饰内侧海域监管规则。

## 四、需工程修复清单

| 优先级 | 修复项 | 涉及实例/条文 | 建议 |
|---|---|---|---|
| P0 | 清单继承 | 第52、55、60、67、81条 | 子项统一 `inherited_from` 到本条父规范，禁止顺延继承上一兄弟项。 |
| P0 | 条件抽取 | 多数实例 | conditions只保留触发条件、对象范围和法律依据；不得复制整句、主体或动作。 |
| P0 | 处罚包拆分 | 第73、74、76、78、80条 | 将mandatory责令/没收与discretionary罚款拆成关联实例；若暂不拆，action_key必须完整覆盖两部分。 |
| P0 | 拒绝结构/重复碎片 | 第70条第二款残片、第83条及渔业细则第2条引导句 | 纯定义引导语与同span重复残片不生成独立规范。 |
| P1 | 复合主体识别 | 第53、54、57、67、68、82条及渔业细则第3条 | 建立“主管部门+所属机构”“县级主管部门或其委托乡镇政府”等复合actor词典。 |
| P1 | 阶段映射 | 第57—60、68—70、72—82条 | 许可核发/否决=decision，办证服务=service，审计/诉讼=review，处罚执行=execution。 |
| P1 | 例外建模 | 第55、56、59、77、79、80条及渔业细则第3条 | 例外只进入其直接修饰的规则；priority=exception仅用于例外实例本身。 |
| P1 | 定义与效果 | 第83、84条及渔业细则第2条 | 定义actor=未标明且conditions为空；分类句为definition；施行条款为effect并保留完整日期。 |
| P2 | 模板键 | 全部corrected | template.id继续纳入conditions/exceptions与source scope，避免同动作不同条件撞键。 |

## 五、需法律仲裁清单

| norm_id | 问题 | 当前处理 |
|---|---|---|
| `external-audit-ff80808171e9e18101727e5543627f52-a67-p5-root-212` | 第67条“约谈整改情况应当向社会公开”未明示义务主体，可能是省级以上林业主管部门，也可能是被约谈地方人民政府。 | `needs_legal_review`，confidence=medium；不擅自补全actor。 |

## 六、逐条裁决索引

完整修正模板、适用性、继承链和证据见同目录 `norm-c242.jsonl`。下表按输入顺序列出100条，确保无遗漏。

| # | 实例尾号 | verdict | confidence | 证据要点 |
|---:|---|---|---|---|
| 1 | `a52-p6-六-161` | corrected | medium | normalized《森林法》第52条：该项仅列明适用父规范批准及免办建设用地审批手续的设施范围；原actor=国家、action=裸名词、inherited为空均不妥。 |
| 2 | `a52-p7-七-162` | corrected | medium | normalized《森林法》第52条第（七）项是兜底范围条款，须继承第52条父规范；不能把“国家”当作行为主体。 |
| 3 | `a53-p0-root-163` | corrected | high | normalized《森林法》第53条第一款：义务主体是“国有林业企业事业单位”复合主体，原actor=事业单位漏掉国有林业企业。 |
| 4 | `a53-p0-root-164` | corrected | high | normalized《森林法》第53条第一款后句：批准主体是国务院林业主管部门，不是国务院本身；条件是重点林区的森林经营方案。 |
| 5 | `a53-p1-root-165` | corrected | high | normalized《森林法》第53条第二款：原conditions把整句复制为条件，未包含独立适用要件；模态、主体和动作可保留。 |
| 6 | `a53-p2-root-166` | corrected | high | normalized《森林法》第53条第三款：“由……制定”配置给国务院林业主管部门的规范制定职责，原actor=国务院过宽。 |
| 7 | `a54-p0-root-167` | confirmed_correct | high | normalized《森林法》第54条首句与inventory一致：国家严格控制森林年采伐量，other/general无附加条件，引文准确。 |
| 8 | `a54-p0-root-168` | corrected | high | normalized《森林法》第54条第二句：主体应为省级林业主管部门；征求意见、报批、公布、备案是连续程序动作，不应整体堆入conditions。 |
| 9 | `a54-p0-root-169` | corrected | high | normalized《森林法》第54条末句：编制主体是国务院林业主管部门，国务院是批准机关；原actor=国务院混淆两级主体。 |
| 10 | `a55-p0-root-170` | corrected | high | normalized《森林法》第55条引导句：主体从“采伐森林、林木”推定，conditions不应仅为“下列”。 |
| 11 | `a55-p1-一-171` | corrected | medium | normalized《森林法》第55条第（一）项第一句：动作应保留完整限制内容，条件仅为公益林；同项但书须进入exceptions。 |
| 12 | `a55-p1-一-172` | corrected | high | normalized《森林法》第55条第（一）项但书：这是第（一）项的例外，作用域限于公益林采伐限制，不能泛化为全部采伐义务。 |
| 13 | `a55-p2-二-173` | corrected | high | normalized《森林法》第55条第（二）项：应继承引导句而非上一项但书；原conditions=“下列”丢失商品林适用前提。 |
| 14 | `a55-p3-三-174` | corrected | high | normalized《森林法》第55条第（三）项第一句：主体为采伐者，应继承引导句；同项但书是对本禁止的例外。 |
| 15 | `a55-p3-三-175` | corrected | high | normalized《森林法》第55条第（三）项但书：不是duty，而是对自然保护区林木禁伐令的例外；实验区竹林属另一独立例外分支。 |
| 16 | `a55-p4-root-176` | corrected | high | normalized《森林法》第55条末款：原conditions误抄上一项但书；前款规定及所列原则才是本义务的适用/执行依据。 |
| 17 | `a56-p0-root-177` | corrected | high | normalized《森林法》第56条第一款前段：采伐者负有申请和按证采伐两项义务，原actor=未标明过泛。 |
| 18 | `a56-p0-root-178` | corrected | high | normalized《森林法》第56条第一款后段：这是免申请许可证但须符合技术规程的例外规则，条件应去掉残词“但”。 |
| 19 | `a56-p1-root-179` | corrected | high | normalized《森林法》第56条第二款：主体是农村居民；本款是申请许可证义务的特定豁免，原conditions混入动作。 |
| 20 | `a56-p2-root-180` | corrected | high | normalized《森林法》第56条第三款：程序主体是有关主管部门，适用对象仅为非林地特定林木的更新采伐。 |
| 21 | `a56-p3-root-181` | corrected | high | normalized《森林法》第56条第四款前段：原conditions误抄上一款，且actor=部门不符；本款将采挖移植纳入采伐管理。 |
| 22 | `a56-p3-root-182` | corrected | high | normalized《森林法》第56条第四款后段：“具体办法”指代采挖移植林木管理，应继承前段并删除误抄的非林地更新采伐条件。 |
| 23 | `a56-p4-root-183` | corrected | high | normalized《森林法》第56条第五款：禁止性规范约束任何单位和个人，原actor=国务院且conditions误抄上一款。 |
| 24 | `a57-p0-root-184` | corrected | high | normalized《森林法》第57条第一款：核发主体是县级以上林业主管部门，许可阶段应为decision而非general。 |
| 25 | `a57-p1-root-185` | corrected | high | normalized《森林法》第57条第二款：本义务属办证服务阶段；actor应由部门细化为县级以上林业主管部门。 |
| 26 | `a57-p2-root-186` | corrected | high | normalized《森林法》第57条第三款：原actor=个人把申请对象当核发主体；实际主体是县级林业主管部门或其委托的乡镇政府。 |
| 27 | `a58-p0-root-187` | corrected | high | normalized《森林法》第58条首句：义务主体是申请人，申请行为是适用前提；办证材料提交属service阶段。 |
| 28 | `a58-p0-root-188` | corrected | high | normalized《森林法》第58条次句：主体不是部门；超过规定面积或蓄积量才触发额外材料义务，应继承申请材料规范。 |
| 29 | `a59-p0-root-189` | corrected | high | normalized《森林法》第59条首句：conditions只应保留“符合林木采伐技术规程”，主体文字不应混入条件；核发属decision。 |
| 30 | `a59-p0-root-190` | corrected | high | normalized《森林法》第59条但书：这是对及时核发义务的限额约束，应继承首句；阶段为许可决定。 |
| 31 | `a60-p0-root-191` | corrected | high | normalized《森林法》第60条引导句：不得核发约束审核发证部门，不是未标明主体；许可否决属decision。 |
| 32 | `a60-p1-一-192` | corrected | high | normalized《森林法》第60条第（一）项：是不得核发许可的具体情形，不是other；封山育林期同时体现时间范围。 |
| 33 | `a60-p2-二-193` | corrected | high | normalized《森林法》第60条第（二）项：应继承引导句而非第（一）项；该情形触发许可禁止，非一般procedure。 |
| 34 | `a60-p3-三-194` | corrected | high | normalized《森林法》第60条第（三）项：须同时保留灾害/案件发生与未采取措施两项要件，并继承不得核发引导句。 |
| 35 | `a60-p4-四-195` | corrected | high | normalized《森林法》第60条第（四）项：部门是规范制定/来源主体，不是核发主语；本项是兜底禁发情形。 |
| 36 | `a61-p0-root-196` | corrected | high | normalized《森林法》第61条首句：义务主体包括组织和个人，原actor=个人不完整。 |
| 37 | `a61-p0-root-197` | corrected | high | normalized《森林法》第61条第二句前段：应继承首句主体并完成“不得少于”的禁止语义，原action为残片。 |
| 38 | `a61-p0-root-198` | corrected | high | normalized《森林法》第61条第二句后段：与面积义务并列但独立，条件不应误为“更新造林的面积”。 |
| 39 | `a62-p0-root-199` | corrected | high | normalized《森林法》第62条：措施是行为方式而非适用条件；原conditions复制整句，action夹带条号。 |
| 40 | `a63-p0-root-200` | confirmed_correct | high | normalized《森林法》第63条首句与inventory一致：国家支持发展森林保险，other/general，无附加条件，引文准确。 |
| 41 | `a63-p0-root-201` | corrected | high | normalized《森林法》第63条第二款：补贴对象是森林保险；原conditions复制整句，不能体现适用前提。 |
| 42 | `a64-p0-root-202` | corrected | high | normalized《森林法》第64条：“促进森林经营水平提高和可持续经营”是立法目的，不是申请动作的后续动作，应从action_key剥离。 |
| 43 | `a65-p0-root-203` | confirmed_correct | high | normalized《森林法》第65条首句与inventory一致：木材经营加工企业负有建立原料和产品出入库台账义务。 |
| 44 | `a65-p0-root-204` | corrected | high | normalized《森林法》第65条第二句：禁止主体是任何单位和个人，原conditions误继承木材经营加工企业。 |
| 45 | `a66-p0-root-205` | corrected | high | normalized《森林法》第66条：actor应细化为县级以上林业主管部门；action保留监督与查处两项完整职能，conditions只留法定依据。 |
| 46 | `a67-p0-root-206` | corrected | high | normalized《森林法》第67条引导句：权利主体是县级以上林业主管部门，条件是履行监督检查职责。 |
| 47 | `a67-p1-一-207` | corrected | high | normalized《森林法》第67条第（一）项：是“有权采取”的具体权力，不是other；应继承父权力规范。 |
| 48 | `a67-p2-二-208` | corrected | high | normalized《森林法》第67条第（二）项：模态为right；风险条件仅约束封存，不限制查阅复制。工程上宜再拆为两个权力实例。 |
| 49 | `a67-p3-三-209` | corrected | high | normalized《森林法》第67条第（三）项：主体继承父规范；两类对象的法定要件不同，应分别保留。 |
| 50 | `a67-p4-四-210` | corrected | high | normalized《森林法》第67条第（四）项：是父权力的具体措施，原other及空inherited均不妥。 |
| 51 | `a67-p5-root-211` | corrected | high | normalized《森林法》第67条第五款首句：actor应具体到省级以上林业主管部门；三项地区状况是约谈启动条件。 |
| 52 | `a67-p5-root-212` | needs_legal_review | medium | normalized《森林法》第67条第五款后句仅规定“约谈整改情况应当向社会公开”，未明示公开义务主体。上下文可解释为省级以上林业主管部门，也可理解为被约谈地方人民政府；需法律仲裁后指定actor。 |
| 53 | `a68-p0-root-213` | corrected | high | normalized《森林法》第68条：actor是两个并列主管部门；conditions不应包含主体，只保留生态环境损害触发条件。 |
| 54 | `a69-p0-root-214` | corrected | medium | normalized《森林法》第69条：主体是审计机关；审计监督属review阶段，国家有关规定和国有资产范围是适用要件。 |
| 55 | `a70-p0-root-215` | corrected | high | normalized《森林法》第70条第一款：这是对责任人员的处分后果，不是以政府为actor的procedure；触发条件为未依法履职。 |
| 56 | `a70-p1-root-216` | rejected | high | normalized《森林法》第70条第二款只有一个完整权力规范。本实例action=“作出行政处罚决定而未作出的上级主管部门”是把条件与主体拼成的残片，且与下一条同引文、同span重复，应拒绝。 |
| 57 | `a70-p1-root-217` | corrected | high | normalized《森林法》第70条第二款：“有权”表明right；主体是上级主管部门，条件是应当作出处罚决定而未作出。 |
| 58 | `a71-p0-root-218` | corrected | medium | normalized《森林法》第71条：侵权责任是法律后果，应进入liability；条件是违法侵害合法权益，而非整句。 |
| 59 | `a72-p0-root-219` | corrected | medium | normalized《森林法》第72条：主体应为作出责令和处分的林业主管部门；三类违法情形须完整保留。工程上应将责令改正与人员处分拆例。 |
| 60 | `a73-p0-root-220` | corrected | medium | normalized《森林法》第73条第一款：mandatory责令与discretionary罚款是同一处罚包，原action只保留罚款，丢失责令恢复义务。 |
| 61 | `a73-p1-root-221` | corrected | high | normalized《森林法》第73条第二款：处罚主体未在条文明示，不能标为政府；三项要件共同触发转致处罚。 |
| 62 | `a73-p2-root-222` | corrected | high | normalized《森林法》第73条第三款：两种情形择一适用；须继承第一款处罚，time_scope应完整保留“期满后一年内”。 |
| 63 | `a74-p0-root-223` | corrected | medium | normalized《森林法》第74条第一款前段：原permission只截取可选罚款，遗漏停止违法与补种责令；应按完整处罚包修正。 |
| 64 | `a74-p0-root-224` | corrected | medium | normalized《森林法》第74条第一款后段：与林木毁坏分支并列，原action仅保留罚款，丢失停止与恢复责令。 |
| 65 | `a74-p1-root-225` | corrected | high | normalized《森林法》第74条第二款：actor是县级以上林业主管部门，不是政府；本款无罚款，但含停止与补种责令。 |
| 66 | `a74-p2-root-226` | corrected | high | normalized《森林法》第74条第三款：条文明示转致土壤污染防治法处罚，具体执法主体未明示，不能标为政府。 |
| 67 | `a75-p0-root-227` | corrected | high | normalized《森林法》第75条：这是恢复原状与费用承担的程序性后果，stage应为execution；主体是林业主管部门。 |
| 68 | `a76-p0-root-228` | corrected | high | normalized《森林法》第76条第一款：actor应细化为林业主管部门；conditions只保留盗伐林木，补种与罚款进入action/consequence。 |
| 69 | `a76-p1-root-229` | corrected | medium | normalized《森林法》第76条第二款：原permission只保留可选罚款，遗漏先行补种责令；应与盗伐分支保持不同触发条件和倍数。 |
| 70 | `a77-p0-root-230` | corrected | high | normalized《森林法》第77条前段：处罚主体是林业主管部门；conditions应仅保留违法情形，没收与罚款为后果。 |
| 71 | `a77-p0-root-231` | corrected | high | normalized《森林法》第77条后段：“没有违法所得”必须与前列违法情形共同适用，不能独立成为任意罚款条件。 |
| 72 | `a78-p0-root-232` | corrected | medium | normalized《森林法》第78条：原action只保留可选罚款，遗漏停止违法与没收；明知非法来源是核心限定条件。 |
| 73 | `a79-p0-root-233` | corrected | high | normalized《森林法》第79条前段：本段是责令限期完成的执行程序，不是general；主体为林业主管部门。 |
| 74 | `a79-p0-root-234` | corrected | high | normalized《森林法》第79条中段：逾期未完成须以未完成任务且已被责令限期完成为前提，应继承前段。 |
| 75 | `a79-p0-root-235` | corrected | high | normalized《森林法》第79条后段：人员处分以未完成更新造林为触发，不应把“可以罚款”等并列后果也堆入conditions。 |
| 76 | `a80-p0-root-236` | corrected | high | normalized《森林法》第80条前段：action不得夹带“情节严重的”；处罚阶段应为execution，后段另有严重情节分支。 |
| 77 | `a80-p0-root-237` | corrected | high | normalized《森林法》第80条后段：停产停业整顿以“情节严重”为额外条件，并继承阻碍监督检查的基础违法情形。 |
| 78 | `a81-p0-root-238` | corrected | high | normalized《森林法》第81条引导句：这是代履行程序与费用承担，不是other；下列两项是触发情形。 |
| 79 | `a81-p1-一-239` | corrected | high | normalized《森林法》第81条第（一）项：国家有关规定是判断标准，不是actor；本项触发父规范的代履行。 |
| 80 | `a81-p2-二-240` | corrected | high | normalized《森林法》第81条第（二）项：应继承父规范而非空inherited；本项是补种义务不履行的代履行触发条件。 |
| 81 | `a81-p3-root-241` | corrected | high | normalized《森林法》第81条末款：主体是省级以上林业主管部门；标准制定职责无额外条件，stage宜为general。 |
| 82 | `a82-p0-root-242` | corrected | high | normalized《森林法》第82条第一款：权限主体和动作正确，但“按照国家有关规定”是行使权限的条件，阶段应为execution。 |
| 83 | `a82-p1-root-243` | corrected | high | normalized《森林法》第82条第二款前段：这是治安管理处罚后果，非other；主体为公安机关，阶段为execution。 |
| 84 | `a82-p1-root-244` | corrected | medium | normalized《森林法》第82条第二款后段：刑事责任主体未明示，不能标为公安机关；本句与治安违法分支并列，不应继承治安违法条件，仅保留“违反本法规定”“构成犯罪”。 |
| 85 | `a83-p0-root-245` | rejected | high | normalized《森林法》第83条“本法下列用语的含义是：”仅是定义清单引导语，本身不定义任何用语；具体定义由第（一）至（三）项承担，故拒绝为独立规范。 |
| 86 | `a83-p1-一-246` | corrected | high | normalized《森林法》第83条第（一）项首句：定义无行为主体，原actor=国家错误；conditions不应复制定义全文。 |
| 87 | `a83-p1-一-247` | corrected | high | normalized《森林法》第83条第（一）项后句：“可以分为”是法定分类定义，不是permission；应继承森林定义。 |
| 88 | `a83-p2-二-248` | corrected | high | normalized《森林法》第83条第（二）项：定义主体应为未标明；原conditions=“下列”无实质意义。 |
| 89 | `a83-p3-三-249` | corrected | high | normalized《森林法》第83条第（三）项首句：人民政府是定义中规划行为的描述，不是定义规范actor。 |
| 90 | `a83-p3-三-250` | corrected | high | normalized《森林法》第83条第（三）项后句：是林地定义的组成部分，应继承前句；0.2以上仅限定乔木林地，不能整体堆入conditions。 |
| 91 | `a84-p0-root-251` | corrected | high | normalized《森林法》第84条：施行日期是法律效果，模态宜为effect；time_scope应保留完整起算日期而非拆分“2020年\|7月\|1日”。 |
| 92 | `a1-p0-root-1` | corrected | medium | normalized《渔业法实施细则》第1条：属制定依据条款，other可保留；国务院为规范制定主体（normalized authority），conditions不应复制整句。 |
| 93 | `a2-p0-root-2` | rejected | high | normalized《渔业法实施细则》第2条“下列用语的含义是：”仅是定义清单引导语，未自身界定任何概念；具体定义见第（一）至（三）项。 |
| 94 | `a2-p1-一-3` | corrected | high | normalized《渔业法实施细则》第2条第（一）项：定义完整，但无行为主体；父引导语已拒绝，inherited应清空，conditions不应复制定义全文。 |
| 95 | `a2-p2-二-4` | corrected | high | normalized《渔业法实施细则》第2条第（二）项：法律、条约、协定是界定依据，不是actor；定义规范主体应为未标明。 |
| 96 | `a2-p3-三-5` | corrected | high | normalized《渔业法实施细则》第2条第（三）项：定义主体未标明，原actor=法律错误；conditions不应复制整句。 |
| 97 | `a3-p0-root-6` | corrected | high | normalized《渔业法实施细则》第3条首句：这是监督管理体制原则，原conditions复制整句，未形成独立适用要件。 |
| 98 | `a3-p1-root-7` | corrected | high | normalized《渔业法实施细则》第3条第二款前段：actor是国务院渔业行政主管部门及所属海区渔政管理机构，不是国务院；两个空间条件须保留。 |
| 99 | `a3-p1-root-8` | corrected | high | normalized《渔业法实施细则》第3条第二款后段：actor是毗邻海域省级渔业主管部门；“国家另有规定”是例外，不能把整条规则priority标为exception。 |
| 100 | `a3-p2-root-9` | corrected | high | normalized《渔业法实施细则》第3条第三款首段：actor应细化为当地县级以上地方渔业主管部门；原conditions误抄内侧海域规则。 |

## 七、官方来源

- 《中华人民共和国森林法》国家法律法规数据库：https://flk.npc.gov.cn/detail?id=ff80808171e9e18101727e5543627f52
- 《中华人民共和国渔业法实施细则》国家法律法规数据库：https://flk.npc.gov.cn/detail?id=ff808081777d07c50177b8d5366638be
