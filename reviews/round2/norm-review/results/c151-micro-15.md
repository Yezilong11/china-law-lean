# c151-micro-15 规范复核

## 范围与方法

- 复核 `reviews/round2/norm-review/slices-compact/c151-micro-15.jsonl` 的5个规范。
- 使用 Python 流式读取 `data/semantic/inventory_v2.json`，仅按5个 `norm_id` 抽取对应记录，未整读大JSON。
- 按 `document` 读取对应 normalized 文件，并按第49—51条过滤条文；同时核对第48条上下文及第51条第二句的独立规范 `a51-p0-root-125`。
- 法源：normalized 元数据所列国家法律法规数据库详情页 <https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>。

## 统计

| verdict | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |

全部5项 `confidence=high`。5条 quote 均为对应 normalized 条文的准确子串，无需改写；所有 `inherited_from=[]`、`table={}` 均正确。

## 逐条结论

### 1. `external-audit-2c909fdd678bf17901678bf5c6680131-a49-p0-root-120`

- **裁决：corrected**。
- modality 保持 `duty`；actor 由“未标明”改为“香港特别行政区行政长官”。
- 条件改为连续触发链：行政长官认为法案不符合整体利益并在三个月内发回重议；立法会又以不少于全体议员三分之二多数通过原案。
- `time_scope` 保留“三个月|一个月”。句末“或”是履行方式选择，不拆分；本ID只覆盖再通过后的义务。
- quote 准确；无例外、无表格、无继承。

### 2. `external-audit-2c909fdd678bf17901678bf5c6680131-a50-p0-root-121`

- **裁决：corrected**。
- modality 由 `other` 改为 `permission`；actor 由“政府”改为“香港特别行政区行政长官”。
- action_key 由整句残片改为“解散立法会”。
- 条件明确保留两类择一触发事由，以及共同条件“经协商仍不能取得一致意见”。不拆分为两条，避免丢失共同程序条件；条件文本中保留“或者”，不能误读为同时满足。
- quote 准确；无例外、无期限、无表格、无继承。

### 3. `external-audit-2c909fdd678bf17901678bf5c6680131-a50-p1-root-122`

- **裁决：corrected**。
- modality 保持 `duty`；actor 改为“香港特别行政区行政长官”。
- action_key“征询行政会议的意见”完整；条件为“解散立法会前”。
- 程序时点不是期限，`time_scope` 保持为空。quote 准确；无例外、无表格、无继承。

### 4. `external-audit-2c909fdd678bf17901678bf5c6680131-a50-p1-root-123`

- **裁决：corrected**。
- modality 由 `other` 改为 `prohibition`，规范化为“在其一任任期内再次解散立法会”的禁止。
- actor 改为“香港特别行政区行政长官”；条件为“本任期内已解散立法会一次”，`time_scope` 改为“一任任期”。
- 该句与同款征询义务相互独立，不合并。quote 准确；无例外、无表格、无继承。

### 5. `external-audit-2c909fdd678bf17901678bf5c6680131-a51-p0-root-124`

- **裁决：corrected**。
- modality 由 `other` 改为 `permission`；actor 改为“香港特别行政区行政长官”。
- action_key 改为“向立法会申请临时拨款”；条件为“香港特别行政区立法会拒绝批准政府提出的财政预算案”。
- 当前 quote 是第51条首句的准确子串；第二句已由 `a51-p0-root-125` 独立覆盖，故不扩大 quote、不合并。
- 无例外、无期限、无表格、无继承。

## 需工程修复清单

1. 主体解析：第49条“未标明”及第50、51条“政府”均应解析为行政长官，不能把政府提出的法案误作行为主体。
2. 模态解析：补充“可”对应 `permission`；“只能……一次”应转写为 `prohibition` 并保留次数限制，而非落入 `other`。
3. 动作字段：第50、51条 action_key 不得包含条号和整句条件；条件字段也不得重复完整行为。
4. 时间范围：第50条第二款“一任任期”应进入 `time_scope`；第49条三个月发回期限与一个月签署期限均应保留。
5. 拆分策略：第50条首句的或择一事由共享主体、行为与协商失败条件，保留一条并显式保留“或者”；第49条句末“或”是履行方式，不拆义务。
6. 第49条前半句“可在三个月内将法案发回立法会重议”另有独立许可内容，本切片ID未覆盖；如需全条覆盖，应另行补抽，不能并入当前的再通过后义务。

## 需仲裁清单

无。5项均有明确条文文本支持，无需升级为 `needs_legal_review`。
