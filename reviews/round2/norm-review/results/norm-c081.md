# norm-c081 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c081.jsonl](<reviews/round2/norm-review/slices-compact/norm-c081.jsonl>) 全部 **100** 个实例，均为《中华人民共和国公司法》2018年文本第126—152条。
- 逐条比对 [company-law-2018.json](<data/normalized/company-law-2018.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的template、applicability、span、inherited_from与table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本法第126—152条；本片仍出现同型缺陷：法源/审查对象冒充主体、清单成员被标为other、条件误继承、动作残片、责任主体缺失及例外作用域遗漏。
- 引文核验：**100/100** 原quote与inventory span及normalized条文连续子串完全一致，故 `corrected_quote` 均为null。本片全部 `region=main`、`table={}`。
- 当前inventory中 `company-law-2018` 的 `skipped_fragments` 为空；skipped-fragments专家报告记载三部公司法各5个误隔离片段，并点名第43、62、110、123条为典型。该问题不在本片第126—152条范围，未以报告历史数量替代当前清单核验。
- 官方文本链接取自normalized的 `source.detail_url`：https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1cc98ad81134 。本轮按仓内2018年历史版本快照复核，不以2023年公司法回灌。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 8 |
| corrected | 85 |
| rejected | 7 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 88 |
| medium | 12 |
| low | 0 |

85个corrected实例的字段修正分布（同一实例可涉及多项）：

| 字段 | 修正数 |
|---|---:|
| modality | 39 |
| actor_role | 72 |
| action_key | 68 |
| stage | 19 |
| conditions | 78 |
| exceptions | 3 |
| time_scope | 15 |
| priority | 0 |
| consequence | 2 |
| inherited_from | 47 |
| quote | 0 |
| table | 0 |

## 三、主要缺陷与处理

1. **主体错标与遗漏**：第126条“任何单位或者个人”漏单位；第128、139、143、146、150、151、152条多处把国务院、法律、人民法院、公司或泛称“人员”当作主体，分别改为发行公司、股东、消极资格个人、董事/监事/高级管理人员及适格股东。
2. **模态与阶段**：第132、139、140、141、146、148条由other/procedure等泛化改为duty/prohibition/right；第133、142条决议程序归decision，第142条收购后处置归execution，第145条披露归execution，第151条诉讼归review。
3. **动作残片**：清除条号、序号、尾部“也/但”、单纯价格状态和“超过百分之二十五”等残片；补足发行、转让、记载、注销、披露、诉讼等行为对象。
4. **条件、例外与期间**：删除“下列”占位、整句自指条件和跨款误继承；第139条补上市公司法律例外；第142条六项除外并入主禁止规则；第146、148条以具体款项指针替代占位；第141、142、146、151条保留相对起点和期间。
5. **拆分、合并与拒绝**：第128、130、133、146、148条保留“主干+清单子义务/子禁止”结构并补继承；第142条例外清单并入root-526，拒绝引导头root-527及六个清单成员root-528—533，共7个非独立实例。第134、136、145、147条等复合动作在单行模板中完整保全，并建议工程层继续拆分。
6. **责任触发条件**：第149条责任主体改为董事、监事、高级管理人员，条件保留执行职务违法与公司损失两项，删除重复合并条件；第148条违法收入归公司所有继承被违反的禁止清单。

## 四、需工程修复清单

1. **主体词典与角色解析**：增加“任何单位或者个人”“公司董事、监事、高级管理人员”“股份有限公司连续一百八十日以上单独或者合计持有公司百分之一以上股份的股东”等复合主体；禁止把“法律/行政法规/公司章程/人民法院”等法源或程序机关直接当作义务主体。
2. **清单继承**：对第128、130、133、146、148条子项继承主干的actor、modality、stage和真实前提；禁止继承上一清单项或上一款无关条件。
3. **例外作用域**：第142条主禁止规则必须携带六项exceptions；第139条主禁令必须携带上市公司法律另有规定的例外。不得将例外成员抽成无模态other实例。
4. **期间结构化**：将“自公司成立之日起一年”“自收购之日起十日”“自收到请求之日起三十日”等保存为锚点+长度，不宜只存“一年/十日/三十日”。
5. **模板ID与scope**：corrected_template.id已按修正后的模态、主体、阶段、条件、例外和动作重建；跨实例条件的scope指向实际来源。工程侧应允许一个规则引用多个来源scope。
6. **复合动作拆分**：第134条公告与制作认股书、第136条变更登记与公告、第145条信息公开与半年报告、第147条遵守法与忠实勤勉义务、第148条第（三）至（五）项复合行为，建议在后续结构化层拆成子动作而保留同源关系。
7. **拒绝项防丢失**：root-527—533虽拒绝为独立实例，其六项例外内容已完整进入root-526；下游不得因拒绝而删除第142条例外范围。

## 五、需仲裁清单

1. **清单项粒度**：本报告对第128、130、133、146、148条采用“主干+子规则”，对第142条采用“主规则exceptions+拒绝清单成员”。是否全库统一为chapeau/sub-items需仲裁；若统一，需同时迁移本片相应corrected行。
2. **复合主体/推断主体**：第127条将定价主体解释为股份有限公司，第525条将公司章程权限解释为公司通过章程行使；均取上下文解释，confidence=medium，需与工程既定主体标注口径仲裁。第144条交易行为人未明示，本报告保留“未标明”，不臆造上市公司为交易主体。
3. **程序阶段枚举**：第132条交付、第140条交付生效用service；第133、142条公司决议用decision；第145条披露、第142条收购后处置用execution；第151条诉讼用review。若项目stage枚举不允许这些细分，应统一映射而非逐条退回general。
4. **第141条第525号规则的权限性质**：本条是公司章程可作其他限制的自治授权，本报告记为permission/公司；若项目要求将“公司章程”作为规范源而非行为主体，应保留本动作而仅调整actor表示。
5. **第146/148条主干与子规则去重**：当前主干以款项指针引用子项，子项给出完整禁止行为；查询层应避免把主干和子项重复计数为两个独立禁止。
6. **第151条三项直接诉讼事由**：root-574conditions为择一关系，但当前JSON条件列表本身不表达OR；需由schema增加逻辑连接字段，或在 evidence/query层固定解释。

## 六、100条逐条裁决

| # | norm_id | 条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---:|---|---|---|
| 1 | `company-law-2018-a126-p1-root-477` | 126 | corrected | medium | duty / 任何单位或者个人 / 支付相同价额 |
| 2 | `company-law-2018-a127-p0-root-478` | 127 | corrected | medium | permission / 股份有限公司 / 按票面金额确定股票发行价格 |
| 3 | `company-law-2018-a127-p0-root-479` | 127 | corrected | medium | permission / 股份有限公司 / 超过票面金额确定股票发行价格 |
| 4 | `company-law-2018-a127-p0-root-480` | 127 | corrected | medium | prohibition / 股份有限公司 / 以低于票面金额的金额确定股票发行价格 |
| 5 | `company-law-2018-a128-p0-root-481` | 128 | corrected | medium | other / 股份有限公司 / 采用纸面形式或者国务院证券监督管理机构规定的其他形式 |
| 6 | `company-law-2018-a128-p1-root-482` | 128 | corrected | high | duty / 股份有限公司 / 在股票上载明下列主要事项 |
| 7 | `company-law-2018-a128-p2-一-483` | 128 | corrected | high | duty / 股份有限公司 / 在股票上载明公司名称 |
| 8 | `company-law-2018-a128-p3-二-484` | 128 | corrected | high | duty / 股份有限公司 / 在股票上载明公司成立日期 |
| 9 | `company-law-2018-a128-p4-三-485` | 128 | corrected | high | duty / 股份有限公司 / 在股票上载明股票种类、票面金额及代表的股份数 |
| 10 | `company-law-2018-a128-p5-四-486` | 128 | corrected | high | duty / 股份有限公司 / 在股票上载明股票编号 |
| 11 | `company-law-2018-a128-p6-root-487` | 128 | corrected | high | duty / 股份有限公司、法定代表人 / 由法定代表人签名并由公司盖章 |
| 12 | `company-law-2018-a128-p7-root-488` | 128 | confirmed_correct | high | 确认原实例正确 |
| 13 | `company-law-2018-a129-p0-root-489` | 129 | corrected | high | permission / 股份有限公司 / 发行记名股票 |
| 14 | `company-law-2018-a129-p0-root-490` | 129 | corrected | high | permission / 股份有限公司 / 发行无记名股票 |
| 15 | `company-law-2018-a129-p1-root-491` | 129 | confirmed_correct | high | 确认原实例正确 |
| 16 | `company-law-2018-a129-p1-root-492` | 129 | confirmed_correct | high | 确认原实例正确 |
| 17 | `company-law-2018-a129-p1-root-493` | 129 | confirmed_correct | high | 确认原实例正确 |
| 18 | `company-law-2018-a130-p0-root-494` | 130 | corrected | high | duty / 股份有限公司 / 置备股东名册并记载下列事项 |
| 19 | `company-law-2018-a130-p1-一-495` | 130 | corrected | high | duty / 股份有限公司 / 在股东名册中记载股东的姓名或者名称及住所 |
| 20 | `company-law-2018-a130-p2-二-496` | 130 | corrected | high | duty / 股份有限公司 / 在股东名册中记载各股东所持股份数 |
| 21 | `company-law-2018-a130-p3-三-497` | 130 | corrected | high | duty / 股份有限公司 / 在股东名册中记载各股东所持股票的编号 |
| 22 | `company-law-2018-a130-p4-四-498` | 130 | corrected | high | duty / 股份有限公司 / 在股东名册中记载各股东取得股份的日期 |
| 23 | `company-law-2018-a130-p5-root-499` | 130 | corrected | high | duty / 股份有限公司 / 记载股票数量、编号及发行日期 |
| 24 | `company-law-2018-a131-p0-root-500` | 131 | confirmed_correct | high | 确认原实例正确 |
| 25 | `company-law-2018-a132-p0-root-501` | 132 | corrected | high | duty / 股份有限公司 / 向股东正式交付股票 |
| 26 | `company-law-2018-a132-p0-root-502` | 132 | confirmed_correct | high | 确认原实例正确 |
| 27 | `company-law-2018-a133-p0-root-503` | 133 | corrected | high | duty / 股东大会 / 对公司发行新股的事项作出决议 |
| 28 | `company-law-2018-a133-p1-一-504` | 133 | corrected | high | duty / 股东大会 / 决议新股种类及数额 |
| 29 | `company-law-2018-a133-p2-二-505` | 133 | corrected | high | duty / 股东大会 / 决议新股发行价格 |
| 30 | `company-law-2018-a133-p3-三-506` | 133 | corrected | high | duty / 股东大会 / 决议新股发行的起止日期 |
| 31 | `company-law-2018-a133-p4-四-507` | 133 | corrected | high | duty / 股东大会 / 决议向原有股东发行新股的种类及数额 |
| 32 | `company-law-2018-a134-p0-root-508` | 134 | confirmed_correct | high | 确认原实例正确 |
| 33 | `company-law-2018-a134-p1-root-509` | 134 | corrected | high | procedure / 股份有限公司 / 适用本法第八十七条、第八十八条的规定 |
| 34 | `company-law-2018-a135-p0-root-510` | 135 | corrected | high | permission / 股份有限公司 / 根据公司经营情况和财务状况确定新股发行作价方案 |
| 35 | `company-law-2018-a136-p0-root-511` | 136 | confirmed_correct | high | 确认原实例正确 |
| 36 | `company-law-2018-a137-p0-root-512` | 137 | corrected | high | right / 股东 / 依法转让所持有的股份 |
| 37 | `company-law-2018-a138-p0-root-513` | 138 | corrected | high | duty / 股东 / 在依法设立的证券交易场所进行股份转让，或者按照国务院规定的其他方式进行股份转让 |
| 38 | `company-law-2018-a139-p0-root-514` | 139 | corrected | medium | procedure / 股东 / 以背书方式或者法律、行政法规规定的其他方式转让记名股票 |
| 39 | `company-law-2018-a139-p0-root-515` | 139 | corrected | high | duty / 公司 / 将受让人的姓名或者名称及住所记载于股东名册 |
| 40 | `company-law-2018-a139-p1-root-516` | 139 | corrected | high | prohibition / 公司 / 进行前款规定的股东名册变更登记 |
| 41 | `company-law-2018-a139-p1-root-517` | 139 | corrected | high | procedure / 上市公司 / 遵守法律对上市公司股东名册变更登记的其他规定 |
| 42 | `company-law-2018-a140-p0-root-518` | 140 | corrected | medium | other / 股东 / 向受让人交付无记名股票并使转让发生效力 |
| 43 | `company-law-2018-a141-p0-root-519` | 141 | corrected | high | prohibition / 发起人 / 转让所持有的本公司股份 |
| 44 | `company-law-2018-a141-p0-root-520` | 141 | corrected | high | prohibition / 股东 / 转让公司公开发行股份前已发行的股份 |
| 45 | `company-law-2018-a141-p1-root-521` | 141 | corrected | high | duty / 公司董事、监事、高级管理人员 / 向公司申报所持有的本公司股份及其变动情况 |
| 46 | `company-law-2018-a141-p1-root-522` | 141 | corrected | high | prohibition / 公司董事、监事、高级管理人员 / 在任职期间每年转让超过所持有本公司股份总数百分之二十五的股份 |
| 47 | `company-law-2018-a141-p1-root-523` | 141 | corrected | high | prohibition / 公司董事、监事、高级管理人员 / 转让所持有的本公司股份 |
| 48 | `company-law-2018-a141-p1-root-524` | 141 | corrected | high | prohibition / 公司董事、监事、高级管理人员 / 转让其所持有的本公司股份 |
| 49 | `company-law-2018-a141-p1-root-525` | 141 | corrected | medium | permission / 公司 / 通过公司章程对公司董事、监事、高级管理人员转让其所持有的本公司股份作出其他限制性规定 |
| 50 | `company-law-2018-a142-p0-root-526` | 142 | corrected | high | prohibition / 公司 / 收购本公司股份 |
| 51 | `company-law-2018-a142-p0-root-527` | 142 | rejected | high | “但是，有下列情形之一的除外：”只是例外清单引导头，无独立规范谓语；六项内容已并入root-526的exceptions，拒绝该碎片。 |
| 52 | `company-law-2018-a142-p1-一-528` | 142 | rejected | high | “减少公司注册资本”是第142条禁止收购本公司股份的例外成员，已并入root-526的exceptions；不独立成规范。 |
| 53 | `company-law-2018-a142-p2-二-529` | 142 | rejected | high | “与持有本公司股份的其他公司合并”是例外成员，已并入root-526的exceptions；不独立成规范。 |
| 54 | `company-law-2018-a142-p3-三-530` | 142 | rejected | high | “将股份用于员工持股计划或者股权激励”是例外成员，已并入root-526的exceptions；不独立成规范。 |
| 55 | `company-law-2018-a142-p4-四-531` | 142 | rejected | high | 股东异议请求收购是例外成员，已并入root-526的exceptions；不独立成规范。 |
| 56 | `company-law-2018-a142-p5-五-532` | 142 | rejected | high | 转换上市公司可转债是例外成员，已并入root-526的exceptions；不独立成规范。 |
| 57 | `company-law-2018-a142-p6-六-533` | 142 | rejected | high | 上市公司维护公司价值及股东权益所必需是例外成员，已并入root-526的exceptions；不独立成规范。 |
| 58 | `company-law-2018-a142-p7-root-534` | 142 | corrected | high | duty / 公司 / 经股东大会决议 |
| 59 | `company-law-2018-a142-p7-root-535` | 142 | corrected | high | permission / 公司 / 依照公司章程规定或者股东大会授权，经三分之二以上董事出席的董事会会议决议 |
| 60 | `company-law-2018-a142-p8-root-536` | 142 | corrected | high | duty / 公司 / 注销收购的本公司股份 |
| 61 | `company-law-2018-a142-p8-root-537` | 142 | corrected | high | duty / 公司 / 转让或者注销收购的本公司股份 |
| 62 | `company-law-2018-a142-p8-root-538` | 142 | corrected | high | prohibition / 公司 / 合计持有超过本公司已发行股份总额百分之十的本公司股份 |
| 63 | `company-law-2018-a142-p8-root-539` | 142 | corrected | high | duty / 公司 / 转让或者注销合计持有的本公司股份 |
| 64 | `company-law-2018-a142-p9-root-540` | 142 | corrected | high | duty / 上市公司 / 依照《中华人民共和国证券法》的规定履行信息披露义务 |
| 65 | `company-law-2018-a142-p9-root-541` | 142 | corrected | high | duty / 上市公司 / 通过公开的集中交易方式收购本公司股份 |
| 66 | `company-law-2018-a142-p10-root-542` | 142 | corrected | high | prohibition / 公司 / 接受本公司的股票作为质押权的标的 |
| 67 | `company-law-2018-a143-p0-root-543` | 143 | corrected | high | right / 股东 / 依照《中华人民共和国民事诉讼法》规定的公示催告程序，请求人民法院宣告该股票失效 |
| 68 | `company-law-2018-a143-p0-root-544` | 143 | corrected | high | right / 股东 / 向公司申请补发股票 |
| 69 | `company-law-2018-a144-p0-root-545` | 144 | corrected | medium | procedure / 未标明 / 依照有关法律、行政法规及证券交易所交易规则进行上市公司的股票上市交易 |
| 70 | `company-law-2018-a145-p0-root-546` | 145 | corrected | medium | duty / 上市公司 / 依照法律、行政法规的规定公开财务状况、经营情况及重大诉讼，并在每会计年度内每半年公布一次财务会计报告 |
| 71 | `company-law-2018-a146-p0-root-547` | 146 | corrected | high | prohibition / 具有第（一）至（五）项所列情形的个人 / 担任公司的董事、监事、高级管理人员 |
| 72 | `company-law-2018-a146-p1-一-548` | 146 | corrected | high | prohibition / 无民事行为能力或者限制民事行为能力的人 / 担任公司的董事、监事、高级管理人员 |
| 73 | `company-law-2018-a146-p2-二-549` | 146 | corrected | high | prohibition / 因犯罪被判处刑罚或者被剥夺政治权利且执行期满未逾五年的人 / 担任公司的董事、监事、高级管理人员 |
| 74 | `company-law-2018-a146-p3-三-550` | 146 | corrected | high | prohibition / 担任破产清算公司、企业的董事或者厂长、经理且对破产负有个人责任的人 / 担任公司的董事、监事、高级管理人员 |
| 75 | `company-law-2018-a146-p4-四-551` | 146 | corrected | high | prohibition / 担任因违法被吊销营业执照、责令关闭的公司、企业的法定代表人且负有个人责任的人 / 担任公司的董事、监事、高级管理人员 |
| 76 | `company-law-2018-a146-p5-五-552` | 146 | corrected | high | prohibition / 负有数额较大的到期未清偿债务的个人 / 担任公司的董事、监事、高级管理人员 |
| 77 | `company-law-2018-a146-p6-root-553` | 146 | corrected | medium | other / 公司 / 相关选举、委派或者聘任无效 |
| 78 | `company-law-2018-a146-p7-root-554` | 146 | corrected | high | duty / 公司 / 解除董事、监事、高级管理人员的职务 |
| 79 | `company-law-2018-a147-p0-root-555` | 147 | corrected | high | duty / 董事、监事、高级管理人员 / 遵守法律、行政法规和公司章程，对公司负有忠实义务和勤勉义务 |
| 80 | `company-law-2018-a147-p1-root-556` | 147 | corrected | high | prohibition / 董事、监事、高级管理人员 / 利用职权收受贿赂或者其他非法收入 |
| 81 | `company-law-2018-a147-p1-root-557` | 147 | corrected | high | prohibition / 董事、监事、高级管理人员 / 侵占公司的财产 |
| 82 | `company-law-2018-a148-p0-root-558` | 148 | corrected | high | prohibition / 董事、高级管理人员 / 实施第一百四十八条第一款第（一）至（八）项所列行为 |
| 83 | `company-law-2018-a148-p1-一-559` | 148 | corrected | high | prohibition / 董事、高级管理人员 / 挪用公司资金 |
| 84 | `company-law-2018-a148-p2-二-560` | 148 | corrected | high | prohibition / 董事、高级管理人员 / 将公司资金以其个人名义或者以其他个人名义开立账户存储 |
| 85 | `company-law-2018-a148-p3-三-561` | 148 | corrected | medium | prohibition / 董事、高级管理人员 / 将公司资金借贷给他人或者以公司财产为他人提供担保 |
| 86 | `company-law-2018-a148-p4-四-562` | 148 | corrected | high | prohibition / 董事、高级管理人员 / 与本公司订立合同或者进行交易 |
| 87 | `company-law-2018-a148-p5-五-563` | 148 | corrected | high | prohibition / 董事、高级管理人员 / 利用职务便利为自己或者他人谋取属于公司的商业机会，自营或者为他人经营与所任职公司同类的业务 |
| 88 | `company-law-2018-a148-p6-六-564` | 148 | corrected | high | prohibition / 董事、高级管理人员 / 接受他人与公司交易的佣金归为己有 |
| 89 | `company-law-2018-a148-p7-七-565` | 148 | corrected | high | prohibition / 董事、高级管理人员 / 擅自披露公司秘密 |
| 90 | `company-law-2018-a148-p8-八-566` | 148 | corrected | high | prohibition / 董事、高级管理人员 / 实施违反对公司忠实义务的其他行为 |
| 91 | `company-law-2018-a148-p9-root-567` | 148 | corrected | high | duty / 董事、高级管理人员 / 将违反前款规定所得的收入归公司所有 |
| 92 | `company-law-2018-a149-p0-root-568` | 149 | corrected | high | liability / 董事、监事、高级管理人员 / 承担赔偿责任 |
| 93 | `company-law-2018-a150-p0-root-569` | 150 | corrected | high | duty / 董事、监事、高级管理人员 / 列席会议并接受股东质询 |
| 94 | `company-law-2018-a150-p1-root-570` | 150 | corrected | high | duty / 董事、高级管理人员 / 如实向监事会或者不设监事会的有限责任公司的监事提供有关情况和资料 |
| 95 | `company-law-2018-a150-p1-root-571` | 150 | corrected | high | prohibition / 董事、高级管理人员 / 妨碍监事会或者监事行使职权 |
| 96 | `company-law-2018-a151-p0-root-572` | 151 | corrected | high | right / 有限责任公司的股东、股份有限公司连续一百八十日以上单独或者合计持有公司百分之一以上股份的股东 / 书面请求监事会或者不设监事会的有限责任公司的监事向人民法院提起诉讼 |
| 97 | `company-law-2018-a151-p0-root-573` | 151 | corrected | high | right / 有限责任公司的股东、股份有限公司连续一百八十日以上单独或者合计持有公司百分之一以上股份的股东 / 书面请求董事会或者不设董事会的有限责任公司的执行董事向人民法院提起诉讼 |
| 98 | `company-law-2018-a151-p1-root-574` | 151 | corrected | high | right / 有限责任公司的股东、股份有限公司连续一百八十日以上单独或者合计持有公司百分之一以上股份的股东 / 为了公司的利益以自己的名义直接向人民法院提起诉讼 |
| 99 | `company-law-2018-a151-p2-root-575` | 151 | corrected | high | right / 有限责任公司的股东、股份有限公司连续一百八十日以上单独或者合计持有公司百分之一以上股份的股东 / 依照前两款的规定向人民法院提起诉讼 |
| 100 | `company-law-2018-a152-p0-root-576` | 152 | corrected | high | right / 股东 / 向人民法院提起诉讼 |

## 七、校验与限制

- JSONL共100行，norm_id 100/100唯一且与输入顺序一致；每条均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- corrected行的template/applicability成对且字段完整；confirmed_correct/rejected行的纠正字段均为null；所有非空继承目标均存在于inventory且无自引用。
- 本轮只写指定结果文件，未修改inventory、黄金集、源码或Lean文件；不对本片之外条文或全库缺陷率作推断。所有可落地修正以 [norm-c081.jsonl](<reviews/round2/norm-review/results/norm-c081.jsonl>) 为准。
