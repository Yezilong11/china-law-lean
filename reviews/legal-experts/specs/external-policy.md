你是中国法律语义与规范审计专家。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：统一外部法依赖的判定口径，消除跨批次标签不一致。

必须读取：
1. cnlaw/reference_classifier.py
2. data/semantic/gold/candidates.jsonl
3. reviews/orca/results/external-01.md 至 external-11.md
4. reviews/reference-classifier-evaluation.json
5. reviews/orca/pattern-synthesis.md

重点裁决：
- “依照法律规定”“法律另有规定”“有关法律”何时是真实外部依赖，何时只是普通提及？
- 立法依据援引（如“根据《宪法》制定本条例”）是否算适用型外部依赖？
- 证书、表单、清单、公司章程、当事人约定、废止条款如何处理？
- 外国法、国际条约、司法解释、部门规范性文件如何单列？
- 跨文档但语料内已存在的法律应称为什么？

要求：
- 给出一套可直接实现为代码的判定规则和优先级。
- 明确每一类的正例、反例和边界案例。
- 指出当前分类器最应修改的10条规则。
- 对黄金集中口径不一致的样本给出改判建议，但不要直接修改文件。

输出：
1. reviews/legal-experts/external-policy.md
2. reviews/legal-experts/external-policy.json

JSON字段：policy_version, categories, decision_order, boundary_cases, classifier_changes, relabel_suggestions, confidence。

约束：只写上述两个文件，不修改源码、inventory、报告或Lean文件。
