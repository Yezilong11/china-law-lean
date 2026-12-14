# norm-c099 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c099.jsonl](<reviews/round2/norm-review/slices-compact/norm-c099.jsonl>) 全部 **100** 个实例，均为《中华人民共和国宪法》2018年修正文本第67—98条。
- 逐条比对 [constitution-2018.json](<data/normalized/constitution-2018.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖宪法2018年文本；本片仍复核了同类的主体错配、法源冒充主体、整句自指条件、错误继承、条号污染和清单碎片问题。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；本片全部 region=main、table={}。仅第86条国务院组成条款和第93条中央军事委员会组成条款因合并清单成员而扩展 corrected_quote，扩展引文均为对应条文连续子串。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%AE%AE%E6%B3%95%EF%BC%882018%E5%B9%B4%E4%BF%AE%E6%AD%A3%E6%96%87%E6%9C%AC%EF%BC%89&id=2c909fdd678bf17901678bf5a483004b)。
- 版本提示：normalized 元数据为 official_status=有效、published=2018-03-11、effective=2018-03-11；本报告按仓内2018年修正文本复核。
- 未修改 inventory、黄金集、源码或 normalized 数据；输出仅为本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 88 |
| rejected | 11 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 93 |
| medium | 7 |
| low | 0 |

修正模板ID共 88 个且全部唯一；所有非空 corrected_inherited_from 引用均为仓库已存在 norm_id，无自引用。

## 三、主要缺陷与处理

1. **主体错配**：全国人大常委会、国家主席、副主席、国务院总理、副总理、国务委员、部长/委员会主任、受质询机关、审计机关、中央军委主席及地方人大等真实主体，被“国家”“全国人民代表大会”“法律”“机构”“人员”“部门”“未标明”等泛称或对象替代，均按条文主语、职权主体或被动句施事者改正。
2. **模态重分层**：宪法职权归 power；明确“可以”归 permission；“有权”归 right；“必须/有义务/负责/协助”归 duty；“不得”归 prohibition；免捕免刑、发言表决免责、继任与代理等法律效果归 effect；机关地位、组成、任期和组织法定关系保留 other。
3. **动作与条件分离**：清除“第X条”“一/十七”等序号污染和“履行条约的情况”等动作残片；将闭会期间、认为必要、法定程序、主席委托、缺位、不适当、依照法律等真实前提移入 conditions；第74条许可要求移入 exceptions。
4. **时间范围**：第79、83、87、93、98条补足任期参照或终止边界；第84条补足“补选以前”；第87条保留连续任职不得超过两届的上限。
5. **继承清理**：第81条第二句、第82条第二款、第84条代理句、第90条会议句、第91条审计机关句、第92条闭会期间句补足指代/上下文继承；第97条两类不同选举方式清除原错误继承。
6. **拆分、合并与拒绝**：第86条7个成员碎片和第93条3个成员碎片无独立谓语，拒绝独立成例并并入各自组成规则；第89条“行使下列职权”纯引导句拒绝。第71、80、81、91条等复合职权在现有100行内保全完整内容，并在证据中注明工程上可进一步拆分。
7. **表格与碎片**：本片无表格规范或 skipped_fragments 恢复问题，table 均确认空对象；两份专家报告中的附件/税率表误隔离不适用于本片。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `constitution-2018-a67-p17-十七-235` | constitution-2018 / 67 | corrected | high | power / 全国人民代表大会常务委员会 / 规定和决定授予国家的勋章和荣誉称号 / general |
| 2 | `constitution-2018-a67-p18-十八-236` | constitution-2018 / 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定特赦 / general |
| 3 | `constitution-2018-a67-p19-十九-237` | constitution-2018 / 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定战争状态的宣布 / decision |
| 4 | `constitution-2018-a67-p20-二十-238` | constitution-2018 / 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定全国总动员或者局部动员 / decision |
| 5 | `constitution-2018-a67-p21-二十一-239` | constitution-2018 / 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定全国或者个别省、自治区、直辖市进入紧急状态 / decision |
| 6 | `constitution-2018-a67-p22-二十二-240` | constitution-2018 / 67 | corrected | high | power / 全国人民代表大会常务委员会 / 行使全国人民代表大会授予的其他职权 / general |
| 7 | `constitution-2018-a68-p0-root-241` | constitution-2018 / 68 | corrected | medium | power / 全国人民代表大会常务委员会委员长 / 主持全国人民代表大会常务委员会的工作，召集全国人民代表大会常务委员会会议 / general |
| 8 | `constitution-2018-a68-p0-root-242` | constitution-2018 / 68 | corrected | high | duty / 副委员长、秘书长 / 协助委员长工作 / general |
| 9 | `constitution-2018-a68-p1-root-243` | constitution-2018 / 68 | corrected | medium | power / 委员长、副委员长、秘书长 / 组成委员长会议，处理全国人民代表大会常务委员会的重要日常工作 / general |
| 10 | `constitution-2018-a69-p0-root-244` | constitution-2018 / 69 | corrected | high | duty / 全国人民代表大会常务委员会 / 对全国人民代表大会负责并报告工作 / general |
| 11 | `constitution-2018-a70-p0-root-245` | constitution-2018 / 70 | corrected | high | power / 全国人民代表大会 / 设立民族委员会、宪法和法律委员会、财政经济委员会、教育科学文化卫生委员会、外事委员会、华侨委员会和其他需要设立的专门委员会 / general |
| 12 | `constitution-2018-a70-p0-root-246` | constitution-2018 / 70 | corrected | high | other / 各专门委员会 / 受全国人民代表大会常务委员会的领导 / general |
| 13 | `constitution-2018-a70-p1-root-247` | constitution-2018 / 70 | corrected | high | power / 各专门委员会 / 研究、审议和拟订有关议案 / general |
| 14 | `constitution-2018-a71-p0-root-248` | constitution-2018 / 71 | corrected | medium | permission / 全国人民代表大会和全国人民代表大会常务委员会 / 组织关于特定问题的调查委员会，并且根据调查委员会的报告作出相应的决议 / investigation |
| 15 | `constitution-2018-a71-p1-root-249` | constitution-2018 / 71 | corrected | high | duty / 一切有关的国家机关、社会团体和公民 / 向调查委员会提供必要的材料 / investigation |
| 16 | `constitution-2018-a72-p0-root-250` | constitution-2018 / 72 | corrected | high | right / 全国人民代表大会代表和全国人民代表大会常务委员会组成人员 / 依照法律规定的程序分别提出属于全国人民代表大会和全国人民代表大会常务委员会职权范围内的议案 / general |
| 17 | `constitution-2018-a73-p0-root-251` | constitution-2018 / 73 | corrected | high | right / 全国人民代表大会代表和全国人民代表大会常务委员会组成人员 / 提出对国务院或者国务院各部、各委员会的质询案 / general |
| 18 | `constitution-2018-a73-p0-root-252` | constitution-2018 / 73 | corrected | high | duty / 受质询的机关 / 负责答复 / general |
| 19 | `constitution-2018-a74-p0-root-253` | constitution-2018 / 74 | corrected | medium | effect / 全国人民代表大会代表 / 不受逮捕或者刑事审判 / general |
| 20 | `constitution-2018-a75-p0-root-254` | constitution-2018 / 75 | corrected | medium | effect / 全国人民代表大会代表 / 在全国人民代表大会各种会议上的发言和表决 / general |
| 21 | `constitution-2018-a76-p0-root-255` | constitution-2018 / 76 | corrected | high | duty / 全国人民代表大会代表 / 模范地遵守宪法和法律，保守国家秘密，并且在自己参加的生产、工作和社会活动中协助宪法和法律的实施 / general |
| 22 | `constitution-2018-a76-p1-root-256` | constitution-2018 / 76 | corrected | high | duty / 全国人民代表大会代表 / 同原选举单位和人民保持密切的联系，听取和反映人民的意见和要求，努力为人民服务 / general |
| 23 | `constitution-2018-a77-p0-root-257` | constitution-2018 / 77 | corrected | high | other / 全国人民代表大会代表 / 受原选举单位的监督 / general |
| 24 | `constitution-2018-a77-p0-root-258` | constitution-2018 / 77 | corrected | high | right / 原选举单位 / 依照法律规定的程序罢免本单位选出的代表 / general |
| 25 | `constitution-2018-a78-p0-root-259` | constitution-2018 / 78 | corrected | high | other / 全国人民代表大会和全国人民代表大会常务委员会 / 组织和工作程序由法律规定 / general |
| 26 | `constitution-2018-a79-p0-root-260` | constitution-2018 / 79 | corrected | high | power / 全国人民代表大会 / 选举中华人民共和国主席、副主席 / decision |
| 27 | `constitution-2018-a79-p1-root-261` | constitution-2018 / 79 | confirmed_correct | high | 第79条第二款的permission/公民/被选为国家主席副主席及年满45周岁、有选举权和被选举权条件均正确；quote准确，无需修正。 |
| 28 | `constitution-2018-a79-p2-root-262` | constitution-2018 / 79 | corrected | high | other / 中华人民共和国主席、副主席 / 每届任期同全国人民代表大会每届任期相同 / general；time_scope=每届任期同全国人民代表大会每届任期相同 |
| 29 | `constitution-2018-a80-p0-root-263` | constitution-2018 / 80 | corrected | medium | power / 中华人民共和国主席 / 根据全国人民代表大会的决定和全国人民代表大会常务委员会的决定，公布法律，任免国务院总理、副总理、国务委员、各部部长、各委员会主任、审计长、秘书长，授予国家的勋章和荣誉称号，发布特赦令，宣布进入紧急状态，宣布战争状态，发布动员令 / general |
| 30 | `constitution-2018-a81-p0-root-264` | constitution-2018 / 81 | corrected | high | power / 中华人民共和国主席 / 代表中华人民共和国，进行国事活动，接受外国使节 / general |
| 31 | `constitution-2018-a81-p0-root-265` | constitution-2018 / 81 | corrected | high | power / 中华人民共和国主席 / 派遣和召回驻外全权代表，批准和废除同外国缔结的条约和重要协定 / general |
| 32 | `constitution-2018-a82-p0-root-266` | constitution-2018 / 82 | corrected | high | duty / 中华人民共和国副主席 / 协助主席工作 / general |
| 33 | `constitution-2018-a82-p1-root-267` | constitution-2018 / 82 | corrected | high | permission / 中华人民共和国副主席 / 代行主席的部分职权 / general |
| 34 | `constitution-2018-a83-p0-root-268` | constitution-2018 / 83 | corrected | high | other / 中华人民共和国主席、副主席 / 行使职权到下届全国人民代表大会选出的主席、副主席就职为止 / general；time_scope=到下届全国人民代表大会选出的主席、副主席就职为止 |
| 35 | `constitution-2018-a84-p0-root-269` | constitution-2018 / 84 | corrected | high | effect / 中华人民共和国副主席 / 继任主席的职位 / general |
| 36 | `constitution-2018-a84-p1-root-270` | constitution-2018 / 84 | corrected | high | power / 全国人民代表大会 / 补选中华人民共和国副主席 / decision |
| 37 | `constitution-2018-a84-p2-root-271` | constitution-2018 / 84 | corrected | high | power / 全国人民代表大会 / 补选中华人民共和国主席、副主席 / decision |
| 38 | `constitution-2018-a84-p2-root-272` | constitution-2018 / 84 | corrected | high | effect / 全国人民代表大会常务委员会委员长 / 暂时代理主席职位 / general；time_scope=补选以前 |
| 39 | `constitution-2018-a85-p0-root-273` | constitution-2018 / 85 | corrected | high | other / 国务院 / 是最高国家权力机关的执行机关，是最高国家行政机关 / general |
| 40 | `constitution-2018-a86-p0-root-274` | constitution-2018 / 86 | corrected | high | other / 国务院 / 由下列人员组成 / general；合并清单并扩展quote |
| 41 | `constitution-2018-a86-p1-root-275` | constitution-2018 / 86 | rejected | high | 仅为国务院组成人员清单成员“总理”，无独立规范谓语；已并入constitution-2018-a86-p0-root-274的conditions和corrected_quote。 |
| 42 | `constitution-2018-a86-p2-root-276` | constitution-2018 / 86 | rejected | high | 仅为国务院组成人员清单成员“副总理若干人”，无独立规范谓语；已并入constitution-2018-a86-p0-root-274。 |
| 43 | `constitution-2018-a86-p3-root-277` | constitution-2018 / 86 | rejected | high | 仅为国务院组成人员清单成员“国务委员若干人”，无独立规范谓语；已并入constitution-2018-a86-p0-root-274。 |
| 44 | `constitution-2018-a86-p4-root-278` | constitution-2018 / 86 | rejected | high | 仅为国务院组成人员清单成员“各部部长”，无独立规范谓语；已并入constitution-2018-a86-p0-root-274。 |
| 45 | `constitution-2018-a86-p5-root-279` | constitution-2018 / 86 | rejected | high | 仅为国务院组成人员清单成员“各委员会主任”，无独立规范谓语；已并入constitution-2018-a86-p0-root-274。 |
| 46 | `constitution-2018-a86-p6-root-280` | constitution-2018 / 86 | rejected | high | 仅为国务院组成人员清单成员“审计长”，无独立规范谓语；已并入constitution-2018-a86-p0-root-274。 |
| 47 | `constitution-2018-a86-p7-root-281` | constitution-2018 / 86 | rejected | high | 仅为国务院组成人员清单成员“秘书长”，无独立规范谓语；已并入constitution-2018-a86-p0-root-274。 |
| 48 | `constitution-2018-a86-p8-root-282` | constitution-2018 / 86 | corrected | high | other / 国务院 / 实行总理负责制 / general |
| 49 | `constitution-2018-a86-p8-root-283` | constitution-2018 / 86 | corrected | high | other / 各部、各委员会 / 实行部长、主任负责制 / general |
| 50 | `constitution-2018-a86-p9-root-284` | constitution-2018 / 86 | corrected | high | other / 国务院 / 组织由法律规定 / general |
| 51 | `constitution-2018-a87-p0-root-285` | constitution-2018 / 87 | corrected | high | other / 国务院 / 每届任期同全国人民代表大会每届任期相同 / general；time_scope=每届任期同全国人民代表大会每届任期相同 |
| 52 | `constitution-2018-a87-p1-root-286` | constitution-2018 / 87 | corrected | high | prohibition / 总理、副总理、国务委员 / 连续任职超过两届 / general；time_scope=连续任职不得超过两届 |
| 53 | `constitution-2018-a88-p0-root-287` | constitution-2018 / 88 | corrected | high | power / 国务院总理 / 领导国务院的工作 / general |
| 54 | `constitution-2018-a88-p0-root-288` | constitution-2018 / 88 | corrected | high | duty / 副总理、国务委员 / 协助总理工作 / general |
| 55 | `constitution-2018-a88-p1-root-289` | constitution-2018 / 88 | corrected | high | other / 国务院常务会议 / 由总理、副总理、国务委员、秘书长组成 / general |
| 56 | `constitution-2018-a88-p2-root-290` | constitution-2018 / 88 | corrected | high | power / 国务院总理 / 召集和主持国务院常务会议和国务院全体会议 / general |
| 57 | `constitution-2018-a89-p0-root-291` | constitution-2018 / 89 | rejected | high | “国务院行使下列职权：”是纯职权清单引导句，本身无具体规范动作；由第292—309项承载，拒绝独立成例。 |
| 58 | `constitution-2018-a89-p1-一-292` | constitution-2018 / 89 | corrected | high | power / 国务院 / 规定行政措施，制定行政法规，发布决定和命令 / general |
| 59 | `constitution-2018-a89-p2-二-293` | constitution-2018 / 89 | corrected | high | power / 国务院 / 向全国人民代表大会或者全国人民代表大会常务委员会提出议案 / general |
| 60 | `constitution-2018-a89-p3-三-294` | constitution-2018 / 89 | corrected | high | power / 国务院 / 规定各部和各委员会的任务和职责，统一领导各部和各委员会的工作，并且领导不属于各部和各委员会的全国性的行政工作 / execution |
| 61 | `constitution-2018-a89-p4-四-295` | constitution-2018 / 89 | corrected | high | power / 国务院 / 统一领导全国地方各级国家行政机关的工作，规定中央和省、自治区、直辖市的国家行政机关的职权的具体划分 / execution |
| 62 | `constitution-2018-a89-p5-五-296` | constitution-2018 / 89 | corrected | high | power / 国务院 / 编制和执行国民经济和社会发展计划和国家预算 / execution |
| 63 | `constitution-2018-a89-p6-六-297` | constitution-2018 / 89 | corrected | high | power / 国务院 / 领导和管理经济工作和城乡建设、生态文明建设 / execution |
| 64 | `constitution-2018-a89-p7-七-298` | constitution-2018 / 89 | corrected | high | power / 国务院 / 领导和管理教育、科学、文化、卫生、体育和计划生育工作 / execution |
| 65 | `constitution-2018-a89-p8-八-299` | constitution-2018 / 89 | corrected | high | power / 国务院 / 领导和管理民政、公安、司法行政等工作 / execution |
| 66 | `constitution-2018-a89-p9-九-300` | constitution-2018 / 89 | corrected | high | power / 国务院 / 管理对外事务，同外国缔结条约和协定 / execution |
| 67 | `constitution-2018-a89-p10-十-301` | constitution-2018 / 89 | corrected | high | power / 国务院 / 领导和管理国防建设事业 / execution |
| 68 | `constitution-2018-a89-p11-十一-302` | constitution-2018 / 89 | corrected | high | power / 国务院 / 领导和管理民族事务，保障少数民族的平等权利和民族自治地方的自治权利 / execution |
| 69 | `constitution-2018-a89-p12-十二-303` | constitution-2018 / 89 | corrected | high | power / 国务院 / 保护华侨的正当的权利和利益，保护归侨和侨眷的合法的权利和利益 / execution |
| 70 | `constitution-2018-a89-p13-十三-304` | constitution-2018 / 89 | corrected | high | power / 国务院 / 改变或者撤销各部、各委员会发布的命令、指示和规章 / decision |
| 71 | `constitution-2018-a89-p14-十四-305` | constitution-2018 / 89 | corrected | high | power / 国务院 / 改变或者撤销地方各级国家行政机关的决定和命令 / decision |
| 72 | `constitution-2018-a89-p15-十五-306` | constitution-2018 / 89 | corrected | high | power / 国务院 / 批准省、自治区、直辖市的区域划分，批准自治州、县、自治县、市的建置和区域划分 / decision |
| 73 | `constitution-2018-a89-p16-十六-307` | constitution-2018 / 89 | corrected | high | power / 国务院 / 决定省、自治区、直辖市的范围内部分地区进入紧急状态 / decision |
| 74 | `constitution-2018-a89-p17-十七-308` | constitution-2018 / 89 | corrected | high | power / 国务院 / 审定行政机构的编制，依照法律规定任免、培训、考核和奖惩行政人员 / execution |
| 75 | `constitution-2018-a89-p18-十八-309` | constitution-2018 / 89 | corrected | high | power / 国务院 / 行使其他职权 / general |
| 76 | `constitution-2018-a90-p0-root-310` | constitution-2018 / 90 | corrected | high | power / 国务院各部部长、各委员会主任 / 负责本部门的工作 / general |
| 77 | `constitution-2018-a90-p0-root-311` | constitution-2018 / 90 | corrected | high | power / 国务院各部部长、各委员会主任 / 召集和主持部务会议或者委员会会议、委务会议，讨论决定本部门工作的重大问题 / decision |
| 78 | `constitution-2018-a90-p1-root-312` | constitution-2018 / 90 | corrected | high | power / 各部、各委员会 / 发布命令、指示和规章 / general |
| 79 | `constitution-2018-a91-p0-root-313` | constitution-2018 / 91 | corrected | medium | power / 国务院 / 设立审计机关，对国务院各部门和地方各级政府的财政收支，对国家的财政金融机构和企业事业组织的财务收支进行审计监督 / execution |
| 80 | `constitution-2018-a91-p1-root-314` | constitution-2018 / 91 | corrected | high | power / 审计机关 / 独立行使审计监督权 / execution |
| 81 | `constitution-2018-a92-p0-root-315` | constitution-2018 / 92 | corrected | high | duty / 国务院 / 对全国人民代表大会负责并报告工作 / general |
| 82 | `constitution-2018-a92-p0-root-316` | constitution-2018 / 92 | corrected | high | duty / 国务院 / 对全国人民代表大会常务委员会负责并报告工作 / general |
| 83 | `constitution-2018-a93-p0-root-317` | constitution-2018 / 93 | corrected | high | power / 中华人民共和国中央军事委员会 / 领导全国武装力量 / execution |
| 84 | `constitution-2018-a93-p1-root-318` | constitution-2018 / 93 | corrected | high | other / 中央军事委员会 / 由下列人员组成 / general；合并清单并扩展quote |
| 85 | `constitution-2018-a93-p2-root-319` | constitution-2018 / 93 | rejected | high | 仅为中央军事委员会组成人员清单成员“主席”，无独立规范谓语；已并入constitution-2018-a93-p1-root-318。 |
| 86 | `constitution-2018-a93-p3-root-320` | constitution-2018 / 93 | rejected | high | 仅为中央军事委员会组成人员清单成员“副主席若干人”，无独立规范谓语；已并入constitution-2018-a93-p1-root-318。 |
| 87 | `constitution-2018-a93-p4-root-321` | constitution-2018 / 93 | rejected | high | 仅为中央军事委员会组成人员清单成员“委员若干人”，无独立规范谓语；已并入constitution-2018-a93-p1-root-318。 |
| 88 | `constitution-2018-a93-p5-root-322` | constitution-2018 / 93 | corrected | high | other / 中央军事委员会 / 实行主席负责制 / general |
| 89 | `constitution-2018-a93-p6-root-323` | constitution-2018 / 93 | corrected | high | other / 中央军事委员会 / 每届任期同全国人民代表大会每届任期相同 / general；time_scope=每届任期同全国人民代表大会每届任期相同 |
| 90 | `constitution-2018-a94-p0-root-324` | constitution-2018 / 94 | corrected | high | duty / 中央军事委员会主席 / 对全国人民代表大会和全国人民代表大会常务委员会负责 / general |
| 91 | `constitution-2018-a95-p0-root-325` | constitution-2018 / 95 | corrected | high | other / 省、直辖市、县、市、市辖区、乡、民族乡、镇 / 设立人民代表大会和人民政府 / general |
| 92 | `constitution-2018-a95-p1-root-326` | constitution-2018 / 95 | corrected | high | other / 地方各级人民代表大会和地方各级人民政府 / 组织由法律规定 / general |
| 93 | `constitution-2018-a95-p2-root-327` | constitution-2018 / 95 | corrected | high | other / 自治区、自治州、自治县 / 设立自治机关 / general |
| 94 | `constitution-2018-a95-p2-root-328` | constitution-2018 / 95 | corrected | high | other / 自治机关 / 组织和工作由法律规定 / general |
| 95 | `constitution-2018-a96-p0-root-329` | constitution-2018 / 96 | corrected | high | other / 地方各级人民代表大会 / 是地方国家权力机关 / general |
| 96 | `constitution-2018-a96-p1-root-330` | constitution-2018 / 96 | corrected | high | other / 县级以上的地方各级人民代表大会 / 设立常务委员会 / general |
| 97 | `constitution-2018-a97-p0-root-331` | constitution-2018 / 97 | corrected | high | power / 下一级的人民代表大会 / 选举省、直辖市、设区的市的人民代表大会代表 / decision |
| 98 | `constitution-2018-a97-p0-root-332` | constitution-2018 / 97 | corrected | high | power / 选民 / 直接选举县、不设区的市、市辖区、乡、民族乡、镇的人民代表大会代表 / decision |
| 99 | `constitution-2018-a97-p1-root-333` | constitution-2018 / 97 | corrected | high | other / 地方各级人民代表大会 / 代表名额和代表产生办法由法律规定 / general |
| 100 | `constitution-2018-a98-p0-root-334` | constitution-2018 / 98 | corrected | high | other / 地方各级人民代表大会 / 每届任期五年 / general；time_scope=每届任期五年 |

