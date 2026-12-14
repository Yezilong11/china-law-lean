# c151-micro-06 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[c151-micro-06.jsonl](<reviews/round2/norm-review/slices-compact/c151-micro-06.jsonl>) 全部 **5** 个实例，均为《中华人民共和国香港特别行政区基本法》第30条第二句、第31条及第32条首句。
- 已用 Python 按 `norm_id` 流式过滤 [inventory_v2.json](<data/semantic/inventory_v2.json>)（38,169,454 字节，未整文件载入），并按条号过滤 [normalized 文档](<data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>) 第30—32条。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告不直接覆盖本片正文条款；本片重点复核了主体错配、法源冒充主体、整句自指条件、但书作用域及阶段误标。
- 引文与元数据校验：**5/5** 原 `quote` 与 normalized 条文连续子串、inventory `span.quote` 及 `quote_sha256` 一致；5条均为 `region=main`、`table={}`，无需修正引文或表格元数据。
- 官方文本链接取自 normalized 文档登记的 `source.detail_url`：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。本轮未访问外网，未猜造法条或URL。
- 仅写入本报告及 [c151-micro-06.jsonl](<reviews/round2/norm-review/results/c151-micro-06.jsonl>)，未修改 inventory、黄金集、源码、normalized 或其他切片。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 5 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

| 置信度 | 数量 |
|---|---:|
| high | 5 |
| medium | 0 |
| low | 0 |

## 三、逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作 |
|---:|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf5c6680131-a30-p0-root-75` | external-audit-2c909fdd678bf17901678bf5c6680131 / 30 | corrected | high | prohibition / 任何部门或个人 / 以任何理由侵犯居民的通讯自由和通讯秘密 / general |
| 2 | `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-76` | external-audit-2c909fdd678bf17901678bf5c6680131 / 31 | corrected | high | right / 香港居民 / 在香港特别行政区境内迁徙的自由和移居其他国家和地区的自由 / general |
| 3 | `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-77` | external-audit-2c909fdd678bf17901678bf5c6680131 / 31 | corrected | high | right / 香港居民 / 旅行和出入境的自由 / general |
| 4 | `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-78` | external-audit-2c909fdd678bf17901678bf5c6680131 / 31 | corrected | high | permission / 有效旅行证件的持有人 / 自由离开香港特别行政区，无需特别批准 / general |
| 5 | `external-audit-2c909fdd678bf17901678bf5c6680131-a32-p0-root-79` | external-audit-2c909fdd678bf17901678bf5c6680131 / 32 | corrected | high | right / 香港居民 / 有信仰的自由 / general |

## 四、字段复核要点

1. **modality**：第30条禁止规范保留 `prohibition`；第31条迁徙/移居、旅行/出入境及第32条信仰自由改为 `right`；第31条“可自由离开……无需特别批准”改为 `permission`。
2. **actor_role**：第30条补全“任何部门或个人”；第31、32条权利/许可主体分别为“香港居民”或“有效旅行证件的持有人”，纠正“国家”“法律”“未标明”。
3. **action_key**：删除“第三十一条”“第三十二条”等条号污染和主体/例外粘连；完整保留迁徙、移居、旅行、出入境、离开及无需特别批准的内容。
4. **stage**：第30条由 `investigation` 改为 `general`；调查只是但书例外情境。其余四条 `general` 正确。
5. **conditions/exceptions**：第30条将依法检查通讯的但书移入 `exceptions`；第31条离开许可保留“持有有效旅行证件”条件和“受到法律制止”例外；其他整句自指条件清空。
6. **time_scope/inherited_from/table/quote**：五条 `time_scope=""`、`corrected_inherited_from=[]`；均无需继承其他实例。五条 `table={}`、原引文准确，`corrected_quote=null`。
7. **拆分/合并/拒绝**：五条均为有效规范，不拒绝。同一主体、同一模态、同一适用框架的并列自由/权利保留为复合命题；不同条句之间不合并。

## 五、需工程修复清单

- `external-audit-2c909fdd678bf17901678bf5c6680131-a30-p0-root-75`：模板改为 `prohibition / 任何部门或个人 / 以任何理由侵犯居民的通讯自由和通讯秘密 / general`；conditions=`[]`；exceptions=`因公共安全和追查刑事犯罪的需要，由有关机关依照法律程序对通讯进行检查`；time_scope=`""`；inherited_from=`[]`。
- `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-76`：模板改为 `right / 香港居民 / 在香港特别行政区境内迁徙的自由和移居其他国家和地区的自由 / general`；conditions=`[]`；exceptions=`[]`；time_scope=`""`；inherited_from=`[]`。
- `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-77`：模板改为 `right / 香港居民 / 旅行和出入境的自由 / general`；conditions=`[]`；exceptions=`[]`；time_scope=`""`；inherited_from=`[]`。
- `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-78`：模板改为 `permission / 有效旅行证件的持有人 / 自由离开香港特别行政区，无需特别批准 / general`；conditions=`持有有效旅行证件`；exceptions=`受到法律制止`；time_scope=`""`；inherited_from=`[]`。
- `external-audit-2c909fdd678bf17901678bf5c6680131-a32-p0-root-79`：模板改为 `right / 香港居民 / 有信仰的自由 / general`；conditions=`[]`；exceptions=`[]`；time_scope=`""`；inherited_from=`[]`。

## 六、需仲裁清单

- 无。五条规范语义、主体、但书及粒度判断均有明确条文依据，置信度均为 high。

## 七、逐条证据

### external-audit-2c909fdd678bf17901678bf5c6680131-a30-p0-root-75

- verdict: `corrected`
- confidence: `high`
- official_url: https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131
- 第30条第二句是通讯自由和通讯秘密的禁止规范，modality=prohibition正确；施为主体是“任何部门或个人”，原actor=个人遗漏“任何部门”。action_key完整，保留“以任何理由”的禁止范围。
- stage应为general：调查仅是但书中依法检查通讯的例外情境，不是禁止规范的作用阶段。conditions清空；将“因公共安全和追查刑事犯罪的需要，由有关机关依照法律程序对通讯进行检查”移入exceptions；time_scope=""、priority=""、inherited_from=[]。
- 依据：normalized 第30条；inventory_v2对应span 26-92。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
- 拆分/合并/拒绝：不拆；不与同条root-74的通讯自由权利确认句合并；拒绝=否。

### external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-76

- verdict: `corrected`
- confidence: `high`
- official_url: https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131
- 第31条首句确认香港居民的迁徙自由和移居自由，modality应由other改为right，actor_role应由国家改为香港居民；action_key删除条号并完整保留两项自由。
- 原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、priority=""、inherited_from=[]均适当。
- 依据：normalized 第31条；inventory_v2对应span 0-41。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
- 拆分/合并/拒绝：迁徙与移居两项自由具有同一主体、同一权利模态和同一适用框架，单条可无损承载，不拆；不与root-77的旅行出入境自由或root-78的离开许可合并；拒绝=否。

### external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-77

- verdict: `corrected`
- confidence: `high`
- official_url: https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131
- 第31条第二句确认香港居民的旅行和出入境自由，modality应由other改为right，actor_role应由国家改为香港居民；action_key删除主体重复，保留完整自由内容。
- 原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、priority=""、inherited_from=[]均适当。
- 依据：normalized 第31条；inventory_v2对应span 41-56。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
- 拆分/合并/拒绝：旅行与出入境自由并列于同一权利命题，不拆；不与root-76或root-78合并；拒绝=否。

### external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-78

- verdict: `corrected`
- confidence: `high`
- official_url: https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131
- 第31条第三句以“可自由离开……无需特别批准”配置离开香港特别行政区的许可，modality应由other改为permission；actor_role应为有效旅行证件的持有人，原“法律”只是例外依据而非主体。
- action_key删除主体和例外粘连，保留“自由离开香港特别行政区，无需特别批准”；conditions只保留持有有效旅行证件，exceptions保留受到法律制止；stage=general、time_scope=""、priority=""、inherited_from=[]。
- 依据：normalized 第31条；inventory_v2对应span 56-96。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
- 拆分/合并/拒绝：“无需特别批准”是同一离开许可的规范内容，不另拆；不与root-77的旅行出入境自由合并；拒绝=否。

### external-audit-2c909fdd678bf17901678bf5c6680131-a32-p0-root-79

- verdict: `corrected`
- confidence: `high`
- official_url: https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131
- 第32条首句确认香港居民的信仰自由，modality应由other改为right，actor_role应由未标明改为香港居民；action_key删除条号，保留“有信仰的自由”。
- 原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、priority=""、inherited_from=[]均适当。
- 依据：normalized 第32条；inventory_v2对应span 0-17。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
- 拆分/合并/拒绝：不拆；不与同条第二款root-80的宗教信仰及宗教活动自由合并，root-80不在本切片；拒绝=否。
