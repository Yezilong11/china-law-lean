# norm-c233 规范实例逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c233.jsonl](<reviews/round2/norm-review/slices-compact/norm-c233.jsonl>) 全部 **100** 个实例，覆盖《中华人民共和国商标法实施条例》第44—75条。
- 原文依据：[normalized 文档](<data/normalized/external-audit-ff8080816f3e9784016f424ff3ad04e9.json>)。程序校验确认 **100/100 norm_id 唯一存在、100/100 原 quote 与对应条文及 inventory span 逐字一致**；所有实例均为 `region=main`、`table={}`。
- 库存核对：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、规范总数 **26,878**；目标文档318个规范，`skipped_fragments=0`。compact字段与inventory一致。
- 专家意见：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)/[major-defects.json](<reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major两项不直接涉及本片，但沿用其“实际行为人不得由对象/机关泛称替代、触发条件不得丢失、动作不得为条号或连接词残片、责任后果不得单独充当规则身份”的口径；skipped-fragments的15个文档不含本片，本片无附件/表格恢复问题。
- 官方来源：国家法律法规数据库《中华人民共和国商标法实施条例》<https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f424ff3ad04e9>。仅复核仓内normalized版本，未修改inventory、黄金集、源码或其他报告。

## 二、判定口径

1. **模态**：义务、禁止、许可按规范词区分；期限起算、视为撤回/放弃、不影响审理、效力终止等用 `effect`；刑罚责任用 `liability`；责令改正、停止销售、罚款、收缴销毁用 `penalty`；概念界定用 `definition`。
2. **主体**：写入实际义务人、权利人、决定机关或责任主体；商标局、商标评审委员会、异议人、被异议人、注册人、任何单位或者个人、在先权利人或者利害关系人等不得泛化为组织、个人、部门、政府或国家。
3. **动作与后果**：action_key去条号、项号和残片；同一分句含主行为与后续义务时，以主行为为actor/action，后续义务或法律后果入consequence，并在证据中注明工程上宜拆。
4. **条件、例外与时间**：申请前提、资格条件、复审/异议未决、但书例外、期限起算点分别入conditions/exceptions/time_scope；不得把整句结果复制为条件。
5. **拆分/合并/拒绝**：第50条三项排除规定、第67条四项正当理由均为清单成员，拒绝独立成例并并入各自主干；跨主体复合句保留完整语义，同时标注工程拆分建议。
6. **quote/table**：100条原quote均与normalized一致，table均正确；仅第50、67条主干为覆盖合并清单将corrected_quote扩展至完整条文。第63条定义存在源文本字形缺失，单列needs_legal_review，不猜测补字。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 91 | 91% |
| rejected | 7 | 7% |
| needs_legal_review | 1 | 1% |
| **合计** | **100** | **100%** |

置信度：high **96**，medium **4**，low **0**。

### 修正字段分布（仅统计 corrected，可多字段重叠）

| 字段 | 修正数 |
|---|---:|
| modality | 35 |
| actor_role | 84 |
| action_key | 59 |
| stage | 62 |
| conditions | 89 |
| exceptions | 2 |
| time_scope | 34 |
| inherited_from | 36 |

## 四、重点修复

- **主体错绑**：第44—50条“组织/未标明/个人/部门/国家”等泛称或错体，逐条还原为WIPO、商标局、异议人、被异议人、注册人、受让人、任何单位或者个人、在先权利人或者利害关系人、驰名商标所有人等。
- **模态与阶段**：有效期起算、视为撤回/放弃、不影响审理、效力终止改 `effect`；刑事责任改 `liability`；行政处置改 `penalty`；第51—56条评审审理统一 `review`，受理/驳回/注销决定统一 `decision`，申请、通知、备案统一 `service`。
- **条件与例外**：第45条异议申请拆出对象、资格与3个月期间；第49条三组申请时限区分撤销、第44条无效、第45条无效及复审/异议未决分支；第59条但书证据规则保留期满后生成/正当理由例外；第62条例外保留。
- **动作与后果**：清除条号、项号、“提交申请时”“商标评审委员会认为”等残片；第64条刑责、第70条公告、第71—72条处罚、第73条效力终止均分离触发行为与后果。
- **继承纠正**：清除第46、49、57、61条自引用、跨分支或错误继承；为省略主体的第45、46、47、57、58、60、64—67条补全直接语义 antecedent。

## 五、拆分、合并与拒绝决定

| 涉及实例 | 处理 | 说明 |
|---|---|---|
| root-164 | 保留复合，工程宜拆 | WIPO公告与商标局不再公告跨主体；本行以WIPO程序为主行为、商标局不重复公告入consequence。 |
| root-175/206/237/241 | 保留复合，工程宜拆 | 机关通知与注册人/申请人改正、补正、答辩、举证义务同句；本行以机关通知为主行为，义务入consequence。 |
| root-185及root-186—188 | 合并后拒绝3项 | 第50条三项均为适用排除清单成员，无独立行为模态，并入root-185。 |
| root-208/218 | 效果与通知分层 | 视为撤回为主效果，委员会书面通知为consequence，不能只保留通知碎片。 |
| root-245及root-246—249 | 合并后拒绝4项 | 第67条四项均为正当理由定义清单，并入root-245；不可抗力/不可归责不是禁止。 |
| root-253 | 义务与公告分层 | 出质人与质权人签合同并共同申请为义务，商标局公告入consequence。 |

### rejected 清单

| # | norm_id | 并入目标 | 理由 |
|---:|---|---|---|
| 1 | `a50-p1-一-186` | `a50-p0-root-185` | 本项只是第50条排除适用的条款清单成员，无独立行为模态；并入root-185的effect动作与适用排除范围，原继承root-185仅表示清单关系，不构成独立规范。 |
| 2 | `a50-p2-二-187` | `a50-p0-root-185` | 本项只是第50条排除适用的条款清单成员，无独立行为模态；并入root-185，原对root-186的链式继承不成立。 |
| 3 | `a50-p3-三-188` | `a50-p0-root-185` | 本项只是第50条排除适用的条款清单成员，无独立行为模态；并入root-185，原对root-187的链式继承不成立。 |
| 4 | `a67-p1-一-246` | `a67-p0-root-245` | “不可抗力”只是第67条正当理由清单成员，被“不可”误判为prohibition；无独立行为规范，并入root-245定义。 |
| 5 | `a67-p2-二-247` | `a67-p0-root-245` | “政府政策性限制”只是正当理由情形，政府不是规范主体；无独立行为模态，并入root-245定义。 |
| 6 | `a67-p3-三-248` | `a67-p0-root-245` | “破产清算”只是正当理由情形，政府不是规范主体；无独立行为模态，并入root-245定义。 |
| 7 | `a67-p4-四-249` | `a67-p0-root-245` | “其他不可归责于商标注册人的正当事由”只是正当理由清单成员，被“不可”误判为prohibition；并入root-245定义。 |

## 六、needs_legal_review

- `external-audit-ff8080816f3e9784016f424ff3ad04e9-a63-p1-root-226`：定义模态与一般阶段可成立，但normalized及仓内官方DOCX正文均作“注册标记包括和®。”，首个注册标记字形缺失；无法仅凭仓内文本确认应补“注/㊜”等具体字形，需以官方 facsimile 核定，故不提交猜测性corrected_quote。 原quote为“注册标记包括和®。”；官方链接见JSONL的 `official_url`。

## 七、建议回归断言

1. 第45条root-165—168主体必须分别为异议人、商标局、被异议人、被异议人；3个月、驳回期限、30日不得丢失。
2. 第46条root-170/171/172/173不得自引用；宽展期给予主体未明示时保留未标明，不得凭空补主体。
3. 第49条root-178/179主体为任何单位或者个人，root-182/183为在先权利人或者利害关系人；root-184为驰名商标所有人恶意注册的5年例外。
4. 第50条root-185必须为effect并含完整三项排除范围，root-186—188拒绝；第67条root-245必须为definition并含四项正当理由，root-246—249拒绝。
5. 第57条root-204—209的继承应回到受理审查分支；root-209不得继承补正期满root-208。
6. 第59条root-214主体必须为商标评审委员会，且exceptions保留期满后生成/正当理由，不得把当事人作为采信主体。
7. 第63条root-226在官方字形核实前保持needs_legal_review，不得把缺失字形静默确认为完整定义。
8. 第71—72条处罚主体不得标为处罚机关“部门”；root-258的收缴销毁执行主体例外地为工商行政管理部门。

## 八、逐条覆盖索引

完整修正模板、适用条件、继承、证据与官方链接见同目录 [norm-c233.jsonl](<reviews/round2/norm-review/results/norm-c233.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 模态/主体/阶段 | 核心判断 |
|---:|---|---|---|---|---|
| 1 | `a44-p0-root-164` | 44/p0 | corrected | procedure/世界知识产权组织/general | 原actor=组织过泛，other不能表达公告程序。主行为主体为世界知识产权组织，商标局不再另行公告作为后果保留；同句跨主体，工程上宜再拆为WIPO公告程序与商标局禁止重复公告两条。 |
| 2 | `a45-p0-root-165` | 45/p0 | corrected | permission/异议人/review | 异议人是规范主体，不是组织；删除整句污染条件，拆出申请对象与资格条件，期间完整移入time_scope，阶段改为国际注册异议审查。 |
| 3 | `a45-p1-root-166` | 45/p1 | corrected | duty/商标局/service | 主体应为商标局；依明文程序义务改为duty，条件补异议申请语境，驳回期限移入time_scope，并继承root-165。 |
| 4 | `a45-p2-root-167` | 45/p2 | corrected | permission/被异议人/service | 答辩权主体是被异议人，不是组织；动作只保留答辩，条件与30日期间分离，继承root-166的驳回通知语境。 |
| 5 | `a45-p2-root-168` | 45/p2 | corrected | duty/被异议人/service | 提交义务主体是被异议人；动作补答辩书及证据材料，去除残片，继承root-167答辩语境并保留30日期间。 |
| 6 | `a46-p0-root-169` | 46/p0 | corrected | effect/未标明/general | 有效期起算是法律效果，不是other；未明示权利主体，保留未标明，条件与起算日分离。 |
| 7 | `a46-p0-root-170` | 46/p0 | corrected | permission/注册人/service | 续展申请主体是注册人；动作删除宽展期残片，只保留申请续展，并继承root-169有效期语境。 |
| 8 | `a46-p0-root-171` | 46/p0 | corrected | permission/未标明/general | 宽展期是未申请续展时的例外安排，给予主体在条文中省略，保留未标明；删除自引用root-170，继承有效期与续展语境。 |
| 9 | `a46-p0-root-172` | 46/p0 | corrected | duty/商标局/review | 审查主体是商标局，不是未标明；依法审查为义务，阶段改为review，条件只保留收到续展通知，继承root-170而非宽展期分支。 |
| 10 | `a46-p0-root-173` | 46/p0 | corrected | duty/商标局/decision | 注销主体依本条续展审查语境为商标局；注销是决定阶段义务，不是service/other，继承root-172。 |
| 11 | `a47-p0-root-174` | 47/p0 | corrected | duty/受让人/general | 主体是受让人，不是未标明；三项资格为择一条件，动作保留完整，不再把主体混入条件。 |
| 12 | `a47-p1-root-175` | 47/p1 | corrected | duty/商标局/service | 通知主体是商标局，改正义务主体是注册人；本行以通知为主行为、改正义务入consequence，条件与3个月期间分离，工程上宜拆两条。 |
| 13 | `a47-p1-root-176` | 47/p1 | corrected | procedure/商标局/decision | 主体是商标局；期满未改正、容易混淆、不良影响三类触发条件以“或者”连接，删除结果自身污染，3个月改正期限继承root-175，无效后果入consequence。 |
| 14 | `a48-p0-root-177` | 48/p0 | corrected | procedure/商标局/decision | 主体是商标局；删减申请为适用前提，分类不符与超出原范围以“或者”连接，动作去条号，无效后果入consequence。 |
| 15 | `a49-p0-root-178` | 49/p0 | corrected | duty/任何单位或者个人/service | 申请主体由所援引商标法第四十九条第二款补足为任何单位或者个人；这是撤销申请时限义务，不是一般other，条件与起算点分离。 |
| 16 | `a49-p0-root-179` | 49/p0 | corrected | duty/任何单位或者个人/service | 主体为任何单位或者个人；补撤销申请前提与复审/异议未决条件，阶段由decision改为service，继承root-178。 |
| 17 | `a49-p1-root-180` | 49/p1 | corrected | duty/任何单位或者个人/service | 无效宣告申请主体依商标法第四十四条第一款为任何单位或者个人；本款与撤销申请分支不同，清除对root-179的跨分支继承，阶段改为service。 |
| 18 | `a49-p1-root-181` | 49/p1 | corrected | duty/任何单位或者个人/service | 主体为任何单位或者个人；补无效宣告前提与复审/异议未决条件，阶段改为service，继承root-180。 |
| 19 | `a49-p2-root-182` | 49/p2 | corrected | duty/在先权利人或者利害关系人/service | 主体依商标法第四十五条第一款为在先权利人或者利害关系人；与第四十四条分支不同，清除对root-181的继承，阶段改为service。 |
| 20 | `a49-p2-root-183` | 49/p2 | corrected | duty/在先权利人或者利害关系人/service | 主体为在先权利人或者利害关系人；补无效宣告前提与复审/异议未决条件，阶段改为service，继承root-182。 |
| 21 | `a49-p2-root-184` | 49/p2 | corrected | effect/驰名商标所有人/service | 本条是5年申请期限的例外法律效果，不是一般other；主体为驰名商标所有人，恶意注册为条件，优先标记exception并继承root-183。 |
| 22 | `a50-p0-root-185` | 50/p0 | corrected | effect/未标明/general | 本条是国际注册事项的适用排除效果，不是程序；三项排除规定已合并入动作，corrected_quote扩展至完整第50条，root-186—188拒绝独立成例。 |
| 23 | `a50-p1-一-186` | 50/p1/一 | rejected | 拒绝独立实例 | 本项只是第50条排除适用的条款清单成员，无独立行为模态；并入root-185的effect动作与适用排除范围，原继承root-185仅表示清单关系，不构成独立规范。 |
| 24 | `a50-p2-二-187` | 50/p2/二 | rejected | 拒绝独立实例 | 本项只是第50条排除适用的条款清单成员，无独立行为模态；并入root-185，原对root-186的链式继承不成立。 |
| 25 | `a50-p3-三-188` | 50/p3/三 | rejected | 拒绝独立实例 | 本项只是第50条排除适用的条款清单成员，无独立行为模态；并入root-185，原对root-187的链式继承不成立。 |
| 26 | `a51-p0-root-189` | 51/p0 | corrected | definition/商标评审委员会/general | 定义模态正确，但实际审理主体为商标评审委员会；去条号，定义全文入动作，删除整句重复条件。 |
| 27 | `a51-p0-root-190` | 51/p0 | corrected | duty/当事人/service | 主体与义务正确；原条件错承第51条定义，改为提出评审申请这一适用前提，阶段由general改为service。 |
| 28 | `a51-p1-root-191` | 51/p1 | corrected | duty/商标评审委员会/review | 主体是商标评审委员会，不是当事人；依法评审为义务，阶段改为review，条件与动作分离。 |
| 29 | `a52-p0-root-192` | 52/p0 | corrected | duty/商标评审委员会/review | 主体为商标评审委员会；动作去条号并保持完整，条件只保留复审案件语境，阶段为review。 |
| 30 | `a52-p1-root-193` | 52/p1 | corrected | permission/商标评审委员会/decision | 主体为商标评审委员会；三项条件分别保留，动作补明依据条款，继承root-192复审案件语境。 |
| 31 | `a52-p1-root-194` | 52/p1 | corrected | duty/商标评审委员会/pre_decision | 主体为商标评审委员会；动作已完整，补明主体并继承root-193复审决定语境。 |
| 32 | `a53-p0-root-195` | 53/p0 | corrected | duty/商标评审委员会/review | 主体为商标评审委员会；去条号，条件只保留不予注册复审案件语境，阶段为review。 |
| 33 | `a53-p1-root-196` | 53/p1 | corrected | duty/商标评审委员会/service | 主体为商标评审委员会；动作完整，补明主体并继承root-195。 |
| 34 | `a53-p1-root-197` | 53/p1 | corrected | permission/商标评审委员会/review | 采信主体是商标评审委员会，不是未标明；动作补对象，阶段由service改为review，继承root-196。 |
| 35 | `a53-p1-root-198` | 53/p1 | corrected | effect/商标评审委员会/review | 不参加不影响审理是程序法律效果，不是other；主体为商标评审委员会，阶段review，继承通知参加规范root-196而非root-197。 |
| 36 | `a54-p0-root-199` | 54/p0 | corrected | duty/商标评审委员会/review | 主体为商标评审委员会；动作去条号，条件保留无效宣告案件语境，阶段review。 |
| 37 | `a55-p0-root-200` | 55/p0 | corrected | duty/商标评审委员会/review | 主体为商标评审委员会；本句是审理范围义务，阶段应为review而非decision，去条号并保留案件条件。 |
| 38 | `a56-p0-root-201` | 56/p0 | corrected | duty/商标评审委员会/review | 主体为商标评审委员会；审理范围义务阶段为review，去条号并保留撤销/维持决定复审案件条件。 |
| 39 | `a57-p0-root-202` | 57/p0 | corrected | duty/商标评审申请人/service | 义务主体是申请商标评审的当事人；动作去条号并完整保留，阶段为service。 |
| 40 | `a57-p0-root-203` | 57/p0 | corrected | duty/基于商标局的决定书申请复审的申请人/service | 主体为基于决定书申请复审的申请人；删除条件尾巴“还”，阶段由decision改为service，继承root-202。 |
| 41 | `a57-p1-root-204` | 57/p1 | corrected | duty/商标评审委员会/decision | 受理主体是商标评审委员会；符合条件应予受理，不是other，条件拆为收到申请书与审查符合条件，阶段decision。 |
| 42 | `a57-p1-root-205` | 57/p1 | corrected | duty/商标评审委员会/decision | 主体为商标评审委员会；不予受理并通知说明理由是程序义务，阶段由service改为decision，条件去除结果自身。 |
| 43 | `a57-p1-root-206` | 57/p1 | corrected | duty/商标评审委员会/service | 通知主体是商标评审委员会，补正义务主体是申请人；本行以通知为主行为、补正义务入consequence，期间单列，继承root-204。 |
| 44 | `a57-p1-root-207` | 57/p1 | corrected | duty/商标评审委员会/decision | 主体为商标评审委员会；补正后仍不符合的应予不受理并通知，阶段由service改为decision，继承root-206。 |
| 45 | `a57-p1-root-208` | 57/p1 | corrected | effect/申请人/decision | 本条主效果是期满未补正视为撤回，通知义务为后果；不能只保留通知动作，补正期限继承root-206。 |
| 46 | `a57-p2-root-209` | 57/p2 | corrected | duty/商标评审委员会/decision | 主体为商标评审委员会；驳回并通知说明理由为义务，阶段decision；本句是受理后独立发现不符，应继承root-204而非补正未决root-208。 |
| 47 | `a58-p0-root-210` | 58/p0 | corrected | duty/商标评审委员会/service | 主体为商标评审委员会；动作去条号并保留完整，30日答辩期限单列，阶段service。 |
| 48 | `a58-p0-root-211` | 58/p0 | corrected | effect/商标评审委员会/review | 未答辩不影响评审是法律效果，不是other；主体为商标评审委员会，阶段review，答辩期限继承root-210。 |
| 49 | `a59-p0-root-212` | 59/p0 | confirmed_correct | duty/当事人/general（保持） | 第59条首句主体为当事人，duty模态正确；声明并3个月内提交证据的动作完整，条件、3个月期间、general阶段及无继承均无实质错误。 |
| 50 | `a59-p0-root-213` | 59/p0 | corrected | effect/当事人/service | 期满未提交视为放弃是程序法律效果，不是other；主体为当事人，3个月期限继承root-212，阶段service。 |
| 51 | `a59-p0-root-214` | 59/p0 | corrected | permission/商标评审委员会/review | 采信主体是商标评审委员会，不是当事人；动作补交付质证前提，逾期生成/正当理由作为例外，删除整句重复条件并标记exception。 |
| 52 | `a60-p0-root-215` | 60/p0 | corrected | permission/商标评审委员会/review | 口头审理决定主体是商标评审委员会，不是当事人；请求或者实际需要为择一触发条件，阶段review。 |
| 53 | `a60-p1-root-216` | 60/p1 | corrected | duty/商标评审委员会/pre_decision | 通知主体是商标评审委员会，不是当事人；动作完整，15日前期间单列，继承root-215。 |
| 54 | `a60-p1-root-217` | 60/p1 | corrected | duty/当事人/service | 主体当事人正确；条件改为收到口头审理通知书，指定期限移入time_scope，并继承root-216。 |
| 55 | `a60-p2-root-218` | 60/p2 | corrected | effect/申请人/review | 主效果是申请人评审申请视为撤回，通知义务为后果；不能只保留通知动作，继承root-217答复义务语境。 |
| 56 | `a60-p2-root-219` | 60/p2 | corrected | permission/商标评审委员会/review | 缺席评审主体是商标评审委员会，不是当事人；动作补主体，阶段由service改为review，继承root-217。 |
| 57 | `a61-p0-root-220` | 61/p0 | corrected | permission/申请人/pre_decision | 撤回申请主体是申请人；动作只保留要求撤回并说明理由，阶段为pre_decision，清除自引用root-220。 |
| 58 | `a61-p0-root-221` | 61/p0 | corrected | effect/商标评审委员会/pre_decision | 程序终止是商标评审委员会认为可以撤回后的法律效果，不是permission；主体纠正，继承root-220。 |
| 59 | `a62-p0-root-222` | 62/p0 | corrected | prohibition/申请人/general | 禁止主体是撤回申请的申请人，不是未标明；动作完整，继承root-220撤回申请语境。 |
| 60 | `a62-p0-root-223` | 62/p0 | corrected | prohibition/任何人/review | 禁止主体是任何人；本句针对已作出裁定或决定的独立禁止，清除对root-222的继承，阶段review。 |
| 61 | `a62-p0-root-224` | 62/p0 | corrected | effect/未标明/review | 本条是第62条再申请禁止的例外效果，不是procedure；主体未明示，保留未标明，标记exception并继承root-223。 |
| 62 | `a63-p0-root-225` | 63/p0 | corrected | permission/注册商标使用人/general | 标明权主体是注册商标使用人，不是未标明；动作去条号并完整保留，条件为使用注册商标。 |
| 63 | `a63-p1-root-226` | 63/p1 | needs_legal_review | 待官方字形核定 | 定义模态与一般阶段可成立，但normalized及仓内官方DOCX正文均作“注册标记包括和®。”，首个注册标记字形缺失；无法仅凭仓内文本确认应补“注/㊜”等具体字形，需以官方 facsimile 核定，故不提交猜测性corrected_quote。 |
| 64 | `a63-p1-root-227` | 63/p1 | corrected | duty/注册商标使用人/general | 义务主体是使用注册标记的人；动作完整，补条件并继承root-225，不依赖尚待核字的root-226。 |
| 65 | `a64-p0-root-228` | 64/p0 | corrected | duty/商标注册人/service | 义务主体是商标注册人；动作去条号并完整，遗失或破损条件保留，阶段service。 |
| 66 | `a64-p0-root-229` | 64/p0 | corrected | duty/商标注册人/service | 义务主体是商标注册人；动作完整，遗失条件单列，继承root-228。 |
| 67 | `a64-p0-root-230` | 64/p0 | corrected | duty/商标注册人/service | 义务主体是商标注册人；动作补交回对象，破损条件与提交时点分离，继承root-228。 |
| 68 | `a64-p1-root-231` | 64/p1 | corrected | duty/商标注册人或者商标申请人/service | 主体为商标注册人或者商标申请人；三类证明需求以“或者”连接为择一条件，清除对root-230的跨款继承，阶段service。 |
| 69 | `a64-p1-root-232` | 64/p1 | corrected | duty/商标局/decision | 发证主体是商标局；符合要求应予发给，不是other，阶段decision，继承root-231。 |
| 70 | `a64-p1-root-233` | 64/p1 | corrected | duty/商标局/decision | 主体为商标局；不予办理并通知告知理由为义务，阶段由pre_decision改为decision，条件去除结果自身。 |
| 71 | `a64-p2-root-234` | 64/p2 | corrected | liability/伪造或者变造《商标注册证》或者其他商标证明文件的人/general | 责任主体是伪造变造行为人，不是国家；模态改为liability，触发行为与刑事责任后果分离，阶段general。 |
| 72 | `a65-p0-root-235` | 65/p0 | corrected | permission/任何单位或者个人/service | 撤销申请主体是任何单位或者个人，不是仅个人；动作删除“提交申请时”残片，通用名称条件单列，阶段service。 |
| 73 | `a65-p0-root-236` | 65/p0 | corrected | duty/任何单位或者个人/service | 附证义务主体是任何单位或者个人；动作完整，申请与通用名称条件保留，提交时点移入time_scope，继承root-235。 |
| 74 | `a65-p0-root-237` | 65/p0 | corrected | duty/商标局/service | 通知主体是商标局，答辩义务主体是商标注册人；本行以通知为主行为、答辩义务入consequence，2个月期间单列，工程上宜拆两条。 |
| 75 | `a65-p0-root-238` | 65/p0 | corrected | effect/商标局/decision | 未答辩不影响决定是法律效果，不是procedure；主体为商标局，阶段decision，答辩期限继承root-237。 |
| 76 | `a66-p0-root-239` | 66/p0 | corrected | permission/任何单位或者个人/service | 撤销申请主体是任何单位或者个人；动作删除“提交申请时”残片，连续3年不使用为实体条件，阶段service。 |
| 77 | `a66-p0-root-240` | 66/p0 | corrected | duty/任何单位或者个人/service | 说明义务主体是任何单位或者个人；动作完整，撤销申请条件与提交时点分离，继承root-239。 |
| 78 | `a66-p0-root-241` | 66/p0 | corrected | duty/商标局/service | 通知主体是商标局，提交证据/说明理由义务主体是商标注册人；本行以通知为主行为、义务入consequence，2个月期间单列，工程上宜拆两条。 |
| 79 | `a66-p0-root-242` | 66/p0 | corrected | duty/商标局/decision | 撤销主体是商标局，不是个人；未提供证据与证据无效两类触发以“或者”连接，并各自保留无正当理由限定，阶段由service改为decision，继承root-241。 |
| 80 | `a66-p1-root-243` | 66/p1 | corrected | definition/使用的证据材料/general | 定义对象是前款所称使用的证据材料，不是个人；动作补定义对象，阶段由service改为general，继承root-241。 |
| 81 | `a66-p2-root-244` | 66/p2 | corrected | duty/任何单位或者个人/service | 申请主体是任何单位或者个人；动作完整，3年申请时点与连续3年不使用条件区分，继承root-239。 |
| 82 | `a67-p0-root-245` | 67/p0 | corrected | definition/商标注册人/general | 本条是正当理由的定义，不是other；四项情形合并入动作，corrected_quote扩展至完整第67条，root-246—249拒绝独立成例。 |
| 83 | `a67-p1-一-246` | 67/p1/一 | rejected | 拒绝独立实例 | “不可抗力”只是第67条正当理由清单成员，被“不可”误判为prohibition；无独立行为规范，并入root-245定义。 |
| 84 | `a67-p2-二-247` | 67/p2/二 | rejected | 拒绝独立实例 | “政府政策性限制”只是正当理由情形，政府不是规范主体；无独立行为模态，并入root-245定义。 |
| 85 | `a67-p3-三-248` | 67/p3/三 | rejected | 拒绝独立实例 | “破产清算”只是正当理由情形，政府不是规范主体；无独立行为模态，并入root-245定义。 |
| 86 | `a67-p4-四-249` | 67/p4/四 | rejected | 拒绝独立实例 | “其他不可归责于商标注册人的正当事由”只是正当理由清单成员，被“不可”误判为prohibition；并入root-245定义。 |
| 87 | `a68-p0-root-250` | 68/p0 | corrected | duty/商标局、商标评审委员会/decision | 主体为商标局、商标评审委员会；本条是部分商品范围的法律拟制处置，改为duty/decision，去条号并分离部分范围后果。 |
| 88 | `a69-p0-root-251` | 69/p0 | corrected | duty/许可人/service | 备案义务主体是许可人；动作去条号并完整，许可合同有效期移入time_scope，阶段service。 |
| 89 | `a69-p0-root-252` | 69/p0 | corrected | duty/许可人/service | 备案材料说明义务主体是许可人；条件改为报送备案材料，许可有效期继承root-251，阶段service。 |
| 90 | `a70-p0-root-253` | 70/p0 | corrected | duty/出质人与质权人/service | 合同与登记申请义务主体是出质人与质权人，公告主体是商标局；本行保留共同义务，公告入consequence，工程上宜另拆程序实例。 |
| 91 | `a71-p0-root-254` | 71/p0 | corrected | penalty/违反商标法第四十三条第二款规定的行为人/execution | 这是行政处罚而非一般程序；规范主体为违法行为人，工商行政管理部门是处罚机关并写入consequence，阶段execution。 |
| 92 | `a71-p0-root-255` | 71/p0 | corrected | penalty/违反商标法第四十三条第二款规定的行为人/execution | 受罚主体是违法行为人，不是部门；停止销售以逾期不改正为条件，责令后拒不停止销售仅作为罚款加重条件保留在consequence，继承root-254；工程上宜拆为停止销售与罚款两条。 |
| 93 | `a72-p0-root-256` | 72/p0 | corrected | permission/商标持有人/service | 请求主体是商标持有人；动作去条号，条件保留，阶段service。 |
| 94 | `a72-p0-root-257` | 72/p0 | corrected | penalty/违反商标法第十三条规定使用商标的行为人/execution | 这是侵权处置而非一般程序；受罚主体是违法行为人，工商行政管理部门为处罚机关，认定驰名商标为条件，阶段execution。 |
| 95 | `a72-p0-root-258` | 72/p0 | corrected | penalty/工商行政管理部门/execution | 本分句执行主体是工商行政管理部门，不是受罚行为人；难以分离是并处收缴销毁的条件，继承root-257，阶段execution。 |
| 96 | `a73-p0-root-259` | 73/p0 | corrected | duty/商标注册人/service | 义务主体是商标注册人；动作去条号并完整，全部或部分注销申请为择一条件，阶段service。 |
| 97 | `a73-p1-root-260` | 73/p1 | corrected | effect/商标注册人/decision | 专用权效力终止是法律效果，不是other；主体为商标注册人，核准注销为条件，终止起算点单列，继承root-259。 |
| 98 | `a74-p0-root-261` | 74/p0 | corrected | effect/商标局/decision | 证书作废是法律效果，公告为后果；主体为商标局，撤销与注销为择一条件，阶段decision。 |
| 99 | `a74-p0-root-262` | 74/p0 | corrected | duty/商标局/decision | 重新核发主体是商标局；部分商品撤销或注销为择一条件，阶段decision，继承root-261证书处理语境。 |
| 100 | `a75-p0-root-263` | 75/p0 | corrected | definition/提供便利条件的主体/general | “属于……规定的提供便利条件”是定义模态，不是other；定义主体与动作补全，去除条号，阶段general。 |
