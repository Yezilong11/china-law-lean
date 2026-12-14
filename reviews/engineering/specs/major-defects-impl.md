你是china-law-lean项目的法律语义抽取工程师。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：真正修复两个major级语义缺陷，而不是继续压制候选。

必须读取：
1. reviews/legal-experts/major-defects.md/json
2. cnlaw/semantic_extract.py
3. data/normalized/legislation-law-2023.json
4. data/normalized/labor-contract-law-2012.json
5. data/semantic/inventory_v2.json

要求：
- 立法法第111条：正确识别两款审查主体、主动审查/专项审查权限、对象范围、根据需要条件、record_review阶段；不得出现根据/并残片。
- 劳动合同法第80、81、84、86、88、89、90、93、95条：正确识别责任主体、触发行为、损害/因果关系和后果；通用赔偿责任不得单独充当规则身份。
- 增加major-defects.json中的16条回归断言。
- 全库检索备案审查、报送备案、主动审查、专项审查、可以根据、并可以，列出同型风险条款并抽查。
- 重新生成inventory和审计报告，确认候选没有靠规则掩盖。
- 更新Lean语义模块并构建。

输出：
1. 代码与测试修改。
2. reviews/engineering/major-defects-implementation.md
3. reviews/engineering/major-defects-regression.json

验收：16条断言全部通过；全量Python测试通过；Lean构建通过。
