# 贡献指南

欢迎贡献，但请先理解本项目的证明边界：Lean 验证机械性质，不替代法律意见。

## 提交新法律版本

1. 在 `data/manifest.json` 增加官方 ID 和详情页；
2. 运行 `python -m cnlaw.cli fetch`；
3. 运行 `python -m cnlaw.cli normalize`；
4. 检查 `data/reports/report.json`；
5. 运行 `python -m cnlaw.cli generate`；
6. 运行 `lake build`；
7. 提交原始 DOCX、规范化 JSON、报告和生成的 Lean 数据。

## 修改检查规则

- 新规则必须有单元测试；
- 必须有至少一个坏数据样本和一个好数据样本；
- 如果规则生成 Lean 定理，必须增加变异测试；
- 不得使用 `sorry`、`native_decide` 或额外公理。

## 法律语义问题

请勿把语义争议直接标记为机械错误。此类问题应记录为 `review`，并附官方原文和解释理由。
