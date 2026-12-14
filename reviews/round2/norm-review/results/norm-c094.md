# norm-c094 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c094.jsonl](<reviews/round2/norm-review/slices-compact/norm-c094.jsonl>) 全部 **100** 个实例，均为《中华人民共和国宪法》仓内1982年文本第47—73条。
- 逐条比对 [constitution-1982.json](<data/normalized/constitution-1982.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖宪法本片；本片仍呈现同型的主体错配、对象冒充主体、条号/序号污染、整句自指条件、错误继承与纯清单独立成例问题。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；本片全部 region=main、table={}。因此所有 corrected_quote 均为 null，无表格元数据修正。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%AE%AA%E6%B3%95%EF%BC%881982%E5%B9%B4%EF%BC%89&id=2c909fdd678bf17901678bf59eb80037)。本轮未使用外部二手来源。
- 版本提示：normalized 元数据为 official_status=有效、published/effective=1982-12-04。本报告按仓内1982年文本复核，不擅自用后续修法文本替换；第67条第（二十）项“戒严”等历史用语保留，版本更新另案处理。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 87 |
| rejected | 11 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 91 |
| medium | 9 |
| low | 0 |

修正后模态分布：duty=20；other=11；permission=2；power=41；procedure=4；prohibition=6；right=3。

修正后阶段分布：decision=12；execution=1；general=73；investigation=1。

corrected_template.id 共 87 个且全部唯一；非空 corrected_inherited_from 共 8 条，均指向本片已存在实例，无自引用。

## 三、主要缺陷与处理

1. **主体错配**：第49条义务主体由“国家”改为夫妻双方、父母与成年子女；第57—73条大量把全国人大常委会、委员长、副委员长、秘书长、专门委员会、受质询机关等误标为“全国人民代表大会”“国家”“人员”“法律”或“人民检察院”，均按条文主语/职权配置改正。
2. **模态重分层**：公民“有……义务”归 duty，妇女平等权与提案/质询权归 right，国家机构职权归 power，程序性通过规则归 procedure；第67条第（三）项恢复为补充修改权及其基本原则例外，不再误作 prohibition。
3. **动作残片与条号污染**：清除“第X条”“一/二/……”等序号；补足“制定和修改”“行使”“决定”“罢免”“提供材料”等动作核心，修复第67条第（五）项“作的部分调整方案”等残片。
4. **条件、例外与时间**：删除“下列”占位和整句自指；补全提名、闭会期间、会议期间、不适当决定、相抵触规范、调查时点等真实条件；第60条选举期限、第66条任期及连续任职上限补全起算/终止边界。
5. **继承清理**：第57条“它”的指代、第60条非常情况后选举义务、第61条临时召集、第65条组成名额、第71条材料提供、第73条答复义务建立真实依赖；删除错抄上一款/上一项形成的条件。
6. **拆分、合并与拒绝**：第62、67条纯职权清单引导句 root-171/207 拒绝；第63条罢免对象 root-190—194 与第65条组成成员 root-198—201 为无独立谓语的清单成员，拒绝并分别并入 root-189/197。多动作规则在单行schema内保全，并在证据中标注工程拆分建议。

## 四、需工程修复清单

### P0：主体、动作与规则身份

- 主体解析：修正 root-145—149、root-154—155、root-158—159、root-162、root-166—167、root-169、root-174—188、root-195—196、root-202—205、root-206、root-208—228、root-229—235、root-237—240 中的对象/法源/泛称主体；尤其不能把“法律”“人员”“国务院”“人民检察院”等当作权力或义务主体。
- 动作去残片：清除 root-157、root-159—160、root-164、root-168、root-172—188、root-203、root-205、root-208—228、root-229、root-232—233 的条号/序号/整句复述；补足 root-209、root-212、root-225、root-228 等缺失动作。
- 清单治理：拒绝 root-171、root-190—194、root-198—201、root-207；root-189 与 root-197 保留主干并把清单成员写入条件，避免产生伪规范或丢失范围。

### P1：模态、阶段、条件与继承

- 模态：第47—56条基本权利和义务按 right/duty/prohibition 重分层；第58、62、63、65、67条国家机构职权按 power；第64、71条程序/权限按 procedure/permission。
- 阶段：第62条审查批准、改变撤销、设立制度、战争和平等归 decision；第67条撤销、战争状态、动员、戒严等归 decision；监督工作保留 execution；调查委员会规则保留 investigation。
- 条件/例外：root-166 的两项同时条件、root-169 的两项替代条件、root-210 的基本原则例外、root-214/215 的相抵触条件、root-225 的武装侵犯/条约义务条件、root-239 的会议期间条件须完整保留。
- 时间：root-164、165、167、205、206 不得只保留数字，应保留任期、届满前、非常情况结束后、连续任职等锚点。
- 继承：仅保留 root-158→157、167→166、169→168、161→160、202→197、230→229、237→236、240→239 等真实依赖；不得继承被拒的 root-171/207。

### P2：单行schema下的拆分/合并建议

- root-143 国家三项妇女保障职责宜拆为三条 duty；root-146 父母与成年子女义务宜拆为两条；root-153 正向维护义务与禁止危害行为宜拆开。
- root-168 年会频次与常委会召集程序宜拆开；root-195 修宪提案与全国人大特别多数通过宜拆开。
- root-208 解释宪法与监督实施宜拆开；root-219 任免与批准地方检察院检察长宜拆开；root-229 主持工作与召集会议宜拆开。
- root-189/197 采用“主干+对象/成员条件”合并表示；若下游schema支持 objects/members，应迁移到专门字段。

## 五、需仲裁清单

| 实例/问题 | 本片处理 | 待仲裁事项 |
|---|---|---|
| root-161 少数民族代表名额 | other/各少数民族/有适当名额的代表，medium | 归类为组成保障、权利还是义务；本片不把它写成少数民族承担义务。 |
| root-163 代表名额和产生办法由法律规定 | other/未标明，medium | 被动句是否应在actor_role填“立法机关”或保持未标明。 |
| root-168 年会频次与召集 | other/全国人民代表大会，medium | 单行复合规则还是拆成频次规则与召集程序。 |
| root-195 修宪提案与通过 | procedure/复合主体，medium | 是否强制拆成提案权、审议通过两条规范。 |
| root-197 常委会组成 | other/主干+成员条件，medium | 清单成员应拒绝、合并还是建立members字段。 |
| root-208/219 复合权力 | power/复合动作，medium | 是否强制一动作一实例。 |
| root-231 委员长会议 | duty/委员长会议，medium | actor_role采用会议体还是“委员长、副委员长、秘书长”。 |
| 第67条第（二十）项“戒严” | 按仓内1982年文本保留 | 后续修法文本更新属于文档版本治理，不在本片抽取裁决内。 |

## 六、100条逐条裁决

| # | norm_id | 条 | 裁决 | 置信度 | 修正后模态/主体/动作/阶段或确认、拒绝理由 |
|---:|---|---:|---|---|---|
| 1 | `constitution-1982-a47-p0-root-141` | 47 | corrected | high | duty / 国家 / 对于从事教育、科学、技术、文学、艺术和其他文化事业的公民的有益于人民的创造性工作，给以鼓励和帮助 / general |
| 2 | `constitution-1982-a48-p0-root-142` | 48 | corrected | high | right / 中华人民共和国妇女 / 在政治的、经济的、文化的、社会的和家庭的生活等各方面享有同男子平等的权利 / general |
| 3 | `constitution-1982-a48-p1-root-143` | 48 | corrected | high | duty / 国家 / 保护妇女的权利和利益；实行男女同工同酬；培养和选拔妇女干部 / general |
| 4 | `constitution-1982-a49-p0-root-144` | 49 | corrected | high | duty / 国家 / 保护婚姻、家庭、母亲和儿童 / general |
| 5 | `constitution-1982-a49-p1-root-145` | 49 | corrected | high | duty / 夫妻双方 / 实行计划生育 / general |
| 6 | `constitution-1982-a49-p2-root-146` | 49 | corrected | high | duty / 父母、成年子女 / 父母抚养教育未成年子女；成年子女赡养扶助父母 / general |
| 7 | `constitution-1982-a49-p3-root-147` | 49 | corrected | high | prohibition / 未标明 / 破坏婚姻自由 / general |
| 8 | `constitution-1982-a49-p3-root-148` | 49 | corrected | high | prohibition / 未标明 / 虐待老人、妇女和儿童 / general |
| 9 | `constitution-1982-a50-p0-root-149` | 50 | corrected | high | duty / 中华人民共和国 / 保护华侨的正当的权利和利益；保护归侨和侨眷的合法的权利和利益 / general |
| 10 | `constitution-1982-a51-p0-root-150` | 51 | corrected | high | prohibition / 公民 / 损害国家的、社会的、集体的利益和其他公民的合法的自由和权利 / general |
| 11 | `constitution-1982-a52-p0-root-151` | 52 | corrected | high | duty / 公民 / 维护国家统一和全国各民族团结 / general |
| 12 | `constitution-1982-a53-p0-root-152` | 53 | confirmed_correct | high | 确认：第53条“必须”义务、公民主体、六项完整动作及一般阶段均正确；引文准确，无需修正。 |
| 13 | `constitution-1982-a54-p0-root-153` | 54 | corrected | high | prohibition / 公民 / 有危害祖国的安全、荣誉和利益的行为 / general |
| 14 | `constitution-1982-a55-p0-root-154` | 55 | corrected | high | duty / 中华人民共和国每一个公民 / 保卫祖国、抵抗侵略 / general |
| 15 | `constitution-1982-a55-p1-root-155` | 55 | corrected | high | duty / 公民 / 服兵役和参加民兵组织 / general |
| 16 | `constitution-1982-a56-p0-root-156` | 56 | corrected | high | duty / 公民 / 纳税 / general |
| 17 | `constitution-1982-a57-p0-root-157` | 57 | corrected | high | other / 全国人民代表大会 / 是最高国家权力机关 / general |
| 18 | `constitution-1982-a57-p0-root-158` | 57 | corrected | high | other / 全国人民代表大会 / 以全国人民代表大会常务委员会为常设机关 / general |
| 19 | `constitution-1982-a58-p0-root-159` | 58 | corrected | high | power / 全国人民代表大会和全国人民代表大会常务委员会 / 行使国家立法权 / general |
| 20 | `constitution-1982-a59-p0-root-160` | 59 | corrected | high | other / 全国人民代表大会 / 由省、自治区、直辖市和军队选出的代表组成 / general |
| 21 | `constitution-1982-a59-p0-root-161` | 59 | corrected | medium | other / 各少数民族 / 有适当名额的代表 / general |
| 22 | `constitution-1982-a59-p1-root-162` | 59 | corrected | high | procedure / 全国人民代表大会常务委员会 / 主持全国人民代表大会代表的选举 / general |
| 23 | `constitution-1982-a59-p2-root-163` | 59 | corrected | medium | other / 未标明 / 由法律规定全国人民代表大会代表名额和代表产生办法 / general |
| 24 | `constitution-1982-a60-p0-root-164` | 60 | corrected | high | other / 全国人民代表大会 / 每届任期五年 / general |
| 25 | `constitution-1982-a60-p1-root-165` | 60 | corrected | high | duty / 全国人民代表大会常务委员会 / 完成下届全国人民代表大会代表的选举 / general |
| 26 | `constitution-1982-a60-p1-root-166` | 60 | corrected | high | permission / 全国人民代表大会常务委员会 / 推迟选举，延长本届全国人民代表大会的任期 / general |
| 27 | `constitution-1982-a60-p1-root-167` | 60 | corrected | high | duty / 全国人民代表大会常务委员会 / 完成下届全国人民代表大会代表的选举 / general |
| 28 | `constitution-1982-a61-p0-root-168` | 61 | corrected | medium | other / 全国人民代表大会 / 每年举行一次会议，由全国人民代表大会常务委员会召集 / general |
| 29 | `constitution-1982-a61-p0-root-169` | 61 | corrected | high | permission / 全国人民代表大会常务委员会 / 临时召集全国人民代表大会会议 / general |
| 30 | `constitution-1982-a61-p1-root-170` | 61 | corrected | high | procedure / 全国人民代表大会 / 选举主席团主持会议 / general |
| 31 | `constitution-1982-a62-p0-root-171` | 62 | rejected | high | 拒绝：“全国人民代表大会行使下列职权：”是纯职权清单引导句，本身无具体规范动作；由第172—188项承载，拒绝独立成例。 |
| 32 | `constitution-1982-a62-p1-一-172` | 62 | corrected | high | power / 全国人民代表大会 / 修改宪法 / general |
| 33 | `constitution-1982-a62-p2-二-173` | 62 | corrected | high | power / 全国人民代表大会 / 监督宪法的实施 / general |
| 34 | `constitution-1982-a62-p3-三-174` | 62 | corrected | high | power / 全国人民代表大会 / 制定和修改刑事、民事、国家机构的和其他的基本法律 / general |
| 35 | `constitution-1982-a62-p4-四-175` | 62 | corrected | high | power / 全国人民代表大会 / 选举中华人民共和国主席、副主席 / general |
| 36 | `constitution-1982-a62-p5-五-176` | 62 | corrected | high | power / 全国人民代表大会 / 决定国务院总理的人选 / general |
| 37 | `constitution-1982-a62-p5-五-177` | 62 | corrected | high | power / 全国人民代表大会 / 决定国务院副总理、国务委员、各部部长、各委员会主任、审计长、秘书长的人选 / general |
| 38 | `constitution-1982-a62-p6-六-178` | 62 | corrected | high | power / 全国人民代表大会 / 选举中央军事委员会主席 / general |
| 39 | `constitution-1982-a62-p6-六-179` | 62 | corrected | high | power / 全国人民代表大会 / 决定中央军事委员会其他组成人员的人选 / general |
| 40 | `constitution-1982-a62-p7-七-180` | 62 | corrected | high | power / 全国人民代表大会 / 选举最高人民法院院长 / general |
| 41 | `constitution-1982-a62-p8-八-181` | 62 | corrected | high | power / 全国人民代表大会 / 选举最高人民检察院检察长 / general |
| 42 | `constitution-1982-a62-p9-九-182` | 62 | corrected | high | power / 全国人民代表大会 / 审查和批准国民经济和社会发展计划和计划执行情况的报告 / decision |
| 43 | `constitution-1982-a62-p10-十-183` | 62 | corrected | high | power / 全国人民代表大会 / 审查和批准国家的预算和预算执行情况的报告 / decision |
| 44 | `constitution-1982-a62-p11-十一-184` | 62 | corrected | high | power / 全国人民代表大会 / 改变或者撤销全国人民代表大会常务委员会不适当的决定 / decision |
| 45 | `constitution-1982-a62-p12-十二-185` | 62 | corrected | high | power / 全国人民代表大会 / 批准省、自治区和直辖市的建置 / decision |
| 46 | `constitution-1982-a62-p13-十三-186` | 62 | corrected | high | power / 全国人民代表大会 / 决定特别行政区的设立及其制度 / decision |
| 47 | `constitution-1982-a62-p14-十四-187` | 62 | corrected | high | power / 全国人民代表大会 / 决定战争和和平的问题 / decision |
| 48 | `constitution-1982-a62-p15-十五-188` | 62 | corrected | high | power / 全国人民代表大会 / 行使应当由最高国家权力机关行使的其他职权 / general |
| 49 | `constitution-1982-a63-p0-root-189` | 63 | corrected | medium | power / 全国人民代表大会 / 罢免下列人员 / general |
| 50 | `constitution-1982-a63-p1-一-190` | 63 | rejected | high | 拒绝：仅为第63条罢免权的对象清单成员“中华人民共和国主席、副主席”，无独立行为；已并入root-189条件。 |
| 51 | `constitution-1982-a63-p2-二-191` | 63 | rejected | high | 拒绝：仅为罢免权对象清单成员，无独立行为；已并入root-189条件。 |
| 52 | `constitution-1982-a63-p3-三-192` | 63 | rejected | high | 拒绝：仅为罢免权对象清单成员，无独立行为；已并入root-189条件。 |
| 53 | `constitution-1982-a63-p4-四-193` | 63 | rejected | high | 拒绝：仅为罢免权对象清单成员，无独立行为；已并入root-189条件。 |
| 54 | `constitution-1982-a63-p5-五-194` | 63 | rejected | high | 拒绝：仅为罢免权对象清单成员，无独立行为；已并入root-189条件。 |
| 55 | `constitution-1982-a64-p0-root-195` | 64 | corrected | medium | procedure / 全国人民代表大会常务委员会、五分之一以上的全国人民代表大会代表、全国人民代表大会 / 提议修改宪法，并由全国人民代表大会以全体代表的三分之二以上的多数通过 / general |
| 56 | `constitution-1982-a64-p1-root-196` | 64 | corrected | high | procedure / 全国人民代表大会 / 以全体代表的过半数通过法律和其他议案 / general |
| 57 | `constitution-1982-a65-p0-root-197` | 65 | corrected | medium | other / 全国人民代表大会常务委员会 / 由下列人员组成 / general |
| 58 | `constitution-1982-a65-p1-root-198` | 65 | rejected | high | 拒绝：仅为第65条组成人员清单成员“委员长”，无独立规范谓语；已并入root-197条件。 |
| 59 | `constitution-1982-a65-p2-root-199` | 65 | rejected | high | 拒绝：仅为组成人员清单成员“副委员长若干人”，无独立规范谓语；已并入root-197条件。 |
| 60 | `constitution-1982-a65-p3-root-200` | 65 | rejected | high | 拒绝：仅为组成人员清单成员“秘书长”，无独立规范谓语；已并入root-197条件。 |
| 61 | `constitution-1982-a65-p4-root-201` | 65 | rejected | high | 拒绝：仅为组成人员清单成员“委员若干人”，无独立规范谓语；已并入root-197条件。 |
| 62 | `constitution-1982-a65-p5-root-202` | 65 | corrected | high | other / 全国人民代表大会常务委员会 / 组成人员中有适当名额的少数民族代表 / general |
| 63 | `constitution-1982-a65-p6-root-203` | 65 | corrected | high | power / 全国人民代表大会 / 选举并罢免全国人民代表大会常务委员会的组成人员 / general |
| 64 | `constitution-1982-a65-p7-root-204` | 65 | corrected | high | prohibition / 全国人民代表大会常务委员会的组成人员 / 担任国家行政机关、审判机关和检察机关的职务 / general |
| 65 | `constitution-1982-a66-p0-root-205` | 66 | corrected | high | other / 全国人民代表大会常务委员会 / 每届任期同全国人民代表大会每届任期相同 / general |
| 66 | `constitution-1982-a66-p1-root-206` | 66 | corrected | high | prohibition / 委员长、副委员长 / 连续任职超过两届 / general |
| 67 | `constitution-1982-a67-p0-root-207` | 67 | rejected | high | 拒绝：“全国人民代表大会常务委员会行使下列职权：”是纯职权清单引导句，本身无具体动作；由第208—228项承载，拒绝独立成例。 |
| 68 | `constitution-1982-a67-p1-一-208` | 67 | corrected | medium | power / 全国人民代表大会常务委员会 / 解释宪法，监督宪法的实施 / general |
| 69 | `constitution-1982-a67-p2-二-209` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 制定和修改其他法律 / general |
| 70 | `constitution-1982-a67-p3-三-210` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 对全国人民代表大会制定的法律进行部分补充和修改 / general |
| 71 | `constitution-1982-a67-p4-四-211` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 解释法律 / general |
| 72 | `constitution-1982-a67-p5-五-212` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 审查和批准国民经济和社会发展计划、国家预算在执行过程中所必须作的部分调整方案 / decision |
| 73 | `constitution-1982-a67-p6-六-213` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 监督国务院、中央军事委员会、最高人民法院和最高人民检察院的工作 / execution |
| 74 | `constitution-1982-a67-p7-七-214` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 撤销国务院制定的同宪法、法律相抵触的行政法规、决定和命令 / decision |
| 75 | `constitution-1982-a67-p8-八-215` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 撤销省、自治区、直辖市国家权力机关制定的同宪法、法律和行政法规相抵触的地方性法规和决议 / decision |
| 76 | `constitution-1982-a67-p9-九-216` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定部长、委员会主任、审计长、秘书长的人选 / general |
| 77 | `constitution-1982-a67-p10-十-217` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定中央军事委员会其他组成人员的人选 / general |
| 78 | `constitution-1982-a67-p11-十一-218` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 任免最高人民法院副院长、审判员、审判委员会委员和军事法院院长 / general |
| 79 | `constitution-1982-a67-p12-十二-219` | 67 | corrected | medium | power / 全国人民代表大会常务委员会 / 任免最高人民检察院副检察长、检察员、检察委员会委员和军事检察院检察长，并批准省、自治区、直辖市的人民检察院检察长的任免 / general |
| 80 | `constitution-1982-a67-p13-十三-220` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定驻外全权代表的任免 / general |
| 81 | `constitution-1982-a67-p14-十四-221` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定同外国缔结的条约和重要协定的批准和废除 / general |
| 82 | `constitution-1982-a67-p15-十五-222` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 规定军人和外交人员的衔级制度和其他专门衔级制度 / general |
| 83 | `constitution-1982-a67-p16-十六-223` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 规定和决定授予国家的勋章和荣誉称号 / general |
| 84 | `constitution-1982-a67-p17-十七-224` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定特赦 / general |
| 85 | `constitution-1982-a67-p18-十八-225` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定战争状态的宣布 / decision |
| 86 | `constitution-1982-a67-p19-十九-226` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定全国总动员或者局部动员 / decision |
| 87 | `constitution-1982-a67-p20-二十-227` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 决定全国或者个别省、自治区、直辖市的戒严 / decision |
| 88 | `constitution-1982-a67-p21-二十一-228` | 67 | corrected | high | power / 全国人民代表大会常务委员会 / 行使全国人民代表大会授予的其他职权 / general |
| 89 | `constitution-1982-a68-p0-root-229` | 68 | corrected | high | duty / 全国人民代表大会常务委员会委员长 / 主持全国人民代表大会常务委员会的工作，召集全国人民代表大会常务委员会会议 / general |
| 90 | `constitution-1982-a68-p0-root-230` | 68 | corrected | high | duty / 副委员长、秘书长 / 协助委员长工作 / general |
| 91 | `constitution-1982-a68-p1-root-231` | 68 | corrected | medium | duty / 委员长会议 / 处理全国人民代表大会常务委员会的重要日常工作 / general |
| 92 | `constitution-1982-a69-p0-root-232` | 69 | corrected | high | duty / 全国人民代表大会常务委员会 / 对全国人民代表大会负责并报告工作 / general |
| 93 | `constitution-1982-a70-p0-root-233` | 70 | corrected | high | duty / 全国人民代表大会 / 设立民族委员会、法律委员会、财政经济委员会、教育科学文化卫生委员会、外事委员会、华侨委员会和其他需要设立的专门委员会 / general |
| 94 | `constitution-1982-a70-p0-root-234` | 70 | corrected | high | other / 各专门委员会 / 受全国人民代表大会常务委员会的领导 / general |
| 95 | `constitution-1982-a70-p1-root-235` | 70 | corrected | high | duty / 各专门委员会 / 研究、审议和拟订有关议案 / general |
| 96 | `constitution-1982-a71-p0-root-236` | 71 | confirmed_correct | high | 确认：第71条第一款权限主体、两项完整动作、“认为必要”条件及investigation阶段均正确；引文准确。 |
| 97 | `constitution-1982-a71-p1-root-237` | 71 | corrected | high | duty / 一切有关的国家机关、社会团体和公民 / 向调查委员会提供必要的材料 / investigation |
| 98 | `constitution-1982-a72-p0-root-238` | 72 | corrected | high | right / 全国人民代表大会代表和全国人民代表大会常务委员会组成人员 / 依照法律规定的程序分别提出属于全国人民代表大会和全国人民代表大会常务委员会职权范围内的议案 / general |
| 99 | `constitution-1982-a73-p0-root-239` | 73 | corrected | high | right / 全国人民代表大会代表和全国人民代表大会常务委员会组成人员 / 依照法律规定的程序提出对国务院或者国务院各部、各委员会的质询案 / general |
| 100 | `constitution-1982-a73-p0-root-240` | 73 | corrected | high | duty / 受质询的机关 / 负责答复 / general |

## 七、校验与限制

- JSONL共100行，norm_id顺序与输入完全一致且100%唯一；每条均含 norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected行的template与applicability成对且字段完整，actor_role、stage、priority一致；confirmed_correct与rejected行的修正模板、适用性、引文均为null。
- 所有corrected_quote均为null，因为原引文100/100准确；本片无表格，无需恢复skipped_fragments。
- 本轮只复核分配切片，不推断全库错误率；未修改 inventory、黄金集、源码、normalized原文或Lean文件。完整机器可读修正见 [norm-c094.jsonl](<reviews/round2/norm-review/results/norm-c094.jsonl>)。
