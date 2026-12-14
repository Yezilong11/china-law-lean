# norm-c073 逐条规范复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c073.jsonl](<reviews/round2/norm-review/slices-compact/norm-c073.jsonl>) 的100个实例，对应《中华人民共和国公司法》（2013）第108—139条。
- 核对依据：[company-law-2013.json](<data/normalized/company-law-2013.json>) 第108—139条全文、[inventory_v2.json](<data/semantic/inventory_v2.json>) 中相应规范记录，以及 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未列出本切片的独立major候选；碎片报告所指公司法第43条误隔离不在本切片，切片内第108—139条均为main区域。
- 裁决：**88条 corrected，12条 rejected，0条 confirmed_correct，0条 needs_legal_review**。拒绝项均为“下列事项”清单成员，已明确归并入其主干，不是否认清单内容的法律效力。
- 所有88个corrected_template.id唯一；所有corrected_template与corrected_applicability成对且字段完整；继承引用均为完整norm_id，无自引用。46条因去掉条号或收窄到实际分句而给出corrected_quote，其余为null。
- 官方来源：https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf76abb070d

## 二、主要缺陷与处理

1. **主体错标**：董事长、副董事长、董事会、监事会主席、出席董事、出席监事、关联董事、股东、任何单位或者个人等，，分别替换原“未标明/公司/企业/法律/人员”等泛化或对象主体。
2. **模态错标**：会议人数与表决门槛、选举程序、准用条款归入procedure；“不得少于三人”“不得低于三分之一”等分别保留组织义务与禁止底线；交付、通知保留service阶段。
3. **条件丢失或串条**：清除第112条“董事因故不能出席”向会议记录、签名、责任条款的误继承；第117条职工代表选举条件向监事会主席规则的误继承；第119条章程规定条件向决议门槛、记录、签名的误继承。
4. **动作残缺**：修复“相同”“也”“低于三分之一具体比例由公司章程规定”“经无关联关系董事过半数通过”等截断动作；定义条去掉条号残片。
5. **复合义务与清单**：第128、130、133条各4项清单成员共12条拒绝独立成例，归入股票记载、股东名册、股东大会决议主干。其余复合义务尽量在单行保留完整内容，并在evidence中提示工程拆分。
6. **时间与例外**：第110条十日前/十日内、第119条六个月、第121条一年、第139条二十日/五日均保留；第112条异议免责与第139条法律另定规则标为priority=exception并继承对应主干。

## 三、100条逐条裁决

| # | norm_id | 裁决 | 修正后模态/主体/动作或拒绝理由 |
|---:|---|---|---|
| 1 | `company-law-2013-a108-p1-root-418` | corrected | procedure / 公司职工 / 民主选举产生董事会中的职工代表 |
| 2 | `company-law-2013-a108-p2-root-419` | corrected | procedure / 股份有限公司董事 / 适用本法第四十五条关于董事任期的规定 |
| 3 | `company-law-2013-a108-p3-root-420` | corrected | procedure / 股份有限公司董事会 / 适用本法第四十六条关于董事会职权的规定 |
| 4 | `company-law-2013-a109-p0-root-421` | corrected | duty / 董事会 / 设董事长一人 |
| 5 | `company-law-2013-a109-p0-root-422` | corrected | procedure / 董事会 / 以全体董事的过半数选举产生董事长和副董事长 |
| 6 | `company-law-2013-a109-p1-root-423` | corrected | duty / 董事长 / 召集和主持董事会会议 |
| 7 | `company-law-2013-a109-p1-root-424` | corrected | procedure / 副董事长 / 代为履行董事长职务 |
| 8 | `company-law-2013-a109-p1-root-425` | corrected | procedure / 半数以上董事 / 共同推举一名董事履行董事长职务 |
| 9 | `company-law-2013-a110-p0-root-426` | corrected | duty / 董事会 / 每年度至少召开两次会议并于每次会议召开十日前通知全体董事和监事 |
| 10 | `company-law-2013-a110-p1-root-427` | corrected | permission / 代表十分之一以上表决权的股东、三分之一以上董事或者监事会 / 提议召开董事会临时会议 |
| 11 | `company-law-2013-a110-p1-root-428` | corrected | duty / 董事长 / 自接到提议后十日内召集和主持董事会会议 |
| 12 | `company-law-2013-a110-p2-root-429` | corrected | permission / 董事会 / 另定召集董事会的通知方式和通知时限 |
| 13 | `company-law-2013-a111-p0-root-430` | corrected | procedure / 董事会 / 在有过半数董事出席时举行董事会会议 |
| 14 | `company-law-2013-a111-p0-root-431` | corrected | procedure / 董事会 / 作出决议时经全体董事的过半数通过 |
| 15 | `company-law-2013-a111-p1-root-432` | corrected | procedure / 董事 / 董事会决议表决时一人一票 |
| 16 | `company-law-2013-a112-p0-root-433` | corrected | duty / 董事 / 本人出席董事会会议 |
| 17 | `company-law-2013-a112-p0-root-434` | corrected | duty / 董事 / 因故不能出席时书面委托其他董事代为出席并在委托书中载明授权范围 |
| 18 | `company-law-2013-a112-p1-root-435` | corrected | duty / 董事会 / 对会议所议事项的决定作成会议记录 |
| 19 | `company-law-2013-a112-p1-root-436` | corrected | duty / 出席会议的董事 / 在会议记录上签名 |
| 20 | `company-law-2013-a112-p2-root-437` | corrected | liability / 董事 / 对董事会的决议承担责任 |
| 21 | `company-law-2013-a112-p2-root-438` | corrected | liability / 参与决议的董事 / 对公司负赔偿责任 |
| 22 | `company-law-2013-a112-p2-root-439` | corrected | permission / 该董事 / 免除责任 |
| 23 | `company-law-2013-a113-p0-root-440` | corrected | procedure / 董事会 / 决定聘任或者解聘经理 |
| 24 | `company-law-2013-a113-p1-root-441` | corrected | procedure / 股份有限公司经理 / 适用本法第四十九条关于经理职权的规定 |
| 25 | `company-law-2013-a114-p0-root-442` | corrected | permission / 董事会 / 决定由董事会成员兼任经理 |
| 26 | `company-law-2013-a115-p0-root-443` | corrected | prohibition / 公司 / 直接或者通过子公司向董事、监事、高级管理人员提供借款 |
| 27 | `company-law-2013-a116-p0-root-444` | corrected | duty / 公司 / 定期向股东披露董事、监事、高级管理人员从公司获得报酬的情况 |
| 28 | `company-law-2013-a117-p0-root-445` | corrected | duty / 股份有限公司 / 设监事会其成员不得少于三人 |
| 29 | `company-law-2013-a117-p1-root-446` | corrected | duty / 股份有限公司 / 使监事会包括股东代表和适当比例的公司职工代表 |
| 30 | `company-law-2013-a117-p1-root-447` | corrected | prohibition / 股份有限公司 / 将监事会职工代表比例设为低于三分之一 |
| 31 | `company-law-2013-a117-p1-root-448` | corrected | procedure / 公司职工 / 通过职工代表大会、职工大会或者其他形式民主选举产生监事会中的职工代表 |
| 32 | `company-law-2013-a117-p2-root-449` | corrected | duty / 监事会 / 设主席一人 |
| 33 | `company-law-2013-a117-p2-root-450` | corrected | procedure / 全体监事 / 过半数选举产生监事会主席和副主席 |
| 34 | `company-law-2013-a117-p2-root-451` | corrected | duty / 监事会主席 / 召集和主持监事会会议 |
| 35 | `company-law-2013-a117-p2-root-452` | corrected | procedure / 监事会副主席 / 在监事会主席不能或者不履行职务时召集和主持监事会会议 |
| 36 | `company-law-2013-a117-p2-root-453` | corrected | procedure / 半数以上监事 / 在监事会副主席不能或者不履行职务时共同推举一名监事召集和主持监事会会议 |
| 37 | `company-law-2013-a117-p3-root-454` | corrected | prohibition / 董事、高级管理人员 / 兼任监事 |
| 38 | `company-law-2013-a117-p4-root-455` | corrected | procedure / 股份有限公司监事 / 适用本法第五十二条关于监事任期的规定 |
| 39 | `company-law-2013-a118-p0-root-456` | corrected | procedure / 股份有限公司监事会 / 适用本法第五十三条、第五十四条关于监事会职权的规定 |
| 40 | `company-law-2013-a118-p1-root-457` | corrected | duty / 公司 / 承担监事会行使职权所必需的费用 |
| 41 | `company-law-2013-a119-p0-root-458` | corrected | duty / 监事会 / 每六个月至少召开一次会议 |
| 42 | `company-law-2013-a119-p0-root-459` | corrected | permission / 监事 / 提议召开临时监事会会议 |
| 43 | `company-law-2013-a119-p1-root-460` | corrected | procedure / 公司 / 由公司章程规定监事会的议事方式和表决程序 |
| 44 | `company-law-2013-a119-p2-root-461` | corrected | procedure / 监事会 / 决议经半数以上监事通过 |
| 45 | `company-law-2013-a119-p3-root-462` | corrected | duty / 监事会 / 对所议事项的决定作成会议记录 |
| 46 | `company-law-2013-a119-p3-root-463` | corrected | duty / 出席会议的监事 / 在会议记录上签名 |
| 47 | `company-law-2013-a120-p0-root-464` | corrected | definition / 上市公司 / 股份有限公司的股票在证券交易所上市交易 |
| 48 | `company-law-2013-a121-p0-root-465` | corrected | procedure / 上市公司 / 由股东大会作出决议并经出席会议的股东所持表决权的三分之二以上通过 |
| 49 | `company-law-2013-a122-p0-root-466` | corrected | duty / 上市公司 / 设独立董事 |
| 50 | `company-law-2013-a123-p0-root-467` | corrected | duty / 董事会秘书 / 负责公司股东大会和董事会会议的筹备、文件保管以及公司股东资料的管理办理信息披露事务等事宜 |
| 51 | `company-law-2013-a124-p0-root-468` | corrected | prohibition / 上市公司董事 / 对关联决议事项行使表决权 |
| 52 | `company-law-2013-a124-p0-root-469` | corrected | prohibition / 上市公司董事 / 代理其他董事对关联决议事项行使表决权 |
| 53 | `company-law-2013-a124-p0-root-470` | corrected | procedure / 董事会 / 由过半数无关联关系董事出席即可举行会议决议须经无关联关系董事过半数通过 |
| 54 | `company-law-2013-a124-p0-root-471` | corrected | duty / 董事会 / 在出席董事会的无关联关系董事人数不足三人时将该事项提交上市公司股东大会审议 |
| 55 | `company-law-2013-a125-p0-root-472` | corrected | other / 股份有限公司 / 将资本划分为股份每一股的金额相等 |
| 56 | `company-law-2013-a125-p1-root-473` | corrected | other / 股份有限公司 / 以股票形式表现股份 |
| 57 | `company-law-2013-a125-p1-root-474` | corrected | definition / 股票 / 公司签发的证明股东所持股份的凭证 |
| 58 | `company-law-2013-a126-p0-root-475` | corrected | duty / 股份有限公司 / 股份发行实行公平、公正原则同种类每一股份具有同等权利 |
| 59 | `company-law-2013-a126-p1-root-476` | corrected | duty / 股份有限公司 / 同次发行的同种类股票每股发行条件和价格相同 |
| 60 | `company-law-2013-a126-p1-root-477` | corrected | duty / 任何单位或者个人 / 所认购股份每股支付相同价额 |
| 61 | `company-law-2013-a127-p0-root-478` | corrected | permission / 股份有限公司 / 按票面金额确定股票发行价格 |
| 62 | `company-law-2013-a127-p0-root-479` | corrected | permission / 股份有限公司 / 超过票面金额确定股票发行价格 |
| 63 | `company-law-2013-a127-p0-root-480` | corrected | prohibition / 股份有限公司 / 股票发行价格低于票面金额 |
| 64 | `company-law-2013-a128-p0-root-481` | corrected | other / 公司 / 股票采用纸面形式或者国务院证券监督管理机构规定的其他形式 |
| 65 | `company-law-2013-a128-p1-root-482` | corrected | duty / 公司 / 在股票上载明公司名称、成立日期、股票种类、票面金额及代表股份数、股票编号 |
| 66 | `company-law-2013-a128-p2-一-483` | rejected | “公司名称”只是第128条股票应载事项的清单成员，不能独立成为规范；拒绝本碎片并并入root-482。 |
| 67 | `company-law-2013-a128-p3-二-484` | rejected | “公司成立日期”只是第128条股票应载事项的清单成员，不能独立成为规范；拒绝本碎片并并入root-482。 |
| 68 | `company-law-2013-a128-p4-三-485` | rejected | “股票种类、票面金额及代表的股份数”只是第128条股票应载事项的清单成员，不能独立成为规范；拒绝本碎片并并入root-482。 |
| 69 | `company-law-2013-a128-p5-四-486` | rejected | “股票的编号”只是第128条股票应载事项的清单成员，不能独立成为规范；拒绝本碎片并并入root-482。 |
| 70 | `company-law-2013-a128-p6-root-487` | corrected | duty / 公司 / 股票由法定代表人签名公司盖章 |
| 71 | `company-law-2013-a128-p7-root-488` | corrected | duty / 公司 / 发起人的股票标明发起人股票字样 |
| 72 | `company-law-2013-a129-p0-root-489` | corrected | permission / 公司 / 发行记名股票 |
| 73 | `company-law-2013-a129-p0-root-490` | corrected | permission / 公司 / 发行无记名股票 |
| 74 | `company-law-2013-a129-p1-root-491` | corrected | duty / 公司 / 向发起人、法人发行的股票为记名股票 |
| 75 | `company-law-2013-a129-p1-root-492` | corrected | duty / 公司 / 在向发起人、法人发行的股票上记载该发起人、法人的名称或者姓名 |
| 76 | `company-law-2013-a129-p1-root-493` | corrected | prohibition / 公司 / 另立户名或者以代表人姓名记名 |
| 77 | `company-law-2013-a130-p0-root-494` | corrected | duty / 公司 / 置备股东名册并记载股东姓名或名称及住所、所持股份数、股票编号、取得股份日期 |
| 78 | `company-law-2013-a130-p1-一-495` | rejected | “股东的姓名或者名称及住所”只是第130条股东名册应载事项的清单成员，不能独立成为规范；拒绝本碎片并并入root-494。 |
| 79 | `company-law-2013-a130-p2-二-496` | rejected | “各股东所持股份数”只是第130条股东名册应载事项的清单成员，不能独立成为规范；拒绝本碎片并并入root-494。 |
| 80 | `company-law-2013-a130-p3-三-497` | rejected | “各股东所持股票的编号”只是第130条股东名册应载事项的清单成员，不能独立成为规范；拒绝本碎片并并入root-494。 |
| 81 | `company-law-2013-a130-p4-四-498` | rejected | “各股东取得股份的日期”只是第130条股东名册应载事项的清单成员，不能独立成为规范；拒绝本碎片并并入root-494。 |
| 82 | `company-law-2013-a130-p5-root-499` | corrected | duty / 公司 / 发行无记名股票时记载股票数量、编号及发行日期 |
| 83 | `company-law-2013-a131-p0-root-500` | corrected | permission / 国务院 / 对公司发行本法规定以外的其他种类的股份另行作出规定 |
| 84 | `company-law-2013-a132-p0-root-501` | corrected | duty / 股份有限公司 / 成立后即向股东正式交付股票 |
| 85 | `company-law-2013-a132-p0-root-502` | corrected | prohibition / 公司 / 公司成立前向股东交付股票 |
| 86 | `company-law-2013-a133-p0-root-503` | corrected | duty / 股东大会 / 对公司发行新股的新股种类及数额、发行价格、起止日期、向原有股东发行新股的种类及数额作出决议 |
| 87 | `company-law-2013-a133-p1-一-504` | rejected | “新股种类及数额”只是第133条股东大会决议事项清单成员，不是独立动作；拒绝本碎片并并入root-503。 |
| 88 | `company-law-2013-a133-p2-二-505` | rejected | “新股发行价格”只是第133条股东大会决议事项清单成员，不是独立动作；拒绝本碎片并并入root-503。 |
| 89 | `company-law-2013-a133-p3-三-506` | rejected | “新股发行的起止日期”只是第133条股东大会决议事项清单成员，不是独立动作；拒绝本碎片并并入root-503。 |
| 90 | `company-law-2013-a133-p4-四-507` | rejected | “向原有股东发行新股的种类及数额”只是第133条股东大会决议事项清单成员，不是独立动作；拒绝本碎片并并入root-503。 |
| 91 | `company-law-2013-a134-p0-root-508` | corrected | duty / 公司 / 公告新股招股说明书和财务会计报告并制作认股书 |
| 92 | `company-law-2013-a134-p1-root-509` | corrected | procedure / 公司 / 公开发行新股时适用本法第八十七条、第八十八条的规定 |
| 93 | `company-law-2013-a135-p0-root-510` | corrected | permission / 公司 / 根据公司经营情况和财务状况确定新股作价方案 |
| 94 | `company-law-2013-a136-p0-root-511` | corrected | duty / 公司 / 发行新股募足股款后向公司登记机关办理变更登记并公告 |
| 95 | `company-law-2013-a137-p0-root-512` | corrected | permission / 股东 / 依法转让持有的股份 |
| 96 | `company-law-2013-a138-p0-root-513` | corrected | duty / 股东 / 在依法设立的证券交易场所或者按照国务院规定的其他方式转让股份 |
| 97 | `company-law-2013-a139-p0-root-514` | corrected | procedure / 股东 / 记名股票以背书方式或者法律、行政法规规定的其他方式转让 |
| 98 | `company-law-2013-a139-p0-root-515` | corrected | duty / 公司 / 记名股票转让后将受让人的姓名或者名称及住所记载于股东名册 |
| 99 | `company-law-2013-a139-p1-root-516` | corrected | prohibition / 公司 / 在股东大会召开前二十日内或者分配股利基准日前五日内进行股东名册变更登记 |
| 100 | `company-law-2013-a139-p1-root-517` | corrected | procedure / 公司 / 法律对上市公司股东名册变更登记另有规定时从其规定 |

## 四、需工程层跟进的拆分缺口

- 第109条：root-421保留“设董事长一人”，“可以设副董事长”权限建议另例；root-423保留召集主持，检查决议实施建议另例。
- 第110条：root-426在单行完整保留年度会议频次和十日通知，工程上建议拆为两条。
- 第112条：root-434包含委托权限与授权范围载明义务，工程上建议拆分为两条。
- 第122条：root-466保留“设独立董事”，“具体办法由国务院规定”建议另例。
- 第134、136条：公告与制作认股书、变更登记与公告，分别可在工程层拆为独立动作；本报告单行未丢弃任一动作。
- 上述缺口是每行一个corrected_template的表示限制，不是对原文规范的否定；12个清单成员已通过rejected明确并入主干。

## 五、校验与限制

- JSONL共100行，norm_id顺序与输入完全一致且100%唯一；输入、输出逐行一一对应，无遗漏。
- 100/100原引文均可在对应normalized条文段落中定位；corrected_quote仅为去掉条号或收窄到分句，未创造新文本。
- 本报告只复核分配切片，不推断全库错误率；未修改inventory、黄金集、源码或Lean文件。
- 机器可读的完整修正模板、适用性、证据与官方链接见 [norm-c073.jsonl](<reviews/round2/norm-review/results/norm-c073.jsonl>)。
