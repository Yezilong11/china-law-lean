# c151-micro-11 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：[c151-micro-11.jsonl](<../slices-compact/c151-micro-11.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第45条第二款、第46条、第47条两款及第48条引言。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。按任务要求使用 Python `JSONDecoder` 分块流式处理，仅对命中的5个 `norm_id` 执行对象级解析，未整读约38 MB的库存JSON。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。Python按文档ID定位后仅提取第43—49条作为上下文，其中本片实际使用第45—48条。
- 官方法源：[国家法律法规数据库：中华人民共和国香港特别行政区基本法](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL取自normalized元数据；本轮以仓内2026-12-10版本为准。
- 程序核验：5/5实例与库存唯一匹配；compact的modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from、region和table均与库存一致；5/5原quote均为normalized对应条文的连续原文，并与库存span及`quote_sha256`一致；5/5均为`region=main`、`table={}`。
- 判定口径：法源指定/转致规则无行为主体时保留“未标明”；任期与连任上限按`definition`表达；强制职责用`duty`；职权清单主干用`power`。条件删除整句自指和“下列”占位；仅在同一条文存在真实语境依赖时保留继承。

## 2. 总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=4，medium=1，low=0。5条均给出完整`corrected_template`、`corrected_applicability`和`corrected_inherited_from`；原引文均准确，`corrected_quote`均为`null`。

修正后模态分布：`other=1`、`definition=1`、`duty=2`、`power=1`。修正后阶段分布：`general=4`、`decision=1`。

### 关键发现

1. **法源指定句错绑政府**：第45条第二款没有“政府”这一行为主体，“附件一”是规范来源，不是行为人。
2. **任期定义被泛化为other**：第46条应改为`definition`，主体为香港特别行政区行政长官，并去除条号。
3. **义务主体遗漏**：第47条两款的义务主体均是香港特别行政区行政长官；第二款“应”表明`duty`，不是`other`。
4. **条件自指与错误继承**：第47条第二款原条件复述整句，且无必要继承前款廉洁奉公义务；修正后仅保留“就任时”，继承清空。
5. **职权主干模态过泛**：第48条引言是行政长官职权配置主干，应为`power`，不能保留“下列”作为适用条件。

## 3. 逐条裁定

下表norm_id省略共同前缀`external-audit-2c909fdd678bf17901678bf5c6680131-`；完整字段见[c151-micro-11.jsonl](<c151-micro-11.jsonl>)。

| # | norm_id后缀 | 条/款 | verdict | modality | actor_role | stage | time_scope | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | `a45-p2-root-100` | 45/2 | corrected | other | 未标明 | general | 空 | 空 | high |
| 2 | `a46-p0-root-101` | 46 | corrected | definition | 香港特别行政区行政长官 | general | 五年 | 空 | high |
| 3 | `a47-p0-root-102` | 47/1 | corrected | duty | 香港特别行政区行政长官 | general | 空 | 空 | high |
| 4 | `a47-p1-root-103` | 47/2 | corrected | duty | 香港特别行政区行政长官 | decision | 就任时 | 空 | medium |
| 5 | `a48-p0-root-104` | 48引言 | corrected | power | 香港特别行政区行政长官 | general | 空 | 空 | high |

### 3.1 `a45-p2-root-100`

> 行政长官产生的具体办法由附件一《香港特别行政区行政长官的产生办法》规定。

- **modality/actor**：保留`other`，作为法源指定/转致性规则；`actor_role`由“政府”改为“未标明”。“行政长官”是产生办法的对象，“附件一”是规范来源，均非行为人。
- **action**：`action_key`保留完整转致内容，`action_text`保持原句，不添加不存在的政府行为。
- **stage/conditions/exceptions/time_scope**：`stage=general`；删除整句自指条件，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本句独立指定具体办法的法源，不需要继承第45条前两款。
- **table/quote**：`table={}`；原quote与normalized第45条、库存span 112-148及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆；没有独立行为或独立要件。不与其他款合并；不拒绝。若schema另设`reference`模态可后续细化，但本轮不改作政府义务。

### 3.2 `a46-p0-root-101`

> 第四十六条　香港特别行政区行政长官任期五年，可连任一次。

- **modality/actor**：`other`改为`definition`；主体由“未标明”改为“香港特别行政区行政长官”。
- **action**：去除条号，`action_key="任期五年，可连任一次"`，完整保留任期和连任上限。
- **stage/conditions/exceptions/time_scope**：`stage=general`；`conditions=[]`；`exceptions=[]`；`time_scope="五年"`。“一次”是连任次数上限，不写入期间字段。
- **inherited_from**：`[]`。本条独立规定行政长官任期。
- **table/quote**：`table={}`；原quote与normalized第46条、库存span 0-28及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆。任期与连任上限具有同一主体、同一任职规则，以复合action无损承载；不与其他条合并；不拒绝。

### 3.3 `a47-p0-root-102`

> 第四十七条　香港特别行政区行政长官必须廉洁奉公、尽忠职守。

- **modality/actor**：`duty`正确；“必须”是义务模态。`actor_role`由“未标明”补为“香港特别行政区行政长官”。
- **action**：`action_key="廉洁奉公、尽忠职守"`准确；`action_text`补足主体和“必须”。
- **stage/conditions/exceptions/time_scope**：`stage=general`；`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本款是独立的一般廉洁义务。
- **table/quote**：`table={}`；原quote与normalized第47条、库存span 0-29及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆。“廉洁奉公”与“尽忠职守”是同一主体的并列义务；不与第二款财产申报义务合并；不拒绝。

### 3.4 `a47-p1-root-103`

> 行政长官就任时应向香港特别行政区终审法院首席法官申报财产，记录在案。

- **modality/actor**：`other`改为`duty`；`actor_role`补为“香港特别行政区行政长官”。
- **action**：`action_key="向香港特别行政区终审法院首席法官申报财产，记录在案"`，删除整句自指。“记录在案”作为同一申报程序的后续环节保留，不虚造记录机关。
- **stage/conditions/exceptions/time_scope**：`stage=decision`，归入就任程序；`conditions=[{"text":"就任时","polarity":"positive",...}]`；`time_scope="就任时"`；`exceptions=[]`。
- **inherited_from**：原指向`a47-p0-root-102`，但本款主体和义务均明示，与前款廉洁奉公义务无文本依赖，修正为`[]`。
- **table/quote**：`table={}`；原quote与normalized第47条、库存span 30-64及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆、不合并、不拒绝。申报与记录在案作为连续程序环节保留；medium主要反映就任程序的`stage`归类。

### 3.5 `a48-p0-root-104`

> 第四十八条　香港特别行政区行政长官行使下列职权：

- **modality/actor**：`other`改为`power`；`actor_role`补为“香港特别行政区行政长官”。
- **action**：去除条号，`action_key="行使下列职权"`，保留职权清单主干。
- **stage/conditions/exceptions/time_scope**：`stage=general`。十三项职权包含多种程序阶段，不宜把主干统一标为`execution`；删除“下列”占位，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本条是职权主干，无前款继承。
- **table/quote**：`table={}`；原quote与normalized第48条、库存span 0-24及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆。引言是独立权力配置主干，十三项职权已另为实例；不合并入任何分项；不拒绝。

## 4. 拆分、合并与拒绝决定

| norm_id后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a45-p2-root-100` | 否 | 否 | 否 | 法源指定规则独立保留，无行为主体可拆。 |
| `a46-p0-root-101` | 否 | 否 | 否 | 任期与连任上限以复合定义action承载。 |
| `a47-p0-root-102` | 否 | 否 | 否 | 两项廉洁义务并列，不拆、不与财产申报合并。 |
| `a47-p1-root-103` | 否 | 否 | 否 | 申报与记录在案为连续程序环节；清除无效继承。 |
| `a48-p0-root-104` | 否 | 否 | 否 | 保留职权主干，与十三项分项形成上下层结构。 |

本片没有需要新增的`additional_norms`，也没有需要删除的伪规范。

## 5. 保护性校验

- 输出[c151-micro-11.jsonl](<c151-micro-11.jsonl>)共5行，norm_id与输入5/5一致、顺序一致且无重复。
- 每行均含`norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 5条`verdict=corrected`，均含完整修正模板和适用字段；`corrected_quote`均为`null`。
- `corrected_inherited_from`均为`[]`，不存在自继承或无效目标。
- 仅写入本报告和[c151-micro-11.jsonl](<c151-micro-11.jsonl>)；未修改inventory、黄金集、源码或normalized原文。
