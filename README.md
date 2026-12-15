# China Law Lean

**中国法律文本的 Lean 4 机械验证基础设施（MVP）。**

本项目把官方法律 DOCX 转换为可复现的结构化数据，检查条文编号、交叉引用、生效日期和版本变迁，并生成由 Lean 内核检查的定理。它目前是一个**带证明证书的法律 linter**，不是自动判案系统。

## 最小形式化原型（新主线）

新主线位于 [`formal/`](formal/README.md)，只信任 Lean 定义、定理和内核证明。旧语义库存和自动抽取器保留为法律 NLP 研究资料，不作为形式化证明基础。

当前原型：

- 《行政处罚法》10 条显式 Lean 定理；
- 11 个来源条文及 SHA-256 登记；
- 13 条定理—来源关联；
- 3 个合成场景检查；
- 0 个 `sorry`、`admit`、`native_decide` 或额外 `axiom`；
- `lake build ChinaLawFormal` 通过。

复现：

```bash
python tools/generate_formal_source_registry.py
python tools/check_formal_prototype.py
lake build ChinaLawFormal
```

结论与边界见 [`reviews/formal-prototype.md`](reviews/formal-prototype.md)。

## 当前结果

在 2026-12-11 的官方数据快照上：

| 指标 | 结果 |
|---|---:|
| 法律文件 | 107 个版本 |
| 数据类别 | 14 类 |
| 条文 | 9,069 条 |
| 显式条文引用 | 946 条 |
| 已解析引用 | 934 条 |
| 机械检查发现 | 79 项复核，0 error |
| Lean 数据定理 | 858 |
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
- 《中华人民共和国民事诉讼法》2017、2021、2023 文本；
- 外部引用审计暴露的 86 部官方法律与行政法规，包括香港/澳门基本法、税收征管法、邮政法、保险法、环境保护税法、森林法、工会法、关税法等。

新增语料中有 4 部文件没有编号条文，按文档级来源哈希验证；67 部文件的官方详情响应没有条文树，已标记为 `official_tree_unavailable` 复核项。

真实语料还暴露并解决了一个关键中文法条问题：**“第十七条之一”不是“第十七条”的重复，而是独立条号**。2020 年刑法包含 53 条此类附标条文。

完整机器可读报告见 [`data/reports/report.json`](data/reports/report.json)。

## 规范规则审计

在现有 107 个版本、9,069 条条文上，项目已经建立全语料规范层：

- 规范条目：**18,046**；
- 规范类型：义务、禁止、许可、权力、权利、定义、处罚、效果、程序、责任、目的和其他；
- 机械错误：**0**；
- 复核候选：**40**；
- 规范 Lean 模块：107；
- 规范 Lean 定理：644。

规范条目保留主体、行为、条件、例外、后果、引用、金额、期限、开放概念和原文哈希。原始自动抽取结果标记为 `pending`；全量复核后，24,009 条标记为 `expert_corrected`，826 条标记为 `expert_confirmed`（含 815 条确认正确及 11 条新增拆分实例）。这些状态表示复核流程已完成，不等于法律意见。

报告：[`data/reports/norm-audit.md`](data/reports/norm-audit.md)

数据：[`data/norms/inventory.json`](data/norms/inventory.json)

## 语义层 v2/v3 重设计

在吸纳 LEGO 民法典专家图谱、LegalRuleML 规范类型和 40 个外部复核负例后，项目建立了 span-aware 语义模型，并完成 3,161 个候选的多智能体复核。

### 黄金复核

- 候选总数：3,161；
- 已复核：3,161；
- `confirmed_issue`：0；
- `model_artifact`：1,533；
- `not_issue`：671；
- `external_law_dependency`：957；
- `ambiguity`：0。

### v3 抽取与审计

- 规范实例：24,835；
- 定义：485；
- 隔离结构噪声：108；
- 保留证据成员：76；
- 数据一致性错误：0；
- 启发式复核候选：0；
- 外部法依赖候选：1,265；
- 40 个旧伪影负例：40/40 不再复现；
- LEGO 民法典正文匹配：1,260/1,260；
- 关联条文：1,211；
- 关联条文上的规范实例：2,663；
- 外部引用分类器黄金集精确率：85.1%；
- 外部引用分类器黄金集召回率：91.4%。

v3 的主要改进是：外部引用分类、模板键纳入主体/条件/阶段、附表附件规范恢复与行重建、动作残片过滤、条件互斥与例外作用域、复合主体和责任触发条件修正。Step-5 法律专家已裁决第58条例外仅限第一款，两个 major 语义缺陷已修复并通过16条断言。

全量规范复核已覆盖 **26,878/26,878** 个原始实例：24,003 条修正、2,060 条拒绝、815 条确认正确，并新增17条拆分实例；最终库存保留24,835条规范。复核结果、证据和官方来源见 [`reviews/round2/norm-review-summary.json`](reviews/round2/norm-review-summary.json) 与 [`reviews/round2/norm-review/results/`](reviews/round2/norm-review/results/)。

> **审计结论说明**：本轮发现并修复的是抽取器、语义建模器和审计器的设计缺陷，包括主体/模态误判、条件与例外作用域错误、清单碎片、表格行重建及重复/冲突判定规则；未发现官方法律文本本身存在内容错误。结构审计通过不代表法律解释在客观上绝对正确。

报告：[`data/reports/semantic-audit.md`](data/reports/semantic-audit.md)

外部法依赖图谱：957 个依赖已全部裁决，涵盖 712 个法律、44 个行政法规、41 个条约、24 个地方性法规等；可查询：

```bash
python -m cnlaw.cli external-graph --source-kind treaty
python -m cnlaw.cli external-graph --temporal-status repealed
python -m cnlaw.cli external-graph --review-key external-01:EXT-0009
```

图谱数据：[`data/semantic/external-graph.json`](data/semantic/external-graph.json)

可浏览报告：[`reviews/semantic-audit.html`](reviews/semantic-audit.html)

黄金集：[`data/semantic/gold/summary.json`](data/semantic/gold/summary.json)

方法：[`docs/SEMANTIC_V2.md`](docs/SEMANTIC_V2.md) · [`docs/SEMANTIC_V3.md`](docs/SEMANTIC_V3.md)

### 实际使用入口

```bash
# 查询民法典第395条的规范实例
python -m cnlaw.cli semantic-query --document civil-code-2020 --article 395

# 生成可搜索、可筛选的 HTML 审计报告
python -m cnlaw.cli semantic-report

# 校验3,161个黄金候选完整
python -m cnlaw.cli gold-verify
```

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
- Lean 数据携带官方 DOCX 的 SHA-256；
- 基础条号与附标条文键分别唯一；
- 基础条号连续；
- 公布日不晚于施行日；
- 已解析引用的条号与附标号落在目标条文键空间内；
- 未解析的内部引用确实缺少目标条文；
- 规范序号连续、引用在文档条号范围内；
- 规范覆盖条文数等于文档条文数；
- 当前规范故障集合全部为 review 级。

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
python -m cnlaw.cli norm-verify
python -m cnlaw.cli semantic-verify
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
     cnlaw.norm_extract
          ↓
data/norms/inventory.json
          ↓
     cnlaw.norm_audit
          ↓
data/reports/norm-audit.json
          ↓
     cnlaw.norm_lean_gen
          ↓
lean/ChinaLaw/NormData.lean
          ↓
    lake build + decide +kernel
```

## 仓库结构

- `cnlaw/`：采集、解析、检查、Lean 生成器；
- `tools/`：外部审计语料导入与浏览器重试脚本；
- `data/manifest.json`：语料范围和官方 ID；
- `data/raw/`：官方 DOCX 与详情响应；
- `data/normalized/`：规范化条文和引用；
- `data/norms/`：v1 全语料规范条目；
- `data/semantic/`：v2 span-aware 规范实例与冻结负例；
- `reference/LEGO/`：吸纳的民法典专家图谱与 schema；
- `data/reports/`：结构验证、规范审计与语义重设计报告；
- `lean/ChinaLaw/Basic.lean`：证明边界与核心谓词；
- `lean/ChinaLaw/Data.lean`：汇总数据与全局定理；
- `lean/ChinaLaw/Data/*.lean`：每部法律的独立数据与内核定理；
- `lean/ChinaLaw/Norms.lean`：规范与故障证明边界；
- `lean/ChinaLaw/NormData.lean`：规范审计汇总；
- `lean/ChinaLaw/NormData/*.lean`：每部法律的规范证书；
- `lean/ChinaLaw/Tests.lean`：结构变异测试；
- `lean/ChinaLaw/NormTests.lean`：规范审计变异测试；
- `lean/ChinaLaw/Semantic.lean`：v2 语义证明边界；
- `lean/ChinaLaw/SemanticData.lean`：v2 语义汇总；
- `lean/ChinaLaw/SemanticData/*.lean`：逐文档语义证书；
- `lean/ChinaLaw/SemanticTests.lean`：v2 语义变异测试；
- `tests/`：Python 单元测试；
- `docs/`：方法、数据来源和路线图；
- `ci/github-actions.yml`：可选的 GitHub Actions 模板；
- `studies/administrative_punishment_2021/`：行政处罚法完整规范清单、程序模型和研究报告。

## 下一步

1. 继续增加地方性法规、司法解释和更多行政法规；
2. 支持“前款”“本项”“上述”等上下文引用；
3. 建立修法指令回放（“将第×条修改为”“删去第×项”）；
4. 加入条款层级和但书结构；
5. 在单一领域（如行政处罚程序）建立可执行规范模型；
6. 与法律专家共建黄金语料和误报审查流程。

## 许可

代码采用 MIT 许可。法律文本来自国家机关官方发布，具体来源和完整性限制见 [`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md)。
