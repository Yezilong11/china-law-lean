# norm-c130 规范实例复核报告

复核对象：[norm-c130.jsonl](<reviews/round2/norm-review/slices-compact/norm-c130.jsonl>) 全部 **100** 个实例：`criminal-law-2020` 第438—452条35个实例，`criminal-procedure-law-2012` 第1—30条65个实例。

## 一、范围、依据与校验

- 原文依据：[criminal-law-2020.json](<data/normalized/criminal-law-2020.json#L6682-L6874>) 与 [criminal-procedure-law-2012.json](<data/normalized/criminal-procedure-law-2012.json#L22-L411>) 对应条文。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 中100个同名实例的 template、applicability、span、inherited_from、table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 缺陷针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、枚举条件不得独立升格”的口径。
- 100/100 `norm_id` 唯一且存在于 inventory；100/100 quote 与 normalized 条文连续子串及 inventory span 逐字一致。因此所有 `corrected_quote=null`，无引文错误。100/100 `table={}`；仅3个 `region=appendix` 实例，均因与正文重复而拒绝。
- 官方来源：国家法律法规数据库[《中华人民共和国刑法》](<https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92>)与[《中华人民共和国刑事诉讼法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf73b09063b>)，URL取自 normalized 元数据（2026-12-11取得）。本复核以仓内2012年刑诉法文本为准，不回填2018年修正内容。

## 二、判定口径

1. 刑法犯罪构成用 `prohibition`，加重刑档用 `penalty`，转引处罚/废止/保留/继续有效用 `effect` 或 `procedure`，第449条戴罪立功用 `permission`，第450条主体范围用 `procedure`，第451条“战时”用 `definition`。
2. 刑诉法职权配置用 `power`，义务用 `duty`，权利/权限用 `right`/`permission`，禁止用 `prohibition`，管辖、审判、回避等程序用 `procedure`，立法目的用 `purpose`，违法后果用 `liability`。
3. `action_key` 去条号、项号、连接词残片和刑罚；完整原文保留在 `action_text`，刑罚及法律效果进入 `consequence`。
4. 刑法第438—448条均为定罪量刑规则，阶段统一 `decision`；刑期长度是刑罚幅度，不是规范适用期间，故 `time_scope` 清空。第452条施行日期、废止/转适用时点保留在 `time_scope`。
5. 刑诉法侦查权限与立案管辖用 `investigation`，审判、管辖、回避、辩护及诉讼权利用 `review`；跨阶段复合职权保留 `general` 或 `review` 并在证据中说明工程拆分建议。
6. 加重刑档直接继承基本犯，不串联上一档；并列分项直接继承条主干，不串联上一项。“下列”必须展开为可验证的法定情形。
7. “除外/另有规定”进入 `exceptions` 并设置 `priority=exception`，不得混入动作或正向条件。
8. 一行一个输入实例的约束下，复合职权/权利义务以完整复合主体和动作承载，并在报告中列出工程拆分建议；未擅自增加或删除输出行。

## 三、总体统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 96 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **95**、medium **5**、low **0**。

修正后模态分布（仅 corrected 行）：

| modality | 数量 |
|---|---:|
| definition | 2 |
| duty | 11 |
| effect | 11 |
| liability | 1 |
| penalty | 10 |
| permission | 10 |
| power | 5 |
| procedure | 24 |
| prohibition | 15 |
| purpose | 2 |
| right | 5 |

| 字段 | 修正实例数 |
|---|---:|
| modality | 63 |
| actor_role | 57 |
| action_key | 88 |
| consequence | 33 |
| stage | 64 |
| conditions | 90 |
| exceptions | 3 |
| time_scope | 26 |
| inherited_from | 27 |
| priority | 1 |

## 四、关键缺陷与修复

1. **刑法模态与动作**：第438—448条原 `other` 均须改为犯罪构成或刑罚档；条号、整句刑罚从动作剥离，刑罚完整进入 `consequence`。
2. **刑法时间范围**：第438—449条原 `time_scope` 中的“三年/五年/十年”是刑期或资格条件，全部清空；第452条生效日期恢复为完整时间表达。
3. **继承关系**：第438、439、440、442、443、445、446、447条加重档直接继承本款基本犯；第449条 root-1607 的自引用改为继承 root-1606；第452条正文效果继承施行日期或附件二保留范围。
4. **刑诉法主体**：第3条“法律”、第4条“国家”、第18条“国家”、第20条“国家”、第29条“当事人”等均非实际规范主体，分别改为三机关、国家安全机关、人民检察院、中级法院、司法人员等。
5. **刑诉法动作与条件**：第3条 root-5、root-7，第6条 root-12，第11条 root-20，第18条 root-38，第29条 root-63 等存在前句条件污染，已按本句实际语境重建。
6. **例外**：第3条无权行使权力、第11条公开审判例外、第18条侦查管辖例外、第19条上级法院管辖例外均移入 `exceptions`，原混入动作/条件的例外已清除。
7. **列表继承**：第15条六项、第20条两项、第28条四项均直接继承主干；第28条四项同时继承自行回避义务和申请回避权利，不把条件项当独立主体行为。
8. **模态纠偏**：第9条语言文字权为 `right`，第12条未经判决不得确定有罪为 `prohibition`，第25条共同管辖为 `procedure`，第29条违法后果为 `liability`。

## 五、拆分、合并与拒绝清单

| norm_id / 条文 | 处理 | 理由 |
|---|---|---|
| `criminal-law-2020-a452-p4-root-1616` | rejected/merge | 附件一废止主干与正文 root-1612 重复；15个列名文件作为证据成员。 |
| `criminal-law-2020-a452-p21-root-1617` | rejected/merge | 附件二保留及继续有效与正文 root-1613、root-1614 重复；8个列名文件作为证据成员。 |
| `criminal-law-2020-a452-p21-root-1618` | rejected/merge | 附件二刑事责任转适用与正文 root-1615 重复。 |
| 第449条 root-1606/root-1607 | 保留两条 | 同原文但“戴罪立功”与“撤销原判刑罚、不以犯罪论处”是可分辨的两个动作；去除自引用。 |
| 第26条 root-51/root-52 | 保留两条 | 指定审判与指定移送是两项独立权限，同 span 不构成重复。 |
| 第28条 root-54/root-55 | 保留两条 | 自行回避义务与申请回避权利模态、主体不同。 |
| 第29条 root-60/root-61 | 保留两条 | 接受请客送礼与违反规定会见是两个禁止行为。 |
| 刑诉法第3条第二句、第5条、第9条第二款、第11条第二句、第15条主干 | 工程建议拆分 | 分别包含侦查/公诉、审判权/检察权、审讯/发布文书、辩护权/保证义务、侦查/公诉/审判处置等跨阶段或跨模态内容；本稿一行以完整复合模板承载。 |
| 第449—452条附件 | 证据成员单列 | skipped-fragments 报告确认附件主干有规范效力；本片正文已有对应规范，故拒绝重复实例，但列名文件应保留为 `evidence_members`。 |

## 六、需法律复核与限制

- `needs_legal_review=0`：100条均可依仓内 normalized 条文确定法律含义。medium 仅用于复合职权的阶段/拆分建模，不是实体法疑义。
- 第18条有关职务犯罪侦查分工的文本属于2012年版本；本轮不判断其与后续修正案的关系。
- 本片未涉及 major-defects 两项具体法条，但同类“对象替代主体、动作残片、条件污染、枚举串联”已按同一口径修正。
- 未修改 inventory、黄金集、源码或 Lean 文件；仅写入本报告和同名 JSONL。

## 七、逐条覆盖索引（100/100）

完整修正模板、适用性、继承、证据与官方链接见同目录 [norm-c130.jsonl](<reviews/round2/norm-review/results/norm-c130.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 修正后模态 / 主体 | action_key | 置信度 |
|---:|---|---|---|---|---|---|
| 1 | `criminal-law-2020-a438-p0-root-1584` | 438/p0/root | corrected | prohibition / 未标明 | 盗窃、抢夺武器装备或者军用物资 | high |
| 2 | `criminal-law-2020-a438-p0-root-1585` | 438/p0/root | corrected | penalty / 未标明 | 对盗窃、抢夺武器装备或者军用物资犯罪，在情节严重时判处刑罚 | high |
| 3 | `criminal-law-2020-a438-p0-root-1586` | 438/p0/root | corrected | penalty / 未标明 | 对盗窃、抢夺武器装备或者军用物资犯罪，在情节特别严重时判处刑罚 | high |
| 4 | `criminal-law-2020-a438-p1-root-1587` | 438/p1/root | corrected | effect / 未标明 | 盗窃、抢夺枪支、弹药、爆炸物，依照本法第一百二十七条的规定处罚 | high |
| 5 | `criminal-law-2020-a439-p0-root-1588` | 439/p0/root | corrected | prohibition / 未标明 | 非法出卖、转让军队武器装备 | high |
| 6 | `criminal-law-2020-a439-p0-root-1589` | 439/p0/root | corrected | penalty / 未标明 | 对非法出卖、转让军队武器装备犯罪，在出卖、转让大量武器装备或者有其他特别严重情节时判处刑罚 | high |
| 7 | `criminal-law-2020-a440-p0-root-1590` | 440/p0/root | corrected | prohibition / 未标明 | 违抗命令，遗弃武器装备 | high |
| 8 | `criminal-law-2020-a440-p0-root-1591` | 440/p0/root | corrected | penalty / 未标明 | 对遗弃武器装备犯罪，在遗弃重要或者大量武器装备或者有其他严重情节时判处刑罚 | high |
| 9 | `criminal-law-2020-a441-p0-root-1592` | 441/p0/root | corrected | prohibition / 未标明 | 遗失武器装备 | high |
| 10 | `criminal-law-2020-a442-p0-root-1593` | 442/p0/root | corrected | prohibition / 直接责任人员 | 违反规定，擅自出卖、转让军队房地产 | high |
| 11 | `criminal-law-2020-a442-p0-root-1594` | 442/p0/root | corrected | penalty / 直接责任人员 | 对擅自出卖、转让军队房地产犯罪，在情节特别严重时判处刑罚 | high |
| 12 | `criminal-law-2020-a443-p0-root-1595` | 443/p0/root | corrected | prohibition / 未标明 | 滥用职权，虐待部属 | high |
| 13 | `criminal-law-2020-a443-p0-root-1596` | 443/p0/root | corrected | penalty / 未标明 | 对滥用职权、虐待部属犯罪，在致人死亡时判处刑罚 | high |
| 14 | `criminal-law-2020-a444-p0-root-1597` | 444/p0/root | corrected | prohibition / 直接责任人员 | 在战场上故意遗弃伤病军人 | high |
| 15 | `criminal-law-2020-a445-p0-root-1598` | 445/p0/root | corrected | prohibition / 未标明 | 有条件救治而拒不救治危重伤病军人 | high |
| 16 | `criminal-law-2020-a445-p0-root-1599` | 445/p0/root | corrected | penalty / 未标明 | 对拒不救治危重伤病军人犯罪，在造成伤病军人重残、死亡或者有其他严重情节时判处刑罚 | high |
| 17 | `criminal-law-2020-a446-p0-root-1600` | 446/p0/root | corrected | prohibition / 未标明 | 残害无辜居民或者掠夺无辜居民财物 | high |
| 18 | `criminal-law-2020-a446-p0-root-1601` | 446/p0/root | corrected | penalty / 未标明 | 对残害无辜居民或者掠夺无辜居民财物犯罪，在情节严重时判处刑罚 | high |
| 19 | `criminal-law-2020-a446-p0-root-1602` | 446/p0/root | corrected | penalty / 未标明 | 对残害无辜居民或者掠夺无辜居民财物犯罪，在情节特别严重时判处刑罚 | high |
| 20 | `criminal-law-2020-a447-p0-root-1603` | 447/p0/root | corrected | prohibition / 未标明 | 私放俘虏 | high |
| 21 | `criminal-law-2020-a447-p0-root-1604` | 447/p0/root | corrected | penalty / 未标明 | 对私放俘虏犯罪，在私放重要俘虏、私放俘虏多人或者有其他严重情节时判处刑罚 | high |
| 22 | `criminal-law-2020-a448-p0-root-1605` | 448/p0/root | corrected | prohibition / 未标明 | 虐待俘虏 | high |
| 23 | `criminal-law-2020-a449-p0-root-1606` | 449/p0/root | corrected | permission / 被判处三年以下有期徒刑、没有现实危险且被宣告缓刑的犯罪军人 | 戴罪立功 | high |
| 24 | `criminal-law-2020-a449-p0-root-1607` | 449/p0/root | corrected | permission / 被判处三年以下有期徒刑、没有现实危险且被宣告缓刑的犯罪军人 | 确有立功表现时，撤销原判刑罚，不以犯罪论处 | high |
| 25 | `criminal-law-2020-a450-p0-root-1608` | 450/p0/root | corrected | procedure / 中国人民解放军的现役军官、文职干部、士兵及具有军籍的学员、中国人民武装警察部队的现役警官、文职干部、士兵及具有军籍的学员、文职人员、执行军事任务的预备役人员和其他人员 | 本章适用于军人违反职责罪的主体范围 | high |
| 26 | `criminal-law-2020-a451-p0-root-1609` | 451/p0/root | corrected | definition / 未标明 | 本章所称战时，是指国家宣布进入战争状态、部队受领作战任务或者遭敌突然袭击时 | high |
| 27 | `criminal-law-2020-a451-p1-root-1610` | 451/p1/root | corrected | definition / 未标明 | 部队执行戒严任务或者处置突发性暴力事件时，以战时论 | high |
| 28 | `criminal-law-2020-a452-p0-root-1611` | 452/p0/root | corrected | effect / 未标明 | 本法自1997年10月1日起施行 | high |
| 29 | `criminal-law-2020-a452-p1-root-1612` | 452/p1/root | corrected | effect / 未标明 | 列于本法附件一的条例、补充规定和决定予以废止 | high |
| 30 | `criminal-law-2020-a452-p2-root-1613` | 452/p2/root | corrected | effect / 未标明 | 列于本法附件二的补充规定和决定予以保留 | high |
| 31 | `criminal-law-2020-a452-p2-root-1614` | 452/p2/root | corrected | effect / 未标明 | 有关行政处罚和行政措施的规定继续有效 | high |
| 32 | `criminal-law-2020-a452-p2-root-1615` | 452/p2/root | corrected | procedure / 未标明 | 有关刑事责任的规定适用本法规定 | high |
| 33 | `criminal-law-2020-a452-p4-root-1616` | 452/p4/root | rejected | — | 重复附件实例，并入正文 | high |
| 34 | `criminal-law-2020-a452-p21-root-1617` | 452/p21/root | rejected | — | 重复附件实例，并入正文 | high |
| 35 | `criminal-law-2020-a452-p21-root-1618` | 452/p21/root | rejected | — | 重复附件实例，并入正文 | high |
| 36 | `criminal-procedure-law-2012-a1-p0-root-1` | 1/p0/root | corrected | purpose / 未标明 | 根据宪法制定本法 | high |
| 37 | `criminal-procedure-law-2012-a2-p0-root-2` | 2/p0/root | corrected | purpose / 未标明 | 保证准确、及时地查明犯罪事实，正确应用法律，惩罚犯罪分子，保障无罪的人不受刑事追究，教育公民自觉遵守法律，积极同犯罪行为作斗争，维护社会主义法制，尊重和保障人权，保护公民的人身权利、财产权利、民主权利和其他权利，保障社会主义建设事业的顺利进行 | high |
| 38 | `criminal-procedure-law-2012-a3-p0-root-3` | 3/p0/root | corrected | power / 公安机关 | 对刑事案件的侦查、拘留、执行逮捕、预审 | high |
| 39 | `criminal-procedure-law-2012-a3-p0-root-4` | 3/p0/root | corrected | power / 人民检察院 | 检察、批准逮捕、对检察机关直接受理的案件进行侦查、提起公诉 | medium |
| 40 | `criminal-procedure-law-2012-a3-p0-root-5` | 3/p0/root | corrected | power / 人民法院 | 审判刑事案件 | high |
| 41 | `criminal-procedure-law-2012-a3-p0-root-6` | 3/p0/root | corrected | prohibition / 其他任何机关、团体和个人 | 行使这些权力 | high |
| 42 | `criminal-procedure-law-2012-a3-p1-root-7` | 3/p1/root | corrected | duty / 人民法院、人民检察院和公安机关 | 严格遵守本法和其他法律的有关规定 | high |
| 43 | `criminal-procedure-law-2012-a4-p0-root-8` | 4/p0/root | corrected | power / 国家安全机关 | 依照法律规定办理危害国家安全的刑事案件，行使与公安机关相同的职权 | high |
| 44 | `criminal-procedure-law-2012-a5-p0-root-9` | 5/p0/root | corrected | duty / 人民法院、人民检察院 | 依照法律规定独立行使审判权、检察权，不受行政机关、社会团体和个人的干涉 | medium |
| 45 | `criminal-procedure-law-2012-a6-p0-root-10` | 6/p0/root | corrected | duty / 人民法院、人民检察院和公安机关 | 依靠群众 | high |
| 46 | `criminal-procedure-law-2012-a6-p0-root-11` | 6/p0/root | corrected | duty / 人民法院、人民检察院和公安机关 | 以事实为根据，以法律为准绳 | high |
| 47 | `criminal-procedure-law-2012-a6-p0-root-12` | 6/p0/root | corrected | duty / 人民法院、人民检察院和公安机关 | 在适用法律上对一切公民一律平等，不允许有任何特权 | high |
| 48 | `criminal-procedure-law-2012-a7-p0-root-13` | 7/p0/root | corrected | duty / 人民法院、人民检察院和公安机关 | 分工负责，互相配合，互相制约，以保证准确有效地执行法律 | high |
| 49 | `criminal-procedure-law-2012-a8-p0-root-14` | 8/p0/root | corrected | power / 人民检察院 | 对刑事诉讼实行法律监督 | high |
| 50 | `criminal-procedure-law-2012-a9-p0-root-15` | 9/p0/root | corrected | right / 各民族公民 | 用本民族语言文字进行诉讼 | high |
| 51 | `criminal-procedure-law-2012-a9-p0-root-16` | 9/p0/root | corrected | duty / 人民法院、人民检察院和公安机关 | 为不通晓当地通用的语言文字的诉讼参与人翻译 | high |
| 52 | `criminal-procedure-law-2012-a9-p1-root-17` | 9/p1/root | corrected | duty / 人民法院、人民检察院和公安机关 | 用当地通用的语言进行审讯，用当地通用的文字发布判决书、布告和其他文件 | medium |
| 53 | `criminal-procedure-law-2012-a10-p0-root-18` | 10/p0/root | corrected | procedure / 人民法院 | 实行两审终审制 | high |
| 54 | `criminal-procedure-law-2012-a11-p0-root-19` | 11/p0/root | corrected | procedure / 人民法院 | 公开进行审判 | high |
| 55 | `criminal-procedure-law-2012-a11-p0-root-20` | 11/p0/root | corrected | right / 被告人、人民法院 | 被告人获得辩护，人民法院保证被告人获得辩护 | medium |
| 56 | `criminal-procedure-law-2012-a12-p0-root-21` | 12/p0/root | corrected | prohibition / 未标明 | 未经人民法院依法判决确定有罪 | high |
| 57 | `criminal-procedure-law-2012-a13-p0-root-22` | 13/p0/root | corrected | procedure / 人民法院 | 依照本法实行人民陪审员陪审的制度 | high |
| 58 | `criminal-procedure-law-2012-a14-p0-root-23` | 14/p0/root | confirmed_correct | duty / 人民法院、人民检察院和公安机关 | 保障犯罪嫌疑人、被告人和其他诉讼参与人依法享有的辩护权和其他诉讼权利 | high |
| 59 | `criminal-procedure-law-2012-a14-p1-root-24` | 14/p1/root | corrected | right / 诉讼参与人 | 提出控告 | high |
| 60 | `criminal-procedure-law-2012-a15-p0-root-25` | 15/p0/root | corrected | duty / 公安机关、人民检察院、人民法院 | 不追究刑事责任；已经追究的，撤销案件、不起诉、终止审理或者宣告无罪 | medium |
| 61 | `criminal-procedure-law-2012-a15-p1-一-26` | 15/p1/一 | corrected | effect / 公安机关、人民检察院、人民法院 | 不追究刑事责任；已经追究的，撤销案件、不起诉、终止审理或者宣告无罪 | high |
| 62 | `criminal-procedure-law-2012-a15-p2-二-27` | 15/p2/二 | corrected | effect / 公安机关、人民检察院、人民法院 | 不追究刑事责任；已经追究的，撤销案件、不起诉、终止审理或者宣告无罪 | high |
| 63 | `criminal-procedure-law-2012-a15-p3-三-28` | 15/p3/三 | corrected | effect / 公安机关、人民检察院、人民法院 | 不追究刑事责任；已经追究的，撤销案件、不起诉、终止审理或者宣告无罪 | high |
| 64 | `criminal-procedure-law-2012-a15-p4-四-29` | 15/p4/四 | corrected | effect / 公安机关、人民检察院、人民法院 | 不追究刑事责任；已经追究的，撤销案件、不起诉、终止审理或者宣告无罪 | high |
| 65 | `criminal-procedure-law-2012-a15-p5-五-30` | 15/p5/五 | corrected | effect / 公安机关、人民检察院、人民法院 | 不追究刑事责任；已经追究的，撤销案件、不起诉、终止审理或者宣告无罪 | high |
| 66 | `criminal-procedure-law-2012-a15-p6-六-31` | 15/p6/六 | corrected | effect / 公安机关、人民检察院、人民法院 | 不追究刑事责任；已经追究的，撤销案件、不起诉、终止审理或者宣告无罪 | high |
| 67 | `criminal-procedure-law-2012-a16-p0-root-32` | 16/p0/root | corrected | procedure / 未标明 | 对外国人犯罪适用本法规定 | high |
| 68 | `criminal-procedure-law-2012-a16-p1-root-33` | 16/p1/root | corrected | procedure / 未标明 | 通过外交途径解决 | high |
| 69 | `criminal-procedure-law-2012-a17-p0-root-34` | 17/p0/root | corrected | permission / 我国司法机关和外国司法机关 | 相互请求刑事司法协助 | high |
| 70 | `criminal-procedure-law-2012-a18-p0-root-35` | 18/p0/root | corrected | procedure / 公安机关 | 进行刑事案件的侦查 | high |
| 71 | `criminal-procedure-law-2012-a18-p1-root-36` | 18/p1/root | corrected | procedure / 人民检察院 | 立案侦查 | high |
| 72 | `criminal-procedure-law-2012-a18-p1-root-37` | 18/p1/root | corrected | permission / 人民检察院 | 立案侦查 | high |
| 73 | `criminal-procedure-law-2012-a18-p2-root-38` | 18/p2/root | corrected | procedure / 人民法院 | 直接受理自诉案件 | high |
| 74 | `criminal-procedure-law-2012-a19-p0-root-39` | 19/p0/root | corrected | procedure / 基层人民法院 | 管辖第一审普通刑事案件 | high |
| 75 | `criminal-procedure-law-2012-a20-p0-root-40` | 20/p0/root | corrected | procedure / 中级人民法院 | 管辖第一审刑事案件 | high |
| 76 | `criminal-procedure-law-2012-a20-p1-一-41` | 20/p1/一 | corrected | procedure / 中级人民法院 | 管辖第一审刑事案件 | high |
| 77 | `criminal-procedure-law-2012-a20-p2-二-42` | 20/p2/二 | corrected | procedure / 中级人民法院 | 管辖第一审刑事案件 | high |
| 78 | `criminal-procedure-law-2012-a21-p0-root-43` | 21/p0/root | corrected | procedure / 高级人民法院 | 管辖第一审刑事案件 | high |
| 79 | `criminal-procedure-law-2012-a22-p0-root-44` | 22/p0/root | corrected | procedure / 最高人民法院 | 管辖第一审刑事案件 | high |
| 80 | `criminal-procedure-law-2012-a23-p0-root-45` | 23/p0/root | corrected | permission / 上级人民法院 | 审判下级人民法院管辖的第一审刑事案件 | high |
| 81 | `criminal-procedure-law-2012-a23-p0-root-46` | 23/p0/root | corrected | permission / 下级人民法院 | 请求将案件移送上一级人民法院审判 | high |
| 82 | `criminal-procedure-law-2012-a24-p0-root-47` | 24/p0/root | corrected | procedure / 犯罪地的人民法院 | 管辖刑事案件 | high |
| 83 | `criminal-procedure-law-2012-a24-p0-root-48` | 24/p0/root | corrected | permission / 被告人居住地的人民法院 | 管辖刑事案件 | high |
| 84 | `criminal-procedure-law-2012-a25-p0-root-49` | 25/p0/root | corrected | procedure / 最初受理的人民法院 | 审判案件 | high |
| 85 | `criminal-procedure-law-2012-a25-p0-root-50` | 25/p0/root | corrected | permission / 人民法院 | 将案件移送主要犯罪地的人民法院审判 | high |
| 86 | `criminal-procedure-law-2012-a26-p0-root-51` | 26/p0/root | corrected | permission / 上级人民法院 | 指定下级人民法院审判管辖不明的案件 | high |
| 87 | `criminal-procedure-law-2012-a26-p0-root-52` | 26/p0/root | corrected | permission / 上级人民法院 | 指定下级人民法院将案件移送其他人民法院审判 | high |
| 88 | `criminal-procedure-law-2012-a27-p0-root-53` | 27/p0/root | corrected | procedure / 专门人民法院 | 适用另行规定的管辖 | high |
| 89 | `criminal-procedure-law-2012-a28-p0-root-54` | 28/p0/root | corrected | duty / 审判人员、检察人员、侦查人员 | 自行回避 | high |
| 90 | `criminal-procedure-law-2012-a28-p0-root-55` | 28/p0/root | corrected | right / 当事人及其法定代理人 | 要求审判人员、检察人员、侦查人员回避 | high |
| 91 | `criminal-procedure-law-2012-a28-p1-一-56` | 28/p1/一 | corrected | procedure / 审判人员、检察人员、侦查人员 | 自行回避 | high |
| 92 | `criminal-procedure-law-2012-a28-p2-二-57` | 28/p2/二 | corrected | procedure / 审判人员、检察人员、侦查人员 | 自行回避 | high |
| 93 | `criminal-procedure-law-2012-a28-p3-三-58` | 28/p3/三 | corrected | procedure / 审判人员、检察人员、侦查人员 | 自行回避 | high |
| 94 | `criminal-procedure-law-2012-a28-p4-四-59` | 28/p4/四 | corrected | procedure / 审判人员、检察人员、侦查人员 | 自行回避 | high |
| 95 | `criminal-procedure-law-2012-a29-p0-root-60` | 29/p0/root | corrected | prohibition / 审判人员、检察人员、侦查人员 | 接受当事人及其委托的人的请客送礼 | high |
| 96 | `criminal-procedure-law-2012-a29-p0-root-61` | 29/p0/root | corrected | prohibition / 审判人员、检察人员、侦查人员 | 违反规定会见当事人及其委托的人 | high |
| 97 | `criminal-procedure-law-2012-a29-p1-root-62` | 29/p1/root | corrected | liability / 审判人员、检察人员、侦查人员 | 依法承担法律责任 | high |
| 98 | `criminal-procedure-law-2012-a29-p1-root-63` | 29/p1/root | corrected | right / 当事人及其法定代理人 | 要求审判人员、检察人员、侦查人员回避 | high |
| 99 | `criminal-procedure-law-2012-a30-p0-root-64` | 30/p0/root | corrected | duty / 院长、检察长、公安机关负责人 | 决定审判人员、检察人员、侦查人员的回避 | high |
| 100 | `criminal-procedure-law-2012-a30-p0-root-65` | 30/p0/root | corrected | procedure / 本院审判委员会 | 决定院长的回避 | high |
