# external-02 外部法依赖法源图谱（结果说明）

- 任务切片：`reviews/round2/external-graph/slices/external-02.jsonl`，共 120 条候选。
- 结果文件：`reviews/round2/external-graph/results/external-02.jsonl`（逐条字段）。
- 判定政策：`reviews/legal-experts/external-policy.md` / `external-policy.json`（external-policy-1.0.0）。
- 核验日期：2026-12-14。
- 本文件只汇总结果与待仲裁事项，不修改黄金集、源码、inventory 或既有报告。

## 一、口径说明

1. **外部**指跨文档、跨文本，不指语料目录之外。被引法源即使已收入 107 部语料，仍登记为外部依赖并标 `corpus_presence=in_corpus`。
2. **概括援引**（“法律规定”“法律、行政法规另有规定”等）不猜造法名、条号；`source_title`、`source_article`、`official_url`、`source_quote` 留空，`corpus_presence`、`temporal_status` 记 `unknown`，并在 `unresolved_reason` 说明。
3. `source_kind`：本切片 120 条均以“法律”为首要法源，故统一登记为 `law`；其中 45 条的引用跨度直接并列含“法规/规章”，另有 7 条同条继承候选（EXT-0037、EXT-0060、EXT-0083、EXT-0084、EXT-0085、EXT-0094、EXT-0095）所继承的首句亦为并列跨度（如“法律、法规、规章”“法律、行政法规”），完整跨度与并列类别已写入 `evidence`。未使用 `unknown`，以免丢失“法律保留/法律适用”的类型信息；具体法源名称仍为空。
4. `relationship`：`reservation`＝另有规定/除外型规范保留；`authority`＝法律保留、法律授权、法定主体/范围；`application`＝依照/根据法律补足程序、条件、权限、义务或效果。
5. **自治安排不吞并法律依赖**：同句出现“当事人约定”“法人章程”“交易习惯”时，仅就法律部分建立外部边，自治部分在 `evidence` 中单列，不计入外部法依赖。

## 二、统计表

### 2.1 总体分布

| 维度 | 取值 | 数量 |
|---|---|---:|
| source_kind | law | 120 |
| corpus_presence | unknown | 114 |
| corpus_presence | out_of_corpus | 4 |
| corpus_presence | in_corpus | 2 |
| temporal_status | unknown | 114 |
| temporal_status | in_force | 6 |
| relationship | application | 62 |
| relationship | reservation | 44 |
| relationship | authority | 14 |
| confidence | high | 112 |
| confidence | medium | 8 |
| 合计 | — | 120 |

### 2.2 按文档分布

| 文档 | 候选数 | authority | application | reservation | 已定位法源 |
|---|---:|---:|---:|---:|---:|
| 行政强制法（2011） | 5 | 2 | 2 | 1 | 2 |
| 行政许可法（2003） | 15 | 0 | 6 | 9 | 1 |
| 行政许可法（2019） | 15 | 0 | 6 | 9 | 1 |
| 行政处罚法（2021） | 27 | 3 | 14 | 10 | 2 |
| 民法典（2020） | 58 | 9 | 34 | 15 | 0 |

### 2.3 已定位法源（6 条）

| review_key | 外部法源 | 条款 | corpus_presence | temporal_status | relationship | 官方来源 |
|---|---|---|---|---|---|---|
| external-01:EXT-0028 | 中华人民共和国拍卖法 | 第九条第一款（行政机关依法没收、充抵税款罚款物品的委托拍卖）、第四章（拍卖程序） | out_of_corpus | in_force | application | https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/fgs/art/2023/art_d43e5c5380444abb9b2e4522e2e6fbcf.html |
| external-01:EXT-0032 | 中华人民共和国拍卖法 | 第九条第二款（人民法院依法没收、充抵罚金罚款物品的委托拍卖）、第四章（拍卖程序） | out_of_corpus | in_force | application | https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/fgs/art/2023/art_d43e5c5380444abb9b2e4522e2e6fbcf.html |
| external-01:EXT-0053 | 中华人民共和国国家赔偿法 | 第二条、第四条、第九条及第四章（赔偿方式和计算标准） | out_of_corpus | in_force | application | https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/bgt/art/2025/art_c51fa794e71343f2b1ff9f42502df99a.html |
| external-01:EXT-0076 | 中华人民共和国国家赔偿法 | 第二条、第四条、第九条及第四章（赔偿方式和计算标准） | out_of_corpus | in_force | application | https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/bgt/art/2025/art_c51fa794e71343f2b1ff9f42502df99a.html |
| external-01:EXT-0102 | 中华人民共和国民事诉讼法 | 关于送达的规定（2023年修正文本第八十七条至第九十五条；2017年修正文本第八十四条至第九十二条） | in_corpus | in_force | application | https://flk.npc.gov.cn/detail?id=ff8081818a21dc13018b425303b7086d |
| external-01:EXT-0112 | 中华人民共和国行政强制法 | 第五章（申请人民法院强制执行，第五十三条至第五十九条） | in_corpus | in_force | application | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf72f7a0613 |

### 2.4 重复抽取与同条继承

- **同句重复抽取（5 组，10 条）**：EXT-0034/0035、EXT-0057/0058、EXT-0079/0080、EXT-0092/0093、EXT-0158/0159。各组结果均已保留，`evidence` 内互相标注，建议汇总时按同句去重。
- **同条/同款继承（8 条）**：EXT-0037、EXT-0060、EXT-0083、EXT-0084、EXT-0085、EXT-0094、EXT-0095、EXT-0172。外部引用词位于同条前款/前句，候选跨度本身不含引用语，置信度均标 `medium`。

## 三、无法定位清单（114 条）

说明：以下候选的引用语只概括援引“法律/法规/规章”，未给出法律名称或可无歧义识别的简称；依政策第 13 条保留为外部依赖，目标标记未定位，不猜造法名或条号。

### 行政强制法（2011）（3 条）

| review_key | 条 | 引用跨度 | 关系 | 置信度 | 无法定位原因 |
|---|---:|---|---|---|---|
| external-01:EXT-0026 | 47 | 划拨存款、汇款应当由法律规定的行政机关决定 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0027 | 47 | 法律规定以外的行政机关或者组织要求划拨当事人存款、汇款的，金融机构应当拒绝 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0029 | 51 | 代履行的费用按照成本合理确定，由当事人承担。但是，法律另有规定的除外 | reservation | high | 未具名；概括援引法律 |

### 行政许可法（2003）（14 条）

| review_key | 条 | 引用跨度 | 关系 | 置信度 | 无法定位原因 |
|---|---:|---|---|---|---|
| external-01:EXT-0034 | 9 | 依法取得的行政许可，除法律、法规规定依照法定条件和程序可以转让的外，不得转让 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0035 | 9 | 依法取得的行政许可，除法律、法规规定依照法定条件和程序可以转让的外，不得转让 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0036 | 24 | 行政机关在其法定职权范围内，依照法律、法规、规章的规定，可以委托其他行政机关实施行政许可 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0037 | 24 | 委托机关应当将受委托行政机关和受委托实施行政许可的内容予以公告 | application | medium | 同条/同款继承；目标未具名 |
| external-01:EXT-0038 | 42 | 但是，法律、法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0040 | 43 | 但是，法律、法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0041 | 50 | 但是，法律、法规、规章另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0043 | 53 | 但是，法律、行政法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0044 | 53 | 行政机关通过招标、拍卖等方式作出行政许可决定的具体程序，依照有关法律、行政法规的规定 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0045 | 54 | 但是，法律、行政法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0047 | 57 | 但是，法律、行政法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0048 | 58 | 但是，法律、行政法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0050 | 59 | 行政机关实施行政许可，依照法律、行政法规收取费用的，应当按照公布的法定项目和标准收费 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0051 | 66 | 被许可人在规定期限内不改正的，行政机关应当依照有关法律、行政法规的规定予以处理 | application | high | 未具名；并列法规/规章 |

### 行政许可法（2019）（14 条）

| review_key | 条 | 引用跨度 | 关系 | 置信度 | 无法定位原因 |
|---|---:|---|---|---|---|
| external-01:EXT-0057 | 9 | 依法取得的行政许可，除法律、法规规定依照法定条件和程序可以转让的外，不得转让 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0058 | 9 | 依法取得的行政许可，除法律、法规规定依照法定条件和程序可以转让的外，不得转让 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0059 | 24 | 行政机关在其法定职权范围内，依照法律、法规、规章的规定，可以委托其他行政机关实施行政许可 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0060 | 24 | 委托机关应当将受委托行政机关和受委托实施行政许可的内容予以公告 | application | medium | 同条/同款继承；目标未具名 |
| external-01:EXT-0061 | 42 | 但是，法律、法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0063 | 43 | 但是，法律、法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0064 | 50 | 但是，法律、法规、规章另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0066 | 53 | 但是，法律、行政法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0067 | 53 | 行政机关通过招标、拍卖等方式作出行政许可决定的具体程序，依照有关法律、行政法规的规定 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0068 | 54 | 但是，法律、行政法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0070 | 57 | 但是，法律、行政法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0071 | 58 | 但是，法律、行政法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0073 | 59 | 行政机关实施行政许可，依照法律、行政法规收取费用的，应当按照公布的法定项目和标准收费 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0074 | 66 | 被许可人在规定期限内不改正的，行政机关应当依照有关法律、行政法规的规定予以处理 | application | high | 未具名；并列法规/规章 |

### 行政处罚法（2021）（25 条）

| review_key | 条 | 引用跨度 | 关系 | 置信度 | 无法定位原因 |
|---|---:|---|---|---|---|
| external-01:EXT-0079 | 11 | 法律对违法行为已经作出行政处罚规定，行政法规需要作出具体规定的，必须在法律规定的给予行政处罚的行为、种类和幅度的范围内规定 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0080 | 11 | 法律对违法行为已经作出行政处罚规定，行政法规需要作出具体规定的，必须在法律规定的给予行政处罚的行为、种类和幅度的范围内规定 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0081 | 18 | 限制人身自由的行政处罚权只能由公安机关和法律规定的其他机关行使 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0082 | 20 | 行政机关依照法律、法规、规章的规定，可以在其法定权限内书面委托符合本法第二十一条规定条件的组织实施行政处罚 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0083 | 20 | 行政机关不得委托其他组织或者个人实施行政处罚 | application | medium | 同条/同款继承；目标未具名 |
| external-01:EXT-0084 | 20 | 委托书应当载明委托的具体事项、权限、期限等内容 | application | medium | 同条/同款继承；目标未具名 |
| external-01:EXT-0085 | 20 | 委托行政机关和受委托组织应当将委托书向社会公布 | application | medium | 同条/同款继承；目标未具名 |
| external-01:EXT-0086 | 22 | 法律、行政法规、部门规章另有规定的，从其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0087 | 23 | 法律、行政法规另有规定的，从其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0089 | 28 | 法律、行政法规、部门规章对违法所得的计算另有规定的，从其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0090 | 33 | 法律、行政法规另有规定的，从其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0091 | 36 | 法律另有规定的除外 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0092 | 41 | 行政机关依照法律、行政法规规定利用电子技术监控设备收集、固定违法事实的 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0093 | 41 | 行政机关依照法律、行政法规规定利用电子技术监控设备收集、固定违法事实的 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0094 | 41 | 电子技术监控设备记录违法事实应当真实、清晰、完整、准确 | application | medium | 同条/同款继承；目标未具名 |
| external-01:EXT-0095 | 41 | 行政机关应当审核记录内容是否符合要求 | application | medium | 同条/同款继承；目标未具名 |
| external-01:EXT-0096 | 42 | 执法人员不得少于两人，法律另有规定的除外 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0097 | 51 | 法律另有规定的，从其规定 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0099 | 54 | 必要时，依照法律、法规的规定，可以进行检查 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0101 | 60 | 法律、法规、规章另有规定的，从其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0110 | 72 | 根据法律规定，将查封、扣押的财物拍卖、依法处理或者将冻结的存款、汇款划拨抵缴罚款 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0111 | 72 | 根据法律规定，采取其他行政强制执行方式 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0113 | 73 | 当事人对行政处罚决定不服，申请行政复议或者提起行政诉讼的，行政处罚不停止执行，法律另有规定的除外 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0114 | 73 | 符合法律规定情形的，应当暂缓执行 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0115 | 84 | 外国人、无国籍人、外国组织在中华人民共和国领域内有违法行为，应当给予行政处罚的，适用本法，法律另有规定的除外 | reservation | high | 未具名；概括援引法律 |

### 民法典（2020）（58 条）

| review_key | 条 | 引用跨度 | 关系 | 置信度 | 无法定位原因 |
|---|---:|---|---|---|---|
| external-01:EXT-0119 | 31 | 由被监护人住所地的居民委员会、村民委员会、法律规定的有关组织或者民政部门担任临时监护人 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0121 | 58 | 法人成立的具体条件和程序，依照法律、行政法规的规定 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0122 | 58 | 设立法人，法律、行政法规规定须经有关机关批准的，依照其规定 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0123 | 61 | 依照法律或者法人章程的规定，代表法人从事民事活动的负责人，为法人的法定代表人 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0124 | 62 | 法人承担民事责任后，依照法律或者法人章程的规定，可以向有过错的法定代表人追偿 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0125 | 68 | 法律规定的其他原因 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0126 | 68 | 法人终止，法律、行政法规规定须经有关机关批准的，依照其规定 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0127 | 69 | 法律规定的其他情形 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0128 | 70 | 法律、行政法规另有规定的，依照其规定 | reservation | high | 未具名；并列法规/规章 |
| external-01:EXT-0129 | 71 | 法人的清算程序和清算组职权，依照有关法律的规定；没有规定的，参照适用公司法律的有关规定 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0130 | 72 | 法律另有规定的，依照其规定 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0131 | 74 | 法律、行政法规规定分支机构应当登记的，依照其规定 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0132 | 89 | 事业单位法人设理事会的，除法律另有规定外，理事会为其决策机构 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0133 | 89 | 事业单位法人的法定代表人依照法律、行政法规或者法人章程的规定产生 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0134 | 92 | 法律、行政法规对宗教活动场所有规定的，依照其规定 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0135 | 99 | 法律、行政法规对农村集体经济组织有规定的，依照其规定 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0136 | 100 | 法律、行政法规对城镇农村的合作经济组织有规定的，依照其规定 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0137 | 103 | 非法人组织应当依照法律的规定登记 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0138 | 103 | 设立非法人组织，法律、行政法规规定须经有关机关批准的，依照其规定 | application | high | 未具名；并列法规/规章 |
| external-01:EXT-0139 | 104 | 法律另有规定的，依照其规定 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0140 | 106 | 法律规定的其他情形 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0141 | 115 | 法律规定权利作为物权客体的，依照其规定 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0142 | 116 | 物权的种类和内容，由法律规定 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0145 | 123 | 法律规定的其他客体 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0146 | 126 | 民事主体享有法律规定的其他民事权利和利益 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0147 | 127 | 法律对数据、网络虚拟财产的保护有规定的，依照其规定 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0148 | 128 | 法律对未成年人、老年人、残疾人、妇女、消费者等的民事权利保护有特别规定的，依照其规定 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0149 | 129 | 民事权利可以依据民事法律行为、事实行为、法律规定的事件或者法律规定的其他方式取得 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0150 | 131 | 民事主体行使权利时，应当履行法律规定的和当事人约定的义务 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0151 | 134 | 法人、非法人组织依照法律或者章程规定的议事方式和表决程序作出决议的，该决议行为成立 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0152 | 136 | 民事法律行为自成立时生效，但是法律另有规定或者当事人另有约定的除外 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0153 | 136 | 行为人非依法律规定或者未经对方同意，不得擅自变更或者解除民事法律行为 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0154 | 138 | 无相对人的意思表示，表示完成时生效。法律另有规定的，依照其规定 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0155 | 140 | 沉默只有在有法律规定、当事人约定或者符合当事人之间的交易习惯时，才可以视为意思表示 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0156 | 146 | 以虚假的意思表示隐藏的民事法律行为的效力，依照有关法律规定处理 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0157 | 157 | 民事法律行为无效、被撤销或者确定不发生效力后……法律另有规定的，依照其规定 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0158 | 161 | 依照法律规定、当事人约定或者民事法律行为的性质，应当由本人亲自实施的民事法律行为，不得代理 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0159 | 161 | 依照法律规定、当事人约定或者民事法律行为的性质，应当由本人亲自实施的民事法律行为，不得代理 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0160 | 163 | 法定代理人依照法律的规定行使代理权 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0161 | 175 | 法律规定的其他情形 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0162 | 176 | 民事主体依照法律规定或者按照当事人约定，履行民事义务，承担民事责任 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0163 | 178 | 连带责任，由法律规定或者当事人约定 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0164 | 179 | 法律规定惩罚性赔偿的，依照其规定 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0165 | 180 | 因不可抗力不能履行民事义务的，不承担民事责任。法律另有规定的，依照其规定 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0167 | 188 | 向人民法院请求保护民事权利的诉讼时效期间为三年。法律另有规定的，依照其规定 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0168 | 188 | 诉讼时效期间自权利人知道或者应当知道权利受到损害以及义务人之日起计算。法律另有规定的，依照其规定 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0169 | 197 | 诉讼时效的期间、计算方法以及中止、中断的事由由法律规定，当事人约定无效 | authority | high | 未具名；概括援引法律 |
| external-01:EXT-0170 | 198 | 法律对仲裁时效有规定的，依照其规定；没有规定的，适用诉讼时效的规定 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0171 | 199 | 法律规定或者当事人约定的撤销权、解除权等权利的存续期间，除法律另有规定外，自权利人知道或者应当知道权利产生之日起计算 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0172 | 199 | 存续期间届满，撤销权、解除权等权利消灭 | application | medium | 同条/同款继承；目标未具名 |
| external-01:EXT-0173 | 201 | 按照小时计算期间的，自法律规定或者当事人约定的时间开始计算 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0174 | 204 | 期间的计算方法依照本法的规定，但是法律另有规定或者当事人另有约定的除外 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0175 | 208 | 不动产物权的设立、变更、转让和消灭，应当依照法律规定登记 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0176 | 208 | 动产物权的设立和转让，应当依照法律规定交付 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0177 | 209 | 不动产物权的设立、变更、转让和消灭，经依法登记，发生效力；未经登记，不发生效力，但是法律另有规定的除外 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0178 | 214 | 不动产物权的设立、变更、转让和消灭，依照法律规定应当登记的，自记载于不动产登记簿时发生效力 | application | high | 未具名；概括援引法律 |
| external-01:EXT-0179 | 215 | 当事人之间订立有关设立、变更、转让和消灭不动产物权的合同，除法律另有规定或者当事人另有约定外，自合同成立时生效 | reservation | high | 未具名；概括援引法律 |
| external-01:EXT-0180 | 224 | 动产物权的设立和转让，自交付时发生效力，但是法律另有规定的除外 | reservation | high | 未具名；概括援引法律 |

## 四、需要协调者仲裁的候选

### 4.1 法源版本与语料收录

| 候选 | 问题 | 建议 |
|---|---|---|
| EXT-0102 | 行政处罚法（2021）第61条援引《民事诉讼法》“有关规定”；2021 年制定时适用 2017 年修正文本（送达：第八十四条至第九十二条），现行文本为 2023 年修正（送达：第八十七条至第九十五条）。 | 图谱边宜记录版本信息；至少保留 `source_article` 的双版本说明，避免把 2023 年条号回填为 2021 年制定时的条号。 |
| EXT-0053 / EXT-0076 | 《国家赔偿法》不在本地 107 部语料内（`out_of_corpus`），本次以市场监管总局官网 2012 年修正文本核验。 | 建议将该法纳入语料或外部核验库；在纳入前保留 `out_of_corpus` 与官方 URL。 |
| EXT-0028 / EXT-0032 | 《拍卖法》不在本地语料内（`out_of_corpus`），本次以市场监管总局官网 2015 年第二次修正文本核验。 | 建议纳入语料；注意 2004 年文本与 2015 年文本在个别条文（如第十一条）存在差异，不得用旧文本条号。 |
| EXT-0112 | 《行政强制法》已在语料内（`in_corpus`），但仍属跨文档外部依赖。 | 汇总时不得因 `in_corpus` 降级为 `internal_reference`；应建立指向 `administrative-compulsion-law-2011` 的跨文档边。 |

`temporal_status` 口径：本次对已定位法源的现行合并文本统一记 `in_force`，修正沿革写入 `evidence`；若汇总要求区分“引用时版本已修正”，可把 EXT-0102 的《民事诉讼法》改记 `amended`（2021 年制定时适用 2017 年文本，现行 2023 年文本）。

### 4.2 同条继承与可能的抽取缺陷

| 候选 | 问题 | 建议 |
|---|---|---|
| EXT-0037 / EXT-0060 | 公告义务句本身不含外部引用词；依赖来自同款首句“依照法律、法规、规章的规定”。 | 二选一：把依赖挂到第24条第1款首句，或将本条候选标为 `model_artifact`；不宜让公告义务句独立承担外部边。 |
| EXT-0083 / EXT-0084 / EXT-0085 | 禁止再委托、委托书应载明事项、公布委托书，均为自足义务；外部引用词在同条第1款。 | 同本节第一项：合并到第20条第1款，或保留 `medium` 并注明继承。 |
| EXT-0094 / EXT-0095 | 记录真实性、审核义务为自足义务；外部引用词在同条第1款电子监控依据。 | 同上：仅保留第41条第1款的电子监控依据边，第2款义务不单独建立外部边。 |
| EXT-0172 | 候选跨度仅为“存续期间届满，权利消灭”的效果句；外部引用词在同条前句。 | 建议按抽取缺陷复核；若保留，外部边应挂在第199条前句。 |

### 4.3 分类口径仲裁（authority / application）

| 候选 | 本次判定 | 争议点 |
|---|---|---|
| EXT-0026 / EXT-0027 | authority | “法律规定的行政机关”“法律规定以外的行政机关”确定划拨主体范围，属法律保留；分类器可能按“法律规定以外”特别规则判 `generic_application`。建议统一为 authority。 |
| EXT-0079 / EXT-0080 | authority | 行政法规须在“法律规定的行为、种类和幅度”内规定，属法律保留；与普通“依照法律规定”适用型依赖不同。 |
| EXT-0146 | application | “享有法律规定的其他民事权利和利益”是权利内容的开放补充；也可按“法律规定的其他……”兜底条款归 authority。建议由协调者统一兜底权利条款的口径。 |
| EXT-0149 | application | “法律规定的事件或者法律规定的其他方式”补足权利取得方式；与 authority（法律保留）边界接近。 |
| EXT-0163 | authority | “连带责任，由法律规定或者当事人约定”既含法律保留又含自治安排；本次仅就法律部分登记 authority。 |
| EXT-0169 | authority | 诉讼时效期间、计算方法、中止中断事由“由法律规定，当事人约定无效”，属强制性法律保留。 |

### 4.4 法律依赖与自治安排并存

以下候选同句含“当事人约定/法人章程/交易习惯”，本次仅登记法律部分为外部依赖，自治部分不建外部边：EXT-0123、EXT-0124、EXT-0133、EXT-0150、EXT-0151、EXT-0152、EXT-0155、EXT-0158、EXT-0159、EXT-0162、EXT-0163、EXT-0171、EXT-0172、EXT-0173、EXT-0174、EXT-0179。

建议协调者确认：是否需要在语义层为自治部分另建 `private_autonomy` 非外部记录；若需要，应与本次外部边分列，不得合并为单一 `external_law_dependency`。

### 4.5 source_kind 并列法源口径

本切片 45 条候选的引用跨度直接并列含“法规/规章”，另有 7 条同条继承候选所继承的首句亦为并列跨度（如“法律、法规”“法律、行政法规”“法律、法规、规章”“法律、行政法规、部门规章”）。本次按“最高位阶法源”统一登记 `source_kind=law`，完整跨度见 `evidence`。若汇总指标要求区分法源层级，建议：

1. 单列 `source_kind_all`（多值）或在汇总脚本中解析 `evidence` 的引用跨度；
2. 不把“法律、法规、规章”简单等同于法律，也不把“法规”升格为“行政法规”；
3. `corpus_presence=unknown` 保持不变，除非已定位具体法源。

### 4.6 文档版本（2003 / 2019 行政许可法）

行政许可法 2003 年文本与 2019 年文本的 15 条候选在条文、引用跨度和判定上完全同型。2003 年文本在语料中的 `official_status` 为“已修改”，2019 年文本为“有效”。图谱边可按文档分别保留，但汇总统计时应避免把两版当作两个不同的外部法源；建议按 `document+article` 分组，并标注现行版本为 2019 年文本。

## 五、可核验来源

| 法源 | 官方 URL | 核验要点 |
|---|---|---|
| 中华人民共和国拍卖法 | https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/fgs/art/2023/art_d43e5c5380444abb9b2e4522e2e6fbcf.html | 2015年4月24日第二次修正，现行有效；第九条第一款/第二款分别对应行政机关/人民法院委托拍卖。 |
| 中华人民共和国国家赔偿法 | https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/bgt/art/2025/art_c51fa794e71343f2b1ff9f42502df99a.html | 2012年10月26日第二次修正，2013年1月1日施行，现行有效；第二条、第四条、第九条及第四章为赔偿依据。 |
| 中华人民共和国民事诉讼法 | https://flk.npc.gov.cn/detail?id=ff8081818a21dc13018b425303b7086d | 国家法律法规数据库，2023年修正文本，2024年1月1日施行，现行有效；送达规定第八十七条至第九十五条。 |
| 中华人民共和国行政强制法 | https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf72f7a0613 | 国家法律法规数据库，2011年制定，2012年1月1日施行，现行有效；第五章第五十三条至第五十九条为申请人民法院强制执行。 |

## 六、自检

- 120 条候选全部有结论，`review_key` 无重复、顺序与切片一致。
- 6 条已定位法源均给出 `source_article`、官方 URL、原文引文、`corpus_presence` 与 `temporal_status`。
- 114 条概括援引均保留 `unknown` 目标状态并写明无法定位原因；未猜造法名、条号或 URL。
- 未修改黄金集、源码、inventory、既有报告或 Lean 文件。
