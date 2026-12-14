# norm-c139 规范实例复核报告

## 一、范围与方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c139.jsonl` 的 100 个实例，覆盖《中华人民共和国刑事诉讼法》（2012）第257—289条。
- 核对材料：对应 `data/normalized/criminal-procedure-law-2012.json` 条文、`data/semantic/inventory_v2.json` 实例与 span，以及 `reviews/legal-experts/major-defects.md/json`、`reviews/legal-experts/skipped-fragments.md/json`。
- 方法：逐条核对条、款、项上下文，区分规范主干与触发条件，检查主体继承、动作残片、程序阶段、条件/例外、时限、表格元数据与重复实例。
- 100/100 实例的 quote 均与 normalized 条文连续原文逐字一致；全部为 `region=main`、`table={}`。本切片没有 skipped fragment 或表格恢复问题。
- 本报告仅复核 normalized 的 2012 年版本，不对该版本之后修法后的现行效力作判断；official_url 取自 normalized 的官方来源元数据。

## 二、统计

| 维度 | 值 | 数量 |
|---|---|---:|
| verdict | confirmed_correct | 9 |
| verdict | corrected | 90 |
| verdict | rejected | 1 |
| verdict | needs_legal_review | 0 |
| confidence | high | 89 |
| confidence | medium | 11 |
| confidence | low | 0 |
| modality | duty | 58 |
| modality | effect | 2 |
| modality | other | 1 |
| modality | permission | 24 |
| modality | procedure | 10 |
| modality | prohibition | 2 |
| modality | right | 2 |
| stage | decision | 30 |
| stage | execution | 19 |
| stage | general | 17 |
| stage | investigation | 4 |
| stage | pre_decision | 2 |
| stage | review | 18 |
| stage | service | 9 |

## 三、重点结论

1. **列表项不是孤立残片。** 第257条三项收监情形、第273条两项撤销附条件不起诉情形、第277条两类和解案件，均已改为继承各自条干的完整义务/许可，而不是把“发现……”“实施新的犯罪……”等条件当作独立动作。
2. **主体继承泄漏明显。** 执行机关被误标人民法院、办案人员被误标法定代理人/其他人员、权利主体被误标人民法院或机构等，已逐条纠正；原文未明示主体时保留“未标明”而非猜造。
3. **阶段应按程序功能判断。** 审理、复议/上诉、执行、通知/公告、决定前听取意见等不再笼统沿用 general/execution；刑罚执行与特别程序中的申请、审理、决定已区分。
4. **时限与实体阈值分离。** 一年/三年/五年/七年有期徒刑以下属于适用阈值，进入 conditions；通缉一年、公告六个月、考验期六个月以上一年以下、二十日/一个月等进入 time_scope。
5. **例外不再丢失。** 第274条但书、第275条查询例外、第276条剩余规则、第277条五年内故意犯罪排除、第282条返还被害人例外均已完整表示。
6. **拒绝重复错误实例。** `criminal-procedure-law-2012-a280-p0-root-934` 与935同条同span，且把句内“应当追缴”误抽成duty；已拒绝并合并至935。

## 四、需工程修复清单

- **列表继承**：866—868应平行继承865；911—914继承910；916—917平行继承915；926—927平行继承925，不得串成上一项继承下一项。
- **复合主体识别**：872、875、880—882、885—887、889—890、892—895、898—902、905、920、929、931—933、939、942—943、948、951、961—964应使用条文中的复合主体或明确权利主体。
- **阶段修正**：884—885、892—895、899—902、904、907—918、919—920、929—939、944、946—950、951—960、961、965等需按本报告 corrected_applicability 更新，避免跨条/跨款继承阶段。
- **条件极性**：890、918、947含否定式条件，应使用 `polarity=negative`，不能全部压成 positive。
- **例外作用域**：920、922、924、928、946应保留完整例外文本与 `priority=exception`。
- **时限阈值**：903、921、926—928不应把刑期阈值写入 time_scope；935的“通缉一年”、941的“公告六个月”等应保留。
- **重复去重**：934应删除/合并至935；942与943同句但分别为申请参加诉讼与委托代理权限，应保留为两条。
- **复合权利义务**：896同时含替代通知许可与记录在案义务；本报告从句级标为procedure，若系统要求单模态，应拆为permission通知和duty记录两条。

## 五、需仲裁清单

- 本切片没有 `needs_legal_review`。唯一需要工程层确认的是896的复合权利义务是否允许单条procedure表示；法律含义本身无争议。

## 六、逐条结果

| # | 条文 | verdict | 模态 | 主体 | 阶段 | time_scope | inherited_from | 依据摘要 |
|---:|---|---|---|---|---|---|---|---|
| 866 | 257 | corrected | duty | 执行机关 | execution |  | 865 | 本项只是第257条收监义务的触发条件，不是独立“其他”规范；已继承主干865的及时收监义务，并保留本项条件。 |
| 867 | 257 | corrected | duty | 执行机关 | execution |  | 865 | 本项应平行继承主干865，而非继承上一项866；严重违反监督管理规定是及时收监的替代触发条件。 |
| 868 | 257 | corrected | duty | 执行机关 | execution |  | 865 | 本项应平行继承主干865，而非继承上一项867；情形消失且刑期未满触发及时收监。 |
| 869 | 257 | corrected | duty | 人民法院 | decision |  | 865 | 主体和决定阶段正确，但动作键混入条件且遗漏主干继承；已保留决定与送达的复合程序动作，并继承865的收监语境。 |
| 870 | 257 | corrected | effect | 未标明 | execution |  | — | 这是刑期计算的法律效果，不是人民法院的作为义务；主体在原文中未标明，效果应进入consequence。 |
| 871 | 257 | corrected | effect | 未标明 | execution |  | — | 这是脱逃期间不计入刑期的法律效果；原文未指定人民法院为责任主体，效果应进入consequence。 |
| 872 | 257 | corrected | duty | 执行机关 | service |  | — | 明确主体是执行机关，原例因前段继承误标人民法院；条件应去掉主体尾缀。 |
| 873 | 258 | corrected | duty | 社区矫正机构 | execution |  | — | “由社区矫正机构负责执行”是执行职责配置；原例泛称机构且动作键含条号整句。 |
| 874 | 259 | corrected | duty | 公安机关 | execution |  | — | “由公安机关执行”配置法定执行职责；原例模态为other且动作键含条号整句。 |
| 875 | 259 | corrected | duty | 执行机关 | service |  | 874 | 主体应依原文标为执行机关，并通过继承874绑定公安机关；原例遗漏该继承。 |
| 876 | 260 | corrected | duty | 人民法院 | execution |  | — | 原例模态、主体、动作和阶段正确，但条件混入人民法院主体，已剥离。 |
| 877 | 260 | confirmed_correct | permission | 人民法院 | decision |  | — | 源文与库存一致；不能抗拒灾祸且缴纳困难是人民法院裁定减少或免除罚金的许可条件，各字段无实质错误。 |
| 878 | 261 | corrected | duty | 人民法院 | execution |  | — | 这是判决执行职责，不是penalty；原例阶段误为decision，动作键含条号整句。 |
| 879 | 261 | corrected | permission | 人民法院 | execution |  | 878 | 许可主体、动作和条件正确，但应继承878的没收财产判决执行语境。 |
| 880 | 262 | corrected | duty | 执行机关 | investigation |  | — | 主体是执行机关，不是作为处理机关的人民检察院；移送新罪或漏罪属于侦查/处理阶段。 |
| 881 | 262 | corrected | duty | 执行机关 | decision |  | — | 动作主体是执行机关；原例误标人民检察院，且条件遗漏减刑、假释的适用时点。 |
| 882 | 262 | corrected | permission | 人民检察院 | decision |  | 881 | 许可模态和主体正确，但减刑、假释建议书语境应通过inherited_from继承881，不能只保留片段条件。 |
| 883 | 263 | confirmed_correct | duty | 人民检察院 | decision | 二十日 | — | 源文与库存一致；纠正意见主体、动作、裁定不当条件、二十日期限和决定阶段均正确。 |
| 884 | 263 | corrected | duty | 人民法院 | review | 一个月 | 883 | 这是对纠正意见的重新审理与最终裁定，阶段应为review；条件应绑定收到纠正意见，并继承883。 |
| 885 | 264 | corrected | duty | 监狱和其他执行机关 | review |  | — | 原文明确主体为监狱和其他执行机关；申诉/判决错误转处属于审查救济，不是一般decision。 |
| 886 | 265 | corrected | duty | 人民检察院 | execution |  | — | “实行监督”是人民检察院的法定监督职责，宜标duty而非other；条件只保留监督对象范围。 |
| 887 | 265 | corrected | duty | 人民检察院 | execution |  | 886 | 发现违法后的通知纠正属于执行监督，不是一般service；主体应继承886的人民检察院。 |
| 888 | 266 | corrected | other | 未标明 | general |  | — | 这是未成年人刑事司法的方针原则，非具体义务；动作键应去掉条号并保留完整原则，主体原文未标明。 |
| 889 | 266 | corrected | duty | 人民法院、人民检察院和公安机关 | general |  | — | 原例把上一款方针原则误作适用条件；本款条件应是办理未成年人刑事案件，主体与义务内容正确。 |
| 890 | 267 | corrected | duty | 人民法院、人民检察院、公安机关 | service |  | — | “没有委托辩护人”是否定式适用条件，应标negative；条件不再混入主体。 |
| 891 | 268 | confirmed_correct | permission | 公安机关、人民检察院、人民法院 | investigation |  | — | 源文与库存一致；社会调查许可、复合主体、调查阶段及“根据情况”条件均正确。 |
| 892 | 269 | corrected | duty | 人民检察院、人民法院 | decision |  | — | 限制逮捕是批准/决定逮捕机关的职责；原例主体未标明且阶段误为general。 |
| 893 | 269 | corrected | duty | 人民检察院、人民法院 | decision |  | — | 复合主体应为人民检察院和人民法院；阶段是审查批准或决定逮捕，不是general。 |
| 894 | 269 | corrected | duty | 未标明 | execution |  | — | 原文未在本句指明执行主体，不能继承上一句的人民检察院；分别关押管理教育属执行阶段。 |
| 895 | 270 | corrected | duty | 办案机关 | service |  | — | 通知到场义务主体为办案机关；原例未标明，已作必要法律推断。 |
| 896 | 270 | corrected | procedure | 办案机关 | service |  | 895 | 这是法定代理人不能到场时的替代通知程序；“可以”只修饰通知，记录在案是义务。从句级保留复合程序，工程上应再拆permission通知与duty记录。 |
| 897 | 270 | corrected | permission | 到场的法定代理人 | review |  | 895 | 主体明确为到场的法定代理人；原例未标明，且不应继承替代通知项896作为必要语境。 |
| 898 | 270 | corrected | permission | 到场的法定代理人或者其他人员 | review |  | 895 | 主体应为到场的法定代理人或者其他人员，不是泛称人员；继承未成年人刑事案件讯问审判语境。 |
| 899 | 270 | corrected | duty | 办案人员 | review |  | 895 | 交付笔录阅读或宣读的义务主体是办案人员；原例误继承“认为侵犯权益”条件，已改为笔录适用语境。 |
| 900 | 270 | corrected | duty | 办案人员 | investigation |  | — | 本句是讯问程序义务，主体为办案人员；原例误用上一款意见条件且阶段误为review。 |
| 901 | 270 | corrected | permission | 未成年被告人的法定代理人 | pre_decision |  | — | 主体应为未成年被告人的法定代理人；最后陈述后补充陈述属决定前阶段，原例泛称人员。 |
| 902 | 270 | corrected | procedure | 办案人员 | investigation |  | 895,896,897 | 这是询问被害人、证人时对前三款的转适用；阶段应为investigation，并继承895、896、897。 |
| 903 | 271 | corrected | permission | 人民检察院 | decision |  | — | 一年有期徒刑以下是案件适用阈值，不是程序时限；已从time_scope移入条件，并拆清各项要件。 |
| 904 | 271 | corrected | duty | 人民检察院 | pre_decision |  | — | 听取意见发生在附条件不起诉决定以前，阶段应为pre_decision而非decision。 |
| 905 | 271 | corrected | procedure | 公安机关、被害人 | review |  | 903 | 本句同时覆盖公安机关复议复核和被害人申诉，主体不能只标公安机关；并继承903的附条件不起诉决定语境。 |
| 906 | 271 | confirmed_correct | duty | 人民检察院 | decision |  | — | 源文与库存一致；异议触发起诉决定，主体、动作、阶段和条件均正确。 |
| 907 | 272 | corrected | duty | 人民检察院 | general |  | 903 | “由人民检察院……进行监督考察”是法定职责；原例other且条件混入全句，已继承903并提取考验期条件。 |
| 908 | 272 | confirmed_correct | duty | 监护人 | general |  | — | 源文与库存一致；监护人管教与配合考察义务的主体、动作、阶段和条件均正确。 |
| 909 | 272 | corrected | procedure | 人民检察院 | decision | 六个月以上\|一年以下 | 903 | 这是考验期长度及起算规则；time_scope应完整表示六个月以上一年以下，并继承903。 |
| 910 | 272 | corrected | duty | 被附条件不起诉的未成年犯罪嫌疑人 | general |  | 909 | 义务主体是被附条件不起诉的未成年犯罪嫌疑人，不是人民检察院；已继承909的考验期规则。 |
| 911 | 272 | corrected | duty | 被附条件不起诉的未成年犯罪嫌疑人 | general |  | 910 | 本项是考验期遵守义务之一，不是以“法律”为主体的other规范；主体和义务继承910。 |
| 912 | 272 | corrected | duty | 被附条件不起诉的未成年犯罪嫌疑人 | general |  | 910 | 本项是报告活动情况义务，模态应为duty而非procedure；主体继承910，不能误标法律。 |
| 913 | 272 | corrected | duty | 被附条件不起诉的未成年犯罪嫌疑人 | general |  | 910 | 本项是离开或迁居须经批准的义务；主体继承910，不能误标法律。 |
| 914 | 272 | corrected | duty | 被附条件不起诉的未成年犯罪嫌疑人 | general |  | 910 | 本项是接受矫治和教育义务，模态应为duty而非procedure；主体继承910。 |
| 915 | 273 | corrected | duty | 人民检察院 | decision |  | 909 | 撤销决定并提起公诉属决定阶段；原例仅保留“有下列情形之一”，遗漏主体与考验期条件。 |
| 916 | 273 | corrected | duty | 人民检察院 | decision |  | 915 | 本项是915的触发情形之一，不是独立procedure；已继承915的撤销并起诉义务。 |
| 917 | 273 | corrected | duty | 人民检察院 | decision |  | 915 | 本项是915的替代触发情形，不是other；已继承915而非上一项916。 |
| 918 | 273 | corrected | duty | 人民检察院 | decision |  | 915 | “没有上述情形”是否定式条件，考验期满是积极条件；本句依915的反向结果应作不起诉决定。 |
| 919 | 274 | corrected | prohibition | 人民法院 | review |  | — | “不公开审理”是禁止公开审理，模态应为prohibition；主体为人民法院，阶段为审判review。 |
| 920 | 274 | corrected | permission | 未成年被告人所在学校和未成年人保护组织 | review |  | 919 | 这是不公开审理的但书许可；主体是学校和未成年人保护组织，不是泛称组织，并继承919。 |
| 921 | 275 | corrected | duty | 未标明 | general |  | — | 五年有期徒刑以下是封存适用阈值，不是程序时限；条件应拆分，主体原文未标明。 |
| 922 | 275 | corrected | prohibition | 未标明 | general |  | 921 | 禁止的是提供被封存犯罪记录；原例把但书塞入动作且例外仅剩“除外”，已修正例外全句并继承921。 |
| 923 | 275 | corrected | duty | 依法进行查询的单位 | general |  | 922 | 保密义务主体是依法查询的单位；原例未标明，且应继承922的查询例外语境。 |
| 924 | 276 | corrected | procedure | 办理未成年人刑事案件的机关 | general |  | — | 这是本章未规定时转适用本法其他规定的剩余规则；应提取“除本章已有规定的以外”为例外。 |
| 925 | 277 | corrected | permission | 双方当事人 | general |  | — | 和解许可条件不能只写“下列”；已保留案件范围、悔罪、谅解和自愿和解四项要件。 |
| 926 | 277 | corrected | permission | 双方当事人 | general |  | 925 | 本项是925的和解案件范围之一；已继承和解许可，三年有期徒刑以下为阈值而非time_scope。 |
| 927 | 277 | corrected | permission | 双方当事人 | general |  | 925 | 本项是925的另一类和解案件范围；已继承和解许可，七年有期徒刑以下为阈值而非time_scope。 |
| 928 | 277 | corrected | procedure | 犯罪嫌疑人、被告人 | general | 五年 | 925 | 五年内故意犯罪是排除本章程序适用的追溯期间，应保留time_scope并标priority=exception；主体不是当事人泛称。 |
| 929 | 278 | corrected | duty | 公安机关、人民检察院、人民法院 | review |  | — | 审查和解自愿性、合法性并制作协议属审查阶段；原例general不够精确。 |
| 930 | 279 | corrected | permission | 公安机关 | decision |  | — | 提出从宽处理建议是案件处理中的许可，阶段宜为decision；条件去掉主体尾缀。 |
| 931 | 279 | corrected | permission | 人民检察院 | decision |  | 930 | 原例条件错误沿用公安机关；本句应继承930的达成和解协议案件范围。 |
| 932 | 279 | corrected | permission | 人民检察院 | decision |  | 930 | 本句同时受和解协议案件范围和犯罪情节轻微、不需判刑两个条件限制；应继承930。 |
| 933 | 279 | corrected | permission | 人民法院 | decision |  | 930 | 原例错误继承“犯罪情节轻微、不需要判处刑罚”的人民检察院不起诉条件；本句只受和解协议案件范围限制。 |
| 934 | 280 | rejected | — | — | — | 一年 | — | 与935同条同span重复；本例把句内“应当追缴”误抽成duty且主体、动作均错误。申请没收违法所得的唯一独立规范由935保留，本例应拒绝并合并至935。 |
| 935 | 280 | corrected | permission | 人民检察院 | decision | 一年 | — | 模态、主体和申请动作正确；阶段应为特别程序中的decision，且条件应完整保留通缉一年等适用要件。 |
| 936 | 280 | corrected | duty | 公安机关 | decision |  | 935 | 这是特别没收程序的申请前移送，阶段应为decision；并继承935的前款情形。 |
| 937 | 280 | corrected | duty | 人民检察院 | decision |  | 935 | 申请材料义务主体是提出申请的人民检察院，不是公安机关；已继承935的申请语境。 |
| 938 | 280 | corrected | permission | 人民法院 | decision |  | 935 | 保全措施发生于没收违法所得特别程序，阶段应为decision而非execution；并继承申请语境。 |
| 939 | 281 | corrected | procedure | 犯罪地或者犯罪嫌疑人、被告人居住地的中级人民法院 | review |  | — | 这是管辖与合议庭审理规则，不是penalty；主体应为有管辖权的中级人民法院，阶段为review。 |
| 940 | 281 | corrected | duty | 人民法院 | service |  | 939 | 公告属程序通知/公示，阶段应为service；并继承939的管辖审理语境。 |
| 941 | 281 | corrected | procedure | 人民法院 | service | 六个月 | 940 | 这是公告期限规则；主体通过940继承人民法院，阶段保持service。 |
| 942 | 281 | corrected | right | 犯罪嫌疑人、被告人的近亲属和其他利害关系人 | review |  | 940,941 | 有权申请参加诉讼的主体是近亲属和其他利害关系人；原例误标人民法院且动作残片为“申请参加诉讼也”。 |
| 943 | 281 | corrected | permission | 犯罪嫌疑人、被告人的近亲属和其他利害关系人 | review |  | 940,941 | 委托诉讼代理人许可的主体是近亲属和其他利害关系人，不是人民法院；与942为同句不同权利，不能合并。 |
| 944 | 281 | corrected | procedure | 人民法院 | review |  | 941 | 这是公告期满后的审理规则，不是penalty；阶段为review并继承941的公告期限。 |
| 945 | 281 | confirmed_correct | duty | 人民法院 | review |  | — | 源文与库存一致；利害关系人参加诉讼触发人民法院开庭审理，主体、动作、阶段和条件正确。 |
| 946 | 282 | corrected | duty | 人民法院 | decision |  | — | 原例遗漏“除依法返还被害人的以外”例外；已提取完整例外并标priority=exception。 |
| 947 | 282 | corrected | duty | 人民法院 | decision |  | — | 原例错误继承没收违法所得的正向条件；本句是不属于应追缴财产时的驳回并解除措施，否定条件应标negative。 |
| 948 | 282 | corrected | permission | 犯罪嫌疑人、被告人的近亲属和其他利害关系人或者人民检察院 | review |  | 946,947 | 主体包括近亲属、其他利害关系人和人民检察院；上诉抗诉阶段应为review，并继承前款两类裁定。 |
| 949 | 283 | corrected | duty | 人民法院 | review |  | — | 终止审理发生于特别程序审理中，阶段应为review而非general。 |
| 950 | 283 | corrected | duty | 人民法院 | execution |  | — | 原例字段基本正确，但返还赔偿主体宜依特别程序上下文标为人民法院。 |
| 951 | 284 | corrected | permission | 人民法院 | decision |  | — | 强制医疗是人民法院决定权，不是作为公民的义务；原文未列主体，但第285条明确由人民法院决定。 |
| 952 | 285 | corrected | procedure | 人民法院 | decision |  | — | 这是强制医疗决定权配置，阶段应为decision而非execution；动作键去掉条号整句。 |
| 953 | 285 | corrected | duty | 公安机关 | decision |  | — | 提出强制医疗意见并移送属于申请决定程序，阶段应为decision而非execution。 |
| 954 | 285 | corrected | duty | 人民检察院 | decision |  | 953 | 申请强制医疗属决定程序；本句覆盖移送与审查起诉发现两种来源，并继承953。 |
| 955 | 285 | confirmed_correct | permission | 人民法院 | decision |  | — | 源文与库存一致；审理中发现符合条件时人民法院享有决定许可，各字段正确。 |
| 956 | 285 | corrected | permission | 公安机关 | execution |  | 952 | 临时保护性约束措施发生于强制医疗决定前；原例字段基本正确，已补充与952决定权的语境继承。 |
| 957 | 286 | corrected | duty | 人民法院 | review |  | 952 | 受理申请后的合议庭审理属review，不是execution；并继承952的强制医疗决定程序。 |
| 958 | 286 | corrected | duty | 人民法院 | service |  | 957 | 原例条件误用上一款“受理申请后”；本句条件是审理强制医疗案件，并继承957。 |
| 959 | 286 | confirmed_correct | duty | 人民法院 | service |  | — | 源文与库存一致；未委托诉讼代理人时人民法院通知法律援助属service，各字段正确。 |
| 960 | 287 | confirmed_correct | duty | 人民法院 | decision | 一个月 | — | 源文与库存一致；符合强制医疗条件后一个月内作出决定，主体、动作、阶段、条件和时限正确。 |
| 961 | 287 | corrected | permission | 被决定强制医疗的人、被害人及其法定代理人、近亲属 | review |  | 960 | 申请复议权主体是被强制医疗人、被害人及其法定代理人和近亲属，不是人民法院；阶段为review并继承960。 |
| 962 | 288 | corrected | duty | 强制医疗机构 | execution |  | — | 主体应为强制医疗机构，不是泛称机构；诊断评估对象是被强制医疗的人。 |
| 963 | 288 | corrected | duty | 强制医疗机构 | execution |  | 962 | 解除意见义务主体是强制医疗机构；已继承962的诊断评估语境，不再泛称机构。 |
| 964 | 288 | corrected | right | 被强制医疗的人及其近亲属 | execution |  | — | 申请解除权主体是被强制医疗的人及其近亲属，不是强制医疗机构。 |
| 965 | 289 | corrected | duty | 人民检察院 | execution |  | — | “实行监督”是人民检察院的法定监督职责，模态宜为duty而非procedure；条件保留决定和执行范围。 |

## 七、官方来源与完整性

- 官方来源：[国家法律法规数据库：刑事诉讼法（2012）](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf73b09063b)
- 输出 JSONL 共100行，norm_id 与输入100个一一对应；每个非拒绝/非确认实例均提供完整 corrected_template 与 corrected_applicability。
- 所有 quote 无需改写，故 corrected_quote 均为 null；拒绝实例的三个修正字段均为 null。
- 未修改 inventory、黄金集、源码或 normalized 数据。
