# c151-micro-13 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：[c151-micro-13.jsonl](<../slices-compact/c151-micro-13.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第48条第（五）项的两个分句及第（六）至（八）项。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。使用 Python 分块流式扫描，仅对命中的5个 `norm_id` 及职权主干 `a48-p0-root-104` 执行对象级解析，未整读约38 MB的库存 JSON；**5/5唯一命中**。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。Python 按文档 ID 定位后仅提取第47—49条作为上下文，本片实际使用第48条全文。
- 官方法源：[国家法律法规数据库：中华人民共和国香港特别行政区基本法](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 与 normalized 元数据 `source.detail_url` 一致；本轮以仓内 `version=2026-12-10` 的 normalized 文本为复核基准。
- 机械核验：compact 的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from、region 和 table 与 inventory 对应字段一致；5/5 原 quote 均为 normalized 第48条的连续原文，并与 inventory span、`quote_sha256` 一致；5/5 均为 `region=main`、`table={}`。
- 判定口径：第48条引言已将下列各项配置为香港特别行政区行政长官职权，故各项主模态为 `power`；“依照法定程序”是职权行使方式，不另改为程序规范。任免、提名和免除建议归 `decision`，执行指令归 `execution`。清单项继承职权主干；“上述官员”另继承其明文指代的任免清单项。

## 2. 总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=5，medium=0，low=0。5条均给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`；原引文均准确，`corrected_quote` 均为 `null`。

修正后模态均为 `power`；阶段分布为 `decision=4`、`execution=1`。原引文和表格元数据无需修正。

### 关键发现

1. **职权主体错绑**：5条原主体均为“政府”或“人员”；实际主体均是第48条引言中的香港特别行政区行政长官。
2. **模态过泛或错置**：第（五）项两个分句及第（八）项的 `other` 应改为 `power`；第（六）（七）项的 `procedure` 只描述任免方式，主模态仍是职权。
3. **动作残留项号**：第（五）项前句、第（六）至（八）项的 `action_key` 含“五/六/七/八”序号，应删除并保留完整规范内容。
4. **阶段过粗**：前4条均涉及人事任免或免职建议，应由 `execution` 改为 `decision`；第（八）条执行指令保留 `execution`。
5. **条件污染与继承遗漏**：“下列”及整句自指条件均应清除；5条均继承职权主干 `root-104`，第（五）项后句还因“上述官员”继承 `root-110`。

## 3. 逐条裁定

下表 norm_id 省略共同前缀 `external-audit-2c909fdd678bf17901678bf5c6680131-`；完整字段见 [c151-micro-13.jsonl](<c151-micro-13.jsonl>)。

| # | norm_id后缀 | 条/项 | verdict | modality | actor_role | stage | conditions | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | `a48-p6-五-110` | 48/五前句 | corrected | power | 香港特别行政区行政长官 | decision | 空 | root-104 | high |
| 2 | `a48-p6-五-111` | 48/五后句 | corrected | power | 香港特别行政区行政长官 | decision | 空 | root-104、root-110 | high |
| 3 | `a48-p7-六-112` | 48/六 | corrected | power | 香港特别行政区行政长官 | decision | 空 | root-104 | high |
| 4 | `a48-p8-七-113` | 48/七 | corrected | power | 香港特别行政区行政长官 | decision | 空 | root-104 | high |
| 5 | `a48-p9-八-114` | 48/八 | corrected | power | 香港特别行政区行政长官 | execution | 空 | root-104 | high |

### 3.1 `a48-p6-五-110`

> （五）提名并报请中央人民政府任命下列主要官员：各司司长、副司长，各局局长，廉政专员，审计署署长，警务处处长，入境事务处处长，海关关长；

- **modality/actor**：改为 `power`；主体由“政府”改为“香港特别行政区行政长官”。本项是行政长官职权清单中的官员任免权限，不是一般政府行为。
- **action**：删除项号“五”，保留“提名并报请中央人民政府任命”的完整行为及全部官员清单；`action_text` 补足职权主体。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；原条件“下列”只是同句清单提示，删除为 `conditions=[]`；`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-104]`。主体和职权模态来自第48条引言。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 143-210 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：官员清单是同一任免权限的对象范围，不拆；不与后句免除建议合并；不拒绝。

### 3.2 `a48-p6-五-111`

> 建议中央人民政府免除上述官员职务；

- **modality/actor**：改为 `power`；主体由“政府”改为“香港特别行政区行政长官”。这是行政长官的免职建议权，不是中央人民政府自身的免职决定。
- **action**：原 `action_key` 已完整，保留“建议中央人民政府免除上述官员职务”；`action_text` 补足职权主体。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；原条件“下列”从上一分句错抄，清为 `conditions=[]`；`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-104, root-110]`。root-104 提供职权主干，root-110 提供“上述官员”的明文指代范围。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 210-227 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：免除建议与提名任命是不同权限，不拆也不合并；不拒绝。

### 3.3 `a48-p7-六-112`

> （六）依照法定程序任免各级法院法官；

- **modality/actor**：改为 `power`；主体由“政府”改为“香港特别行政区行政长官”。“依照法定程序”是职权行使方式，不足以把本项变成独立程序规范。
- **action**：删除项号“六”，保留“依照法定程序任免各级法院法官”；`action_text` 补足职权主体。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；删除错抄的“下列”，`conditions=[]`；`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 228-246 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：“任免”是同一职权的双向内容，不拆；不与第（七）项公职人员任免合并；不拒绝。

### 3.4 `a48-p8-七-113`

> （七）依照法定程序任免公职人员；

- **modality/actor**：改为 `power`；原 `actor_role=人员` 把任免对象当作主体，改为“香港特别行政区行政长官”。
- **action**：删除项号“七”，保留“依照法定程序任免公职人员”；`action_text` 补足职权主体。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；删除错抄的“下列”，`conditions=[]`；`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 247-263 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：“任免”是同一职权的双向内容，不拆；不与第（六）项法官任免合并；不拒绝。

### 3.5 `a48-p9-八-114`

> （八）执行中央人民政府就本法规定的有关事务发出的指令；

- **modality/actor**：改为 `power`；主体由泛称“政府”改为“香港特别行政区行政长官”。本项仍受第48条职权清单语境支配。
- **action**：删除项号“八”，保留“执行中央人民政府就本法规定的有关事务发出的指令”，尤其保留“就本法规定的有关事务”的范围限定。
- **stage/conditions/exceptions/time_scope**：`stage=execution` 正确，可保留；原条件复述整句，属于自指，清为 `conditions=[]`；`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 264-291 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：单一执行权限，不拆、不与其他职权合并、不拒绝。

## 4. 拆分、合并与拒绝决定

| norm_id后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a48-p6-五-110` | 否 | 否 | 否 | 官员清单是同一任免权限的对象范围。 |
| `a48-p6-五-111` | 否 | 否 | 否 | 免除建议与提名任命分开保留，但互相建立指代继承。 |
| `a48-p7-六-112` | 否 | 否 | 否 | 法官任免是一个复合职权。 |
| `a48-p8-七-113` | 否 | 否 | 否 | 公职人员任免是一个复合职权，不与法官任免合并。 |
| `a48-p9-八-114` | 否 | 否 | 否 | 单一执行权限。 |

本片没有需要新增的 `additional_norms`，也没有需要删除的伪规范。

## 5. 需工程修复清单

1. 将5条主体统一为“香港特别行政区行政长官”，删除“政府”“人员”等错绑角色。
2. 将5条模态统一为 `power`；第（六）（七）项的法定程序限定保留在动作中。
3. 删除第（五）项前句及第（六）至（八）项动作键中的项号。
4. 将前4条阶段改为 `decision`，第（八）项保留 `execution`。
5. 清空5条无效 conditions；保持 `exceptions=[]`、`time_scope=""`。
6. 为5条补 `root-104` 继承；为 `a48-p6-五-111` 另补 `root-110` 继承。
7. 不需要更改 quote、span 或 table 元数据；应用修正时应按完整 `corrected_template` 重新生成模板 ID。

## 6. 需仲裁清单

无 `needs_legal_review`。5条均可依第48条引言及各项文义确定。唯一需要统一的是建模口径：职权清单中的“依照法定程序”保留为动作方式，不另升为独立 `procedure` 模态；这不影响本条裁决。

## 7. 保护性校验

- 输出 [c151-micro-13.jsonl](<c151-micro-13.jsonl>) 共5行，norm_id 与输入5/5一致、顺序一致且无重复。
- 每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 5条 `verdict=corrected`，均含完整修正模板和适用字段；`corrected_quote` 均为 `null`。
- `corrected_inherited_from` 目标均存在于 inventory，无自继承。
- 仅写入本报告和 [c151-micro-13.jsonl](<c151-micro-13.jsonl>)；未修改 inventory、黄金集、源码或 normalized 原文。
