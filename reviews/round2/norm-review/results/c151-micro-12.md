# c151-micro-12 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：[c151-micro-12.jsonl](<../slices-compact/c151-micro-12.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第48条第（一）至（四）项及预算案、备案复合段。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。按任务要求使用 Python 分块扫描精确 `{"id":"<norm_id>"}` 偏移，仅对命中的5个目标对象及继承上下文 `a48-p0-root-104` 解码128 KiB窗口；未整读约38 MB的库存JSON。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。Python按文档ID定位后提取第47—49条上下文，实际裁定使用第48条；版本 `2026-12-10`，官方状态“有效”。
- 官方法源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL与normalized元数据 `source.detail_url` 一致。
- 机械核验：5/5目标ID唯一命中；compact字段与库存一致；5/5原quote均为normalized第48条连续原文，span及 `quote_sha256` 复算一致；5/5均为 `region=main`、`table={}`。
- 裁定口径：第48条引言“香港特别行政区行政长官行使下列职权”同时统领本片五项，故分项主体补为行政长官、模态统一为 `power`，并继承引言 `root-104`；阶段按具体动作区分，不把“执行法律”与“签署/公布/备案”混为一谈。

## 2. 总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：`high=4`、`medium=1`、`low=0`。5条均给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`。原引文本身均准确；唯 `root-108` 因拆分需要将主实例引文收窄至第一分句，故其 `corrected_quote` 非空，其余4条均为 `null`。

修正后主实例模态：`power=5`；阶段：`general=1`、`execution=1`、`decision=3`。另有1个 `additional_norms` 建议实例，模态为 `power`、阶段为 `record_review`。

| # | norm_id后缀 | 条/项 | verdict | modality | actor_role | stage | conditions | exceptions | time_scope | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `a48-p1-一-105` | 48/（一） | corrected | power | 香港特别行政区行政长官 | general | [] | [] | 空 | root-104 | high |
| 2 | `a48-p2-二-106` | 48/（二） | corrected | power | 香港特别行政区行政长官 | execution | [] | [] | 空 | root-104 | high |
| 3 | `a48-p3-三-107` | 48/（三）前段 | corrected | power | 香港特别行政区行政长官 | decision | [] | [] | 空 | root-104 | high |
| 4 | `a48-p4-root-108` | 48/（三）后段 | corrected；拆分 | power | 香港特别行政区行政长官 | decision | [] | [] | 空 | root-104 | medium |
| 5 | `a48-p5-四-109` | 48/（四） | corrected | power | 香港特别行政区行政长官 | decision | [] | [] | 空 | root-104 | high |

## 3. 逐条裁定

### 3.1 `a48-p1-一-105`

> （一）领导香港特别行政区政府；

- **modality/actor**：`other/政府` 改为 `power/香港特别行政区行政长官`。引言已明定职权主体和权力框架，“政府”是领导对象，不是本条主体。
- **action**：`action_key="领导香港特别行政区政府"`，`action_text="香港特别行政区行政长官领导香港特别行政区政府。"`，去除项号“一”。
- **stage/conditions/exceptions/time_scope**：`stage=general`；删除“下列”占位，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：由 `[]` 补为 `[root-104]`。分项不能脱离“行使下列职权”的引言独立解释。
- **table/quote**：`table={}`；原quote准确，span 25-40，SHA-256为 `400de54e0dce8af9ae1cf9a40bc6c7e3c67ff0198910f251db33f2be172c49c4`，`corrected_quote=null`。
- **拆分/合并/拒绝**：单一领导职权，不拆；不与其他分项合并；不拒绝。

### 3.2 `a48-p2-二-106`

> （二）负责执行本法和依照本法适用于香港特别行政区的其他法律；

- **modality/actor**：`procedure/法律` 改为 `power/香港特别行政区行政长官`。“法律”是执行对象，不是程序主体。
- **action**：`action_key="负责执行本法和依照本法适用于香港特别行政区的其他法律"`，完整保留两类法律及“依照本法适用于香港特别行政区”的限定，去除项号“二”。
- **stage/conditions/exceptions/time_scope**：`stage=execution` 正确；原conditions复述整句，清为 `[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：补 `[root-104]`。
- **table/quote**：`table={}`；原quote准确，span 41-71，SHA-256为 `08fce6b7396c8bf3bda48b688b7a9ea094dd66d631f989e34e3f9d1656e0a9f6`，`corrected_quote=null`。
- **拆分/合并/拒绝**：两类法律是同一执行职权的对象范围，不拆；不与其他项合并；不拒绝。

### 3.3 `a48-p3-三-107`

> （三）签署立法会通过的法案，公布法律；

- **modality/actor**：`other/法律` 改为 `power/香港特别行政区行政长官`。
- **action**：`action_key="签署立法会通过的法案，公布法律"`，`action_text="香港特别行政区行政长官签署立法会通过的法案，公布法律。"`，去除项号“三”，完整保留签署与公布两个动作。
- **stage/conditions/exceptions/time_scope**：现有枚举无 `legislation`，签署、公布属于法案处理的决定环节，`stage` 由 `execution` 改为 `decision`。原conditions整句自指，清为 `[]`；“立法会通过”已作为法案限定保留在action中；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：补 `[root-104]`。
- **table/quote**：`table={}`；原quote准确，span 72-91，SHA-256为 `794e3979e3c384885b4e7b9d010e0d11a205a951f50bbb752aef048a556ee5db`，`corrected_quote=null`。
- **拆分/合并/拒绝**：两动作主体、权力模态和决定阶段相同且直接衔接，以复合action无损承载，不拆；不与 `root-108` 的预算案动作合并；不拒绝。

### 3.4 `a48-p4-root-108`

> 签署立法会通过的财政预算案，将财政预算、决算报中央人民政府备案；

- **modality/actor**：`procedure/政府` 改为 `power/香港特别行政区行政长官`。本段承接第（三）项，主体仍是行政长官。
- **action/stage拆分**：签署预算案是决定环节，报送备案是 `record_review` 环节，不能用一个 `execution` 模板准确覆盖。主实例保留 `action_key="签署立法会通过的财政预算案"`、`stage=decision`；第二动作以 `additional_norms` 新增 `power/record_review` 实例，动作为“将财政预算、决算报中央人民政府备案”。
- **conditions/exceptions/time_scope**：主实例和新增实例均为 `conditions=[]`、`exceptions=[]`、`time_scope=""`。原conditions复述整句，删除；“立法会通过”保留在签署动作中。
- **inherited_from**：主实例与新增实例均继承 `[root-104]`。第二动作不继承签署动作作为前提，因为原文未作这种条件依赖。
- **table/quote**：均为 `region=main`、`table={}`。原整句span 92-124及SHA-256 `314a3832ddf1339ca86a0d5a8b025ccb38829fdb7f29475fce8fad804cbdf716` 核验一致；主实例 `corrected_quote="签署立法会通过的财政预算案，"`，新span 92-106，SHA-256为 `a9fc4860c00931da179aeaa53827036cc059e11f54418a491898b7d2a8fba828`；新增实例quote为“将财政预算、决算报中央人民政府备案；”，span 106-124，SHA-256为 `e879f02892f7381a4e269fa370746a82b25fd8584cd79c11790c3ec4d01ebe78`。
- **拆分/合并/拒绝**：拆分为两个规范；不与 `root-107` 合并；不拒绝。`medium` 主要反映现有stage枚举无预算专类，以及新增实例需工程汇总器支持。

### 3.5 `a48-p5-四-109`

> （四）决定政府政策和发布行政命令；

- **modality/actor**：`procedure/政府` 改为 `power/香港特别行政区行政长官`。
- **action**：`action_key="决定政府政策和发布行政命令"`，`action_text="香港特别行政区行政长官决定政府政策和发布行政命令。"`，去除项号“四”。
- **stage/conditions/exceptions/time_scope**：`stage` 由 `execution` 改为 `decision`；删除“下列”占位，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：补 `[root-104]`。
- **table/quote**：`table={}`；原quote准确，span 125-142，SHA-256为 `933e43759e812c8eeaaa3cfe85f66c00b41ca311c213409401b8b69c1029484a`，`corrected_quote=null`。
- **拆分/合并/拒绝**：两动作同一主体、权力模态和决定阶段，不拆；不与其他项合并；不拒绝。

## 4. 拆分、合并与拒绝决定

| norm_id后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a48-p1-一-105` | 否 | 否 | 否 | 单一领导职权。 |
| `a48-p2-二-106` | 否 | 否 | 否 | 两类法律共享同一执行职权。 |
| `a48-p3-三-107` | 否 | 否 | 否 | 签署与公布为同主体、同模态、同阶段的连续动作。 |
| `a48-p4-root-108` | 是，新增1例 | 否 | 否 | 签署预算案为 `decision`，报送备案为 `record_review`。 |
| `a48-p5-四-109` | 否 | 否 | 否 | 政策决定与命令发布共享决定阶段。 |

本片无跨实例合并建议，无需拒绝的伪规范。新增实例完整写入 `root-108` 的 `additional_norms`，未直接修改库存。

## 5. 需工程修复清单

1. 应用5条 `corrected_template` 与 `corrected_applicability`，并将5条 `inherited_from` 设为 `[root-104]`。
2. 对 `root-108` 应用 `corrected_quote`，将主实例span收窄为92-106；加入 `additional_norms[0]`，span为106-124。
3. 汇总/应用时应重算被改动引文的 `quote_sha256`；现有 `apply_norm_review_corrections.py` 已按新quote重算主实例哈希，新增实例哈希已在本JSONL给出。
4. **依赖父实例修正**：`root-104` 的库存模板仍为 `other/未标明`。本片继承目标ID不变，但需与 `c151-micro-11` 对 `root-104` 的 `power/香港特别行政区行政长官` 修正一并落地，避免继承指向未修正的语义主干。
5. 无需修改table；5个主实例及新增实例均非表格规范，`table={}`。

## 6. 需仲裁清单

- **法律仲裁：无。** 5条均有明确规范内容，无需 `needs_legal_review` 或 `rejected`。
- **工程口径仲裁1项**：`root-108` 的拆分需要汇总器保留 `additional_norms`。若项目不允许新增实例，则应保留复合 `power` 模板并增加多阶段表示，不能继续用单一 `execution` 掩盖签署与备案两个阶段；本轮已提供可直接落地的拆分实例。

## 7. 保护性校验与边界

- 输出[c151-micro-12.jsonl](<c151-micro-12.jsonl>)共5行，norm_id与输入5/5一致、顺序一致且无重复。
- 每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`；仅 `root-108` 额外含 `additional_norms`。
- 5条均为 `corrected`；4条 `corrected_quote=null`，`root-108` 的收窄引文已按normalized连续原文核对。
- 仅写入本报告和[c151-micro-12.jsonl](<c151-micro-12.jsonl>)；未修改inventory、normalized、黄金集、源码或Lean文件。
