# Round 2：逐条解决剩余规范审计问题

## 目标

1. 为 957 个外部法依赖建立法源图谱；
2. 关闭 2 个 major 历史记录；
3. 将外部引用分类器召回率提升到 90% 以上、精确率保持 80% 以上；
4. 逐条复核 26,878 个规范实例；
5. 补充至少 60 个真实案例真阳性；
6. 完成全量测试、Lean 重建和发布。

## 法律专家配置

- Orca 终端直接运行 OpenCode CLI；
- 模型：`opencode-go/deepseek-v4.1-flash`；
- 思考强度：`--variant max`；
- 自动批准工具权限：`--auto`；
- 启动器：`reviews/round2/run_expert.ps1`。

## 外部依赖图谱

- 切片：`reviews/round2/external-graph/slices/`，共 8 片，957 条；
- 结果：`reviews/round2/external-graph/results/`；
- 汇总：`python tools/aggregate_round2_external_graph.py`；
- 图谱输出：`data/semantic/external-graph.json`。

## 全量规范复核

- 切片：`reviews/round2/norm-review/slices-compact/`，共 269 片，每片 100 条紧凑字段；
- 结果：`reviews/round2/norm-review/results/`，文件名 `norm-c*.jsonl`；
- 汇总：`python tools/aggregate_norm_reviews.py`；
- 汇总输出：`reviews/round2/norm-review-summary.json`。

## 其他任务

- major 关闭：`reviews/round2/specs/major-closure.md`；
- 分类器召回：`reviews/round2/specs/classifier-recall.md`；
- 真实案例：`reviews/round2/specs/real-cases.md`。
