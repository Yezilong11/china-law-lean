# 公司法规范实例复核：norm-c083

## 一、范围与依据

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c083.jsonl` 全部 **100** 个实例：`company-law-2018` 第184—218条中的69个实例（尾号677—745），以及 `company-law-2023` 第1—13条中的31个实例（尾号1—31）。
- 逐条比对：`data/normalized/company-law-2018.json`、`data/normalized/company-law-2023.json` 对应条文，`data/semantic/inventory_v2.json` 的 template/applicability/span/inherited_from/table，以及 `reviews/legal-experts/major-defects.md/json`、`reviews/legal-experts/skipped-fragments.md/json`。
- 同条文交叉核对：2018年法第184—218条与仓内2013年法同号条文经程序比对逐字一致；本次以已有 `norm-c075`/`norm-c076` 复核为语义线索，但所有2018年实例的文档标识、尾号、scope、继承引用和官方URL均按本片重新校验。
- 引文与跨度：**100/100** 输入引文与 normalized 条文及 inventory `span.quote` 逐字一致，偏移切片无 mismatch；3条因合并/继承完整语境而扩展 `corrected_quote`，扩展引文均为对应条文连续子串。
- 区域与表格：100条均为 `region=main`、`table={}`；当前 inventory 中 `company-law-2018.skipped_fragments=[]`、`company-law-2023.skipped_fragments=[]`。专家报告所述该公司法5个历史表号误隔离不在本片范围，本片无碎片恢复或表格元数据问题。
- 官方法源：[国家法律法规数据库《中华人民共和国公司法》（2018）](https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1cc98ad81134)；[国家法律法规数据库《中华人民共和国公司法》（2023）](https://flk.npc.gov.cn/detail?id=ff8081818c9108eb018cb6922f750c07)。本稿按仓内官方快照复核历史版本，不用2023年新法内容回填2018年实例。
- 本轮只写入本目录 `norm-c083.jsonl` 与 `norm-c083.md`，未修改 inventory、黄金集、源码或 normalized 原文。

## 二、结论汇总

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 5 |
| corrected | 92 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

| confidence | 数量 |
|---|---:|
| high | 94 |
| medium | 6 |
| low | 0 |

92个 corrected 实例的字段修正分布（同一实例可涉及多个字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 16 |
| actor_role | 61 |
| action_key | 66 |
| stage | 21 |
| conditions | 79 |
| exceptions | 3 |
| time_scope | 6 |
| inherited_from | 17 |
| consequence | 29 |
| priority | 0 |
| quote | 3 |

## 三、主要问题与处理

1. **主体错标是首要问题**：清算组、债权人、清算组成员、外国公司、分支机构、受处罚人员、公司登记机关、国务院等真实主体被泛称“公司/机构/法律/未标明”替代；2023年股东责任、章程约束力与追偿权亦按实际主体重标。
2. **模态与规范类型重分层**：清算组职权为 power，法律地位、拟制辞任、代表行为后果为 effect/other，股东权利为 right，违法登记、清算组报告及人员处分分别归 penalty/liability；财产不足时民事赔偿优先规则保留 liability 并补全三项要件。
3. **条件不再自指或混入后果**：删除“下列”、条号、整句复述和主语残留；破产申请、债权申报、剩余财产分配、审批、追偿等保留真实触发要件。通用“承担赔偿责任”进入 consequence，不再单独充当 action_key。
4. **例外归位**：第207条“除能够证明自己没有过错的外”进入 exceptions；第216条国家控股企业但书保留 definition/exception 并继承关联关系定义；第217条外商投资法律特别规定保留 exception 优先级。
5. **时限补全起算点**：第185条通知/公告保留“自成立之日起”十日、六十日；债权申报保留通知书/公告起算的三十日、四十五日；第211条保留两类六个月停业情形；2023年第10条保留“自法定代表人辞任之日起三十日内”。
6. **继承链清理**：删除第189条自引用、无关继承和错误跨主体继承；第198条加重处罚继承两类违法登记，第204条人员罚款继承公司清算违法，第216条但书继承关联关系定义，第217条特别规则继承一般适用规则。
7. **阶段纠偏**：清算执行、破产移交、外国公司分支机构清算、处罚与责任归 execution；破产申请归 review；诉讼代表归 review；法定代表人任职、代表权限制、职务侵权与追偿等组织法/责任规则归 general，避免把“执行职务”误当程序阶段。
8. **拆分、合并与拒绝**：共拒绝3条。第216条“本法下列用语的含义：”是定义引导标题，拒绝；第216条控股股东定义第二分句并入第一分句，拒绝独立other；2023年第9条“经批准的项目”是审批对象残片，与完整审批义务同span重复，拒绝并保留root-20。第188条复合义务、第206—207条复合制裁仍在evidence标明后续工程拆分方向。
9. **引文与表格**：原引文100/100准确；仅第198条root-709、第204条root-719、第216条root-738因补足共同触发语境或完整定义而扩展引文。无表格错误，无需恢复 skipped_fragments。

## 四、逐条复核

| # | norm_id | 判定 | 纠正后模态 / 主体 / 动作 / 阶段 | 置信度 | 证据与理由 |
|---:|---|---|---|---:|---|
| 1 | `company-law-2018-a184-p7-七-677` | corrected | power / 清算组 / 代表公司参与民事诉讼活动 / review | high | 《公司法》第184条：第184条第（七）项是清算组代表公司诉讼的职权；原other/公司错误，阶段review可保留。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a184-p7-七-677，region=main，table={}。 |
| 2 | `company-law-2018-a185-p0-root-678` | corrected | duty / 清算组 / 自成立之日起十日内通知债权人并于六十日内在报纸上公告 / service | high | 《公司法》第185条：通知公告义务主体明示为清算组；原“未标明”应修正，time_scope补足“自成立之日起”的起算点。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a185-p0-root-678，region=main，table={}。 |
| 3 | `company-law-2018-a185-p0-root-679` | corrected | duty / 债权人 / 向清算组申报其债权 / service | high | 《公司法》第185条：申报义务主体是债权人，不是未标明；其时间窗口应在conditions/time_scope保留，且不应继承清算组通知义务root-678。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a185-p0-root-679，region=main，table={}。 |
| 4 | `company-law-2018-a185-p1-root-680` | corrected | duty / 债权人 / 说明债权的有关事项并提供证明材料 / service | high | 《公司法》第185条：说明和举证义务主体是申报债权的债权人；原未标明错误，继承申报义务root-679合理。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a185-p1-root-680，region=main，table={}。 |
| 5 | `company-law-2018-a185-p1-root-681` | corrected | duty / 清算组 / 对债权进行登记 / service | high | 《公司法》第185条：债权登记义务主体明示为清算组；原未标明错误，条件应为债权人申报债权。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a185-p1-root-681，region=main，table={}。 |
| 6 | `company-law-2018-a185-p2-root-682` | corrected | prohibition / 清算组 / 对债权人进行清偿 / service | high | 《公司法》第185条：禁止清偿主体是清算组；原未标明错误，条件只保留申报债权期间，无需继承登记义务root-681。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a185-p2-root-682，region=main，table={}。 |
| 7 | `company-law-2018-a186-p0-root-683` | corrected | duty / 清算组 / 制定清算方案并报股东会股东大会或者人民法院确认 / execution | high | 《公司法》第186条：制定并报确认清算方案的主体是清算组，不是公司；条件已正确，阶段调整为清算执行execution。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a186-p0-root-683，region=main，table={}。 |
| 8 | `company-law-2018-a186-p1-root-684` | corrected | procedure / 有限责任公司、股份有限公司 / 有限责任公司按照股东的出资比例分配股份有限公司按照股东持有的股份比例分配 / execution | high | 《公司法》第186条：本条是剩余财产分配规则；主体应区分两类公司，条件只保留费用、工资、社保、补偿金、税款和债务已依次支付清偿。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a186-p1-root-684，region=main，table={}。 |
| 9 | `company-law-2018-a186-p2-root-685` | corrected | prohibition / 公司 / 开展与清算无关的经营活动 / execution | high | 《公司法》第186条：禁止经营的条件是清算期间；原条件错误继承第1款剩余财产分配全句，与本 prohibition 无关。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a186-p2-root-685，region=main，table={}。 |
| 10 | `company-law-2018-a186-p2-root-686` | confirmed_correct | 维持原实例：prohibition / 公司 / 分配给股东 / execution | high | 《公司法》第186条：第186条第3款后句公司财产未依前款清偿前不得分配给股东；prohibition、公司、动作、条件和执行阶段均正确。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a186-p2-root-686，region=main，table={}。 |
| 11 | `company-law-2018-a187-p0-root-687` | corrected | duty / 清算组 / 依法向人民法院申请宣告破产 / review | high | 《公司法》第187条：破产申请主体是清算组，不是公司；条件完整，阶段应为司法破产程序review。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a187-p0-root-687，region=main，table={}。 |
| 12 | `company-law-2018-a187-p1-root-688` | corrected | duty / 清算组 / 将清算事务移交给人民法院 / execution | high | 《公司法》第187条：移交义务主体是清算组；法院裁定破产后进入移交执行，stage由decision调整为execution。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a187-p1-root-688，region=main，table={}。 |
| 13 | `company-law-2018-a188-p0-root-689` | corrected | duty / 清算组 / 制作清算报告报股东会股东大会或者人民法院确认并报送公司登记机关申请注销公司登记公告公司终止 / execution | high | 《公司法》第188条：系列义务主体是清算组，不是公司；条件为公司清算结束后。工程上宜再拆为报告确认、注销申请和公告三例。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a188-p0-root-689，region=main，table={}。 |
| 14 | `company-law-2018-a189-p0-root-690` | corrected | duty / 清算组成员 / 忠于职守依法履行清算义务 / execution | high | 《公司法》第189条：义务主体明示为清算组成员；原未标明错误，动作可去连接号但语义完整。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a189-p0-root-690，region=main，table={}。 |
| 15 | `company-law-2018-a189-p1-root-691` | corrected | prohibition / 清算组成员 / 利用职权收受贿赂或者其他非法收入 / execution | high | 《公司法》第189条：禁止主体是清算组成员；原未标明且inherited_from含自身root-691，属于自引用，应清除并不继承root-690。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a189-p1-root-691，region=main，table={}。 |
| 16 | `company-law-2018-a189-p1-root-692` | corrected | prohibition / 清算组成员 / 侵占公司财产 / execution | high | 《公司法》第189条：禁止主体是清算组成员；原未标明且inherited_from含自身root-691，应清除自引用并独立成例。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a189-p1-root-692，region=main，table={}。 |
| 17 | `company-law-2018-a189-p2-root-693` | corrected | liability / 清算组成员 / 承担赔偿责任 / execution | high | 《公司法》第189条：责任主体是清算组成员；action_key不应把触发条件拼入“赔偿·……”，条件应分为过错和损失，且无需继承root-692。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a189-p2-root-693，region=main，table={}。 |
| 18 | `company-law-2018-a190-p0-root-694` | corrected | procedure / 公司 / 依照有关企业破产的法律实施破产清算 / execution | high | 《公司法》第190条：本条是破产清算准用程序；主体为公司，动作应去条号并保留“依照有关企业破产的法律”，条件为依法被宣告破产。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a190-p0-root-694，region=main，table={}。 |
| 19 | `company-law-2018-a191-p0-root-695` | corrected | definition / 外国公司 / 是指依照外国法律在中国境外设立的公司 / general | high | 《公司法》第191条：第191条是外国公司的法定定义；actor应为外国公司，action去条号并保留“是指”的定义结构，不再复制整句作条件。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a191-p0-root-695，region=main，table={}。 |
| 20 | `company-law-2018-a192-p0-root-696` | corrected | duty / 外国公司 / 向中国主管机关提出申请并提交其公司章程所属国的公司登记证书等有关文件经批准后向公司登记机关依法办理登记领取营业执照 / execution | high | 《公司法》第192条：设立分支机构的申请、提交文件、批准后登记领照义务主体是外国公司，不是泛称机构；工程上宜拆为申请与批准后登记两例。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a192-p0-root-696，region=main，table={}。 |
| 21 | `company-law-2018-a192-p1-root-697` | corrected | procedure / 国务院 / 另行规定外国公司分支机构的审批办法 / general | high | 《公司法》第192条：“由国务院另行规定”配置国务院的审批立法/规章制定权限，主体不是公司；动作应去整句复述。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a192-p1-root-697，region=main，table={}。 |
| 22 | `company-law-2018-a193-p0-root-698` | corrected | duty / 外国公司 / 在中国境内指定负责该分支机构的代表人或者代理人并向该分支机构拨付与其所从事的经营活动相适应的资金 / execution | high | 《公司法》第193条：指定代表/代理人和拨付资金义务主体是外国公司，不是泛称机构；条件正确。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a193-p0-root-698，region=main，table={}。 |
| 23 | `company-law-2018-a193-p1-root-699` | corrected | procedure / 国务院 / 另行规定外国公司分支机构经营资金的最低限额 / general | high | 《公司法》第193条：本句配置国务院在需要时另行规定最低限额的权限；主体是国务院，条件不是整句复述。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a193-p1-root-699，region=main，table={}。 |
| 24 | `company-law-2018-a194-p0-root-700` | corrected | duty / 外国公司的分支机构 / 在其名称中标明该外国公司的国籍及责任形式 / general | high | 《公司法》第194条：义务主体是外国公司的分支机构，不是泛称机构；主体已含适用对象，conditions无需重复。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a194-p0-root-700，region=main，table={}。 |
| 25 | `company-law-2018-a194-p1-root-701` | corrected | duty / 外国公司的分支机构 / 在本机构中置备该外国公司章程 / general | high | 《公司法》第194条：义务主体是外国公司的分支机构，不是泛称机构；主体已含适用对象，conditions无需重复。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a194-p1-root-701，region=main，table={}。 |
| 26 | `company-law-2018-a195-p0-root-702` | corrected | definition / 外国公司在中国境内设立的分支机构 / 不具有中国法人资格 / general | high | 《公司法》第195条：第195条首句是分支机构法律地位的 definition/effect，不是other；动作应去条号并保留“不具有中国法人资格”。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a195-p0-root-702，region=main，table={}。 |
| 27 | `company-law-2018-a195-p1-root-703` | corrected | liability / 外国公司 / 对其分支机构在中国境内进行经营活动承担民事责任 / general | high | 《公司法》第195条：民事责任主体是外国公司；条件只保留分支机构在中国境内经营，原整句复述条件应删除。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a195-p1-root-703，region=main，table={}。 |
| 28 | `company-law-2018-a196-p0-root-704` | corrected | duty / 经批准设立的外国公司分支机构 / 遵守中国的法律 / general | high | 《公司法》第196条：守法义务主体是经批准设立的外国公司分支机构，不是泛称机构；条件为在中国境内从事业务活动。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a196-p0-root-704，region=main，table={}。 |
| 29 | `company-law-2018-a196-p0-root-705` | corrected | prohibition / 经批准设立的外国公司分支机构 / 损害中国的社会公共利益 / general | high | 《公司法》第196条：禁止主体是外国公司分支机构，不是“法律”；action不能混入末尾“其合法权益受中国法律保护”，该保护规范应另例。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a196-p0-root-705，region=main，table={}。 |
| 30 | `company-law-2018-a197-p0-root-706` | corrected | duty / 外国公司 / 依法清偿债务并依照本法有关公司清算程序的规定进行清算 / execution | high | 《公司法》第197条：撤销分支机构的清偿和清算义务主体是外国公司，不是泛称机构；阶段为execution。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a197-p0-root-706，region=main，table={}。 |
| 31 | `company-law-2018-a197-p0-root-707` | corrected | prohibition / 外国公司 / 将其分支机构的财产移至中国境外 / execution | high | 《公司法》第197条：禁止移转财产主体是外国公司，不是泛称机构；条件为未清偿债务之前，阶段为execution。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a197-p0-root-707，region=main，table={}。 |
| 32 | `company-law-2018-a198-p0-root-708` | corrected | penalty / 公司 / 处以虚报注册资本金额百分之五以上百分之十五以下的罚款 / execution | high | 《公司法》第198条：本实例对应虚报注册资本的罚款；action不应含条号和全句，条件应固定违法取得登记行为，责令改正与罚款作为共同后果保留。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a198-p0-root-708，region=main，table={}。 |
| 33 | `company-law-2018-a198-p0-root-709` | corrected | penalty / 公司 / 处以五万元以上五十万元以下的罚款 / execution | high | 《公司法》第198条：本实例对应虚假材料/欺诈取得登记的罚款；条件应从前句补足“取得公司登记”，并继承root-708的违法登记语境。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a198-p0-root-709，region=main，table={}。 |
| 34 | `company-law-2018-a198-p0-root-710` | corrected | penalty / 公司 / 撤销公司登记或者吊销营业执照 / execution | high | 《公司法》第198条：“情节严重”是撤销登记/吊销执照的加重处罚条件，不是procedure；适用于前述两类违法登记情形。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a198-p0-root-710，region=main，table={}。 |
| 35 | `company-law-2018-a199-p0-root-711` | corrected | penalty / 公司的发起人、股东 / 处以虚假出资金额百分之五以上百分之十五以下的罚款 / execution | high | 《公司法》第199条：处罚对象是公司的发起人、股东，不是公司；stage应为execution而非service，条件保留虚假出资/未交付行为。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a199-p0-root-711，region=main，table={}。 |
| 36 | `company-law-2018-a200-p0-root-712` | corrected | penalty / 公司的发起人、股东 / 处以所抽逃出资金额百分之五以上百分之十五以下的罚款 / execution | high | 《公司法》第200条：处罚对象是公司的发起人、股东；action应只保留罚款，条件保留公司成立后抽逃出资，责令改正作为后果。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a200-p0-root-712，region=main，table={}。 |
| 37 | `company-law-2018-a201-p0-root-713` | corrected | penalty / 公司 / 处以五万元以上五十万元以下的罚款 / execution | high | 《公司法》第201条：本条是公司另立会计账簿的处罚；action不应含条号/全句，条件固定违法行为，责令改正与罚款并入consequence。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a201-p0-root-713，region=main，table={}。 |
| 38 | `company-law-2018-a202-p0-root-714` | corrected | penalty / 直接负责的主管人员和其他直接责任人员 / 处以三万元以上三十万元以下的罚款 / execution | high | 《公司法》第202条：罚款对象是直接负责的主管人员和其他直接责任人员，不是公司；公司虚假记载/隐瞒事实是触发条件。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a202-p0-root-714，region=main，table={}。 |
| 39 | `company-law-2018-a203-p0-root-715` | corrected | duty / 公司 / 如数补足应当提取的法定公积金金额 / execution | high | 《公司法》第203条：原action“提取的金额”是名词残片；规范要求公司在被责令后如数补足应提取的法定公积金金额。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a203-p0-root-715，region=main，table={}。 |
| 40 | `company-law-2018-a203-p0-root-716` | corrected | penalty / 公司 / 处以二十万元以下的罚款 / execution | high | 《公司法》第203条：“可以”体现处罚裁量，但规范性质仍是penalty；对象是公司，动作是罚款，并继承root-715的未提取公积金语境。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a203-p0-root-716，region=main，table={}。 |
| 41 | `company-law-2018-a204-p0-root-717` | corrected | penalty / 公司 / 处以一万元以上十万元以下的罚款 / execution | high | 《公司法》第204条：本条是未通知/公告债权人的处罚；stage应为execution而非service，action只保留罚款，条件保留合并、分立、减资和清算等适用语境。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a204-p0-root-717，region=main，table={}。 |
| 42 | `company-law-2018-a204-p1-root-718` | corrected | penalty / 公司 / 处以隐匿财产或者未清偿债务前分配公司财产金额百分之五以上百分之十以下的罚款 / execution | high | 《公司法》第204条：本条是清算期间隐匿财产、虚假记载或违规分配的处罚；action应保留法定罚款计算基础，条件保留各项违法行为。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a204-p1-root-718，region=main，table={}。 |
| 43 | `company-law-2018-a204-p1-root-719` | corrected | penalty / 直接负责的主管人员和其他直接责任人员 / 处以一万元以上十万元以下的罚款 / execution | high | 《公司法》第204条：罚款对象是直接负责的主管人员和其他直接责任人员；条件应继承root-718的清算违法行为，不能只复制处罚句。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a204-p1-root-719，region=main，table={}。 |
| 44 | `company-law-2018-a205-p0-root-720` | corrected | penalty / 公司 / 予以警告没收违法所得 / execution | high | 《公司法》第205条：本条是清算期间无关经营的处罚；action应去条号并保留警告和没收违法所得两项后果，条件固定违法经营。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a205-p0-root-720，region=main，table={}。 |
| 45 | `company-law-2018-a206-p0-root-721` | corrected | penalty / 清算组 / 责令改正 / execution | high | 《公司法》第206条：本条是清算组违法报送报告的行政纠正处罚，不是procedure/公司；主体为清算组，动作应为责令改正并保留违法条件。 核对data/normalized/company-law-2018.json与inventory_v2.json实例company-law-2018-a206-p0-root-721，region=main，table={}。 |
| 46 | `company-law-2018-a206-p1-root-722` | corrected | permission / 公司登记机关 / 处以违法所得一倍以上五倍以下的罚款 / execution | medium | normalized L2602。原actor=公司错误；“可以”支配的是公司登记机关的罚款权。条件只保留清算组成员的违法行为；责令退还、没收与罚款的复合制裁宜在工程层再拆。 |
| 47 | `company-law-2018-a207-p0-root-723` | corrected | permission / 有关主管部门 / 依法责令该机构停业、吊销直接责任人员的资格证书，吊销营业执照 / execution | medium | normalized L2614。可选“可以”主体是有关主管部门，不是公司；动作补“依法”并保留三种制裁。前段没收与罚款为另一组强制制裁，本行以consequence保留并在工程层拆分。 |
| 48 | `company-law-2018-a207-p1-root-724` | corrected | permission / 有关主管部门 / 依法责令该机构停业、吊销直接责任人员的资格证书，吊销营业执照 / execution | medium | normalized L2614。主体应为有关主管部门；条件保留过失重大遗漏与“情节较重”，不能把前置责令改正整句抄成条件。复合行政后果在工程层应分例。 |
| 49 | `company-law-2018-a207-p2-root-725` | corrected | liability / 承担资产评估、验资或者验证的机构 / 在其评估或者证明不实的金额范围内承担赔偿责任 / execution | high | normalized L2614。这是民事责任而非procedure；主体为评估验资验证机构，金额范围必须保留。“除能够证明自己没有过错的外”应进入exceptions。 |
| 50 | `company-law-2018-a208-p0-root-726` | corrected | liability / 直接负责的主管人员和其他直接责任人员 / 被依法给予行政处分 / execution | high | normalized L2626。本条是登记机关违法登记的人员责任，不是公司程序；actor应指向被处分人员，阶段为execution，条件保留两类违法登记行为。 |
| 51 | `company-law-2018-a209-p0-root-727` | corrected | liability / 直接负责的主管人员和其他直接责任人员 / 被依法给予行政处分 / execution | high | normalized L2638。人员处分规范的原actor=公司、modality=procedure、stage=general均错误；条件应保留强令违法登记与包庇违法登记两类行为。 |
| 52 | `company-law-2018-a210-p0-root-728` | corrected | permission / 公司登记机关 / 并处十万元以下的罚款 / execution | medium | normalized L2650。罚款权限主体是公司登记机关；两类冒名行为须同时保留。责令改正/取缔与可并处罚款宜在工程层拆分。 |
| 53 | `company-law-2018-a211-p0-root-729` | corrected | permission / 公司登记机关 / 吊销营业执照 / execution | high | normalized L2662。权限主体是公司登记机关；两种停业情形及各自六个月期间应完整保留，stage改为execution。 |
| 54 | `company-law-2018-a211-p1-root-730` | corrected | duty / 公司登记机关 / 责令限期登记 / execution | high | normalized L2662。这是登记机关责令限期登记的行政处理，不是公司自身程序；条件保留变更登记缺失，阶段为execution，限期进入time_scope。 |
| 55 | `company-law-2018-a211-p1-root-731` | corrected | penalty / 公司登记机关 / 处以一万元以上十万元以下的罚款 / execution | high | normalized L2662。罚款主体承前句为公司登记机关；条件是限期登记后逾期不登记，应继承root-730，不能把整句罚款复述为条件。 |
| 56 | `company-law-2018-a212-p0-root-732` | corrected | permission / 公司登记机关 / 并处五万元以上二十万元以下的罚款 / execution | medium | normalized L2674。可并处罚款的主体是公司登记机关；改正/关闭与罚款为复合制裁，本行保留罚款权限并以consequence保全其余内容。 |
| 57 | `company-law-2018-a213-p0-root-733` | corrected | penalty / 公司 / 被吊销营业执照 / execution | high | normalized L2686。这是强制吊销执照的制裁，不是other；条文未明示处罚机关，actor取受到影响的公司并改用被动表述，不臆造机关。 |
| 58 | `company-law-2018-a214-p0-root-734` | corrected | liability / 公司 / 先承担民事赔偿责任 / execution | high | normalized L2698。本条是财产不足时民事赔偿优先于罚款、罚金的清偿顺序；原action只写“赔偿·公司违反本法规定”，遗漏三项适用要件。 |
| 59 | `company-law-2018-a215-p0-root-735` | corrected | liability / 未标明 / 依法追究刑事责任 / execution | high | normalized L2710。刑事责任的原stage=general不当；条件应分为违法与构成犯罪，主体条文未明示，保留未标明。 |
| 60 | `company-law-2018-a216-p0-root-736` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L2722。“本法下列用语的含义：”只是四个定义项的引导标题，无独立规范谓语；拒绝该标题实例，定义内容由root-737/738/740/741承载。 |
| 61 | `company-law-2018-a216-p1-一-737` | corrected | definition / 高级管理人员 / 高级管理人员是指公司的经理、副经理、财务负责人，上市公司董事会秘书和公司章程规定的其他人员 / general | high | normalized L2722。定义主体应为高级管理人员；去掉序号“一”，定义全文不应重复写入conditions。 |
| 62 | `company-law-2018-a216-p2-二-738` | corrected | definition / 控股股东 / 控股股东是指其出资额占有限责任公司资本总额百分之五十以上或者其持有的股份占股份有限公司股本总额百分之五十以上的股东；出资额或者持有股份的比例虽然不足百分之五十，但依其出资额或者持有的股份所享有的表决权已足以对股东会、股东大会的决议产生重大影响的股东 / general | high | normalized L2722。将同项第二分句并入root-738，形成完整的控股股东定义；原actor=公司错误，定义内容不应作为条件。 |
| 63 | `company-law-2018-a216-p2-二-739` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L2722。这是“控股股东”定义的第二分句，已完整并入root-738；独立other实例割裂同一法定定义，拒绝并合并。 |
| 64 | `company-law-2018-a216-p3-三-740` | corrected | definition / 实际控制人 / 实际控制人是指虽不是公司的股东，但通过投资关系、协议或者其他安排，能够实际支配公司行为的人 / general | high | normalized L2722。去掉序号“三”，主体为实际控制人而非公司；定义全文不应重复作为适用条件。 |
| 65 | `company-law-2018-a216-p4-四-741` | corrected | definition / 公司控股股东、实际控制人、董事、监事、高级管理人员 / 关联关系是指公司控股股东、实际控制人、董事、监事、高级管理人员与其直接或者间接控制的企业之间的关系，以及可能导致公司利益转移的其他关系 / general | high | normalized L2722。关联关系的参与主体应明确为列举的公司人员；去掉序号“四”，定义内容移出conditions，国家控股但书另由root-742承载。 |
| 66 | `company-law-2018-a216-p4-四-742` | corrected | definition / 国家控股的企业 / 不仅因为同受国家控股而具有关联关系 / general | high | normalized L2722。这是关联关系定义的国家控股例外，不是主体“国家”的一般规则；priority=exception并继承root-741。 |
| 67 | `company-law-2018-a217-p0-root-743` | corrected | procedure / 外商投资的有限责任公司和股份有限公司 / 适用本法 / general | high | normalized L2734。适用范围条款的actor应为外商投资公司，action去掉条号只保留“适用本法”，整句不是条件。 |
| 68 | `company-law-2018-a217-p0-root-744` | corrected | procedure / 外商投资的有限责任公司和股份有限公司 / 适用有关外商投资法律的规定 / general | high | normalized L2734。这是外商投资法律优先适用的特别规则，actor不能是“法律”；作为exception继承root-743，不把整句重复放入exceptions。 |
| 69 | `company-law-2018-a218-p0-root-745` | corrected | other / 未标明 / 本法自2006年1月1日起施行 / general | high | normalized L2746。施行日规范的原action混入条号；保留2018年文本中的2006年1月1日，不把2018年公布日倒灌为施行日。 |
| 70 | `company-law-2023-a1-p0-root-1` | corrected | purpose / 全国人民代表大会常务委员会 / 制定《中华人民共和国公司法》 / general | high | normalized L24。第一条为立法目的；文档authority为全国人大常委会，actor不能为公司。动作只取制定本法，六项目的与宪法根据进入conditions。 |
| 71 | `company-law-2023-a2-p0-root-2` | corrected | definition / 公司 / 公司是指依照本法在中华人民共和国境内设立的有限责任公司和股份有限公司 / general | high | normalized L36。definition模态正确；action去掉条号，定义全文不应重复写入conditions。 |
| 72 | `company-law-2023-a3-p0-root-3` | corrected | other / 公司 / 公司是企业法人，有独立的法人财产，享有法人财产权 / general | high | normalized L48。法人地位规则的原action混入条号，conditions抄整句；二者均应修正。 |
| 73 | `company-law-2023-a3-p0-root-4` | corrected | liability / 公司 / 公司以其全部财产对公司的债务承担责任 / general | high | normalized L48。公司财产责任正确；前句法人地位不是本句适用条件，整句责任结论也不应进入conditions。 |
| 74 | `company-law-2023-a3-p1-root-5` | corrected | other / 公司 / 公司的合法权益受法律保护，不受侵犯 / general | high | normalized L48。权益保护规则的原conditions抄整句结论，应清空。 |
| 75 | `company-law-2023-a4-p0-root-6` | corrected | liability / 有限责任公司的股东 / 有限责任公司的股东以其认缴的出资额为限对公司承担责任 / general | high | normalized L60。责任主体是有限责任公司股东，不是公司；责任结论不应作为自身条件。 |
| 76 | `company-law-2023-a4-p0-root-7` | corrected | liability / 股份有限公司的股东 / 股份有限公司的股东以其认购的股份为限对公司承担责任 / general | high | normalized L60。责任主体是股份有限公司股东；错误继承的有限责任公司股东责任条件应删除。 |
| 77 | `company-law-2023-a4-p1-root-8` | corrected | right / 公司股东 / 依法享有资产收益、参与重大决策和选择管理者等权利 / general | high | normalized L60。这是股东权利，不是other；actor为公司股东，权利内容不应重复作为条件。 |
| 78 | `company-law-2023-a5-p0-root-9` | corrected | duty / 公司设立人 / 依法制定公司章程 / general | medium | normalized L72。制定章程义务由设立行为实施者承担；结合本法第29条标为公司设立人，并补设立公司条件。 |
| 79 | `company-law-2023-a5-p0-root-10` | corrected | other / 公司、股东、董事、监事、高级管理人员 / 受公司章程约束 / general | high | normalized L72。约束力规范应完整列出五类受约束主体，不能只标公司；action去掉条号残片，conditions清空。 |
| 80 | `company-law-2023-a6-p0-root-11` | confirmed_correct | 维持原实例：duty / 公司 / 有自己的名称 / general | high | normalized L84。duty/公司/有自己的名称，general阶段及空条件、例外、期间、继承均正确；引文逐字一致。 |
| 81 | `company-law-2023-a6-p0-root-12` | corrected | duty / 公司 / 公司名称符合国家有关规定 / general | high | normalized L84。原action缺少对象，补为“公司名称符合国家有关规定”，避免被理解为公司自身符合规定。 |
| 82 | `company-law-2023-a6-p1-root-13` | corrected | other / 公司 / 公司的名称权受法律保护 / general | high | normalized L84。名称权保护规则的原conditions抄整句，应清空并保留完整权利表述。 |
| 83 | `company-law-2023-a7-p0-root-14` | confirmed_correct | 维持原实例：duty / 公司 / 在公司名称中标明有限责任公司或者有限公司字样 / general | high | normalized L96。duty/公司/在公司名称中标明有限责任公司或者有限公司字样，条件为依照本法设立的有限责任公司，general阶段及空例外/期间/继承均正确。 |
| 84 | `company-law-2023-a7-p1-root-15` | confirmed_correct | 维持原实例：duty / 公司 / 在公司名称中标明股份有限公司或者股份公司字样 / general | high | normalized L96。duty/公司/在公司名称中标明股份有限公司或者股份公司字样，条件为依照本法设立的股份有限公司，general阶段及空例外/期间/继承均正确。 |
| 85 | `company-law-2023-a8-p0-root-16` | corrected | other / 公司 / 以其主要办事机构所在地为住所 / general | high | normalized L108。住所确定规则的原action含条号，conditions抄整句；改为other/公司并清空条件。 |
| 86 | `company-law-2023-a9-p0-root-17` | corrected | effect / 公司 / 公司的经营范围由公司章程规定 / general | high | normalized L120。经营范围由章程规定是组织法效果，action去条号，conditions清空。 |
| 87 | `company-law-2023-a9-p0-root-18` | corrected | permission / 公司 / 修改公司章程，变更经营范围 / general | high | normalized L120。“可以”授予公司修改章程、变更经营范围的权限；前句不是本权限条件，清空conditions。 |
| 88 | `company-law-2023-a9-p1-root-19` | rejected | 拒绝独立实例；合并/去重去向见证据 | high | normalized L120。“经批准的项目”只是审批对象残片，与root-20同span同规则；拒绝本碎片，完整义务由corrected root-20承载。 |
| 89 | `company-law-2023-a9-p1-root-20` | corrected | duty / 公司 / 依法经过批准 / general | high | normalized L120。保留root-20的独立审批义务；条件补全“属于法律、行政法规规定须经批准的项目”，删除截断条件。 |
| 90 | `company-law-2023-a10-p0-root-21` | corrected | procedure / 公司 / 按照公司章程的规定，由代表公司执行公司事务的董事或者经理担任法定代表人 / general | high | normalized L132。法定代表人任职是公司组织程序，stage由execution改general；action去条号并补“担任法定代表人”。 |
| 91 | `company-law-2023-a10-p1-root-22` | corrected | effect / 担任法定代表人的董事或者经理 / 视为同时辞去法定代表人 / execution | high | normalized L132。董事或经理辞任导致法定代表人身份拟制辞去，应为effect；条件只保留辞任，继承root-21。 |
| 92 | `company-law-2023-a10-p2-root-23` | corrected | duty / 公司 / 确定新的法定代表人 / execution | high | normalized L132。公司确定新法定代表人的义务正确，但条件应删除“公司”残留，time_scope补起算点，并继承root-22。 |
| 93 | `company-law-2023-a11-p0-root-24` | corrected | effect / 公司 / 承受法定代表人以公司名义从事的民事活动的法律后果 / general | high | normalized L144。以公司名义从事民事活动的法律后果由公司承受，应为effect；条件只保留该代理行为，继承root-21。 |
| 94 | `company-law-2023-a11-p1-root-25` | corrected | prohibition / 公司 / 以公司章程或者股东会对法定代表人职权的限制对抗善意相对人 / general | high | normalized L144。禁止动作须完整指向以章程或股东会职权限制对抗善意相对人，不能只剩通用“对抗”动作。 |
| 95 | `company-law-2023-a11-p2-root-26` | corrected | liability / 公司 / 对法定代表人因执行职务造成的他人损害承担民事责任 / general | high | normalized L144。责任主体公司正确；“执行职务”是触发行为而非程序阶段，stage改general，条件分为职务行为和损害。 |
| 96 | `company-law-2023-a11-p2-root-27` | corrected | permission / 公司 / 向有过错的法定代表人追偿 / general | high | normalized L144。追偿权以公司先承担责任、法律或章程依据及法定代表人有过错为条件；stage改general并继承root-26。 |
| 97 | `company-law-2023-a12-p0-root-28` | corrected | duty / 有限责任公司 / 符合本法规定的股份有限公司的条件 / general | high | normalized L156。补有限责任公司向股份有限公司转换的方向条件，actor取变更前的有限责任公司。 |
| 98 | `company-law-2023-a12-p0-root-29` | corrected | duty / 股份有限公司 / 符合本法规定的有限责任公司的条件 / general | high | normalized L156。补股份有限公司向有限责任公司转换的方向条件，actor取变更前的股份有限公司。 |
| 99 | `company-law-2023-a12-p1-root-30` | corrected | other / 变更后的公司 / 承继公司变更前的债权、债务 / general | high | normalized L156。承继主体是变更后的公司；条件只保留公司形式变更，不把债权债务承继结论抄成条件。 |
| 100 | `company-law-2023-a13-p0-root-31` | confirmed_correct | 维持原实例：permission / 公司 / 设立子公司 / general | high | normalized L168。permission/公司/设立子公司，空条件、例外、期间、继承，general阶段及准确quote均正确；后续子公司法人资格由root-32另承载。 |

## 五、边界与后续工程建议

- `company-law-2018-a188-p0-root-689`：同句含清算报告制作确认、报送登记机关、申请注销和公告终止，单行暂保留复合义务，后续宜拆为至少三个 duty/procedure 实例。
- `company-law-2018-a206-p1-root-722`、`a207-p0-root-723`、`a207-p1-root-724`：本条分别复合责令退还/没收/罚款、没收/罚款/停业/吊证/吊销执照；本行按可权限部分或主制裁承载，其余法律效果保存在 consequence，后续工程应按机关与制裁类型拆分。
- `company-law-2018-a216-p2-二-738`：已扩展引文并吸收root-739，形成完整“控股股东”定义；root-736标题与root-739碎片均拒绝。
- `company-law-2023-a5-p0-root-9`：原文“设立公司应当”省略具体制定者，本次结合本法第29条标为“公司设立人”，confidence=medium；不臆造具体自然人。
- `company-law-2023-a10-p1-root-22` 至 `a11-p2-root-27`：按任职程序、拟制辞任、代表行为效果、内部限制不得对抗、职务侵权责任与追偿权分别成例，未合并为单一“法定代表人”粗粒度规则。
- 本片无 `needs_legal_review`：所有拒绝/合并均有明确条文依据；medium 仅用于省略主体或复合制裁的表示边界，不是事实或法源不明。
