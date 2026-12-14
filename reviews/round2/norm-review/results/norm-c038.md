# norm-c038 法律规范逐条复核

## 范围与方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c038.jsonl`，共 **100** 个实例，norm_id 尾号 2601—2700。
- 原文核对：`data/normalized/civil-code-2020.json` 第1093—1128条；并逐条核对 `data/semantic/inventory_v2.json` 的模板、span、适用条件、例外与继承链。
- 交叉读取：`reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两份报告不涉及民法典第1093—1128条；本切片100条均为 `region=main`、`table={}`，民法典文档的 `skipped_fragments` 为0，故无碎片恢复问题。
- 官方来源：[国家法律法规数据库《中华人民共和国民法典》](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E6%B0%91%E6%B3%95%E5%85%B8&id=ff808081729d1efe01729d50b5c500bf)。
- 未修改 inventory、黄金集、源码或 normalized 数据。

## 结论

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 95 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high=98，medium=2，low=0。

### 主要系统性问题

1. **列表项丢失条首模态/动作**：第1093、1094、1098、1125条的列表项多为名词片段，且错误地串联上一列表项；应继承条首权限/义务/效果。
2. **主体错标**：第1094条生父母被标为机构，第1100条被标为机构，第1113、1122条把“法律”当作主体，多处应明确主体却标为未标明。
3. **法律效果误作 other/procedure**：第1111、1113、1117、1121—1125、1128条的成立、无效、消除、恢复、推定、丧失、代位等应使用 effect；第1105、1116条登记/公证/评估应使用 procedure。
4. **条件、例外、时间范围混放**：第1095、1102、1105、1114、1117、1118、1121、1124条尤为明显；第1118条纯但书应并入 root-2665，而非独立成例。
5. **重复/自引用**：root-2626、root-2642、root-2645 自引用；root-2643 与 root-2642 同引文且模态错误；root-2674 与 root-2675 同引文重复。
6. **并列分支错误串联**：第1121条死亡顺序推定、第1125条丧失继承权各项、第1127条继承顺位与定义不应形成虚假的累积继承链。

### 拆分/合并/拒绝说明

- 保留第1103条“可以收养”与“可以不受限制”、第1110条尊重意愿与不得泄露、第1112条随姓与保留原姓的拆分，因为它们是同一引文下的独立规范。
- 拒绝 root-2643（第1109条义务的重复 right）、root-2666（第1118条已并入 root-2665 的纯但书）、root-2674（第1122条重复禁止实例）。
- root-2642 的同一句实际包含提供证明材料、签书面协议、亲自登记三项义务；受“一输入行一条结果”限制，本行以复合 duty 保留，后续应拆成三例。
- 第1128条本切片仅含首款；normalized 原文还有第二款、第三款，未纳入本次100条，不据此宣称整条抽取完整。

## 逐条结果

| # | norm_id | 判定 | 置信度 | 证据/修正要点 |
|---:|---|---|---|---|
| 1 | `civil-code-2020-a1093-p1-一-2601` | corrected | high | 第1093条第（一）项是“可以被收养”这一权限的适用对象，不是独立的 other 规范；动作应继承条首 root-2600，且不应继承上一列表项。 |
| 2 | `civil-code-2020-a1093-p2-二-2602` | corrected | high | 第1093条第（二）项应继承条首的“可以被收养”，而非继承第（一）项；主体角色为未成年人，查找不到生父母是适用条件。 |
| 3 | `civil-code-2020-a1093-p3-三-2603` | corrected | high | 第1093条第（三）项应继承条首权限，不能串接第（二）项；生父母有特殊困难无力抚养是适用条件。 |
| 4 | `civil-code-2020-a1094-p0-root-2604` | corrected | high | 第1094条条首明确主体为“个人、组织”，原 actor_role 仅保留“组织”；“下列”是列表引导词，不应作为实质条件。 |
| 5 | `civil-code-2020-a1094-p1-一-2605` | corrected | high | 第1094条第（一）项是送养人资格，应继承条首权限并补动作“作送养人”，不是只有主语名词。 |
| 6 | `civil-code-2020-a1094-p2-二-2606` | corrected | high | 第1094条第（二）项主体明确为儿童福利机构，应继承条首“可以作送养人”的权限。 |
| 7 | `civil-code-2020-a1094-p3-三-2607` | corrected | high | 第1094条第（三）项主体是生父母而非机构；有特殊困难无力抚养子女是资格条件，动作应继承条首。 |
| 8 | `civil-code-2020-a1095-p0-root-2608` | corrected | high | 第1095条权限主体和动作正确，但条件末尾混入主体，且两个累积要件未分开；应分别保留父母均不具备完全民事行为能力、可能严重危害未成年人。 |
| 9 | `civil-code-2020-a1096-p0-root-2609` | confirmed_correct | high | 第1096条首句：监护人送养孤儿时，应当征得有抚养义务的人同意；duty、监护人、征得同意、条件及 general 阶段均符合原文。 |
| 10 | `civil-code-2020-a1096-p0-root-2610` | corrected | medium | 第1096条次句未明定由原监护人承担另行确定监护人的义务，原 actor_role=监护人缺乏文本依据；两个触发情形是或然关系，不能写成累积条件。 |
| 11 | `civil-code-2020-a1097-p0-root-2611` | corrected | high | 第1097条首句义务主体是生父母，原未标明不当；“生父母送养子女”是适用条件。 |
| 12 | `civil-code-2020-a1097-p0-root-2612` | corrected | high | 第1097条次句许可主体为生父母，条件是另一方不明或查找不到；继承首句共同送养义务即可。 |
| 13 | `civil-code-2020-a1098-p0-root-2613` | corrected | high | 第1098条义务主体明确为收养人；“下列”只是列表引导，不应作为条件。 |
| 14 | `civil-code-2020-a1098-p1-一-2614` | corrected | high | 第1098条第（一）项是收养人资格要件，应继承条首义务，不能作为 other 名词片段。 |
| 15 | `civil-code-2020-a1098-p2-二-2615` | corrected | high | 第1098条第（二）项应继承条首义务并直接继承 root-2613，不应串接第（一）项。 |
| 16 | `civil-code-2020-a1098-p3-三-2616` | corrected | high | 第1098条第（三）项是消极资格要件；原 action_key“收养子女的疾病”不成动作，条件也被截断。 |
| 17 | `civil-code-2020-a1098-p4-四-2617` | corrected | high | 第1098条第（四）项是收养人资格要件，应继承条首义务，动作不再重复整个名词短语。 |
| 18 | `civil-code-2020-a1098-p5-五-2618` | corrected | high | 第1098条第（五）项是年龄资格，应继承条首义务并直接依赖 root-2613。 |
| 19 | `civil-code-2020-a1099-p0-root-2619` | corrected | high | 第1099条首款是对特定亲属收养的限制豁免，权限主体为收养人；该规范本身具有例外性质。 |
| 20 | `civil-code-2020-a1099-p1-root-2620` | corrected | high | 第1099条次款主体是华侨，条件末尾“还”为连接残片；应继承首款的亲属收养语境并标为限制豁免。 |
| 21 | `civil-code-2020-a1100-p0-root-2621` | corrected | high | 第1100条首句许可主体明确为无子女的收养人，原未标明不当。 |
| 22 | `civil-code-2020-a1100-p0-root-2622` | corrected | high | 第1100条“只能收养一名”是数量上限，应转为禁止收养超过一名，而非 other；本句与无子女者规则是并列替代，不依赖 root-2621。 |
| 23 | `civil-code-2020-a1100-p1-root-2623` | corrected | high | 第1100条次款是收养特定未成年人的限制豁免；原 actor_role=机构错误，且应继承前款两种数量规则。 |
| 24 | `civil-code-2020-a1101-p0-root-2624` | corrected | high | 第1101条义务主体是有配偶者，适用条件为有配偶者收养子女；原主体未标明且条件缺失。 |
| 25 | `civil-code-2020-a1102-p0-root-2625` | corrected | high | 第1102条义务主体是无配偶者收养人，条件应只保留收养异性子女；动作应表达年龄相差要求。 |
| 26 | `civil-code-2020-a1103-p0-root-2626` | corrected | high | 第1103条许可主体明确为继父或者继母；原 inherited_from 自引用，应清空。 |
| 27 | `civil-code-2020-a1103-p0-root-2627` | corrected | high | 第1103条同句后半是独立限制豁免，应继承 root-2626 的继父母收养语境，并标 priority=exception。 |
| 28 | `civil-code-2020-a1104-p0-root-2628` | corrected | high | 第1104条首句双方自愿义务的主体是收养人和送养人，不是未标明。 |
| 29 | `civil-code-2020-a1104-p0-root-2629` | corrected | high | 第1104条次句取得被收养人同意的义务主体为收养关系双方；条件是收养八周岁以上未成年人。 |
| 30 | `civil-code-2020-a1105-p0-root-2630` | corrected | high | 第1105条登记义务主体为收养关系双方，登记行为属 procedure；原未标明、general 不准确。 |
| 31 | `civil-code-2020-a1105-p0-root-2631` | corrected | high | 第1105条“自登记之日起成立”是法律效果，不是 procedure；应补登记条件与时间范围。 |
| 32 | `civil-code-2020-a1105-p1-root-2632` | corrected | high | 第1105条公告义务主体是办理登记的民政部门；条件不应混入主体，登记前应写入 time_scope。 |
| 33 | `civil-code-2020-a1105-p2-root-2633` | confirmed_correct | high | 第1105条：收养关系当事人愿意签订收养协议的，可以签订收养协议；permission、当事人、签订协议、条件及 general 阶段均可成立。 |
| 34 | `civil-code-2020-a1105-p3-root-2634` | corrected | high | 第1105条公证义务主体为收养关系当事人；条件正确，但办理公证属 procedure。 |
| 35 | `civil-code-2020-a1105-p4-root-2635` | corrected | high | 第1105条末款主体明确为县级以上人民政府民政部门；原条件错误承袭公证要求，应清空，评估属 procedure。 |
| 36 | `civil-code-2020-a1106-p0-root-2636` | corrected | high | 第1106条主体、动作正确；收养关系成立是触发条件及时间范围，户口登记属 procedure。 |
| 37 | `civil-code-2020-a1107-p0-root-2637` | corrected | high | 第1107条许可主体是生父母的亲属、朋友，不是未标明；动作应补足为抚养。 |
| 38 | `civil-code-2020-a1107-p0-root-2638` | corrected | high | 第1107条次句是范围排除规则，不是 procedure；动作应去除整句重复，主体为抚养人与被抚养人。 |
| 39 | `civil-code-2020-a1108-p0-root-2639` | corrected | high | 第1108条设定死亡一方父母的优先抚养权，模态应为 right；原 other、未标明及整句动作均不准确。 |
| 40 | `civil-code-2020-a1109-p0-root-2640` | corrected | high | 第1109条首句许可主体是外国人；“依法”是条件，不应与主体合并。 |
| 41 | `civil-code-2020-a1109-p1-root-2641` | corrected | high | 第1109条第二款首句义务主体为在中华人民共和国收养子女的外国人，原未标明不当。 |
| 42 | `civil-code-2020-a1109-p1-root-2642` | corrected | medium | 第1109条第二款第二句包含提供证明材料、签订书面协议、亲自登记三项义务；原动作截断且自引用。当前切片仅有一条实例，先以复合 duty 保留全部义务， downstream 应拆为三例。 |
| 43 | `civil-code-2020-a1109-p1-root-2643` | rejected | high | 第1109条第二款第二句与 root-2642 引文完全相同；本条是“应当”义务，不是 right。root-2643 属于重复且模态错误，拒绝，义务由 root-2642 保留。 |
| 44 | `civil-code-2020-a1109-p2-root-2644` | corrected | high | 第1109条第三款认证义务主体应承接外国收养人；国家另有规定属于例外，原动作吞入例外且 inherited_from 指向被拒实例。 |
| 45 | `civil-code-2020-a1110-p0-root-2645` | corrected | high | 第1110条义务主体是“其他人”；原自引用应清空，动作不应只写模糊的“其意愿”。 |
| 46 | `civil-code-2020-a1110-p0-root-2646` | corrected | high | 第1110条“不得泄露”与 root-2645 的尊重意愿义务是两个可分规范，拆分正确；主体应为其他人并继承 root-2645。 |
| 47 | `civil-code-2020-a1111-p0-root-2647` | corrected | high | 第1111条首句是收养关系成立后的法律效果，不是 procedure；动作应去条号，时间范围应单列。 |
| 48 | `civil-code-2020-a1111-p0-root-2648` | corrected | high | 第1111条第二句是近亲属关系适用法律的效果；动作应去条号并补收养关系成立条件。 |
| 49 | `civil-code-2020-a1111-p1-root-2649` | corrected | high | 第1111条次款是收养成立导致原亲属关系消除的法律效果，不是 other；动作不应重复整句。 |
| 50 | `civil-code-2020-a1112-p0-root-2650` | corrected | high | 第1112条首项许可主体是养子女，不是未标明；动作末尾“也”及协商条件混入动作应清理。 |
| 51 | `civil-code-2020-a1112-p0-root-2651` | corrected | high | 第1112条第二项许可主体仍是养子女，不是当事人；应继承首项并保留协商一致条件。 |
| 52 | `civil-code-2020-a1113-p0-root-2652` | corrected | high | 第1113条首句是收养行为无效的法律效果，actor_role=法律 错把规范根据当作主体；无效事由应进入条件。 |
| 53 | `civil-code-2020-a1113-p1-root-2653` | corrected | high | 第1113条次款是无收养行为约束力的效果，应继承无效事由并删除整句重复条件。 |
| 54 | `civil-code-2020-a1114-p0-root-2654` | corrected | high | 第1114条首句禁止收养人在被收养人成年以前解除关系；动作不应吞入但书，例外及时间范围应分列。 |
| 55 | `civil-code-2020-a1114-p0-root-2655` | corrected | high | 第1114条第二句同意义务主体为解除关系的收养人、送养人，不是未标明；条件是养子女八周岁以上。 |
| 56 | `civil-code-2020-a1114-p1-root-2656` | corrected | high | 第1114条第三句是送养人的解除请求权；触发行为应拆为不履行抚养义务、虐待遗弃等侵害行为，条件末尾主体应删除。 |
| 57 | `civil-code-2020-a1114-p1-root-2657` | corrected | high | 第1114条末句诉讼许可主体为送养人、收养人，不是未标明；review 阶段正确。 |
| 58 | `civil-code-2020-a1115-p0-root-2658` | corrected | high | 第1115条首句许可主体是养父母与成年养子女；关系恶化、无法共同生活是两个累积条件。 |
| 59 | `civil-code-2020-a1115-p0-root-2659` | corrected | high | 第1115条次句诉讼许可主体承接首句，不是未标明；不能达成协议是条件。 |
| 60 | `civil-code-2020-a1116-p0-root-2660` | corrected | high | 第1116条主体、动作和条件正确；办理解除登记属 procedure，不是一般阶段。 |
| 61 | `civil-code-2020-a1117-p0-root-2661` | corrected | high | 第1117条首句是收养解除后的复合法律效果，不是 other；动作不应含条号，解除后时间范围应单列。 |
| 62 | `civil-code-2020-a1117-p0-root-2662` | corrected | high | 第1117条但书是成年养子女与原亲属关系恢复的例外规则；原条件与例外自我重复，应清空例外列表并标 priority=exception。 |
| 63 | `civil-code-2020-a1118-p0-root-2663` | corrected | high | 第1118条首句给付生活费义务主体是成年养子女，不是未标明；应保留收养解除、经养父母抚养、养父母缺乏劳动能力又无生活来源。 |
| 64 | `civil-code-2020-a1118-p0-root-2664` | corrected | high | 第1118条第二句补偿请求主体是养父母，不是未标明；条件为养子女成年后虐待、遗弃养父母导致解除。 |
| 65 | `civil-code-2020-a1118-p1-root-2665` | corrected | high | 第1118条第三句补偿请求主体是养父母；条末但书应并入本实例例外，而不是独立成例，故扩展引文覆盖但书。 |
| 66 | `civil-code-2020-a1118-p1-root-2666` | rejected | high | 第1118条末句是纯但书，没有独立主体或动作；已作为“因养父母虐待、遗弃养子女而解除收养关系”例外并入 root-2665，拒绝独立实例。 |
| 67 | `civil-code-2020-a1119-p0-root-2667` | corrected | high | 第1119条是继承编的调整范围条款，other 可保留；action_key 应去条号，conditions 不应重复整句。 |
| 68 | `civil-code-2020-a1120-p0-root-2668` | corrected | high | 第1120条是原则性保护规范，国家作为保护主体可保留；action_key 应去条号并清空重复条件。 |
| 69 | `civil-code-2020-a1121-p0-root-2669` | corrected | high | 第1121条首句确定继承开始的法律效果，不是 other；死亡时点应写入 time_scope。 |
| 70 | `civil-code-2020-a1121-p1-root-2670` | corrected | high | 第1121条第二句是死亡顺序推定效果；应拆出同一事件死亡与难以确定死亡时间两项条件。 |
| 71 | `civil-code-2020-a1121-p1-root-2671` | corrected | high | 第1121条第三句是死亡顺序推定的分支效果，应继承共同事由 root-2670，并保留均有其他继承人、辈份不同。 |
| 72 | `civil-code-2020-a1121-p1-root-2672` | corrected | high | 第1121条末句与 root-2671 是并列分支，不应串接“辈份不同”；只需辈份相同条件并继承 root-2670。 |
| 73 | `civil-code-2020-a1122-p0-root-2673` | corrected | high | 第1122条首句是遗产定义，不是 other；actor_role=个人 不当，定义全文不应重复写入 conditions。 |
| 74 | `civil-code-2020-a1122-p1-root-2674` | rejected | high | 第1122条第二款与 root-2675 引文完全相同，属于重复实例；root-2674 的 action_key“继承的遗产”还不成动作，拒绝，禁止规则由 root-2675 保留。 |
| 75 | `civil-code-2020-a1122-p1-root-2675` | corrected | high | 第1122条第二款禁止主体是继承人，不是法律；条件应是依法或依性质不得继承的遗产，而不是遗产定义。 |
| 76 | `civil-code-2020-a1123-p0-root-2676` | corrected | high | 第1123条首句是继承办理程序，action_key 应去条号，条件只保留继承开始后。 |
| 77 | `civil-code-2020-a1123-p0-root-2677` | corrected | high | 第1123条第二句是遗嘱继承或遗赠的办理程序；应继承首句继承开始语境，条件为有遗嘱。 |
| 78 | `civil-code-2020-a1123-p0-root-2678` | corrected | high | 第1123条第三句主体为遗赠扶养协议当事人；其与遗嘱继承是替代分支，应继承 root-2676 而非 root-2677。 |
| 79 | `civil-code-2020-a1124-p0-root-2679` | corrected | high | 第1124条首句放弃继承的意思表示义务主体是继承人；遗产处理前应写入 time_scope。 |
| 80 | `civil-code-2020-a1124-p0-root-2680` | corrected | high | 第1124条“没有表示的，视为接受继承”是默示接受的法律效果，不是 other；条件只保留没有表示。 |
| 81 | `civil-code-2020-a1124-p1-root-2681` | corrected | high | 第1124条第二款首句义务主体是受遗赠人；原条件错误承袭“没有表示的，视为接受继承”，时间范围应为知道受遗赠后六十日内。 |
| 82 | `civil-code-2020-a1124-p1-root-2682` | corrected | high | 第1124条第二款末句是到期不表示导致放弃受遗赠的效果；应继承 root-2681 的六十日表示义务。 |
| 83 | `civil-code-2020-a1125-p0-root-2683` | corrected | high | 第1125条首句是继承权丧失效果，不是 other；条号不应进入动作，列表引导应改为“实施下列行为之一”。 |
| 84 | `civil-code-2020-a1125-p1-一-2684` | corrected | high | 第1125条第（一）项是丧失继承权的适用情形，应继承条首 root-2683，不能只作 other 名词片段。 |
| 85 | `civil-code-2020-a1125-p2-二-2685` | corrected | high | 第1125条第（二）项应直接继承条首效果，不应串接第（一）项；为争夺遗产而杀害其他继承人是条件。 |
| 86 | `civil-code-2020-a1125-p3-三-2686` | corrected | high | 第1125条第（三）项是丧失继承权效果；遗弃被继承人或虐待被继承人情节严重是或然条件。 |
| 87 | `civil-code-2020-a1125-p4-四-2687` | corrected | high | 第1125条第（四）项应继承条首效果；伪造、篡改、隐匿或者销毁遗嘱且情节严重是条件。 |
| 88 | `civil-code-2020-a1125-p5-五-2688` | corrected | high | 第1125条第（五）项应继承条首效果；欺诈、胁迫迫使或妨碍遗嘱行为且情节严重是条件。 |
| 89 | `civil-code-2020-a1125-p6-root-2689` | corrected | high | 第1125条第二款是第三至第五项的恢复例外；应直接依赖条首并保留悔改、宽恕或列名遗嘱三项累积条件。 |
| 90 | `civil-code-2020-a1125-p7-root-2690` | corrected | high | 第1125条第三款是受遗赠权丧失效果；应继承条首行为清单，而不是第二款悔改例外。 |
| 91 | `civil-code-2020-a1126-p0-root-2691` | corrected | high | 第1126条是继承权平等原则，other 可保留；action_key 应去条号，conditions 保持为空。 |
| 92 | `civil-code-2020-a1127-p0-root-2692` | corrected | high | 第1127条条首是继承顺序程序；“下列”只是列表引导，顺序内容由两项定义实例承载。 |
| 93 | `civil-code-2020-a1127-p1-一-2693` | corrected | high | 第1127条第（一）项界定第一顺序继承人范围，作为 definition 比 other 名词片段更准确；应继承条首。 |
| 94 | `civil-code-2020-a1127-p2-二-2694` | corrected | high | 第1127条第（二）项界定第二顺序继承人范围，应直接继承条首而非第（一）项。 |
| 95 | `civil-code-2020-a1127-p3-root-2695` | corrected | high | 第1127条第三款首句是继承顺位法律效果；应补有第一顺序继承人条件并直接继承条首。 |
| 96 | `civil-code-2020-a1127-p3-root-2696` | corrected | high | 第1127条第三款次句是无第一顺序继承人时的替代效果，不应继承 root-2695 的“有第一顺序继承人”分支。 |
| 97 | `civil-code-2020-a1127-p4-root-2697` | corrected | high | 第1127条第四款是“子女”的范围定义；definition 正确，但 conditions 重复全文且 inherited_from 串接顺位规则，应清空。 |
| 98 | `civil-code-2020-a1127-p5-root-2698` | corrected | high | 第1127条第五款是“父母”的独立范围定义；conditions 不应重复全文，也不应继承子女定义。 |
| 99 | `civil-code-2020-a1127-p6-root-2699` | corrected | high | 第1127条末款是“兄弟姐妹”的独立范围定义；conditions 不应重复全文，inherited_from 应清空。 |
| 100 | `civil-code-2020-a1128-p0-root-2700` | corrected | high | 第1128条首款是代位继承法律效果，不是 other；主体为被继承人子女的直系晚辈血亲，条件是子女先于被继承人死亡。 |

## 校验

- 输出 JSONL 共100行，norm_id 与输入切片一一对应，无遗漏、无新增。
- `corrected` 行均含完整 `corrected_template` 与 `corrected_applicability`；`confirmed_correct`/`rejected` 行的修正字段为 null。
- 所有 `corrected_inherited_from` 已清除自引用；被拒实例未被保留实例继承。
- 所有行均含 `official_url`；仅 root-2665 扩展引文以覆盖并入的但书。
