# norm-c091 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c091.jsonl](<reviews/round2/norm-review/slices-compact/norm-c091.jsonl>) 全部 **100** 个实例，均为《中华人民共和国公司法》2023年文本第209—240条。
- 逐条比对 [company-law-2023.json](<data/normalized/company-law-2023.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片，但本片同样存在“对象/法源冒充主体、整句自指条件、动作残片、错误继承、纯但书独立成例”等同类问题。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；本片全部 region=main、table={}。第219、223、227条主规则因并入独立但书而扩展 corrected_quote，其余 corrected_quote 均为 null。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?id=ff8081818c9108eb018cb6922f750c07)。
- 版本提示：normalized 元数据为 official_status=有效、effective=2024-07-01；本报告按仓内2023年修订文本复核。
- 材料差异：skipped-fragments报告统计 company-law-2023 有5个 table 隔离碎片，但当前 inventory_v2 的该文档 skipped_fragments=[]；本片100条均来自 main 区，不受该差异影响。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 10 |
| corrected | 86 |
| rejected | 4 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 100 |
| medium | 0 |
| low | 0 |

修正模板ID共 86 个且全部唯一；非空继承引用均为本仓库已存在 norm_id，无自引用。

## 三、主要缺陷与处理

1. **主体错配**：股份有限公司、股东、董事会、合并各方、分立后公司、债权人、清算组、清算组成员、利害关系人及行政机关等真实主体，被泛称“公司”“未标明”“义务人”或被对象替代，均按条文主语/职责主体改正。
2. **模态与规范类型重分层**：公积金用途归 permission，合并分立效果、解散事由及第227条股份公司股东不享有优先认购权归 effect，清算组职权归 power；赔偿归 liability；第215条“应当允许”归 duty。
3. **动作残片与条号污染**：清除“第X条”“一/二/也/还/但是/除外”等残片；补足“新设合并”“向股东分配”“会计资料”等动作对象。
4. **条件、例外与继承**：删除“下列”占位和整句自指条件；补足合并、分立、减资、清算、司法解散等真实前提；第219、223、227条纯但书并入主规则 exceptions；清理第226条自引用和第235—238条错误继承。
5. **期限补全起算点**：第209、212、220、224、225、229、232、235条分别补足年会前、决议日起、成立日起、解散事由出现日起等时间范围。
6. **阶段纠偏**：决定/表决归 decision，表决前陈述意见归 pre_decision，通知公告归 service，司法解散、破产申请、诉讼代表归 review，清算、减资、赔偿履行归 execution。
7. **拆分、合并与拒绝**：第225条两项禁止、第230条两类公司表决规则、第234条七项清算组职权、第238条两类赔偿责任均保留分立实例；纯但书 root-761/771/785 拒绝独立成例并并入主规则；root-804 与 root-805 同 quote、同 span 且为动作残片，拒绝重复。
8. **引文与表格**：原引文100/100准确；第219、223、227条主规则因合并但书扩展3条引文，扩展引文均为对应条文连续子串；无表格错误，无需恢复 skipped_fragments。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `company-law-2023-a209-p1-root-732` | company-law-2023 / 209 | corrected | high | duty / 股份有限公司 / 在召开股东会年会的二十日前将财务会计报告置备于本公司，供股东查阅 / general |
| 2 | `company-law-2023-a209-p1-root-733` | company-law-2023 / 209 | corrected | high | duty / 公开发行股份的股份有限公司 / 公告其财务会计报告 / general |
| 3 | `company-law-2023-a210-p0-root-734` | company-law-2023 / 210 | confirmed_correct | high | 第210条前句提取法定公积金义务的模态、公司主体、动作、分配当年税后利润条件及一般阶段均正确。 |
| 4 | `company-law-2023-a210-p0-root-735` | company-law-2023 / 210 | confirmed_correct | high | 第210条第二句的权限模态、公司主体、不再提取动作及法定公积金累计额达到注册资本百分之五十以上的条件均正确。 |
| 5 | `company-law-2023-a210-p1-root-736` | company-law-2023 / 210 | confirmed_correct | high | 第210条第三款先用当年利润弥补以前年度亏损的义务主体、动作、两项前提和一般阶段均正确。 |
| 6 | `company-law-2023-a210-p2-root-737` | company-law-2023 / 210 | corrected | high | permission / 公司 / 从税后利润中提取任意公积金 / general |
| 7 | `company-law-2023-a210-p3-root-738` | company-law-2023 / 210 | corrected | high | procedure / 有限责任公司 / 按照股东实缴的出资比例分配利润 / general |
| 8 | `company-law-2023-a210-p3-root-739` | company-law-2023 / 210 | corrected | high | procedure / 股份有限公司 / 按照股东所持有的股份比例分配利润 / general |
| 9 | `company-law-2023-a210-p4-root-740` | company-law-2023 / 210 | confirmed_correct | high | 第210条末句禁止对公司持有的本公司股份分配利润；原prohibition/公司/分配利润及对象条件在语义上完整。 |
| 10 | `company-law-2023-a211-p0-root-741` | company-law-2023 / 211 | corrected | high | duty / 股东 / 将违反规定分配的利润退还公司 / execution |
| 11 | `company-law-2023-a211-p0-root-742` | company-law-2023 / 211 | corrected | high | liability / 股东及负有责任的董事、监事、高级管理人员 / 承担赔偿责任 / execution |
| 12 | `company-law-2023-a212-p0-root-743` | company-law-2023 / 212 | corrected | high | duty / 董事会 / 在股东会决议作出之日起六个月内进行分配 / execution |
| 13 | `company-law-2023-a213-p0-root-744` | company-law-2023 / 213 | corrected | high | duty / 公司 / 将溢价款、未计入注册资本的股款以及国务院财政部门规定列入资本公积金的其他项目列为公司资本公积金 / general |
| 14 | `company-law-2023-a214-p0-root-745` | company-law-2023 / 214 | corrected | high | permission / 公司 / 将公司公积金用于弥补公司亏损、扩大公司生产经营或者转为增加公司注册资本 / general |
| 15 | `company-law-2023-a214-p1-root-746` | company-law-2023 / 214 | corrected | high | duty / 公司 / 先使用任意公积金和法定公积金 / general |
| 16 | `company-law-2023-a214-p1-root-747` | company-law-2023 / 214 | corrected | high | permission / 公司 / 按照规定使用资本公积金 / general |
| 17 | `company-law-2023-a214-p2-root-748` | company-law-2023 / 214 | corrected | high | prohibition / 公司 / 使所留存的该项公积金少于转增前公司注册资本的百分之二十五 / general |
| 18 | `company-law-2023-a215-p0-root-749` | company-law-2023 / 215 | corrected | high | procedure / 股东会、董事会或者监事会 / 依照公司章程决定聘用或者解聘承办公司审计业务的会计师事务所 / decision |
| 19 | `company-law-2023-a215-p1-root-750` | company-law-2023 / 215 | corrected | high | duty / 公司股东会、董事会或者监事会 / 允许会计师事务所陈述意见 / pre_decision |
| 20 | `company-law-2023-a216-p0-root-751` | company-law-2023 / 216 | confirmed_correct | high | 第216条前句提供真实、完整会计资料的义务主体、动作和一般阶段正确，quote准确。 |
| 21 | `company-law-2023-a216-p0-root-752` | company-law-2023 / 216 | corrected | high | prohibition / 公司 / 拒绝、隐匿、谎报会计资料 / general |
| 22 | `company-law-2023-a217-p0-root-753` | company-law-2023 / 217 | corrected | high | prohibition / 公司 / 另立会计账簿 / general |
| 23 | `company-law-2023-a217-p1-root-754` | company-law-2023 / 217 | corrected | high | prohibition / 公司 / 以任何个人名义开立账户存储公司资金 / general |
| 24 | `company-law-2023-a218-p0-root-755` | company-law-2023 / 218 | corrected | high | permission / 公司 / 采取吸收合并或者新设合并 / general |
| 25 | `company-law-2023-a218-p1-root-756` | company-law-2023 / 218 | corrected | high | effect / 被吸收的公司 / 解散 / general |
| 26 | `company-law-2023-a218-p1-root-757` | company-law-2023 / 218 | corrected | high | effect / 合并各方 / 解散 / general |
| 27 | `company-law-2023-a219-p0-root-758` | company-law-2023 / 219 | corrected | high | duty / 被合并的公司 / 通知其他股东 / service |
| 28 | `company-law-2023-a219-p0-root-759` | company-law-2023 / 219 | corrected | high | right / 其他股东 / 请求公司按照合理的价格收购其股权或者股份 / service |
| 29 | `company-law-2023-a219-p1-root-760` | company-law-2023 / 219 | corrected | high | permission / 公司 / 不经股东会决议 / decision |
| 30 | `company-law-2023-a219-p1-root-761` | company-law-2023 / 219 | rejected | high | 纯“公司章程另有规定的除外”片段不独立成规范；已并入company-law-2023-a219-p1-root-760的exceptions。 |
| 31 | `company-law-2023-a219-p2-root-762` | company-law-2023 / 219 | corrected | high | duty / 公司 / 经董事会决议 / decision |
| 32 | `company-law-2023-a220-p0-root-763` | company-law-2023 / 220 | corrected | high | duty / 合并各方 / 签订合并协议，并编制资产负债表及财产清单 / decision |
| 33 | `company-law-2023-a220-p0-root-764` | company-law-2023 / 220 | corrected | high | duty / 公司 / 自作出合并决议之日起十日内通知债权人，并于三十日内在报纸上或者国家企业信用信息公示系统公告 / service |
| 34 | `company-law-2023-a220-p0-root-765` | company-law-2023 / 220 | corrected | high | permission / 债权人 / 要求公司清偿债务或者提供相应的担保 / service |
| 35 | `company-law-2023-a221-p0-root-766` | company-law-2023 / 221 | corrected | high | duty / 合并后存续的公司或者新设的公司 / 承继合并各方的债权、债务 / general |
| 36 | `company-law-2023-a222-p0-root-767` | company-law-2023 / 222 | corrected | high | effect / 公司 / 对公司财产作相应的分割 / general |
| 37 | `company-law-2023-a222-p1-root-768` | company-law-2023 / 222 | corrected | high | duty / 公司 / 编制资产负债表及财产清单 / general |
| 38 | `company-law-2023-a222-p1-root-769` | company-law-2023 / 222 | corrected | high | duty / 公司 / 自作出分立决议之日起十日内通知债权人，并于三十日内在报纸上或者国家企业信用信息公示系统公告 / service |
| 39 | `company-law-2023-a223-p0-root-770` | company-law-2023 / 223 | corrected | high | liability / 分立后的公司 / 对公司分立前的债务承担连带责任 / execution |
| 40 | `company-law-2023-a223-p0-root-771` | company-law-2023 / 223 | rejected | high | 纯但书不独立成规范；已并入company-law-2023-a223-p0-root-770的exceptions。 |
| 41 | `company-law-2023-a224-p0-root-772` | company-law-2023 / 224 | corrected | high | duty / 公司 / 编制资产负债表及财产清单 / general |
| 42 | `company-law-2023-a224-p1-root-773` | company-law-2023 / 224 | corrected | high | duty / 公司 / 自股东会作出减少注册资本决议之日起十日内通知债权人，并于三十日内在报纸上或者国家企业信用信息公示系统公告 / service |
| 43 | `company-law-2023-a224-p1-root-774` | company-law-2023 / 224 | corrected | high | right / 债权人 / 要求公司清偿债务或者提供相应的担保 / service |
| 44 | `company-law-2023-a224-p2-root-775` | company-law-2023 / 224 | corrected | high | duty / 公司 / 按照股东出资或者持有股份的比例相应减少出资额或者股份 / execution |
| 45 | `company-law-2023-a225-p0-root-776` | company-law-2023 / 225 | confirmed_correct | high | 第225条前句减少注册资本弥补亏损的权限、公司主体、动作及两项前提均正确。 |
| 46 | `company-law-2023-a225-p0-root-777` | company-law-2023 / 225 | corrected | high | prohibition / 公司 / 向股东分配 / execution |
| 47 | `company-law-2023-a225-p0-root-778` | company-law-2023 / 225 | corrected | high | prohibition / 公司 / 免除股东缴纳出资或者股款的义务 / execution |
| 48 | `company-law-2023-a225-p1-root-779` | company-law-2023 / 225 | corrected | high | duty / 公司 / 自股东会作出减少注册资本决议之日起三十日内在报纸上或者国家企业信用信息公示系统公告 / service |
| 49 | `company-law-2023-a225-p2-root-780` | company-law-2023 / 225 | confirmed_correct | high | 第225条末句在公积金累计额达到注册资本百分之五十前禁止分配利润；原主体、动作、条件及执行阶段正确。 |
| 50 | `company-law-2023-a226-p0-root-781` | company-law-2023 / 226 | corrected | high | duty / 股东 / 退还其收到的资金 / execution |
| 51 | `company-law-2023-a226-p0-root-782` | company-law-2023 / 226 | corrected | high | duty / 股东 / 恢复原状 / execution |
| 52 | `company-law-2023-a226-p0-root-783` | company-law-2023 / 226 | corrected | high | liability / 股东及负有责任的董事、监事、高级管理人员 / 承担赔偿责任 / execution |
| 53 | `company-law-2023-a227-p0-root-784` | company-law-2023 / 227 | corrected | high | right / 股东 / 优先按照实缴的出资比例认缴出资 / general |
| 54 | `company-law-2023-a227-p0-root-785` | company-law-2023 / 227 | rejected | high | 纯但书不独立成规范；已并入company-law-2023-a227-p0-root-784的exceptions。 |
| 55 | `company-law-2023-a227-p1-root-786` | company-law-2023 / 227 | corrected | high | effect / 股东 / 不享有优先认购权 / general |
| 56 | `company-law-2023-a228-p0-root-787` | company-law-2023 / 228 | corrected | high | procedure / 股东 / 依照本法设立有限责任公司缴纳出资的有关规定认缴新增资本的出资 / execution |
| 57 | `company-law-2023-a228-p1-root-788` | company-law-2023 / 228 | corrected | high | procedure / 股东 / 依照本法设立股份有限公司缴纳股款的有关规定认购新股 / execution |
| 58 | `company-law-2023-a229-p0-root-789` | company-law-2023 / 229 | corrected | high | effect / 公司 / 因下列原因解散 / general |
| 59 | `company-law-2023-a229-p1-一-790` | company-law-2023 / 229 | corrected | high | effect / 公司 / 因公司章程规定的营业期限届满或者公司章程规定的其他解散事由出现而解散 / general |
| 60 | `company-law-2023-a229-p2-二-791` | company-law-2023 / 229 | corrected | high | effect / 公司 / 因股东会决议解散 / decision |
| 61 | `company-law-2023-a229-p3-三-792` | company-law-2023 / 229 | corrected | high | effect / 公司 / 因公司合并或者分立需要而解散 / general |
| 62 | `company-law-2023-a229-p4-四-793` | company-law-2023 / 229 | corrected | high | effect / 公司 / 因依法被吊销营业执照、责令关闭或者被撤销而解散 / decision |
| 63 | `company-law-2023-a229-p5-五-794` | company-law-2023 / 229 | corrected | high | effect / 公司 / 因人民法院依照本法第二百三十一条的规定予以解散而解散 / review |
| 64 | `company-law-2023-a229-p6-root-795` | company-law-2023 / 229 | corrected | high | duty / 公司 / 在十日内将解散事由通过国家企业信用信息公示系统予以公示 / service |
| 65 | `company-law-2023-a230-p0-root-796` | company-law-2023 / 230 | confirmed_correct | high | 第230条前句在两类解散事由且尚未分配财产时修改章程或经股东会决议存续；原权限、公司主体、动作和条件正确。 |
| 66 | `company-law-2023-a230-p1-root-797` | company-law-2023 / 230 | corrected | high | duty / 有限责任公司 / 经持有三分之二以上表决权的股东通过 / decision |
| 67 | `company-law-2023-a230-p1-root-798` | company-law-2023 / 230 | corrected | high | duty / 股份有限公司 / 经出席股东会会议的股东所持表决权的三分之二以上通过 / decision |
| 68 | `company-law-2023-a231-p0-root-799` | company-law-2023 / 231 | corrected | high | permission / 持有公司百分之十以上表决权的股东 / 请求人民法院解散公司 / review |
| 69 | `company-law-2023-a232-p0-root-800` | company-law-2023 / 232 | corrected | high | duty / 公司 / 进行清算 / execution |
| 70 | `company-law-2023-a232-p0-root-801` | company-law-2023 / 232 | corrected | high | duty / 董事 / 在解散事由出现之日起十五日内组成清算组进行清算 / execution |
| 71 | `company-law-2023-a232-p1-root-802` | company-law-2023 / 232 | corrected | high | procedure / 清算组 / 由董事组成 / execution |
| 72 | `company-law-2023-a232-p2-root-803` | company-law-2023 / 232 | corrected | high | liability / 清算义务人 / 承担赔偿责任 / execution |
| 73 | `company-law-2023-a233-p0-root-804` | company-law-2023 / 233 | rejected | high | 本实例与company-law-2023-a233-p0-root-805同quote、同span，且duty/公司/动作均为条件与主体拼接残片；完整许可规则由root-805承载，拒绝重复残片。 |
| 74 | `company-law-2023-a233-p0-root-805` | company-law-2023 / 233 | corrected | high | permission / 利害关系人 / 申请人民法院指定有关人员组成清算组进行清算 / review |
| 75 | `company-law-2023-a233-p0-root-806` | company-law-2023 / 233 | corrected | high | duty / 人民法院 / 受理该申请，并及时组织清算组进行清算 / review |
| 76 | `company-law-2023-a233-p1-root-807` | company-law-2023 / 233 | corrected | high | permission / 作出吊销营业执照、责令关闭或者撤销决定的部门或者公司登记机关 / 申请人民法院指定有关人员组成清算组进行清算 / review |
| 77 | `company-law-2023-a234-p0-root-808` | company-law-2023 / 234 | corrected | high | power / 清算组 / 在清算期间行使下列职权 / execution |
| 78 | `company-law-2023-a234-p1-一-809` | company-law-2023 / 234 | corrected | high | power / 清算组 / 清理公司财产，分别编制资产负债表和财产清单 / execution |
| 79 | `company-law-2023-a234-p2-二-810` | company-law-2023 / 234 | corrected | high | power / 清算组 / 通知、公告债权人 / service |
| 80 | `company-law-2023-a234-p3-三-811` | company-law-2023 / 234 | corrected | high | power / 清算组 / 处理与清算有关的公司未了结的业务 / execution |
| 81 | `company-law-2023-a234-p4-四-812` | company-law-2023 / 234 | corrected | high | power / 清算组 / 清缴所欠税款以及清算过程中产生的税款 / execution |
| 82 | `company-law-2023-a234-p5-五-813` | company-law-2023 / 234 | corrected | high | power / 清算组 / 清理债权、债务 / execution |
| 83 | `company-law-2023-a234-p6-六-814` | company-law-2023 / 234 | corrected | high | power / 清算组 / 分配公司清偿债务后的剩余财产 / execution |
| 84 | `company-law-2023-a234-p7-七-815` | company-law-2023 / 234 | corrected | high | power / 清算组 / 代表公司参与民事诉讼活动 / review |
| 85 | `company-law-2023-a235-p0-root-816` | company-law-2023 / 235 | corrected | high | duty / 清算组 / 自成立之日起十日内通知债权人，并于六十日内在报纸上或者国家企业信用信息公示系统公告 / service |
| 86 | `company-law-2023-a235-p0-root-817` | company-law-2023 / 235 | corrected | high | duty / 债权人 / 向清算组申报其债权 / service |
| 87 | `company-law-2023-a235-p1-root-818` | company-law-2023 / 235 | corrected | high | duty / 债权人 / 说明债权的有关事项，并提供证明材料 / service |
| 88 | `company-law-2023-a235-p1-root-819` | company-law-2023 / 235 | corrected | high | duty / 清算组 / 对债权进行登记 / service |
| 89 | `company-law-2023-a235-p2-root-820` | company-law-2023 / 235 | corrected | high | prohibition / 清算组 / 对债权人进行清偿 / service |
| 90 | `company-law-2023-a236-p0-root-821` | company-law-2023 / 236 | corrected | high | duty / 清算组 / 制订清算方案，并报股东会或者人民法院确认 / execution |
| 91 | `company-law-2023-a236-p1-root-822` | company-law-2023 / 236 | corrected | high | procedure / 有限责任公司、股份有限公司 / 有限责任公司按照股东的出资比例分配剩余财产，股份有限公司按照股东持有的股份比例分配剩余财产 / execution |
| 92 | `company-law-2023-a236-p2-root-823` | company-law-2023 / 236 | corrected | high | prohibition / 公司 / 开展与清算无关的经营活动 / execution |
| 93 | `company-law-2023-a236-p2-root-824` | company-law-2023 / 236 | confirmed_correct | high | 第236条末句公司财产未依前款清偿前不得分配给股东；原prohibition、公司主体、动作、条件和执行阶段正确。 |
| 94 | `company-law-2023-a237-p0-root-825` | company-law-2023 / 237 | corrected | high | duty / 清算组 / 依法向人民法院申请破产清算 / review |
| 95 | `company-law-2023-a237-p1-root-826` | company-law-2023 / 237 | corrected | high | duty / 清算组 / 将清算事务移交给人民法院指定的破产管理人 / execution |
| 96 | `company-law-2023-a238-p0-root-827` | company-law-2023 / 238 | corrected | high | duty / 清算组成员 / 负有忠实义务和勤勉义务 / execution |
| 97 | `company-law-2023-a238-p1-root-828` | company-law-2023 / 238 | corrected | high | liability / 清算组成员 / 承担赔偿责任 / execution |
| 98 | `company-law-2023-a238-p1-root-829` | company-law-2023 / 238 | corrected | high | liability / 清算组成员 / 承担赔偿责任 / execution |
| 99 | `company-law-2023-a239-p0-root-830` | company-law-2023 / 239 | corrected | high | duty / 清算组 / 制作清算报告，报股东会或者人民法院确认，并报送公司登记机关，申请注销公司登记 / execution |
| 100 | `company-law-2023-a240-p0-root-831` | company-law-2023 / 240 | confirmed_correct | high | 第240条前句简易注销权限的公司主体、动作、未产生债务或已清偿全部债务及全体股东承诺条件均正确。 |

## 五、校验与限制

- JSONL共100行，norm_id顺序与输入完全一致且100%唯一；每条均含 norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected行的template与applicability成对且字段完整；confirmed_correct与rejected行的修正模板、适用性、引文均为null。
- 3条非空 corrected_quote 均已校验为 normalized 对应条文的连续子串；其余为null。
- 本轮只复核分配切片，不推断全库错误率；未修改 inventory、黄金集、源码、normalized原文或Lean文件。完整机器可读修正见 [norm-c091.jsonl](<reviews/round2/norm-review/results/norm-c091.jsonl>)。
