你是中国法律文本结构与规范抽取专家。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：复核v3隔离的1,009个附表/附件/表格碎片，判断是否存在应当保留为规范实例的内容。

必须读取：
1. data/semantic/inventory_v2.json 中所有 skipped_fragments
2. data/normalized/<document-id>.json
3. cnlaw/semantic_extract.py 的 paragraph_region 和 extract_document
4. reviews/orca/pattern-synthesis.md

要求：
- 按文档和region统计碎片数量。
- 优先检查港澳基本法附件三、税率表、许可证条件、事故等级表、定义和例外。
- 将碎片分为：应继续隔离、应恢复为规范、应恢复为定义、应仅保留为证据、不确定。
- 列出至少20个代表性片段，给出document/article/quote/判定/理由。
- 提出可实现的抽取边界规则，避免再次误隔离真实规范。
- 估算误隔离比例的下界和上界。

输出：
1. reviews/legal-experts/skipped-fragments.md
2. reviews/legal-experts/skipped-fragments.json

JSON字段：total, by_document, by_region, classifications, representatives, extraction_rules, estimated_false_skip_range, confidence。

约束：只写上述两个文件，不修改源码、inventory、报告或Lean文件。
