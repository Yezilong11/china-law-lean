# c151-micro-14 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c151-micro-14.jsonl](<../slices-compact/c151-micro-14.jsonl>) 全部 **5** 个实例，顺序与输入一致，均属《中华人民共和国香港特别行政区基本法》第48条第（九）至（十三）项。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。按任务要求使用 Python `mmap` 定位后仅对5个 `norm_id` 命中的规范对象作分块 `JSONDecoder.raw_decode`，未整读约38 MB的库存 JSON；5/5唯一命中。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。使用 Python 按 `number=48` 定位并仅提取第48条对象，未整读 normalized 文档。
- 机械核验：5/5 compact 字段与 inventory 对应字段一致；5/5原 quote 均为 normalized 第48条的连续原文，且与 inventory span、`quote_sha256` 一致；5/5均为 `region=main`、`table={}`。
- 继承核验：5条均应继承同条职权主干 `external-audit-2c909fdd678bf17901678bf5c6680131-a48-p0-root-104`；Python按ID确认该目标存在，span 为0–24。该主干的独立复核见 [c151-micro-11.jsonl](<c151-micro-11.jsonl>) 与 [c151-micro-11.md](<c151-micro-11.md>)。
- 官方法源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL取自 normalized 元数据 `source.detail_url`；本轮以仓内 `version=2026-12-10` 文本为复核基准。
- 判定口径：第48条引言明确主体为“香港特别行政区行政长官”，并配置“职权”，故五项均为 `power`，不是 `other` 或以“政府”为主体的执行义务。一般外事、请愿申诉处理用 `general`；批准、作证决定、赦免或减轻刑罚用 `decision`。条号、项号不进入动作；整句自指及“下列”占位不作条件；明示权限边界或判断标准进入 conditions。

## 二、总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=5，medium=0，low=0。5条均给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`；原引文全部准确，`corrected_quote` 均为 `null`。

修正后模态均为 `power`；主体均为“香港特别行政区行政长官”；阶段为 `general=2`、`decision=3`。

### 关键发现

1. **主体错绑政府**：五项均是行政长官职权，不是香港特别行政区政府职权；第（九）项中的“香港特别行政区政府”只是代表对象。
2. **模态过泛**：五项应由 `other` 改为 `power`；第（十一）项虽含“决定”，但整体是决定权配置，不应标为 `procedure`。
3. **阶段误继承执行**：批准动议、决定是否作证、赦免或减轻刑罚均属决定阶段；外事处理和请愿申诉处理为一般职权。
4. **条件残片**：第（九）项应提取“中央授权”权限边界；第（十一）项应提取“根据安全和重大公共利益的考虑”判断标准；第（十三）项的“下列”应删除。
5. **继承遗漏**：五项均遗漏第48条职权主干 root-104，应补入 `corrected_inherited_from`。
6. **引文与表格无缺陷**：5/5 quote、span、SHA-256通过核验；5/5非表格，`table={}` 保持。

## 三、逐条裁定

下表 norm_id 省略共同前缀 `external-audit-2c909fdd678bf17901678bf5c6680131-`；完整字段见 [c151-micro-14.jsonl](<c151-micro-14.jsonl>)。

| # | norm_id 后缀 | verdict | modality | actor_role | stage | conditions | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|
| 1 | `a48-p10-九-115` | corrected | power | 香港特别行政区行政长官 | general | 中央授权 | root-104 | high |
| 2 | `a48-p11-十-116` | corrected | power | 香港特别行政区行政长官 | decision | 无 | root-104 | high |
| 3 | `a48-p12-十一-117` | corrected | power | 香港特别行政区行政长官 | decision | 根据安全和重大公共利益的考虑 | root-104 | high |
| 4 | `a48-p13-十二-118` | corrected | power | 香港特别行政区行政长官 | decision | 无 | root-104 | high |
| 5 | `a48-p14-十三-119` | corrected | power | 香港特别行政区行政长官 | general | 无 | root-104 | high |

### 3.1 `a48-p10-九-115`：代表特区政府处理授权事务

> （九）代表香港特别行政区政府处理中央授权的对外事务和其他事务；

- **modality/actor**：改为 `power`；主体为香港特别行政区行政长官。“香港特别行政区政府”是代表对象，不是本项权力主体。
- **action**：删除项号；`action_key="代表香港特别行政区政府处理对外事务和其他事务"`；`action_text` 保留完整“中央授权”限定。
- **stage/conditions/exceptions/time_scope**：`stage=general`；`conditions=[{"text":"中央授权","polarity":"positive",...}]`；`exceptions=[]`；`time_scope=""`；`priority=""`。
- **inherited_from**：`[root-104]`，承接第48条职权主干。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 292–323及 SHA-256一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：对外事务和其他事务共享同一代表主体、处理动作和授权条件，不拆；不与其他项合并；拒绝=否。

### 3.2 `a48-p11-十-116`：批准财政收支动议

> （十）批准向立法会提出有关财政收入或支出的动议；

- **modality/actor**：改为 `power`；主体为香港特别行政区行政长官。立法会是动议提出程序的对象机关。
- **action**：删除项号，`action_key="批准向立法会提出有关财政收入或支出的动议"`，完整保留财政收支范围。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；`conditions=[]`；`exceptions=[]`；`time_scope=""`；`priority=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 324–348及 SHA-256一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：单一批准权力，不拆、不合并、不拒绝。

### 3.3 `a48-p12-十一-117`：决定有关人员是否作证和提供证据

> （十一）根据安全和重大公共利益的考虑，决定政府官员或其他负责政府公务的人员是否向立法会或其属下的委员会作证和提供证据；

- **modality/actor**：改为 `power`，不是 `procedure`；主体为香港特别行政区行政长官。政府官员或其他负责政府公务的人员是决定对象，立法会及其委员会是作证程序对象。
- **action**：删除项号及判断标准，`action_key="决定政府官员或其他负责政府公务的人员是否向立法会或其属下的委员会作证和提供证据"`。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；`conditions=[{"text":"根据安全和重大公共利益的考虑","polarity":"positive",...}]`；`exceptions=[]`；`time_scope=""`；`priority=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 349–408及 SHA-256一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：是否作证和是否提供证据由同一决定覆盖，多个对象和受理机关不构成独立规范，不拆、不合并、不拒绝。

### 3.4 `a48-p13-十二-118`：赦免或减轻刑罚

> （十二）赦免或减轻刑事罪犯的刑罚；

- **modality/actor**：改为 `power`；主体为香港特别行政区行政长官，刑事罪犯是职权作用对象。
- **action**：删除项号，`action_key="赦免或减轻刑事罪犯的刑罚"`。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；`conditions=[]`；`exceptions=[]`；`time_scope=""`；`priority=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 409–426及 SHA-256一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：赦免与减轻刑罚是同一主体、同一对象上的择一职权，以“或”完整承载，不拆、不合并、不拒绝。

### 3.5 `a48-p14-十三-119`：处理请愿、申诉

> （十三）处理请愿、申诉事项。

- **modality/actor**：改为 `power`；主体为香港特别行政区行政长官。
- **action**：删除项号，`action_key="处理请愿、申诉事项"`。
- **stage/conditions/exceptions/time_scope**：`stage=general`；原条件“下列”只是清单占位，清空为 `conditions=[]`；`exceptions=[]`；`time_scope=""`；`priority=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 427–441及 SHA-256一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：请愿与申诉共享同一处理主体和动作，不拆、不合并、不拒绝。

## 四、拆分、合并与拒绝决定

| norm_id 后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a48-p10-九-115` | 否 | 否 | 否 | 对外事务和其他事务共享代表主体、处理动作及授权条件。 |
| `a48-p11-十-116` | 否 | 否 | 否 | 单一财政收支动议批准权。 |
| `a48-p12-十一-117` | 否 | 否 | 否 | 同一决定覆盖作证和提供证据，多对象不构成多规范。 |
| `a48-p13-十二-118` | 否 | 否 | 否 | 赦免与减轻刑罚为择一职权。 |
| `a48-p14-十三-119` | 否 | 否 | 否 | 请愿与申诉为同一处理职权的对象。 |

- **拒绝0条**：五项均有独立规范内容。
- **跨条合并0组**：五项权力内容不同，不能合并。
- **新增拆分0处**：各项内部并列或择一内容可由单条完整承载。

## 五、需工程修复清单

1. 将五项 modality 从 `other` 改为 `power`，actor_role 从“政府”改为“香港特别行政区行政长官”。
2. 将第（十一）项从 `procedure` 改为 `power`，保留决定权语义。
3. 删除五项 `action_key` 中的项号；第（九）、（十一）项把明示权限边界/判断标准移入 conditions。
4. 将第（十）至（十二）项 stage 从 `execution` 改为 `decision`；第（九）、（十三）项设为 `general`。
5. 删除第（十三）项条件“下列”；五项均不设 exceptions、time_scope、priority。
6. 为五项补入 `corrected_inherited_from=[external-audit-2c909fdd678bf17901678bf5c6680131-a48-p0-root-104]`。
7. 保留原 quote、span、`region=main` 和 `table={}`；不要因模板动作去编号而改动原文引文。

## 六、需仲裁清单与限制

- **需法律仲裁：0条。** 五项主体、权力模态、对象和阶段可由第48条引言及各项文本确定。
- **建模口径提示：1处。** 第（九）项“中央授权”同时保留在 action_text 并结构化为 condition，以避免权限边界丢失；如汇总层规定条件不得与动作文字重复，可仅保留 condition，但不得删除授权限定。
- 本片仅复核分配的5个实例，不推断全库缺陷率，也不对第48条其他职权项作裁决。
- 本轮只写本报告与 [c151-micro-14.jsonl](<c151-micro-14.jsonl>)；未修改 inventory、normalized、黄金集、源码或 Lean 文件。

## 七、保护性校验

- JSONL共5行，norm_id与输入5/5一致、顺序一致且无重复。
- 每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 5条 `verdict=corrected`，均含完整修正模板和适用字段；`corrected_quote` 均为 `null`。
- 所有非空继承目标均为 root-104，目标存在且无自继承。
- 所有条件 scope 使用 inventory 已核验的 span key；5条原 quote 的 SHA-256 均与 inventory 顶层 `quote_sha256` 一致。
