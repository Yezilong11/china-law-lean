# c152-micro-06 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：[c152-micro-06.jsonl](<../slices-compact/c152-micro-06.jsonl>)，共 **5** 个规范实例，norm_id 唯一、无缺漏。
- 对应文档：《中华人民共和国香港基本法》（normalized 版本 `2026-12-10`），条款为第93—96条；原文见 [external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。
- 语义基线：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。使用 Python 按 5 个 norm_id 过滤库存，并仅加载目标 normalized 文档、读取第90—98条上下文；未将大 JSON 整体输出。
- 交叉材料：[major-defects.md](<../../../legal-experts/major-defects.md>) 与 [skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)。前者的直接个案不涉及本片，沿用其“真实主体＋完整动作＋触发条件＋阶段＋例外”的粒度；后者所列香港基本法误隔离碎片均为第159—160条附件事项，不涉及本片第93—96条。
- 官方法源：[国家法律法规数据库](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131)。本轮以 normalized 所载官方文本为准。

## 2. 结论汇总

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 5 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度分布：high=5，medium=0，low=0。

### 关键发现

1. **模态错误**：第93条第1款应为 `right`，第93条第2款应为 `duty`，第94—96条均为宪法层面的 `power`，不能保留 `other` 或 `definition`。
2. **主体错误**：第93条两款的“法人”均错误；第94、96条不能仅标泛称“政府”；第95条主体是“香港特别行政区”，不是作为协作对象的“司法机关”。
3. **动作与条件污染**：5 条 conditions 均为整句自指；其中 4 条 action_key 含条号，第93条第2款原 action_key 无条号但需补足支付动作。已清除条号，并把真正的人员资格、受益范围、中央人民政府协助或授权前提从整句中分离。
4. **阶段**：第93条第2款为退休金等款项的支付履行，改为 `execution`；其余四条为权利保障或高层次权限配置，保留 `general`。
5. **继承、引文与表格**：5 条均无规范实例继承，原引文全部与 normalized 连续原文、inventory span 及 quote_sha256 一致，均为 `region=main`、`table={}`；无需改写引文或表格。
6. **拆分、合并与拒绝**：5 条均为有效规范，不拒绝；同句列举或复合内容可由单条完整承载，不拆；第93条两款及第95、96条主体和对象不同，不合并。

## 3. 逐条判断

以下 norm_id 省略共同前缀 `external-audit-2c909fdd678bf17901678bf5c6680131-`；完整机器可读结果见 [c152-micro-06.jsonl](<c152-micro-06.jsonl>)。

| # | norm_id 后缀 | verdict | 模态 / 主体 / 阶段 | 核心处理 |
|---:|---|---|---|---|
| 1 | `a93-p0-root-225` | corrected | right / 法官和其他司法人员 / general | 确认成立前在港司法人员的留用、年资和待遇保障；条件仅保留人员资格。 |
| 2 | `a93-p1-root-226` | corrected | duty / 香港特别行政区政府 / execution | 将误标定义改为退休金等款项支付义务；保留受益范围、国籍/居住地不限及不低于原标准。 |
| 3 | `a94-p0-root-227` | corrected | power / 香港特别行政区政府 / general | 律师工作、执业规定权；“可参照”是可选方式，不是强制条件。 |
| 4 | `a95-p0-root-228` | corrected | power / 香港特别行政区 / general | 国内司法联系与协助权；其他地区司法机关是协作对象。 |
| 5 | `a96-p0-root-229` | corrected | power / 香港特别行政区政府 / general | 对外司法互助安排权；中央人民政府协助或授权为或择一前提。 |

### 3.1 `a93-p0-root-225`：第93条第1款

- **modality**：`other` → `right`。本条确认受保护司法人员的留用资格及年资、待遇连续性保障。
- **actor_role**：`法人` → `法官和其他司法人员`。
- **action_key/action_text**：删除“第九十三条”条号；完整保留留用、年资保留以及薪金、津贴、福利待遇和服务条件不低于原来的标准。
- **stage**：保留 `general`，属于人员保障的一般权利规则。
- **conditions**：仅保留 `香港特别行政区成立前在香港任职`；原整句自指条件删除。
- **exceptions**：`[]`，无但书例外。
- **time_scope**：`""`。“成立前”限定人员资格，不是本规范的存续期间。
- **inherited_from**：`[]`，无明文或必要的规范继承。
- **table/quote**：`table={}`、`region=main`；span 0—68 与 normalized 和 quote_sha256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：三项保障共享同一保护主体、权利模态和阶段，单条可完整承载，不拆；不与第2款支付义务合并；拒绝=否。

### 3.2 `a93-p1-root-226`：第93条第2款

- **modality**：`definition` → `duty`。本条不是定义，而是政府支付退休金、酬金、津贴和福利费的义务；库存 definitions 误收本款，需工程层另行修正。
- **actor_role**：`法人` → `香港特别行政区政府`。
- **action_key/action_text**：原 action_key 无条号，但需补足为完整支付动作“按不低于原来的标准，向他们或其家属支付应得的退休金、酬金、津贴和福利费”。
- **stage**：`general` → `execution`，体现款项支付履行。
- **conditions**：保留“退休或符合规定离职的法官和其他司法人员，包括香港特别行政区成立前已退休或离职者”和“不论其所属国籍或居住地点”；删除整句自指。
- **exceptions**：`[]`，无例外。
- **time_scope**：`""`。“成立前已退休或离职者”是受益人类别扩展，不是支付期间。
- **inherited_from**：`[]`。本款主体、动作均独立，不需要继承第1款。
- **table/quote**：`table={}`、`region=main`；span 69—168 与 normalized 和 quote_sha256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：四类款项是同一支付义务的项目清单，不拆；不与第1款留用保障合并；拒绝=否。

### 3.3 `a94-p0-root-227`：第94条

- **modality**：`other` → `power`，配置律师工作、执业事项的规范制定权。
- **actor_role**：`政府` → `香港特别行政区政府`；律师是规制对象。
- **action_key/action_text**：删除条号，完整保留“参照原在香港实行的办法，作出有关当地和外来的律师在香港特别行政区工作和执业的规定”。
- **stage**：保留 `general`，属于高层次权限配置，不是具体个案决定程序。
- **conditions**：`[]`。“可参照”是可选行为方式，已保留在动作中，不能设为强制前提。
- **exceptions**：`[]`；**time_scope**：`""`。
- **inherited_from**：`[]`。原在香港实行的办法不是本库规范实例。
- **table/quote**：`table={}`、`region=main`；span 0—57 与 normalized 和 quote_sha256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：当地律师与外来律师是同一权限的对象范围，不拆；不与其他条合并；拒绝=否。

### 3.4 `a95-p0-root-228`：第95条

- **modality**：`other` → `power`，配置与全国其他地区司法机关进行司法联系和相互提供协助的权限。
- **actor_role**：`司法机关` → `香港特别行政区`；全国其他地区的司法机关是协作对象。
- **action_key/action_text**：删除条号，完整保留“通过协商依法与全国其他地区的司法机关进行司法方面的联系和相互提供协助”。
- **stage**：保留 `general`，属于司法合作权限框架。
- **conditions**：`[]`。“通过协商依法”是行使方式，已完整写入动作，不再整句自指。
- **exceptions**：`[]`；**time_scope**：`""`。
- **inherited_from**：`[]`。
- **table/quote**：`table={}`、`region=main`；span 0—49 与 normalized 和 quote_sha256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：司法联系与相互提供协助共享主体、模态和框架，不拆；不得与第96条对外司法互助安排合并；拒绝=否。

### 3.5 `a96-p0-root-229`：第96条

- **modality**：`other` → `power`，配置对外司法互助安排权。
- **actor_role**：`政府` → `香港特别行政区政府`；外国是安排对象，中央人民政府是前提条件主体。
- **action_key/action_text**：删除条号，完整保留“与外国就司法互助关系作出适当安排”。
- **stage**：保留 `general`，属于权限框架而非具体安排程序。
- **conditions**：仅保留 `在中央人民政府协助或授权下`。协助或授权是或择一前提，不是例外。
- **exceptions**：`[]`；**time_scope**：`""`。
- **inherited_from**：`[]`。
- **table/quote**：`table={}`、`region=main`；span 0—47 与 normalized 和 quote_sha256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：协助与授权是同一安排权的替代前提，不拆；不得与第95条国内司法联系合并；拒绝=否。

## 4. 需工程修复清单

1. 应用 5 条 `corrected_template` 与 `corrected_applicability`，重点修复模态、主体、条号残片和整句自指条件。
2. 将第93条第2款从 definitions 误收状态中纠正为支付义务；该清理超出本任务写入范围，未直接修改 inventory。
3. 无需修改 quote、span、table 或 inherited_from；5 条原引文及表格元数据均通过机械校验。

## 5. 需仲裁清单

无。5 条规范内容、主体、模态及适用前提均可由 normalized 原文确定，置信度均为 high。

## 6. 保护性校验

- 输出 JSONL 共 **5 行**，norm_id 与输入 5/5 一致、顺序一致且无重复。
- 5 条 corrected 均含完整 `corrected_template` 与 `corrected_applicability`；`corrected_quote` 均为 `null`；`corrected_inherited_from` 均为 `[]`。
- 原 quote 5/5 与 normalized 连续原文、inventory span 和 quote_sha256 一致；5/5 为 `region=main`、`table={}`。
- 仅写入本报告与 [c152-micro-06.jsonl](<c152-micro-06.jsonl>)；未修改 inventory、黄金集、源码或 normalized 原文。
