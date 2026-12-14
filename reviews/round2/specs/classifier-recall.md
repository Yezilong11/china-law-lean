你是中国法律外部依赖分类专家。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：分析外部引用分类器漏报，提出可验证规则，使召回率达到90%以上且精确率保持80%以上。

必须读取：
1. reviews/engineering/external-policy-evaluation.json
2. tools/evaluate_external_policy.py
3. cnlaw/reference_classifier.py
4. tests/test_external_policy.py
5. data/semantic/gold/candidates.jsonl
6. reviews/legal-experts/external-policy.md/json

工作：
1. 导出全部FN，按漏报原因分类。
2. 为每类提出最小充分规则，优先句法功能而非书名号。
3. 区分 generic_application、authority、reservation、named_*、treaty、foreign_law、judicial_interpretation。
4. 检查规则是否会把 basis、mention、certificate_form、private_autonomy、repeal 误判为外部依赖。
5. 实现 cnlaw/reference_classifier.py 和 tests/test_external_policy.py 的修改。
6. 运行 python tools/evaluate_external_policy.py 和全量测试。

输出 reviews/round2/classifier-recall.md/json，包含：
- FN原因分布；
- 修改规则；
- 修改前后混淆矩阵；
- 剩余漏报清单；
- 是否达到召回≥90%、精确≥80%。

只修改 reference_classifier.py、test_external_policy.py 和指定报告，不修改黄金集或审计器。
