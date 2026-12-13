# 重复规范模板候选复核报告（repeat-05 批）

## 概览

- 批次：`reviews/orca/slices/repeat-05.jsonl`
- 候选数：200（全部为 `rule=repeated_norm_template`、`category=heuristic_review`、原严重度 `review`）
- 复核依据：`data/semantic/inventory_v2.json`（按 `template.id` 取回全部实例）、`data/normalized/<doc>.json`（原文与条文上下文）、`data/reports/semantic-audit.json`、`docs/SEMANTIC_V2.md`、`reviews/orca/RUBRIC.md`，并核对 `cnlaw/semantic_audit.py` 的判重实现。
- 判定方法：先按 `template.id` 找齐实例，比较源区间、主体、阶段、条件、例外、动作原文；再区分“表格碎片”“并行样板条款”“动作短语重合的不同规范”。重复规范须同源区间、同模态、同动作，文本相同但适用对象/情形不同不认定为重复。
- 结论：**本批未发现真实规范冲突、定义冲突、循环或规则重复**。`confirmed_issue=0`、`ambiguity=0`、`external_law_dependency=0`、`insufficient_evidence=0`；`model_artifact=122`、`not_issue=78`。

### 判定分布

| 判定 | 数量 |
|---|---:|
| confirmed_issue | 0 |
| ambiguity | 0 |
| model_artifact | 122 |
| not_issue | 78 |
| external_law_dependency | 0 |
| insufficient_evidence | 0 |
| **合计** | **200** |

模型伪阳性的内部构成：表格碎片 56、模板动作短语过粗 66。
严重度：全部 `none`（无 blocking/major/minor）；置信度：全部 `high`。

### 按文档分布

| 文档 | 候选数 | model_artifact | not_issue |
|---|---:|---:|---:|
| 中华人民共和国航道法 | 1 | 0 | 1 |
| 中华人民共和国环境保护税法 | 24 | 24 | 0 |
| 中华人民共和国船舶吨税法 | 4 | 4 | 0 |
| 计算机软件保护条例 | 3 | 3 | 0 |
| 现役军人和人民武装警察居民身份证申领发放办法 | 1 | 0 | 1 |
| 中华人民共和国邮政法实施细则 | 1 | 1 | 0 |
| 中华人民共和国城镇集体所有制企业条例 | 2 | 1 | 1 |
| 企业国有资产监督管理暂行条例 | 2 | 1 | 1 |
| 农民承担费用和劳务管理条例 | 3 | 3 | 0 |
| 规划环境影响评价条例 | 4 | 2 | 2 |
| 中国公民往来台湾地区管理办法 | 2 | 2 | 0 |
| 医疗废物管理条例 | 4 | 0 | 4 |
| 防治船舶污染海洋环境管理条例 | 2 | 2 | 0 |
| 放射性物品运输安全管理条例 | 8 | 3 | 5 |
| 乡村医生从业管理条例 | 3 | 0 | 3 |
| 民用运力国防动员条例 | 1 | 0 | 1 |
| 安全生产许可证条例 | 1 | 0 | 1 |
| 危险废物经营许可证管理办法 | 3 | 1 | 2 |
| 电力安全事故应急处置和调查处理条例 | 14 | 11 | 3 |
| 放射性废物安全管理条例 | 6 | 1 | 5 |
| 违反行政事业性收费和罚没收入收支两条线管理规定行政处分暂行规定 | 4 | 0 | 4 |
| 对外劳务合作管理条例 | 3 | 2 | 1 |
| 财政违法行为处罚处分条例 | 9 | 1 | 8 |
| 中国人民解放军实施《中华人民共和国执业医师法》办法 | 2 | 0 | 2 |
| 放射性同位素与射线装置安全和防护条例 | 8 | 2 | 6 |
| 民用爆炸物品安全管理条例 | 7 | 4 | 3 |
| 中国公民因私事往来香港地区或者澳门地区的暂行管理办法 | 1 | 0 | 1 |
| 行政区划管理条例 | 1 | 0 | 1 |
| 中华人民共和国价格管理条例 | 1 | 0 | 1 |
| 医疗用毒性药品管理办法 | 1 | 1 | 0 |
| 中华人民共和国资源税法 | 8 | 8 | 0 |
| 防治海洋工程建设项目污染损害海洋环境管理条例 | 3 | 2 | 1 |
| 金融机构撤销条例 | 2 | 0 | 2 |
| 卫星地面接收设施接收外国卫星传送电视节目管理办法 | 1 | 1 | 0 |
| 医疗事故处理条例 | 4 | 1 | 3 |
| 中国公民出国旅游管理办法 | 1 | 1 | 0 |
| 废弃电器电子产品回收处理管理条例 | 1 | 1 | 0 |
| 中华人民共和国商标法实施条例 | 9 | 9 | 0 |
| 结汇、售汇及付汇管理规定 | 2 | 1 | 1 |
| 军服管理条例 | 2 | 0 | 2 |
| 中华人民共和国森林法 | 3 | 2 | 1 |
| 排污许可管理条例 | 6 | 4 | 2 |
| 中国人民解放军选举全国人民代表大会和县级以上地方各级人民代表大会代表的办法 | 2 | 2 | 0 |
| 中华人民共和国湿地保护法 | 1 | 1 | 0 |
| 中华人民共和国工会法 | 1 | 1 | 0 |
| 中华人民共和国野生动物保护法 | 3 | 1 | 2 |
| 中华人民共和国关税法 | 5 | 2 | 3 |
| 消耗臭氧层物质管理条例 | 3 | 0 | 3 |
| 中华人民共和国个人所得税法 | 13 | 13 | 0 |
| 中华人民共和国劳动合同法 | 4 | 3 | 1 |

## 汇总表

| 候选 | 文档 / 条 | 实例数 | 判定 | 置信度 | 严重度 | 要点 |
|---|---|---:|---|---|---|---|
| REP-0001 | 中华人民共和国航道法 / §42、43 | 2 | not_issue | high | none | 并行条款 |
| REP-0002 | 中华人民共和国环境保护税法 / §5 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0003 | 中华人民共和国环境保护税法 / §29 | 4 | model_artifact | high | none | 表格碎片 |
| REP-0004 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0005 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0006 | 中华人民共和国环境保护税法 / §29 | 4 | model_artifact | high | none | 表格碎片 |
| REP-0007 | 中华人民共和国环境保护税法 / §29 | 4 | model_artifact | high | none | 表格碎片 |
| REP-0008 | 中华人民共和国环境保护税法 / §29 | 3 | model_artifact | high | none | 表格碎片 |
| REP-0009 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0010 | 中华人民共和国环境保护税法 / §29 | 7 | model_artifact | high | none | 表格碎片 |
| REP-0011 | 中华人民共和国环境保护税法 / §29 | 22 | model_artifact | high | none | 表格碎片 |
| REP-0012 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0013 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0014 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0015 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0016 | 中华人民共和国环境保护税法 / §29 | 8 | model_artifact | high | none | 表格碎片 |
| REP-0017 | 中华人民共和国环境保护税法 / §29 | 3 | model_artifact | high | none | 表格碎片 |
| REP-0018 | 中华人民共和国环境保护税法 / §29 | 6 | model_artifact | high | none | 表格碎片 |
| REP-0019 | 中华人民共和国环境保护税法 / §29 | 3 | model_artifact | high | none | 表格碎片 |
| REP-0020 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0021 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0022 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0023 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0024 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0025 | 中华人民共和国环境保护税法 / §29 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0026 | 中华人民共和国船舶吨税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0027 | 中华人民共和国船舶吨税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0028 | 中华人民共和国船舶吨税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0029 | 中华人民共和国船舶吨税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0030 | 计算机软件保护条例 / §8 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0031 | 计算机软件保护条例 / §19、20 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0032 | 计算机软件保护条例 / §23、24 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0033 | 现役军人和人民武装警察居民身份… / §16 | 2 | not_issue | high | none | 并行条款 |
| REP-0034 | 中华人民共和国邮政法实施细则 / §45、47 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0035 | 中华人民共和国城镇集体所有制企… / §12、33 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0036 | 中华人民共和国城镇集体所有制企… / §58、62 | 2 | not_issue | high | none | 并行条款 |
| REP-0037 | 企业国有资产监督管理暂行条例 / §36、38 | 2 | not_issue | high | none | 并行条款 |
| REP-0038 | 企业国有资产监督管理暂行条例 / §39 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0039 | 农民承担费用和劳务管理条例 / §17、18 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0040 | 农民承担费用和劳务管理条例 / §22、23 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0041 | 农民承担费用和劳务管理条例 / §29、31 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0042 | 规划环境影响评价条例 / §11、19、25 | 3 | model_artifact | high | none | 模板过粗 |
| REP-0043 | 规划环境影响评价条例 / §13、22 | 2 | not_issue | high | none | 并行条款 |
| REP-0044 | 规划环境影响评价条例 / §15、16 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0045 | 规划环境影响评价条例 / §15、16 | 2 | not_issue | high | none | 并行条款 |
| REP-0046 | 中国公民往来台湾地区管理办法 / §7、14 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0047 | 中国公民往来台湾地区管理办法 / §30、32 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0048 | 医疗废物管理条例 / §43、47、48、49、50、51 | 6 | not_issue | high | none | 并行条款 |
| REP-0049 | 医疗废物管理条例 / §47、48 | 2 | not_issue | high | none | 并行条款 |
| REP-0050 | 医疗废物管理条例 / §47、49 | 2 | not_issue | high | none | 并行条款 |
| REP-0051 | 医疗废物管理条例 / §48、51 | 2 | not_issue | high | none | 并行条款 |
| REP-0052 | 防治船舶污染海洋环境管理条例 / §5、7 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0053 | 防治船舶污染海洋环境管理条例 / §38 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0054 | 放射性物品运输安全管理条例 / §10、26 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0055 | 放射性物品运输安全管理条例 / §10、26 | 2 | not_issue | high | none | 并行条款 |
| REP-0056 | 放射性物品运输安全管理条例 / §11、26、35 | 3 | not_issue | high | none | 并行条款 |
| REP-0057 | 放射性物品运输安全管理条例 / §16、40 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0058 | 放射性物品运输安全管理条例 / §35、41 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0059 | 放射性物品运输安全管理条例 / §50、51、53、55 | 4 | not_issue | high | none | 并行条款 |
| REP-0060 | 放射性物品运输安全管理条例 / §52、56、57、59 | 5 | not_issue | high | none | 并行条款 |
| REP-0061 | 放射性物品运输安全管理条例 / §62、64、65、66 | 4 | not_issue | high | none | 并行条款 |
| REP-0062 | 乡村医生从业管理条例 / §41、42 | 2 | not_issue | high | none | 并行条款 |
| REP-0063 | 乡村医生从业管理条例 / §41、42、47 | 3 | not_issue | high | none | 并行条款 |
| REP-0064 | 乡村医生从业管理条例 / §45、46 | 2 | not_issue | high | none | 并行条款 |
| REP-0065 | 民用运力国防动员条例 / §46、47、48、49、51 | 5 | not_issue | high | none | 并行条款 |
| REP-0066 | 安全生产许可证条例 / §18、21 | 2 | not_issue | high | none | 并行条款 |
| REP-0067 | 危险废物经营许可证管理办法 / §5、6 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0068 | 危险废物经营许可证管理办法 / §9、13 | 2 | not_issue | high | none | 并行条款 |
| REP-0069 | 危险废物经营许可证管理办法 / §25、30 | 2 | not_issue | high | none | 并行条款 |
| REP-0070 | 电力安全事故应急处置和调查处理… / §10、24 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0071 | 电力安全事故应急处置和调查处理… / §23 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0072 | 电力安全事故应急处置和调查处理… / §27、30 | 2 | not_issue | high | none | 并行条款 |
| REP-0073 | 电力安全事故应急处置和调查处理… / §27、28、30、33 | 4 | not_issue | high | none | 并行条款 |
| REP-0074 | 电力安全事故应急处置和调查处理… / §27、32 | 2 | not_issue | high | none | 并行条款 |
| REP-0075 | 电力安全事故应急处置和调查处理… / §37 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0076 | 电力安全事故应急处置和调查处理… / §37 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0077 | 电力安全事故应急处置和调查处理… / §37 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0078 | 电力安全事故应急处置和调查处理… / §37 | 3 | model_artifact | high | none | 表格碎片 |
| REP-0079 | 电力安全事故应急处置和调查处理… / §37 | 5 | model_artifact | high | none | 表格碎片 |
| REP-0080 | 电力安全事故应急处置和调查处理… / §37 | 5 | model_artifact | high | none | 表格碎片 |
| REP-0081 | 电力安全事故应急处置和调查处理… / §37 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0082 | 电力安全事故应急处置和调查处理… / §37 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0083 | 电力安全事故应急处置和调查处理… / §37 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0084 | 放射性废物安全管理条例 / §13、16 | 2 | not_issue | high | none | 并行条款 |
| REP-0085 | 放射性废物安全管理条例 / §18、26 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0086 | 放射性废物安全管理条例 / §18、26 | 2 | not_issue | high | none | 并行条款 |
| REP-0087 | 放射性废物安全管理条例 / §36、37、38、41、43 | 5 | not_issue | high | none | 并行条款 |
| REP-0088 | 放射性废物安全管理条例 / §37、38 | 2 | not_issue | high | none | 并行条款 |
| REP-0089 | 放射性废物安全管理条例 / §39、40、42 | 3 | not_issue | high | none | 并行条款 |
| REP-0090 | 违反行政事业性收费和罚没收入收… / §6、7、14、17 | 4 | not_issue | high | none | 并行条款 |
| REP-0091 | 违反行政事业性收费和罚没收入收… / §9、12 | 2 | not_issue | high | none | 并行条款 |
| REP-0092 | 违反行政事业性收费和罚没收入收… / §13、18、19 | 3 | not_issue | high | none | 并行条款 |
| REP-0093 | 违反行政事业性收费和罚没收入收… / §15、16、20 | 3 | not_issue | high | none | 并行条款 |
| REP-0094 | 对外劳务合作管理条例 / §8、40 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0095 | 对外劳务合作管理条例 / §12、21、23 | 4 | model_artifact | high | none | 模板过粗 |
| REP-0096 | 对外劳务合作管理条例 / §39、47 | 2 | not_issue | high | none | 并行条款 |
| REP-0097 | 财政违法行为处罚处分条例 / §3、4、5、6、7、8、10、11、12 | 9 | not_issue | high | none | 并行条款 |
| REP-0098 | 财政违法行为处罚处分条例 / §3、7、10 | 3 | not_issue | high | none | 并行条款 |
| REP-0099 | 财政违法行为处罚处分条例 / §3、17、21 | 3 | not_issue | high | none | 并行条款 |
| REP-0100 | 财政违法行为处罚处分条例 / §4、6、8 | 3 | not_issue | high | none | 并行条款 |
| REP-0101 | 财政违法行为处罚处分条例 / §4、5、6、8、9、18、28 | 7 | not_issue | high | none | 并行条款 |
| REP-0102 | 财政违法行为处罚处分条例 / §4、5、6、8、9、12、16、18、28 | 9 | not_issue | high | none | 并行条款 |
| REP-0103 | 财政违法行为处罚处分条例 / §4、13 | 4 | model_artifact | high | none | 模板过粗 |
| REP-0104 | 财政违法行为处罚处分条例 / §11、12 | 2 | not_issue | high | none | 并行条款 |
| REP-0105 | 财政违法行为处罚处分条例 / §13、14、16 | 3 | not_issue | high | none | 并行条款 |
| REP-0106 | 中国人民解放军实施《中华人民共… / §17、18、21 | 3 | not_issue | high | none | 并行条款 |
| REP-0107 | 中国人民解放军实施《中华人民共… / §18、21 | 2 | not_issue | high | none | 并行条款 |
| REP-0108 | 放射性同位素与射线装置安全和防… / §9、13、18、20 | 4 | not_issue | high | none | 并行条款 |
| REP-0109 | 放射性同位素与射线装置安全和防… / §17、19 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0110 | 放射性同位素与射线装置安全和防… / §17、22 | 2 | not_issue | high | none | 并行条款 |
| REP-0111 | 放射性同位素与射线装置安全和防… / §17、22 | 2 | not_issue | high | none | 并行条款 |
| REP-0112 | 放射性同位素与射线装置安全和防… / §22、37 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0113 | 放射性同位素与射线装置安全和防… / §50、51、55、60、61 | 6 | not_issue | high | none | 并行条款 |
| REP-0114 | 放射性同位素与射线装置安全和防… / §53、56 | 2 | not_issue | high | none | 并行条款 |
| REP-0115 | 放射性同位素与射线装置安全和防… / §54、57 | 2 | not_issue | high | none | 并行条款 |
| REP-0116 | 民用爆炸物品安全管理条例 / §11、18、31 | 3 | model_artifact | high | none | 模板过粗 |
| REP-0117 | 民用爆炸物品安全管理条例 / §11、31 | 2 | not_issue | high | none | 并行条款 |
| REP-0118 | 民用爆炸物品安全管理条例 / §18、31 | 2 | not_issue | high | none | 并行条款 |
| REP-0119 | 民用爆炸物品安全管理条例 / §19、32 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0120 | 民用爆炸物品安全管理条例 / §28、41 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0121 | 民用爆炸物品安全管理条例 / §39、41 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0122 | 民用爆炸物品安全管理条例 / §45、46、48、49 | 4 | not_issue | high | none | 并行条款 |
| REP-0123 | 中国公民因私事往来香港地区或者… / §27、28、29 | 3 | not_issue | high | none | 并行条款 |
| REP-0124 | 行政区划管理条例 / §24、25 | 2 | not_issue | high | none | 并行条款 |
| REP-0125 | 中华人民共和国价格管理条例 / §28、34 | 2 | not_issue | high | none | 并行条款 |
| REP-0126 | 医疗用毒性药品管理办法 / §9、10 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0127 | 中华人民共和国资源税法 / §1、5 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0128 | 中华人民共和国资源税法 / §17 | 8 | model_artifact | high | none | 表格碎片 |
| REP-0129 | 中华人民共和国资源税法 / §17 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0130 | 中华人民共和国资源税法 / §17 | 19 | model_artifact | high | none | 表格碎片 |
| REP-0131 | 中华人民共和国资源税法 / §17 | 3 | model_artifact | high | none | 表格碎片 |
| REP-0132 | 中华人民共和国资源税法 / §17 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0133 | 中华人民共和国资源税法 / §17 | 5 | model_artifact | high | none | 表格碎片 |
| REP-0134 | 中华人民共和国资源税法 / §17 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0135 | 防治海洋工程建设项目污染损害海… / §22、34 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0136 | 防治海洋工程建设项目污染损害海… / §34 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0137 | 防治海洋工程建设项目污染损害海… / §49、52 | 2 | not_issue | high | none | 并行条款 |
| REP-0138 | 金融机构撤销条例 / §31、32 | 2 | not_issue | high | none | 并行条款 |
| REP-0139 | 金融机构撤销条例 / §35、36 | 2 | not_issue | high | none | 并行条款 |
| REP-0140 | 卫星地面接收设施接收外国卫星传… / §11、12 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0141 | 医疗事故处理条例 / §14、38 | 2 | not_issue | high | none | 并行条款 |
| REP-0142 | 医疗事故处理条例 / §20、39 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0143 | 医疗事故处理条例 / §50 | 2 | not_issue | high | none | 并行条款 |
| REP-0144 | 医疗事故处理条例 / §50 | 2 | not_issue | high | none | 并行条款 |
| REP-0145 | 中国公民出国旅游管理办法 / §27、32 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0146 | 废弃电器电子产品回收处理管理条例 / §31、32 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0147 | 中华人民共和国商标法实施条例 / §13、14 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0148 | 中华人民共和国商标法实施条例 / §27、59 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0149 | 中华人民共和国商标法实施条例 / §30、31、32、57、60 | 5 | model_artifact | high | none | 模板过粗 |
| REP-0150 | 中华人民共和国商标法实施条例 / §37 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0151 | 中华人民共和国商标法实施条例 / §37 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0152 | 中华人民共和国商标法实施条例 / §62 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0153 | 中华人民共和国商标法实施条例 / §65、66 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0154 | 中华人民共和国商标法实施条例 / §92 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0155 | 中华人民共和国商标法实施条例 / §92 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0156 | 结汇、售汇及付汇管理规定 / §13 | 2 | not_issue | high | none | 并行条款 |
| REP-0157 | 结汇、售汇及付汇管理规定 / §27 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0158 | 军服管理条例 / §12、16、17 | 3 | not_issue | high | none | 并行条款 |
| REP-0159 | 军服管理条例 / §13、15 | 2 | not_issue | high | none | 并行条款 |
| REP-0160 | 中华人民共和国森林法 / §17、18 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0161 | 中华人民共和国森林法 / §20 | 2 | not_issue | high | none | 并行条款 |
| REP-0162 | 中华人民共和国森林法 / §73、74 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0163 | 排污许可管理条例 / §2、24、30 | 3 | model_artifact | high | none | 模板过粗 |
| REP-0164 | 排污许可管理条例 / §9、24 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0165 | 排污许可管理条例 / §12 | 2 | not_issue | high | none | 并行条款 |
| REP-0166 | 排污许可管理条例 / §19、21 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0167 | 排污许可管理条例 / §34、44 | 2 | not_issue | high | none | 并行条款 |
| REP-0168 | 排污许可管理条例 / §40、41 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0169 | 中国人民解放军选举全国人民代表… / §18 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0170 | 中国人民解放军选举全国人民代表… / §33、34 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0171 | 中华人民共和国湿地保护法 / §34、35 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0172 | 中华人民共和国工会法 / §21、22 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0173 | 中华人民共和国野生动物保护法 / §23、41 | 2 | not_issue | high | none | 并行条款 |
| REP-0174 | 中华人民共和国野生动物保护法 / §37、40 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0175 | 中华人民共和国野生动物保护法 / §45、47、48、49、50、52、53、55、56、57、58、59、60 | 18 | not_issue | high | none | 并行条款 |
| REP-0176 | 中华人民共和国关税法 / §26、28 | 2 | not_issue | high | none | 并行条款 |
| REP-0177 | 中华人民共和国关税法 / §26、28 | 2 | not_issue | high | none | 并行条款 |
| REP-0178 | 中华人民共和国关税法 / §37、38 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0179 | 中华人民共和国关税法 / §51、52 | 2 | not_issue | high | none | 并行条款 |
| REP-0180 | 中华人民共和国关税法 / §66 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0181 | 消耗臭氧层物质管理条例 / §12、14 | 2 | not_issue | high | none | 并行条款 |
| REP-0182 | 消耗臭氧层物质管理条例 / §35、36、38 | 3 | not_issue | high | none | 并行条款 |
| REP-0183 | 消耗臭氧层物质管理条例 / §39、40 | 2 | not_issue | high | none | 并行条款 |
| REP-0184 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0185 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0186 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0187 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0188 | 中华人民共和国个人所得税法 / §22 | 3 | model_artifact | high | none | 表格碎片 |
| REP-0189 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0190 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0191 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0192 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0193 | 中华人民共和国个人所得税法 / §22 | 3 | model_artifact | high | none | 表格碎片 |
| REP-0194 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0195 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0196 | 中华人民共和国个人所得税法 / §22 | 2 | model_artifact | high | none | 表格碎片 |
| REP-0197 | 中华人民共和国劳动合同法 / §19、70 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0198 | 中华人民共和国劳动合同法 / §22、23 | 2 | model_artifact | high | none | 模板过粗 |
| REP-0199 | 中华人民共和国劳动合同法 / §36、37、38、39、40 | 6 | model_artifact | high | none | 模板过粗 |
| REP-0200 | 中华人民共和国劳动合同法 / §42、44 | 2 | not_issue | high | none | 并行条款 |

## 关键分析

### 1. 表格碎片导致的系统性伪重复

共 56 项（REP-0003–REP-0025、REP-0026–REP-0029、REP-0075–REP-0083、REP-0128–REP-0134、REP-0184–REP-0196）。集中在：《环境保护税法》第29条附表一/二（`备注`、`每污染当量`、`固体废物`、`0.02` 等单元与数值），《船舶吨税法》第22条税率表（`1年/90日/30日`），《电力安全事故应急处置和调查处理条例》第37条事故等级表（`重`、`大`、`事`、`故`、`续表` 等被按单字切分），《资源税法》第17条税目税率表（`原矿`、`选矿`、`6％`），《个人所得税法》第22条税率表（`级数`、`税率（%）`、`3`、`10` 等）。这些字符串不具备规范结构（无主体—条件—动作），重复出现只是表格排版使然。

### 2. 模板动作短语过粗

共 66 项。典型为共享“构成犯罪的，依法追究刑事责任”“逾期不改正的，处…罚款”“具备下列条件”“包括下列内容”“解除劳动合同”等高频套语，但各实例的违法行为、主体、幅度、条件明显不同。例如 `REP-0038` 同条两款的 5 年与终身禁业、`REP-0071` 的 60 日与 45 日延长上限、`REP-0095` 的四种“不得组织劳务人员赴国外工作”的前置条件、`REP-0199` 第36–40条六种解除情形，均属不同法律规则。判重键只含动作短语，故为口径问题。

### 3. 并行样板条款不是规则重复

共 78 项。多为同一部法规在多个罚则条文中重复同一责任套语（如“构成犯罪的，依法追究刑事责任”在《野生动物保护法》出现 18 处），或同一条不同款项对不同情形规定同一标准（如《医疗事故处理条例》第50条第（五）（八）项相同的年龄上限）。这些条款分别对应不同违法行为或对象，属于并行立法技术，按 RUBRIC 与 SEMANTIC_V2 不构成规则重复，也不冲突。

### 4. 需要协调者关注的边界项

- **枚举项作为模板实例**：`REP-0055`（申请材料清单第（二）项）、`REP-0074`（事故责任清单第（一）项）、`REP-0117`/`REP-0118`（许可条件项）、`REP-0167`（禁止行为项）、`REP-0176`/`REP-0177`（完税价格组成项）、`REP-0200`（兜底情形项）等，同一项目文字在两个条文中重复出现。本批按“并行条款”判为 not_issue，但严格说这些是依附于不同引导句的列举项（继承条件不同），若后续统一口径可改判 model_artifact。
- **法条内重述**：`REP-0110`/`REP-0111`（《放射性同位素与射线装置安全和防护条例》第17条第（三）项与第22条第2款对放射源标号要求逐字重述）、`REP-0179`（《关税法》第51条与第52条第（四）项三个月退税期限）、`REP-0086`（《放射性废物安全管理条例》第18/26条对贮存单位与处置单位的同一应急报告句）。文本确实重复，但适用对象/情形不同，判为并行条款。
- 若协调者要求把“同一套语在多个罚则条文重复”也视为需合并的规则重复，则本批约 78 项 `not_issue` 需重新定级；但这与 RUBRIC 的“平行立法”口径相反。

## 建议

1. 关闭本批全部候选；`repeat-05` 不新增真实规范缺陷。
2. 优化 `repeated_norm_template` 判重：对表格/附表内容排除或单独建模；`action_key` 纳入主体、对象与条件，或直接改为“同源区间+同模态+同动作”判重，可一次性消除本批绝大多数伪阳性。
3. 对枚举项与法条内重述建立明确口径，避免不同复核员在 `not_issue` 与 `model_artifact` 之间摇摆。
