# norm-c120 规范实例复核报告

## 1. 范围与方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c120.jsonl`，共100个实例，norm_id唯一。
- 原文依据：`data/normalized/criminal-law-2020.json` 第一百七十七条之一至第一百九十六条；逐字比对相应span。
- 库存依据：`data/semantic/inventory_v2.json` 中对应template、applicability、inherited_from、table。
- 专家材料：已读取`reviews/legal-experts/major-defects.md/json`与`reviews/legal-experts/skipped-fragments.md/json`。两份材料显示v3仍可能存在主体误认、条件丢失、动作残片、阶段误判和附件/表格过度隔离；本切片均位于main正文，不涉及附件或表格误隔离。
- 官方来源： normalized元数据记录的国家法律法规数据库详情页（每行official_url相同）。本轮未以外部网页替代仓库法条，所有裁决以仓库所载法条原文为准。

## 2. 复核口径

1. 犯罪构成规范建模为`prohibition`；刑罚档、从重处罚和单位责任建模为`penalty`；仅规定“依照……定罪处罚/处罚”的转引建模为`effect`；法定范围与术语界定建模为`definition`。
2. 刑法分则规范的适用阶段是法院定罪量刑，故统一使用现有枚举`decision`，不把调查或刑罚执行阶段套用于犯罪构成与刑罚档。
3. 刑期（如三年以上十年以下）与罚金比例属于`consequence`，不是规范的时间适用范围`time_scope`；本切片没有独立生效期、过渡期或时限条件，故`time_scope`全部清空。
4. 列举项是主款行为清单的独立规范成员，保留分项，但必须继承主款构成要件和相应刑罚档，不得串联继承上一项。
5. 单位犯罪条款同时规定单位罚金和责任人员处罚，保留为一个具有复合主体的法定责任规范；如后续schema要求原子化，可在工程层再拆为单位与责任人员两个子实例。
6. `quote`以normalized原文逐字校验；本切片没有改写quote的必要。所有实例`region=main`、`table={}`。

## 3. 统计

| 指标 | 数量 |
|---|---:|
| 实例总数 | 100 |
| confirmed_correct | 0 |
| corrected | 100 |
| rejected | 0 |
| needs_legal_review | 0 |
| quote需纠正 | 0 |
| actor_role需纠正 | 63 |
| 原time_scope需清空 | 44 |
| inherited_from需重建 | 72 |
| confidence=high | 100 |

纠正后模态分布：

| modality | 数量 |
|---|---:|
| prohibition | 51 |
| penalty | 35 |
| effect | 11 |
| definition | 3 |

## 4. 主要缺陷与工程修复清单

1. **刑罚期限误作time_scope**：100条原实例中44条填有刑期；这些值应全部清空，并把刑期、罚金、没收财产等保留在`consequence`。
2. **模态泛化**：把犯罪构成、刑罚档、单位责任、法律效果转引和定义混入`other/procedure`；应分别映射为`prohibition/penalty/effect/definition`。
3. **主体抽取错误**：把国家、公司、银行、机构、组织、人员等审查对象或场景名词当作行为主体；应改为实际犯罪主体、复合责任主体或“未标明”。
4. **动作残片**：`action_key`含条号、项号或整句处罚文本；应去掉条号/项号，把行为本身作为动作，把处罚移入`consequence`。
5. **条件丢失**：多处只剩“有下列情形之一”“下列”或整句混写；应恢复行为清单、数额、情节、结果、目的、时空条件等构成要件。
6. **继承链错误**：并列项串联继承上一项，刑罚档缺失主款继承，转引条款缺失前款语境；应按本报告`corrected_inherited_from`重建。
7. **阶段误判**：`general/investigation/execution`与本切片定罪量刑实质不符；统一为`decision`。
8. **定义主体错误**：内幕信息、知情人员、关系人、恶意透支等定义中出现的名词是定义对象或相对方，不是规范主体。

## 5. 需仲裁清单

- 无实质性法律争议需要升级为`needs_legal_review`。
- 工程口径待schema维护者确认：刑法分则适用阶段使用现有`decision`枚举；单位责任条款暂保留复合主体，若要求原子化可再拆分。该选择不改变本报告关于主体、行为、条件和后果的实质裁决。

## 6. 逐条裁决

| norm_id | verdict | 主要纠正 | confidence |
|---|---|---|---|
| criminal-law-2020-a177之一-p3-三-584 | corrected | prohibition；主体=未标明；动作=使用虚假的身份证明骗领信用卡；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a177之一-p4-四-585 | corrected | prohibition；主体=未标明；动作=出售、购买、为他人提供伪造的信用卡或者以虚假的身份证明骗领的信用卡；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a177之一-p5-root-586 | corrected | effect；主体=未标明；动作=窃取、收买或者非法提供他人信用卡信息资料；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a177之一-p6-root-587 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=对犯第二款罪的银行或者其他金融机构工作人员从重处罚；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a178-p0-root-588 | corrected | prohibition；主体=未标明；动作=伪造、变造国库券或者国家发行的其他有价证券；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a178-p0-root-589 | corrected | penalty；主体=未标明；动作=对伪造、变造国库券或者国家发行的其他有价证券犯罪，在数额巨大时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a178-p0-root-590 | corrected | penalty；主体=未标明；动作=对伪造、变造国库券或者国家发行的其他有价证券犯罪，在数额特别巨大时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a178-p1-root-591 | corrected | prohibition；主体=未标明；动作=伪造、变造股票或者公司、企业债券；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a178-p1-root-592 | corrected | penalty；主体=未标明；动作=对伪造、变造股票或者公司、企业债券犯罪，在数额巨大时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a178-p2-root-593 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前两款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=5项 | high |
| criminal-law-2020-a179-p0-root-594 | corrected | prohibition；主体=未标明；动作=未经国家有关主管部门批准，擅自发行股票或者公司、企业债券；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a179-p1-root-595 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a180-p0-root-596 | corrected | prohibition；主体=证券、期货交易内幕信息的知情人员或者非法获取证券、期货交易内幕信息的人员；动作=在相关信息尚未公开前买卖证券、从事相关期货交易、泄露内幕信息或者明示、暗示他人从事上述交易活动；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a180-p0-root-597 | corrected | penalty；主体=证券、期货交易内幕信息的知情人员或者非法获取证券、期货交易内幕信息的人员；动作=对内幕交易、泄露内幕信息犯罪，在情节特别严重时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a180-p1-root-598 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a180-p2-root-599 | corrected | definition；主体=未标明；动作=界定内幕信息、知情人员的范围；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a180-p3-root-600 | corrected | effect；主体=金融机构从业人员或者有关监管部门、行业协会的工作人员；动作=利用因职务便利获取的其他未公开信息从事或者明示、暗示他人从事相关证券、期货交易；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a181-p0-root-601 | corrected | prohibition；主体=未标明；动作=编造并且传播影响证券、期货交易的虚假信息，扰乱证券、期货交易市场；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a181-p1-root-602 | corrected | prohibition；主体=证券交易所、期货交易所、证券公司、期货经纪公司的从业人员或者证券业协会、期货业协会、证券期货监督管理部门工作人员；动作=故意提供虚假信息或者伪造、变造、销毁交易记录，诱骗投资者买卖证券、期货合约；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a181-p1-root-603 | corrected | penalty；主体=证券交易所、期货交易所、证券公司、期货经纪公司的从业人员或者证券业协会、期货业协会、证券期货监督管理部门工作人员；动作=对诱骗投资者买卖证券、期货的犯罪行为，在情节特别恶劣时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a181-p2-root-604 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前两款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a182-p0-root-605 | corrected | prohibition；主体=未标明；动作=操纵证券、期货市场，影响证券、期货交易价格或者证券、期货交易量；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a182-p0-root-606 | corrected | penalty；主体=未标明；动作=对操纵证券、期货市场犯罪，在情节特别严重时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a182-p1-一-607 | corrected | prohibition；主体=未标明；动作=单独或者合谋，集中资金优势、持股或者持仓优势或者利用信息优势联合或者连续买卖；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a182-p2-二-608 | corrected | prohibition；主体=未标明；动作=与他人串通，以事先约定的时间、价格和方式相互进行证券、期货交易；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a182-p3-三-609 | corrected | prohibition；主体=未标明；动作=在自己实际控制的帐户之间进行证券交易，或者以自己为交易对象，自买自卖期货合约；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a182-p4-四-610 | corrected | prohibition；主体=未标明；动作=不以成交为目的，频繁或者大量申报买入、卖出证券、期货合约并撤销申报；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a182-p5-五-611 | corrected | prohibition；主体=未标明；动作=利用虚假或者不确定的重大信息，诱导投资者进行证券、期货交易；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a182-p6-六-612 | corrected | prohibition；主体=未标明；动作=对证券、证券发行人、期货交易标的公开作出评价、预测或者投资建议，同时进行反向证券交易或者相关期货交易；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a182-p7-七-613 | corrected | prohibition；主体=未标明；动作=以其他方法操纵证券、期货市场；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a182-p8-root-614 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a183-p0-root-615 | corrected | effect；主体=保险公司工作人员；动作=利用职务便利编造未曾发生的保险事故虚假理赔，骗取保险金归自己所有；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a183-p1-root-616 | corrected | effect；主体=国有保险公司工作人员或者国有保险公司委派到非国有保险公司从事公务的人员；动作=对有前款诈骗保险金行为的国有保险公司工作人员或者受委派从事公务人员，依照贪污贿赂犯罪规定定罪处罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a184-p0-root-617 | corrected | effect；主体=银行或者其他金融机构的工作人员；动作=在金融业务活动中索取、非法收受他人财物为他人谋取利益，或者违反国家规定收受回扣、手续费归个人所有；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a184-p1-root-618 | corrected | effect；主体=国有金融机构工作人员或者国有金融机构委派到非国有金融机构从事公务的人员；动作=对有前款收受财物行为的国有金融机构工作人员或者受委派从事公务人员，依照贪污贿赂犯罪规定定罪处罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a185-p0-root-619 | corrected | effect；主体=银行或者其他金融机构的工作人员；动作=利用职务便利挪用本单位或者客户资金；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a185-p1-root-620 | corrected | effect；主体=国有金融机构工作人员或者国有金融机构委派到非国有机构从事公务的人员；动作=对有前款挪用资金行为的国有金融机构工作人员或者受委派从事公务人员，依照贪污贿赂犯罪规定定罪处罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a185之一-p0-root-621 | corrected | prohibition；主体=单位（商业银行等金融机构）；动作=商业银行等金融机构违背受托义务，擅自运用客户资金或者其他委托、信托的财产；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a185之一-p0-root-622 | corrected | penalty；主体=单位（商业银行等金融机构）；动作=对违背受托义务擅自运用客户资金或者委托、信托财产的犯罪，在情节特别严重时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a185之一-p1-root-623 | corrected | effect；主体=社会保障基金管理机构、住房公积金管理机构等公众资金管理机构或者保险公司、保险资产管理公司、证券投资基金管理公司；动作=违反国家规定运用资金；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a186-p0-root-624 | corrected | prohibition；主体=银行或者其他金融机构的工作人员；动作=违反国家规定发放贷款；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a186-p0-root-625 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=对违法发放贷款犯罪，在数额特别巨大或者造成特别重大损失时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a186-p1-root-626 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=对违反国家规定向关系人发放贷款的行为人从重处罚；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a186-p2-root-627 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前两款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a186-p3-root-628 | corrected | definition；主体=未标明；动作=界定关系人的范围；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a187-p0-root-629 | corrected | prohibition；主体=银行或者其他金融机构的工作人员；动作=吸收客户资金不入帐；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a187-p0-root-630 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=对吸收客户资金不入帐犯罪，在数额特别巨大或者造成特别重大损失时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a187-p1-root-631 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a188-p0-root-632 | corrected | prohibition；主体=银行或者其他金融机构的工作人员；动作=违反规定，为他人出具信用证或者其他保函、票据、存单、资信证明；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a188-p0-root-633 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=对违规出具信用证、保函、票据、存单、资信证明犯罪，在情节特别严重时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a188-p1-root-634 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a189-p0-root-635 | corrected | prohibition；主体=银行或者其他金融机构的工作人员；动作=在票据业务中，对违反票据法规定的票据予以承兑、付款或者保证；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a189-p0-root-636 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=对违法承兑、付款或者保证票据犯罪，在造成特别重大损失时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a189-p1-root-637 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a190-p0-root-638 | corrected | prohibition；主体=单位（公司、企业或者其他单位）；动作=违反国家规定，擅自将外汇存放境外或者将境内的外汇非法转移到境外；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a190-p0-root-639 | corrected | penalty；主体=单位（公司、企业或者其他单位）；动作=对逃汇犯罪，在数额巨大或者有其他严重情节时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a191-p0-root-640 | corrected | prohibition；主体=未标明；动作=掩饰、隐瞒特定犯罪所得及其收益的来源和性质；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a191-p0-root-641 | corrected | penalty；主体=未标明；动作=对掩饰、隐瞒犯罪所得及其收益来源和性质的犯罪，在情节严重时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a191-p1-一-642 | corrected | prohibition；主体=未标明；动作=提供资金帐户；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a191-p2-二-643 | corrected | prohibition；主体=未标明；动作=将财产转换为现金、金融票据、有价证券；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a191-p3-三-644 | corrected | prohibition；主体=未标明；动作=通过转帐或者其他支付结算方式转移资金；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a191-p4-四-645 | corrected | prohibition；主体=未标明；动作=跨境转移资产；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a191-p5-五-646 | corrected | prohibition；主体=未标明；动作=以其他方法掩饰、隐瞒犯罪所得及其收益的来源和性质；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a191-p6-root-647 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a192-p0-root-648 | corrected | prohibition；主体=未标明；动作=以非法占有为目的，使用诈骗方法非法集资；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a192-p0-root-649 | corrected | penalty；主体=未标明；动作=对集资诈骗犯罪，在数额巨大或者有其他严重情节时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a192-p1-root-650 | corrected | penalty；主体=单位及其直接负责的主管人员和其他直接责任人员；动作=对犯前款罪的单位判处罚金，并处罚其直接负责的主管人员和其他直接责任人员；阶段=decision；time_scope清空；继承=2项 | high |
| criminal-law-2020-a193-p0-root-651 | corrected | prohibition；主体=未标明；动作=以非法占有为目的，诈骗银行或者其他金融机构的贷款；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a193-p0-root-652 | corrected | penalty；主体=未标明；动作=对贷款诈骗犯罪，在数额巨大或者有其他严重情节时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a193-p0-root-653 | corrected | penalty；主体=未标明；动作=对贷款诈骗犯罪，在数额特别巨大或者有其他特别严重情节时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a193-p1-一-654 | corrected | prohibition；主体=未标明；动作=编造引进资金、项目等虚假理由；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a193-p2-二-655 | corrected | prohibition；主体=未标明；动作=使用虚假的经济合同；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a193-p3-三-656 | corrected | prohibition；主体=未标明；动作=使用虚假的证明文件；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a193-p4-四-657 | corrected | prohibition；主体=未标明；动作=使用虚假的产权证明作担保或者超出抵押物价值重复担保；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a193-p5-五-658 | corrected | prohibition；主体=未标明；动作=以其他方法诈骗贷款；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a194-p0-root-659 | corrected | prohibition；主体=未标明；动作=进行金融票据诈骗活动；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a194-p0-root-660 | corrected | penalty；主体=未标明；动作=对金融票据诈骗犯罪，在数额巨大或者有其他严重情节时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a194-p0-root-661 | corrected | penalty；主体=未标明；动作=对金融票据诈骗犯罪，在数额特别巨大或者有其他特别严重情节时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a194-p1-一-662 | corrected | prohibition；主体=未标明；动作=明知是伪造、变造的汇票、本票、支票而使用；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a194-p2-二-663 | corrected | prohibition；主体=未标明；动作=明知是作废的汇票、本票、支票而使用；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a194-p3-三-664 | corrected | prohibition；主体=未标明；动作=冒用他人的汇票、本票、支票；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a194-p4-四-665 | corrected | prohibition；主体=未标明；动作=签发空头支票或者与其预留印鉴不符的支票，骗取财物；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a194-p5-五-666 | corrected | prohibition；主体=未标明；动作=汇票、本票的出票人签发无资金保证的汇票、本票或者在出票时作虚假记载，骗取财物；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a194-p6-root-667 | corrected | effect；主体=未标明；动作=使用伪造、变造的委托收款凭证、汇款凭证、银行存单等其他银行结算凭证；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a195-p0-root-668 | corrected | prohibition；主体=未标明；动作=进行信用证诈骗活动；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a195-p0-root-669 | corrected | penalty；主体=未标明；动作=对信用证诈骗犯罪，在数额巨大或者有其他严重情节时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a195-p0-root-670 | corrected | penalty；主体=未标明；动作=对信用证诈骗犯罪，在数额特别巨大或者有其他特别严重情节时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a195-p1-一-671 | corrected | prohibition；主体=未标明；动作=使用伪造、变造的信用证或者附随的单据、文件；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a195-p2-二-672 | corrected | prohibition；主体=未标明；动作=使用作废的信用证；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a195-p3-三-673 | corrected | prohibition；主体=未标明；动作=骗取信用证；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a195-p4-四-674 | corrected | prohibition；主体=未标明；动作=以其他方法进行信用证诈骗活动；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a196-p0-root-675 | corrected | prohibition；主体=未标明；动作=进行信用卡诈骗活动；阶段=decision；time_scope清空；继承=0项 | high |
| criminal-law-2020-a196-p0-root-676 | corrected | penalty；主体=未标明；动作=对信用卡诈骗犯罪，在数额巨大或者有其他严重情节时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a196-p0-root-677 | corrected | penalty；主体=未标明；动作=对信用卡诈骗犯罪，在数额特别巨大或者有其他特别严重情节时判处刑罚；阶段=decision；time_scope清空；继承=1项 | high |
| criminal-law-2020-a196-p1-一-678 | corrected | prohibition；主体=未标明；动作=使用伪造的信用卡，或者使用以虚假的身份证明骗领的信用卡；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a196-p2-二-679 | corrected | prohibition；主体=未标明；动作=使用作废的信用卡；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a196-p3-三-680 | corrected | prohibition；主体=未标明；动作=冒用他人信用卡；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a196-p4-四-681 | corrected | prohibition；主体=未标明；动作=恶意透支；阶段=decision；time_scope清空；继承=3项 | high |
| criminal-law-2020-a196-p5-root-682 | corrected | definition；主体=未标明；动作=界定恶意透支；阶段=decision；time_scope清空；继承=4项 | high |
| criminal-law-2020-a196-p6-root-683 | corrected | effect；主体=未标明；动作=盗窃信用卡并使用；阶段=decision；time_scope清空；继承=0项 | high |

## 7. 完整性与边界

- 已机器验证：输入100行、输出100行，norm_id集合完全一致且无重复；每条输出包含要求的九个字段。
- 未修改`inventory_v2.json`、黄金集、normalized原文、源码或Lean文件；仅写入本报告与同名JSONL结果。
