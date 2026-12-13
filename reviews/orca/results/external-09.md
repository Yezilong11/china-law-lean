# external-09 复核结果

本批候选 200 项，全部为 `external_reference`（外部法引用）候选，覆盖 14 部法规/法律。逐项核对原文、条文上下文与引用对象后判定如下。

## 判定分布

| 判定 | 数量 |
|---|---:|
| external_law_dependency | 26 |
| model_artifact | 151 |
| not_issue | 23 |

| 严重度 | 数量 |
|---|---:|
| minor | 154 |
| none | 46 |

## 关键分析

### 1. 真实的内部条文引用被误报（model_artifact）

`依照本办法第…条`、`本法`、`所附《资源税税目税率表》`等均指向文书自身，按 RUBRIC“内部引用误报”不计入外部法依赖。
典型：EXT-0014（本办法第二十六条）、EXT-0036—EXT-0038（本法及税目税率表）、EXT-0178/0179（本办法第六条）、EXT-0183/0185（本办法第七至九条）。

### 2. 证书/文书名称触发书名号匹配（model_artifact，本批最主要误报源）

`《爆破作业人员许可证》`、`《污染事故报告书》`、`《许可证》`、`《技术等级证书》`等是法规自身设定的证件、报表名称，不是法律文件。
本批 0001—0010、0031、0033、0173—0185、0191、0192、0194—0200 共 33 项属此类，系匹配器把书名号一律当作法律名称所致，应修正触发规则。

### 3. 附表被逐格抽成“规范”（model_artifact，113 项）

EXT-0050—EXT-0162 全部落在《资源税法》第 17 条所附《资源税税目税率表》内，内容是“税目／征税对象／税率”表头与单元格（如“原油”“原矿或者选矿”“6%”）。
它们既不是规范，也不含外部法引用，是表格结构文本被误当作正文规范；建议在抽取阶段识别并排除附表区域，否则会系统性虚增规范数。

### 4. 真实外部法依赖（26 项）

包括：制定依据（宪法、海洋环境保护法、药品管理法、公民出境入境管理法等）；构成要件转致（出境入境管理法第 8 条情形）；
责任转致（刑法各罪名、税收征收管理法、环境保护法、取缔办法）；技术标准依赖（中国药典/炮制规范、工人技术等级标准/岗位规范）。
此类为语义层的正常外部依赖，应登记并补注条项，不应作为错误处理。

### 5. 需协调者注意的失效/瑕疵引用（3 项，minor）

- **EXT-0022**（价格管理条例第 34 条）：援引《治安管理处罚条例》，该条例已于 2006 年被《治安管理处罚法》废止取代，属失效引用。
- **EXT-0028**（行政区域边界争议处理条例第 14 条）：援引《国务院关于行政区管理的规定》，名称疑脱“划”字；且该 1985 年规定已被 2019 年《行政区划管理条例》第 27 条废止。
- **EXT-0034**（高等教育自学考试暂行条例第 26 条）：援引《学位条例》，该条例自 2025 年 1 月 1 日起由《学位法》取代。
三项引用法规在上游数据中仍标为“有效”，建议在法规时效层面单独核查，而非仅按语义层处理。

### 6. 不成立（23 项）

主要是废止条款（0011、0021、0023、0026、0029、0035、0049）、概括性“依法/国家有关规定”（0019、0020、0164、0188、0200 类）、
以及资源税法的实体税率规则（0039—0043、0045、0047、0048）与救济程序一般表述（0186、0187）。按 RUBRIC“普通提及”口径不构成具体外部依赖。

## 逐项汇总

| 候选 | 判定 | 置信 | 严重度 | 依据摘要 |
|---|---|---|---|---|
| EXT-0001 | model_artifact | high | minor | 《民用爆炸物品安全管理条例》第33条：爆破作业人员应当经设区的市级人民政府公安机关考核合格，取得《爆破作业人员许可证》后，方… |
| EXT-0002 | model_artifact | high | minor | 《民用爆炸物品安全管理条例》第35条：第三十五条　在城市、风景名胜区和重要工程设施附近实施爆破作业的，应当向爆破作业所在地设… |
| EXT-0003 | model_artifact | high | minor | 《民用爆炸物品安全管理条例》第45条：情节严重的，吊销《民用爆炸物品生产许可证》或者《民用爆炸物品销售许可证》： |
| EXT-0004 | model_artifact | high | minor | 《民用爆炸物品安全管理条例》第45条：(六)向没有《民用爆炸物品生产许可证》、《民用爆炸物品销售许可证》、《民用爆炸物品购买… |
| EXT-0005 | model_artifact | high | minor | 《民用爆炸物品安全管理条例》第46条：(七)未按照规定将《民用爆炸物品运输许可证》交回发证机关核销的。 |
| EXT-0006 | model_artifact | high | minor | 《民用爆炸物品安全管理条例》第47条：(二)未携带《民用爆炸物品运输许可证》的； |
| EXT-0007 | model_artifact | high | minor | 《民用爆炸物品安全管理条例》第48条：情节严重的，吊销《爆破作业单位许可证》： |
| EXT-0008 | model_artifact | high | minor | 《民用爆炸物品安全管理条例》第48条：爆破作业人员违反国家有关标准和规范的规定实施爆破作业的，由公安机关责令限期改正，情节严… |
| EXT-0009 | model_artifact | high | minor | 《民用爆炸物品安全管理条例》第54条：第五十四条　《民用爆炸物品生产许可证》、《民用爆炸物品销售许可证》，由国务院民用爆炸物… |
| EXT-0010 | model_artifact | high | minor | 《民用爆炸物品安全管理条例》第54条：《民用爆炸物品购买许可证》、《民用爆炸物品运输许可证》、《爆破作业单位许可证》、《爆破… |
| EXT-0011 | not_issue | high | none | 《民用爆炸物品安全管理条例》第55条：1984年1月6日国务院发布的《中华人民共和国民用爆炸物品管理条例》同时废止。 |
| EXT-0012 | external_law_dependency | high | none | 《中国公民因私事往来香港地区或者澳门地区的暂行管理办法》第1条：第一条　根据《中华人民共和国公民出境入境管理法》第十七条的规… |
| EXT-0013 | external_law_dependency | high | none | 《中国公民因私事往来香港地区或者澳门地区的暂行管理办法》第13条：(一)属于《中华人民共和国公民出境入境管理法》第八条规定情… |
| EXT-0014 | model_artifact | high | minor | 《中国公民因私事往来香港地区或者澳门地区的暂行管理办法》第20条：具有前款第二项规定的情形的，并可依照本办法第二十六条的规定… |
| EXT-0015 | external_law_dependency | high | none | 《中国公民因私事往来香港地区或者澳门地区的暂行管理办法》第27条：情节严重，构成犯罪的，依照《中华人民共和国刑法》的有关条款… |
| EXT-0016 | external_law_dependency | high | none | 《中国公民因私事往来香港地区或者澳门地区的暂行管理办法》第28条：情节严重，构成犯罪的，依照《中华人民共和国刑法》的有关条款… |
| EXT-0017 | external_law_dependency | high | none | 《中国公民因私事往来香港地区或者澳门地区的暂行管理办法》第29条：情节严重，构成犯罪的，依照《中华人民共和国刑法》的有关条款… |
| EXT-0018 | external_law_dependency | high | none | 《行政区划管理条例》第1条：第一条　为了加强行政区划的管理，根据《中华人民共和国宪法》和《中华人民共和国地方各级人民代表大会… |
| EXT-0019 | not_issue | high | none | 《行政区划管理条例》第10条：第十条　依照法律、国家有关规定设立的地方人民政府的派出机关的撤销、更名、驻地迁移、管辖范围的确… |
| EXT-0020 | not_issue | high | none | 《行政区划管理条例》第16条：第十六条　行政区划变更后，应当依照法律、行政法规和国家有关规定勘定行政区域界线，并更新行政区划… |
| EXT-0021 | not_issue | high | none | 《行政区划管理条例》第27条：1985年1月15日国务院发布的《国务院关于行政区划管理的规定》同时废止。 |
| EXT-0022 | external_law_dependency | high | minor | 《中华人民共和国价格管理条例》第34条：第三十四条　拒绝、阻碍物价检查人员依法执行职务的，由公安机关依照《中华人民共和国治安… |
| EXT-0023 | not_issue | high | none | 《中华人民共和国价格管理条例》第39条：第三十九条　本条例自发布之日起施行，1982年7月7日国务院发布的《物价管理暂行条例… |
| EXT-0024 | external_law_dependency | high | none | 《医疗用毒性药品管理办法》第1条：第一条　为加强医疗用毒性药品的管理，防止中毒或死亡事故的发生，根据《中华人民共和国药品管理… |
| EXT-0025 | external_law_dependency | medium | none | 《医疗用毒性药品管理办法》第7条：第七条　凡加工炮制毒性中药，必须按照《中华人民共和国药典》或者省、自治区、直辖市卫生行政部… |
| EXT-0026 | not_issue | high | none | 《医疗用毒性药品管理办法》第14条：1964年4月20日卫生部、商业部、化工部发布的《管理毒药、限制性剧药暂行规定》，196… |
| EXT-0027 | external_law_dependency | high | none | 《扫除文盲工作条例》第1条：第一条　为了提高中华民族的文化素质，促进社会主义物质文明和精神文明建设，根据《中华人民共和国宪法… |
| EXT-0028 | external_law_dependency | medium | minor | 《行政区域边界争议处理条例》第14条：争议双方人民政府达成的边界协议，或者上级人民政府解决边界争议的决定，凡涉及自然村隶属关… |
| EXT-0029 | not_issue | high | none | 《行政区域边界争议处理条例》第22条：1981年5月30日国务院发布的《行政区域边界争议处理办法》同时废止。 |
| EXT-0030 | external_law_dependency | high | none | 《防止拆船污染环境管理条例》第4条：国家海洋管理部门和重要江河的水资源保护机构，依据《中华人民共和国海洋环境保护法》和《中华… |
| EXT-0031 | model_artifact | high | minor | 《防止拆船污染环境管理条例》第15条：污染损害事故发生后，拆船单位必须向监督拆船污染的主管部门提交《污染事故报告书》，报告污… |
| EXT-0032 | external_law_dependency | high | none | 《防止拆船污染环境管理条例》第17条：拆船厂未依法进行环境影响评价擅自开工建设的，依照《中华人民共和国环境保护法》的规定处罚… |
| EXT-0033 | model_artifact | high | minor | 《防止拆船污染环境管理条例》第24条：第二十四条　凡直接遭受拆船污染损害，要求赔偿损失的单位和个人，应当提交《污染索赔报告书… |
| EXT-0034 | external_law_dependency | high | minor | 《高等教育自学考试暂行条例》第26条：第二十六条　符合相应学位条件的高等教育自学考试本科毕业人员，由有学位授予权的主考学校依… |
| EXT-0035 | not_issue | high | none | 《高等教育自学考试暂行条例》第42条：1981年1月13日《国务院批转教育部关于高等教育自学考试试行办法的报告》和1983年… |
| EXT-0036 | model_artifact | high | minor | 《中华人民共和国资源税法》第1条：第一条　在中华人民共和国领域和中华人民共和国管辖的其他海域开发应税资源的单位和个人，为资源… |
| EXT-0037 | model_artifact | high | minor | 《中华人民共和国资源税法》第1条：应税资源的具体范围，由本法所附《资源税税目税率表》（以下称《税目税率表》）确定。 |
| EXT-0038 | model_artifact | high | minor | 《中华人民共和国资源税法》第2条：第二条　资源税的税目、税率，依照《税目税率表》执行。 |
| EXT-0039 | not_issue | high | none | 《中华人民共和国资源税法》第2条：《税目税率表》中规定实行幅度税率的，其具体适用税率由省、自治区、直辖市人民政府统筹考虑该应… |
| EXT-0040 | not_issue | high | none | 《中华人民共和国资源税法》第2条：《税目税率表》中规定征税对象为原矿或者选矿的，应当分别确定具体适用税率。 |
| EXT-0041 | not_issue | high | none | 《中华人民共和国资源税法》第3条：第三条　资源税按照《税目税率表》实行从价计征或者从量计征。 |
| EXT-0042 | not_issue | high | none | 《中华人民共和国资源税法》第3条：《税目税率表》中规定可以选择实行从价计征或者从量计征的，具体计征方式由省、自治区、直辖市人… |
| EXT-0043 | not_issue | high | none | 《中华人民共和国资源税法》第5条：第五条　纳税人开采或者生产应税产品自用的，应当依照本法规定缴纳资源税； |
| EXT-0044 | external_law_dependency | high | none | 《中华人民共和国资源税法》第9条：第九条　资源税由税务机关依照本法和《中华人民共和国税收征收管理法》的规定征收管理。 |
| EXT-0045 | not_issue | high | none | 《中华人民共和国资源税法》第9条：税务机关与自然资源等相关部门应当建立工作配合机制，加强资源税征收管理。 |
| EXT-0046 | external_law_dependency | high | none | 《中华人民共和国资源税法》第13条：第十三条　纳税人、税务机关及其工作人员违反本法规定的，依照《中华人民共和国税收征收管理法… |
| EXT-0047 | not_issue | high | none | 《中华人民共和国资源税法》第14条：第十四条　国务院根据国民经济和社会发展需要，依照本法的原则，对取用地表水或者地下水的单位… |
| EXT-0048 | not_issue | high | none | 《中华人民共和国资源税法》第15条：2011年11月1日前已依法订立中外合作开采陆上、海上石油资源合同的，在该合同有效期内，… |
| EXT-0049 | not_issue | high | none | 《中华人民共和国资源税法》第17条：1993年12月25日国务院发布的《中华人民共和国资源税暂行条例》同时废止。 |
| EXT-0050 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：附： |
| EXT-0051 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：资源税税目税率表 |
| EXT-0052 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：税　　目 |
| EXT-0053 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：征税对象 |
| EXT-0054 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：税　　率 |
| EXT-0055 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：能　源　矿　产 |
| EXT-0056 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原油 |
| EXT-0057 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿 |
| EXT-0058 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：6％ |
| EXT-0059 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：天然气、页岩气、天然气水合物 |
| EXT-0060 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿 |
| EXT-0061 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：6％ |
| EXT-0062 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：煤 |
| EXT-0063 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0064 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：2％－10％ |
| EXT-0065 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：煤成（层）气 |
| EXT-0066 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿 |
| EXT-0067 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－2％ |
| EXT-0068 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：铀、钍 |
| EXT-0069 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿 |
| EXT-0070 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：4％ |
| EXT-0071 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：油页岩、油砂、天然沥青、石煤 |
| EXT-0072 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0073 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－4％ |
| EXT-0074 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：地热 |
| EXT-0075 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿 |
| EXT-0076 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－20％或者每立方米1－30元 |
| EXT-0077 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：金属矿产 |
| EXT-0078 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：黑色金属 |
| EXT-0079 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：铁、锰、铬、钒、钛 |
| EXT-0080 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0081 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－9％ |
| EXT-0082 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：有色金属 |
| EXT-0083 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：铜、铅、锌、锡、镍、锑、镁、钴、铋、汞 |
| EXT-0084 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0085 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：2％－10％ |
| EXT-0086 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：铝土矿 |
| EXT-0087 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0088 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：2％－9％ |
| EXT-0089 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：钨 |
| EXT-0090 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：选矿 |
| EXT-0091 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：6. 5％ |
| EXT-0092 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：钼 |
| EXT-0093 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：选矿 |
| EXT-0094 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：8％ |
| EXT-0095 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：金、银 |
| EXT-0096 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0097 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：2％－6％ |
| EXT-0098 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：铂、钯、钌、锇、铱、铑 |
| EXT-0099 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0100 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：5％－10％ |
| EXT-0101 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：轻稀土 |
| EXT-0102 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：选矿 |
| EXT-0103 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：7％－12％ |
| EXT-0104 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：中重稀土 |
| EXT-0105 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：选矿 |
| EXT-0106 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：20％ |
| EXT-0107 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：铍、锂、锆、锶、铷、铯、铌、钽、锗、镓、铟、铊、铪、铼、镉、硒、碲 |
| EXT-0108 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0109 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：2％－10％ |
| EXT-0110 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：非金属矿产 |
| EXT-0111 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：矿物类 |
| EXT-0112 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：高岭土 |
| EXT-0113 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0114 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－6％ |
| EXT-0115 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：石灰岩 |
| EXT-0116 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0117 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－6％或者每吨（或者每立方米）1－10元 |
| EXT-0118 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：磷 |
| EXT-0119 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0120 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：3％－8％ |
| EXT-0121 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：石墨 |
| EXT-0122 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0123 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：3％－12％ |
| EXT-0124 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：萤石、硫铁矿、自然硫 |
| EXT-0125 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0126 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－8％ |
| EXT-0127 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：天然石英砂、脉石英、粉石英、水晶、工业用金刚石、冰洲石、蓝晶石、硅线石（矽线石）、长石、… |
| EXT-0128 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0129 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－12％ |
| EXT-0130 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：叶蜡石、硅灰石、透辉石、珍珠岩、云母、沸石、重晶石、毒重石、方解石、蛭石、透闪石、工业用… |
| EXT-0131 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0132 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：2％－12％ |
| EXT-0133 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：其他粘土（铸型用粘土、砖瓦用粘土、陶粒用粘土、水泥配料用粘土、水泥配料用红土、水泥配料用… |
| EXT-0134 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0135 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－5％或者每吨（或者每立方）0.1－5元 |
| EXT-0136 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：岩石类 |
| EXT-0137 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：大理岩、花岗岩、白云岩、石英岩、砂岩、辉绿岩、安山岩、闪长岩、板岩、玄武岩、片麻岩、角闪… |
| EXT-0138 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0139 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－10％ |
| EXT-0140 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：砂石 |
| EXT-0141 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0142 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－5％或者每吨（或者每立方米）0.1－5元 |
| EXT-0143 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：宝玉石类 |
| EXT-0144 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：宝石、玉石、宝石级金刚石、玛瑙、黄玉、碧玺 |
| EXT-0145 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿或者选矿 |
| EXT-0146 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：4％－20％ |
| EXT-0147 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：水气矿产 |
| EXT-0148 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：二氧化碳气、硫化氢气、氦气、氡气 |
| EXT-0149 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿 |
| EXT-0150 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：2％－5％ |
| EXT-0151 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：矿泉水 |
| EXT-0152 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿 |
| EXT-0153 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：1％－20％或者每立方米1－30元 |
| EXT-0154 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：盐 |
| EXT-0155 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：钠盐、钾盐、镁盐、锂盐 |
| EXT-0156 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：选矿 |
| EXT-0157 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：3％－15％ |
| EXT-0158 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：天然卤水 |
| EXT-0159 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：原矿 |
| EXT-0160 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：3％－15％或者每吨（或者每立方米）1－10元 |
| EXT-0161 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：海盐 |
| EXT-0162 | model_artifact | high | minor | 《中华人民共和国资源税法》第17条：2％－5％ |
| EXT-0163 | external_law_dependency | high | none | 《防治海洋工程建设项目污染损害海洋环境管理条例》第1条：第一条　为了防治和减轻海洋工程建设项目(以下简称海洋工程)污染损害海… |
| EXT-0164 | not_issue | high | none | 《金融机构撤销条例》第3条：第三条　中国人民银行及其工作人员以及其他有关人员依照本条例履行职责，应当依法为被撤销的金融机构保… |
| EXT-0165 | external_law_dependency | high | none | 《金融机构撤销条例》第30条：第三十条　被撤销的金融机构的高级管理人员和其他有关人员，利用职务上的便利收受他人财物、违法发放… |
| EXT-0166 | external_law_dependency | high | none | 《金融机构撤销条例》第31条：第三十一条　中国人民银行的工作人员违法审批金融机构，对金融机构不依法实施监督管理、不依法查处违… |
| EXT-0167 | external_law_dependency | high | none | 《金融机构撤销条例》第32条：第三十二条　任何国家机关工作人员非法干预金融机构的正常经营活动，对该金融机构被撤销负有直接责任… |
| EXT-0168 | external_law_dependency | high | none | 《金融机构撤销条例》第33条：第三十三条　在撤销清算过程中，被撤销的金融机构工作人员有下列行为之一的，依照刑法关于妨害公务罪… |
| EXT-0169 | external_law_dependency | high | none | 《金融机构撤销条例》第34条：第三十四条　被撤销的金融机构在撤销决定生效后非法从事经营活动的，由中国人民银行依照《非法金融机… |
| EXT-0170 | external_law_dependency | high | none | 《金融机构撤销条例》第34条：依照刑法关于非法吸收公众存款罪或者其他罪的规定，依法追究刑事责任； |
| EXT-0171 | external_law_dependency | high | none | 《金融机构撤销条例》第35条：第三十五条　清算组的工作人员在清算过程中滥用职权、玩忽职守、徇私舞弊，造成财产损失，损害债权人… |
| EXT-0172 | external_law_dependency | high | none | 《金融机构撤销条例》第36条：第三十六条　中国人民银行工作人员及其他有关人员在依照本条例履行职责中，泄露国家秘密或者所知悉的… |
| EXT-0173 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第6条：省、自治区、直辖市人民政府广播电视行政管理部门批准的，发给《卫星… |
| EXT-0174 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第7条：第七条　已有卫星地面接收设施的单位，未持有《许可证》的，不得接收… |
| EXT-0175 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第7条：其他单位，未持有《许可证》的，不得设置卫星地面接收设施接收外国卫… |
| EXT-0176 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第8条：第八条　持有《许可证》的单位，必须严格按照《许可证》载明的接收外… |
| EXT-0177 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第8条：《许可证》不得涂改或者转让。 |
| EXT-0178 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第8条：因业务工作发生变化需要改变《许可证》规定的内容或者不再接收外国卫… |
| EXT-0179 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第8条：因业务工作发生变化需要改变《许可证》规定的内容或者不再接收外国卫… |
| EXT-0180 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第9条：第九条　持有《许可证》的单位，接收外国卫星传送的电视节目，只允许… |
| EXT-0181 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第9条：除本单位领导批准外，一律不得录制。 |
| EXT-0182 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第9条：严禁将所接收的外国卫星传送的电视节目在国内电视台、有线电视台、录… |
| EXT-0183 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第11条：第十一条　违反本办法第八条、第九条规定的单位，由省、自治区、直… |
| EXT-0184 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第11条：吊销《许可证》的，可以同时没收其使用的卫星地面接收设施。 |
| EXT-0185 | model_artifact | high | minor | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第12条：第十二条　违反本办法第七条的规定，未持有《许可证》而擅自设置卫… |
| EXT-0186 | not_issue | high | none | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第13条：第十三条　当事人对罚款或者吊销《许可证》的处罚不服的，可以在收… |
| EXT-0187 | not_issue | high | none | 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第13条：第十三条　当事人对罚款或者吊销《许可证》的处罚不服的，可以在收… |
| EXT-0188 | not_issue | high | none | 《工人考核条例》第7条：经考核合格发给相应的《技术等级证书》或者《岗位合格证书》或者《特种作业人员操作证》之后，方能上生产工… |
| EXT-0189 | not_issue | high | none | 《工人考核条例》第7条：考核不合格者准予延期补考。 |
| EXT-0190 | not_issue | high | none | 《工人考核条例》第7条：补考仍不合格者应当解除劳动合同或者调换其他工作。 |
| EXT-0191 | model_artifact | high | minor | 《工人考核条例》第10条：考核合格者发给相应的《技术等级证书》，作为使用和调整工资的依据。 |
| EXT-0192 | model_artifact | high | minor | 《工人考核条例》第11条：考评合格，分别发给相应的《技师合格证书》，作为应聘职务的凭证。 |
| EXT-0193 | external_law_dependency | medium | none | 《工人考核条例》第15条：第十五条　工人技术业务水平的考核，主要是按照现行《工人技术等级标准》或者《岗位规范》进行技术业务理… |
| EXT-0194 | model_artifact | high | minor | 《工人考核条例》第23条：第二十三条　《技师合格证书》，地方所属单位由省、自治区、直辖市及计划单列市劳动行政部门核发； |
| EXT-0195 | model_artifact | high | minor | 《工人考核条例》第23条：《技术等级证书》的核发办法，地方所属单位由省、自治区、直辖市及计划单列市劳动行政部门规定； |
| EXT-0196 | model_artifact | high | minor | 《工人考核条例》第23条：企业内部的《岗位合格证书》的核发办法，由企业自行规定，但企业主管部门有统一规定的，应当按照统一规定… |
| EXT-0197 | model_artifact | high | minor | 《工人考核条例》第24条：第二十四条　《技师合格证书》由劳动部统一印制。 |
| EXT-0198 | model_artifact | high | minor | 《工人考核条例》第24条：《技术等级证书》由劳动部统一规定式样。 |
| EXT-0199 | model_artifact | high | minor | 《工人考核条例》第24条：《岗位合格证书》的式样，企业主管部门有规定的，按规定办； |
| EXT-0200 | model_artifact | high | minor | 《工人考核条例》第24条：《特种作业人员操作证》的式样、印制和核发办法，按照国家有关规定办理。 |

> 证据字段中的完整原文、引用对象与判定理由见 `external-09.jsonl`。
