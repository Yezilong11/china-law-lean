# external-01 外部法源图谱核查报告

- 任务范围：`reviews/round2/external-graph/slices/external-01.jsonl` 全部 120 个候选
- 核查日期：2026-12-14
- 判定政策：`reviews/legal-experts/external-policy.md`（external-policy-1.0.0）
- 核验材料：`data/normalized/<document-id>.json`、`data/semantic/inventory_v2.json`、国家法律法规数据库、中国人大网、中国政府网、国务院部门官网、外交部条约数据库
- 结果文件：`reviews/round2/external-graph/results/external-01.jsonl`（120 行，每行一个候选）
- 边界说明：本次只新增两份结果文件；未修改黄金集、inventory、源码或既有报告。

## 一、统计概览

### 1.1 总量

| 指标 | 数量 |
|---|---:|
| 候选总数 | 120 |
| 覆盖 | slice 120/120，无缺漏、无多余 |
| 具名法源（source_title 非空） | 58 |
| 未具名/无法定位法源 | 62 |
| confidence=high | 80 |
| confidence=medium | 38 |
| confidence=low | 2 |

### 1.2 按 source_kind

| source_kind | 数量 |
|---|---:|
| law | 93 |
| administrative_regulation | 8 |
| local_rule | 6 |
| unknown | 5 |
| normative_list | 3 |
| department_rule | 2 |
| treaty | 2 |
| department_normative_document | 1 |

### 1.3 按 corpus_presence

| corpus_presence | 数量 |
|---|---:|
| unknown | 57 |
| out_of_corpus | 49 |
| in_corpus | 14 |

语料内 14 条为：`external-01:EXT-0009`（行政处罚法）、`external-03:EXT-0189`/`EXT-0190`（工会法、宪法）、`external-08:EXT-0020`/`EXT-0025`/`EXT-0027`（公司法）、`external-08:EXT-0029`（工会法）、`external-08:EXT-0118`（劳动合同法）、`external-09:EXT-0015`/`EXT-0016`/`EXT-0017`（刑法）、`external-10:EXT-0098`（民事诉讼法）、`external-08:EXT-0095`（海洋石油勘探开发环境保护管理条例）、`external-01:EXT-0023`（民事诉讼法）。

### 1.4 按 temporal_status

| temporal_status | 全部 | 其中具名法源 |
|---|---:|---:|
| unknown | 64 | 2 |
| in_force | 31 | 31 |
| repealed | 13 | 13 |
| superseded | 7 | 7 |
| amended | 5 | 5 |

### 1.5 按 relationship

| relationship | 数量 |
|---|---:|
| application | 79 |
| reference | 17 |
| authority | 14 |
| reservation | 9 |
| incorporation | 1 |

### 1.6 按 confidence

| confidence | 全部 | 其中具名法源 |
|---|---:|---:|
| high | 80 | 44 |
| medium | 38 | 12 |
| low | 2 | 2 |

## 二、关键发现

### 2.1 时效风险是本次核查的最大问题

13 个候选指向已废止法源：

- 生态环境法典废止（2026-08-15）：`external-08:EXT-0046`（固体废物污染环境防治法）、`external-08:EXT-0078`/`EXT-0081`/`EXT-0085`（环境保护法、海洋环境保护法）、`external-09:EXT-0030`（海洋环境保护法、水污染防治法）、`external-10:EXT-0135`（环境保护法，立法依据）。`external-10:EXT-0145` 为混合状态（海洋环境保护法、水污染防治法已废止，其余法律仍有效），计入“已修订”。
- 其他废止：`external-08:EXT-0116`（无照经营查处取缔办法）、`external-09:EXT-0169`（非法金融机构和非法金融业务活动取缔办法）、`external-10:EXT-0019`（公民出境入境管理法）、`external-08:EXT-0011`（企业法人登记管理条例）、`external-08:EXT-0034`/`external-09:EXT-0022`（治安管理处罚条例）、`external-10:EXT-0026`（公司登记管理条例）。

7 个候选指向已被取代法源：

- 执业医师法 → 医师法（2022-03-01）：`external-08:EXT-0146`、`EXT-0149`、`EXT-0152`、`EXT-0153`
- 学位条例 → 学位法（2025-01-01）：`external-09:EXT-0034`
- 境内居民因私兑换外汇办法等 → 个人外汇管理办法：`external-10:EXT-0088`
- 国务院关于行政区划管理的规定 → 行政区划管理条例：`external-09:EXT-0028`

5 个候选指向已修订法源：`external-10:EXT-0073`、`EXT-0074`（兵役法2021年修订）、`external-10:EXT-0145`（水法2026年新修订等）、`external-10:EXT-0146`（水法等）、`external-10:EXT-0166`（统计法2024年修正）。

### 2.2 生态环境法典的连锁影响

《中华人民共和国生态环境法典》于2026-03-12通过、2026-08-15施行，第一千二百四十二条明列废止《环境保护法》《海洋环境保护法》《水污染防治法》《固体废物污染环境防治法》等10部法律。以这些法律为引用对象的候选，不能只记录“已废止”，还应把依赖边改挂到生态环境法典相应编章；其中旧条例所引“第32条”“第41条”“第42条”等条号多对应旧版本，已无法直接适用。

### 2.3 法源层级误判

- 将行政法规误标为法律：`external-08:EXT-0116`（无照经营查处取缔办法）、`external-09:EXT-0169`（非法金融机构和非法金融业务活动取缔办法）、`external-10:EXT-0084`（国际收支统计申报办法）。
- 将法律误标为行政法规：`external-08:EXT-0034`、`external-09:EXT-0022`（治安管理处罚条例）、`external-09:EXT-0034`（学位条例）。
- 将部门规范性文件按法律处理：`external-10:EXT-0088`。
- 将自治规范性文件与法律并列：`external-08:EXT-0029` 同句引用的《中国工会章程》不是法律法源。

### 2.4 语料内跨文档依赖成立

14 条 `in_corpus` 候选均属跨文档依赖，不应改判为内部引用。其中行政处罚法、工会法、公司法、劳动合同法、刑法、民事诉讼法、宪法均可在 `data/normalized` 中定位到现行文本；引用主题与条文内容基本对应。

### 2.5 重复实例值得合并

同一引文被抽为多条规范的情况：`external-01:EXT-0004`/`EXT-0005`、`EXT-0006`/`EXT-0007`、`EXT-0012`/`EXT-0013`、`EXT-0016`/`EXT-0017`，以及 `external-10:EXT-0096`/`EXT-0097`。图谱边可去重，但候选记录仍应保留，以便回溯抽取缺陷。

## 三、无法定位清单

### 3.1 泛指法律、法规、规章，无具名法源（62 条）

按关系类型分组：

| 关系 | review_key |
|---|---|
| reference（原则性/宣示性提及） | `external-04:EXT-0064`、`EXT-0069`、`EXT-0071`、`EXT-0073`、`EXT-0074`、`EXT-0076`、`EXT-0112`、`EXT-0117`、`EXT-0120`、`EXT-0121`、`EXT-0123`、`EXT-0124`、`EXT-0126`、`EXT-0174` |
| authority（法律保留/授权） | `external-01:EXT-0004`、`EXT-0005`、`EXT-0006`、`EXT-0007`、`EXT-0016`、`EXT-0078`、`EXT-0017`、`EXT-0019`、`external-04:EXT-0066`、`EXT-0067`、`EXT-0114`、`EXT-0115`、`EXT-0077`、`EXT-0128` |
| reservation（另有规定/除外） | `external-01:EXT-0056`、`EXT-0118`、`EXT-0015`、`EXT-0117`、`EXT-0021`、`external-05:EXT-0191`、`external-06:EXT-0025`、`EXT-0061`、`EXT-0133` |
| application（泛化适用） | `external-04:EXT-0127`、`external-01:EXT-0001`、`EXT-0002`、`EXT-0008`、`EXT-0012`、`EXT-0013`、`EXT-0014`、`EXT-0018`、`EXT-0020`、`EXT-0116`、`external-04:EXT-0075`、`EXT-0079`、`EXT-0080`、`EXT-0118`、`EXT-0125`、`EXT-0130`、`EXT-0131`、`EXT-0169`、`EXT-0173`、`EXT-0175`、`external-05:EXT-0184`、`external-06:EXT-0062`、`EXT-0063`、`EXT-0136`、`EXT-0137` |

未能定位的原因：引用语仅为“法律”“有关法律、行政法规”“法律、法规、规章”“当时的法律”“香港/澳门特别行政区法律”等类别名，文本未给出可唯一识别的法律名称或条号。按任务要求，`source_title` 留空，`corpus_presence=unknown`，不以猜测填补。

### 3.2 具名法源但未指明具体条款（41 条）

`external-08:EXT-0020`、`EXT-0025`、`EXT-0027`、`EXT-0037`、`EXT-0046`、`EXT-0116`、`EXT-0146`、`EXT-0153`、`external-09:EXT-0015`、`EXT-0016`、`EXT-0017`、`EXT-0030`、`EXT-0169`、`external-10:EXT-0019`、`EXT-0021`、`EXT-0084`、`EXT-0088`、`EXT-0095`、`EXT-0096`、`EXT-0097`、`EXT-0098`、`EXT-0099`、`EXT-0100`、`EXT-0145`、`EXT-0146`、`EXT-0166`、`EXT-0173`、`external-11:EXT-0025`、`external-08:EXT-0011`、`EXT-0034`、`EXT-0095`、`EXT-0119`、`external-09:EXT-0022`、`EXT-0034`、`external-10:EXT-0026`、`external-09:EXT-0028`、`external-10:EXT-0087`、`EXT-0101`、`external-08:EXT-0064`、`external-10:EXT-0135`、`external-01:EXT-0023`。

处理方式：`source_article` 记录“未指明具体条款（主题：……）”，`source_quote` 留空；只有官方文本可对应主题时才补引条文（如护照法第五条、劳动合同法第九条、行政处罚法第十八条）。

### 3.3 具名法源但官方详情页未核验（27 条）

`external-08:EXT-0116`、`external-09:EXT-0169`、`external-10:EXT-0019`、`EXT-0021`、`EXT-0073`、`EXT-0074`、`EXT-0084`、`EXT-0088`、`EXT-0095`、`EXT-0096`、`EXT-0097`、`EXT-0099`、`EXT-0100`、`EXT-0166`、`EXT-0173`、`external-11:EXT-0025`、`external-08:EXT-0011`、`EXT-0119`、`external-09:EXT-0034`、`external-10:EXT-0026`、`external-09:EXT-0028`、`external-10:EXT-0087`、`EXT-0101`、`external-11:EXT-0001`、`EXT-0002`、`EXT-0027`、`external-08:EXT-0064`。

上述法源名称可识别，但本次未检索到可引用的官方详情页；`official_url` 留空，避免猜造 URL。已核验的官方链接包括：护照法、环境保护法、固体废物污染环境防治法、执业医师法/医师法、生态环境法典、治安管理处罚法、行政处罚法等。

### 3.4 时效未核验（具名 2 条）

`external-10:EXT-0087`（非贸易非经营性外汇财务管理暂行规定）、`external-10:EXT-0101`（海港引航工作规定）。两件均为部门规章层级，现行有效性与替代关系未能通过官方数据库确认，`confidence=low`。

## 四、需要协调者仲裁的候选

| review_key | 现判/候选口径 | 建议 | 理由 |
|---|---|---|---|
| `external-04:EXT-0127` | named_law，source=宪法，application | 改 unresolved generic law；source_title 留空 | 引用句位于宪法第27条自身，“依照法律规定”指向宪法宣誓的具体法律，不是宪法；候选把本文误列为外部法源。 |
| `external-08:EXT-0152` | named_law，application | 改 reference（historical） | “1998年6月26日《执业医师法》公布前”只是时间界线，不要求适用该法条文。 |
| `external-04:EXT-0174` | generic_application | 改 reference（historical） | “依照当时的法律已经作出的生效判决，继续有效”是对历史判决效力的承认，不再适用旧法条文。 |
| `external-08:EXT-0064` | generic_application，source=国防法 | 改 reference（legislative_basis） | “根据《国防法》……制定本条例”是纯立法依据，按 external-policy 不计适用型依赖。 |
| `external-10:EXT-0135` | generic_application，source=环境保护法 | 改 reference（legislative_basis）；并标注基础法已废止 | “根据《环境保护法》……制定本条例”是立法依据；且环境保护法已于2026-08-15被生态环境法典废止。 |
| `external-01:EXT-0117` | authority | 改 reservation | 民法典第十一条“其他法律……特别规定的，依照其规定”是特别法优先的规范保留，不是授权。 |
| `external-01:EXT-0078` | generic_application | 改 authority | 行政处罚法第四条把处罚设定权分配给法律、法规、规章，属授权/权限分配。 |
| `external-04:EXT-0064`、`EXT-0069`、`EXT-0071`、`EXT-0073`、`EXT-0074`、`EXT-0076`、`EXT-0112`、`EXT-0117`、`EXT-0120`、`EXT-0121`、`EXT-0123`、`EXT-0124`、`EXT-0126` | generic_application | 统一降为 reference/generic_mention | 均为宪法原则性、宣示性表述（民主管理、权利保护、教育倡导、征收合法性等），未引入待补的具体外部规则；与 external-policy 对同型“依照法律规定的权限和程序征收”的处理保持一致。 |
| `external-04:EXT-0169` | generic_application | 保留 application，但 confidence 降为 medium，并注明自指 | 刑法第三条罪刑法定原则既要求外部法律提供定罪依据，也包含对刑法自身的指涉，关系强度需人工确认。 |
| `external-10:EXT-0096` / `EXT-0097` | 两条同名同文同条 | 合并图谱边，保留两条候选以回溯抽取重复 | 同一引文被抽为两个规范实例。 |
| `external-01:EXT-0004`/`EXT-0005`、`EXT-0006`/`EXT-0007`、`EXT-0012`/`EXT-0013`、`EXT-0016`/`EXT-0017` | 各自成对重复 | 图谱边去重；候选记录保留 | 同一句被抽为两条规范，属抽取重复而非两个独立依赖。 |
| `external-08:EXT-0034`、`external-09:EXT-0022` | source_kind=administrative_regulation | 改 law；并标注已废止 | 治安管理处罚条例由全国人大常委会制定，属法律层级；已被治安管理处罚法取代。 |
| `external-08:EXT-0116`、`external-09:EXT-0169` | source_kind=law | 改 administrative_regulation；并标注已废止 | 两件均为行政法规，分别被无证无照经营查处办法、防范和处置非法集资条例废止。 |
| `external-09:EXT-0034` | source_kind=administrative_regulation | 改 law；并标注已被学位法取代 | 学位条例由全国人大常委会制定，属法律层级。 |
| `external-10:EXT-0084` | source_kind=law | 改 administrative_regulation | 国际收支统计申报办法经国务院批准、中国人民银行发布，属行政法规层级。 |
| `external-10:EXT-0088` | source_kind=law | 改 department_normative_document | 两件为国家外汇管理局规范性文件，且已被个人外汇管理办法及其实施细则取代。 |
| `external-10:EXT-0100` | corpus_presence=in_corpus | 改 out_of_corpus | 语料目录中没有著作权法、商标法、专利法、特殊标志管理条例，仅有商标法实施条例。 |
| `external-08:EXT-0078`、`EXT-0081`、`EXT-0085` | 保留 application，引用旧条号 | 将依赖边改挂生态环境法典相应编章 | 两法已于2026-08-15废止；旧条例所引第32条、第41条、第42条对应旧版本，不能直接沿用。 |
| `external-08:EXT-0146`、`EXT-0149`、`EXT-0153` | 保留 application，引用执业医师法 | 改挂医师法并重新定位条号 | 执业医师法已于2022-03-01被医师法取代；旧法第三十七条等条号已不存在。 |
| `external-10:EXT-0073`、`EXT-0074` | 保留 application，引用兵役法第37/38条 | 按2021年修订版重新定位条号 | 兵役法2021年修订，条文序号已变化；引用条号为修订前文本。 |
| `external-10:EXT-0145` | 七法并列 | 拆分 sources，逐法标注时效 | 海洋环境保护法、水污染防治法已废止；水法2026-11-06有新修订公布；其余法律状态不一。 |
| `external-11:EXT-0026` | treaty，sources 含生态环境法典 | 拆分：条约=incorporation；生态环境法典=reference（legislative_basis） | 第一条“履行条约义务”是条约实施；“根据生态环境法典”是立法依据，二者功能不同。 |
| `external-08:EXT-0029` | 工会法 + 中国工会章程 | 主法源保留工会法；中国工会章程单列为非法律规范性文件 | 中国工会章程是工会组织自治文件，不是法律法源，不能与工会法同层。 |
| `external-10:EXT-0087`、`EXT-0101` | application，low | 保留候选，标记 unknown/待核验 | 两件部门规章的现行有效性、替代关系未核验，不宜给出 in_force/repealed 结论。 |

## 五、方法与限制

1. 先在 `data/semantic/inventory_v2.json` 和 `data/normalized` 中核对被引法是否在语料内；语料内引用一律记为 `in_corpus`，不因“跨文档”而改判内部引用。
2. 具名法源优先使用 `data/normalized/<id>.json` 的 `source.detail_url` 作为官方链接；语料外法源只保留已核验的国家法律法规数据库、中国政府网、部委官网或外交部条约数据库链接。
3. 时效判断以官方数据库状态和权威废止/替代文件为准；未能核验的具名法源标 `unknown`，不以推测替代。
4. 本次未逐条核验全部 27 个具名法源的官方详情页，也未对 62 条泛指法源逐一猜测目标；这些均在 JSONL 的 `unresolved_reason` 中说明。
5. 生态环境法典、医师法、治安管理处罚法、统计法等2024—2026年法律变动，已按任务日期（2026-12-14）后的现行状态处理；引用文本中的旧条号保留在 `source_article` 并注明“引用文本所载旧条号”。
