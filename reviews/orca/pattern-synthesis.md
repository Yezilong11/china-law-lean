# 候选复核结果模式综合（pattern synthesis）

- 分析对象：`reviews/semantic-candidate-review.json`（`results` 数组，全量 3,161）+ `reviews/orca/results/*.md`（逐切片人工报告）
- 复核依据：`docs/SEMANTIC_V2.md`、`cnlaw/semantic_extract.py`、`cnlaw/semantic_audit.py`、`reviews/orca/RUBRIC.md`
- 说明：本文件仅综合已完成的复核结果，不改动源码、inventory、报告或 Lean 文件。

## 一、核对口径与数据完整性

以 `reviews/semantic-candidate-review.json` 的 `results` 数组为权威数据源。**本次快照已完成全量聚合：3,161 个候选全部有结果，missing=0，allow_partial=false**，覆盖 18 个切片：

| 切片族 | 切片 | 候选数 |
|---|---|---:|
| 冲突 | conflicts | 19 |
| 外部法依赖 | external-01 … external-11 | 2,122 |
| 重复模板 | repeat-01 … repeat-05 / repeat-06 | 1,000 / 20 |
| **合计** | | **3,161** |

> 口径提示：顶层 `scope`（candidates 3,161 / reviewed 3,161 / missing 0）与 `summary` 已与 `results` 数组对齐。`data/semantic/gold/summary.json` 亦为 reviewed 3,161 / missing 0，可互证。早期版本（约 2,039/2,839/2,961）为分批推进中的中间态，本报告采用最终态。

## 二、总体统计

### 2.1 判定分布

| 判定 | 数量 | 占比 |
|---|---:|---:|
| `model_artifact` | 1,534 | 48.5% |
| `external_law_dependency` | 965 | 30.5% |
| `not_issue` | 660 | 20.9% |
| `ambiguity` | 2 | 0.1% |
| `confirmed_issue` | 0 | 0.0% |
| **合计** | **3,161** | 100% |

结论：**全量 3,161 项复核中没有任何真实规范冲突、定义冲突、循环或规则重复（confirmed_issue = 0）**。所有"问题"要么是抽取/匹配口径造成的 `model_artifact`，要么是需要结合外部法判断的真实依赖，要么是互斥条件/法定例外/平行立法导致的"不成立"。

### 2.2 严重度与置信度

| 严重度 | 数量 | 占比 | 分布说明 |
|---|---:|---:|---|
| `none` | 2,030 | 64.2% | not_issue、真外部依赖，及少量 model_artifact |
| `minor` | 1,129 | 35.7% | 抽取/归属/口径类 model_artifact |
| `major` | 2 | 0.06% | REP-0001（承担赔偿责任 通用后果过粗）、REP-0019（a111 主体错标+动作残片） |
| `blocking` | 0 | 0.0% | — |

置信度：`high` 2,923（92.5%）、`medium` 238（7.5%）、`low` 0。`needs_adjudication`（待外部/人工仲裁）= 967。

### 2.3 按规则 × 判定

| 规则 | 候选 | not_issue | model_artifact | external_law_dependency | ambiguity |
|---|---:|---:|---:|---:|---:|
| `external_reference` | 2,122 | 105 | 1,050 | 965 | 2 |
| `repeated_norm_template` | 1,020 | 542 | 478 | 0 | 0 |
| `applicable_modal_conflict` | 18 | 13 | 5 | 0 | 0 |
| `definition_conflict` | 1 | 0 | 1 | 0 | 0 |
| **合计** | **3,161** | **660** | **1,534** | **965** | **2** |

### 2.4 按切片 × 判定

| 切片 | 候选 | not_issue | model_artifact | external_law_dependency | ambiguity |
|---|---:|---:|---:|---:|---:|
| conflicts | 19 | 13 | 6 | 0 | 0 |
| external-01 | 200 | 5 | 28 | 165 | 2 |
| external-02 | 200 | 1 | 24 | 175 | 0 |
| external-03 | 200 | 16 | 117 | 67 | 0 |
| external-04 | 200 | 0 | 70 | 130 | 0 |
| external-05 | 200 | 0 | 183 | 17 | 0 |
| external-06 | 200 | 0 | 152 | 48 | 0 |
| external-07 | 200 | 15 | 73 | 112 | 0 |
| external-08 | 200 | 0 | 96 | 104 | 0 |
| external-09 | 200 | 23 | 151 | 26 | 0 |
| external-10 | 200 | 8 | 92 | 100 | 0 |
| external-11 | 122 | 37 | 64 | 21 | 0 |
| repeat-01 | 200 | 60 | 140 | 0 | 0 |
| repeat-02 | 200 | 62 | 138 | 0 | 0 |
| repeat-03 | 200 | 160 | 40 | 0 | 0 |
| repeat-04 | 200 | 168 | 32 | 0 | 0 |
| repeat-05 | 200 | 78 | 122 | 0 | 0 |
| repeat-06 | 20 | 14 | 6 | 0 | 0 |

### 2.5 按文档（model_artifact 高发文档 Top）

| 文档 | model_artifact | 主要成因 |
|---|---:|---|
| criminal-law-2020 | 124 | 内部引用（"依照本法第X条定罪处罚"）误报 |
| external-audit-…4635be1b2873 | 124 | 证书/许可证名、附表碎片 |
| civil-code-2020 | 99 | 内部引用、条件误附 |
| criminal-law-2009 | 97 | 内部引用误报 |
| company-law-2023 | 74 | 内部引用、章程自治、模板过粗 |
| external-audit-…2c909fdd（2 部） | 69 / 69 | 证书名/附表 |
| civil-procedure-law-2023 | 65 | 内部引用、条件误附 |
| company-law-2013 / 2018 | 64 / 64 | 同 company-law-2023 |

> 说明：`external-audit-*` 是规范来源文档散列 ID，集中体现"证书名/附表碎片"两类外部依赖误报。

## 三、`model_artifact` 缺陷分类（可操作类型）

对 1,534 个 `model_artifact` 按**主缺陷标签**归并（external_reference 1,050 + repeated_norm_template 478 + conflicts/definition 6）。计数口径：外部依赖族按 `evidence`/`reasoning` 主标签自动归并，重复模板族沿用各切片人工报告细分；允许少量跨类重叠，下表已调平至合计 1,534。

| # | 缺陷类型 | 数量 | 代表 candidate_id | 根因 | 建议修复位置（函数） |
|---|---|---:|---|---|---|
| 1 | 内部引用误标 internal_reference_mislabel | 420 | EXT-0022, EXT-0024, EXT-0046, EXT-0098, EXT-0120, EXT-0178 | 外部引用触发正则把"本法/本条/本章/本节/前款/前条/第一审程序"当作外部法源 | `cnlaw/semantic_audit.py::audit()` 外部检测正则（约 217–219 行） |
| 2 | 模板粒度过粗 template_granularity_coarse | 356 | REP-0001, REP-0007, REP-0016, REP-0161 | `template.id` 只用 `modality + normalise_action(action)`，通用后果/动词把语义不同的规范并入同一模板 | `cnlaw/semantic_extract.py::extract_document()` 的 `template_id`（约 263 行）+ `normalise_action()`（128–131） |
| 3 | 附件/附表/表格碎片 appendix_table_fragment | 240 | EXT-0137…0162, REP-0169, REP-0193 | 资源税税目税率表单元格、"附件三"、决议标题、界别/名额、修正案标题被抽成"规范" | `cnlaw/semantic_extract.py::split_paragraphs()/split_clauses()`（81–96）+ `extract_document()` 段落循环（221–291） |
| 4 | 书名号内证书/表单名 cert_form_name | 162 | EXT-0034, EXT-0068, EXT-0191, EXT-0091 | 《爆破作业人员许可证》《居民身份证申领登记表》等自身设立证件/表单名被当法律名 | `cnlaw/semantic_audit.py::audit()` 外部检测正则（约 218）；加证书/表单白名单+法源后缀判定 |
| 5 | 普通提及/概括法律表述 generic_legal_mention | 159 | EXT-0002, EXT-0046, EXT-0047, EXT-0096 | "依照法律规定/依法/违反法律规定/依照法定程序"无可定位外部条文 | `cnlaw/semantic_audit.py::audit()` 外部检测正则（约 218 行） |
| 6 | 非法律自治文件 private_autonomy_doc | 48 | EXT-0146, EXT-0097, EXT-0154 | 公司章程/股东会决议/合同约定被当外部法源 | `cnlaw/semantic_audit.py::audit()` 外部检测正则（约 218） |
| 7 | 同句重复实例 sentence_duplicate | 45 | EXT-0013/0014, EXT-0021/0022, EXT-0166/0167 | 同一句被抽成多条规范（external-02 约 23 组） | `semantic_extract.py::extract_document()` 同句去重；`audit()` `exact_duplicate_norm`（212–215） |
| 8 | 条件/例外归属误标 condition_attachment_error | 37 | EXT-0010, EXT-0011, CF-0012, CF-0013 | 条件/例外从相邻款/项错误附加，或例外跨款配对 | `semantic_extract.py::condition_from_prefix()`（121–125）、`detect_exception()`（116–118）、`current_conditions` 传播（242–252）；`audit()::can_apply_together()`（80–97） |
| 9 | 动作键残片/截断 action_key_fragment | 32 | REP-0011, REP-0019, REP-0005(是单数) | `normalise_action` 把动作截成"根据改革发展的""根据""转让的""人"等残片 | `semantic_extract.py::normalise_action()`（128–131）、`modality_segments()`（141–169） |
| 10 | 废止/施行条款提及 repeal_commencement | 19 | EXT-0016, EXT-0068, EXT-0128 | "同时废止《…条例》"仅指立法清理对象 | `cnlaw/semantic_audit.py::audit()` 外部检测正则（约 218） |
| 11 | 无引用片段误挂 no_reference_span | 8 | EXT-0073, EXT-0082, EXT-0091 | 本句不含任何引用，因相邻上下文被误挂 | `semantic_extract.py::extract_document()`（259–291）；`audit()` 以 `norm_text()` 聚合致串味（41–48,217） |
| 12 | 主体误标 actor_mislabel | 3 | CF-0017, REP-0019, REP-0020 | "劳动者可以解除"标为用人单位；a111 备案审查机关被标为审查对象 | `semantic_extract.py::actor_from_clause()`（134–138）、`ACTOR_RE`（35–44） |
| 13 | 跨款误配 cross_paragraph_misalign | 2 | CF-0012, CF-0013 | 例外被跨款与另一款许可配对，未遵守 `inherited_from`/款号 | `semantic_audit.py::can_apply_together()`/`exception_blocks()`（67–97） |
| 14 | 模态误判 modality_misclass | 1 | CF-0009 | "（三）是否属于不应追究刑事责任的"审查清单项因含"不应"被判 prohibition | `semantic_extract.py::MODAL_PATTERNS`（45–50）、`modality_segments()` |
| 15 | 枚举范围丢失 enumeration_scope_loss | 1 | CF-0015 | "下列"编号项（经常项目13项/资本项目3项）未进入条件 | `semantic_extract.py::split_clauses()`/`condition_from_prefix()`；`pending_condition="下列"`（247–252） |
| 16 | 定义术语抽取错误 definition_term_extraction | 1 | CF-0019 | "前款""本条例"被当作被定义术语（实为指代/范围标记） | `semantic_extract.py::definition_term()`（172–177） |

合计 = 1,534（与总体一致）。

### 3.1 关键系统性风险提示

- **外部引用触发规则是最大误报源**：`semantic_audit.py:218` 的 `re.compile(r"《[^》]+》|法律规定|另有规定|依照.*法")` 同时命中内部引用、证书名、附表、普通提及、自治文件、废止条款，直接造成第 1/4/5/6/10/11 类共 **816** 项误报。**这是单点最高杠杆的修复。**
- **模板键粒度过粗**：`template_id` 不纳入主体/条件/对象，造成第 2 类 356 项 + 第 9 类 32 项假重复（REP-0001、REP-0019 被判 major）。
- **a111 备案审查主体系统性错标**（REP-0019/0020）：主体被标为"地方性法规/政府"而非审查机关（全国人大专门委员会/常委会工作机构、国务院备案审查工作机构），提示全库"备案审查"类条款可能同型缺陷，建议专项抽查。
- **附件/附表未隔离**：资源税法税目税率表、基本法附件三与修正案被逐格抽为规范，系统性虚增规范数与误报（第 3 类）。

## 四、`external_law_dependency` 细分（965 项真外部依赖）

按被援引法源类型细分（以 `evidence` 引文为准）：

| 引用来源类型 | 数量 | 说明与代表 |
|---|---:|---|
| 指名法律（法典/具体法律） | 220 | 《刑法》《民事诉讼法》《公司法》《证券法》《海洋环境保护法》等 |
| 指名行政法规/规章（具名条例、规定、办法、细则） | 41 | 《…条例》《…规定》《…办法》 |
| 行政法规/国务院规定（泛指） | 154 | "法律、行政法规""国务院规定""国务院财政部门规定" |
| 司法解释 | 0（明示）/ 少量隐含 | 语料正文少直接点名；部分"刑法关于…的规定"应在图谱登记时补注司法解释 |
| 原则性法律授权/委任 | 423 | "依照有关法律""依照法律规定""法律另有规定，从其规定""除法律另有规定外"——规范不自足，须结合被援引法源 |
| 外国法 | 8 | EXT-0064/0106/0118/0176（国籍、涉外管辖、外国公司设立） |
| 国际条约/互惠 | 36 | 民诉涉外编司法协助、判决/仲裁裁决承认与执行、互惠原则 |
| 无法定位 | 83 | "另有规定""有关法律"未列名，指向不可定位，建议保守登记为待补注 |
| **合计** | **965** | |

（"指名法律+指名法规"合计 261，是外部依赖图谱最需登记补注条项的核心集合。）

### 4.1 外部依赖治理要点

- 真外依赖**不是错误**，应登记被援引法源并补注具体条项（`docs/SEMANTIC_V2.md` 定位为"独立复核队列"）。
- **失效/被替代引用**需在法规时效层单独核查（例：《治安管理处罚条例》已被《治安管理处罚法》取代；某国务院规定名称疑脱字且已废止；《学位条例》由《学位法》取代）。语义层不判错，但图谱应标注现行对应法。
- **"原则性法律授权"与"普通提及"边界**存在跨批次口径不一致（external-01/02 曾把"依照法律、行政法规的规定确定"计为外部依赖，external-05/08 按 RUBRIC 从严记为 model_artifact / not_issue）。下一轮须统一口径，否则跨切片统计不可比。

## 五、下一迭代最优先修复的 10 项（按影响面 × 实现难度 × 回归风险排序）

排序原则：影响面（可消除误报数量）优先，其次实现难度低、回归风险可控。位置均指向 `cnlaw/`。

| 排名 | 修复项 | 影响面 | 难度 | 回归风险 | 修复位置（函数） |
|---:|---|---|---|---|---|
| 1 | 重构外部引用触发：排除内部引用（本法/本条/本章/前款）、证书/表单书名号、附表/附件区域、普通提及、自治文件 | ≈816 项（第1/4/5/6/10/11类） | 中 | 中（需回归确认不漏真依赖） | `semantic_audit.py::audit()` 约 217–219；可新增 `classify_external_reference()` |
| 2 | 模板键纳入主体/条件/对象，或要求同 (article,suffix) 才判重复 | 356 项（第2类） | 中 | 中（候选数会下降，需校准阈值） | `semantic_extract.py::extract_document()` 263；`normalise_action()` 128–131 |
| 3 | 抽取阶段隔离附表/附件/决议标题/表格单元格 | 240 项（第3类） | 中 | 低-中（改抽取边界，影响面明确） | `semantic_extract.py::split_paragraphs()/split_clauses()` 81–96；`extract_document()` |
| 4 | 证书/许可证/表单名白名单 + 法源后缀判定（法/法典/条例/规定/办法） | 162 项（第4类） | 低 | 低 | `semantic_audit.py::audit()` 约 218 |
| 5 | 概括表述降级为普通提及 | 159 项（第5类） | 低 | 低 | `semantic_audit.py::audit()` 约 218 |
| 6 | 条件/例外按 `inherited_from`、款号、项号约束；同句去重 | 37（第8类）+ 2（跨款）+ 45（同句重复） | 中-高 | 中（影响冲突检测核心） | `semantic_extract.py::condition_from_prefix()/detect_exception()`（116–125,242–252）；`semantic_audit.py::can_apply_together()`（80–97） |
| 7 | 非法律自治文件与废止条款不计外部依赖 | 48 + 19 项（第6/10类） | 低 | 低 | `semantic_audit.py::audit()` 约 218 |
| 8 | 修正动作键切分，剔除残片/截断/列表项/保留语 | 32 项（第9类） | 低-中 | 低 | `semantic_extract.py::normalise_action()`（128–131）、`modality_segments()`（141–169） |
| 9 | 主体标注修正（劳动者解除/a111 备案审查机关）并专项抽查 | 3 项 + 系统性风险 | 中 | 中 | `semantic_extract.py::actor_from_clause()`（134–138）、`ACTOR_RE`（35–44） |
| 10 | 定义术语取"所称/是指"后词，拒绝"前款/本条例"；模态排除"是否属于不应"清单项 | 1 + 1 项 + 定义质量 | 低 | 低 | `semantic_extract.py::definition_term()`（172–177）、`MODAL_PATTERNS`（45–50） |

## 六、黄金标注集与回归测试集结构建议

> 现状：仓库已有 `data/semantic/gold/{candidates,regression_negatives,regression_positives,summary}.jsonl`，由 `tools/aggregate_orca_reviews.py` + `tools/build_gold_dataset.py` 从复核结果生成（当前 reviewed 3,161 / missing 0；负例 2,194、正例 967）。下述建议是在既有结构上的**增量增强**，不重建。

### 6.1 黄金标注集（gold set）

在现有 `candidates.jsonl` 上补充"缺陷子类型/外部来源类型"字段，并按缺陷类型分文件：

```
data/semantic/gold/
  candidates.jsonl            # 现有：全部候选裁决，新增 defect_type / external_source_type
  defects/
    internal_reference.jsonl  template_coarse.jsonl      appendix_table.jsonl
    cert_form_name.jsonl      generic_mention.jsonl      condition_attachment.jsonl
    action_fragment.jsonl     actor_mislabel.jsonl       sentence_duplicate.jsonl
    definition_term.jsonl
  external/
    named_law.jsonl   admin_regulation.jsonl  reservation.jsonl
    unnamed_delegation.jsonl  treaty.jsonl    foreign_law.jsonl  unlocatable.jsonl
  regression_negatives.jsonl  # 现有，按缺陷类型打标签
  regression_positives.jsonl  # 现有，按外部来源类型打标签
  summary.json                # 现有，增加 per_defect_type 统计
  ledger.json                 # 新增：标注人/日期/版本/争议
```

统一字段（在现有 18 字段基础上增补）：`defect_type`、`external_source_type`、`reference_target`（被援引法源名，外部依赖用）、`span{start,end}`、`annotator`、`reviewed_at`。

分层抽样建议（每类 ≥ N 以稳定统计）：

| 缺陷/来源类型 | 目标样本量 | 说明 |
|---|---:|---|
| 内部引用 / 模板过粗 / 附表碎片 / 证书名 / 普通提及 | 各 50 | 外部依赖与重复模板最大误报面 |
| 自治文件 / 同句重复 / 条件误附 / 动作残片 | 各 30–48 | 覆盖抽取与归属缺陷 |
| 主体错标 / 跨款 / 模态 / 枚举 / 术语抽取 | 各 15–30 | 冲突与定义核心 |
| 指名法律 / 行政法规 / 保留 / 授权 / 条约 / 外国法 / 无法定位 | 各 20–30 | 外依赖七类全覆盖 |

### 6.2 回归测试集（regression set）

- **冻结负例**：现有 `data/semantic/negative_cases.json` 40 例 + `regression_negatives.jsonl` 2,194 例。应把本报告第三节每类代表 `candidate_id` 的最小复现作为"金标准子集"，要求 `negative_regression.passed == total`（`semantic_audit.py::audit()` 276–309）。
- **按缺陷类型的断言**（新增 `tests/test_semantic_patterns.py`）：
  - `internal_reference` 不得进入 `external_law_dependency` 队列；
  - 证书/表单书名号不得进入外部依赖队列；
  - 附表/附件区域不产生规范实例；
  - 同 `template.id` 的实例若跨不同 (article,suffix) 且主体/条件不同，不得判 `repeated_norm_template`；
  - a111、"劳动者可以解除"等主体抽取值断言；
  - 定义术语不得为"前款/本条例"。
- **指标门禁**（CI，跑 `python -m cnlaw.cli semantic-verify` + `python -m unittest discover -s tests -v`，再 `tools/aggregate_orca_reviews.py` + `tools/build_gold_dataset.py`）：
  - 黄金集噪声率（model_artifact 中真依赖数 / 总真依赖）≤ 阈值；
  - 各缺陷类型上误报消除率与真依赖召回率同时达标（混淆矩阵）；
  - `data_consistency` = 0、冻结负例 100% 通过、`summary.json` 的 missing=0。
- **版本化**：gold/regression 随 `SEMANTIC_V2` schema 版本打 tag；每次提取/审计规则变更先跑回归，断言全量 3,161 覆盖。

## 七、简短结论

1. 全量 3,161 项复核中 **0 个真实法律冲突**；48.5% 为抽取/匹配工具造成的 `model_artifact`，30.5% 为真实外部法依赖，20.9% 为不成立。
2. 误报高度集中：外部引用触发正则（内部引用/证书名/附表/普通提及/自治/废止）≈816 项、模板键过粗 356 项、附件表格碎片 240 项——前三项覆盖过半 `model_artifact`。
3. 真外部依赖以"指名法律 + 原则性法律授权 + 行政法规"为主体（261 / 423 / 154），另有 36 项国际条约、8 项外国法；需在图谱层补注被援引法源与时效。
4. 最高杠杆的单点修复是 `cnlaw/semantic_audit.py::audit()` 的外部引用触发逻辑；其次是 `semantic_extract.py` 的模板键与附表隔离。
5. 既有 `data/semantic/gold/` 与 `tools/build_gold_dataset.py` 已具备回归基础设施；下一轮应先统一"原则性授权 vs 普通提及"口径，再据此按缺陷类型分层强化黄金集与 CI 门禁。
