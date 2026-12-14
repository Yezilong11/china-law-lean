# norm-c253 逐条规范复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c253.jsonl](<reviews/round2/norm-review/slices-compact/norm-c253.jsonl>) 的 **100** 个实例：《中华人民共和国野生动物保护法》第51—64条38个实例，以及《中华人民共和国关税法》第1—19条62个实例。
- 原文依据：[野生动物保护法 normalized](<data/normalized/external-audit-ff80818185567186018562ddd6a70690.json>)、[关税法 normalized](<data/normalized/external-audit-ff8081818f197cf0018f1a72b2c801e0.json>)。100/100原引文均为对应条文连续原文；仅关税法第19条主干为合并两项税率成分而扩展 corrected_quote。
- 语义基线：逐条核对 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的template、applicability、span、inherited_from与table；100/100字段与compact切片一致，未发现缺失。两份文档的 skipped_fragments 均为0，本片100条均为region=main、table={}。
- 交叉材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项major分别针对劳动合同法和立法法第111条，与本片无直接重叠；本片沿用其“主体—触发条件—动作/效果—阶段—例外”粒度，并清除对象/法源冒充主体、介词/连接词残片、整句自我条件和串接继承。碎片报告明确关税法第4条税则适用指引应恢复为规范，本片该条本已位于main区域。
- 裁决：**confirmed_correct 4，corrected 93，rejected 3，needs_legal_review 0**。拒绝项为1条同span虚假禁止模态和2条税率清单成分，均明确合并去向，并非否认其法律内容。
- 只写本报告及 [norm-c253.jsonl](<reviews/round2/norm-review/results/norm-c253.jsonl>)，未修改inventory、黄金集、源码、normalized原文或Lean文件。

### 判定与置信度统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 4 | 4% |
| corrected | 93 | 93% |
| rejected | 3 | 3% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

### corrected行纠正后模态与阶段

| modality | 数量 | | stage | 数量 |
|---|---:|---|---|---:|
| duty | 18 | | general | 43 |
| penalty | 21 | | execution | 50 |
| liability | 10 | | review | 0 |
| procedure | 15 | |  |  |
| permission | 4 | |  |  |
| prohibition | 1 | |  |  |
| effect | 14 | |  |  |
| definition | 8 | |  |  |
| purpose | 1 | |  |  |
| other | 1 | |  |  |

## 二、主要缺陷与处理

1. **主体错标**：野生动物法处罚条多把执法机关标为“国家”“政府”“企业”“机构”，关税法多把“法律”“组织”“国家”等法源、动作碎片或对象当作主体。已按处罚机关、刑事责任承担者、法定义务主体和未明示主体分别修正。
2. **动作残片与整句重复**：关税法第18条root-57从他国“禁止、限制、加征关税”中误抽禁止模态；第54、55条动作截断；多条第号、项号或全句被当作action_key。已删除噪声并补足动作。
3. **条件丢失或自我重复**：处罚条常把完整制裁句复制为conditions；关税法第5条第3款错继承免税额条件，第15条第2项把承诺范围误扩至全部税率，第19条仅保留“下列”。均按真实触发要件重建。
4. **模态与阶段**：税目、纳税人、扣缴义务人、原产地和税率类型归definition；免税、税率适用、普通税率排除归effect；处罚、转引处罚和吊证归penalty；刑责归liability。关税征收、税率调整和报复性关税措施归execution，起诉归review，一般定义/适用规则归general。
5. **继承修正**：清除关税法第10、13条平行分支间的串接继承；第13条第2句“其”仅继承直接前句；第14条配额内/外、第15条前四款、第18条措施与实施、第19条主干与成分关系按实际依赖重指。
6. **拆分、合并与拒绝**：第7条委员会七项职责和第15条三项调整程序均为可独立检验的职责/程序，保留实例并继承引导句；第19条两项税率只是取高规则的成分，拒绝独立成例并并入root-60。第61条含处理罚没物与制定办法两项义务，以复合主体/动作保留，标记medium并建议工程拆分。

## 三、拆分、合并与拒绝清单

| 实例 | 处理 | 说明 |
|---|---|---|
| 关税法a7-p0-root-11与a7-p1至p7 | 拆分保留 | 引导句承载国务院设立委员会义务，七项具体职责由root-12至18分别承载并继承root-11。 |
| 关税法a15-p0-root-47与a15-p1至p7 | 拆分保留 | 引导句、三项调整程序及后续实施/决定/发布规则分别保留；root-54的“前四款”重指root-48至51。 |
| 关税法a18-p0-root-57 | rejected | 与root-58同文同span；“禁止”属于他国措施描述，不是本法禁止模态，并入root-58。 |
| 关税法a19-p0-root-60 | corrected/合并 | 合并root-61、62两项税率成分，扩展引文至完整第19条，保留两项取高及计算公式。 |
| 关税法a19-p1-一-61、a19-p2-二-62 | rejected | 仅为候选税率计算成分和裸“普通税率”，无独立适用动作，并入root-60。 |
| 野生动物法a61-p0-root-239 | corrected/暂合并 | 同句两类主体、两项义务以复合模板保留，confidence=medium，工程层应拆为处理义务与制定办法义务。 |

## 四、100条逐条裁决

| # | norm_id | 裁决 | confidence | 纠正后模态/主体/动作/阶段或拒绝理由 |
|---:|---|---|---|---|
| 1 | `external-audit-ff80818185567186018562ddd6a70690-a51-p0-root-206` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门 / 没收野生动物及其制品，并处野生动物及其制品价值一倍以上十倍以下罚款 / execution |
| 2 | `external-audit-ff80818185567186018562ddd6a70690-a51-p1-root-207` | corrected | high | procedure / 县级人民政府野生动物保护主管部门 / 责令限期改正 / execution |
| 3 | `external-audit-ff80818185567186018562ddd6a70690-a51-p1-root-208` | corrected | high | penalty / 县级人民政府野生动物保护主管部门 / 处五百元以上二千元以下罚款 / execution |
| 4 | `external-audit-ff80818185567186018562ddd6a70690-a52-p0-root-209` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门、市场监督管理部门 / 按照职责分工没收野生动物及其制品和违法所得，责令关闭违法经营场所，并处野生动物及其制品价值二倍以上二十倍以下罚款 / execution |
| 5 | `external-audit-ff80818185567186018562ddd6a70690-a52-p0-root-210` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门、市场监督管理部门 / 吊销人工繁育许可证、撤销批准文件、收回专用标识 / execution |
| 6 | `external-audit-ff80818185567186018562ddd6a70690-a52-p0-root-211` | corrected | high | liability / 违法行为人 / 依法追究刑事责任 / execution |
| 7 | `external-audit-ff80818185567186018562ddd6a70690-a52-p1-root-212` | corrected | high | penalty / 县级以上地方人民政府野生动物保护主管部门、市场监督管理部门 / 按照职责分工没收野生动物，并处野生动物价值一倍以上十倍以下罚款 / execution |
| 8 | `external-audit-ff80818185567186018562ddd6a70690-a52-p1-root-213` | corrected | high | liability / 违法行为人 / 依法追究刑事责任 / execution |
| 9 | `external-audit-ff80818185567186018562ddd6a70690-a52-p2-root-214` | corrected | high | penalty / 交通运输、铁路监督管理、民用航空、邮政管理等相关主管部门 / 按照职责分工没收违法所得，并处违法所得一倍以上五倍以下罚款 / execution |
| 10 | `external-audit-ff80818185567186018562ddd6a70690-a52-p2-root-215` | corrected | high | penalty / 交通运输、铁路监督管理、民用航空、邮政管理等相关主管部门 / 吊销经营许可证 / execution |
| 11 | `external-audit-ff80818185567186018562ddd6a70690-a53-p0-root-216` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门、市场监督管理部门 / 按照职责分工责令停止违法行为，没收野生动物及其制品，并处野生动物及其制品价值二倍以上二十倍以下罚款 / execution |
| 12 | `external-audit-ff80818185567186018562ddd6a70690-a53-p0-root-217` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门、市场监督管理部门 / 责令停止违法行为，给予批评教育，没收野生动物及其制品；情节严重的，并处野生动物及其制品价值一倍以上五倍以下罚款 / execution |
| 13 | `external-audit-ff80818185567186018562ddd6a70690-a53-p0-root-218` | corrected | high | liability / 违法行为人 / 依法追究刑事责任 / execution |
| 14 | `external-audit-ff80818185567186018562ddd6a70690-a53-p1-root-219` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门、市场监督管理部门 / 按照职责分工责令停止违法行为，没收野生动物及其制品和违法所得，责令关闭违法经营场所，并处违法所得十五倍以上三十倍以下罚款 / execution |
| 15 | `external-audit-ff80818185567186018562ddd6a70690-a53-p1-root-220` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门、市场监督管理部门 / 给予批评教育，没收野生动物及其制品和违法所得；情节严重的，并处违法所得一倍以上十倍以下罚款 / execution |
| 16 | `external-audit-ff80818185567186018562ddd6a70690-a53-p1-root-221` | corrected | high | liability / 违法行为人 / 依法追究刑事责任 / execution |
| 17 | `external-audit-ff80818185567186018562ddd6a70690-a54-p0-root-222` | corrected | high | penalty / 未标明 / 依照《中华人民共和国广告法》的规定处罚 / execution |
| 18 | `external-audit-ff80818185567186018562ddd6a70690-a55-p0-root-223` | corrected | high | penalty / 县级以上人民政府市场监督管理部门 / 责令停止违法行为，限期改正，没收违法所得，并处违法所得二倍以上十倍以下罚款 / execution |
| 19 | `external-audit-ff80818185567186018562ddd6a70690-a55-p0-root-224` | corrected | high | penalty / 县级以上人民政府市场监督管理部门 / 处一万元以上十万元以下罚款 / execution |
| 20 | `external-audit-ff80818185567186018562ddd6a70690-a55-p0-root-225` | corrected | high | liability / 违法行为人 / 依法追究刑事责任 / execution |
| 21 | `external-audit-ff80818185567186018562ddd6a70690-a56-p0-root-226` | corrected | high | penalty / 海关、公安机关、海警机构 / 依照法律、行政法规和国家有关规定处罚 / execution |
| 22 | `external-audit-ff80818185567186018562ddd6a70690-a56-p0-root-227` | corrected | high | liability / 违法行为人 / 依法追究刑事责任 / execution |
| 23 | `external-audit-ff80818185567186018562ddd6a70690-a57-p0-root-228` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门 / 没收野生动物及其制品和违法所得，并处野生动物及其制品价值或者违法所得一倍以上五倍以下罚款 / execution |
| 24 | `external-audit-ff80818185567186018562ddd6a70690-a57-p0-root-229` | corrected | high | liability / 违法行为人 / 依法追究刑事责任 / execution |
| 25 | `external-audit-ff80818185567186018562ddd6a70690-a58-p0-root-230` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门 / 没收所引进的野生动物，并处五万元以上五十万元以下罚款 / execution |
| 26 | `external-audit-ff80818185567186018562ddd6a70690-a58-p0-root-231` | corrected | high | penalty / 未标明 / 依照《中华人民共和国进出境动植物检疫法》的规定处罚 / execution |
| 27 | `external-audit-ff80818185567186018562ddd6a70690-a58-p0-root-232` | corrected | high | liability / 违法行为人 / 依法追究刑事责任 / execution |
| 28 | `external-audit-ff80818185567186018562ddd6a70690-a59-p0-root-233` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门 / 责令限期捕回，处一万元以上十万元以下罚款 / execution |
| 29 | `external-audit-ff80818185567186018562ddd6a70690-a59-p0-root-234` | corrected | high | procedure / 有关野生动物保护主管部门 / 代为捕回或者采取降低影响的措施，所需费用由被责令限期捕回者承担 / execution |
| 30 | `external-audit-ff80818185567186018562ddd6a70690-a59-p0-root-235` | corrected | high | liability / 违法行为人 / 依法追究刑事责任 / execution |
| 31 | `external-audit-ff80818185567186018562ddd6a70690-a60-p0-root-236` | corrected | high | penalty / 县级以上人民政府野生动物保护主管部门 / 没收违法证件、专用标识、有关批准文件和违法所得，并处五万元以上五十万元以下罚款 / execution |
| 32 | `external-audit-ff80818185567186018562ddd6a70690-a60-p0-root-237` | corrected | high | penalty / 公安机关 / 依法给予治安管理处罚 / execution |
| 33 | `external-audit-ff80818185567186018562ddd6a70690-a60-p0-root-238` | corrected | high | liability / 违法行为人 / 依法追究刑事责任 / execution |
| 34 | `external-audit-ff80818185567186018562ddd6a70690-a61-p0-root-239` | corrected | medium | duty / 县级以上人民政府野生动物保护主管部门和其他负有野生动物保护职责的部门、机构；国务院野生动物保护主管部门会同国务院有关部门 / 按照有关规定处理罚没的野生动物及其制品；制定具体办法 / execution |
| 35 | `external-audit-ff80818185567186018562ddd6a70690-a62-p0-root-240` | corrected | high | duty / 县级以上人民政府野生动物保护主管部门 / 加强对野生动物及其制品鉴定、价值评估工作的规范、指导 / general |
| 36 | `external-audit-ff80818185567186018562ddd6a70690-a62-p0-root-241` | corrected | high | duty / 国务院野生动物保护主管部门 / 制定本法规定的猎获物价值、野生动物及其制品价值的评估标准和方法 / general |
| 37 | `external-audit-ff80818185567186018562ddd6a70690-a63-p0-root-242` | confirmed_correct | high | 维持原实例：permission / 未标明 / 依照《中华人民共和国环境保护法》、《中华人民共和国民事诉讼法》、《中华人民共和国行政诉讼法》等法律的规定向人民法院提起诉讼 / review |
| 38 | `external-audit-ff80818185567186018562ddd6a70690-a64-p0-root-243` | corrected | high | effect / 未标明 / 本法自2023年5月1日起施行 / general |
| 39 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a1-p0-root-1` | corrected | high | purpose / 未标明 / 根据宪法，制定本法 / general |
| 40 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a2-p0-root-2` | corrected | high | procedure / 海关 / 依照本法和有关法律、行政法规的规定征收关税 / execution |
| 41 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a3-p0-root-3` | corrected | high | definition / 未标明 / 进口货物的收货人、出口货物的发货人、进境物品的携带人或者收件人是关税的纳税人 / general |
| 42 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a3-p1-root-4` | corrected | high | definition / 未标明 / 从事跨境电子商务零售进口的电子商务平台经营者、物流企业和报关企业，以及法律、行政法规规定负有代扣代缴、代收代缴关税税款义务的单位和个人是关税的扣缴义务人 / general |
| 43 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a4-p0-root-5` | corrected | high | procedure / 未标明 / 依照本法所附《中华人民共和国进出口税则》（以下简称《税则》）执行进出口货物的关税税目、税率以及税目、税率的适用规则等 / general |
| 44 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a5-p0-root-6` | corrected | high | procedure / 海关 / 按照简易征收办法征收关税 / execution |
| 45 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a5-p0-root-7` | corrected | high | procedure / 海关 / 按照进口货物征收关税 / execution |
| 46 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a5-p1-root-8` | corrected | medium | effect / 个人 / 免征关税 / general |
| 47 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a5-p2-root-9` | corrected | high | duty / 国务院 / 规定进境物品关税简易征收办法和免征关税数额，报全国人民代表大会常务委员会备案 / general |
| 48 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a6-p0-root-10` | corrected | high | other / 未标明 / 坚持中国共产党的领导，贯彻落实党和国家路线方针政策、决策部署，为国民经济和社会发展服务 / general |
| 49 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a7-p0-root-11` | corrected | high | duty / 国务院 / 设立关税税则委员会 / general |
| 50 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a7-p1-一-12` | corrected | high | duty / 国务院关税税则委员会 / 审议关税工作重大规划，拟定关税改革发展方案，并组织实施 / general |
| 51 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a7-p2-二-13` | corrected | high | duty / 国务院关税税则委员会 / 审议重大关税政策和对外关税谈判方案 / general |
| 52 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a7-p3-三-14` | corrected | high | duty / 国务院关税税则委员会 / 提出《税则》调整建议 / general |
| 53 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a7-p4-四-15` | corrected | high | duty / 国务院关税税则委员会 / 定期编纂、发布《税则》 / general |
| 54 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a7-p5-五-16` | corrected | high | duty / 国务院关税税则委员会 / 解释《税则》的税目、税率 / general |
| 55 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a7-p6-六-17` | corrected | high | duty / 国务院关税税则委员会 / 决定征收反倾销税、反补贴税、保障措施关税，实施国务院决定的其他关税措施 / general |
| 56 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a7-p7-七-18` | corrected | high | duty / 国务院关税税则委员会 / 履行法律、行政法规和国务院规定的其他职责 / general |
| 57 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a7-p8-root-19` | corrected | high | duty / 国务院 / 规定国务院关税税则委员会的组成和工作规则 / general |
| 58 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a8-p0-root-20` | corrected | high | duty / 海关及其工作人员 / 对在履行职责中知悉的纳税人、扣缴义务人的商业秘密、个人隐私、个人信息依法予以保密 / execution |
| 59 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a8-p0-root-21` | corrected | high | prohibition / 海关及其工作人员 / 泄露或者非法向他人提供在履行职责中知悉的纳税人、扣缴义务人的商业秘密、个人隐私、个人信息 / execution |
| 60 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a9-p0-root-22` | corrected | high | definition / 未标明 / 关税税目由税则号列和目录条文等组成 / general |
| 61 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a9-p1-root-23` | confirmed_correct | high | 维持原实例：definition / 未标明 / 关税税目适用规则包括归类规则等 / general |
| 62 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a9-p1-root-24` | confirmed_correct | high | 维持原实例：duty / 未标明 / 按照《税则》规定的目录条文和归类总规则、类注、章注、子目注释、本国子目注释以及其他归类注释确定并归入相应的税则号列 / general |
| 63 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a9-p2-root-25` | corrected | high | permission / 国务院关税税则委员会 / 提出调整关税税目及其适用规则的建议，报国务院批准后发布执行 / execution |
| 64 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a10-p0-root-26` | corrected | high | definition / 未标明 / 进口关税设置最惠国税率、协定税率、特惠税率、普通税率 / general |
| 65 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a10-p1-root-27` | corrected | high | definition / 未标明 / 出口关税设置出口税率 / general |
| 66 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a10-p2-root-28` | corrected | high | definition / 未标明 / 对实行关税配额管理的进出口货物设置关税配额税率 / general |
| 67 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a10-p3-root-29` | corrected | high | permission / 未标明 / 对进出口货物实行暂定税率 / general |
| 68 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a11-p0-root-30` | confirmed_correct | high | 维持原实例：duty / 未标明 / 符合相应的原产地规则 / general |
| 69 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a11-p1-root-31` | corrected | high | definition / 未标明 / 完全在一个国家或者地区获得的货物，以该国家或者地区为原产地 / general |
| 70 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a11-p1-root-32` | corrected | high | definition / 未标明 / 两个以上国家或者地区参与生产的货物，以最后完成实质性改变的国家或者地区为原产地 / general |
| 71 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a11-p1-root-33` | corrected | high | procedure / 国务院 / 依照中华人民共和国缔结或者共同参加的国际条约、协定对原产地的另行规定执行 / general |
| 72 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a11-p2-root-34` | corrected | high | procedure / 未标明 / 依照本法和国务院及其有关部门的规定确定进口货物原产地 / general |
| 73 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a12-p0-root-35` | corrected | high | effect / 未标明 / 适用最惠国税率 / general |
| 74 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a12-p1-root-36` | corrected | high | effect / 未标明 / 适用协定税率 / general |
| 75 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a12-p2-root-37` | corrected | high | effect / 未标明 / 适用特惠税率 / general |
| 76 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a12-p3-root-38` | corrected | high | effect / 未标明 / 适用普通税率 / general |
| 77 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a13-p0-root-39` | corrected | high | effect / 未标明 / 适用暂定税率 / general |
| 78 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a13-p1-root-40` | corrected | high | effect / 未标明 / 从低适用税率 / general |
| 79 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a13-p1-root-41` | corrected | high | effect / 未标明 / 适用最惠国税率 / general |
| 80 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a13-p2-root-42` | corrected | high | effect / 未标明 / 从低适用税率 / general |
| 81 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a13-p3-root-43` | corrected | high | effect / 未标明 / 不适用暂定税率 / general |
| 82 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a13-p4-root-44` | corrected | high | effect / 未标明 / 适用暂定税率 / general |
| 83 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a14-p0-root-45` | corrected | high | effect / 未标明 / 关税配额内的适用关税配额税率；有暂定税率的适用暂定税率 / general |
| 84 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a14-p0-root-46` | corrected | high | procedure / 未标明 / 按照本法第十二条、第十三条的规定适用关税配额外货物的税率 / general |
| 85 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a15-p0-root-47` | corrected | high | procedure / 未标明 / 按照规定调整关税税率 / general |
| 86 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a15-p1-一-48` | corrected | medium | procedure / 国务院关税税则委员会、国务院、全国人民代表大会常务委员会 / 提出建议，经国务院审核后报全国人民代表大会常务委员会决定 / execution |
| 87 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a15-p2-二-49` | corrected | high | procedure / 国务院 / 决定调整相关关税税率，报全国人民代表大会常务委员会备案 / execution |
| 88 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a15-p3-三-50` | corrected | high | procedure / 国务院 / 决定最惠国税率的适用，报全国人民代表大会常务委员会备案 / execution |
| 89 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a15-p4-root-51` | corrected | high | duty / 国务院关税税则委员会 / 在有关国际条约、协定完成核准或者批准程序后，组织实施协定税率 / execution |
| 90 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a15-p5-root-52` | corrected | high | duty / 国务院关税税则委员会 / 决定实行暂定税率的货物范围、税率和期限 / execution |
| 91 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a15-p6-root-53` | corrected | high | duty / 国务院关税税则委员会 / 提出与关税税目调整相关的税率技术性转换建议，报国务院批准后执行 / execution |
| 92 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a15-p7-root-54` | corrected | high | duty / 国务院关税税则委员会 / 发布依照前四款规定调整的关税税率 / execution |
| 93 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a16-p0-root-55` | corrected | high | procedure / 未标明 / 按照有关反倾销、反补贴和保障措施的法律、行政法规的规定适用税率 / general |
| 94 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a17-p0-root-56` | corrected | high | permission / 国务院关税税则委员会 / 提出按照对等原则采取相应措施的建议，报国务院批准后执行 / execution |
| 95 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a18-p0-root-57` | rejected | high | 与root-58同文同span。句中“禁止、限制、加征关税”描述他国措施，不是本法禁令；原prohibition是关键词误判的虚假模态，应拒绝并并入root-58。合并目标：external-audit-ff8081818f197cf0018f1a72b2c801e0-a18-p0-root-58。 |
| 96 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a18-p0-root-58` | corrected | high | permission / 未标明 / 对原产于该国家或者地区的进口货物采取征收报复性关税等措施 / execution |
| 97 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a18-p1-root-59` | corrected | medium | procedure / 国务院关税税则委员会、国务院 / 提出征收报复性关税的货物范围、适用国别或者地区、税率、期限和征收办法的建议，报国务院批准后执行 / execution |
| 98 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a19-p0-root-60` | corrected | high | effect / 未标明 / 对法定情形下的相关货物，从“因采取规定措施对相关货物所实施的最高税率与按照本法第十二条、第十三条、第十四条规定适用的税率相加后的税率”和“普通税率”两项中适用较高者 / general |
| 99 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a19-p1-一-61` | rejected | high | 本项只是第19条“两项税率取高”的第一项计算成分，没有独立适用动作；拒绝孤立成例并并入root-60的条件/后果。合并目标：external-audit-ff8081818f197cf0018f1a72b2c801e0-a19-p0-root-60。 |
| 100 | `external-audit-ff8081818f197cf0018f1a72b2c801e0-a19-p2-二-62` | rejected | high | “普通税率”只是第19条第二项候选税率，不是独立规范；拒绝裸清单成员并并入root-60。合并目标：external-audit-ff8081818f197cf0018f1a72b2c801e0-a19-p0-root-60。 |

## 五、需工程层跟进的表示缺口

- 野生动物法第61条root-239含处置机关处理义务与国务院部门制定办法义务，本行以复合主体/动作避免遗漏，后续应拆为两条。
- 关税法第15条第（一）项root-48含委员会建议、国务院审核、全国人大常委会决定三个连续环节；第18条第2款root-59含委员会建议与国务院批准。两行以复合主体保留，medium置信度，工程层可按环节拆分。
- 关税法第19条root-60已合并两项税率成分；整合时应确保root-61、62不再作为独立规则重复计数。

## 六、校验与限制

- 输出JSONL共100行，norm_id与输入顺序完全一致，100/100唯一且一一对应，无遗漏。
- 93个corrected_template.id全部唯一；corrected_template与corrected_applicability成对，actor_role和stage一致。
- 所有corrected_inherited_from均为完整norm_id，目标存在于inventory，无自引用；confirmed_correct和rejected的修正字段均为null。
- 原引文100/100与normalized连续原文一致；唯一corrected_quote为关税法第19条主干扩展引文，也已逐字校验。
- confidence：high 96，medium 4，low 0。medium仅用于复合主体/动作或免税效果主体的建模口径，不是实体法疑义；无needs_legal_review。
- 本轮只复核分配切片，不推断全库缺陷率；所有可落地修正以 [norm-c253.jsonl](<reviews/round2/norm-review/results/norm-c253.jsonl>) 为准。

官方法源：
- [中华人民共和国野生动物保护法](https://flk.npc.gov.cn/detail?id=ff80818185567186018562ddd6a70690)
- [中华人民共和国关税法](https://flk.npc.gov.cn/detail?id=ff8081818f197cf0018f1a72b2c801e0)
