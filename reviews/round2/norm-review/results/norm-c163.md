# norm-c163 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c163.jsonl](<reviews/round2/norm-review/slices-compact/norm-c163.jsonl>) 全部 **100** 个实例：石油天然气管道保护法第39—61条71项，居民身份证法第1—12条29项。
- 逐条比对两份 normalized 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、span、applicability、inherited_from、table；并读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片两部法律，本片沿用其主体绑定、条件/例外、碎片拒绝、附件规范优先等复核原则。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；全部 region=main、table={}。两份文档的 skipped_fragments 均为空，本片无附件/表格恢复问题。
- 4条 corrected_quote 仅用于收窄或扩展连续原文：第41条禁止句、第49条设置航标义务、第50条与第54条处罚主干吸收列举项；扩展/收窄区间已写入 corrected_template.id，落库时仍须同步 span 与 quote_sha256。
- 官方文本链接取自 normalized 的 source.detail_url（国家法律法规数据库）。未修改 inventory、黄金集、源码或 normalized 数据。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 4 |
| corrected | 84 |
| rejected | 12 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 83 |
| medium | 17 |
| low | 0 |

## 三、主要缺陷与处理

1. **主体错绑**：法源“法律”、泛称“国家/政府/企业/部门”不是具体规范主体；罚款与处分改标承受主体，被动验收与发证句按施事者或上下文补足。
2. **动作污染**：清除条号、项号、整句自指、‘下列’占位及句尾混入的另一主体；复合同主体义务用分号保留。
3. **条件、时间与阶段**：第50条七项、第54条五项违法情形并入主干；第39条事故应急改为 execution；第48条泄洪通知与第11条迁移记载按 service/execution 处理；日期、期限和即时性补入 time_scope。
4. **拒绝与合并**：拒绝第50条7项、第54条5项纯违法情形碎片，共12项；其完整条件已写入 root-126/147，处罚与处分实例通过 inherited_from 关联。
5. **定义与继承**：第58条五项附属设施定义全部直接继承 root-157，清除链式继承；居民身份证登记项目、号码与功能范围按 definition 重建。
6. **拆分边界**：管道保护法第41条回收义务与禁止、第49条设标义务与费用、居民身份证法第3条第2款号码定义与编制义务、管道保护法第56条机关改正与人员处分，均在本行保留可执行部分并在 evidence 指明另一实例的拆分去向；未擅自增加第101行。
7. **表格与专家报告**：本片无表格/附件误隔离；major-defects 所示‘对象作主体、根据/并残片、需要误作义务’未在本片复现，但本片仍有大量同源主体绑定与动作切分问题。

## 四、逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf70e16059b-a39-p1-root-96` | 石油天然气管道保护法 / 39 | corrected | high | duty / 管道企业 / 立即启动本企业管道事故应急预案；按照规定及时通报可能受到事故危害的单位和居民；采取有效措施消除或者减轻事故危害；依照有关事故调查处理的法律、行政法… |
| 2 | `external-audit-2c909fdd678bf17901678bf70e16059b-a39-p2-root-97` | 石油天然气管道保护法 / 39 | corrected | high | duty / 接到报告的主管管道保护工作的部门 / 按照规定及时上报事故情况；根据管道事故的实际情况组织采取事故处置措施或者报请人民政府及时启动本行政区域管道事故应急预案；组… |
| 3 | `external-audit-2c909fdd678bf17901678bf70e16059b-a40-p0-root-98` | 石油天然气管道保护法 / 40 | corrected | high | duty / 管道企业 / 及时治理管道泄漏的石油和因管道抢修排放的石油造成的环境污染 |
| 4 | `external-audit-2c909fdd678bf17901678bf70e16059b-a40-p0-root-99` | 石油天然气管道保护法 / 40 | corrected | high | right / 管道企业 / 向第三人追偿治理费用 |
| 5 | `external-audit-2c909fdd678bf17901678bf70e16059b-a40-p1-root-100` | 石油天然气管道保护法 / 40 | corrected | high | procedure / 未标明 / 环境污染损害的赔偿责任，适用《中华人民共和国侵权责任法》和防治环境污染的法律的有关规定 |
| 6 | `external-audit-2c909fdd678bf17901678bf70e16059b-a41-p0-root-101` | 石油天然气管道保护法 / 41 | corrected | medium | prohibition / 任何单位和个人 / 侵占、盗窃、哄抢管道泄漏的石油和因管道抢修排放的石油 |
| 7 | `external-audit-2c909fdd678bf17901678bf70e16059b-a42-p0-root-102` | 石油天然气管道保护法 / 42 | corrected | high | duty / 管道企业 / 采取必要的安全防护措施；报县级以上地方人民政府主管管道保护工作的部门备案 |
| 8 | `external-audit-2c909fdd678bf17901678bf70e16059b-a43-p0-root-103` | 石油天然气管道保护法 / 43 | corrected | high | procedure / 未标明 / 依照《中华人民共和国人民武装警察法》和国务院、中央军事委员会的有关规定执行 |
| 9 | `external-audit-2c909fdd678bf17901678bf70e16059b-a44-p0-root-104` | 石油天然气管道保护法 / 44 | corrected | high | procedure / 未标明 / 管道建设工程与其他建设工程的相遇关系，依照法律的规定处理 |
| 10 | `external-audit-2c909fdd678bf17901678bf70e16059b-a44-p0-root-105` | 石油天然气管道保护法 / 44 | corrected | high | duty / 建设工程双方 / 按照后开工服从先开工或者已建成、同时开工时后批准服从先批准的原则协商处理；为对方提供必要的便利 |
| 11 | `external-audit-2c909fdd678bf17901678bf70e16059b-a44-p1-一-106` | 石油天然气管道保护法 / 44 | corrected | high | duty / 后开工的建设工程一方 / 服从先开工或者已建成的建设工程 |
| 12 | `external-audit-2c909fdd678bf17901678bf70e16059b-a44-p2-二-107` | 石油天然气管道保护法 / 44 | corrected | high | duty / 后批准的建设工程一方 / 服从先批准的建设工程 |
| 13 | `external-audit-2c909fdd678bf17901678bf70e16059b-a44-p3-root-108` | 石油天然气管道保护法 / 44 | corrected | high | duty / 后开工或者后批准的建设工程一方 / 符合先开工、已建成或者先批准的建设工程的安全防护要求 |
| 14 | `external-audit-2c909fdd678bf17901678bf70e16059b-a44-p3-root-109` | 石油天然气管道保护法 / 44 | corrected | high | duty / 后开工或者后批准的建设工程一方 / 承担由此增加的费用 |
| 15 | `external-audit-2c909fdd678bf17901678bf70e16059b-a44-p4-root-110` | 石油天然气管道保护法 / 44 | corrected | high | duty / 建设工程双方 / 协商确定施工作业方案；签订安全防护协议；指派专门人员现场监督、指导对方施工 |
| 16 | `external-audit-2c909fdd678bf17901678bf70e16059b-a45-p0-root-111` | 石油天然气管道保护法 / 45 | corrected | high | duty / 其他工程建设单位 / 按照管道建设工程的需要，预留管道通道或者预建管道通过设施 |
| 17 | `external-audit-2c909fdd678bf17901678bf70e16059b-a45-p0-root-112` | 石油天然气管道保护法 / 45 | corrected | high | duty / 管道企业 / 承担由此增加的费用 |
| 18 | `external-audit-2c909fdd678bf17901678bf70e16059b-a45-p1-root-113` | 石油天然气管道保护法 / 45 | corrected | high | duty / 管道建设单位 / 按照其他建设工程的需要，预留通道或者预建相关设施 |
| 19 | `external-audit-2c909fdd678bf17901678bf70e16059b-a45-p1-root-114` | 石油天然气管道保护法 / 45 | corrected | high | duty / 其他工程建设单位 / 承担由此增加的费用 |
| 20 | `external-audit-2c909fdd678bf17901678bf70e16059b-a46-p0-root-115` | 石油天然气管道保护法 / 46 | corrected | high | duty / 管道企业 / 与矿产资源开采企业协商确定管道的安全防护方案 |
| 21 | `external-audit-2c909fdd678bf17901678bf70e16059b-a46-p0-root-116` | 石油天然气管道保护法 / 46 | corrected | high | duty / 管道企业 / 承担由此增加的费用 |
| 22 | `external-audit-2c909fdd678bf17901678bf70e16059b-a46-p1-root-117` | 石油天然气管道保护法 / 46 | corrected | high | duty / 矿产资源开采企业 / 承担由此增加的费用 |
| 23 | `external-audit-2c909fdd678bf17901678bf70e16059b-a47-p0-root-118` | 石油天然气管道保护法 / 47 | corrected | medium | duty / 铁路、公路等建设工程的建设单位 / 事先通知管道企业；注意保护下游已建成的管道水工防护设施 |
| 24 | `external-audit-2c909fdd678bf17901678bf70e16059b-a47-p1-root-119` | 石油天然气管道保护法 / 47 | corrected | high | duty / 工程建设单位 / 承担由此增加的费用 |
| 25 | `external-audit-2c909fdd678bf17901678bf70e16059b-a48-p0-root-120` | 石油天然气管道保护法 / 48 | corrected | high | duty / 县级以上地方人民政府水行政主管部门 / 兼顾管道的保护 |
| 26 | `external-audit-2c909fdd678bf17901678bf70e16059b-a48-p1-root-121` | 石油天然气管道保护法 / 48 | corrected | high | duty / 县级以上地方人民政府水行政主管部门 / 在泄洪方案确定后，及时将泄洪量和泄洪时间通知本级人民政府主管管道保护工作的部门和管道企业或者向社会公告 |
| 27 | `external-audit-2c909fdd678bf17901678bf70e16059b-a48-p1-root-122` | 石油天然气管道保护法 / 48 | corrected | high | duty / 主管管道保护工作的部门和管道企业 / 对管道采取防洪保护措施 |
| 28 | `external-audit-2c909fdd678bf17901678bf70e16059b-a49-p0-root-123` | 石油天然气管道保护法 / 49 | corrected | high | duty / 未标明 / 进行通航标准技术论证；经航道主管部门批准 |
| 29 | `external-audit-2c909fdd678bf17901678bf70e16059b-a49-p0-root-124` | 石油天然气管道保护法 / 49 | corrected | medium | duty / 未标明 / 经航道主管部门验收 |
| 30 | `external-audit-2c909fdd678bf17901678bf70e16059b-a49-p1-root-125` | 石油天然气管道保护法 / 49 | corrected | medium | duty / 施工作业单位 / 在批准的施工区域内设置航标 |
| 31 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p0-root-126` | 石油天然气管道保护法 / 50 | corrected | high | procedure / 县级以上地方人民政府主管管道保护工作的部门 / 责令限期改正 |
| 32 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p0-root-127` | 石油天然气管道保护法 / 50 | corrected | high | penalty / 管道企业 / 处二万元以上十万元以下的罚款 |
| 33 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p0-root-128` | 石油天然气管道保护法 / 50 | corrected | high | liability / 直接负责的主管人员和其他直接责任人员 / 受到处分 |
| 34 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p1-一-129` | 石油天然气管道保护法 / 50 | rejected | high | 本项只是第50条第一款第（一）项违法情形，没有独立处罚谓语；已并入 a50-p0-root-126 的 conditions，并由 root-127/128 继承，拒绝独立成… |
| 35 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p2-二-130` | 石油天然气管道保护法 / 50 | rejected | high | 本项只是第50条第一款第（二）项违法情形，没有独立处罚谓语；已并入 a50-p0-root-126 的 conditions，并由 root-127/128 继承，拒绝独立成… |
| 36 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p3-三-131` | 石油天然气管道保护法 / 50 | rejected | high | 本项只是第50条第一款第（三）项违法情形，没有独立处罚谓语；已并入 a50-p0-root-126 的 conditions，并由 root-127/128 继承，拒绝独立成… |
| 37 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p4-四-132` | 石油天然气管道保护法 / 50 | rejected | high | 本项只是第50条第一款第（四）项违法情形，没有独立处罚谓语；已并入 a50-p0-root-126 的 conditions，并由 root-127/128 继承，拒绝独立成… |
| 38 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p5-五-133` | 石油天然气管道保护法 / 50 | rejected | high | 本项只是第50条第一款第（五）项违法情形，没有独立处罚谓语；已并入 a50-p0-root-126 的 conditions，并由 root-127/128 继承，拒绝独立成… |
| 39 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p6-六-134` | 石油天然气管道保护法 / 50 | rejected | high | 本项只是第50条第一款第（六）项违法情形，没有独立处罚谓语；已并入 a50-p0-root-126 的 conditions，并由 root-127/128 继承，拒绝独立成… |
| 40 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p7-七-135` | 石油天然气管道保护法 / 50 | rejected | high | 本项只是第50条第一款第（七）项违法情形，没有独立处罚谓语；已并入 a50-p0-root-126 的 conditions，并由 root-127/128 继承，拒绝独立成… |
| 41 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p8-root-136` | 石油天然气管道保护法 / 50 | corrected | high | procedure / 未标明 / 依照其他法律的规定处罚 |
| 42 | `external-audit-2c909fdd678bf17901678bf70e16059b-a50-p9-root-137` | 石油天然气管道保护法 / 50 | corrected | high | liability / 管道企业 / 依法承担民事责任 |
| 43 | `external-audit-2c909fdd678bf17901678bf70e16059b-a51-p0-root-138` | 石油天然气管道保护法 / 51 | corrected | high | penalty / 违法行为人 / 依法给予治安管理处罚 |
| 44 | `external-audit-2c909fdd678bf17901678bf70e16059b-a52-p0-root-139` | 石油天然气管道保护法 / 52 | corrected | high | procedure / 县级以上地方人民政府主管管道保护工作的部门 / 责令停止违法行为 |
| 45 | `external-audit-2c909fdd678bf17901678bf70e16059b-a52-p0-root-140` | 石油天然气管道保护法 / 52 | corrected | high | penalty / 单位和个人 / 对单位处一万元以上十万元以下的罚款，对个人处二百元以上二千元以下的罚款 |
| 46 | `external-audit-2c909fdd678bf17901678bf70e16059b-a52-p0-root-141` | 石油天然气管道保护法 / 52 | corrected | medium | procedure / 县级以上地方人民政府主管管道保护工作的部门 / 对违法修建的建筑物、构筑物或者其他设施限期拆除 |
| 47 | `external-audit-2c909fdd678bf17901678bf70e16059b-a52-p0-root-142` | 石油天然气管道保护法 / 52 | corrected | medium | procedure / 县级以上地方人民政府主管管道保护工作的部门 / 组织拆除 |
| 48 | `external-audit-2c909fdd678bf17901678bf70e16059b-a53-p0-root-143` | 石油天然气管道保护法 / 53 | corrected | high | procedure / 县级以上地方人民政府主管管道保护工作的部门 / 责令停止违法行为 |
| 49 | `external-audit-2c909fdd678bf17901678bf70e16059b-a53-p0-root-144` | 石油天然气管道保护法 / 53 | corrected | high | penalty / 违法行为人 / 处一万元以上五万元以下的罚款 |
| 50 | `external-audit-2c909fdd678bf17901678bf70e16059b-a53-p0-root-145` | 石油天然气管道保护法 / 53 | corrected | medium | procedure / 县级以上地方人民政府主管管道保护工作的部门 / 对违法修建的危害管道安全的建筑物、构筑物或者其他设施限期拆除 |
| 51 | `external-audit-2c909fdd678bf17901678bf70e16059b-a53-p0-root-146` | 石油天然气管道保护法 / 53 | corrected | medium | procedure / 县级以上地方人民政府主管管道保护工作的部门 / 组织拆除 |
| 52 | `external-audit-2c909fdd678bf17901678bf70e16059b-a54-p0-root-147` | 石油天然气管道保护法 / 54 | corrected | high | procedure / 县级以上地方人民政府主管管道保护工作的部门 / 责令改正 |
| 53 | `external-audit-2c909fdd678bf17901678bf70e16059b-a54-p0-root-148` | 石油天然气管道保护法 / 54 | corrected | high | penalty / 违法行为人 / 处二百元以上一千元以下的罚款 |
| 54 | `external-audit-2c909fdd678bf17901678bf70e16059b-a54-p1-一-149` | 石油天然气管道保护法 / 54 | rejected | high | 本项只是第54条第一款第（一）项违法情形，没有独立处罚谓语；已并入 a54-p0-root-147 的 conditions，并由 root-148 继承，拒绝独立成例。 |
| 55 | `external-audit-2c909fdd678bf17901678bf70e16059b-a54-p2-二-150` | 石油天然气管道保护法 / 54 | rejected | high | 本项只是第54条第一款第（二）项违法情形，没有独立处罚谓语；已并入 a54-p0-root-147 的 conditions，并由 root-148 继承，拒绝独立成例。 |
| 56 | `external-audit-2c909fdd678bf17901678bf70e16059b-a54-p3-三-151` | 石油天然气管道保护法 / 54 | rejected | high | 本项只是第54条第一款第（三）项违法情形，没有独立处罚谓语；已并入 a54-p0-root-147 的 conditions，并由 root-148 继承，拒绝独立成例。 |
| 57 | `external-audit-2c909fdd678bf17901678bf70e16059b-a54-p4-四-152` | 石油天然气管道保护法 / 54 | rejected | high | 本项只是第54条第一款第（四）项违法情形，没有独立处罚谓语；已并入 a54-p0-root-147 的 conditions，并由 root-148 继承，拒绝独立成例。 |
| 58 | `external-audit-2c909fdd678bf17901678bf70e16059b-a54-p5-五-153` | 石油天然气管道保护法 / 54 | rejected | high | 本项只是第54条第一款第（五）项违法情形，没有独立处罚谓语；已并入 a54-p0-root-147 的 conditions，并由 root-148 继承，拒绝独立成例。 |
| 59 | `external-audit-2c909fdd678bf17901678bf70e16059b-a55-p0-root-154` | 石油天然气管道保护法 / 55 | corrected | high | liability / 违法行为人 / 依法承担民事责任 |
| 60 | `external-audit-2c909fdd678bf17901678bf70e16059b-a56-p0-root-155` | 石油天然气管道保护法 / 56 | corrected | medium | liability / 县级以上地方人民政府及其主管管道保护工作的部门或者其他有关部门 / 被上级机关责令改正；直接负责的主管人员和其他直接责任人员依法受到处分 |
| 61 | `external-audit-2c909fdd678bf17901678bf70e16059b-a57-p0-root-156` | 石油天然气管道保护法 / 57 | corrected | high | liability / 违法行为人 / 依法追究刑事责任 |
| 62 | `external-audit-2c909fdd678bf17901678bf70e16059b-a58-p0-root-157` | 石油天然气管道保护法 / 58 | corrected | high | definition / 未标明 / 本法所称管道附属设施包括 |
| 63 | `external-audit-2c909fdd678bf17901678bf70e16059b-a58-p1-一-158` | 石油天然气管道保护法 / 58 | corrected | high | definition / 未标明 / 管道的加压站、加热站、计量站、集油站、集气站、输油站、输气站、配气站、处理场、清管站、阀室、阀井、放空设施、油库、储气库、装卸栈桥、装卸场 |
| 64 | `external-audit-2c909fdd678bf17901678bf70e16059b-a58-p2-二-159` | 石油天然气管道保护法 / 58 | corrected | high | definition / 未标明 / 管道的水工防护设施、防风设施、防雷设施、抗震设施、通信设施、安全监控设施、电力设施、管堤、管桥以及管道专用涵洞、隧道等穿跨越设施 |
| 65 | `external-audit-2c909fdd678bf17901678bf70e16059b-a58-p3-三-160` | 石油天然气管道保护法 / 58 | corrected | high | definition / 未标明 / 管道的阴极保护站、阴极保护测试桩、阳极地床、杂散电流排流站等防腐设施 |
| 66 | `external-audit-2c909fdd678bf17901678bf70e16059b-a58-p4-四-161` | 石油天然气管道保护法 / 58 | corrected | high | definition / 未标明 / 管道穿越铁路、公路的检漏装置 |
| 67 | `external-audit-2c909fdd678bf17901678bf70e16059b-a58-p5-五-162` | 石油天然气管道保护法 / 58 | corrected | high | definition / 未标明 / 管道的其他附属设施 |
| 68 | `external-audit-2c909fdd678bf17901678bf70e16059b-a59-p0-root-163` | 石油天然气管道保护法 / 59 | corrected | high | duty / 所在地人民政府 / 根据当地的实际情况，有计划、分步骤地进行搬迁、清理或者采取必要的防护措施 |
| 69 | `external-audit-2c909fdd678bf17901678bf70e16059b-a59-p0-root-164` | 石油天然气管道保护法 / 59 | corrected | medium | duty / 所在地人民政府 / 与管道企业协商确定补偿方案 |
| 70 | `external-audit-2c909fdd678bf17901678bf70e16059b-a60-p0-root-165` | 石油天然气管道保护法 / 60 | confirmed_correct | high | 国务院制定海上石油、天然气管道保护特别规定的权限、动作、主体与一般阶段均正确；‘根据具体情况’保留在动作中不构成实质缺陷。 |
| 71 | `external-audit-2c909fdd678bf17901678bf70e16059b-a61-p0-root-166` | 石油天然气管道保护法 / 61 | corrected | high | other / 未标明 / 本法自2010年10月1日起施行 |
| 72 | `external-audit-2c909fdd678bf17901678bf736e30627-a1-p0-root-1` | 居民身份证法 / 1 | corrected | medium | purpose / 全国人民代表大会常务委员会 / 制定本法 |
| 73 | `external-audit-2c909fdd678bf17901678bf736e30627-a2-p0-root-2` | 居民身份证法 / 2 | confirmed_correct | high | 年满十六周岁、居住在境内的中国公民申请领取义务；模态、主体、条件、动作与阶段均正确。 |
| 74 | `external-audit-2c909fdd678bf17901678bf736e30627-a2-p0-root-3` | 居民身份证法 / 2 | confirmed_correct | high | 未满十六周岁中国公民的自愿申请权限；模态、主体、条件、动作与阶段均正确。 |
| 75 | `external-audit-2c909fdd678bf17901678bf736e30627-a3-p0-root-4` | 居民身份证法 / 3 | corrected | high | definition / 未标明 / 居民身份证登记的项目包括：姓名、性别、民族、出生日期、常住户口所在地住址、公民身份号码、本人相片、指纹信息、证件的有效期和签发机关 |
| 76 | `external-audit-2c909fdd678bf17901678bf736e30627-a3-p1-root-5` | 居民身份证法 / 3 | corrected | medium | duty / 公安机关 / 按照公民身份号码国家标准编制公民身份号码 |
| 77 | `external-audit-2c909fdd678bf17901678bf736e30627-a3-p2-root-6` | 居民身份证法 / 3 | corrected | high | duty / 公民 / 登记指纹信息 |
| 78 | `external-audit-2c909fdd678bf17901678bf736e30627-a4-p0-root-7` | 居民身份证法 / 4 | corrected | high | other / 未标明 / 居民身份证使用规范汉字和符合国家标准的数字符号填写 |
| 79 | `external-audit-2c909fdd678bf17901678bf736e30627-a4-p1-root-8` | 居民身份证法 / 4 | corrected | high | permission / 民族自治地方的自治机关 / 决定同时使用实行区域自治的民族的文字或者选用一种当地通用的文字 |
| 80 | `external-audit-2c909fdd678bf17901678bf736e30627-a5-p0-root-9` | 居民身份证法 / 5 | corrected | high | other / 未标明 / 十六周岁以上公民的居民身份证的有效期为十年、二十年、长期 |
| 81 | `external-audit-2c909fdd678bf17901678bf736e30627-a5-p0-root-10` | 居民身份证法 / 5 | corrected | medium | duty / 公安机关 / 发给有效期十年的居民身份证 |
| 82 | `external-audit-2c909fdd678bf17901678bf736e30627-a5-p0-root-11` | 居民身份证法 / 5 | corrected | medium | duty / 公安机关 / 发给有效期二十年的居民身份证 |
| 83 | `external-audit-2c909fdd678bf17901678bf736e30627-a5-p0-root-12` | 居民身份证法 / 5 | corrected | medium | duty / 公安机关 / 发给长期有效的居民身份证 |
| 84 | `external-audit-2c909fdd678bf17901678bf736e30627-a5-p1-root-13` | 居民身份证法 / 5 | corrected | medium | duty / 公安机关 / 发给有效期五年的居民身份证 |
| 85 | `external-audit-2c909fdd678bf17901678bf736e30627-a6-p0-root-14` | 居民身份证法 / 6 | corrected | high | duty / 国务院公安部门 / 制定居民身份证式样 |
| 86 | `external-audit-2c909fdd678bf17901678bf736e30627-a6-p0-root-15` | 居民身份证法 / 6 | corrected | high | duty / 公安机关 / 统一制作、发放居民身份证 |
| 87 | `external-audit-2c909fdd678bf17901678bf736e30627-a6-p1-root-16` | 居民身份证法 / 6 | corrected | high | definition / 未标明 / 居民身份证具备视读与机读两种功能，视读、机读的内容限于本法第三条第一款规定的项目 |
| 88 | `external-audit-2c909fdd678bf17901678bf736e30627-a6-p2-root-17` | 居民身份证法 / 6 | corrected | high | duty / 公安机关及其人民警察 / 对知悉的公民个人信息予以保密 |
| 89 | `external-audit-2c909fdd678bf17901678bf736e30627-a7-p0-root-18` | 居民身份证法 / 7 | corrected | high | duty / 公民 / 向常住户口所在地的公安机关申请领取居民身份证 |
| 90 | `external-audit-2c909fdd678bf17901678bf736e30627-a7-p1-root-19` | 居民身份证法 / 7 | corrected | high | duty / 监护人 / 代为申请领取居民身份证 |
| 91 | `external-audit-2c909fdd678bf17901678bf736e30627-a8-p0-root-20` | 居民身份证法 / 8 | corrected | high | duty / 居民常住户口所在地的县级人民政府公安机关 / 签发居民身份证 |
| 92 | `external-audit-2c909fdd678bf17901678bf736e30627-a9-p0-root-21` | 居民身份证法 / 9 | corrected | medium | duty / 迁入内地定居的香港同胞、澳门同胞、台湾同胞；回国定居的华侨；在中华人民共和国境内定居并被批准加入或者恢复中华人民共和国国籍的外国人、无国籍人 / 依照本法规定申… |
| 93 | `external-audit-2c909fdd678bf17901678bf736e30627-a10-p0-root-22` | 居民身份证法 / 10 | corrected | high | duty / 申请领取居民身份证的公民 / 填写《居民身份证申领登记表》；交验居民户口簿 |
| 94 | `external-audit-2c909fdd678bf17901678bf736e30627-a11-p0-root-23` | 居民身份证法 / 11 | confirmed_correct | high | 公民在换发、期满、姓名变更或证件严重损坏不能辨认时换领新证的义务；条件虽重复公民但无实质错误，模态、动作与阶段正确。 |
| 95 | `external-audit-2c909fdd678bf17901678bf736e30627-a11-p0-root-24` | 居民身份证法 / 11 | corrected | high | duty / 公安机关 / 及时更正；换发新证 |
| 96 | `external-audit-2c909fdd678bf17901678bf736e30627-a11-p0-root-25` | 居民身份证法 / 11 | corrected | high | duty / 领取新证的公民 / 交回原证 |
| 97 | `external-audit-2c909fdd678bf17901678bf736e30627-a11-p0-root-26` | 居民身份证法 / 11 | corrected | high | duty / 公民 / 申请补领 |
| 98 | `external-audit-2c909fdd678bf17901678bf736e30627-a11-p1-root-27` | 居民身份证法 / 11 | corrected | high | permission / 公民 / 申请换领、换发或者补领新证 |
| 99 | `external-audit-2c909fdd678bf17901678bf736e30627-a11-p2-root-28` | 居民身份证法 / 11 | corrected | high | duty / 公安机关 / 在居民身份证的机读项目中记载公民常住户口所在地住址变动的情况；告知本人 |
| 100 | `external-audit-2c909fdd678bf17901678bf736e30627-a12-p0-root-29` | 居民身份证法 / 12 | corrected | high | duty / 公安机关 / 按照规定及时予以办理 |

## 五、官方文本

- [中华人民共和国石油天然气管道保护法](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf70e16059b)
- [中华人民共和国居民身份证法](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf736e30627)

## 六、限制

- 本轮仅复核分配的100个实例，不推断全库错误率；所有可落地修正以 [norm-c163.jsonl](<reviews/round2/norm-review/results/norm-c163.jsonl>) 的完整 corrected_template / corrected_applicability / corrected_inherited_from 为准。
- confirmed_correct 与 rejected 行的修正字段为 null；corrected 行均给出完整模板、适用性及继承列表。
