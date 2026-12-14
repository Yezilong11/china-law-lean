# norm-c105 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c105.jsonl](<reviews/round2/norm-review/slices-compact/norm-c105.jsonl>) 全部 **100** 个实例，均为《中华人民共和国刑法》2009年文本第153—184条。
- 逐条比对 [criminal-law-2009.json](<data/normalized/criminal-law-2009.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片正文；本片仍按其证据重点复核了对象冒充主体、泛称主体、动作残片、整句自指条件、错误继承、清单碎片和阶段错配。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；本片全部 region=main、table={}。仅第441条因合并第442—444项加重情形而扩展 corrected_quote，扩展引文仍为条文连续子串。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=2c909fdd678bf17901678bf6922504bf)。
- 版本提示：normalized 元数据为 official_status=已修改、published=2009-08-27、effective=2009-08-27；本报告按仓内2009年文本复核，不代替对现行有效版本的判断。
- 未修改 inventory、黄金集、源码或 normalized 数据；输出仅为本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 97 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 97 |
| medium | 3 |
| low | 0 |

| 修正后模态 | 数量 |
|---|---:|
| definition | 2 |
| penalty | 78 |
| permission | 1 |
| prohibition | 16 |

| 修正后阶段 | 数量 |
|---|---:|
| execution | 79 |
| general | 18 |

修正模板ID共 97 个且全部唯一；所有非空 corrected_inherited_from 引用均为仓库已存在 norm_id，无自引用。

## 三、复核口径与主要缺陷

1. **刑事模态重分层**：本条文的“处……”“依照……定罪处罚”“以走私罪论处”“从重/数罪并罚”统一归 `penalty`，动作保留处罚或转致效果，具体刑罚写入 consequence；第154、155、166、177、182条列举的完整构罪行为归 `prohibition`；第180条两款范围确定规则归 `definition`。
2. **主体纠正**：删除“国家”“银行”“公司”“机构”“法律”“人员”等对象、法源或泛称冒充主体；能由条文确定时改为申请登记人、公司发起人/股东、单位及责任人员、内幕信息人员、银行或其他金融机构工作人员等具体主体。确无独立行为主体的定义规则保留“未标明”。
3. **动作与条件分离**：清除条号、项号和“下列”占位；将构罪行为、数额/情节门槛、损害结果、行为地、未公开前等真实要件移入 conditions；处罚动作不再复制整句。
4. **时间范围**：刑期属于 consequence，不再把“三年/五年/十年”当作 time_scope；仅第427条“被追诉前”作为实质时间边界保留。
5. **继承清理**：第404、432—434、470—473、493—496等直接继承通用主干，不再错误继承上一分项；单位犯罪、前款/前两款及转致条款按实际指代补足继承。
6. **拆分、合并与拒绝**：第442—444项仅是第441条加重情形清单成员，无独立规范谓语，拒绝独立成例并并入441；第403—404、406—408、432—434、470—473、493—496项含完整构罪行为，保留为禁止规范。单位罚金与责任人员自由刑、公司违法与责任人员受罚的复合规范受固定100行限制未再增行，已在逐条证据中注明工程上可进一步拆分。
7. **表格与碎片**：本片无表格规范或 skipped_fragments 恢复问题，table 均确认空对象；skipped-fragments报告涉及刑法附件部分不适用于第153—184条正文。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态 / 主体 / 动作（或拒绝理由） | stage | 条件、继承与时间 |
|---:|---|---|---|---|---|---|---|
| 1 | `criminal-law-2009-a153-p5-root-401` | criminal-law-2009 / 153 | corrected | high | penalty / 走私行为人 / 按照累计走私货物、物品的偷逃应缴税额处罚 | execution | 条件：多次走私未经处理 |
| 2 | `criminal-law-2009-a154-p0-root-402` | criminal-law-2009 / 154 | corrected | high | penalty / 走私行为人 / 依照本法第一百五十三条的规定定罪处罚 | execution | 条件：实施第一百五十四条所列走私行为之一；根据本节规定构成犯罪的 |
| 3 | `criminal-law-2009-a154-p1-一-403` | criminal-law-2009 / 154 | corrected | high | prohibition / 走私行为人 / 擅自将批准进口的来料加工、来件装配、补偿贸易的原材料、零件、制成品、设备等保税货物在境内销售牟利 | general | 条件：未经海关许可；未补缴应缴税额；继承：402 |
| 4 | `criminal-law-2009-a154-p2-二-404` | criminal-law-2009 / 154 | corrected | high | prohibition / 走私行为人 / 擅自将特定减税、免税进口的货物、物品在境内销售牟利 | general | 条件：未经海关许可；未补缴应缴税额；继承：402 |
| 5 | `criminal-law-2009-a155-p0-root-405` | criminal-law-2009 / 155 | corrected | high | penalty / 行为人 / 以走私罪论处，依照本节的有关规定处罚 | execution | 条件：实施第一百五十五条所列行为之一 |
| 6 | `criminal-law-2009-a155-p1-一-406` | criminal-law-2009 / 155 | corrected | high | prohibition / 行为人 / 直接向走私人非法收购国家禁止进口物品，或者直接向走私人非法收购走私进口的其他货物、物品 | general | 条件：直接向走私人非法收购走私进口的其他货物、物品的，数额较大；继承：405 |
| 7 | `criminal-law-2009-a155-p2-二-407` | criminal-law-2009 / 155 | corrected | high | prohibition / 行为人 / 在内海、领海运输、收购、贩卖国家禁止进出口物品，或者运输、收购、贩卖国家限制进出口货物、物品 | general | 条件：在内海、领海；运输、收购、贩卖国家限制进出口货物、物品的，数额较大且没有合法证明；继承：405 |
| 8 | `criminal-law-2009-a155-p3-三-408` | criminal-law-2009 / 155 | corrected | high | prohibition / 行为人 / 逃避海关监管，将境外固体废物运输进境 | general | 继承：405 |
| 9 | `criminal-law-2009-a156-p0-root-409` | criminal-law-2009 / 156 | corrected | high | penalty / 与走私罪犯通谋并提供帮助的人 / 以走私罪的共犯论处 | execution | 条件：与走私罪犯通谋；为其提供贷款、资金、帐号、发票、证明，或者为其提供运输、保管、邮寄或者其他方便 |
| 10 | `criminal-law-2009-a157-p0-root-410` | criminal-law-2009 / 157 | corrected | high | penalty / 走私行为人 / 依照本法第一百五十一条第一款、第四款的规定从重处罚 | execution | 条件：武装掩护走私 |
| 11 | `criminal-law-2009-a157-p1-root-411` | criminal-law-2009 / 157 | corrected | high | penalty / 走私行为人 / 以走私罪和阻碍国家机关工作人员依法执行职务罪，依照数罪并罚的规定处罚 | execution | 条件：以暴力、威胁方法抗拒缉私 |
| 12 | `criminal-law-2009-a158-p0-root-412` | criminal-law-2009 / 158 | corrected | high | penalty / 申请公司登记的人 / 处三年以下有期徒刑或者拘役，并处或者单处虚报注册资本金额百分之一以上百分之五以下罚金 | execution | 条件：使用虚假证明文件或者采取其他欺诈手段虚报注册资本，欺骗公司登记主管部门，取得公司登记；虚报注册资本数额巨大、后果严重或者有其他严重情节 |
| 13 | `criminal-law-2009-a158-p1-root-413` | criminal-law-2009 / 158 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员处三年以下有期徒刑或者拘役 | execution | 条件：单位犯前款罪；继承：412 |
| 14 | `criminal-law-2009-a159-p0-root-414` | criminal-law-2009 / 159 | corrected | high | penalty / 公司发起人、股东 / 处五年以下有期徒刑或者拘役，并处或者单处虚假出资金额或者抽逃出资金额百分之二以上百分之十以下罚金 | execution | 条件：违反公司法的规定未交付货币、实物或者未转移财产权，虚假出资，或者在公司成立后又抽逃其出资；数额巨大、后果严重或者有其他严重情节 |
| 15 | `criminal-law-2009-a159-p1-root-415` | criminal-law-2009 / 159 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员处五年以下有期徒刑或者拘役 | execution | 条件：单位犯前款罪；继承：414 |
| 16 | `criminal-law-2009-a160-p0-root-416` | criminal-law-2009 / 160 | corrected | medium | penalty / 证券发行人 / 处五年以下有期徒刑或者拘役，并处或者单处非法募集资金金额百分之一以上百分之五以下罚金 | execution | 条件：在招股说明书、认股书、公司、企业债券募集办法中隐瞒重要事实或者编造重大虚假内容；发行股票或者公司、企业债券；数额巨大、后果严重或者有其他严重情节 |
| 17 | `criminal-law-2009-a160-p1-root-417` | criminal-law-2009 / 160 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员处五年以下有期徒刑或者拘役 | execution | 条件：单位犯前款罪；继承：416 |
| 18 | `criminal-law-2009-a161-p0-root-418` | criminal-law-2009 / 161 | corrected | medium | penalty / 公司 / 对其直接负责的主管人员和其他直接责任人员处三年以下有期徒刑或者拘役，并处或者单处二万元以上二十万元以下罚金 | execution | 条件：公司向股东和社会公众提供虚假的或者隐瞒重要事实的财务会计报告；严重损害股东或者其他人利益 |
| 19 | `criminal-law-2009-a162-p0-root-419` | criminal-law-2009 / 162 | corrected | medium | penalty / 公司、企业 / 对其直接负责的主管人员和其他直接责任人员处五年以下有期徒刑或者拘役，并处或者单处二万元以上二十万元以下罚金 | execution | 条件：公司、企业进行清算；隐匿财产，对资产负债表或者财产清单作虚伪记载，或者在未清偿债务前分配公司、企业财产；严重损害债权人或者其他人利益 |
| 20 | `criminal-law-2009-a163-p0-root-420` | criminal-law-2009 / 163 | corrected | high | penalty / 公司、企业的工作人员 / 处五年以下有期徒刑或者拘役 | execution | 条件：利用职务上的便利，索取他人财物或者非法收受他人财物，为他人谋取利益；数额较大 |
| 21 | `criminal-law-2009-a163-p0-root-421` | criminal-law-2009 / 163 | corrected | high | penalty / 公司、企业的工作人员 / 处五年以上有期徒刑，可以并处没收财产 | execution | 条件：数额巨大；继承：420 |
| 22 | `criminal-law-2009-a163-p1-root-422` | criminal-law-2009 / 163 | corrected | high | penalty / 公司、企业的工作人员 / 依照前款的规定处罚 | execution | 条件：在经济往来中，违反国家规定，收受各种名义的回扣、手续费，归个人所有；继承：420、421 |
| 23 | `criminal-law-2009-a163-p2-root-423` | criminal-law-2009 / 163 | corrected | high | penalty / 国有公司、企业中从事公务的人员和国有公司、企业委派到非国有公司、企业从事公务的人员 / 依照本法第三百八十五条、第三百八十六条的规定定罪处罚 | execution | 条件：有前两款行为；继承：420、421、422 |
| 24 | `criminal-law-2009-a164-p0-root-424` | criminal-law-2009 / 164 | corrected | high | penalty / 行贿人 / 处三年以下有期徒刑或者拘役 | execution | 条件：为谋取不正当利益，给予公司、企业的工作人员以财物；数额较大 |
| 25 | `criminal-law-2009-a164-p0-root-425` | criminal-law-2009 / 164 | corrected | high | penalty / 行贿人 / 处三年以上十年以下有期徒刑，并处罚金 | execution | 条件：数额巨大；继承：424 |
| 26 | `criminal-law-2009-a164-p1-root-426` | criminal-law-2009 / 164 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前款的规定处罚 | execution | 条件：单位犯前款罪；继承：424、425 |
| 27 | `criminal-law-2009-a164-p2-root-427` | criminal-law-2009 / 164 | corrected | high | permission / 行贿人 / 减轻处罚或者免除处罚 | execution | 条件：行贿人在被追诉前主动交待行贿行为；时间：被追诉前 |
| 28 | `criminal-law-2009-a165-p0-root-428` | criminal-law-2009 / 165 | corrected | high | penalty / 国有公司、企业的董事、经理 / 处三年以下有期徒刑或者拘役，并处或者单处罚金 | execution | 条件：利用职务便利，自己经营或者为他人经营与其所任职公司、企业同类的营业，获取非法利益；数额巨大 |
| 29 | `criminal-law-2009-a165-p0-root-429` | criminal-law-2009 / 165 | corrected | high | penalty / 国有公司、企业的董事、经理 / 处三年以上七年以下有期徒刑，并处罚金 | execution | 条件：数额特别巨大；继承：428 |
| 30 | `criminal-law-2009-a166-p0-root-430` | criminal-law-2009 / 166 | corrected | high | penalty / 国有公司、企业、事业单位的工作人员 / 处三年以下有期徒刑或者拘役，并处或者单处罚金 | execution | 条件：利用职务便利；实施第一百六十六条所列三项情形之一；使国家利益遭受重大损失 |
| 31 | `criminal-law-2009-a166-p0-root-431` | criminal-law-2009 / 166 | corrected | high | penalty / 国有公司、企业、事业单位的工作人员 / 处三年以上七年以下有期徒刑，并处罚金 | execution | 条件：实施第一百六十六条所列三项情形之一；致使国家利益遭受特别重大损失；继承：430 |
| 32 | `criminal-law-2009-a166-p1-一-432` | criminal-law-2009 / 166 | corrected | high | prohibition / 国有公司、企业、事业单位的工作人员 / 将本单位的盈利业务交由自己的亲友进行经营 | general | 继承：430、431 |
| 33 | `criminal-law-2009-a166-p2-二-433` | criminal-law-2009 / 166 | corrected | high | prohibition / 国有公司、企业、事业单位的工作人员 / 以明显高于市场的价格向自己的亲友经营管理的单位采购商品，或者以明显低于市场的价格向自己的亲友经营管理的单位销售商品 | general | 继承：430、431 |
| 34 | `criminal-law-2009-a166-p3-三-434` | criminal-law-2009 / 166 | corrected | high | prohibition / 国有公司、企业、事业单位的工作人员 / 向自己的亲友经营管理的单位采购不合格商品 | general | 继承：430、431 |
| 35 | `criminal-law-2009-a167-p0-root-435` | criminal-law-2009 / 167 | corrected | high | penalty / 国有公司、企业、事业单位直接负责的主管人员 / 处三年以下有期徒刑或者拘役 | execution | 条件：在签订、履行合同过程中，因严重不负责任被诈骗；致使国家利益遭受重大损失 |
| 36 | `criminal-law-2009-a167-p0-root-436` | criminal-law-2009 / 167 | corrected | high | penalty / 国有公司、企业、事业单位直接负责的主管人员 / 处三年以上七年以下有期徒刑 | execution | 条件：致使国家利益遭受特别重大损失；继承：435 |
| 37 | `criminal-law-2009-a168-p0-root-437` | criminal-law-2009 / 168 | corrected | high | penalty / 国有公司、企业直接负责的主管人员 / 处三年以下有期徒刑或者拘役 | execution | 条件：徇私舞弊，造成国有公司、企业破产或者严重亏损；致使国家利益遭受重大损失 |
| 38 | `criminal-law-2009-a169-p0-root-438` | criminal-law-2009 / 169 | corrected | high | penalty / 国有公司、企业或者其上级主管部门直接负责的主管人员 / 处三年以下有期徒刑或者拘役 | execution | 条件：徇私舞弊，将国有资产低价折股或者低价出售；致使国家利益遭受重大损失 |
| 39 | `criminal-law-2009-a169-p0-root-439` | criminal-law-2009 / 169 | corrected | high | penalty / 国有公司、企业或者其上级主管部门直接负责的主管人员 / 处三年以上七年以下有期徒刑 | execution | 条件：致使国家利益遭受特别重大损失；继承：438 |
| 40 | `criminal-law-2009-a170-p0-root-440` | criminal-law-2009 / 170 | corrected | high | penalty / 伪造货币的人 / 处三年以上十年以下有期徒刑，并处五万元以上五十万元以下罚金 | execution | 条件：伪造货币 |
| 41 | `criminal-law-2009-a170-p0-root-441` | criminal-law-2009 / 170 | corrected | high | penalty / 伪造货币的人 / 处十年以上有期徒刑、无期徒刑或者死刑，并处五万元以上五十万元以下罚金或者没收财产 | execution | 条件：伪造货币集团的首要分子，或者伪造货币数额特别巨大，或者有其他特别严重情节；继承：440 |
| 42 | `criminal-law-2009-a170-p1-一-442` | criminal-law-2009 / 170 | rejected | high | 仅为加重情形清单成员“伪造货币集团的首要分子”，无独立规范谓语；已并入441的择一条件。 |  | 无独立规范；并入441。 |
| 43 | `criminal-law-2009-a170-p2-二-443` | criminal-law-2009 / 170 | rejected | high | 仅为加重情形清单成员“伪造货币数额特别巨大”，无独立规范谓语；已并入441的择一条件。 |  | 无独立规范；并入441。 |
| 44 | `criminal-law-2009-a170-p3-三-444` | criminal-law-2009 / 170 | rejected | high | 仅为加重情形清单成员“有其他特别严重情节”，无独立规范谓语；已并入441的择一条件。 |  | 无独立规范；并入441。 |
| 45 | `criminal-law-2009-a171-p0-root-445` | criminal-law-2009 / 171 | corrected | high | penalty / 出售、购买、运输伪造货币的人 / 处三年以下有期徒刑或者拘役，并处二万元以上二十万元以下罚金 | execution | 条件：出售、购买伪造的货币或者明知是伪造的货币而运输；数额较大 |
| 46 | `criminal-law-2009-a171-p0-root-446` | criminal-law-2009 / 171 | corrected | high | penalty / 出售、购买、运输伪造货币的人 / 处三年以上十年以下有期徒刑，并处五万元以上五十万元以下罚金 | execution | 条件：数额巨大；继承：445 |
| 47 | `criminal-law-2009-a171-p0-root-447` | criminal-law-2009 / 171 | corrected | high | penalty / 出售、购买、运输伪造货币的人 / 处十年以上有期徒刑或者无期徒刑，并处五万元以上五十万元以下罚金或者没收财产 | execution | 条件：数额特别巨大；继承：445、446 |
| 48 | `criminal-law-2009-a171-p1-root-448` | criminal-law-2009 / 171 | corrected | high | penalty / 银行或者其他金融机构的工作人员 / 处三年以上十年以下有期徒刑，并处二万元以上二十万元以下罚金 | execution | 条件：购买伪造的货币，或者利用职务上的便利，以伪造的货币换取货币 |
| 49 | `criminal-law-2009-a171-p1-root-449` | criminal-law-2009 / 171 | corrected | high | penalty / 银行或者其他金融机构的工作人员 / 处十年以上有期徒刑或者无期徒刑，并处二万元以上二十万元以下罚金或者没收财产 | execution | 条件：数额巨大或者有其他严重情节；继承：448 |
| 50 | `criminal-law-2009-a171-p1-root-450` | criminal-law-2009 / 171 | corrected | high | penalty / 银行或者其他金融机构的工作人员 / 处三年以下有期徒刑或者拘役，并处或者单处一万元以上十万元以下罚金 | execution | 条件：情节较轻；继承：448 |
| 51 | `criminal-law-2009-a171-p2-root-451` | criminal-law-2009 / 171 | corrected | high | penalty / 伪造货币并出售或者运输伪造货币的人 / 依照本法第一百七十条的规定定罪从重处罚 | execution | 条件：伪造货币并出售或者运输伪造的货币；继承：440 |
| 52 | `criminal-law-2009-a172-p0-root-452` | criminal-law-2009 / 172 | corrected | high | penalty / 明知是伪造货币而持有、使用的人 / 处三年以下有期徒刑或者拘役，并处或者单处一万元以上十万元以下罚金 | execution | 条件：明知是伪造的货币而持有、使用；数额较大 |
| 53 | `criminal-law-2009-a172-p0-root-453` | criminal-law-2009 / 172 | corrected | high | penalty / 明知是伪造货币而持有、使用的人 / 处三年以上十年以下有期徒刑，并处二万元以上二十万元以下罚金 | execution | 条件：数额巨大；继承：452 |
| 54 | `criminal-law-2009-a172-p0-root-454` | criminal-law-2009 / 172 | corrected | high | penalty / 明知是伪造货币而持有、使用的人 / 处十年以上有期徒刑，并处五万元以上五十万元以下罚金或者没收财产 | execution | 条件：数额特别巨大；继承：452、453 |
| 55 | `criminal-law-2009-a173-p0-root-455` | criminal-law-2009 / 173 | corrected | high | penalty / 变造货币的人 / 处三年以下有期徒刑或者拘役，并处或者单处一万元以上十万元以下罚金 | execution | 条件：变造货币；数额较大 |
| 56 | `criminal-law-2009-a173-p0-root-456` | criminal-law-2009 / 173 | corrected | high | penalty / 变造货币的人 / 处三年以上十年以下有期徒刑，并处二万元以上二十万元以下罚金 | execution | 条件：数额巨大；继承：455 |
| 57 | `criminal-law-2009-a174-p0-root-457` | criminal-law-2009 / 174 | corrected | high | penalty / 未经批准擅自设立商业银行或者其他金融机构的人 / 处三年以下有期徒刑或者拘役，并处或者单处二万元以上二十万元以下罚金 | execution | 条件：未经中国人民银行批准；擅自设立商业银行或者其他金融机构 |
| 58 | `criminal-law-2009-a174-p0-root-458` | criminal-law-2009 / 174 | corrected | high | penalty / 未经批准擅自设立商业银行或者其他金融机构的人 / 处三年以上十年以下有期徒刑，并处五万元以上五十万元以下罚金 | execution | 条件：情节严重；继承：457 |
| 59 | `criminal-law-2009-a174-p1-root-459` | criminal-law-2009 / 174 | corrected | high | penalty / 伪造、变造、转让商业银行或者其他金融机构经营许可证的人 / 依照前款的规定处罚 | execution | 条件：伪造、变造、转让商业银行或者其他金融机构经营许可证；继承：457、458 |
| 60 | `criminal-law-2009-a174-p2-root-460` | criminal-law-2009 / 174 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照第一款的规定处罚 | execution | 条件：单位犯前两款罪；继承：457、458、459 |
| 61 | `criminal-law-2009-a175-p0-root-461` | criminal-law-2009 / 175 | corrected | high | penalty / 套取金融机构信贷资金高利转贷他人的人 / 处三年以下有期徒刑或者拘役，并处违法所得一倍以上五倍以下罚金 | execution | 条件：以转贷牟利为目的；套取金融机构信贷资金高利转贷他人；违法所得数额较大 |
| 62 | `criminal-law-2009-a175-p0-root-462` | criminal-law-2009 / 175 | corrected | high | penalty / 套取金融机构信贷资金高利转贷他人的人 / 处三年以上七年以下有期徒刑，并处违法所得一倍以上五倍以下罚金 | execution | 条件：数额巨大；继承：461 |
| 63 | `criminal-law-2009-a175-p1-root-463` | criminal-law-2009 / 175 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员处三年以下有期徒刑或者拘役 | execution | 条件：单位犯前款罪；继承：461、462 |
| 64 | `criminal-law-2009-a176-p0-root-464` | criminal-law-2009 / 176 | corrected | high | penalty / 非法吸收公众存款或者变相吸收公众存款的人 / 处三年以下有期徒刑或者拘役，并处或者单处二万元以上二十万元以下罚金 | execution | 条件：非法吸收公众存款或者变相吸收公众存款；扰乱金融秩序 |
| 65 | `criminal-law-2009-a176-p0-root-465` | criminal-law-2009 / 176 | corrected | high | penalty / 非法吸收公众存款或者变相吸收公众存款的人 / 处三年以上十年以下有期徒刑，并处五万元以上五十万元以下罚金 | execution | 条件：数额巨大或者有其他严重情节；继承：464 |
| 66 | `criminal-law-2009-a176-p1-root-466` | criminal-law-2009 / 176 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前款的规定处罚 | execution | 条件：单位犯前款罪；继承：464、465 |
| 67 | `criminal-law-2009-a177-p0-root-467` | criminal-law-2009 / 177 | corrected | high | penalty / 伪造、变造金融票证的人 / 处五年以下有期徒刑或者拘役，并处或者单处二万元以上二十万元以下罚金 | execution | 条件：实施第一百七十七条所列四项行为之一 |
| 68 | `criminal-law-2009-a177-p0-root-468` | criminal-law-2009 / 177 | corrected | high | penalty / 伪造、变造金融票证的人 / 处五年以上十年以下有期徒刑，并处五万元以上五十万元以下罚金 | execution | 条件：情节严重；继承：467 |
| 69 | `criminal-law-2009-a177-p0-root-469` | criminal-law-2009 / 177 | corrected | high | penalty / 伪造、变造金融票证的人 / 处十年以上有期徒刑或者无期徒刑，并处五万元以上五十万元以下罚金或者没收财产 | execution | 条件：情节特别严重；继承：467、468 |
| 70 | `criminal-law-2009-a177-p1-一-470` | criminal-law-2009 / 177 | corrected | high | prohibition / 伪造、变造金融票证的人 / 伪造、变造汇票、本票、支票 | general | 继承：467、468、469 |
| 71 | `criminal-law-2009-a177-p2-二-471` | criminal-law-2009 / 177 | corrected | high | prohibition / 伪造、变造金融票证的人 / 伪造、变造委托收款凭证、汇款凭证、银行存单等其他银行结算凭证 | general | 继承：467、468、469 |
| 72 | `criminal-law-2009-a177-p3-三-472` | criminal-law-2009 / 177 | corrected | high | prohibition / 伪造、变造金融票证的人 / 伪造、变造信用证或者附随的单据、文件 | general | 继承：467、468、469 |
| 73 | `criminal-law-2009-a177-p4-四-473` | criminal-law-2009 / 177 | corrected | high | prohibition / 伪造、变造金融票证的人 / 伪造信用卡 | general | 继承：467、468、469 |
| 74 | `criminal-law-2009-a177-p5-root-474` | criminal-law-2009 / 177 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前款的规定处罚 | execution | 条件：单位犯前款罪；继承：467、468、469、470、471、472、473 |
| 75 | `criminal-law-2009-a178-p0-root-475` | criminal-law-2009 / 178 | corrected | high | penalty / 伪造、变造国库券或者国家发行的其他有价证券的人 / 处三年以下有期徒刑或者拘役，并处或者单处二万元以上二十万元以下罚金 | execution | 条件：伪造、变造国库券或者国家发行的其他有价证券；数额较大 |
| 76 | `criminal-law-2009-a178-p0-root-476` | criminal-law-2009 / 178 | corrected | high | penalty / 伪造、变造国库券或者国家发行的其他有价证券的人 / 处三年以上十年以下有期徒刑，并处五万元以上五十万元以下罚金 | execution | 条件：数额巨大；继承：475 |
| 77 | `criminal-law-2009-a178-p0-root-477` | criminal-law-2009 / 178 | corrected | high | penalty / 伪造、变造国库券或者国家发行的其他有价证券的人 / 处十年以上有期徒刑或者无期徒刑，并处五万元以上五十万元以下罚金或者没收财产 | execution | 条件：数额特别巨大；继承：475、476 |
| 78 | `criminal-law-2009-a178-p1-root-478` | criminal-law-2009 / 178 | corrected | high | penalty / 伪造、变造股票或者公司、企业债券的人 / 处三年以下有期徒刑或者拘役，并处或者单处一万元以上十万元以下罚金 | execution | 条件：伪造、变造股票或者公司、企业债券；数额较大 |
| 79 | `criminal-law-2009-a178-p1-root-479` | criminal-law-2009 / 178 | corrected | high | penalty / 伪造、变造股票或者公司、企业债券的人 / 处三年以上十年以下有期徒刑，并处二万元以上二十万元以下罚金 | execution | 条件：数额巨大；继承：478 |
| 80 | `criminal-law-2009-a178-p2-root-480` | criminal-law-2009 / 178 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员依照前两款的规定处罚 | execution | 条件：单位犯前两款罪；继承：475、476、477、478、479 |
| 81 | `criminal-law-2009-a179-p0-root-481` | criminal-law-2009 / 179 | corrected | high | penalty / 未经批准擅自发行股票或者公司、企业债券的人 / 处五年以下有期徒刑或者拘役，并处或者单处非法募集资金金额百分之一以上百分之五以下罚金 | execution | 条件：未经国家有关主管部门批准；擅自发行股票或者公司、企业债券；数额巨大、后果严重或者有其他严重情节 |
| 82 | `criminal-law-2009-a179-p1-root-482` | criminal-law-2009 / 179 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员处五年以下有期徒刑或者拘役 | execution | 条件：单位犯前款罪；继承：481 |
| 83 | `criminal-law-2009-a180-p0-root-483` | criminal-law-2009 / 180 | corrected | high | penalty / 证券交易内幕信息的知情人员或者非法获取证券交易内幕信息的人员 / 处五年以下有期徒刑或者拘役，并处或者单处违法所得一倍以上五倍以下罚金 | execution | 条件：在涉及证券的发行、交易或者其他对证券的价格有重大影响的信息尚未公开前；买入或者卖出该证券，或者泄露该信息；情节严重 |
| 84 | `criminal-law-2009-a180-p0-root-484` | criminal-law-2009 / 180 | corrected | high | penalty / 证券交易内幕信息的知情人员或者非法获取证券交易内幕信息的人员 / 处五年以上十年以下有期徒刑，并处违法所得一倍以上五倍以下罚金 | execution | 条件：情节特别严重；继承：483 |
| 85 | `criminal-law-2009-a180-p1-root-485` | criminal-law-2009 / 180 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员处五年以下有期徒刑或者拘役 | execution | 条件：单位犯前款罪；继承：483、484 |
| 86 | `criminal-law-2009-a180-p2-root-486` | criminal-law-2009 / 180 | corrected | high | definition / 未标明 / 内幕信息的范围依照法律、行政法规的规定确定 | general | 无条件/继承/时间限定 |
| 87 | `criminal-law-2009-a180-p3-root-487` | criminal-law-2009 / 180 | corrected | high | definition / 未标明 / 知情人员的范围依照法律、行政法规的规定确定 | general | 无条件/继承/时间限定 |
| 88 | `criminal-law-2009-a181-p0-root-488` | criminal-law-2009 / 181 | corrected | high | penalty / 编造并且传播影响证券交易的虚假信息的人 / 处五年以下有期徒刑或者拘役，并处或者单处一万元以上十万元以下罚金 | execution | 条件：编造并且传播影响证券交易的虚假信息；扰乱证券交易市场；造成严重后果 |
| 89 | `criminal-law-2009-a181-p1-root-489` | criminal-law-2009 / 181 | corrected | high | penalty / 证券交易所、证券公司的从业人员，证券业协会或者证券管理部门的工作人员 / 处五年以下有期徒刑或者拘役，并处或者单处一万元以上十万元以下罚金 | execution | 条件：故意提供虚假信息或者伪造、变造、销毁交易记录；诱骗投资者买卖证券；造成严重后果 |
| 90 | `criminal-law-2009-a181-p1-root-490` | criminal-law-2009 / 181 | corrected | high | penalty / 证券交易所、证券公司的从业人员，证券业协会或者证券管理部门的工作人员 / 处五年以上十年以下有期徒刑，并处二万元以上二十万元以下罚金 | execution | 条件：情节特别恶劣；继承：489 |
| 91 | `criminal-law-2009-a181-p2-root-491` | criminal-law-2009 / 181 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员处五年以下有期徒刑或者拘役 | execution | 条件：单位犯前两款罪；继承：488、489、490 |
| 92 | `criminal-law-2009-a182-p0-root-492` | criminal-law-2009 / 182 | corrected | high | penalty / 操纵证券交易价格的人 / 处五年以下有期徒刑或者拘役，并处或者单处违法所得一倍以上五倍以下罚金 | execution | 条件：实施第一百八十二条所列四项行为之一；获取不正当利益或者转嫁风险；情节严重 |
| 93 | `criminal-law-2009-a182-p1-一-493` | criminal-law-2009 / 182 | corrected | high | prohibition / 操纵证券交易价格的人 / 单独或者合谋，集中资金优势、持股优势或者利用信息优势联合或者连续买卖，操纵证券交易价格 | general | 继承：492 |
| 94 | `criminal-law-2009-a182-p2-二-494` | criminal-law-2009 / 182 | corrected | high | prohibition / 操纵证券交易价格的人 / 与他人串通，以事先约定的时间、价格和方式相互进行证券交易，或者相互买卖并不持有的证券，影响证券交易价格或者证券交易量 | general | 继承：492 |
| 95 | `criminal-law-2009-a182-p3-三-495` | criminal-law-2009 / 182 | corrected | high | prohibition / 操纵证券交易价格的人 / 以自己为交易对象，进行不转移证券所有权的自买自卖，影响证券交易价格或者证券交易量 | general | 继承：492 |
| 96 | `criminal-law-2009-a182-p4-四-496` | criminal-law-2009 / 182 | corrected | high | prohibition / 操纵证券交易价格的人 / 以其他方法操纵证券交易价格 | general | 继承：492 |
| 97 | `criminal-law-2009-a182-p5-root-497` | criminal-law-2009 / 182 | corrected | high | penalty / 单位及其直接负责的主管人员和其他直接责任人员 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员处五年以下有期徒刑或者拘役 | execution | 条件：单位犯前款罪；继承：492、493、494、495、496 |
| 98 | `criminal-law-2009-a183-p0-root-498` | criminal-law-2009 / 183 | corrected | high | penalty / 保险公司的工作人员 / 依照本法第二百七十一条的规定定罪处罚 | execution | 条件：利用职务上的便利；故意编造未曾发生的保险事故进行虚假理赔；骗取保险金归自己所有 |
| 99 | `criminal-law-2009-a183-p1-root-499` | criminal-law-2009 / 183 | corrected | high | penalty / 国有保险公司工作人员和国有保险公司委派到非国有保险公司从事公务的人员 / 依照本法第三百八十二条、第三百八十三条的规定定罪处罚 | execution | 条件：有前款行为；继承：498 |
| 100 | `criminal-law-2009-a184-p0-root-500` | criminal-law-2009 / 184 | corrected | high | penalty / 银行或者其他金融机构的工作人员 / 依照本法第一百六十三条的规定定罪处罚 | execution | 条件：在金融业务活动中索取他人财物或者非法收受他人财物，为他人谋取利益；违反国家规定，收受各种名义的回扣、手续费，归个人所有；继承：420、421、422、423 |

## 五、校验结论

- 100/100 norm_id 全覆盖，无重复、无遗漏；每行均含规定字段。
- 97条 corrected、3条 rejected；无 confirmed_correct、无 needs_legal_review。
- 97个修正模板ID唯一；继承引用均存在且无自引用。
- 原引文100/100通过 normalized/inventory 双重子串校验；唯一扩展引文为第441条合并清单。
- 输出文件：[norm-c105.jsonl](<reviews/round2/norm-review/results/norm-c105.jsonl>)、[norm-c105.md](<reviews/round2/norm-review/results/norm-c105.md>)。
