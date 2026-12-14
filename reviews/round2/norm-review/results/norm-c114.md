# norm-c114 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c114.jsonl](<reviews/round2/norm-review/slices-compact/norm-c114.jsonl>) 全部 **100** 个实例，覆盖2009年《刑法》第446—452条17个实例、2020年《刑法》第1—34条83个实例。
- 原文校验：100/100 的 compact quote 与 [inventory_v2.json](<data/semantic/inventory_v2.json>) span.quote 逐字一致，且均等于对应 normalized 条文 `[start:end]` 的连续原文（2009年文本见 [criminal-law-2009.json](<data/normalized/criminal-law-2009.json>)，2020年文本见 [criminal-law-2020.json](<data/normalized/criminal-law-2020.json>)）；因此 `corrected_quote` 全部为 null。
- 表格/区域：100条均为 `table={}`；其中第452条附件一、二有3个 `region=appendix` 实例，其余97条为 `region=main`。不存在税率表、事故表等表格重建问题。
- 库存核对：逐条对照 template、applicability、span、inherited_from、table；100/100 norm_id 均存在于当前 schema_version=3 inventory。
- 专家意见：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 两项缺陷针对劳动合同法第80—95条、立法法第111条，不直接涉及本切片；本报告沿用其“规制对象不得替代主体、动作不得为条号或整句残片、触发条件不得丢失、枚举条件不得独立升格”的口径。
- 附件碎片：skipped-fragments 将刑法第452条附件一、二主干列为应恢复规范、列名文件列为证据成员。本切片 inventory 已含附件主干实例；经与正文1311—1314比对，附件1315—1317是重复规范主干，故拒绝重复实例并将列名文件保留为正文规范的证据范围，并非否认附件主干的规范效力。
- 官方来源：全国人大法律法规数据库《中华人民共和国刑法》2009年文本 <https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=2c909fdd678bf17901678bf6922504bf>；2020年文本 <https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=ff808181796a636a0179822a19640c92>。

## 二、判定口径

1. **模态**：配置刑罚的主句/刑档为 `penalty`；定罪处刑、适用法律、转适用、措施程序为 `procedure`；犯罪成立/排除、战时、主犯从犯等界定为 `definition`；施行、废止、保留、继续有效、不负刑事责任等直接法律效果为 `effect`；“可以”减免为 `permission`，“应当”责任/处罚为 `duty`，“不得/不允许”为 `prohibition`。
2. **主体**：只填条文中的行为/责任/适用主体。国家、法律、国务院、最高人民检察院等在句中是保护对象、规范依据或核准机关时，不替代责任主体；未指明主体时记“未标明”。
3. **动作与后果**：action_key 去除条号、项号、主体和刑罚拼接；完整规范句留在 action_text。刑罚写入 consequence；定义内容留在 action_key，不重复列为 conditions。
4. **条件与例外**：主体身份、行为手段、危害结果、程序前提分别进入 conditions；但书/除外进入 exceptions。主规则含但书时 priority 保持空，例外独立规则才标 `exception`。
5. **拆分与继承**：同一款中主规则与但书权限/义务各有独立法律效果时，利用现有实例分别建模并设置继承；纯条件枚举、列表引导句、附件重复主干拒绝独立成例。年龄档、无损害/有损害分支、故意/过失分支不继承相互矛盾的条件。
6. **阶段**：犯罪定义、刑事责任、刑罚适用和施行衔接为 `general`；管教、专门矫治教育、强制医疗为 `execution`。
7. **时间**：刑期保留“以上/以下”及无期、死刑；生效日期保留完整日期；行为时间范围写入 time_scope，年龄阈值留在 conditions。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| 复核实例 | 100 | 100% |
| confirmed_correct | 0 | 0% |
| corrected | 94 | 94% |
| rejected | 6 | 6% |
| needs_legal_review | 0 | 0% |

置信度：high **92**，medium **8**，low **0**。medium 主要位于立法主体推断、任务条款模态、罪责刑相适应、外交途径及正当防卫/紧急避险的效果建模。

## 四、拒绝与合并实例

| # | norm_id | 条/款/项 | 处理 |
|---:|---|---|---|
| 15 | `criminal-law-2009-a452-p4-root-1315` | 452/p4/root | 附件一主干与正文第452条第一款1311重复；15个列名文件是废止范围的证据成员，不应另立规范。保留1311的完整废止效果，拒绝本重复实例。 |
| 16 | `criminal-law-2009-a452-p21-root-1316` | 452/p21/root | 附件二主干与正文1312、1313重复；保留及行政处罚、行政措施继续有效已在正文建模，8个列名文件应作为证据成员。拒绝本重复实例。 |
| 17 | `criminal-law-2009-a452-p21-root-1317` | 452/p21/root | 附件二刑事责任转适用与正文1314重复；应并入1314，列名文件作为证据成员，不另立规范。 |
| 32 | `criminal-law-2020-a10-p0-root-15` | 10/p0/root | 第10条“依照本法应当负刑事责任”是主规则前提，不是独立duty；原动作“负刑事责任的虽然经过外国审判仍然”为残片。拒绝本实例，前提并入33。 |
| 92 | `criminal-law-2020-a33-p0-root-75` | 33/p0/root | 第33条“主刑的种类如下”只是列表引导句，单独没有完整规范内容；其规范内容由修正后的93—97五项承载，拒绝独立主干实例。 |
| 98 | `criminal-law-2020-a34-p0-root-81` | 34/p0/root | 第34条“附加刑的种类如下”只是列表引导句；本切片仅含第一、二项，不能把不完整列表当成独立完整规范。内容由99—100及同条第三项承载，拒绝主干实例。 |

合计拒绝 **6** 条：1条前提残片、3条附件重复主干、2条列表引导句。拒绝行保持 corrected_template/applicability/quote/inherited_from 均为 null。

## 五、重点修复

- **刑罚与时间**：第446—448条由 other 修正为 penalty，刑罚入 consequence；第446条保留十年以上、无期、死刑全部刑种，第447—448条保留“以上/以下”边界。
- **附件法律效果**：第452条正文拆分废止、保留、继续有效、刑事责任转适用；施行日期完整保留；附件重复主干1315—1317拒绝，列名文件作为证据成员。
- **一般原则与适用范围**：第1—12条清除“法律/国家”等对象错作主体，罪刑法定、平等适用、地域适用、条约管辖、外交途径及溯及力规则分别补全条件和例外。
- **犯罪定义**：第13—16条、第20—27条的定义性内容不再被误标 duty/purpose/prohibition；第16条“但是”为句内构成条件，不是例外。
- **责任主体与年龄档**：第17—19条补全十六周岁、十四至十六周岁、十二至十四周岁、不满十八周岁、七十五周岁、又聋又哑或盲人等主体；核准机关不再替代责任主体。
- **主规则与但书**：第10、18、20、21条利用现有实例拆分主规则与减免权限/义务；第18条第一款用 effect+consequence 保留不负刑事责任与看管医疗两层效果。
- **继承纠正**：删除第449条自继承；第17条第二、三款不继承第一款十六周岁条件；第24条造成损害分支不继承无损害分支；第29条未遂教唆继承一般教唆规则而非未成年人从重规则；第26条补全主犯/犯罪集团定义继承。
- **列表处理**：第33、34条列表引导句92、98拒绝；各项去除序号、补足“主刑/附加刑的种类”主语，并清除项与项之间的虚假继承。

## 六、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见同目录 [norm-c114.jsonl](<reviews/round2/norm-review/results/norm-c114.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 核心结果 |
|---:|---|---|---|---|
| 1 | `criminal-law-2009-a446-p0-root-1301` | 446/p0/root | corrected | penalty；actor=未标明；action=战时在军事行动地区，残害无辜居民或者掠夺无辜居民财物，情节特别严重；time=十年以上有期徒刑、无期徒刑或者死刑；inherited=criminal-law-2009-a446-p0-root-1300 |
| 2 | `criminal-law-2009-a447-p0-root-1302` | 447/p0/root | corrected | penalty；actor=未标明；action=私放俘虏；time=五年以下；inherited=无 |
| 3 | `criminal-law-2009-a447-p0-root-1303` | 447/p0/root | corrected | penalty；actor=未标明；action=私放重要俘虏、私放俘虏多人或者以其他严重情节私放俘虏；time=五年以上；inherited=criminal-law-2009-a447-p0-root-1302 |
| 4 | `criminal-law-2009-a448-p0-root-1304` | 448/p0/root | corrected | penalty；actor=未标明；action=虐待俘虏，情节恶劣；time=三年以下；inherited=无 |
| 5 | `criminal-law-2009-a449-p0-root-1305` | 449/p0/root | corrected | permission；actor=犯罪军人；action=戴罪立功；time=三年以下；inherited=无 |
| 6 | `criminal-law-2009-a449-p0-root-1306` | 449/p0/root | corrected | permission；actor=未标明；action=撤销原判刑罚，不以犯罪论处；time=三年以下；inherited=criminal-law-2009-a449-p0-root-1305 |
| 7 | `criminal-law-2009-a450-p0-root-1307` | 450/p0/root | corrected | procedure；actor=中国人民解放军的现役军官、文职干部、士兵及具有军籍的学员、中国人民武装警察部队的现役警官、文职干部、士兵及具有军籍的学员、执行军事任务的预备役人员和其他人员；action=本章适用于军人违反职责罪的主体范围；time=无；inherited=无 |
| 8 | `criminal-law-2009-a451-p0-root-1308` | 451/p0/root | corrected | definition；actor=未标明；action=本章所称战时，是指国家宣布进入战争状态、部队受领作战任务或者遭敌突然袭击时；time=无；inherited=无 |
| 9 | `criminal-law-2009-a451-p1-root-1309` | 451/p1/root | corrected | definition；actor=未标明；action=部队执行戒严任务或者处置突发性暴力事件时，以战时论；time=无；inherited=criminal-law-2009-a451-p0-root-1308 |
| 10 | `criminal-law-2009-a452-p0-root-1310` | 452/p0/root | corrected | effect；actor=未标明；action=本法自1997年10月1日起施行；time=1997年10月1日起；inherited=无 |
| 11 | `criminal-law-2009-a452-p1-root-1311` | 452/p1/root | corrected | effect；actor=未标明；action=列于本法附件一的条例、补充规定和决定予以废止；time=自本法施行之日起；inherited=criminal-law-2009-a452-p0-root-1310 |
| 12 | `criminal-law-2009-a452-p2-root-1312` | 452/p2/root | corrected | effect；actor=未标明；action=列于本法附件二的补充规定和决定予以保留；time=无；inherited=无 |
| 13 | `criminal-law-2009-a452-p2-root-1313` | 452/p2/root | corrected | effect；actor=未标明；action=有关行政处罚和行政措施的规定继续有效；time=无；inherited=criminal-law-2009-a452-p2-root-1312 |
| 14 | `criminal-law-2009-a452-p2-root-1314` | 452/p2/root | corrected | procedure；actor=未标明；action=有关刑事责任的规定适用本法规定；time=自本法施行之日起；inherited=criminal-law-2009-a452-p2-root-1312、criminal-law-2009-a452-p0-root-1310 |
| 15 | `criminal-law-2009-a452-p4-root-1315` | 452/p4/root | rejected | rejected；附件一主干与正文第452条第一款1311重复；15个列名文件是废止范围的证据成员，不应另立规范。保留1311的完整废止效果，拒绝本重复实例。 |
| 16 | `criminal-law-2009-a452-p21-root-1316` | 452/p21/root | rejected | rejected；附件二主干与正文1312、1313重复；保留及行政处罚、行政措施继续有效已在正文建模，8个列名文件应作为证据成员。拒绝本重复实例。 |
| 17 | `criminal-law-2009-a452-p21-root-1317` | 452/p21/root | rejected | rejected；附件二刑事责任转适用与正文1314重复；应并入1314，列名文件作为证据成员，不另立规范。 |
| 18 | `criminal-law-2020-a1-p0-root-1` | 1/p0/root | corrected | purpose；actor=全国人民代表大会；action=制定本法；time=无；inherited=无 |
| 19 | `criminal-law-2020-a2-p0-root-2` | 2/p0/root | corrected | other；actor=未标明；action=用刑罚同一切犯罪行为作斗争；time=无；inherited=无 |
| 20 | `criminal-law-2020-a3-p0-root-3` | 3/p0/root | corrected | procedure；actor=未标明；action=依照法律定罪处刑；time=无；inherited=无 |
| 21 | `criminal-law-2020-a3-p0-root-4` | 3/p0/root | corrected | prohibition；actor=未标明；action=定罪处刑；time=无；inherited=无 |
| 22 | `criminal-law-2020-a4-p0-root-5` | 4/p0/root | corrected | other；actor=未标明；action=在适用法律上一律平等；time=无；inherited=无 |
| 23 | `criminal-law-2020-a4-p0-root-6` | 4/p0/root | corrected | prohibition；actor=任何人；action=有超越法律的特权；time=无；inherited=criminal-law-2020-a4-p0-root-5 |
| 24 | `criminal-law-2020-a5-p0-root-7` | 5/p0/root | corrected | liability；actor=未标明；action=刑罚的轻重与犯罪分子所犯罪行和承担的刑事责任相适应；time=无；inherited=无 |
| 25 | `criminal-law-2020-a6-p0-root-8` | 6/p0/root | corrected | procedure；actor=未标明；action=适用本法；time=无；inherited=无 |
| 26 | `criminal-law-2020-a6-p1-root-9` | 6/p1/root | corrected | procedure；actor=未标明；action=适用本法；time=无；inherited=criminal-law-2020-a6-p0-root-8 |
| 27 | `criminal-law-2020-a6-p2-root-10` | 6/p2/root | corrected | definition；actor=未标明；action=犯罪的行为或者结果有一项发生在中华人民共和国领域内的，就认为是在中华人民共和国领域内犯罪；time=无；inherited=criminal-law-2020-a6-p0-root-8 |
| 28 | `criminal-law-2020-a7-p0-root-11` | 7/p0/root | corrected | procedure；actor=中华人民共和国公民；action=适用本法；time=三年以下；inherited=无 |
| 29 | `criminal-law-2020-a7-p1-root-12` | 7/p1/root | corrected | procedure；actor=中华人民共和国国家工作人员和军人；action=适用本法；time=无；inherited=无 |
| 30 | `criminal-law-2020-a8-p0-root-13` | 8/p0/root | corrected | permission；actor=外国人；action=适用本法；time=三年以上；inherited=无 |
| 31 | `criminal-law-2020-a9-p0-root-14` | 9/p0/root | corrected | procedure；actor=中华人民共和国；action=适用本法；time=无；inherited=无 |
| 32 | `criminal-law-2020-a10-p0-root-15` | 10/p0/root | rejected | rejected；第10条“依照本法应当负刑事责任”是主规则前提，不是独立duty；原动作“负刑事责任的虽然经过外国审判仍然”为残片。拒绝本实例，前提并入33。 |
| 33 | `criminal-law-2020-a10-p0-root-16` | 10/p0/root | corrected | permission；actor=未标明；action=依照本法追究；time=无；inherited=无 |
| 34 | `criminal-law-2020-a10-p0-root-17` | 10/p0/root | corrected | permission；actor=未标明；action=免除或者减轻处罚；time=无；inherited=criminal-law-2020-a10-p0-root-16 |
| 35 | `criminal-law-2020-a11-p0-root-18` | 11/p0/root | corrected | procedure；actor=享有外交特权和豁免权的外国人；action=通过外交途径解决刑事责任；time=无；inherited=无 |
| 36 | `criminal-law-2020-a12-p0-root-19` | 12/p0/root | corrected | procedure；actor=未标明；action=适用当时的法律；time=中华人民共和国成立以后本法施行以前；inherited=无 |
| 37 | `criminal-law-2020-a12-p0-root-20` | 12/p0/root | corrected | procedure；actor=未标明；action=按照当时的法律追究刑事责任；time=中华人民共和国成立以后本法施行以前；inherited=无 |
| 38 | `criminal-law-2020-a12-p1-root-21` | 12/p1/root | corrected | effect；actor=未标明；action=生效判决继续有效；time=本法施行以前；inherited=无 |
| 39 | `criminal-law-2020-a13-p0-root-22` | 13/p0/root | corrected | definition；actor=未标明；action=一切危害国家主权、领土完整和安全，分裂国家、颠覆人民民主专政的政权和推翻社会主义制度，破坏社会秩序和经济秩序，侵犯国有财产或者劳动群众集体所有的财产，侵犯公民私人所有的财产，侵犯公民的人身权利、民主权利和其他权利，以及其他危害社会的行为，依照法律应当受刑罚处罚的，是犯罪；time=无；inherited=无 |
| 40 | `criminal-law-2020-a14-p0-root-23` | 14/p0/root | corrected | definition；actor=未标明；action=明知自己的行为会发生危害社会的结果，并且希望或者放任这种结果发生，因而构成犯罪的，是故意犯罪；time=无；inherited=无 |
| 41 | `criminal-law-2020-a14-p1-root-24` | 14/p1/root | corrected | duty；actor=故意犯罪人；action=负刑事责任；time=无；inherited=criminal-law-2020-a14-p0-root-23 |
| 42 | `criminal-law-2020-a15-p0-root-25` | 15/p0/root | corrected | definition；actor=未标明；action=应当预见自己的行为可能发生危害社会的结果，因为疏忽大意而没有预见，或者已经预见而轻信能够避免，以致发生这种结果的，是过失犯罪；time=无；inherited=无 |
| 43 | `criminal-law-2020-a15-p1-root-26` | 15/p1/root | corrected | duty；actor=过失犯罪人；action=负刑事责任；time=无；inherited=criminal-law-2020-a15-p0-root-25 |
| 44 | `criminal-law-2020-a16-p0-root-27` | 16/p0/root | corrected | definition；actor=未标明；action=行为在客观上虽然造成了损害结果，但是不是出于故意或者过失，而是由于不能抗拒或者不能预见的原因所引起的，不是犯罪；time=无；inherited=无 |
| 45 | `criminal-law-2020-a17-p0-root-28` | 17/p0/root | corrected | duty；actor=已满十六周岁的人；action=负刑事责任；time=无；inherited=无 |
| 46 | `criminal-law-2020-a17-p1-root-29` | 17/p1/root | corrected | duty；actor=已满十四周岁不满十六周岁的人；action=负刑事责任；time=无；inherited=无 |
| 47 | `criminal-law-2020-a17-p2-root-30` | 17/p2/root | corrected | duty；actor=已满十二周岁不满十四周岁的人；action=负刑事责任；time=无；inherited=无 |
| 48 | `criminal-law-2020-a17-p3-root-31` | 17/p3/root | corrected | duty；actor=不满十八周岁的人；action=从轻或者减轻处罚；time=无；inherited=criminal-law-2020-a17-p0-root-28、criminal-law-2020-a17-p1-root-29、criminal-law-2020-a17-p2-root-30 |
| 49 | `criminal-law-2020-a17-p4-root-32` | 17/p4/root | corrected | procedure；actor=父母或者其他监护人；action=加以管教；time=无；inherited=无 |
| 50 | `criminal-law-2020-a17-p4-root-33` | 17/p4/root | corrected | procedure；actor=未标明；action=进行专门矫治教育；time=无；inherited=criminal-law-2020-a17-p4-root-32 |
| 51 | `criminal-law-2020-a17之一-p0-root-34` | 17之一/p0/root | corrected | permission；actor=已满七十五周岁的人；action=从轻或者减轻处罚；time=无；inherited=无 |
| 52 | `criminal-law-2020-a17之一-p0-root-35` | 17之一/p0/root | corrected | duty；actor=已满七十五周岁的人；action=从轻或者减轻处罚；time=无；inherited=无 |
| 53 | `criminal-law-2020-a18-p0-root-36` | 18/p0/root | corrected | effect；actor=精神病人；action=不负刑事责任；time=无；inherited=无 |
| 54 | `criminal-law-2020-a18-p0-root-37` | 18/p0/root | corrected | duty；actor=政府；action=强制医疗；time=无；inherited=criminal-law-2020-a18-p0-root-36 |
| 55 | `criminal-law-2020-a18-p1-root-38` | 18/p1/root | corrected | duty；actor=间歇性的精神病人；action=负刑事责任；time=无；inherited=无 |
| 56 | `criminal-law-2020-a18-p2-root-39` | 18/p2/root | corrected | duty；actor=尚未完全丧失辨认或者控制自己行为能力的精神病人；action=负刑事责任；time=无；inherited=无 |
| 57 | `criminal-law-2020-a18-p2-root-40` | 18/p2/root | corrected | permission；actor=尚未完全丧失辨认或者控制自己行为能力的精神病人；action=从轻或者减轻处罚；time=无；inherited=criminal-law-2020-a18-p2-root-39 |
| 58 | `criminal-law-2020-a18-p3-root-41` | 18/p3/root | corrected | duty；actor=醉酒的人；action=负刑事责任；time=无；inherited=无 |
| 59 | `criminal-law-2020-a19-p0-root-42` | 19/p0/root | corrected | permission；actor=又聋又哑的人或者盲人；action=从轻、减轻或者免除处罚；time=无；inherited=无 |
| 60 | `criminal-law-2020-a20-p0-root-43` | 20/p0/root | corrected | effect；actor=正当防卫人；action=属于正当防卫，不负刑事责任；time=无；inherited=无 |
| 61 | `criminal-law-2020-a20-p1-root-44` | 20/p1/root | corrected | duty；actor=防卫过当人；action=负刑事责任；time=无；inherited=criminal-law-2020-a20-p0-root-43 |
| 62 | `criminal-law-2020-a20-p1-root-45` | 20/p1/root | corrected | duty；actor=防卫过当人；action=减轻或者免除处罚；time=无；inherited=criminal-law-2020-a20-p1-root-44 |
| 63 | `criminal-law-2020-a20-p2-root-46` | 20/p2/root | corrected | effect；actor=正当防卫人；action=不属于防卫过当，不负刑事责任；time=无；inherited=criminal-law-2020-a20-p0-root-43 |
| 64 | `criminal-law-2020-a21-p0-root-47` | 21/p0/root | corrected | effect；actor=紧急避险人；action=不负刑事责任；time=无；inherited=无 |
| 65 | `criminal-law-2020-a21-p1-root-48` | 21/p1/root | corrected | duty；actor=避险过当人；action=负刑事责任；time=无；inherited=criminal-law-2020-a21-p0-root-47 |
| 66 | `criminal-law-2020-a21-p1-root-49` | 21/p1/root | corrected | duty；actor=避险过当人；action=减轻或者免除处罚；time=无；inherited=criminal-law-2020-a21-p1-root-48 |
| 67 | `criminal-law-2020-a21-p2-root-50` | 21/p2/root | corrected | procedure；actor=职务上、业务上负有特定责任的人；action=不适用第一款中关于避免本人危险的规定；time=无；inherited=criminal-law-2020-a21-p0-root-47 |
| 68 | `criminal-law-2020-a22-p0-root-51` | 22/p0/root | corrected | definition；actor=未标明；action=为了犯罪，准备工具、制造条件的，是犯罪预备；time=无；inherited=无 |
| 69 | `criminal-law-2020-a22-p1-root-52` | 22/p1/root | corrected | permission；actor=预备犯；action=比照既遂犯从轻、减轻处罚或者免除处罚；time=无；inherited=criminal-law-2020-a22-p0-root-51 |
| 70 | `criminal-law-2020-a23-p0-root-53` | 23/p0/root | corrected | definition；actor=未标明；action=已经着手实行犯罪，由于犯罪分子意志以外的原因而未得逞的，是犯罪未遂；time=无；inherited=无 |
| 71 | `criminal-law-2020-a23-p1-root-54` | 23/p1/root | corrected | permission；actor=未遂犯；action=比照既遂犯从轻或者减轻处罚；time=无；inherited=criminal-law-2020-a23-p0-root-53 |
| 72 | `criminal-law-2020-a24-p0-root-55` | 24/p0/root | corrected | definition；actor=未标明；action=在犯罪过程中，自动放弃犯罪或者自动有效地防止犯罪结果发生的，是犯罪中止；time=无；inherited=无 |
| 73 | `criminal-law-2020-a24-p1-root-56` | 24/p1/root | corrected | duty；actor=中止犯；action=免除处罚；time=无；inherited=criminal-law-2020-a24-p0-root-55 |
| 74 | `criminal-law-2020-a24-p1-root-57` | 24/p1/root | corrected | duty；actor=中止犯；action=减轻处罚；time=无；inherited=criminal-law-2020-a24-p0-root-55 |
| 75 | `criminal-law-2020-a25-p0-root-58` | 25/p0/root | corrected | definition；actor=未标明；action=共同犯罪是指二人以上共同故意犯罪；time=无；inherited=无 |
| 76 | `criminal-law-2020-a25-p1-root-59` | 25/p1/root | corrected | definition；actor=未标明；action=二人以上共同过失犯罪，不以共同犯罪论处；time=无；inherited=criminal-law-2020-a25-p0-root-58 |
| 77 | `criminal-law-2020-a25-p1-root-60` | 25/p1/root | corrected | duty；actor=未标明；action=按照他们所犯的罪分别处罚；time=无；inherited=criminal-law-2020-a25-p1-root-59 |
| 78 | `criminal-law-2020-a26-p0-root-61` | 26/p0/root | corrected | definition；actor=未标明；action=组织、领导犯罪集团进行犯罪活动的或者在共同犯罪中起主要作用的，是主犯；time=无；inherited=无 |
| 79 | `criminal-law-2020-a26-p1-root-62` | 26/p1/root | corrected | definition；actor=未标明；action=三人以上为共同实施犯罪而组成的较为固定的犯罪组织，是犯罪集团；time=无；inherited=无 |
| 80 | `criminal-law-2020-a26-p2-root-63` | 26/p2/root | corrected | duty；actor=组织、领导犯罪集团的首要分子；action=按照集团所犯的全部罪行处罚；time=无；inherited=criminal-law-2020-a26-p0-root-61、criminal-law-2020-a26-p1-root-62 |
| 81 | `criminal-law-2020-a26-p3-root-64` | 26/p3/root | corrected | duty；actor=主犯；action=按照其所参与的或者组织、指挥的全部犯罪处罚；time=无；inherited=criminal-law-2020-a26-p0-root-61、criminal-law-2020-a26-p2-root-63 |
| 82 | `criminal-law-2020-a27-p0-root-65` | 27/p0/root | corrected | definition；actor=未标明；action=在共同犯罪中起次要或者辅助作用的，是从犯；time=无；inherited=无 |
| 83 | `criminal-law-2020-a27-p1-root-66` | 27/p1/root | corrected | duty；actor=从犯；action=从轻、减轻处罚或者免除处罚；time=无；inherited=criminal-law-2020-a27-p0-root-65 |
| 84 | `criminal-law-2020-a28-p0-root-67` | 28/p0/root | corrected | duty；actor=被胁迫参加犯罪的人；action=按照他的犯罪情节减轻处罚或者免除处罚；time=无；inherited=无 |
| 85 | `criminal-law-2020-a29-p0-root-68` | 29/p0/root | corrected | duty；actor=教唆犯；action=按照他在共同犯罪中所起的作用处罚；time=无；inherited=无 |
| 86 | `criminal-law-2020-a29-p0-root-69` | 29/p0/root | corrected | duty；actor=教唆犯；action=从重处罚；time=无；inherited=criminal-law-2020-a29-p0-root-68 |
| 87 | `criminal-law-2020-a29-p1-root-70` | 29/p1/root | corrected | permission；actor=教唆犯；action=从轻或者减轻处罚；time=无；inherited=criminal-law-2020-a29-p0-root-68 |
| 88 | `criminal-law-2020-a30-p0-root-71` | 30/p0/root | corrected | duty；actor=公司、企业、事业单位、机关、团体；action=负刑事责任；time=无；inherited=无 |
| 89 | `criminal-law-2020-a31-p0-root-72` | 31/p0/root | corrected | penalty；actor=单位；action=对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员判处刑罚；time=无；inherited=criminal-law-2020-a30-p0-root-71 |
| 90 | `criminal-law-2020-a31-p0-root-73` | 31/p0/root | corrected | procedure；actor=未标明；action=依照规定；time=无；inherited=criminal-law-2020-a31-p0-root-72 |
| 91 | `criminal-law-2020-a32-p0-root-74` | 32/p0/root | corrected | definition；actor=未标明；action=刑罚分为主刑和附加刑；time=无；inherited=无 |
| 92 | `criminal-law-2020-a33-p0-root-75` | 33/p0/root | rejected | rejected；第33条“主刑的种类如下”只是列表引导句，单独没有完整规范内容；其规范内容由修正后的93—97五项承载，拒绝独立主干实例。 |
| 93 | `criminal-law-2020-a33-p1-一-76` | 33/p1/一 | corrected | definition；actor=未标明；action=主刑的种类包括管制；time=无；inherited=无 |
| 94 | `criminal-law-2020-a33-p2-二-77` | 33/p2/二 | corrected | definition；actor=未标明；action=主刑的种类包括拘役；time=无；inherited=无 |
| 95 | `criminal-law-2020-a33-p3-三-78` | 33/p3/三 | corrected | definition；actor=未标明；action=主刑的种类包括有期徒刑；time=无；inherited=无 |
| 96 | `criminal-law-2020-a33-p4-四-79` | 33/p4/四 | corrected | definition；actor=未标明；action=主刑的种类包括无期徒刑；time=无；inherited=无 |
| 97 | `criminal-law-2020-a33-p5-五-80` | 33/p5/五 | corrected | definition；actor=未标明；action=主刑的种类包括死刑；time=无；inherited=无 |
| 98 | `criminal-law-2020-a34-p0-root-81` | 34/p0/root | rejected | rejected；第34条“附加刑的种类如下”只是列表引导句；本切片仅含第一、二项，不能把不完整列表当成独立完整规范。内容由99—100及同条第三项承载，拒绝主干实例。 |
| 99 | `criminal-law-2020-a34-p1-一-82` | 34/p1/一 | corrected | definition；actor=未标明；action=附加刑的种类包括罚金；time=无；inherited=无 |
| 100 | `criminal-law-2020-a34-p2-二-83` | 34/p2/二 | corrected | definition；actor=未标明；action=附加刑的种类包括剥夺政治权利；time=无；inherited=无 |
