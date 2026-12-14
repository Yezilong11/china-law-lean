# norm-c012 规范实例逐条复核报告

## 一、范围、来源与判定口径

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c012.jsonl` 全部 **100** 个实例，均为《中华人民共和国民法典》（`civil-code-2020`，2020-05-28 通过，2021-01-01 施行，仓内标记现行有效）第一条至第四十六条。
- 原文核对：逐条读取 `data/normalized/civil-code-2020.json` 对应条文，并核对 `data/semantic/inventory_v2.json` 中同 100 个实例的 template、applicability、span、inherited_from、table。100/100 quote 与 normalized 条文及 inventory span 逐字一致，无需 `corrected_quote`。
- 专家意见：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两份报告未直接覆盖民法典；本片沿用其“主体不得由规制对象替代、动作不得为条号/连接词/整句残片、触发条件不得丢失、枚举条件项不得升格为独立规范、但书应进入 exceptions、责任模板须保留主体与触发行为”的口径。
- 表格/附件：100 个实例均为 `region=main`、`table={}`；inventory 中本法 `skipped_fragments=[]`。本片无表格或附件误隔离问题。
- 官方来源：国家法律法规数据库 <https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf>。本轮以仓内 normalized 官方文本为准，未另行改写条文。
- 最小规则粒度：主体＋触发条件＋动作/法律效果＋阶段＋例外。状态、定义、期间起算等法律效果记 `effect`；条件名单成员并入主规则；含独立“须经同意”义务的名单项保留为条件义务；同一句内紧密的复合司法动作可保留在一条 procedure 中。

## 二、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 2 | 2% |
| corrected | 86 | 86% |
| rejected | 12 | 12% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high 84，medium 16，low 0。

- confirmed_correct（2）：`a34-p2-root-66`、`a35-p0-root-68`
- corrected（86）：`a1-p0-root-1`、`a2-p0-root-2`、`a3-p0-root-3`、`a4-p0-root-4`、`a5-p0-root-5`、`a6-p0-root-6`、`a7-p0-root-7`、`a8-p0-root-8`、`a8-p0-root-9`、`a9-p0-root-10`、`a10-p0-root-11`、`a10-p0-root-12`、`a10-p0-root-13`、`a11-p0-root-14`、`a12-p0-root-15`、`a12-p0-root-16`、`a13-p0-root-17`、`a14-p0-root-18`、`a15-p0-root-19`、`a15-p0-root-20`、`a15-p0-root-21`、`a16-p0-root-22`、`a16-p0-root-23`、`a17-p0-root-24`、`a17-p0-root-25`、`a18-p0-root-26`、`a18-p1-root-27`、`a19-p0-root-28`、`a19-p0-root-29`、`a20-p0-root-30`、`a21-p0-root-31`、`a21-p1-root-32`、`a22-p0-root-33`、`a22-p0-root-34`、`a23-p0-root-35`、`a24-p0-root-36`、`a24-p1-root-37`、`a24-p2-root-38`、`a25-p0-root-39`、`a25-p0-root-40`、`a26-p0-root-41`、`a26-p1-root-42`、`a27-p0-root-43`、`a27-p1-root-44`、`a27-p4-三-47`、`a28-p0-root-48`、`a28-p4-四-52`、`a29-p0-root-53`、`a30-p0-root-54`、`a30-p0-root-55`、`a31-p0-root-56`、`a31-p0-root-57`、`a31-p1-root-58`、`a31-p2-root-59`、`a31-p3-root-60`、`a31-p3-root-61`、`a32-p0-root-62`、`a33-p0-root-63`、`a34-p0-root-64`、`a34-p1-root-65`、`a34-p3-root-67`、`a35-p0-root-69`、`a35-p1-root-70`、`a35-p2-root-71`、`a35-p2-root-72`、`a36-p0-root-73`、`a36-p4-root-77`、`a36-p5-root-78`、`a37-p0-root-79`、`a38-p0-root-80`、`a39-p0-root-81`、`a39-p5-root-86`、`a40-p0-root-87`、`a41-p0-root-88`、`a41-p0-root-89`、`a42-p0-root-90`、`a42-p1-root-91`、`a43-p0-root-92`、`a43-p1-root-93`、`a43-p2-root-94`、`a44-p0-root-95`、`a44-p1-root-96`、`a44-p2-root-97`、`a45-p0-root-98`、`a45-p1-root-99`、`a46-p0-root-100`
- rejected（12）：`a27-p2-一-45`、`a27-p3-二-46`、`a28-p1-一-49`、`a28-p2-二-50`、`a28-p3-三-51`、`a36-p1-一-74`、`a36-p2-二-75`、`a36-p3-三-76`、`a39-p1-一-82`、`a39-p2-二-83`、`a39-p3-三-84`、`a39-p4-四-85`

> 简写说明：`a1-p0-root-1` 的完整 id 为 `civil-code-2020-a1-p0-root-1`；JSONL 中均保存完整 id。

## 三、字段修正分布

以下仅统计 86 个 corrected 实例，同一实例可涉及多个字段：

| 字段 | 修正数 |
|---|---:|
| modality | 38 |
| actor_role | 77 |
| action_key | 62 |
| stage | 18 |
| conditions | 82 |
| exceptions | 12 |
| time_scope | 5 |
| priority | 4 |
| consequence | 3 |
| inherited_from | 16 |
| quote | 0 |
| table | 0 |

## 四、主要缺陷与处理

### 4.1 主体错绑或缺失

- 第3、8条把“个人/法律”等对象或泛称当主体，改为“任何组织或者个人/民事主体”。
- 第19—22条把“法律”当行为能力规范主体，改为相应未成年人、成年人或法定代理人场景。
- 第24、31、34、36、37、40、43—46条大量遗漏利害关系人、有关组织、民政部门、财产代管人、失踪人等真实主体；第31条第2款并列指定机关被缩成人民法院。
- 第41条“有关机关”只是确定战争结束日起算的依据，不是期间计算规范主体；第42条第2款主体应是人民法院指定的人，而非人民法院。

### 4.2 模态、动作与阶段

- 第2、17、24、36条的定义内容不应重复写入 conditions；第13—16、23、25、39、41—42条等状态/效果规则由 other/procedure 改为 effect。
- 第26、34、43条等“负有义务/由……支付/职责是……”由 other 改为 duty；第34条第2款、第31条第4款第二句等法律效果改为 effect。
- 大量 action_key 残留“第X条”、整句定义、连接词“但是”或过短宾语（如“干涉”“依照法律”），已补足行为对象并分离条件、时间与后果。
- 行为能力认定、监护人撤销/恢复/另行确定、失踪宣告撤销等司法决定行为标 `decision`；财产管理、临时照料、费用支付、财产移交等标 `execution`；申请类许可保留 `general`，避免把申请行为误作已经完成的司法决定。

### 4.3 条件、例外、时间与继承

- 第10条“不得违背公序良俗”是适用习惯的限制，不再把本句自身重复为 exception；第12条“法律另有规定”同时进入基础规则 exceptions 和独立例外规则。
- 第15条“以上记载”覆盖出生/死亡证明与户籍登记两种标准，root-21 同时继承 root-19、root-20。
- 第19、22、27、28、31、35、38、39、46条的但书/顺位/择一事由已补入 conditions 或 exceptions；第35条“为维护被监护人利益”例外原实现完全遗漏。
- 删除第17、18、26、43、44条中无实际语义继承的串联；补第21、29、31、34、42条等真实上下文继承。
- 第13条“出生至死亡”、第16条“自始”、第40条“二年”、第41条两种起算点、第46条“四年/二年”等进入 time_scope。

### 4.4 拒绝的名单/事由碎片及合并去向

| 被拒绝实例 | 原文内容 | 合并去向 |
|---|---|---|
| `a27-p2-一-45` | 祖父母、外祖父母 | `a27-p1-root-44` 的 conditions |
| `a27-p3-二-46` | 兄、姐 | `a27-p1-root-44` 的 conditions |
| `a28-p1-一-49` | 配偶 | `a28-p0-root-48` 的 conditions |
| `a28-p2-二-50` | 父母、子女 | `a28-p0-root-48` 的 conditions |
| `a28-p3-三-51` | 其他近亲属 | `a28-p0-root-48` 的 conditions |
| `a36-p1-一-74` | 实施严重损害被监护人身心健康的行为 | `a36-p0-root-73` 的 conditions |
| `a36-p2-二-75` | 怠于履行监护职责或无法履职且拒绝委托并导致危困 | `a36-p0-root-73` 的 conditions |
| `a36-p3-三-76` | 实施严重侵害被监护人合法权益的其他行为 | `a36-p0-root-73` 的 conditions |
| `a39-p1-一-82` | 被监护人取得或者恢复完全民事行为能力 | `a39-p0-root-81` 的 conditions |
| `a39-p2-二-83` | 监护人丧失监护能力 | `a39-p0-root-81` 的 conditions |
| `a39-p3-三-84` | 被监护人或者监护人死亡 | `a39-p0-root-81` 的 conditions |
| `a39-p4-四-85` | 人民法院认定监护关系终止的其他情形 | `a39-p0-root-81` 的 conditions |

第27条第（三）项、第28条第（四）项虽也是名单成员，但含独立“须经……同意”义务，故未拒绝，已修正为继承顺位主规则的条件义务。

## 五、需拆分/工程处理事项

1. **第32条必须拆成两条模态不同的规范。** 本结果行 `a32-p0-root-62` 完整保留“民政部门担任监护人”的 duty，并把居民委员会、村民委员会“也可以担任”的备选许可写入 consequence；后续工程应新增 permission 实例，不得继续用单一 permission/部门 覆盖整句。
2. **第31条第一款首句的行政指定义务原实例未覆盖。** 现有 root-56/57 只覆盖有关当事人向法院申请的两条 permission；“由被监护人住所地的居民委员会、村民委员会或者民政部门指定监护人”应另建 duty/procedure 实例，不能因 root-56 的 conditions 提及该行为就视为已抽取。
3. **第36条主句含撤销资格、临时监护、重新指定三个紧密程序动作。** 本轮按同一司法程序复合动作保留为一条 procedure；若 Lean 侧要求原子动作，可拆为三条并共享 root-73 的择一条件与申请条件。
4. **第38条含恢复资格与监护关系同时终止两个效果。** 本轮主 template 保留恢复许可，终止效果放入 consequence；若工程只处理 template 字段，应新增 effect 实例。
5. **第46条同条后两项不在本 slice。** root-100 已依据 normalized 同条原文补入四年/二年条件及不可能生存例外；后续 slice 若再抽到两个 items，应拒绝为独立条件碎片并指向 root-100。

## 六、回归断言建议

1. 第3条禁止主体必须为“任何组织或者个人”，第8条主体必须为“民事主体”，不得为“法律”。
2. 第10条适用习惯须同时保留“法律没有规定”与“不得违背公序良俗”；禁止分支的 exceptions 不得再引用自身。
3. 第15条 root-21 的 inherited_from 必须覆盖 root-19 与 root-20。
4. 第19、22条但书许可主体分别为八周岁以上的未成年人、不能完全辨认自己行为的成年人，不得为“法律”。
5. 第21条第2款必须继承 root-31；第27、28、31、42条不得把名单成员或上一义务无必要地串联继承。
6. 第27、28条纯名单项不得独立成规范；第（三）/第（四）项的同意义务必须保留。
7. 第31条第2款指定主体必须同时包含居民委员会、村民委员会、民政部门和人民法院。
8. 第35条处分财产禁止必须包含“为维护被监护人利益”例外。
9. 第36、39条的枚举事由必须进入主规则 conditions，不得保留“有下列情形之一/下列”占位。
10. 第43条赔偿责任主体必须为财产代管人，条件必须保留故意或重大过失及财产损失，action_key 不得为“赔偿·……”残片。
11. 第44条第3款、第45条第2款权利主体分别为变更后的财产代管人、失踪人，不得为人民法院。
12. 第46条宣告死亡许可必须区分下落不明满四年与意外事件满二年，并保留不可能生存证明的二年限制例外。

## 七、与历史缺陷报告的交叉核对

- `major-defects` 两项 major 分别涉及劳动合同法与立法法，本片无直接重叠；但本片同样出现“法律/对象作主体”“动作含条号或连接词”“条件占位”“通用责任动作与触发条件分离不足”等失败模式，已按同一原则修正。
- `skipped-fragments` 揭示的表格/附件过度隔离不适用于本片：本法在本 inventory 中 skipped_fragments 为空，100 条均为 main/table={}。本片不需要恢复 skipped fragment。
- 本轮仅写入 `reviews/round2/norm-review/results/norm-c012.jsonl` 与本报告，未修改 inventory、黄金集、normalized、源码或 Lean 文件。

## 八、100 条覆盖索引

| # | norm_id | verdict | confidence | 复核要点 |
|---:|---|---|---|---|
| 1 | `a1-p0-root-1` | corrected | medium | 第一条是立法目的规范，purpose 模态可保留；原 action_key 把条号和整段目的纳入动作，actor_role=未标明。民法典由全国人民代表大会通过，动作应抽取“制定本法”，目的短语入 conditions。 |
| 2 | `a2-p0-root-2` | corrected | high | 第二条是民法的调整范围定义，不是以“法人”为行为主体的 other 规范；actor_role 应为未标明，定义内容入 action_key/action_text，conditions 不应重复整句。 |
| 3 | `a3-p0-root-3` | corrected | high | 第三条禁止任何组织或者个人侵犯民事主体权益；原 actor_role 仅取“个人”，遗漏“任何组织”，且条件末段混入主体。禁止对象应写入 action_key。 |
| 4 | `a4-p0-root-4` | corrected | medium | 第四条是民事主体法律地位平等的一般原则；原 actor_role=法律明显错误，action_key 含条号。保留 other 作为原则性规范，主体改为民事主体，动作去掉条号。 |
| 5 | `a5-p0-root-5` | corrected | high | 第五条义务主体是从事民事活动的民事主体；原 actor_role=未标明，且未保留“从事民事活动”这一适用语境。duty 与动作实质正确。 |
| 6 | `a6-p0-root-6` | corrected | high | 第六条义务主体是从事民事活动的民事主体；原 actor_role=未标明，条件缺失。动作应保留“合理确定各方的权利和义务”。 |
| 7 | `a7-p0-root-7` | corrected | high | 第七条义务主体是从事民事活动的民事主体；原 actor_role=未标明，条件缺失。duty 与动作实质正确。 |
| 8 | `a8-p0-root-8` | corrected | high | 第八条第一禁止分支的主体是从事民事活动的民事主体；原 actor_role=未标明。动作“违反法律”可保留，补适用语境。 |
| 9 | `a8-p0-root-9` | corrected | high | 第八条第二禁止分支与原分支同主语；原 actor_role=法律是把规制对象当主体，应改为民事主体，并补“从事民事活动”条件。 |
| 10 | `a9-p0-root-10` | corrected | high | 第九条义务主体是从事民事活动的民事主体；原 actor_role=未标明，条件缺失。duty 与动作实质正确。 |
| 11 | `a10-p0-root-11` | corrected | high | 第十条第一分支要求处理民事纠纷依照法律；条文未明示处理主体，actor_role=未标明可保留。原 action_key 仅“依照法律”缺宾语，应补“处理民事纠纷”。 |
| 12 | `a10-p0-root-12` | corrected | high | 第十条第二分支是法律缺位时适用习惯的许可；原 actor_role=法律错误，action_key 残留连接词“但是”。应保留“法律没有规定”条件和“不得违背公序良俗”限制。 |
| 13 | `a10-p0-root-13` | corrected | high | 第十条第三分支是适用习惯时不得违背公序良俗的禁止；原 actor_role=法律错误，exceptions 又把本句自身重复为例外。应以“法律没有规定并适用习惯”为条件，本句不再作为自身 exception。 |
| 14 | `a11-p0-root-14` | corrected | medium | 第十一条是民事一般法与特别法的适用/冲突规则，不是由“法律”实施的程序；原 modality=procedure、actor_role=法律、action_key 含条号。按法律适用效果记为 effect，条件保留特别规定存在。 |
| 15 | `a12-p0-root-15` | corrected | high | 第十二条第一句是领域内民事活动的法律适用效果；原 procedure/法律/整句动作不准。应改为 effect，并把“法律另有规定的，依照其规定”作为本基础规则的例外。 |
| 16 | `a12-p0-root-16` | corrected | high | 第十二条第二句是基础适用规则的例外；原 actor_role=法律错误，条件与 exceptions 重复整句。应清理为例外规则本身，并明确继承基础规则 root-15。 |
| 17 | `a13-p0-root-17` | corrected | high | 第十三条规定自然人民事权利能力的存续及效果；原 other、action_key 含条号且 conditions 重复整句。应改为 effect，出生至死亡的期间移入 time_scope。 |
| 18 | `a14-p0-root-18` | corrected | high | 第十四条是自然人民事权利能力平等的法律效果；原 other、action_key 含条号、conditions 重复整句。主体为自然人，定义性内容入动作。 |
| 19 | `a15-p0-root-19` | corrected | high | 第十五条第一分支确定出生、死亡时间的证明标准；原 other、action_key 含条号、conditions 重复整句。改为 effect，动作明确证明对象与时间对象。 |
| 20 | `a15-p0-root-20` | corrected | high | 第十五条第二分支是无出生证明、死亡证明时的替代认定标准；原 procedure 不准，action_key 含条件整句。改为 effect，主体为自然人，缺证明条件单列。 |
| 21 | `a15-p0-root-21` | corrected | high | 第十五条第三分支允许反证推翻前两种记载；原 other、动作整句化，且 inherited_from 仅指 root-20。“以上记载”覆盖 root-19 与 root-20，故同时继承两项。 |
| 22 | `a16-p0-root-22` | corrected | high | 第十六条主规则是胎儿在特定利益场景下视为具有民事权利能力；原 other、动作含条号、条件重复整句。改为 effect，保留胎儿利益保护条件。 |
| 23 | `a16-p0-root-23` | corrected | high | 第十六条但书是死体娩出时否定胎儿权利能力的例外效果；原 other、条件与 exceptions 重复整句。应改为 effect/exception，条件仅留“娩出时为死体”，时间范围记为自始。 |
| 24 | `a17-p0-root-24` | corrected | high | 第十七条第一句是成年人定义；原 other、action_key 含条号、conditions 重复定义。定义内容入 action_key/action_text，conditions 清空。 |
| 25 | `a17-p0-root-25` | corrected | high | 第十七条第二句是未成年人定义，与成年人定义并列而非继承其规范内容；原 other、action_key 正确但 conditions 重复定义，inherited_from 应清除。 |
| 26 | `a18-p0-root-26` | corrected | high | 第十八条第一句许可完全民事行为能力人独立实施民事法律行为；原 actor_role=未标明。动作正确，补主体与完全民事行为能力条件。 |
| 27 | `a18-p1-root-27` | corrected | high | 第十八条第二款是符合年龄与生活来源条件时视为完全民事行为能力的法律效果；原 other、动作整句化、inherited_from 错误指向 root-26。应清除继承，保留劳动收入条件。 |
| 28 | `a19-p0-root-28` | corrected | high | 第十九条主句要求限制民事行为能力的未成年人由法定代理人代理或同意、追认；原 other/法律/整句动作不准。改为 duty，主体为八周岁以上的未成年人，并保留限制行为能力状态。 |
| 29 | `a19-p0-root-29` | corrected | high | 第十九条但书是限制民事行为能力未成年人可独立实施特定行为的例外许可；原 actor_role=法律错误，exceptions 重复自身。应继承主规则 root-28，保留纯获利益/年龄智力相适应范围。 |
| 30 | `a20-p0-root-30` | corrected | high | 第二十条规定不满八周岁未成年人无民事行为能力，并由法定代理人代理；原 other/法律/整句动作不准。改为 duty，主体与无行为能力条件分别保留。 |
| 31 | `a21-p0-root-31` | corrected | high | 第二十一条第一款认定不能辨认自己行为的成年人为无民事行为能力人并适用法定代理；原 other/法律/整句动作不准。改为 duty，保留主体与无行为能力状态。 |
| 32 | `a21-p1-root-32` | corrected | high | 第二十一条第二款明确准用第一款；原 procedure/法律/整句动作不准，且未记录 inherited_from。改为 duty，继承 root-31，并保留未成年人不能辨认自己行为的条件。 |
| 33 | `a22-p0-root-33` | corrected | high | 第二十二条主句要求限制民事行为能力的成年人由法定代理人代理或同意、追认；原 other/法律/整句动作不准。改为 duty，保留主体与限制行为能力状态。 |
| 34 | `a22-p0-root-34` | corrected | high | 第二十二条但书是限制民事行为能力成年人可独立实施特定行为的例外许可；原 actor_role=法律错误，exceptions 重复自身。应继承 root-33，保留纯获利益/智力精神健康状况相适应范围。 |
| 35 | `a23-p0-root-35` | corrected | high | 第二十三条确定监护人的法定代理人地位；原 other、动作含条号、conditions 重复整句。改为 effect，主体为监护人，动作明确法定代理对象。 |
| 36 | `a24-p0-root-36` | corrected | high | 第二十四条第一款许可利害关系人或者有关组织申请认定成年人行为能力；原 actor_role 仅“组织”，遗漏利害关系人。动作正确，补不能辨认/不能完全辨认条件。 |
| 37 | `a24-p1-root-37` | corrected | high | 第二十四条第二款是人民法院依申请恢复行为能力认定的权限；原 permission/人民法院正确，但 stage=general 过泛，条件把“人民法院”主体混在末尾。改为 decision，拆出原认定、申请和恢复状况三项条件。 |
| 38 | `a24-p2-root-38` | corrected | high | 第二十四条第三款是“有关组织”的法定定义；原 definition 正确，但 actor_role=组织不是定义主体，action_key 缺“本条规定的”，conditions 重复定义。定义主体记为未标明，stage=general。 |
| 39 | `a25-p0-root-39` | corrected | high | 第二十五条第一句是住所认定规则；原 procedure、动作含条号、conditions 重复整句。改为 effect，主体为自然人，动作保留登记居所标准。 |
| 40 | `a25-p0-root-40` | corrected | high | 第二十五条第二句是以经常居所替代住所的法律效果；原 other、动作整句化。改为 effect，保留不一致条件；inherited_from 指向 root-39 正确，无需改继承。 |
| 41 | `a26-p0-root-41` | corrected | high | 第二十六条第一款是父母对未成年子女的抚养、教育、保护义务；原 other、actor_role=未标明、动作含条号。改为 duty，主体为父母。 |
| 42 | `a26-p1-root-42` | corrected | high | 第二十六条第二款是成年子女对父母的赡养、扶助、保护义务，与第一款并列而非继承；原 other、actor_role=未标明，inherited_from 应清除。 |
| 43 | `a27-p0-root-43` | corrected | high | 第二十七条第一款确定父母为未成年子女的监护人；原 other、动作含条号、conditions 重复整句。改为 effect，主体为父母。 |
| 44 | `a27-p1-root-44` | corrected | medium | 第二十七条第二款是父母死亡或无监护能力时的监护人顺位规则；原 conditions 仅为“下列”，动作含条号。改为 effect，展开触发条件与三项人员顺序；root-45/46 为纯名单成员应并入，root-47 的同意要求另保留为条件义务。 |
| 45 | `a27-p2-一-45` | rejected | high | 第二十七条第（一）项“祖父母、外祖父母”仅是顺位名单成员，没有独立规范谓语；应并入 a27-p1-root-44 的有监护能力人员顺序条件，不单独成规范。 |
| 46 | `a27-p3-二-46` | rejected | high | 第二十七条第（二）项“兄、姐”仅是顺位名单成员，没有独立规范谓语；应并入 a27-p1-root-44 的有监护能力人员顺序条件，不单独成规范。 |
| 47 | `a27-p4-三-47` | corrected | medium | 第二十七条第（三）项不只是名单，还含“须经……同意”的独立条件义务；原 duty 模态可保留，但 actor_role=组织过窄，action_key 只剩同意机关行为。主体改为愿意担任监护人的个人或者组织，继承顺位主规则 root-44。 |
| 48 | `a28-p0-root-48` | corrected | medium | 第二十八条是成年人监护人的顺位规则；原 conditions 仅为“下列”，动作含条号。改为 effect，展开行为能力触发条件与四项人员顺序；root-49 至 root-51 为纯名单成员应并入，root-52 的同意要求另保留。 |
| 49 | `a28-p1-一-49` | rejected | high | 第二十八条第（一）项“配偶”仅是顺位名单成员，没有独立规范谓语；应并入 a28-p0-root-48 的有监护能力人员顺序条件。 |
| 50 | `a28-p2-二-50` | rejected | high | 第二十八条第（二）项“父母、子女”仅是顺位名单成员，没有独立规范谓语；应并入 a28-p0-root-48 的有监护能力人员顺序条件。 |
| 51 | `a28-p3-三-51` | rejected | high | 第二十八条第（三）项“其他近亲属”仅是顺位名单成员，没有独立规范谓语；应并入 a28-p0-root-48 的有监护能力人员顺序条件。 |
| 52 | `a28-p4-四-52` | corrected | medium | 第二十八条第（四）项含“须经……同意”的独立条件义务；原 duty 可保留，但 actor_role=组织过窄，动作仅剩同意机关行为。主体改为愿意担任监护人的个人或者组织，并继承顺位主规则 root-48。 |
| 53 | `a29-p0-root-53` | corrected | high | 第二十九条许可担任监护人的被监护人父母以遗嘱指定监护人；原 actor_role=监护人过于宽泛。动作正确，主体改为被监护人的父母，保留担任监护人条件。 |
| 54 | `a30-p0-root-54` | corrected | high | 第三十条第一款许可依法具有监护资格的人协议确定监护人；原 actor_role=未标明，条件又重复主体。主体改为依法具有监护资格的人，条件清空。 |
| 55 | `a30-p0-root-55` | corrected | high | 第三十条第二款是协议确定监护人的附属义务；原 actor_role=监护人可能误指被确定者，条件重复主体。义务主体应为依法具有监护资格的人，并继承 root-54 的协议场景。 |
| 56 | `a31-p0-root-56` | corrected | high | 第三十一条第一分支是有关当事人不服指定时向法院申请的许可；原动作正确，但 conditions 把主体“有关当事人”拼入末尾。清理为争议与不服指定两项条件，主体单列。 |
| 57 | `a31-p0-root-57` | corrected | high | 第三十一条第二分支是有关当事人直接就争议向法院申请的许可；原 conditions 误承“对指定不服”，增加 Direct 申请并不存在的前置指定。应仅保留监护确定争议条件。 |
| 58 | `a31-p1-root-58` | corrected | high | 第三十一条第二款的指定主体包括居民委员会、村民委员会、民政部门和人民法院；原 actor_role 仅人民法院，条件还误承“对指定不服”。指定行为属 decision，补全并列主体并清理条件。 |
| 59 | `a31-p2-root-59` | corrected | high | 第三十一条第三款是无人保护状态下的临时监护安排；原 other/监护人/整句动作不准。改为 duty，主体为住所地有关组织或民政部门，阶段为执行临时监护的 execution。 |
| 60 | `a31-p3-root-60` | corrected | high | 第三十一条第四款第一句禁止被指定监护人擅自变更；原 prohibition/动作可保留，但主体应限定为被指定的监护人，stage 应体现监护执行而非 general。 |
| 61 | `a31-p3-root-61` | corrected | high | 第三十一条第四款第二句是擅自变更不免除责任的法律效果；原 other、动作整句化且未继承前句。改为 effect，继承 root-60 的禁止场景，主体为被指定的监护人。 |
| 62 | `a32-p0-root-62` | corrected | medium | 第三十二条含两个分支：民政部门担任监护人是 duty，居民委员会、村民委员会“也可以”担任是 permission。原仅抽成 permission/部门且条件截断。本行先完整修正强制分支，备选许可分支写入 consequence 并建议另拆一条 permission（见 MD）。 |
| 63 | `a33-p0-root-63` | corrected | medium | 第三十三条是成年人在完全行为能力阶段预先协商确定监护人的许可；原 actor_role=未标明，动作把未来监护职责履行拼入。主体改为具有完全民事行为能力的成年人，未来效果入 consequence；协商确定属 general 而非执行。 |
| 64 | `a34-p0-root-64` | corrected | medium | 第三十四条第一款规定监护人的两项职责；原 other、动作含条号、conditions 重复整句。按义务记为 duty，动作保留代理与保护，阶段为监护职责执行。 |
| 65 | `a34-p1-root-65` | corrected | high | 第三十四条第二款是监护人依法履职所生权利受保护的法律效果；原 other、动作整句化。改为 effect，保留依法履职条件。 |
| 66 | `a34-p2-root-66` | confirmed_correct | high | 第三十四条第三款为监护人不履行监护职责或侵害被监护人合法权益时承担法律责任；liability/监护人/承担法律责任、两项触发条件、后果全文及 execution 阶段均与原文一致，quote 准确。 |
| 67 | `a34-p3-root-67` | corrected | high | 第三十四条第四款是紧急无人照料时的临时生活照料义务；原 duty 正确，但 actor_role 仅“部门”，遗漏居民委员会、村民委员会，条件混入主体。补全主体并拆分三项触发条件。 |
| 68 | `a35-p0-root-68` | confirmed_correct | high | 第三十五条第一句为监护人应按最有利于被监护人的原则履行监护职责；duty/监护人/动作、无条件、exceptions 空、time_scope 空、execution 阶段及 quote 均正确。 |
| 69 | `a35-p0-root-69` | corrected | medium | 第三十五条第二句禁止监护人处分被监护人财产，但以为维护被监护人利益为例外；原 prohibition/动作正确，却完全遗漏但书。补 exceptions“为维护被监护人利益”。 |
| 70 | `a35-p1-root-70` | corrected | high | 第三十五条第二款专指未成年人的监护人；原 actor_role=监护人过泛。duty、decision 阶段和动作实质正确，主体限定为未成年人的监护人，条件去掉主体残留。 |
| 71 | `a35-p2-root-71` | corrected | high | 第三十五条第三款第一句专指成年人的监护人；原 actor_role=监护人过泛。动作正确，补主体限定与履职条件。 |
| 72 | `a35-p2-root-72` | corrected | high | 第三十五条第三款第二句禁止成年人的监护人干涉被监护人有能力独立处理的事务；原动作仅“干涉”缺宾语，条件混入主体。补全动作并清理条件。 |
| 73 | `a36-p0-root-73` | corrected | medium | 第三十六条主句是人民法院依申请撤销资格、临时监护并重新指定的司法程序；原 actor_role=监护人错误，conditions 仅为“有下列情形之一”，stage=general。改为 procedure/人民法院/decision，并把 root-74 至 root-76 三项事由展开为择一条件。 |
| 74 | `a36-p1-一-74` | rejected | high | 第三十六条第（一）项是撤销监护人资格的事由，没有独立规范谓语；应并入 a36-p0-root-73 的择一条件，不单独成规范。 |
| 75 | `a36-p2-二-75` | rejected | high | 第三十六条第（二）项是撤销监护人资格的事由，没有独立规范谓语；应并入 a36-p0-root-73 的择一条件，不单独成规范。 |
| 76 | `a36-p3-三-76` | rejected | high | 第三十六条第（三）项是撤销监护人资格的事由，没有独立规范谓语；应并入 a36-p0-root-73 的择一条件，不单独成规范。 |
| 77 | `a36-p4-root-77` | corrected | high | 第三十六条第四款是“有关个人、组织”的法定定义；原 definition 正确，但 actor_role=个人、stage=execution 不准，conditions 重复定义。定义主体记为未标明，阶段改 general。 |
| 78 | `a36-p5-root-78` | corrected | high | 第三十六条第五款是民政部门在有关个人、组织未及时申请时的申请义务；原 actor_role=部门过泛，动作遗漏“撤销监护人资格”。主体改为民政部门，动作补全；继承 root-77 的定义上下文正确。 |
| 79 | `a37-p0-root-79` | corrected | high | 第三十七条规定扶养费用义务不因监护人资格撤销而消灭；原 actor_role=监护人不能准确表达义务主体，动作“继续履行负担的义务”缺宾语。补全父母、子女、配偶等主体及费用义务。 |
| 80 | `a38-p0-root-80` | corrected | medium | 第三十八条是人民法院恢复监护人资格的许可；原 conditions 把故意犯罪除外混入条件，exceptions 空，且未保留监护关系同时终止的效果。拆出三项条件与故意犯罪例外，效果入 consequence，阶段改 decision。 |
| 81 | `a39-p0-root-81` | corrected | medium | 第三十九条主句是监护关系终止的法律效果；原 other 可改 effect，但 conditions 仅为“有下列情形之一”。展开 root-82 至 root-85 四项终止事由；条文未明示终止行为人，actor_role 保留未标明。 |
| 82 | `a39-p1-一-82` | rejected | high | 第三十九条第（一）项是监护关系终止事由，没有独立规范谓语；应并入 a39-p0-root-81 的择一条件。 |
| 83 | `a39-p2-二-83` | rejected | high | 第三十九条第（二）项是监护关系终止事由，没有独立规范谓语；应并入 a39-p0-root-81 的择一条件。 |
| 84 | `a39-p3-三-84` | rejected | high | 第三十九条第（三）项是监护关系终止事由，没有独立规范谓语；应并入 a39-p0-root-81 的择一条件。 |
| 85 | `a39-p4-四-85` | rejected | high | 第三十九条第（四）项是监护关系终止事由，没有独立规范谓语；应并入 a39-p0-root-81 的择一条件。 |
| 86 | `a39-p5-root-86` | corrected | medium | 第三十九条末句规定监护关系终止后仍需监护时应另行确定监护人；原 actor_role=监护人错误（原监护关系已终止），条文未明示确定主体，改为未标明。另行确定属 decision。 |
| 87 | `a40-p0-root-87` | corrected | high | 第四十条许可利害关系人申请宣告失踪；原 actor_role=未标明。动作与二年 time_scope 正确，补主体并把下落不明满二年保留为条件。 |
| 88 | `a41-p0-root-88` | corrected | high | 第四十一条第一款是下落不明期间的起算规则；原 other、动作含条号、conditions 重复整句。改为 effect，起算点移入 time_scope。 |
| 89 | `a41-p0-root-89` | corrected | high | 第四十一条第二款是战争期间下落不明的特别起算规则；原 other、actor_role=有关机关错误（有关机关只是确定日起的依据），动作整句化。改为 effect，主体为自然人，保留战争条件与起算点。 |
| 90 | `a42-p0-root-90` | corrected | high | 第四十二条第一款确定财产代管人范围及代管效果；原 other、actor_role=未标明、动作含条号。改为 effect，主体补全为配偶、成年子女、父母或其他愿意担任者。 |
| 91 | `a42-p1-root-91` | corrected | high | 第四十二条第二款是争议、无人或无代管能力时由法院指定人代管的替代规则；原 other、actor_role=人民法院错误（指定人不是法院），动作整句化。改为 effect，主体为人民法院指定的人，并继承 root-90。 |
| 92 | `a43-p0-root-92` | corrected | high | 第四十三条第一款是财产代管人的管理义务；原 duty 正确，但 actor_role=未标明，stage=general 过泛。补主体，阶段改为财产管理执行。 |
| 93 | `a43-p1-root-93` | corrected | high | 第四十三条第二款是财产代管人从失踪人财产支付税款、债务和其他费用的义务；原 other/未标明/整句动作不准。改为 duty，并清除对 root-92 的无必要继承。 |
| 94 | `a43-p2-root-94` | corrected | high | 第四十三条第三款是财产代管人因故意或重大过失造成财产损失的赔偿责任；原 liability 正确，但 actor_role=未标明，action_key 变成“赔偿·……”残片，且错误继承 root-93。补主体，恢复动作“承担赔偿责任”，触发条件单列，清除继承。 |
| 95 | `a44-p0-root-95` | corrected | high | 第四十四条第一款许可失踪人的利害关系人申请变更财产代管人；原 actor_role=未标明，conditions 混入主体。补主体并展开三项择一触发条件；申请行为保留 general。 |
| 96 | `a44-p1-root-96` | corrected | high | 第四十四条第二款是财产代管人有正当理由时申请变更的许可；原 actor_role=未标明，且 inherited_from 误指向 root-95。补主体，清除无必要的继承。 |
| 97 | `a44-p2-root-97` | corrected | high | 第四十四条第三款的权利主体是变更后的财产代管人；原 actor_role=人民法院错误，条件混入主体。动作正确，补权利主体与法院已变更条件。 |
| 98 | `a45-p0-root-98` | corrected | high | 第四十五条第一款是人民法院在失踪人重新出现并经申请时撤销宣告的义务；原 duty/主体/动作正确，但条件混入“人民法院”，stage=general 过泛。清理条件并改为 decision。 |
| 99 | `a45-p1-root-99` | corrected | high | 第四十五条第二款的权利主体是重新出现的失踪人；原 actor_role=人民法院错误，条件还误承“经本人或者利害关系人申请，人民法院”。改为 right/失踪人，仅保留重新出现条件，阶段为财产移交执行。 |
| 100 | `a46-p0-root-100` | corrected | medium | 第四十六条是利害关系人申请宣告死亡的许可；原 actor_role=未标明，conditions 仅为“有下列情形之一”。依据同条后两项展开四年/意外事件二年条件，并把不可能生存证明作为不受二年限制的例外；items 不在本 slice，但 normalized 同条原文可直接核对。 |
