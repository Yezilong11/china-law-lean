# repeat-01 独立复核报告（repeated_norm_template）

- 复核对象：`reviews/orca/slices/repeat-01.jsonl` 全部 **200** 条候选（REP-0001–REP-0200，规则均为 `repeated_norm_template`，severity=review）。
- 数据依据：`data/semantic/inventory_v2.json`（107 文档 / 27,844 规范实例）、`data/normalized/<document-id>.json` 原文、`data/reports/semantic-audit.json`、`docs/SEMANTIC_V2.md`。未修改任何源码、inventory、报告或 Lean 文件，仅写出本目录下两个结果文件。
- 复核方法：对每条候选用 `template.id` 在 inventory 中找齐全部实例，逐实例比对 **source span / 主体(actor_role) / 阶段(stage) / 条件 / 例外 / 动作**，并回原文（normalized 条文）核验上下文；对候选内实例做引文相似度聚类（阈值 0.85），区分“同句复现”与“仅共用一个动作短语”。

## 结论分布

| 判定 | 数量 | 占比 |
|---|---:|---:|
| confirmed_issue | 0 | 0.0% |
| ambiguity | 0 | 0.0% |
| model_artifact | 140 | 70.0% |
| not_issue | 60 | 30.0% |
| external_law_dependency | 0 | 0.0% |
| insufficient_evidence | 0 | 0.0% |
| **合计** | **200** | **100%** |

置信度：high 180 / medium 20 / low 0；全部候选严重度 = none（未发现 blocking/major/minor 级法律问题）。

**核心判断：本批 200 条均为启发式（heuristic_review）复核候选，未发现任何真实规范冲突、定义冲突、循环或有缺陷的法律规则重复。** 0 条 `confirmed_issue`、0 条 `ambiguity`、0 条 `external_law_dependency`、0 条 `insufficient_evidence`。

## 判定口径（可复现）

依据 `SEMANTIC_V2.md`“重复规范必须同源区间、同模态、同动作”及本次要求“文本相同不等于规则重复”，先做两项硬校验：

1. **同源区间？** 本批 200 条候选中，同一 template 的各实例 **无任何 span 重叠、无任何同一区间重复计数**（0 例）。因此没有一条满足 v2 的“重复规范”（同源区间+同模态+同动作）定义。
2. **是否同一规则？** 逐实例比对主体/阶段/条件/对象后，各实例均指向 **不同的条文或不同的对象/程序**（如查封扣押决定书 vs 冻结决定书 vs 强制执行决定书；第一审 vs 第二审合议庭）。同处一个 template 仅因共享一个**动作短语**或**定型套语**。

据引文相似度把候选分为两类并给判定：

- **not_issue（60 条）**：候选内实例为**逐字或近逐字复现的同句/定型条款**（单一句式簇），但分别附着于不同条文、对象或程序，属**并列规定或立法定型表述**，并非同一规则的冗余冲突 → 候选所指“规则重复”不成立。
- **model_artifact（140 条）**：候选内实例引文**彼此不同**（分属多个表述簇），仅因模板键 `文档+模态+动作短语` 取粒度过粗（或动作键是列表项/残缺片段/保留语）而被并为一类；“重复”来自抽取/归属口径，不是法律现象 → 模型工件。

## 分类明细

### not_issue（60）细分

- 转致/保留条款（“法律另有规定/当事人另有约定/依照其规定/从其规定/除外”）：**9 条** — REP-0026, REP-0027, REP-0037, REP-0038, REP-0049, REP-0059, REP-0064, REP-0093, REP-0127
- 刑民衔接套语（“构成犯罪的，依法追究刑事责任”）：**4 条** — REP-0028, REP-0039, REP-0055, REP-0172
- 文书/文据应载明事项的列表项：**12 条** — REP-0010, REP-0011, REP-0012, REP-0016, REP-0066, REP-0079, REP-0096, REP-0101, REP-0102, REP-0103, REP-0151, REP-0190
- 其他并列/定型条款（同一动作对不同对象/程序的分项规定）：**35 条** — REP-0014, REP-0015, REP-0017, REP-0029, REP-0030, REP-0040, REP-0041, REP-0044, REP-0046, REP-0047, REP-0048, REP-0078, REP-0080, REP-0095, REP-0099, REP-0105, REP-0106, REP-0119, REP-0121, REP-0137, REP-0142, REP-0146, REP-0155, REP-0156, REP-0167, REP-0171, REP-0173, REP-0177, REP-0178, REP-0187, REP-0191, REP-0192, REP-0195, REP-0196, REP-0197

### model_artifact（140）细分

- 动作键为**残缺片段/列表项/保留语**（键本身不是完整动作）：**23 条**。典型如 `是单数`、`人`、`转让的`、`的民事活动`、`一重婚`、`一当事人的姓名或者名称、地址`、`但是法律、法规另有规定的依照其规定`、`避免地制作、使用、公开肖像权人的肖像`、`延长但是延长期限`、`顺延工程日期并`。
- 动作键为**干净动词短语但并入了多个不同规范**（粗粒度合并）：**117 条**。典型如 `承担赔偿责任`（31 例，跨 30 条）、`承担侵权责任`（31 例）、`解除合同`（12 例）、`承担违约责任`（7 例）、`赔偿损失`（11 例）、`向人民法院提起诉讼/起诉` 等。

## 各文档分布

| 文档 | 候选数 | not_issue | model_artifact |
|---|---:|---:|---:|
| administrative-compulsion-law-2011 | 20 | 7 | 13 |
| administrative-licensing-law-2003 | 11 | 5 | 6 |
| administrative-licensing-law-2019 | 11 | 5 | 6 |
| administrative-punishment-law-2021 | 14 | 6 | 8 |
| civil-code-2020 | 112 | 25 | 87 |
| civil-procedure-law-2017 | 31 | 12 | 19 |
| civil-procedure-law-2021 | 1 | 0 | 1 |
| **合计** | **200** | **60** | **140** |

## 需协调者注意的争议项

以下并非缺陷，但属于“最接近真实重复、最易被误判”的条目，建议汇总时单独标注：

| 候选 | 位置 | 现象 | 复核判断 |
|---|---|---|---|
| REP-0010 | administrative-compulsion-law-2011 第24条,第31条,第37条 | art24/31/37 三份决定书要求载明同一清单，条目（一）逐字重复；不同文书，属并列。 | not_issue（并列/定型，非缺陷） |
| REP-0011 | administrative-compulsion-law-2011 第24条,第31条,第37条 | 决定书/冻结决定书/强制执行决定书均含条目（四），逐字重复；属并列。 | not_issue（并列/定型，非缺陷） |
| REP-0012 | administrative-compulsion-law-2011 第24条,第31条,第37条 | 三类决定书均含条目（五），逐字重复；属并列。 | not_issue（并列/定型，非缺陷） |
| REP-0013 | administrative-compulsion-law-2011 第25条,第32条 | art25（查封扣押）与 art32（冻结）延长上限句相同；且模板并入了 art25 的本限句（基数上限与延长上限被合并）。 | model_artifact（模板并入了本限句，属口径；延长规则本身为并列） |
| REP-0014 | administrative-compulsion-law-2011 第25条,第32条 | art25 与 art32 的延长规则同构（延长不得超过三十日）。 | not_issue（并列/定型，非缺陷） |
| REP-0016 | administrative-compulsion-law-2011 第28条,第33条 | art28（解除查封扣押）与 art33（解除冻结）并列情形条目相同。 | not_issue（并列/定型，非缺陷） |
| REP-0028 | administrative-licensing-law-2003 第74条,第75条,第77条,第79条,第80条,第81条 | “构成犯罪的，依法追究刑事责任”在 art74/75/77/79/80/81 六处作为责任套语复现。 | not_issue（并列/定型，非缺陷） |
| REP-0029 | administrative-licensing-law-2003 第75条 | 同一 art75 两段（擅自收费 / 截留私分）对两类违法均给相同处分条款。 | not_issue（并列/定型，非缺陷） |
| REP-0039 | administrative-licensing-law-2019 第74条,第75条,第77条,第79条,第80条,第81条 | 同 REP-0028（行政许可法 2019 版）。 | not_issue（并列/定型，非缺陷） |
| REP-0040 | administrative-licensing-law-2019 第75条 | 同 REP-0029（行政许可法 2019 版）。 | not_issue（并列/定型，非缺陷） |
| REP-0055 | administrative-punishment-law-2021 第79条,第81条,第82条,第83条 | “情节严重构成犯罪的，依法追究刑事责任”在 art79/81/82/83 复现。 | not_issue（并列/定型，非缺陷） |
| REP-0059 | civil-code-2020 第12条,第72条,第104条,第138条,第157条,第180条,第188条,第246条,第319条,第337条,第441条,第835条,第1194条,第1195条 | “法律另有规定的，依照其规定”在民法典 15 处复现（转致条款）。 | not_issue（并列/定型，非缺陷） |
| REP-0064 | civil-code-2020 第58条,第68条,第103条 | 设立法人/法人终止/设立非法人组织“须经批准，依照其规定”三分支并列。 | not_issue（并列/定型，非缺陷） |
| REP-0085 | civil-code-2020 第225条,第335条,第341条,第374条,第403条,第545条,第641条,第745条 | “未经登记，不得对抗善意第三人”在 art225/335/341/374/403/545/641/745 复现，为登记对抗定型公式。 | model_artifact（模板并入了本限句，属口径；延长规则本身为并列） |
| REP-0093 | civil-code-2020 第321条,第389条,第406条,第492条,第691条,第885条,第928条 | “当事人另有约定的，按照其约定”在民法典 7 处复现（任意性规范保留语）。 | not_issue（并列/定型，非缺陷） |
| REP-0105 | civil-code-2020 第410条,第436条,第453条 | 抵押/质押/留置财产折价变卖“参照市场价格”三分支并列。 | not_issue（并列/定型，非缺陷） |
| REP-0106 | civil-code-2020 第412条,第430条,第452条 | 抵押/质押/留置孳息“先充抵收取孳息的费用”三分支并列。 | not_issue（并列/定型，非缺陷） |
| REP-0155 | civil-code-2020 第1085条,第1086条,第1088条,第1089条,第1090条 | 离婚各条“协议不成的，由人民法院判决”复现。 | not_issue（并列/定型，非缺陷） |
| REP-0171 | civil-procedure-law-2017 第39条,第40条 | “合议庭的成员人数，必须是单数”在 art39（第一审）与 art40（第二审）重述。 | not_issue（并列/定型，非缺陷） |
| REP-0172 | civil-procedure-law-2017 第43条,第111条,第112条,第113条 | “构成犯罪的，依法追究刑事责任”在民诉 art43/111/112/113 复现。 | not_issue（并列/定型，非缺陷） |

若采用更严格的“条文级去重”标准，上表 20 条中的同句复现（尤其 REP-0010/11/12、REP-0029/40、REP-0171）可被记为“措辞重复”，但均**不构成规范冲突，也不影响形式化正确性**，故本报告维持 `not_issue`。

## 数据一致性核验

- 候选 message 声称实例数与 inventory 实际实例数 **全部一致**（200/200，0 处不符）。
- 同一 template 内实例 **span 无重叠、无重复计数**（0 例）；**无同一区间被重复抽取**。
- 所有模板为**单一模态**，分属 `right/duty/prohibition/permission/liability/procedure/other` 之一，不存在同一 template 内的模态冲突。

## 建议

1. 将本批 200 条全部按 `not_issue`（60）与 `model_artifact`（140）关闭，不进错误队列。
2. 改进 `repeated_norm_template` 启发式：模板键应纳入 **主体 + 条件 + 对象/文书**，或对动作抽取设最小完整度门槛（剔除列表项/残缺片段/保留语），以消除占比 70% 的口径伪重复。
3. 对 `法律另有规定 / 当事人另有约定 / 依照其规定` 这类转致条款，其真实依赖属 `external_reference` 队列，不应计入“重复规范”。

## 附：全部 200 条判定

| 候选 | 文档 | 模态:动作键 | 实例数 | 判定 | 置信度 |
|---|---|---|---:|---|---|
| REP-0001 | administrative-compulsion-law-2011 | right:依法要求赔偿 | 2 | model_artifact | high |
| REP-0002 | administrative-compulsion-law-2011 | permission:设定除本法第九条第一项、第四项和 | 2 | model_artifact | high |
| REP-0003 | administrative-compulsion-law-2011 | duty:由法律规定的行政强制措施以外的其他行政强制措施 | 2 | model_artifact | high |
| REP-0004 | administrative-compulsion-law-2011 | prohibition:设定行政强制措施 | 2 | model_artifact | high |
| REP-0005 | administrative-compulsion-law-2011 | duty:申请人民法院强制执行 | 2 | model_artifact | high |
| REP-0006 | administrative-compulsion-law-2011 | prohibition:实施 | 2 | model_artifact | high |
| REP-0007 | administrative-compulsion-law-2011 | duty:遵守下列规定 | 3 | model_artifact | high |
| REP-0008 | administrative-compulsion-law-2011 | duty:立即解除 | 2 | model_artifact | high |
| REP-0009 | administrative-compulsion-law-2011 | duty:载明下列事项 | 2 | model_artifact | high |
| REP-0010 | administrative-compulsion-law-2011 | other:一当事人的姓名或者名称、地址 | 3 | not_issue | medium |
| REP-0011 | administrative-compulsion-law-2011 | other:四申请行政复议或者提起行政诉讼的途径和期限 | 3 | not_issue | medium |
| REP-0012 | administrative-compulsion-law-2011 | other:五行政机关的名称、印章和日期 | 3 | not_issue | medium |
| REP-0013 | administrative-compulsion-law-2011 | prohibition:超过三十日 | 3 | model_artifact | medium |
| REP-0014 | administrative-compulsion-law-2011 | permission:延长但是延长期限 | 2 | not_issue | medium |
| REP-0015 | administrative-compulsion-law-2011 | duty:及时书面告知当事人并说明理由 | 2 | not_issue | high |
| REP-0016 | administrative-compulsion-law-2011 | other:一当事人没有违法行为 | 2 | not_issue | high |
| REP-0017 | administrative-compulsion-law-2011 | duty:拒绝 | 2 | not_issue | high |
| REP-0018 | administrative-compulsion-law-2011 | duty:以书面形式作出并载明下列事项 | 2 | model_artifact | high |
| REP-0019 | administrative-compulsion-law-2011 | duty:上缴国库或者划入财政专户 | 2 | model_artifact | high |
| REP-0020 | administrative-compulsion-law-2011 | prohibition:以任何形式截留、私分或者变相私分 | 2 | model_artifact | high |
| REP-0021 | administrative-licensing-law-2003 | permission:设定行政许可 | 4 | model_artifact | high |
| REP-0022 | administrative-licensing-law-2003 | prohibition:谋取其他利益 | 2 | model_artifact | high |
| REP-0023 | administrative-licensing-law-2003 | duty:取得行政许可的 | 2 | model_artifact | high |
| REP-0024 | administrative-licensing-law-2003 | duty:先经下级行政机关审查后报上级行政机关决定的行政许可下 | 2 | model_artifact | high |
| REP-0025 | administrative-licensing-law-2003 | duty:将延长期限的理由告知申请人 | 2 | model_artifact | high |
| REP-0026 | administrative-licensing-law-2003 | procedure:但是法律、法规另有规定的依照其规定 | 2 | not_issue | high |
| REP-0027 | administrative-licensing-law-2003 | procedure:但是法律、行政法规另有规定的依照其规定 | 4 | not_issue | high |
| REP-0028 | administrative-licensing-law-2003 | liability:构成犯罪的依法追究刑事责任 | 6 | not_issue | high |
| REP-0029 | administrative-licensing-law-2003 | liability:对直接负责的主管人员和其他直接责任人员依法给予行政处 | 2 | not_issue | medium |
| REP-0030 | administrative-licensing-law-2003 | prohibition:再次申请该行政许可 | 2 | not_issue | high |
| REP-0031 | administrative-licensing-law-2003 | duty:依法给予行政处罚 | 2 | model_artifact | high |
| REP-0032 | administrative-licensing-law-2019 | permission:设定行政许可 | 4 | model_artifact | high |
| REP-0033 | administrative-licensing-law-2019 | prohibition:谋取其他利益 | 2 | model_artifact | high |
| REP-0034 | administrative-licensing-law-2019 | duty:取得行政许可的 | 2 | model_artifact | high |
| REP-0035 | administrative-licensing-law-2019 | duty:先经下级行政机关审查后报上级行政机关决定的行政许可下 | 2 | model_artifact | high |
| REP-0036 | administrative-licensing-law-2019 | duty:将延长期限的理由告知申请人 | 2 | model_artifact | high |
| REP-0037 | administrative-licensing-law-2019 | procedure:但是法律、法规另有规定的依照其规定 | 2 | not_issue | high |
| REP-0038 | administrative-licensing-law-2019 | procedure:但是法律、行政法规另有规定的依照其规定 | 4 | not_issue | high |
| REP-0039 | administrative-licensing-law-2019 | liability:构成犯罪的依法追究刑事责任 | 6 | not_issue | high |
| REP-0040 | administrative-licensing-law-2019 | liability:对直接负责的主管人员和其他直接责任人员依法给予行政处 | 2 | not_issue | medium |
| REP-0041 | administrative-licensing-law-2019 | prohibition:再次申请该行政许可 | 2 | not_issue | high |
| REP-0042 | administrative-licensing-law-2019 | duty:依法给予行政处罚 | 2 | model_artifact | high |
| REP-0043 | administrative-punishment-law-2021 | duty:公布 | 2 | model_artifact | high |
| REP-0044 | administrative-punishment-law-2021 | duty:作出具体规定的 | 2 | not_issue | high |
| REP-0045 | administrative-punishment-law-2021 | permission:补充设定行政处罚 | 2 | model_artifact | high |
| REP-0046 | administrative-punishment-law-2021 | duty:通过听证会、论证会等形式广泛听取意见并向制定机关作出 | 2 | not_issue | high |
| REP-0047 | administrative-punishment-law-2021 | duty:说明补充设定行政处罚的情况 | 2 | not_issue | high |
| REP-0048 | administrative-punishment-law-2021 | permission:设定警告、通报批评或者一定数额罚款的行政处罚 | 2 | not_issue | high |
| REP-0049 | administrative-punishment-law-2021 | other:法律、行政法规另有规定的从其规定 | 2 | not_issue | high |
| REP-0050 | administrative-punishment-law-2021 | duty:从轻或者减轻行政处罚 | 2 | model_artifact | high |
| REP-0051 | administrative-punishment-law-2021 | duty:向社会公布 | 2 | model_artifact | high |
| REP-0052 | administrative-punishment-law-2021 | right:申请回避 | 2 | model_artifact | high |
| REP-0053 | administrative-punishment-law-2021 | duty:制作笔录 | 2 | model_artifact | high |
| REP-0054 | administrative-punishment-law-2021 | permission:当场收缴罚款 | 2 | model_artifact | high |
| REP-0055 | administrative-punishment-law-2021 | liability:情节严重构成犯罪的依法追究刑事责任 | 4 | not_issue | high |
| REP-0056 | administrative-punishment-law-2021 | duty:依法予以赔偿对直接负责的主管人员和其他直接责任人员依 | 2 | model_artifact | high |
| REP-0057 | civil-code-2020 | prohibition:侵犯 | 2 | model_artifact | high |
| REP-0058 | civil-code-2020 | prohibition:违背公序良俗 | 3 | model_artifact | high |
| REP-0059 | civil-code-2020 | procedure:法律另有规定的依照其规定 | 15 | not_issue | medium |
| REP-0060 | civil-code-2020 | prohibition:干涉 | 2 | model_artifact | high |
| REP-0061 | civil-code-2020 | duty:承担赔偿责任 | 31 | model_artifact | medium |
| REP-0062 | civil-code-2020 | permission:向人民法院申请变更财产代管人 | 2 | model_artifact | high |
| REP-0063 | civil-code-2020 | duty:给予适当补偿 | 2 | model_artifact | high |
| REP-0064 | civil-code-2020 | duty:经有关机关批准的依照其规定 | 3 | not_issue | high |
| REP-0065 | civil-code-2020 | prohibition:对抗善意相对人 | 4 | model_artifact | high |
| REP-0066 | civil-code-2020 | other:五法律规定的其他情形 | 2 | not_issue | high |
| REP-0067 | civil-code-2020 | duty:承担民事责任 | 5 | model_artifact | high |
| REP-0068 | civil-code-2020 | duty:依法制定法人章程 | 3 | model_artifact | medium |
| REP-0069 | civil-code-2020 | duty:依法承担民事责任 | 3 | model_artifact | high |
| REP-0070 | civil-code-2020 | permission:从事为履行职能所 | 2 | model_artifact | high |
| REP-0071 | civil-code-2020 | duty:的民事活动 | 2 | model_artifact | high |
| REP-0072 | civil-code-2020 | right:请求侵权人承担侵权责任 | 3 | model_artifact | high |
| REP-0073 | civil-code-2020 | permission:采用书面形式、口头形式或者其他形式 | 2 | model_artifact | high |
| REP-0074 | civil-code-2020 | duty:以通知的方式作出 | 3 | model_artifact | medium |
| REP-0075 | civil-code-2020 | right:请求人民法院或者仲裁机构予以撤销 | 5 | model_artifact | medium |
| REP-0076 | civil-code-2020 | duty:各自承担相应的责任 | 2 | model_artifact | high |
| REP-0077 | civil-code-2020 | duty:承担连带责任 | 3 | model_artifact | high |
| REP-0078 | civil-code-2020 | duty:对转委托的第三人的行为承担责任 | 2 | not_issue | high |
| REP-0079 | civil-code-2020 | other:四法律规定的其他情形 | 2 | not_issue | high |
| REP-0080 | civil-code-2020 | liability:难以确定责任大小的平均承担责任 | 3 | not_issue | high |
| REP-0081 | civil-code-2020 | permission:单独适用也 | 2 | model_artifact | high |
| REP-0082 | civil-code-2020 | duty:承担适当的民事责任 | 2 | model_artifact | high |
| REP-0083 | civil-code-2020 | permission:给予适当补偿 | 2 | model_artifact | high |
| REP-0084 | civil-code-2020 | duty:履行下列职责 | 2 | model_artifact | high |
| REP-0085 | civil-code-2020 | prohibition:对抗善意第三人 | 8 | model_artifact | medium |
| REP-0086 | civil-code-2020 | right:人 | 5 | model_artifact | high |
| REP-0087 | civil-code-2020 | duty:依照法律规定的权限和程序 | 2 | model_artifact | high |
| REP-0088 | civil-code-2020 | duty:给予补偿 | 2 | model_artifact | high |
| REP-0089 | civil-code-2020 | duty:依法承担法律责任 | 3 | model_artifact | high |
| REP-0090 | civil-code-2020 | permission:请求人民法院予以撤销 | 2 | model_artifact | high |
| REP-0091 | civil-code-2020 | duty:提供必要的便利 | 2 | model_artifact | high |
| REP-0092 | civil-code-2020 | permission:请求分割 | 2 | model_artifact | high |
| REP-0093 | civil-code-2020 | procedure:当事人另有约定的按照其约定 | 7 | not_issue | medium |
| REP-0094 | civil-code-2020 | duty:及时办理注销登记 | 2 | model_artifact | high |
| REP-0095 | civil-code-2020 | duty:及时办理变更登记或者注销登记 | 2 | not_issue | high |
| REP-0096 | civil-code-2020 | other:一当事人的姓名或者名称和住所 | 3 | not_issue | high |
| REP-0097 | civil-code-2020 | prohibition:单独抵押 | 2 | model_artifact | high |
| REP-0098 | civil-code-2020 | permission:要求债务人提供反担保 | 2 | model_artifact | high |
| REP-0099 | civil-code-2020 | duty:根据其过错各自承担相应的民事责任 | 2 | not_issue | high |
| REP-0100 | civil-code-2020 | prohibition:抵押的其他财产 | 2 | model_artifact | high |
| REP-0101 | civil-code-2020 | other:一被担保债权的种类和数额 | 2 | not_issue | high |
| REP-0102 | civil-code-2020 | other:二债务人履行债务的期限 | 2 | not_issue | high |
| REP-0103 | civil-code-2020 | other:四担保的范围 | 2 | not_issue | high |
| REP-0104 | civil-code-2020 | prohibition:对其他抵押权人产生不利影响 | 2 | model_artifact | high |
| REP-0105 | civil-code-2020 | duty:参照市场价格 | 3 | not_issue | high |
| REP-0106 | civil-code-2020 | duty:先充抵收取孳息的费用 | 3 | not_issue | high |
| REP-0107 | civil-code-2020 | right:就该动产优先受偿 | 2 | model_artifact | high |
| REP-0108 | civil-code-2020 | prohibition:转让但是出质人与质权人协商同意的除外 | 2 | model_artifact | high |
| REP-0109 | civil-code-2020 | duty:向质权人提前清偿债务或者提存 | 3 | model_artifact | high |
| REP-0110 | civil-code-2020 | duty:赔偿损失 | 11 | model_artifact | high |
| REP-0111 | civil-code-2020 | permission:撤回 | 2 | model_artifact | high |
| REP-0112 | civil-code-2020 | permission:请求其支付 | 2 | model_artifact | high |
| REP-0113 | civil-code-2020 | prohibition:损害债权人的利益 | 2 | model_artifact | high |
| REP-0114 | civil-code-2020 | duty:向债权人承担违约责任 | 2 | model_artifact | high |
| REP-0115 | civil-code-2020 | right:拒绝其履行请求 | 2 | model_artifact | high |
| REP-0116 | civil-code-2020 | right:拒绝其相应的履行请求 | 2 | model_artifact | high |
| REP-0117 | civil-code-2020 | duty:承担违约责任 | 7 | model_artifact | medium |
| REP-0118 | civil-code-2020 | permission:请求人民法院撤销债务人的行为 | 2 | model_artifact | high |
| REP-0119 | civil-code-2020 | duty:知道撤销事由之日起一年内行使 | 2 | not_issue | high |
| REP-0120 | civil-code-2020 | prohibition:转让 | 3 | model_artifact | high |
| REP-0121 | civil-code-2020 | prohibition:转让的 | 2 | not_issue | high |
| REP-0122 | civil-code-2020 | permission:解除合同 | 12 | model_artifact | high |
| REP-0123 | civil-code-2020 | permission:随时解除合同但是 | 2 | model_artifact | high |
| REP-0124 | civil-code-2020 | duty:在合理期限之前通知对方 | 4 | model_artifact | high |
| REP-0125 | civil-code-2020 | duty:通知对方 | 2 | model_artifact | high |
| REP-0126 | civil-code-2020 | permission:获得的利益 | 2 | model_artifact | high |
| REP-0127 | civil-code-2020 | other:但是当事人另有约定的除外 | 2 | not_issue | high |
| REP-0128 | civil-code-2020 | right:未经登记 | 2 | model_artifact | high |
| REP-0129 | civil-code-2020 | permission:撤销赠与 | 3 | model_artifact | high |
| REP-0130 | civil-code-2020 | duty:在返还借款时一并支付 | 2 | model_artifact | high |
| REP-0131 | civil-code-2020 | prohibition:超过二十年 | 2 | model_artifact | high |
| REP-0132 | civil-code-2020 | duty:采用书面形式 | 9 | model_artifact | high |
| REP-0133 | civil-code-2020 | duty:在租赁期限届满时支付 | 2 | model_artifact | high |
| REP-0134 | civil-code-2020 | permission:请求减少租金或者不支付租金 | 2 | model_artifact | high |
| REP-0135 | civil-code-2020 | duty:及时通知出租人 | 2 | model_artifact | high |
| REP-0136 | civil-code-2020 | permission:解除融资租赁合同 | 2 | model_artifact | high |
| REP-0137 | civil-code-2020 | duty:就该第三人完成的工作成果向定作人负责 | 2 | not_issue | high |
| REP-0138 | civil-code-2020 | duty:承担相应的责任 | 4 | model_artifact | high |
| REP-0139 | civil-code-2020 | permission:顺延工程日期并 | 2 | model_artifact | high |
| REP-0140 | civil-code-2020 | right:请求赔偿停工、窝工等损失 | 2 | model_artifact | high |
| REP-0141 | civil-code-2020 | permission:拒绝运输 | 2 | model_artifact | high |
| REP-0142 | civil-code-2020 | duty:停止违约行为承担违约责任 | 2 | not_issue | high |
| REP-0143 | civil-code-2020 | prohibition:追回未支付的报酬 | 2 | model_artifact | high |
| REP-0144 | civil-code-2020 | duty:支付 | 2 | model_artifact | high |
| REP-0145 | civil-code-2020 | duty:经委托人同意 | 2 | model_artifact | high |
| REP-0146 | civil-code-2020 | permission:请求赔偿损失 | 2 | not_issue | high |
| REP-0147 | civil-code-2020 | permission:向委托人请求赔偿损失 | 2 | model_artifact | high |
| REP-0148 | civil-code-2020 | permission:提存委托物 | 2 | model_artifact | high |
| REP-0149 | civil-code-2020 | right:依法请求行为人承担民事责任 | 4 | model_artifact | high |
| REP-0150 | civil-code-2020 | prohibition:避免地制作、使用、公开肖像权人的肖像 | 2 | model_artifact | high |
| REP-0151 | civil-code-2020 | other:一重婚 | 2 | not_issue | high |
| REP-0152 | civil-code-2020 | permission:向人民法院请求撤销婚姻 | 2 | model_artifact | high |
| REP-0153 | civil-code-2020 | right:请求损害赔偿 | 2 | model_artifact | high |
| REP-0154 | civil-code-2020 | duty:准予离婚 | 4 | model_artifact | high |
| REP-0155 | civil-code-2020 | other:协议不成的由人民法院判决 | 5 | not_issue | high |
| REP-0156 | civil-code-2020 | other:具体办法由双方协议 | 2 | not_issue | high |
| REP-0157 | civil-code-2020 | permission:向人民法院提起诉讼 | 2 | model_artifact | high |
| REP-0158 | civil-code-2020 | duty:有两个以上见证人在场见证 | 3 | model_artifact | high |
| REP-0159 | civil-code-2020 | duty:缴纳的税款和债务 | 5 | model_artifact | high |
| REP-0160 | civil-code-2020 | duty:承担侵权责任 | 31 | model_artifact | medium |
| REP-0161 | civil-code-2020 | right:请求精神损害赔偿 | 2 | model_artifact | high |
| REP-0162 | civil-code-2020 | right:请求相应的惩罚性赔偿 | 3 | model_artifact | high |
| REP-0163 | civil-code-2020 | permission:向第三人追偿 | 3 | model_artifact | high |
| REP-0164 | civil-code-2020 | right:向第三人追偿 | 3 | model_artifact | high |
| REP-0165 | civil-code-2020 | right:向交通事故责任人追偿 | 2 | model_artifact | high |
| REP-0166 | civil-code-2020 | permission:向第三人请求赔偿 | 2 | model_artifact | high |
| REP-0167 | civil-code-2020 | prohibition:抗力造成的不承担责任 | 2 | not_issue | high |
| REP-0168 | civil-code-2020 | right:向其他责任人追偿 | 2 | model_artifact | high |
| REP-0169 | civil-procedure-law-2017 | duty:及时判决 | 3 | model_artifact | high |
| REP-0170 | civil-procedure-law-2017 | duty:受理 | 2 | model_artifact | high |
| REP-0171 | civil-procedure-law-2017 | duty:是单数 | 2 | not_issue | medium |
| REP-0172 | civil-procedure-law-2017 | liability:构成犯罪的依法追究刑事责任 | 5 | not_issue | medium |
| REP-0173 | civil-procedure-law-2017 | duty:经被代表的当事人同意 | 2 | not_issue | high |
| REP-0174 | civil-procedure-law-2017 | permission:向人民法院提起诉讼 | 4 | model_artifact | high |
| REP-0175 | civil-procedure-law-2017 | prohibition:拒绝 | 2 | model_artifact | high |
| REP-0176 | civil-procedure-law-2017 | duty:出庭作证 | 2 | model_artifact | high |
| REP-0177 | civil-procedure-law-2017 | duty:在四十八小时内作出裁定 | 2 | not_issue | high |
| REP-0178 | civil-procedure-law-2017 | duty:立即开始执行 | 2 | not_issue | high |
| REP-0179 | civil-procedure-law-2017 | duty:符合下列条件 | 2 | model_artifact | high |
| REP-0180 | civil-procedure-law-2017 | permission:缺席判决 | 3 | model_artifact | high |
| REP-0181 | civil-procedure-law-2017 | duty:延长的由本院院长批准 | 4 | model_artifact | medium |
| REP-0182 | civil-procedure-law-2017 | permission:上诉 | 2 | model_artifact | high |
| REP-0183 | civil-procedure-law-2017 | duty:作出新判决撤销原判决 | 3 | model_artifact | high |
| REP-0184 | civil-procedure-law-2017 | permission:向人民法院申请执行 | 4 | model_artifact | high |
| REP-0185 | civil-procedure-law-2017 | duty:再审 | 2 | model_artifact | high |
| REP-0186 | civil-procedure-law-2017 | permission:向人民法院起诉 | 4 | model_artifact | medium |
| REP-0187 | civil-procedure-law-2017 | other:理由不成立的裁定驳回 | 2 | not_issue | high |
| REP-0188 | civil-procedure-law-2017 | duty:履行 | 2 | model_artifact | high |
| REP-0189 | civil-procedure-law-2017 | duty:执行 | 2 | model_artifact | high |
| REP-0190 | civil-procedure-law-2017 | other:一当事人在合同中没有订有仲裁条款或者事后没有达成书面 | 2 | not_issue | high |
| REP-0191 | civil-procedure-law-2017 | other:人民法院认定执行该裁决违背社会公共利益的裁定不予执行 | 2 | not_issue | high |
| REP-0192 | civil-procedure-law-2017 | permission:根据双方达成的书面仲裁协议重新申请仲裁也 | 2 | not_issue | high |
| REP-0193 | civil-procedure-law-2017 | duty:办理 | 3 | model_artifact | high |
| REP-0194 | civil-procedure-law-2017 | duty:通知被执行人或者他的成年家属到场 | 2 | model_artifact | high |
| REP-0195 | civil-procedure-law-2017 | duty:通知其法定代表人或者主要负责人到场 | 2 | not_issue | high |
| REP-0196 | civil-procedure-law-2017 | other:拒不到场的不影响执行 | 2 | not_issue | high |
| REP-0197 | civil-procedure-law-2017 | duty:派人参加 | 2 | not_issue | high |
| REP-0198 | civil-procedure-law-2017 | prohibition:向人民法院起诉 | 2 | model_artifact | high |
| REP-0199 | civil-procedure-law-2017 | duty:中华人民共和国人民法院承认和执行的 | 2 | model_artifact | high |
| REP-0200 | civil-procedure-law-2021 | duty:及时判决 | 3 | model_artifact | high |
