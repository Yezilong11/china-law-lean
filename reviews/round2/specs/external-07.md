你是中国法律法源与规范依赖专家。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：为分配给你的外部法依赖候选建立可核验的法源图谱。

必须读取：
1. reviews/round2/external-graph/slices/external-07.jsonl
2. data/semantic/gold/candidates.jsonl 中对应 review_key
3. data/semantic/inventory_v2.json 中对应规范实例
4. data/normalized/<document-id>.json
5. reviews/legal-experts/external-policy.md/json
6. 必要时访问国家法律法规数据库、中国人大网、最高人民法院、最高人民检察院、国务院和官方条约库。

逐条输出字段：
- review_key
- source_title：外部法源全称；无法定位时为空
- source_kind：law / administrative_regulation / department_rule / local_rule / judicial_interpretation / treaty / foreign_law / normative_list / department_normative_document / unknown
- source_article：具体条、款、项或条款主题；无法定位时为空
- official_url：官方来源 URL
- source_quote：外部法源原文
- corpus_presence：in_corpus / out_of_corpus / unknown
- temporal_status：in_force / amended / repealed / superseded / unknown
- relationship：application / authority / reservation / interpretation / incorporation / reference
- confidence：high / medium / low
- evidence：裁决依据
- unresolved_reason：无法定位的原因

要求：
- 不得猜造条号、法名或URL。
- 泛指“有关法律/法律规定”只有在能确定具体法源时才填source_title，否则保留unknown并说明。
- 语料内跨文档引用仍为外部依赖，corpus_presence=in_corpus。
- 条约和外国法分别处理，不要把外国法院、互惠单独出现都当成条约依赖。
- 每个候选必须有结论；证据不足时明确标记。
- 只写指定结果文件，不修改黄金集或源码。

输出：
1. reviews/round2/external-graph/results/external-07.jsonl
2. reviews/round2/external-graph/results/external-07.md

JSONL每行一个候选；MD包含统计表、无法定位清单和需要协调者仲裁的候选。
