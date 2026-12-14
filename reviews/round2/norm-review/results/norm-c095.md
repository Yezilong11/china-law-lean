# norm-c095 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c095.jsonl](<reviews/round2/norm-review/slices-compact/norm-c095.jsonl>) 全部 **100** 个实例，均为《中华人民共和国宪法》1982年仓内文本第74—104条。
- 逐条比对 [constitution-1982.json](<data/normalized/constitution-1982.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片，但本片同样存在“对象/法源冒充主体、整句自指条件、条号污染动作、错误继承、结构清单碎片成例”等同类问题。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；本片全部 region=main、table={}。仅 root-262、root-306 因合并组成清单而扩展 corrected_quote，其余 corrected_quote 均为 null。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%AE%AA%E6%B3%95%EF%BC%881982%E5%B9%B4%EF%BC%89&id=2c909fdd678bf17901678bf59eb80037)。
- 版本提示：normalized 元数据为 official_status=有效、effective=1982-12-04，标题为《中华人民共和国宪法（1982年）》；本报告按仓内1982年文本复核，不以现行 consolidated 文本替换仓内条文。
- skipped-fragments：当前 inventory 的 constitution-1982 文档 skipped_fragments=[]；本片无表/附件隔离碎片需要恢复。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 90 |
| rejected | 10 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 100 |
| medium | 0 |
| low | 0 |

- 合并组成清单 2 组，拒绝结构成员碎片 10 条；输出仍严格保持 100 行，未新增或遗漏 norm_id。
- corrected_quote 非空 2 条；inherited_from 相对 inventory 发生变化 32 条。
- 所有非空继承引用均为本切片已存在的 norm_id，无自引用；rejected 行的 corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from 均为 null。

## 三、主要缺陷与处理

1. **主体错配**：全国人民代表大会代表、主席、副主席、总理、国务院、审计机关、地方各级人民代表大会、常务委员会、选民、选举单位等真实主体，被“全国人民代表大会”“法律”“国家”“政府”“人员”“未标明”等泛称或对象替代，均按条文主语/职权归属改正。
2. **模态重分层**：宪法配置的选举、批准、监督、撤销、立法、审计等职权归 power；“有权”归 right；“可以”归 permission；主席缺位继任、补选前代理、机关设立等归 effect；免责保留 liability；组成、性质、任期、组织法定等保留 other。
3. **动作清理**：删除“第X条”“一/二/十八”等条号或序号污染，补足选举、补选、审计监督、组成清单等动作对象；不再把整句复述作为 action_key。
4. **条件与例外**：删除“下列”占位和整句自指条件；分离主席决定、人大常委会决定、委托、缺位、闭会期间、法制依据、权限限制等真实前提；审计独立权保留不受干涉的排除性限制。
5. **继承纠偏**：删除第82条代行职权对协助工作规则的无直接继承；补上第81、84、90、92、95、99、101、102、104条承续主体/共同缺位/清单总括的真实关联。
6. **拆分、合并与拒绝**：第86条国务院组成清单并入 root-262，第93条中央军事委员会组成清单并入 root-306；10个仅含职务名称或数量的清单成员拒绝独立成例。其余包含多项关联职权/义务的条文保留复合实例，未作无依据拆分。
7. **阶段与期限**：选举、补选、决定、撤销、批准、会议召集等调整为 decision；管理、执行、保证法制遵守等调整为 execution；任期、闭会期间、补选前等写入 time_scope。
8. **引文与表格**：原引文100/100准确；全部 main 区且 table={}，无表格语义错误，无需恢复 skipped_fragments。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `constitution-1982-a74-p0-root-241` | constitution-1982 / 74 | corrected | high | other / 全国人民代表大会代表 / 不受逮捕或者刑事审判 / general |
| 2 | `constitution-1982-a75-p0-root-242` | constitution-1982 / 75 | corrected | high | liability / 全国人民代表大会代表 / 在全国人民代表大会各种会议上的发言和表决 / general |
| 3 | `constitution-1982-a76-p0-root-243` | constitution-1982 / 76 | corrected | high | duty / 全国人民代表大会代表 / 模范地遵守宪法和法律，保守国家秘密，并且在自己参加的生产、工作和社会活动中协助宪法和法律的实施 / general |
| 4 | `constitution-1982-a76-p1-root-244` | constitution-1982 / 76 | corrected | high | duty / 全国人民代表大会代表 / 同原选举单位和人民保持密切的联系，听取和反映人民的意见和要求，努力为人民服务 / general |
| 5 | `constitution-1982-a77-p0-root-245` | constitution-1982 / 77 | corrected | high | other / 全国人民代表大会代表 / 受原选举单位的监督 / general |
| 6 | `constitution-1982-a77-p0-root-246` | constitution-1982 / 77 | corrected | high | right / 原选举单位 / 依照法律规定的程序罢免本单位选出的代表 / general |
| 7 | `constitution-1982-a78-p0-root-247` | constitution-1982 / 78 | corrected | high | other / 全国人民代表大会和全国人民代表大会常务委员会 / 组织和工作程序由法律规定 / general |
| 8 | `constitution-1982-a79-p0-root-248` | constitution-1982 / 79 | corrected | high | power / 全国人民代表大会 / 选举中华人民共和国主席、副主席 / decision |
| 9 | `constitution-1982-a79-p1-root-249` | constitution-1982 / 79 | corrected | high | permission / 有选举权和被选举权的年满四十五周岁的中华人民共和国公民 / 被选为中华人民共和国主席、副主席 / general |
| 10 | `constitution-1982-a79-p2-root-250` | constitution-1982 / 79 | corrected | high | prohibition / 中华人民共和国主席、副主席 / 连续任职超过两届 / general；time_scope=连续任职不得超过两届 |
| 11 | `constitution-1982-a80-p0-root-251` | constitution-1982 / 80 | corrected | high | power / 中华人民共和国主席 / 公布法律，任免国务院总理、副总理、国务委员、各部部长、各委员会主任、审计长、秘书长，授予国家的勋章和荣誉称号，发布特赦令，发布戒严令，宣布战争状态，发布动员令 / general |
| 12 | `constitution-1982-a81-p0-root-252` | constitution-1982 / 81 | corrected | high | power / 中华人民共和国主席 / 代表中华人民共和国接受外国使节 / general |
| 13 | `constitution-1982-a81-p0-root-253` | constitution-1982 / 81 | corrected | high | power / 中华人民共和国主席 / 派遣和召回驻外全权代表，批准和废除同外国缔结的条约和重要协定 / general |
| 14 | `constitution-1982-a82-p0-root-254` | constitution-1982 / 82 | corrected | high | duty / 中华人民共和国副主席 / 协助主席工作 / general |
| 15 | `constitution-1982-a82-p1-root-255` | constitution-1982 / 82 | corrected | high | permission / 中华人民共和国副主席 / 代行主席的部分职权 / general |
| 16 | `constitution-1982-a83-p0-root-256` | constitution-1982 / 83 | corrected | high | other / 中华人民共和国主席、副主席 / 行使职权至下届全国人民代表大会选出的主席、副主席就职为止 / general；time_scope=至下届全国人民代表大会选出的主席、副主席就职为止 |
| 17 | `constitution-1982-a84-p0-root-257` | constitution-1982 / 84 | corrected | high | effect / 中华人民共和国副主席 / 继任主席的职位 / general |
| 18 | `constitution-1982-a84-p1-root-258` | constitution-1982 / 84 | corrected | high | power / 全国人民代表大会 / 补选中华人民共和国副主席 / decision |
| 19 | `constitution-1982-a84-p2-root-259` | constitution-1982 / 84 | corrected | high | power / 全国人民代表大会 / 补选中华人民共和国主席、副主席 / decision |
| 20 | `constitution-1982-a84-p2-root-260` | constitution-1982 / 84 | corrected | high | effect / 全国人民代表大会常务委员会委员长 / 暂时代理主席职位 / general；time_scope=补选以前 |
| 21 | `constitution-1982-a85-p0-root-261` | constitution-1982 / 85 | corrected | high | other / 国务院 / 是最高国家权力机关的执行机关，是最高国家行政机关 / general |
| 22 | `constitution-1982-a86-p0-root-262` | constitution-1982 / 86 | corrected | high | other / 国务院 / 由总理、副总理若干人、国务委员若干人、各部部长、各委员会主任、审计长、秘书长组成 / general |
| 23 | `constitution-1982-a86-p1-root-263` | constitution-1982 / 86 | rejected | high | 总理仅为国务院组成清单成员，无独立义务、权限或效果；并入constitution-1982-a86-p0-root-262，拒绝碎片成例。 |
| 24 | `constitution-1982-a86-p2-root-264` | constitution-1982 / 86 | rejected | high | 副总理若干人仅为国务院组成清单成员，数量信息并入root-262，拒绝碎片成例。 |
| 25 | `constitution-1982-a86-p3-root-265` | constitution-1982 / 86 | rejected | high | 国务委员若干人仅为国务院组成清单成员，数量信息并入root-262，拒绝碎片成例。 |
| 26 | `constitution-1982-a86-p4-root-266` | constitution-1982 / 86 | rejected | high | 各部部长仅为国务院组成清单成员，不是独立规范动作；并入root-262。 |
| 27 | `constitution-1982-a86-p5-root-267` | constitution-1982 / 86 | rejected | high | 各委员会主任仅为国务院组成清单成员，不是独立规范动作；并入root-262。 |
| 28 | `constitution-1982-a86-p6-root-268` | constitution-1982 / 86 | rejected | high | 审计长仅为国务院组成清单成员，不是独立规范动作；并入root-262。 |
| 29 | `constitution-1982-a86-p7-root-269` | constitution-1982 / 86 | rejected | high | 秘书长仅为国务院组成清单成员，不是独立规范动作；并入root-262。 |
| 30 | `constitution-1982-a86-p8-root-270` | constitution-1982 / 86 | corrected | high | other / 国务院 / 实行总理负责制 / general |
| 31 | `constitution-1982-a86-p8-root-271` | constitution-1982 / 86 | corrected | high | other / 各部、各委员会 / 实行部长、主任负责制 / general |
| 32 | `constitution-1982-a86-p9-root-272` | constitution-1982 / 86 | corrected | high | other / 国务院 / 组织由法律规定 / general |
| 33 | `constitution-1982-a87-p0-root-273` | constitution-1982 / 87 | corrected | high | other / 国务院 / 每届任期同全国人民代表大会每届任期相同 / general；time_scope=每届任期同全国人民代表大会每届任期相同 |
| 34 | `constitution-1982-a87-p1-root-274` | constitution-1982 / 87 | corrected | high | prohibition / 总理、副总理、国务委员 / 连续任职超过两届 / general；time_scope=连续任职不得超过两届 |
| 35 | `constitution-1982-a88-p0-root-275` | constitution-1982 / 88 | corrected | high | power / 总理 / 领导国务院的工作 / general |
| 36 | `constitution-1982-a88-p0-root-276` | constitution-1982 / 88 | corrected | high | duty / 副总理、国务委员 / 协助总理工作 / general |
| 37 | `constitution-1982-a88-p1-root-277` | constitution-1982 / 88 | corrected | high | other / 国务院常务会议 / 由总理、副总理、国务委员、秘书长组成 / general |
| 38 | `constitution-1982-a88-p2-root-278` | constitution-1982 / 88 | corrected | high | duty / 总理 / 召集和主持国务院常务会议和国务院全体会议 / decision |
| 39 | `constitution-1982-a89-p0-root-279` | constitution-1982 / 89 | corrected | high | power / 国务院 / 行使下列职权 / general |
| 40 | `constitution-1982-a89-p1-一-280` | constitution-1982 / 89 | corrected | high | power / 国务院 / 规定行政措施，制定行政法规，发布决定和命令 / general |
| 41 | `constitution-1982-a89-p2-二-281` | constitution-1982 / 89 | corrected | high | power / 国务院 / 向全国人民代表大会或者全国人民代表大会常务委员会提出议案 / general |
| 42 | `constitution-1982-a89-p3-三-282` | constitution-1982 / 89 | corrected | high | power / 国务院 / 规定各部和各委员会的任务和职责，统一领导各部和各委员会的工作，并且领导不属于各部和各委员会的全国性的行政工作 / execution |
| 43 | `constitution-1982-a89-p4-四-283` | constitution-1982 / 89 | corrected | high | power / 国务院 / 统一领导全国地方各级国家行政机关的工作，规定中央和省、自治区、直辖市的国家行政机关的职权的具体划分 / execution |
| 44 | `constitution-1982-a89-p5-五-284` | constitution-1982 / 89 | corrected | high | power / 国务院 / 编制和执行国民经济和社会发展计划和国家预算 / execution |
| 45 | `constitution-1982-a89-p6-六-285` | constitution-1982 / 89 | corrected | high | power / 国务院 / 领导和管理经济工作和城乡建设 / execution |
| 46 | `constitution-1982-a89-p7-七-286` | constitution-1982 / 89 | corrected | high | power / 国务院 / 领导和管理教育、科学、文化、卫生、体育和计划生育工作 / execution |
| 47 | `constitution-1982-a89-p8-八-287` | constitution-1982 / 89 | corrected | high | power / 国务院 / 领导和管理民政、公安、司法行政和监察等工作 / execution |
| 48 | `constitution-1982-a89-p9-九-288` | constitution-1982 / 89 | corrected | high | power / 国务院 / 管理对外事务，同外国缔结条约和协定 / execution |
| 49 | `constitution-1982-a89-p10-十-289` | constitution-1982 / 89 | corrected | high | power / 国务院 / 领导和管理国防建设事业 / execution |
| 50 | `constitution-1982-a89-p11-十一-290` | constitution-1982 / 89 | corrected | high | power / 国务院 / 领导和管理民族事务，保障少数民族的平等权利和民族自治地方的自治权利 / execution |
| 51 | `constitution-1982-a89-p12-十二-291` | constitution-1982 / 89 | corrected | high | power / 国务院 / 保护华侨的正当的权利和利益，保护归侨和侨眷的合法的权利和利益 / execution |
| 52 | `constitution-1982-a89-p13-十三-292` | constitution-1982 / 89 | corrected | high | power / 国务院 / 改变或者撤销各部、各委员会发布的不适当的命令、指示和规章 / decision |
| 53 | `constitution-1982-a89-p14-十四-293` | constitution-1982 / 89 | corrected | high | power / 国务院 / 改变或者撤销地方各级国家行政机关的不适当的决定和命令 / decision |
| 54 | `constitution-1982-a89-p15-十五-294` | constitution-1982 / 89 | corrected | high | power / 国务院 / 批准省、自治区、直辖市的区域划分，批准自治州、县、自治县、市的建置和区域划分 / decision |
| 55 | `constitution-1982-a89-p16-十六-295` | constitution-1982 / 89 | corrected | high | power / 国务院 / 决定省、自治区、直辖市的范围内部分地区的戒严 / decision |
| 56 | `constitution-1982-a89-p17-十七-296` | constitution-1982 / 89 | corrected | high | power / 国务院 / 审定行政机构的编制，依照法律规定任免、培训、考核和奖惩行政人员 / execution |
| 57 | `constitution-1982-a89-p18-十八-297` | constitution-1982 / 89 | corrected | high | power / 国务院 / 行使全国人民代表大会和全国人民代表大会常务委员会授予的其他职权 / general |
| 58 | `constitution-1982-a90-p0-root-298` | constitution-1982 / 90 | corrected | high | duty / 国务院各部部长、各委员会主任 / 负责本部门的工作 / general |
| 59 | `constitution-1982-a90-p0-root-299` | constitution-1982 / 90 | corrected | high | duty / 国务院各部部长、各委员会主任 / 召集和主持部务会议或者委员会会议、委务会议，讨论决定本部门工作的重大问题 / decision |
| 60 | `constitution-1982-a90-p1-root-300` | constitution-1982 / 90 | corrected | high | power / 各部、各委员会 / 发布命令、指示和规章 / general |
| 61 | `constitution-1982-a91-p0-root-301` | constitution-1982 / 91 | corrected | high | power / 审计机关 / 对国务院各部门和地方各级政府的财政收支以及国家的财政金融机构和企业事业组织的财务收支进行审计监督 / general |
| 62 | `constitution-1982-a91-p1-root-302` | constitution-1982 / 91 | corrected | high | power / 审计机关 / 依照法律规定独立行使审计监督权 / general |
| 63 | `constitution-1982-a92-p0-root-303` | constitution-1982 / 92 | corrected | high | duty / 国务院 / 对全国人民代表大会负责并报告工作 / general |
| 64 | `constitution-1982-a92-p0-root-304` | constitution-1982 / 92 | corrected | high | duty / 国务院 / 对全国人民代表大会常务委员会负责并报告工作 / general；time_scope=全国人民代表大会闭会期间 |
| 65 | `constitution-1982-a93-p0-root-305` | constitution-1982 / 93 | corrected | high | power / 中华人民共和国中央军事委员会 / 领导全国武装力量 / general |
| 66 | `constitution-1982-a93-p1-root-306` | constitution-1982 / 93 | corrected | high | other / 中央军事委员会 / 由主席、副主席若干人、委员若干人组成 / general |
| 67 | `constitution-1982-a93-p2-root-307` | constitution-1982 / 93 | rejected | high | 主席仅为中央军事委员会组成清单成员，无独立规范动作；并入constitution-1982-a93-p1-root-306。 |
| 68 | `constitution-1982-a93-p3-root-308` | constitution-1982 / 93 | rejected | high | 副主席若干人仅为中央军事委员会组成清单成员，数量信息并入root-306，拒绝碎片成例。 |
| 69 | `constitution-1982-a93-p4-root-309` | constitution-1982 / 93 | rejected | high | 委员若干人仅为中央军事委员会组成清单成员，数量信息并入root-306，拒绝碎片成例。 |
| 70 | `constitution-1982-a93-p5-root-310` | constitution-1982 / 93 | corrected | high | other / 中央军事委员会 / 实行主席负责制 / general |
| 71 | `constitution-1982-a93-p6-root-311` | constitution-1982 / 93 | corrected | high | other / 中央军事委员会 / 每届任期同全国人民代表大会每届任期相同 / general；time_scope=每届任期同全国人民代表大会每届任期相同 |
| 72 | `constitution-1982-a94-p0-root-312` | constitution-1982 / 94 | corrected | high | duty / 中央军事委员会主席 / 对全国人民代表大会和全国人民代表大会常务委员会负责 / general |
| 73 | `constitution-1982-a95-p0-root-313` | constitution-1982 / 95 | corrected | high | effect / 省、直辖市、县、市、市辖区、乡、民族乡、镇 / 设立人民代表大会和人民政府 / general |
| 74 | `constitution-1982-a95-p1-root-314` | constitution-1982 / 95 | corrected | high | other / 地方各级人民代表大会和地方各级人民政府 / 组织由法律规定 / general |
| 75 | `constitution-1982-a95-p2-root-315` | constitution-1982 / 95 | corrected | high | effect / 自治区、自治州、自治县 / 设立自治机关 / general |
| 76 | `constitution-1982-a95-p2-root-316` | constitution-1982 / 95 | corrected | high | other / 自治机关 / 组织和工作由法律规定 / general |
| 77 | `constitution-1982-a96-p0-root-317` | constitution-1982 / 96 | corrected | high | other / 地方各级人民代表大会 / 是地方国家权力机关 / general |
| 78 | `constitution-1982-a96-p1-root-318` | constitution-1982 / 96 | corrected | high | effect / 县级以上的地方各级人民代表大会 / 设立常务委员会 / general |
| 79 | `constitution-1982-a97-p0-root-319` | constitution-1982 / 97 | corrected | high | power / 下一级的人民代表大会 / 选举省、直辖市、设区的市的人民代表大会代表 / decision |
| 80 | `constitution-1982-a97-p0-root-320` | constitution-1982 / 97 | corrected | high | power / 选民 / 直接选举县、不设区的市、市辖区、乡、民族乡、镇的人民代表大会代表 / decision |
| 81 | `constitution-1982-a97-p1-root-321` | constitution-1982 / 97 | corrected | high | other / 地方各级人民代表大会 / 代表名额和代表产生办法由法律规定 / general |
| 82 | `constitution-1982-a98-p0-root-322` | constitution-1982 / 98 | corrected | high | other / 省、直辖市、设区的市的人民代表大会 / 每届任期五年 / general；time_scope=每届任期五年 |
| 83 | `constitution-1982-a98-p0-root-323` | constitution-1982 / 98 | corrected | high | other / 县、不设区的市、市辖区、乡、民族乡、镇的人民代表大会 / 每届任期三年 / general；time_scope=每届任期三年 |
| 84 | `constitution-1982-a99-p0-root-324` | constitution-1982 / 99 | corrected | high | duty / 地方各级人民代表大会 / 在本行政区域内保证宪法、法律、行政法规的遵守和执行 / execution |
| 85 | `constitution-1982-a99-p0-root-325` | constitution-1982 / 99 | corrected | high | power / 地方各级人民代表大会 / 通过和发布决议，审查和决定地方的经济建设、文化建设和公共事业建设的计划 / decision |
| 86 | `constitution-1982-a99-p1-root-326` | constitution-1982 / 99 | corrected | high | power / 县级以上的地方各级人民代表大会 / 审查和批准本行政区域内的国民经济和社会发展计划、预算以及它们的执行情况的报告 / decision |
| 87 | `constitution-1982-a99-p1-root-327` | constitution-1982 / 99 | corrected | high | right / 县级以上的地方各级人民代表大会 / 改变或者撤销本级人民代表大会常务委员会不适当的决定 / decision |
| 88 | `constitution-1982-a99-p2-root-328` | constitution-1982 / 99 | corrected | high | permission / 民族乡的人民代表大会 / 采取适合民族特点的具体措施 / execution |
| 89 | `constitution-1982-a100-p0-root-329` | constitution-1982 / 100 | corrected | high | permission / 省、直辖市的人民代表大会和它们的常务委员会 / 制定地方性法规，报全国人民代表大会常务委员会备案 / general |
| 90 | `constitution-1982-a101-p0-root-330` | constitution-1982 / 101 | corrected | high | right / 地方各级人民代表大会 / 选举并有权罢免本级人民政府的省长和副省长、市长和副市长、县长和副县长、区长和副区长、乡长和副乡长、镇长和副镇长 / decision |
| 91 | `constitution-1982-a101-p1-root-331` | constitution-1982 / 101 | corrected | high | right / 县级以上的地方各级人民代表大会 / 选举并有权罢免本级人民法院院长和本级人民检察院检察长 / decision |
| 92 | `constitution-1982-a101-p1-root-332` | constitution-1982 / 101 | corrected | high | procedure / 县级以上的地方各级人民代表大会 / 报上级人民检察院检察长提请该级人民代表大会常务委员会批准 / decision |
| 93 | `constitution-1982-a102-p0-root-333` | constitution-1982 / 102 | corrected | high | other / 省、直辖市、设区的市的人民代表大会代表 / 受原选举单位的监督 / general |
| 94 | `constitution-1982-a102-p0-root-334` | constitution-1982 / 102 | corrected | high | other / 县、不设区的市、市辖区、乡、民族乡、镇的人民代表大会代表 / 受选民的监督 / general |
| 95 | `constitution-1982-a102-p1-root-335` | constitution-1982 / 102 | corrected | high | right / 地方各级人民代表大会代表的选举单位和选民 / 罢免由他们选出的代表 / decision |
| 96 | `constitution-1982-a103-p0-root-336` | constitution-1982 / 103 | corrected | high | other / 县级以上的地方各级人民代表大会常务委员会 / 由主任、副主任若干人和委员若干人组成，对本级人民代表大会负责并报告工作 / general |
| 97 | `constitution-1982-a103-p1-root-337` | constitution-1982 / 103 | corrected | high | right / 县级以上的地方各级人民代表大会 / 选举并有权罢免本级人民代表大会常务委员会的组成人员 / decision |
| 98 | `constitution-1982-a103-p2-root-338` | constitution-1982 / 103 | corrected | high | prohibition / 县级以上的地方各级人民代表大会常务委员会的组成人员 / 担任国家行政机关、审判机关和检察机关的职务 / general |
| 99 | `constitution-1982-a104-p0-root-339` | constitution-1982 / 104 | corrected | high | power / 县级以上的地方各级人民代表大会常务委员会 / 讨论、决定本行政区域内各方面工作的重大事项 / decision |
| 100 | `constitution-1982-a104-p0-root-340` | constitution-1982 / 104 | corrected | high | power / 县级以上的地方各级人民代表大会常务委员会 / 监督本级人民政府、人民法院和人民检察院的工作 / general |

## 五、复核边界

- 本轮仅复核给定100个实例的语义字段、引文、继承、表格与碎片归属，不评价仓内1982年文本是否已被后续宪法修正案替代。
- 对含多个关联行为的条文，只有在现有单实例槽位足以清晰承载且不会丢失主体/条件时保留复合动作；纯结构清单成员则拒绝并并入总括规则。
- 未修改 inventory、黄金集、源码或 normalized 数据；仅生成本报告及同名 JSONL 结果。
