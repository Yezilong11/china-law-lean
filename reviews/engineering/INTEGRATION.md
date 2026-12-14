# 工程 worker 集成清单

## 文件所有权

| Worker | 负责文件 | 不负责 |
|---|---|---|
| external-policy-impl | `reference_classifier.py`、`semantic_audit.py`、`semantic_model.py`、相关测试、黄金集第58条裁决 | `semantic_extract.py` |
| major-defects-impl | `semantic_extract.py`、major-defects 回归测试 | 分类器、审计器、模型 |
| skipped-fragments-impl | 新建 `semantic_regions.py`、区域回归测试、集成补丁建议 | 不直接改 `semantic_extract.py`/`semantic_model.py` |
| positive-regression | 正例数据、正例测试、评估报告 | 核心模块 |

## 集成顺序

1. 合并 external-policy 的分类器、审计器和模型修改。
2. 合并 major-defects 的抽取器修改。
3. 将 skipped-fragments 的 `semantic_regions.py` 接入抽取器。
4. 运行 positive-regression；若真阳性漏报，按报告修补审计器。
5. 重新生成 inventory、审计报告、黄金集、HTML 报告和 Lean 语义模块。
6. 运行全量 Python 测试和 Lean 构建。
7. 更新文档并发布。

## 验收门槛

- 数据一致性错误：0；
- 第58条两条候选不再标记为未决歧义；
- 第111条和劳动合同法16条断言全部通过；
- 812个应恢复碎片按规范/定义/证据正确分类；
- 真阳性全部检出；
- 2194个负例不回归；
- Python 测试全部通过；
- Lean 构建全部通过。

## 中间回归注意

- 刑法 2009/2020 第 81 条曾触发 C29/C32，需恢复条件互斥或程序阶段判断。
- 商标法实施条例第 92 条曾出现跨款例外错配，需按 `inherited_from` 约束配对。
- 未确认的 `applicable_modal_conflict` 应保持 `review`，不得因真阳性测试改成 `error`。

## 最终集成状态

- 区域模块已接入 `semantic_extract.py` 与 `semantic_audit.py`；
- 规范实例 24,835，定义 485，结构噪声 108，证据成员 76；
- 全量规范复核 26,878/26,878，269/269 切片；
- 数据一致性错误 0，启发式复核 0，旧负例 40/40；
- 黄金负例 2,204，真阳性 36/36；
- Python 测试 106 项通过；
- Lean 构建 334 个任务通过；
- 第58条两条歧义已改判为 model_artifact；
- 35 条外部政策仲裁已应用。
