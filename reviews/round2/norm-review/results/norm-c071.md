# norm-c071 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[norm-c071.jsonl](<../slices-compact/norm-c071.jsonl>) 全部 **100** 个实例，尾号218—317，属《中华人民共和国公司法》（`company-law-2013`，2013-12-28公布，2014-03-01施行）第53—81条。
- 原文核对：逐条读取 [company-law-2013.json](<../../../../data/normalized/company-law-2013.json>) 第53—81条；100/100 原引文均为对应条文连续原文，quote SHA-256 与 [inventory_v2.json](<../../../../data/semantic/inventory_v2.json>) 一致，无 span mismatch。
- 库存核对：100/100 实例均存在于 inventory，逐字段比对 template、applicability、span、inherited_from 与 table。本片100条均为 `region=main`、`table={}`。
- 交叉资料：已读取 [major-defects.md](<../../../../reviews/legal-experts/major-defects.md>)、[major-defects.json](<../../../../reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<../../../../reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../../../reviews/legal-experts/skipped-fragments.json>)。两份报告不直接覆盖本片，但本片重复出现其揭示的对象/法源冒充主体、整句条件、动作残片、错误继承和清单成员误升格。
- 隔离碎片：当前 inventory 的 `company-law-2013.skipped_fragments=[]`；专家报告记载该公司法历史上有5个 `表[数字]` 误隔离片段，其中第62条在本片已作为正常规范存在。本片无表格/附件恢复问题。
- 官方文本来源：[国家法律法规数据库《中华人民共和国公司法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf76abb070d>)。本轮按仓内 normalized 的2013年官方文本快照复核，不把后续2023年公司法内容倒灌入历史版本。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；同句不同主体动作拆分，纯条件清单并入主干，主规则与但书例外分离，法律效果不冒充行为动作。
- 本轮只写本报告及 [norm-c071.jsonl](<norm-c071.jsonl>)，未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。

## 二、裁决统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 89 | 89% |
| rejected | 10 | 10% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 95 |
| medium | 5 |
| low | 0 |

89个 corrected 实例的字段差异如下（同一实例可涉及多个字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 46 | other泛化、职权/权利/效果误判、复合句模态丢失 |
| actor_role | 85 | 人员/公司/机构/法律等泛称或法源冒充真实主体 |
| action_key | 78 | 条号、序号、连接词残片、宾语缺失、整句复述 |
| stage | 30 | 决策、执行、审查、送达、调查阶段错配 |
| consequence | 7 | 法律效果混入动作或 consequence 复述条号 |
| conditions | 74 | ‘下列’占位、整句重复、误继承上一句/上一项 |
| exceptions | 10 | 但书遗漏、仅写‘除外’、同意权限未入例外 |
| time_scope | 6 | 年度会议、任期、三十日/二十日/九十日时限未展开 |
| inherited_from | 40 | 遗漏条干/前句继承、自引用或错误串联 |
| quote | 3 | 为吸收完整条件/例外清单而扩展引文 |
| priority | 0 | 例外优先级与主规则混淆 |

### corrected 行纠正后模态分布

| modality | 数量 |
|---|---:|
| definition | 5 |
| duty | 39 |
| effect | 4 |
| liability | 1 |
| permission | 10 |
| power | 8 |
| procedure | 16 |
| prohibition | 5 |
| right | 1 |

### corrected 行纠正后阶段分布

| stage | 数量 |
|---|---:|
| decision | 14 |
| execution | 17 |
| general | 52 |
| investigation | 2 |
| review | 2 |
| service | 2 |

## 三、拆分、合并与拒绝决定

1. **第53条职权逐项保留**：218—223分别继承条干216，不把‘下列’占位当作条件，也不把各项串成继承链。
2. **同span不同主体/动作保留拆分**：230/231（监事会记录、出席监事签名）、264/265（人数、职工代表比例）、300/301（人数、住所）均分别承载。
3. **条件清单合并**：第74条三项触发情形并入283，284—286拒绝；第76条六项设立条件并入290，291—296拒绝。
4. **主规则与例外分离**：第75条章程但书并入288的exceptions，289拒绝。
5. **复合程序保留在原实例身份内**：第55条年度会议与临时会议提议（227）、第65条两种章程制定路径（247）、第67条董事长/副董事长结构要求与许可（258）、第68条设经理与聘任解聘（260）各只有一个输入身份，未擅自新增第101条规范；以复合procedure模板保留，置信度medium。
6. **第71条通知与拟制同意**：272保留通知义务，三十日不答复的拟制同意进入consequence；274单独承载不购买即视为同意的法律效果。
7. **第72条通知与优先购买权**：279的法院通知义务与其他股东优先购买权效果分离；280单独承载逾期不行权的拟制放弃。
8. **第81条内容义务逐项保留**：309—317分别继承308，因为每一项都是可独立验证的章程记载义务；与第74/76条纯触发条件清单不同，不拒绝。

## 四、逐条复核表

| # | norm_id | verdict | confidence | 复核要点 |
|---:|---|---|---|---|
| 1 | `company-law-2013-a53-p2-二-218` | corrected | high | 第53条第（二）项是监事会/监事的法定职权，不是泛称人员义务；删除序号和整句重复条件，第二动作的违反前提单独保留，并继承条干216。 |
| 2 | `company-law-2013-a53-p3-三-219` | corrected | high | 第53条第（三）项主体应为监事会/监事，模态为职权；‘损害公司利益’是触发条件，不再混入动作，继承条干216。 |
| 3 | `company-law-2013-a53-p4-四-220` | corrected | high | 第53条第（四）项包含提议权及董事会不履职时的召集主持权，主体是监事会/监事；第二阶段动作的触发条件单列，继承条干216。 |
| 4 | `company-law-2013-a53-p5-五-221` | corrected | high | 第53条第（五）项是监事会/监事的提案职权；删除序号和‘下列’占位，阶段归股东会决策，继承条干216。 |
| 5 | `company-law-2013-a53-p6-六-222` | corrected | high | 第53条第（六）项是监事会/监事依法提起派生诉讼的职权，不是一般程序义务；清理序号并继承条干216。 |
| 6 | `company-law-2013-a53-p7-七-223` | corrected | high | 第53条第（七）项是监事会/监事行使章程授权的其他职权；公司章程是授权来源，不是公司主体，继承条干216。 |
| 7 | `company-law-2013-a54-p0-root-224` | corrected | high | 第54条首句明确主体为监事，原‘未标明’错误；列席、质询和建议均发生在董事会决策阶段。 |
| 8 | `company-law-2013-a54-p1-root-225` | corrected | high | 第54条第二款首句主体是监事会/不设监事会的公司的监事，不是公司；‘发现异常’为调查权限条件。 |
| 9 | `company-law-2013-a54-p1-root-226` | corrected | high | 第54条第二款后句主体仍是监事会/监事；‘必要时’是聘请权限条件，费用承担转由consequence表达，并继承225的调查语境。 |
| 10 | `company-law-2013-a55-p0-root-227` | corrected | medium | 第55条首句同时包含监事会年度会议义务和监事提议临时会议权限，原permission只保留后半句；因只有一个实例身份，以复合程序模板保留两部分。 |
| 11 | `company-law-2013-a55-p1-root-228` | corrected | high | 第55条第二款是监事会程序规则，主体不是公司；‘除本法有规定的外’转入exceptions，删除整句重复条件。 |
| 12 | `company-law-2013-a55-p2-root-229` | corrected | high | 第55条第三款主体是监事会；决议通过比例是程序义务，不应继承上一款‘由公司章程规定’的误条件。 |
| 13 | `company-law-2013-a55-p3-root-230` | corrected | high | 第55条第四款首句是监事会制作会议记录的义务；删除误继承的章程程序条件，签名义务由231单独承载。 |
| 14 | `company-law-2013-a55-p3-root-231` | corrected | high | 第55条第四款后句主体是出席会议的监事，不是公司；与230同引文但主体、动作不同，保留为独立义务且不串联继承。 |
| 15 | `company-law-2013-a56-p0-root-232` | corrected | high | 第56条是公司承担监督履职费用的义务；删除条号，把‘所必需’限制保留在动作中，不再整句重复为条件。 |
| 16 | `company-law-2013-a57-p0-root-233` | corrected | high | 第57条首句是适用范围规则，主体是一人有限责任公司；删除条号和整句重复条件。 |
| 17 | `company-law-2013-a57-p0-root-234` | corrected | high | 第57条第二句是补充适用规则；‘本节没有规定’是条件，并继承233的一人有限责任公司语境。 |
| 18 | `company-law-2013-a57-p1-root-235` | corrected | high | 第57条定义条模态正确，但actor应为被定义的一人有限责任公司，且定义全文不是适用条件；删除重复条件。 |
| 19 | `company-law-2013-a58-p0-root-236` | corrected | high | 第58条首句‘只能’是一个自然人设立一人公司的数量禁止；主体是自然人，不是公司，并删除条号。 |
| 20 | `company-law-2013-a58-p0-root-237` | corrected | high | 第58条第二句‘不能’是禁止规范，主体是一人有限责任公司；删除整句重复条件，并继承236的‘该一人公司’指代。 |
| 21 | `company-law-2013-a59-p0-root-238` | confirmed_correct | high | 第59条的一人有限责任公司主体、duty模态、登记注明及营业执照载明动作、一般阶段、空条件和空例外均与原文一致；引文准确。 |
| 22 | `company-law-2013-a60-p0-root-239` | corrected | high | 第60条‘由股东制定’配置章程制定义务；主体应为股东而非公司，删除条号。 |
| 23 | `company-law-2013-a61-p0-root-240` | corrected | high | 第61条首句是一人有限责任公司的组织机构规则，不是一般other；删除条号并保留‘不设股东会’的结构效果。 |
| 24 | `company-law-2013-a61-p0-root-241` | corrected | high | 第61条第二句主体是股东；条件只保留作出法定决定，动作完整保留书面形式、签名和置备公司。 |
| 25 | `company-law-2013-a62-p0-root-242` | corrected | high | 第62条主体、义务和动作正确，但‘每一会计年度终了时’应同时进入time_scope，不能只藏在动作中。 |
| 26 | `company-law-2013-a63-p0-root-243` | corrected | high | 第63条是股东连带责任规则，原‘未标明’错误；股东不能证明财产独立的触发条件须完整保留，consequence不再复述条号。 |
| 27 | `company-law-2013-a64-p0-root-244` | corrected | high | 第64条首句为国有独资公司适用范围规则；删除条号和整句重复条件。 |
| 28 | `company-law-2013-a64-p0-root-245` | corrected | high | 第64条第二句为补充适用规则；‘本节没有规定’为条件，并继承244。 |
| 29 | `company-law-2013-a64-p1-root-246` | corrected | high | 第64条定义条actor应为被定义的国有独资公司，阶段为一般定义而非执行；定义全文不应重复进入conditions。 |
| 30 | `company-law-2013-a65-p0-root-247` | corrected | medium | 第65条包含机构直接制定和董事会制订报批两条程序路径，原other/公司不能表达；因仅一个实例身份，以复合程序模板保留两种路径。 |
| 31 | `company-law-2013-a66-p0-root-248` | corrected | medium | 第66条首句先规定公司不设股东会的组织结构，再由国有资产监督管理机构行使股东会职权；后者作为consequence，避免把公司主体与机构职权杂糅。 |
| 32 | `company-law-2013-a66-p0-root-249` | corrected | high | 第66条第二句是国有资产监督管理机构的授权权限；原动作把但书保留事项混入。保留事项作为权限边界例外，250另承载决定义务。 |
| 33 | `company-law-2013-a66-p0-root-250` | corrected | high | 第66条但书主体是国有资产监督管理机构，不是公司；六类事项必须由该机构决定，作为独立义务实例保留。 |
| 34 | `company-law-2013-a66-p0-root-251` | corrected | high | 第66条第三句是重要国有独资公司重大事项的审核报批程序，主体是国有资产监督管理机构；‘重要的’及四类事项为条件，并继承250的保留事项语境。 |
| 35 | `company-law-2013-a66-p1-root-252` | corrected | high | 第66条第二款定义‘重要的国有独资公司’，actor不应为公司；删除整句重复条件，保留对251的指代继承。 |
| 36 | `company-law-2013-a67-p0-root-253` | corrected | high | 第67条首句是国有独资公司设董事会及职权配置程序；删除条号和整句重复条件。 |
| 37 | `company-law-2013-a67-p0-root-254` | corrected | high | 第67条第二句禁止董事每届任期超过三年；主体是董事而非公司，time_scope明确上限。 |
| 38 | `company-law-2013-a67-p0-root-255` | corrected | high | 第67条第三句是董事会组成义务，主体为董事会；删除误继承的条干整句条件。 |
| 39 | `company-law-2013-a67-p1-root-256` | corrected | high | 第67条第二款首句是国有资产监督管理机构委派董事会成员的义务；职工代表选举但书转入exceptions。 |
| 40 | `company-law-2013-a67-p1-root-257` | corrected | high | 第67条第二款但书是职工代表选举义务，不是公司行为；删除‘但是’和整句重复条件，保留exception优先级并继承256。 |
| 41 | `company-law-2013-a67-p2-root-258` | corrected | medium | 第67条第三款首句同时含设一名董事长的结构要求和设副董事长的许可；原permission只保留后半句，且错误继承职工代表但书。 |
| 42 | `company-law-2013-a67-p2-root-259` | corrected | high | 第67条第三款后句是指定权义务，主体为国有资产监督管理机构；删除错误继承的职工代表条件。 |
| 43 | `company-law-2013-a68-p0-root-260` | corrected | medium | 第68条首句包含公司设经理的结构规则和董事会聘任/解聘程序，原other不能表达；以一个复合程序实例保留。 |
| 44 | `company-law-2013-a68-p0-root-261` | corrected | high | 第68条第二款是经理职权配置，主体为经理；删除整句重复条件并继承260的经理语境。 |
| 45 | `company-law-2013-a68-p1-root-262` | corrected | high | 第68条第二款许可主体是董事会成员，不是国有资产监督管理机构；机构同意是条件，并继承260。 |
| 46 | `company-law-2013-a69-p0-root-263` | corrected | high | 第69条禁止主体是列明的董事和高级管理人员，不是监管机构；‘未经同意’是禁止的例外，转入exceptions。 |
| 47 | `company-law-2013-a70-p0-root-264` | corrected | high | 第70条首句前段是监事会最低人数要求，主体为国有独资公司；原prohibition动作残片改为完整义务。 |
| 48 | `company-law-2013-a70-p0-root-265` | corrected | high | 第70条首句后段是职工代表最低比例及章程具体化义务；与264同引文但要件不同，保留拆分并继承264。 |
| 49 | `company-law-2013-a70-p1-root-266` | corrected | high | 第70条第二款首句是机构委派义务；职工代表选举但书转入exceptions。 |
| 50 | `company-law-2013-a70-p1-root-267` | corrected | high | 第70条第二款但书是职工代表大会选举义务，actor不是公司；删除整句重复条件，保留exception优先级并继承266。 |
| 51 | `company-law-2013-a70-p1-root-268` | corrected | high | 第70条第二款后句主体是国有资产监督管理机构；删除错误继承的职工代表但书条件。 |
| 52 | `company-law-2013-a70-p2-root-269` | corrected | high | 第70条第三款是监事会职权配置，主体不是国务院；国务院只是其他职权的法源，删除整句重复条件。 |
| 53 | `company-law-2013-a71-p0-root-270` | corrected | high | 第71条首句是股东之间转让权限，主体不是公司；股权转让属执行阶段，删除主语残留条件。 |
| 54 | `company-law-2013-a71-p1-root-271` | corrected | high | 第71条第二款首句是对外转让的同意程序义务，主体为转让股东；条件保留对外转让场景。 |
| 55 | `company-law-2013-a71-p1-root-272` | corrected | high | 第71条第二款第二句包含通知义务和三十日不答复视为同意；以通知义务为本实例动作，拟制同意作为consequence，时限单列并继承271。 |
| 56 | `company-law-2013-a71-p1-root-273` | corrected | high | 第71条第二款第三句是不同意转让股东的购买义务，主体不是公司；触发条件为其他股东半数以上不同意，保留对外转让语境。 |
| 57 | `company-law-2013-a71-p1-root-274` | corrected | high | 第71条第二款末句是法律拟制效果，不是一般other；主体为不购买的股东，条件继承273，效果放入consequence。 |
| 58 | `company-law-2013-a71-p2-root-275` | corrected | high | 第71条第三款首句是其他股东的优先购买权，不是公司义务；同意转让和同等条件分别保留，删除整句重复条件。 |
| 59 | `company-law-2013-a71-p2-root-276` | corrected | high | 第71条第三款第二句是多名股东协商确定购买比例的义务，主体不是公司；条件是主张优先购买权，继承275。 |
| 60 | `company-law-2013-a71-p2-root-277` | corrected | high | 第71条第三款末句是协商不成时的比例行使程序；主体为两个以上股东，条件只保留协商不成，继承275/276。 |
| 61 | `company-law-2013-a71-p3-root-278` | corrected | high | 第71条第四款是全条适用的章程例外，不是股东的一般other动作；完整但书进入exceptions并保持exception优先级。 |
| 62 | `company-law-2013-a72-p0-root-279` | corrected | high | 第72条首句主体是人民法院，通知是义务；其他股东优先购买权是随通知发生的法律效果，转入consequence，不再混入动作。 |
| 63 | `company-law-2013-a72-p0-root-280` | corrected | high | 第72条第二句是其他股东逾期不行权的拟制放弃效果，主体不是人民法院；期限单列，继承279的通知语境。 |
| 64 | `company-law-2013-a73-p0-root-281` | corrected | high | 第73条首句是公司股权变更后的登记更新义务；条件删除主语残留，阶段由一般改为执行。 |
| 65 | `company-law-2013-a73-p0-root-282` | corrected | high | 第73条第二句是股权转让后章程修改免于股东会表决的程序例外；动作完整保留‘不需再表决’，继承281。 |
| 66 | `company-law-2013-a74-p0-root-283` | corrected | high | 第74条主干是异议股东回购请求权，原‘未标明’错误；三项触发情形为或选关系，合并为一个保留‘有下列情形之一’的完整条件，扩展引文覆盖完整清单。 |
| 67 | `company-law-2013-a74-p1-一-284` | rejected | high | 第74条第（一）项只是回购请求权的触发情形，不是独立行为规范；已并入283的条件并扩展其引文。 并入 company-law-2013-a74-p0-root-283，不保留为独立规范实例。 |
| 68 | `company-law-2013-a74-p2-二-285` | rejected | high | 第74条第（二）项只是回购请求权的触发情形，不是独立行为规范；已并入283的条件并扩展其引文。 并入 company-law-2013-a74-p0-root-283，不保留为独立规范实例。 |
| 69 | `company-law-2013-a74-p3-三-286` | rejected | high | 第74条第（三）项只是回购请求权的触发情形，不是独立行为规范；已并入283的条件并扩展其引文。 并入 company-law-2013-a74-p0-root-283，不保留为独立规范实例。 |
| 70 | `company-law-2013-a74-p4-root-287` | corrected | high | 第74条末段是股东诉权，主体不是公司；六十日协商期和九十日起诉期分别表达，并继承283的异议股东回购语境。 |
| 71 | `company-law-2013-a75-p0-root-288` | corrected | high | 第75条是合法继承人的股东资格继承权；原‘未标明’错误。章程另有规定的但书并入exceptions，扩展引文覆盖完整条文。 |
| 72 | `company-law-2013-a75-p0-root-289` | rejected | high | 第75条但书只是继承权的例外，不是独立other规范；已并入288的exceptions并扩展其引文。 并入 company-law-2013-a75-p0-root-288，不保留为独立规范实例。 |
| 73 | `company-law-2013-a76-p0-root-290` | corrected | high | 第76条主干是设立股份有限公司的法定条件义务，主体为发起人；六项条件全部并入conditions，扩展引文覆盖完整清单。 |
| 74 | `company-law-2013-a76-p1-一-291` | rejected | high | 第76条第（一）项只是设立条件之一，不是独立规范；已并入290的conditions并扩展其引文。 并入 company-law-2013-a76-p0-root-290，不保留为独立规范实例。 |
| 75 | `company-law-2013-a76-p2-二-292` | rejected | high | 第76条第（二）项只是设立条件之一，不是独立规范；已并入290的conditions并扩展其引文。 并入 company-law-2013-a76-p0-root-290，不保留为独立规范实例。 |
| 76 | `company-law-2013-a76-p3-三-293` | rejected | high | 第76条第（三）项只是设立条件之一，‘法律’是法源而非主体；已并入290的conditions并扩展其引文。 并入 company-law-2013-a76-p0-root-290，不保留为独立规范实例。 |
| 77 | `company-law-2013-a76-p4-四-294` | rejected | high | 第76条第（四）项只是设立条件之一，不是独立规范；已并入290的conditions并扩展其引文。 并入 company-law-2013-a76-p0-root-290，不保留为独立规范实例。 |
| 78 | `company-law-2013-a76-p5-五-295` | rejected | high | 第76条第（五）项只是设立条件之一，不是独立规范；已并入290的conditions并扩展其引文。 并入 company-law-2013-a76-p0-root-290，不保留为独立规范实例。 |
| 79 | `company-law-2013-a76-p6-六-296` | rejected | high | 第76条第（六）项只是设立条件之一，不是独立规范；已并入290的conditions并扩展其引文。 并入 company-law-2013-a76-p0-root-290，不保留为独立规范实例。 |
| 80 | `company-law-2013-a77-p0-root-297` | corrected | high | 第77条首句是发起人选择设立方式的权限，不是公司本身的行为；条件保留设立股份有限公司场景。 |
| 81 | `company-law-2013-a77-p1-root-298` | corrected | high | 第77条第二款是‘发起设立’定义，actor应为被定义术语；删除整句重复条件。 |
| 82 | `company-law-2013-a77-p2-root-299` | corrected | high | 第77条第三款是‘募集设立’定义，actor应为被定义术语；删除整句重复条件。 |
| 83 | `company-law-2013-a78-p0-root-300` | corrected | high | 第78条首段是发起人人数要求，主体为发起人；原动作在‘其中’处截断，补全数量范围并保留设立场景。 |
| 84 | `company-law-2013-a78-p0-root-301` | corrected | high | 第78条同句后段是发起人住所条件义务，与300的人数要求拆分别保留；继承300的设立语境。 |
| 85 | `company-law-2013-a79-p0-root-302` | corrected | high | 第79条首句是发起人承担筹办事务的义务，不是泛称other；删除条号。 |
| 86 | `company-law-2013-a79-p1-root-303` | corrected | high | 第79条第二款主体是发起人，不是公司；保留签订协议及明确权义两项内容，继承302。 |
| 87 | `company-law-2013-a80-p0-root-304` | corrected | high | 第80条首句是发起设立时注册资本的法律效果，不是程序动作；条件删除整句重复，保留设立方式。 |
| 88 | `company-law-2013-a80-p0-root-305` | corrected | high | 第80条第二句禁止在发起人认购股份缴足前对外募集，主体明确为股份有限公司；保留禁止及缴足前条件，继承304。 |
| 89 | `company-law-2013-a80-p1-root-306` | corrected | high | 第80条第二款是募集设立时注册资本的法律效果；条件删除整句重复，保留募集设立方式。 |
| 90 | `company-law-2013-a80-p2-root-307` | corrected | high | 第80条第三款是法源性例外，actor‘法律’错误；完整但书进入exceptions并保持exception优先级，继承304/306的资本金语境。 |
| 91 | `company-law-2013-a81-p0-root-308` | corrected | high | 第81条主干是股份有限公司章程记载义务；‘下列’不是有效条件，各项内容由309—317分别继承本条承载。 |
| 92 | `company-law-2013-a81-p1-一-309` | corrected | high | 第81条第（一）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 93 | `company-law-2013-a81-p2-二-310` | corrected | high | 第81条第（二）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 94 | `company-law-2013-a81-p3-三-311` | corrected | high | 第81条第（三）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 95 | `company-law-2013-a81-p4-四-312` | corrected | high | 第81条第（四）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 96 | `company-law-2013-a81-p5-五-313` | corrected | high | 第81条第（五）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 97 | `company-law-2013-a81-p6-六-314` | corrected | high | 第81条第（六）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 98 | `company-law-2013-a81-p7-七-315` | corrected | high | 第81条第（七）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 99 | `company-law-2013-a81-p8-八-316` | corrected | high | 第81条第（八）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 100 | `company-law-2013-a81-p9-九-317` | corrected | high | 第81条第（九）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |

## 五、需关注的法律解释点

- 第53条‘行使下列职权’按法定职权（power）建模；第54条显式‘可以’按permission建模。二者模态差异是原文表达差异，不是主体差异。
- 第66条但书既限制董事会的授权范围，又为国有资产监督管理机构设定决定义务；249以exceptions标边界，250以duty承载必须决定。
- 第67、70条职工代表由职工代表大会选举产生，是对机构委派义务的但书例外；257、267保留为独立选举义务，同时标 `priority=exception`。
- 第71条第三款‘有优先购买权’是right，不是other；第72、74条的‘视为’是effect/permission语境下的法律拟制，不能当作一般程序。
- 第74条三项情形为或选关系，已合并为一个保留‘有下列情形之一’的完整条件，避免被误读为累积条件；第76条六项条件是累积的设立条件，分列于conditions。第81条九项内容义务可逐项验证，故保留继承实例。
- medium主要涉及同句含不同模态而输入只给一个实例身份的复合程序模板；法律内容本身无实质疑义，未使用needs_legal_review。

## 六、校验与边界

- 输出JSONL共100行，`norm_id` 与输入100/100一一对应且无重复；每条均含规定的9个字段。
- corrected实例的template与applicability主体、阶段、priority一致；conditions/exceptions均带源scope，template.id按条件/例外签名生成。
- confirmed_correct与rejected实例的corrected_template、corrected_applicability、corrected_quote均为null；rejected的corrected_inherited_from为null。
- 仅283、288、290因吸收完整清单/但书而设置corrected_quote；其余corrected_quote均为null。
- 所有official_url均取自 normalized 元数据的国家法律法规数据库详情页。

## 七、置信度说明

高置信度 95 条，中置信度 5 条，低置信度 0 条。中置信度仅用于复合程序建模口径；主体、动作、条件、例外和时限均有2013年条文直接支持。
