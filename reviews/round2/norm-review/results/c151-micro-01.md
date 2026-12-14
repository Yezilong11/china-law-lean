# c151-micro-01 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c151-micro-01.jsonl](<../slices-compact/c151-micro-01.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第22条第3、4款及第23条。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)（`schema_version=3`）。使用 Python 流式 JSON 解析器按 `norm_id` 逐个解码 `documents[].norms[]` 对象，未整读大 JSON；5/5 ID 唯一命中。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。同样以流式方式只提取第22、23条，未整读文件。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 与 normalized 元数据 `source.detail_url` 一致；本轮以仓内 `version=2026-12-10` 的 normalized 文本为复核基准。
- 机械核验：5/5 compact 记录的模态、主体、动作、阶段、条件、例外、时间、继承和 table 与 inventory 对应字段一致；5/5 原 `quote` 均为 normalized 对应条文的连续原文；5/5 `quote_sha256` 复算一致。全部 `region=main`、`table={}`。
- 复核口径：区分“义务主体—义务内容—禁止对象”，不把禁止内容误作直接行为主体；条件删除整句自指与重复主体；同句不同主体、不同动作且不能无损合并时拆分。

## 二、结论汇总

| 项目 | 结果 |
|---|---:|
| 输入实例 | 5 |
| `confirmed_correct` | 0 |
| `corrected` | 5 |
| `rejected` | 0 |
| `needs_legal_review` | 0 |
| 置信度 `high` | 5 |
| 拆分新增建议实例 | 1（置于 root-50 的 `additional_norms`） |

修正后模态：`duty=4`、`permission=1`；阶段：`general=4`、`decision=1`。5 行均包含要求的九个字段；所有主实例 `corrected_quote=null`，因为原引文本身准确，无需改写。

| root | 条/款 | 判定 | 修正后模态 | 修正后主体 | 修正后阶段 | 继承 | 置信度 |
|---:|---|---|---|---|---|---|---|
| 50 | 22/3 | corrected；拆分 | duty | 中国其他地区的人 | general | 无 | high |
| 51 | 22/4 | corrected | permission | 香港特别行政区 | decision | 无 | high |
| 52 | 23 | corrected | duty | 香港特别行政区 | general | 无 | high |
| 53 | 23 | corrected | duty | 香港特别行政区 | general | root-52 | high |
| 54 | 23 | corrected | duty | 香港特别行政区 | general | root-52 | high |

## 三、逐条复核

### 1. root-50：第22条第3款入境批准与定居人数确定应拆分

原文：

> 中国其他地区的人进入香港特别行政区须办理批准手续，其中进入香港特别行政区定居的人数由中央人民政府主管部门征求香港特别行政区政府的意见后确定。

字段判断：

- **modality**：第一分句是强制性入境批准义务，`duty` 正确。
- **actor_role**：由泛称“人员”改为“中国其他地区的人”。
- **action/stage**：主例只保留“办理批准手续”，阶段 `general` 合理。
- **conditions**：保留“进入香港特别行政区”，删除重复主体“中国其他地区的人”。
- **exceptions/time_scope**：无但书或独立期间，均为空。
- **inherited_from**：主例无前款依赖，`[]`。
- **table/quote**：非表格，`table={}`；原 quote 与 normalized 第22条第3款逐字一致，`corrected_quote=null`。
- **拆分决定**：原 action 把两个不同主体、两个不同动作拼成一个规范，不能无损表达。主例承载入境批准义务；第二项以 `additional_norms[0]` 建议新增 `...-root-50-split1`，主体为“中央人民政府主管部门”，动作为“征求香港特别行政区政府的意见后确定进入香港特别行政区定居的人数”，模态为 `duty`，阶段 `general`，继承 root-50。第二项引文取连续原文“其中……确定。”，对应 span 186–231，并复算 `quote_sha256`。

### 2. root-51：第22条第4款是香港特别行政区的机构设置许可

原文：

> 香港特别行政区可在北京设立办事机构。

字段判断：

- **modality**：“可”赋予选择空间，由 `other` 改为 `permission`。
- **actor_role**：由待设的“机构”改为“香港特别行政区”。
- **action**：由整句自指改为“在北京设立办事机构”；“在北京”是行动地点，保留在动作中。
- **stage**：设立办事机构属于机构设置决定，由 `general` 改为 `decision`。
- **conditions**：删除整句自指条件，改为 `[]`。
- **exceptions/time_scope/inherited_from**：均为空。
- **table/quote**：`table={}`；原 quote 准确，`corrected_quote=null`。

### 3. root-52：第23条第一项是香港特别行政区的立法义务

字段判断：

- **modality**：由 `prohibition` 改为 `duty`。条文主干是“香港特别行政区**应自行立法禁止**”，直接义务是完成立法，不是对未标明主体直接下达禁止。
- **actor_role**：由“未标明”改为“香港特别行政区”。
- **action**：补足“自行立法禁止任何叛国、分裂国家、煽动叛乱、颠覆中央人民政府及窃取国家机密的行为”。所列行为是立法禁止的内容，不是本条义务主体。
- **stage**：保留 `general`；这是持续性宪法立法职责，不是个案决定阶段。
- **conditions/exceptions/time_scope**：均为空。
- **inherited_from**：本项是系列义务首项，`[]`。
- **table/quote**：`table={}`；原 quote 是第23条完整原文，准确，`corrected_quote=null`。

### 4. root-53：第23条第二项仍以香港特别行政区为义务主体

- **modality/actor_role**：由 `prohibition/国家` 改为 `duty/香港特别行政区`。“外国的政治性组织或团体”是被禁止进行政治活动的对象，不是基本法本条的立法义务主体。
- **action**：补足“自行立法禁止外国的政治性组织或团体在香港特别行政区进行政治活动”。
- **stage**：保留 `general`。
- **conditions/exceptions/time_scope**：均为空。
- **inherited_from**：第二项与第一项共享句首“香港特别行政区应自行立法”的主语和模态，继承 root-52。
- **table/quote**：`table={}`；原 quote 准确，`corrected_quote=null`。

### 5. root-54：第23条第三项仍以香港特别行政区为义务主体

- **modality/actor_role**：由 `prohibition/组织` 改为 `duty/香港特别行政区`。香港及外国政治性组织、团体是被禁止建立联系的主体，不是基本法本条的立法义务主体。
- **action**：补足“自行立法禁止香港特别行政区的政治性组织或团体与外国的政治性组织或团体建立联系”。
- **stage**：保留 `general`。
- **conditions/exceptions/time_scope**：均为空。
- **inherited_from**：继承 root-52 的共同立法义务语境。
- **table/quote**：`table={}`；原 quote 准确，`corrected_quote=null`。

## 四、拆分、合并与拒绝决定

1. **拆分 1 组**：root-50 拆为“入境批准手续”和“征求特区政府意见后确定定居人数”两个规范；第二项只作为建议实例写入 `additional_norms`，不修改 inventory。
2. **保留既有拆分**：root-52、53、54 分别承载三类不同禁止内容的立法义务。虽然主体和模态相同，但禁止对象不同，不能合并为一条无差别动作。
3. **不拆分**：root-51 只有一个许可动作，无需拆分。
4. **合并 0 组**：没有跨条重复实例需要合并。
5. **拒绝 0 条**：5 条均有独立规范内容；不存在纯标题、纯日期或完全重复碎片。

## 五、引文、表格与继承核验

- 5/5 原引文均为 normalized 对应条文的连续原文，故主实例 `corrected_quote` 均为 `null`。
- root-50 的建议拆分实例使用第二分句连续原文，span 为 186–231；其引文哈希已重新计算。
- 5/5 主实例及建议拆分实例均为 `region=main`、`table={}`，无表格行或附件继承问题。
- 明确继承只有两条：root-53、root-54 ← root-52；建议的 root-50-split1 ← root-50。未发现错误跨句继承。

## 六、输出与边界

- JSONL：[c151-micro-01.jsonl](<c151-micro-01.jsonl>)
- 本报告：[c151-micro-01.md](<c151-micro-01.md>)
- 本轮只写上述两个复核结果文件；未修改 inventory、normalized、黄金集、源码或 Lean 文件。
