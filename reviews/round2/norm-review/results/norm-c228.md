# norm-c228 规范实例复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c228.jsonl](<reviews/round2/norm-review/slices-compact/norm-c228.jsonl>) 全部 **100** 个实例，均为《医疗事故处理条例》第20—47条。
- 逐条比对 [normalized 文档](<data/normalized/external-audit-ff8080816f3e9784016f4243e3cb0416.json>)、[inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。100个 norm_id 均唯一并精确命中。
- 100/100 原 quote 均为对应 normalized 条文的逐字连续子串，且与 inventory span 偏移吻合；本片全部 region=main、table={}，故 corrected_quote 均为 null。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 报告未直接覆盖本文；本片仍重点复核了对象/法源冒充主体、动作残片、整句自指条件、错误继承和责任条件串联。skipped-fragments 报告点名本文第49/55条9个误隔离片段，均不在本片第20—47条范围内。
- 官方文本链接取自 normalized 的 source.detail_url：https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f4243e3cb0416
- 未修改 inventory、黄金集、源码或 normalized 数据；仅输出本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 4 |
| corrected | 95 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 91 |
| medium | 9 |
| low | 0 |

95个 corrected 实例的字段修正数如下（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 40 |
| actor_role | 91 |
| action_key | 79 |
| stage | 49 |
| conditions | 88 |
| exceptions | 0 |
| time_scope | 24 |
| inherited_from | 42 |
| consequence | 5 |
| priority | 7 |
| quote | 0 |

所有非空 corrected_inherited_from 均指向 inventory 已存在的 norm_id，无自引用；修正模板ID均唯一。

## 三、主要缺陷与处理

1. **主体错配**：卫生行政部门、医学会、专家鉴定组、医患双方、患者、申请方等真实主体被“当事人”“机构”“部门”“个人”“法律”“组织”等泛称或对象替代，均按原文主语、被动句施事者或责任主体改正。
2. **模态与阶段**：可以归permission，应当/有义务归duty，不得归prohibition，责任归liability，非医疗事故分类及鉴定结论依据效力归effect，程序规则归procedure；调查取证归investigation，受理/再次鉴定/调解归review，鉴定结论与受理决定归decision，行政处理与逐级上报归execution。
3. **动作与条件分离**：清除条号、项号和连接词残片；把触发行为、受理状态、清单事由和期限从动作中分离。第34条费用标准制定不再错误继承“非事故由申请方付费”；第31条记载过程不再错误继承“过半数通过”。
4. **时间与例外**：15日、5日、10日、45日、7日、1年、3年等均补全起算事件；第25条“一般不得”作为适用条件，不虚构具体例外；第33条六项是排除医疗事故的法律效果，不是prohibition，也不得串行继承前一项。
5. **拆分、合并与拒绝**：第20条行政移交与协商委托、第26条回避义务与申请权限、第27条两项禁止、第46条调解与起诉已合理拆分；第37条同句duty实例与permission实例重复且模态错误，拒绝第75行；第24条受聘与承担鉴定、第36条责令救治与调查判定、第47条载明与签名因主体/模态相同在本行完整保留，evidence注明合并处理。清单子项保留为继承总括的范围分支，未当作噪声拒绝。
6. **未臆造责任**：第28条仅规定“承担责任”，未明确责任形态；修正动作保留触发行为并置于consequence，不扩张为特定赔偿或行政处罚。

## 四、100条逐条裁决

| # | norm_id | 条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认理由 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a20-p0-root-50` | 20 | corrected | high | duty / 卫生行政部门 / 交由负责医疗事故技术鉴定工作的医学会组织鉴定 |
| 2 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a20-p0-root-51` | 20 | corrected | medium | procedure / 医患双方当事人 / 共同委托负责医疗事故技术鉴定工作的医学会组织鉴定 |
| 3 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a21-p0-root-52` | 21 | corrected | high | other / 设区的市级地方医学会和省、自治区、直辖市直接管辖的县(市)地方医学会 / 负责组织首次医疗事故技术鉴定工作 |
| 4 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a21-p0-root-53` | 21 | corrected | high | other / 省、自治区、直辖市地方医学会 / 负责组织再次鉴定工作 |
| 5 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a21-p1-root-54` | 21 | corrected | high | permission / 中华医学会 / 组织疑难、复杂并在全国有重大影响的医疗事故争议的技术鉴定工作 |
| 6 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a22-p0-root-55` | 22 | corrected | high | permission / 当事人 / 向医疗机构所在地卫生行政部门提出再次鉴定的申请 |
| 7 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a23-p0-root-56` | 23 | corrected | high | duty / 负责组织医疗事故技术鉴定工作的医学会 / 建立专家库 |
| 8 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a23-p1-root-57` | 23 | corrected | medium | duty / 负责组织医疗事故技术鉴定工作的医学会 / 由符合规定条件的医疗卫生专业技术人员组成专家库 |
| 9 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a23-p2-一-58` | 23 | corrected | high | other / 医疗卫生专业技术人员 / 具备良好的业务素质和执业品德 |
| 10 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a23-p3-二-59` | 23 | corrected | high | other / 医疗卫生专业技术人员 / 受聘于医疗卫生机构或者医学教学、科研机构并担任相应专业高级技术职务3年以上 |
| 11 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a23-p4-root-60` | 23 | corrected | high | permission / 法医 / 受聘进入专家库 |
| 12 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a23-p5-root-61` | 23 | corrected | high | permission / 负责组织医疗事故技术鉴定工作的医学会 / 聘请医疗卫生专业技术人员和法医进入专家库 |
| 13 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a24-p0-root-62` | 24 | corrected | high | procedure / 负责组织医疗事故技术鉴定工作的医学会 / 组织专家鉴定组进行医疗事故技术鉴定 |
| 14 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a24-p1-root-63` | 24 | corrected | high | procedure / 医患双方当事人 / 在医学会主持下从专家库中随机抽取相关专业专家 |
| 15 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a24-p1-root-64` | 24 | confirmed_correct | high | 确认正确；医学会在特殊情况下根据鉴定需要组织跨库随机抽取或函件咨询，permission、主体、动作及条件均正确，quote准确。 |
| 16 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a24-p2-root-65` | 24 | corrected | high | duty / 符合本条例第二十三条规定条件的医疗卫生专业技术人员和法医 / 受聘进入专家库并承担医疗事故技术鉴定工作 |
| 17 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a25-p0-root-66` | 25 | corrected | high | procedure / 专家鉴定组 / 实行合议制 |
| 18 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a25-p0-root-67` | 25 | corrected | medium | prohibition / 专家鉴定组 / 使涉及的主要学科的专家少于鉴定组成员的二分之一 |
| 19 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a25-p0-root-68` | 25 | corrected | high | duty / 专家鉴定组 / 从专家库中随机抽取法医参加专家鉴定组 |
| 20 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a26-p0-root-69` | 26 | corrected | high | duty / 专家鉴定组成员 / 回避 |
| 21 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a26-p0-root-70` | 26 | confirmed_correct | high | 确认正确；当事人可以口头或书面申请回避，permission、主体、动作及情形条件均正确，quote准确。 |
| 22 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a26-p1-一-71` | 26 | corrected | medium | other / 专家鉴定组成员 / 属于法定回避情形 |
| 23 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a26-p2-二-72` | 26 | corrected | medium | other / 专家鉴定组成员 / 属于法定回避情形 |
| 24 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a26-p3-三-73` | 26 | corrected | medium | other / 专家鉴定组成员 / 属于法定回避情形 |
| 25 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a27-p0-root-74` | 27 | corrected | high | procedure / 专家鉴定组 / 独立进行医疗事故技术鉴定，对医疗事故进行鉴别和判定 |
| 26 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a27-p1-root-75` | 27 | corrected | high | prohibition / 任何单位或者个人 / 干扰医疗事故技术鉴定工作 |
| 27 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a27-p1-root-76` | 27 | corrected | high | prohibition / 任何单位或者个人 / 威胁、利诱、辱骂、殴打专家鉴定组成员 |
| 28 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a27-p2-root-77` | 27 | corrected | high | prohibition / 专家鉴定组成员 / 接受双方当事人的财物或者其他利益 |
| 29 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p0-root-78` | 28 | corrected | high | duty / 负责组织医疗事故技术鉴定工作的医学会 / 通知医疗事故争议双方当事人提交进行医疗事故技术鉴定所需的材料 |
| 30 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p1-root-79` | 28 | corrected | high | duty / 当事人 / 提交有关医疗事故技术鉴定的材料、书面陈述及答辩 |
| 31 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p1-root-80` | 28 | corrected | high | duty / 医疗机构 / 提交医疗事故技术鉴定材料 |
| 32 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p2-一-81` | 28 | corrected | high | duty / 医疗机构 / 提交病历资料原件 |
| 33 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p3-二-82` | 28 | corrected | high | duty / 医疗机构 / 提交病历资料原件 |
| 34 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p4-三-83` | 28 | corrected | high | duty / 医疗机构 / 提交补记的病历资料原件 |
| 35 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p5-四-84` | 28 | corrected | high | duty / 医疗机构 / 提交封存保留的实物或者依法检验报告 |
| 36 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p6-五-85` | 28 | corrected | high | duty / 医疗机构 / 提交与医疗事故技术鉴定有关的其他材料 |
| 37 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p7-root-86` | 28 | corrected | high | duty / 医疗机构 / 提供门诊、急诊患者病历资料 |
| 38 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p7-root-87` | 28 | corrected | high | duty / 患者 / 提供病历资料 |
| 39 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p8-root-88` | 28 | corrected | high | duty / 医患双方 / 依照本条例规定提交相关材料 |
| 40 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a28-p8-root-89` | 28 | corrected | high | liability / 医疗机构 / 承担未如实提供鉴定材料致鉴定不能进行的责任 |
| 41 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a29-p0-root-90` | 29 | corrected | high | duty / 负责组织医疗事故技术鉴定工作的医学会 / 组织鉴定并出具医疗事故技术鉴定书 |
| 42 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a29-p1-root-91` | 29 | confirmed_correct | high | 确认正确；负责鉴定的医学会可以向双方当事人调查取证，permission、主体、动作均正确，quote准确。 |
| 43 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a30-p0-root-92` | 30 | corrected | high | duty / 专家鉴定组 / 认真审查双方提交的材料，听取陈述及答辩并核实 |
| 44 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a30-p1-root-93` | 30 | corrected | high | duty / 医患双方 / 如实提交鉴定所需材料并积极配合调查 |
| 45 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a30-p1-root-94` | 30 | corrected | high | liability / 不予配合的一方 / 承担不予配合影响鉴定的责任 |
| 46 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p0-root-95` | 31 | corrected | high | duty / 专家鉴定组 / 综合分析患者病情和个体差异，作出鉴定结论并制作鉴定书 |
| 47 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p0-root-96` | 31 | corrected | high | procedure / 专家鉴定组 / 以专家鉴定组成员的过半数通过鉴定结论 |
| 48 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p0-root-97` | 31 | corrected | high | duty / 专家鉴定组 / 如实记载鉴定过程 |
| 49 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p1-root-98` | 31 | corrected | high | duty / 专家鉴定组 / 载明医疗事故技术鉴定书的法定主要内容 |
| 50 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p2-一-99` | 31 | corrected | high | duty / 专家鉴定组 / 载明双方当事人的基本情况及要求 |
| 51 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p3-二-100` | 31 | corrected | high | duty / 专家鉴定组 / 载明当事人提交的材料和医学会的调查材料 |
| 52 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p4-三-101` | 31 | corrected | high | duty / 专家鉴定组 / 载明对鉴定过程的说明 |
| 53 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p5-四-102` | 31 | corrected | high | duty / 专家鉴定组 / 载明医疗行为是否违反医疗卫生管理法律、行政法规、部门规章和诊疗护理规范、常规 |
| 54 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p6-五-103` | 31 | corrected | high | duty / 专家鉴定组 / 载明医疗过失行为与人身损害后果之间是否存在因果关系 |
| 55 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p7-六-104` | 31 | corrected | high | duty / 专家鉴定组 / 载明医疗过失行为在医疗事故损害后果中的责任程度 |
| 56 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p8-七-105` | 31 | corrected | high | duty / 专家鉴定组 / 载明医疗事故等级 |
| 57 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a31-p9-八-106` | 31 | corrected | high | duty / 专家鉴定组 / 载明对医疗事故患者的医疗护理医学建议 |
| 58 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a32-p0-root-107` | 32 | corrected | medium | duty / 国务院卫生行政部门 / 制定医疗事故技术鉴定办法 |
| 59 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a33-p0-root-108` | 33 | corrected | high | effect / 医疗机构及其医务人员 / 作出不属于医疗事故的分类 |
| 60 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a33-p1-一-109` | 33 | corrected | high | effect / 医疗机构及其医务人员 / 不属于医疗事故 |
| 61 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a33-p2-二-110` | 33 | corrected | high | effect / 医疗机构及其医务人员 / 不属于医疗事故 |
| 62 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a33-p3-三-111` | 33 | corrected | high | effect / 医疗机构及其医务人员 / 不属于医疗事故 |
| 63 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a33-p4-四-112` | 33 | corrected | high | effect / 医疗机构及其医务人员 / 不属于医疗事故 |
| 64 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a33-p5-五-113` | 33 | corrected | high | effect / 医疗机构及其医务人员 / 不属于医疗事故 |
| 65 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a33-p6-六-114` | 33 | corrected | high | effect / 医疗机构及其医务人员 / 不属于医疗事故 |
| 66 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a34-p0-root-115` | 34 | corrected | medium | permission / 负责组织医疗事故技术鉴定的医学会 / 收取鉴定费用 |
| 67 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a34-p0-root-116` | 34 | corrected | high | duty / 医疗机构 / 支付鉴定费用 |
| 68 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a34-p0-root-117` | 34 | corrected | high | duty / 提出医疗事故处理申请的一方 / 支付鉴定费用 |
| 69 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a34-p0-root-118` | 34 | corrected | high | duty / 省、自治区、直辖市人民政府价格主管部门（会同同级财政部门、卫生行政部门） / 规定鉴定费用标准 |
| 70 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a35-p0-root-119` | 35 | corrected | high | duty / 卫生行政部门 / 对发生医疗事故的医疗机构和医务人员作出行政处理 |
| 71 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a36-p0-root-120` | 36 | corrected | high | duty / 卫生行政部门 / 责令医疗机构及时采取必要医疗救治措施防止损害扩大，并组织调查判定是否属于医疗事故 |
| 72 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a36-p0-root-121` | 36 | corrected | high | duty / 卫生行政部门 / 交由负责医疗事故技术鉴定工作的医学会组织鉴定 |
| 73 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a37-p0-root-122` | 37 | corrected | high | duty / 当事人 / 提出书面申请 |
| 74 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a37-p0-root-123` | 37 | corrected | high | duty / 当事人 / 在申请书中载明申请人的基本情况、有关事实、具体请求及理由 |
| 75 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a37-p1-root-124` | 37 | rejected | high | 同句已有permission实例；可以表示许可而非义务，此duty实例重复且模态错误，拒绝。 |
| 76 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a37-p1-root-125` | 37 | corrected | high | permission / 当事人 / 向卫生行政部门提出医疗事故争议处理申请 |
| 77 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a38-p0-root-126` | 38 | corrected | high | duty / 医疗机构所在地的县级人民政府卫生行政部门 / 受理医疗事故争议处理申请 |
| 78 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a38-p0-root-127` | 38 | corrected | high | duty / 医疗机构所在地的区、县人民政府卫生行政部门 / 受理医疗事故争议处理申请 |
| 79 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a38-p1-root-128` | 38 | corrected | high | duty / 县级人民政府卫生行政部门 / 移送上一级人民政府卫生行政部门处理 |
| 80 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a38-p2-一-129` | 38 | corrected | high | duty / 县级人民政府卫生行政部门 / 移送上一级人民政府卫生行政部门处理 |
| 81 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a38-p3-二-130` | 38 | corrected | high | duty / 县级人民政府卫生行政部门 / 移送上一级人民政府卫生行政部门处理 |
| 82 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a38-p4-三-131` | 38 | corrected | high | duty / 县级人民政府卫生行政部门 / 移送上一级人民政府卫生行政部门处理 |
| 83 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a39-p0-root-132` | 39 | corrected | high | duty / 卫生行政部门 / 进行审查并作出是否受理的决定 |
| 84 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a39-p0-root-133` | 39 | corrected | high | duty / 卫生行政部门 / 将有关材料交由负责医疗事故技术鉴定工作的医学会组织鉴定并书面通知申请人 |
| 85 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a39-p0-root-134` | 39 | corrected | high | duty / 卫生行政部门 / 书面通知申请人并说明理由 |
| 86 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a39-p1-root-135` | 39 | corrected | high | duty / 卫生行政部门 / 交由省、自治区、直辖市地方医学会组织再次鉴定 |
| 87 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a40-p0-root-136` | 40 | corrected | high | prohibition / 卫生行政部门 / 受理医疗事故争议处理申请 |
| 88 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a40-p0-root-137` | 40 | corrected | high | duty / 卫生行政部门 / 终止处理 |
| 89 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a41-p0-root-138` | 41 | corrected | high | duty / 卫生行政部门 / 审核参加鉴定的人员资格和专业类别、鉴定程序 |
| 90 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a41-p0-root-139` | 41 | corrected | high | permission / 卫生行政部门 / 组织调查，听取医疗事故争议双方当事人的意见 |
| 91 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a42-p0-root-140` | 42 | corrected | medium | effect / 卫生行政部门 / 作为行政处理以及医疗事故赔偿调解的依据 |
| 92 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a42-p0-root-141` | 42 | corrected | high | duty / 卫生行政部门 / 要求重新鉴定 |
| 93 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a43-p0-root-142` | 43 | corrected | high | duty / 医疗机构 / 向所在地卫生行政部门作出书面报告并附具协议书 |
| 94 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a44-p0-root-143` | 44 | corrected | high | duty / 医疗机构 / 向所在地卫生行政部门作出书面报告并附具调解书或者判决书 |
| 95 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a45-p0-root-144` | 45 | corrected | high | duty / 县级以上地方人民政府卫生行政部门 / 按照规定逐级将当地发生的医疗事故以及行政处理情况上报国务院卫生行政部门 |
| 96 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a46-p0-root-145` | 46 | corrected | high | permission / 医患双方 / 协商解决 |
| 97 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a46-p0-root-146` | 46 | corrected | high | permission / 当事人 / 向卫生行政部门提出调解申请 |
| 98 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a46-p0-root-147` | 46 | confirmed_correct | high | 确认正确；当事人可以直接向人民法院提起民事诉讼，permission、主体、动作及不愿协商或协商不成条件均正确，quote准确。 |
| 99 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a47-p0-root-148` | 47 | corrected | high | duty / 医患双方当事人 / 制作协议书 |
| 100 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a47-p0-root-149` | 47 | corrected | high | duty / 医患双方当事人 / 在协议书上载明基本情况、事故原因、共同认定的事故等级和赔偿数额并签名 |

## 五、结论

100条已全覆盖：confirmed_correct 4，corrected 95，rejected 1，needs_legal_review 0。原quote无需修正；唯一拒绝项为第37条同句重复且误标duty的实例。
