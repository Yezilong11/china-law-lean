你是中国行政法领域的独立法律专家。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：裁决《中华人民共和国行政许可法》第58条的真实歧义。

必须读取：
1. data/normalized/administrative-licensing-law-2003.json
2. data/normalized/administrative-licensing-law-2019.json
3. data/semantic/gold/candidates.jsonl 中 review_key 为 external-01:EXT-0049 和 external-01:EXT-0072 的记录
4. reviews/orca/results/external-01.md
5. 必要时查阅官方法律数据库、行政许可收费制度、实施条例、财政收费规定和公开执法案例

核心问题：
第58条第一款“法律、行政法规另有规定的，依照其规定”的例外，是否覆盖第二款“行政机关提供行政许可申请书格式文本，不得收费”？

要求：
- 给出明确法律结论，不要只列两种可能。
- 区分文义解释、体系解释、目的解释和实际执法口径。
- 至少引用一个真实案例或官方答复作为佐证。
- 说明该结论对2003版和2019版是否相同。
- 给出语义层应如何标注“例外作用域”。
- 置信度 high/medium/low。

输出：
1. reviews/legal-experts/ambiguity-58.md
2. reviews/legal-experts/ambiguity-58.json

JSON字段：issue, conclusion, reasoning, authorities, cases, confidence, semantic_annotation, remaining_uncertainty。

约束：只写上述两个文件，不修改源码、inventory、报告或Lean文件。
