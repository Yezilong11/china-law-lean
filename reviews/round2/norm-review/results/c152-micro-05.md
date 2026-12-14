# c152-micro-05 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c152-micro-05.jsonl](<../slices-compact/c152-micro-05.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第89条第2款、第90条两款、第91条及第92条。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)（38,169,454 字节）。使用 Python 分块扫描，仅对5个目标 `norm_id` 命中的规范对象执行 `raw_decode`，未整读大 JSON；5/5 唯一命中。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。按文档 ID 匹配后只提取第89—92条对象，未整读 normalized 文档。
- 机械核验：5/5 compact 记录的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from、region、table 与 inventory 对应字段一致；5/5 原 `quote` 均为 normalized 对应条文的连续原文，span 依次为 `81-167`、`0-58`、`59-143`、`0-36`、`0-56`，`quote_sha256` 复算全部一致。5条均为 `region=main`、`table={}`。
- 专家材料：已读取 [major-defects.md](<../../../legal-experts/major-defects.md>) 与 [skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；skipped-fragments 所列香港基本法误隔离片段位于附件等区域，本片5条均为正文，无恢复漏抽问题。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 取自 normalized 元数据 `source.detail_url`；本轮以仓内 `version=2026-12-10` 的 normalized 文本为复核基准。

## 二、结论汇总

| 项目 | 结果 |
|---|---:|
| 输入实例 | 5 |
| `confirmed_correct` | 0 |
| `corrected` | 5 |
| `rejected` | 0 |
| `needs_legal_review` | 0 |
| 置信度 `high` | 3 |
| 置信度 `medium` | 2 |
| 合并 | 0 |
| 拒绝 | 0 |
| 建议工程侧拆分 | 2（root-222、root-224；本轮仍一行一 ID） |

修正后模态：`procedure=2`、`definition=1`、`duty=1`、`effect=1`；阶段：`decision=3`、`general=2`。5行均包含要求的九个字段；原引文全部准确，故 `corrected_quote` 均为 `null`。

| root | 条/款 | 判定 | 修正后模态 | 修正后主体 | 修正后阶段 | 继承 | 置信度 |
|---:|---|---|---|---|---|---|---|
| 220 | 89/2 | corrected | procedure | 行政长官 | decision | 无 | high |
| 221 | 90/1 | corrected | definition | 香港特别行政区终审法院和高等法院的首席法官 | general | 无 | high |
| 222 | 90/2 | corrected；建议工程拆分 | duty | 行政长官 | decision | 无 | medium |
| 223 | 91 | corrected | effect | 未标明 | general | 无 | high |
| 224 | 92 | corrected；建议工程拆分 | procedure | 未标明 | decision | 无 | medium |

## 三、逐条复核

### 1. root-220：第89条第2款终审法院首席法官免职程序

原文：

> 香港特别行政区终审法院的首席法官只有在无力履行职责或行为不检的情况下，行政长官才可任命不少于五名当地法官组成的审议庭进行审议，并可根据其建议，依照本法规定的程序，予以免职。

- **modality/actor_role**：`procedure` 保留；主体由“未标明”改为“行政长官”。任命审议庭和免职决定均由行政长官实施。
- **action/stage**：动作提取“根据审议庭的建议，依照本法规定的程序，免职香港特别行政区终审法院的首席法官”；阶段由 `execution` 改为 `decision`。
- **conditions**：分解为三项累积条件：首席法官无力履行职责或行为不检；行政长官任命不少于五名当地法官组成审议庭进行审议；审议庭提出建议。
- **exceptions/time_scope**：“只有……才可”是排他性积极条件，不是例外；无独立期间，`exceptions=[]`、`time_scope=""`。
- **inherited_from**：原指向 root-219，但本款自足，且审议庭人数为五名而非第一款的三名，不能承接第一款组成规则，改为 `[]`。
- **table/quote**：`table={}`；原 quote 与 normalized 第89条、inventory span 81–167 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：审议庭的任命与审议是免职程序的前提步骤，不另拆；不与 root-219 合并；拒绝=否。

### 2. root-221：第90条第1款首席法官任职资格

原文：

> 第九十条　香港特别行政区终审法院和高等法院的首席法官，应由在外国无居留权的香港特别行政区永久性居民中的中国公民担任。

- **modality/actor_role**：由 `other/公民` 改为 `definition/香港特别行政区终审法院和高等法院的首席法官`。本条界定职位任职资格，不是公民义务。
- **action**：删除条号，提取“担任香港特别行政区终审法院和高等法院的首席法官”。
- **conditions**：改为“在外国无居留权”和“是香港特别行政区永久性居民中的中国公民”两项累积资格；原整句自指条件删除。
- **exceptions/time_scope**：无外国居留权是否定性资格，不是例外；无期间，`exceptions=[]`、`time_scope=""`。
- **stage/inherited_from**：`stage=general`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第90条、inventory span 0–58 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：两个职位适用同一资格框架，可无损合并表达，不拆；不与第90条第2款任免程序合并；拒绝=否。

### 3. root-222：第90条第2款任免同意与备案义务

原文：

> 除本法第八十八条和第八十九条规定的程序外，香港特别行政区终审法院的法官和高等法院首席法官的任命或免职，还须由行政长官征得立法会同意，并报全国人民代表大会常务委员会备案。

- **modality/actor_role**：`duty` 保留；主体由“公民”改为“行政长官”。立法会和全国人大常委会分别是同意、备案的接收方，不是本义务主体。
- **action**：补足“征得立法会同意并报全国人民代表大会常务委员会备案”，并保留第88、89条程序的加挂语境。
- **conditions**：仅保留“任命或免职香港特别行政区终审法院的法官和高等法院首席法官”；原条件末尾“还”是残片，删除。
- **exceptions/time_scope**：“除……外……还须”表示在第88、89条程序之外另行履行本款义务，不是排除本款的例外；无期间，`exceptions=[]`、`time_scope=""`。
- **stage**：主阶段取任命/免职的 `decision`；备案环节严格应为 `record_review`。受一行一 ID 约束，本行以复合义务完整承载，建议工程侧拆出独立备案实例，故置信度为 `medium`。
- **inherited_from**：第88、89条交叉引用已在 action 中明示，本句没有新增定义或谓语承接，`corrected_inherited_from=[]`。
- **table/quote**：`table={}`；原 quote 与 normalized 第90条、inventory span 59–143 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：建议工程侧拆为“征得立法会同意”（decision）与“报全国人大常委会备案”（record_review）；不与第90条第1款资格定义合并；拒绝=否。

### 4. root-223：第91条其他司法人员原任免制度保留

原文：

> 第九十一条　香港特别行政区法官以外的其他司法人员原有的任免制度继续保持。

- **modality/actor_role**：由 `other/法人` 改为 `effect/未标明`。本条是制度继续保留的法律效果；条文未明示保留行为人，不能把司法人员虚构成行为主体。
- **action**：删除条号，完整保留“继续保持香港特别行政区法官以外的其他司法人员原有的任免制度”。
- **conditions/exceptions**：原整句自指条件清空为 `[]`；“法官以外”是适用范围边界，不是但书例外，`exceptions=[]`。
- **stage/time_scope/inherited_from**：`stage=general`、`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第91条、inventory span 0–36 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：单一制度保留效果，不拆；不与第92条选用聘用规则合并；拒绝=否。

### 5. root-224：第92条司法人员选用与聘用

原文：

> 第九十二条　香港特别行政区的法官和其他司法人员，应根据其本人的司法和专业才能选用，并可从其他普通法适用地区聘用。

- **modality/actor_role**：`procedure` 可保留，本条整体是人员选用、聘用程序；主体未明示，由“法人”改为“未标明”。法官和司法人员是适用对象，不是选用/聘用行为人。
- **action**：删除条号，补足“选用香港特别行政区的法官和其他司法人员，并可从其他普通法适用地区聘用”。
- **conditions**：仅保留“根据其本人的司法和专业才能”；原整句自指条件删除。
- **stage**：由 `general` 改为 `decision`，核心是人员选用/聘用决定。
- **exceptions/time_scope/inherited_from**：均为空；本条不承接第91条制度保留效果。
- **table/quote**：`table={}`；原 quote 与 normalized 第92条、inventory span 0–56 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：本句同时含“应”的强制选用标准和“可”的地域聘用许可。受一行一 ID 约束，以复合 `procedure` 完整承载，建议工程侧拆为 `duty`（按才能选用）与 `permission`（从其他普通法适用地区聘用），故置信度为 `medium`；不与第91条合并；拒绝=否。

## 四、拆分、合并与拒绝决定

1. **root-220 不拆**：审议庭组成与审议是免职程序的条件和步骤，主规范仍是行政长官依建议免职。
2. **root-221 不拆**：终审法院与高等法院首席法官适用同一资格框架，合并表达不损失内容。
3. **root-222 建议工程侧拆分**：征得立法会同意属 `decision`，报全国人大常委会备案属 `record_review`；本轮一行一 ID，以复合 `duty` 承载。
4. **root-223 不拆**：只有制度继续保留效果。
5. **root-224 建议工程侧拆分**：强制选用标准与地域聘用许可模态不同；本轮以复合 `procedure` 承载。
6. **合并 0 组**：第89条免职程序、第90条资格与任免义务、第91条制度保留、第92条选用聘用分属不同规范层，不能合并。
7. **拒绝 0 条**：5条均有独立规范内容，不是纯标题、日期、重复碎片或非规范语句。

## 五、需工程修复清单

1. root-220：改为 `procedure/行政长官/decision`，动作保留免职对象、审议庭建议和法定程序；条件结构化为三项；清除 root-219 继承。
2. root-221：改为 `definition`，主体落到两个首席法官职位；动作去条号；条件分为无外国居留权与永久性居民中的中国公民两项。
3. root-222：主体改为行政长官，补全同意与备案动作，删除残片条件；如允许新增 ID，将备案拆为 `record_review` 实例。
4. root-223：改为 `effect/未标明`，动作去条号并完整保留制度保留对象；清空自指条件。
5. root-224：主体改为“未标明”，阶段改为 `decision`，补全选用与聘用动作；如允许新增 ID，将强制选用与地域聘用许可拆分。
6. 五条原 quote、span、`region=main`、`table={}` 均正确，不应因模板清洗而改动原文引文。

## 六、需仲裁清单

- **无实体法仲裁项**。两条 `medium` 均是表示粒度问题：root-222 的同意/备案跨阶段，root-224 的“应/可”跨模态；法律内容本身清楚，已在一行模板中完整保留，并给出工程侧拆分建议。

## 七、输出与边界

- JSONL：[c152-micro-05.jsonl](<c152-micro-05.jsonl>)
- 本报告：[c152-micro-05.md](<c152-micro-05.md>)
- 本轮只写上述两个复核结果文件；未修改 inventory、normalized、黄金集、源码或 Lean 文件。
