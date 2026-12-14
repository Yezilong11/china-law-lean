# 外部引用分类器召回修复报告（Round 2）

- policy_version: external-policy-1.0.0
- 日期：2026-12-14
- 范围：`cnlaw/reference_classifier.py`、`tests/test_external_policy.py`、本报告；黄金集、审计器、inventory 未修改。
- 复现：`python tools/evaluate_external_policy.py`；`python -m pytest -q`。

## 一、结论

- 修复前（当前仓库 HEAD 分类器）：TP=700、TN=1028、FP=137、FN=257；精确率 **0.8363**、召回率 **0.7315**、准确率 0.8143、F1 0.7804。
- 修复后：TP=875、TN=1012、FP=153、FN=82；精确率 **0.8512**、召回率 **0.9143**、准确率 0.8893、F1 0.8816。
- 是否达到“召回 ≥ 90%、精确 ≥ 80%”：**是**。召回 91.43% ≥ 90%，精确 85.12% ≥ 80%。
- 修复 175 条 FN（68.1%），新增 16 条 FP（全部为 `model_artifact`）；无 FN 回归（原 700 条 TP 全部保持 true，新增漏报 0 条）。
- 参考历史基线：TP=809、TN=966、FP=191、FN=156；精确 0.809、召回 0.8383。本次修复后召回与精确均高于历史基线。

### 修改前后混淆矩阵

| 阶段 | TP | TN | FP | FN | 精确率 | 召回率 | 准确率 | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 修改前（HEAD） | 700 | 1028 | 137 | 257 | 0.8363 | 0.7315 | 0.8143 | 0.7804 |
| 修改后 | 875 | 1012 | 153 | 82 | 0.8512 | 0.9143 | 0.8893 | 0.8816 |
| 历史基线（旧分类器） | 809 | 966 | 191 | 156 | 0.8090 | 0.8383 | 0.8365 | — |

> 注：`old_labels` 与 `new_policy_labels`（应用 35 条专家改判建议后）在本次数据上得到相同的混淆矩阵，因此上表对两套口径均成立。

## 二、方法与FN原因分布

分类器仍是“适用效果依赖说”：先判句法功能（适用/保留/授权/依据/提及/历史），再看是否为跨文档法源；书名号本身不产生 true。修复只增加句法条件与法源类型识别，不改变黄金集。

对修改前 257 条 FN 逐条归因（以“修复后使其转真阳的规则家族”为已修复项的主因，未修复项按残差成因归类）：

| 原因 | 数量 | 说明 | 处理结果 |
|---|---:|---|---|
| `named_title_marker` | 49 | 书名号标题类型未识别，或标题旁缺少适用标记（符合/遵守/违反/属于/具有/履行/有…规定） | 已修复 49 条 |
| `statutory_reference` | 46 | “法律规定属于/不得/可以/机关组织/其他情形/符合法律规定/违反法律、行政法规/与当事人约定并列”等实质补足型表述未识别 | 已修复 46 条 |
| `bare_law` | 44 | 无书名号法律简称（刑法、商标法、监察法、渔业法、合同法、执业医师法、传染病防治法、治安管理处罚法、国务院组织法等）未识别 | 已修复 44 条 |
| `reservation_delegation_exception` | 25 | 保留/授权/例外结构未识别：另有规定距离超过 24 字、另有禁止或限制性规定、依照其规定、除法律、法规……外 | 已修复 25 条 |
| `generic_application` | 7 | 概括援引被过宽的提及守卫拦截，或一般性“依照……规定”未补足 | 已修复 7 条 |
| `authority` | 2 | 法律对特定事项已作规定/法律保留句未识别 | 已修复 2 条 |
| `foreign_law` | 2 | 外国法变体（所在国家或者地区法律）未识别 | 已修复 2 条 |
| `legislative_basis_policy_false` | 25 | 立法依据（根据《X》制定本法/本条例）；政策明确为 basis=false | 保留 25 条（见第五节） |
| `mention_guard_policy` | 13 | 原则性宣示或权限/范围表述（独立审判/检察、法律规定的权限和程序、法律规定的范围内）；政策明确为 mention=false | 保留 13 条（见第五节） |
| `extraction_artifact` | 11 | 证据主体没有可识别的法源（仅条款头、委托书、公告、设备记录等），属抽取/候选误报 | 保留 11 条（见第五节） |
| `other_residual` | 9 | 其他残余：法律规定为公司设限、为单位犯罪、国务院/军队规定、有关……法律法规等 | 保留 9 条（见第五节） |
| `bare_violation_mention_policy` | 7 | “违反法律规定”未具名法源；按保守政策仍视为原则性提及 | 保留 7 条（见第五节） |
| `named_reference_without_application_marker` | 6 | 书名号法源存在，但句子没有适用/保留/授权谓词（为实施《X》制定、第N条规定的情形、用语定义等） | 保留 6 条（见第五节） |
| `unspecified_subject_policy` | 5 | “依照规定/国家另有规定/国务院另有规定”缺少法律主语；政策不允许推定为法律 | 保留 5 条（见第五节） |
| `constitutional_mention_policy` | 2 | 宪法和法律规定的权利/义务等权利宣示 | 保留 2 条（见第五节） |
| `implementation_basis_policy_false` | 2 | “为实施《X》制定本条例”，属实施性立法依据 | 保留 2 条（见第五节） |
| `legal_autonomy_alternative_not_matched` | 1 | “法律规定的和当事人约定的”并列结构未识别 | 保留 1 条（见第五节） |
| `repeal_policy_false` | 1 | 废止条款被黄金集标为外部依赖；政策明确为 false | 保留 1 条（见第五节） |
| **合计** | **257** | — | 修复 175、保留 82 |

## 三、修改规则清单

| ID | 规则 | 可验证句法条件 | 影响类别 | 修复的漏报类型 |
|---|---|---|---|---|
| R1 | 标题类型按法律后缀优先判定 | `_title_kind` 先匹配法/法典、条例、规定/办法/细则、条约、解释、通知/公告/意见/决定/规则/规程/标准/规范/条令/宪章/药典/声明，再判断证书/合同/章程等对象词；新增中国共产党章程例外 | named_*、normative_list、treaty、judicial_interpretation | 标题类型误判（《合同法》被判合同、《安全生产许可证条例》被判许可证）；条令/规则/药典/标准/宪章/通知未识别 |
| R2 | 标题旁适用标记扩展 | `NAMED_APPLY_RE` 增加 符合/遵守/违反/属于/具有/履行/所称；新增 `NAMED_STATUTORY_RE`：有《X》……规定/所列/法定 | named_law / named_administrative_regulation / named_department_rule / named_local_rule / named_normative_document | “符合《证券法》”“遵守《通知》”“有《公司法》第146条规定的情形”等被漏报 |
| R3 | 无书名号法律简称白名单 | `BARE_LAW_RE` 与 `_named_sources` 的 bare 表扩充：刑法、商标法、监察法、渔业法、合同法、执业医师法、传染病防治法、治安管理处罚法、国务院组织法等，仍要求 8 字内出现 依照/按照/适用/依据/根据/参照 | named_law | “依照刑法关于……罪”“依照商标法第N条”“依照传染病防治法”等未识别 |
| R4 | 保留/授权/例外结构 | `RESERVATION_RE` 距离放宽到 60 字并允许“另有……规定”；`RESERVATION_STRUCT_RE` 增加 依照规定/适用规定/按照其规定；新增 `DELEGATION_RE`（法律……的，依照其规定）与 `EXCEPTION_RE`（除法律、法规……外，且非废止句）；`法规(?!定)` 避免“本法规定”误配 | reservation | “法律、行政法规规定须经批准……依照其规定”“另有规定……从其规定”“除法律、法规……外”等 |
| R5 | 法律规定的实质补足 | 新增 `STATUTORY_REFERENCE_RE`：法律规定属于/专属于、其他情形、可以/应当/不得/禁止/需要、除外/不在此限、法律规定的机关/组织 | generic_application | “法律规定专属于国家所有”“法律规定不得兼任”“法律规定的机关和组织”“法律规定担保物权消灭的其他情形”等 |
| R6 | 法律与自治/契约并列 | 新增 `LEGAL_ALTERNATIVE_RE`：非依法律规定、法律规定或者/、当事人（合同/章程/合伙）、法律没有/未规定 | generic_application（与 private_autonomy 并存） | “法律规定或者当事人约定不得留置”（法律分支为真，自治分支仍为 false） |
| R7 | 符合/违反法律的补足 | 新增 `COMPLIANCE_RE`（(不)符合法律规定）与 `VIOLATION_LAW_RE`（违反法律、行政法规……规定） | generic_application | “经审查，符合法律规定的”“违反法律、行政法规的规定”等 |
| R8 | 内部指代片段收窄 | `INTERNAL_RE` 删除独立的“第一款……第五款”，保留本法/本条例/本条/前款等；第N款不再单独冒充内部引用 | internal_reference 片段 | “依照商标法第四十九条第二款”被误标 internal_reference |
| R9 | 提及守卫精确化 | `MENTION_GUARD_RE` 只保留 独立行使/进行审判权、检察权、起诉权利、合议/回避/公开审判/两审终审、法律规定的权限和程序、法律规定的范围内；删除裸“法定权限”“权限和程序”“独立进行” | generic_mention vs generic_application | 审计/监察独立行使监督权、医疗事故鉴定“独立进行”被误判 mention |
| R10 | 外国法变体 | `FOREIGN_RE` 增加 所在国家（或者地区）法律 | foreign_law | 对外劳务合作条例中的“用工项目所在国家或者地区法律” |
| R11 | 解释字段修复 | `_merge` 将 reason/exception_scope 收集移出 sources 循环，无 sources 的片段也能输出原因 | 可解释性 | 此前泛指片段 reason 为空 |

规则均实现于 `cnlaw/reference_classifier.py`，回归断言见 `tests/test_external_policy.py::RecallRuleRegressionTests`。

### 新增 FP 成本

新增 FP 共 16 条，全部为 `model_artifact`，且与正例文本高度重复（同一句在不同切片被标为 external 与 model_artifact 两类）：

| 规则家族 | 新增 FP | 典型文本 |
|---|---:|---|
| 法律规定实质补足（R5/R6/R7） | 15 | “法律规定应当组成合议庭”“（不）符合法律规定”“法律规定的机关和组织” |
| 指名法源（R1/R2） | 1 | 《国际商标公告》等公告类标题 |

## 四、类别区分结果

修复后出现 TP 的预测类别分布（`judicial_interpretation` 与 `named_local_rule` 在本批未产生预测）：

| 类别 | TP |
|---|---:|
| `generic_application` | 293 |
| `named_law` | 251 |
| `reservation` | 138 |
| `authority` | 79 |
| `named_administrative_regulation` | 27 |
| `named_normative_document` | 26 |
| `foreign_law` | 25 |
| `treaty` | 23 |
| `named_department_rule` | 10 |
| `normative_list` | 3 |

- `foreign_law`：25 TP；新增“所在国家或者地区法律”变体。
- `treaty`：23 TP；条约/议定书标题与“缔结或者参加的国际条约”规则未变。
- `judicial_interpretation`：本批 2,122 条 external 黄金候选中没有含“司法解释”的样本，因此该类别未被触发；规则保持句法条件（`JUDICIAL_RE` + 排除“加强司法解释工作”），未改为书名号直判。
- `named_*`：书名号标题必须先通过 `_title_kind` 的类型识别，再要求适用/保留谓词；纯证书、纯章程、纯废止仍为 false。
- `generic_application`：551 条预测，精度 0.7822；`named_dependency_recall` 从 0.7348 提升到 0.8943（577 条）。

## 五、负向误判防护检查

| 禁止误判类型 | 检查结果 | 证据 |
|---|---|---|
| `legislative_basis` | 保持 false | 25 条 basis FN 未追求召回；“根据《宪法》……制定本条例”测试仍为 `legislative_basis`，`dependency_function=basis`。 |
| `generic_mention` | 政策型提及保持 false | 13 条“独立审判/检察”“法律规定的权限和程序”“法律规定的范围内”仍为 mention；仅将审计/监察独立监督、医疗鉴定“独立进行”移出守卫（不在政策列举的 mention 清单）。 |
| `certificate_form` | 纯证书/表单保持 false | 94 条 TN；《安全生产许可证条例》识别为行政法规是“标题类型优先”，但纯“颁发《民用爆炸物品安全生产许可证》”仍为 certificate_form=false。 |
| `private_autonomy` | 纯自治保持 false；混合句保留法律分支 | “公司章程另有规定的除外”为 false；“法律规定或者当事人约定不得留置”为 true 且同时含 `private_autonomy`；`external-04:EXT-0045` 得到 `reservation` + `private_autonomy`。 |
| `repeal_commencement` | 废止句不因新规则转真 | 例外规则增加 `not is_repeal` 守卫；修复了“除依照本法规定缴纳环境保护税外”被“法规”子串误配的问题（`法规(?!定)`）。 |
| 书名号直判 | 未引入 | 指名法源仍要求 `NAMED_APPLY_RE`/`NAMED_STATUTORY_RE`；无适用谓词的《X》仍为 none/no_reference_span。 |

专家回归断言（external-policy.md 第六节）全部通过：EXT-0012=true、EXT-0129=false、EXT-0137=true、EXT-0008=true、EXT-0014=false、EXT-0089=true、EXT-0045 同时得到 reservation 与 private_autonomy；143 条 `corpus_presence=in_corpus` 全部 `is_external=true`。

## 六、剩余漏报清单（82 条）

| # | review_key | 文档/条 | 当前类别 | 原因 | 证据（截断） |
|---:|---|---|---|---|---|
| 1 | `external-01:EXT-0037` | administrative-licensing-law-2003 a24 | `no_reference_span` | 抽取误报（无引用） | 《中华人民共和国行政许可法》第24条：委托机关应当将受委托行政机关和受委托实施行政许可的内容予以公告。 |
| 2 | `external-01:EXT-0060` | administrative-licensing-law-2019 a24 | `no_reference_span` | 抽取误报（无引用） | 《中华人民共和国行政许可法》第24条：委托机关应当将受委托行政机关和受委托实施行政许可的内容予以公告。 |
| 3 | `external-01:EXT-0083` | administrative-punishment-law-2021 a20 | `no_reference_span` | 抽取误报（无引用） | 《中华人民共和国行政处罚法》第20条：行政机关不得委托其他组织或者个人实施行政处罚。 |
| 4 | `external-01:EXT-0084` | administrative-punishment-law-2021 a20 | `no_reference_span` | 抽取误报（无引用） | 《中华人民共和国行政处罚法》第20条：委托书应当载明委托的具体事项、权限、期限等内容。 |
| 5 | `external-01:EXT-0085` | administrative-punishment-law-2021 a20 | `no_reference_span` | 抽取误报（无引用） | 《中华人民共和国行政处罚法》第20条：委托行政机关和受委托组织应当将委托书向社会公布。 |
| 6 | `external-01:EXT-0094` | administrative-punishment-law-2021 a41 | `no_reference_span` | 抽取误报（无引用） | 《中华人民共和国行政处罚法》第41条：电子技术监控设备记录违法事实应当真实、清晰、完整、准确。 |
| 7 | `external-01:EXT-0095` | administrative-punishment-law-2021 a41 | `no_reference_span` | 抽取误报（无引用） | 《中华人民共和国行政处罚法》第41条：行政机关应当审核记录内容是否符合要求； |
| 8 | `external-01:EXT-0150` | civil-code-2020 a131 | `private_autonomy` | 法律+约定并列未识别 | 《中华人民共和国民法典》第131条：第一百三十一条　民事主体行使权利时，应当履行法律规定的和当事人约定的义务。 |
| 9 | `external-01:EXT-0172` | civil-code-2020 a199 | `no_reference_span` | 抽取误报（无引用） | 《中华人民共和国民法典》第199条：存续期间届满，撤销权、解除权等权利消灭。 |
| 10 | `external-01:EXT-0183` | civil-code-2020 a243 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国民法典》第243条：第二百四十三条　为了公共利益的需要，依照法律规定的权限和程序可以征收集体所有的土地和组织、个人的房屋以及其他不动产。 |
| 11 | `external-01:EXT-0184` | civil-code-2020 a243 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国民法典》第243条：第二百四十三条　为了公共利益的需要，依照法律规定的权限和程序可以征收集体所有的土地和组织、个人的房屋以及其他不动产。 |
| 12 | `external-01:EXT-0185` | civil-code-2020 a244 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国民法典》第244条：不得违反法律规定的权限和程序征收集体所有的土地。 |
| 13 | `external-01:EXT-0189` | civil-code-2020 a246 | `no_reference_span` | 抽取误报（无引用） | 《中华人民共和国民法典》第246条：国有财产由国务院代表国家行使所有权。 |
| 14 | `external-02:EXT-0057` | civil-code-2020 a511 | `generic_mention` | 主语缺失（政策不推定） | 依法应当执行政府定价或者政府指导价的，依照规定履行。 |
| 15 | `external-02:EXT-0107` | civil-code-2020 a1109 | `internal_reference` | 主语缺失（政策不推定） | 前款规定的证明材料应当经收养人所在国外交机关或者外交机关授权的机构认证，并经中华人民共和国驻该国使领馆认证，但是国家另有规定的除外。 |
| 16 | `external-02:EXT-0122` | civil-code-2020 a1230 | `no_reference_span` | 其他残余 | 第一千二百三十条　因污染环境、破坏生态发生纠纷，行为人应当就法律规定的不承担责任或者减轻责任的情形及其行为与损害之间不存在因果关系承担举证责任。 |
| 17 | `external-02:EXT-0123` | civil-code-2020 a1232 | `generic_mention` | 裸“违反法律规定”（保守 mention） | 第一千二百三十二条　侵权人违反法律规定故意污染环境、破坏生态造成严重后果的，被侵权人有权请求相应的惩罚性赔偿。 |
| 18 | `external-02:EXT-0131` | civil-procedure-law-2017 a13 | `generic_mention` | 政策型提及（mention） | 当事人有权在法律规定的范围内处分自己的民事权利和诉讼权利。 |
| 19 | `external-02:EXT-0136` | civil-procedure-law-2017 a96 | `generic_mention` | 裸“违反法律规定”（保守 mention） | 调解协议的内容不得违反法律规定。 |
| 20 | `external-02:EXT-0155` | civil-procedure-law-2017 a200 | `generic_mention` | 裸“违反法律规定”（保守 mention） | （九）违反法律规定，剥夺当事人辩论权利的； |
| 21 | `external-02:EXT-0159` | civil-procedure-law-2017 a225 | `generic_mention` | 裸“违反法律规定”（保守 mention） | 第二百二十五条　当事人、利害关系人认为执行行为违反法律规定的，可以向负责执行的人民法院提出书面异议。 |
| 22 | `external-02:EXT-0174` | civil-procedure-law-2021 a13 | `generic_mention` | 政策型提及（mention） | 当事人有权在法律规定的范围内处分自己的民事权利和诉讼权利。 |
| 23 | `external-02:EXT-0179` | civil-procedure-law-2021 a43 | `generic_mention` | 裸“违反法律规定”（保守 mention） | 当事人认为案件由审判员一人独任审理违反法律规定的，可以向人民法院提出异议。 |
| 24 | `external-02:EXT-0181` | civil-procedure-law-2021 a99 | `generic_mention` | 裸“违反法律规定”（保守 mention） | 调解协议的内容不得违反法律规定。 |
| 25 | `external-02:EXT-0200` | civil-procedure-law-2021 a207 | `generic_mention` | 裸“违反法律规定”（保守 mention） | （九）违反法律规定，剥夺当事人辩论权利的； |
| 26 | `external-03:EXT-0188` | company-law-2023 a14 | `no_reference_span` | 其他残余 | 法律规定公司不得成为对所投资企业的债务承担连带责任的出资人的，从其规定。 |
| 27 | `external-04:EXT-0065` | constitution-1982 a8 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国宪法（1982年）》第8条：参加农村集体经济组织的劳动者，有权在法律规定的范围内经营自留地、自留山、家庭副业和饲养自留畜。 |
| 28 | `external-04:EXT-0070` | constitution-1982 a11 | `no_reference_span` | 其他残余 | 《中华人民共和国宪法（1982年）》第11条：第十一条　在法律规定范围内的城乡劳动者个体经济，是社会主义公有制经济的补充。 |
| 29 | `external-04:EXT-0072` | constitution-1982 a16 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国宪法（1982年）》第16条：第十六条　国营企业在服从国家的统一领导和全面完成国家计划的前提下，在法律规定的范围内，有经营管理的自主权。 |
| 30 | `external-04:EXT-0078` | constitution-1982 a33 | `no_reference_span` | 宪法权利宣示 | 《中华人民共和国宪法（1982年）》第33条：任何公民享有宪法和法律规定的权利，同时必须履行宪法和法律规定的义务。 |
| 31 | `external-04:EXT-0109` | constitution-1982 a126 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国宪法（1982年）》第126条：第一百二十六条　人民法院依照法律规定独立行使审判权，不受行政机关、社会团体和个人的干涉。 |
| 32 | `external-04:EXT-0111` | constitution-1982 a131 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国宪法（1982年）》第131条：第一百三十一条　人民检察院依照法律规定独立行使检察权，不受行政机关、社会团体和个人的干涉。 |
| 33 | `external-04:EXT-0113` | constitution-2018 a8 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国宪法（2018年修正文本）》第8条：参加农村集体经济组织的劳动者，有权在法律规定的范围内经营自留地、自留山、家庭副业和饲养自留畜。 |
| 34 | `external-04:EXT-0119` | constitution-2018 a11 | `no_reference_span` | 其他残余 | 《中华人民共和国宪法（2018年修正文本）》第11条：第十一条　在法律规定范围内的个体经济、私营经济等非公有制经济，是社会主义市场经济的重要组成部分。 |
| 35 | `external-04:EXT-0122` | constitution-2018 a16 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国宪法（2018年修正文本）》第16条：第十六条　国有企业在法律规定的范围内有权自主经营。 |
| 36 | `external-04:EXT-0129` | constitution-2018 a33 | `no_reference_span` | 宪法权利宣示 | 《中华人民共和国宪法（2018年修正文本）》第33条：任何公民享有宪法和法律规定的权利，同时必须履行宪法和法律规定的义务。 |
| 37 | `external-04:EXT-0165` | constitution-2018 a131 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国宪法（2018年修正文本）》第131条：第一百三十一条　人民法院依照法律规定独立行使审判权，不受行政机关、社会团体和个人的干涉。 |
| 38 | `external-04:EXT-0167` | constitution-2018 a136 | `generic_mention` | 政策型提及（mention） | 《中华人民共和国宪法（2018年修正文本）》第136条：第一百三十六条　人民检察院依照法律规定独立行使检察权，不受行政机关、社会团体和个人的干涉。 |
| 39 | `external-04:EXT-0176` | criminal-law-2009 a30 | `no_reference_span` | 其他残余 | 《中华人民共和国刑法》第30条：第三十条　公司、企业、事业单位、机关、团体实施的危害社会的行为，法律规定为单位犯罪的，应当负刑事责任。 |
| 40 | `external-04:EXT-0186` | criminal-law-2009 a86 | `generic_mention` | 主语缺失（政策不推定） | 《中华人民共和国刑法》第86条：被假释的犯罪分子，在假释考验期限内，有违反法律、行政法规或者国务院公安部门有关假释的监督管理规定的行为，尚未构成新的犯罪的，应当依照法定程序撤销假释 |
| 41 | `external-05:EXT-0090` | criminal-law-2020 a86 | `generic_mention` | 主语缺失（政策不推定） | 被假释的犯罪分子，在假释考验期限内，有违反法律、行政法规或者国务院有关部门关于假释的监督管理规定的行为，尚未构成新的犯罪的，应当依照法定程序撤销假释，收监执行未执行完毕的刑罚。 |
| 42 | `external-06:EXT-0122` | external-audit-2c909fdd678bf17901678bf5c6680131 a160 | `internal_reference` | 抽取误报（无引用） | 中华人民共和国香港特别行政区基本法（第160条）「除香港特别行政区选举法列明者外，有关团体和企业须获得其所在界别分组相应资格后持续运作三年以上方可成为该界别分组选民。」 |
| 43 | `external-06:EXT-0124` | external-audit-2c909fdd678bf17901678bf5c6680131 a160 | `internal_reference` | 抽取误报（无引用） | 中华人民共和国香港特别行政区基本法（第160条）「除香港特别行政区选举法列明者外，有关团体和企业须获得其所在界别相应资格后持续运作三年以上方可成为该界别选民。」 |
| 44 | `external-07:EXT-0004` | 中国人民解放军军官军衔条例 a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　根据《中华人民共和国宪法》和《中华人民共和国兵役法》的有关规定，制定本条例。 |
| 45 | `external-07:EXT-0007` | 中华人民共和国海岛保护法 a26 | `no_reference_span` | 其他残余 | 确需建造的，应当依照有关城乡规划、土地管理、环境保护等法律、法规的规定执行。 |
| 46 | `external-07:EXT-0041` | 中华人民共和国居民身份证法 a23 | `internal_reference` | 有名无适用谓词 | 第二十三条　本法自2004年1月1日起施行，《中华人民共和国居民身份证条例》同时废止。 |
| 47 | `external-07:EXT-0049` | 中华人民共和国税收征收管理法 a20 | `no_reference_span` | 其他残余 | 纳税人、扣缴义务人的财务、会计制度或者财务、会计处理办法与国务院或者国务院财政、税务主管部门有关税收的规定抵触的，依照国务院或者国务院财政、税务主管部门有关税收的规定计算应纳税款、 |
| 48 | `external-07:EXT-0104` | 中华人民共和国保险法 a133 | `internal_reference` | 其他残余 | 第一百三十三条　保险监督管理机构依照本法和国务院规定的职责，遵循依法、公开、公正的原则，对保险业实施监督管理，维护保险市场秩序，保护投保人、被保险人和受益人的合法权益。 |
| 49 | `external-07:EXT-0134` | 中华人民共和国中医药法 a60 | `internal_reference` | 其他残余 | 军队的中医药管理，由军队卫生主管部门依照本法和军队有关规定组织实施。 |
| 50 | `external-07:EXT-0135` | 中华人民共和国中医药法 a61 | `legislative_basis` | 立法依据（政策 false） | 第六十一条　民族自治地方可以根据《中华人民共和国民族区域自治法》和本法的有关规定，结合实际，制定促进和规范本地方少数民族医药事业发展的办法。 |
| 51 | `external-07:EXT-0160` | 中华人民共和国船舶吨税法 a22 | `repeal_commencement` | 废止（黄金误标） | 2011年12月5日国务院公布的《中华人民共和国船舶吨税暂行条例》同时废止。 |
| 52 | `external-07:EXT-0177` | 计算机软件保护条例 a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　为了保护计算机软件著作权人的权益，调整计算机软件在开发、传播和使用中发生的利益关系，鼓励计算机软件的开发与应用，促进软件产业和国民经济信息化的发展，根据《中华人民共和国著作 |
| 53 | `external-07:EXT-0199` | 中华人民共和国邮政法实施细则 a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　根据《中华人民共和国邮政法》(以下简称《邮政法》)的规定，制定本实施细则。 |
| 54 | `external-07:EXT-0200` | 中华人民共和国邮政法实施细则 a4 | `no_reference_span` | 主语缺失（政策不推定） | 第四条　未经邮政企业委托，任何单位或者个人不得经营信函、明信片或者其他具有信件性质的物品的寄递业务，但国务院另有规定的除外。 |
| 55 | `external-08:EXT-0035` | external-audit-ff8080816f3cbb3c016f40dd0536080e a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　为了加强对规划的环境影响评价工作，提高规划的科学性，从源头预防环境污染和生态破坏，促进经济、社会和环境的全面协调可持续发展，根据《中华人民共和国环境影响评价法》，制定本条例 |
| 56 | `external-08:EXT-0044` | external-audit-ff8080816f3cbb3c016f40dea19f087a a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　为了加强医疗废物的安全管理，防止疾病传播，保护环境，保障人体健康，根据《中华人民共和国传染病防治法》和《中华人民共和国固体废物污染环境防治法》，制定本条例。 |
| 57 | `external-08:EXT-0048` | external-audit-ff8080816f3cbb3c016f40df32460884 a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　为了防治船舶及其有关作业活动污染海洋环境，根据《中华人民共和国海洋环境保护法》，制定本条例。 |
| 58 | `external-08:EXT-0054` | external-audit-ff8080816f3cbb3c016f40df32460884 a74 | `none` | 有名无适用谓词 | 第七十四条　县级以上人民政府渔业主管部门负责渔港水域内非军事船舶和渔港水域外渔业船舶污染海洋环境的监督管理，负责保护渔业水域生态环境工作，负责调查处理《中华人民共和国海洋环境保护法 |
| 59 | `external-08:EXT-0056` | external-audit-ff8080816f3cbb3c016f40e063d508c7 a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　为了加强对放射性物品运输的安全管理，保障人体健康，保护环境，促进核能、核技术的开发与和平利用，根据《中华人民共和国放射性污染防治法》，制定本条例。 |
| 60 | `external-08:EXT-0062` | external-audit-ff8080816f3cbb3c016f40e3cfa70969 a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　为了提高乡村医生的职业道德和业务素质，加强乡村医生从业管理，保护乡村医生的合法权益，保障村民获得初级卫生保健服务，根据《中华人民共和国执业医师法》(以下称执业医师法)的规定 |
| 61 | `external-08:EXT-0075` | external-audit-ff8080816f3cbb3c016f40ee9ee50c0f a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　为了严格规范安全生产条件，进一步加强安全生产监督管理，防止和减少生产安全事故，根据《中华人民共和国安全生产法》的有关规定，制定本条例。 |
| 62 | `external-08:EXT-0077` | external-audit-ff8080816f3cbb3c016f40f31d430d8b a1 | `internal_reference` | 实施性立法依据 | 第一条　为实施《中华人民共和国海洋环境保护法》，防止海洋石油勘探开发对海洋环境的污染损害，特制定本条例。 |
| 63 | `external-08:EXT-0089` | external-audit-ff8080816f3cbb3c016f40f93dba0f16 a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　为了加强对危险废物收集、贮存和处置经营活动的监督管理，防治危险废物污染环境，根据《中华人民共和国固体废物污染环境防治法》，制定本办法。 |
| 64 | `external-08:EXT-0094` | external-audit-ff8080816f3cbb3c016f40fe730c106d a1 | `internal_reference` | 实施性立法依据 | 第一条　为实施《中华人民共和国海洋环境保护法》，严格控制向海洋倾倒废弃物，防止对海洋环境的污染损害，保持生态平衡，保护海洋资源，促进海洋事业的发展，特制定本条例。 |
| 65 | `external-08:EXT-0096` | external-audit-ff8080816f3cbb3c016f40fe730c106d a15 | `none` | 有名无适用谓词 | 第十五条　倾倒废弃物的船舶、航空器、平台和其他载运工具，凡属《中华人民共和国海洋环境保护法》第八十九条、第九十一条规定的情形，可免于承担赔偿责任。 |
| 66 | `external-08:EXT-0105` | external-audit-ff8080816f3cbb3c016f41099ee712ca a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　为了加强对放射性废物的安全管理，保护环境，保障人体健康，根据《中华人民共和国放射性污染防治法》，制定本条例。 |
| 67 | `external-08:EXT-0120` | external-audit-ff8080816f3cbb3c016f41103e211490 a49 | `legislative_basis` | 立法依据（政策 false） | 外派海员类(不含渔业船员)对外劳务合作的管理办法，由国务院交通运输主管部门根据《中华人民共和国船员条例》以及本条例的有关规定另行制定。 |
| 68 | `external-08:EXT-0139` | external-audit-ff8080816f3cbb3c016f41168ef4165f a1 | `legislative_basis` | 立法依据（政策 false） | 第一条　根据《中华人民共和国执业医师法》(以下简称《执业医师法》)的规定，制定本办法。 |
| 69 | `external-08:EXT-0158` | external-audit-ff8080816f3cbb3c016f412396fc1973 a1 | `internal_reference` | 有名无适用谓词 | 第一条　为贯彻落实《中共中央关于教育体制改革的决定》，加快发展地方教育事业，扩大地方教育经费的资金来源，特制定本规定。 |
| 70 | `external-09:EXT-0012` | external-audit-ff8080816f3cbb3c016f414169611f09 a1 | `legislative_basis` | 立法依据（政策 false） | 《中国公民因私事往来香港地区或者澳门地区的暂行管理办法》第1条：第一条　根据《中华人民共和国公民出境入境管理法》第十七条的规定，制定本办法。｜外部引用：《中华人民共和国公民出境入境 |
| 71 | `external-09:EXT-0018` | external-audit-ff8080816f3cbb3c016f414212f61f1c a1 | `legislative_basis` | 立法依据（政策 false） | 《行政区划管理条例》第1条：第一条　为了加强行政区划的管理，根据《中华人民共和国宪法》和《中华人民共和国地方各级人民代表大会和地方各级人民政府组织法》、《中华人民共和国民族区域自治 |
| 72 | `external-09:EXT-0024` | external-audit-ff8080816f3cbb3c016f415620d42280 a1 | `legislative_basis` | 立法依据（政策 false） | 《医疗用毒性药品管理办法》第1条：第一条　为加强医疗用毒性药品的管理，防止中毒或死亡事故的发生，根据《中华人民共和国药品管理法》的规定，制定本办法。｜外部引用：《中华人民共和国药品 |
| 73 | `external-09:EXT-0027` | external-audit-ff8080816f3cbb3c016f41585aaa22a1 a1 | `legislative_basis` | 立法依据（政策 false） | 《扫除文盲工作条例》第1条：第一条　为了提高中华民族的文化素质，促进社会主义物质文明和精神文明建设，根据《中华人民共和国宪法》的有关规定，制定本条例。｜外部引用：《中华人民共和国宪 |
| 74 | `external-09:EXT-0163` | external-audit-ff8080816f3e9784016f41d53efd00b7 a1 | `legislative_basis` | 立法依据（政策 false） | 《防治海洋工程建设项目污染损害海洋环境管理条例》第1条：第一条　为了防治和减轻海洋工程建设项目(以下简称海洋工程)污染损害海洋环境，维护海洋生态平衡，保护海洋资源，根据《中华人民共 |
| 75 | `external-10:EXT-0023` | external-audit-ff8080816f3e9784016f424f1b4a04d9 a1 | `legislative_basis` | 立法依据（政策 false） | 废弃电器电子产品回收处理管理条例第1条：第一条　为了规范废弃电器电子产品的回收处理活动，促进资源综合利用和循环经济发展，保护环境，保障人体健康，根据《中华人民共和国清洁生产促进法》 |
| 76 | `external-10:EXT-0028` | external-audit-ff8080816f3e9784016f424ff3ad04e9 a1 | `legislative_basis` | 立法依据（政策 false） | 中华人民共和国商标法实施条例第1条：第一条　根据《中华人民共和国商标法》(以下简称商标法)，制定本条例。｜触发：中华人民共和国商标法 |
| 77 | `external-10:EXT-0072` | external-audit-ff8080816f3e9784016f4253f35d051a a1 | `legislative_basis` | 立法依据（政策 false） | 民兵工作条例第1条：第一条　为了做好民兵工作，加强国防后备力量建设，根据《中华人民共和国兵役法》的有关规定，制定本条例。｜触发：中华人民共和国兵役法 |
| 78 | `external-10:EXT-0093` | external-audit-ff8080816f3e98bd016f423fc6ee03e1 a2 | `none` | 有名无适用谓词 | 奥林匹克标志保护条例第2条：(六)《奥林匹克宪章》和相关奥林匹克运动会主办城市合同中规定的其他与在中国境内举办的奥林匹克运动会有关的标志。｜触发：《奥林匹克宪章》及主办城市合同 |
| 79 | `external-10:EXT-0123` | external-audit-ff808081777d07c50177b8d5366638be a1 | `legislative_basis` | 立法依据（政策 false） | 中华人民共和国渔业法实施细则第1条：第一条　根据《中华人民共和国渔业法》(以下简称《渔业法》)第三十四条的规定，制定本实施细则。｜触发：中华人民共和国渔业法 |
| 80 | `external-10:EXT-0124` | external-audit-ff808081777d07c50177b8d5366638be a2 | `none` | 有名无适用谓词 | 中华人民共和国渔业法实施细则第2条：第二条　《渔业法》及本实施细则中下列用语的含义是：｜触发：中华人民共和国渔业法 |
| 81 | `external-10:EXT-0142` | external-audit-ff8081817ab22e0c017abd51fda1054a a1 | `legislative_basis` | 立法依据（政策 false） | 中国人民解放军选举全国人民代表大会和县级以上地方各级人民代表大会代表的办法第1条：第一条　根据《中华人民共和国宪法》和《中华人民共和国全国人民代表大会和地方各级人民代表大会选举法》 |
| 82 | `external-10:EXT-0165` | external-audit-ff80818180e0a61301811e3e6c391f6f a1 | `legislative_basis` | 立法依据（政策 false） | 中华人民共和国海关统计条例第1条：第一条　为了科学、有效地开展海关统计工作，保障海关统计的准确性、及时性、完整性，根据《中华人民共和国海关法》和《中华人民共和国统计法》的有关规定， |

## 七、验证与复现

```text
python tools/evaluate_external_policy.py
# {"old_labels": {"tp": 875, "tn": 1012, "fp": 153, "fn": 82, "precision": 0.851167, "recall": 0.914316, ...}}
python -m pytest tests/test_external_policy.py -q
# 29 passed
python -m pytest -q
# 102 passed
```

## 八、局限

1. 黄金集存在跨切片重复与口径冲突（同一句在 external-02 为 true、在 external-03 为 model_artifact 等）；新增 16 条 FP 均属此类，精确率有噪声上限。
2. 25 条 `根据《X》制定` 被黄金集标为 external，但政策第 3 步明确 basis=false，本次不追求这部分召回；1 条废止句同样按政策保持 false。
3. 11 条证据主体没有任何法源（仅条款头/委托书/公告等），无法从 span 文本修复，应回抽取层处理。
4. `judicial_interpretation` 在本批黄金候选为空，未获得新增覆盖；规则未被削弱。
