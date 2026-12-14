你是中国法律案例与规范适用专家。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：收集并整理至少60个真实法律案例，用于真阳性回归。

来源优先级：
1. 最高人民法院公报案例、指导性案例、裁判文书；
2. 最高人民检察院指导性案例、典型案例；
3. 国家法律法规数据库、中国人大网、国务院官方政策；
4. 省级法院/检察院官方典型案例。

覆盖至少6类：
- 义务与禁止冲突；
- 法定例外与优先适用；
- 外部法依赖；
- 定义或构成要件解释；
- 程序、举证和救济；
- 责任触发条件；
- 版本与时间适用（如可得）。

输出 data/semantic/regression/real_cases.jsonl，每行：
- case_id
- case_title
- court_or_agency
- case_number
- decision_date
- official_url
- facts
- legal_issue
- applicable_norm_ids（尽量对应inventory）
- expected_result
- detector_family
- source_quote
- confidence

同时输出 reviews/round2/real-cases.md，包含来源统计、覆盖矩阵和无法映射的案例。

要求：
- 不得编造案号、法院、日期或URL。
- 每个案例必须有官方来源。
- 至少60个，少于60个需说明原因。
- 只写指定数据与报告，不修改源码或黄金集。
