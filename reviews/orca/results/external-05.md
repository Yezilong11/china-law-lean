# external-05 复核结果

- 候选总数：200
- 判定分布：confirmed_issue 0；external_law_dependency 17；model_artifact 183；ambiguity 0；not_issue 0；insufficient_evidence 0
- 置信度分布：external_law_dependency/high=10，external_law_dependency/medium=7，model_artifact/high=182，model_artifact/medium=1
- 子类型分布：internal=157，generic=25，named=10，reservation=4，scope=3，noref=1

## 判定口径
本批 200 项均属 `external_law_dependency / external_reference`，触发规则为启发式正则 `《[^》]+》|法律规定|另有规定|依照.*法`（cnlaw/semantic_audit.py:218），该正则会同时命中内部引用与概括性提及。复核沿用 external-01/02/03 已确立口径：
- 明示外部法律名称、国际条约、或「法律／行政法规…另有规定，从其规定」的援引性保留 → `external_law_dependency`；
- 「依照本法第…条／前款／本章／款」等内部交叉引用 → `model_artifact`（内部引用误报）；
- 「依照法律规定／依法／违反法律规定／依照法定程序」等无法定位具体外部条文的概括表述 → `model_artifact`（普通提及，不成立具体外部依赖）。

## 逐项汇总表

| 候选 | 判定 | 置信度 | 严重度 | 原文摘要 | 依据 |
| --- | --- | --- | --- | --- | --- |
| EXT-0001 | external_law_dependency | medium | none | 内幕信息的范围，依照法律、行政法规的规定确定。 | 外部法依赖 |
| EXT-0002 | external_law_dependency | medium | none | 知情人员的范围，依照法律、行政法规的规定确定。 | 外部法依赖 |
| EXT-0003 | model_artifact | high | minor | 第一百八十三条　保险公司的工作人员利用职务上的便利，故意编造未曾发生的保险事故进行虚假理赔， | 内部引用 |
| EXT-0004 | model_artifact | high | minor | 国有保险公司工作人员和国有保险公司委派到非国有保险公司从事公务的人员有前款行为的，依照本法第 | 内部引用 |
| EXT-0005 | model_artifact | high | minor | 第一百八十四条　银行或者其他金融机构的工作人员在金融业务活动中索取他人财物或者非法收受他人财 | 内部引用 |
| EXT-0006 | model_artifact | high | minor | 国有金融机构工作人员和国有金融机构委派到非国有金融机构从事公务的人员有前款行为的，依照本法第 | 内部引用 |
| EXT-0007 | model_artifact | high | minor | 第一百八十五条　银行或者其他金融机构的工作人员利用职务上的便利，挪用本单位或者客户资金的，依 | 内部引用 |
| EXT-0008 | model_artifact | high | minor | 国有金融机构工作人员和国有金融机构委派到非国有金融机构从事公务的人员有前款行为的，依照本法第 | 内部引用 |
| EXT-0009 | external_law_dependency | high | none | 关系人的范围，依照《中华人民共和国商业银行法》和有关金融法规确定。 | 外部法依赖 |
| EXT-0010 | model_artifact | high | minor | 盗窃信用卡并使用的，依照本法第二百六十四条的规定定罪处罚。 | 内部引用 |
| EXT-0011 | model_artifact | high | minor | 纳税人缴纳税款后，采取前款规定的欺骗方法，骗取所缴纳的税款的，依照本法第二百零一条的规定定罪 | 内部引用 |
| EXT-0012 | model_artifact | high | minor | 非法购买增值税专用发票或者购买伪造的增值税专用发票又虚开或者出售的，分别依照本法第二百零五条 | 内部引用 |
| EXT-0013 | model_artifact | high | minor | 非法出售可以用于骗取出口退税、抵扣税款的其他发票的，依照第一款的规定处罚。 | 内部引用 |
| EXT-0014 | model_artifact | high | minor | 非法出售第三款规定以外的其他发票的，依照第二款的规定处罚。 | 内部引用 |
| EXT-0015 | model_artifact | high | minor | 第二百一十条　盗窃增值税专用发票或者可以用于骗取出口退税、抵扣税款的其他发票的，依照本法第二 | 内部引用 |
| EXT-0016 | model_artifact | high | minor | 使用欺骗手段骗取增值税专用发票或者可以用于骗取出口退税、抵扣税款的其他发票的，依照本法第二百 | 内部引用 |
| EXT-0017 | model_artifact | high | minor | 投标人与招标人串通投标，损害国家、集体、公民的合法利益的，依照前款的规定处罚。 | 内部引用 |
| EXT-0018 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0019 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0020 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0021 | model_artifact | high | minor | 使用暴力致人伤残、死亡的，依照本法第二百三十四条、第二百三十二条的规定定罪处罚。 | 内部引用 |
| EXT-0022 | model_artifact | high | minor | 为索取债务非法扣押、拘禁他人的，依照前两款的规定处罚。 | 内部引用 |
| EXT-0023 | model_artifact | high | minor | 收买被拐卖的妇女，强行与其发生性关系的，依照本法第二百三十六条的规定定罪处罚。 | 内部引用 |
| EXT-0024 | model_artifact | high | minor | 收买被拐卖的妇女、儿童，非法剥夺、限制其人身自由或者有伤害、侮辱等犯罪行为的，依照本法的有关 | 内部引用 |
| EXT-0025 | model_artifact | high | minor | 收买被拐卖的妇女、儿童又出卖的，依照本法第二百四十条的规定定罪处罚。 | 内部引用 |
| EXT-0026 | model_artifact | high | minor | 第二百四十二条　以暴力、威胁方法阻碍国家机关工作人员解救被收买的妇女、儿童的，依照本法第二百 | 内部引用 |
| EXT-0027 | model_artifact | high | minor | 其他参与者使用暴力、威胁方法的，依照前款的规定处罚。 | 内部引用 |
| EXT-0028 | model_artifact | high | minor | 致人伤残、死亡的，依照本法第二百三十四条、第二百三十二条的规定定罪从重处罚。 | 内部引用 |
| EXT-0029 | model_artifact | high | minor | 致人伤残、死亡的，依照本法第二百三十四条、第二百三十二条的规定定罪从重处罚。 | 内部引用 |
| EXT-0030 | model_artifact | high | minor | 犯前款罪而窃取财物的，依照本法第二百六十四条的规定定罪从重处罚。 | 内部引用 |
| EXT-0031 | model_artifact | high | minor | 利用职权、从属关系，以胁迫手段奸淫现役军人的妻子的，依照本法第二百三十六条的规定定罪处罚。 | 内部引用 |
| EXT-0032 | model_artifact | high | minor | 第二百六十五条　以牟利为目的，盗接他人通信线路、复制他人电信码号或者明知是盗接、复制的电信设 | 内部引用 |
| EXT-0033 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0034 | model_artifact | high | minor | 携带凶器抢夺的，依照本法第二百六十三条的规定定罪处罚。 | 内部引用 |
| EXT-0035 | model_artifact | high | minor | 第二百六十九条　犯盗窃、诈骗、抢夺罪，为窝藏赃物、抗拒抓捕或者毁灭罪证而当场使用暴力或者以暴 | 内部引用 |
| EXT-0036 | model_artifact | high | minor | 将他人的遗忘物或者埋藏物非法占为己有，数额较大，拒不交出的，依照前款的规定处罚。 | 内部引用 |
| EXT-0037 | model_artifact | high | minor | 国有公司、企业或者其他国有单位中从事公务的人员和国有公司、企业或者其他国有单位委派到非国有公 | 内部引用 |
| EXT-0038 | model_artifact | high | minor | 国有公司、企业或者其他国有单位中从事公务的人员和国有公司、企业或者其他国有单位委派到非国有公 | 内部引用 |
| EXT-0039 | model_artifact | high | minor | 以暴力、威胁方法阻碍全国人民代表大会和地方各级人民代表大会代表依法执行代表职务的，依照前款的 | 内部引用 |
| EXT-0040 | model_artifact | high | minor | 在自然灾害和突发事件中，以暴力、威胁方法阻碍红十字会工作人员依法履行职责的，依照第一款的规定 | 内部引用 |
| EXT-0041 | model_artifact | high | minor | 故意阻碍国家安全机关、公安机关依法执行国家安全工作任务，未使用暴力、威胁方法，造成严重后果的 | 内部引用 |
| EXT-0042 | model_artifact | high | minor | 第二百八十七条　利用计算机实施金融诈骗、盗窃、贪污、挪用公款、窃取国家秘密或者其他犯罪的，依 | 内部引用 |
| EXT-0043 | model_artifact | high | minor | 第二百八十九条　聚众“打砸抢”，致人伤残、死亡的，依照本法第二百三十四条、第二百三十二条的规 | 内部引用 |
| EXT-0044 | model_artifact | high | minor | 毁坏或者抢走公私财物的，除判令退赔外，对首要分子，依照本法第二百六十三条的规定定罪处罚。 | 内部引用 |
| EXT-0045 | model_artifact | high | minor | 聚众斗殴，致人重伤、死亡的，依照本法第二百三十四条、第二百三十二条的规定定罪处罚。 | 内部引用 |
| EXT-0046 | model_artifact | high | minor | 第二百九十六条　举行集会、游行、示威，未依照法律规定申请或者申请未获许可，或者未按照主管机关 | 普通提及 |
| EXT-0047 | model_artifact | high | minor | 第二百九十七条　违反法律规定，携带武器、管制刀具或者爆炸物参加集会、游行、示威的，处三年以下 | 普通提及 |
| EXT-0048 | model_artifact | high | minor | 组织和利用会道门、邪教组织或者利用迷信奸淫妇女、诈骗财物的，分别依照本法第二百三十六条、第二 | 内部引用 |
| EXT-0049 | model_artifact | high | minor | 有前两款行为，同时又构成本法规定的其他犯罪的，依照处罚较重的规定定罪处罚。 | 内部引用 |
| EXT-0050 | external_law_dependency | high | none | （四）拒绝执行卫生防疫机构依照传染病防治法提出的预防、控制措施的。 | 外部法依赖 |
| EXT-0051 | external_law_dependency | high | none | 甲类传染病的范围，依照《中华人民共和国传染病防治法》和国务院有关规定确定。 | 外部法依赖 |
| EXT-0052 | model_artifact | high | minor | 有前款行为，对他人造成伤害的，依照本法第二百三十四条的规定定罪处罚。 | 内部引用 |
| EXT-0053 | model_artifact | high | minor | 以原料利用为名，进口不能用作原料的固体废物的，依照本法第一百五十五条的规定定罪处罚。 | 内部引用 |
| EXT-0054 | model_artifact | high | minor | 向走私、贩卖毒品的犯罪分子或者以牟利为目的，向吸食、注射毒品的人提供国家规定管制的能够使人形 | 内部引用 |
| EXT-0055 | model_artifact | high | minor | 第三百六十一条　旅馆业、饮食服务业、文化娱乐业、出租汽车业等单位的人员，利用本单位的条件，组 | 内部引用 |
| EXT-0056 | model_artifact | high | minor | 第三百六十二条　旅馆业、饮食服务业、文化娱乐业、出租汽车业等单位的人员，在公安机关查处卖淫、 | 内部引用 |
| EXT-0057 | model_artifact | high | minor | 第三百八十六条　对犯受贿罪的，根据受贿所得数额及情节，依照本法第三百八十三条的规定处罚。 | 内部引用 |
| EXT-0058 | model_artifact | high | minor | 因行贿取得的违法所得归个人所有的，依照本法第三百八十九条、第三百九十条的规定定罪处罚。 | 内部引用 |
| EXT-0059 | model_artifact | high | minor | 第三百九十四条　国家工作人员在国内公务活动或者对外交往中接受礼物，依照国家规定应当交公而不交 | 内部引用 |
| EXT-0060 | model_artifact | high | minor | 司法机关、行政执法机关违反国家规定，将应当上缴国家的罚没财物，以单位名义集体私分给个人的，依 | 内部引用 |
| EXT-0061 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0062 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0063 | model_artifact | high | minor | 司法工作人员贪赃枉法，有前两款行为的，同时又构成本法第三百八十五条规定之罪的，依照处罚较重的 | 内部引用 |
| EXT-0064 | model_artifact | high | minor | 第四百零三条　国家有关主管部门的国家机关工作人员，徇私舞弊，滥用职权，对不符合法律规定条件的 | 普通提及 |
| EXT-0065 | model_artifact | high | minor | 第四百一十四条　对生产、销售伪劣商品犯罪行为负有追究责任的国家机关工作人员，徇私舞弊，不履行 | 普通提及 |
| EXT-0066 | model_artifact | high | minor | 第四百二十条　军人违反职责，危害国家军事利益，依照法律应当受刑罚处罚的行为，是军人违反职责罪 | 普通提及 |
| EXT-0067 | model_artifact | high | minor | 盗窃、抢夺枪支、弹药、爆炸物的，依照本法第一百二十七条的规定处罚。 | 内部引用 |
| EXT-0068 | model_artifact | high | minor | 第三条　法律明文规定为犯罪行为的，依照法律定罪处刑； | 普通提及 |
| EXT-0069 | model_artifact | high | minor | 第十条　凡在中华人民共和国领域外犯罪，依照本法应当负刑事责任的，虽然经过外国审判，仍然可以依 | 内部引用 |
| EXT-0070 | model_artifact | high | minor | 第十条　凡在中华人民共和国领域外犯罪，依照本法应当负刑事责任的，虽然经过外国审判，仍然可以依 | 内部引用 |
| EXT-0071 | model_artifact | high | minor | 第十条　凡在中华人民共和国领域外犯罪，依照本法应当负刑事责任的，虽然经过外国审判，仍然可以依 | 内部引用 |
| EXT-0072 | model_artifact | high | minor | 如果当时的法律认为是犯罪的，依照本法总则第四章第八节的规定应当追诉的，按照当时的法律追究刑事 | 内部引用 |
| EXT-0073 | model_artifact | high | minor | 本法施行以前，依照当时的法律已经作出的生效判决，继续有效。 | 普通提及 |
| EXT-0074 | model_artifact | high | minor | 第十三条　一切危害国家主权、领土完整和安全，分裂国家、颠覆人民民主专政的政权和推翻社会主义制 | 普通提及 |
| EXT-0075 | model_artifact | high | minor | 第三十条　公司、企业、事业单位、机关、团体实施的危害社会的行为，法律规定为单位犯罪的，应当负 | 普通提及 |
| EXT-0076 | external_law_dependency | medium | none | 本法分则和其他法律另有规定的，依照规定。 | 外部法依赖 |
| EXT-0077 | model_artifact | high | minor | 被禁止从事相关职业的人违反人民法院依照前款规定作出的决定的，由公安机关依法给予处罚； | 内部引用 |
| EXT-0078 | model_artifact | high | minor | 情节严重的，依照本法第三百一十三条的规定定罪处罚。 | 内部引用 |
| EXT-0079 | external_law_dependency | medium | none | 其他法律、行政法规对其从事相关职业另有禁止或者限制性规定的，从其规定。 | 外部法依赖 |
| EXT-0080 | external_law_dependency | high | none | 违反第二款规定的禁止令的，由公安机关依照《中华人民共和国治安管理处罚法》的规定处罚。 | 外部法依赖 |
| EXT-0081 | model_artifact | high | minor | 独立适用剥夺政治权利的，依照本法分则的规定。 | 内部引用 |
| EXT-0082 | model_artifact | high | minor | 第六十一条　对于犯罪分子决定刑罚的时候，应当根据犯罪的事实、犯罪的性质、情节和对于社会的危害 | 内部引用 |
| EXT-0083 | model_artifact | high | minor | 第七十条　判决宣告以后，刑罚执行完毕以前，发现被判刑的犯罪分子在判决宣告以前还有其他罪没有判 | 内部引用 |
| EXT-0084 | model_artifact | high | minor | 第七十一条　判决宣告以后，刑罚执行完毕以前，被判刑的犯罪分子又犯罪的，应当对新犯的罪作出判决 | 内部引用 |
| EXT-0085 | model_artifact | high | minor | 第七十七条　被宣告缓刑的犯罪分子，在缓刑考验期限内犯新罪或者发现判决宣告以前还有其他罪没有判 | 内部引用 |
| EXT-0086 | model_artifact | high | minor | （三）人民法院依照本法第五十条第二款规定限制减刑的死刑缓期执行的犯罪分子，缓期执行期满后依法 | 内部引用 |
| EXT-0087 | model_artifact | high | minor | 第八十二条　对于犯罪分子的假释，依照本法第七十九条规定的程序进行。 | 内部引用 |
| EXT-0088 | model_artifact | high | minor | 第八十六条　被假释的犯罪分子，在假释考验期限内犯新罪，应当撤销假释，依照本法第七十一条的规定 | 内部引用 |
| EXT-0089 | model_artifact | high | minor | 在假释考验期限内，发现被假释的犯罪分子在判决宣告以前还有其他罪没有判决的，应当撤销假释，依照 | 内部引用 |
| EXT-0090 | external_law_dependency | medium | none | 被假释的犯罪分子，在假释考验期限内，有违反法律、行政法规或者国务院有关部门关于假释的监督管理 | 外部法依赖 |
| EXT-0091 | model_artifact | high | minor | 国有公司、企业、事业单位、人民团体中从事公务的人员和国家机关、国有公司、企业、事业单位委派到 | 普通提及 |
| EXT-0092 | model_artifact | high | minor | 非法制造、买卖、运输、储存毒害性、放射性、传染病病原体等物质，危害公共安全的，依照前款的规定 | 内部引用 |
| EXT-0093 | model_artifact | high | minor | 依法配备公务用枪的人员，非法出租、出借枪支的，依照前款的规定处罚。 | 内部引用 |
| EXT-0094 | model_artifact | high | minor | 依法配置枪支的人员，非法出租、出借枪支，造成严重后果的，依照第一款的规定处罚。 | 内部引用 |
| EXT-0095 | model_artifact | high | minor | 有前款行为，同时又构成本法第一百四十一条、第一百四十二条规定之罪或者其他犯罪的，依照处罚较重 | 内部引用 |
| EXT-0096 | model_artifact | high | minor | 致人死亡或者有其他特别严重情节的，依照本法第一百四十一条的规定处罚。 | 内部引用 |
| EXT-0097 | model_artifact | high | minor | 第一百五十三条　走私本法第一百五十一条、第一百五十二条、第三百四十七条规定以外的货物、物品的 | 内部引用 |
| EXT-0098 | model_artifact | high | minor | 第一百五十四条　下列走私行为，根据本节规定构成犯罪的，依照本法第一百五十三条的规定定罪处罚： | 内部引用 |
| EXT-0099 | model_artifact | high | minor | 第一百五十七条　武装掩护走私的，依照本法第一百五十一条第一款的规定从重处罚。 | 内部引用 |
| EXT-0100 | model_artifact | high | minor | 以暴力、威胁方法抗拒缉私的，以走私罪和本法第二百七十七条规定的阻碍国家机关工作人员依法执行职 | 内部引用 |
| EXT-0101 | model_artifact | high | minor | 单位犯前两款罪的，对单位判处非法募集资金金额百分之二十以上一倍以下罚金，并对其直接负责的主管 | 内部引用 |
| EXT-0102 | model_artifact | high | minor | 国有公司、企业或者其他国有单位中从事公务的人员和国有公司、企业或者其他国有单位委派到非国有公 | 内部引用 |
| EXT-0103 | model_artifact | high | minor | 伪造货币并出售或者运输伪造的货币的，依照本法第一百七十条的规定定罪从重处罚。 | 内部引用 |
| EXT-0104 | model_artifact | high | minor | 窃取、收买或者非法提供他人信用卡信息资料的，依照前款规定处罚。 | 内部引用 |
| EXT-0105 | external_law_dependency | medium | none | 内幕信息、知情人员的范围，依照法律、行政法规的规定确定。 | 外部法依赖 |
| EXT-0106 | model_artifact | high | minor | 第一百八十三条　保险公司的工作人员利用职务上的便利，故意编造未曾发生的保险事故进行虚假理赔， | 内部引用 |
| EXT-0107 | model_artifact | high | minor | 国有保险公司工作人员和国有保险公司委派到非国有保险公司从事公务的人员有前款行为的，依照本法第 | 内部引用 |
| EXT-0108 | model_artifact | high | minor | 第一百八十四条　银行或者其他金融机构的工作人员在金融业务活动中索取他人财物或者非法收受他人财 | 内部引用 |
| EXT-0109 | model_artifact | high | minor | 国有金融机构工作人员和国有金融机构委派到非国有金融机构从事公务的人员有前款行为的，依照本法第 | 内部引用 |
| EXT-0110 | model_artifact | high | minor | 第一百八十五条　商业银行、证券交易所、期货交易所、证券公司、期货经纪公司、保险公司或者其他金 | 内部引用 |
| EXT-0111 | model_artifact | high | minor | 国有商业银行、证券交易所、期货交易所、证券公司、期货经纪公司、保险公司或者其他国有金融机构的 | 内部引用 |
| EXT-0112 | external_law_dependency | high | none | 关系人的范围，依照《中华人民共和国商业银行法》和有关金融法规确定。 | 外部法依赖 |
| EXT-0113 | model_artifact | high | minor | 盗窃信用卡并使用的，依照本法第二百六十四条的规定定罪处罚。 | 内部引用 |
| EXT-0114 | model_artifact | high | minor | 纳税人缴纳税款后，采取前款规定的欺骗方法，骗取所缴纳的税款的，依照本法第二百零一条的规定定罪 | 内部引用 |
| EXT-0115 | model_artifact | high | minor | 非法购买增值税专用发票或者购买伪造的增值税专用发票又虚开或者出售的，分别依照本法第二百零五条 | 内部引用 |
| EXT-0116 | model_artifact | high | minor | 非法出售可以用于骗取出口退税、抵扣税款的其他发票的，依照第一款的规定处罚。 | 内部引用 |
| EXT-0117 | model_artifact | high | minor | 非法出售第三款规定以外的其他发票的，依照第二款的规定处罚。 | 内部引用 |
| EXT-0118 | model_artifact | high | minor | 第二百一十条　盗窃增值税专用发票或者可以用于骗取出口退税、抵扣税款的其他发票的，依照本法第二 | 内部引用 |
| EXT-0119 | model_artifact | high | minor | 使用欺骗手段骗取增值税专用发票或者可以用于骗取出口退税、抵扣税款的其他发票的，依照本法第二百 | 内部引用 |
| EXT-0120 | model_artifact | high | minor | 投标人与招标人串通投标，损害国家、集体、公民的合法利益的，依照前款的规定处罚。 | 内部引用 |
| EXT-0121 | model_artifact | high | minor | 有前款行为，同时索取他人财物或者非法收受他人财物构成犯罪的，依照处罚较重的规定定罪处罚。 | 内部引用 |
| EXT-0122 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0123 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0124 | model_artifact | high | minor | 未经本人同意摘取其器官，或者摘取不满十八周岁的人的器官，或者强迫、欺骗他人捐献器官的，依照本 | 内部引用 |
| EXT-0125 | model_artifact | high | minor | 违背本人生前意愿摘取其尸体器官，或者本人生前未表示同意，违反国家规定，违背其近亲属意愿摘取其 | 内部引用 |
| EXT-0126 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0127 | model_artifact | high | minor | 有前款行为，同时又构成本法第二百三十六条规定之罪的，依照处罚较重的规定定罪处罚。 | 内部引用 |
| EXT-0128 | model_artifact | high | minor | 使用暴力致人伤残、死亡的，依照本法第二百三十四条、第二百三十二条的规定定罪处罚。 | 内部引用 |
| EXT-0129 | model_artifact | high | minor | 为索取债务非法扣押、拘禁他人的，依照前两款的规定处罚。 | 内部引用 |
| EXT-0130 | model_artifact | high | minor | 收买被拐卖的妇女，强行与其发生性关系的，依照本法第二百三十六条的规定定罪处罚。 | 内部引用 |
| EXT-0131 | model_artifact | high | minor | 收买被拐卖的妇女、儿童，非法剥夺、限制其人身自由或者有伤害、侮辱等犯罪行为的，依照本法的有关 | 内部引用 |
| EXT-0132 | model_artifact | high | minor | 收买被拐卖的妇女、儿童又出卖的，依照本法第二百四十条的规定定罪处罚。 | 内部引用 |
| EXT-0133 | model_artifact | high | minor | 第二百四十二条　以暴力、威胁方法阻碍国家机关工作人员解救被收买的妇女、儿童的，依照本法第二百 | 内部引用 |
| EXT-0134 | model_artifact | high | minor | 其他参与者使用暴力、威胁方法的，依照前款的规定处罚。 | 内部引用 |
| EXT-0135 | model_artifact | high | minor | 致人伤残、死亡的，依照本法第二百三十四条、第二百三十二条的规定定罪从重处罚。 | 内部引用 |
| EXT-0136 | model_artifact | high | minor | 致人伤残、死亡的，依照本法第二百三十四条、第二百三十二条的规定定罪从重处罚。 | 内部引用 |
| EXT-0137 | model_artifact | high | minor | 犯前款罪而窃取财物的，依照本法第二百六十四条的规定定罪从重处罚。 | 内部引用 |
| EXT-0138 | model_artifact | high | minor | 窃取或者以其他方法非法获取公民个人信息的，依照第一款的规定处罚。 | 内部引用 |
| EXT-0139 | model_artifact | high | minor | 利用职权、从属关系，以胁迫手段奸淫现役军人的妻子的，依照本法第二百三十六条的规定定罪处罚。 | 内部引用 |
| EXT-0140 | model_artifact | high | minor | 第二百六十五条　以牟利为目的，盗接他人通信线路、复制他人电信码号或者明知是盗接、复制的电信设 | 内部引用 |
| EXT-0141 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0142 | model_artifact | high | minor | 携带凶器抢夺的，依照本法第二百六十三条的规定定罪处罚。 | 内部引用 |
| EXT-0143 | model_artifact | high | minor | 第二百六十九条　犯盗窃、诈骗、抢夺罪，为窝藏赃物、抗拒抓捕或者毁灭罪证而当场使用暴力或者以暴 | 内部引用 |
| EXT-0144 | model_artifact | high | minor | 将他人的遗忘物或者埋藏物非法占为己有，数额较大，拒不交出的，依照前款的规定处罚。 | 内部引用 |
| EXT-0145 | model_artifact | high | minor | 国有公司、企业或者其他国有单位中从事公务的人员和国有公司、企业或者其他国有单位委派到非国有公 | 内部引用 |
| EXT-0146 | model_artifact | high | minor | 国有公司、企业或者其他国有单位中从事公务的人员和国有公司、企业或者其他国有单位委派到非国有公 | 内部引用 |
| EXT-0147 | model_artifact | high | minor | 以暴力、威胁方法阻碍全国人民代表大会和地方各级人民代表大会代表依法执行代表职务的，依照前款的 | 内部引用 |
| EXT-0148 | model_artifact | high | minor | 在自然灾害和突发事件中，以暴力、威胁方法阻碍红十字会工作人员依法履行职责的，依照第一款的规定 | 内部引用 |
| EXT-0149 | model_artifact | high | minor | 故意阻碍国家安全机关、公安机关依法执行国家安全工作任务，未使用暴力、威胁方法，造成严重后果的 | 内部引用 |
| EXT-0150 | model_artifact | high | minor | 第二百八十条之一　在依照国家规定应当提供身份证明的活动中，使用伪造、变造的或者盗用他人的居民 | 普通提及 |
| EXT-0151 | model_artifact | high | minor | 第二百八十条之一　在依照国家规定应当提供身份证明的活动中，使用伪造、变造的或者盗用他人的居民 | 普通提及 |
| EXT-0152 | model_artifact | high | minor | 第二百八十四条之一　在法律规定的国家考试中，组织作弊的，处三年以下有期徒刑或者拘役，并处或者 | 普通提及 |
| EXT-0153 | model_artifact | high | minor | 为实施考试作弊行为，向他人非法出售或者提供第一款规定的考试的试题、答案的，依照第一款的规定处 | 内部引用 |
| EXT-0154 | model_artifact | high | minor | 提供专门用于侵入、非法控制计算机信息系统的程序、工具，或者明知他人实施侵入、非法控制计算机信 | 内部引用 |
| EXT-0155 | model_artifact | high | minor | 第二百八十七条　利用计算机实施金融诈骗、盗窃、贪污、挪用公款、窃取国家秘密或者其他犯罪的，依 | 内部引用 |
| EXT-0156 | model_artifact | high | minor | 第二百八十九条　聚众“打砸抢”，致人伤残、死亡的，依照本法第二百三十四条、第二百三十二条的规 | 内部引用 |
| EXT-0157 | model_artifact | high | minor | 毁坏或者抢走公私财物的，除判令退赔外，对首要分子，依照本法第二百六十三条的规定定罪处罚。 | 内部引用 |
| EXT-0158 | model_artifact | high | minor | 多次组织、资助他人非法聚集，扰乱社会秩序，情节严重的，依照前款的规定处罚。 | 内部引用 |
| EXT-0159 | model_artifact | high | minor | 聚众斗殴，致人重伤、死亡的，依照本法第二百三十四条、第二百三十二条的规定定罪处罚。 | 内部引用 |
| EXT-0160 | model_artifact | high | minor | 第二百九十六条　举行集会、游行、示威，未依照法律规定申请或者申请未获许可，或者未按照主管机关 | 普通提及 |
| EXT-0161 | model_artifact | high | minor | 第二百九十七条　违反法律规定，携带武器、管制刀具或者爆炸物参加集会、游行、示威的，处三年以下 | 普通提及 |
| EXT-0162 | model_artifact | high | minor | 有第一款行为，非法占有他人财产或者逃避合法债务，又构成其他犯罪的，依照处罚较重的规定定罪从重 | 内部引用 |
| EXT-0163 | model_artifact | high | minor | 有前款行为，泄露国家秘密的，依照本法第三百九十八条的规定定罪处罚。 | 内部引用 |
| EXT-0164 | model_artifact | high | minor | 有前两款行为，同时又构成本法规定的其他犯罪的，依照处罚较重的规定定罪处罚。 | 内部引用 |
| EXT-0165 | external_law_dependency | high | none | （五）拒绝执行县级以上人民政府、疾病预防控制机构依照传染病防治法提出的预防、控制措施的。 | 外部法依赖 |
| EXT-0166 | external_law_dependency | high | none | 甲类传染病的范围，依照《中华人民共和国传染病防治法》和国务院有关规定确定。 | 外部法依赖 |
| EXT-0167 | model_artifact | high | minor | 有前款行为，对他人造成伤害的，依照本法第二百三十四条的规定定罪处罚。 | 内部引用 |
| EXT-0168 | model_artifact | high | minor | 以原料利用为名，进口不能用作原料的固体废物、液态废物和气态废物的，依照本法第一百五十二条第二 | 内部引用 |
| EXT-0169 | model_artifact | high | minor | 违反野生动物保护管理法规，以食用为目的非法猎捕、收购、运输、出售第一款规定以外的在野外环境自 | 内部引用 |
| EXT-0170 | model_artifact | high | minor | 向走私、贩卖毒品的犯罪分子或者以牟利为目的，向吸食、注射毒品的人提供国家规定管制的能够使人形 | 内部引用 |
| EXT-0171 | model_artifact | high | minor | 第三百六十一条　旅馆业、饮食服务业、文化娱乐业、出租汽车业等单位的人员，利用本单位的条件，组 | 内部引用 |
| EXT-0172 | model_artifact | high | minor | 第三百六十二条　旅馆业、饮食服务业、文化娱乐业、出租汽车业等单位的人员，在公安机关查处卖淫、 | 内部引用 |
| EXT-0173 | model_artifact | high | minor | 第三百八十六条　对犯受贿罪的，根据受贿所得数额及情节，依照本法第三百八十三条的规定处罚。 | 内部引用 |
| EXT-0174 | model_artifact | high | minor | 因行贿取得的违法所得归个人所有的，依照本法第三百八十九条、第三百九十条的规定定罪处罚。 | 内部引用 |
| EXT-0175 | model_artifact | high | minor | 第三百九十四条　国家工作人员在国内公务活动或者对外交往中接受礼物，依照国家规定应当交公而不交 | 内部引用 |
| EXT-0176 | model_artifact | high | minor | 司法机关、行政执法机关违反国家规定，将应当上缴国家的罚没财物，以单位名义集体私分给个人的，依 | 内部引用 |
| EXT-0177 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0178 | model_artifact | high | minor | 本法另有规定的，依照规定。 | 内部引用 |
| EXT-0179 | model_artifact | high | minor | 司法工作人员收受贿赂，有前三款行为的，同时又构成本法第三百八十五条规定之罪的，依照处罚较重的 | 内部引用 |
| EXT-0180 | model_artifact | high | minor | 第四百零三条　国家有关主管部门的国家机关工作人员，徇私舞弊，滥用职权，对不符合法律规定条件的 | 普通提及 |
| EXT-0181 | model_artifact | high | minor | 第四百一十四条　对生产、销售伪劣商品犯罪行为负有追究责任的国家机关工作人员，徇私舞弊，不履行 | 普通提及 |
| EXT-0182 | model_artifact | high | minor | 第四百二十条　军人违反职责，危害国家军事利益，依照法律应当受刑罚处罚的行为，是军人违反职责罪 | 普通提及 |
| EXT-0183 | model_artifact | high | minor | 盗窃、抢夺枪支、弹药、爆炸物的，依照本法第一百二十七条的规定处罚。 | 内部引用 |
| EXT-0184 | model_artifact | high | minor | 第四条　国家安全机关依照法律规定，办理危害国家安全的刑事案件，行使与公安机关相同的职权。 | 普通提及 |
| EXT-0185 | model_artifact | high | minor | 第五条　人民法院依照法律规定独立行使审判权，人民检察院依照法律规定独立行使检察权，不受行政机 | 普通提及 |
| EXT-0186 | model_artifact | high | minor | 第十一条　人民法院审判案件，除本法另有规定的以外，一律公开进行。 | 内部引用 |
| EXT-0187 | model_artifact | medium | minor | 被告人有权获得辩护，人民法院有义务保证被告人获得辩护。 | 误触发 |
| EXT-0188 | model_artifact | high | minor | 第十三条　人民法院审判案件，依照本法实行人民陪审员陪审的制度。 | 内部引用 |
| EXT-0189 | external_law_dependency | high | none | （四）依照刑法告诉才处理的犯罪，没有告诉或者撤回告诉的； | 外部法依赖 |
| EXT-0190 | model_artifact | high | minor | （六）其他法律规定免予追究刑事责任的。 | 普通提及 |
| EXT-0191 | external_law_dependency | medium | none | 第十八条　刑事案件的侦查由公安机关进行，法律另有规定的除外。 | 外部法依赖 |
| EXT-0192 | model_artifact | high | minor | 第十九条　基层人民法院管辖第一审普通刑事案件，但是依照本法由上级人民法院管辖的除外。 | 内部引用 |
| EXT-0193 | model_artifact | high | minor | 第五十条　审判人员、检察人员、侦查人员必须依照法定程序，收集能够证实犯罪嫌疑人、被告人有罪或 | 普通提及 |
| EXT-0194 | model_artifact | high | minor | （一）“侦查”是指公安机关、人民检察院在办理案件过程中，依照法律进行的专门调查工作和有关的强 | 普通提及 |
| EXT-0195 | model_artifact | high | minor | 侦查人员在讯问犯罪嫌疑人的时候，应当告知犯罪嫌疑人如实供述自己罪行可以从宽处理的法律规定。 | 普通提及 |
| EXT-0196 | model_artifact | high | minor | 侦查人员在讯问犯罪嫌疑人的时候，应当告知犯罪嫌疑人如实供述自己罪行可以从宽处理的法律规定。 | 普通提及 |
| EXT-0197 | model_artifact | high | minor | 第一百五十七条　对犯罪嫌疑人可能判处十年有期徒刑以上刑罚，依照本法第一百五十六条规定延长期限 | 内部引用 |
| EXT-0198 | model_artifact | high | minor | 第一百五十八条　在侦查期间，发现犯罪嫌疑人另有重要罪行的，自发现之日起依照本法第一百五十四条 | 内部引用 |
| EXT-0199 | external_law_dependency | high | none | 对于犯罪情节轻微，依照刑法规定不需要判处刑罚或者免除刑罚的，人民检察院可以作出不起诉决定。 | 外部法依赖 |
| EXT-0200 | external_law_dependency | high | none | 对于犯罪情节轻微，依照刑法规定不需要判处刑罚或者免除刑罚的，人民检察院可以作出不起诉决定。 | 外部法依赖 |

## 关键分析

### 真实外部法依赖（17 项）

这些条文须结合被援引的外部法律／行政法规才能确定完整规范内容，属真实 `external_law_dependency`，不是审计缺陷：

- **明示书名号外部法（5）**：EXT-0009、EXT-0112（《商业银行法》）、EXT-0051、EXT-0166（《传染病防治法》）、EXT-0080（《治安管理处罚法》）。
- **未加书名号但明确指名（5）**：EXT-0050、EXT-0165（传染病防治法）；EXT-0189、EXT-0199、EXT-0200（刑法，相对《刑事诉讼法》为外部法）。
- **范围界定委托外部规范（3）**：EXT-0001、EXT-0002、EXT-0105（内幕信息／知情人员范围「依照法律、行政法规的规定确定」）。
- **援引性保留／从其规定（4）**：EXT-0076（其他法律另有规定）、EXT-0079（其他法律、行政法规另有禁止／限制性规定）、EXT-0090（法律、行政法规…关于假释的监督管理规定）、EXT-0191（法律另有规定的除外）。

### 内部引用误报（model_artifact，内部交叉引用）

大量候选命中的是「依照本法第二百七十一条的规定」「依照前款」「依照第一款」「本法另有规定的，依照规定」「依照处罚较重的规定」「依照数罪并罚的规定」等内部交叉引用。这类条文指向同一部法典内部，不可作为外部法依赖，按 RUBRIC「内部引用误报」判 `model_artifact`。典型如 EXT-0003、EXT-0004、EXT-0010、EXT-0018 至 EXT-0020、EXT-0033、EXT-0061、EXT-0062 等。

### 概括性提及（model_artifact，普通提及）

另一类命中的是「依照法律规定」「依法」「违反法律规定」「不符合法律规定条件」「依照法定程序」「法律规定的国家考试」「依照国家规定」「依照法律应当受刑罚处罚」等概括表述，未指向可定位的外部法律条文，按 RUBRIC「普通提及」不构成具体外部依赖，判 `model_artifact`。典型如 EXT-0046、EXT-0047、EXT-0064、EXT-0065、EXT-0068、EXT-0074、EXT-0075、EXT-0152、EXT-0184、EXT-0185、EXT-0193 等。

### 误触发（model_artifact）

EXT-0187 所引文本「被告人有权获得辩护，人民法院有义务保证被告人获得辩护」不含任何援引表述，属启发式误触发（可能由 norm_text 组合上下文导致），判 `model_artifact`。

## 需协调者注意的争议项

1. **系统性过度标注**：本批 200 项中仅 17 项为真实外部法依赖，183 项（91.5%）属 `model_artifact`。根因是 `cnlaw/semantic_audit.py:218` 的正则将内部引用（`依照本法…`、`另有规定`）与概括提及（`依照…法`、`法律规定`）一并判为外部依赖。建议协调者评估是否需要收紧该规则，否则全量 2,122 项外部依赖候选将多为噪声。
2. **EXT-0076 归属边界**：「本法分则和其他法律另有规定的，依照规定」同时含内部（本法分则）与外部（其他法律另有规定）成分，本次按外部保留判 `external_law_dependency`（medium）；若采用更严格的内部优先口径，可改判 `model_artifact`。
3. **EXT-0090 归属边界**：「违反法律、行政法规…关于假释的监督管理规定」将违反外部监管规定作为构成要件要素，判外部依赖（medium）；若仅作描述性评价，也可视为普通提及。
4. **EXT-0191 归属边界**：「法律另有规定的除外」属「另有规定」保留条款，按 external-03 既有口径判 `external_law_dependency`（medium）；与「普通提及」口径存在张力。
5. **跨法典指明（刑法）**：EXT-0189、EXT-0199、EXT-0200 位于《刑事诉讼法》，所引「刑法」为另一部法典，判真实外部依赖；但若审计口径将「同一法律体系内相邻法典」视作内部，则需重新界定。
