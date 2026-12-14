你是中国法律规范建模专家。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：关闭两个 major 历史复核记录，并确认当前代码真正修复了语义缺陷。

记录：
1. repeat-06:REP-0001，劳动合同法通用责任模板。
2. repeat-06:REP-0019，立法法第111条备案审查主体与动作。

必须读取：
1. data/semantic/gold/candidates.jsonl
2. reviews/legal-experts/major-defects.md/json
3. reviews/engineering/major-defects-implementation.md
4. tests/test_major_defects_regression.py
5. data/semantic/inventory_v2.json
6. cnlaw/semantic_extract.py

要求：
- 逐条核对16条回归断言和当前inventory中的实际规范实例。
- 判断每条记录是 closed_fixed / still_open / partially_fixed。
- 只有确认语义字段正确才允许关闭。
- 更新 data/semantic/gold/candidates.jsonl 中这两条记录的 adjudication_status、reasoning、recommendation。
- 重建 data/semantic/gold/summary.json 和 regression_negatives/positives，保持3161条完整。
- 输出 reviews/round2/major-closure.md 和 reviews/round2/major-closure.json。
- 不得修改其他候选或源码。

验收：两条记录均有明确关闭/未关闭结论；黄金集仍通过 gold-verify；16条major断言通过。
