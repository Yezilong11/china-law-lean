你是中国法律规范审计系统的独立分析员。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：分析 reviews/orca/results/ 下已完成的候选复核结果，提炼项目改进所需的模型伪影分类、高频缺陷和优先修复建议。

必须读取：
1. reviews/semantic-candidate-review.json
2. reviews/orca/results/*.md
3. docs/SEMANTIC_V2.md
4. cnlaw/semantic_extract.py
5. cnlaw/semantic_audit.py
6. reviews/orca/RUBRIC.md

输出：
1. reviews/orca/pattern-synthesis.md
2. reviews/orca/pattern-synthesis.json

要求：
- 按规则、判定、文档和严重度统计已复核候选。
- 将 model_artifact 分为可操作的缺陷类型，例如：模板粒度过粗、主体误标、阶段误标、条件丢失、枚举范围丢失、内部/外部引用混淆、定义术语抽取、附件/表格碎片、同句重复实例等。
- 每类给出候选数量、代表性 candidate_id、根因和建议修复位置（函数名）。
- 将 external_law_dependency 分为：指名法律、司法解释、行政法规、原则性法律授权、外国法、国际条约、无法定位等。
- 列出下一次迭代最优先修复的 10 项，按影响面、实现难度和回归风险排序。
- 提出黄金标注集和回归测试集的结构建议。
- 不修改源码、inventory、报告或 Lean 文件，只写上述两个输出文件。
- 完成后报告主要结论。
