# norm-c080 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c080.jsonl](<reviews/round2/norm-review/slices-compact/norm-c080.jsonl>) 全部 **100** 个实例，均为《中华人民共和国公司法》2018年文本第96—126条。
- 逐条比对 [company-law-2018.json](<data/normalized/company-law-2018.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的template、applicability、span、inherited_from与table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片；本片仍出现同类“对象/法源冒充主体、整句条件、动作残片、清单成员误升格”缺陷。
- 引文核验：100/100原quote与inventory span及normalized条文连续子串一致；本片全部region=main、table={}。corrected_quote仅用于第100条条件清单合并、同句多规则拆分引文及第126条补全同段义务。
- 官方文本链接取自normalized的source.detail_url：https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1cc98ad81134 。本轮按仓内2018年历史版本快照复核，不用2023年公司法内容回灌。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 92 |
| rejected | 7 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **90**，medium **10**，low **0**。92个corrected模板ID均唯一；非空继承均为完整norm_id且无自引用。

## 三、主要缺陷与处理

1. **主体错配**：第97、103、106、108—112、117—119、124条等多处把股东、董事、监事会、秘书等具体主体标为“公司”“企业”“法律”或“未标明”，均按条文主语/职责主体改正。
2. **模态与阶段**：表决权、累积投票制定义、股份凭证定义等由other/permission改为right/definition；会议通知、提案通知保持service，组织权限与责任规则以general表示，替代履职规则以execution表示。
3. **动作残片与条号污染**：清除“第X条”“一/二/也/代理人/出席会议的董事”等残片；补全第110条会议频率、第126条同段认购价额义务。
4. **条件、例外与继承**：删除定义、法律效果和整句自指条件；第103条无表决权与特别决议、第112条异议免责、第119条章程未尽事项分别进入priority/exceptions；转引条款继承对应第37、45、46、49、52、53、54条规范。
5. **拆分、合并与拒绝**：第100条六项临时会议条件并入root-383，拒绝384—389六个清单成员；第104条root-407与root-408同span同规则，拒绝动作残片root-407；第106、107、112、117、119、124条同句多主体/多动作以corrected_quote分句并保留完整适用条件。
6. **同句多义务的表示限制**：第109、110、113、117、122、123、126条部分同句包含不同模态或不同主体。每行只能给一个corrected_template，本报告在action_text/conditions中保全全部内容，并在evidence提示工程层继续拆分，未丢弃规范内容。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `company-law-2018-a96-p0-root-377` | company-law-2018 / 96 | corrected | high | duty / 股份有限公司 / 将公司章程、股东名册、公司债券存根、股东大会会议记录、董事会会议记录、监事会会议记录、财务会计报告置备于本公司 |
| 2 | `company-law-2018-a97-p0-root-378` | company-law-2018 / 97 | corrected | high | right / 股东 / 查阅公司章程、股东名册、公司债券存根、股东大会会议记录、董事会会议决议、监事会会议决议、财务会计报告；对公司的经营提出建议或者质询 |
| 3 | `company-law-2018-a98-p0-root-379` | company-law-2018 / 98 | corrected | high | other / 股份有限公司股东大会 / 由全体股东组成 |
| 4 | `company-law-2018-a98-p0-root-380` | company-law-2018 / 98 | corrected | high | other / 股东大会 / 是公司的权力机构，依照本法行使职权 |
| 5 | `company-law-2018-a99-p0-root-381` | company-law-2018 / 99 | corrected | high | procedure / 股份有限公司股东大会 / 适用本法第三十七条第一款关于有限责任公司股东会职权的规定 |
| 6 | `company-law-2018-a100-p0-root-382` | company-law-2018 / 100 | corrected | high | duty / 股份有限公司 / 每年召开一次股东大会年会 |
| 7 | `company-law-2018-a100-p0-root-383` | company-law-2018 / 100 | corrected | high | duty / 股份有限公司 / 在两个月内召开临时股东大会 |
| 8 | `company-law-2018-a100-p1-一-384` | company-law-2018 / 100 | rejected | high | 第一百条第一项只是临时股东大会召开条件的清单成员，已并入root-383的条件；独立other实例割裂同一义务，拒绝。 |
| 9 | `company-law-2018-a100-p2-二-385` | company-law-2018 / 100 | rejected | high | 第一百条第二项只是临时股东大会召开条件的清单成员，已并入root-383的条件；独立other实例割裂同一义务，拒绝。 |
| 10 | `company-law-2018-a100-p3-三-386` | company-law-2018 / 100 | rejected | high | 第一百条第三项只是临时股东大会召开条件的清单成员，已并入root-383的条件；股东是请求权人，不是规范主体，拒绝独立实例。 |
| 11 | `company-law-2018-a100-p4-四-387` | company-law-2018 / 100 | rejected | high | 第一百条第四项只是临时股东大会召开条件的清单成员，已并入root-383的条件；独立other实例不构成完整规范，拒绝。 |
| 12 | `company-law-2018-a100-p5-五-388` | company-law-2018 / 100 | rejected | high | 第一百条第五项只是临时股东大会召开条件的清单成员，已并入root-383的条件；独立other实例不构成完整规范，拒绝。 |
| 13 | `company-law-2018-a100-p6-六-389` | company-law-2018 / 100 | rejected | high | 第一百条第六项只是临时股东大会召开条件的清单成员，已并入root-383的条件；独立other实例不构成完整规范，拒绝。 |
| 14 | `company-law-2018-a101-p0-root-390` | company-law-2018 / 101 | corrected | high | procedure / 董事会、董事长 / 董事会召集股东大会会议，董事长主持 |
| 15 | `company-law-2018-a101-p0-root-391` | company-law-2018 / 101 | corrected | high | procedure / 副董事长 / 主持股东大会会议 |
| 16 | `company-law-2018-a101-p0-root-392` | company-law-2018 / 101 | corrected | high | procedure / 半数以上董事 / 共同推举一名董事主持股东大会会议 |
| 17 | `company-law-2018-a101-p1-root-393` | company-law-2018 / 101 | corrected | high | duty / 监事会 / 及时召集和主持股东大会会议 |
| 18 | `company-law-2018-a101-p1-root-394` | company-law-2018 / 101 | corrected | high | permission / 连续九十日以上单独或者合计持有公司百分之十以上股份的股东 / 自行召集和主持股东大会会议 |
| 19 | `company-law-2018-a102-p0-root-395` | company-law-2018 / 102 | corrected | high | duty / 股份有限公司 / 将会议召开的时间、地点和审议的事项通知各股东 |
| 20 | `company-law-2018-a102-p0-root-396` | company-law-2018 / 102 | corrected | high | duty / 股份有限公司 / 通知各股东 |
| 21 | `company-law-2018-a102-p0-root-397` | company-law-2018 / 102 | corrected | high | duty / 股份有限公司 / 公告会议召开的时间、地点和审议事项 |
| 22 | `company-law-2018-a102-p1-root-398` | company-law-2018 / 102 | corrected | high | permission / 单独或者合计持有公司百分之三以上股份的股东 / 提出临时提案并书面提交董事会 |
| 23 | `company-law-2018-a102-p1-root-399` | company-law-2018 / 102 | corrected | high | duty / 董事会 / 通知其他股东，并将该临时提案提交股东大会审议 |
| 24 | `company-law-2018-a102-p1-root-400` | company-law-2018 / 102 | corrected | high | duty / 提出临时提案的股东 / 确保临时提案的内容属于股东大会职权范围，并有明确议题和具体决议事项 |
| 25 | `company-law-2018-a102-p2-root-401` | company-law-2018 / 102 | corrected | high | prohibition / 股东大会 / 对前两款通知中未列明的事项作出决议 |
| 26 | `company-law-2018-a102-p3-root-402` | company-law-2018 / 102 | corrected | high | duty / 无记名股票持有人 / 将股票交存于公司 |
| 27 | `company-law-2018-a103-p0-root-403` | company-law-2018 / 103 | corrected | high | right / 股东 / 按每一股份一表决权行使表决权 |
| 28 | `company-law-2018-a103-p0-root-404` | company-law-2018 / 103 | corrected | high | other / 公司 / 本公司股份没有表决权 |
| 29 | `company-law-2018-a103-p1-root-405` | company-law-2018 / 103 | corrected | high | procedure / 股东大会 / 作出决议 |
| 30 | `company-law-2018-a103-p1-root-406` | company-law-2018 / 103 | corrected | high | procedure / 股东大会 / 作出决议 |
| 31 | `company-law-2018-a104-p0-root-407` | company-law-2018 / 104 | rejected | high | 与root-408引文、span完全相同；root-407把条件前缀残片“经股东大会作出决议的董事会”当作动作，是同一规则的错误重复实例，拒绝。 |
| 32 | `company-law-2018-a104-p0-root-408` | company-law-2018 / 104 | corrected | high | duty / 董事会 / 及时召集股东大会会议，由股东大会就上述事项进行表决 |
| 33 | `company-law-2018-a105-p0-root-409` | company-law-2018 / 105 | corrected | high | permission / 股东大会 / 实行累积投票制 |
| 34 | `company-law-2018-a105-p1-root-410` | company-law-2018 / 105 | corrected | high | definition / 累积投票制 / 累积投票制是指股东大会选举董事或者监事时，每一股份拥有与应选董事或者监事人数相同的表决权，股东拥有的表决权可以集中使用 |
| 35 | `company-law-2018-a106-p0-root-411` | company-law-2018 / 106 | corrected | high | permission / 股东 / 委托代理人出席股东大会会议 |
| 36 | `company-law-2018-a106-p0-root-412` | company-law-2018 / 106 | corrected | high | duty / 代理人 / 向公司提交股东授权委托书，并在授权范围内行使表决权 |
| 37 | `company-law-2018-a107-p0-root-413` | company-law-2018 / 107 | corrected | high | duty / 股东大会 / 对所议事项的决定作成会议记录 |
| 38 | `company-law-2018-a107-p0-root-414` | company-law-2018 / 107 | corrected | high | duty / 主持人、出席会议的董事 / 在会议记录上签名 |
| 39 | `company-law-2018-a107-p0-root-415` | company-law-2018 / 107 | corrected | high | duty / 股东大会 / 将会议记录与出席股东的签名册及代理出席的委托书一并保存 |
| 40 | `company-law-2018-a108-p0-root-416` | company-law-2018 / 108 | corrected | high | duty / 股份有限公司 / 设董事会，其成员为五人至十九人 |
| 41 | `company-law-2018-a108-p1-root-417` | company-law-2018 / 108 | corrected | high | permission / 股份有限公司董事会 / 接纳公司职工代表为董事会成员 |
| 42 | `company-law-2018-a108-p1-root-418` | company-law-2018 / 108 | corrected | high | procedure / 公司职工 / 通过职工代表大会、职工大会或者其他形式民主选举董事会中的职工代表 |
| 43 | `company-law-2018-a108-p2-root-419` | company-law-2018 / 108 | corrected | high | procedure / 股份有限公司董事 / 适用本法第四十五条关于董事任期的规定 |
| 44 | `company-law-2018-a108-p3-root-420` | company-law-2018 / 108 | corrected | high | procedure / 股份有限公司董事会 / 适用本法第四十六条关于董事会职权的规定 |
| 45 | `company-law-2018-a109-p0-root-421` | company-law-2018 / 109 | corrected | medium | duty / 股份有限公司董事会 / 设董事长一人；可以设副董事长 |
| 46 | `company-law-2018-a109-p0-root-422` | company-law-2018 / 109 | corrected | high | procedure / 董事会 / 以全体董事的过半数选举产生董事长和副董事长 |
| 47 | `company-law-2018-a109-p1-root-423` | company-law-2018 / 109 | corrected | high | duty / 董事长 / 召集和主持董事会会议，检查董事会决议的实施情况 |
| 48 | `company-law-2018-a109-p1-root-424` | company-law-2018 / 109 | corrected | medium | duty / 副董事长 / 协助董事长工作；董事长不能履行职务或者不履行职务时履行董事长职务 |
| 49 | `company-law-2018-a109-p1-root-425` | company-law-2018 / 109 | corrected | high | procedure / 半数以上董事 / 共同推举一名董事履行董事长职务 |
| 50 | `company-law-2018-a110-p0-root-426` | company-law-2018 / 110 | corrected | medium | duty / 董事会 / 每年度至少召开两次会议，并于会议召开十日前通知全体董事和监事 |
| 51 | `company-law-2018-a110-p1-root-427` | company-law-2018 / 110 | corrected | high | permission / 代表十分之一以上表决权的股东、三分之一以上董事或者监事会 / 提议召开董事会临时会议 |
| 52 | `company-law-2018-a110-p1-root-428` | company-law-2018 / 110 | corrected | high | duty / 董事长 / 召集和主持董事会会议 |
| 53 | `company-law-2018-a110-p2-root-429` | company-law-2018 / 110 | corrected | high | permission / 董事会 / 另定召集董事会的通知方式和通知时限 |
| 54 | `company-law-2018-a111-p0-root-430` | company-law-2018 / 111 | corrected | high | procedure / 董事会 / 举行董事会会议 |
| 55 | `company-law-2018-a111-p0-root-431` | company-law-2018 / 111 | corrected | high | procedure / 董事会 / 作出决议 |
| 56 | `company-law-2018-a111-p1-root-432` | company-law-2018 / 111 | corrected | high | procedure / 董事 / 按一人一票行使表决权 |
| 57 | `company-law-2018-a112-p0-root-433` | company-law-2018 / 112 | corrected | high | duty / 董事 / 本人出席董事会会议 |
| 58 | `company-law-2018-a112-p0-root-434` | company-law-2018 / 112 | corrected | medium | permission / 董事 / 书面委托其他董事代为出席，委托书中载明授权范围 |
| 59 | `company-law-2018-a112-p1-root-435` | company-law-2018 / 112 | corrected | high | duty / 董事会 / 对会议所议事项的决定作成会议记录 |
| 60 | `company-law-2018-a112-p1-root-436` | company-law-2018 / 112 | corrected | high | duty / 出席会议的董事 / 在会议记录上签名 |
| 61 | `company-law-2018-a112-p2-root-437` | company-law-2018 / 112 | corrected | high | liability / 董事 / 对董事会的决议承担责任 |
| 62 | `company-law-2018-a112-p2-root-438` | company-law-2018 / 112 | corrected | high | liability / 参与决议的董事 / 对公司负赔偿责任 |
| 63 | `company-law-2018-a112-p2-root-439` | company-law-2018 / 112 | corrected | high | permission / 该董事 / 免除责任 |
| 64 | `company-law-2018-a113-p0-root-440` | company-law-2018 / 113 | corrected | medium | procedure / 股份有限公司、董事会 / 设经理，由董事会决定聘任或者解聘 |
| 65 | `company-law-2018-a113-p1-root-441` | company-law-2018 / 113 | corrected | high | procedure / 股份有限公司经理 / 适用本法第四十九条关于经理职权的规定 |
| 66 | `company-law-2018-a114-p0-root-442` | company-law-2018 / 114 | corrected | high | permission / 公司董事会 / 决定由董事会成员兼任经理 |
| 67 | `company-law-2018-a115-p0-root-443` | company-law-2018 / 115 | confirmed_correct | high | 第115条主体“公司”、禁止模态、行为“直接或者通过子公司向董事、监事、高级管理人员提供借款”、阶段general及空条件/例外均正确。 |
| 68 | `company-law-2018-a116-p0-root-444` | company-law-2018 / 116 | corrected | high | duty / 公司 / 定期向股东披露董事、监事、高级管理人员从公司获得报酬的情况 |
| 69 | `company-law-2018-a117-p0-root-445` | company-law-2018 / 117 | corrected | medium | duty / 股份有限公司 / 设监事会，其成员不得少于三人 |
| 70 | `company-law-2018-a117-p1-root-446` | company-law-2018 / 117 | corrected | high | duty / 股份有限公司 / 使监事会包括股东代表和适当比例的公司职工代表 |
| 71 | `company-law-2018-a117-p1-root-447` | company-law-2018 / 117 | corrected | high | prohibition / 股份有限公司 / 将监事会职工代表比例降至三分之一以下 |
| 72 | `company-law-2018-a117-p1-root-448` | company-law-2018 / 117 | corrected | high | procedure / 公司职工 / 通过职工代表大会、职工大会或者其他形式民主选举监事会中的职工代表 |
| 73 | `company-law-2018-a117-p2-root-449` | company-law-2018 / 117 | corrected | medium | duty / 股份有限公司监事会 / 设主席一人；可以设副主席 |
| 74 | `company-law-2018-a117-p2-root-450` | company-law-2018 / 117 | corrected | high | procedure / 全体监事 / 以过半数选举产生监事会主席和副主席 |
| 75 | `company-law-2018-a117-p2-root-451` | company-law-2018 / 117 | corrected | high | duty / 监事会主席 / 召集和主持监事会会议 |
| 76 | `company-law-2018-a117-p2-root-452` | company-law-2018 / 117 | corrected | high | procedure / 监事会副主席 / 召集和主持监事会会议 |
| 77 | `company-law-2018-a117-p2-root-453` | company-law-2018 / 117 | corrected | high | procedure / 半数以上监事 / 共同推举一名监事召集和主持监事会会议 |
| 78 | `company-law-2018-a117-p3-root-454` | company-law-2018 / 117 | corrected | high | prohibition / 董事、高级管理人员 / 兼任监事 |
| 79 | `company-law-2018-a117-p4-root-455` | company-law-2018 / 117 | corrected | high | procedure / 股份有限公司监事 / 适用本法第五十二条关于监事任期的规定 |
| 80 | `company-law-2018-a118-p0-root-456` | company-law-2018 / 118 | corrected | high | procedure / 股份有限公司监事会 / 适用本法第五十三条、第五十四条关于监事会职权的规定 |
| 81 | `company-law-2018-a118-p1-root-457` | company-law-2018 / 118 | corrected | high | duty / 公司 / 承担监事会行使职权所必需的费用 |
| 82 | `company-law-2018-a119-p0-root-458` | company-law-2018 / 119 | corrected | high | duty / 监事会 / 每六个月至少召开一次会议 |
| 83 | `company-law-2018-a119-p0-root-459` | company-law-2018 / 119 | corrected | high | permission / 监事 / 提议召开临时监事会会议 |
| 84 | `company-law-2018-a119-p1-root-460` | company-law-2018 / 119 | corrected | high | procedure / 股份有限公司 / 由公司章程规定监事会的议事方式和表决程序 |
| 85 | `company-law-2018-a119-p2-root-461` | company-law-2018 / 119 | corrected | high | procedure / 监事会 / 通过决议 |
| 86 | `company-law-2018-a119-p3-root-462` | company-law-2018 / 119 | corrected | high | duty / 监事会 / 对所议事项的决定作成会议记录 |
| 87 | `company-law-2018-a119-p3-root-463` | company-law-2018 / 119 | corrected | high | duty / 出席会议的监事 / 在会议记录上签名 |
| 88 | `company-law-2018-a120-p0-root-464` | company-law-2018 / 120 | corrected | high | definition / 上市公司 / 上市公司是指其股票在证券交易所上市交易的股份有限公司 |
| 89 | `company-law-2018-a121-p0-root-465` | company-law-2018 / 121 | corrected | high | duty / 上市公司 / 由股东大会作出决议，并经出席会议的股东所持表决权的三分之二以上通过 |
| 90 | `company-law-2018-a122-p0-root-466` | company-law-2018 / 122 | corrected | medium | duty / 上市公司 / 设独立董事 |
| 91 | `company-law-2018-a123-p0-root-467` | company-law-2018 / 123 | corrected | medium | duty / 上市公司董事会秘书 / 负责公司股东大会和董事会会议的筹备、文件保管以及公司股东资料的管理，办理信息披露事务等事宜 |
| 92 | `company-law-2018-a124-p0-root-468` | company-law-2018 / 124 | corrected | high | prohibition / 上市公司董事 / 对该项决议行使表决权 |
| 93 | `company-law-2018-a124-p0-root-469` | company-law-2018 / 124 | corrected | high | prohibition / 上市公司董事 / 代理其他董事行使表决权 |
| 94 | `company-law-2018-a124-p0-root-470` | company-law-2018 / 124 | corrected | high | procedure / 无关联关系董事 / 由过半数无关联关系董事出席举行董事会会议，决议经无关联关系董事过半数通过 |
| 95 | `company-law-2018-a124-p0-root-471` | company-law-2018 / 124 | corrected | high | duty / 董事会 / 将该事项提交上市公司股东大会审议 |
| 96 | `company-law-2018-a125-p0-root-472` | company-law-2018 / 125 | corrected | high | other / 股份有限公司 / 将资本划分为股份，每一股的金额相等 |
| 97 | `company-law-2018-a125-p1-root-473` | company-law-2018 / 125 | corrected | high | other / 股份有限公司 / 股份采取股票的形式 |
| 98 | `company-law-2018-a125-p1-root-474` | company-law-2018 / 125 | corrected | high | definition / 股票 / 股票是公司签发的证明股东所持股份的凭证 |
| 99 | `company-law-2018-a126-p0-root-475` | company-law-2018 / 126 | corrected | high | duty / 股份有限公司 / 实行公平、公正的股份发行原则，并保障同种类的每一股份具有同等权利 |
| 100 | `company-law-2018-a126-p1-root-476` | company-law-2018 / 126 | corrected | medium | duty / 股份有限公司、认购股份的单位或者个人 / 按相同发行条件和价格发行同次发行的同种类股票；认购股份的每一股支付相同价额 |

## 五、校验与限制

- JSONL共100行，norm_id顺序与输入完全一致且100%唯一；每条均含norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected行的template与applicability成对且字段完整；confirmed_correct与rejected行的修正模板、适用性、引文均为null。
- 本轮只复核分配切片，不推断全库错误率；未修改inventory、黄金集、源码、normalized原文或Lean文件。完整机器可读修正见 [norm-c080.jsonl](<reviews/round2/norm-review/results/norm-c080.jsonl>)。
