# external-10 候选复核结果

本批共 **200** 项候选，类别均为 `external_law_dependency` / 规则 `external_reference`。
复核依据 `docs/SEMANTIC_V2.md`、`reviews/orca/RUBRIC.md`、`data/semantic/inventory_v2.json`、
`data/normalized/<document-id>.json`、`data/reports/semantic-audit.json` 及官方公开法律文本。
每项均已逐条给出结论，无遗漏。

## 判定分布

| 判定 | 数量 |
|---|---|
| external_law_dependency | 100 |
| model_artifact | 92 |
| not_issue | 8 |

置信度：high=181，medium=19

严重度：minor=92，none=108

## 分类要点

### external_law_dependency（100）

- 具名法律/行政法规/军事法规：92 项，置信度多为 high。
- 对「法律、行政法规」体系的概括指引：1 项，置信度 medium。
- 国际条约/国际规则/国际组织章程/政府声明等国际法源：7 项，置信度 medium。

这些候选中，规则自身不完整，须结合被引外部法源（及所引条项）才能确定完整规范，属真实外部法依赖，不计为模型缺陷。

### model_artifact（92）

- 内部引用误报（本条/本法/本条例/本办法/本规则/前款/本法第X条）：23 项。
- 书名号包裹的非法律名称（证书/登记证/许可证/名单表/注册证/注册簿/公告/通知书/申请书/目录/大纲/税则附表/组织章程）：39 项。
- 普通提及（依法/依照有关法律法规/法律另有规定/国家另有规定，未指向可定位外部条文）：30 项。

上述均属抽取、匹配或口径问题，不是法律规范冲突；建议修正外部引用触发规则后重抽对应条文。

### not_issue（8）

均为施行/废止条款，对旧法的提及属历史沿革，不构成需适用的外部规范依赖。

## 全量逐项结论

| 候选 | 判定 | 置信度 | 严重度 | 依据/说明 |
|---|---|---|---|---|
| EXT-0001 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0002 | not_issue | high | none | 施行/废止条款，非外部依赖 |
| EXT-0003 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0004 | external_law_dependency | medium | none | 真实外部依赖（法律、行政法规概括指引） |
| EXT-0005 | model_artifact | medium | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0006 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0007 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0008 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0009 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0010 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0011 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0012 | not_issue | high | none | 施行/废止条款，非外部依赖 |
| EXT-0013 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0014 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0015 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0016 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0017 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0018 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0019 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0020 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0021 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0022 | not_issue | high | none | 施行/废止条款，非外部依赖 |
| EXT-0023 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0024 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0025 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0026 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0027 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0028 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0029 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0030 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0031 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0032 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0033 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0034 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0035 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0036 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0037 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0038 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0039 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0040 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0041 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0042 | external_law_dependency | high | none | 真实外部依赖（国际法源） |
| EXT-0043 | external_law_dependency | medium | none | 真实外部依赖（国际法源） |
| EXT-0044 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0045 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0046 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0047 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0048 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0049 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0050 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0051 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0052 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0053 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0054 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0055 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0056 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0057 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0058 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0059 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0060 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0061 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0062 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0063 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0064 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0065 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0066 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0067 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0068 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0069 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0070 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0071 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0072 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0073 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0074 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0075 | model_artifact | medium | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0076 | external_law_dependency | medium | none | 真实外部依赖（具名法律/法规） |
| EXT-0077 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0078 | not_issue | high | none | 施行/废止条款，非外部依赖 |
| EXT-0079 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0080 | not_issue | high | none | 施行/废止条款，非外部依赖 |
| EXT-0081 | external_law_dependency | medium | none | 真实外部依赖（具名法律/法规） |
| EXT-0082 | external_law_dependency | medium | none | 真实外部依赖（具名法律/法规） |
| EXT-0083 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0084 | external_law_dependency | high | none | 真实外部依赖（国际法源） |
| EXT-0085 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0086 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0087 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0088 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0089 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0090 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0091 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0092 | not_issue | high | none | 施行/废止条款，非外部依赖 |
| EXT-0093 | external_law_dependency | medium | none | 真实外部依赖（国际法源） |
| EXT-0094 | external_law_dependency | medium | none | 真实外部依赖（国际法源） |
| EXT-0095 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0096 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0097 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0098 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0099 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0100 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0101 | external_law_dependency | medium | none | 真实外部依赖（具名法律/法规） |
| EXT-0102 | external_law_dependency | medium | none | 真实外部依赖（国际法源） |
| EXT-0103 | external_law_dependency | medium | none | 真实外部依赖（具名法律/法规） |
| EXT-0104 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0105 | external_law_dependency | medium | none | 真实外部依赖（具名法律/法规） |
| EXT-0106 | external_law_dependency | medium | none | 真实外部依赖（国际法源） |
| EXT-0107 | not_issue | high | none | 施行/废止条款，非外部依赖 |
| EXT-0108 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0109 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0110 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0111 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0112 | external_law_dependency | medium | none | 真实外部依赖（具名法律/法规） |
| EXT-0113 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0114 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0115 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0116 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0117 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0118 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0119 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0120 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0121 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0122 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0123 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0124 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0125 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0126 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0127 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0128 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0129 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0130 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0131 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0132 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0133 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0134 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0135 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0136 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0137 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0138 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0139 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0140 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0141 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0142 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0143 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0144 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0145 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0146 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0147 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0148 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0149 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0150 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0151 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0152 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0153 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0154 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0155 | model_artifact | medium | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0156 | model_artifact | medium | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0157 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0158 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0159 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0160 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0161 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0162 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0163 | model_artifact | medium | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0164 | not_issue | high | none | 施行/废止条款，非外部依赖 |
| EXT-0165 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0166 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0167 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0168 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0169 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0170 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0171 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0172 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0173 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0174 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0175 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0176 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0177 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0178 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0179 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0180 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0181 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0182 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0183 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0184 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0185 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0186 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0187 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0188 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0189 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0190 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0191 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0192 | model_artifact | high | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0193 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0194 | model_artifact | high | minor | 普通提及（依法/有关法律法规/另有规定） |
| EXT-0195 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0196 | external_law_dependency | high | none | 真实外部依赖（具名法律/法规） |
| EXT-0197 | model_artifact | medium | minor | 内部引用误报（本条/本法/本条例/本办法/本规则/前款） |
| EXT-0198 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0199 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |
| EXT-0200 | model_artifact | high | minor | 非法律名称（证/表/簿/公告/通知/目录/大纲/章程） |

## 重复/近似候选

以下候选的原文跨度相同或高度重复（同一规范被拆成多个实例或被重复抽取），复核结论一致：

1. EXT-0015、EXT-0016 — 中国公民出国旅游管理办法第7条：旅游者及领队首次出境或者再次出境，均应当填写在《名单表》中，经审核后的《名单表》不得增添人员。
2. EXT-0030、EXT-0031 — 中华人民共和国商标法实施条例第3条：商标局、商标评审委员会应当依照商标法第十四条的规定，根据审查、处理案件的需要以及当事人提交的证据材料，对…
3. EXT-0037、EXT-0038 — 中华人民共和国商标法实施条例第22条：需要分割的，申请人应当自收到商标局《商标注册申请部分驳回通知书》之日起15日内，向商标局提出分割申请。
4. EXT-0039、EXT-0040 — 中华人民共和国商标法实施条例第23条：第二十三条　依照商标法第二十九条规定，商标局认为对商标注册申请内容需要说明或者修正的，申请人应当自收到…
5. EXT-0056、EXT-0057、EXT-0058 — 中华人民共和国商标法实施条例第64条：商标注册人需要商标局补发商标变更、转让、续展证明，出具商标注册证明，或者商标申请人需要商标局出具优先权…
6. EXT-0081、EXT-0082 — 外国籍非军用船舶通过琼州海峡管理规则第1条：第一条　根据《中华人民共和国政府关于领海的声明》，琼州海峡是中国的内海，一切外国籍军用船舶不得通…
7. EXT-0096、EXT-0097 — 奥林匹克标志保护条例第12条：当事人对处理决定不服的，可以依照《中华人民共和国行政复议法》申请行政复议，也可以直接依照《中华人民共和国行政诉…
8. EXT-0110、EXT-0111 — 军服管理条例第9条：第九条　现役军人以及依照法律、法规和军队有关规定可以穿着军服的人员，应当依照有关规定穿着军服。
9. EXT-0115、EXT-0116 — 中华人民共和国森林法第21条：第二十一条　为了生态保护、基础设施建设等公共利益的需要，确需征收、征用林地、林木的，应当依照《中华人民共和国土…
10. EXT-0119、EXT-0120 — 中华人民共和国森林法第70条：依照本法规定应当作出行政处罚决定而未作出的，上级主管部门有权责令下级主管部门作出行政处罚决定或者直接给予行政处…
11. EXT-0147、EXT-0148 — 中华人民共和国湿地保护法第34条：经省级以上人民政府有关部门评估，确因国家重大项目、防灾减灾等需要占用的，应当依照有关法律规定办理，并做好保…
12. EXT-0149、EXT-0150 — 中华人民共和国湿地保护法第34条：因科研、医药或者红树林湿地保护等需要采伐、采挖、移植、采摘的，应当依照有关法律法规办理。
13. EXT-0170、EXT-0171、EXT-0172 — 中华人民共和国海关统计条例第21条：第二十一条　依法应当申报的项目未申报或者申报不实影响海关统计准确性的，海关应当责令当事人予以更正，需要予…
14. EXT-0178、EXT-0179 — 中华人民共和国野生动物保护法第28条：因科学研究、人工繁育、公众展示展演、文物保护或者其他特殊情况，需要出售、购买、利用国家重点保护野生动物…
15. EXT-0180、EXT-0181 — 中华人民共和国野生动物保护法第29条：对本法第十条规定的国家重点保护野生动物名录和有重要生态、科学、社会价值的陆生野生动物名录进行调整时，根…

## 需协调者注意的争议项

1. **国际法源/非国内法依赖**（ELD，medium）：`EXT-0081/0082`（《中华人民共和国政府关于领海的声明》）、`EXT-0093/0094`（《奥林匹克宪章》及主办城市合同）、`EXT-0102`（《国际信号规则》）、`EXT-0106`（《国际海上避碰规则》）、`EXT-0042/0043`（马德里协定及议定书）。这些并非国内法律/法规，是否纳入「外部法依赖」取决于项目对「法源」的口径。
2. **部门规章/规范性文件作为外部依赖**（ELD，medium）：`EXT-0084/0087/0088`（外汇类办法/规定）、`EXT-0101/0103/0105`（交通部规定/规则）。属部门规章或规范性文件，非法律/行政法规，是否登记为外部依赖需统一口径。
3. **纲要/目录/税则等非法律规范文件**：`EXT-0075`（民兵军事训练大纲）、`EXT-0024/0025`（废弃电器电子产品处理目录）、`EXT-0167/0168/0169`（海关统计商品目录）、`EXT-0198/0199/0200`（进出口税则）被判为 model_artifact（非法律名称）。其中「目录/税则」对适用范围或税率有实质约束力，如项目口径要求纳入「适用规则」类外部依赖，可上调为 external_law_dependency。
4. **工会法「宪法/工会章程」类表述**：`EXT-0155–0160` 多为宣示性或概括表述，判为 model_artifact；`EXT-0163` 引用《中国工会章程》判为非法律组织章程。若认为宪法具备法源效力，可对 `EXT-0155/0157` 另行讨论。
5. **「法律、行政法规」概括指引**（ELD，medium）：`EXT-0004` 等仅指向法源类别、无具体条项，与部分既有 slice 将该类判为 external_law_dependency 的口径一致；但按 RUBRIC「普通提及」严格口径亦可判 model_artifact，存在口径张力。
