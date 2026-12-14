# norm-c108 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c108.jsonl](<reviews/round2/norm-review/slices-compact/norm-c108.jsonl>) 全部 **100** 个实例，norm_id 为 `criminal-law-2009-a237-p2-root-701` 至 `criminal-law-2009-a270-p1-root-800`，覆盖《中华人民共和国刑法》2009年文本第237—270条中本切片所含全部分句、款项和枚举项。
- 原文依据：逐条读取 [criminal-law-2009.json](<data/normalized/criminal-law-2009.json>) 第237—270条；程序校验确认 **100/100 原 quote 与对应条文连续子串一致**。仅第240、263、264条三个加重档主干因合并清单而扩展 `corrected_quote`，扩展引文同样通过连续子串校验。
- 库存核对：逐条比对 [inventory_v2.json](<data/semantic/inventory_v2.json>) 对应 template、applicability、span、inherited_from 与 table；compact 切片与 inventory 的语义字段一致（conditions/exceptions 仅存储形式不同）。100条均为 `region=main`、`table={}`。
- 交叉材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法赔偿责任和立法法第111条备案审查，不直接涉及本切片；本片仍按“对象/法源不得冒充主体、动作不得为条号或整句残片、触发条件不得丢失、枚举条件不得独立升格、继承须符合实际指代”的口径复核。
- 碎片情况：skipped-fragments 报告中 `criminal-law-2009` 的27个隔离碎片均属第452条附件（2个应恢复规范、25个仅证据），不在第237—270条范围；本片无 skipped fragment 或表格恢复问题。
- 版本边界：仅复核仓内2009年 normalized 文本，不把后续修正案内容倒灌入本版本。normalized 元数据为 `official_status=已修改`，本报告不替代对现行有效版本的判断。
- 官方文本来源：国家法律法规数据库 [《中华人民共和国刑法》](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%88%91%E6%B3%95&id=2c909fdd678bf17901678bf6922504bf)。本轮以仓内官方来源快照为准，未访问外网。
- 只写本报告及 `norm-c108.jsonl`，未修改 inventory、黄金集、源码、normalized 数据或其他复核切片。

## 二、判定口径

1. **模态**：规定犯罪构成并配置刑罚的主句、加重档和从重处罚为 `penalty`；“依照……定罪/处罚/数罪并罚”为 `procedure`；错告/检举失实排除适用为 `effect`；“可以不追究刑事责任”为 `permission`；第240条末款为 `definition`。
2. **主体**：只把条文实际行为人、受罚人员或身份群体写入 `actor_role`。国家、公司、银行、机构、监护人、公民等对象或语境不得冒充主体；条文确无独立主体时保留“未标明”。司法工作人员、监管人员、首要分子、直接责任人员等明示身份均补全。
3. **动作与后果**：`action_key` 去除条号、项号、主体和刑罚，保留构罪行为或转化动作；完整原文放入 `action_text`，处刑、罚金、没收财产和从重处罚放入 `consequence`。
4. **条件与例外**：基本行为、主观目的、数额、身份、结果、情节严重分别进入 `conditions`；第246条但书进入 `exceptions`，第243、266条排除/转致规则以 `priority=exception` 标识。
5. **时间与阶段**：刑期、无期徒刑、死刑作为刑罚时间/类型口径进入 `time_scope`；分则犯罪与刑罚统一归 `general`，第247条侦查语境不另设 investigation 阶段。年龄、案发时点、告诉等不是刑期，不进入 `time_scope`。
6. **拆分、合并与拒绝**：第240条八项、第263条八项、第264条两项均是加重刑档的择一情形，无独立刑罚谓语，拒绝独立成例并并入主干；主干扩展引文并保存完整清单。其他同句异模态/异档实例保留并分别修正。

## 三、裁决统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 82 | 82% |
| rejected | 18 | 18% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

### 有效实例模态分布

| modality | 数量 |
|---|---:|
| definition | 1 |
| effect | 1 |
| penalty | 57 |
| permission | 1 |
| procedure | 22 |

### 有效实例阶段分布

| stage | 数量 |
|---|---:|
| general | 82 |

### 字段修正数（仅 corrected，可重叠）

| 字段 | 修正数 |
|---|---:|
| modality | 52 |
| actor_role | 35 |
| action_key | 81 |
| stage | 17 |
| conditions | 82 |
| exceptions | 4 |
| time_scope | 52 |
| consequence | 79 |
| priority | 1 |
| inherited_from | 30 |
| quote | 3 |

## 四、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 清单合并 | 713 + 715—722 | 第240条八项加重情形并入713，扩展quote至第240条连续原文35—279；713保留十年以上/无期档，714死刑档独立。 |
| 清单合并 | 771 + 772—779 | 第263条八项加重情形并入771，扩展quote至47—211；主体不得为银行、机构或人员。 |
| 清单合并 | 783 + 784—785 | 第264条两项无期/死刑情形并入783，扩展quote至133—195；783直接继承基本犯780，不继承782。 |
| 拒绝独立实例 | 715—722、772—779、784—785 | 共18条纯加重情形成员，无独立刑罚谓语；全部在JSONL中标记rejected，并在evidence指明并入目标。 |
| 同句保留拆分 | 702—708、709—711、724—729、733—736、742—747、787—790、798—800 | 基本犯、结果加重、转化定罪、并罚、排除适用等分别保留，不合并为含混长规则。 |

## 五、重点修复

- **主体错绑**：708、735、751、755、756的“国家”改为具体身份；737、750改为直接责任人员；744—747改为监管人员；757补单位领导人；769删除监护人；752删除公民；763补明知军人配偶而同居/结婚的人。
- **模态重分层**：原 `other` 基本犯和刑档统一改 `penalty`；转化定罪/处罚保留 `procedure`；736改 `effect`；729保留 `permission`；723保留 `definition` 并清除错误阶段/条件/继承。
- **动作去残片**：删除所有条号、项号和刑罚拼接；补足暴力、胁迫、目的、结果、对象等构罪要件；禁止把“有下列情形之一”单独当作动作。
- **条件与例外**：恢复第240、263、264条完整清单；拆分第241条第六款四项累积条件；第246条但书进入exceptions；第266条“本法另有规定”既保留独立exception规则790，也挂接到787—789各刑档。
- **时间与阶段**：删除把“三年|十年”等刑期拆成两个孤立 token 的口径，改为完整区间；死刑、无期徒刑作为刑罚类型保留；execution 误标改 general，第247条侦查语境亦按分则口径归 general。
- **继承清理**：704—706不再沿兄弟结果档错误继承；707、708补齐“前两款/前三款”范围；711补齐前款两档；727补齐第二、三款；736补齐前两款；761、767只继承第一款；783不继承782；800补齐前款两档。
- **表格与引文**：100条原引文准确、table均为空；仅3个合并主干扩展引文，其他 `corrected_quote=null`。

## 六、置信度与限制

- 高置信度修正以条文明示主体、动作、刑罚、条件、例外或指代为依据。
- 中等置信度仅用于729、741、761、767的未明示刑事司法/追究机关角色推定；实体条件、动作和继承关系仍由原文确定。
- 第240条八项清单在语法上位于死刑档冒号后，本稿按通常规范结构将其并入“有下列情形之一”的十年以上/无期档713；死刑档714保留“情节特别严重”的独立适用，不把清单列为必备前提。该结构判断已在713、714 evidence中明示。
- 第270条第二款“本条罪，告诉的才处理”不在本100条切片内，属于后续切片范围，未在本报告新增行。

## 七、100条逐条裁决索引

| # | norm_id | 条/款/项 | verdict | confidence | 修正后模态/主体/动作/阶段或拒绝理由 | 证据与理由 |
|---:|---|---:|---|---|---|---|
| 1 | `criminal-law-2009-a237-p2-root-701` | 237/p2 | corrected | high | penalty / 未标明 / 猥亵儿童 / general | 第237条第三款是猥亵儿童的从重处罚规则，不是一般程序；原action_key复述全句、stage=execution，且inherited_from只列第二款700、遗漏第一款699。 |
| 2 | `criminal-law-2009-a238-p0-root-702` | 238/p0 | corrected | high | penalty / 未标明 / 非法拘禁他人或者以其他方法非法剥夺他人人身自由 / general | 第238条首句是非法拘禁基本犯及刑罚，modality应由other改为penalty；条号和刑罚不得进入action_key，刑罚移入consequence，刑期移入time_scope。 |
| 3 | `criminal-law-2009-a238-p0-root-703` | 238/p0 | corrected | high | penalty / 未标明 / 非法拘禁他人或者以其他方法非法剥夺他人人身自由，具有殴打、侮辱情节 / general | 第238条首款后句是基本犯的加重处罚；原other、整句自指条件均不正确，应继承基本犯702并保留殴打、侮辱情节。 |
| 4 | `criminal-law-2009-a238-p1-root-704` | 238/p1 | corrected | high | penalty / 未标明 / 非法拘禁他人或者以其他方法非法剥夺他人人身自由，致人重伤 / general | 第238条第二款重伤档是基本犯的结果加重，不以703的殴打、侮辱情节为必要条件；原继承703错误，刑罚应从动作分离。 |
| 5 | `criminal-law-2009-a238-p1-root-705` | 238/p1 | corrected | high | penalty / 未标明 / 非法拘禁他人或者以其他方法非法剥夺他人人身自由，致人死亡 / general | 第238条第二款死亡档与重伤档并列，均直接继承基本犯702；原继承704会错误要求先致重伤。 |
| 6 | `criminal-law-2009-a238-p1-root-706` | 238/p1 | corrected | high | procedure / 未标明 / 使用暴力致人伤残、死亡 / general | 第238条第二款末句是暴力致伤残、死亡的转化定罪规则，不是死亡档705的后续加重；应继承基本犯702，条件保留暴力和结果。 |
| 7 | `criminal-law-2009-a238-p2-root-707` | 238/p2 | corrected | high | procedure / 未标明 / 为索取债务非法扣押、拘禁他人 / general | 第238条第三款指引前两款处罚，前两款包含基本犯、殴打侮辱加重及结果加重/转化规则；原仅继承706不完整，动作不应复述全句。 |
| 8 | `criminal-law-2009-a238-p3-root-708` | 238/p3 | corrected | high | penalty / 国家机关工作人员 / 利用职权犯前三款规定的罪 / general | 第238条第四款主体是国家机关工作人员而非国家；这是依前三款从重处罚，原procedure、空继承和整句动作均需修正。 |
| 9 | `criminal-law-2009-a239-p0-root-709` | 239/p0 | corrected | high | penalty / 未标明 / 以勒索财物为目的绑架他人，或者绑架他人作为人质 / general | 第239条首句是绑架基本犯；两个择一构罪条件应保留，条号、刑罚不得进入action_key，stage应由execution改general。 |
| 10 | `criminal-law-2009-a239-p0-root-710` | 239/p0 | corrected | high | penalty / 未标明 / 致使被绑架人死亡或者杀害被绑架人 / general | 第239条首款后句是绑架致死或杀害的死刑档；原条件缺少基本绑架行为，死刑应作为刑罚类型保留而非混入动作，并继承709。 |
| 11 | `criminal-law-2009-a239-p1-root-711` | 239/p1 | corrected | high | procedure / 未标明 / 以勒索财物为目的偷盗婴幼儿 / general | 第239条第二款指引包含基本档709和死刑档710的前款处罚；原仅继承710会遗漏基本档，stage=execution亦不适当。 |
| 12 | `criminal-law-2009-a240-p0-root-712` | 240/p0 | corrected | high | penalty / 未标明 / 拐卖妇女、儿童 / general | 第240条首句是拐卖基本犯；原other、条号式动作和整句条件应改为penalty、纯构罪动作及独立consequence。 |
| 13 | `criminal-law-2009-a240-p0-root-713` | 240/p0 | corrected | high | penalty / 未标明 / 拐卖妇女、儿童并具有法定加重情形之一 / general | 第240条加重档原条件仅余“有下列情形之一”；应将715—722八项择一情形全部并入，corrected_quote扩展为包含清单的连续原文，action只保留拐卖及法定加重情形。 |
| 14 | `criminal-law-2009-a240-p0-root-714` | 240/p0 | corrected | high | penalty / 未标明 / 拐卖妇女、儿童，情节特别严重 / general | 第240条死刑档是情节特别严重的独立加重规定，不应把713的八项清单当作必备前提；原继承713、条件复述全句及stage=execution均需修正。 |
| 15 | `criminal-law-2009-a240-p1-一-715` | 240/p1/一 | rejected | high | 拒绝：第240条第“集团首要分子”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 | 第240条第“集团首要分子”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 并入目标：criminal-law-2009-a240-p0-root-713。 |
| 16 | `criminal-law-2009-a240-p2-二-716` | 240/p2/二 | rejected | high | 拒绝：第240条第“三人以上”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 | 第240条第“三人以上”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 并入目标：criminal-law-2009-a240-p0-root-713。 |
| 17 | `criminal-law-2009-a240-p3-三-717` | 240/p3/三 | rejected | high | 拒绝：第240条第“奸淫被拐卖妇女”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 | 第240条第“奸淫被拐卖妇女”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 并入目标：criminal-law-2009-a240-p0-root-713。 |
| 18 | `criminal-law-2009-a240-p4-四-718` | 240/p4/四 | rejected | high | 拒绝：第240条第“诱骗强迫卖淫”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 | 第240条第“诱骗强迫卖淫”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 并入目标：criminal-law-2009-a240-p0-root-713。 |
| 19 | `criminal-law-2009-a240-p5-五-719` | 240/p5/五 | rejected | high | 拒绝：第240条第“暴力绑架妇女儿童”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 | 第240条第“暴力绑架妇女儿童”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 并入目标：criminal-law-2009-a240-p0-root-713。 |
| 20 | `criminal-law-2009-a240-p6-六-720` | 240/p6/六 | rejected | high | 拒绝：第240条第“偷盗婴幼儿”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 | 第240条第“偷盗婴幼儿”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 并入目标：criminal-law-2009-a240-p0-root-713。 |
| 21 | `criminal-law-2009-a240-p7-七-721` | 240/p7/七 | rejected | high | 拒绝：第240条第“造成重伤死亡等严重后果”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 | 第240条第“造成重伤死亡等严重后果”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 并入目标：criminal-law-2009-a240-p0-root-713。 |
| 22 | `criminal-law-2009-a240-p8-八-722` | 240/p8/八 | rejected | high | 拒绝：第240条第“卖往境外”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 | 第240条第“卖往境外”项只是加重处罚的择一情形，无独立刑罚谓语；已并入713的完整conditions和扩展quote，不再作为独立规范，也不得继承前一项。 并入目标：criminal-law-2009-a240-p0-root-713。 |
| 23 | `criminal-law-2009-a240-p9-root-723` | 240/p9 | corrected | high | definition / 未标明 / 拐卖妇女、儿童是指以出卖为目的，有拐骗、绑架、收买、贩卖、接送、中转妇女、儿童的行为之一的 / general | 第240条末款是拐卖妇女、儿童的法定定义；原stage=execution、conditions重复定义、inherited_from错误指向最后一项722，均应清除。 |
| 24 | `criminal-law-2009-a241-p0-root-724` | 241/p0 | corrected | high | penalty / 未标明 / 收买被拐卖的妇女、儿童 / general | 第241条首句是收买被拐卖妇女、儿童基本犯；原other、条号式动作和整句条件应修正为penalty与独立构罪条件。 |
| 25 | `criminal-law-2009-a241-p1-root-725` | 241/p1 | corrected | high | procedure / 未标明 / 收买被拐卖的妇女，强行与其发生性关系 / general | 第241条第二款是转化定罪规则；原动作复述全句，条件未拆分收买与强行性行为，继承724可提供被拐卖妇女语境。 |
| 26 | `criminal-law-2009-a241-p2-root-726` | 241/p2 | corrected | high | procedure / 未标明 / 收买被拐卖的妇女、儿童，非法剥夺、限制其人身自由或者实施伤害、侮辱等犯罪行为 / general | 第241条第三款与第二款并列，不应继承725；动作应去除全句复述，条件保留收买及后续犯罪行为的择一关系。 |
| 27 | `criminal-law-2009-a241-p3-root-727` | 241/p3 | corrected | high | procedure / 未标明 / 收买被拐卖的妇女、儿童并实施第二款、第三款规定的犯罪行为 / general | 第241条第四款明确数罪并罚，依赖第二款725和第三款726；原仅继承726会漏掉强奸转化规则，动作不应复述全句。 |
| 28 | `criminal-law-2009-a241-p4-root-728` | 241/p4 | corrected | high | procedure / 未标明 / 收买被拐卖的妇女、儿童又出卖 / general | 第241条第五款是收买后又出卖的转化规则，与第四款数罪并罚并列；原继承727错误，应回到收买基本犯724。 |
| 29 | `criminal-law-2009-a241-p5-root-729` | 241/p5 | corrected | medium | permission / 司法机关 / 不追究刑事责任 / general | 第241条第六款是满足累积条件时可以不追究刑事责任的裁量许可；原conditions压成一条、继承728错误。条文未明示机关，按刑事追究职能补为司法机关，属中等置信度角色推定。 |
| 30 | `criminal-law-2009-a242-p0-root-730` | 242/p0 | corrected | high | procedure / 未标明 / 以暴力、威胁方法阻碍国家机关工作人员解救被收买的妇女、儿童 / general | 第242条首句主体是阻碍解救的行为人，不是受到暴力威胁的国家机关工作人员或国家；原actor=国家、条号式动作和整句条件均应修正。 |
| 31 | `criminal-law-2009-a242-p1-root-731` | 242/p1 | corrected | high | penalty / 首要分子 / 聚众阻碍国家机关工作人员解救被收买的妇女、儿童 / general | 第242条第二款首句处罚首要分子；原actor=国家、modality=other且动作含刑罚，应改为penalty并明确首要分子身份。 |
| 32 | `criminal-law-2009-a242-p1-root-732` | 242/p1 | corrected | high | procedure / 其他参与者 / 使用暴力、威胁方法阻碍国家机关工作人员解救被收买的妇女、儿童 / general | 第242条第二款后句主体是其他参与者，不是国家；原action丢失首字“其”并复述全句，应继承前款首要分子刑档731。 |
| 33 | `criminal-law-2009-a243-p0-root-733` | 243/p0 | corrected | high | penalty / 未标明 / 捏造事实诬告陷害他人，意图使他人受刑事追究 / general | 第243条首句是诬告陷害基本犯，不是liability；条号、刑罚应移出action_key，主观目的与情节严重分别入conditions。 |
| 34 | `criminal-law-2009-a243-p0-root-734` | 243/p0 | corrected | high | penalty / 未标明 / 捏造事实诬告陷害他人，意图使他人受刑事追究，造成严重后果 / general | 第243条造成严重后果档应保留诬告陷害基本要件并继承733；原other、整句条件及仅“三年\|十年”时间口径不完整。 |
| 35 | `criminal-law-2009-a243-p1-root-735` | 243/p1 | corrected | high | penalty / 国家机关工作人员 / 犯诬告陷害罪 / general | 第243条第二款是国家机关工作人员犯前款罪的从重处罚；原actor=国家、modality=other、空继承，应继承前款罪主干733。 |
| 36 | `criminal-law-2009-a243-p2-root-736` | 243/p2 | corrected | high | effect / 未标明 / 不适用前两款的规定 / general | 第243条第三款是错告/检举失实排除前两款适用的法律效果，不是以国家为主体的程序；原actor=国家、整句条件及空继承均需修正。 |
| 37 | `criminal-law-2009-a244-p0-root-737` | 244/p0 | corrected | high | penalty / 直接责任人员 / 以限制人身自由方法强迫职工劳动 / general | 第244条受罚主体是直接责任人员，用人单位只是违法用工语境；原actor=用人单位、other及条号式动作均应修正。 |
| 38 | `criminal-law-2009-a245-p0-root-738` | 245/p0 | corrected | high | penalty / 未标明 / 非法搜查他人身体、住宅或者非法侵入他人住宅 / general | 第245条首句是非法搜查/侵入住宅基本犯；原other、条号式动作和整句条件应改为penalty与纯构罪动作。 |
| 39 | `criminal-law-2009-a245-p1-root-739` | 245/p1 | corrected | high | penalty / 司法工作人员 / 滥用职权犯非法搜查、非法侵入住宅罪 / general | 第245条第二款主体是司法工作人员而非泛称工作人员；从重处罚应继承前款罪738，原other和空继承不正确。 |
| 40 | `criminal-law-2009-a246-p0-root-740` | 246/p0 | corrected | high | penalty / 未标明 / 以暴力或者其他方法公然侮辱他人或者捏造事实诽谤他人 / general | 第246条首句是侮辱、诽谤基本犯；原other、条号式动作及整句条件应修正，情节严重须独立保留。 |
| 41 | `criminal-law-2009-a246-p1-root-741` | 246/p1 | corrected | medium | procedure / 司法机关 / 处理前款罪 / general | 第246条第二款是告诉才处理及但书排除，不是国家行为；原actor=国家、动作含但书、conditions重复全句。条文未明示处理机关，按刑事司法职能补为司法机关，中等置信度。 |
| 42 | `criminal-law-2009-a247-p0-root-742` | 247/p0 | corrected | high | penalty / 司法工作人员 / 对犯罪嫌疑人、被告人实行刑讯逼供或者使用暴力逼取证人证言 / general | 第247条首句是司法工作人员在侦查语境中实施刑讯逼供/暴力取证的刑罚规范；原other、泛称工作人员、条号式动作应修正，分则刑罚阶段按本切片口径归general。 |
| 43 | `criminal-law-2009-a247-p0-root-743` | 247/p0 | corrected | high | procedure / 司法工作人员 / 刑讯逼供或者暴力逼取证人证言致人伤残、死亡 / general | 第247条后句是致伤残、死亡的转化从重规则；原空继承、整句动作和条件应修正，并继承司法工作人员刑讯逼供主干742，阶段按分则口径归general。 |
| 44 | `criminal-law-2009-a248-p0-root-744` | 248/p0 | corrected | high | penalty / 监管人员 / 对被监管人进行殴打或者体罚虐待 / general | 第248条首句主体是监管人员，监管机构只是身份限定；原actor=机构、other及条号式动作均应修正。 |
| 45 | `criminal-law-2009-a248-p0-root-745` | 248/p0 | corrected | high | penalty / 监管人员 / 对被监管人进行殴打或者体罚虐待，情节特别严重 / general | 第248条特别严重档应继承监管人员殴打/虐待主干744；原actor=机构、空继承、整句条件及“三年\|十年”口径不完整。 |
| 46 | `criminal-law-2009-a248-p0-root-746` | 248/p0 | corrected | high | procedure / 监管人员 / 对被监管人进行殴打或者体罚虐待，致人伤残、死亡 / general | 第248条致伤残、死亡句与特别严重档并列，不应继承745；原actor=机构、空继承和整句动作条件应修正。 |
| 47 | `criminal-law-2009-a248-p1-root-747` | 248/p1 | corrected | high | procedure / 监管人员 / 指使被监管人殴打或者体罚虐待其他被监管人 / general | 第248条第二款主体是监管人员而非泛称人员；原空继承、动作复述全句，应继承前款监管人员殴打/虐待主干744。 |
| 48 | `criminal-law-2009-a249-p0-root-748` | 249/p0 | corrected | high | penalty / 未标明 / 煽动民族仇恨、民族歧视 / general | 第249条首句是煽动民族仇恨、歧视基本犯；原other、条号式动作和整句条件应改为penalty与独立条件。 |
| 49 | `criminal-law-2009-a249-p0-root-749` | 249/p0 | corrected | high | penalty / 未标明 / 煽动民族仇恨、民族歧视，情节特别严重 / general | 第249条特别严重档应继承基本犯748；原other、整句条件及仅“三年\|十年”时间口径应修正。 |
| 50 | `criminal-law-2009-a250-p0-root-750` | 250/p0 | corrected | high | penalty / 直接责任人员 / 在出版物中刊载歧视、侮辱少数民族的内容 / general | 第250条受罚主体是直接责任人员而非泛称人员；原other、条号式动作、整句条件应修正，情节恶劣与严重后果须分别保留。 |
| 51 | `criminal-law-2009-a251-p0-root-751` | 251/p0 | corrected | high | penalty / 国家机关工作人员 / 非法剥夺公民的宗教信仰自由和侵犯少数民族风俗习惯 / general | 第251条主体是国家机关工作人员而非国家；原other、条号式动作和整句条件应修正为penalty与独立条件。 |
| 52 | `criminal-law-2009-a252-p0-root-752` | 252/p0 | corrected | high | penalty / 未标明 / 隐匿、毁弃或者非法开拆他人信件，侵犯公民通信自由权利 / general | 第252条公民是通信自由权利受害者，不是犯罪主体；原actor=公民、other及条号式动作均应修正。 |
| 53 | `criminal-law-2009-a253-p0-root-753` | 253/p0 | corrected | high | penalty / 邮政工作人员 / 私自开拆或者隐匿、毁弃邮件、电报 / general | 第253条首句主体是邮政工作人员；原other、条号式动作和整句条件应修正，工作人员身份须完整保留。 |
| 54 | `criminal-law-2009-a253-p1-root-754` | 253/p1 | corrected | high | procedure / 邮政工作人员 / 犯前款罪而窃取财物 / general | 第253条第二款是窃取财物的转化从重规则；原空继承、整句动作条件应修正，并继承邮政工作人员犯罪主干753。 |
| 55 | `criminal-law-2009-a254-p0-root-755` | 254/p0 | corrected | high | penalty / 国家机关工作人员 / 滥用职权、假公济私，对控告人、申诉人、批评人、举报人实行报复陷害 / general | 第254条首句主体是国家机关工作人员而非国家；原other、条号式动作和整句条件应修正为penalty与独立条件。 |
| 56 | `criminal-law-2009-a254-p0-root-756` | 254/p0 | corrected | high | penalty / 国家机关工作人员 / 滥用职权、假公济私，对控告人、申诉人、批评人、举报人实行报复陷害，情节严重 / general | 第254条情节严重档应继承报复陷害基本犯755；原actor=国家、other、空继承及仅“二年\|七年”时间口径不完整。 |
| 57 | `criminal-law-2009-a255-p0-root-757` | 255/p0 | corrected | high | penalty / 公司、企业、事业单位、机关、团体的领导人 / 对依法履行职责、抵制违反会计法、统计法行为的会计、统计人员实行打击报复 / general | 第255条主体是单位领导人，不是公司这一对象；原actor=公司、other、stage=execution及条号式动作均应修正。 |
| 58 | `criminal-law-2009-a256-p0-root-758` | 256/p0 | corrected | high | penalty / 未标明 / 以暴力、威胁、欺骗、贿赂、伪造选举文件、虚报选举票数等手段破坏选举或者妨害选民和代表自由行使选举权和被选举权 / general | 第256条国家是选举语境而非行为主体；原actor=国家、other、条号式动作和整句条件应修正，选举时点与情节严重须独立保留。 |
| 59 | `criminal-law-2009-a257-p0-root-759` | 257/p0 | corrected | high | penalty / 未标明 / 以暴力干涉他人婚姻自由 / general | 第257条首句是暴力干涉婚姻自由基本犯；原other、条号式动作和整句条件应改为penalty与纯构罪动作。 |
| 60 | `criminal-law-2009-a257-p1-root-760` | 257/p1 | corrected | high | penalty / 未标明 / 以暴力干涉他人婚姻自由，致使被害人死亡 / general | 第257条第二款致死档应继承基本犯759；原other、整句动作条件及仅“二年\|七年”时间口径不完整。 |
| 61 | `criminal-law-2009-a257-p2-root-761` | 257/p2 | corrected | medium | procedure / 司法机关 / 处理第一款罪 / general | 第257条第三款只指引第一款罪，不应继承第二款致死档760；这是告诉才处理程序，原other、整句条件应修正。处理机关未明示，按司法职能补为司法机关，中等置信度。 |
| 62 | `criminal-law-2009-a258-p0-root-762` | 258/p0 | corrected | high | penalty / 有配偶者或者明知他人有配偶而与之结婚者 / 重婚或者与他人结婚 / general | 第258条两类主体分别为有配偶者与明知他人有配偶者；原未标明主体、other及条号式动作应修正，两个择一构罪情形须保留。 |
| 63 | `criminal-law-2009-a259-p0-root-763` | 259/p0 | corrected | high | penalty / 明知是现役军人配偶而与之同居或者结婚的人 / 与现役军人的配偶同居或者结婚 / general | 第259条首句主体是明知军人配偶而同居/结婚的人；原未标明、other及条号式动作应修正，明知要件须独立保留。 |
| 64 | `criminal-law-2009-a259-p1-root-764` | 259/p1 | corrected | high | procedure / 未标明 / 利用职权、从属关系，以胁迫手段奸淫现役军人的妻子 / general | 第259条第二款是独立转化定罪规则，不是第一款同居/结婚罪的加重；原继承763没有必要，动作不应复述全句。 |
| 65 | `criminal-law-2009-a260-p0-root-765` | 260/p0 | corrected | high | penalty / 虐待家庭成员的人 / 虐待家庭成员 / general | 第260条首句主体是实施虐待的家庭成员；原未标明、other及条号式动作应修正，情节恶劣须独立保留。 |
| 66 | `criminal-law-2009-a260-p1-root-766` | 260/p1 | corrected | high | penalty / 虐待家庭成员的人 / 虐待家庭成员，致使被害人重伤、死亡 / general | 第260条第二款重伤、死亡档应继承基本虐待罪765；原other、整句动作条件及仅“二年\|七年”时间口径不完整。 |
| 67 | `criminal-law-2009-a260-p2-root-767` | 260/p2 | corrected | medium | procedure / 司法机关 / 处理第一款罪 / general | 第260条第三款只指引第一款罪，不应继承第二款重伤/死亡档766；原other、整句条件应修正。处理机关未明示，按司法职能补为司法机关，中等置信度。 |
| 68 | `criminal-law-2009-a261-p0-root-768` | 261/p0 | corrected | high | penalty / 负有扶养义务而拒绝扶养的人 / 拒绝扶养 / general | 第261条主体是负有扶养义务而拒绝扶养的人；原未标明、other及条号式动作应修正，受扶养人范围、义务、拒绝与情节恶劣分别入conditions。 |
| 69 | `criminal-law-2009-a262-p0-root-769` | 262/p0 | corrected | high | penalty / 未标明 / 拐骗不满十四周岁的未成年人，使其脱离家庭或者监护人 / general | 第262条监护人是被脱离的对象，不是犯罪主体；原actor=监护人、other及条号式动作应修正，十四周岁年龄条件保留在conditions而非time_scope。 |
| 70 | `criminal-law-2009-a263-p0-root-770` | 263/p0 | corrected | high | penalty / 未标明 / 以暴力、胁迫或者其他方法抢劫公私财物 / general | 第263条首句是抢劫基本犯；原other、条号式动作和整句条件应改为penalty与纯构罪动作，并罚金入consequence。 |
| 71 | `criminal-law-2009-a263-p0-root-771` | 263/p0 | corrected | high | penalty / 未标明 / 抢劫公私财物并具有法定加重情形之一 / general | 第263条加重档原条件仅余“有下列情形之一”；应将772—779八项全部并入，扩展quote覆盖连续清单，动作只保留抢劫及法定加重情形。 |
| 72 | `criminal-law-2009-a263-p1-一-772` | 263/p1/一 | rejected | high | 拒绝：第263条“入户抢劫”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 | 第263条“入户抢劫”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 并入目标：criminal-law-2009-a263-p0-root-771。 |
| 73 | `criminal-law-2009-a263-p2-二-773` | 263/p2/二 | rejected | high | 拒绝：第263条“公共交通工具上抢劫”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 | 第263条“公共交通工具上抢劫”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 并入目标：criminal-law-2009-a263-p0-root-771。 |
| 74 | `criminal-law-2009-a263-p3-三-774` | 263/p3/三 | rejected | high | 拒绝：第263条“抢劫金融机构”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 | 第263条“抢劫金融机构”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 并入目标：criminal-law-2009-a263-p0-root-771。 |
| 75 | `criminal-law-2009-a263-p4-四-775` | 263/p4/四 | rejected | high | 拒绝：第263条“多次或数额巨大抢劫”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 | 第263条“多次或数额巨大抢劫”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 并入目标：criminal-law-2009-a263-p0-root-771。 |
| 76 | `criminal-law-2009-a263-p5-五-776` | 263/p5/五 | rejected | high | 拒绝：第263条“抢劫致重伤死亡”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 | 第263条“抢劫致重伤死亡”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 并入目标：criminal-law-2009-a263-p0-root-771。 |
| 77 | `criminal-law-2009-a263-p6-六-777` | 263/p6/六 | rejected | high | 拒绝：第263条“冒充军警人员抢劫”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 | 第263条“冒充军警人员抢劫”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 并入目标：criminal-law-2009-a263-p0-root-771。 |
| 78 | `criminal-law-2009-a263-p7-七-778` | 263/p7/七 | rejected | high | 拒绝：第263条“持枪抢劫”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 | 第263条“持枪抢劫”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 并入目标：criminal-law-2009-a263-p0-root-771。 |
| 79 | `criminal-law-2009-a263-p8-八-779` | 263/p8/八 | rejected | high | 拒绝：第263条“抢劫特定物资”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 | 第263条“抢劫特定物资”项只是加重刑档的择一情形，无独立刑罚谓语；已并入771的完整conditions和扩展quote，原序号动作和兄弟项继承不成立，部分项还存在对象或泛称冒充主体。 并入目标：criminal-law-2009-a263-p0-root-771。 |
| 80 | `criminal-law-2009-a264-p0-root-780` | 264/p0 | corrected | high | penalty / 未标明 / 盗窃公私财物 / general | 第264条首句是盗窃基本犯；原other、条号式动作和整句条件应修正，数额较大/多次盗窃的择一条件须保留。 |
| 81 | `criminal-law-2009-a264-p0-root-781` | 264/p0 | corrected | high | penalty / 未标明 / 盗窃公私财物，数额巨大或者有其他严重情节 / general | 第264条第二档应继承盗窃基本犯780；原other、整句动作条件及仅“三年\|十年”时间口径不完整。 |
| 82 | `criminal-law-2009-a264-p0-root-782` | 264/p0 | corrected | high | penalty / 未标明 / 盗窃公私财物，数额特别巨大或者有其他特别严重情节 / general | 第264条第三档应保留盗窃行为及特别严重条件并继承781；原action混入刑罚、conditions重复全句、stage=execution不适当。 |
| 83 | `criminal-law-2009-a264-p0-root-783` | 264/p0 | corrected | high | penalty / 未标明 / 盗窃公私财物并具有法定加重情形之一 / general | 第264条死刑/无期档原条件仅余“有下列情形之一”，且错误继承782；应将784—785两项并入并扩展quote，直接继承盗窃基本犯780，不把数额特别巨大档当作必备前提。 |
| 84 | `criminal-law-2009-a264-p1-一-784` | 264/p1/一 | rejected | high | 拒绝：第264条第（一）项“盗窃金融机构，数额特别巨大”只是无期/死刑档的择一情形，金融机构是对象而非主体；已并入783的conditions和扩展quote。 | 第264条第（一）项“盗窃金融机构，数额特别巨大”只是无期/死刑档的择一情形，金融机构是对象而非主体；已并入783的conditions和扩展quote。 并入目标：criminal-law-2009-a264-p0-root-783。 |
| 85 | `criminal-law-2009-a264-p2-二-785` | 264/p2/二 | rejected | high | 拒绝：第264条第（二）项“盗窃珍贵文物，情节严重”只是无期/死刑档的择一情形；已并入783的conditions和扩展quote，不应继承784。 | 第264条第（二）项“盗窃珍贵文物，情节严重”只是无期/死刑档的择一情形；已并入783的conditions和扩展quote，不应继承784。 并入目标：criminal-law-2009-a264-p0-root-783。 |
| 86 | `criminal-law-2009-a265-p0-root-786` | 265/p0 | corrected | high | procedure / 未标明 / 以牟利为目的，盗接他人通信线路、复制他人电信码号或者使用明知是盗接、复制的电信设备、设施 / general | 第265条是依照盗窃罪处罚的转化规则；原条号式动作和整句条件应修正，牟利目的与三种择一行为分别保留。 |
| 87 | `criminal-law-2009-a266-p0-root-787` | 266/p0 | corrected | high | penalty / 未标明 / 诈骗公私财物 / general | 第266条首句是诈骗基本犯；原other、条号式动作和整句条件应修正，数额较大条件独立保留，并挂接本款末句本法另有规定的例外。 |
| 88 | `criminal-law-2009-a266-p0-root-788` | 266/p0 | corrected | high | penalty / 未标明 / 诈骗公私财物，数额巨大或者有其他严重情节 / general | 第266条第二档应继承诈骗基本犯787；原other、整句动作条件及仅“三年\|十年”时间口径不完整，并挂接本法另有规定的例外。 |
| 89 | `criminal-law-2009-a266-p0-root-789` | 266/p0 | corrected | high | penalty / 未标明 / 诈骗公私财物，数额特别巨大或者有其他特别严重情节 / general | 第266条第三档应继承788并保留特别严重条件；原action混入刑罚、conditions重复全句、stage=execution不适当，并挂接本法另有规定的例外。 |
| 90 | `criminal-law-2009-a266-p0-root-790` | 266/p0 | corrected | high | procedure / 未标明 / 本法另有规定的，依照规定 / general | 第266条末句是本法另有规定的排除/转致规则，不是刑罚执行；原stage=execution、动作残片、conditions与exceptions重复全句，且只继承789不完整。 |
| 91 | `criminal-law-2009-a267-p0-root-791` | 267/p0 | corrected | high | penalty / 未标明 / 抢夺公私财物 / general | 第267条首句是抢夺基本犯；原other、条号式动作和整句条件应修正，数额较大条件独立保留。 |
| 92 | `criminal-law-2009-a267-p0-root-792` | 267/p0 | corrected | high | penalty / 未标明 / 抢夺公私财物，数额巨大或者有其他严重情节 / general | 第267条第二档应继承抢夺基本犯791；原other、整句动作条件及仅“三年\|十年”时间口径不完整。 |
| 93 | `criminal-law-2009-a267-p0-root-793` | 267/p0 | corrected | high | penalty / 未标明 / 抢夺公私财物，数额特别巨大或者有其他特别严重情节 / general | 第267条第三档应继承792并保留特别严重条件；原action混入刑罚、conditions重复全句、stage=execution不适当。 |
| 94 | `criminal-law-2009-a267-p1-root-794` | 267/p1 | corrected | high | procedure / 未标明 / 携带凶器抢夺 / general | 第267条第二款是携带凶器抢夺的转化规则，不应继承第三档793；应继承抢夺基本犯791，动作去除全句复述。 |
| 95 | `criminal-law-2009-a268-p0-root-795` | 268/p0 | corrected | high | penalty / 首要分子和积极参加者 / 聚众哄抢公私财物 / general | 第268条首句受罚主体是首要分子和积极参加者；原未标明、other、条号式动作和整句条件应修正，主体范围须进入actor_role/conditions。 |
| 96 | `criminal-law-2009-a268-p0-root-796` | 268/p0 | corrected | high | penalty / 首要分子和积极参加者 / 聚众哄抢公私财物，数额巨大或者有其他特别严重情节 / general | 第268条第二档应继承聚众哄抢主干795；原other、整句动作条件及仅“三年\|十年”时间口径不完整。 |
| 97 | `criminal-law-2009-a269-p0-root-797` | 269/p0 | corrected | high | procedure / 未标明 / 犯盗窃、诈骗、抢夺罪，为窝藏赃物、抗拒抓捕或者毁灭罪证而当场使用暴力或者以暴力相威胁 / general | 第269条是转化抢劫规则；原条号式动作和整句条件应修正，前罪、目的与当场暴力/威胁三项要件须分别保留。 |
| 98 | `criminal-law-2009-a270-p0-root-798` | 270/p0 | corrected | high | penalty / 未标明 / 将代为保管的他人财物非法占为己有，数额较大，拒不退还 / general | 第270条首句是侵占基本犯；原other、条号式动作和整句条件应修正，非法占有、数额较大、拒不退还分别入conditions。 |
| 99 | `criminal-law-2009-a270-p0-root-799` | 270/p0 | corrected | high | penalty / 未标明 / 将代为保管的他人财物非法占为己有，数额巨大或者有其他严重情节 / general | 第270条第二档应继承侵占基本犯798；原other、整句动作条件及仅“二年\|五年”时间口径不完整。 |
| 100 | `criminal-law-2009-a270-p1-root-800` | 270/p1 | corrected | high | procedure / 未标明 / 将他人的遗忘物或者埋藏物非法占为己有，数额较大，拒不交出 / general | 第270条第二款指引包含基本档798与加重档799的前款处罚；原仅继承799会遗漏基本档，动作不应复述全句。 |

## 八、与两份历史缺陷报告的交叉核对

- **major-defects**：本片无劳动合同法赔偿责任或立法法第111条直接实例；但第237—270条再次出现对象冒充主体、泛称主体、整句动作、条件污染、枚举成员独立升格和错误继承。本稿逐条重建，未以审计候选数替代语义正确性。
- **skipped-fragments**：本片100条均为正文、table为空；刑法27个 skipped fragments 位于第452条附件，不适用于本片。第240、263、264条清单是正文规范条件，不是被误隔离的表格/附件碎片。
