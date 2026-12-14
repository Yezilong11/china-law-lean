# 公司法规范实例复核：norm-c079

## 一、范围与依据

- 复核对象：[norm-c079.jsonl](<reviews/round2/norm-review/slices-compact/norm-c079.jsonl>) 全部 **100** 个实例，均为《中华人民共和国公司法》（`company-law-2018`，2018-10-26 公布并施行，仓内标记“已修改”）第71—95条，实例尾号277—376。
- 逐条比对：[company-law-2018.json](<data/normalized/company-law-2018.json>) 对应条文全文、[inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template/applicability/span/inherited_from/table，以及 [major-defects.md](<reviews/legal-experts/major-defects.md>)/[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。
- 同条文交叉核对：仓内已有2013年公司法第71—95条复核（[norm-c071.md](<reviews/round2/norm-review/results/norm-c071.md>)、[norm-c072.md](<reviews/round2/norm-review/results/norm-c072.md>)）。程序比对确认两版 normalized 第71—95条全文完全一致；本稿仅将其作为语义复核线索，所有文档标识、范围、继承引用和官方URL均按2018年实例重新校验。
- 引文与跨度：**100/100** 输入引文与 normalized 条文及 inventory `span.quote` 逐字一致，偏移切片无 mismatch；4条因合并清单/但书而扩展 `corrected_quote`，扩展引文亦为对应条文连续子串。
- 区域与表格：100条均为 `region=main`、`table={}`。当前 inventory 的 `company-law-2018.skipped_fragments=[]`；专家报告统计的该公司法5个历史表号误隔离不在本片第71—95条，本片无碎片恢复或表格元数据问题。
- 官方法源：[国家法律法规数据库《中华人民共和国公司法》（2018）](https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1cc98ad81134)。本报告按仓内官方快照复核历史版本，不用2023年新法内容回填。
- 本轮只写入本目录的 [norm-c079.jsonl](<reviews/round2/norm-review/results/norm-c079.jsonl>) 与 [norm-c079.md](<reviews/round2/norm-review/results/norm-c079.md>)，未修改 inventory、黄金集、源码或 normalized 原文。

## 二、结论汇总

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 88 |
| rejected | 12 |
| needs_legal_review | 0 |
| **合计** | **100** |

| confidence | 数量 |
|---|---:|
| high | 95 |
| medium | 5 |
| low | 0 |

88个 corrected 实例的字段修正分布（同一实例可涉及多个字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 48 |
| actor_role | 85 |
| action_key | 71 |
| stage | 23 |
| conditions | 81 |
| exceptions | 5 |
| time_scope | 13 |
| inherited_from | 51 |
| consequence | 8 |
| priority | 0 |
| quote | 4 |
| table | 0 |

## 三、主要问题与处理

1. **主体错标是首要问题（85条）**：公司泛称替换了股东、发起人、董事会、创立大会、人民法院、银行等真实主体；第76条第（三）项还把“法律”这一法源当主体。定义条款的 actor_role 则按被定义术语记录。
2. **模态与规范类型重分层（48条）**：优先购买权、回购请求权、诉讼权、继承权等按 right/permission 处理；创立大会职权按 power；注册资本、组成、拟制放弃按 effect；违约责任与连带责任按 liability；转让、通知、登记、表决程序按 procedure/duty。
3. **条件不再自指或保留“下列”残片（81条）**：第74条三项或选触发情形合并入 root-283；第76条六项设立条件合并入 root-290；第81、86、92、94条清单成员继承条首义务；“下列”不再作为实质条件。
4. **例外归位（5条）**：第71条第4款、第75条章程例外、第80条第3款、第84条但书并入主规范 exceptions；第91条三项“除……外”事由从正向条件移入 exceptions。主禁止规范不因带有例外而改标 exception 优先级。
5. **时限补全起算点（13条）**：如“自人民法院通知之日起二十日”“自股东会决议通过之日起九十日内；六十日为协商期限”“创立大会结束后三十日内”等，避免只保留裸期间。
6. **继承链清理（51条）**：列表项直接继承条首，不再串接上一列表项；删除自引用和无关继承。55条 corrected 的 `corrected_inherited_from` 非空，所有引用均存在于 inventory。
7. **阶段纠偏（23条）**：股权转让、出资履行、缴款等多归 execution；创立大会通知为 service，会议举行、职权与表决为 decision；回购诉讼为 review；组织法内容、设立条件和责任规则为 general。
8. **拆分、合并与拒绝**：共拒绝12条。第74条三项、第76条六项为同一主规范的条件成员，分别并入 root-283/290；第75条但书并入 root-288；第84条但书并入 root-326；第90条 root-354 是从“不可抗力”误抽的同 span 禁止残片，拒绝并保留 root-355。第83条 root-325、第85条 root-329 的复合义务及第86条 root-337 嵌入的撤回权限，已在 evidence 标明后续工程拆分方向；第94条三项责任保留不同触发条件和对象，未合并成单一粗粒度责任模板。
9. **引文与表格**：原引文100/100准确；仅4条因合并而扩展引文。无表格错误，无需恢复 skipped_fragments。

## 四、逐条复核

| # | norm_id | 判定 | 纠正后模态 / 主体 / 动作 / 阶段 | 置信度 | 证据与理由 |
|---:|---|---|---|---:|---|
| 1 | `company-law-2018-a71-p2-root-277` | corrected | procedure / 两个以上股东 / 协商不成时，按照转让时各自的出资比例行使优先购买权 / execution | high | 第71条第三款末句是协商不成时的比例行使程序；主体为两个以上股东，条件只保留协商不成，继承275/276。 |
| 2 | `company-law-2018-a71-p3-root-278` | corrected | procedure / 有限责任公司股东 / 适用公司章程对股权转让的另行规定 / execution | high | 第71条第四款是全条适用的章程例外，不是股东的一般other动作；完整但书进入exceptions并保持exception优先级。 |
| 3 | `company-law-2018-a72-p0-root-279` | corrected | duty / 人民法院 / 依照法律规定的强制执行程序转让股东股权时，通知公司及全体股东 / service | high | 第72条首句主体是人民法院，通知是义务；其他股东优先购买权是随通知发生的法律效果，转入consequence，不再混入动作。 |
| 4 | `company-law-2018-a72-p0-root-280` | corrected | effect / 其他股东 / 不行使优先购买权 / execution | high | 第72条第二句是其他股东逾期不行权的拟制放弃效果，主体不是人民法院；期限单列，继承279的通知语境。 |
| 5 | `company-law-2018-a73-p0-root-281` | corrected | duty / 公司 / 注销原股东的出资证明书，向新股东签发出资证明书，并相应修改公司章程和股东名册中有关股东及其出资额的记载 / execution | high | 第73条首句是公司股权变更后的登记更新义务；条件删除主语残留，阶段由一般改为执行。 |
| 6 | `company-law-2018-a73-p0-root-282` | corrected | procedure / 公司 / 对股权转让后的该项章程修改不再提交股东会表决 / decision | high | 第73条第二句是股权转让后章程修改免于股东会表决的程序例外；动作完整保留‘不需再表决’，继承281。 |
| 7 | `company-law-2018-a74-p0-root-283` | corrected | permission / 对股东会该项决议投反对票的股东 / 请求公司按照合理的价格收购其股权 / execution | high | 第74条主干是异议股东回购请求权，原‘未标明’错误；三项触发情形为或选关系，合并为一个保留‘有下列情形之一’的完整条件，扩展引文覆盖完整清单。 |
| 8 | `company-law-2018-a74-p1-一-284` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第74条第（一）项只是回购请求权的触发情形，不是独立行为规范；已并入283的条件并扩展其引文。 并入 company-law-2018-a74-p0-root-283，不保留为独立规范实例。 |
| 9 | `company-law-2018-a74-p2-二-285` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第74条第（二）项只是回购请求权的触发情形，不是独立行为规范；已并入283的条件并扩展其引文。 并入 company-law-2018-a74-p0-root-283，不保留为独立规范实例。 |
| 10 | `company-law-2018-a74-p3-三-286` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第74条第（三）项只是回购请求权的触发情形，不是独立行为规范；已并入283的条件并扩展其引文。 并入 company-law-2018-a74-p0-root-283，不保留为独立规范实例。 |
| 11 | `company-law-2018-a74-p4-root-287` | corrected | permission / 股东 / 自股东会会议决议通过之日起九十日内向人民法院提起诉讼 / review | high | 第74条末段是股东诉权，主体不是公司；六十日协商期和九十日起诉期分别表达，并继承283的异议股东回购语境。 |
| 12 | `company-law-2018-a75-p0-root-288` | corrected | permission / 合法继承人 / 继承股东资格 / execution | high | 第75条是合法继承人的股东资格继承权；原‘未标明’错误。章程另有规定的但书并入exceptions，扩展引文覆盖完整条文。 |
| 13 | `company-law-2018-a75-p0-root-289` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第75条但书只是继承权的例外，不是独立other规范；已并入288的exceptions并扩展其引文。 并入 company-law-2018-a75-p0-root-288，不保留为独立规范实例。 |
| 14 | `company-law-2018-a76-p0-root-290` | corrected | duty / 发起人 / 具备设立股份有限公司的法定条件 / general | high | 第76条主干是设立股份有限公司的法定条件义务，主体为发起人；六项条件全部并入conditions，扩展引文覆盖完整清单。 |
| 15 | `company-law-2018-a76-p1-一-291` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第76条第（一）项只是设立条件之一，不是独立规范；已并入290的conditions并扩展其引文。 并入 company-law-2018-a76-p0-root-290，不保留为独立规范实例。 |
| 16 | `company-law-2018-a76-p2-二-292` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第76条第（二）项只是设立条件之一，不是独立规范；已并入290的conditions并扩展其引文。 并入 company-law-2018-a76-p0-root-290，不保留为独立规范实例。 |
| 17 | `company-law-2018-a76-p3-三-293` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第76条第（三）项只是设立条件之一，‘法律’是法源而非主体；已并入290的conditions并扩展其引文。 并入 company-law-2018-a76-p0-root-290，不保留为独立规范实例。 |
| 18 | `company-law-2018-a76-p4-四-294` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第76条第（四）项只是设立条件之一，不是独立规范；已并入290的conditions并扩展其引文。 并入 company-law-2018-a76-p0-root-290，不保留为独立规范实例。 |
| 19 | `company-law-2018-a76-p5-五-295` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第76条第（五）项只是设立条件之一，不是独立规范；已并入290的conditions并扩展其引文。 并入 company-law-2018-a76-p0-root-290，不保留为独立规范实例。 |
| 20 | `company-law-2018-a76-p6-六-296` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第76条第（六）项只是设立条件之一，不是独立规范；已并入290的conditions并扩展其引文。 并入 company-law-2018-a76-p0-root-290，不保留为独立规范实例。 |
| 21 | `company-law-2018-a77-p0-root-297` | corrected | permission / 发起人 / 采取发起设立或者募集设立的方式 / general | high | 第77条首句是发起人选择设立方式的权限，不是公司本身的行为；条件保留设立股份有限公司场景。 |
| 22 | `company-law-2018-a77-p1-root-298` | corrected | definition / 发起设立 / 由发起人认购公司应发行的全部股份而设立公司 / general | high | 第77条第二款是‘发起设立’定义，actor应为被定义术语；删除整句重复条件。 |
| 23 | `company-law-2018-a77-p2-root-299` | corrected | definition / 募集设立 / 由发起人认购公司应发行股份的一部分，其余股份向社会公开募集或者向特定对象募集而设立公司 / general | high | 第77条第三款是‘募集设立’定义，actor应为被定义术语；删除整句重复条件。 |
| 24 | `company-law-2018-a78-p0-root-300` | corrected | duty / 发起人 / 发起人为二人以上二百人以下 / general | high | 第78条首段是发起人人数要求，主体为发起人；原动作在‘其中’处截断，补全数量范围并保留设立场景。 |
| 25 | `company-law-2018-a78-p0-root-301` | corrected | duty / 发起人 / 半数以上的发起人在中国境内有住所 / general | high | 第78条同句后段是发起人住所条件义务，与300的人数要求拆分别保留；继承300的设立语境。 |
| 26 | `company-law-2018-a79-p0-root-302` | corrected | duty / 股份有限公司发起人 / 承担公司筹办事务 / general | high | 第79条首句是发起人承担筹办事务的义务，不是泛称other；删除条号。 |
| 27 | `company-law-2018-a79-p1-root-303` | corrected | duty / 发起人 / 签订发起人协议，明确各自在公司设立过程中的权利和义务 / general | high | 第79条第二款主体是发起人，不是公司；保留签订协议及明确权义两项内容，继承302。 |
| 28 | `company-law-2018-a80-p0-root-304` | corrected | effect / 股份有限公司 / 采取发起设立方式设立时，注册资本为在公司登记机关登记的全体发起人认购的股本总额 / general | high | 第80条首句是发起设立时注册资本的法律效果，不是程序动作；条件删除整句重复，保留设立方式。 |
| 29 | `company-law-2018-a80-p0-root-305` | corrected | prohibition / 股份有限公司 / 向他人募集股份 / general | high | 第80条第二句禁止在发起人认购股份缴足前对外募集，主体明确为股份有限公司；保留禁止及缴足前条件，继承304。 |
| 30 | `company-law-2018-a80-p1-root-306` | corrected | effect / 股份有限公司 / 采取募集方式设立时，注册资本为在公司登记机关登记的实收股本总额 / general | high | 第80条第二款是募集设立时注册资本的法律效果；条件删除整句重复，保留募集设立方式。 |
| 31 | `company-law-2018-a80-p2-root-307` | corrected | procedure / 股份有限公司 / 注册资本实缴、注册资本最低限额适用法律、行政法规以及国务院决定的另行规定 / general | high | 第80条第三款是法源性例外，actor‘法律’错误；完整但书进入exceptions并保持exception优先级，继承304/306的资本金语境。 |
| 32 | `company-law-2018-a81-p0-root-308` | corrected | duty / 股份有限公司 / 在公司章程中载明法定事项 / general | high | 第81条主干是股份有限公司章程记载义务；‘下列’不是有效条件，各项内容由309—317分别继承本条承载。 |
| 33 | `company-law-2018-a81-p1-一-309` | corrected | duty / 股份有限公司 / 在公司章程中载明公司名称和住所 / general | high | 第81条第（一）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 34 | `company-law-2018-a81-p2-二-310` | corrected | duty / 股份有限公司 / 在公司章程中载明公司经营范围 / general | high | 第81条第（二）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 35 | `company-law-2018-a81-p3-三-311` | corrected | duty / 股份有限公司 / 在公司章程中载明公司设立方式 / general | high | 第81条第（三）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 36 | `company-law-2018-a81-p4-四-312` | corrected | duty / 股份有限公司 / 在公司章程中载明公司股份总数、每股金额和注册资本 / general | high | 第81条第（四）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 37 | `company-law-2018-a81-p5-五-313` | corrected | duty / 股份有限公司 / 在公司章程中载明发起人的姓名或者名称、认购的股份数、出资方式和出资时间 / general | high | 第81条第（五）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 38 | `company-law-2018-a81-p6-六-314` | corrected | duty / 股份有限公司 / 在公司章程中载明董事会的组成、职权和议事规则 / general | high | 第81条第（六）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 39 | `company-law-2018-a81-p7-七-315` | corrected | duty / 股份有限公司 / 在公司章程中载明公司法定代表人 / general | high | 第81条第（七）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 40 | `company-law-2018-a81-p8-八-316` | corrected | duty / 股份有限公司 / 在公司章程中载明监事会的组成、职权和议事规则 / general | high | 第81条第（八）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 41 | `company-law-2018-a81-p9-九-317` | corrected | duty / 股份有限公司 / 在公司章程中载明公司利润分配办法 / general | high | 第81条第（九）项是章程应载明的独立内容义务，不是定义或公司身份条件；补全‘载明’动作、删除序号/整句重复条件，并继承条干308。 |
| 42 | `company-law-2018-a81-p10-十-318` | corrected | duty / 股份有限公司 / 章程载明公司的解散事由与清算办法 / general | high | 第81条第（十）项是章程法定记载事项，不是独立的other规则；删除项号后应继承条首root-308的载明义务，阶段为一般组织法而非解散清算本身。 |
| 43 | `company-law-2018-a81-p11-十一-319` | corrected | duty / 股份有限公司 / 章程载明公司的通知和公告办法 / general | high | 第81条第（十一）项规定章程应记载通知和公告办法，属于章程内容义务；此处尚未实际实施通知或公告，stage不应为service。 |
| 44 | `company-law-2018-a81-p12-十二-320` | corrected | duty / 股份有限公司 / 章程载明股东大会会议认为需要规定的其他事项 / general | high | 第81条第（十二）项仍是章程法定记载事项的兜底项，应继承条首义务并删除项号；股东大会会议认为需要规定是内容限定，不产生service阶段。 |
| 45 | `company-law-2018-a82-p0-root-321` | corrected | other / 发起人 / 出资方式适用本法第二十七条的规定 / general | high | 第82条是出资方式规范的转致适用规则，不是由未标明主体承担的程序义务；actor应落到发起人，动作去除条号，整句不应重复作为条件。 |
| 46 | `company-law-2018-a83-p0-root-322` | corrected | duty / 发起人 / 书面认足公司章程规定其认购的股份并按照公司章程规定缴纳出资 / execution | high | 第83条首句义务主体明示为发起人，不是公司；条件应只保留发起设立方式，认足与缴纳两项动作完整。 |
| 47 | `company-law-2018-a83-p0-root-323` | corrected | duty / 以非货币财产出资的发起人 / 依法办理其财产权的转移手续 / execution | high | 第83条第二句承接发起人出资语境，主体应为以非货币财产出资的发起人；非货币出资是适用条件，转移手续义务完整。 |
| 48 | `company-law-2018-a83-p1-root-324` | corrected | liability / 不依照前款规定缴纳出资的发起人 / 按照发起人协议承担违约责任 / execution | high | 第83条第二款是未缴纳出资发起人的违约责任，不是公司责任；触发行为、责任主体和后果应分别表示，并继承首款出资义务语境。 |
| 49 | `company-law-2018-a83-p2-root-325` | corrected | duty / 发起人、董事会 / 选举董事会和监事会并由董事会向公司登记机关报送公司章程以及法律、行政法规规定的其他文件申请设立登记 / execution | medium | 第83条第三款包含两项连续义务：发起人选举董事会、监事会，董事会报送文件申请设立登记。单行以复合主体/动作承载，后续应拆成两个duty实例；原公司主体和条件正确但动作主体混淆。 |
| 50 | `company-law-2018-a84-p0-root-326` | corrected | prohibition / 发起人 / 认购的股份少于公司股份总数的百分之三十五 / general | high | 第84条主干是发起人认购比例禁止；主体不是公司。同条但书没有独立行为，应并入本行exceptions并扩展引文，root-327随之拒绝。 |
| 51 | `company-law-2018-a84-p0-root-327` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第84条“但是，法律、行政法规另有规定的，从其规定”是纯但书，没有独立主体或行为；已并入root-326的exceptions，不应以actor=法律独立成例。 |
| 52 | `company-law-2018-a85-p0-root-328` | corrected | duty / 发起人 / 公告招股说明书并制作认股书 / general | high | 第85条首句主体明示为发起人，原未标明遗漏主体；公开募集股份是适用条件，公告与制作两项义务完整。 |
| 53 | `company-law-2018-a85-p0-root-329` | corrected | duty / 发起人、认股人 / 认股书载明本法第八十六条所列事项并由认股人填写认购股数、金额、住所并签名、盖章 / general | medium | 第85条第二句复合了发起人/发行人的认股书内容义务与认股人填写、签名、盖章义务；单行暂保留复合动作，后续宜拆为两个duty，并继承公开募集语境。 |
| 54 | `company-law-2018-a85-p0-root-330` | corrected | duty / 认股人 / 按照所认购股数缴纳股款 / execution | high | 第85条末句是认股人缴纳股款的给付义务，不是无主体的程序片段；主体应补为认股人，并继承公开募集股份语境。 |
| 55 | `company-law-2018-a86-p0-root-331` | corrected | duty / 发起人 / 招股说明书附有发起人制订的公司章程并载明下列事项 / general | high | 第86条条首主体由第85条公开募集股份的发起人语境确定；“下列”是列表引导，不是实质条件。各记载事项由后续实例继承本条。 |
| 56 | `company-law-2018-a86-p1-一-332` | corrected | duty / 发起人 / 招股说明书载明发起人认购的股份数 / general | high | 第86条第（一）项是招股说明书必备内容，不是other；删除项号后继承条首root-331的披露义务，主体为发起人。 |
| 57 | `company-law-2018-a86-p2-二-333` | corrected | duty / 发起人 / 招股说明书载明每股的票面金额和发行价格 / general | high | 第86条第（二）项应继承条首披露义务，而不是继承上一列表项；动作补全招股说明书和记载事项，主体为发起人。 |
| 58 | `company-law-2018-a86-p3-三-334` | corrected | duty / 发起人 / 招股说明书载明无记名股票的发行总数 / general | high | 第86条第（三）项是必备披露内容；原other、未标明主体及串接上一项的继承均不正确，应直接继承root-331。 |
| 59 | `company-law-2018-a86-p4-四-335` | corrected | duty / 发起人 / 招股说明书载明募集资金的用途 / general | high | 第86条第（四）项规定募集资金用途的强制披露；不是孤立other，主体为发起人，继承条首而非第（三）项。 |
| 60 | `company-law-2018-a86-p5-五-336` | corrected | duty / 发起人 / 招股说明书载明认股人的权利、义务 / general | high | 第86条第（五）项是披露认股人权利义务的义务；原动作只有项号和内容残片，应补全披露动作并直接继承条首。 |
| 61 | `company-law-2018-a86-p6-六-337` | corrected | duty / 发起人 / 招股说明书载明本次募股的起止期限及逾期未募足时认股人可以撤回所认股份的说明 / general | medium | 第86条第（六）项在条首披露义务下首先是一项强制说明义务，不能把“撤回所认股份的说明”抽成认股人权限；其中嵌入的逾期未募足撤回权限另应拆为认股人permission实例。 |
| 62 | `company-law-2018-a87-p0-root-338` | corrected | duty / 发起人 / 由依法设立的证券公司承销并签订承销协议 / general | high | 第87条主体是向社会公开募集股份的发起人，不是未标明；证券公司是承销对象/履行辅助者，条件应保留公开募集。 |
| 63 | `company-law-2018-a88-p0-root-339` | corrected | duty / 发起人 / 同银行签订代收股款协议 / general | high | 第88条首句主体明示为发起人，原未标明不正确；公开募集是适用条件，签订代收股款协议义务完整。 |
| 64 | `company-law-2018-a88-p1-root-340` | corrected | duty / 代收股款的银行 / 按照协议代收和保存股款向缴纳股款的认股人出具收款单据并向有关部门出具收款证明 / execution | high | 第88条第二款主体明确为代收股款的银行，原“代收股款的银行”不是条件而是主体；三项义务完整，conditions应清空。 |
| 65 | `company-law-2018-a89-p0-root-341` | corrected | duty / 发起人 / 经依法设立的验资机构验资并出具证明 / general | medium | 第89条首句省略主语，按募集设立语境及同条后句发起人义务补足为发起人；验资机构是验资履行者，不是义务主体。 |
| 66 | `company-law-2018-a89-p0-root-342` | corrected | duty / 发起人 / 自股款缴足之日起三十日内主持召开公司创立大会 / general | high | 第89条第二句主体明示为发起人，原未标明遗漏；time_scope应保留“自股款缴足之日起”的起算点，条件可继承股款缴足语境。 |
| 67 | `company-law-2018-a89-p0-root-343` | corrected | effect / 创立大会 / 由发起人、认股人组成 / general | high | 第89条第三句规定创立大会的法定组成，是组织法效果而非other；主体应为创立大会，原“发行股份的股款缴足后”不是本句独立条件。 |
| 68 | `company-law-2018-a89-p1-root-344` | corrected | permission / 认股人 / 按照所缴股款并加算银行同期存款利息要求发起人返还 / general | high | 第89条第二款主体明示为认股人；两项“或者”连接的是择一触发条件，应分别保留，不能把认股人混在条件末尾。 |
| 69 | `company-law-2018-a90-p0-root-345` | corrected | duty / 发起人 / 在创立大会召开十五日前将会议日期通知各认股人或者予以公告 / service | high | 第90条首句主体明示为发起人，原未标明遗漏；通知与公告是择一履行方式，time_scope应保留会议召开起算点。 |
| 70 | `company-law-2018-a90-p0-root-346` | corrected | procedure / 创立大会 / 在代表股份总数过半数的发起人、认股人出席时举行 / decision | high | 第90条第二句是创立大会举行的程序要件，不是other；主体为创立大会，过半数为出席条件，整句不应同时作为动作和条件。 |
| 71 | `company-law-2018-a90-p1-root-347` | corrected | power / 创立大会 / 行使下列职权 / decision | high | 第90条第二款是创立大会的职权配置，应标power而非other；主体明确为创立大会，“下列”只是列表引导，应清空条件。 |
| 72 | `company-law-2018-a90-p2-一-348` | corrected | power / 创立大会 / 审议发起人关于公司筹办情况的报告 / decision | high | 第90条第（一）项是创立大会审议职权，不是公司的一般other；删除项号并直接继承职权条首root-347。 |
| 73 | `company-law-2018-a90-p3-二-349` | corrected | power / 创立大会 / 通过公司章程 / decision | high | 第90条第（二）项是创立大会通过章程的职权；原“下列”不是实质条件，应直接继承职权条首。 |
| 74 | `company-law-2018-a90-p4-三-350` | corrected | power / 创立大会 / 选举董事会成员 / decision | high | 第90条第（三）项为创立大会选举董事会成员的职权；主体不是公司，动作去除项号并继承条首。 |
| 75 | `company-law-2018-a90-p5-四-351` | corrected | power / 创立大会 / 选举监事会成员 / decision | high | 第90条第（四）项为创立大会选举监事会成员的职权；应删除项号、补全主体并直接继承条首。 |
| 76 | `company-law-2018-a90-p6-五-352` | corrected | power / 创立大会 / 对公司的设立费用进行审核 / decision | high | 第90条第（五）项是创立大会审核设立费用的职权，不是独立other；整句内容不应重复作为条件。 |
| 77 | `company-law-2018-a90-p7-六-353` | corrected | power / 创立大会 / 对发起人用于抵作股款的财产的作价进行审核 / decision | high | 第90条第（六）项为创立大会审核抵作股款财产作价的职权；主体应为创立大会，动作保留完整审核对象并继承条首。 |
| 78 | `company-law-2018-a90-p8-七-354` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | 第90条第（七）项文本是“可以作出不设立公司的决议”，原root-354却从条件“不可抗力”抽出prohibition残片；它与root-355同span重复，应拒绝，保留root-355并修正为权限。 |
| 79 | `company-law-2018-a90-p8-七-355` | corrected | power / 创立大会 / 作出不设立公司的决议 / decision | high | 第90条第（七）项是创立大会在特定重大变化下作出不设立决议的职权；原“下列”条件错误，应保留不可抗力或经营条件重大变化且直接影响设立这一触发条件。 |
| 80 | `company-law-2018-a90-p9-root-356` | corrected | procedure / 创立大会 / 对前款所列事项作出决议经出席会议的认股人所持表决权过半数通过 / decision | high | 第90条末款是决议通过程序，不是公司duty；主体为创立大会，stage应为decision，并继承前款职权语境。 |
| 81 | `company-law-2018-a91-p0-root-357` | corrected | prohibition / 发起人、认股人 / 抽回其股本 / general | high | 第91条禁止主体是发起人、认股人，不是公司；三项“除……外”事由应进入exceptions，不得混在正向条件中，阶段应为general。 |
| 82 | `company-law-2018-a92-p0-root-358` | corrected | procedure / 董事会 / 于创立大会结束后三十日内向公司登记机关报送下列文件申请设立登记 / general | high | 第92条条首主体明示为董事会，不是公司；动作应去除条号并保留报送对象和申请设立登记目的，time_scope保留起算点。 |
| 83 | `company-law-2018-a92-p1-一-359` | corrected | procedure / 董事会 / 向公司登记机关报送公司登记申请书 / general | high | 第92条第（一）项是设立登记应报送文件，不是孤立procedure残片；主体为董事会，继承条首并补全报送动作。 |
| 84 | `company-law-2018-a92-p2-二-360` | corrected | procedure / 董事会 / 向公司登记机关报送创立大会的会议记录 / general | high | 第92条第（二）项为应报送的会议记录；原other和整句条件均不准确，应继承条首报送义务。 |
| 85 | `company-law-2018-a92-p3-三-361` | corrected | procedure / 董事会 / 向公司登记机关报送公司章程 / general | high | 第92条第（三）项是应报送的公司章程；动作补全报送行为并继承条首，主体不是泛称公司。 |
| 86 | `company-law-2018-a92-p4-四-362` | corrected | procedure / 董事会 / 向公司登记机关报送验资证明 / general | high | 第92条第（四）项为应报送的验资证明；应作为条首报送程序的组成实例，删除“下列”占位条件。 |
| 87 | `company-law-2018-a92-p5-五-363` | corrected | procedure / 董事会 / 向公司登记机关报送法定代表人、董事、监事的任职文件及其身份证明 / general | high | 第92条第（五）项是任职文件及身份证明的报送要求；主体为董事会，文件清单不是条件，应继承条首。 |
| 88 | `company-law-2018-a92-p6-六-364` | corrected | procedure / 董事会 / 向公司登记机关报送发起人的法人资格证明或者自然人身份证明 / general | high | 第92条第（六）项的原actor=法人错误把文件证明对象当作义务主体；义务主体是董事会，应继承条首报送程序。 |
| 89 | `company-law-2018-a92-p7-七-365` | corrected | procedure / 董事会 / 向公司登记机关报送公司住所证明 / general | high | 第92条第（七）项为公司住所证明的报送要求；不是other，动作补全报送并继承条首。 |
| 90 | `company-law-2018-a92-p8-root-366` | corrected | procedure / 董事会 / 向公司登记机关报送国务院证券监督管理机构的核准文件 / general | high | 第92条末句主体承接董事会，不是公司；募集方式公开发行股票是新增核准文件报送义务的适用条件，并继承条首期限。 |
| 91 | `company-law-2018-a93-p0-root-367` | corrected | duty / 发起人 / 补缴出资 / general | high | 第93条首句义务主体是未缴足出资的发起人，不是公司；公司成立与未按章程缴足应拆为两项条件，动作明确为补缴出资。 |
| 92 | `company-law-2018-a93-p0-root-368` | corrected | liability / 其他发起人 / 对未缴足出资承担连带责任 / general | high | 第93条首款末句是其他发起人的连带责任，不是other；主体、触发条件应承接前句，责任后果进入consequence。 |
| 93 | `company-law-2018-a93-p1-root-369` | corrected | duty / 交付该出资的发起人 / 补足非货币财产实际价额与公司章程所定价额的差额 / general | high | 第93条第二款首句义务主体是交付该出资的发起人，不是公司；stage不是service，动作应明确补足差额。 |
| 94 | `company-law-2018-a93-p1-root-370` | corrected | liability / 其他发起人 / 对非货币财产出资差额承担连带责任 / general | high | 第93条第二款末句是其他发起人的连带责任；应继承非货币财产显著低价语境，不能标为other或公司。 |
| 95 | `company-law-2018-a94-p0-root-371` | corrected | liability / 股份有限公司的发起人 / 承担设立公司的下列责任 / general | high | 第94条条首主体明示为股份有限公司的发起人，原未标明遗漏；“下列”是责任清单引导，不是实质条件。 |
| 96 | `company-law-2018-a94-p1-一-372` | corrected | liability / 股份有限公司的发起人 / 对公司不能成立时设立行为所产生的债务和费用承担连带责任 / general | high | 第94条第（一）项是公司不能成立时的设立债务和费用连带责任，不是other；主体继承条首发起人，条件只保留公司不能成立。 |
| 97 | `company-law-2018-a94-p2-二-373` | corrected | liability / 股份有限公司的发起人 / 返还认股人已缴纳的股款并加算银行同期存款利息 / execution | high | 第94条第（二）项是返还股款及利息的连带责任；主体不是公司，动作应抽取返还行为，后果保留连带责任。 |
| 98 | `company-law-2018-a94-p3-三-374` | corrected | liability / 有过错的发起人 / 对公司承担赔偿责任 / general | high | 第94条第（三）项赔偿责任主体是发起人，公司是受损对象；原actor=公司错误，条件应去掉项号和重复整句，保留设立过程与过失致损。 |
| 99 | `company-law-2018-a95-p0-root-375` | corrected | prohibition / 有限责任公司 / 将折合的实收股本总额高于公司净资产额 / general | high | 第95条首句禁止的是变更中折合实收股本高于净资产；主体应为有限责任公司，条件保留变更事由，动作补全不得折合高于。 |
| 100 | `company-law-2018-a95-p0-root-376` | corrected | duty / 有限责任公司 / 依法办理为增加资本公开发行股份的相关手续 / general | medium | 第95条第二句主体承接有限责任公司；原文仅写“依法办理”而未列明具体手续，本稿不臆造程序，保留开放动作并标记medium。 |

## 五、边界与后续工程建议

- `company-law-2018-a83-p2-root-325`：同一款包含“发起人选举董事会、监事会”和“董事会报送文件申请设立登记”两项义务，受每行一个 corrected_template 限制暂以复合主体/动作承载，建议后续拆成两个 duty。
- `company-law-2018-a85-p0-root-329`：包含认股书内容义务与认股人填写、签名、盖章义务，建议后续按主体拆分。
- `company-law-2018-a86-p6-六-337`：本行按招股说明书强制说明义务修正；其中“逾期未募足时认股人可以撤回所认股份”宜另建认股人 permission，不应把“说明”当权限本身。
- `company-law-2018-a89-p0-root-341`：首句省略主语，按募集设立语境及同条后句补足为“发起人”，confidence=medium。
- `company-law-2018-a95-p0-root-376`：原文仅“依法办理”，未列明手续；保留开放动作并标记 medium，不臆造具体程序。
- 本片无 `needs_legal_review`：所有拒绝/合并均有明确条文依据；5条 medium 均属于省略主语、复合义务或开放动作的表示边界，不是事实或法源不明。
