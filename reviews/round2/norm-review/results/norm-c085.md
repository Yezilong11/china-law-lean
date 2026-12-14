# norm-c085 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c085.jsonl](<reviews/round2/norm-review/slices-compact/norm-c085.jsonl>) 全部 **100** 个实例，均为《中华人民共和国公司法》2023年文本第47—67条。
- 逐条比对 [company-law-2023.json](<data/normalized/company-law-2023.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片，但本片同样存在“法源/审查对象冒充主体、整句自指条件、动作残片、错误继承、清单成员误升格”等同类问题。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；本片全部 region=main、table={}。因此所有 corrected_quote 均为 null。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?id=ff8081818c9108eb018cb6922f750c07)。
- 版本提示：normalized 元数据为 official_status=有效、effective=2024-07-01；本报告按仓内2023年修订文本复核。
- 材料差异：skipped-fragments报告统计 company-law-2023 有5个 table 隔离碎片，但当前 inventory_v2 的该文档 skipped_fragments=[]；本片100条均来自 main 区，不受该差异影响。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 96 |
| rejected | 2 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 95 |
| medium | 5 |
| low | 0 |

修正模板ID共 96 个且全部唯一；非空继承引用均为本片或本仓库已存在 norm_id，无自引用。

## 三、主要缺陷与处理

1. **主体错配**：第47—57条多处把股东、董事会、负有责任的董事、公司其他股东等义务主体标为“公司”“法律、行政法规”“机构”或“未标明”；第58—67条又把股东会、董事会、出席会议股东等标为“公司”或“未标明”，均按条文主语/职责主体改正。
2. **模态与阶段**：第48条评估作价被动句保留未标明主体；第50、51、53条责任规则由 procedure/duty 改为 liability；第52、57条诉讼与异议规则阶段改为 review；第67条设董事会由 other 改为 duty。
3. **动作残片与条号污染**：清除“第X条”“一/二/也/除/外还/通知通知”等残片；第48条 root-136、root-137只是非货币财产出资权限的条件/重复残片，拒绝独立成例并并入root-135。
4. **条件、例外与继承**：删除“下列”和整句自指条件；补入第51条发现未出资、第52条宽限期届满、第53条损害结果、第57条不正当目的等实质条件；第59、67条并列职权均继承各自主干，不再错误继承前一个并列项目。
5. **同句多规则的表示限制**：第49条补足缴纳与赔偿、第51条核查与催缴、第52条失权权限与书面形式、第57条拒绝权限与答复义务、第64条会议记录与签名、第67条经理与副经理聘任，均以动作和条件保留规范内容；第67条 root-228 的经理提名条件已限定到副经理、财务负责人动作，工程层可再拆分。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `company-law-2023-a47-p0-root-132` | company-law-2023 / 47 | corrected | high | duty / 股东 / 按照公司章程的规定自公司成立之日起五年内缴足认缴的出资额 |
| 2 | `company-law-2023-a47-p1-root-133` | company-law-2023 / 47 | corrected | high | procedure / 未标明 / 适用法律、行政法规以及国务院决定对有限责任公司注册资本实缴、注册资本最低限额、股东出资期限的规定 |
| 3 | `company-law-2023-a48-p0-root-134` | company-law-2023 / 48 | corrected | high | permission / 股东 / 用货币出资 |
| 4 | `company-law-2023-a48-p0-root-135` | company-law-2023 / 48 | corrected | high | permission / 股东 / 用实物、知识产权、土地使用权、股权、债权等可以用货币估价并可以依法转让的非货币财产作价出资 |
| 5 | `company-law-2023-a48-p0-root-136` | company-law-2023 / 48 | rejected | high | “用货币估价”只是第48条前款非货币财产出资权限的成立条件，已并入root-135；独立权限实例割裂条件与主规则。 |
| 6 | `company-law-2023-a48-p0-root-137` | company-law-2023 / 48 | rejected | high | “依法转让的非货币财产作价出资”与root-135的许可对象重叠，且遗漏可用货币估价条件；作为重复残片拒绝，完整规则由root-135承载。 |
| 7 | `company-law-2023-a48-p0-root-138` | company-law-2023 / 48 | corrected | high | prohibition / 股东 / 以法律、行政法规规定不得作为出资的财产出资 |
| 8 | `company-law-2023-a48-p1-root-139` | company-law-2023 / 48 | corrected | medium | duty / 未标明 / 对作为出资的非货币财产评估作价，核实财产 |
| 9 | `company-law-2023-a48-p1-root-140` | company-law-2023 / 48 | corrected | medium | prohibition / 未标明 / 高估或者低估作为出资的非货币财产的作价 |
| 10 | `company-law-2023-a48-p1-root-141` | company-law-2023 / 48 | corrected | high | procedure / 未标明 / 适用法律、行政法规对评估作价的规定 |
| 11 | `company-law-2023-a49-p0-root-142` | company-law-2023 / 49 | corrected | high | duty / 股东 / 按期足额缴纳公司章程规定的各自所认缴的出资额 |
| 12 | `company-law-2023-a49-p1-root-143` | company-law-2023 / 49 | corrected | high | duty / 股东 / 将货币出资足额存入有限责任公司在银行开设的账户 |
| 13 | `company-law-2023-a49-p1-root-144` | company-law-2023 / 49 | corrected | high | duty / 股东 / 依法办理非货币财产的财产权转移手续 |
| 14 | `company-law-2023-a49-p2-root-145` | company-law-2023 / 49 | corrected | high | duty / 股东 / 向公司足额缴纳出资 |
| 15 | `company-law-2023-a49-p2-root-146` | company-law-2023 / 49 | corrected | high | liability / 股东 / 对给公司造成的损失承担赔偿责任 |
| 16 | `company-law-2023-a50-p0-root-147` | company-law-2023 / 50 | corrected | high | liability / 设立时的其他股东与该股东 / 在出资不足的范围内承担连带责任 |
| 17 | `company-law-2023-a51-p0-root-148` | company-law-2023 / 51 | corrected | high | duty / 董事会 / 对股东的出资情况进行核查 |
| 18 | `company-law-2023-a51-p0-root-149` | company-law-2023 / 51 | corrected | high | duty / 公司 / 向该股东发出书面催缴书，催缴出资 |
| 19 | `company-law-2023-a51-p1-root-150` | company-law-2023 / 51 | corrected | high | liability / 负有责任的董事 / 承担赔偿责任 |
| 20 | `company-law-2023-a52-p0-root-151` | company-law-2023 / 52 | confirmed_correct | high | 第52条前句权限主体为公司，动作“载明缴纳出资的宽限期”、两项前提条件、执行阶段及空时间范围均与原文一致。 |
| 21 | `company-law-2023-a52-p0-root-152` | company-law-2023 / 52 | corrected | high | prohibition / 公司 / 宽限期自公司发出催缴书之日起少于六十日 |
| 22 | `company-law-2023-a52-p0-root-153` | company-law-2023 / 52 | corrected | high | permission / 公司 / 向该股东发出失权通知 |
| 23 | `company-law-2023-a52-p0-root-154` | company-law-2023 / 52 | corrected | high | duty / 公司 / 以书面形式发出失权通知 |
| 24 | `company-law-2023-a52-p0-root-155` | company-law-2023 / 52 | corrected | high | other / 该股东 / 丧失其未缴纳出资的股权 |
| 25 | `company-law-2023-a52-p1-root-156` | company-law-2023 / 52 | corrected | high | duty / 公司 / 依法转让丧失的股权，或者相应减少注册资本并注销该股权 |
| 26 | `company-law-2023-a52-p1-root-157` | company-law-2023 / 52 | corrected | high | duty / 公司其他股东 / 按照其出资比例足额缴纳相应出资 |
| 27 | `company-law-2023-a52-p2-root-158` | company-law-2023 / 52 | corrected | high | duty / 股东 / 自接到失权通知之日起三十日内向人民法院提起诉讼 |
| 28 | `company-law-2023-a53-p0-root-159` | company-law-2023 / 53 | corrected | high | prohibition / 股东 / 抽逃出资 |
| 29 | `company-law-2023-a53-p1-root-160` | company-law-2023 / 53 | corrected | high | duty / 股东 / 返还抽逃的出资 |
| 30 | `company-law-2023-a53-p1-root-161` | company-law-2023 / 53 | corrected | high | liability / 负有责任的董事、监事、高级管理人员 / 与该股东承担连带赔偿责任 |
| 31 | `company-law-2023-a54-p0-root-162` | company-law-2023 / 54 | corrected | high | right / 公司或者已到期债权的债权人 / 要求已认缴出资但未届出资期限的股东提前缴纳出资 |
| 32 | `company-law-2023-a55-p0-root-163` | company-law-2023 / 55 | corrected | high | duty / 有限责任公司 / 向股东签发出资证明书，记载下列事项 |
| 33 | `company-law-2023-a55-p1-一-164` | company-law-2023 / 55 | corrected | high | duty / 有限责任公司 / 在出资证明书中记载公司名称 |
| 34 | `company-law-2023-a55-p2-二-165` | company-law-2023 / 55 | corrected | high | duty / 有限责任公司 / 在出资证明书中记载公司成立日期 |
| 35 | `company-law-2023-a55-p3-三-166` | company-law-2023 / 55 | corrected | high | duty / 有限责任公司 / 在出资证明书中记载公司注册资本 |
| 36 | `company-law-2023-a55-p4-四-167` | company-law-2023 / 55 | corrected | high | duty / 有限责任公司 / 在出资证明书中记载股东的姓名或者名称、认缴和实缴的出资额、出资方式和出资日期 |
| 37 | `company-law-2023-a55-p5-五-168` | company-law-2023 / 55 | corrected | high | duty / 有限责任公司 / 在出资证明书中记载出资证明书的编号和核发日期 |
| 38 | `company-law-2023-a55-p6-root-169` | company-law-2023 / 55 | corrected | high | duty / 法定代表人、公司 / 由法定代表人签名并由公司盖章 |
| 39 | `company-law-2023-a56-p0-root-170` | company-law-2023 / 56 | corrected | high | duty / 有限责任公司 / 置备股东名册，记载下列事项 |
| 40 | `company-law-2023-a56-p1-一-171` | company-law-2023 / 56 | corrected | high | duty / 有限责任公司 / 在股东名册中记载股东的姓名或者名称及住所 |
| 41 | `company-law-2023-a56-p2-二-172` | company-law-2023 / 56 | corrected | high | duty / 有限责任公司 / 在股东名册中记载股东认缴和实缴的出资额、出资方式和出资日期 |
| 42 | `company-law-2023-a56-p3-三-173` | company-law-2023 / 56 | corrected | high | duty / 有限责任公司 / 在股东名册中记载出资证明书编号 |
| 43 | `company-law-2023-a56-p4-四-174` | company-law-2023 / 56 | corrected | high | duty / 有限责任公司 / 在股东名册中记载取得和丧失股东资格的日期 |
| 44 | `company-law-2023-a56-p5-root-175` | company-law-2023 / 56 | corrected | high | permission / 记载于股东名册的股东 / 依股东名册主张行使股东权利 |
| 45 | `company-law-2023-a57-p0-root-176` | company-law-2023 / 57 | corrected | high | right / 股东 / 查阅、复制公司章程、股东名册、股东会会议记录、董事会会议决议、监事会会议决议和财务会计报告 |
| 46 | `company-law-2023-a57-p1-root-177` | company-law-2023 / 57 | corrected | high | permission / 股东 / 要求查阅公司会计账簿、会计凭证 |
| 47 | `company-law-2023-a57-p1-root-178` | company-law-2023 / 57 | corrected | high | duty / 股东 / 向公司提出书面请求，说明目的 |
| 48 | `company-law-2023-a57-p1-root-179` | company-law-2023 / 57 | corrected | high | permission / 公司 / 拒绝提供查阅 |
| 49 | `company-law-2023-a57-p1-root-180` | company-law-2023 / 57 | confirmed_correct | high | 第57条第二款公司答复义务的主体、动作、两项前提、十五日期限和一般阶段均与原文一致。 |
| 50 | `company-law-2023-a57-p1-root-181` | company-law-2023 / 57 | corrected | high | right / 股东 / 向人民法院提起诉讼 |
| 51 | `company-law-2023-a57-p2-root-182` | company-law-2023 / 57 | corrected | high | permission / 股东 / 委托会计师事务所、律师事务所等中介机构查阅、复制前款规定的材料 |
| 52 | `company-law-2023-a57-p3-root-183` | company-law-2023 / 57 | corrected | high | duty / 股东及其委托的会计师事务所、律师事务所等中介机构 / 遵守有关保护国家秘密、商业秘密、个人隐私、个人信息等法律、行政法规的规定 |
| 53 | `company-law-2023-a57-p4-root-184` | company-law-2023 / 57 | corrected | high | procedure / 股东 / 适用前四款的规定查阅、复制公司全资子公司相关材料 |
| 54 | `company-law-2023-a58-p0-root-185` | company-law-2023 / 58 | corrected | high | other / 有限责任公司股东会 / 由全体股东组成 |
| 55 | `company-law-2023-a58-p0-root-186` | company-law-2023 / 58 | corrected | high | other / 股东会 / 是公司的权力机构，依照本法行使职权 |
| 56 | `company-law-2023-a59-p0-root-187` | company-law-2023 / 59 | corrected | high | procedure / 股东会 / 行使下列职权 |
| 57 | `company-law-2023-a59-p1-一-188` | company-law-2023 / 59 | corrected | high | procedure / 股东会 / 选举和更换董事、监事，决定有关董事、监事的报酬事项 |
| 58 | `company-law-2023-a59-p2-二-189` | company-law-2023 / 59 | corrected | high | procedure / 股东会 / 审议批准董事会的报告 |
| 59 | `company-law-2023-a59-p3-三-190` | company-law-2023 / 59 | corrected | high | procedure / 股东会 / 审议批准监事会的报告 |
| 60 | `company-law-2023-a59-p4-四-191` | company-law-2023 / 59 | corrected | high | procedure / 股东会 / 审议批准公司的利润分配方案和弥补亏损方案 |
| 61 | `company-law-2023-a59-p5-五-192` | company-law-2023 / 59 | corrected | high | procedure / 股东会 / 对公司增加或者减少注册资本作出决议 |
| 62 | `company-law-2023-a59-p6-六-193` | company-law-2023 / 59 | corrected | high | procedure / 股东会 / 对发行公司债券作出决议 |
| 63 | `company-law-2023-a59-p7-七-194` | company-law-2023 / 59 | corrected | high | procedure / 股东会 / 对公司合并、分立、解散、清算或者变更公司形式作出决议 |
| 64 | `company-law-2023-a59-p8-八-195` | company-law-2023 / 59 | corrected | high | procedure / 股东会 / 修改公司章程 |
| 65 | `company-law-2023-a59-p9-九-196` | company-law-2023 / 59 | corrected | high | procedure / 股东会 / 行使公司章程规定的其他职权 |
| 66 | `company-law-2023-a59-p10-root-197` | company-law-2023 / 59 | corrected | high | permission / 股东会 / 授权董事会对发行公司债券作出决议 |
| 67 | `company-law-2023-a59-p11-root-198` | company-law-2023 / 59 | corrected | high | permission / 股东 / 不召开股东会会议，直接作出决定，并由全体股东在决定文件上签名或者盖章 |
| 68 | `company-law-2023-a60-p0-root-199` | company-law-2023 / 60 | corrected | high | other / 只有一个股东的有限责任公司 / 不设股东会 |
| 69 | `company-law-2023-a60-p0-root-200` | company-law-2023 / 60 | corrected | high | duty / 股东 / 采用书面形式，并由股东签名或者盖章后置备于公司 |
| 70 | `company-law-2023-a61-p0-root-201` | company-law-2023 / 61 | corrected | high | procedure / 出资最多的股东 / 召集和主持首次股东会会议 |
| 71 | `company-law-2023-a62-p0-root-202` | company-law-2023 / 62 | corrected | high | other / 股东会会议 / 分为定期会议和临时会议 |
| 72 | `company-law-2023-a62-p1-root-203` | company-law-2023 / 62 | corrected | medium | duty / 董事会 / 按照公司章程的规定按时召开定期会议 |
| 73 | `company-law-2023-a62-p1-root-204` | company-law-2023 / 62 | corrected | medium | duty / 董事会 / 召开临时会议 |
| 74 | `company-law-2023-a63-p0-root-205` | company-law-2023 / 63 | corrected | high | procedure / 董事会、董事长 / 由董事会召集股东会会议，由董事长主持 |
| 75 | `company-law-2023-a63-p0-root-206` | company-law-2023 / 63 | corrected | high | procedure / 副董事长 / 主持股东会会议 |
| 76 | `company-law-2023-a63-p0-root-207` | company-law-2023 / 63 | corrected | high | procedure / 过半数的董事 / 共同推举一名董事主持股东会会议 |
| 77 | `company-law-2023-a63-p1-root-208` | company-law-2023 / 63 | corrected | high | procedure / 监事会 / 召集和主持股东会会议 |
| 78 | `company-law-2023-a63-p1-root-209` | company-law-2023 / 63 | corrected | high | permission / 代表十分分之一以上表决权的股东 / 自行召集和主持股东会会议 |
| 79 | `company-law-2023-a64-p0-root-210` | company-law-2023 / 64 | corrected | medium | duty / 董事会 / 于会议召开十五日前通知全体股东 |
| 80 | `company-law-2023-a64-p0-root-211` | company-law-2023 / 64 | corrected | high | other / 董事会 / 适用公司章程另有规定或者全体股东另有约定的通知期限 |
| 81 | `company-law-2023-a64-p1-root-212` | company-law-2023 / 64 | corrected | high | duty / 股东会 / 对所议事项的决定作成会议记录 |
| 82 | `company-law-2023-a64-p1-root-213` | company-law-2023 / 64 | corrected | high | duty / 出席会议的股东 / 在会议记录上签名或者盖章 |
| 83 | `company-law-2023-a65-p0-root-214` | company-law-2023 / 65 | corrected | high | right / 股东 / 按照出资比例行使表决权 |
| 84 | `company-law-2023-a65-p0-root-215` | company-law-2023 / 65 | corrected | high | other / 股东 / 适用公司章程规定的表决权行使比例 |
| 85 | `company-law-2023-a66-p0-root-216` | company-law-2023 / 66 | corrected | high | procedure / 公司 / 由公司章程规定股东会的议事方式和表决程序 |
| 86 | `company-law-2023-a66-p1-root-217` | company-law-2023 / 66 | corrected | high | duty / 股东会 / 经代表过半数表决权的股东通过作出决议 |
| 87 | `company-law-2023-a66-p2-root-218` | company-law-2023 / 66 | corrected | high | duty / 股东会 / 经代表三分之二以上表决权的股东通过作出决议 |
| 88 | `company-law-2023-a67-p0-root-219` | company-law-2023 / 67 | corrected | high | duty / 有限责任公司 / 设董事会 |
| 89 | `company-law-2023-a67-p1-root-220` | company-law-2023 / 67 | corrected | high | procedure / 董事会 / 行使下列职权 |
| 90 | `company-law-2023-a67-p2-一-221` | company-law-2023 / 67 | corrected | high | duty / 董事会 / 召集股东会会议，并向股东会报告工作 |
| 91 | `company-law-2023-a67-p3-二-222` | company-law-2023 / 67 | corrected | high | duty / 董事会 / 执行股东会的决议 |
| 92 | `company-law-2023-a67-p4-三-223` | company-law-2023 / 67 | corrected | high | procedure / 董事会 / 决定公司的经营计划和投资方案 |
| 93 | `company-law-2023-a67-p5-四-224` | company-law-2023 / 67 | corrected | high | procedure / 董事会 / 制订公司的利润分配方案和弥补亏损方案 |
| 94 | `company-law-2023-a67-p6-五-225` | company-law-2023 / 67 | corrected | high | procedure / 董事会 / 制订公司增加或者减少注册资本以及发行公司债券的方案 |
| 95 | `company-law-2023-a67-p7-六-226` | company-law-2023 / 67 | corrected | high | procedure / 董事会 / 制订公司合并、分立、解散或者变更公司形式的方案 |
| 96 | `company-law-2023-a67-p8-七-227` | company-law-2023 / 67 | corrected | high | procedure / 董事会 / 决定公司内部管理机构的设置 |
| 97 | `company-law-2023-a67-p9-八-228` | company-law-2023 / 67 | corrected | high | procedure / 董事会 / 决定聘任或者解聘公司经理及其报酬事项，并根据经理的提名决定聘任或者解聘公司副经理、财务负责人及其报酬事项 |
| 98 | `company-law-2023-a67-p10-九-229` | company-law-2023 / 67 | corrected | high | procedure / 董事会 / 制定公司的基本管理制度 |
| 99 | `company-law-2023-a67-p11-十-230` | company-law-2023 / 67 | corrected | high | procedure / 董事会 / 行使公司章程规定或者股东会授予的其他职权 |
| 100 | `company-law-2023-a67-p12-root-231` | company-law-2023 / 67 | corrected | high | prohibition / 公司 / 以公司章程对董事会职权的限制对抗善意相对人 |

## 五、校验与限制

- JSONL共100行，norm_id顺序与输入完全一致且100%唯一；每条均含 norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected行的template与applicability成对且字段完整；confirmed_correct与rejected行的修正模板、适用性、引文均为null。
- 本轮只复核分配切片，不推断全库错误率；未修改 inventory、黄金集、源码、normalized原文或Lean文件。完整机器可读修正见 [norm-c085.jsonl](<reviews/round2/norm-review/results/norm-c085.jsonl>)。
