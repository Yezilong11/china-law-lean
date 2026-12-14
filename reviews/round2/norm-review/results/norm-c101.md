# norm-c101 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c101.jsonl](<reviews/round2/norm-review/slices-compact/norm-c101.jsonl>) 全部 **100** 个实例，均为《中华人民共和国刑法》`criminal-law-2009` 第1—42条。
- 逐条比对 [criminal-law-2009.json](<data/normalized/criminal-law-2009.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。compact 切片与 inventory 的语义字段一致；conditions/exceptions 仅存在切片字符串与 inventory 带 polarity/scope 对象的表示差异。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 报告直接覆盖劳动合同法和立法法，未直接覆盖本片，但本片复现了同类“法源/对象冒充主体、动作残片、前提丢失、错误继承”缺陷。
- skipped-fragments 报告中 `criminal-law-2009` 的27个隔离碎片均为第452条附件（2个应恢复规范、25个仅证据），不在本片第1—42条范围；本片无 skipped_fragments 恢复问题。
- 引文核验：100/100 原 quote 与 normalized 条文及 inventory span 逐字一致；全部 region=main、table={}。另对 6 条扩展/收窄 corrected_quote，均已断言为对应条文连续子串。
- 版本提示：normalized 元数据为 `official_status=已修改`、`published=2009-08-27`、`effective=2009-08-27`。本报告按仓内2009年文本复核，不把该版本描述为当前有效文本。官方链接取自 normalized 的 `source.detail_url`，未声称另作在线版本核验。
- 未修改 inventory、黄金集、源码或 normalized 数据；仅写入本切片指定结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 91 |
| rejected | 9 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 100 |
| medium | 0 |
| low | 0 |

- 修正模板ID共 91 个且全部唯一；所有非空 corrected_inherited_from 引用均为仓库已存在 norm_id，无自引用。
- 继承关系发生修正的已修正实例：27 条。拒绝实例的 corrected_template/applicability/quote/inherited_from 均为 null。

## 三、主要缺陷与处理

1. **主体错配**：将“法律”“国家”“组织”“监护人”“政府”“人员”等法源、对象或泛称当作规范主体。对适用刑法、定罪量刑、刑罚执行分别改为人民法院、国家司法机关、公安机关、执行机关、政府、用人单位或具体犯罪人/单位。
2. **模态重分层**：罪刑法定禁止、平等原则、罪责刑相适应、年龄/责任能力、正当防卫与紧急避险、犯罪预备/未遂/中止/共同犯罪等按义务、禁止、权限、定义或法律效果重新归类；删除把“应当预见”当义务、把“为了犯罪”当立法目的等误判。
3. **动作与条件分离**：清除“第X条”“一/二”等条号项号污染及“但是”“仍然”“下列”等残片；将时间、年龄、罪名、罪量、损害、鉴定、必要等前提移入 conditions/exceptions/time_scope。
4. **继承修正**：第20项继承第19项时间范围；第24/26/32/34/37/41—47/49/51—57/61/63/66—67/70/82/85/87/91—96/99项按定义、基础规则或同条上下文重建继承；删除第29→30、第53→54、第66→67、第81→82等错误继承。
5. **拆分与合并**：第10条原3项收敛为2项，残片重复项拒绝；第33条主刑5项、第34条附加刑3项分别合并为完整定义，清单成员拒绝；第37条免刑与非刑罚措施保留为2项；第18、20、21、36等复合规则在现有100行内完整保留主规则与但书，并在证据中注明可进一步工程拆分。
6. **表格与碎片**：本片无表格规范，table 均确认空对象；两份专家报告中的税率表、事故表、港澳附件及刑法附件隔离问题不适用于第1—42条。

## 四、需工程修复清单

- 主体识别：不要把“法律/行政法规”等规范依据当 actor；对被动句和“由……执行/适用/处罚”识别真实施事者；保留单位犯罪五类主体及“直接负责的主管人员和其他直接责任人员”双罚对象。
- 分句与继承：同段首句的时间范围应继承到后续分支；但书后的独立权限/义务另成实例；禁止按前一项顺序无条件继承，尤其第17条年龄分支、第24条中止分支、第29条教唆分支、第34条清单与独立适用。
- 清单处理：第33、34条应先合并“种类如下＋全部成员”为一个定义，成员不得单独成规范；第39条义务清单则可保留引导义务并让每项继承执行期间与义务主体。
- 法律效果与定义：对“是故意犯罪/过失犯罪/主犯/从犯/犯罪预备/未遂/中止”“不负刑事责任”“不以共同犯罪论处”“继续有效”建立 definition/effect，而不是 other 或 duty。
- 条件去重与 OR：第36条第二款的“罚金且财产不足”与“没收财产”是择一条件，不得拆成重复 AND 列表；第20、22、33、41、45条但书应保留完整触发要件。
- 引文 span：合并清单时扩展 corrected_quote 到完整连续条文；拆分权限时收窄到对应分句，并同步更新 span/quote_sha256。

## 五、需仲裁/政策确认清单

- **法律实体争议：无。** 本片未使用 needs_legal_review；所有裁决以仓内 normalized 条文为直接依据。
- **工程政策待确认**：定义和法律效果是否全部进入规范库；本报告按已有 modality 枚举保留为 definition/effect。若项目只收行为规范，应另设定义/效果库而不是标为 other。
- **粒度政策待确认**：第18条“不负刑事责任＋责令看管医疗＋政府强制医疗”、第20条“旧法追究＋新法例外”、第36条“赔偿判罚＋民事赔偿优先”可在后续工程中进一步拆成更多实例；本报告在100行范围内保持完整语义，不丢但书。
- **版本政策待确认**：本片是2009年版本，后续修正可能改变刑事责任年龄、袭警罪等范围；合并到当前有效版本前需按官方版本重新映射条文和 span。

## 六、100条逐条裁决

| # | norm_id | 条 | 裁决 | 置信度 | 修正后模态/主体/动作或拒绝理由 |
|---:|---|---:|---|---|---|
| 1 | `criminal-law-2009-a1-p0-root-1` | 1 | corrected | high | purpose / 全国人民代表大会 / 制定本法 / general |
| 2 | `criminal-law-2009-a2-p0-root-2` | 2 | corrected | high | other / 国家 / 用刑罚同一切犯罪行为作斗争，以保卫国家安全，保卫人民民主专政的政权和社会主义制度，保护国有财产和劳动群众集体所有的财产，保护公民私人所有的财产，保护公民的人身权利、民主权利和其他权利，维护社会秩序、经济秩序，保障社会主义建设事业的顺利进行 / general |
| 3 | `criminal-law-2009-a3-p0-root-3` | 3 | corrected | high | duty / 人民法院 / 依照法律定罪处刑 / decision |
| 4 | `criminal-law-2009-a3-p0-root-4` | 3 | corrected | high | prohibition / 人民法院 / 定罪处刑 / decision |
| 5 | `criminal-law-2009-a4-p0-root-5` | 4 | corrected | high | duty / 人民法院 / 在适用法律上一律平等 / decision |
| 6 | `criminal-law-2009-a4-p0-root-6` | 4 | corrected | high | prohibition / 任何人 / 有超越法律的特权 / general |
| 7 | `criminal-law-2009-a5-p0-root-7` | 5 | corrected | high | duty / 人民法院 / 使刑罚的轻重与犯罪分子所犯罪行和承担的刑事责任相适应 / decision |
| 8 | `criminal-law-2009-a6-p0-root-8` | 6 | corrected | high | procedure / 人民法院 / 适用本法 / decision |
| 9 | `criminal-law-2009-a6-p1-root-9` | 6 | corrected | high | procedure / 人民法院 / 适用本法 / decision |
| 10 | `criminal-law-2009-a6-p2-root-10` | 6 | corrected | high | definition / 未标明 / 将犯罪的行为或者结果有一项发生在中华人民共和国领域内的，认为是在中华人民共和国领域内犯罪 / general |
| 11 | `criminal-law-2009-a7-p0-root-11` | 7 | corrected | high | procedure / 人民法院 / 适用本法 / decision |
| 12 | `criminal-law-2009-a7-p1-root-12` | 7 | corrected | high | procedure / 人民法院 / 适用本法 / decision |
| 13 | `criminal-law-2009-a8-p0-root-13` | 8 | corrected | high | permission / 人民法院 / 适用本法 / decision |
| 14 | `criminal-law-2009-a9-p0-root-14` | 9 | corrected | high | procedure / 中华人民共和国 / 行使刑事管辖权，适用本法 / decision |
| 15 | `criminal-law-2009-a10-p0-root-15` | 10 | rejected | high | 原实例把“依照本法应当负刑事责任”这一前提切成 duty，动作以“仍然”结尾，且与第16项重复覆盖外国审判后的追究规则；并入 criminal-law-2009-a10-p0-root-16，不独立成例。 |
| 16 | `criminal-law-2009-a10-p0-root-16` | 10 | corrected | high | permission / 国家司法机关 / 依照本法追究 / decision |
| 17 | `criminal-law-2009-a10-p0-root-17` | 10 | corrected | high | permission / 人民法院 / 免除或者减轻处罚 / decision |
| 18 | `criminal-law-2009-a11-p0-root-18` | 11 | corrected | high | procedure / 中华人民共和国 / 通过外交途径解决享有外交特权和豁免权的外国人的刑事责任 / general |
| 19 | `criminal-law-2009-a12-p0-root-19` | 12 | corrected | high | procedure / 人民法院 / 适用当时的法律 / decision |
| 20 | `criminal-law-2009-a12-p0-root-20` | 12 | corrected | high | procedure / 人民法院 / 按照当时的法律追究刑事责任；本法不认为是犯罪或者处刑较轻的，适用本法 / decision |
| 21 | `criminal-law-2009-a12-p1-root-21` | 12 | corrected | high | effect / 人民法院 / 维持生效判决的效力 / decision |
| 22 | `criminal-law-2009-a13-p0-root-22` | 13 | corrected | high | definition / 未标明 / 认定犯罪 / general |
| 23 | `criminal-law-2009-a14-p0-root-23` | 14 | corrected | high | definition / 犯罪人 / 认定故意犯罪 / general |
| 24 | `criminal-law-2009-a14-p1-root-24` | 14 | corrected | high | duty / 故意犯罪人 / 负刑事责任 / general |
| 25 | `criminal-law-2009-a15-p0-root-25` | 15 | corrected | high | definition / 犯罪人 / 认定过失犯罪 / general |
| 26 | `criminal-law-2009-a15-p1-root-26` | 15 | corrected | high | duty / 过失犯罪人 / 负刑事责任 / general |
| 27 | `criminal-law-2009-a16-p0-root-27` | 16 | corrected | high | effect / 行为人 / 排除犯罪 / general |
| 28 | `criminal-law-2009-a17-p0-root-28` | 17 | corrected | high | duty / 已满十六周岁的犯罪人 / 负刑事责任 / general |
| 29 | `criminal-law-2009-a17-p1-root-29` | 17 | corrected | high | duty / 已满十四周岁不满十六周岁的犯罪人 / 负刑事责任 / general |
| 30 | `criminal-law-2009-a17-p2-root-30` | 17 | corrected | high | duty / 已满十四周岁不满十八周岁的犯罪人 / 从轻或者减轻处罚 / decision |
| 31 | `criminal-law-2009-a17-p3-root-31` | 17 | corrected | high | duty / 人民法院 / 责令家长或者监护人加以管教 / decision |
| 32 | `criminal-law-2009-a17-p3-root-32` | 17 | corrected | high | permission / 政府 / 收容教养 / execution |
| 33 | `criminal-law-2009-a18-p0-root-33` | 18 | corrected | high | effect / 精神病人 / 排除刑事责任 / general |
| 34 | `criminal-law-2009-a18-p0-root-34` | 18 | corrected | high | duty / 政府 / 强制医疗 / execution |
| 35 | `criminal-law-2009-a18-p1-root-35` | 18 | corrected | high | duty / 间歇性精神病人 / 负刑事责任 / general |
| 36 | `criminal-law-2009-a18-p2-root-36` | 18 | corrected | high | duty / 尚未完全丧失辨认或者控制自己行为能力的精神病人 / 负刑事责任 / general |
| 37 | `criminal-law-2009-a18-p2-root-37` | 18 | corrected | high | permission / 人民法院 / 从轻或者减轻处罚 / decision |
| 38 | `criminal-law-2009-a18-p3-root-38` | 18 | corrected | high | duty / 醉酒的人 / 负刑事责任 / general |
| 39 | `criminal-law-2009-a19-p0-root-39` | 19 | corrected | high | permission / 人民法院 / 从轻、减轻或者免除处罚 / decision |
| 40 | `criminal-law-2009-a20-p0-root-40` | 20 | corrected | high | effect / 防卫人 / 确认正当防卫并排除刑事责任 / general |
| 41 | `criminal-law-2009-a20-p1-root-41` | 20 | corrected | high | duty / 防卫过当人 / 负刑事责任 / decision |
| 42 | `criminal-law-2009-a20-p1-root-42` | 20 | corrected | high | duty / 人民法院 / 减轻或者免除处罚 / decision |
| 43 | `criminal-law-2009-a20-p2-root-43` | 20 | corrected | high | effect / 防卫人 / 排除防卫过当并排除刑事责任 / general |
| 44 | `criminal-law-2009-a21-p0-root-44` | 21 | corrected | high | effect / 紧急避险人 / 确认紧急避险并排除刑事责任 / general |
| 45 | `criminal-law-2009-a21-p1-root-45` | 21 | corrected | high | duty / 紧急避险过当人 / 负刑事责任 / decision |
| 46 | `criminal-law-2009-a21-p1-root-46` | 21 | corrected | high | duty / 人民法院 / 减轻或者免除处罚 / decision |
| 47 | `criminal-law-2009-a21-p2-root-47` | 21 | corrected | high | effect / 职务上、业务上负有特定责任的人 / 排除第一款中关于避免本人危险规定的适用 / general |
| 48 | `criminal-law-2009-a22-p0-root-48` | 22 | corrected | high | definition / 犯罪预备人 / 认定犯罪预备 / general |
| 49 | `criminal-law-2009-a22-p1-root-49` | 22 | corrected | high | permission / 人民法院 / 比照既遂犯从轻、减轻处罚或者免除处罚 / decision |
| 50 | `criminal-law-2009-a23-p0-root-50` | 23 | corrected | high | definition / 犯罪未遂人 / 认定犯罪未遂 / general |
| 51 | `criminal-law-2009-a23-p1-root-51` | 23 | corrected | high | permission / 人民法院 / 比照既遂犯从轻或者减轻处罚 / decision |
| 52 | `criminal-law-2009-a24-p0-root-52` | 24 | corrected | high | definition / 犯罪中止人 / 认定犯罪中止 / general |
| 53 | `criminal-law-2009-a24-p1-root-53` | 24 | corrected | high | duty / 人民法院 / 免除处罚 / decision |
| 54 | `criminal-law-2009-a24-p1-root-54` | 24 | corrected | high | duty / 人民法院 / 减轻处罚 / decision |
| 55 | `criminal-law-2009-a25-p0-root-55` | 25 | corrected | high | definition / 二人以上的犯罪人 / 认定共同犯罪 / general |
| 56 | `criminal-law-2009-a25-p1-root-56` | 25 | corrected | high | effect / 二人以上共同过失犯罪人 / 排除共同犯罪认定 / general |
| 57 | `criminal-law-2009-a25-p1-root-57` | 25 | corrected | high | duty / 二人以上共同过失犯罪人 / 按照他们所犯的罪分别处罚 / decision |
| 58 | `criminal-law-2009-a26-p0-root-58` | 26 | corrected | high | definition / 主犯 / 认定主犯 / general |
| 59 | `criminal-law-2009-a26-p1-root-59` | 26 | corrected | high | definition / 犯罪集团 / 认定犯罪集团 / general |
| 60 | `criminal-law-2009-a26-p2-root-60` | 26 | corrected | high | duty / 人民法院 / 按照集团所犯的全部罪行处罚 / decision |
| 61 | `criminal-law-2009-a26-p3-root-61` | 26 | corrected | high | duty / 人民法院 / 按照其所参与的或者组织、指挥的全部犯罪处罚 / decision |
| 62 | `criminal-law-2009-a27-p0-root-62` | 27 | corrected | high | definition / 从犯 / 认定从犯 / general |
| 63 | `criminal-law-2009-a27-p1-root-63` | 27 | corrected | high | duty / 人民法院 / 从轻、减轻处罚或者免除处罚 / decision |
| 64 | `criminal-law-2009-a28-p0-root-64` | 28 | corrected | high | duty / 人民法院 / 按照他的犯罪情节减轻处罚或者免除处罚 / decision |
| 65 | `criminal-law-2009-a29-p0-root-65` | 29 | corrected | high | duty / 人民法院 / 按照他在共同犯罪中所起的作用处罚 / decision |
| 66 | `criminal-law-2009-a29-p0-root-66` | 29 | corrected | high | duty / 人民法院 / 从重处罚 / decision |
| 67 | `criminal-law-2009-a29-p1-root-67` | 29 | corrected | high | permission / 人民法院 / 从轻或者减轻处罚 / decision |
| 68 | `criminal-law-2009-a30-p0-root-68` | 30 | corrected | high | duty / 公司、企业、事业单位、机关、团体 / 负刑事责任 / general |
| 69 | `criminal-law-2009-a31-p0-root-69` | 31 | corrected | high | penalty / 人民法院 / 对单位判处罚金，并对其直接负责的主管人员和其他直接责任人员判处刑罚 / decision |
| 70 | `criminal-law-2009-a31-p0-root-70` | 31 | corrected | high | procedure / 人民法院 / 依照规定 / decision |
| 71 | `criminal-law-2009-a32-p0-root-71` | 32 | corrected | high | other / 未标明 / 刑罚分为主刑和附加刑 / general |
| 72 | `criminal-law-2009-a33-p0-root-72` | 33 | corrected | high | definition / 未标明 / 确定主刑的种类 / general |
| 73 | `criminal-law-2009-a33-p1-一-73` | 33 | rejected | high | 仅为第33条主刑清单成员“管制”，无独立规范谓语；已并入 criminal-law-2009-a33-p0-root-72 的完整定义、consequence 与 corrected_quote。 |
| 74 | `criminal-law-2009-a33-p2-二-74` | 33 | rejected | high | 仅为第33条主刑清单成员“拘役”，无独立规范谓语；已并入 criminal-law-2009-a33-p0-root-72 的完整定义、consequence 与 corrected_quote。 |
| 75 | `criminal-law-2009-a33-p3-三-75` | 33 | rejected | high | 仅为第33条主刑清单成员“有期徒刑”，无独立规范谓语；已并入 criminal-law-2009-a33-p0-root-72 的完整定义、consequence 与 corrected_quote。 |
| 76 | `criminal-law-2009-a33-p4-四-76` | 33 | rejected | high | 仅为第33条主刑清单成员“无期徒刑”，无独立规范谓语；已并入 criminal-law-2009-a33-p0-root-72 的完整定义、consequence 与 corrected_quote。 |
| 77 | `criminal-law-2009-a33-p5-五-77` | 33 | rejected | high | 仅为第33条主刑清单成员“死刑”，无独立规范谓语；已并入 criminal-law-2009-a33-p0-root-72 的完整定义、consequence 与 corrected_quote。 |
| 78 | `criminal-law-2009-a34-p0-root-78` | 34 | corrected | high | definition / 未标明 / 确定附加刑的种类 / general |
| 79 | `criminal-law-2009-a34-p1-一-79` | 34 | rejected | high | 仅为第34条附加刑清单成员“罚金”，无独立规范谓语；已并入 criminal-law-2009-a34-p0-root-78 的完整定义、consequence 与 corrected_quote。 |
| 80 | `criminal-law-2009-a34-p2-二-80` | 34 | rejected | high | 仅为第34条附加刑清单成员“剥夺政治权利”，无独立规范谓语；已并入 criminal-law-2009-a34-p0-root-78 的完整定义、consequence 与 corrected_quote。 |
| 81 | `criminal-law-2009-a34-p3-三-81` | 34 | rejected | high | 仅为第34条附加刑清单成员“没收财产”，无独立规范谓语；已并入 criminal-law-2009-a34-p0-root-78 的完整定义、consequence 与 corrected_quote。 |
| 82 | `criminal-law-2009-a34-p4-root-82` | 34 | corrected | high | permission / 人民法院 / 独立适用附加刑 / decision |
| 83 | `criminal-law-2009-a35-p0-root-83` | 35 | corrected | high | permission / 人民法院 / 独立适用或者附加适用驱逐出境 / decision |
| 84 | `criminal-law-2009-a36-p0-root-84` | 36 | corrected | high | liability / 犯罪分子 / 赔偿经济损失 / decision |
| 85 | `criminal-law-2009-a36-p1-root-85` | 36 | corrected | high | liability / 承担民事赔偿责任的犯罪分子 / 先承担对被害人的民事赔偿责任 / execution |
| 86 | `criminal-law-2009-a37-p0-root-86` | 37 | corrected | high | permission / 人民法院 / 免予刑事处罚 / decision |
| 87 | `criminal-law-2009-a37-p0-root-87` | 37 | corrected | high | permission / 人民法院 / 予以训诫或者责令具结悔过、赔礼道歉、赔偿损失，或者由主管部门予以行政处罚或者行政处分 / decision |
| 88 | `criminal-law-2009-a38-p0-root-88` | 38 | corrected | high | definition / 管制 / 确定管制期限 / general |
| 89 | `criminal-law-2009-a38-p1-root-89` | 38 | corrected | high | procedure / 公安机关 / 执行管制 / execution |
| 90 | `criminal-law-2009-a39-p0-root-90` | 39 | corrected | high | duty / 被判处管制的犯罪分子 / 遵守下列规定 / execution |
| 91 | `criminal-law-2009-a39-p1-一-91` | 39 | corrected | high | duty / 被判处管制的犯罪分子 / 遵守法律、行政法规，服从监督 / execution |
| 92 | `criminal-law-2009-a39-p2-二-92` | 39 | corrected | high | prohibition / 被判处管制的犯罪分子 / 行使言论、出版、集会、结社、游行、示威自由的权利 / execution |
| 93 | `criminal-law-2009-a39-p3-三-93` | 39 | corrected | high | duty / 被判处管制的犯罪分子 / 按照执行机关规定报告自己的活动情况 / execution |
| 94 | `criminal-law-2009-a39-p4-四-94` | 39 | corrected | high | duty / 被判处管制的犯罪分子 / 遵守执行机关关于会客的规定 / execution |
| 95 | `criminal-law-2009-a39-p5-五-95` | 39 | corrected | high | duty / 被判处管制的犯罪分子 / 报经执行机关批准 / execution |
| 96 | `criminal-law-2009-a39-p6-root-96` | 39 | corrected | high | duty / 用人单位 / 同工同酬 / execution |
| 97 | `criminal-law-2009-a40-p0-root-97` | 40 | corrected | high | duty / 执行机关 / 向本人和其所在单位或者居住地的群众宣布解除管制 / execution |
| 98 | `criminal-law-2009-a41-p0-root-98` | 41 | corrected | high | procedure / 人民法院 / 从判决执行之日起计算管制刑期 / decision |
| 99 | `criminal-law-2009-a41-p0-root-99` | 41 | corrected | high | procedure / 人民法院 / 羁押一日折抵刑期二日 / decision |
| 100 | `criminal-law-2009-a42-p0-root-100` | 42 | corrected | high | definition / 拘役 / 确定拘役期限 / general |

## 七、输出与校验

- 结果文件：[norm-c101.jsonl](<reviews/round2/norm-review/results/norm-c101.jsonl>)，共 100 行，norm_id 顺序与输入完全一致。
- 校验通过：JSONL 可逐行解析；100/100 覆盖；verdict/confidence 枚举合法；corrected_template/applicability 字段完整且主体、阶段、priority 一致；引用继承存在且无自引用；模板ID唯一；所有原引文及扩展/收窄引文均为 normalized 连续子串。
