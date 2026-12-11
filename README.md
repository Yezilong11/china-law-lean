# China Law Lean

**中国法律文本的 Lean 4 机械验证基础设施（MVP）。**

本项目把官方法律 DOCX 转换为可复现的结构化数据，检查条文编号、交叉引用、生效日期和版本变迁，并生成由 Lean 内核检查的定理。它目前是一个**带证明证书的法律 linter**，不是自动判案系统。

## 当前结果

在 2026-12-11 的官方数据快照上：

| 指标 | 结果 |
|---|---:|
| 法律文件 | 21 个版本 |
| 法律类别 | 12 类 |
| 条文 | 5,347 条 |
| 显式条文引用 | 574 条 |
| 已解析引用 | 574 条 |
| 机械检查发现 | 0 |
| Lean 数据定理 | 170 |
| 行政处罚法程序定理 | 13 |
| Lean 变异测试 | 7 |

覆盖：

- 《中华人民共和国宪法》1982、2018 文本；
- 《中华人民共和国刑法》2009、2020 文本；
- 《中华人民共和国立法法》2015、2023 文本；
- 《中华人民共和国民法典》2020 文本；
- 《中华人民共和国行政处罚法》2021 文本；
- 《中华人民共和国行政许可法》2003、2019 文本；
- 《中华人民共和国行政强制法》2011 文本；
- 《中华人民共和国个人所得税法》2018 文本；
- 《中华人民共和国刑事诉讼法》2012、2018 文本；
- 《中华人民共和国劳动合同法》2012 文本；
- 《中华人民共和国公司法》2013、2018、2023 文本；
- 《中华人民共和国民事诉讼法》2017、2021、2023 文本。

真实语料还暴露并解决了一个关键中文法条问题：**“第十七条之一”不是“第十七条”的重复，而是独立条号**。2020 年刑法包含 53 条此类附标条文。

完整机器可读报告见 [`data/reports/report.json`](data/reports/report.json)。

## 完整法律研究：行政处罚法

[`studies/administrative_punishment_2021/report.md`](studies/administrative_punishment_2021/report.md) 对《中华人民共和国行政处罚法》（2021）进行了单独深入检验：

- 86/86 条规范清单覆盖；
- 义务、禁止、许可、权力、权利、程序、效果和责任的分类标注；
- 决定前告知、陈述申辩、听证、法制审核、送达和缴纳罚款的状态机；
- 13 个 Lean 程序定理；
- 0 个已确认机械或模态错误；
- 15 个待法律专家复核的语义和程序衔接候选。

## 验证边界

Lean 证明的是：

- 文件 ID 唯一；
- 基础条号与附标条文键分别唯一；
- 基础条号连续；
- 公布日不晚于施行日；
- 已解析引用的条号与附标号落在目标条文键空间内；
- 未解析的内部引用确实缺少目标条文。

Lean **不证明**：

- 法律解释正确；
- 司法解释和指导性案例已完整覆盖；
- 某个真实案件应当如何裁判；
- 官方数据库没有遗漏；
- Python 解析器没有误读。

这些限制在 [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md) 中明确说明。

## 快速开始

### 环境

- Python 3.11+
- Lean 4.35（由 `lean-toolchain` 固定）

### 离线复现

仓库已提交官方 DOCX、规范化 JSON 和生成的 Lean 数据，不需要联网即可运行：

```bash
python -m cnlaw.cli verify
python -m unittest discover -s tests -v
lake build
```

低内存机器上建议限制 Lake 并行度：

```powershell
$env:LEAN_NUM_THREADS = "1"
lake build
```

### 重新采集官方数据

```bash
python -m cnlaw.cli fetch
python -m cnlaw.cli normalize
python -m cnlaw.cli check
python -m cnlaw.cli generate
lake build
```

采集器只调用国家法律法规数据库官方前端使用的公开端点，并带有请求间隔和本地缓存。

## CI

GitHub Actions 模板位于 [`ci/github-actions.yml`](ci/github-actions.yml)。启用时将它复制到 `.github/workflows/ci.yml`；模板会运行 Python 测试、离线验证、生成文件一致性检查和 Lean 构建。

## 架构

```text
国家法律法规数据库
  ├─ flfgDetails：官方元数据与条文树
  └─ download/pc：官方 DOCX
          ↓
     cnlaw.fetch
          ↓
data/raw/*.docx + *.detail.json
          ↓
     cnlaw.parser
          ↓
data/normalized/*.json
  ├─ 条文层级、条号、之附属号、原文哈希
  └─ 显式引用及解析结果
          ↓
     cnlaw.checker
          ↓
data/reports/report.json
          ↓
     cnlaw.lean_gen
          ↓
lean/ChinaLaw/Data.lean
          ↓
    lake build + decide +kernel
```

## 仓库结构

- `cnlaw/`：采集、解析、检查、Lean 生成器；
- `data/manifest.json`：语料范围和官方 ID；
- `data/raw/`：官方 DOCX 与详情响应；
- `data/normalized/`：规范化条文和引用；
- `data/reports/`：验证报告；
- `lean/ChinaLaw/Basic.lean`：证明边界与核心谓词；
- `lean/ChinaLaw/Data.lean`：汇总数据与全局定理；
- `lean/ChinaLaw/Data/*.lean`：每部法律的独立数据与内核定理；
- `lean/ChinaLaw/Tests.lean`：变异测试；
- `tests/`：Python 单元测试；
- `docs/`：方法、数据来源和路线图；
- `ci/github-actions.yml`：可选的 GitHub Actions 模板；
- `studies/administrative_punishment_2021/`：行政处罚法完整规范清单、程序模型和研究报告。

## 下一步

1. 增加地方性法规、行政法规和司法解释；
2. 支持“前款”“本项”“上述”等上下文引用；
3. 建立修法指令回放（“将第×条修改为”“删去第×项”）；
4. 加入条款层级和但书结构；
5. 在单一领域（如行政处罚程序）建立可执行规范模型；
6. 与法律专家共建黄金语料和误报审查流程。

## 许可

代码采用 MIT 许可。法律文本来自国家机关官方发布，具体来源和完整性限制见 [`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md)。
