# norm-c235 规范实例复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c235.jsonl](<reviews/round2/norm-review/slices-compact/norm-c235.jsonl>) 全部 **100** 个实例，顺序与 `norm_id` 保持不变。
- 文档范围：
  - 《民兵工作条例》第21—46条，60条；
  - 《学校体育工作条例》第1—19条，40条。
- 已逐条对照对应 [normalized 条文](<data/normalized/>)、[inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template/applicability/span/inherited_from/table，以及 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。
- 两份专家报告未直接覆盖本片两条文档；本片仍按同一口径复核了对象/法源冒充主体、动作残片、整句自指条件、错误继承、责任条件串联、期间截断与清单/复合动作。
- 两份文档在 inventory 中 `skipped_fragments` 均为0；本片全部 `region=main`、`table={}`，无附件或表格规范待恢复。
- **100/100 norm_id 唯一并精确命中 inventory；100/100 原 quote 均为 normalized 对应段落的逐字连续子串，且与 inventory span 偏移吻合**，故 `corrected_quote` 均为 `null`。
- 官方文本链接均取自 normalized 的 `source.detail_url`：
  - 民兵工作条例：https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f4253f35d051a
  - 学校体育工作条例：https://flk.npc.gov.cn/detail?id=ff8080816f3e98bd016f420639130314
- 未修改 inventory、黄金集、源码、normalized 或 Lean 文件；仅输出本报告与同名 JSONL。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 4 |
| corrected | 96 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review | 合计 |
|---|---:|---:|---:|---:|---:|
| 民兵工作条例 | 1 | 59 | 0 | 0 | 60 |
| 学校体育工作条例 | 3 | 37 | 0 | 0 | 40 |

置信度分布：high=84、medium=16、low=0。

96个 corrected 实例的字段修正数如下（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 55 |
| actor_role | 79 |
| action_key | 84 |
| stage | 54 |
| conditions | 77 |
| exceptions | 3 |
| time_scope | 10 |
| inherited_from | 25 |
| quote | 0 |
| consequence | 4 |
| priority | 0 |

全部非空 `corrected_inherited_from` 均指向 inventory 已存在的 norm_id，无自引用；96个修正模板ID均唯一。

## 三、主要缺陷与处理

1. **主体错绑**：将制定/批准/监督对象、受益对象或泛称“国家”“政府”“组织”“企业”当作行为主体。修正为条文明示的县人民武装部、总参谋部、省军区、学校、体育教师、有关部门等；真正省略主体者保留“未标明”，不臆造。
2. **模态与阶段**：义务、禁止、权限、责任、法律效果、目的、定义分别使用 `duty/prohibition/power/liability/effect/purpose/definition`；训练、维修、补贴、竞赛等归 `execution`，审批备案归 `decision`，监督审计归 `review`。
3. **动作与条件分离**：清除“第X条”污染和整句自指条件；将触发情形、批准条件、适用对象放入 `applicability`。第43条复合责任不再以 `duty` 加空条件表示，而保留责任主体、备选触发行为和 `consequence`。
4. **例外与时间**：第39条民兵装备管理维修费、第10条有体育课/劳动课当天、第18条普通小学分别进入 `exceptions`；战时、年度、每天/每周频次、施行日进入 `time_scope`，年级和已废止法规的颁布日不再冒充期间。
5. **继承图修复**：第21、24、27、43、46条及学校体育第3、15条补足上下文继承；删除第21条标准制定、第23条器材管理、第28条禁止借出、第33条维护治安、学校体育第7/8/18/19条等错误或串行继承。
6. **拆分、合并与拒绝**：本片无纯结构噪声，故 `rejected=0`。第23条编印配发/购置调整、第28条分级批准、第34—37条申请批准备案、第41条监督审计、第43—44条复合责任、学校体育第15条两个运动会频次等含多个独立规则分支；受100行一一对应约束，本轮在单行内给出完整复合模板并在 evidence 标明建议工程拆分，未伪造额外 norm_id。目的、定义和适用范围条款按既有语义库存口径保留，不拒绝。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3e9784016f4253f35d051a-a21-p0-root-46` | 民兵工作条例 / 21 | corrected | high | duty / 县人民武装部 / 对考核合格的参加军事训练的基干民兵进行登记 |
| 2 | `external-audit-ff8080816f3e9784016f4253f35d051a-a21-p0-root-47` | 民兵工作条例 / 21 | corrected | high | power / 总参谋部 / 制定民兵军事训练成绩评定标准 |
| 3 | `external-audit-ff8080816f3e9784016f4253f35d051a-a22-p0-root-48` | 民兵工作条例 / 22 | corrected | high | duty / 县 / 逐步建立民兵军事训练基地并对民兵实行集中训练 |
| 4 | `external-audit-ff8080816f3e9784016f4253f35d051a-a22-p1-root-49` | 民兵工作条例 / 22 | corrected | high | duty / 民兵军事训练基地 / 健全管理制度、完善基本设施并保障军事训练的需要 |
| 5 | `external-audit-ff8080816f3e9784016f4253f35d051a-a23-p0-root-50` | 民兵工作条例 / 23 | corrected | high | duty / 未标明 / 分级负责解决民兵军事训练的教材、器材 |
| 6 | `external-audit-ff8080816f3e9784016f4253f35d051a-a23-p0-root-51` | 民兵工作条例 / 23 | corrected | medium | duty / 总参谋部、省军区、军分区、县人民武装部 / 组织编印教材并配发部分制式训练器材；购置或者调整解决其余所需训练器材 |
| 7 | `external-audit-ff8080816f3e9784016f4253f35d051a-a23-p1-root-52` | 民兵工作条例 / 23 | corrected | high | duty / 未标明 / 严格管理民兵训练教材、器材 |
| 8 | `external-audit-ff8080816f3e9784016f4253f35d051a-a23-p1-root-53` | 民兵工作条例 / 23 | corrected | high | prohibition / 未标明 / 将民兵训练教材、器材挪作它用 |
| 9 | `external-audit-ff8080816f3e9784016f4253f35d051a-a24-p0-root-54` | 民兵工作条例 / 24 | corrected | high | duty / 当地人民政府 / 按照当地同等劳力的收入水平，采取平衡负担的办法给予误工补贴 |
| 10 | `external-audit-ff8080816f3e9784016f4253f35d051a-a24-p1-root-55` | 民兵工作条例 / 24 | corrected | high | duty / 原单位 / 照发工资和奖金并保持原有福利待遇不变 |
| 11 | `external-audit-ff8080816f3e9784016f4253f35d051a-a24-p1-root-56` | 民兵工作条例 / 24 | corrected | high | duty / 原单位 / 按照国家规定在有关项目中开支伙食补助和往返差旅费 |
| 12 | `external-audit-ff8080816f3e9784016f4253f35d051a-a24-p2-root-57` | 民兵工作条例 / 24 | corrected | high | duty / 本单位（企业事业单位） / 负责解决本单位自行组织的民兵活动所需费用 |
| 13 | `external-audit-ff8080816f3e9784016f4253f35d051a-a25-p0-root-58` | 民兵工作条例 / 25 | corrected | high | duty / 总参谋部 / 统一规划民兵武器装备的发展和配备 |
| 14 | `external-audit-ff8080816f3e9784016f4253f35d051a-a25-p0-root-59` | 民兵工作条例 / 25 | corrected | high | duty / 军区、省军区、军分区和县人民武装部 / 根据上级规划进行配备和补充民兵武器装备 |
| 15 | `external-audit-ff8080816f3e9784016f4253f35d051a-a26-p0-root-60` | 民兵工作条例 / 26 | corrected | high | duty / 未标明 / 根据基干民兵的组建计划和战备、执勤、军事训练的需要，做到保证重点、合理布局 |
| 16 | `external-audit-ff8080816f3e9784016f4253f35d051a-a27-p0-root-61` | 民兵工作条例 / 27 | corrected | high | duty / 县人民武装部 / 配发作战、支前任务所需武器装备 |
| 17 | `external-audit-ff8080816f3e9784016f4253f35d051a-a27-p0-root-62` | 民兵工作条例 / 27 | corrected | high | duty / 所在部队 / 补充武器装备 |
| 18 | `external-audit-ff8080816f3e9784016f4253f35d051a-a28-p0-root-63` | 民兵工作条例 / 28 | corrected | medium | power / 县人民武装部、军分区、省军区、军区、总参谋部 / 按照管辖范围批准民兵武器装备调动；跨军区调动或者调出民兵系统由总参谋部批准 |
| 19 | `external-audit-ff8080816f3e9784016f4253f35d051a-a28-p1-root-64` | 民兵工作条例 / 28 | corrected | high | prohibition / 未标明 / 擅自借出民兵武器装备 |
| 20 | `external-audit-ff8080816f3e9784016f4253f35d051a-a28-p1-root-65` | 民兵工作条例 / 28 | corrected | high | duty / 未标明 / 报经县人民武装部批准 |
| 21 | `external-audit-ff8080816f3e9784016f4253f35d051a-a29-p0-root-66` | 民兵工作条例 / 29 | corrected | high | duty / 未标明 / 按照总参谋部的规定保管民兵武器装备 |
| 22 | `external-audit-ff8080816f3e9784016f4253f35d051a-a29-p1-root-67` | 民兵工作条例 / 29 | corrected | high | duty / 保管民兵武器装备的单位 / 设置坚固的库(室)并建立健全的管理制度 |
| 23 | `external-audit-ff8080816f3e9784016f4253f35d051a-a29-p1-root-68` | 民兵工作条例 / 29 | corrected | high | duty / 保管民兵武器装备的单位 / 安排专人看管武器库(室)并配备报警、消防等安全设施 |
| 24 | `external-audit-ff8080816f3e9784016f4253f35d051a-a30-p0-root-69` | 民兵工作条例 / 30 | corrected | high | duty / 掌握武器的民兵和民兵武器库(室)的看管人员 / 按照规定经人民武装部门审查批准 |
| 25 | `external-audit-ff8080816f3e9784016f4253f35d051a-a31-p0-root-70` | 民兵工作条例 / 31 | corrected | high | duty / 县人民武装部 / 负责修理农村民兵武器装备 |
| 26 | `external-audit-ff8080816f3e9784016f4253f35d051a-a31-p0-root-71` | 民兵工作条例 / 31 | corrected | high | duty / 配有武器装备的单位 / 负责修理城市民兵武器装备 |
| 27 | `external-audit-ff8080816f3e9784016f4253f35d051a-a31-p0-root-72` | 民兵工作条例 / 31 | corrected | high | duty / 军分区、省军区、军区修械所(厂) / 修理上述单位不能修理的武器 |
| 28 | `external-audit-ff8080816f3e9784016f4253f35d051a-a32-p0-root-73` | 民兵工作条例 / 32 | corrected | high | duty / 县人民武装部 / 根据上级赋予的任务制定民兵战备执勤计划并具体组织实施 |
| 29 | `external-audit-ff8080816f3e9784016f4253f35d051a-a33-p0-root-74` | 民兵工作条例 / 33 | corrected | high | duty / 陆海边防地区和其他战备重点地区的民兵组织 / 根据上级军事机关的要求与驻地的人民解放军和人民武装警察部队实行联防 |
| 30 | `external-audit-ff8080816f3e9784016f4253f35d051a-a33-p1-root-75` | 民兵工作条例 / 33 | corrected | high | duty / 民兵 / 在当地军事机关组织指挥下迅速进行围歼或者搜捕 |
| 31 | `external-audit-ff8080816f3e9784016f4253f35d051a-a33-p2-root-76` | 民兵工作条例 / 33 | corrected | high | duty / 民兵 / 配合部队作战，担负各项战斗勤务，支援前线，保护群众，保卫生产 |
| 32 | `external-audit-ff8080816f3e9784016f4253f35d051a-a33-p3-root-77` | 民兵工作条例 / 33 | corrected | high | duty / 民兵 / 配合公安机关维护社会治安 |
| 33 | `external-audit-ff8080816f3e9784016f4253f35d051a-a34-p0-root-78` | 民兵工作条例 / 34 | corrected | high | duty / 未标明 / 爱惜民力，严加控制民兵勤务的组织 |
| 34 | `external-audit-ff8080816f3e9784016f4253f35d051a-a34-p1-root-79` | 民兵工作条例 / 34 | corrected | medium | duty / 军分区、省军区 / 根据战备需要提出设立陆海边防民兵固定哨所的方案并报省军区批准 |
| 35 | `external-audit-ff8080816f3e9784016f4253f35d051a-a34-p2-root-80` | 民兵工作条例 / 34 | corrected | medium | duty / 目标归属单位、省军区 / 根据国家有关规定提出申请并报省军区批准 |
| 36 | `external-audit-ff8080816f3e9784016f4253f35d051a-a34-p3-root-81` | 民兵工作条例 / 34 | corrected | medium | duty / 本地区军事领导指挥机关 / 报同级人民政府批准并报上级军事机关备案 |
| 37 | `external-audit-ff8080816f3e9784016f4253f35d051a-a34-p3-root-82` | 民兵工作条例 / 34 | corrected | medium | duty / 厂矿 / 批准在厂矿范围内使用民兵担负维护治安、保护生产方面的勤务，并报县人民武装部备案 |
| 38 | `external-audit-ff8080816f3e9784016f4253f35d051a-a35-p0-root-83` | 民兵工作条例 / 35 | corrected | high | duty / 使用单位 / 支付民兵担负勤务的报酬或者补助 |
| 39 | `external-audit-ff8080816f3e9784016f4253f35d051a-a35-p1-root-84` | 民兵工作条例 / 35 | corrected | high | duty / 目标归属单位 / 解决民兵守护重要目标执勤点所需设施、经费以及执勤民兵相关补贴和抚恤费用 |
| 40 | `external-audit-ff8080816f3e9784016f4253f35d051a-a36-p0-root-85` | 民兵工作条例 / 36 | corrected | high | duty / 未标明 / 按照国家有关规定办理伤亡民兵的优待、安置和抚恤 |
| 41 | `external-audit-ff8080816f3e9784016f4253f35d051a-a37-p0-root-86` | 民兵工作条例 / 37 | corrected | high | duty / 未标明 / 严格管理民兵事业费并专款专用 |
| 42 | `external-audit-ff8080816f3e9784016f4253f35d051a-a38-p0-root-87` | 民兵工作条例 / 38 | corrected | high | duty / 省军区、军分区、县人民武装部 / 按级负责管理民兵事业费 |
| 43 | `external-audit-ff8080816f3e9784016f4253f35d051a-a38-p1-root-88` | 民兵工作条例 / 38 | corrected | high | duty / 省军区 / 根据全年民兵工作任务向省人民政府编造民兵事业费年度指标预算，经批准后组织实施 |
| 44 | `external-audit-ff8080816f3e9784016f4253f35d051a-a38-p2-root-89` | 民兵工作条例 / 38 | corrected | high | duty / 省军区后勤部、省财政厅(局) / 建立财务领报关系 |
| 45 | `external-audit-ff8080816f3e9784016f4253f35d051a-a38-p2-root-90` | 民兵工作条例 / 38 | corrected | medium | duty / 省军区、军分区司令部和后勤部 / 拟制经费分配和使用计划，管理并监督财务 |
| 46 | `external-audit-ff8080816f3e9784016f4253f35d051a-a38-p3-root-91` | 民兵工作条例 / 38 | corrected | high | duty / 县人民武装部 / 作为基层开支单位直接掌管民兵事业费的使用 |
| 47 | `external-audit-ff8080816f3e9784016f4253f35d051a-a39-p0-root-92` | 民兵工作条例 / 39 | confirmed_correct | high | duty / 未标明 / 主要分配到县人民武装部使用 |
| 48 | `external-audit-ff8080816f3e9784016f4253f35d051a-a39-p0-root-93` | 民兵工作条例 / 39 | corrected | high | prohibition / 省军区、军分区 / 使省军区、军分区两级留用的民兵事业费超过全省总指标的20% |
| 49 | `external-audit-ff8080816f3e9784016f4253f35d051a-a40-p0-root-94` | 民兵工作条例 / 40 | corrected | high | duty / 未标明 / 将民兵事业费主要用于民兵军事训练、武器装备管理维修、组织建设、政治工作等项开支 |
| 50 | `external-audit-ff8080816f3e9784016f4253f35d051a-a41-p0-root-95` | 民兵工作条例 / 41 | corrected | high | power / 省人民政府、省军区 / 制定民兵事业费的使用和管理实施办法 |
| 51 | `external-audit-ff8080816f3e9784016f4253f35d051a-a41-p1-root-96` | 民兵工作条例 / 41 | corrected | medium | duty / 财政部、总参谋部、审计机关 / 对民兵事业费的预算、决算和使用管理实施监督和审计 |
| 52 | `external-audit-ff8080816f3e9784016f4253f35d051a-a42-p0-root-97` | 民兵工作条例 / 42 | corrected | high | duty / 军队 / 参照《中国人民解放军纪律条令》规定的奖励项目和批准权限给予奖励 |
| 53 | `external-audit-ff8080816f3e9784016f4253f35d051a-a42-p0-root-98` | 民兵工作条例 / 42 | corrected | high | duty / 地方人民政府、本地区的军事领导指挥机关 / 给予奖励 |
| 54 | `external-audit-ff8080816f3e9784016f4253f35d051a-a43-p0-root-99` | 民兵工作条例 / 43 | corrected | medium | liability / 应当参加民兵组织而拒绝参加的公民；拒绝、逃避军事训练和执行任务且经教育不改的民兵 / 接受行政处分或者行政处罚并被强制履行兵役义务 |
| 55 | `external-audit-ff8080816f3e9784016f4253f35d051a-a43-p1-root-100` | 民兵工作条例 / 43 | corrected | high | liability / 民兵 / 接受处罚 |
| 56 | `external-audit-ff8080816f3e9784016f4253f35d051a-a43-p1-root-101` | 民兵工作条例 / 43 | corrected | high | liability / 民兵 / 被依法追究刑事责任 |
| 57 | `external-audit-ff8080816f3e9784016f4253f35d051a-a44-p0-root-102` | 民兵工作条例 / 44 | corrected | medium | liability / 违反本条例规定的单位、该单位负责人 / 被给予批评或者行政处罚、被责令限期改正；单位负责人被给予行政处分 |
| 58 | `external-audit-ff8080816f3e9784016f4253f35d051a-a45-p0-root-103` | 民兵工作条例 / 45 | corrected | high | power / 中国人民解放军总参谋部 / 负责解释本条例 |
| 59 | `external-audit-ff8080816f3e9784016f4253f35d051a-a46-p0-root-104` | 民兵工作条例 / 46 | corrected | high | effect / 未标明 / 本条例自1991年1月1日起施行 |
| 60 | `external-audit-ff8080816f3e9784016f4253f35d051a-a46-p0-root-105` | 民兵工作条例 / 46 | corrected | high | effect / 未标明 / 1978年8月国防部颁布的《民兵工作条例》即行废止 |
| 61 | `external-audit-ff8080816f3e98bd016f420639130314-a1-p0-root-1` | 学校体育工作条例 / 1 | corrected | high | purpose / 未标明 / 制定本条例 |
| 62 | `external-audit-ff8080816f3e98bd016f420639130314-a2-p0-root-2` | 学校体育工作条例 / 2 | corrected | high | definition / 未标明 / 学校体育工作是指普通中小学校、农业中学、职业中学、中等专业学校、普通高等学校的体育课教学、课外体育活动、课余体育训练和体育竞赛 |
| 63 | `external-audit-ff8080816f3e98bd016f420639130314-a3-p0-root-3` | 学校体育工作条例 / 3 | corrected | high | purpose / 未标明 / 增进学生身心健康、增强学生体质 |
| 64 | `external-audit-ff8080816f3e98bd016f420639130314-a3-p0-root-4` | 学校体育工作条例 / 3 | corrected | high | purpose / 未标明 / 使学生掌握体育基本知识，培养学生体育运动能力和习惯 |
| 65 | `external-audit-ff8080816f3e98bd016f420639130314-a3-p0-root-5` | 学校体育工作条例 / 3 | corrected | high | purpose / 未标明 / 提高学生运动技术水平，为国家培养体育后备人才 |
| 66 | `external-audit-ff8080816f3e98bd016f420639130314-a3-p0-root-6` | 学校体育工作条例 / 3 | corrected | high | purpose / 未标明 / 对学生进行品德教育，增强组织纪律性，培养学生的勇敢、顽强、进取精神 |
| 67 | `external-audit-ff8080816f3e98bd016f420639130314-a4-p0-root-7` | 学校体育工作条例 / 4 | confirmed_correct | high | duty / 未标明 / 坚持普及与提高相结合、体育锻炼与安全卫生相结合的原则积极开展多种形式的强身健体活动重视继承和发扬民族传统体育注意吸取国外学校体育的有益经验积极开展体育科学研究工作 |
| 68 | `external-audit-ff8080816f3e98bd016f420639130314-a5-p0-root-8` | 学校体育工作条例 / 5 | confirmed_correct | high | duty / 未标明 / 面向全体学生积极推行国家体育锻炼标准 |
| 69 | `external-audit-ff8080816f3e98bd016f420639130314-a6-p0-root-9` | 学校体育工作条例 / 6 | corrected | medium | duty / 教育行政部门、学校、体育行政部门 / 在教育行政部门领导下由学校组织实施学校体育工作，并接受体育行政部门指导 |
| 70 | `external-audit-ff8080816f3e98bd016f420639130314-a7-p0-root-10` | 学校体育工作条例 / 7 | corrected | high | duty / 学校 / 根据教育行政部门的规定组织实施体育课教学活动 |
| 71 | `external-audit-ff8080816f3e98bd016f420639130314-a7-p1-root-11` | 学校体育工作条例 / 7 | corrected | high | duty / 普通中小学校、农业中学、职业中学、中等专业学校、普通高等学校 / 开设体育课 |
| 72 | `external-audit-ff8080816f3e98bd016f420639130314-a7-p1-root-12` | 学校体育工作条例 / 7 | corrected | high | duty / 普通高等学校 / 对三年级以上学生开设体育选修课 |
| 73 | `external-audit-ff8080816f3e98bd016f420639130314-a8-p0-root-13` | 学校体育工作条例 / 8 | corrected | high | duty / 未标明 / 遵循学生身心发展的规律 |
| 74 | `external-audit-ff8080816f3e98bd016f420639130314-a8-p0-root-14` | 学校体育工作条例 / 8 | corrected | high | duty / 未标明 / 使教学内容符合教学大纲的要求以及学生年龄、性别特点和所在地区地理、气候条件 |
| 75 | `external-audit-ff8080816f3e98bd016f420639130314-a8-p1-root-15` | 学校体育工作条例 / 8 | corrected | medium | duty / 未标明 / 使体育课的教学形式灵活多样，不断改进教学方法，改善教学条件，提高教学质量 |
| 76 | `external-audit-ff8080816f3e98bd016f420639130314-a9-p0-root-16` | 学校体育工作条例 / 9 | corrected | high | definition / 未标明 / 体育课是学生毕业、升学考试科目 |
| 77 | `external-audit-ff8080816f3e98bd016f420639130314-a9-p0-root-17` | 学校体育工作条例 / 9 | corrected | high | duty / 学生 / 持医院证明，经学校体育教研室(组)审核同意，报学校教务部门备案，并记入学生健康档案 |
| 78 | `external-audit-ff8080816f3e98bd016f420639130314-a10-p0-root-18` | 学校体育工作条例 / 10 | corrected | high | duty / 未标明 / 从实际情况出发，因地制宜，生动活泼地开展课外体育活动 |
| 79 | `external-audit-ff8080816f3e98bd016f420639130314-a10-p1-root-19` | 学校体育工作条例 / 10 | corrected | high | duty / 普通中小学校、农业中学、职业中学 / 每天安排课间操，每周安排3次以上课外体育活动，保证学生每天有1小时体育活动时间（含体育课） |
| 80 | `external-audit-ff8080816f3e98bd016f420639130314-a10-p2-root-20` | 学校体育工作条例 / 10 | corrected | high | duty / 中等专业学校、普通高等学校 / 每天组织学生开展各种课外体育活动 |
| 81 | `external-audit-ff8080816f3e98bd016f420639130314-a11-p0-root-21` | 学校体育工作条例 / 11 | corrected | high | duty / 学校 / 在学生中认真推行国家体育锻炼标准的达标活动和等级运动员制度 |
| 82 | `external-audit-ff8080816f3e98bd016f420639130314-a11-p1-root-22` | 学校体育工作条例 / 11 | corrected | high | permission / 学校 / 根据条件有计划地组织学生远足、野营和举办夏(冬)令营等多种形式的体育活动 |
| 83 | `external-audit-ff8080816f3e98bd016f420639130314-a12-p0-root-23` | 学校体育工作条例 / 12 | corrected | high | duty / 学校 / 在体育课教学和课外体育活动的基础上开展多种形式的课余体育训练，提高学生运动技术水平 |
| 84 | `external-audit-ff8080816f3e98bd016f420639130314-a12-p0-root-24` | 学校体育工作条例 / 12 | corrected | high | permission / 有条件的普通中小学校、农业中学、职业中学、中等专业学校、普通高等学校 / 开展培养优秀体育后备人才的训练 |
| 85 | `external-audit-ff8080816f3e98bd016f420639130314-a13-p0-root-25` | 学校体育工作条例 / 13 | corrected | high | duty / 学校 / 安排好文化课学习，加强思想品德教育，并注意改善他们的营养 |
| 86 | `external-audit-ff8080816f3e98bd016f420639130314-a13-p0-root-26` | 学校体育工作条例 / 13 | corrected | high | permission / 普通高等学校 / 报国家教育委员会批准，适当延长学习年限 |
| 87 | `external-audit-ff8080816f3e98bd016f420639130314-a14-p0-root-27` | 学校体育工作条例 / 14 | corrected | high | duty / 未标明 / 贯彻小型多样、单项分散、基层为主、勤俭节约的原则 |
| 88 | `external-audit-ff8080816f3e98bd016f420639130314-a14-p0-root-28` | 学校体育工作条例 / 14 | corrected | high | duty / 学校 / 每学年至少举行一次以田径项目为主的全校性运动会 |
| 89 | `external-audit-ff8080816f3e98bd016f420639130314-a15-p0-root-29` | 学校体育工作条例 / 15 | corrected | medium | duty / 未标明 / 全国中学生运动会每3年举行一次，全国大学生运动会每4年举行一次 |
| 90 | `external-audit-ff8080816f3e98bd016f420639130314-a15-p0-root-30` | 学校体育工作条例 / 15 | corrected | medium | permission / 未标明 / 提前或者延期举行全国中学生运动会或者全国大学生运动会 |
| 91 | `external-audit-ff8080816f3e98bd016f420639130314-a15-p1-root-31` | 学校体育工作条例 / 15 | corrected | high | permission / 国家教育委员会 / 安排学生参加国际学生体育竞赛 |
| 92 | `external-audit-ff8080816f3e98bd016f420639130314-a16-p0-root-32` | 学校体育工作条例 / 16 | confirmed_correct | high | duty / 未标明 / 执行国家有关的体育竞赛制度和规定树立良好的赛风 |
| 93 | `external-audit-ff8080816f3e98bd016f420639130314-a17-p0-root-33` | 学校体育工作条例 / 17 | corrected | high | duty / 体育教师 / 热爱学校体育工作，具有良好的思想品德、文化素养，掌握体育教育的理论和教学方法 |
| 94 | `external-audit-ff8080816f3e98bd016f420639130314-a18-p0-root-34` | 学校体育工作条例 / 18 | corrected | high | duty / 学校 / 在各级教育行政部门核定的教师总编制数内，按照教学计划中体育课授课时数所占比例和课余体育活动需要配备体育教师 |
| 95 | `external-audit-ff8080816f3e98bd016f420639130314-a18-p0-root-35` | 学校体育工作条例 / 18 | corrected | high | duty / 学校 / 根据学校女生数量配备一定比例的女体育教师 |
| 96 | `external-audit-ff8080816f3e98bd016f420639130314-a18-p0-root-36` | 学校体育工作条例 / 18 | corrected | high | duty / 承担培养优秀体育后备人才训练任务的学校 / 相应增加体育教师配备 |
| 97 | `external-audit-ff8080816f3e98bd016f420639130314-a19-p0-root-37` | 学校体育工作条例 / 19 | corrected | high | duty / 各级教育行政部门和学校 / 有计划地安排体育教师进修培训 |
| 98 | `external-audit-ff8080816f3e98bd016f420639130314-a19-p0-root-38` | 学校体育工作条例 / 19 | corrected | medium | duty / 未标明 / 对体育教师的职务聘任、工资待遇与其他任课教师同等对待 |
| 99 | `external-audit-ff8080816f3e98bd016f420639130314-a19-p0-root-39` | 学校体育工作条例 / 19 | corrected | high | duty / 有关部门 / 按照国家有关规定妥善解决体育教师的工作服装和粮食定量 |
| 100 | `external-audit-ff8080816f3e98bd016f420639130314-a19-p1-root-40` | 学校体育工作条例 / 19 | corrected | medium | duty / 未标明 / 计算体育教师组织课间操(早操)、课外体育活动和课余训练、体育竞赛的工作量 |

## 五、需工程拆分清单

- 《民兵工作条例》第23条：总参谋部编印/配发，与省军区、军分区、县人民武装部购置/调整。
- 《民兵工作条例》第28条：按管辖范围分级批准，与跨军区/调出民兵系统由总参谋部批准。
- 《民兵工作条例》第34—37条：提出方案/申请、批准、备案应按主体和动作拆分。
- 《民兵工作条例》第38条第二款后句：司令部拟制计划与后勤部管理监督财务应拆分。
- 《民兵工作条例》第41条第二款：财政部、总参谋部监督与审计机关审计应拆分。
- 《民兵工作条例》第43—44条：不同责任主体、不同触发行为及不同责任类型应拆分。
- 《学校体育工作条例》第6条：教育行政部门领导、学校组织实施、体育行政部门指导宜按角色拆分。
- 《学校体育工作条例》第15条：全国中学生运动会每3年一次与全国大学生运动会每4年一次应拆分。

## 六、置信度说明

- `high`：条文主体、动作、条件或期间可直接从原文确定。
- `medium`：主要用于多主体/多动作复合规范、被动审批句的主体归属或省略主体的边界；实体含义可确定，但 schema 承载方式宜统一。
- 本片无 `needs_legal_review`、无 `low`。
