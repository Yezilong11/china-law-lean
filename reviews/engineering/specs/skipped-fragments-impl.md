你是china-law-lean项目的法律文本抽取工程师。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：修复v3过度隔离附件/表格的问题，并按专家结论恢复真实规范。

必须读取：
1. reviews/legal-experts/skipped-fragments.json
2. cnlaw/semantic_extract.py
3. data/semantic/inventory_v2.json
4. data/normalized/<document-id>.json

要求：
- 实现R1—R8提取规则。
- 删除会命中“代表十分之一/三分之二”的宽泛“表X”正则。
- region状态不得无条件吸附后续段落；规范优先于隔离。
- 附件/表格中出现义务、禁止、许可、权力、程序、法律效果、定义、废止、保留、施行、决定、仅适用、只征收一项等标记时，正常抽取。
- 表格先重建行，再生成规范实例；保存整行source span和列语义。
- 港澳基本法附件按规范性附件处理；刑法附件区分规范主干与证据成员；海洋倾废附件恢复禁止物质和例外。
- 定义和计数口径在附件/表格中恢复为Definition。
- 纯标题、表头、日期、图案说明、续表、竖排拆字继续隔离；决定标题和列名文件保留为evidence。
- 目标：812个片段恢复为规范或定义，119个结构噪声继续隔离，78个证据成员保留。
- 增加回归测试，覆盖公司法的“代表十分之一/三分之二”、港澳附件三、刑法第452条、资源税表、个税表注、事故等级表。

输出：
1. 代码与测试修改。
2. reviews/engineering/skipped-fragments-implementation.md
3. reviews/engineering/skipped-fragments-regression.json

验收：全量Python测试通过；数据一致性0错误；Lean构建通过；不得靠整体关闭隔离通过。
