# norm-c244 规范实例复核报告

复核对象：《中华人民共和国渔业法实施细则》第41—42条（2个实例）及《排污许可管理条例》第1—24条（98个实例），共 **100** 个规范实例。

## 一、范围、方法与文本核验

- 逐条读取 `reviews/round2/norm-review/slices-compact/norm-c244.jsonl`，与两份 `data/normalized` 原文、`data/semantic/inventory_v2.json` 对应记录逐项比对。
- 已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。本片不直接涉及劳动合同法或立法法第111条，但存在同型问题：条件/对象被误作主体、动作残缺、整句重复入条件、列表项错误串联、`other` 泛化。
- 100/100 条引文均为对应 normalized 条文的逐字连续子串；本片不需要修正 quote。100条均为 `region=main`、`table={}`，两份文档在 inventory 中 `skipped_fragments` 均为0，不涉及 skipped-fragments 报告的表格/附件恢复问题。
- 官方页面已访问并返回HTTP 200：[排污许可管理条例](https://flk.npc.gov.cn/detail?id=ff808081777d07c50177b8ffc4f43a66)、[渔业法实施细则](https://flk.npc.gov.cn/detail?id=ff808081777d07c50177b8d5366638be)。具体条文以仓库 normalized 文本为准。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 4 |
| corrected | 68 |
| rejected | 28 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 87 |
| medium | 13 |
| low | 0 |

本片确认正确 4 条，修正 68 条，拒绝 28 条。拒绝项均为已并入主干规范条件的列表项或同句重复实例；没有无法判断而留待法律仲裁的实例。

## 三、主要缺陷

### 3.1 主体错标与缺失

- 第2、6、14、17—24条大量“排污单位”被标为“未标明”或“部门”；第14条第2款变更申请义务甚至被倒置为“部门”。
- 第2条第4款、第24条第2款把国务院生态环境主管部门误简化为“国务院”或“企业”；第3条两款监管机关被泛化为“国务院”“政府”。
- 第11条许可条件把“国家”当主体，实际第（二）项特别要求和第（三）（四）项均是排污单位须满足的颁证条件，主干主体应为审批部门。

### 3.2 模态与阶段

- 权限配置、施行/有效期、分类管理、视为受理、异常排放计量等被泛标为 `other`，本报告分别改为 `power`、`effect` 或 `definition`。
- 第9条第（三）项“可以当场更正”是条件从句，真正规范是审批部门“应当允许”，应由 `permission` 改为 `duty`；同句 root-32 应作为重复实例拒绝。
- 申请、受理、审查、决定、执行、异常调查混用 `general`。本片按申请/审查=pre_decision、受理处理=pre_decision、颁证/延续=decision、排放与报告=execution、异常查核=investigation 重建。

### 3.3 动作残片与整句重复入条件

- 条号/项号残留：渔业法实施细则第41、42条，排污许可管理条例第1、3、11、14、17条等。
- 残片：第7条 root-16 以“也”结尾；第9条 root-31“当场更正的错误的”；第13条 root-61“或者限制污染物排放的要求”；第19、21条“少于5年”；第18条 root-79 缺行为对象。
- 整句重复入条件：第1、2、3、5、12、13、16、17、21、24条均存在；本报告改为真实适用前提或清空。

### 3.4 列表项、例外与继承

- 第7条5项、第8条3项、第11条4项及特别要求、第13条11项、第15条3项，共27项是主干规范的条件/内容清单，已并入对应主干 `conditions`，其实例行裁决为 rejected；另有第9条1个同句重复实例，合计拒绝28条。
- 第12条重点管理30日期限遗漏现场核查45日替代期限，已写入 root-50 的 exceptions；root-51 保留45日规则并继承 root-50。
- 第24条把“填报排污登记表”和“不需要申请取得排污许可证”混为同一 duty；已把后者移入 exceptions。
- 清除第7条 root-16 自引用、第19条 root-83/84 自引用及错误保存期限继承；第18条 root-80 改继承 root-78；第22条 root-93 改继承执行报告主干 root-91。

## 四、需工程修复清单

### P0：规范身份与主体

1. 主体解析应优先识别“排污单位”“审批部门”“国务院生态环境主管部门”“设区的市级以上地方人民政府生态环境主管部门”等法定定义/角色，不能把监管对象、法规文本或泛称“部门/政府/国家”当作主体。
2. `effect` 与 `power` 规则应覆盖施行日期、许可证有效期、分类管理、视为受理、监管依据、异常排放计量及名录制定公布权限，不能一律落 `other`。
3. 第9条 root-31/32 同句双实例应去重：保留审批部门“应当允许当场更正”的 duty，拒绝重复残片。

### P1：动作、条件与阶段

4. action_key 去条号/项号、去尾部“也”、去纯状语；补足申请、提交、记载、更正、保存、公开等行为的对象。
5. 列表先重建为 chapeau + 结构化条件。第7、8、11、13、15条不应把每个列表项生成独立规范，更不应在相邻项之间串联 inherited_from。
6. 条件字段不得保存“下列”“有下列情形之一”占位、主体短语或整句规范；第12条30日规则应保留现场核查45日替代期限，第24条应保留免申请许可证例外。
7. 阶段应按申请/受理/审查/决定/执行/调查分别映射；尤其避免许可条件、申请方式、平台办理、延续审查长期停留 `general`。

### P2：拆分建议

8. 第10条 root-39 应拆为“可以组织技术评估”（permission）与“承担相应费用”（duty）。
9. 第12条 root-49/52 可各拆为“符合条件颁证”和“不符合条件不予许可并书面说明理由”；第14条 root-69 可拆为“延续”和“不予延续并说明理由”。当前 JSONL 保留复合 duty 主干，未擅自增加第101行。

## 五、需仲裁清单

本片没有 `needs_legal_review`。文本读取均有高置信度；13条因 effect/power/definition 粒度或复合主体建模口径标为 medium，以下争点不影响其条文含义：

| # | 争点 | 本报告处理 | 备选 |
|---|---|---|---|
| 1 | 第2条分类管理主干与两项类别是 effect+definition 还是合并为一条分类规则 | 主干 effect，两项 definition 并继承主干 | 全部合并为一条带两类对象的 definition |
| 2 | 第7/8/11/13/15条列表项是否必须独立成规范 | 并入主干 conditions，列表项行 rejected | 保留子项为 structured sub-items，不赋予独立 norm_id |
| 3 | 第2条第4款“由国务院生态环境主管部门拟订并报国务院批准后公布”是 power 还是 procedure | power，主体保留两机关 | procedure，按拟订/报批/公布拆步骤 |
| 4 | 第10条技术评估费用承担是否必须同条拆分 | 本行保留 permission 主干，报告要求工程另立 duty | 在数据模型中允许一个实例带附属 duty |
| 5 | 第22条第3款“可以作为依据”的 actor_role | 生态环境主管部门（统计、考核、清单编制主体） | 未标明，仅建模 evidentiary effect |

## 六、已确认正确清单

| 实例 | 理由 |
|---|---|
| `9-p1-一-29` | 第（一）项为审批部门在依法无需许可时即时告知的义务；duty/部门/pre_decision、动作、条件及引文均正确，项号不改变条件语义。 |
| `9-p2-二-30` | 第（二）项为审批部门对无权受理申请即时作出不予受理决定并告知的义务；模态、角色、动作、条件、阶段及引文均正确。 |
| `10-p2-root-40` | 技术机构对其技术评估意见负责是一般性持续义务；duty/机构、动作、空条件及引文均正确。 |
| `10-p2-root-41` | 技术机构不得向排污单位收取任何费用是明确禁止；prohibition/机构、动作、空条件及引文均正确。 |

## 七、拒绝清单

| 实例 | 裁决依据 |
|---|---|
| `7-p2-一-19` | 本项仅列明排污许可证申请表应包含的第1项内容，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a7-p1-root-18 的 conditions；不是独立义务、权限或法律效果，拒绝为独立实例。 |
| `7-p3-二-20` | 本项仅列明排污许可证申请表应包含的第2项内容，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a7-p1-root-18 的 conditions；不是独立义务、权限或法律效果，拒绝为独立实例。 |
| `7-p4-三-21` | 本项仅列明排污许可证申请表应包含的第3项内容，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a7-p1-root-18 的 conditions；不是独立义务、权限或法律效果，拒绝为独立实例。 |
| `7-p5-四-22` | 本项仅列明排污许可证申请表应包含的第4项内容，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a7-p1-root-18 的 conditions；不是独立义务、权限或法律效果，拒绝为独立实例。 |
| `7-p6-五-23` | 本项仅列明排污许可证申请表应包含的第5项内容，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a7-p1-root-18 的 conditions；不是独立义务、权限或法律效果，拒绝为独立实例。 |
| `8-p1-一-25` | 本项是第八条附加材料义务的第1种情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a8-p0-root-24 的 conditions；不是独立规范，拒绝为独立实例。 |
| `8-p2-二-26` | 本项是第八条附加材料义务的第2种情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a8-p0-root-24 的 conditions；不是独立规范，拒绝为独立实例。 |
| `8-p3-三-27` | 本项是第八条附加材料义务的第3种情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a8-p0-root-24 的 conditions；不是独立规范，拒绝为独立实例。 |
| `9-p3-三-32` | 本实例与 a9-p3-三-31 同句重复；“排污单位当场更正”是审批部门应当允许的结果，已并入 root-31 的完整 duty，拒绝重复实例。 |
| `11-p1-一-43` | 第（一）项仅规定颁证条件，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a11-p0-root-42 的 conditions；不是独立义务或权限，拒绝为独立实例。 |
| `11-p2-二-44` | 第（二）项仅规定颁证条件，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a11-p0-root-42 的 conditions；不是独立义务或权限，拒绝为独立实例。 |
| `11-p2-二-45` | 第（二）项中的特别要求仅规定颁证条件，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a11-p0-root-42 的 conditions；不是独立义务或权限，拒绝为独立实例。 |
| `11-p3-三-46` | 第（三）项仅规定颁证条件，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a11-p0-root-42 的 conditions；不是独立义务或权限，拒绝为独立实例。 |
| `11-p4-四-47` | 第（四）项仅规定颁证条件，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a11-p0-root-42 的 conditions；不是独立义务或权限，拒绝为独立实例。 |
| `13-p1-一-55` | 本项仅列许可证应记载的第1项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `13-p2-二-56` | 本项仅列许可证应记载的第2项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `13-p3-三-57` | 本项仅列许可证应记载的第3项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `13-p4-四-58` | 本项仅列许可证应记载的第4项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `13-p5-五-59` | 本项仅列许可证应记载的第5项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `13-p6-六-60` | 本项仅列许可证应记载的第6项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `13-p7-七-61` | 本项仅列许可证应记载的第7项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `13-p8-八-62` | 本项仅列许可证应记载的第8项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `13-p9-九-63` | 本项仅列许可证应记载的第9项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `13-p10-十-64` | 本项仅列许可证应记载的第10项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `13-p11-十一-65` | 本项仅列许可证应记载的第11项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| `15-p1-一-72` | 本项是重新申请义务的第1种择一情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a15-p0-root-71 的条件；不是独立规范，拒绝为独立实例。 |
| `15-p2-二-73` | 本项是重新申请义务的第2种择一情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a15-p0-root-71 的条件；不是独立规范，拒绝为独立实例。 |
| `15-p3-三-74` | 本项是重新申请义务的第3种择一情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a15-p0-root-71 的条件；不是独立规范，拒绝为独立实例。 |

## 八、逐条裁决索引

| # | norm_id 短形式 | verdict | confidence | 依据摘要 |
|---:|---|---|---|---|
| 1 | `41-p0-root-110` | corrected | high | 第四十一条把本实施细则的解释权配置给农牧渔业部，属于规范权限；原 actor_role“未标明”错误，action_key 残留条号。 |
| 2 | `42-p0-root-111` | corrected | high | 第四十二条是施行日期法律效果，不是一般性 other；action_key 残留条号，time_scope 应记录“发布之日起”。 |
| 3 | `1-p0-root-1` | corrected | high | 第一条是立法目的条款，制定主体为国务院；“企业”是排污行为规范对象而非立法主体，目的全文不应重复写入 conditions，action_key 不应含条号。 |
| 4 | `2-p0-root-2` | corrected | high | 义务主体是第二条定义的“排污单位”，不是泛称经营者；“依照法律规定实行排污许可管理”是适用限制，阶段应为申请/决定前。 |
| 5 | `2-p0-root-3` | corrected | high | 禁止主体承接本款“排污单位”；条件应去掉语气助词“的”。无证排放属于持有许可后的执行/排放阶段，而非一般阶段。 |
| 6 | `2-p1-root-4` | corrected | medium | 本款设立排污许可分类管理法律效果，原 other 过于宽泛；“排污单位”是分类对象而非行为主体，原经营者主体错误，整句不应重复作为条件。 |
| 7 | `2-p2-一-5` | corrected | medium | 本项定义重点管理类别的适用对象，不是独立义务；去掉序号，把分类标准写入 conditions，并继承分类管理主干。 |
| 8 | `2-p3-二-6` | corrected | medium | 本项定义简化管理类别的适用对象；去掉序号，把“都较小”的合并标准写入 conditions，并继承分类管理主干。 |
| 9 | `2-p4-root-7` | corrected | medium | 本条配置拟订、报批、公布权限，原 other 不当；主体漏掉国务院生态环境主管部门，且“国务院”仅承担批准环节，整句不应重复作为条件。 |
| 10 | `2-p4-root-8` | corrected | high | 征求意见义务承接上一句的国务院生态环境主管部门，不是国务院本身；应继承前句主体和程序上下文。 |
| 11 | `3-p0-root-9` | corrected | high | 第三条配置全国排污许可统一监管权限，原 other 不当；主体应为国务院生态环境主管部门，action_key 不应含条号，整句不应作为条件。 |
| 12 | `3-p1-root-10` | corrected | high | 本款配置地方监管权限，原 other 不当；主体是设区的市级以上地方人民政府生态环境主管部门，不能仅泛标政府，整句不应作为条件。 |
| 13 | `4-p0-root-11` | corrected | high | 义务主体明确为国务院生态环境主管部门，原“国务院”过泛；动作本身完整，无需增加条件。 |
| 14 | `4-p1-root-12` | corrected | medium | 本款约束平台办理事项，审查决定主体为审批部门，信息公开还涉及排污单位；原主体仅标国务院错误，action_key 缺办理事项。 |
| 15 | `5-p0-root-13` | corrected | high | 义务主体与动作均正确；原 conditions 仅重复主语，应删除，主体已完整保留在 actor_role。 |
| 16 | `6-p0-root-14` | corrected | high | 第六条明确义务主体为排污单位，原“未标明”错误；删除定义性插入语“以下称审批部门”，申请阶段应为 pre_decision。 |
| 17 | `6-p1-root-15` | corrected | high | 主体是排污单位，原“未标明”错误；多个场所分别申请属于决定前申请义务，继承第六条审批部门定义合理。 |
| 18 | `7-p0-root-16` | corrected | high | 申请主体是排污单位；原 action_key 以“也”结尾形成残片，且 inherited_from 自引用，应清除自引用。 |
| 19 | `7-p0-root-17` | corrected | high | 信函提交是与平台提交并列的申请方式，主体为排污单位；原 action_key 缺提交对象，且并非继承 root-16 的条件规则。 |
| 20 | `7-p1-root-18` | corrected | high | 本款是申请表内容义务，主体为排污单位；原“包括下列事项”缺对象且 conditions 仅为“下列”。已将第（一）至（五）项完整并入 conditions，后续五项不再独立成规范。 |
| 21 | `7-p2-一-19` | rejected | high | 本项仅列明排污许可证申请表应包含的第1项内容，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a7-p1-root-18 的 conditions；不是独立义务、权限或法律效果，拒绝为独立实例。 |
| 22 | `7-p3-二-20` | rejected | high | 本项仅列明排污许可证申请表应包含的第2项内容，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a7-p1-root-18 的 conditions；不是独立义务、权限或法律效果，拒绝为独立实例。 |
| 23 | `7-p4-三-21` | rejected | high | 本项仅列明排污许可证申请表应包含的第3项内容，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a7-p1-root-18 的 conditions；不是独立义务、权限或法律效果，拒绝为独立实例。 |
| 24 | `7-p5-四-22` | rejected | high | 本项仅列明排污许可证申请表应包含的第4项内容，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a7-p1-root-18 的 conditions；不是独立义务、权限或法律效果，拒绝为独立实例。 |
| 25 | `7-p6-五-23` | rejected | high | 本项仅列明排污许可证申请表应包含的第5项内容，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a7-p1-root-18 的 conditions；不是独立义务、权限或法律效果，拒绝为独立实例。 |
| 26 | `8-p0-root-24` | corrected | high | 本款规定申请前附加材料义务，主体为排污单位；原 conditions 仅为“有下列情形之一”。三项特殊情形已完整并入 conditions。 |
| 27 | `8-p1-一-25` | rejected | high | 本项是第八条附加材料义务的第1种情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a8-p0-root-24 的 conditions；不是独立规范，拒绝为独立实例。 |
| 28 | `8-p2-二-26` | rejected | high | 本项是第八条附加材料义务的第2种情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a8-p0-root-24 的 conditions；不是独立规范，拒绝为独立实例。 |
| 29 | `8-p3-三-27` | rejected | high | 本项是第八条附加材料义务的第3种情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a8-p0-root-24 的 conditions；不是独立规范，拒绝为独立实例。 |
| 30 | `9-p0-root-28` | corrected | high | 本款是受理阶段处理义务，主体为审批部门；原 stage=general 不妥，conditions 的“下列”应落实为收到申请这一前提。 |
| 31 | `9-p1-一-29` | confirmed_correct | high | 第（一）项为审批部门在依法无需许可时即时告知的义务；duty/部门/pre_decision、动作、条件及引文均正确，项号不改变条件语义。 |
| 32 | `9-p2-二-30` | confirmed_correct | high | 第（二）项为审批部门对无权受理申请即时作出不予受理决定并告知的义务；模态、角色、动作、条件、阶段及引文均正确。 |
| 33 | `9-p3-三-31` | corrected | high | “可以当场更正”是错误可更正这一条件中的谓语，真正的规范是审批部门“应当允许”；原 permission 和残片 action_key 均错误。root-32 为同句重复，应拒绝。 |
| 34 | `9-p3-三-32` | rejected | high | 本实例与 a9-p3-三-31 同句重复；“排污单位当场更正”是审批部门应当允许的结果，已并入 root-31 的完整 duty，拒绝重复实例。 |
| 35 | `9-p4-四-33` | corrected | high | 义务主体、动作和条件正确；原 time_scope 仅记“3日”，遗漏“当场”这一可选时限，且 action_key 不应混入时限。 |
| 36 | `9-p4-四-34` | corrected | medium | 本句是逾期不告知导致视为受理的法律效果，原 other 不当；条件不应重复整句，并应继承第（四）项的补正告知义务。 |
| 37 | `9-p5-五-35` | corrected | high | 原 action_key“受理”缺对象；条件应拆清职权范围和材料/补正两项并列要求，阶段 pre_decision 正确。 |
| 38 | `9-p6-root-36` | corrected | high | 本款适用于受理或不予受理两种决定，原条件却仅继承第（五）项“应当受理”，错误缩小作用域；应改为已作出任一决定。 |
| 39 | `10-p0-root-37` | corrected | high | 材料审查是作出许可决定前的程序义务，原 stage=general 应为 pre_decision；主体和动作正确。 |
| 40 | `10-p0-root-38` | corrected | high | 现场核查是审批部门可选择的决定前核查权限，原 stage=general 应为 pre_decision；模态、主体和动作正确。 |
| 41 | `10-p1-root-39` | corrected | medium | “可以组织技术评估”是决定前权限；原 action_key 把“并承担相应费用”并入同一 permission。费用承担是行权后的独立 duty，工程上应拆分，本行先保留完整权限主干。 |
| 42 | `10-p2-root-40` | confirmed_correct | high | 技术机构对其技术评估意见负责是一般性持续义务；duty/机构、动作、空条件及引文均正确。 |
| 43 | `10-p2-root-41` | confirmed_correct | high | 技术机构不得向排污单位收取任何费用是明确禁止；prohibition/机构、动作、空条件及引文均正确。 |
| 44 | `11-p0-root-42` | corrected | high | 本款是符合法定条件时颁证义务，主体为审批部门，阶段为 decision；原 other/未标明及“下列”占位均错误。第（一）至（四）项及其中特别要求已完整并入 conditions。 |
| 45 | `11-p1-一-43` | rejected | high | 第（一）项仅规定颁证条件，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a11-p0-root-42 的 conditions；不是独立义务或权限，拒绝为独立实例。 |
| 46 | `11-p2-二-44` | rejected | high | 第（二）项仅规定颁证条件，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a11-p0-root-42 的 conditions；不是独立义务或权限，拒绝为独立实例。 |
| 47 | `11-p2-二-45` | rejected | high | 第（二）项中的特别要求仅规定颁证条件，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a11-p0-root-42 的 conditions；不是独立义务或权限，拒绝为独立实例。 |
| 48 | `11-p3-三-46` | rejected | high | 第（三）项仅规定颁证条件，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a11-p0-root-42 的 conditions；不是独立义务或权限，拒绝为独立实例。 |
| 49 | `11-p4-四-47` | rejected | high | 第（四）项仅规定颁证条件，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a11-p0-root-42 的 conditions；不是独立义务或权限，拒绝为独立实例。 |
| 50 | `12-p0-root-48` | corrected | high | 动作和时限正确；原 conditions 混入主体“审批部门”，且未明确申请已受理。time_scope 应保留完整起算点。 |
| 51 | `12-p0-root-49` | corrected | medium | 本句延续“应当……作出审批决定”的义务，原 other 不当；条件不应重复整句，应继承简化管理申请主干。工程上可进一步拆分颁证与不予许可两项 duty。 |
| 52 | `12-p1-root-50` | corrected | high | 30日决定期限适用于重点管理申请，但现场核查时转为45日；原 exceptions 为空，遗漏替代期限。条件还应去掉混入的主体。 |
| 53 | `12-p1-root-51` | corrected | high | 45日期限以重点管理申请且需要现场核查为前提；原条件过简，且未继承同款重点管理申请上下文。 |
| 54 | `12-p1-root-52` | corrected | medium | 本句与简化管理段的同型义务分别适用重点管理，不能合并为同一模板；原 other 和整句条件错误，应继承重点管理申请主干。 |
| 55 | `12-p2-root-53` | corrected | high | 编号生成以符合条件并颁证为前提；原条件误用“对符合条件颁发……对不符合条件不予许可”整句，应删除。 |
| 56 | `13-p0-root-54` | corrected | high | 本款是发证机关制作许可证时的记载义务，主体为审批部门，阶段为 decision；原“记载下列信息”缺对象且 conditions 仅为“下列”。十一项内容已完整并入。 |
| 57 | `13-p1-一-55` | rejected | high | 本项仅列许可证应记载的第1项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 58 | `13-p2-二-56` | rejected | high | 本项仅列许可证应记载的第2项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 59 | `13-p3-三-57` | rejected | high | 本项仅列许可证应记载的第3项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 60 | `13-p4-四-58` | rejected | high | 本项仅列许可证应记载的第4项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 61 | `13-p5-五-59` | rejected | high | 本项仅列许可证应记载的第5项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 62 | `13-p6-六-60` | rejected | high | 本项仅列许可证应记载的第6项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 63 | `13-p7-七-61` | rejected | high | 本项仅列许可证应记载的第7项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 64 | `13-p8-八-62` | rejected | high | 本项仅列许可证应记载的第8项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 65 | `13-p9-九-63` | rejected | high | 本项仅列许可证应记载的第9项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 66 | `13-p10-十-64` | rejected | high | 本项仅列许可证应记载的第10项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 67 | `13-p11-十一-65` | rejected | high | 本项仅列许可证应记载的第11项信息，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a13-p0-root-54 的 conditions；其中“禁止或者限制”等只是记载内容，不是本条独立禁令，拒绝为独立实例。 |
| 68 | `14-p0-root-66` | corrected | high | 本款规定许可证有效期法律效果，原 other 不当；action_key 残留条号，time_scope=5年正确。 |
| 69 | `14-p1-root-67` | corrected | high | 义务主体是排污单位，原“未标明”错误；动作应明确为延续申请，阶段为 pre_decision，60日前起算点应完整保留。 |
| 70 | `14-p1-root-68` | corrected | high | 延续审查是决定前程序，原 stage=general 不妥；条件应明确延续申请已受理，并继承排污单位延续申请主干。 |
| 71 | `14-p1-root-69` | corrected | high | 本句延续审查后的处理义务，原 other 不当；条件不应重复整句，阶段应为 decision，并继承延续审查主干。工程上可拆分延续与不予延续。 |
| 72 | `14-p2-root-70` | corrected | high | 申请变更义务主体是排污单位，原 actor_role=部门错误；阶段应为 pre_decision，30日起算点正确。 |
| 73 | `15-p0-root-71` | corrected | high | 主体是排污单位，原“未标明”错误；原条件仅为“有下列情形之一”。三种择一情形已合并为一个完整条件，阶段为 pre_decision。 |
| 74 | `15-p1-一-72` | rejected | high | 本项是重新申请义务的第1种择一情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a15-p0-root-71 的条件；不是独立规范，拒绝为独立实例。 |
| 75 | `15-p2-二-73` | rejected | high | 本项是重新申请义务的第2种择一情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a15-p0-root-71 的条件；不是独立规范，拒绝为独立实例。 |
| 76 | `15-p3-三-74` | rejected | high | 本项是重新申请义务的第3种择一情形，已并入 external-audit-ff808081777d07c50177b8ffc4f43a66-a15-p0-root-71 的条件；不是独立规范，拒绝为独立实例。 |
| 77 | `16-p0-root-75` | corrected | high | 许可变更属于决定阶段权限，原 stage=general 不妥；条件应去掉混入的主体“审批部门”，保留标准/总量控制变化和需要变更两项前提。 |
| 78 | `17-p0-root-76` | corrected | medium | 本款确立排污许可证在监管中的证据/依据地位，原 other 不当；action_key 残留条号，整句不应重复作为条件。 |
| 79 | `17-p1-root-77` | corrected | high | 义务主体是排污单位，原“未标明”错误；前款“监管依据”不是本款适用条件，阶段应为 execution，错误继承应清除。 |
| 80 | `18-p0-root-78` | corrected | high | 义务主体明确为排污单位，原“未标明”错误；排放口建设与标志牌设置属于执行/运营阶段。 |
| 81 | `18-p1-root-79` | corrected | high | 原 action_key 缺行为对象；义务主体是排污单位，阶段为 execution。本款独立规定相符义务，无需继承上一款。 |
| 82 | `18-p2-root-80` | corrected | high | 主体是排污单位，原“未标明”错误；本款是建设场景下对第一款的具体化，应继承 root-78 而非无直接条件的 root-79。 |
| 83 | `19-p0-root-81` | corrected | high | 义务主体明确为排污单位，原“未标明”错误；自行监测与记录保存属于执行阶段。 |
| 84 | `19-p0-root-82` | corrected | high | 原 action_key“少于5年”是残缺状语；完整禁止行为是保存期限短于5年，主体为排污单位，time_scope 应体现“不少于5年”。 |
| 85 | `19-p1-root-83` | corrected | high | 主体是排污单位，原“未标明”错误；原 inherited_from 同时包含前款保存义务和自身，属错误继承/自引用，应清除。 |
| 86 | `19-p1-root-84` | corrected | high | 禁止主体是排污单位，原“未标明”错误；动作应补“自行监测数据”对象，并仅继承同句 root-83，而非保存期限规则。 |
| 87 | `20-p0-root-85` | corrected | high | 义务主体是实行重点管理的排污单位，原“未标明”错误；安装、使用、维护和联网属于执行阶段。 |
| 88 | `20-p1-root-86` | corrected | high | 义务主体是排污单位，原“未标明”错误；异常报告、检查、修复属于 investigation，条件和动作正确。 |
| 89 | `21-p0-root-87` | corrected | high | 义务主体明确为排污单位，原“未标明”错误；台账建立与记录属于执行阶段。 |
| 90 | `21-p0-root-88` | corrected | high | 原 action_key“少于5年”残缺；完整禁止行为是保存期限短于5年，主体为排污单位，time_scope 应体现最低年限。 |
| 91 | `21-p1-root-89` | corrected | high | 主体是排污单位，原“未标明”错误；异常处置属于 investigation。本款是新的异常情形义务，不应继承上一款保存期限规则。 |
| 92 | `21-p1-root-90` | corrected | medium | 本句规定异常排放计入排放量的法律效果，原 other 不当；条件不应重复整句，主体为受计量规则影响的排污单位。 |
| 93 | `22-p0-root-91` | corrected | high | 义务主体明确为排污单位，原“未标明”错误；执行报告提交与如实报告属于 execution，动作完整。 |
| 94 | `22-p1-root-92` | corrected | high | 主体是排污单位，原“未标明”错误；条件应删除混入的主体，仅保留有效期内停产这一触发情形。 |
| 95 | `22-p2-root-93` | corrected | medium | “可以作为依据”授予统计、考核和清单编制主体使用报告数据的权限，不是排污单位权限；原主体缺失，且应继承执行报告主干而非停产报告特殊规则。 |
| 96 | `23-p0-root-94` | corrected | high | 义务主体明确为排污单位，原“未标明”错误；环境信息公开属于 execution。 |
| 97 | `23-p1-root-95` | corrected | high | 本款规定公开信息的最低内容，主体为排污单位，原“未标明”错误；action_key 应补“污染物排放信息”这一包含对象。 |
| 98 | `23-p1-root-96` | corrected | high | 主体为排污单位，原“未标明”错误；条件应删除“其中……还”残片，保留水污染物排入市政排水管网这一特殊情形。 |
| 99 | `24-p0-root-97` | corrected | high | 本句包含登记义务和免申请许可证两部分，原 action_key 把二者混为一条 duty；应仅以“填报排污登记表”为动作，把“不需要申请取得排污许可证”放入 exceptions。 |
| 100 | `24-p1-root-98` | corrected | medium | 本款配置名录制定公布权限，主体是国务院生态环境主管部门，不是企业；原 procedure/企业错误，整句不应重复作为条件。 |

## 九、限制

- 本轮只复核分配的100个实例，不推断两部法律其他条文或全库缺陷发生率。
- 所有修正以 `norm-c244.jsonl` 的 `corrected_template` / `corrected_applicability` / `corrected_inherited_from` 为准；confirmed_correct 与 rejected 的修正字段均为 null。
- 未修改 inventory、黄金集、源码或 Lean 文件。
