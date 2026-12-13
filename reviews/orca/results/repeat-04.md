# repeat-04 复核结果

- 批次：repeat-04（重复规范模板候选）
- 候选总数：200
- 规则类型：repeated_norm_template（全部）
- 判定分布：model_artifact=32，not_issue=168
- 严重度分布：minor=32，none=168

## 复核结论

本批 200 项全部为 repeated_norm_template 启发式候选，经逐项核对 inventory_v2 全量实例、原文区间、主体、阶段、条件与例外后，未发现真实的规范重复、冲突、循环或定义冲突：

- **168 项 not_issue**：同一 template.id 的实例虽共享模态与动作短语，但分属不同条文/款项、不同主体（侦查机关/人民检察院/人民法院/行政机关/保险人/纳税人等）、不同阶段或不同适用条件，属于立法为不同情形分别设定的并行规则，不是同一法律规则的重复。
- **32 项 model_artifact**：集中于《香港特别行政区基本法》第160条、《澳门特别行政区基本法》第145条的附件与全国人大常委会决定文本，属于文档汇编、附件并入末条、抽取片段与版本口径问题。

## 关键分析

### 1. 并行条款被误判为重复（not_issue）

刑事诉讼法（2012/2018）及多数单行法中的候选，模板键只取“文档+模态+动作”，把不同主体、阶段、条件的规范并入同一模板。典型如：

- REP-0002「委托辩护人」：侦查机关第一次讯问时告知、人民检察院收到移送起诉材料三日内告知、人民法院受理案件三日内告知，主体与阶段各异，是三项并行程序义务。
- REP-0025「拘留后二十四小时内讯问」：公安机关（第84条）与人民检察院自侦案件（第164条）分别规定，非重复。
- REP-0166「构成犯罪的，依法追究刑事责任」在税收征管法出现 9 次，分别附随不同的违法行为与罚则，属立法惯例的援引性责任条款，不构成冲突。
- REP-0196～REP-0200：航道法第35条为禁止性行为清单，第42条为对应罚则条件，属“禁止+罚则”结构，非重复。

### 2. 基本法附件/决定的归属与版本问题（model_artifact）

《香港特别行政区基本法》normalized 文档的第160条正文实际纳入了“附件一/附件二/附件三”及多份全国人大常委会决定、1990 原附件、2010 修正案与 2021 修订附件；《澳门特别行政区基本法》第145条同样纳入附件与修正案。由此产生两类伪重复：

- **片段型**：工商、金融界，200人/300人/30人/35人/80人/10人/7人/12人/115人，功能团体选举的议员，选举委员会每届任期五年，全国人民代表大会常务委员会关于增加……的决定 等，被当作规范实例抽取，实为界别、名额、标题或款目标签，不是规范语句。
- **版本型**：如 REP-0124（100名 vs 150名提名门槛）、REP-0144（50名 vs 66名）、REP-0131（200人 vs 300人）等，分别来自原附件与修订/修正案。2021 修订附件已明文规定“原附件一及有关修正案不再施行”“原附件二及有关修正案不再施行”，故并非同时有效的重复规则，冲突风险由版本共存造成，属归属/版本口径问题。

## 分文档统计

| 文档 | not_issue | model_artifact | 合计 |
|---|---:|---:|---:|
| criminal-procedure-law-2012 | 53 | 0 | 53 |
| criminal-procedure-law-2018 | 64 | 0 | 64 |
| external-audit-2c909fdd678bf17901678bf5c6680131 | 1 | 18 | 19 |
| external-audit-2c909fdd678bf17901678bf5d0280195 | 2 | 14 | 16 |
| external-audit-2c909fdd678bf17901678bf5d73701a9 | 1 | 0 | 1 |
| external-audit-2c909fdd678bf17901678bf70e16059b | 6 | 0 | 6 |
| external-audit-2c909fdd678bf17901678bf736e30627 | 3 | 0 | 3 |
| external-audit-2c909fdd678bf17901678bf78cff0785 | 6 | 0 | 6 |
| external-audit-2c909fdd678bf17901678bf7bb6307f3 | 3 | 0 | 3 |
| external-audit-2c909fdd678bf17901678bf7c4060811 | 23 | 0 | 23 |
| external-audit-2c909fdd678bf17901678bf81e8c090b | 6 | 0 | 6 |

## 完整明细

| 候选 | 文档 | 条 | 判定 | 置信度 | 严重度 | 说明 |
|---|---|---:|---|---|---|---|
| REP-0001 | criminal-procedure-law-2012 | 28 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0002 | criminal-procedure-law-2012 | 33 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0003 | criminal-procedure-law-2012 | 33 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0004 | criminal-procedure-law-2012 | 34 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0005 | criminal-procedure-law-2012 | 37 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0006 | criminal-procedure-law-2012 | 44 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0007 | criminal-procedure-law-2012 | 47 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0008 | criminal-procedure-law-2012 | 52 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0009 | criminal-procedure-law-2012 | 52 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0010 | criminal-procedure-law-2012 | 54 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0011 | criminal-procedure-law-2012 | 62 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0012 | criminal-procedure-law-2012 | 69 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0013 | criminal-procedure-law-2012 | 69 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0014 | criminal-procedure-law-2012 | 69 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0015 | criminal-procedure-law-2012 | 69 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0016 | criminal-procedure-law-2012 | 69 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0017 | criminal-procedure-law-2012 | 69 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0018 | criminal-procedure-law-2012 | 72 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0019 | criminal-procedure-law-2012 | 72 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0020 | criminal-procedure-law-2012 | 73 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0021 | criminal-procedure-law-2012 | 75 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0022 | criminal-procedure-law-2012 | 77 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0023 | criminal-procedure-law-2012 | 79 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0024 | criminal-procedure-law-2012 | 83 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0025 | criminal-procedure-law-2012 | 84 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0026 | criminal-procedure-law-2012 | 84 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0027 | criminal-procedure-law-2012 | 84 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0028 | criminal-procedure-law-2012 | 86 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0029 | criminal-procedure-law-2012 | 88 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0030 | criminal-procedure-law-2012 | 89 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0031 | criminal-procedure-law-2012 | 89 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0032 | criminal-procedure-law-2012 | 90 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0033 | criminal-procedure-law-2012 | 99 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0034 | criminal-procedure-law-2012 | 110 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0035 | criminal-procedure-law-2012 | 117 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0036 | criminal-procedure-law-2012 | 120 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0037 | criminal-procedure-law-2012 | 148 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0038 | criminal-procedure-law-2012 | 149 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0039 | criminal-procedure-law-2012 | 156 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0040 | criminal-procedure-law-2012 | 159 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0041 | criminal-procedure-law-2012 | 165 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0042 | criminal-procedure-law-2012 | 171 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0043 | criminal-procedure-law-2012 | 171 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0044 | criminal-procedure-law-2012 | 178 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0045 | criminal-procedure-law-2012 | 186 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0046 | criminal-procedure-law-2012 | 187 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0047 | criminal-procedure-law-2012 | 188 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0048 | criminal-procedure-law-2012 | 188 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0049 | criminal-procedure-law-2012 | 202 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0050 | criminal-procedure-law-2012 | 210 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0051 | criminal-procedure-law-2012 | 226 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0052 | criminal-procedure-law-2012 | 228 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0053 | criminal-procedure-law-2012 | 254 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0054 | criminal-procedure-law-2018 | 19 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0055 | criminal-procedure-law-2018 | 29 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0056 | criminal-procedure-law-2018 | 34 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0057 | criminal-procedure-law-2018 | 34 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0058 | criminal-procedure-law-2018 | 35 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0059 | criminal-procedure-law-2018 | 39 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0060 | criminal-procedure-law-2018 | 46 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0061 | criminal-procedure-law-2018 | 49 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0062 | criminal-procedure-law-2018 | 54 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0063 | criminal-procedure-law-2018 | 54 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0064 | criminal-procedure-law-2018 | 56 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0065 | criminal-procedure-law-2018 | 64 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0066 | criminal-procedure-law-2018 | 71 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0067 | criminal-procedure-law-2018 | 71 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0068 | criminal-procedure-law-2018 | 71 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0069 | criminal-procedure-law-2018 | 71 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0070 | criminal-procedure-law-2018 | 71 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0071 | criminal-procedure-law-2018 | 71 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0072 | criminal-procedure-law-2018 | 74 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0073 | criminal-procedure-law-2018 | 74 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0074 | criminal-procedure-law-2018 | 75 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0075 | criminal-procedure-law-2018 | 77 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0076 | criminal-procedure-law-2018 | 79 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0077 | criminal-procedure-law-2018 | 81 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0078 | criminal-procedure-law-2018 | 85 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0079 | criminal-procedure-law-2018 | 86 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0080 | criminal-procedure-law-2018 | 86 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0081 | criminal-procedure-law-2018 | 86 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0082 | criminal-procedure-law-2018 | 88 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0083 | criminal-procedure-law-2018 | 90 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0084 | criminal-procedure-law-2018 | 91 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0085 | criminal-procedure-law-2018 | 91 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0086 | criminal-procedure-law-2018 | 91 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0087 | criminal-procedure-law-2018 | 92 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0088 | criminal-procedure-law-2018 | 101 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0089 | criminal-procedure-law-2018 | 112 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0090 | criminal-procedure-law-2018 | 119 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0091 | criminal-procedure-law-2018 | 122 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0092 | criminal-procedure-law-2018 | 150 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0093 | criminal-procedure-law-2018 | 151 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0094 | criminal-procedure-law-2018 | 158 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0095 | criminal-procedure-law-2018 | 161 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0096 | criminal-procedure-law-2018 | 167 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0097 | criminal-procedure-law-2018 | 172 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0098 | criminal-procedure-law-2018 | 175 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0099 | criminal-procedure-law-2018 | 175 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0100 | criminal-procedure-law-2018 | 176 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0101 | criminal-procedure-law-2018 | 183 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0102 | criminal-procedure-law-2018 | 186 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0103 | criminal-procedure-law-2018 | 191 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0104 | criminal-procedure-law-2018 | 192 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0105 | criminal-procedure-law-2018 | 193 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0106 | criminal-procedure-law-2018 | 193 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0107 | criminal-procedure-law-2018 | 201 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0108 | criminal-procedure-law-2018 | 208 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0109 | criminal-procedure-law-2018 | 215 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0110 | criminal-procedure-law-2018 | 216 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0111 | criminal-procedure-law-2018 | 227 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0112 | criminal-procedure-law-2018 | 228 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0113 | criminal-procedure-law-2018 | 237 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0114 | criminal-procedure-law-2018 | 239 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0115 | criminal-procedure-law-2018 | 265 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0116 | criminal-procedure-law-2018 | 295 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0117 | criminal-procedure-law-2018 | 295 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0118 | ext-2c909fdd678bf17901678bf5c6680131 | 14 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0119 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0120 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0121 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0122 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0123 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0124 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0125 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0126 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0127 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0128 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0129 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0130 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0131 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0132 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0133 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0134 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0135 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0136 | ext-2c909fdd678bf17901678bf5c6680131 | 160 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0137 | ext-2c909fdd678bf17901678bf5d0280195 | 17 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0138 | ext-2c909fdd678bf17901678bf5d0280195 | 54 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0139 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0140 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0141 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0142 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0143 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0144 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0145 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0146 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0147 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0148 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0149 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0150 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0151 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0152 | ext-2c909fdd678bf17901678bf5d0280195 | 145 | model_artifact | high | minor | 附件/决定文本并入末条、片段或版本口径 |
| REP-0153 | ext-2c909fdd678bf17901678bf5d73701a9 | 15 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0154 | ext-2c909fdd678bf17901678bf70e16059b | 16 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0155 | ext-2c909fdd678bf17901678bf70e16059b | 21 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0156 | ext-2c909fdd678bf17901678bf70e16059b | 27 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0157 | ext-2c909fdd678bf17901678bf70e16059b | 28 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0158 | ext-2c909fdd678bf17901678bf70e16059b | 44 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0159 | ext-2c909fdd678bf17901678bf70e16059b | 52 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0160 | ext-2c909fdd678bf17901678bf736e30627 | 6 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0161 | ext-2c909fdd678bf17901678bf736e30627 | 12 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0162 | ext-2c909fdd678bf17901678bf736e30627 | 15 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0163 | ext-2c909fdd678bf17901678bf78cff0785 | 51 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0164 | ext-2c909fdd678bf17901678bf78cff0785 | 60 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0165 | ext-2c909fdd678bf17901678bf78cff0785 | 60 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0166 | ext-2c909fdd678bf17901678bf78cff0785 | 63 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0167 | ext-2c909fdd678bf17901678bf78cff0785 | 80 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0168 | ext-2c909fdd678bf17901678bf78cff0785 | 88 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0169 | ext-2c909fdd678bf17901678bf7bb6307f3 | 67 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0170 | ext-2c909fdd678bf17901678bf7bb6307f3 | 67 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0171 | ext-2c909fdd678bf17901678bf7bb6307f3 | 72 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0172 | ext-2c909fdd678bf17901678bf7c4060811 | 12 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0173 | ext-2c909fdd678bf17901678bf7c4060811 | 15 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0174 | ext-2c909fdd678bf17901678bf7c4060811 | 16 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0175 | ext-2c909fdd678bf17901678bf7c4060811 | 16 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0176 | ext-2c909fdd678bf17901678bf7c4060811 | 16 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0177 | ext-2c909fdd678bf17901678bf7c4060811 | 26 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0178 | ext-2c909fdd678bf17901678bf7c4060811 | 37 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0179 | ext-2c909fdd678bf17901678bf7c4060811 | 39 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0180 | ext-2c909fdd678bf17901678bf7c4060811 | 49 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0181 | ext-2c909fdd678bf17901678bf7c4060811 | 49 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0182 | ext-2c909fdd678bf17901678bf7c4060811 | 55 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0183 | ext-2c909fdd678bf17901678bf7c4060811 | 67 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0184 | ext-2c909fdd678bf17901678bf7c4060811 | 69 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0185 | ext-2c909fdd678bf17901678bf7c4060811 | 69 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0186 | ext-2c909fdd678bf17901678bf7c4060811 | 72 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0187 | ext-2c909fdd678bf17901678bf7c4060811 | 73 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0188 | ext-2c909fdd678bf17901678bf7c4060811 | 74 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0189 | ext-2c909fdd678bf17901678bf7c4060811 | 90 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0190 | ext-2c909fdd678bf17901678bf7c4060811 | 116 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0191 | ext-2c909fdd678bf17901678bf7c4060811 | 116 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0192 | ext-2c909fdd678bf17901678bf7c4060811 | 158 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0193 | ext-2c909fdd678bf17901678bf7c4060811 | 164 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0194 | ext-2c909fdd678bf17901678bf7c4060811 | 166 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0195 | ext-2c909fdd678bf17901678bf81e8c090b | 14 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0196 | ext-2c909fdd678bf17901678bf81e8c090b | 35 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0197 | ext-2c909fdd678bf17901678bf81e8c090b | 35 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0198 | ext-2c909fdd678bf17901678bf81e8c090b | 35 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0199 | ext-2c909fdd678bf17901678bf81e8c090b | 35 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |
| REP-0200 | ext-2c909fdd678bf17901678bf81e8c090b | 35 | not_issue | high | none | 并行规则，主体/阶段/条件不同 |

## 需协调者注意的争议项

1. 基本法附件被整段并入末条（第160/145条）是本批 32 项 model_artifact 的共同根因，属数据建模层面问题，建议单独在语义层修复，而非按法律冲突处理。
2. 少量“一般/特别条款”存在表述重叠（如 REP-0021、REP-0075 中“违反监视居住规定情节严重可以逮捕”与逮捕一般条款），但方向一致、无模态冲突，按 not_issue 处理；若后续要求严格去重可列为低优先级“表述冗余”。
3. REP-0166（9 次“构成犯罪依法追究刑事责任”）为立法援引惯例，非冲突；若以其作为“规则重复”统计会高估重复率。
