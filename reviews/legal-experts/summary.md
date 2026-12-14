# Step-5 法律专家复核汇总

完整：True

| 任务 | 状态 | 置信度 | 关键结果 |
|---|---|---|---|
| ambiguity-58 | present | high | {'exception_covers_paragraph_2': False, 'scope': '仅限第五十八条第一款规定的实施行政许可和对行政许可事项进行监督检查的收费。', 'paragraph_2_rule': '行政机关提供行政许可申请书格式文本，不得收取工本费、资料费、打印费或变相费用，本条第一款但书不构成其例外。', 'paragraph_3_covered': False, 'versions_same': True, 'confidence': 'high'} |
| external-policy | present | {'overall': 'high', 'high_confidence': ['定义与决策顺序', '明确同型法律保留样本', '立法依据排除', '语料内跨文档命名'], 'medium_confidence': ['未具名有关法律的个案边界', '部门规范性文件效力', '规范清单是否纳入严格法律渊源总指标'], 'evaluation_note': '旧标签下 precision=0.809、recall≈0.838、accuracy≈0.836，不可作为本政策法律准确性的证明；应先冻结规则再重跑 2122 条 external_reference 黄金候选', 'pending': ['核实规范清单发布主体与效力', '按新政策重扫全部泛指表述', '为司法解释和部门规范性文件补充正例']} | external-policy-1.0.0 |
| skipped-fragments | present | {'overall': 'high', 'counts_and_spans': 'high', 'root_cause': 'high', 'upper_bound': 'medium', 'note': '1009 个片段均与 normalized 文档逐字偏移校验一致；上界的不确定性主要来自表格行重建和历史附件版本分层，而不来自文本是否属于规范内容。'} | {'lower': {'count': 187, 'percent': 18.54, 'basis': '只计可独立成句的义务、禁止、权力、程序、法律效果、定义和表注规则；不计裸表格单元格、附件列名项和需要重建行后才能理解的表格数据。'}, 'upper': {'count': 812, 'percent': 80.48, 'basis': '计入全部应恢复规范 794 和应恢复定义 18，包括税率/当量值/事故阈值等表格单元格以及附件三纳入清单；仅排除 119 个结构噪声和 78 个证据成员。'}, 'point_estimate': {'count': 812, 'percent': 80.48, 'basis': '按法律内容本位，表格单元格和附件清单在重建后均具有规范价值，因此采用上界作为建议恢复工作的规划口径。'}} |
| major-defects | present | {'REP-0001': 'high', 'REP-0019': 'high', 'overall': 'high', 'corpus_incidence': '未抽样验证，不预设全库错误率'} | {'overall': '未真正修复；两项均为被规则掩盖但仍存在', 'candidate_suppression_is_not_semantic_fix': True, 'inventory_caveat': '当前inventory_v2.json的schema_version=3、规范数26617，已是v3结果；核对以该inventory为主，并用当前semantic_extract.py的内存重抽取交叉验证。'} |
