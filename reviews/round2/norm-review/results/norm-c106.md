# norm-c106 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c106.jsonl` 全部 **100** 个实例，norm_id 为 `criminal-law-2009-a184-p1-root-501` 至 `criminal-law-2009-a205-p1-root-600`。切片从第184条第二款开始，至第205条第二款结束；为本轮上下文完整读取了 normalized 第184—205条，但未把切片外的第184条第一款、第205条第三、四款扩写为新增实例。
- 原文依据：逐条读取 `data/normalized/criminal-law-2009.json` 第184—205条。程序校验确认 **100/100 quote 与对应条文连续原文逐字一致**，故所有 `corrected_quote` 均为 null。
- 库存核对：逐条比对 `data/semantic/inventory_v2.json` 对应 template、applicability、span、inherited_from、table；compact 切片字段与 inventory 一致（conditions 仅存储形式不同）。100条均为 `region=main`、`table={}`。
- 专家意见：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。major 两项缺陷针对劳动合同法、立法法，不直接涉及本切片；沿用其“主体不得由规制对象替代、动作不得为条号/整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 中刑法2009的27个隔离碎片均属第452条附件一、二（2个应恢复规范、25个证据成员），**不在本切片，无需恢复 skipped fragment**。
- 版本边界：仅复核仓内2009年 normalized 文本，不把后续修正案内容倒灌入本版本。
- 官方来源：全国人大法律法规数据库《中华人民共和国刑法》<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=2c909fdd678bf17901678bf6922504bf>。

## 二、判定口径

1. **模态**：规定犯罪构成并配置刑罚的主句和刑档为 `penalty`；“依照……规定处罚/定罪处罚”“数罪并罚”“累计数额计算”为 `procedure`；第186条关系人范围、第196条恶意透支为 `definition`。
2. **主体**：只写入条文实际行为人/受罚单位。银行、国家、组织、信用卡、出口退税款等多为机构语境、受害法益或行为对象，不能替代行为人；单位条款不能漏单位而仅标“人员”。
3. **动作与后果**：action_key 去除条号、项号、主体和刑罚，保留构成行为；完整 quote 保存在 action_text；处刑、罚金、没收财产、参照处罚写入 consequence。
4. **条件与继承**：目的、手段、数额、危害结果、加重情节和枚举情形分别进入 conditions。加重档继承基本档；跨款/跨条引用按实际范围继承。第191、193、194、195、196、198条的枚举项拒绝独立成例，全部合并入对应主规则 conditions。
5. **时间与阶段**：刑期写入 time_scope，并保留“以上/以下”及无期、死刑；本切片均属分则犯罪与刑罚的一般法律责任，stage 统一为 `general`，不是行政 service 或刑罚 execution。
6. **拆分/合并/拒绝**：28个枚举实例拒绝并合并；其余72条修正。单位罚金与人员刑罚、同一句内的复合手段保留为一条完整 consequence，不在本轮100行覆盖之外擅自新增实例。第184条第二款继承的 norm 500 属切片外但在 inventory 中存在。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| 复核实例 | 100 | 100% |
| confirmed_correct | 0 | 0% |
| corrected | 72 | 72% |
| rejected | 28 | 28% |
| needs_legal_review | 0 | 0% |

置信度：high **100**，medium **0**，low **0**。所有判断均能由仓内2009年条文确定；历史版本效力不在本轮实体判断范围内。

## 四、拒绝并合并的枚举实例

| norm_id | 条/款/项 | 处理 |
|---|---|---|
| criminal-law-2009-a191-p1-一-522 | 191/p1/一 | 并入520—521的conditions |
| criminal-law-2009-a191-p2-二-523 | 191/p2/二 | 并入520—521的conditions |
| criminal-law-2009-a191-p3-三-524 | 191/p3/三 | 并入520—521的conditions |
| criminal-law-2009-a191-p4-四-525 | 191/p4/四 | 并入520—521的conditions |
| criminal-law-2009-a191-p5-五-526 | 191/p5/五 | 并入520—521的conditions |
| criminal-law-2009-a193-p1-一-534 | 193/p1/一 | 并入531—533的conditions |
| criminal-law-2009-a193-p2-二-535 | 193/p2/二 | 并入531—533的conditions |
| criminal-law-2009-a193-p3-三-536 | 193/p3/三 | 并入531—533的conditions |
| criminal-law-2009-a193-p4-四-537 | 193/p4/四 | 并入531—533的conditions |
| criminal-law-2009-a193-p5-五-538 | 193/p5/五 | 并入531—533的conditions |
| criminal-law-2009-a194-p1-一-542 | 194/p1/一 | 并入539—541的conditions |
| criminal-law-2009-a194-p2-二-543 | 194/p2/二 | 并入539—541的conditions |
| criminal-law-2009-a194-p3-三-544 | 194/p3/三 | 并入539—541的conditions |
| criminal-law-2009-a194-p4-四-545 | 194/p4/四 | 并入539—541的conditions |
| criminal-law-2009-a194-p5-五-546 | 194/p5/五 | 并入539—541的conditions |
| criminal-law-2009-a195-p1-一-551 | 195/p1/一 | 并入548—550的conditions |
| criminal-law-2009-a195-p2-二-552 | 195/p2/二 | 并入548—550的conditions |
| criminal-law-2009-a195-p3-三-553 | 195/p3/三 | 并入548—550的conditions |
| criminal-law-2009-a195-p4-四-554 | 195/p4/四 | 并入548—550的conditions |
| criminal-law-2009-a196-p1-一-558 | 196/p1/一 | 并入555—557的conditions |
| criminal-law-2009-a196-p2-二-559 | 196/p2/二 | 并入555—557的conditions |
| criminal-law-2009-a196-p3-三-560 | 196/p3/三 | 并入555—557的conditions |
| criminal-law-2009-a196-p4-四-561 | 196/p4/四 | 并入555—557的conditions |
| criminal-law-2009-a198-p1-一-570 | 198/p1/一 | 并入567—569的conditions |
| criminal-law-2009-a198-p2-二-571 | 198/p2/二 | 并入567—569的conditions |
| criminal-law-2009-a198-p3-三-572 | 198/p3/三 | 并入567—569的conditions |
| criminal-law-2009-a198-p4-四-573 | 198/p4/四 | 并入567—569的conditions |
| criminal-law-2009-a198-p5-五-574 | 198/p5/五 | 并入567—569的conditions |

## 五、重点修复

- **主体错绑**：501、503不能标“机构”；504—518的银行金融机构条款主体应为工作人员；520—521的“组织”是明知对象；531—533的银行是诈骗对象；547的银行结算凭证、563的信用卡、564—566的国家、580的国家、592—594的国家、600的国家均非犯罪主体。
- **动作整句与残片**：去除所有条号、项号和刑罚拼接；520—521、531—533、539—541、548—550、555—557、567—569不得只保留“有下列情形之一”。
- **模态/阶段**：原 other/execution/service 混用，统一按 penalty、procedure、definition 区分，stage 统一为 general；562定义清除枚举继承和自指条件。
- **条件污染与遗漏**：28个枚举项全部恢复至主规则；504—507、510—511、513—514、516—517分别继承基本刑档；509不再把整句作为自身条件。
- **继承错误**：503继承502；508继承504—507；512继承510—511；515继承513—514；518继承516—517；532—533、540—541、549—550、556—557、568—569、577—578、582—583、585、589、591、593—594、598—599补全加重档继承；547继承539—541；575继承567；586—587按实际范围继承；595—596均继承592—594；580—581继承528、539、548；600继承597—599。
- **时间范围**：将“五年”修正为“五年以下/五年以上/五年以上十年以下”等精确区间；530、541、550、557、566、594、599区分十年以上与无期；569、578、583、585、591、598、600不得擅加条文中没有的刑种。
- **table/quote**：100/100 quote 精确匹配，table 均为空且 region=main，无需 corrected_quote 或表格重建。

## 六、建议回归断言

1. 第184—189条金融机构工作人员条款的 actor_role 不得为“银行”“机构”；单位条款必须含“单位”。
2. 第191、193、194、195、196、198条的枚举项不得独立成规范，必须完整进入主规则 conditions。
3. 第186条第三款、第196条第五款模态为 definition，stage=general，不得保留整句自指条件。
4. 第196条第六款主体不得为银行；第197、199、204、205条涉及国家法益的条款主体不得为国家。
5. 第198条第六款继承567，不继承被拒绝的573—574；第204条第二款后句596的“前款”指第一款，应继承592—594而非595。
6. 第199、200条跨条继承528、539、548；第205条第二款600继承597—599。
7. 第201条 stage 不得为 service；587主体必须同时覆盖纳税人和扣缴义务人。
8. 所有 time_scope 必须保留条文“以上/以下”边界，不得把无期简化为十年。

## 七、逐条覆盖索引

下表列出全部100条；每条完整修正模板、适用条件、继承、证据和官方链接见同目录 `norm-c106.jsonl`。

| # | norm_id | 条/款/项 | verdict | 核心修复 |
|---:|---|---|---|---|
| 1 | criminal-law-2009-a184-p1-root-501 | 184/p1 | corrected | procedure；主体=国有金融机构工作人员和国有金融机构委派到非国有金融机构从事公务的人员；动作=实施前款行为；时间=无；修正继承=criminal-law-2009-a184-p0-root-500 |
| 2 | criminal-law-2009-a185-p0-root-502 | 185/p0 | corrected | procedure；主体=银行或者其他金融机构的工作人员；动作=利用职务上的便利，挪用本单位或者客户资金；时间=无 |
| 3 | criminal-law-2009-a185-p1-root-503 | 185/p1 | corrected | procedure；主体=国有金融机构工作人员和国有金融机构委派到非国有金融机构从事公务的人员；动作=实施前款行为；时间=无；修正继承=criminal-law-2009-a185-p0-root-502 |
| 4 | criminal-law-2009-a186-p0-root-504 | 186/p0 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=违反法律、行政法规规定，向关系人发放信用贷款或者发放担保贷款的条件优于其他借款人同类贷款的条件，造成较大损失；时间=五年以下 |
| 5 | criminal-law-2009-a186-p0-root-505 | 186/p0 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=违反法律、行政法规规定，向关系人发放信用贷款或者发放担保贷款的条件优于其他借款人同类贷款的条件，造成重大损失；时间=五年以上；修正继承=criminal-law-2009-a186-p0-root-504 |
| 6 | criminal-law-2009-a186-p1-root-506 | 186/p1 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=违反法律、行政法规规定，向关系人以外的其他人发放贷款，造成重大损失；时间=五年以下 |
| 7 | criminal-law-2009-a186-p1-root-507 | 186/p1 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=违反法律、行政法规规定，向关系人以外的其他人发放贷款，造成特别重大损失；时间=五年以上；修正继承=criminal-law-2009-a186-p1-root-506 |
| 8 | criminal-law-2009-a186-p2-root-508 | 186/p2 | corrected | procedure；主体=单位；动作=单位犯前两款罪；时间=无；修正继承=criminal-law-2009-a186-p0-root-504、criminal-law-2009-a186-p0-root-505、criminal-law-2009-a186-p1-root-506、criminal-law-2009-a186-p1-root-507 |
| 9 | criminal-law-2009-a186-p3-root-509 | 186/p3 | corrected | definition；主体=未标明；动作=关系人的范围依照《中华人民共和国商业银行法》和有关金融法规确定；时间=无 |
| 10 | criminal-law-2009-a187-p0-root-510 | 187/p0 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=以牟利为目的，采取吸收客户资金不入帐的方式，将资金用于非法拆借、发放贷款，造成重大损失；时间=五年以下 |
| 11 | criminal-law-2009-a187-p0-root-511 | 187/p0 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=以牟利为目的，采取吸收客户资金不入帐的方式，将资金用于非法拆借、发放贷款，造成特别重大损失；时间=五年以上；修正继承=criminal-law-2009-a187-p0-root-510 |
| 12 | criminal-law-2009-a187-p1-root-512 | 187/p1 | corrected | procedure；主体=单位；动作=单位犯前款罪；时间=无；修正继承=criminal-law-2009-a187-p0-root-510、criminal-law-2009-a187-p0-root-511 |
| 13 | criminal-law-2009-a188-p0-root-513 | 188/p0 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=违反规定，为他人出具信用证或者其他保函、票据、存单、资信证明，造成较大损失；时间=五年以下 |
| 14 | criminal-law-2009-a188-p0-root-514 | 188/p0 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=违反规定，为他人出具信用证或者其他保函、票据、存单、资信证明，造成重大损失；时间=五年以上；修正继承=criminal-law-2009-a188-p0-root-513 |
| 15 | criminal-law-2009-a188-p1-root-515 | 188/p1 | corrected | procedure；主体=单位；动作=单位犯前款罪；时间=无；修正继承=criminal-law-2009-a188-p0-root-513、criminal-law-2009-a188-p0-root-514 |
| 16 | criminal-law-2009-a189-p0-root-516 | 189/p0 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=在票据业务中，对违反票据法规定的票据予以承兑、付款或者保证，造成重大损失；时间=五年以下 |
| 17 | criminal-law-2009-a189-p0-root-517 | 189/p0 | corrected | penalty；主体=银行或者其他金融机构的工作人员；动作=在票据业务中，对违反票据法规定的票据予以承兑、付款或者保证，造成特别重大损失；时间=五年以上；修正继承=criminal-law-2009-a189-p0-root-516 |
| 18 | criminal-law-2009-a189-p1-root-518 | 189/p1 | corrected | procedure；主体=单位；动作=单位犯前款罪；时间=无；修正继承=criminal-law-2009-a189-p0-root-516、criminal-law-2009-a189-p0-root-517 |
| 19 | criminal-law-2009-a190-p0-root-519 | 190/p0 | corrected | penalty；主体=国有公司、企业或者其他国有单位；动作=违反国家规定，擅自将外汇存放境外或者将境内的外汇非法转移到境外，情节严重；时间=五年以下 |
| 20 | criminal-law-2009-a191-p0-root-520 | 191/p0 | corrected | penalty；主体=未标明；动作=明知是毒品犯罪、黑社会性质的组织犯罪、走私犯罪的违法所得及其产生的收益，为掩饰、隐瞒其来源和性质，实施第191条列举行为之一；时间=五年以下 |
| 21 | criminal-law-2009-a191-p0-root-521 | 191/p0 | corrected | penalty；主体=未标明；动作=明知是毒品犯罪、黑社会性质的组织犯罪、走私犯罪的违法所得及其产生的收益，为掩饰、隐瞒其来源和性质，实施第191条列举行为之一，且情节严重；时间=五年以上十年以下；修正继承=criminal-law-2009-a191-p0-root-520 |
| 22 | criminal-law-2009-a191-p1-一-522 | 191/p1/一 | rejected | 拒绝独立枚举项；并入520—521 conditions |
| 23 | criminal-law-2009-a191-p2-二-523 | 191/p2/二 | rejected | 拒绝独立枚举项；并入520—521 conditions |
| 24 | criminal-law-2009-a191-p3-三-524 | 191/p3/三 | rejected | 拒绝独立枚举项；并入520—521 conditions |
| 25 | criminal-law-2009-a191-p4-四-525 | 191/p4/四 | rejected | 拒绝独立枚举项；并入520—521 conditions |
| 26 | criminal-law-2009-a191-p5-五-526 | 191/p5/五 | rejected | 拒绝独立枚举项；并入520—521 conditions |
| 27 | criminal-law-2009-a191-p6-root-527 | 191/p6 | corrected | penalty；主体=单位；动作=单位犯前款罪；时间=五年以下；修正继承=criminal-law-2009-a191-p0-root-520、criminal-law-2009-a191-p0-root-521 |
| 28 | criminal-law-2009-a192-p0-root-528 | 192/p0 | corrected | penalty；主体=未标明；动作=以非法占有为目的，使用诈骗方法非法集资，数额较大；时间=五年以下 |
| 29 | criminal-law-2009-a192-p0-root-529 | 192/p0 | corrected | penalty；主体=未标明；动作=以非法占有为目的，使用诈骗方法非法集资，且数额巨大或者有其他严重情节；时间=五年以上十年以下；修正继承=criminal-law-2009-a192-p0-root-528 |
| 30 | criminal-law-2009-a192-p0-root-530 | 192/p0 | corrected | penalty；主体=未标明；动作=以非法占有为目的，使用诈骗方法非法集资，且数额特别巨大或者有其他特别严重情节；时间=十年以上或者无期；修正继承=criminal-law-2009-a192-p0-root-529 |
| 31 | criminal-law-2009-a193-p0-root-531 | 193/p0 | corrected | penalty；主体=未标明；动作=以非法占有为目的，诈骗银行或者其他金融机构的贷款，数额较大，实施第193条列举情形之一；时间=五年以下 |
| 32 | criminal-law-2009-a193-p0-root-532 | 193/p0 | corrected | penalty；主体=未标明；动作=以非法占有为目的，诈骗银行或者其他金融机构的贷款，且数额巨大或者有其他严重情节，实施第193条列举情形之一；时间=五年以上十年以下；修正继承=criminal-law-2009-a193-p0-root-531 |
| 33 | criminal-law-2009-a193-p0-root-533 | 193/p0 | corrected | penalty；主体=未标明；动作=以非法占有为目的，诈骗银行或者其他金融机构的贷款，且数额特别巨大或者有其他特别严重情节，实施第193条列举情形之一；时间=十年以上或者无期；修正继承=criminal-law-2009-a193-p0-root-532 |
| 34 | criminal-law-2009-a193-p1-一-534 | 193/p1/一 | rejected | 拒绝独立枚举项；并入531—533 conditions |
| 35 | criminal-law-2009-a193-p2-二-535 | 193/p2/二 | rejected | 拒绝独立枚举项；并入531—533 conditions |
| 36 | criminal-law-2009-a193-p3-三-536 | 193/p3/三 | rejected | 拒绝独立枚举项；并入531—533 conditions |
| 37 | criminal-law-2009-a193-p4-四-537 | 193/p4/四 | rejected | 拒绝独立枚举项；并入531—533 conditions |
| 38 | criminal-law-2009-a193-p5-五-538 | 193/p5/五 | rejected | 拒绝独立枚举项；并入531—533 conditions |
| 39 | criminal-law-2009-a194-p0-root-539 | 194/p0 | corrected | penalty；主体=未标明；动作=实施第194条列举情形之一，进行金融票据诈骗活动，数额较大；时间=五年以下 |
| 40 | criminal-law-2009-a194-p0-root-540 | 194/p0 | corrected | penalty；主体=未标明；动作=实施第194条列举情形之一，进行金融票据诈骗活动，且数额巨大或者有其他严重情节；时间=五年以上十年以下；修正继承=criminal-law-2009-a194-p0-root-539 |
| 41 | criminal-law-2009-a194-p0-root-541 | 194/p0 | corrected | penalty；主体=未标明；动作=实施第194条列举情形之一，进行金融票据诈骗活动，且数额特别巨大或者有其他特别严重情节；时间=十年以上或者无期；修正继承=criminal-law-2009-a194-p0-root-540 |
| 42 | criminal-law-2009-a194-p1-一-542 | 194/p1/一 | rejected | 拒绝独立枚举项；并入539—541 conditions |
| 43 | criminal-law-2009-a194-p2-二-543 | 194/p2/二 | rejected | 拒绝独立枚举项；并入539—541 conditions |
| 44 | criminal-law-2009-a194-p3-三-544 | 194/p3/三 | rejected | 拒绝独立枚举项；并入539—541 conditions |
| 45 | criminal-law-2009-a194-p4-四-545 | 194/p4/四 | rejected | 拒绝独立枚举项；并入539—541 conditions |
| 46 | criminal-law-2009-a194-p5-五-546 | 194/p5/五 | rejected | 拒绝独立枚举项；并入539—541 conditions |
| 47 | criminal-law-2009-a194-p6-root-547 | 194/p6 | corrected | procedure；主体=未标明；动作=使用伪造、变造的委托收款凭证、汇款凭证、银行存单等其他银行结算凭证；时间=无；修正继承=criminal-law-2009-a194-p0-root-539、criminal-law-2009-a194-p0-root-540、criminal-law-2009-a194-p0-root-541 |
| 48 | criminal-law-2009-a195-p0-root-548 | 195/p0 | corrected | penalty；主体=未标明；动作=实施第195条列举情形之一，进行信用证诈骗活动；时间=五年以下 |
| 49 | criminal-law-2009-a195-p0-root-549 | 195/p0 | corrected | penalty；主体=未标明；动作=实施第195条列举情形之一，进行信用证诈骗活动，且数额巨大或者有其他严重情节；时间=五年以上十年以下；修正继承=criminal-law-2009-a195-p0-root-548 |
| 50 | criminal-law-2009-a195-p0-root-550 | 195/p0 | corrected | penalty；主体=未标明；动作=实施第195条列举情形之一，进行信用证诈骗活动，且数额特别巨大或者有其他特别严重情节；时间=十年以上或者无期；修正继承=criminal-law-2009-a195-p0-root-549 |
| 51 | criminal-law-2009-a195-p1-一-551 | 195/p1/一 | rejected | 拒绝独立枚举项；并入548—550 conditions |
| 52 | criminal-law-2009-a195-p2-二-552 | 195/p2/二 | rejected | 拒绝独立枚举项；并入548—550 conditions |
| 53 | criminal-law-2009-a195-p3-三-553 | 195/p3/三 | rejected | 拒绝独立枚举项；并入548—550 conditions |
| 54 | criminal-law-2009-a195-p4-四-554 | 195/p4/四 | rejected | 拒绝独立枚举项；并入548—550 conditions |
| 55 | criminal-law-2009-a196-p0-root-555 | 196/p0 | corrected | penalty；主体=未标明；动作=实施第196条列举情形之一，进行信用卡诈骗活动，数额较大；时间=五年以下 |
| 56 | criminal-law-2009-a196-p0-root-556 | 196/p0 | corrected | penalty；主体=未标明；动作=实施第196条列举情形之一，进行信用卡诈骗活动，且数额巨大或者有其他严重情节；时间=五年以上十年以下；修正继承=criminal-law-2009-a196-p0-root-555 |
| 57 | criminal-law-2009-a196-p0-root-557 | 196/p0 | corrected | penalty；主体=未标明；动作=实施第196条列举情形之一，进行信用卡诈骗活动，且数额特别巨大或者有其他特别严重情节；时间=十年以上或者无期；修正继承=criminal-law-2009-a196-p0-root-556 |
| 58 | criminal-law-2009-a196-p1-一-558 | 196/p1/一 | rejected | 拒绝独立枚举项；并入555—557 conditions |
| 59 | criminal-law-2009-a196-p2-二-559 | 196/p2/二 | rejected | 拒绝独立枚举项；并入555—557 conditions |
| 60 | criminal-law-2009-a196-p3-三-560 | 196/p3/三 | rejected | 拒绝独立枚举项；并入555—557 conditions |
| 61 | criminal-law-2009-a196-p4-四-561 | 196/p4/四 | rejected | 拒绝独立枚举项；并入555—557 conditions |
| 62 | criminal-law-2009-a196-p5-root-562 | 196/p5 | corrected | definition；主体=持卡人；动作=恶意透支是指持卡人以非法占有为目的，超过规定限额或者规定期限透支，并且经发卡银行催收后仍不归还的行为；时间=无 |
| 63 | criminal-law-2009-a196-p6-root-563 | 196/p6 | corrected | procedure；主体=未标明；动作=盗窃信用卡并使用；时间=无 |
| 64 | criminal-law-2009-a197-p0-root-564 | 197/p0 | corrected | penalty；主体=未标明；动作=使用伪造、变造的国库券或者国家发行的其他有价证券，进行诈骗活动，数额较大；时间=五年以下 |
| 65 | criminal-law-2009-a197-p0-root-565 | 197/p0 | corrected | penalty；主体=未标明；动作=使用伪造、变造的国库券或者国家发行的其他有价证券，进行诈骗活动，且数额巨大或者有其他严重情节；时间=五年以上十年以下；修正继承=criminal-law-2009-a197-p0-root-564 |
| 66 | criminal-law-2009-a197-p0-root-566 | 197/p0 | corrected | penalty；主体=未标明；动作=使用伪造、变造的国库券或者国家发行的其他有价证券，进行诈骗活动，且数额特别巨大或者有其他特别严重情节；时间=十年以上或者无期；修正继承=criminal-law-2009-a197-p0-root-565 |
| 67 | criminal-law-2009-a198-p0-root-567 | 198/p0 | corrected | penalty；主体=未标明；动作=实施第198条列举情形之一，进行保险诈骗活动，数额较大；时间=五年以下 |
| 68 | criminal-law-2009-a198-p0-root-568 | 198/p0 | corrected | penalty；主体=未标明；动作=实施第198条列举情形之一，进行保险诈骗活动，且数额巨大或者有其他严重情节；时间=五年以上十年以下；修正继承=criminal-law-2009-a198-p0-root-567 |
| 69 | criminal-law-2009-a198-p0-root-569 | 198/p0 | corrected | penalty；主体=未标明；动作=实施第198条列举情形之一，进行保险诈骗活动，且数额特别巨大或者有其他特别严重情节；时间=十年以上；修正继承=criminal-law-2009-a198-p0-root-568 |
| 70 | criminal-law-2009-a198-p1-一-570 | 198/p1/一 | rejected | 拒绝独立枚举项；并入567—569 conditions |
| 71 | criminal-law-2009-a198-p2-二-571 | 198/p2/二 | rejected | 拒绝独立枚举项；并入567—569 conditions |
| 72 | criminal-law-2009-a198-p3-三-572 | 198/p3/三 | rejected | 拒绝独立枚举项；并入567—569 conditions |
| 73 | criminal-law-2009-a198-p4-四-573 | 198/p4/四 | rejected | 拒绝独立枚举项；并入567—569 conditions |
| 74 | criminal-law-2009-a198-p5-五-574 | 198/p5/五 | rejected | 拒绝独立枚举项；并入567—569 conditions |
| 75 | criminal-law-2009-a198-p6-root-575 | 198/p6 | corrected | procedure；主体=投保人、被保险人或者受益人；动作=实施前款第四项、第五项所列行为，同时构成其他犯罪；时间=无；修正继承=criminal-law-2009-a198-p0-root-567 |
| 76 | criminal-law-2009-a198-p7-root-576 | 198/p7 | corrected | penalty；主体=单位；动作=单位犯第一款罪；时间=五年以下；修正继承=criminal-law-2009-a198-p0-root-567 |
| 77 | criminal-law-2009-a198-p7-root-577 | 198/p7 | corrected | penalty；主体=单位；动作=单位犯第一款罪，且数额巨大或者有其他严重情节；时间=五年以上十年以下；修正继承=criminal-law-2009-a198-p7-root-576 |
| 78 | criminal-law-2009-a198-p7-root-578 | 198/p7 | corrected | penalty；主体=单位；动作=单位犯第一款罪，且数额特别巨大或者有其他特别严重情节；时间=十年以上；修正继承=criminal-law-2009-a198-p7-root-577 |
| 79 | criminal-law-2009-a198-p8-root-579 | 198/p8 | corrected | procedure；主体=保险事故的鉴定人、证明人、财产评估人；动作=故意提供虚假的证明文件，为他人诈骗提供条件；时间=无 |
| 80 | criminal-law-2009-a199-p0-root-580 | 199/p0 | corrected | penalty；主体=未标明；动作=犯本节第一百九十二条、第一百九十四条、第一百九十五条规定之罪，数额特别巨大并且给国家和人民利益造成特别重大损失；时间=无期或者死刑；修正继承=criminal-law-2009-a192-p0-root-528、criminal-law-2009-a194-p0-root-539、criminal-law-2009-a195-p0-root-548 |
| 81 | criminal-law-2009-a200-p0-root-581 | 200/p0 | corrected | penalty；主体=单位；动作=单位犯本节第一百九十二条、第一百九十四条、第一百九十五条规定之罪；时间=五年以下；修正继承=criminal-law-2009-a192-p0-root-528、criminal-law-2009-a194-p0-root-539、criminal-law-2009-a195-p0-root-548 |
| 82 | criminal-law-2009-a200-p0-root-582 | 200/p0 | corrected | penalty；主体=单位；动作=单位犯本节第一百九十二条、第一百九十四条、第一百九十五条规定之罪，且数额巨大或者有其他严重情节；时间=五年以上十年以下；修正继承=criminal-law-2009-a200-p0-root-581 |
| 83 | criminal-law-2009-a200-p0-root-583 | 200/p0 | corrected | penalty；主体=单位；动作=单位犯本节第一百九十二条、第一百九十四条、第一百九十五条规定之罪，且数额特别巨大或者有其他特别严重情节；时间=十年以上或者无期；修正继承=criminal-law-2009-a200-p0-root-582 |
| 84 | criminal-law-2009-a201-p0-root-584 | 201/p0 | corrected | penalty；主体=纳税人；动作=采取伪造、变造、隐匿、擅自销毁帐簿、记帐凭证，在帐簿上多列支出或者不列、少列收入，经税务机关通知申报而拒不申报或者进行虚假的纳税申报的手段，不缴或者少缴应纳税款，偷税数额占应纳税额的百分之十以上不满百分之三十并且偷税数额在一万元以上不满十万元，或者因偷税被税务机关给予二次行政处罚又偷税；时间=三年以下 |
| 85 | criminal-law-2009-a201-p0-root-585 | 201/p0 | corrected | penalty；主体=纳税人；动作=采取伪造、变造、隐匿、擅自销毁帐簿、记帐凭证，在帐簿上多列支出或者不列、少列收入，经税务机关通知申报而拒不申报或者进行虚假的纳税申报的手段，不缴或者少缴应纳税款，偷税数额占应纳税额的百分之三十以上并且偷税数额在十万元以上；时间=三年以上七年以下；修正继承=criminal-law-2009-a201-p0-root-584 |
| 86 | criminal-law-2009-a201-p1-root-586 | 201/p1 | corrected | procedure；主体=扣缴义务人；动作=采取前款所列手段，不缴或者少缴已扣、已收税款；时间=无；修正继承=criminal-law-2009-a201-p0-root-584、criminal-law-2009-a201-p0-root-585 |
| 87 | criminal-law-2009-a201-p2-root-587 | 201/p2 | corrected | procedure；主体=纳税人、扣缴义务人；动作=对多次犯有前两款行为且未经处理的，按照累计数额计算；时间=无；修正继承=criminal-law-2009-a201-p0-root-584、criminal-law-2009-a201-p0-root-585、criminal-law-2009-a201-p1-root-586 |
| 88 | criminal-law-2009-a202-p0-root-588 | 202/p0 | corrected | penalty；主体=未标明；动作=以暴力、威胁方法拒不缴纳税款；时间=三年以下 |
| 89 | criminal-law-2009-a202-p0-root-589 | 202/p0 | corrected | penalty；主体=未标明；动作=以暴力、威胁方法拒不缴纳税款，且情节严重；时间=三年以上七年以下；修正继承=criminal-law-2009-a202-p0-root-588 |
| 90 | criminal-law-2009-a203-p0-root-590 | 203/p0 | corrected | penalty；主体=纳税人；动作=欠缴应纳税款，采取转移或者隐匿财产的手段，致使税务机关无法追缴欠缴的税款，数额在一万元以上不满十万元；时间=三年以下 |
| 91 | criminal-law-2009-a203-p0-root-591 | 203/p0 | corrected | penalty；主体=纳税人；动作=欠缴应纳税款，采取转移或者隐匿财产的手段，致使税务机关无法追缴欠缴的税款，数额在十万元以上；时间=三年以上七年以下；修正继承=criminal-law-2009-a203-p0-root-590 |
| 92 | criminal-law-2009-a204-p0-root-592 | 204/p0 | corrected | penalty；主体=未标明；动作=以假报出口或者其他欺骗手段，骗取国家出口退税款，数额较大；时间=五年以下 |
| 93 | criminal-law-2009-a204-p0-root-593 | 204/p0 | corrected | penalty；主体=未标明；动作=以假报出口或者其他欺骗手段，骗取国家出口退税款，且数额巨大或者有其他严重情节；时间=五年以上十年以下；修正继承=criminal-law-2009-a204-p0-root-592 |
| 94 | criminal-law-2009-a204-p0-root-594 | 204/p0 | corrected | penalty；主体=未标明；动作=以假报出口或者其他欺骗手段，骗取国家出口退税款，且数额特别巨大或者有其他特别严重情节；时间=十年以上或者无期；修正继承=criminal-law-2009-a204-p0-root-593 |
| 95 | criminal-law-2009-a204-p1-root-595 | 204/p1 | corrected | procedure；主体=纳税人；动作=缴纳税款后，采取前款规定的欺骗方法，骗取所缴纳的税款；时间=无；修正继承=criminal-law-2009-a204-p0-root-592、criminal-law-2009-a204-p0-root-593、criminal-law-2009-a204-p0-root-594 |
| 96 | criminal-law-2009-a204-p1-root-596 | 204/p1 | corrected | procedure；主体=纳税人；动作=骗取税款超过所缴纳的税款部分；时间=无；修正继承=criminal-law-2009-a204-p0-root-592、criminal-law-2009-a204-p0-root-593、criminal-law-2009-a204-p0-root-594 |
| 97 | criminal-law-2009-a205-p0-root-597 | 205/p0 | corrected | penalty；主体=未标明；动作=虚开增值税专用发票或者虚开用于骗取出口退税、抵扣税款的其他发票；时间=三年以下 |
| 98 | criminal-law-2009-a205-p0-root-598 | 205/p0 | corrected | penalty；主体=未标明；动作=虚开增值税专用发票或者虚开用于骗取出口退税、抵扣税款的其他发票，且虚开的税款数额较大或者有其他严重情节；时间=三年以上十年以下；修正继承=criminal-law-2009-a205-p0-root-597 |
| 99 | criminal-law-2009-a205-p0-root-599 | 205/p0 | corrected | penalty；主体=未标明；动作=虚开增值税专用发票或者虚开用于骗取出口退税、抵扣税款的其他发票，且虚开的税款数额巨大或者有其他特别严重情节；时间=十年以上或者无期；修正继承=criminal-law-2009-a205-p0-root-598 |
| 100 | criminal-law-2009-a205-p1-root-600 | 205/p1 | corrected | penalty；主体=未标明；动作=实施前款行为，骗取国家税款，数额特别巨大，情节特别严重，给国家利益造成特别重大损失；时间=无期或者死刑；修正继承=criminal-law-2009-a205-p0-root-597、criminal-law-2009-a205-p0-root-598、criminal-law-2009-a205-p0-root-599 |

## 八、结论

本切片100条全部覆盖：72条修正、28条拒绝，无确认正确、无待法律仲裁。所有文本引证准确，问题集中在模态/阶段、主体错绑、动作整句、条件遗漏、继承缺失及枚举项误升格。本轮仅写本报告与 `norm-c106.jsonl`，未修改 inventory、黄金集、源码或 normalized 原文。
