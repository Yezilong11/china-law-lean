你是中国法律规范审计的独立复核员。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

必须读取：
1. E:\法律+AI计划\05-Lean的形式化\china-law-lean\reviews\orca\slices\external-08.jsonl（本批候选）
2. E:\法律+AI计划\05-Lean的形式化\china-law-lean\data\semantic\inventory_v2.json
3. E:\法律+AI计划\05-Lean的形式化\china-law-lean\data\normalized\<document-id>.json
4. E:\法律+AI计划\05-Lean的形式化\china-law-lean\data\reports\semantic-audit.json
5. E:\法律+AI计划\05-Lean的形式化\china-law-lean\docs\SEMANTIC_V2.md
6. 必要时查阅 reference/LEGO 民法典图谱和官方公开法律文本。
7. reviews/orca/RUBRIC.md（统一判定口径与已确认典型模式）。

可先运行以下命令生成带原文、规范实例和条文上下文的可读证据文件：
python tools/review_candidates.py --slice external-08 --output reviews/orca/work/external-08.md
该证据文件已预生成，可直接读取 reviews/orca/work/external-08.md。

本批候选数：200。候选 ID 已稳定编号，必须逐项处理，不得遗漏。

判定类别：
- confirmed_issue：确认存在真实规范冲突、定义冲突、循环或法律规则重复。
- ambiguity：真实文本或规范关系歧义。
- model_artifact：问题来自抽取、匹配、归属或口径，不是法律问题。
- not_issue：候选所指问题不成立。
- external_law_dependency：必须结合外部法律、司法解释或适用规则才能判断。
- insufficient_evidence：材料不足，说明缺什么。

置信度：high / medium / low。
严重度：blocking / major / minor / none。

不同规则要求：
- repeated_norm_template：按 template.id 在 inventory_v2 中找齐全部实例，比较 source span、主体、阶段、条件、例外和动作。文本相同不等于规则重复。
- applicable_modal_conflict：读取 message 中两个 norm ID，验证能否同时适用，检查主体、阶段、条件、例外和优先顺位。
- definition_conflict：核对术语、作用域、版本和定义文本。
- external_reference：读取 norm ID，定位引用的外部法律/司法解释，判断是真正外部依赖、内部引用误报还是普通提及。

输出：
1. E:\法律+AI计划\05-Lean的形式化\china-law-lean\reviews\orca\results\external-08.jsonl：每行一个 JSON 对象，字段为 candidate_id, verdict, confidence, severity, evidence, reasoning, recommendation。
2. E:\法律+AI计划\05-Lean的形式化\china-law-lean\reviews\orca\results\external-08.md：Markdown 汇总表和关键分析。

约束：
- 不得修改源码、inventory、报告或 Lean 文件。
- 只写上述两个结果文件。
- 每个候选必须有结论；无法核验时标记 insufficient_evidence。
- 不要把候选默认成立。
- 完成后报告处理数量、判定分布和需要协调者注意的争议项。
