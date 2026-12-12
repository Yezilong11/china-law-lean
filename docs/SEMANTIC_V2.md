# 语义层 v2 重设计

## 目标

取代 v1 的正则分句抽取，建立带法源区间、继承上下文、适用性判断和类型化定义依赖的规范语义层，并对现有 107 个官方 DOCX 全量重审计。

## 吸纳成果

- LEGO 民法典专家图谱：409 张概念卡、4,152 条条文关联、1,260 条正文；
- lean-us-law 的 Norm/Fault 分层思想；
- LegalRuleML 的规范类型与例外思想；
- Akoma Ntoso 的条款层级思想；
- 40 个外部复核负例作为冻结回归集。

LEGO 原始代码与数据保存在 `reference/LEGO/`，许可证为 Apache 2.0。

## 新模型

### SourceSpan

每个规范实例绑定：

- 文档；
- 条号和附属号；
- 段落；
- 项；
- 字符起止区间；
- 原文。

### NormTemplate / NormInstance

- 模板：模态、主体角色、动作、阶段、优先级；
- 实例：模板 + 法源区间 + 适用条件 + 例外 + 时间范围；
- 支持主体、条件、阶段和“前款”指代继承；
- 不再使用每条 16 个规范的硬截断。

### Definition

- 定义带作用域；
- 依赖区分 `reference` 与 `definition`；
- 循环检测只沿定义依赖；
- 旋转重复的环被规范化。

## 审计变化

- 重复规范必须同源区间、同模态、同动作；
- 模态冲突必须先验证主体、阶段、条件兼容；
- 例外与特定禁止可以阻断一般许可的冲突判断；
- 定义冲突只在同术语、同作用域内比较；
- 输出分为数据一致性、启发式复核、外部法依赖。

## 全量结果

- 文档：107；
- 条文：9,069；
- 规范实例：27,844；
- 定义：197；
- 数据一致性错误：0；
- 40 个冻结负例：40/40 通过；
- LEGO 民法典正文匹配：1,260/1,260；
- LEGO 关联条文：1,211；
- 关联条文上的规范实例：2,924。

启发式复核候选仍有 1,039 项，外部法依赖候选 2,122 项。它们不再被称为错误，而是进入独立复核队列。

## 复现

```bash
python -m cnlaw.cli semantic-verify
python -m unittest discover -s tests -v
```

## Lean 接入

`lean/ChinaLaw/Semantic.lean` 定义 v2 证明边界：

- `SourceSpan`；
- `Condition / Applicability`；
- `NormTemplate / NormInstance`；
- `Dependency / Definition`；
- `Finding / AuditSummary`。

`cnlaw.semantic_lean_gen` 生成 107 个逐文档模块，证明：

- 规范序号从 1 连续；
- 所有源区间 `start < stop`；
- 定义字段与依赖完整；
- 所有故障均为 review 级；
- 规范、定义、故障数量与清单一致；
- 全语料审计摘要有效；
- 40 个冻结负例全部通过；
- LEGO 民法典正文匹配数量一致。

Lean 不证明启发式抽取的法律解释正确；字段、引文和哈希一致性由 Python 审计验证。

报告：

- `data/reports/semantic-audit.json`
- `data/reports/semantic-audit.md`
- `lean/ChinaLaw/SemanticData.lean`
