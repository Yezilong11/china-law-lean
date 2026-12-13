# external-04 独立复核报告

本批候选共 **200** 项，均属 `external_law_dependency` / `external_reference`。已逐项处理，无遗漏。

## 判定分布

| 判定 | 数量 |
|---|---|
| external_law_dependency | 130 |
| model_artifact | 70 |

| 置信度 | 数量 |
|---|---|
| high | 170 |
| medium | 30 |

| 严重度 | 数量 |
|---|---|
| minor | 70 |
| none | 130 |

| 问题类型 | 数量 |
|---|---|
| 外部依赖:法律规定 | 59 |
| 内部引用误报 | 46 |
| 条件归属误报 | 16 |
| 外部依赖:法律规定的程序 | 12 |
| 外部依赖:依照法律 | 10 |
| 外部依赖:法律、行政法规 | 8 |
| 外部依赖:法律规定的权限 | 8 |
| 章程/决议自治 | 7 |
| 外部依赖:法律、行政法规或者国务院 | 4 |
| 外部依赖:法律规定的范围 | 4 |
| 外部依赖:《中华人民共和国证券法》 | 3 |
| 外部依赖:法律、行政法规和公司章程 | 2 |
| 外部依赖:中华人民共和国法律 | 2 |
| 外部依赖:宪法和法律 | 2 |
| 外部依赖:《中华人民共和国民族区域自治法》 | 2 |
| 外部依赖:法律规定的特别情况 | 2 |
| 外部依赖:当时的法律 | 2 |
| 外部依赖:《中华人民共和国药品管理法》 | 2 |
| 外部依赖:《中华人民共和国民事诉讼法》 | 1 |
| 外部依赖:法律、行政法规及证券交易所交易规则 | 1 |
| 外部依赖:法律 | 1 |
| 外部依赖:《中华人民共和国企业破产法》 | 1 |
| 外国法依赖 | 1 |
| 外部依赖:《中华人民共和国会计法》 | 1 |
| 外部依赖:《中华人民共和国资产评估法》 | 1 |
| 书名号误判 | 1 |
| 外部依赖:其他法律 | 1 |

## 判定口径

- **external_law_dependency（真正外部依赖，severity=none）**：援引本法以外的法律/行政法规，或指名具体外部法律（《证券法》《民事诉讼法》《会计法》《资产评估法》《注册会计师法》《药品管理法》《企业破产法》《民族区域自治法》），须结合外部法确定规则；含「依照外国法律」的主体定义依赖。
- **model_artifact（抽取/匹配/归属问题，severity=minor）**：①`本法第X条/本条/本章/前款/前条/前两款`内部引用误报；②条件/例外从相邻款错误附着的归属误报；③`公司章程/股东会决议`等非法律文件被误当外部法；④书名号作品名（国歌）误判。
- 未将任何候选默认成立；每条均据引文、条号与条件归属逐一核验。

## 全量结果

| 候选 | 文档 | 条 | 判定 | 置信 | 严重度 | 类型/摘要 |
|---|---|---|---|---|---|---|
| EXT-0001 | 公司法(2023) | 67 | model_artifact | high | minor | 内部引用误报 |
| EXT-0002 | 公司法(2023) | 70 | external_law_dependency | high | none | 外部依赖:法律、行政法规和公司章程 |
| EXT-0003 | 公司法(2023) | 76 | model_artifact | high | minor | 内部引用误报 |
| EXT-0004 | 公司法(2023) | 76 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0005 | 公司法(2023) | 76 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0006 | 公司法(2023) | 76 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0007 | 公司法(2023) | 77 | external_law_dependency | high | none | 外部依赖:法律、行政法规和公司章程 |
| EXT-0008 | 公司法(2023) | 78 | model_artifact | high | minor | 内部引用误报 |
| EXT-0009 | 公司法(2023) | 84 | model_artifact | high | minor | 章程/决议自治 |
| EXT-0010 | 公司法(2023) | 85 | external_law_dependency | medium | none | 外部依赖:法律规定 |
| EXT-0011 | 公司法(2023) | 87 | model_artifact | high | minor | 内部引用误报 |
| EXT-0012 | 公司法(2023) | 90 | model_artifact | high | minor | 章程/决议自治 |
| EXT-0013 | 公司法(2023) | 96 | external_law_dependency | high | none | 外部依赖:法律、行政法规 |
| EXT-0014 | 公司法(2023) | 97 | external_law_dependency | high | none | 外部依赖:法律、行政法规 |
| EXT-0015 | 公司法(2023) | 110 | external_law_dependency | high | none | 外部依赖:《中华人民共和国证券法》 |
| EXT-0016 | 公司法(2023) | 111 | model_artifact | high | minor | 内部引用误报 |
| EXT-0017 | 公司法(2023) | 120 | model_artifact | high | minor | 内部引用误报 |
| EXT-0018 | 公司法(2023) | 130 | model_artifact | high | minor | 内部引用误报 |
| EXT-0019 | 公司法(2023) | 130 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0020 | 公司法(2023) | 130 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0021 | 公司法(2023) | 130 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0022 | 公司法(2023) | 136 | external_law_dependency | high | none | 外部依赖:法律、行政法规 |
| EXT-0023 | 公司法(2023) | 146 | model_artifact | high | minor | 内部引用误报 |
| EXT-0024 | 公司法(2023) | 146 | model_artifact | high | minor | 内部引用误报 |
| EXT-0025 | 公司法(2023) | 159 | external_law_dependency | high | none | 外部依赖:法律、行政法规或者国务院 |
| EXT-0026 | 公司法(2023) | 160 | external_law_dependency | high | none | 外部依赖:法律、行政法规或者国务院 |
| EXT-0027 | 公司法(2023) | 160 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0028 | 公司法(2023) | 160 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0029 | 公司法(2023) | 160 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0030 | 公司法(2023) | 162 | external_law_dependency | high | none | 外部依赖:《中华人民共和国证券法》 |
| EXT-0031 | 公司法(2023) | 164 | external_law_dependency | high | none | 外部依赖:《中华人民共和国民事诉讼法》 |
| EXT-0032 | 公司法(2023) | 165 | external_law_dependency | high | none | 外部依赖:法律、行政法规及证券交易所交易规则 |
| EXT-0033 | 公司法(2023) | 166 | external_law_dependency | high | none | 外部依赖:法律、行政法规 |
| EXT-0034 | 公司法(2023) | 167 | model_artifact | high | minor | 章程/决议自治 |
| EXT-0035 | 公司法(2023) | 173 | model_artifact | high | minor | 内部引用误报 |
| EXT-0036 | 公司法(2023) | 189 | model_artifact | high | minor | 内部引用误报 |
| EXT-0037 | 公司法(2023) | 189 | model_artifact | high | minor | 内部引用误报 |
| EXT-0038 | 公司法(2023) | 194 | external_law_dependency | high | none | 外部依赖:《中华人民共和国证券法》 |
| EXT-0039 | 公司法(2023) | 203 | external_law_dependency | high | none | 外部依赖:法律、行政法规 |
| EXT-0040 | 公司法(2023) | 207 | external_law_dependency | high | none | 外部依赖:法律、行政法规 |
| EXT-0041 | 公司法(2023) | 208 | external_law_dependency | high | none | 外部依赖:法律、行政法规 |
| EXT-0042 | 公司法(2023) | 210 | model_artifact | high | minor | 内部引用误报 |
| EXT-0043 | 公司法(2023) | 210 | model_artifact | high | minor | 章程/决议自治 |
| EXT-0044 | 公司法(2023) | 219 | model_artifact | high | minor | 章程/决议自治 |
| EXT-0045 | 公司法(2023) | 224 | external_law_dependency | high | none | 外部依赖:法律 |
| EXT-0046 | 公司法(2023) | 225 | model_artifact | high | minor | 内部引用误报 |
| EXT-0047 | 公司法(2023) | 225 | model_artifact | high | minor | 内部引用误报 |
| EXT-0048 | 公司法(2023) | 227 | model_artifact | high | minor | 章程/决议自治 |
| EXT-0049 | 公司法(2023) | 228 | model_artifact | high | minor | 内部引用误报 |
| EXT-0050 | 公司法(2023) | 228 | model_artifact | high | minor | 内部引用误报 |
| EXT-0051 | 公司法(2023) | 229 | model_artifact | high | minor | 内部引用误报 |
| EXT-0052 | 公司法(2023) | 232 | model_artifact | high | minor | 章程/决议自治 |
| EXT-0053 | 公司法(2023) | 233 | model_artifact | high | minor | 内部引用误报 |
| EXT-0054 | 公司法(2023) | 233 | model_artifact | high | minor | 内部引用误报 |
| EXT-0055 | 公司法(2023) | 242 | external_law_dependency | high | none | 外部依赖:《中华人民共和国企业破产法》 |
| EXT-0056 | 公司法(2023) | 243 | external_law_dependency | medium | none | 外国法依赖 |
| EXT-0057 | 公司法(2023) | 249 | model_artifact | high | minor | 内部引用误报 |
| EXT-0058 | 公司法(2023) | 251 | model_artifact | high | minor | 内部引用误报 |
| EXT-0059 | 公司法(2023) | 254 | external_law_dependency | high | none | 外部依赖:《中华人民共和国会计法》 |
| EXT-0060 | 公司法(2023) | 255 | model_artifact | high | minor | 内部引用误报 |
| EXT-0061 | 公司法(2023) | 257 | external_law_dependency | high | none | 外部依赖:《中华人民共和国资产评估法》 |
| EXT-0062 | 公司法(2023) | 260 | model_artifact | high | minor | 内部引用误报 |
| EXT-0063 | 公司法(2023) | 266 | external_law_dependency | high | none | 外部依赖:法律、行政法规或者国务院 |
| EXT-0064 | 宪法(1982) | 2 | external_law_dependency | medium | none | 外部依赖:法律规定 |
| EXT-0065 | 宪法(1982) | 8 | external_law_dependency | medium | none | 外部依赖:法律规定的范围 |
| EXT-0066 | 宪法(1982) | 9 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0067 | 宪法(1982) | 10 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0068 | 宪法(1982) | 10 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0069 | 宪法(1982) | 10 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0070 | 宪法(1982) | 11 | external_law_dependency | medium | none | 外部依赖:法律规定 |
| EXT-0071 | 宪法(1982) | 13 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0072 | 宪法(1982) | 16 | external_law_dependency | high | none | 外部依赖:法律规定的范围 |
| EXT-0073 | 宪法(1982) | 16 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0074 | 宪法(1982) | 17 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0075 | 宪法(1982) | 18 | external_law_dependency | high | none | 外部依赖:中华人民共和国法律 |
| EXT-0076 | 宪法(1982) | 19 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0077 | 宪法(1982) | 31 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0078 | 宪法(1982) | 33 | external_law_dependency | high | none | 外部依赖:宪法和法律 |
| EXT-0079 | 宪法(1982) | 34 | external_law_dependency | high | none | 外部依赖:依照法律 |
| EXT-0080 | 宪法(1982) | 40 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0081 | 宪法(1982) | 40 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0082 | 宪法(1982) | 41 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0083 | 宪法(1982) | 44 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0084 | 宪法(1982) | 55 | external_law_dependency | high | none | 外部依赖:依照法律 |
| EXT-0085 | 宪法(1982) | 56 | external_law_dependency | high | none | 外部依赖:依照法律 |
| EXT-0086 | 宪法(1982) | 59 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0087 | 宪法(1982) | 72 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0088 | 宪法(1982) | 73 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0089 | 宪法(1982) | 77 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0090 | 宪法(1982) | 78 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0091 | 宪法(1982) | 86 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0092 | 宪法(1982) | 89 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0093 | 宪法(1982) | 91 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0094 | 宪法(1982) | 95 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0095 | 宪法(1982) | 95 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0096 | 宪法(1982) | 95 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0097 | 宪法(1982) | 97 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0098 | 宪法(1982) | 99 | external_law_dependency | high | none | 外部依赖:法律规定的权限 |
| EXT-0099 | 宪法(1982) | 99 | external_law_dependency | high | none | 外部依赖:法律规定的权限 |
| EXT-0100 | 宪法(1982) | 102 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0101 | 宪法(1982) | 104 | external_law_dependency | high | none | 外部依赖:法律规定的权限 |
| EXT-0102 | 宪法(1982) | 107 | external_law_dependency | high | none | 外部依赖:法律规定的权限 |
| EXT-0103 | 宪法(1982) | 109 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0104 | 宪法(1982) | 111 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0105 | 宪法(1982) | 115 | external_law_dependency | high | none | 外部依赖:《中华人民共和国民族区域自治法》 |
| EXT-0106 | 宪法(1982) | 124 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0107 | 宪法(1982) | 125 | external_law_dependency | high | none | 外部依赖:法律规定的特别情况 |
| EXT-0108 | 宪法(1982) | 125 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0109 | 宪法(1982) | 126 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0110 | 宪法(1982) | 130 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0111 | 宪法(1982) | 131 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0112 | 宪法(2018) | 2 | external_law_dependency | medium | none | 外部依赖:法律规定 |
| EXT-0113 | 宪法(2018) | 8 | external_law_dependency | medium | none | 外部依赖:法律规定的范围 |
| EXT-0114 | 宪法(2018) | 9 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0115 | 宪法(2018) | 10 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0116 | 宪法(2018) | 10 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0117 | 宪法(2018) | 10 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0118 | 宪法(2018) | 10 | external_law_dependency | high | none | 外部依赖:依照法律 |
| EXT-0119 | 宪法(2018) | 11 | external_law_dependency | medium | none | 外部依赖:法律规定 |
| EXT-0120 | 宪法(2018) | 13 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0121 | 宪法(2018) | 13 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0122 | 宪法(2018) | 16 | external_law_dependency | high | none | 外部依赖:法律规定的范围 |
| EXT-0123 | 宪法(2018) | 16 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0124 | 宪法(2018) | 17 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0125 | 宪法(2018) | 18 | external_law_dependency | high | none | 外部依赖:中华人民共和国法律 |
| EXT-0126 | 宪法(2018) | 19 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0127 | 宪法(2018) | 27 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0128 | 宪法(2018) | 31 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0129 | 宪法(2018) | 33 | external_law_dependency | high | none | 外部依赖:宪法和法律 |
| EXT-0130 | 宪法(2018) | 34 | external_law_dependency | high | none | 外部依赖:依照法律 |
| EXT-0131 | 宪法(2018) | 40 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0132 | 宪法(2018) | 40 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0133 | 宪法(2018) | 41 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0134 | 宪法(2018) | 44 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0135 | 宪法(2018) | 55 | external_law_dependency | high | none | 外部依赖:依照法律 |
| EXT-0136 | 宪法(2018) | 56 | external_law_dependency | high | none | 外部依赖:依照法律 |
| EXT-0137 | 宪法(2018) | 59 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0138 | 宪法(2018) | 72 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0139 | 宪法(2018) | 73 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0140 | 宪法(2018) | 77 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0141 | 宪法(2018) | 78 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0142 | 宪法(2018) | 86 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0143 | 宪法(2018) | 89 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0144 | 宪法(2018) | 89 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0145 | 宪法(2018) | 91 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0146 | 宪法(2018) | 95 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0147 | 宪法(2018) | 95 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0148 | 宪法(2018) | 95 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0149 | 宪法(2018) | 97 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0150 | 宪法(2018) | 99 | external_law_dependency | high | none | 外部依赖:法律规定的权限 |
| EXT-0151 | 宪法(2018) | 99 | external_law_dependency | high | none | 外部依赖:法律规定的权限 |
| EXT-0152 | 宪法(2018) | 100 | external_law_dependency | high | none | 外部依赖:法律、行政法规 |
| EXT-0153 | 宪法(2018) | 102 | external_law_dependency | high | none | 外部依赖:法律规定的程序 |
| EXT-0154 | 宪法(2018) | 104 | external_law_dependency | high | none | 外部依赖:法律规定的权限 |
| EXT-0155 | 宪法(2018) | 107 | external_law_dependency | high | none | 外部依赖:法律规定的权限 |
| EXT-0156 | 宪法(2018) | 109 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0157 | 宪法(2018) | 111 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0158 | 宪法(2018) | 115 | external_law_dependency | high | none | 外部依赖:《中华人民共和国民族区域自治法》 |
| EXT-0159 | 宪法(2018) | 124 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0160 | 宪法(2018) | 127 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0161 | 宪法(2018) | 127 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0162 | 宪法(2018) | 129 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0163 | 宪法(2018) | 130 | external_law_dependency | high | none | 外部依赖:法律规定的特别情况 |
| EXT-0164 | 宪法(2018) | 130 | model_artifact | medium | minor | 条件归属误报 |
| EXT-0165 | 宪法(2018) | 131 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0166 | 宪法(2018) | 135 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0167 | 宪法(2018) | 136 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0168 | 宪法(2018) | 141 | model_artifact | medium | minor | 书名号误判 |
| EXT-0169 | 刑法(2009) | 3 | external_law_dependency | medium | none | 外部依赖:依照法律 |
| EXT-0170 | 刑法(2009) | 10 | model_artifact | high | minor | 内部引用误报 |
| EXT-0171 | 刑法(2009) | 10 | model_artifact | high | minor | 内部引用误报 |
| EXT-0172 | 刑法(2009) | 10 | model_artifact | high | minor | 内部引用误报 |
| EXT-0173 | 刑法(2009) | 12 | external_law_dependency | medium | none | 外部依赖:当时的法律 |
| EXT-0174 | 刑法(2009) | 12 | external_law_dependency | medium | none | 外部依赖:当时的法律 |
| EXT-0175 | 刑法(2009) | 13 | external_law_dependency | medium | none | 外部依赖:依照法律 |
| EXT-0176 | 刑法(2009) | 30 | external_law_dependency | high | none | 外部依赖:法律规定 |
| EXT-0177 | 刑法(2009) | 31 | external_law_dependency | high | none | 外部依赖:其他法律 |
| EXT-0178 | 刑法(2009) | 56 | model_artifact | high | minor | 内部引用误报 |
| EXT-0179 | 刑法(2009) | 61 | model_artifact | high | minor | 内部引用误报 |
| EXT-0180 | 刑法(2009) | 70 | model_artifact | high | minor | 内部引用误报 |
| EXT-0181 | 刑法(2009) | 71 | model_artifact | high | minor | 内部引用误报 |
| EXT-0182 | 刑法(2009) | 77 | model_artifact | high | minor | 内部引用误报 |
| EXT-0183 | 刑法(2009) | 82 | model_artifact | high | minor | 内部引用误报 |
| EXT-0184 | 刑法(2009) | 86 | model_artifact | high | minor | 内部引用误报 |
| EXT-0185 | 刑法(2009) | 86 | model_artifact | high | minor | 内部引用误报 |
| EXT-0186 | 刑法(2009) | 86 | external_law_dependency | high | none | 外部依赖:法律、行政法规或者国务院 |
| EXT-0187 | 刑法(2009) | 93 | external_law_dependency | medium | none | 外部依赖:依照法律 |
| EXT-0188 | 刑法(2009) | 125 | model_artifact | high | minor | 内部引用误报 |
| EXT-0189 | 刑法(2009) | 128 | model_artifact | high | minor | 内部引用误报 |
| EXT-0190 | 刑法(2009) | 128 | model_artifact | high | minor | 内部引用误报 |
| EXT-0191 | 刑法(2009) | 141 | external_law_dependency | high | none | 外部依赖:《中华人民共和国药品管理法》 |
| EXT-0192 | 刑法(2009) | 142 | external_law_dependency | high | none | 外部依赖:《中华人民共和国药品管理法》 |
| EXT-0193 | 刑法(2009) | 144 | model_artifact | high | minor | 内部引用误报 |
| EXT-0194 | 刑法(2009) | 153 | model_artifact | high | minor | 内部引用误报 |
| EXT-0195 | 刑法(2009) | 153 | model_artifact | high | minor | 内部引用误报 |
| EXT-0196 | 刑法(2009) | 154 | model_artifact | high | minor | 内部引用误报 |
| EXT-0197 | 刑法(2009) | 157 | model_artifact | high | minor | 内部引用误报 |
| EXT-0198 | 刑法(2009) | 157 | model_artifact | high | minor | 内部引用误报 |
| EXT-0199 | 刑法(2009) | 163 | model_artifact | high | minor | 内部引用误报 |
| EXT-0200 | 刑法(2009) | 171 | model_artifact | high | minor | 内部引用误报 |

## 关键分析

### 1. 指名具体外部法律的依赖（11 项）

明确指向具体外部法，应在语义层登记具体外部条文：

- EXT-0015：《中华人民共和国证券法》
- EXT-0030：《中华人民共和国证券法》
- EXT-0031：《中华人民共和国民事诉讼法》
- EXT-0038：《中华人民共和国证券法》
- EXT-0055：《中华人民共和国企业破产法》
- EXT-0059：《中华人民共和国会计法》
- EXT-0061：《中华人民共和国资产评估法》、《中华人民共和国注册会计师法》
- EXT-0105：《中华人民共和国民族区域自治法》
- EXT-0158：《中华人民共和国民族区域自治法》
- EXT-0191：《中华人民共和国药品管理法》
- EXT-0192：《中华人民共和国药品管理法》

### 2. 一般性外部法依赖（118 项）

援引「法律/行政法规/有关法律、行政法规/法律规定/当时的法律/其他法律」等，属真实但未定位具体条文的依赖，建议保留并尽量补注。

### 3. 外国法依赖（1 项）

- EXT-0056：「依照外国法律……设立」，须参照外国法判断。

### 4. 内部引用误报（46 项）

仅援引「本法/本条/本章/前款/前条/前两款」，被外部法依赖规则误判；建议在规则中排除内部指代。涉及：EXT-0001、EXT-0003、EXT-0008、EXT-0011、EXT-0016、EXT-0017、EXT-0018、EXT-0023、EXT-0024、EXT-0035、EXT-0036、EXT-0037、EXT-0042、EXT-0046、EXT-0047、EXT-0049、EXT-0050、EXT-0051、EXT-0053、EXT-0054、EXT-0057、EXT-0058、EXT-0060、EXT-0062、EXT-0170、EXT-0171、EXT-0172、EXT-0178、EXT-0179、EXT-0180、EXT-0181、EXT-0182、EXT-0183、EXT-0184、EXT-0185、EXT-0188、EXT-0189、EXT-0190、EXT-0193、EXT-0194、EXT-0195、EXT-0196、EXT-0197、EXT-0198、EXT-0199、EXT-0200

### 5. 条件/例外归属误报（16 项）

条款自身不含外部法引用，候选的外部引用来自相邻款被错误附着的条件/例外（多为同条条首「本法……另有规定的除外」或另一款规则）。涉及：EXT-0004、EXT-0005、EXT-0006、EXT-0019、EXT-0020、EXT-0021、EXT-0027、EXT-0028、EXT-0029、EXT-0068、EXT-0095、EXT-0108、EXT-0116、EXT-0147、EXT-0161、EXT-0164

### 6. 章程/股东会决议自治（7 项）

援引对象为「公司章程/股东会决议」，属公司自治文件而非外部法律。涉及：EXT-0009、EXT-0012、EXT-0034、EXT-0043、EXT-0044、EXT-0048、EXT-0052

### 7. 书名号误判（1 项）

- EXT-0168：国歌名称《义勇军进行曲》被误当法律引用。

## 需协调者注意的争议项

- **宪法「依照法律规定/由法律规定」条款（如 EXT-0064～EXT-0111、EXT-0112～EXT-0167 中的多数）**：属原则性外部法依赖，本批多记为 external_law_dependency/high。若项目口径将宪法中此类表述视为无须外部补注的原则性条款，可统一下调为 not_issue；此为口径层面的唯一系统性分歧。
- **EXT-0068 / EXT-0116（宅基地属于集体所有）**：所附条件「由法律规定属于国家所有的以外」位于同段前句，是否为独立归属存在解释空间，本批按条件归属误报处理（medium）。
- **EXT-0010（依照法律规定的强制执行程序）**：真外部依赖但未点名法律，置信 medium。
- **EXT-0173 / EXT-0174（刑法溯及力「当时的法律」）**：跨时法依赖，兼有本法内部指代，置信 medium。
- **EXT-0056（依照外国法律设立）**：外国法依赖，非国内可定位条文。
- **重复实例**：EXT-0005/0006、EXT-0020/0021、EXT-0023/0024、EXT-0027/0028、EXT-0049/0050、EXT-0053/0054、EXT-0170/0171/0172 等同句被抽为多条，建议去重（不影响本批判定）。

## 结论

- 处理 200 / 200；判定：external_law_dependency 130、model_artifact 70；无 ambiguity/not_issue/insufficient_evidence。
- 突出模式：刑法分则大量「依照本法第X条/前款」内部引用被误判为外部法依赖；公司法条首「本法……另有规定的除外」被误附到同条后续款。
- 建议：修订 external_reference 规则，排除「本法/本条/本章/前款/前条」内部指代、章程/股东会决议、书名号作品名，并将同条条首例外限制在其所属范围，可显著降低本类误报。
