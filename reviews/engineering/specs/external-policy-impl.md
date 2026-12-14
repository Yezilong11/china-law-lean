你是china-law-lean项目的语义审计工程师。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：实现 reviews/legal-experts/external-policy.json 的 external-policy-1.0.0。

必须读取：
1. reviews/legal-experts/external-policy.md/json
2. cnlaw/reference_classifier.py
3. cnlaw/semantic_audit.py
4. data/semantic/gold/candidates.jsonl
5. reviews/reference-classifier-evaluation.json
6. reviews/legal-experts/ambiguity-58.md/json

同时落实第58条专家裁决：
- 将 external-01:EXT-0049 和 external-01:EXT-0072 改判为model_artifact、minor、high。
- 增加exception_scope字段，第一款例外只覆盖58.1，不覆盖58.2和58.3。
- 第二款申请书格式文本禁止不得继承外部引用或例外。

要求：
- 按decision_order重构分类器，禁止见书名号即true。
- 新增dependency_function、source_kind、corpus_presence、target_status、all_categories字段。
- 实现片段级拆分：内部引用、自治文件、证书表单、废止条款不能吞掉同句真实外部依赖。
- 立法依据basis不计适用型外部依赖。
- 语料内跨文档引用仍为external，corpus_presence=in_corpus。
- 更新semantic_audit输出证据，保留分类原因。
- 增加覆盖external-policy回归断言的测试。
- 在2122条external_reference黄金候选上重跑评估，分别报告旧标签和新政策指标。
- 不修改黄金集标签，除非任务明确要求；输出改判建议文件。

输出：
1. 代码与测试修改。
2. reviews/engineering/external-policy-implementation.md
3. reviews/engineering/external-policy-evaluation.json
4. reviews/engineering/ambiguity-58-implementation.md
5. reviews/engineering/ambiguity-58-regression.json

验收：测试通过；语义审计仍0数据错误；不得靠关闭全部外部依赖通过。
