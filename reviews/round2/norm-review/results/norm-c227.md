# norm-c227 规范实例复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c227.jsonl](<reviews/round2/norm-review/slices-compact/norm-c227.jsonl>) 全部 **100** 个实例：
  - 《工人考核条例》第7—32条，51条；
  - 《医疗事故处理条例》第1—19条，49条。
- 逐条比对对应 [normalized 文档](<data/normalized/>) 条文与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。100个 norm_id 均唯一并精确命中；切片字段与 inventory 一致。
- 100/100 原 quote 均为对应 normalized 条文的逐字连续子串，且与 inventory span 偏移吻合；本片全部 region=main、table={}。仅第79条为完整保留报告义务的三项法定情形而扩展 corrected_quote，扩展文本仍为连续子串。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 报告未直接覆盖本片两部条例，但其“对象冒充主体、动作残片、条件丢失、责任后果单独成键”的共性问题在本片反复出现，已按同一口径修正。
- skipped-fragments 报告记载医疗事故条例第47/49/55条共9个片段应恢复；当前 inventory 中两部文档的 skipped_fragments 均为0，说明当前版本已无该批隔离碎片。本片100条均不在被隔离区域，无需在本片另做恢复。
- 官方文本链接均取自 normalized 的 source.detail_url：
  - 工人考核条例：https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f4243e3530414
  - 医疗事故处理条例：https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f4243e3cb0416
- 未修改 inventory、黄金集、源码或 normalized 数据；仅输出本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 95 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 99 |
| medium | 1 |
| low | 0 |

95个 corrected 实例的字段修正数如下（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 40 |
| actor_role | 87 |
| action_key | 78 |
| stage | 28 |
| conditions | 81 |
| exceptions | 1 |
| time_scope | 10 |
| inherited_from | 39 |
| quote | 1 |
| consequence | 1 |
| priority | 0 |

修正后阶段分布：{"general": 62, "decision": 4, "execution": 3, "investigation": 19, "service": 5, "pre_decision": 2}。

修正后模态分布：{"duty": 50, "permission": 15, "other": 2, "definition": 10, "procedure": 5, "prohibition": 2, "penalty": 3, "liability": 2, "applicability": 1, "power": 1, "effect": 2, "purpose": 1, "right": 1}。

所有非空 corrected_inherited_from 均指向 inventory 已存在的 norm_id，无自引用；95个修正模板ID均唯一。

## 三、主要缺陷与工程修复清单

1. **主体错配**：用人单位、工人、工人考核组织、劳动部、地方劳动行政部门、国务院部门劳动工资机构、科室负责人、质量监控部门、卫生行政部门等被泛标为“人员”“组织”“机构”“部门”“国务院”或“未标明”；定义条款又把“法律”“机构”等对象/法源当作主体。已逐项改为条文明示主体或按同条上下文补全，条文确实未明示者保留“未标明”。
2. **动作残片与整句自指条件**：清除“第X条”“（一）”“也”“除”等污染，去除把整条规范重复写入conditions的做法；条件只保留触发事件、资格、批准、期限等适用前提。
3. **模态与阶段**：应当/必须/负责归duty，可以归permission，严禁/不得超过归prohibition，解释归power，施行/废止归effect，适用范围归applicability，行政处分/没收罚款归penalty，刑事责任/承担责任归liability。考核、病历复制、事故报告、尸检等分别归general、service、investigation、decision、execution。
4. **责任与触发条件**：工人考核条例第26—27条不再以违法工作人员作为处分主体；第27条补足滥发证书的触发行为，区分证书无效、行政处分、没收罚款和刑事责任。医疗条例第18条责任条件不再串联两项权限，只保留拒绝/拖延、超时、影响死因判定三项要件。
5. **例外、时间与继承**：医疗条例第11条“避免不利后果”是限制性义务，不再自指为exception；第18条删除误抄的“具备尸体冻存条件”；第19条“一般不得超过2周”保留柔性限定。离岗一年以上、二至三年、6小时、12小时、48小时、7日、2周及发布日施行/废止均已正确归位。错误或缺失的inherited_from逐条清理或补足。
6. **拆分、合并与拒绝**：第17条工人操作技能考核的两种可选方式、第18条医疗尸检的两项权限分别保留为两个实例；第23条岗位合格证书、第16—17条医疗封存等复合规则受一实例一行限制保留完整复合动作，并在evidence注明可工程上进一步拆分。医疗条例第14条三项列表是12小时报告义务的法定情形，拒绝独立成例并合并至a14-p1-root-28；第79条扩展quote并完整列入三项conditions。第4条医疗事故四级是实质定义，保留为定义实例而不拒绝。

## 四、需仲裁清单

| norm_id | 议题 | 当前处理 |
|---|---|---|
| `external-audit-ff8080816f3e9784016f4243e3cb0416-a18-p0-root-41` | 尸检同意签字义务的行为主体条文未明示 | 按同条医患双方当事人上下文补全，confidence=medium；如采用严格明示主体口径，可改为“未标明”。 |

## 五、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3e9784016f4243e3530414-a7-p0-root-11` | 工人考核条例 / 7 | corrected | high | duty / 企业、事业单位和国家机关 / 解除劳动合同或者调换其他工作 |
| 2 | `external-audit-ff8080816f3e9784016f4243e3530414-a7-p0-root-12` | 工人考核条例 / 7 | corrected | high | permission / 学徒、见习、试用期工人 / 提前进行转正定级考核 |
| 3 | `external-audit-ff8080816f3e9784016f4243e3530414-a8-p0-root-13` | 工人考核条例 / 8 | corrected | high | duty / 工人 / 经过技术业务培训和上岗转岗考核合格后方能上岗 |
| 4 | `external-audit-ff8080816f3e9784016f4243e3530414-a8-p0-root-14` | 工人考核条例 / 8 | corrected | high | duty / 在精密稀有设备上工作和从事特种作业的工人；企业、事业单位和国家机关 / 重新回原岗位前经过一定熟悉期，期满经技术业务考核合格后方能上岗，并按考核成绩重新确定技术等级 |
| 5 | `external-audit-ff8080816f3e9784016f4243e3530414-a9-p0-root-15` | 工人考核条例 / 9 | corrected | high | duty / 企业、事业单位和国家机关 / 根据生产经营活动或者工作需要，对本单位的工人定期进行本等级的技术业务考核 |
| 6 | `external-audit-ff8080816f3e9784016f4243e3530414-a9-p0-root-16` | 工人考核条例 / 9 | corrected | high | permission / 工人 / 补考 |
| 7 | `external-audit-ff8080816f3e9784016f4243e3530414-a9-p0-root-17` | 工人考核条例 / 9 | corrected | high | duty / 企业、事业单位和国家机关 / 降低其技术等级或者调换工作岗位，重新确定技术等级和工资待遇 |
| 8 | `external-audit-ff8080816f3e9784016f4243e3530414-a10-p0-root-18` | 工人考核条例 / 10 | corrected | high | permission / 工人 / 申请参加升级考核 |
| 9 | `external-audit-ff8080816f3e9784016f4243e3530414-a10-p0-root-19` | 工人考核条例 / 10 | corrected | high | other / 工人考核组织 / 一般二至三年进行一次升级考核 |
| 10 | `external-audit-ff8080816f3e9784016f4243e3530414-a10-p0-root-20` | 工人考核条例 / 10 | corrected | high | permission / 有特殊贡献者 / 经班组推荐和工人考核组织批准，提前参加升级考核或者越级考核 |
| 11 | `external-audit-ff8080816f3e9784016f4243e3530414-a10-p0-root-21` | 工人考核条例 / 10 | corrected | high | duty / 《技术等级证书》核发机关 / 发给相应的《技术等级证书》，作为使用和调整工资的依据 |
| 12 | `external-audit-ff8080816f3e9784016f4243e3530414-a11-p0-root-22` | 工人考核条例 / 11 | corrected | high | permission / 优秀的高级技术工人 / 按照国家有关规定申请参加技师任职资格的考评 |
| 13 | `external-audit-ff8080816f3e9784016f4243e3530414-a11-p0-root-23` | 工人考核条例 / 11 | corrected | high | permission / 有突出贡献的技师 / 按照国家有关规定参加高级技师任职资格的考评 |
| 14 | `external-audit-ff8080816f3e9784016f4243e3530414-a11-p0-root-24` | 工人考核条例 / 11 | corrected | high | duty / 《技师合格证书》核发机关 / 考评合格后分别发给相应的《技师合格证书》，作为应聘职务的凭证 |
| 15 | `external-audit-ff8080816f3e9784016f4243e3530414-a12-p0-root-25` | 工人考核条例 / 12 | corrected | high | definition / 未标明 / 工人考核的内容包括思想政治表现、生产工作成绩和技术业务水平 |
| 16 | `external-audit-ff8080816f3e9784016f4243e3530414-a13-p0-root-26` | 工人考核条例 / 13 | corrected | high | definition / 未标明 / 工人思想政治表现的考核主要包括遵守宪法、法律和国家政策以及本单位的规章制度，树立良好的职业道德、劳动态度等方面 |
| 17 | `external-audit-ff8080816f3e9784016f4243e3530414-a14-p0-root-27` | 工人考核条例 / 14 | corrected | high | definition / 未标明 / 工人生产工作成绩的考核主要包括完成生产任务的数量和质量，解决技术业务问题的成果，传授技术经验的成绩以及安全生产情况等方面 |
| 18 | `external-audit-ff8080816f3e9784016f4243e3530414-a15-p0-root-28` | 工人考核条例 / 15 | corrected | high | procedure / 工人考核组织 / 按照现行《工人技术等级标准》或者《岗位规范》进行技术业务理论和实际操作技能考核 |
| 19 | `external-audit-ff8080816f3e9784016f4243e3530414-a15-p1-root-29` | 工人考核条例 / 15 | corrected | high | duty / 工人考核组织 / 按照国家有关规定进行工人技师任职资格考评 |
| 20 | `external-audit-ff8080816f3e9784016f4243e3530414-a16-p0-root-30` | 工人考核条例 / 16 | corrected | high | duty / 工人考核组织 / 在加强班组日常管理的基础上定期进行工人思想政治表现考核 |
| 21 | `external-audit-ff8080816f3e9784016f4243e3530414-a16-p1-root-31` | 工人考核条例 / 16 | corrected | high | permission / 工人考核组织 / 采用定量为主、定性为辅的方法，明确评分标准，定期进行 |
| 22 | `external-audit-ff8080816f3e9784016f4243e3530414-a17-p0-root-32` | 工人考核条例 / 17 | corrected | high | permission / 工人考核组织 / 结合生产或者作业项目分期分批进行操作技能考核 |
| 23 | `external-audit-ff8080816f3e9784016f4243e3530414-a17-p0-root-33` | 工人考核条例 / 17 | corrected | high | permission / 工人考核组织 / 选择典型工件或作业项目专门组织操作技能考核 |
| 24 | `external-audit-ff8080816f3e9784016f4243e3530414-a17-p0-root-34` | 工人考核条例 / 17 | corrected | high | other / 工人考核组织 / 技术业务水平考核评定采用百分制，六十分为合格 |
| 25 | `external-audit-ff8080816f3e9784016f4243e3530414-a18-p0-root-35` | 工人考核条例 / 18 | corrected | high | definition / 未标明 / 工人思想政治表现、生产工作成绩和技术业务水平三项考核成绩均合格的，即为考核合格 |
| 26 | `external-audit-ff8080816f3e9784016f4243e3530414-a19-p0-root-36` | 工人考核条例 / 19 | corrected | high | duty / 劳动部 / 综合管理全国工人考核工作，负责制定有关规定，指导协调工人考核工作 |
| 27 | `external-audit-ff8080816f3e9784016f4243e3530414-a20-p0-root-37` | 工人考核条例 / 20 | corrected | high | duty / 各省、自治区、直辖市及计划单列市劳动行政部门和国务院有关部门的劳动工资机构 / 制定实施办法，分别负责综合管理本地区、本部门的工人考核工作 |
| 28 | `external-audit-ff8080816f3e9784016f4243e3530414-a21-p0-root-38` | 工人考核条例 / 21 | corrected | high | duty / 各省、自治区、直辖市及计划单列市劳动行政部门会同本地区有关行业主管部门；国务院有关部门的劳动工资机构会同本部门的有关业务机构 / 分别成立工人考核委员会，负责组织本地区、本部门的工人考核工作 |
| 29 | `external-audit-ff8080816f3e9784016f4243e3530414-a22-p0-root-39` | 工人考核条例 / 22 | corrected | high | duty / 企业、事业单位或者企业主管部门 / 根据实际情况组成不同专业（工种）的考核组织，负责具体考核工作 |
| 30 | `external-audit-ff8080816f3e9784016f4243e3530414-a22-p0-root-40` | 工人考核条例 / 22 | corrected | high | duty / 各专业工种的考核组织 / 成员中应当有三分之二以上的专业技术人员、技师、高级技术工人 |
| 31 | `external-audit-ff8080816f3e9784016f4243e3530414-a23-p0-root-41` | 工人考核条例 / 23 | corrected | high | duty / 省、自治区、直辖市及计划单列市劳动行政部门 / 核发《技师合格证书》 |
| 32 | `external-audit-ff8080816f3e9784016f4243e3530414-a23-p0-root-42` | 工人考核条例 / 23 | corrected | high | duty / 国务院各部门所属单位的主管部门的劳动工资机构 / 核发《技师合格证书》 |
| 33 | `external-audit-ff8080816f3e9784016f4243e3530414-a23-p1-root-43` | 工人考核条例 / 23 | corrected | high | duty / 省、自治区、直辖市及计划单列市劳动行政部门 / 规定《技术等级证书》的核发办法 |
| 34 | `external-audit-ff8080816f3e9784016f4243e3530414-a23-p1-root-44` | 工人考核条例 / 23 | corrected | high | duty / 国务院各部门所属单位的主管部门的劳动工资机构 / 规定《技术等级证书》的核发办法 |
| 35 | `external-audit-ff8080816f3e9784016f4243e3530414-a23-p2-root-45` | 工人考核条例 / 23 | corrected | high | procedure / 企业 / 自行规定企业内部的《岗位合格证书》核发办法；企业主管部门有统一规定的，按照统一规定办理 |
| 36 | `external-audit-ff8080816f3e9784016f4243e3530414-a24-p0-root-46` | 工人考核条例 / 24 | corrected | high | duty / 劳动部 / 统一印制《技师合格证书》 |
| 37 | `external-audit-ff8080816f3e9784016f4243e3530414-a24-p1-root-47` | 工人考核条例 / 24 | corrected | high | duty / 劳动部 / 统一规定《技术等级证书》的式样 |
| 38 | `external-audit-ff8080816f3e9784016f4243e3530414-a24-p2-root-48` | 工人考核条例 / 24 | corrected | high | duty / 企业 / 《岗位合格证书》的式样按企业主管部门的规定执行 |
| 39 | `external-audit-ff8080816f3e9784016f4243e3530414-a24-p2-root-49` | 工人考核条例 / 24 | corrected | high | permission / 企业 / 自行规定《岗位合格证书》的式样 |
| 40 | `external-audit-ff8080816f3e9784016f4243e3530414-a24-p3-root-50` | 工人考核条例 / 24 | corrected | high | procedure / 未标明 / 按照国家有关规定办理《特种作业人员操作证》的式样、印制和核发办法 |
| 41 | `external-audit-ff8080816f3e9784016f4243e3530414-a25-p0-root-51` | 工人考核条例 / 25 | corrected | high | prohibition / 当地劳动部门 / 办理招收录用手续 |
| 42 | `external-audit-ff8080816f3e9784016f4243e3530414-a26-p0-root-52` | 工人考核条例 / 26 | corrected | high | penalty / 所在单位或者上级主管部门 / 视情节轻重，根据人事管理权限对直接责任人员给予行政处分 |
| 43 | `external-audit-ff8080816f3e9784016f4243e3530414-a27-p0-root-53` | 工人考核条例 / 27 | corrected | high | penalty / 未标明的证书无效宣告主体；上级主管部门或者监察机关 / 宣布其所发证书无效，并视情节轻重对有关责任人员给予行政处分 |
| 44 | `external-audit-ff8080816f3e9784016f4243e3530414-a27-p0-root-54` | 工人考核条例 / 27 | corrected | high | penalty / 未标明 / 没收其非法所得，并可以处非法所得五倍以下的罚款 |
| 45 | `external-audit-ff8080816f3e9784016f4243e3530414-a27-p0-root-55` | 工人考核条例 / 27 | corrected | high | liability / 未标明 / 依法追究刑事责任 |
| 46 | `external-audit-ff8080816f3e9784016f4243e3530414-a28-p0-root-56` | 工人考核条例 / 28 | corrected | high | applicability / 集体所有制和私营企业、事业单位 / 参照本条例执行工人考核工作 |
| 47 | `external-audit-ff8080816f3e9784016f4243e3530414-a29-p0-root-57` | 工人考核条例 / 29 | corrected | high | duty / 财政部会同劳动部 / 另行规定工人考核工作所需经费 |
| 48 | `external-audit-ff8080816f3e9784016f4243e3530414-a30-p0-root-58` | 工人考核条例 / 30 | corrected | high | power / 劳动部 / 负责解释本条例 |
| 49 | `external-audit-ff8080816f3e9784016f4243e3530414-a31-p0-root-59` | 工人考核条例 / 31 | corrected | high | permission / 劳动部 / 根据本条例制定实施细则 |
| 50 | `external-audit-ff8080816f3e9784016f4243e3530414-a32-p0-root-60` | 工人考核条例 / 32 | corrected | high | effect / 本条例 / 自发布之日起施行 |
| 51 | `external-audit-ff8080816f3e9784016f4243e3530414-a32-p0-root-61` | 工人考核条例 / 32 | corrected | high | effect / 原劳动人事部一九八三年发布的《工人技术考核暂行条例》（试行） / 同时废止 |
| 52 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a1-p0-root-1` | 医疗事故处理条例 / 1 | corrected | high | purpose / 未标明 / 制定本条例 |
| 53 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a2-p0-root-2` | 医疗事故处理条例 / 2 | corrected | high | definition / 未标明 / 医疗事故是指医疗机构及其医务人员在医疗活动中，违反医疗卫生管理法律、行政法规、部门规章和诊疗护理规范、常规，过失造成患者人身损害的事故 |
| 54 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a3-p0-root-3` | 医疗事故处理条例 / 3 | confirmed_correct | high | 确认正确：duty/未标明，动作完整，无自指条件，阶段一般，quote准确。 |
| 55 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a4-p0-root-4` | 医疗事故处理条例 / 4 | corrected | high | definition / 未标明 / 医疗事故分为四级 |
| 56 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a4-p1-root-5` | 医疗事故处理条例 / 4 | corrected | high | definition / 未标明 / 造成患者死亡、重度残疾的，属于一级医疗事故 |
| 57 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a4-p2-root-6` | 医疗事故处理条例 / 4 | corrected | high | definition / 未标明 / 造成患者中度残疾、器官组织损伤导致严重功能障碍的，属于二级医疗事故 |
| 58 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a4-p3-root-7` | 医疗事故处理条例 / 4 | corrected | high | definition / 未标明 / 造成患者轻度残疾、器官组织损伤导致一般功能障碍的，属于三级医疗事故 |
| 59 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a4-p4-root-8` | 医疗事故处理条例 / 4 | corrected | high | definition / 未标明 / 造成患者明显人身损害的其他后果的，属于四级医疗事故 |
| 60 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a4-p5-root-9` | 医疗事故处理条例 / 4 | corrected | high | duty / 国务院卫生行政部门 / 制定具体分级标准 |
| 61 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a5-p0-root-10` | 医疗事故处理条例 / 5 | corrected | high | duty / 医疗机构及其医务人员 / 严格遵守医疗卫生管理法律、行政法规、部门规章和诊疗护理规范、常规，恪守医疗服务职业道德 |
| 62 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a6-p0-root-11` | 医疗事故处理条例 / 6 | corrected | high | duty / 医疗机构 / 对其医务人员进行医疗卫生管理法律、行政法规、部门规章和诊疗护理规范、常规的培训和医疗服务职业道德教育 |
| 63 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a7-p0-root-12` | 医疗事故处理条例 / 7 | corrected | high | duty / 医疗机构 / 设置医疗服务质量监控部门或者配备专（兼）职人员，负责监督医疗服务、检查执业情况、接受投诉并提供咨询 |
| 64 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a8-p0-root-13` | 医疗事故处理条例 / 8 | corrected | high | duty / 医疗机构 / 按照国务院卫生行政部门规定的要求，书写并妥善保管病历资料 |
| 65 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a8-p1-root-14` | 医疗事故处理条例 / 8 | corrected | high | duty / 有关医务人员 / 在抢救结束后6小时内据实补记病历，并加以注明 |
| 66 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a9-p0-root-15` | 医疗事故处理条例 / 9 | confirmed_correct | high | 确认正确：prohibition/未标明，动作完整，无附加条件，quote准确。 |
| 67 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a10-p0-root-16` | 医疗事故处理条例 / 10 | corrected | high | right / 患者 / 复印或者复制其门诊病历、住院志、体温单、医嘱单、化验单（检验报告）、医学影像检查资料、特殊检查同意书、手术同意书、手术及麻醉记录单、病理资料、护理记录以及国务院卫生行政部门规定的其他病历资料 |
| 68 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a10-p1-root-17` | 医疗事故处理条例 / 10 | corrected | high | duty / 医疗机构 / 提供复印或者复制服务，并在复印或者复制的病历资料上加盖证明印记 |
| 69 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a10-p1-root-18` | 医疗事故处理条例 / 10 | corrected | high | duty / 医疗机构 / 有患者在场 |
| 70 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a10-p2-root-19` | 医疗事故处理条例 / 10 | corrected | high | permission / 医疗机构 / 按照规定收取工本费 |
| 71 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a10-p2-root-20` | 医疗事故处理条例 / 10 | corrected | high | duty / 省、自治区、直辖市人民政府价格主管部门会同同级卫生行政部门 / 规定具体收费标准 |
| 72 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a11-p0-root-21` | 医疗事故处理条例 / 11 | corrected | high | duty / 医疗机构及其医务人员 / 将患者的病情、医疗措施、医疗风险等如实告知患者，及时解答其咨询 |
| 73 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a11-p0-root-22` | 医疗事故处理条例 / 11 | corrected | high | duty / 医疗机构及其医务人员 / 避免对患者产生不利后果 |
| 74 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a12-p0-root-23` | 医疗事故处理条例 / 12 | corrected | high | duty / 医疗机构 / 制定防范、处理医疗事故的预案，预防医疗事故的发生，减轻医疗事故的损害 |
| 75 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a13-p0-root-24` | 医疗事故处理条例 / 13 | corrected | high | duty / 医务人员 / 立即向所在科室负责人报告 |
| 76 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a13-p0-root-25` | 医疗事故处理条例 / 13 | corrected | high | duty / 科室负责人 / 及时向本医疗机构负责医疗服务质量监控的部门或者专（兼）职人员报告 |
| 77 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a13-p0-root-26` | 医疗事故处理条例 / 13 | corrected | high | duty / 负责医疗服务质量监控的部门或者专（兼）职人员 / 立即进行调查、核实，将有关情况如实向本医疗机构的负责人报告，并向患者通报、解释 |
| 78 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a14-p0-root-27` | 医疗事故处理条例 / 14 | corrected | high | duty / 医疗机构 / 按照规定向所在地卫生行政部门报告 |
| 79 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a14-p1-root-28` | 医疗事故处理条例 / 14 | corrected | high | duty / 医疗机构 / 在12小时内向所在地卫生行政部门报告 |
| 80 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a14-p2-一-29` | 医疗事故处理条例 / 14 | rejected | high | 合并至a14-p1-root-28：本项只是12小时报告义务的法定触发情形，不是独立行为规范。 |
| 81 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a14-p3-二-30` | 医疗事故处理条例 / 14 | rejected | high | 合并至a14-p1-root-28：本项只是12小时报告义务的法定触发情形，不是独立行为规范。 |
| 82 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a14-p4-三-31` | 医疗事故处理条例 / 14 | rejected | high | 合并至a14-p1-root-28：本项只是12小时报告义务的法定触发情形，不是独立行为规范。 |
| 83 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a15-p0-root-32` | 医疗事故处理条例 / 15 | corrected | high | duty / 医疗机构及其医务人员 / 立即采取有效措施，避免或者减轻对患者身体健康的损害，防止损害扩大 |
| 84 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a16-p0-root-33` | 医疗事故处理条例 / 16 | corrected | high | duty / 医患双方 / 在医患双方在场的情况下封存和启封死亡病例讨论记录、疑难病例讨论记录、上级医师查房记录、会诊意见、病程记录 |
| 85 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a16-p0-root-34` | 医疗事故处理条例 / 16 | corrected | high | procedure / 医疗机构 / 封存的病历资料可以使用复印件，并由医疗机构保管 |
| 86 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a17-p0-root-35` | 医疗事故处理条例 / 17 | corrected | high | duty / 医患双方；医疗机构 / 共同对现场实物进行封存和启封；封存的现场实物由医疗机构保管 |
| 87 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a17-p0-root-36` | 医疗事故处理条例 / 17 | corrected | high | duty / 医患双方 / 由双方共同指定的、依法具有检验资格的检验机构进行检验 |
| 88 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a17-p0-root-37` | 医疗事故处理条例 / 17 | corrected | high | duty / 卫生行政部门 / 指定检验机构 |
| 89 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a17-p1-root-38` | 医疗事故处理条例 / 17 | corrected | high | duty / 医疗机构 / 通知提供该血液的采供血机构派员到场 |
| 90 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a18-p0-root-39` | 医疗事故处理条例 / 18 | corrected | high | duty / 医患双方当事人 / 在患者死亡后48小时内进行尸检 |
| 91 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a18-p0-root-40` | 医疗事故处理条例 / 18 | corrected | high | permission / 医患双方当事人 / 将尸检期限延长至7日 |
| 92 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a18-p0-root-41` | 医疗事故处理条例 / 18 | corrected | medium | duty / 医患双方当事人 / 经死者近亲属同意并签字后进行尸检 |
| 93 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a18-p1-root-42` | 医疗事故处理条例 / 18 | corrected | high | duty / 按照国家有关规定取得相应资格的机构和病理解剖专业技术人员 / 进行尸检 |
| 94 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a18-p1-root-43` | 医疗事故处理条例 / 18 | corrected | high | duty / 承担尸检任务的机构和病理解剖专业技术人员 / 进行尸检 |
| 95 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a18-p2-root-44` | 医疗事故处理条例 / 18 | corrected | high | permission / 医疗事故争议双方当事人 / 请法医病理学人员参加尸检 |
| 96 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a18-p2-root-45` | 医疗事故处理条例 / 18 | corrected | high | permission / 医疗事故争议双方当事人 / 委派代表观察尸检过程 |
| 97 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a18-p2-root-46` | 医疗事故处理条例 / 18 | corrected | high | liability / 拒绝或者拖延尸检的一方 / 承担拒绝或者拖延尸检并影响死因判定的责任 |
| 98 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a19-p0-root-47` | 医疗事故处理条例 / 19 | corrected | high | duty / 医疗机构 / 立即将尸体移放太平间 |
| 99 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a19-p0-root-48` | 医疗事故处理条例 / 19 | corrected | high | prohibition / 医疗机构 / 存放死者尸体超过2周 |
| 100 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a19-p0-root-49` | 医疗事故处理条例 / 19 | corrected | high | procedure / 医疗机构 / 按照规定处理逾期不处理的尸体 |
