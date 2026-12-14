# 黄金标注集与回归集

## 目标

把多智能体候选复核结果固化为可复现、可仲裁、可用于回归测试的数据集。

当前完整规模：3,161 个候选、2,204 个负例、957 个正例或外部复核例。已应用 `external-policy-1.0.0` 的 35 条仲裁建议。

## 文件

- `data/semantic/gold/candidates.jsonl`：全部候选的裁决、证据、置信度、严重度、受影响规范 ID 和复核状态。
- `data/semantic/gold/regression_negatives.jsonl`：`model_artifact` 与 `not_issue` 负例。
- `data/semantic/gold/regression_positives.jsonl`：`confirmed_issue`、`ambiguity` 与 `external_law_dependency` 正例或待外部复核例。
- `data/semantic/gold/summary.json`：覆盖与分布统计。
- `data/semantic/gold/adjudication-log.json`：35 条外部政策仲裁记录。

## 裁决状态

- `accepted`：高置信度且无重大争议。
- `closed_fixed`：历史 major 缺陷已由当前代码和库存确认修复。
- `needs_human_review`：低置信度或 blocking/major 级问题。
- `needs_external_review`：真实歧义或外部法依赖。
- `insufficient_evidence`：证据不足。

## 构建

```bash
python tools/aggregate_orca_reviews.py
python tools/build_gold_dataset.py
```

最终构建不带 `--allow-partial`，要求 3,161 个候选全部有结果。

## 使用

- 抽取器/审计器修复后，负例不得再次复现。
- 正例必须继续被检出，不得通过压制所有候选来降低误报。
- 每个回归用例应保留 `review_key`、受影响规范 ID 和原始证据。
