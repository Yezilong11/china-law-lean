# norm-c169 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c169.jsonl](<reviews/round2/norm-review/slices-compact/norm-c169.jsonl>) 全部 **100** 个实例，覆盖《中华人民共和国邮政法》第67—87条及《中华人民共和国保险法》第1—14条。
- 逐条比对 [邮政法 normalized](<data/normalized/external-audit-2c909fdd678bf17901678bf7bb6307f3.json>)、[保险法 normalized](<data/normalized/external-audit-2c909fdd678bf17901678bf7c4060811.json>) 对应条文、[inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template/applicability/span/inherited_from/table，并读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖邮政法或保险法；本片沿用其“主体不得误标、动作不得残片、触发条件不得丢失、权限不得误作义务、继承不得串款”的复核标准。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；全部 region=main、table={}。本片两文档均不在 skipped-fragments 报告的15个文档范围内，无附件/表格误隔离问题。
- compact 与 inventory 唯一字段不一致是保险法第8条 `a8-p0-root-10` 的 exceptions；按 normalized 原文将“国家另有规定”并入第8条主干，并拒绝该但书碎片。
- 未修改 inventory、黄金集、源码或 normalized 数据。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 4 |
| corrected | 86 |
| rejected | 10 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

修正后模态分布：penalty=18、liability=11、permission=10、procedure=2、definition=22、duty=12、prohibition=3、other=7、purpose=1。

修正后阶段分布：execution=37、general=48、service=1。

主要字段修正数：actor_role=75、action_key=70、consequence=25、conditions=84、inherited_from=19、modality=19、stage=24、quote=3、time_scope=5、exceptions=2。

## 三、主要缺陷与处理

1. **主体错配**：行政处罚主体改为违法经营者/企业/从业人员，裁量权限主体改为邮政管理部门等处罚机关；处分承受主体改为直接负责的主管人员和其他直接责任人员；定义条款统一为未标明，避免把被定义名词或内容中的对象当作行为主体。
2. **模态与动作**：治安管理处罚、罚款、没收、吊销、刑事责任等从 other/procedure/整句动作中归位；删除条号、项号及“下列”“保险的外”“他单位或者个人……”等残片；义务、禁止、权限、程序、法律效果分别处理。
3. **条件、例外与时间**：恢复第67—69、72—78条基本违法与严重档条件；第73条四项、第80条四项清单并入主干；第75条民事赔偿继承前两款；第81条三年、第85条法前期限、第87条施行日期完整保留；保险法第8条国家另有规定、第11条强制保险例外入exceptions。
4. **清单合并**：第73条四个清单实例及第80条四个清单实例拒绝，内容并入各自主干的四项条件和扩展引文；第84条“本法下列用语的含义”引导句拒绝，13个定义保留。
5. **继承清理**：第67—69、72—78、83条按基本档/严重档/人员处分/转致关系重建继承；第80条原第二项继承第一项的链式错误随碎片拒绝清除；独立定义、权限、适用规则不保留无意义继承。
6. **复合规范**：第73条严重档的罚款与可责令停业整顿、第76条从业人员的责令改正/没收/罚款、保险法第14条双方义务均在单条 corrected_template 中完整保留，未以拆分之名遗漏后果。

## 四、逐条裁决

| # | norm_id | 条 | 裁决 | 置信度 | 修正后模态/主体/动作或理由 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a67-p0-root-209` | 67 | corrected | high | penalty / 邮政企业 / 提供邮政普遍服务不符合邮政普遍服务标准且情节严重 |
| 2 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a67-p0-root-210` | 67 | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 受到处分 |
| 3 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a68-p0-root-211` | 68 | corrected | high | permission / 邮政管理部门 / 责令改正，可以处二万元以下的罚款 |
| 4 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a68-p0-root-212` | 68 | corrected | high | penalty / 邮政企业 / 未经邮政管理部门批准，停止办理或者限制办理邮政普遍服务业务和特殊服务业务，或者撤销提供邮政普遍服务的邮政营业场所，且情节严重 |
| 5 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a68-p0-root-213` | 68 | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 受到处分 |
| 6 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a69-p0-root-214` | 69 | corrected | high | penalty / 邮政企业 / 利用带有邮政专用标志的车船从事邮件运递以外的经营性活动，或者以出租等方式允许其他单位或者个人使用带有邮政专用标志的车船 |
| 7 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a69-p0-root-215` | 69 | corrected | high | permission / 邮政管理部门 / 并处二万元以下的罚款 |
| 8 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a69-p0-root-216` | 69 | corrected | high | penalty / 邮政企业 / 利用带有邮政专用标志的车船从事邮件运递以外的经营性活动，或者以出租等方式允许其他单位或者个人使用带有邮政专用标志的车船，且情节严重 |
| 9 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a69-p0-root-217` | 69 | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 受到处分 |
| 10 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a69-p1-root-218` | 69 | corrected | high | procedure / 邮政企业 / 责令改正，给予处分 |
| 11 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a70-p0-root-219` | 70 | corrected | high | liability / 邮政企业从业人员 / 故意延误投递邮件 |
| 12 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a71-p0-root-220` | 71 | corrected | high | penalty / 未标明 / 冒领、私自开拆、隐匿、毁弃或者非法检查他人邮件、快件 |
| 13 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a72-p0-root-221` | 72 | corrected | high | penalty / 违法经营者 / 未取得快递业务经营许可经营快递业务，或者邮政企业以外的单位或者个人经营由邮政企业专营的信件寄递业务或者寄递国家机关公文 |
| 14 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a72-p0-root-222` | 72 | corrected | high | penalty / 违法经营者 / 实施第72条第一款规定的违法行为且情节严重 |
| 15 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a72-p0-root-223` | 72 | corrected | medium | permission / 邮政管理部门或者工商行政管理部门 / 责令停业整顿直至吊销其快递业务经营许可证 |
| 16 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a72-p1-root-224` | 72 | corrected | high | penalty / 违法经营者 / 违反本法第五十一条第二款的规定，经营信件的国内快递业务 |
| 17 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a73-p0-root-225` | 73 | corrected | high | permission / 邮政管理部门 / 责令改正，可以处一万元以下的罚款（扩展引文） |
| 18 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a73-p0-root-226` | 73 | corrected | medium | penalty / 快递企业 / 实施第73条所列行为之一且情节严重 |
| 19 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a73-p1-一-227` | 73 | rejected | high | “设立分支机构、合并、分立，未向邮政管理部门备案”只是第73条处罚清单的第一项，不能独立成为程序或其他规范；已并入a73-p0-root-225的四项条件及扩展引文，拒绝该碎片实例。 |
| 20 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a73-p2-二-228` | 73 | rejected | high | “未在信件封套的显著位置标注信件字样”只是第73条处罚清单的第二项，不能独立成为程序或其他规范；已并入a73-p0-root-225的四项条件及扩展引文，拒绝该碎片实例。 |
| 21 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a73-p3-三-229` | 73 | rejected | high | “将信件打包后作为包裹寄递”只是第73条处罚清单的第三项，不能独立成为程序或其他规范；已并入a73-p0-root-225的四项条件及扩展引文，拒绝该碎片实例。 |
| 22 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a73-p4-四-230` | 73 | rejected | high | “停止经营快递业务，未书面告知邮政管理部门并交回快递业务经营许可证，或者未按照国务院邮政管理部门的规定妥善处理尚未投递的快件”只是第73条处罚清单的第四项，不能独立成为程序或其他规范；已并入a73-p0-root-225的四项条件及扩展引文，拒绝该碎片实例。 |
| 23 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a74-p0-root-231` | 74 | corrected | high | penalty / 邮政企业、快递企业 / 未按照规定向用户明示其业务资费标准，或者有其他价格违法行为 |
| 24 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a75-p0-root-232` | 75 | corrected | high | liability / 邮政企业直接负责的主管人员和其他直接责任人员 / 受到处分 |
| 25 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a75-p0-root-233` | 75 | corrected | high | permission / 邮政管理部门 / 责令停业整顿直至吊销其快递业务经营许可证 |
| 26 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a75-p1-root-234` | 75 | corrected | high | penalty / 用户 / 在邮件、快件中夹带禁止寄递或者限制寄递的物品 |
| 27 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a75-p2-root-235` | 75 | corrected | medium | liability / 邮政企业、快递企业或者用户 / 实施第75条前两款规定的违法行为，造成人身伤害或者财产损失 |
| 28 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a75-p3-root-236` | 75 | corrected | high | penalty / 邮政企业、快递企业以及用户 / 经营国际寄递业务或者交寄国际邮递物品，违反《中华人民共和国海关法》及其他有关法律、行政法规的规定 |
| 29 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a76-p0-root-237` | 76 | corrected | high | penalty / 邮政企业、快递企业 / 违法提供用户使用邮政服务或者快递服务的信息 |
| 30 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a76-p0-root-238` | 76 | corrected | high | liability / 邮政企业直接负责的主管人员和其他直接责任人员 / 受到处分 |
| 31 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a76-p0-root-239` | 76 | corrected | high | permission / 邮政管理部门 / 责令停业整顿直至吊销其快递业务经营许可证 |
| 32 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a76-p1-root-240` | 76 | corrected | high | penalty / 邮政企业、快递企业从业人员 / 有前款规定的违法行为 |
| 33 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a77-p0-root-241` | 77 | corrected | high | penalty / 邮政企业、快递企业 / 拒绝、阻碍依法实施的监督检查 |
| 34 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a77-p0-root-242` | 77 | corrected | high | permission / 邮政管理部门 / 责令停业整顿直至吊销其快递业务经营许可证 |
| 35 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a78-p0-root-243` | 78 | corrected | high | liability / 邮政企业及其从业人员、快递企业及其从业人员 / 在经营活动中有危害国家安全行为 |
| 36 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a78-p0-root-244` | 78 | corrected | high | penalty / 快递企业 / 在经营活动中有危害国家安全行为 |
| 37 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a79-p0-root-245` | 79 | corrected | high | penalty / 违法行为人 / 冒用邮政企业名义或者邮政专用标志，或者伪造邮政专用品或者倒卖伪造的邮政专用品 |
| 38 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a80-p0-root-246` | 80 | corrected | high | penalty / 行为人 / 实施第80条所列行为之一（扩展引文） |
| 39 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a80-p1-一-247` | 80 | rejected | high | “盗窃、损毁邮政设施或者影响邮政设施正常使用”只是第80条治安处罚清单的第一项，不能独立成为other规范；已并入a80-p0-root-246的四项条件及扩展引文，拒绝该碎片实例。 |
| 40 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a80-p2-二-248` | 80 | rejected | high | “伪造邮资凭证或者倒卖伪造的邮资凭证”只是第80条治安处罚清单的第二项，不能独立成为other规范；已并入a80-p0-root-246的四项条件及扩展引文，拒绝该碎片实例。 |
| 41 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a80-p3-三-249` | 80 | rejected | high | “扰乱邮政营业场所、快递企业营业场所正常秩序”只是第80条治安处罚清单的第三项，不能独立成为other规范；已并入a80-p0-root-246的四项条件及扩展引文，拒绝该碎片实例。 |
| 42 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a80-p4-四-250` | 80 | rejected | high | “非法拦截、强登、扒乘运送邮件、快件的车辆”只是第80条治安处罚清单的第四项，不能独立成为other规范；已并入a80-p0-root-246的四项条件及扩展引文，拒绝该碎片实例。 |
| 43 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a81-p0-root-251` | 81 | confirmed_correct | high | 第81条第一款的禁止申请经营快递业务规范完整：被吊销许可证者三年内不得申请，条件、禁止动作、三年time_scope及general阶段均准确。 |
| 44 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a81-p1-root-252` | 81 | confirmed_correct | high | 第81条第二款快递企业被吊销许可证后的变更/注销登记义务完整；企业主体、duty、动作、条件及general阶段均准确。 |
| 45 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a82-p0-root-253` | 82 | corrected | high | liability / 违反本法规定且构成犯罪的行为人 / 违反本法规定，构成犯罪 |
| 46 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a83-p0-root-254` | 83 | corrected | high | liability / 邮政管理部门工作人员 / 在监督管理工作中滥用职权、玩忽职守、徇私舞弊 |
| 47 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a83-p0-root-255` | 83 | corrected | high | liability / 邮政管理部门工作人员 / 在监督管理工作中滥用职权、玩忽职守、徇私舞弊 |
| 48 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p0-root-256` | 84 | rejected | high | “本法下列用语的含义：”仅是第84条定义段的引导句，没有独立规范内容；后续13个定义实例已完整承载用语含义，拒绝该结构主干。 |
| 49 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p1-root-257` | 84 | corrected | high | definition / 未标明 / 邮政企业，是指中国邮政集团公司及其提供邮政服务的全资企业、控股企业 |
| 50 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p2-root-258` | 84 | corrected | high | definition / 未标明 / 寄递，是指将信件、包裹、印刷品等物品按照封装上的名址递送给特定个人或者单位的活动，包括收寄、分拣、运输、投递等环节 |
| 51 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p3-root-259` | 84 | corrected | high | definition / 未标明 / 快递，是指在承诺的时限内快速完成的寄递活动 |
| 52 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p4-root-260` | 84 | corrected | high | definition / 未标明 / 邮件，是指邮政企业寄递的信件、包裹、汇款通知、报刊和其他印刷品等 |
| 53 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p5-root-261` | 84 | corrected | high | definition / 未标明 / 快件，是指快递企业递送的信件、包裹、印刷品等 |
| 54 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p6-root-262` | 84 | corrected | high | definition / 未标明 / 信件，是指信函、明信片 |
| 55 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p6-root-263` | 84 | corrected | high | definition / 未标明 / 信函是指以套封形式按照名址递送给特定个人或者单位的缄封的信息载体，不包括书籍、报纸、期刊等 |
| 56 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p7-root-264` | 84 | corrected | high | definition / 未标明 / 包裹，是指按照封装上的名址递送给特定个人或者单位的独立封装的物品，其重量不超过五十千克，任何一边的尺寸不超过一百五十厘米，长、宽、高合计不超过三百厘米 |
| 57 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p8-root-265` | 84 | corrected | high | definition / 未标明 / 平常邮件，是指邮政企业在收寄时不出具收据，投递时不要求收件人签收的邮件 |
| 58 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p9-root-266` | 84 | corrected | high | definition / 未标明 / 给据邮件，是指邮政企业在收寄时向寄件人出具收据，投递时由收件人签收的邮件 |
| 59 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p10-root-267` | 84 | corrected | high | definition / 未标明 / 邮政设施，是指用于提供邮政服务的邮政营业场所、邮件处理场所、邮筒（箱）、邮政报刊亭、信报箱等 |
| 60 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p11-root-268` | 84 | corrected | high | definition / 未标明 / 邮件处理场所，是指邮政企业专门用于邮件分拣、封发、储存、交换、转运、投递等活动的场所 |
| 61 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p12-root-269` | 84 | corrected | high | definition / 未标明 / 国际邮递物品，是指中华人民共和国境内的用户与其他国家或者地区的用户相互寄递的包裹和印刷品等 |
| 62 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a84-p13-root-270` | 84 | corrected | high | definition / 未标明 / 邮政专用品，是指邮政日戳、邮资机、邮政业务单据、邮政夹钳、邮袋和其他邮件专用容器 |
| 63 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a85-p0-root-271` | 85 | corrected | high | procedure / 国际货物运输代理企业 / 凭批准或者备案文件以及营业执照，到国务院邮政管理部门领取快递业务经营许可证 |
| 64 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a85-p0-root-272` | 85 | corrected | high | duty / 国务院邮政管理部门 / 将企业领取快递业务经营许可证的情况向其原办理登记的工商行政管理部门通报 |
| 65 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a85-p1-root-273` | 85 | corrected | high | duty / 除前款规定的企业外，本法公布前依法向工商行政管理部门办理登记后经营快递业务且不具备本法规定条件的企业 / 在国务院邮政管理部门规定的期限内达到本法规定的条件 |
| 66 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a85-p1-root-274` | 85 | corrected | high | prohibition / 除前款规定的企业外，本法公布前依法向工商行政管理部门办理登记后经营快递业务且不具备本法规定条件的企业 / 继续经营快递业务 |
| 67 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a86-p0-root-275` | 86 | corrected | high | duty / 省、自治区、直辖市 / 根据本地区的实际情况，制定支持邮政企业提供邮政普遍服务的具体办法 |
| 68 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a87-p0-root-276` | 87 | corrected | high | other / 未标明 / 本法自2009年10月1日起施行 |
| 69 | `external-audit-2c909fdd678bf17901678bf7c4060811-a1-p0-root-1` | 1 | corrected | high | purpose / 未标明 / 为了规范保险活动，保护保险活动当事人的合法权益，加强对保险业的监督管理，维护社会经济秩序和社会公共利益，促进保险事业的健康发展，制定本法 |
| 70 | `external-audit-2c909fdd678bf17901678bf7c4060811-a2-p0-root-2` | 2 | corrected | high | definition / 未标明 / 本法所称保险，是指投保人根据合同约定，向保险人支付保险费，保险人对于合同约定的可能发生的事故因其发生所造成的财产损失承担赔偿保险金责任，或者当被保险人死亡、伤残、疾病或者达到合同约定的年龄、期限等条件时承担给付保险金责任的商业保险行为 |
| 71 | `external-audit-2c909fdd678bf17901678bf7c4060811-a3-p0-root-3` | 3 | corrected | high | other / 未标明 / 从事保险活动，适用本法 |
| 72 | `external-audit-2c909fdd678bf17901678bf7c4060811-a4-p0-root-4` | 4 | confirmed_correct | high | 第4条第一分句的遵守法律、行政法规和尊重社会公德义务完整；未标明主体、duty、动作、空条件及general阶段均准确。 |
| 73 | `external-audit-2c909fdd678bf17901678bf7c4060811-a4-p0-root-5` | 4 | corrected | high | prohibition / 从事保险活动的单位和个人 / 损害社会公共利益 |
| 74 | `external-audit-2c909fdd678bf17901678bf7c4060811-a5-p0-root-6` | 5 | confirmed_correct | high | 第5条保险活动当事人行使权利、履行义务遵循诚实信用原则的义务完整；当事人主体、duty、动作、空条件及execution阶段均准确。 |
| 75 | `external-audit-2c909fdd678bf17901678bf7c4060811-a6-p0-root-7` | 6 | corrected | high | prohibition / 其他单位和个人 / 经营保险业务 |
| 76 | `external-audit-2c909fdd678bf17901678bf7c4060811-a7-p0-root-8` | 7 | corrected | high | duty / 法人和其他组织 / 向中华人民共和国境内的保险公司投保 |
| 77 | `external-audit-2c909fdd678bf17901678bf7c4060811-a8-p0-root-9` | 8 | corrected | high | other / 保险业和银行业、证券业、信托业；保险公司与银行、证券、信托业务机构 / 实行分业经营、分业管理；保险公司与银行、证券、信托业务机构分别设立（扩展引文） |
| 78 | `external-audit-2c909fdd678bf17901678bf7c4060811-a8-p0-root-10` | 8 | rejected | high | “国家另有规定的除外”是第8条分业经营规则的但书，不是独立法律规范；已并入a8-p0-root-9的exceptions及扩展引文，拒绝该碎片实例。 |
| 79 | `external-audit-2c909fdd678bf17901678bf7c4060811-a9-p0-root-11` | 9 | corrected | high | duty / 国务院保险监督管理机构 / 依法对保险业实施监督管理 |
| 80 | `external-audit-2c909fdd678bf17901678bf7c4060811-a9-p1-root-12` | 9 | corrected | medium | other / 国务院保险监督管理机构 / 根据履行职责的需要设立派出机构 |
| 81 | `external-audit-2c909fdd678bf17901678bf7c4060811-a9-p1-root-13` | 9 | corrected | high | duty / 派出机构 / 按照国务院保险监督管理机构的授权履行监督管理职责 |
| 82 | `external-audit-2c909fdd678bf17901678bf7c4060811-a10-p0-root-14` | 10 | corrected | high | definition / 未标明 / 保险合同是投保人与保险人约定保险权利义务关系的协议 |
| 83 | `external-audit-2c909fdd678bf17901678bf7c4060811-a10-p1-root-15` | 10 | corrected | high | definition / 投保人 / 投保人是指与保险人订立保险合同，并按照合同约定负有支付保险费义务的人 |
| 84 | `external-audit-2c909fdd678bf17901678bf7c4060811-a10-p2-root-16` | 10 | corrected | high | definition / 保险人 / 保险人是指与投保人订立保险合同，并按照合同约定承担赔偿或者给付保险金责任的保险公司 |
| 85 | `external-audit-2c909fdd678bf17901678bf7c4060811-a11-p0-root-17` | 11 | corrected | high | duty / 投保人和保险人 / 协商一致，遵循公平原则确定各方的权利和义务 |
| 86 | `external-audit-2c909fdd678bf17901678bf7c4060811-a11-p1-root-18` | 11 | corrected | high | other / 投保人和保险人 / 保险合同自愿订立 |
| 87 | `external-audit-2c909fdd678bf17901678bf7c4060811-a12-p0-root-19` | 12 | corrected | high | duty / 人身保险的投保人 / 在保险合同订立时，对被保险人具有保险利益 |
| 88 | `external-audit-2c909fdd678bf17901678bf7c4060811-a12-p1-root-20` | 12 | corrected | high | duty / 财产保险的被保险人 / 在保险事故发生时，对保险标的应当具有保险利益 |
| 89 | `external-audit-2c909fdd678bf17901678bf7c4060811-a12-p2-root-21` | 12 | corrected | high | definition / 未标明 / 人身保险是以人的寿命和身体为保险标的的保险 |
| 90 | `external-audit-2c909fdd678bf17901678bf7c4060811-a12-p3-root-22` | 12 | corrected | high | definition / 未标明 / 财产保险是以财产及其有关利益为保险标的的保险 |
| 91 | `external-audit-2c909fdd678bf17901678bf7c4060811-a12-p4-root-23` | 12 | corrected | high | definition / 被保险人 / 被保险人是指其财产或者人身受保险合同保障，享有保险金请求权的人 |
| 92 | `external-audit-2c909fdd678bf17901678bf7c4060811-a12-p4-root-24` | 12 | corrected | high | permission / 投保人 / 以投保人作为被保险人 |
| 93 | `external-audit-2c909fdd678bf17901678bf7c4060811-a12-p5-root-25` | 12 | corrected | high | definition / 未标明 / 保险利益是指投保人或者被保险人对保险标的具有的法律上承认的利益 |
| 94 | `external-audit-2c909fdd678bf17901678bf7c4060811-a13-p0-root-26` | 13 | corrected | high | other / 投保人和保险人 / 投保人提出保险要求，经保险人同意承保，保险合同成立 |
| 95 | `external-audit-2c909fdd678bf17901678bf7c4060811-a13-p0-root-27` | 13 | corrected | high | duty / 保险人 / 及时向投保人签发保险单或者其他保险凭证 |
| 96 | `external-audit-2c909fdd678bf17901678bf7c4060811-a13-p1-root-28` | 13 | corrected | high | duty / 保险人 / 在保险单或者其他保险凭证上载明当事人双方约定的合同内容 |
| 97 | `external-audit-2c909fdd678bf17901678bf7c4060811-a13-p1-root-29` | 13 | corrected | high | permission / 当事人 / 约定采用其他书面形式载明合同内容 |
| 98 | `external-audit-2c909fdd678bf17901678bf7c4060811-a13-p2-root-30` | 13 | corrected | high | other / 保险合同当事人 / 依法成立的保险合同，自成立时生效 |
| 99 | `external-audit-2c909fdd678bf17901678bf7c4060811-a13-p2-root-31` | 13 | corrected | high | permission / 投保人和保险人 / 对合同的效力约定附条件或者附期限 |
| 100 | `external-audit-2c909fdd678bf17901678bf7c4060811-a14-p0-root-32` | 14 | corrected | high | duty / 投保人；保险人 / 投保人按照约定交付保险费，保险人按照约定的时间开始承担保险责任 |

## 五、官方文本

- [中华人民共和国邮政法（国家法律法规数据库）](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7bb6307f3)
- [中华人民共和国保险法（国家法律法规数据库）](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7c4060811)

完整 corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、证据和官方URL见 [norm-c169.jsonl](<reviews/round2/norm-review/results/norm-c169.jsonl>)。
