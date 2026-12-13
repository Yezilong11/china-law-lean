# external-02 复核结果汇总

- 候选总数：**200**
- 文档分布：civil-code-2020 128，civil-procedure-law-2017 43，civil-procedure-law-2021 29

## 判定分布

| 判定 | 数量 |
|---|---|
| confirmed_issue | 0 |
| ambiguity | 0 |
| model_artifact | 24 |
| not_issue | 1 |
| external_law_dependency | 175 |
| insufficient_evidence | 0 |

## 置信度 / 严重度

| 置信度 | 数量 | | 严重度 | 数量 |
|---|---|---|---|---|
| high | 185 | | blocking | 0 |
| medium | 15 | | major | 0 |
| low | 0 | | minor | 24 |

## 关键分析

本轮候选全部属于 `external_reference`（外部法依赖）规则。复核按下述口径处理：

1. **真正外部法依赖**：文本以「法律规定/法律另有规定/有关法律、行政法规/农村土地承包的法律/土地管理的法律/行政诉讼法/人民调解法/物权法/民法典/道路交通安全法律/国际条约/该国法律」等援引可定位的外部法源，且规范自身不含该具体规则，适用时须结合外部法判断——判 `external_law_dependency`、严重度 `none`。
2. **内部引用误报**：仅以「本法第X条 / 本条 / 本章 / 本编 / 本节」指向同法内部——判 `model_artifact`、`minor`。
3. **归属/口径误报**：条件或例外取自相邻段落而被错误附加于本款；或把废止/施行条款中的法律名称匹配当成外部引用——判 `model_artifact`、`minor`。
4. **普通提及**：仅为「依照法定程序」等原则性依法表述，无可定位外部法条——判 `not_issue`、`none`。

### 需要协调者注意的争议项

- **原则性 vs 外部依赖的边界**：`EXT-0129/0172`（人民法院依照法律规定独立审判）、`EXT-0130/0173`（依照法律规定实行合议等制度）、`EXT-0131/0174`（在法律规定的范围内处分权利）、`EXT-0136/0181`（调解协议不得违反法律规定）属于泛称「依照/违反法律规定」的原则性表述，本报告按“援引法律作为判断依据”判为 `external_law_dependency`（置信度 medium）。若采用更严格的“须指向可定位外部条文”口径，可下调为 `not_issue`。
- **EXT-0057**（依照政府定价/政府指导价履行）：引用语较泛，判 `external_law_dependency`、medium；如强调无同名法源，可视为普通提及。
- **EXT-0106**（外国人在华收养须经其所在国法律审查）：属对外国法的依赖，形式上非中国法源；若审计口径只认可中国法/司法解释，应改标为 `ambiguity` 或单列。
- **同文重复实例**：本批存在同一句被抽成两条规范的情况（如 `EXT-0013/0014`、`EXT-0021/0022`、`EXT-0048/0049`、`EXT-0166/0167/0168` 等，共 23 组），已在对应条目中标注“建议去重”，属抽取层面的 `model_artifact` 提示，不影响各自主判定。
- **跨版本重复**：`civil-procedure-law-2017` 与 `civil-procedure-law-2021` 存在大量对应条文（如 a6/a10/a13、a124/a127、a195/a202 等），系两个不同版本文档，不属规则重复缺陷；若需合并版本，应作为版本管理问题单独处理。

## 逐项结果

| candidate_id | 文档 | 条 | 判定 | 置信度 | 严重度 | 依据摘要 |
|---|---|---|---|---|---|---|
| EXT-0001 | civil-code-2020 | 261 | external_law_dependency | high | none | （五）法律规定的其他事项。 |
| EXT-0002 | civil-code-2020 | 263 | external_law_dependency | high | none | 第二百六十三条　城镇集体所有的不动产和动产，依照法律、行政法规的规定 |
| EXT-0003 | civil-code-2020 | 264 | external_law_dependency | high | none | 第二百六十四条　农村集体经济组织或者村民委员会、村民小组应当依照法律 |
| EXT-0004 | civil-code-2020 | 269 | external_law_dependency | high | none | 第二百六十九条　营利法人对其不动产和动产依照法律、行政法规以及章程享 |
| EXT-0005 | civil-code-2020 | 277 | external_law_dependency | high | none | 业主大会、业主委员会成立的具体条件和程序，依照法律、法规的规定。 |
| EXT-0006 | civil-code-2020 | 277 | model_artifact | high | minor | 地方人民政府有关部门、居民委员会应当对设立业主大会和选举业主委员会给 |
| EXT-0007 | civil-code-2020 | 285 | model_artifact | high | minor | 第二百八十五条　物业服务企业或者其他管理人根据业主的委托，依照本法第 |
| EXT-0008 | civil-code-2020 | 285 | model_artifact | high | minor | 物业服务企业或者其他管理人应当执行政府依法实施的应急处置措施和其他管 |
| EXT-0009 | civil-code-2020 | 286 | external_law_dependency | high | none | 业主大会或者业主委员会，对任意弃置垃圾、排放污染物或者噪声、违反规定 |
| EXT-0010 | civil-code-2020 | 289 | external_law_dependency | high | none | 第二百八十九条　法律、法规对处理相邻关系有规定的，依照其规定； |
| EXT-0011 | civil-code-2020 | 307 | external_law_dependency | high | none | 第三百零七条　因共有的不动产或者动产产生的债权债务，在对外关系上，共 |
| EXT-0012 | civil-code-2020 | 311 | external_law_dependency | high | none | 除法律另有规定外，符合下列情形的，受让人取得该不动产或者动产的所有权 |
| EXT-0013 | civil-code-2020 | 311 | external_law_dependency | high | none | （三）转让的不动产或者动产依照法律规定应当登记的已经登记，不需要登记 |
| EXT-0014 | civil-code-2020 | 311 | external_law_dependency | high | none | （三）转让的不动产或者动产依照法律规定应当登记的已经登记，不需要登记 |
| EXT-0015 | civil-code-2020 | 319 | external_law_dependency | high | none | 法律另有规定的，依照其规定。 |
| EXT-0016 | civil-code-2020 | 322 | external_law_dependency | high | none | 没有约定或者约定不明确的，依照法律规定； |
| EXT-0017 | civil-code-2020 | 324 | external_law_dependency | high | none | 第三百二十四条　国家所有或者国家所有由集体使用以及法律规定属于集体所 |
| EXT-0018 | civil-code-2020 | 325 | external_law_dependency | high | none | 第三百二十五条　国家实行自然资源有偿使用制度，但是法律另有规定的除外 |
| EXT-0019 | civil-code-2020 | 332 | external_law_dependency | high | none | 前款规定的承包期限届满，由土地承包经营权人依照农村土地承包的法律规定 |
| EXT-0020 | civil-code-2020 | 334 | external_law_dependency | high | none | 第三百三十四条　土地承包经营权人依照法律规定，有权将土地承包经营权互 |
| EXT-0021 | civil-code-2020 | 336 | external_law_dependency | high | none | 因自然灾害严重毁损承包地等特殊情形，需要适当调整承包的耕地和草地的， |
| EXT-0022 | civil-code-2020 | 336 | external_law_dependency | high | none | 因自然灾害严重毁损承包地等特殊情形，需要适当调整承包的耕地和草地的， |
| EXT-0023 | civil-code-2020 | 337 | external_law_dependency | high | none | 法律另有规定的，依照其规定。 |
| EXT-0024 | civil-code-2020 | 351 | external_law_dependency | high | none | 第三百五十一条　建设用地使用权人应当依照法律规定以及合同约定支付出让 |
| EXT-0025 | civil-code-2020 | 353 | external_law_dependency | high | none | 第三百五十三条　建设用地使用权人有权将建设用地使用权转让、互换、出资 |
| EXT-0026 | civil-code-2020 | 359 | external_law_dependency | high | none | 续期费用的缴纳或者减免，依照法律、行政法规的规定办理。 |
| EXT-0027 | civil-code-2020 | 359 | external_law_dependency | high | none | 非住宅建设用地使用权期限届满后的续期，依照法律规定办理。 |
| EXT-0028 | civil-code-2020 | 359 | external_law_dependency | high | none | 没有约定或者约定不明确的，依照法律、行政法规的规定办理。 |
| EXT-0029 | civil-code-2020 | 361 | external_law_dependency | high | none | 第三百六十一条　集体所有的土地作为建设用地的，应当依照土地管理的法律 |
| EXT-0030 | civil-code-2020 | 384 | external_law_dependency | high | none | （一）违反法律规定或者合同约定，滥用地役权； |
| EXT-0031 | civil-code-2020 | 386 | external_law_dependency | high | none | 第三百八十六条　担保物权人在债务人不履行到期债务或者发生当事人约定的 |
| EXT-0032 | civil-code-2020 | 387 | external_law_dependency | high | none | 第三百八十七条　债权人在借贷、买卖等民事活动中，为保障实现其债权，需 |
| EXT-0033 | civil-code-2020 | 387 | external_law_dependency | high | none | 第三百八十七条　债权人在借贷、买卖等民事活动中，为保障实现其债权，需 |
| EXT-0034 | civil-code-2020 | 388 | external_law_dependency | high | none | 第三百八十八条　设立担保物权，应当依照本法和其他法律的规定订立担保合 |
| EXT-0035 | civil-code-2020 | 388 | external_law_dependency | high | none | 主债权债务合同无效的，担保合同无效，但是法律另有规定的除外。 |
| EXT-0036 | civil-code-2020 | 393 | external_law_dependency | high | none | （四）法律规定担保物权消灭的其他情形。 |
| EXT-0037 | civil-code-2020 | 399 | external_law_dependency | high | none | （二）宅基地、自留地、自留山等集体所有土地的使用权，但是法律规定可以 |
| EXT-0038 | civil-code-2020 | 407 | external_law_dependency | high | none | 债权转让的，担保该债权的抵押权一并转让，但是法律另有规定或者当事人另 |
| EXT-0039 | civil-code-2020 | 423 | external_law_dependency | high | none | （六）法律规定债权确定的其他情形。 |
| EXT-0040 | civil-code-2020 | 441 | external_law_dependency | high | none | 法律另有规定的，依照其规定。 |
| EXT-0041 | civil-code-2020 | 449 | external_law_dependency | high | none | 第四百四十九条　法律规定或者当事人约定不得留置的动产，不得留置。 |
| EXT-0042 | civil-code-2020 | 449 | external_law_dependency | high | none | 第四百四十九条　法律规定或者当事人约定不得留置的动产，不得留置。 |
| EXT-0043 | civil-code-2020 | 458 | external_law_dependency | high | none | 合同没有约定或者约定不明确的，依照有关法律规定。 |
| EXT-0044 | civil-code-2020 | 464 | external_law_dependency | high | none | 婚姻、收养、监护等有关身份关系的协议，适用有关该身份关系的法律规定； |
| EXT-0045 | civil-code-2020 | 465 | external_law_dependency | high | none | 依法成立的合同，仅对当事人具有法律约束力，但是法律另有规定的除外。 |
| EXT-0046 | civil-code-2020 | 468 | external_law_dependency | high | none | 第四百六十八条　非因合同产生的债权债务关系，适用有关该债权债务关系的 |
| EXT-0047 | civil-code-2020 | 483 | external_law_dependency | high | none | 第四百八十三条　承诺生效时合同成立，但是法律另有规定或者当事人另有约 |
| EXT-0048 | civil-code-2020 | 494 | external_law_dependency | high | none | 第四百九十四条　国家根据抢险救灾、疫情防控或者其他需要下达国家订货任 |
| EXT-0049 | civil-code-2020 | 494 | external_law_dependency | high | none | 第四百九十四条　国家根据抢险救灾、疫情防控或者其他需要下达国家订货任 |
| EXT-0050 | civil-code-2020 | 494 | external_law_dependency | high | none | 依照法律、行政法规的规定负有发出要约义务的当事人，应当及时发出合理的 |
| EXT-0051 | civil-code-2020 | 494 | external_law_dependency | high | none | 依照法律、行政法规的规定负有作出承诺义务的当事人，不得拒绝对方合理的 |
| EXT-0052 | civil-code-2020 | 502 | external_law_dependency | high | none | 第五百零二条　依法成立的合同，自成立时生效，但是法律另有规定或者当事 |
| EXT-0053 | civil-code-2020 | 502 | external_law_dependency | high | none | 依照法律、行政法规的规定，合同应当办理批准等手续的，依照其规定。 |
| EXT-0054 | civil-code-2020 | 502 | external_law_dependency | high | none | 依照法律、行政法规的规定，合同的变更、转让、解除等情形应当办理批准等 |
| EXT-0055 | civil-code-2020 | 505 | model_artifact | high | minor | 第五百零五条　当事人超越经营范围订立的合同的效力，应当依照本法第一编 |
| EXT-0056 | civil-code-2020 | 505 | model_artifact | high | minor | 第五百零五条　当事人超越经营范围订立的合同的效力，应当依照本法第一编 |
| EXT-0057 | civil-code-2020 | 511 | external_law_dependency | medium | none | 依法应当执行政府定价或者政府指导价的，依照规定履行。 |
| EXT-0058 | civil-code-2020 | 514 | external_law_dependency | high | none | 第五百一十四条　以支付金钱为内容的债，除法律另有规定或者当事人另有约 |
| EXT-0059 | civil-code-2020 | 515 | external_law_dependency | high | none | 但是，法律另有规定、当事人另有约定或者另有交易习惯的除外。 |
| EXT-0060 | civil-code-2020 | 518 | external_law_dependency | high | none | 连带债权或者连带债务，由法律规定或者当事人约定。 |
| EXT-0061 | civil-code-2020 | 522 | external_law_dependency | high | none | 法律规定或者当事人约定第三人可以直接请求债务人向其履行债务，第三人未 |
| EXT-0062 | civil-code-2020 | 522 | external_law_dependency | high | none | 法律规定或者当事人约定第三人可以直接请求债务人向其履行债务，第三人未 |
| EXT-0063 | civil-code-2020 | 524 | external_law_dependency | high | none | 但是，根据债务性质、按照当事人约定或者依照法律规定只能由债务人履行的 |
| EXT-0064 | civil-code-2020 | 534 | external_law_dependency | high | none | 第五百三十四条　对当事人利用合同实施危害国家利益、社会公共利益行为的 |
| EXT-0065 | civil-code-2020 | 537 | external_law_dependency | high | none | 债务人对相对人的债权或者与该债权有关的从权利被采取保全、执行措施，或 |
| EXT-0066 | civil-code-2020 | 545 | external_law_dependency | high | none | （三）依照法律规定不得转让。 |
| EXT-0067 | civil-code-2020 | 557 | external_law_dependency | high | none | （六）法律规定或者当事人约定终止的其他情形。 |
| EXT-0068 | civil-code-2020 | 559 | external_law_dependency | high | none | 第五百五十九条　债权债务终止时，债权的从权利同时消灭，但是法律另有规 |
| EXT-0069 | civil-code-2020 | 563 | external_law_dependency | high | none | （五）法律规定的其他情形。 |
| EXT-0070 | civil-code-2020 | 564 | external_law_dependency | high | none | 第五百六十四条　法律规定或者当事人约定解除权行使期限，期限届满当事人 |
| EXT-0071 | civil-code-2020 | 564 | external_law_dependency | high | none | 法律没有规定或者当事人没有约定解除权行使期限，自解除权人知道或者应当 |
| EXT-0072 | civil-code-2020 | 568 | external_law_dependency | high | none | 但是，根据债务性质、按照当事人约定或者依照法律规定不得抵销的除外。 |
| EXT-0073 | civil-code-2020 | 570 | external_law_dependency | high | none | （四）法律规定的其他情形。 |
| EXT-0074 | civil-code-2020 | 590 | external_law_dependency | high | none | 第五百九十条　当事人一方因不可抗力不能履行合同的，根据不可抗力的影响 |
| EXT-0075 | civil-code-2020 | 590 | external_law_dependency | high | none | 第五百九十条　当事人一方因不可抗力不能履行合同的，根据不可抗力的影响 |
| EXT-0076 | civil-code-2020 | 593 | external_law_dependency | high | none | 当事人一方和第三人之间的纠纷，依照法律规定或者按照约定处理。 |
| EXT-0077 | civil-code-2020 | 597 | external_law_dependency | high | none | 法律、行政法规禁止或者限制转让的标的物，依照其规定。 |
| EXT-0078 | civil-code-2020 | 600 | external_law_dependency | high | none | 第六百条　出卖具有知识产权的标的物的，除法律另有规定或者当事人另有约 |
| EXT-0079 | civil-code-2020 | 604 | external_law_dependency | high | none | 第六百零四条　标的物毁损、灭失的风险，在标的物交付之前由出卖人承担， |
| EXT-0080 | civil-code-2020 | 612 | external_law_dependency | high | none | 第六百一十二条　出卖人就交付的标的物，负有保证第三人对该标的物不享有 |
| EXT-0081 | civil-code-2020 | 625 | external_law_dependency | high | none | 第六百二十五条　依照法律、行政法规的规定或者按照当事人的约定，标的物 |
| EXT-0082 | civil-code-2020 | 644 | external_law_dependency | high | none | 第六百四十四条　招标投标买卖的当事人的权利和义务以及招标投标程序等， |
| EXT-0083 | civil-code-2020 | 645 | external_law_dependency | high | none | 第六百四十五条　拍卖的当事人的权利和义务以及拍卖程序等，依照有关法律 |
| EXT-0084 | civil-code-2020 | 646 | external_law_dependency | high | none | 第六百四十六条　法律对其他有偿合同有规定的，依照其规定； |
| EXT-0085 | civil-code-2020 | 682 | external_law_dependency | high | none | 主债权债务合同无效的，保证合同无效，但是法律另有规定的除外。 |
| EXT-0086 | civil-code-2020 | 706 | external_law_dependency | high | none | 第七百零六条　当事人未依照法律、行政法规规定办理租赁合同登记备案手续 |
| EXT-0087 | civil-code-2020 | 738 | external_law_dependency | high | none | 第七百三十八条　依照法律、行政法规的规定，对于租赁物的经营使用应当取 |
| EXT-0088 | civil-code-2020 | 751 | external_law_dependency | high | none | 第七百五十一条　承租人占有租赁物期间，租赁物毁损、灭失的，出租人有权 |
| EXT-0089 | civil-code-2020 | 790 | external_law_dependency | high | none | 第七百九十条　建设工程的招标投标活动，应当依照有关法律的规定公开、公 |
| EXT-0090 | civil-code-2020 | 796 | external_law_dependency | high | none | 发包人与监理人的权利和义务以及法律责任，应当依照本编委托合同以及其他 |
| EXT-0091 | civil-code-2020 | 833 | external_law_dependency | high | none | 法律、行政法规对赔偿额的计算方法和赔偿限额另有规定的，依照其规定。 |
| EXT-0092 | civil-code-2020 | 835 | external_law_dependency | high | none | 法律另有规定的，依照其规定。 |
| EXT-0093 | civil-code-2020 | 842 | external_law_dependency | high | none | 第八百四十二条　货物的毁损、灭失发生于多式联运的某一运输区段的，多式 |
| EXT-0094 | civil-code-2020 | 859 | external_law_dependency | high | none | 第八百五十九条　委托开发完成的发明创造，除法律另有规定或者当事人另有 |
| EXT-0095 | civil-code-2020 | 877 | external_law_dependency | high | none | 第八百七十七条　法律、行政法规对技术进出口合同或者专利、专利申请合同 |
| EXT-0096 | civil-code-2020 | 887 | external_law_dependency | high | none | 第八百八十七条　法律、行政法规对技术中介合同、技术培训合同另有规定的 |
| EXT-0097 | civil-code-2020 | 946 | not_issue | high | none | 第九百四十六条　业主依照法定程序共同决定解聘物业服务人的，可以解除物 |
| EXT-0098 | civil-code-2020 | 993 | external_law_dependency | high | none | 第九百九十三条　民事主体可以将自己的姓名、名称、肖像等许可他人使用， |
| EXT-0099 | civil-code-2020 | 993 | external_law_dependency | high | none | 第九百九十三条　民事主体可以将自己的姓名、名称、肖像等许可他人使用， |
| EXT-0100 | civil-code-2020 | 995 | external_law_dependency | high | none | 第九百九十五条　人格权受到侵害的，受害人有权依照本法和其他法律的规定 |
| EXT-0101 | civil-code-2020 | 1016 | external_law_dependency | high | none | 第一千零一十六条　自然人决定、变更姓名，或者法人、非法人组织决定、变 |
| EXT-0102 | civil-code-2020 | 1019 | external_law_dependency | high | none | 未经肖像权人同意，不得制作、使用、公开肖像权人的肖像，但是法律另有规 |
| EXT-0103 | civil-code-2020 | 1033 | external_law_dependency | high | none | 第一千零三十三条　除法律另有规定或者权利人明确同意外，任何组织或者个 |
| EXT-0104 | civil-code-2020 | 1035 | external_law_dependency | high | none | （一）征得该自然人或者其监护人同意，但是法律、行政法规另有规定的除外 |
| EXT-0105 | civil-code-2020 | 1096 | model_artifact | high | minor | 有抚养义务的人不同意送养、监护人不愿意继续履行监护职责的，应当依照本 |
| EXT-0106 | civil-code-2020 | 1109 | external_law_dependency | high | none | 外国人在中华人民共和国收养子女，应当经其所在国主管机关依照该国法律审 |
| EXT-0107 | civil-code-2020 | 1109 | external_law_dependency | high | none | 前款规定的证明材料应当经收养人所在国外交机关或者外交机关授权的机构认 |
| EXT-0108 | civil-code-2020 | 1122 | external_law_dependency | high | none | 依照法律规定或者根据其性质不得继承的遗产，不得继承。 |
| EXT-0109 | civil-code-2020 | 1122 | external_law_dependency | high | none | 依照法律规定或者根据其性质不得继承的遗产，不得继承。 |
| EXT-0110 | civil-code-2020 | 1133 | model_artifact | high | minor | 第一千一百三十三条　自然人可以依照本法规定立遗嘱处分个人财产，并可以 |
| EXT-0111 | civil-code-2020 | 1133 | model_artifact | high | minor | 第一千一百三十三条　自然人可以依照本法规定立遗嘱处分个人财产，并可以 |
| EXT-0112 | civil-code-2020 | 1147 | external_law_dependency | high | none | （五）按照遗嘱或者依照法律规定分割遗产； |
| EXT-0113 | civil-code-2020 | 1149 | external_law_dependency | high | none | 第一千一百四十九条　遗产管理人可以依照法律规定或者按照约定获得报酬。 |
| EXT-0114 | civil-code-2020 | 1165 | external_law_dependency | high | none | 依照法律规定推定行为人有过错，其不能证明自己没有过错的，应当承担侵权 |
| EXT-0115 | civil-code-2020 | 1166 | external_law_dependency | high | none | 第一千一百六十六条　行为人造成他人民事权益损害，不论行为人有无过错， |
| EXT-0116 | civil-code-2020 | 1178 | external_law_dependency | high | none | 第一千一百七十八条　本法和其他法律对不承担责任或者减轻责任的情形另有 |
| EXT-0117 | civil-code-2020 | 1186 | external_law_dependency | high | none | 第一千一百八十六条　受害人和行为人对损害的发生都没有过错的，依照法律 |
| EXT-0118 | civil-code-2020 | 1194 | external_law_dependency | high | none | 法律另有规定的，依照其规定。 |
| EXT-0119 | civil-code-2020 | 1195 | external_law_dependency | high | none | 法律另有规定的，依照其规定。 |
| EXT-0120 | civil-code-2020 | 1208 | external_law_dependency | high | none | 第一千二百零八条　机动车发生交通事故造成损害的，依照道路交通安全法律 |
| EXT-0121 | civil-code-2020 | 1212 | model_artifact | high | minor | 机动车所有人、管理人对损害的发生有过错的，承担相应的赔偿责任，但是本 |
| EXT-0122 | civil-code-2020 | 1230 | external_law_dependency | high | none | 第一千二百三十条　因污染环境、破坏生态发生纠纷，行为人应当就法律规定 |
| EXT-0123 | civil-code-2020 | 1232 | external_law_dependency | high | none | 第一千二百三十二条　侵权人违反法律规定故意污染环境、破坏生态造成严重 |
| EXT-0124 | civil-code-2020 | 1234 | external_law_dependency | high | none | 第一千二百三十四条　违反国家规定造成生态环境损害，生态环境能够修复的 |
| EXT-0125 | civil-code-2020 | 1234 | external_law_dependency | high | none | 侵权人在期限内未修复的，国家规定的机关或者法律规定的组织可以自行或者 |
| EXT-0126 | civil-code-2020 | 1235 | external_law_dependency | high | none | 第一千二百三十五条　违反国家规定造成生态环境损害的，国家规定的机关或 |
| EXT-0127 | civil-code-2020 | 1244 | external_law_dependency | high | none | 第一千二百四十四条　承担高度危险责任，法律规定赔偿限额的，依照其规定 |
| EXT-0128 | civil-code-2020 | 1260 | model_artifact | high | minor | 《中华人民共和国婚姻法》、《中华人民共和国继承法》、《中华人民共和国 |
| EXT-0129 | civil-procedure-law-2017 | 6 | external_law_dependency | medium | none | 人民法院依照法律规定对民事案件独立进行审判，不受行政机关、社会团体和 |
| EXT-0130 | civil-procedure-law-2017 | 10 | external_law_dependency | medium | none | 第十条　人民法院审理民事案件，依照法律规定实行合议、回避、公开审判和 |
| EXT-0131 | civil-procedure-law-2017 | 13 | external_law_dependency | medium | none | 当事人有权在法律规定的范围内处分自己的民事权利和诉讼权利。 |
| EXT-0132 | civil-procedure-law-2017 | 17 | model_artifact | high | minor | 第十七条　基层人民法院管辖第一审民事案件，但本法另有规定的除外。 |
| EXT-0133 | civil-procedure-law-2017 | 36 | model_artifact | medium | minor | 受移送的人民法院认为受移送的案件依照规定不属于本院管辖的，应当报请上 |
| EXT-0134 | civil-procedure-law-2017 | 36 | model_artifact | medium | minor | 受移送的人民法院认为受移送的案件依照规定不属于本院管辖的，应当报请上 |
| EXT-0135 | civil-procedure-law-2017 | 55 | external_law_dependency | high | none | 第五十五条　对污染环境、侵害众多消费者合法权益等损害社会公共利益的行 |
| EXT-0136 | civil-procedure-law-2017 | 96 | external_law_dependency | medium | none | 调解协议的内容不得违反法律规定。 |
| EXT-0137 | civil-procedure-law-2017 | 103 | external_law_dependency | high | none | 第一百零三条　财产保全采取查封、扣押、冻结或者法律规定的其他方法。 |
| EXT-0138 | civil-procedure-law-2017 | 123 | external_law_dependency | high | none | 第一百二十三条　人民法院应当保障当事人依照法律规定享有的起诉权利。 |
| EXT-0139 | civil-procedure-law-2017 | 124 | external_law_dependency | high | none | （一）依照行政诉讼法的规定，属于行政诉讼受案范围的，告知原告提起行政 |
| EXT-0140 | civil-procedure-law-2017 | 124 | external_law_dependency | high | none | （二）依照法律规定，双方当事人达成书面仲裁协议申请仲裁、不得向人民法 |
| EXT-0141 | civil-procedure-law-2017 | 124 | external_law_dependency | high | none | （三）依照法律规定，应当由其他机关处理的争议，告知原告向有关机关申请 |
| EXT-0142 | civil-procedure-law-2017 | 124 | external_law_dependency | high | none | （六）依照法律规定，在一定期限内不得起诉的案件，在不得起诉的期限内起 |
| EXT-0143 | civil-procedure-law-2017 | 124 | external_law_dependency | high | none | （六）依照法律规定，在一定期限内不得起诉的案件，在不得起诉的期限内起 |
| EXT-0144 | civil-procedure-law-2017 | 134 | external_law_dependency | high | none | 第一百三十四条　人民法院审理民事案件，除涉及国家秘密、个人隐私或者法 |
| EXT-0145 | civil-procedure-law-2017 | 174 | model_artifact | high | minor | 第一百七十四条　第二审人民法院审理上诉案件，除依照本章规定外，适用第 |
| EXT-0146 | civil-procedure-law-2017 | 179 | model_artifact | high | minor | 第一百七十九条　人民法院在依照本章程序审理案件的过程中，发现本案属于 |
| EXT-0147 | civil-procedure-law-2017 | 179 | model_artifact | high | minor | 第一百七十九条　人民法院在依照本章程序审理案件的过程中，发现本案属于 |
| EXT-0148 | civil-procedure-law-2017 | 194 | external_law_dependency | high | none | 第一百九十四条　申请司法确认调解协议，由双方当事人依照人民调解法等法 |
| EXT-0149 | civil-procedure-law-2017 | 195 | external_law_dependency | high | none | 第一百九十五条　人民法院受理申请后，经审查，符合法律规定的，裁定调解 |
| EXT-0150 | civil-procedure-law-2017 | 195 | external_law_dependency | high | none | 不符合法律规定的，裁定驳回申请，当事人可以通过调解方式变更原调解协议 |
| EXT-0151 | civil-procedure-law-2017 | 195 | external_law_dependency | high | none | 不符合法律规定的，裁定驳回申请，当事人可以通过调解方式变更原调解协议 |
| EXT-0152 | civil-procedure-law-2017 | 196 | external_law_dependency | high | none | 第一百九十六条　申请实现担保物权，由担保物权人以及其他有权请求实现担 |
| EXT-0153 | civil-procedure-law-2017 | 197 | external_law_dependency | high | none | 第一百九十七条　人民法院受理申请后，经审查，符合法律规定的，裁定拍卖 |
| EXT-0154 | civil-procedure-law-2017 | 197 | external_law_dependency | high | none | 不符合法律规定的，裁定驳回申请，当事人可以向人民法院提起诉讼。 |
| EXT-0155 | civil-procedure-law-2017 | 200 | external_law_dependency | high | none | （九）违反法律规定，剥夺当事人辩论权利的； |
| EXT-0156 | civil-procedure-law-2017 | 204 | model_artifact | high | minor | 因当事人申请裁定再审的案件由中级人民法院以上的人民法院审理，但当事人 |
| EXT-0157 | civil-procedure-law-2017 | 218 | external_law_dependency | high | none | 依照法律规定可以申请公示催告的其他事项，适用本章规定。 |
| EXT-0158 | civil-procedure-law-2017 | 224 | external_law_dependency | high | none | 法律规定由人民法院执行的其他法律文书，由被执行人住所地或者被执行的财 |
| EXT-0159 | civil-procedure-law-2017 | 225 | external_law_dependency | high | none | 第二百二十五条　当事人、利害关系人认为执行行为违反法律规定的，可以向 |
| EXT-0160 | civil-procedure-law-2017 | 255 | external_law_dependency | high | none | 第二百五十五条　被执行人不履行法律文书确定的义务的，人民法院可以对其 |
| EXT-0161 | civil-procedure-law-2017 | 261 | external_law_dependency | high | none | 第二百六十一条　对享有外交特权与豁免的外国人、外国组织或者国际组织提 |
| EXT-0162 | civil-procedure-law-2017 | 277 | external_law_dependency | high | none | 第二百七十七条　请求和提供司法协助，应当依照中华人民共和国缔结或者参 |
| EXT-0163 | civil-procedure-law-2017 | 279 | external_law_dependency | high | none | 第二百七十九条　人民法院提供司法协助，依照中华人民共和国法律规定的程 |
| EXT-0164 | civil-procedure-law-2017 | 280 | external_law_dependency | high | none | 第二百八十条　人民法院作出的发生法律效力的判决、裁定，如果被执行人或 |
| EXT-0165 | civil-procedure-law-2017 | 280 | external_law_dependency | high | none | 第二百八十条　人民法院作出的发生法律效力的判决、裁定，如果被执行人或 |
| EXT-0166 | civil-procedure-law-2017 | 281 | external_law_dependency | high | none | 第二百八十一条　外国法院作出的发生法律效力的判决、裁定，需要中华人民 |
| EXT-0167 | civil-procedure-law-2017 | 281 | external_law_dependency | high | none | 第二百八十一条　外国法院作出的发生法律效力的判决、裁定，需要中华人民 |
| EXT-0168 | civil-procedure-law-2017 | 281 | external_law_dependency | high | none | 第二百八十一条　外国法院作出的发生法律效力的判决、裁定，需要中华人民 |
| EXT-0169 | civil-procedure-law-2017 | 282 | external_law_dependency | high | none | 第二百八十二条　人民法院对申请或者请求承认和执行的外国法院作出的发生 |
| EXT-0170 | civil-procedure-law-2017 | 283 | external_law_dependency | high | none | 第二百八十三条　国外仲裁机构的裁决，需要中华人民共和国人民法院承认和 |
| EXT-0171 | civil-procedure-law-2017 | 284 | model_artifact | high | minor | 第二百八十四条　本法自公布之日起施行，《中华人民共和国民事诉讼法（试 |
| EXT-0172 | civil-procedure-law-2021 | 6 | external_law_dependency | medium | none | 人民法院依照法律规定对民事案件独立进行审判，不受行政机关、社会团体和 |
| EXT-0173 | civil-procedure-law-2021 | 10 | external_law_dependency | medium | none | 第十条　人民法院审理民事案件，依照法律规定实行合议、回避、公开审判和 |
| EXT-0174 | civil-procedure-law-2021 | 13 | external_law_dependency | medium | none | 当事人有权在法律规定的范围内处分自己的民事权利和诉讼权利。 |
| EXT-0175 | civil-procedure-law-2021 | 18 | model_artifact | high | minor | 第十八条　基层人民法院管辖第一审民事案件，但本法另有规定的除外。 |
| EXT-0176 | civil-procedure-law-2021 | 37 | model_artifact | medium | minor | 受移送的人民法院认为受移送的案件依照规定不属于本院管辖的，应当报请上 |
| EXT-0177 | civil-procedure-law-2021 | 37 | model_artifact | medium | minor | 受移送的人民法院认为受移送的案件依照规定不属于本院管辖的，应当报请上 |
| EXT-0178 | civil-procedure-law-2021 | 42 | external_law_dependency | high | none | （五）法律规定应当组成合议庭审理的案件； |
| EXT-0179 | civil-procedure-law-2021 | 43 | external_law_dependency | medium | none | 当事人认为案件由审判员一人独任审理违反法律规定的，可以向人民法院提出 |
| EXT-0180 | civil-procedure-law-2021 | 58 | external_law_dependency | high | none | 第五十八条　对污染环境、侵害众多消费者合法权益等损害社会公共利益的行 |
| EXT-0181 | civil-procedure-law-2021 | 99 | external_law_dependency | medium | none | 调解协议的内容不得违反法律规定。 |
| EXT-0182 | civil-procedure-law-2021 | 106 | external_law_dependency | high | none | 第一百零六条　财产保全采取查封、扣押、冻结或者法律规定的其他方法。 |
| EXT-0183 | civil-procedure-law-2021 | 126 | external_law_dependency | high | none | 第一百二十六条　人民法院应当保障当事人依照法律规定享有的起诉权利。 |
| EXT-0184 | civil-procedure-law-2021 | 127 | external_law_dependency | high | none | （一）依照行政诉讼法的规定，属于行政诉讼受案范围的，告知原告提起行政 |
| EXT-0185 | civil-procedure-law-2021 | 127 | external_law_dependency | high | none | （二）依照法律规定，双方当事人达成书面仲裁协议申请仲裁、不得向人民法 |
| EXT-0186 | civil-procedure-law-2021 | 127 | external_law_dependency | high | none | （三）依照法律规定，应当由其他机关处理的争议，告知原告向有关机关申请 |
| EXT-0187 | civil-procedure-law-2021 | 127 | external_law_dependency | high | none | （六）依照法律规定，在一定期限内不得起诉的案件，在不得起诉的期限内起 |
| EXT-0188 | civil-procedure-law-2021 | 127 | external_law_dependency | high | none | （六）依照法律规定，在一定期限内不得起诉的案件，在不得起诉的期限内起 |
| EXT-0189 | civil-procedure-law-2021 | 137 | external_law_dependency | high | none | 第一百三十七条　人民法院审理民事案件，除涉及国家秘密、个人隐私或者法 |
| EXT-0190 | civil-procedure-law-2021 | 169 | external_law_dependency | medium | none | 当事人认为案件适用小额诉讼的程序审理违反法律规定的，可以向人民法院提 |
| EXT-0191 | civil-procedure-law-2021 | 181 | model_artifact | high | minor | 第一百八十一条　第二审人民法院审理上诉案件，除依照本章规定外，适用第 |
| EXT-0192 | civil-procedure-law-2021 | 186 | model_artifact | high | minor | 第一百八十六条　人民法院在依照本章程序审理案件的过程中，发现本案属于 |
| EXT-0193 | civil-procedure-law-2021 | 186 | model_artifact | high | minor | 第一百八十六条　人民法院在依照本章程序审理案件的过程中，发现本案属于 |
| EXT-0194 | civil-procedure-law-2021 | 202 | external_law_dependency | high | none | 第二百零二条　人民法院受理申请后，经审查，符合法律规定的，裁定调解协 |
| EXT-0195 | civil-procedure-law-2021 | 202 | external_law_dependency | high | none | 不符合法律规定的，裁定驳回申请，当事人可以通过调解方式变更原调解协议 |
| EXT-0196 | civil-procedure-law-2021 | 202 | external_law_dependency | high | none | 不符合法律规定的，裁定驳回申请，当事人可以通过调解方式变更原调解协议 |
| EXT-0197 | civil-procedure-law-2021 | 203 | external_law_dependency | high | none | 第二百零三条　申请实现担保物权，由担保物权人以及其他有权请求实现担保 |
| EXT-0198 | civil-procedure-law-2021 | 204 | external_law_dependency | high | none | 第二百零四条　人民法院受理申请后，经审查，符合法律规定的，裁定拍卖、 |
| EXT-0199 | civil-procedure-law-2021 | 204 | external_law_dependency | high | none | 不符合法律规定的，裁定驳回申请，当事人可以向人民法院提起诉讼。 |
| EXT-0200 | civil-procedure-law-2021 | 207 | external_law_dependency | high | none | （九）违反法律规定，剥夺当事人辩论权利的； |
