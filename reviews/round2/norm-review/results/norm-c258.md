# norm-c258 规范实例复核报告

## 1. 范围与方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c258.jsonl`，共 **100** 个规范实例，norm_id 唯一。
- 对应文档：`data/normalized/external-audit-ff8081819ff541ea01a0ae8ea0603d55.json`（《消耗臭氧层物质管理条例》），并逐条对照 `data/semantic/inventory_v2.json`。
- 专家材料：`reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。前者用于校验实际主体、动作完整性、触发条件和责任粒度；后者用于校验附件/表格隔离风险。
- 官方法源：[国家法律法规数据库](https://flk.npc.gov.cn/detail?id=ff8081819ff541ea01a0ae8ea0603d55)。

## 2. 总体结论

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 92 |
| rejected | 6 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度分布：high=94，medium=6，low=0。

### 关键发现

1. **主体错误较普遍**：`国务院`、`部门`、`人员`、`未标明` 等泛化或错标被改为条文中的实际法定主体；第29条责任主体改为直接负责的主管人员和其他直接责任人员。
2. **模态错误**：监管职责、备案义务、许可证载明内容、通知义务、监督检查措施及第31条基本档处罚等存在 duty/other/procedure/right/penalty 混用。
3. **动作残片与条件缺失**：第6条‘限制或者’截断、第27条动作尾部混入下一主体、第29条仅以‘下列’为条件等问题已更正。
4. **合并/拒绝**：第6条 root-16 并入 root-17；第29条 root-99 至 root-103 并入 root-97/root-98 的条件，共拒绝 **6** 个不能独立成例的碎片。
5. **例外与继承**：第3条定义排除、第10/11/16/18/23条例外已进入 exceptions；‘前款’‘上述’及同句承接关系改为指向真实 antecedent，清除 root-50 自继承等错误。
6. **引文**：100/100 原 quote 均为对应 normalized 条文的精确子串，无 span mismatch；本切片无需 corrected_quote。第31条情节加重档已由库存 root-106 单独成例，未并入 root-105。
7. **表格/附件**：本文件在 inventory 中 `skipped_fragments=0`，100 个实例均为 `region=main`、`table={}`；不存在 skipped-fragments 报告所述附件/表格误隔离问题。

### 版本元数据提示

normalized 头部记载 `published=2026-08-08`、`effective=2026-08-15`，而第42条原文为‘本条例自2010年6月1日起施行’。该差异属于文档版本元数据问题，不改变本切片规范语义判定，但发布前应与官方法源核对。

## 3. 逐条覆盖索引

下表 norm_id 省略共同前缀 `external-audit-ff8081819ff541ea01a0ae8ea0603d55-`；完整字段见 `results/norm-c258.jsonl`。

| # | norm_id 后缀 | 条 | verdict | confidence | 核心证据/处理 |
|---:|---|---:|---|---|---|
| 1 | `a3-p1-root-6` | 3 | corrected | high | 定义中的排除性‘不包括’应进入 exceptions；‘前款’指向第三条第一款适用范围，而不是前一句‘生产’定义，故 inherited_from 应由 root-5 改为 root-4。 |
| 2 | `a4-p0-root-7` | 4 | confirmed_correct | medium | 第四条第一款以‘管理工作’为条件并使用‘应当’，未明确具体管理机关；保留 actor_role=未标明 是保守且可接受的，条件与阶段无需更正。 |
| 3 | `a4-p1-root-8` | 4 | corrected | high | ‘统一负责’是法定监管职责，应标为 duty；actor_role 应为国务院生态环境主管部门，不能泛化为国务院。 |
| 4 | `a4-p2-root-9` | 4 | corrected | high | 该款配置有关部门的监管职责，不是程序；actor_role 应保留国务院商务主管部门、海关总署等有关部门。 |
| 5 | `a4-p3-root-10` | 4 | corrected | high | 该款配置地方监管职责，不是程序；actor_role 应具体到地方人民政府生态环境主管部门和商务等有关部门。 |
| 6 | `a5-p0-root-11` | 5 | corrected | high | 淘汰对象范围应作为条件，不能把整句复述为唯一条件；其他字段可保留。 |
| 7 | `a5-p1-root-12` | 5 | corrected | high | 禁止性规范并未以国家为行为主体；‘前款’要求继承 root-11 的用途范围。 |
| 8 | `a5-p2-root-13` | 5 | corrected | high | 这是拟订、报批并实施国家方案的行政程序，不是一般 other；国务院是批准机关，主行为主体为国务院生态环境主管部门会同国务院有关部门。 |
| 9 | `a6-p0-root-14` | 6 | corrected | high | 原动作在‘限制或者’处截断；本实例是确定并公布项目类别的规制程序，不是直接禁止，主体也不能泛化为国务院。 |
| 10 | `a6-p0-root-15` | 6 | corrected | high | 原动作只剩名录残片；应完整表达‘制定并公布……名录’，modal 为 procedure，主体为国务院生态环境主管部门会同国务院有关部门。 |
| 11 | `a6-p1-root-16` | 6 | rejected | high | 本实例仅截取‘因特殊用途确需……’的触发条件，与 root-17 的批准规范共同构成同一例外规则；应合并入 root-17 的 conditions，拒绝独立成例。 |
| 12 | `a6-p1-root-17` | 6 | corrected | high | 这是特殊用途例外许可，不是禁止；动作应从‘批准’起完整表达，主体为国务院生态环境主管部门会同国务院有关部门，并保留蒙特利尔议定书条件。 |
| 13 | `a7-p0-root-18` | 7 | corrected | high | 应把总量控制和配额管理覆盖的活动范围列为条件，而不是复述整句。 |
| 14 | `a7-p0-root-19` | 7 | corrected | high | 确定并公告年度配额总量是行政程序；actor_role 应为国务院生态环境主管部门，国务院有关部门是协商对象。 |
| 15 | `a8-p0-root-20` | 8 | corrected | high | 鼓励支持的对象范围应进入条件，整句复述不是有效条件。 |
| 16 | `a8-p1-root-21` | 8 | corrected | high | 名录制定、调整和公布属于行政程序；主体应具体为国务院生态环境主管部门会同国务院有关部门。 |
| 17 | `a8-p2-root-22` | 8 | corrected | medium | 原实例把合规义务和优惠待遇揉成一个动作，且主体错标为国务院；应以‘符合国家产业政策’为义务，将享受优惠政策移入 consequence。 |
| 18 | `a8-p2-root-23` | 8 | corrected | medium | 个人是奖励对象而非奖励行为主体；原文未明确奖励机关，actor_role 应为未标明，并保留突出成绩与国家规定条件。 |
| 19 | `a9-p0-root-24` | 9 | corrected | high | 举报权主体是任何单位和个人，不能仅标为个人；条件应聚焦违反本条例规定的行为。 |
| 20 | `a9-p0-root-25` | 9 | corrected | high | 义务主体是接到举报的部门；‘接到举报’是启动调查处理和保密义务的条件。 |
| 21 | `a9-p0-root-26` | 9 | corrected | medium | 奖励以调查属实为条件，并承接接到举报部门的调查处理；actor_role 不宜泛化为部门。 |
| 22 | `a10-p0-root-27` | 10 | corrected | high | 义务主体在原文中明确，应标为消耗臭氧层物质的生产、使用单位，不能未标明。 |
| 23 | `a10-p0-root-28` | 10 | corrected | high | 这是配额许可义务的例外框架；主体为使用单位，条件应为‘有下列情形之一’，并保留 exception 优先级。 |
| 24 | `a10-p1-一-29` | 10 | corrected | high | 本项不是目的规范，而是维修单位免办使用配额许可证的例外；应继承 root-28，不能标为 purpose。 |
| 25 | `a10-p2-二-30` | 10 | corrected | high | 本项是实验室少量实验分析的免证例外；应继承 root-28，而不是上一列表项 root-29。 |
| 26 | `a10-p3-三-31` | 10 | corrected | high | 本项是海关检疫免证例外；应继承 root-28，而不是上一列表项 root-30。 |
| 27 | `a10-p4-四-32` | 10 | corrected | high | 本项是授权主管部门规定其他免证情形；主体为国务院生态环境主管部门，并应继承 root-28 的例外框架。 |
| 28 | `a11-p0-root-33` | 11 | corrected | high | 义务主体是生产、使用单位，不是行政法规；应保留‘除具备法律、行政法规规定的条件外’这一前提。 |
| 29 | `a11-p1-一-34` | 11 | corrected | high | 本项是配额许可条件义务，不是 other；主体应继承 root-33 的生产、使用单位。 |
| 30 | `a11-p2-二-35` | 11 | corrected | high | 本项是配额许可条件义务；‘人员’只是条件组成，不是规范主体，应继承 root-33。 |
| 31 | `a11-p3-三-36` | 11 | corrected | high | 本项是配额许可条件义务；主体不是人员，应继承 root-33。 |
| 32 | `a11-p4-四-37` | 11 | corrected | high | 本项是配额许可条件义务；主体不是人员，应继承 root-33。 |
| 33 | `a11-p5-root-38` | 11 | corrected | high | 这是对第（一）项业绩条件的例外，不是程序；应继承被排除的 root-34，并标出 exception。 |
| 34 | `a12-p0-root-39` | 12 | corrected | high | 义务主体应明确为生产、使用单位；time_scope 应完整保留每年10月31日前和下一年度。 |
| 35 | `a12-p1-root-40` | 12 | corrected | high | 这是配额审查、核准、发证、公告和抄送职责；主体为国务院生态环境主管部门，阶段应为 decision，时间应完整保留。 |
| 36 | `a12-p1-root-41` | 12 | corrected | high | 不符合条件时的通知说明义务应标为 duty；主体为国务院生态环境主管部门，并继承 root-40 的审查语境。 |
| 37 | `a13-p0-root-42` | 13 | corrected | medium | 许可证载明内容的义务主体是发证机关，结合第十二条应为国务院生态环境主管部门；不能未标明。 |
| 38 | `a13-p1-一-43` | 13 | corrected | high | 本项是许可证内容义务，不是 other；应继承 root-42 的发证机关和载明义务。 |
| 39 | `a13-p2-二-44` | 13 | corrected | high | 本项是许可证内容义务；应继承 root-42，而不是上一列表项 root-43。 |
| 40 | `a13-p3-三-45` | 13 | corrected | high | 本项是许可证内容义务；‘有效期限’不是本实例的确定 time_scope，应继承 root-42。 |
| 41 | `a13-p4-四-46` | 13 | corrected | high | 本项是许可证内容义务；应继承 root-42，而不是上一列表项 root-45。 |
| 42 | `a14-p0-root-47` | 14 | corrected | high | 义务主体是生产、使用单位；‘需要调整其配额’是触发条件。 |
| 43 | `a14-p1-root-48` | 14 | corrected | high | 主体应为国务院生态环境主管部门；审查/调整阶段为 decision，并保留受理申请、法定依据和20个工作日条件。 |
| 44 | `a14-p1-root-49` | 14 | corrected | high | 不符合条件时的通知说明义务应标为 duty，并继承 root-48 的变更审查语境。 |
| 45 | `a15-p0-root-50` | 15 | corrected | high | 禁止主体是生产单位；原 inherited_from 指向自身，应清除。 |
| 46 | `a15-p0-root-51` | 15 | corrected | high | 禁止主体是生产单位；本项与 root-50 是并列禁止，不需要继承。 |
| 47 | `a15-p1-root-52` | 15 | corrected | high | 禁止主体是生产单位；本款独立，不应继承 root-51。 |
| 48 | `a16-p0-root-53` | 16 | corrected | high | 禁止主体是依照本条例规定领取使用配额许可证的单位，不能未标明。 |
| 49 | `a16-p1-root-54` | 16 | corrected | high | 主体为使用单位；第十条免证情形应进入 exceptions，继承应指向 root-27 的许可义务而非 root-53。 |
| 50 | `a17-p0-root-55` | 17 | corrected | high | 备案义务主体是下列单位，不能未标明；列表范围应保留为条件。 |
| 51 | `a17-p1-一-56` | 17 | corrected | high | 本项是销售单位的备案义务，不是 other；应继承 root-55 的办理备案动作。 |
| 52 | `a17-p2-二-57` | 17 | corrected | high | 本项是维修、报废处理单位的备案义务；应继承 root-55，而不是上一列表项 root-56。 |
| 53 | `a17-p3-三-58` | 17 | corrected | high | 本项是回收、再生利用或销毁单位的备案义务；应继承 root-55，而不是上一列表项 root-57。 |
| 54 | `a17-p4-四-59` | 17 | corrected | high | 本项是特定使用单位的备案义务；国务院是规定机关而非义务主体，应继承 root-55。 |
| 55 | `a17-p5-root-60` | 17 | corrected | high | 这是备案机关分工程序；主体是备案单位，不是政府，应继承 root-55 并保留两类备案机关。 |
| 56 | `a18-p0-root-61` | 18 | corrected | medium | ‘只能在……之间进行’是交易限制，应标为 prohibition；进出口排除应进入 exceptions，主体为购买、销售单位。 |
| 57 | `a19-p0-root-62` | 19 | corrected | high | 义务主体是生产、使用单位，不能未标明；应保留按主管部门规定采取措施的条件。 |
| 58 | `a19-p1-root-63` | 19 | corrected | high | 主体是维修、报废处理单位；本款独立，不应继承 root-62。 |
| 59 | `a19-p2-root-64` | 19 | corrected | high | 主体包括回收再生利用销毁单位及附带产生单位；本款独立，不应继承 root-63。 |
| 60 | `a19-p2-root-65` | 19 | corrected | high | 禁止主体与 root-64 相同，不是部门；应继承 root-64 的主体和处置语境。 |
| 61 | `a20-p0-root-66` | 20 | corrected | high | 义务主体是原文列举的各类单位；time_scope 应明确为至少3年。 |
| 62 | `a20-p1-root-67` | 20 | corrected | high | 主体是数量较大的相关单位；本款独立，不应继承 root-66。 |
| 63 | `a20-p1-root-68` | 20 | corrected | high | 主体是国务院生态环境主管部门；‘具体办法’承接 root-67 的自动监测义务，应建立相应继承。 |
| 64 | `a21-p0-root-69` | 21 | confirmed_correct | high | 第二十一条首句是国家对进出口消耗臭氧层物质予以控制并实行名录管理的政策规范；modality=other、actor_role=国家、stage=general 与原文相符。 |
| 65 | `a21-p0-root-70` | 21 | corrected | high | 名录制定、调整和公布是行政程序；主体为国务院生态环境主管部门会同国务院商务主管部门、海关总署。 |
| 66 | `a21-p1-root-71` | 21 | corrected | high | 义务主体是进出口相关物质的单位，不是国务院。 |
| 67 | `a22-p0-root-72` | 22 | corrected | high | 主体为国家消耗臭氧层物质进出口管理机构；应保留受理申请条件和20个工作日期限。 |
| 68 | `a22-p0-root-73` | 22 | corrected | high | 主体为国家消耗臭氧层物质进出口管理机构；批准是核发审批单的条件，并继承 root-72。 |
| 69 | `a22-p0-root-74` | 22 | corrected | high | 未予批准时的通知说明义务应标为 duty；主体为进出口管理机构，并继承 root-72。 |
| 70 | `a22-p1-root-75` | 22 | corrected | high | 禁止主体是使用审批单的进出口单位，不是国家；time_scope 应同时保留90日上限和不得跨年度使用。 |
| 71 | `a23-p0-root-76` | 23 | corrected | high | 义务主体是取得进出口审批单的单位，不能未标明。 |
| 72 | `a23-p0-root-77` | 23 | corrected | high | 检验主体是海关；条件应为列入必须实施检验的进出口商品目录，不能继承 root-76 的申请单位条件。 |
| 73 | `a23-p1-root-78` | 23 | corrected | high | 主体是进出口单位；本款独立，不应继承 root-77。 |
| 74 | `a23-p1-root-79` | 23 | corrected | high | 这是对 root-78 办证义务的例外，不是一般程序；应保留两类境内调运情形并标出 exception。 |
| 75 | `a24-p0-root-80` | 24 | corrected | high | 这是监管部门的监督检查职责；主体应具体，条件保留依法按职责，阶段为 investigation。 |
| 76 | `a25-p0-root-81` | 25 | corrected | high | 条件应为‘进行监督检查’，不能仅为‘下列’；主体应具体为生态环境主管部门和其他有关部门。 |
| 77 | `a25-p1-一-82` | 25 | corrected | high | 本项是监督检查权，不是 other；应继承 root-81 的权限框架。 |
| 78 | `a25-p2-二-83` | 25 | corrected | high | 本项是监督检查权；应继承 root-81，而不是把整项复述为条件。 |
| 79 | `a25-p3-三-84` | 25 | corrected | high | 本项是监督检查权；应继承 root-81 的权限框架。 |
| 80 | `a25-p4-四-85` | 25 | corrected | high | 本项是监督检查权，不是单独程序；应继承 root-81。 |
| 81 | `a25-p5-五-86` | 25 | corrected | high | 本项是监督检查权；应继承 root-81 的权限框架。 |
| 82 | `a25-p6-root-87` | 25 | corrected | high | 义务主体是被检查单位，不是部门；条件应为接受监督检查，不能误用第（五）项扣押查封条件。 |
| 83 | `a25-p6-root-88` | 25 | corrected | high | 禁止主体是被检查单位；应继承 root-87 的配合义务语境，并改正错误条件。 |
| 84 | `a26-p0-root-89` | 26 | corrected | high | ‘不得少于2人’应完整表达为监督检查人员不得少于2人；原条件为空，需补入监督检查语境。 |
| 85 | `a26-p0-root-90` | 26 | corrected | high | 出示证件义务需以监督检查为前提，并继承 root-89 的同一程序语境。 |
| 86 | `a26-p1-root-91` | 26 | corrected | high | ‘负有保密义务’是 duty；主体为有关部门工作人员，条件是监督检查中知悉商业秘密。 |
| 87 | `a27-p0-root-92` | 27 | corrected | high | 主体应为国务院生态环境主管部门，不能泛化为国务院。 |
| 88 | `a27-p1-root-93` | 27 | corrected | high | 主体为地方人民政府生态环境主管部门；应把监督检查发现的行为及处理情况作为上报条件。 |
| 89 | `a27-p2-root-94` | 27 | corrected | high | 主体为县级以上地方人民政府其他有关部门；原动作尾部混入下一主体‘国务院有关部门’，应截断并补入条件。 |
| 90 | `a27-p2-root-95` | 27 | corrected | high | 主体为国务院有关部门；抄送条件承接 root-94 的逐级上报，应建立继承。 |
| 91 | `a28-p0-root-96` | 28 | corrected | high | 权力主体是上级主管部门；不查处是触发条件，阶段应为 investigation。 |
| 92 | `a29-p0-root-97` | 29 | corrected | high | 原实例主体泛标为部门且条件仅为‘下列’；应将责任主体改为直接负责的主管人员和其他直接责任人员，并把第（一）至（五）项触发行为逐项纳入条件。 |
| 93 | `a29-p0-root-98` | 29 | corrected | high | 刑事责任应与处分分例；主体为直接负责的主管人员和其他直接责任人员，条件须同时具备第29条触发行为且构成犯罪。 |
| 94 | `a29-p1-一-99` | 29 | rejected | high | 本项仅是第29条处分/刑事责任的触发列举，已并入 root-97/root-98 的 conditions；不是独立 other 规范。 |
| 95 | `a29-p2-二-100` | 29 | rejected | high | 本项仅是第29条处分/刑事责任的触发列举，已并入 root-97/root-98 的 conditions；不是独立 procedure 规范。 |
| 96 | `a29-p3-三-101` | 29 | rejected | high | 本项仅是第29条处分/刑事责任的触发列举，已并入 root-97/root-98 的 conditions；不是独立 other 规范。 |
| 97 | `a29-p4-四-102` | 29 | rejected | high | 本项仅是第29条处分/刑事责任的触发列举，已并入 root-97/root-98 的 conditions；索取收受利益不是 permission。 |
| 98 | `a29-p5-五-103` | 29 | rejected | high | 本项仅是第29条处分/刑事责任的触发列举，已并入 root-97/root-98 的 conditions；不是独立 other 规范。 |
| 99 | `a30-p0-root-104` | 30 | corrected | high | 处罚主体应具体为所在地生态环境主管部门；无证生产是触发条件，罚款、没收、拆除销毁等法律后果应进入 consequence。 |
| 100 | `a31-p0-root-105` | 31 | corrected | high | 这是基本档行政处罚，不是 duty；主体为所在地生态环境主管部门，两类违法情形应进入 conditions，处罚后果应进入 consequence；情节加重档已由库存 root-106 单独成例，不应合并。 |

## 4. 保护性校验

- 输出 100 行 JSONL，norm_id 与输入 100/100 一致且无重复。
- 所有 corrected 行均包含完整 `corrected_template` 与 `corrected_applicability`；confirmed/rejected 行均为 null。
- 所有 corrected_inherited_from 目标均存在于 inventory。
- 仅写入本报告与 `results/norm-c258.jsonl`；未修改 inventory、黄金集、源码或 normalized 原文。
