# 真阳性回归与负例回归评估

- 生成日期：2026-12-14
- 检测器模块：`cnlaw/semantic_detectors.py`（核心模块 `cnlaw/semantic_audit.py` 未修改）
- 真阳性用例：36（覆盖 9 类故障）
- 已裁决负例：2204

## 真阳性用例覆盖

| 故障族 | 用例数 | 已检出 |
| --- | --- | --- |
| amount_bound_inversion | 4 | 4 |
| dangling_internal_reference | 4 | 4 |
| definition_conflict | 4 | 4 |
| definition_cycle | 3 | 3 |
| duplicate_norm | 4 | 4 |
| duty_prohibition_conflict | 4 | 4 |
| external_dependency | 5 | 5 |
| permission_prohibition_conflict | 4 | 4 |
| time_bound_inversion | 4 | 4 |

全部 36 个真阳性均被检出：36/36，漏检 无。

## 缺陷检测混淆矩阵（36 真阳性 ∪ 2204 负例）

| | 预测为缺陷 | 预测为无缺陷 |
| --- | --- | --- |
| 实际为缺陷 | TP=36 | FN=0 |
| 实际无缺陷 | FP=0 | TN=2204 |

- 精确率 Precision = 1.0
- 召回率 Recall = 1.0
- 准确率 Accuracy = 1.0

## 2204 负例回归

- 负例总数：2204
- 按规则：{"applicable_modal_conflict": 18, "definition_conflict": 1, "external_reference": 1165, "repeated_norm_template": 1020}
- 被缺陷检测栈复现：0
- 结论：通过（缺陷类误报 0，未失控）

## 外部法依赖（独立 advisory 流，external-policy-1.0.0 已集成）

- 已标注真阳性 957，真阴性 1165
- 当前分类器：TP=130、FN=827、FP=39、TN=1126
- Precision=0.7692，Recall=0.1358
- 在 2204 负例中仍被外部候选复现：39

`external_reference` 是人工复核候选而非缺陷；协调者已应用 `external-policy-1.0.0` 的 35 条改判，
本组指标基于更新后的黄金集（negative_regression_cases=2204、positive_cases=957）复跑。

## 全量语料（检测器直跑，不依赖 core audit）

- 规范实例：26320，定义：196
- 冲突：0，重复：0，定义冲突：0，定义循环：0
- 金额倒置：0，期限倒置：0，悬空引用：0
- 外部法依赖候选：1064
