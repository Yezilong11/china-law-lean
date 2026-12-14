# norm-c076 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c076.jsonl](<reviews/round2/norm-review/slices-compact/norm-c076.jsonl>) 全部 **100** 个实例，其中《中华人民共和国公司法》2013年文本第206—218条24条，2018年文本第1—25条76条。
- 逐条比对 [company-law-2013.json](<data/normalized/company-law-2013.json>)、[company-law-2018.json](<data/normalized/company-law-2018.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的template、applicability、span、inherited_from与table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片；本片仍出现同类“对象/法源冒充主体、整句条件、动作残片、清单成员误升格”缺陷。
- 引文核验：100/100原quote与inventory span及normalized条文连续子串完全一致；本片全部region=main、table={}，无表格或附件恢复问题。corrected_quote仅用于第216条控股股东定义合并、第23条设立条件清单展开和第25条章程记载事项展开。
- 官方文本链接取自normalized的source.detail_url：2013年文本 https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf76abb070d ；2018年文本 https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1cc98ad81134 。本轮按仓内历史版本快照复核，不用2023年公司法内容回灌。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 9 |
| corrected | 80 |
| rejected | 11 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review | 合计 |
|---|---:|---:|---:|---:|---:|
| company-law-2013 | 0 | 22 | 2 | 0 | 24 |
| company-law-2018 | 9 | 58 | 9 | 0 | 76 |

置信度：high **88**，medium **12**，low **0**。80个corrected模板ID均唯一；12个corrected实例给出非空继承，均为完整norm_id且无自引用。

## 三、主要缺陷与处理

1. **制裁主体与对象倒置**：第206、207、210—212条把处罚/责令权限写成公司行为，改为公司登记机关或有关主管部门；第208、209条改为被处分人员；第213条未明示处罚机关，取受影响公司并用被动“被吊销”，不臆造机关。
2. **模态与阶段**：第206—215条制裁、责任由permission/procedure/other泛化改为penalty/liability/duty并落到execution；第18条工会活动、第22条决议撤销与担保归入right/review；第13条法定代表人任职登记由execution改为general。
3. **动作残片与条号污染**：清除“第X条”“一/二/但是/经批准的项目/超过规定的限额”等残片；第207条两种制裁补“依法”，第16条补决议与限额对象，第20条刺破面纱责任补“对公司债务”。
4. **条件、例外与继承**：删除定义、目的、法律效果整句自指条件和“下列”占位；第206—214条保留真正触发行为；第207条“能够证明自己没有过错”进入exceptions；第15条“法律另有规定”进入exceptions；第211条逾期罚款继承限期登记，第16/21/22条回指规则建立继承。
5. **拆分、合并与拒绝**：拒绝第216条定义引导标题；控股股东两个分句合并为root-734，拒绝root-735；第23条五项设立条件和第25条三项章程记载事项并入各自主干，拒绝8个清单成员；“经批准的项目”重复残片root-31拒绝，由root-32承载审批义务。
6. **同句多动作的表示限制**：第206、207、210、212条及第7条换照等存在复合动作/效果。每行只能给一个corrected_template，本报告在action/consequence中保全对应实例内容，并在evidence提示工程层继续拆分。第25条末尾股东签名盖章未进入本片实例范围，本轮不据此新增实例。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `company-law-2013-a206-p1-root-718` | company-law-2013 / 206 | corrected | medium | permission / 公司登记机关 / 处以违法所得一倍以上五倍以下的罚款 |
| 2 | `company-law-2013-a207-p0-root-719` | company-law-2013 / 207 | corrected | medium | permission / 有关主管部门 / 依法责令该机构停业、吊销直接责任人员的资格证书，吊销营业执照 |
| 3 | `company-law-2013-a207-p1-root-720` | company-law-2013 / 207 | corrected | medium | permission / 有关主管部门 / 依法责令该机构停业、吊销直接责任人员的资格证书，吊销营业执照 |
| 4 | `company-law-2013-a207-p2-root-721` | company-law-2013 / 207 | corrected | high | liability / 承担资产评估、验资或者验证的机构 / 在其评估或者证明不实的金额范围内承担赔偿责任 |
| 5 | `company-law-2013-a208-p0-root-722` | company-law-2013 / 208 | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 被依法给予行政处分 |
| 6 | `company-law-2013-a209-p0-root-723` | company-law-2013 / 209 | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 被依法给予行政处分 |
| 7 | `company-law-2013-a210-p0-root-724` | company-law-2013 / 210 | corrected | medium | permission / 公司登记机关 / 并处十万元以下的罚款 |
| 8 | `company-law-2013-a211-p0-root-725` | company-law-2013 / 211 | corrected | high | permission / 公司登记机关 / 吊销营业执照 |
| 9 | `company-law-2013-a211-p1-root-726` | company-law-2013 / 211 | corrected | high | duty / 公司登记机关 / 责令限期登记 |
| 10 | `company-law-2013-a211-p1-root-727` | company-law-2013 / 211 | corrected | high | penalty / 公司登记机关 / 处以一万元以上十万元以下的罚款 |
| 11 | `company-law-2013-a212-p0-root-728` | company-law-2013 / 212 | corrected | medium | permission / 公司登记机关 / 并处五万元以上二十万元以下的罚款 |
| 12 | `company-law-2013-a213-p0-root-729` | company-law-2013 / 213 | corrected | high | penalty / 公司 / 被吊销营业执照 |
| 13 | `company-law-2013-a214-p0-root-730` | company-law-2013 / 214 | corrected | high | liability / 公司 / 先承担民事赔偿责任 |
| 14 | `company-law-2013-a215-p0-root-731` | company-law-2013 / 215 | corrected | high | liability / 未标明 / 依法追究刑事责任 |
| 15 | `company-law-2013-a216-p0-root-732` | company-law-2013 / 216 | rejected | high | normalized L2722。“本法下列用语的含义：”只是四个定义项的引导标题，无独立规范谓语；拒绝该标题实例，定义内容由root-733/734/736/737承载。 |
| 16 | `company-law-2013-a216-p1-一-733` | company-law-2013 / 216 | corrected | high | definition / 高级管理人员 / 高级管理人员是指公司的经理、副经理、财务负责人，上市公司董事会秘书和公司章程规定的其他人员 |
| 17 | `company-law-2013-a216-p2-二-734` | company-law-2013 / 216 | corrected | high | definition / 控股股东 / 控股股东是指其出资额占有限责任公司资本总额百分之五十以上或者其持有的股份占股份有限公司股本总额百分之五十以上的股东；出资额或者持有股份的比例虽然不足百分之五十，但依其出资额或者持有的股份所享有的表决权已足以对股东会、股东大会的决议产生重大影响的股东 |
| 18 | `company-law-2013-a216-p2-二-735` | company-law-2013 / 216 | rejected | high | normalized L2722。这是“控股股东”定义的第二分句，已完整并入root-734；独立other实例割裂同一法定定义，拒绝并合并。 |
| 19 | `company-law-2013-a216-p3-三-736` | company-law-2013 / 216 | corrected | high | definition / 实际控制人 / 实际控制人是指虽不是公司的股东，但通过投资关系、协议或者其他安排，能够实际支配公司行为的人 |
| 20 | `company-law-2013-a216-p4-四-737` | company-law-2013 / 216 | corrected | high | definition / 公司控股股东、实际控制人、董事、监事、高级管理人员 / 关联关系是指公司控股股东、实际控制人、董事、监事、高级管理人员与其直接或者间接控制的企业之间的关系，以及可能导致公司利益转移的其他关系 |
| 21 | `company-law-2013-a216-p4-四-738` | company-law-2013 / 216 | corrected | high | definition / 国家控股的企业 / 不仅因为同受国家控股而具有关联关系 |
| 22 | `company-law-2013-a217-p0-root-739` | company-law-2013 / 217 | corrected | high | procedure / 外商投资的有限责任公司和股份有限公司 / 适用本法 |
| 23 | `company-law-2013-a217-p0-root-740` | company-law-2013 / 217 | corrected | high | procedure / 外商投资的有限责任公司和股份有限公司 / 适用有关外商投资法律的规定 |
| 24 | `company-law-2013-a218-p0-root-741` | company-law-2013 / 218 | corrected | high | other / 未标明 / 本法自2006年1月1日起施行 |
| 25 | `company-law-2018-a1-p0-root-1` | company-law-2018 / 1 | corrected | high | purpose / 全国人民代表大会常务委员会 / 制定《中华人民共和国公司法》 |
| 26 | `company-law-2018-a2-p0-root-2` | company-law-2018 / 2 | corrected | high | definition / 公司 / 公司是指依照本法在中国境内设立的有限责任公司和股份有限公司 |
| 27 | `company-law-2018-a3-p0-root-3` | company-law-2018 / 3 | corrected | high | other / 公司 / 公司是企业法人，有独立的法人财产，享有法人财产权 |
| 28 | `company-law-2018-a3-p0-root-4` | company-law-2018 / 3 | corrected | high | liability / 公司 / 公司以其全部财产对公司的债务承担责任 |
| 29 | `company-law-2018-a3-p1-root-5` | company-law-2018 / 3 | corrected | high | liability / 有限责任公司的股东 / 有限责任公司的股东以其认缴的出资额为限对公司承担责任 |
| 30 | `company-law-2018-a3-p1-root-6` | company-law-2018 / 3 | corrected | high | liability / 股份有限公司的股东 / 股份有限公司的股东以其认购的股份为限对公司承担责任 |
| 31 | `company-law-2018-a4-p0-root-7` | company-law-2018 / 4 | corrected | high | right / 公司股东 / 依法享有资产收益、参与重大决策和选择管理者等权利 |
| 32 | `company-law-2018-a5-p0-root-8` | company-law-2018 / 5 | corrected | high | duty / 公司 / 遵守法律、行政法规，遵守社会公德、商业道德，诚实守信，接受政府和社会公众的监督，承担社会责任 |
| 33 | `company-law-2018-a5-p1-root-9` | company-law-2018 / 5 | corrected | high | other / 公司 / 公司的合法权益受法律保护，不受侵犯 |
| 34 | `company-law-2018-a6-p0-root-10` | company-law-2018 / 6 | corrected | medium | duty / 设立公司的发起人 / 依法向公司登记机关申请设立登记 |
| 35 | `company-law-2018-a6-p0-root-11` | company-law-2018 / 6 | corrected | high | procedure / 公司登记机关 / 分别登记为有限责任公司或者股份有限公司 |
| 36 | `company-law-2018-a6-p0-root-12` | company-law-2018 / 6 | corrected | high | prohibition / 公司登记机关 / 登记为有限责任公司或者股份有限公司 |
| 37 | `company-law-2018-a6-p1-root-13` | company-law-2018 / 6 | corrected | medium | duty / 设立公司的发起人 / 在公司登记前依法办理批准手续 |
| 38 | `company-law-2018-a6-p2-root-14` | company-law-2018 / 6 | corrected | high | permission / 公众 / 向公司登记机关申请查询公司登记事项 |
| 39 | `company-law-2018-a6-p2-root-15` | company-law-2018 / 6 | corrected | high | duty / 公司登记机关 / 提供查询服务 |
| 40 | `company-law-2018-a7-p0-root-16` | company-law-2018 / 7 | corrected | high | procedure / 公司登记机关 / 发给公司营业执照 |
| 41 | `company-law-2018-a7-p0-root-17` | company-law-2018 / 7 | corrected | high | other / 公司 / 公司营业执照签发日期为公司成立日期 |
| 42 | `company-law-2018-a7-p1-root-18` | company-law-2018 / 7 | corrected | medium | duty / 未标明 / 公司营业执照载明公司的名称、住所、注册资本、经营范围、法定代表人姓名等事项 |
| 43 | `company-law-2018-a7-p2-root-19` | company-law-2018 / 7 | corrected | high | duty / 公司 / 依法办理变更登记 |
| 44 | `company-law-2018-a8-p0-root-20` | company-law-2018 / 8 | confirmed_correct | high | 确认原实例正确 |
| 45 | `company-law-2018-a8-p1-root-21` | company-law-2018 / 8 | confirmed_correct | high | 确认原实例正确 |
| 46 | `company-law-2018-a9-p0-root-22` | company-law-2018 / 9 | corrected | high | duty / 有限责任公司 / 符合本法规定的股份有限公司的条件 |
| 47 | `company-law-2018-a9-p0-root-23` | company-law-2018 / 9 | corrected | high | duty / 股份有限公司 / 符合本法规定的有限责任公司的条件 |
| 48 | `company-law-2018-a9-p1-root-24` | company-law-2018 / 9 | corrected | high | other / 变更后的公司 / 承继公司变更前的债权、债务 |
| 49 | `company-law-2018-a10-p0-root-25` | company-law-2018 / 10 | corrected | high | other / 公司 / 以其主要办事机构所在地为住所 |
| 50 | `company-law-2018-a11-p0-root-26` | company-law-2018 / 11 | corrected | medium | duty / 设立公司的发起人 / 依法制定公司章程 |
| 51 | `company-law-2018-a11-p0-root-27` | company-law-2018 / 11 | corrected | high | other / 公司、股东、董事、监事、高级管理人员 / 受公司章程约束 |
| 52 | `company-law-2018-a12-p0-root-28` | company-law-2018 / 12 | corrected | high | procedure / 公司 / 由公司章程规定经营范围并依法登记 |
| 53 | `company-law-2018-a12-p0-root-29` | company-law-2018 / 12 | corrected | high | permission / 公司 / 修改公司章程，改变经营范围 |
| 54 | `company-law-2018-a12-p0-root-30` | company-law-2018 / 12 | corrected | high | duty / 公司 / 办理变更登记 |
| 55 | `company-law-2018-a12-p1-root-31` | company-law-2018 / 12 | rejected | high | normalized L156。“经批准的项目”只是审批对象残片，与root-32同span同规则；拒绝本碎片，完整义务由corrected root-32承载。 |
| 56 | `company-law-2018-a12-p1-root-32` | company-law-2018 / 12 | corrected | high | duty / 公司 / 依法经过批准 |
| 57 | `company-law-2018-a13-p0-root-33` | company-law-2018 / 13 | corrected | high | procedure / 公司 / 依照公司章程的规定，由董事长、执行董事或者经理担任公司法定代表人，并依法登记 |
| 58 | `company-law-2018-a13-p0-root-34` | company-law-2018 / 13 | corrected | high | duty / 公司 / 办理变更登记 |
| 59 | `company-law-2018-a14-p0-root-35` | company-law-2018 / 14 | confirmed_correct | high | 确认原实例正确 |
| 60 | `company-law-2018-a14-p0-root-36` | company-law-2018 / 14 | corrected | high | duty / 公司 / 向公司登记机关申请登记，领取营业执照 |
| 61 | `company-law-2018-a14-p0-root-37` | company-law-2018 / 14 | confirmed_correct | high | 确认原实例正确 |
| 62 | `company-law-2018-a14-p1-root-38` | company-law-2018 / 14 | corrected | high | permission / 公司 / 设立子公司 |
| 63 | `company-law-2018-a15-p0-root-39` | company-law-2018 / 15 | confirmed_correct | high | 确认原实例正确 |
| 64 | `company-law-2018-a15-p0-root-40` | company-law-2018 / 15 | corrected | high | prohibition / 公司 / 成为对所投资企业的债务承担连带责任的出资人 |
| 65 | `company-law-2018-a16-p0-root-41` | company-law-2018 / 16 | corrected | high | procedure / 董事会或者股东会、股东大会 / 依照公司章程的规定作出公司向其他企业投资或者为他人提供担保的决议 |
| 66 | `company-law-2018-a16-p0-root-42` | company-law-2018 / 16 | corrected | high | prohibition / 公司 / 超过公司章程规定的投资或者担保总额及单项投资或者担保数额限额 |
| 67 | `company-law-2018-a16-p1-root-43` | company-law-2018 / 16 | corrected | high | duty / 股东会或者股东大会 / 对公司为公司股东或者实际控制人提供担保的事项作出决议 |
| 68 | `company-law-2018-a16-p2-root-44` | company-law-2018 / 16 | corrected | high | prohibition / 前款规定的股东或者受前款规定的实际控制人支配的股东 / 参加前款规定事项的表决 |
| 69 | `company-law-2018-a16-p2-root-45` | company-law-2018 / 16 | corrected | high | procedure / 出席会议的其他股东 / 以所持表决权的过半数通过该项表决 |
| 70 | `company-law-2018-a17-p0-root-46` | company-law-2018 / 17 | confirmed_correct | high | 确认原实例正确 |
| 71 | `company-law-2018-a17-p1-root-47` | company-law-2018 / 17 | confirmed_correct | high | 确认原实例正确 |
| 72 | `company-law-2018-a18-p0-root-48` | company-law-2018 / 18 | corrected | high | right / 公司职工 / 依照《中华人民共和国工会法》组织工会，开展工会活动，维护职工合法权益 |
| 73 | `company-law-2018-a18-p0-root-49` | company-law-2018 / 18 | confirmed_correct | high | 确认原实例正确 |
| 74 | `company-law-2018-a18-p0-root-50` | company-law-2018 / 18 | corrected | high | duty / 公司工会 / 代表职工就职工的劳动报酬、工作时间、福利、保险和劳动安全卫生等事项依法与公司签订集体合同 |
| 75 | `company-law-2018-a18-p1-root-51` | company-law-2018 / 18 | corrected | high | duty / 公司 / 依照宪法和有关法律的规定，通过职工代表大会或者其他形式，实行民主管理 |
| 76 | `company-law-2018-a18-p2-root-52` | company-law-2018 / 18 | confirmed_correct | high | 确认原实例正确 |
| 77 | `company-law-2018-a19-p0-root-53` | company-law-2018 / 19 | corrected | medium | other / 公司 / 根据中国共产党章程的规定设立中国共产党的组织，开展党的活动 |
| 78 | `company-law-2018-a19-p0-root-54` | company-law-2018 / 19 | corrected | medium | duty / 公司 / 为党组织的活动提供必要条件 |
| 79 | `company-law-2018-a20-p0-root-55` | company-law-2018 / 20 | corrected | high | duty / 公司股东 / 遵守法律、行政法规和公司章程，依法行使股东权利 |
| 80 | `company-law-2018-a20-p0-root-56` | company-law-2018 / 20 | corrected | high | prohibition / 公司股东 / 滥用股东权利损害公司或者其他股东的利益 |
| 81 | `company-law-2018-a20-p0-root-57` | company-law-2018 / 20 | corrected | high | prohibition / 公司股东 / 滥用公司法人独立地位和股东有限责任损害公司债权人的利益 |
| 82 | `company-law-2018-a20-p1-root-58` | company-law-2018 / 20 | corrected | high | liability / 公司股东 / 依法承担赔偿责任 |
| 83 | `company-law-2018-a20-p2-root-59` | company-law-2018 / 20 | corrected | high | liability / 公司股东 / 对公司债务承担连带责任 |
| 84 | `company-law-2018-a21-p0-root-60` | company-law-2018 / 21 | corrected | high | prohibition / 公司的控股股东、实际控制人、董事、监事、高级管理人员 / 利用其关联关系损害公司利益 |
| 85 | `company-law-2018-a21-p1-root-61` | company-law-2018 / 21 | corrected | high | liability / 公司的控股股东、实际控制人、董事、监事、高级管理人员 / 承担赔偿责任 |
| 86 | `company-law-2018-a22-p0-root-62` | company-law-2018 / 22 | corrected | high | other / 公司股东会或者股东大会、董事会 / 决议无效 |
| 87 | `company-law-2018-a22-p1-root-63` | company-law-2018 / 22 | corrected | high | permission / 股东 / 自决议作出之日起六十日内请求人民法院撤销决议 |
| 88 | `company-law-2018-a22-p2-root-64` | company-law-2018 / 22 | corrected | high | permission / 人民法院 / 应公司的请求，要求股东提供相应担保 |
| 89 | `company-law-2018-a22-p3-root-65` | company-law-2018 / 22 | corrected | high | duty / 公司 / 向公司登记机关申请撤销变更登记 |
| 90 | `company-law-2018-a23-p0-root-66` | company-law-2018 / 23 | corrected | medium | duty / 设立有限责任公司的发起人 / 具备股东符合法定人数、有符合公司章程规定的全体股东认缴的出资额、股东共同制定公司章程、有公司名称并建立符合有限责任公司要求的组织机构、有公司住所的条件 |
| 91 | `company-law-2018-a23-p1-一-67` | company-law-2018 / 23 | rejected | high | normalized L288。“股东符合法定人数”只是第23条设立条件的清单成员，已并入root-66；不独立成规范，拒绝本碎片。 |
| 92 | `company-law-2018-a23-p2-二-68` | company-law-2018 / 23 | rejected | high | normalized L288。“有符合公司章程规定的全体股东认缴的出资额”只是第23条设立条件的清单成员，已并入root-66；不独立成规范，拒绝本碎片。 |
| 93 | `company-law-2018-a23-p3-三-69` | company-law-2018 / 23 | rejected | high | normalized L288。“股东共同制定公司章程”只是第23条设立条件的清单成员，已并入root-66；不独立成规范，拒绝本碎片。 |
| 94 | `company-law-2018-a23-p4-四-70` | company-law-2018 / 23 | rejected | high | normalized L288。“有公司名称，建立符合有限责任公司要求的组织机构”只是第23条设立条件的清单成员，已并入root-66；不独立成规范，拒绝本碎片。 |
| 95 | `company-law-2018-a23-p5-五-71` | company-law-2018 / 23 | rejected | high | normalized L288。“有公司住所”只是第23条设立条件的清单成员，已并入root-66；不独立成规范，拒绝本碎片。 |
| 96 | `company-law-2018-a24-p0-root-72` | company-law-2018 / 24 | corrected | high | procedure / 股东 / 以五十个以下股东出资设立有限责任公司 |
| 97 | `company-law-2018-a25-p0-root-73` | company-law-2018 / 25 | corrected | high | duty / 有限责任公司 / 在公司章程中载明公司名称和住所、公司经营范围、公司注册资本、股东的姓名或者名称、股东的出资方式、出资额和出资时间、公司的机构及其产生办法、职权、议事规则、公司法定代表人、股东会会议认为需要规定的其他事项 |
| 98 | `company-law-2018-a25-p1-一-74` | company-law-2018 / 25 | rejected | high | normalized L314。“公司名称和住所”只是第25条章程记载事项的清单成员，已并入root-73；拒绝本碎片，不否认其法定内容。 |
| 99 | `company-law-2018-a25-p2-二-75` | company-law-2018 / 25 | rejected | high | normalized L314。“公司经营范围”只是第25条章程记载事项的清单成员，已并入root-73；拒绝本碎片，不否认其法定内容。 |
| 100 | `company-law-2018-a25-p3-三-76` | company-law-2018 / 25 | rejected | high | normalized L314。“公司注册资本”只是第25条章程记载事项的清单成员，已并入root-73；拒绝本碎片，不否认其法定内容。 |

## 五、校验与限制

- JSONL共100行，norm_id顺序与输入完全一致且100%唯一；每条均含norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected行的template与applicability成对且字段完整；confirmed_correct与rejected行的修正模板、适用性、引文均为null。
- 本轮只复核分配切片，不推断全库错误率；未修改inventory、黄金集、源码、normalized原文或Lean文件。完整机器可读修正见 [norm-c076.jsonl](<reviews/round2/norm-review/results/norm-c076.jsonl>)。
