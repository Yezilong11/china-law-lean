你是china-law-lean项目的语义模型工程师。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：落实Step-5对行政许可法第58条歧义的裁决。

必须读取：
1. reviews/legal-experts/ambiguity-58.md/json
2. data/semantic/gold/candidates.jsonl
3. data/semantic/inventory_v2.json
4. cnlaw/semantic_model.py
5. cnlaw/semantic_extract.py
6. cnlaw/semantic_audit.py

要求：
- 将 external-01:EXT-0049 和 external-01:EXT-0072 的裁决更新为model_artifact、minor、high，并保留专家理由。
- 在语义模型中增加exception_scope：source_paragraph、target_paragraphs、excluded_paragraphs、inheritance、external_source_types。
- 对行政许可法2003/2019第58条建立三款规范；第一款外部例外只覆盖58.1，不覆盖58.2和58.3。
- 第二款申请书格式文本禁止不得继承外部引用或例外；不得出现external_reference候选。
- 增加回归测试，验证两款文本相同、例外作用域相同、第二款无外部依赖。
- 重新生成黄金集、审计报告和Lean语义模块。

输出：
1. 代码、黄金集与测试修改。
2. reviews/engineering/ambiguity-58-implementation.md
3. reviews/engineering/ambiguity-58-regression.json

验收：两条候选不再标记为未决歧义；第二款不产生外部依赖；测试和Lean构建通过。
