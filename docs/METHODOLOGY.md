# 方法说明

## 1. 目标

本项目验证的是**法律文本和编码模型之间的机械一致性**，不是法律结论的正确性。

Proof boundary（证明边界）分为三层：

1. **源数据层**：官方 DOCX、官方元数据、条文树；
2. **编码层**：Python 解析器生成的 JSON；
3. **证明层**：Lean 内核检查的定理。

任何一层的错误都可能使最终结果失真。Lean 只能保证第 3 层从第 2 层数据出发成立。

## 2. 数据模型

### Document

一个法律文件的一个时间版本，包含：

- 稳定 ID；
- 法律族和版本；
- 制定机关；
- 公布日、施行日；
- 官方时效状态；
- 官方条文树条目数；
- 源文件 SHA-256。

### Article

条文使用以下稳定键：

```text
document_id + article_number + suffix
```

`suffix` 用于表示“之一”“之二”等附标条号。例如：

```text
criminal-law-2020#17
criminal-law-2020#17之一
criminal-law-2020#120之六
```

这是中文法律形式化中容易遗漏、但必须处理的结构。

### Reference

每条显式引用记录：

- 来源条文；
- 原文；
- 目标法律版本；
- 目标条号和附属号；
- 引用类型；
- 是否解析成功。

当前版本只提取“第×条”和“第×条之×”形式的显式引用。“前款”“本项”“上述”等上下文引用尚未实现。

## 3. 检查规则

| 规则 | 含义 | 级别 |
|---|---|---|
| `duplicate_document_id` | 文件 ID 重复 | error |
| `duplicate_article_number` | 同一条号键重复 | error |
| `article_sequence_gap` | 基础条号不连续 | review |
| `official_tree_count_mismatch` | DOCX 解析数与官方条文树不一致 | review |
| `effective_before_publication` | 施行日早于公布日 | error |
| `unresolved_explicit_reference` | 显式引用未解析 | error |
| `unresolved_implicit_reference` | 隐含同法引用未解析 | review |
| `version_date_order` | 同法版本日期倒置 | error |

所有 finding 都保留证据字符串。语义问题不会被伪装成机械错误。

## 4. Lean 定理

生成的 `lean/ChinaLaw/Data/*.lean` 为每个文件生成独立模块，并在该模块内生成：

- 条号连续性定理；
- 基础条号唯一性与附标条文键唯一性定理；
- 元数据日期定理；
- 附标条文键与 Actual Article 列表的一致性定理；
- 已解析引用键空间定理；
- 未解析内部引用键缺失定理。

基础条号的存在性由 `numbers_contiguous` 与 `mem_of_contiguousFromOne` 得到；`之一` 类附标条文的存在性由 `subarticles_complete` 得到。引用检查使用 `Reference.keyOk`，避免在内核中对每条引用做全语料线性搜索。

每部法律使用独立模块，证明只检查该法及其实际引用目标，避免把整个语料放进同一个内核求值任务。

所有具体数据定理使用：

```lean
by decide +kernel
```

这表示计算结果由 Lean 内核重新检查，而不是使用 `native_decide` 或 `sorry`。

## 5. 变异测试

`lean/ChinaLaw/Tests.lean` 故意构造：

- 施行日早于公布日；
- 重复条文键；
- 条号跳号；
- 悬空引用；
- 有效引用。

对应定理证明检查器会拒绝前四类坏数据、接受有效数据。

## 6. 已知限制

- 语料仅覆盖 8 个法律版本，不是全部中国法；
- 只处理显式条号引用；
- 不解析司法解释、指导性案例和地方执法口径；
- 不建立规范冲突解决规则；
- 不判断“合理”“重大”“情节严重”等开放概念；
- 版本差异按条号文本哈希计算，不等于法律实质变化；
- 官方数据库 itself 声明电子文本与标准文本不一致时，以标准文本为准；
- 当前检查未经过执业律师或法学教授的逐条复核。

## 7. 复核流程建议

在扩大语料前，应建立：

1. 官方源白名单；
2. 解析结果人工抽检；
3. 误报/漏报标签集；
4. 法律专家复核规程；
5. 每次修法的回归测试；
6. 定理语句锁定，防止被悄悄弱化。
