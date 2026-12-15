# 最小法律形式化原型报告

## 1. 目的

验证一条新的主线是否成立：

> 不以自动抽取的语义 JSON 为基础，而是以显式 Lean 命题和内核证明作为法律形式化的唯一权威产物。

原型只覆盖《中华人民共和国行政处罚法》（2021）的少量核心程序规范。

## 2. 已实现内容

### 2.1 最小证明契约

`formal/ChinaLawFormal/Source.lean` 定义：

- `ProvisionRef`：文档、条号、款、项、原文哈希；
- `Formalization`：定理名、来源、假设、复核状态；
- `ReviewStatus`：原型、已翻译、已法律复核。

Python 只检查来源和索引，不生成法律含义。

### 2.2 来源登记

`formal/ChinaLawFormal/SourceRegistry.lean` 登记 11 个来源条文：

- 第40、44、45、54、58、61、62、63、64、65、67条；
- 每个条文绑定 normalized 原文的 SHA-256；
- Lean 内核证明登记表全部有效且数量为 11。

### 2.3 十条 Lean 定理

| 定理 | 来源 | 证明内容 |
|---|---|---|
| `unclear_facts_block_decision` | 第40条 | 事实不清不得作出处罚决定 |
| `insufficient_evidence_block_decision` | 第40条 | 证据不足不得作出处罚决定 |
| `decide_requires_notice` | 第44、62条 | 决定前必须告知 |
| `decide_requires_statement_or_waiver` | 第45、62条 | 必须听取陈述申辩或确认合法放弃 |
| `decide_requires_requested_hearing` | 第63、65条 | 已请求的法定听证必须举行 |
| `decide_requires_legal_review` | 第58条 | 法定法制审核必须通过 |
| `serve_requires_decision` | 第61条 | 送达以决定存在为前提 |
| `payment_requires_service` | 第67条 | 普通罚款缴纳以送达为前提 |
| `no_decision_without_investigation` | 第54条 | 普通程序未调查不得决定 |
| `hearing_request_deadline_is_five_days` | 第64条 | 听证请求期限为五日 |

每条定理都在 `formal/formalizations.json` 中登记来源和建模假设。

### 2.4 合成场景

`AdministrativePunishmentScenarios.lean` 包含三个可执行检查：

1. 事实不清的状态不能作出决定；
2. 已请求但未举行的听证阻止决定；
3. 满足全部建模前提的状态可以作出决定。

这些是合成模型检查，不是真实案件裁判。

## 3. 验证结果

```text
proof contract: ok
formalizations: 10
lean files: 5
source links checked: 13
forbidden proof escapes: 0
lake build ChinaLawFormal: 7 jobs passed
Python tests: 106/106 passed
```

证明线中没有：

- `sorry`；
- `admit`；
- `native_decide`；
- 额外 `axiom`。

## 4. 可以推断出的结论

### 结论一：最小证明契约成立

不需要先建立数万条自动抽取规范，也不需要巨型语义 schema，就可以开始真正的法律形式化。

一条法律可以先写成：

```text
明确命题 → 显式假设 → Lean 证明 → 原文哈希
```

这条链是可执行、可检查、可复现的。

### 结论二：Lean 可以直接证明程序性法律性质

《行政处罚法》的大量核心规则天然适合状态和前置条件建模：

- 事实不清、证据不足 → 不得决定；
- 未告知、未听取申辩 → 不得决定；
- 法定听证未举行 → 不得决定；
- 法制审核未通过 → 不得决定；
- 未送达 → 普通罚款缴纳步骤不成立。

这些性质可以由内核证明，而不是只打印审计 finding。

### 结论三：来源哈希与定理绑定是可行的

每条定理都能回查到具体条文和原文哈希。以后源文本变化时，可以明确知道哪些形式化结果需要重新审查。

### 结论四：法律判断必须以显式假设进入模型

`factsClear`、`evidenceSufficient`、`hearingRequired`、`legalReviewRequired` 等仍然是抽象输入。

这说明：

> Lean 可以证明“如果事实不清，则不得处罚”，但不能自动证明某个真实案件的事实是否不清。

法律事实认定和规范涵摄不能假装被内核解决。

### 结论五：旧语义层应降级为 NLP 辅助层

旧库存可以帮助：

- 找到候选条文；
- 定位原文；
- 提供复核线索；
- 建立案例检索。

但它不应成为：

- 形式命题的权威来源；
- Lean 证明的输入真值；
- “形式化覆盖率”的核心指标。

### 结论六：美国路线可以借鉴，但不能照搬规模

[lexifina/lean-us-law](https://github.com/lexifina/lean-us-law) 的分层思路值得采用：

1. Structure；
2. References；
3. Faults；
4. Rules。

本原型已经验证了 Source/Structure 和显式 Theorems/Rules 的最小结合。下一阶段应增加：

- Lean 内核检查的引用有效性定理；
- 以 theorem 表达的 fault；
- 真实场景回归。

但不追求美国项目的百万级 provisions 规模。

## 5. 当前不能推断的内容

本原型不能证明：

- 十条定理的翻译在法律上绝对正确；
- 真实案件一定会得到某种裁判结果；
- 行政处罚法全部 86 条已经被形式化；
- 第58条法制审核类别已经被完整建模；
- 听证、送达、缴纳的全部期限和方式已经被建模；
- 其他法律可以自动套用同一模型。

## 6. 下一步最小扩展

1. 将 10 条原型定理提交法律复核，补齐翻译假设；
2. 增加 10—20 条行政处罚法定理；
3. 加入一条真实指导案例的 Lean 场景；
4. 增加引用有效性的内核定理；
5. 验证无误后，再选择行政许可法或劳动合同法作为第二个试点。

## 7. 最终判断

最小原型证明了一件关键事情：

> **法律形式化可以从少量显式命题和证明开始，不需要以大规模自动抽取作为前置条件。**

这比继续扩展语义 JSON 更符合项目的核心目标，也更接近美国 Lean 法律形式化的证明思路。
