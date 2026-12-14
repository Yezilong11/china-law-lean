# c152-micro-04 规范复核报告

## 一、范围、依据与总体结论

- 复核对象：[c152-micro-04.jsonl](<../slices-compact/c152-micro-04.jsonl>) 的全部 **5** 个规范实例，覆盖《中华人民共和国香港特别行政区基本法》第86条、第87条两款及第88—89条第一款。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)（38,169,454 字节）。使用 Python 分块扫描并仅对5个目标 `norm_id` 执行对象级 `raw_decode`，未整读大 JSON；5/5 唯一命中。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)（129,153 字节，`version=2026-12-10`）。按文档 ID 定位后仅提取第86—89条对象，未整读 normalized 文档。
- 机械核验：5/5 compact 记录的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from、region、table 与 inventory 对应字段一致；5/5 原 `quote` 均为 normalized 对应条文的连续原文，span 切片及 `quote_sha256` 复算全部一致；5/5 均为 `region=main`、`table={}`。因此本片错误是库存抽取语义问题，不是 compact 转录漂移。
- 专家材料：已读取 [major-defects.md](<../../../legal-experts/major-defects.md>) 与 [skipped-fragments.md](<../../../legal-experts/skipped-fragments.md>)。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；沿用其“对象不得替代主体、动作不得为条号或整句自指、触发条件不得丢失、权限/职责/效果不得泛化为 other”的口径。本片无表格或附件碎片。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 取自 normalized 元数据 `source.detail_url`；本轮以仓内 normalized 官方来源快照为准，未导入外部后续变化。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：`high` **4**、`medium` **1**、`low` **0**。全部给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`。

修正后模态：`effect` **2**、`right` **1**、`procedure` **2**。修正后阶段：`general` **2**、`review` **1**、`decision` **2**。

| 字段 | 主要问题 |
|---|---|
| modality | `other` 泛化；制度/原则保留效果、诉讼权利、任免程序未区分 |
| actor_role | “当事人”“司法机关”“法律”错绑；任命和免职主体遗漏 |
| action_key | 第86、88、89条残留条号；第87条动作混入完整自指条件 |
| stage | 任免程序被标为 general/execution；原则保留被标为 review |
| conditions | 整句自指；第87条第二款两项时间条件、第88条推荐条件、第89条三项免职条件未结构化 |
| exceptions | 第89条“只有……才可”不是例外，原 `exceptions=[]` 适当 |
| time_scope | 均无独立期间；第87条第二款时间语义由两项 conditions 承载 |
| inherited_from | 均为独立规范，`[]` 适当 |
| quote/table | 5/5 quote 准确；5/5 `table={}` 适当 |

## 三、逐条裁决

### 1. `external-audit-2c909fdd678bf17901678bf5c6680131-a86-p0-root-215`

- **裁决：corrected；confidence：high。**
- 第86条“原在香港实行的陪审制度的原则予以保留”是制度保留效果，`modality` 由 `other` 改为 `effect`。
- `actor_role` 保持 `未标明`；条文没有明示保留决定主体，不能把“陪审制度”虚构成行为主体。
- `action_key` 改为“保留原在香港实行的陪审制度的原则”，删除条号；原整句自指条件改为对象范围“原在香港实行的陪审制度的原则”。
- `stage=general`；`exceptions=[]`、`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第86条、inventory span 0–25 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：单一保留效果，不拆；不与第87条权利保障合并；拒绝=否。

### 2. `external-audit-2c909fdd678bf17901678bf5c6680131-a87-p0-root-216`

- **裁决：corrected；confidence：high。**
- 第87条第一款是在香港特区刑事诉讼和民事诉讼中保留原在香港适用的原则及当事人权利的法律效果，`modality` 由 `procedure` 改为 `effect`。
- `actor_role` 由“当事人”改为 `未标明`；“当事人”只是权利对象，不是保留行为主体。
- `action_key` 改为“保留原在香港适用的原则和当事人享有的权利”，删除条号；条件改为适用领域“香港特别行政区的刑事诉讼和民事诉讼”。
- `stage` 由 `review` 改为 `general`；`exceptions=[]`、`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第87条第一款、inventory span 0–45 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：原则与权利保留共享效果、主体和适用领域，本行不拆；不与第二款个人诉讼权利合并；拒绝=否。

### 3. `external-audit-2c909fdd678bf17901678bf5c6680131-a87-p1-root-217`

- **裁决：corrected；confidence：medium。**
- 第87条第二款确认任何人的尽早公正审判权和无罪推定，`modality` 由 `other` 改为 `right`，`actor_role` 由“司法机关”改为“任何人”；司法机关是审判/判罪主体，不是权利主体。
- `action_key` 已完整且无条号，保留“享有尽早接受司法机关公正审判的权利，未经司法机关判罪之前均假定无罪”。
- 原整句自指条件分解为“被合法拘捕后”和“未经司法机关判罪之前”两项时间条件；`stage=review` 保留；`exceptions=[]`、`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第87条第二款、inventory span 46–91 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：尽早公正审判与无罪推定的触发条件不同，工程层宜拆为两例；受一行一 ID 约束，本行以复合 `right` 完整承载，故置信度为 medium；不与第一款合并；拒绝=否。

### 4. `external-audit-2c909fdd678bf17901678bf5c6680131-a88-p0-root-218`

- **裁决：corrected；confidence：high。**
- 第88条是法官任命程序，`modality` 由 `other` 改为 `procedure`；任命主体是行政长官，`actor_role` 由“法律”改为“行政长官”。
- `action_key` 改为“任命香港特别行政区法院的法官”，删除条号；“根据当地法官和法律界及其他方面知名人士组成的独立委员会推荐”作为程序条件。
- `stage` 由 `general` 改为 `decision`；`exceptions=[]`、`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第88条、inventory span 0–57 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：委员会推荐是任命程序前提，不另拆；不与第89条免职程序合并；拒绝=否。

### 5. `external-audit-2c909fdd678bf17901678bf5c6680131-a89-p0-root-219`

- **裁决：corrected；confidence：high。**
- 第89条第一款是附条件的法官免职程序，`modality` 由 `other` 改为 `procedure`；免职主体是行政长官，`actor_role` 由 `未标明` 改为“行政长官”。
- `action_key` 改为“根据审议庭的建议免职香港特别行政区法院的法官”，删除条号并保留对象。
- 原整句自指条件分解为三项：法官无力履行职责或行为不检；终审法院首席法官任命不少于三名当地法官组成审议庭；根据审议庭的建议。
- `stage` 由 `execution` 改为 `decision`。“只有……才可”是排他性积极条件，不是例外，故 `exceptions=[]`；`time_scope=""`、`inherited_from=[]` 均适当。
- **table/quote**：`table={}`；原 quote 与 normalized 第89条第一款、inventory span 0–80 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：三项条件共同构成单一免职程序，不拆；同条第二款关于终审法院首席法官免职的程序不在本 slice，不合并；拒绝=否。

## 四、需工程修复清单

1. **效果模态**：第86条及第87条第一款的“予以保留/保留”应映射为 `effect`，不得落入 `other` 或 `procedure`。
2. **主体解析**：第87条第二款权利主体为“任何人”；第88条任命主体和第89条免职主体为“行政长官”；第86条、第87条第一款无明示行为主体，保留 `未标明`。
3. **动作清洗**：第86、88、89条 `action_key` 不得包含条号；第87条两款不得把完整规范句复述为动作。
4. **条件结构化**：第87条第二款保留两项时间条件；第88条保留独立委员会推荐；第89条保留实体事由、审议庭组成和建议依据三项条件。
5. **阶段修正**：任命和免职为 `decision`；制度/原则保留为 `general`；第87条第二款诉讼权利为 `review`。
6. **拆分建议**：第87条第二款含两项条件不同的权利，工程层可拆为“尽早公正审判”和“无罪推定”；本轮一行一 ID，已在复合 `right` 中完整承载。

## 五、需仲裁清单

无。5项均有明确 normalized 条文和 inventory span 支持；唯一 medium 项是第87条第二款的一行复合表示粒度，不构成实体法疑义。

## 六、输出与合规

- 机器可读结果：[c152-micro-04.jsonl](<c152-micro-04.jsonl>)。
- 本轮只写入上述 JSONL 和本 Markdown；未修改 inventory、normalized、黄金集、源码、Lean 文件或其他切片。
