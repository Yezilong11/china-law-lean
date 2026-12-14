# c151-micro-16 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c151-micro-16.jsonl](<../slices-compact/c151-micro-16.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第51条第二句及第52条引言、第（一）至（三）项。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)（`schema_version=3`）。使用 Python 分块流式扫描，仅按5个 `norm_id` 命中的规范对象执行对象级解析，未整读约38 MB的库存 JSON；**5/5唯一命中**。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。以 Python 流式按 `number=51/52` 提取条文对象；本片实际使用第51、52条。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 与 normalized 元数据 `source.detail_url` 一致；本轮以仓内 `version=2026-12-10` 的 normalized 文本为复核基准。
- 机械核验：5/5 compact 的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from、region、table 与 inventory 对应字段一致；5/5 原 quote 均为 normalized 对应条文的连续原文，偏移、长度及 `quote_sha256` 全部一致；5/5 均为 `region=main`、`table={}`。
- 判定口径：“可”为 `permission`，“必须”为 `duty`；主体必须是实际义务人，不得以“政府”替代行政长官；整句自指和“下列”占位不作为有效条件；同条列表分支只继承共同引言，不串联继承上一分支；源引文准确时 `corrected_quote=null`。

## 二、总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=5。修正后模态：`permission=1`、`duty=4`；阶段：`decision=1`、`general=4`。5行均包含要求的九个字段，所有 `corrected_quote=null`。

| root | 条/项 | verdict | modality | actor_role | stage | time_scope | inherited_from |
|---:|---|---|---|---|---|---|---|
| 125 | 51/第二句 | corrected | permission | 香港特别行政区行政长官 | decision | 选出新的立法会前的一段时期内 | 无 |
| 126 | 52/引言 | corrected | duty | 香港特别行政区行政长官 | general | 空 | 无 |
| 127 | 52/（一） | corrected | duty | 香港特别行政区行政长官 | general | 空 | root-126 |
| 128 | 52/（二） | corrected | duty | 香港特别行政区行政长官 | general | 空 | root-126 |
| 129 | 52/（三） | corrected | duty | 香港特别行政区行政长官 | general | 空 | root-126 |

## 三、逐条字段复核

### 1. root-125：第51条临时短期拨款批准

> 如果由于立法会已被解散而不能批准拨款，行政长官可在选出新的立法会前的一段时期内，按上一财政年度的开支标准，批准临时短期拨款。

- **modality**：`other` → `permission`。“可”赋予附条件的选择空间，不是一般义务。
- **actor_role**：`政府` → `香港特别行政区行政长官`。本条直接批准主体是行政长官。
- **action/stage**：动作提取为“批准临时短期拨款”，`action_text`保留完整原句；阶段由 `general` 改为 `decision`，因为这是具体拨款批准决定。
- **conditions**：原整句自指改为两项累积条件：“立法会已被解散而不能批准拨款”“按上一财政年度的开支标准”。
- **exceptions**：`[]`，无但书。
- **time_scope**：由空改为“选出新的立法会前的一段时期内”。
- **inherited_from**：`[]`，本句独立。
- **table/quote**：`table={}`；原 quote 与 normalized 第51条连续原文、inventory span 48–110及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆；不与同条前句“申请临时拨款”合并；不拒绝。

### 2. root-126：第52条辞职义务引言

> 第五十二条　香港特别行政区行政长官如有下列情况之一者必须辞职：

- **modality**：`duty` 正确，“必须”是义务模态。
- **actor_role**：`未标明` → `香港特别行政区行政长官`。
- **action/stage**：`action_key="辞职"`，`action_text`补足完整义务句；`stage=general`。
- **conditions**：占位词“下列”改为“有下列情况之一”，保留三项择一触发结构。
- **exceptions**：`[]`。
- **time_scope**：`""`，无独立期间。
- **inherited_from**：`[]`，本条是上位义务。
- **table/quote**：`table={}`；原 quote 与 normalized 第52条连续原文、inventory span 0–31及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：保留为三项共同上位义务；三项分别成例，不合并；不拒绝。

### 3. root-127：第52条第（一）项

> （一）因严重疾病或其他原因无力履行职务；

- **modality**：`other` → `duty`。本项是辞职义务的触发条件，不是独立“其他”规范。
- **actor_role**：`未标明` → `香港特别行政区行政长官`，主体由引言继承。
- **action/stage**：动作由带项号的条件残片改为“辞职”；`action_text`合成完整义务句；阶段由 `execution` 改为 `general`。
- **conditions**：删除项号，保留“因严重疾病或其他原因无力履行职务”。
- **exceptions**：`[]`。
- **time_scope**：`""`。
- **inherited_from**：保留 root-126；不继承其他列表项。
- **table/quote**：`table={}`；原 quote 与 normalized 第52条连续原文、inventory span 32–52及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：严重疾病与其他原因是同一触发项内的择一事由，不拆；不与其他项合并；不拒绝。

### 4. root-128：第52条第（二）项

> （二）因两次拒绝签署立法会通过的法案而解散立法会，重选的立法会仍以全体议员三分之二多数通过所争议的原案，而行政长官仍拒绝签署；

- **modality**：`other` → `duty`。本项整体触发同一辞职义务。
- **actor_role**：`未标明` → `香港特别行政区行政长官`。
- **action/stage**：动作为“辞职”，`action_text`保留两次拒签、解散立法会、重选通过原案、再次拒签的完整事实链；阶段由 `execution` 改为 `general`。
- **conditions**：分为三项累积条件：①行政长官两次拒绝签署立法会通过的法案并因此解散立法会；②重选的立法会仍以全体议员三分之二多数通过所争议的原案；③行政长官仍拒绝签署所争议的原案。
- **exceptions**：`[]`。
- **time_scope**：`""`。
- **inherited_from**：由错误的 root-127 改为 root-126；第（一）项与第（二）项是并列触发，不存在前后继承。
- **table/quote**：`table={}`；原 quote 与 normalized 第52条连续原文、inventory span 53–116及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：三个事实要件共同触发同一义务，不拆；不与其他项合并；不拒绝。

### 5. root-129：第52条第（三）项

> （三）因立法会拒绝通过财政预算案或其他重要法案而解散立法会，重选的立法会继续拒绝通过所争议的原案。

- **modality**：`other` → `duty`。本项是引言辞职义务的触发分支。
- **actor_role**：`未标明` → `香港特别行政区行政长官`。
- **action/stage**：动作为“辞职”，`action_text`完整承载拒批、解散、重选继续拒批及辞职后果；阶段由 `execution` 改为 `general`。
- **conditions**：分为两项累积条件：①立法会拒绝通过财政预算案或其他重要法案，行政长官因此解散立法会；②重选的立法会继续拒绝通过所争议的原案。保留“财政预算案或其他重要法案”的择一关系。
- **exceptions**：`[]`。
- **time_scope**：`""`。
- **inherited_from**：由错误的 root-128 改为 root-126；本项不依赖第（二）项。
- **table/quote**：`table={}`；原 quote 与 normalized 第52条连续原文、inventory span 117–166及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：两个累积要件共同触发同一义务，不拆；不与其他项合并；不拒绝。

## 四、拆分、合并与拒绝决定

| norm_id后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a51-p0-root-125` | 否 | 否 | 否 | 一个附条件批准动作；与同条前句申请拨款不合并。 |
| `a52-p0-root-126` | 否 | 否 | 否 | 保留为三项择一触发的上位义务。 |
| `a52-p1-一-127` | 否 | 否 | 否 | 一个独立触发分支；不拆严重疾病/其他原因。 |
| `a52-p2-二-128` | 否 | 否 | 否 | 三个累积要件共同触发同一辞职义务。 |
| `a52-p3-三-129` | 否 | 否 | 否 | 两个累积要件共同触发同一辞职义务。 |

- **拆分0组、合并0组、拒绝0条**。本片5条均有独立规范内容；第52条三项是不同择一触发，不能合并成一项，也不应拒绝。
- **继承修正**：root-128、root-129 原串联指向上一列表项，均改为共同引言 root-126；root-127 原继承 root-126 正确。

## 五、保护性校验

- 输出 [c151-micro-16.jsonl](<c151-micro-16.jsonl>) 共5行，norm_id 与输入5/5一致、顺序一致且无重复。
- 每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 5条均为 `corrected`，均含完整修正模板和适用字段；`corrected_quote` 均为 `null`。
- 所有非空 `corrected_inherited_from` 目标均为 root-126，目标存在且无自继承。
- 仅写入本报告和 [c151-micro-16.jsonl](<c151-micro-16.jsonl>)；未修改 inventory、normalized、黄金集、源码或 Lean 文件。
