# norm-c090 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c090.jsonl](<reviews/round2/norm-review/slices-compact/norm-c090.jsonl>) 全部 **100** 个实例，均为《中华人民共和国公司法》2023年文本第173—209条。
- 逐条比对 [company-law-2023.json](<data/normalized/company-law-2023.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major报告直接覆盖劳动合同法第80—95条和立法法第111条，不直接覆盖本片；skipped报告指出公司法存在表号正则误隔离，但本片100条均不在其列。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；本片全部 region=main、table={}。因此所有 corrected_quote 均为 null。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?id=ff8081818c9108eb018cb6922f750c07)。
- 版本提示：normalized 元数据为 official_status=有效、published=2023-12-29、effective=2024-07-01；本报告按仓内2023年修订文本复核。
- 材料差异：skipped-fragments报告统计 company-law-2023 有5个 table 隔离碎片，但当前 inventory_v2 的该文档 skipped_fragments=[]；本片100条均来自 main 区，不受该差异影响。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 7 |
| corrected | 92 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 91 |
| medium | 9 |
| low | 0 |

修正模板ID共 92 个且全部唯一；非空继承引用均为本片已存在 norm_id，无自引用。

## 三、主要缺陷与处理

1. **主体错配**：第173—209条大量把董事会、履行出资人职责的机构、职工代表大会、股东、债券持有人会议、登记结算机构、债券受托管理人等义务或权限主体标为“公司”“机构”“人员”“未标明”或“法律”，均按条文主语/职责配置改正。
2. **模态与阶段**：第178条资格事项、第181条六项行为由 other/procedure 改为 prohibition；第186条收入归公司、第188条、第191—192条、第206条赔偿及连带责任按 duty/liability 处理；第173—174条委派、指定以及第199—203条转让方式等组织与交易规则按 procedure 处理。诉讼实例保留 review，组织治理和持续合规义务使用 general/execution。
3. **动作残片与条号污染**：清除“第一百七十四条”“一/二/也/但是/除……外”等残片；第200条转让价格约定移入 consequence，第191条公司责任与董事个人责任分开，第206条自引用和串行错误继承清除。
4. **条件、例外与继承**：第173条副董事长权限不再继承职工代表例外；第178条五项资格均继承主干而非上一项；第183条商业机会两项但书完整挂到主干，例外引导句 root-666 拒绝独立成例；第189条股东诉讼展开适格主体并分列替代触发条件；第203条但书例外补回“法律、行政法规”。
5. **拆分/合并边界**：第173条“设董事长一人”与“可以设副董事长”、第182条报告与决议、第189条三组替代起诉条件及全资子公司两类诉讼方式、第195/198条清单成员、第203条换发义务与持有人选择权，均在现有100个 norm_id 内保留完整内容并注明工程层可进一步拆分；除明确拒绝 root-666 这一例外引导句外，未新增或删除其他实例。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `company-law-2023-a173-p1-root-632` | company-law-2023 / 173 | corrected | high | duty / 国有独资公司 / 董事会成员中过半数为外部董事 |
| 2 | `company-law-2023-a173-p1-root-633` | company-law-2023 / 173 | corrected | high | duty / 国有独资公司 / 董事会成员中有公司职工代表 |
| 3 | `company-law-2023-a173-p2-root-634` | company-law-2023 / 173 | corrected | high | procedure / 履行出资人职责的机构 / 委派董事会成员 |
| 4 | `company-law-2023-a173-p2-root-635` | company-law-2023 / 173 | corrected | high | procedure / 公司职工代表大会 / 选举产生董事会成员中的职工代表 |
| 5 | `company-law-2023-a173-p3-root-636` | company-law-2023 / 173 | corrected | high | permission / 国有独资公司 / 设副董事长 |
| 6 | `company-law-2023-a173-p3-root-637` | company-law-2023 / 173 | corrected | high | procedure / 履行出资人职责的机构 / 从董事会成员中指定董事长、副董事长 |
| 7 | `company-law-2023-a174-p0-root-638` | company-law-2023 / 174 | corrected | high | procedure / 国有独资公司董事会 / 聘任或者解聘经理 |
| 8 | `company-law-2023-a174-p1-root-639` | company-law-2023 / 174 | corrected | high | permission / 董事会成员 / 兼任经理 |
| 9 | `company-law-2023-a175-p0-root-640` | company-law-2023 / 175 | corrected | high | prohibition / 国有独资公司的董事、高级管理人员 / 在其他有限责任公司、股份有限公司或者其他经济组织兼职 |
| 10 | `company-law-2023-a176-p0-root-641` | company-law-2023 / 176 | corrected | medium | other / 国有独资公司 / 不设监事会或者监事 |
| 11 | `company-law-2023-a177-p0-root-642` | company-law-2023 / 177 | corrected | high | duty / 国家出资公司 / 依法建立健全内部监督管理和风险控制制度，加强内部合规管理 |
| 12 | `company-law-2023-a178-p0-root-643` | company-law-2023 / 178 | corrected | high | prohibition / 自然人 / 担任公司的董事、监事、高级管理人员 |
| 13 | `company-law-2023-a178-p1-一-644` | company-law-2023 / 178 | corrected | high | prohibition / 自然人 / 担任公司的董事、监事、高级管理人员 |
| 14 | `company-law-2023-a178-p2-二-645` | company-law-2023 / 178 | corrected | medium | prohibition / 自然人 / 担任公司的董事、监事、高级管理人员 |
| 15 | `company-law-2023-a178-p3-三-646` | company-law-2023 / 178 | corrected | high | prohibition / 自然人 / 担任公司的董事、监事、高级管理人员 |
| 16 | `company-law-2023-a178-p4-四-647` | company-law-2023 / 178 | corrected | high | prohibition / 自然人 / 担任公司的董事、监事、高级管理人员 |
| 17 | `company-law-2023-a178-p5-五-648` | company-law-2023 / 178 | corrected | high | prohibition / 个人 / 担任公司的董事、监事、高级管理人员 |
| 18 | `company-law-2023-a178-p6-root-649` | company-law-2023 / 178 | corrected | medium | other / 未标明 / 选举、委派或者聘任无效 |
| 19 | `company-law-2023-a178-p7-root-650` | company-law-2023 / 178 | corrected | high | duty / 公司 / 解除董事、监事、高级管理人员的职务 |
| 20 | `company-law-2023-a179-p0-root-651` | company-law-2023 / 179 | corrected | high | duty / 董事、监事、高级管理人员 / 遵守法律、行政法规和公司章程 |
| 21 | `company-law-2023-a180-p0-root-652` | company-law-2023 / 180 | corrected | high | duty / 董事、监事、高级管理人员 / 对公司负有忠实义务，采取措施避免自身利益与公司利益冲突 |
| 22 | `company-law-2023-a180-p0-root-653` | company-law-2023 / 180 | corrected | high | prohibition / 董事、监事、高级管理人员 / 利用职权牟取不正当利益 |
| 23 | `company-law-2023-a180-p1-root-654` | company-law-2023 / 180 | corrected | high | duty / 董事、监事、高级管理人员 / 对公司负有勤勉义务，为公司的最大利益尽到管理者通常应有的合理注意 |
| 24 | `company-law-2023-a180-p2-root-655` | company-law-2023 / 180 | corrected | medium | procedure / 公司的控股股东、实际控制人 / 适用前两款关于忠实义务和勤勉义务的规定 |
| 25 | `company-law-2023-a181-p0-root-656` | company-law-2023 / 181 | corrected | high | prohibition / 董事、监事、高级管理人员 / 实施第一百八十一条第一款所列禁止行为 |
| 26 | `company-law-2023-a181-p1-一-657` | company-law-2023 / 181 | corrected | high | prohibition / 董事、监事、高级管理人员 / 侵占公司财产、挪用公司资金 |
| 27 | `company-law-2023-a181-p2-二-658` | company-law-2023 / 181 | corrected | high | prohibition / 董事、监事、高级管理人员 / 将公司资金以其个人名义或者以其他个人名义开立账户存储 |
| 28 | `company-law-2023-a181-p3-三-659` | company-law-2023 / 181 | corrected | high | prohibition / 董事、监事、高级管理人员 / 利用职权贿赂或者收受其他非法收入 |
| 29 | `company-law-2023-a181-p4-四-660` | company-law-2023 / 181 | corrected | high | prohibition / 董事、监事、高级管理人员 / 接受他人与公司交易的佣金归为己有 |
| 30 | `company-law-2023-a181-p5-五-661` | company-law-2023 / 181 | corrected | high | prohibition / 董事、监事、高级管理人员 / 擅自披露公司秘密 |
| 31 | `company-law-2023-a181-p6-六-662` | company-law-2023 / 181 | corrected | high | prohibition / 董事、监事、高级管理人员 / 实施其他违反对公司忠实义务的行为 |
| 32 | `company-law-2023-a182-p0-root-663` | company-law-2023 / 182 | corrected | high | duty / 董事、监事、高级管理人员 / 就与订立合同或者进行交易有关的事项向董事会或者股东会报告，并按照公司章程的规定经董事会或者股东会决议通过 |
| 33 | `company-law-2023-a182-p1-root-664` | company-law-2023 / 182 | corrected | high | procedure / 关联人 / 适用前款关于报告并经董事会或者股东会决议通过的规定 |
| 34 | `company-law-2023-a183-p0-root-665` | company-law-2023 / 183 | corrected | high | prohibition / 董事、监事、高级管理人员 / 利用职务便利为自己或者他人谋取属于公司的商业机会 |
| 35 | `company-law-2023-a183-p0-root-666` | company-law-2023 / 183 | rejected | high | 拒绝：“但是，有下列情形之一的除外”只是例外清单引导句，没有独立行为或法律效果；拒绝独立成例，两项具体例外由root-667、root-668承载并关联root-665。 |
| 36 | `company-law-2023-a183-p1-一-667` | company-law-2023 / 183 | corrected | high | procedure / 董事、监事、高级管理人员 / 向董事会或者股东会报告，并按照公司章程的规定经董事会或者股东会决议通过 |
| 37 | `company-law-2023-a183-p2-二-668` | company-law-2023 / 183 | corrected | medium | other / 公司 / 不能利用该商业机会 |
| 38 | `company-law-2023-a184-p0-root-669` | company-law-2023 / 184 | corrected | high | prohibition / 董事、监事、高级管理人员 / 自营或者为他人经营与其任职公司同类的业务 |
| 39 | `company-law-2023-a185-p0-root-670` | company-law-2023 / 185 | corrected | high | prohibition / 关联董事 / 参与表决 |
| 40 | `company-law-2023-a185-p0-root-671` | company-law-2023 / 185 | corrected | high | duty / 董事会 / 将该事项提交股东会审议 |
| 41 | `company-law-2023-a186-p0-root-672` | company-law-2023 / 186 | corrected | high | duty / 董事、监事、高级管理人员 / 将违反本法第一百八十一条至第一百八十四条规定所得的收入归公司所有 |
| 42 | `company-law-2023-a187-p0-root-673` | company-law-2023 / 187 | corrected | high | duty / 董事、监事、高级管理人员 / 列席股东会会议并接受股东质询 |
| 43 | `company-law-2023-a188-p0-root-674` | company-law-2023 / 188 | corrected | high | liability / 董事、监事、高级管理人员 / 对给公司造成的损失承担赔偿责任 |
| 44 | `company-law-2023-a189-p0-root-675` | company-law-2023 / 189 | corrected | high | permission / 有限责任公司的股东、股份有限公司连续一百八十日以上单独或者合计持有公司百分之一以上股份的股东 / 书面请求监事会向人民法院提起诉讼 |
| 45 | `company-law-2023-a189-p0-root-676` | company-law-2023 / 189 | corrected | high | permission / 有限责任公司的股东、股份有限公司连续一百八十日以上单独或者合计持有公司百分之一以上股份的股东 / 书面请求董事会向人民法院提起诉讼 |
| 46 | `company-law-2023-a189-p1-root-677` | company-law-2023 / 189 | corrected | high | right / 有限责任公司的股东、股份有限公司连续一百八十日以上单独或者合计持有公司百分之一以上股份的股东 / 为公司利益以自己的名义直接向人民法院提起诉讼 |
| 47 | `company-law-2023-a189-p2-root-678` | company-law-2023 / 189 | corrected | high | permission / 有限责任公司的股东、股份有限公司连续一百八十日以上单独或者合计持有公司百分之一以上股份的股东 / 依照前两款的规定向人民法院提起诉讼 |
| 48 | `company-law-2023-a189-p3-root-679` | company-law-2023 / 189 | corrected | medium | permission / 有限责任公司的股东、股份有限公司连续一百八十日以上单独或者合计持有公司百分之一以上股份的股东 / 书面请求全资子公司的监事会、董事会向人民法院提起诉讼，或者以自己的名义直接向人民法院提起诉讼 |
| 49 | `company-law-2023-a190-p0-root-680` | company-law-2023 / 190 | corrected | high | right / 股东 / 向人民法院提起诉讼 |
| 50 | `company-law-2023-a191-p0-root-681` | company-law-2023 / 191 | corrected | high | liability / 公司 / 对他人造成的损害承担赔偿责任 |
| 51 | `company-law-2023-a191-p0-root-682` | company-law-2023 / 191 | corrected | high | liability / 董事、高级管理人员 / 对他人造成的损害承担赔偿责任 |
| 52 | `company-law-2023-a192-p0-root-683` | company-law-2023 / 192 | corrected | high | liability / 公司的控股股东、实际控制人 / 与董事、高级管理人员承担连带责任 |
| 53 | `company-law-2023-a193-p0-root-684` | company-law-2023 / 193 | corrected | high | permission / 公司 / 在董事任职期间为董事因执行公司职务承担的赔偿责任投保责任保险 |
| 54 | `company-law-2023-a193-p1-root-685` | company-law-2023 / 193 | corrected | high | duty / 董事会 / 向股东会报告责任保险的投保金额、承保范围及保险费率等内容 |
| 55 | `company-law-2023-a194-p0-root-686` | company-law-2023 / 194 | corrected | high | definition / 公司债券 / 公司债券是公司发行的约定按期还本付息的有价证券 |
| 56 | `company-law-2023-a194-p1-root-687` | company-law-2023 / 194 | corrected | high | permission / 公司 / 公开发行公司债券 |
| 57 | `company-law-2023-a194-p1-root-688` | company-law-2023 / 194 | corrected | high | permission / 公司 / 非公开发行公司债券 |
| 58 | `company-law-2023-a194-p2-root-689` | company-law-2023 / 194 | confirmed_correct | high | 确认：现有duty/公司/动作/发行交易条件/一般阶段均与第194条第三款一致，引文及table无需修正。 |
| 59 | `company-law-2023-a195-p0-root-690` | company-law-2023 / 195 | corrected | high | duty / 公司 / 经国务院证券监督管理机构注册，公告公司债券募集办法 |
| 60 | `company-law-2023-a195-p1-root-691` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明主要事项 |
| 61 | `company-law-2023-a195-p2-一-692` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明公司名称 |
| 62 | `company-law-2023-a195-p3-二-693` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明债券募集资金的用途 |
| 63 | `company-law-2023-a195-p4-三-694` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明债券总额和债券的票面金额 |
| 64 | `company-law-2023-a195-p5-四-695` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明债券利率的确定方式 |
| 65 | `company-law-2023-a195-p6-五-696` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明还本付息的期限和方式 |
| 66 | `company-law-2023-a195-p7-六-697` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明债券担保情况 |
| 67 | `company-law-2023-a195-p8-七-698` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明债券的发行价格、发行的起止日期 |
| 68 | `company-law-2023-a195-p9-八-699` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明公司净资产额 |
| 69 | `company-law-2023-a195-p10-九-700` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明已发行的尚未到期的公司债券总额 |
| 70 | `company-law-2023-a195-p11-十-701` | company-law-2023 / 195 | corrected | high | duty / 公司 / 在公司债券募集办法中载明公司债券的承销机构 |
| 71 | `company-law-2023-a196-p0-root-702` | company-law-2023 / 196 | confirmed_correct | high | 确认：纸面发行条件、公司义务、记载签名盖章动作及一般阶段均与第196条一致。 |
| 72 | `company-law-2023-a197-p0-root-703` | company-law-2023 / 197 | confirmed_correct | high | 确认：第197条为记名债券的义务主体、动作、模态和阶段均正确。 |
| 73 | `company-law-2023-a198-p0-root-704` | company-law-2023 / 198 | corrected | high | duty / 公司 / 置备公司债券持有人名册 |
| 74 | `company-law-2023-a198-p1-root-705` | company-law-2023 / 198 | corrected | high | duty / 公司 / 在公司债券持有人名册上载明规定事项 |
| 75 | `company-law-2023-a198-p2-一-706` | company-law-2023 / 198 | corrected | high | duty / 公司 / 在公司债券持有人名册上载明债券持有人的姓名或者名称及住所 |
| 76 | `company-law-2023-a198-p3-二-707` | company-law-2023 / 198 | corrected | high | duty / 公司 / 在公司债券持有人名册上载明债券持有人取得债券的日期及债券的编号 |
| 77 | `company-law-2023-a198-p4-三-708` | company-law-2023 / 198 | corrected | high | duty / 公司 / 在公司债券持有人名册上载明债券总额，债券的票面金额、利率、还本付息的期限和方式 |
| 78 | `company-law-2023-a198-p5-四-709` | company-law-2023 / 198 | corrected | high | duty / 公司 / 在公司债券持有人名册上载明债券的发行日期 |
| 79 | `company-law-2023-a199-p0-root-710` | company-law-2023 / 199 | corrected | high | duty / 公司债券的登记结算机构 / 建立债券登记、存管、付息、兑付等相关制度 |
| 80 | `company-law-2023-a200-p0-root-711` | company-law-2023 / 200 | corrected | high | permission / 债券持有人 / 转让公司债券 |
| 81 | `company-law-2023-a200-p1-root-712` | company-law-2023 / 200 | corrected | high | duty / 公司债券转让人、受让人 / 按照法律、行政法规的规定转让公司债券 |
| 82 | `company-law-2023-a201-p0-root-713` | company-law-2023 / 201 | corrected | high | procedure / 债券持有人 / 以背书方式或者法律、行政法规规定的其他方式转让公司债券 |
| 83 | `company-law-2023-a201-p0-root-714` | company-law-2023 / 201 | corrected | high | duty / 公司 / 将受让人的姓名或者名称及住所记载于公司债券持有人名册 |
| 84 | `company-law-2023-a202-p0-root-715` | company-law-2023 / 202 | corrected | high | permission / 股份有限公司 / 发行可转换为股票的公司债券，并规定具体的转换办法 |
| 85 | `company-law-2023-a202-p0-root-716` | company-law-2023 / 202 | corrected | high | duty / 上市公司 / 经国务院证券监督管理机构注册发行可转换为股票的公司债券 |
| 86 | `company-law-2023-a202-p1-root-717` | company-law-2023 / 202 | confirmed_correct | high | 确认：第202条第二款的公司义务、两项记载动作、发行条件和一般阶段均正确。 |
| 87 | `company-law-2023-a203-p0-root-718` | company-law-2023 / 203 | corrected | medium | duty / 公司 / 按照其转换办法向债券持有人换发股票 |
| 88 | `company-law-2023-a203-p0-root-719` | company-law-2023 / 203 | corrected | high | other / 未标明 / 适用法律、行政法规的其他规定 |
| 89 | `company-law-2023-a204-p0-root-720` | company-law-2023 / 204 | confirmed_correct | high | 确认：第204条首句的公司义务、设立会议与募集办法规定两项动作、公开发行条件及阶段均正确。 |
| 90 | `company-law-2023-a204-p0-root-721` | company-law-2023 / 204 | corrected | high | permission / 债券持有人会议 / 对与债券持有人有利害关系的事项作出决议 |
| 91 | `company-law-2023-a204-p1-root-722` | company-law-2023 / 204 | corrected | medium | other / 债券持有人会议 / 决议对同期全体债券持有人发生效力 |
| 92 | `company-law-2023-a205-p0-root-723` | company-law-2023 / 205 | corrected | medium | duty / 发行人 / 为债券持有人聘请债券受托管理人 |
| 93 | `company-law-2023-a206-p0-root-724` | company-law-2023 / 206 | corrected | high | duty / 债券受托管理人 / 勤勉尽责，公正履行受托管理职责 |
| 94 | `company-law-2023-a206-p0-root-725` | company-law-2023 / 206 | corrected | high | prohibition / 债券受托管理人 / 损害债券持有人利益 |
| 95 | `company-law-2023-a206-p1-root-726` | company-law-2023 / 206 | corrected | high | permission / 债券持有人会议 / 变更债券受托管理人 |
| 96 | `company-law-2023-a206-p2-root-727` | company-law-2023 / 206 | corrected | high | liability / 债券受托管理人 / 对给债券持有人造成的损害承担赔偿责任 |
| 97 | `company-law-2023-a207-p0-root-728` | company-law-2023 / 207 | confirmed_correct | high | 确认：第207条的公司义务主体、动作、模态和一般阶段均正确。 |
| 98 | `company-law-2023-a208-p0-root-729` | company-law-2023 / 208 | corrected | high | duty / 公司 / 在每一会计年度终了时编制财务会计报告，并依法经会计师事务所审计 |
| 99 | `company-law-2023-a208-p1-root-730` | company-law-2023 / 208 | confirmed_correct | high | 确认：第208条第二款的公司义务、制作动作、规范依据和一般阶段均正确。 |
| 100 | `company-law-2023-a209-p0-root-731` | company-law-2023 / 209 | corrected | high | duty / 有限责任公司 / 按照公司章程规定的期限将财务会计报告送交各股东 |

## 五、校验与限制

- JSONL共100行，norm_id顺序与输入完全一致且100%唯一；每条均含 norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected行的template与applicability成对且字段完整；confirmed_correct与rejected行的修正模板、适用性、引文均为null。
- 本轮只复核分配切片，不推断全库错误率；未修改 inventory、黄金集、源码、normalized原文或Lean文件。完整机器可读修正见 [norm-c090.jsonl](<reviews/round2/norm-review/results/norm-c090.jsonl>)。
