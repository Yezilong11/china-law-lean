# c151-micro-10 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c151-micro-10.jsonl](<../slices-compact/c151-micro-10.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第43条两款、第44条及第45条两款。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)（`schema_version=3`）。使用 Python 以 64 KiB 分块流式扫描，仅按5个 `norm_id` 命中的规范对象执行对象级 `raw_decode`，未整读约38 MB的库存 JSON；**5/5唯一命中**。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。同样以 Python 流式按 `number=43/44/45` 提取条文对象，只读取第43—45条，未整读 normalized 文档。
- 机械核验：5/5 compact 的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from 与 inventory 对应字段一致；5/5 原 quote 均为 normalized 对应条文的连续原文，并与 inventory span、顶层 `quote_sha256` 一致；5/5 均为 `region=main`、`table={}`。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 与 normalized 元数据 `source.detail_url` 一致；本轮以仓内 `version=2026-12-10` 的 normalized 文本为复核基准，未导入外部后续变化。
- 判定口径：宪法地位和任职资格用 `definition`；宪法负责义务用 `duty`；产生与任命用 `procedure`；规定原则和目标用 `purpose`。条号不进入动作，整句自指不作为条件；资格要件、程序依据、目标条件分别归位；无明示前款依赖时不虚构继承。

## 二、总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=3，medium=2，low=0。5条均给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`；原引文全部准确，`corrected_quote` 均为 `null`。

### 关键发现

1. **宪法地位误标**：第43条第1款“首长／代表”地位应由 `other` 改为 `definition`，主体落到香港特别行政区行政长官。
2. **负责义务误标**：第43条第2款是行政长官的宪法负责义务，应由 `procedure/政府` 改为 `duty/香港特别行政区行政长官`。
3. **资格定义未结构化**：第44条应由 `other/公民` 改为 `definition/香港特别行政区行政长官`，四项累积资格分列；时间范围由“二十年”改为“连续满二十年”。
4. **产生任命程序泛化**：第45条第1款应由 `other/政府` 改为 `procedure`，恢复本地产生与中央任命两个环节的复合主体。
5. **目标条款误标**：第45条第2款应由 `other` 改为 `purpose`，把实际情况、循序渐进原则放入条件，把普选目标放入 consequence，并继承 root-98。
6. **引文与表格无缺陷**：5/5 quote、span、SHA-256 均通过核验；5/5 非表格，`table={}` 保持。

## 三、逐条裁定

下表 norm_id 省略共同前缀 `external-audit-2c909fdd678bf17901678bf5c6680131-`；完整字段见 [c151-micro-10.jsonl](<c151-micro-10.jsonl>)。

| # | norm_id 后缀 | verdict | modality | actor_role | stage | time_scope | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|
| 1 | `a43-p0-root-95` | corrected | definition | 香港特别行政区行政长官 | general | 空 | 无 | high |
| 2 | `a43-p1-root-96` | corrected | duty | 香港特别行政区行政长官 | general | 空 | 无 | high |
| 3 | `a44-p0-root-97` | corrected | definition | 香港特别行政区行政长官 | general | 连续满二十年 | 无 | high |
| 4 | `a45-p0-root-98` | corrected | procedure | 香港特别行政区、中央人民政府 | general | 空 | 无 | medium |
| 5 | `a45-p1-root-99` | corrected | purpose | 未标明 | general | 最终 | root-98 | medium |

### 3.1 `a43-p0-root-95`：第43条第1款首长与代表地位

> 第四十三条　香港特别行政区行政长官是香港特别行政区的首长，代表香港特别行政区。

- **modality/actor**：改为 `definition`；主体是香港特别行政区行政长官，不是“未标明”。
- **action**：删除“第四十三条”，保留“首长”地位与“代表香港特别行政区”两项完整内容。
- **stage/conditions/exceptions/time_scope**：`stage=general`；定义内容进入 action，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本款独立界定地位，不依赖同条第二款负责义务。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 0–39 及 SHA-256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：首长地位与代表职能共同构成同一宪法地位界定，不拆；不与负责义务或任职资格合并；拒绝=否。

### 3.2 `a43-p1-root-96`：第43条第2款宪法负责义务

> 香港特别行政区行政长官依照本法的规定对中央人民政府和香港特别行政区负责。

- **modality/actor**：改为 `duty`；主体为香港特别行政区行政长官，不是泛称“政府”。
- **action**：保留“依照本法的规定对中央人民政府和香港特别行政区负责”，无条号残片。
- **stage/conditions/exceptions/time_scope**：`stage=general`；条件只保留“依照本法的规定”；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本款主体和动作完整，无需继承地位定义 root-95。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 40–76 及 SHA-256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：两个负责对象共享同一义务主体与负责动作，不拆；不与 root-95 或第44条资格合并；拒绝=否。

### 3.3 `a44-p0-root-97`：第44条任职资格

> 第四十四条　香港特别行政区行政长官由年满四十周岁，在香港通常居住连续满二十年并在外国无居留权的香港特别行政区永久性居民中的中国公民担任。

- **modality/actor**：改为 `definition`；主体为受资格规则约束的香港特别行政区行政长官，不是泛称“公民”。
- **action**：`action_key` 为“担任香港特别行政区行政长官”；`action_text` 保留完整资格句。
- **conditions**：分列“年满四十周岁”“在香港通常居住连续满二十年”“在外国无居留权”“是香港特别行政区永久性居民中的中国公民”四项累积要件。
- **exceptions/time_scope**：无外国居留权是否定性资格要件，不是例外，`exceptions=[]`；年龄门槛不进入 `time_scope`，期间修正为“连续满二十年”；`stage=general`。
- **inherited_from**：`[]`。本条没有明示前款依赖。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 0–68 及 SHA-256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：四项要件共同界定同一任职资格，不拆；不与第43条地位/负责义务或第45条产生任命程序合并；拒绝=否。

### 3.4 `a45-p0-root-98`：第45条第1款产生与任命

> 第四十五条　香港特别行政区行政长官在当地通过选举或协商产生，由中央人民政府任命。

- **modality/actor**：改为 `procedure`；主体由过泛的“政府”改为“香港特别行政区、中央人民政府”，对应本地产生和中央任命两个环节。
- **action**：删除条号并补足对象，完整保留“在当地通过选举或协商产生”和“由中央人民政府任命”。
- **stage/conditions/exceptions/time_scope**：`stage=general`；地点与产生方式已进入动作，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本款是第45条程序主干。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 0–40 及 SHA-256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：两个环节主体、动作不同，工程层宜拆为两例；受本轮一行一ID、不新增规范ID约束，本行以复合 `procedure` 完整承载，故 confidence=medium。不与 root-99 的目标原则合并；拒绝=否。

### 3.5 `a45-p1-root-99`：第45条第2款产生办法原则与普选目标

> 行政长官的产生办法根据香港特别行政区的实际情况和循序渐进的原则而规定，最终达至由一个有广泛代表性的提名委员会按民主程序提名后普选产生的目标。

- **modality/actor**：改为 `purpose`；条文未明示具体行为人，actor 保留“未标明”，不虚构成政府单主体义务。
- **action/consequence**：`action_key` 为“规定行政长官的产生办法”；`action_text` 保留全句；consequence 完整承载广泛代表性提名委员会、民主程序提名后普选的目标。
- **conditions/time_scope**：条件仅保留“根据香港特别行政区的实际情况”和“循序渐进”；`time_scope="最终"` 表示目标终点而非固定期限；`stage=general`；`exceptions=[]`；`priority=""`。
- **inherited_from**：`[root-98]`，承接同条产生任命程序语境。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 41–111 及 SHA-256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：规定原则与最终目标可由工程层后续拆分；本行以 `purpose+conditions+consequence` 无损承载，不新增ID。不得与 root-98 合并，因为目标原则不是产生任命动作；拒绝=否。medium 反映 purpose 映射、复合句粒度及“最终”的时间字段口径。

## 四、拆分、合并与拒绝决定

| norm_id 后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a43-p0-root-95` | 否 | 否 | 否 | 首长地位与代表职能共同构成宪法地位定义。 |
| `a43-p1-root-96` | 否 | 否 | 否 | 两个负责对象共享同一义务主体和动作。 |
| `a44-p0-root-97` | 否 | 否 | 否 | 四项资格要件共同界定任职资格。 |
| `a45-p0-root-98` | 工程层可拆，本轮不拆 | 否 | 否 | 本地产生与中央任命以复合 procedure 承载，不新增ID。 |
| `a45-p1-root-99` | 工程层可拆，本轮不拆 | 否 | 否 | 规定原则与普选目标以 purpose+consequence 承载。 |

- **拒绝0条**：5条均有独立规范内容，不是纯标题、纯日期或重复噪声。
- **跨条合并0组**：地位、负责义务、任职资格、产生任命程序、目标原则分属不同规范层，不能合并。
- **拆分建议2处**：root-98 的产生/任命、root-99 的规定原则/目标均为工程粒度问题；本轮不新增规范ID。

## 五、需工程修复清单

1. 将 root-95、root-97 的 modality 从 `other` 改为 `definition`，并分别恢复主体“香港特别行政区行政长官”。
2. 将 root-96 从 `procedure/政府` 改为 `duty/香港特别行政区行政长官`，条件只保留“依照本法的规定”。
3. 将 root-97 的四项资格结构化，删除整句自指条件，time_scope 改为“连续满二十年”。
4. 将 root-98 改为 `procedure`，主体改为“香港特别行政区、中央人民政府”，动作去条号并保留两个程序环节。
5. 将 root-99 改为 `purpose`，动作提取“规定行政长官的产生办法”，普选目标移入 consequence，并补 root-98 继承。
6. 保留原 quote、span、`region=main` 和 `table={}`；不要因模板文字去编号而改动原文引文。

## 六、需仲裁清单与限制

- **需法律仲裁：0条。** 5条均可由基本法第43—45条文本确定。
- **建模口径待汇总层确认：2条。** root-98 的复合程序是否新增拆分实例；root-99 的 purpose 映射、复合句表示及“最终”是否作为 time_scope。两者不影响本轮流式语义修正。
- 本片仅复核分配的5个实例，不推断全库缺陷率，也不对第45条第3款附件一适用指引等其他实例作裁决。
- 本轮只写本报告与 [c151-micro-10.jsonl](<c151-micro-10.jsonl>)；未修改 inventory、normalized、黄金集、源码或 Lean 文件。

## 七、保护性校验

- JSONL 共5行，norm_id 与输入5/5一致、顺序一致且无重复。
- 5条 `verdict=corrected`，均含完整 `corrected_template`、`corrected_applicability`、`corrected_inherited_from`、`confidence`、`evidence` 和 `official_url`。
- `corrected_quote` 均为 `null`；所有非空继承目标 root-98 存在且无自继承。
- 所有条件 scope 使用 inventory 已核验的 span key；5条原 quote 的 SHA-256 均与 inventory 顶层 `quote_sha256` 一致。
