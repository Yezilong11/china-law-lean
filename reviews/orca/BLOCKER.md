# Orca 复核调度阻塞报告

> 2026-12-13 23:35 更新：已确认根因是 OpenCode 默认免费模型队列。4 个 stalled workers 已停止，repeat-03、repeat-04、external-02 已按原 Task 使用 `opencode-go/deepseek-v4.1-flash` 重试；repeat-01 结果完整保留。Goal 已恢复。

## 阻塞条件

以下 4 个 OpenCode worker 已连续多轮无模型输出，Orca 均标记：

> working, but no model output ... (likely stuck waiting on the model provider)

| Dispatch | 切片 | 最后模型输出时间 | 状态 |
|---|---|---|---|
| `ctx_eace6d96b79d` | repeat-01 | 2026-12-13T14:31:46Z | live / stalled |
| `ctx_bf2ac966fdba` | repeat-03 | 2026-12-13T14:31:57Z | live / stalled |
| `ctx_c9f14acfe237` | repeat-04 | 2026-12-13T14:31:53Z | live / stalled |
| `ctx_471a74f71009` | external-02 | 2026-12-13T14:32:59Z | live / stalled |

已发送收尾邮件，但 OpenCode 不支持 `--interrupt`，邮件只能在当前模型轮次结束后处理。

## 已完成

- conflicts：19
- repeat-01：200（结果已落盘，worker 未结束）
- repeat-02：200
- external-01：200
- 合计：619 / 3,161

## 未完成

- 2,542 个候选尚未复核。
- repeat-03 已完成分析并写好生成脚本，但尚未运行脚本落盘。
- repeat-04、external-02 尚未落盘。

## 安全约束

Orca 指南要求：silence、timeout 或 unverifiable liveness 不能证明 worker 已退出，也不能授权自动停止、重启或重复启动。因此当前不执行 `worker-stop`、不重启 Orca、不重复派发同一切片。

## 恢复建议

1. 检查并恢复 OpenCode 的模型提供方连接、额度或认证。
2. 恢复后向上述 4 个 Dispatch 发送“继续并落盘”消息。
3. 若提供方无法恢复，需要用户明确授权停止这 4 个 worker，再重试相应 Task。
4. 重复启动必须使用原 Task 的 `--retry-of`，不能新建 Task 绕过失败链。
