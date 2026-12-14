# 行政许可法第58条专家裁决实现报告

- 关联裁决：`reviews/legal-experts/ambiguity-58.md/json`
- 关联候选：`external-01:EXT-0049`（2003 版）、`external-01:EXT-0072`（2019 版）
- 日期：2026-12-14

## 一、裁决结论

行政许可法第58条**第一款的“法律、行政法规另有规定的，依照其规定”仅例外于同款两类收费**（实施行政许可、对行政许可事项进行监督检查），**不覆盖第二款**“行政机关提供行政许可申请书格式文本，不得收费”，也不覆盖第三款经费保障规定。

- 第二款不是“允许另有规定”，而是独立、确定、无例外的禁止。
- 第二款不得继承第一款的保留型外部引用或例外。
- 2003 版与 2019 版第五十八条文字完全相同，适用同一作用域。
- 两条候选最终裁定为 `model_artifact`、严重度 `minor`、置信度 `high`。

## 二、代码实现

在 `cnlaw/reference_classifier.py` 中新增：

1. `article_58_exception_scope()`：
   - `applies_to_paragraphs = ["58.1"]`
   - `does_not_apply_to_paragraphs = ["58.2", "58.3"]`
   - `inheritance = "paragraph_local_only"`
   - `external_source_types = ["法律", "行政法规"]`
   - `kind = "external_exception"`、`confidence = "high"`
2. `article_58_paragraphs(document_id)`：返回 58.1/58.2/58.3 三款记录；58.2 明确 `external_reference=false`、`inherits_exception=false`、`exception_ids=[]`。
3. `ReferenceClassification.exception_scope`：保留型外部例外片段携带作用域对象，`semantic_audit` 会把该字段写入外部依赖证据。

分类器对第二款原文“行政机关提供行政许可申请书格式文本，不得收费。”判为 `certificate_form`、`is_external=false`，且 `all_categories` 不含 `reservation`，因此不会从第一款继承外部依赖。

## 三、语义层处理

| 款 | 内容 | 外部依赖 | 例外继承 |
|---|---|---|---|
| 58.1 | 实施许可与监督检查不得收费（但书：法律、行政法规另有规定） | `reservation=true`（仅此款） | 作用域限于 58.1 |
| 58.2 | 提供申请书格式文本不得收费 | `false`（独立绝对禁止） | 禁止继承 |
| 58.3 | 所需经费列入预算并由财政保障 | `false` | 禁止继承 |

## 四、回归验证

`tools/build_ambiguity_58_regression.py` 读取 `data/semantic/inventory_v2.json` 中两版第58条的实际规范文本，逐款分类并核对作用域，结果写入 `reviews/engineering/ambiguity-58-regression.json`。

关键断言（两版均通过）：

- 第一款存在外部保留型依赖：`true`
- 第二款无外部依赖：`true`
- 第二款无继承例外：`true`
- 第三款无外部依赖：`true`
- 两版第二款文本完全一致：`true`
- 综合结果：`passed = true`

`tests/test_external_policy.py::Article58ExceptionScopeTests` 同时固化了上述断言。

## 五、验收状态

- 全量测试：`83 passed`。
- 语义审计：数据一致性错误 `0`，启发式复核 `0`，冻结负例 `40/40`，外部依赖候选 `1064`（未关闭外部依赖）。
- 两条候选的裁决已按所有权许可更新到 `reviews/semantic-candidate-review.json` 并重新生成黄金集（`verdict=model_artifact`、`severity=minor`、`confidence=high`）；协调者已按 `adjudication_policy=external-policy-1.0.0` 应用全部 35 条改判；建议清单见 `reviews/engineering/external-policy-relabels.json`。
