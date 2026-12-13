# 多智能体复核中间报告

更新时间：2026-12-13

## 当前进度

- 候选总数：3,161
- 已复核：3,161
- 未复核：0
- 验证错误：0

## 已完成批次

| 批次 | 数量 | 主要结论 |
|---|---:|---|
| conflicts | 19 | 13 not_issue，6 model_artifact，0 confirmed_issue |
| repeat-01 | 200 | 60 not_issue，140 model_artifact，0 confirmed_issue |
| repeat-02 | 200 | 62 not_issue，138 model_artifact，0 confirmed_issue |
| external-01 | 200 | 165 external_law_dependency，28 model_artifact，2 ambiguity，5 not_issue |
| repeat-04 | 200 | 168 not_issue，32 model_artifact |
| repeat-03 | 200 | 160 not_issue，40 model_artifact |
| repeat-05 | 200 | 78 not_issue，122 model_artifact |
| external-02 | 200 | 175 external_law_dependency，24 model_artifact，1 not_issue |

## 汇总判定

| 判定 | 数量 |
|---|---:|
| confirmed_issue | 0 |
| model_artifact | 1,534 |
| not_issue | 660 |
| external_law_dependency | 965 |
| ambiguity | 2 |
| insufficient_evidence | 0 |

## 已确认的主要模式

1. **互斥条件误报**：有仲裁协议不得起诉与无仲裁协议可以起诉不是冲突。
2. **法定例外误报**：一般禁止与明文例外可以并存，例外只在所属条款内配对。
3. **平行立法误报**：相同套语适用于不同文书、对象、公司类型或程序，不是规则重复。
4. **模板粒度过粗**：仅共享受理、赔偿、起诉、刑责套语等动作短语，不等于共享完整规范。
5. **内部引用误报**：依照本法、本章、本节不是外部法依赖。
6. **普通提及**：依法、依照法定程序未指向可定位外部法条时，不构成具体外部依赖。
7. **条件或例外误附**：相邻款项的条件被错误附加到不含外部引用的规范。
8. **定义术语抽取**：前款、本条例是指代或范围标记，不是被定义术语。

## 已预生成证据

剩余 14 个切片的可读证据文件已全部生成到 `reviews/orca/work/`，worker 恢复后可直接读取，无需重新解析 50 MB inventory。

## 模型切换与恢复

已确认此前卡住的是 OpenCode 默认免费模型。4 个 stalled workers 已停止，repeat-03、repeat-04、external-02 已使用 `opencode-go/deepseek-v4.1-flash` 重试，并新增 repeat-05。新 worker 已正常产生模型输出，无 stalled 标记。

## v3 改进结果

- 规范实例：26,617；
- 定义：196；
- 隔离附表/附件碎片：1,009；
- 数据一致性错误：0；
- 启发式复核候选：0；
- 外部法依赖候选：1,569；
- 旧负例回归：40/40；
- Python 测试：40 项通过；
- Lean 构建：334 个任务通过；
- 黄金集：3,161 个候选全部入库；
- 可查询入口：`python -m cnlaw.cli semantic-query`；
- 可浏览报告：`python -m cnlaw.cli semantic-report`；
- 黄金集校验：`python -m cnlaw.cli gold-verify`。
