你是中国法律规范建模专家。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：复核两个major级历史模型缺陷，并判断v3是否真正修复。

候选：
1. repeat-06:REP-0001，劳动合同法“承担赔偿责任”模板过粗。
2. repeat-06:REP-0019，立法法第111条备案审查主体与动作归属错误。

必须读取：
1. data/semantic/gold/candidates.jsonl 中上述两条
2. data/semantic/inventory_v2.json
3. data/normalized/labor-contract-law-2012.json
4. data/normalized/legislation-law-2023.json
5. cnlaw/semantic_extract.py
6. cnlaw/semantic_audit.py
7. reviews/orca/results/repeat-06.md

要求：
- 逐条核对v3抽取结果，判断缺陷是已修复、被规则掩盖但仍存在，还是未修复。
- 对立法法第111条给出正确的主体、动作、条件和程序阶段。
- 对劳动合同法通用责任模板给出正确的模板粒度建议。
- 提出至少10条可写入回归测试的断言，覆盖主体、动作、条件、阶段和模板键。
- 判断是否需要全库专项抽查“备案审查”类条款。

输出：
1. reviews/legal-experts/major-defects.md
2. reviews/legal-experts/major-defects.json

JSON字段：cases, v3_status, correct_semantics, regression_assertions, corpus_audit_recommendation, confidence。

约束：只写上述两个文件，不修改源码、inventory、报告或Lean文件。
