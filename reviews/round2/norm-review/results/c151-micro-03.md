# c151-micro-03 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：[c151-micro-03.jsonl](<../slices-compact/c151-micro-03.jsonl>) 全部 **5** 个实例，覆盖《中华人民共和国香港特别行政区基本法》第24条第（四）至（六）项及第24条后两款，norm_id 唯一、顺序与输入一致。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>) 第24条。官方法源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。本轮以仓内 normalized 版本为准，未导入外部后续修正。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。按任务要求使用 Python 分块扫描，仅对命中的5个 norm_id 执行对象级 `raw_decode`，未整读约38 MB的库存文件；normalized 由 Python 按文档 ID 匹配后只取第24条。
- 程序核验：5/5 实例与库存唯一匹配；compact 的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from 与库存一致；5/5 原 quote 均是第24条连续原文，并与库存 span、`quote_sha256` 一致；5/5 均为 `region=main`、`table={}`。
- 判定口径：类别界定用 `definition`；实体权利用 `right`，附随资格/效果放入 `consequence`；定义内容写入 action，不复述为 conditions；类别边界或否定性定义要素不误作 exceptions；继承只指向真正提供定义框架或明文援引要件的上位实例。

## 2. 总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=4，medium=1，low=0。5条均给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`；原引文均准确，`corrected_quote` 均为 `null`。

### 关键发现

1. **定义被误标为 other/procedure**：第（四）至（六）项是永久性居民类别的组成定义，应改为 `definition`；非永久性居民定义同样不是 `procedure`。
2. **主体错绑**：三项原 `actor_role=公民` 未表达所定义的永久性居民类别；后两款原 `actor_role=法律` 把规范依据当作主体，分别改为永久性居民、非永久性居民。
3. **动作残片与条件自指**：原 action_key 残留项号，conditions 整句自指。修正后 action_key 补足统领句并去除项号，定义内容进入 action，conditions 清空。
4. **时间范围不完整**：第（四）项“七年”补为“成立以前或以后；通常居住连续七年以上”；第（五）项补“成立以前或以后；未满二十一周岁”；第（六）项补“成立以前”。
5. **继承修复**：第（四）（六）项继承永久性居民统领句 root-56；第（五）项同时继承明文援引的 root-60；第24条后款继承 root-56 至 root-62；非永久性居民定义继承首款 root-55。
6. **例外与拆分**：第（六）项“以外”是剩余类别的边界，第24条后款“但没有居留权”是定义要素，均不进入 exceptions。5条均保留；root-63 的复合内容以 `right+consequence` 承载，并注明工程层可拆但本轮不新增 ID。

## 3. 逐条裁定

下表 norm_id 省略共同前缀 `external-audit-2c909fdd678bf17901678bf5c6680131-`；完整字段见 [c151-micro-03.jsonl](<c151-micro-03.jsonl>)。

| # | norm_id 后缀 | verdict | modality | actor_role | stage | time_scope | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|
| 1 | `a24-p5-四-60` | corrected | definition | 香港特别行政区永久性居民 | general | 成立以前或以后；通常居住连续七年以上 | root-56 | high |
| 2 | `a24-p6-五-61` | corrected | definition | 香港特别行政区永久性居民 | general | 成立以前或以后；未满二十一周岁 | root-56、root-60 | high |
| 3 | `a24-p7-六-62` | corrected | definition | 香港特别行政区永久性居民 | general | 成立以前 | root-56 | high |
| 4 | `a24-p8-root-63` | corrected | right | 香港特别行政区永久性居民 | general | 空 | root-56至root-62 | medium |
| 5 | `a24-p9-root-64` | corrected | definition | 香港特别行政区非永久性居民 | general | 空 | root-55 | high |

### 3.1 `a24-p5-四-60`

> （四）在香港特别行政区成立以前或以后持有效旅行证件进入香港、在香港通常居住连续七年以上并以香港为永久居住地的非中国籍的人；

- **modality/actor**：改为 `definition`；主体是受定义的永久性居民类别，不是“公民”。
- **action**：去除项号并补足“香港特别行政区永久性居民为”统领句；进入香港、连续居住七年以上、以香港为永久居住地三项累积要件全部保留。
- **stage/conditions/exceptions**：`stage=general`；定义内容进入 action，`conditions=[]`；无例外，`exceptions=[]`。
- **time_scope**：`在香港特别行政区成立以前或以后；在香港通常居住连续七年以上`。
- **inherited_from**：`[root-56]`，即“香港特别行政区永久性居民为：”统领句。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 154-215 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：三项要件共同界定一个类别，不拆；不与第（五）（六）项合并；拒绝=否。

### 3.2 `a24-p6-五-61`

> （五）在香港特别行政区成立以前或以后第（四）项所列居民在香港所生的未满二十一周岁的子女；

- **modality/actor**：改为 `definition`；主体为永久性居民类别。
- **action**：补足统领句并保留第（四）项居民、在香港所生、未满二十一周岁三项累积要件。
- **stage/conditions/exceptions**：`stage=general`；`conditions=[]`、`exceptions=[]`。
- **time_scope**：`在香港特别行政区成立以前或以后；未满二十一周岁`。
- **inherited_from**：`[root-56, root-60]`；root-60 是明文援引的第（四）项，不能只串行继承上一列表项或留空。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 216-260 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：父母类别、出生地、年龄共同界定子类别，不拆；虽依赖第（四）项但人群不同，不合并；拒绝=否。

### 3.3 `a24-p7-六-62`

> （六）第（一）至（五）项所列居民以外在香港特别行政区成立以前只在香港有居留权的人。

- **modality/actor**：改为 `definition`；主体为永久性居民类别。
- **action**：补足统领句，保留“第（一）至（五）项所列居民以外”和“成立以前只在香港有居留权”。
- **stage/conditions/exceptions**：`stage=general`；`conditions=[]`；“以外”是类别边界而非一般规范的例外，`exceptions=[]`。
- **time_scope**：`在香港特别行政区成立以前`。
- **inherited_from**：`[root-56]`。不继承被排除的 root-57 至 root-61，避免把前五项要件错误导入本剩余类别。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 261-302 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：排除范围与成立前居留权事实共同界定类别，不拆；不并入前五项；拒绝=否。

### 3.4 `a24-p8-root-63`

> 以上居民在香港特别行政区享有居留权和有资格依照香港特别行政区法律取得载明其居留权的永久性居民身份证。

- **modality/actor**：主规范为永久性居民在香港特别行政区的实体居留权，采用 `right`，不是 `procedure`；actor 改为永久性居民，“法律”不是主体。
- **action/consequence**：action 提取“在香港特别行政区享有居留权”；consequence 完整保留“有资格依照香港特别行政区法律取得载明其居留权的永久性居民身份证”。
- **stage/conditions/exceptions/time_scope**：`stage=general`；`conditions=[]`、`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-56, root-57, root-58, root-59, root-60, root-61, root-62]`。“以上居民”总括第（一）至（六）项，root-56 为永久性居民统领句。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 303-353 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：源句含居留权与身份证资格两层。本行以 `right+consequence` 完整承载；工程层若允许新增 ID 可拆为两例，本轮不拆、不新增 ID；不与 root-64 合并；拒绝=否。medium 置信度反映 right/effect 分类及复合句拆分口径。

### 3.5 `a24-p9-root-64`

> 香港特别行政区非永久性居民为：有资格依照香港特别行政区法律取得香港居民身份证，但没有居留权的人。

- **modality/actor**：改为 `definition`；主体为非永久性居民，“法律”是取得身份证的依据。
- **action**：保留“有资格依照香港特别行政区法律取得香港居民身份证”和“但没有居留权”两项累积要件。
- **stage/conditions/exceptions/time_scope**：`stage=general`；`conditions=[]`；“没有居留权”是否定性定义要素而非例外，`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[root-55]`，即第24条首款居民总定义；不继承 root-63 的永久性居民居留权。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 354-402 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：身份证资格与没有居留权共同定义非永久性居民，不拆；不与 root-63 合并；拒绝=否。

## 4. 拆分、合并与拒绝决定

| norm_id 后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a24-p5-四-60` | 否 | 否 | 否 | 三项累积要件共同界定第（四）类永久性居民。 |
| `a24-p6-五-61` | 否 | 否 | 否 | 依赖第（四）项但界定不同子女类别，保留独立定义。 |
| `a24-p7-六-62` | 否 | 否 | 否 | 剩余类别定义，不能并入前五项。 |
| `a24-p8-root-63` | 工程层可拆，本轮不拆 | 否 | 否 | 以 right 承载居留权，consequence 承载身份证资格；不新增规范 ID。 |
| `a24-p9-root-64` | 否 | 否 | 否 | 两项要素共同界定非永久性居民，不与永久性居民规则合并。 |

## 5. 保护性校验

- 输出 [c151-micro-03.jsonl](<c151-micro-03.jsonl>) 共5行，norm_id 与输入5/5一致、顺序一致且无重复。
- 5条 `verdict=corrected`，均含完整 `corrected_template` 与 `corrected_applicability`；`corrected_quote` 均为 `null`。
- `corrected_inherited_from` 目标均存在于库存，无自继承；root-63 的7个 antecedent 与“以上居民”的总括范围对应。
- 仅写入本报告与 [c151-micro-03.jsonl](<c151-micro-03.jsonl>)；未修改 inventory、黄金集、源码或 normalized 原文。
