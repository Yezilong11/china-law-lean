# Orca 多智能体候选复核

## 模型

所有新 worker 使用：

```text
opencode-go/deepseek-v4.1-flash
```

不要使用 OpenCode 默认免费模型；免费模型队列曾导致 4 个 worker 同时停止输出。

## 切片

- `conflicts`：19 个模态/定义冲突；
- `repeat-01` … `repeat-06`：1,020 个重复规范模板；
- `external-01` … `external-11`：2,122 个外部法依赖。

每个切片最多 200 个候选，稳定 ID 在切片内编号。

## 结果

每个 worker 写入：

```text
reviews/orca/results/<slice>.jsonl
reviews/orca/results/<slice>.md
```

JSONL 每行字段：

```text
candidate_id, verdict, confidence, severity, evidence, reasoning, recommendation
```

## 汇总

```bash
python tools/aggregate_orca_reviews.py --allow-partial
```

最终必须去掉 `--allow-partial`，并要求 3,161 个候选全部有结果、无验证错误。

## 启动新批次

```powershell
./reviews/orca/start_batch.ps1 -Slices repeat-06,external-03
```

脚本固定使用 DeepSeek V4.1 Flash，并保存启动回执。

## 重试

必须使用原 Task：

```text
orca orchestration worker-start --task <task_id> --retry-of <dispatch_id> ...
```

不要用新 Task 绕过失败链。
