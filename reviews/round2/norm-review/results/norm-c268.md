# norm-c268 规范实例逐条复核报告

## 一、范围、依据与版本边界

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c268.jsonl` 全部 **100** 个实例，norm_id 唯一、顺序完整，覆盖《中华人民共和国立法法》2023年修正文本第64—97条。
- 原文与库存：逐条核对 `data/normalized/legislation-law-2023.json` 对应条文及 `data/semantic/inventory_v2.json` 的 template、applicability、span、inherited_from、table。程序校验确认 **100/100 原 quote 均为对应 normalized 条文的连续子串，且与 inventory span.quote 逐字一致**；100条均为 `region=main`、`table={}`。
- 交叉材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。REP-0001 不在本片；REP-0019 针对第111条，不在本片，但本片按同一口径清除“规范对象冒充主体、根据/并/需要残片、条件污染、阶段误标”。skipped-fragments 报告未列出本片文档，inventory 中本文档 `skipped_fragments=0`，无附件/表格恢复。
- 版本与官方法源：normalized 元数据为2023年文本、`official_status=有效`。官方法源 URL 取自 normalized `source.detail_url`：[国家法律法规数据库《中华人民共和国立法法》](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E7%AB%8E%E6%B3%95%E6%B3%95&id=ff808181865edc140186d9d6f1cb2503)。本轮未访问外部网页，也未以其他版本替换条文。
- 只写本报告及同名 JSONL；未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 96 |
| rejected | 2 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 90 |
| medium | 10 |
| low | 0 |

修正字段分布（同一实例可计多字段；按原 compact/inventory 字段比较）：

| 字段 | 修正数 |
|---|---:|
| modality | 39 |
| actor_role | 91 |
| action_key | 60 |
| consequence | 2 |
| stage | 29 |
| priority | 0 |
| conditions | 88 |
| exceptions | 3 |
| time_scope | 12 |
| inherited_from | 37 |
| quote | 0 |
| table | 0 |

修正后模态分布：duty=46，effect=4，permission=25，power=6，procedure=9，prohibition=5，right=1。

## 三、主要复核结论

1. **主体错绑普遍**：原切片大量把“法律”“行政法规”“地方性法规”“地方政府规章”等规范对象当作行为主体。已恢复提案人、审议委员会、有关国家机关、国务院及法制机构、起草单位、地方人大及其常委会、地方人民政府、部门首长等真实主体。
2. **模态重分层**：立法职权使用 power，行政许可/技术权限使用 permission，强制格式、公布、刊载、说明和提请立法使用 duty，标准文本与继续有效使用 effect，变通限制使用 prohibition；第65条格式条款和第70、71、90条机构职责不再滞留于 other。
3. **动作去残片**：清除条号、项号、整句自指、条件前缀及“必要时/但/另有规定”混入；第64、66、69、72、74、81、82、84、87、88、90、94、96、97条均恢复完整动作。
4. **条件与例外清理**：第66条一年起算点及法律另定期限但书、第72条授权立法三项累积条件、第74条国务院不公布例外、第81条批准不抵触前提与四个月、第82条国家法生效后抵触条件、第85条变通条件、第93条满两年提请立法均已结构化。
5. **重复实例拒绝**：`a72-p4-root-166` 与 root-167 同span同义务，`a93-p6-root-235` 与 root-236 同span同权限；两条条件前缀实例拒绝并合并到正确动作实例。
6. **继承关系重建**：第64条议案义务继承基础不一致条件；第66条说明义务继承期限；第67条报告继承评估；第72、74、75、81、82、85、91、93条按实际上下文补全或清除继承，禁止串行继承。
7. **引文与表格**：100/100引文准确，全部为正文区、空 table metadata；本轮无 corrected_quote、无表格修正。

## 四、拆分、合并与拒绝

### 4.1 工程拆分建议

- 第65条 `a65-p1-root-150`：编/章/节/条序号、款不编号、项序号、目序号四类技术格式宜拆成四条 duty。
- 第69条 `a69-p0-root-159`：研究并答复法律询问的 permission 与报常务委员会备案的 duty 宜拆分；本行以权限为主干，备案放入 consequence。
- 第70条 `a70-p0-root-160`、第90条 `a90-p0-root-222`：设立基层立法联系点与深入听取意见宜拆分。
- 第74条 `a74-p0-root-172`：一般行政法规起草与重要法律/行政法规草案组织起草主体不同，宜拆分。
- 第82条 `a82-p3-root-199`：抵触规定无效的 effect 与制定机关及时修改/废止的 duty 宜拆分；本行以 duty 为主干，无效效果放入 consequence。

### 4.2 合并与拒绝

- 第21项 `legislation-law-2023-a72-p4-root-166` → 第22项 `legislation-law-2023-a72-p4-root-167`：前者只是授权先行制定、实践检验、条件成熟的条件前缀，不是独立义务。
- 第90项 `legislation-law-2023-a93-p6-root-235` → 第91项 `legislation-law-2023-a93-p6-root-236`：前者把临时规章权限的两项触发条件误作 duty 动作，root-236 已承载“可以先制定”。

## 五、需工程修复清单

1. 主体识别应覆盖复合机关与法定起草/公布主体，禁止以规范对象代替 actor；重点回归第64—67、72—78、80—93、96—97条。
2. 动作切片应删除条号/项号、整句自指及条件连接词；不得生成以“必要时”“但”“另有规定”等结尾的 action_key。
3. 条件应按本句实际触发事由重建，清除上一句/上一列表项污染；but-clause 应进入 exceptions 并设置 priority=exception。
4. 阶段应区分 general、decision 与 record_review；本片第81条批准/处理/启动时间、第86条通过、第95条规章决定使用 decision，不把备案审查退回 general。
5. 对同一 span 的条件前缀实例与正确动作实例执行去重；对上文列出的复合规则落实拆分，不新增重复模板键。

## 六、需仲裁清单

- 本片 `needs_legal_review=0`。medium 项均为条文未逐字明示行为主体或机构职责的模态概括，不是条文含义不明。
- 第65条制定机关、第70/71/90条常委会工作机构职责、第78/89/97条刊载义务主体，若项目采取“仅允许条文明示主体”的保守政策，可统一改为“未标明”；不得继续把法规文本当主体。
- 第93条满两年提请立法主体按职能恢复为“制定地方政府规章的人民政府”，与2015年同型条款复核口径一致。

## 七、100条逐条覆盖索引

下表 norm_id 省略共同前缀 `legislation-law-2023-`；完整字段见 [norm-c268.jsonl](<norm-c268.jsonl>)。

| # | norm_id 后缀 | 条 | verdict | confidence | 修正后语义/处理 |
|---:|---|---:|---|---|---|
| 1 | `a64-p0-root-146` | 64 | corrected | high | duty / 提案人 / 予以说明并提出处理意见 |
| 2 | `a64-p0-root-147` | 64 | corrected | high | duty / 提案人 / 同时提出修改或者废止其他法律相关规定的议案 |
| 3 | `a64-p1-root-148` | 64 | corrected | high | duty / 宪法和法律委员会、有关的专门委员会 / 提出处理意见 |
| 4 | `a65-p0-root-149` | 65 | corrected | medium | permission / 法律制定机关 / 分编、章、节、条、款、项 |
| 5 | `a65-p1-root-150` | 65 | corrected | medium | duty / 法律制定机关 / 编、章、节、条的序号用中文数字依次表述；款不编序号；项的序号用中文数字加括号依次表述；目的序号用阿拉伯数字依次表述 |
| 6 | `a65-p2-root-151` | 65 | corrected | high | duty / 法律制定机关 / 载明制定机关、通过日期 |
| 7 | `a65-p2-root-152` | 65 | corrected | high | duty / 法律制定机关 / 依次载明修改机关、修改日期 |
| 8 | `a65-p3-root-153` | 65 | corrected | medium | duty / 全国人民代表大会常务委员会工作机构 / 编制立法技术规范 |
| 9 | `a66-p0-root-154` | 66 | corrected | high | duty / 有关国家机关 / 自法律施行之日起一年内作出配套的具体规定 |
| 10 | `a66-p0-root-155` | 66 | corrected | high | duty / 有关国家机关 / 向全国人民代表大会常务委员会说明情况 |
| 11 | `a67-p0-root-156` | 67 | corrected | high | permission / 全国人民代表大会有关的专门委员会、常务委员会工作机构 / 组织对有关法律或者法律中有关规定进行立法后评估 |
| 12 | `a67-p0-root-157` | 67 | corrected | high | duty / 全国人民代表大会有关的专门委员会、常务委员会工作机构 / 向常务委员会报告 |
| 13 | `a68-p0-root-158` | 68 | corrected | high | procedure / 全国人民代表大会及其常务委员会 / 适用本法的有关规定 |
| 14 | `a69-p0-root-159` | 69 | corrected | high | permission / 全国人民代表大会常务委员会工作机构 / 对有关具体问题的法律询问进行研究并予以答复 |
| 15 | `a70-p0-root-160` | 70 | corrected | medium | duty / 全国人民代表大会常务委员会工作机构 / 根据实际需要设立基层立法联系点，深入听取基层群众和有关方面对法律草案和立法工作的意见 |
| 16 | `a71-p0-root-161` | 71 | corrected | high | duty / 全国人民代表大会常务委员会工作机构 / 加强立法宣传工作，通过多种形式发布立法信息、介绍情况、回应关切 |
| 17 | `a72-p0-root-162` | 72 | corrected | high | power / 国务院 / 根据宪法和法律制定行政法规 |
| 18 | `a72-p1-root-163` | 72 | corrected | high | permission / 国务院 / 就下列事项作出规定 |
| 19 | `a72-p2-一-164` | 72 | corrected | high | permission / 国务院 / 就为执行法律的规定需要制定行政法规的事项作出规定 |
| 20 | `a72-p3-二-165` | 72 | corrected | high | permission / 国务院 / 就宪法第八十九条规定的国务院行政管理职权的事项作出规定 |
| 21 | `a72-p4-root-166` | 72 | rejected | high | 拒绝并合并到legislation-law-2023-a72-p4-root-167 |
| 22 | `a72-p4-root-167` | 72 | corrected | high | duty / 国务院 / 及时提请全国人民代表大会及其常务委员会制定法律 |
| 23 | `a73-p0-root-168` | 73 | corrected | high | duty / 国务院法制机构 / 拟订国务院年度立法计划，报国务院审批 |
| 24 | `a73-p0-root-169` | 73 | confirmed_correct | high | 维持原实例 |
| 25 | `a73-p0-root-170` | 73 | corrected | high | duty / 国务院法制机构 / 及时跟踪了解国务院各部门落实立法计划的情况，加强组织协调和督促指导 |
| 26 | `a73-p1-root-171` | 73 | corrected | high | duty / 国务院有关部门 / 向国务院报请立项 |
| 27 | `a74-p0-root-172` | 74 | corrected | high | duty / 国务院有关部门、国务院法制机构 / 具体负责起草行政法规；组织起草重要行政管理的法律、行政法规草案 |
| 28 | `a74-p0-root-173` | 74 | corrected | high | duty / 国务院有关部门或者国务院法制机构 / 广泛听取有关机关、组织、人民代表大会代表和社会公众的意见 |
| 29 | `a74-p0-root-174` | 74 | corrected | high | permission / 国务院有关部门或者国务院法制机构 / 采取座谈会、论证会、听证会等多种形式 |
| 30 | `a74-p1-root-175` | 74 | corrected | high | duty / 国务院有关部门或者国务院法制机构 / 向社会公布，征求意见 |
| 31 | `a75-p0-root-176` | 75 | corrected | high | duty / 起草单位 / 将草案及其说明、各方面对草案主要问题的不同意见和其他有关资料送国务院法制机构进行审查 |
| 32 | `a75-p1-root-177` | 75 | corrected | high | duty / 国务院法制机构 / 向国务院提出审查报告和草案修改稿 |
| 33 | `a75-p1-root-178` | 75 | corrected | high | duty / 国务院法制机构 / 对草案主要问题作出说明 |
| 34 | `a76-p0-root-179` | 76 | corrected | high | procedure / 国务院 / 依照中华人民共和国国务院组织法的有关规定办理行政法规的决定程序 |
| 35 | `a77-p0-root-180` | 77 | corrected | high | duty / 总理 / 签署国务院令公布行政法规 |
| 36 | `a77-p1-root-181` | 77 | corrected | high | permission / 国务院总理、中央军事委员会主席 / 共同签署国务院、中央军事委员会令公布行政法规 |
| 37 | `a78-p0-root-182` | 78 | corrected | medium | duty / 未标明 / 及时在国务院公报和中国政府法制信息网以及在全国范围内发行的报纸上刊载 |
| 38 | `a78-p1-root-183` | 78 | corrected | high | effect / 在国务院公报上刊登的行政法规文本 / 为标准文本 |
| 39 | `a79-p0-root-184` | 79 | corrected | high | permission / 国务院 / 决定就行政管理等领域的特定事项暂时调整或者暂时停止适用行政法规的部分规定 |
| 40 | `a80-p0-root-185` | 80 | corrected | high | permission / 省、自治区、直辖市的人民代表大会及其常务委员会 / 制定地方性法规 |
| 41 | `a81-p0-root-186` | 81 | corrected | high | permission / 设区的市的人民代表大会及其常务委员会 / 对城乡建设与管理、生态文明建设、历史文化保护、基层治理等方面的事项制定地方性法规 |
| 42 | `a81-p0-root-187` | 81 | corrected | high | duty / 设区的市的人民代表大会及其常务委员会 / 报省、自治区的人民代表大会常务委员会批准后施行 |
| 43 | `a81-p0-root-188` | 81 | corrected | high | duty / 省、自治区的人民代表大会常务委员会 / 对报请批准的地方性法规的合法性进行审查 |
| 44 | `a81-p0-root-189` | 81 | corrected | high | duty / 省、自治区的人民代表大会常务委员会 / 在四个月内予以批准 |
| 45 | `a81-p1-root-190` | 81 | corrected | high | duty / 省、自治区的人民代表大会常务委员会 / 作出处理决定 |
| 46 | `a81-p2-root-191` | 81 | corrected | high | procedure / 省、自治区的人民代表大会常务委员会 / 确定其他设区的市开始制定地方性法规的具体步骤和时间，并报全国人民代表大会常务委员会和国务院备案 |
| 47 | `a81-p3-root-192` | 81 | corrected | high | permission / 自治州的人民代表大会及其常务委员会 / 依照本条第一款规定行使设区的市制定地方性法规的职权 |
| 48 | `a81-p3-root-193` | 81 | corrected | high | procedure / 省、自治区的人民代表大会常务委员会 / 依照前款规定确定自治州开始制定地方性法规的具体步骤和时间 |
| 49 | `a81-p4-root-194` | 81 | corrected | high | effect / 省、自治区的人民政府所在地的市、经济特区所在地的市和国务院已经批准的较大的市已经制定的地方性法规 / 继续有效 |
| 50 | `a82-p0-root-195` | 82 | corrected | high | permission / 地方性法规制定机关 / 就下列事项作出规定 |
| 51 | `a82-p1-一-196` | 82 | corrected | high | permission / 地方性法规制定机关 / 为执行法律、行政法规的规定，根据本行政区域的实际情况作具体规定 |
| 52 | `a82-p2-二-197` | 82 | corrected | high | permission / 地方性法规制定机关 / 就属于地方性事务需要制定地方性法规的事项作出规定 |
| 53 | `a82-p3-root-198` | 82 | corrected | high | permission / 省、自治区、直辖市和设区的市、自治州的人民代表大会及其常务委员会 / 先制定地方性法规 |
| 54 | `a82-p3-root-199` | 82 | corrected | high | duty / 制定机关 / 及时予以修改或者废止 |
| 55 | `a82-p4-root-200` | 82 | corrected | high | power / 设区的市、自治州的人民代表大会及其常务委员会 / 根据本条第一款、第二款制定地方性法规 |
| 56 | `a82-p5-root-201` | 82 | corrected | high | duty / 地方性法规制定机关 / 一般不作重复性规定 |
| 57 | `a83-p0-root-202` | 83 | corrected | high | permission / 省、自治区、直辖市和设区的市、自治州的人民代表大会及其常务委员会 / 协同制定地方性法规，在本行政区域或者有关区域内实施 |
| 58 | `a83-p1-root-203` | 83 | corrected | high | permission / 省、自治区、直辖市和设区的市、自治州 / 建立区域协同立法工作机制 |
| 59 | `a84-p0-root-204` | 84 | corrected | high | power / 经济特区所在地的省、市的人民代表大会及其常务委员会 / 根据全国人民代表大会的授权决定制定法规，在经济特区范围内实施 |
| 60 | `a84-p1-root-205` | 84 | corrected | high | power / 上海市人民代表大会及其常务委员会 / 根据全国人民代表大会常务委员会的授权决定制定浦东新区法规，在浦东新区实施 |
| 61 | `a84-p2-root-206` | 84 | corrected | high | power / 海南省人民代表大会及其常务委员会 / 根据法律规定制定海南自由贸易港法规，在海南自由贸易港范围内实施 |
| 62 | `a85-p0-root-207` | 85 | corrected | high | right / 民族自治地方的人民代表大会 / 依照当地民族的政治、经济和文化的特点制定自治条例和单行条例 |
| 63 | `a85-p0-root-208` | 85 | corrected | high | procedure / 自治区的人民代表大会 / 报全国人民代表大会常务委员会批准后生效 |
| 64 | `a85-p0-root-209` | 85 | corrected | high | procedure / 自治州、自治县的人民代表大会 / 报省、自治区、直辖市的人民代表大会常务委员会批准后生效 |
| 65 | `a85-p1-root-210` | 85 | corrected | high | permission / 民族自治地方的人民代表大会 / 依照当地民族的特点，对法律和行政法规的规定作出变通规定 |
| 66 | `a85-p1-root-211` | 85 | corrected | high | prohibition / 民族自治地方的人民代表大会 / 违背法律或者行政法规的基本原则 |
| 67 | `a85-p1-root-212` | 85 | corrected | high | prohibition / 民族自治地方的人民代表大会 / 对宪法和民族区域自治法的规定以及其他有关法律、行政法规专门就民族自治地方所作的规定作出变通规定 |
| 68 | `a86-p0-root-213` | 86 | corrected | high | duty / 本行政区域的人民代表大会 / 通过规定本行政区域特别重大事项的地方性法规 |
| 69 | `a87-p0-root-214` | 87 | corrected | high | procedure / 本级人民代表大会 / 规定地方性法规案、自治条例和单行条例案的提出、审议和表决程序 |
| 70 | `a87-p1-root-215` | 87 | corrected | high | duty / 负责统一审议的机构 / 提出审议结果的报告和草案修改稿 |
| 71 | `a88-p0-root-216` | 88 | corrected | high | duty / 大会主席团 / 发布公告予以公布 |
| 72 | `a88-p1-root-217` | 88 | corrected | high | duty / 省、自治区、直辖市的人民代表大会常务委员会 / 发布公告予以公布 |
| 73 | `a88-p2-root-218` | 88 | corrected | high | duty / 设区的市、自治州的人民代表大会常务委员会 / 发布公告予以公布 |
| 74 | `a88-p3-root-219` | 88 | corrected | high | duty / 自治区、自治州、自治县的人民代表大会常务委员会 / 发布公告予以公布 |
| 75 | `a89-p0-root-220` | 89 | corrected | medium | duty / 未标明 / 及时在本级人民代表大会常务委员会公报和中国人大网、本地方人民代表大会网站以及在本行政区域范围内发行的报纸上刊载 |
| 76 | `a89-p1-root-221` | 89 | corrected | high | effect / 在常务委员会公报上刊登的地方性法规、自治条例和单行条例文本 / 为标准文本 |
| 77 | `a90-p0-root-222` | 90 | corrected | medium | duty / 省、自治区、直辖市和设区的市、自治州的人民代表大会常务委员会 / 根据实际需要设立基层立法联系点，深入听取基层群众和有关方面对地方性法规、自治条例和单行条例草案的意见 |
| 78 | `a91-p0-root-223` | 91 | corrected | high | permission / 国务院各部、委员会、中国人民银行、审计署和具有行政管理职能的直属机构以及法律规定的机构 / 根据法律和国务院的行政法规、决定、命令，在本部门的权限范围内制定规章 |
| 79 | `a91-p1-root-224` | 91 | corrected | high | duty / 国务院部门 / 将部门规章规定的事项限定为执行法律或者国务院的行政法规、决定、命令的事项 |
| 80 | `a91-p1-root-225` | 91 | corrected | high | prohibition / 国务院部门 / 设定减损公民、法人和其他组织权利或者增加其义务的规范 |
| 81 | `a91-p1-root-226` | 91 | corrected | high | prohibition / 国务院部门 / 增加本部门的权力或者减少本部门的法定职责 |
| 82 | `a92-p0-root-227` | 92 | confirmed_correct | high | 维持原实例 |
| 83 | `a93-p0-root-228` | 93 | corrected | high | permission / 省、自治区、直辖市和设区的市、自治州的人民政府 / 根据法律、行政法规和本省、自治区、直辖市的地方性法规制定规章 |
| 84 | `a93-p1-root-229` | 93 | corrected | high | permission / 省、自治区、直辖市和设区的市、自治州的人民政府 / 就下列事项作出规定 |
| 85 | `a93-p2-一-230` | 93 | corrected | high | permission / 省、自治区、直辖市和设区的市、自治州的人民政府 / 就为执行法律、行政法规、地方性法规的规定需要制定规章的事项作出规定 |
| 86 | `a93-p3-二-231` | 93 | corrected | high | permission / 省、自治区、直辖市和设区的市、自治州的人民政府 / 就本行政区域的具体行政管理事项作出规定 |
| 87 | `a93-p4-root-232` | 93 | corrected | high | power / 设区的市、自治州的人民政府 / 根据本条第一款、第二款制定地方政府规章 |
| 88 | `a93-p4-root-233` | 93 | corrected | high | effect / 已经制定的地方政府规章 / 继续有效 |
| 89 | `a93-p5-root-234` | 93 | corrected | high | procedure / 其他设区的市、自治州的人民政府 / 开始制定规章 |
| 90 | `a93-p6-root-235` | 93 | rejected | high | 拒绝并合并到legislation-law-2023-a93-p6-root-236 |
| 91 | `a93-p6-root-236` | 93 | corrected | high | permission / 有关人民政府 / 先制定地方政府规章 |
| 92 | `a93-p6-root-237` | 93 | corrected | medium | duty / 制定地方政府规章的人民政府 / 提请本级人民代表大会或者其常务委员会制定地方性法规 |
| 93 | `a93-p7-root-238` | 93 | corrected | high | prohibition / 省、自治区、直辖市和设区的市、自治州的人民政府 / 设定减损公民、法人和其他组织权利或者增加其义务的规范 |
| 94 | `a94-p0-root-239` | 94 | corrected | high | procedure / 国务院 / 规定国务院部门规章和地方政府规章的制定程序 |
| 95 | `a95-p0-root-240` | 95 | corrected | high | duty / 国务院部门 / 经部务会议或者委员会会议决定 |
| 96 | `a95-p1-root-241` | 95 | corrected | high | duty / 省、自治区、直辖市和设区的市、自治州的人民政府 / 经政府常务会议或者全体会议决定 |
| 97 | `a96-p0-root-242` | 96 | corrected | high | duty / 部门首长 / 签署命令予以公布 |
| 98 | `a96-p1-root-243` | 96 | corrected | high | duty / 省长、自治区主席、市长或者自治州州长 / 签署命令予以公布 |
| 99 | `a97-p0-root-244` | 97 | corrected | medium | duty / 未标明 / 及时在国务院公报或者部门公报和中国政府法制信息网以及在全国范围内发行的报纸上刊载 |
| 100 | `a97-p1-root-245` | 97 | corrected | medium | duty / 未标明 / 及时在本级人民政府公报和中国政府法制信息网以及在本行政区域范围内发行的报纸上刊载 |

## 八、保护性校验

- 输出 JSONL 共100行，norm_id 与输入100/100一致、顺序一致且无重复。
- 96条 corrected 均含完整 corrected_template 与 corrected_applicability；confirmed_correct/rejected 的修正对象为 null。
- 修正模板ID唯一；所有 corrected_inherited_from 目标均存在于 inventory，且无自继承。
- corrected_quote 全部为 null：原引文100/100精确匹配。
- 仅写入本报告及 [norm-c268.jsonl](<norm-c268.jsonl>)；未修改任何禁区文件。
