# norm-c263 规范实例复核报告

复核对象：`reviews/round2/norm-review/slices-compact/norm-c263.jsonl` 全部 **100** 个实例，其中《中华人民共和国劳动合同法》2012年文本第75—98条61个实例，《中华人民共和国立法法》2015年文本第1—15条39个实例。

## 一、范围、依据与核验

- 逐条比对 `data/normalized/labor-contract-law-2012.json`、`data/normalized/legislation-law-2015.json` 对应条文，以及 `data/semantic/inventory_v2.json` 的 template、applicability、span、inherited_from、table。
- 已读取 `reviews/legal-experts/major-defects.md/json` 和 `reviews/legal-experts/skipped-fragments.md/json`。REP-0001 直接覆盖本片劳动合同法第80、81、84、86、88、89、90、93、95条；REP-0019 针对立法法2023年第111条，不在本2015年切片，但其“对象作主体、根据/并残片、需要误作义务”的同型风险已核对。
- 100/100 原 quote 与 normalized 条文及 inventory span 逐字一致，均为连续子串；本片全部 `region=main`、`table={}`。两份 normalized 文档均不在 skipped-fragments 文档清单中，无需恢复附件/表格碎片。第85条主干、第88条三个后果规范及立法法第7条第三款因修正后条件/主体跨出原 span，`corrected_quote` 扩展为覆盖完整语义来源的连续原文；其余为 null。
- 官方文本链接取自 normalized 的 `source.detail_url`：劳动合同法 <https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf74d7106b3>；立法法 <https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E7%AB%8B%E6%B3%95%E6%B3%95&id=2c909fdd678bf17901678bf783fc0767>。
- 只写本报告及同名 JSONL；未修改 inventory、黄金集、normalized 数据或源码。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 97 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 71 |
| medium | 29 |
| low | 0 |

修正字段分布（同一实例可计多字段；按原 inventory 字段比较）：

| 字段 | 修正数 |
|---|---:|
| modality | 44 |
| actor_role | 71 |
| action_key | 84 |
| stage | 73 |
| conditions | 83 |
| exceptions | 5 |
| time_scope | 19 |
| inherited_from | 36 |
| consequence | 33 |
| priority | 1 |
| quote | 5 |

## 三、主要复核结论

1. **劳动合同法通用责任模板（REP-0001）已按正确粒度重建。** 第80、81、84、86、88、89、90、93、95条不再以“赔偿·”残片作为动作键；责任主体、触发违法行为、损害结果和责任类型分别进入 actor_role、conditions、consequence。第88条四项违法用工情形同时进入行政处罚、刑事责任和民事赔偿的适用条件，并保留四个禁止性分项。
2. **行政处理主体与受处理对象分离。** 第80、81、83、84、85、89、92条中“由劳动行政部门责令/处罚”的动作主体改为劳动行政部门；用人单位、劳务派遣单位、用工单位是条件或规制对象。第84条第三款的“依照前款”继承第二款处罚规范。
3. **时间与阶段补全。** 第82条二倍工资、第83条试用期赔偿、第85条限期支付/逾期加付、第92条限期改正/逾期不改正、第97条过渡计算、第98条施行日均保留完整时间口径；立法法各条统一标识 `legislation`，劳动监督、复核、执行阶段分别标识。
4. **立法法主体与权限重分层。** 第7、8、9、13条等立法权限由 other/right/duty 改为 power；第3—6条及第6条第二款义务主体补为“立法主体”；第8条十一项法律保留范围均继承主干并去除序号；第9条授权决定权与国务院制定行政法规权限拆分为不同主体。
5. **清理错误继承与自引用。** 第10条 root-27 自引用删除；root-28 因不构成独立义务被拒绝并并入 root-27；root-29、root-30 改接授权决定主干。劳动合同法第97条错误串联继承全部删除，第84、92、93、95、96条按实际指代重建。
6. **拆分、合并与拒绝。** 保留同句不同主体/模态的规范（如第79条举报权与核实处理义务、第95条赔偿/处分/刑责）；第10条 root-28 为同句内容重复且无独立规范内容，唯一拒绝；第85、88条分项作为独立禁止性规范保留，同时并入主干条件。5处扩展 corrected_quote 均为连续原文，无需重建表格。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `labor-contract-law-2012-a75-p0-root-249` | labor-contract-law-2012 / 75 | confirmed_correct | high | 义务主体、协助提供材料义务、监督检查条件及 investigation 阶段均正确；同句劳动行政部门的查阅/检查权是另一规范，不影响本条成立。 |
| 2 | `labor-contract-law-2012-a75-p1-root-250` | labor-contract-law-2012 / 75 | corrected | high | duty / 劳动行政部门的工作人员 / 出示证件，依法行使职权，文明执法 |
| 3 | `labor-contract-law-2012-a76-p0-root-251` | labor-contract-law-2012 / 76 | corrected | medium | power / 县级以上人民政府建设、卫生、安全生产监督管理等有关主管部门 / 在各自职责范围内对用人单位执行劳动合同制度的情况进行监督管理 |
| 4 | `labor-contract-law-2012-a77-p0-root-252` | labor-contract-law-2012 / 77 | confirmed_correct | high | 劳动者在合法权益受侵害时要求有关部门处理或申请仲裁、提起诉讼，right 模态、主体、动作、条件和 review 阶段均与原文一致。 |
| 5 | `labor-contract-law-2012-a78-p0-root-253` | labor-contract-law-2012 / 78 | corrected | high | duty / 工会 / 依法维护劳动者的合法权益，对用人单位履行劳动合同、集体合同的情况进行监督 |
| 6 | `labor-contract-law-2012-a78-p0-root-254` | labor-contract-law-2012 / 78 | corrected | high | right / 工会 / 提出意见或者要求纠正 |
| 7 | `labor-contract-law-2012-a78-p0-root-255` | labor-contract-law-2012 / 78 | corrected | high | duty / 工会 / 依法给予支持和帮助 |
| 8 | `labor-contract-law-2012-a79-p0-root-256` | labor-contract-law-2012 / 79 | corrected | high | right / 任何组织或者个人 / 对违反本法的行为进行举报 |
| 9 | `labor-contract-law-2012-a79-p0-root-257` | labor-contract-law-2012 / 79 | corrected | medium | duty / 县级以上人民政府劳动行政部门 / 及时核实、处理举报，并对举报有功人员给予奖励 |
| 10 | `labor-contract-law-2012-a80-p0-root-258` | labor-contract-law-2012 / 80 | corrected | medium | penalty / 劳动行政部门 / 责令改正并给予警告 |
| 11 | `labor-contract-law-2012-a80-p0-root-259` | labor-contract-law-2012 / 80 | corrected | high | liability / 用人单位 / 规章制度违反法律法规并造成劳动者损害而承担赔偿责任 |
| 12 | `labor-contract-law-2012-a81-p0-root-260` | labor-contract-law-2012 / 81 | corrected | medium | power / 劳动行政部门 / 责令改正 |
| 13 | `labor-contract-law-2012-a81-p0-root-261` | labor-contract-law-2012 / 81 | corrected | high | liability / 用人单位 / 劳动合同文本不合规并造成劳动者损害而承担赔偿责任 |
| 14 | `labor-contract-law-2012-a82-p0-root-262` | labor-contract-law-2012 / 82 | corrected | high | duty / 用人单位 / 向劳动者每月支付二倍的工资 |
| 15 | `labor-contract-law-2012-a82-p1-root-263` | labor-contract-law-2012 / 82 | corrected | high | duty / 用人单位 / 自应当订立无固定期限劳动合同之日起向劳动者每月支付二倍的工资 |
| 16 | `labor-contract-law-2012-a83-p0-root-264` | labor-contract-law-2012 / 83 | corrected | medium | power / 劳动行政部门 / 责令改正 |
| 17 | `labor-contract-law-2012-a83-p0-root-265` | labor-contract-law-2012 / 83 | corrected | high | liability / 用人单位 / 以劳动者试用期满月工资为标准，按已经履行的超过法定试用期的期间向劳动者支付赔偿金 |
| 18 | `labor-contract-law-2012-a84-p0-root-266` | labor-contract-law-2012 / 84 | corrected | medium | penalty / 劳动行政部门 / 责令限期退还劳动者居民身份证等证件，并依照有关法律规定给予处罚 |
| 19 | `labor-contract-law-2012-a84-p1-root-267` | labor-contract-law-2012 / 84 | corrected | high | penalty / 劳动行政部门 / 责令限期退还劳动者财物，并按每人五百元以上二千元以下标准处以罚款 |
| 20 | `labor-contract-law-2012-a84-p1-root-268` | labor-contract-law-2012 / 84 | corrected | high | liability / 用人单位 / 违法收取劳动者财物并造成劳动者损害而承担赔偿责任 |
| 21 | `labor-contract-law-2012-a84-p2-root-269` | labor-contract-law-2012 / 84 | corrected | high | penalty / 劳动行政部门 / 依照前款规定对扣押劳动者档案或者其他物品的用人单位处以处罚 |
| 22 | `labor-contract-law-2012-a85-p0-root-270` | labor-contract-law-2012 / 85 | corrected | medium | power / 劳动行政部门 / 责令用人单位限期支付劳动报酬、加班费或者经济补偿 |
| 23 | `labor-contract-law-2012-a85-p0-root-271` | labor-contract-law-2012 / 85 | corrected | high | duty / 用人单位 / 支付劳动报酬低于当地最低工资标准的差额部分 |
| 24 | `labor-contract-law-2012-a85-p0-root-272` | labor-contract-law-2012 / 85 | corrected | high | penalty / 劳动行政部门 / 责令用人单位按应付金额百分之五十以上百分之一百以下的标准向劳动者加付赔偿金 |
| 25 | `labor-contract-law-2012-a85-p1-一-273` | labor-contract-law-2012 / 85 | corrected | medium | prohibition / 用人单位 / 未按照劳动合同的约定或者国家规定及时足额支付劳动者劳动报酬 |
| 26 | `labor-contract-law-2012-a85-p2-二-274` | labor-contract-law-2012 / 85 | corrected | medium | prohibition / 用人单位 / 低于当地最低工资标准支付劳动者工资 |
| 27 | `labor-contract-law-2012-a85-p3-三-275` | labor-contract-law-2012 / 85 | corrected | medium | prohibition / 用人单位 / 安排加班不支付加班费 |
| 28 | `labor-contract-law-2012-a85-p4-四-276` | labor-contract-law-2012 / 85 | corrected | medium | prohibition / 用人单位 / 解除或者终止劳动合同，未依照本法规定向劳动者支付经济补偿 |
| 29 | `labor-contract-law-2012-a86-p0-root-277` | labor-contract-law-2012 / 86 | corrected | high | liability / 有过错的一方 / 劳动合同被确认无效并给对方造成损害而承担赔偿责任 |
| 30 | `labor-contract-law-2012-a87-p0-root-278` | labor-contract-law-2012 / 87 | corrected | high | liability / 用人单位 / 依照本法第四十七条规定的经济补偿标准的二倍向劳动者支付赔偿金 |
| 31 | `labor-contract-law-2012-a88-p0-root-279` | labor-contract-law-2012 / 88 | corrected | medium | penalty / 有关行政机关 / 依法给予行政处罚 |
| 32 | `labor-contract-law-2012-a88-p0-root-280` | labor-contract-law-2012 / 88 | corrected | high | liability / 用人单位 / 有本法第八十八条所列情形之一并构成犯罪而承担刑事责任 |
| 33 | `labor-contract-law-2012-a88-p0-root-281` | labor-contract-law-2012 / 88 | corrected | high | liability / 用人单位 / 有本法第八十八条所列情形之一并给劳动者造成损害而承担赔偿责任 |
| 34 | `labor-contract-law-2012-a88-p1-一-282` | labor-contract-law-2012 / 88 | corrected | medium | prohibition / 用人单位 / 以暴力、威胁或者非法限制人身自由的手段强迫劳动 |
| 35 | `labor-contract-law-2012-a88-p2-二-283` | labor-contract-law-2012 / 88 | corrected | medium | prohibition / 用人单位 / 违章指挥或者强令冒险作业危及劳动者人身安全 |
| 36 | `labor-contract-law-2012-a88-p3-三-284` | labor-contract-law-2012 / 88 | corrected | medium | prohibition / 用人单位 / 侮辱、体罚、殴打、非法搜查或者拘禁劳动者 |
| 37 | `labor-contract-law-2012-a88-p4-四-285` | labor-contract-law-2012 / 88 | corrected | medium | prohibition / 用人单位 / 劳动条件恶劣、环境污染严重，给劳动者身心健康造成严重损害 |
| 38 | `labor-contract-law-2012-a89-p0-root-286` | labor-contract-law-2012 / 89 | corrected | medium | power / 劳动行政部门 / 责令改正 |
| 39 | `labor-contract-law-2012-a89-p0-root-287` | labor-contract-law-2012 / 89 | corrected | high | liability / 用人单位 / 未出具解除或者终止劳动合同的书面证明并造成劳动者损害而承担赔偿责任 |
| 40 | `labor-contract-law-2012-a90-p0-root-288` | labor-contract-law-2012 / 90 | corrected | high | liability / 劳动者 / 违反本法规定解除劳动合同或者违反保密、竞业限制义务并给用人单位造成损失而承担赔偿责任 |
| 41 | `labor-contract-law-2012-a91-p0-root-289` | labor-contract-law-2012 / 91 | corrected | high | liability / 用人单位 / 招用与其他用人单位尚未解除或者终止劳动合同的劳动者并给其他用人单位造成损失而承担连带赔偿责任 |
| 42 | `labor-contract-law-2012-a92-p0-root-290` | labor-contract-law-2012 / 92 | corrected | high | penalty / 劳动行政部门 / 责令停止违法行为，没收违法所得，并处违法所得一倍以上五倍以下的罚款 |
| 43 | `labor-contract-law-2012-a92-p0-root-291` | labor-contract-law-2012 / 92 | corrected | high | permission / 劳动行政部门 / 对没有违法所得的擅自经营劳务派遣业务行为处五万元以下罚款 |
| 44 | `labor-contract-law-2012-a92-p1-root-292` | labor-contract-law-2012 / 92 | corrected | medium | power / 劳动行政部门 / 责令劳务派遣单位、用工单位限期改正 |
| 45 | `labor-contract-law-2012-a92-p1-root-293` | labor-contract-law-2012 / 92 | corrected | high | penalty / 劳动行政部门 / 逾期不改正时按每人五千元以上一万元以下标准处以罚款，并对劳务派遣单位吊销其劳务派遣业务经营许可证 |
| 46 | `labor-contract-law-2012-a92-p1-root-294` | labor-contract-law-2012 / 92 | corrected | high | liability / 劳务派遣单位与用工单位 / 用工单位给被派遣劳动者造成损害而承担连带赔偿责任 |
| 47 | `labor-contract-law-2012-a93-p0-root-295` | labor-contract-law-2012 / 93 | corrected | medium | liability / 有关国家机关 / 对不具备合法经营资格的用人单位的违法犯罪行为依法追究法律责任 |
| 48 | `labor-contract-law-2012-a93-p0-root-296` | labor-contract-law-2012 / 93 | corrected | high | duty / 该单位或者其出资人 / 依照本法有关规定向劳动者支付劳动报酬、经济补偿、赔偿金 |
| 49 | `labor-contract-law-2012-a93-p0-root-297` | labor-contract-law-2012 / 93 | corrected | high | liability / 该单位或者其出资人 / 给劳动者造成损害而承担赔偿责任 |
| 50 | `labor-contract-law-2012-a94-p0-root-298` | labor-contract-law-2012 / 94 | corrected | high | liability / 发包的组织与个人承包经营者 / 个人承包经营违反本法规定招用劳动者并给劳动者造成损害而承担连带赔偿责任 |
| 51 | `labor-contract-law-2012-a95-p0-root-299` | labor-contract-law-2012 / 95 | corrected | high | liability / 劳动行政部门和其他有关主管部门及其工作人员 / 玩忽职守、不履行法定职责或者违法行使职权并给劳动者或者用人单位造成损害而承担赔偿责任 |
| 52 | `labor-contract-law-2012-a95-p0-root-300` | labor-contract-law-2012 / 95 | corrected | medium | penalty / 有关机关 / 依法对直接负责的主管人员和其他直接责任人员给予行政处分 |
| 53 | `labor-contract-law-2012-a95-p0-root-301` | labor-contract-law-2012 / 95 | corrected | medium | liability / 司法机关 / 对构成本条犯罪的责任人员依法追究刑事责任 |
| 54 | `labor-contract-law-2012-a96-p0-root-302` | labor-contract-law-2012 / 96 | corrected | medium | procedure / 事业单位与实行聘用制的工作人员 / 在订立、履行、变更、解除或者终止劳动合同时，法律、行政法规或者国务院另有规定的，依照其规定 |
| 55 | `labor-contract-law-2012-a96-p0-root-303` | labor-contract-law-2012 / 96 | corrected | medium | procedure / 事业单位与实行聘用制的工作人员 / 未作规定的，依照本法有关规定执行 |
| 56 | `labor-contract-law-2012-a97-p0-root-304` | labor-contract-law-2012 / 97 | corrected | high | duty / 用人单位和劳动者 / 继续履行本法施行前已依法订立且在本法施行之日存续的劳动合同 |
| 57 | `labor-contract-law-2012-a97-p0-root-305` | labor-contract-law-2012 / 97 | corrected | high | effect / 用人单位和劳动者 / 连续订立固定期限劳动合同的次数自本法施行后续订固定期限劳动合同时开始计算 |
| 58 | `labor-contract-law-2012-a97-p1-root-306` | labor-contract-law-2012 / 97 | corrected | high | duty / 用人单位和劳动者 / 自本法施行之日起一个月内订立书面劳动合同 |
| 59 | `labor-contract-law-2012-a97-p2-root-307` | labor-contract-law-2012 / 97 | corrected | high | duty / 用人单位 / 计算经济补偿年限时自本法施行之日起计算 |
| 60 | `labor-contract-law-2012-a97-p2-root-308` | labor-contract-law-2012 / 97 | corrected | high | duty / 用人单位 / 按照当时有关规定向劳动者支付经济补偿 |
| 61 | `labor-contract-law-2012-a98-p0-root-309` | labor-contract-law-2012 / 98 | corrected | high | effect / 未标明 / 自2008年1月1日起施行 |
| 62 | `legislation-law-2015-a1-p0-root-1` | legislation-law-2015 / 1 | corrected | medium | purpose / 全国人民代表大会 / 制定本法 |
| 63 | `legislation-law-2015-a2-p0-root-2` | legislation-law-2015 / 2 | corrected | high | procedure / 法律、行政法规、地方性法规、自治条例和单行条例的制定机关 / 适用本法 |
| 64 | `legislation-law-2015-a2-p1-root-3` | legislation-law-2015 / 2 | corrected | high | procedure / 国务院部门规章和地方政府规章的制定机关 / 依照本法的有关规定执行 |
| 65 | `legislation-law-2015-a3-p0-root-4` | legislation-law-2015 / 3 | corrected | medium | duty / 立法主体 / 遵循宪法的基本原则，以经济建设为中心，坚持社会主义道路、人民民主专政、中国共产党的领导、马克思列宁主义毛泽东思想邓小平理论和改革开放 |
| 66 | `legislation-law-2015-a4-p0-root-5` | legislation-law-2015 / 4 | corrected | medium | duty / 立法主体 / 依照法定的权限和程序，从国家整体利益出发，维护社会主义法制的统一和尊严 |
| 67 | `legislation-law-2015-a5-p0-root-6` | legislation-law-2015 / 5 | corrected | medium | duty / 立法主体 / 体现人民的意志，发扬社会主义民主，坚持立法公开，保障人民通过多种途径参与立法活动 |
| 68 | `legislation-law-2015-a6-p0-root-7` | legislation-law-2015 / 6 | corrected | medium | duty / 立法主体 / 从实际出发，适应经济社会发展和全面深化改革的要求，科学合理地规定公民、法人和其他组织的权利与义务、国家机关的权力与责任 |
| 69 | `legislation-law-2015-a6-p1-root-8` | legislation-law-2015 / 6 | corrected | medium | duty / 立法主体 / 使法律规范明确、具体，具有针对性和可执行性 |
| 70 | `legislation-law-2015-a7-p0-root-9` | legislation-law-2015 / 7 | corrected | high | power / 全国人民代表大会和全国人民代表大会常务委员会 / 行使国家立法权 |
| 71 | `legislation-law-2015-a7-p1-root-10` | legislation-law-2015 / 7 | corrected | high | power / 全国人民代表大会 / 制定和修改刑事、民事、国家机构的和其他的基本法律 |
| 72 | `legislation-law-2015-a7-p2-root-11` | legislation-law-2015 / 7 | corrected | high | power / 全国人民代表大会常务委员会 / 制定和修改除应当由全国人民代表大会制定的法律以外的其他法律 |
| 73 | `legislation-law-2015-a7-p2-root-12` | legislation-law-2015 / 7 | corrected | high | prohibition / 全国人民代表大会常务委员会 / 对全国人民代表大会制定的法律进行部分补充和修改时同该法律的基本原则相抵触 |
| 74 | `legislation-law-2015-a8-p0-root-13` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对第八条所列事项制定法律 |
| 75 | `legislation-law-2015-a8-p1-一-14` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对国家主权的事项制定法律 |
| 76 | `legislation-law-2015-a8-p2-二-15` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对各级人民代表大会、人民政府、人民法院和人民检察院的产生、组织和职权事项制定法律 |
| 77 | `legislation-law-2015-a8-p3-三-16` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对民族区域自治制度、特别行政区制度、基层群众自治制度事项制定法律 |
| 78 | `legislation-law-2015-a8-p4-四-17` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对犯罪和刑罚事项制定法律 |
| 79 | `legislation-law-2015-a8-p5-五-18` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对公民政治权利的剥夺、限制人身自由的强制措施和处罚事项制定法律 |
| 80 | `legislation-law-2015-a8-p6-六-19` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对税种的设立、税率的确定和税收征收管理等税收基本制度制定法律 |
| 81 | `legislation-law-2015-a8-p7-七-20` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对非国有财产的征收、征用事项制定法律 |
| 82 | `legislation-law-2015-a8-p8-八-21` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对民事基本制度制定法律 |
| 83 | `legislation-law-2015-a8-p9-九-22` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对基本经济制度以及财政、海关、金融和外贸的基本制度制定法律 |
| 84 | `legislation-law-2015-a8-p10-十-23` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对诉讼和仲裁制度制定法律 |
| 85 | `legislation-law-2015-a8-p11-十一-24` | legislation-law-2015 / 8 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对必须由全国人民代表大会及其常务委员会制定法律的其他事项制定法律 |
| 86 | `legislation-law-2015-a9-p0-root-25` | legislation-law-2015 / 9 | corrected | high | power / 全国人民代表大会及其常务委员会 / 作出决定授权国务院 |
| 87 | `legislation-law-2015-a9-p0-root-26` | legislation-law-2015 / 9 | corrected | high | permission / 国务院 / 根据实际需要，对其中的部分事项先制定行政法规 |
| 88 | `legislation-law-2015-a10-p0-root-27` | legislation-law-2015 / 10 | corrected | high | duty / 全国人民代表大会及其常务委员会 / 在授权决定中明确授权的目的、事项、范围、期限以及被授权机关实施授权决定应当遵循的原则 |
| 89 | `legislation-law-2015-a10-p0-root-28` | legislation-law-2015 / 10 | rejected | high | 同句第二个“应当”只修饰“被授权机关实施授权决定应当遵循的原则”，是授权决定必须写明的内容，并非被授权机关的独立义务；应并入 legislation-law-2015-a10-p0-root-27，拒绝独立成例。 |
| 90 | `legislation-law-2015-a10-p1-root-29` | legislation-law-2015 / 10 | corrected | high | prohibition / 全国人民代表大会及其常务委员会 / 将授权期限规定为超过五年 |
| 91 | `legislation-law-2015-a10-p2-root-30` | legislation-law-2015 / 10 | corrected | high | duty / 被授权机关 / 在授权期限届满的六个月以前向授权机关报告授权决定实施情况，并提出是否需要制定有关法律的意见 |
| 92 | `legislation-law-2015-a10-p2-root-31` | legislation-law-2015 / 10 | corrected | high | permission / 被授权机关 / 提出需要继续授权的相关意见 |
| 93 | `legislation-law-2015-a11-p0-root-32` | legislation-law-2015 / 11 | corrected | high | duty / 全国人民代表大会及其常务委员会 / 及时制定法律 |
| 94 | `legislation-law-2015-a11-p0-root-33` | legislation-law-2015 / 11 | corrected | high | effect / 相应立法事项的授权 / 终止 |
| 95 | `legislation-law-2015-a12-p0-root-34` | legislation-law-2015 / 12 | corrected | high | duty / 被授权机关 / 严格按照授权决定行使被授予的权力 |
| 96 | `legislation-law-2015-a12-p1-root-35` | legislation-law-2015 / 12 | corrected | high | prohibition / 被授权机关 / 将被授予的权力转授给其他机关 |
| 97 | `legislation-law-2015-a13-p0-root-36` | legislation-law-2015 / 13 | corrected | high | permission / 全国人民代表大会及其常务委员会 / 根据改革发展的需要，决定就行政管理等领域的特定事项授权在一定期限内在部分地方暂时调整或者暂时停止适用法律的部分规定 |
| 98 | `legislation-law-2015-a14-p0-root-37` | legislation-law-2015 / 14 | corrected | high | permission / 全国人民代表大会主席团 / 向全国人民代表大会提出法律案 |
| 99 | `legislation-law-2015-a14-p1-root-38` | legislation-law-2015 / 14 | corrected | high | permission / 全国人民代表大会常务委员会、国务院、中央军事委员会、最高人民法院、最高人民检察院、全国人民代表大会各专门委员会 / 向全国人民代表大会提出法律案 |
| 100 | `legislation-law-2015-a15-p0-root-39` | legislation-law-2015 / 15 | corrected | high | permission / 一个代表团或者三十名以上的代表联名 / 向全国人民代表大会提出法律案 |

## 五、需工程侧注意的建模口径

- 本报告使用 `legislation` 标识立法活动阶段；该值用于本批立法法条文的复核建议，不代表已修改源码枚举。
- 第76条、第80/81/83/89条行政监督管理/责令改正使用 `power`，第80/84/85/88/92条含行政处罚内容使用 `penalty`；这是职权与制裁的模态分层，未把受规制对象当作动作主体。
- 第85、88条分项原为名词化违法情形，本报告保留为 `prohibition` 分项并继承主干；若建模系统只允许一个 chapeau＋子项结构，可将分项作为子项 metadata，但必须保留其触发内容，不得丢弃。
- 第93条“有关国家机关”、第95条“有关机关/司法机关”是法条未明示实施主体时的角色化补足，置信度为 medium；不影响已明确的责任主体和触发条件。
- 所有非空 `corrected_inherited_from` 均指向仓内已有 norm_id，且无自引用；修正模板ID均唯一。

## 六、置信度与限制

高置信度 71 条，中置信度 29 条，低置信度 0 条。中置信度主要涉及立法主体角色化、行政处理权/制裁的模态选择，以及法条未明示的追究/处分机关。

本轮只复核分配的100个实例，不推断全库错误率，不修改 inventory、黄金集或源码。修正建议以 `norm-c263.jsonl` 的 `corrected_template`、`corrected_applicability`、`corrected_inherited_from` 为准。
