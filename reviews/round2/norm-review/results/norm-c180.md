# norm-c180 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c180.jsonl](<reviews/round2/norm-review/slices-compact/norm-c180.jsonl>) 全部 **100** 个规范实例。第1—73行实例属《中华人民共和国船舶吨税法》第6—22条；第74—100行实例属《计算机软件保护条例》第1—8条（第8条仅至第（七）项信息网络传播权）。
- 原文依据：[船舶吨税法 normalized](<data/normalized/external-audit-ff8080816f135f46016f1d0fc5761317.json>)、[计算机软件保护条例 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f404be4af02ad.json>)。程序校验确认 **100/100** `norm_id` 唯一对应，**100/100** 原 `quote` 与对应条文连续原文及 inventory span 逐字一致，故所有 `corrected_quote` 均为 null。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`；两部文档分别有81、104条规范。compact 切片的 template、span、applicability（conditions 对象/字符串仅表示形式不同）、inherited_from、table 与 inventory **0处实质不一致**。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 不直接涉及本片，但本片同样存在对象/依据错作主体、动作残片、权限误作义务、条件污染和相邻项错误继承。skipped-fragments 报告指出吨税表备注和定义必须恢复；当前 inventory 中吨税仅有16个结构表头/附件标记碎片，本片7个表备注/税率行及6个定义均已在规范实例中，本轮对其语义和 table 列名作复核修正。
- 官方文本来源：国家法律法规数据库 [船舶吨税法](<https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1d0fc5761317>)、[计算机软件保护条例](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f404be4af02ad>)。本轮只写结果 JSONL 和本报告，未修改 inventory、黄金集、源码或 Lean 文件。

## 二、判定口径

1. **模态**：征收、备案、提供证明、缴税、通知等法定义务用 `duty`；“可以”用 `permission`；权利配置用 `right`；部门制定标准用 `power`；免税、执照继续有效、保护范围、施行/废止用 `effect`；处罚用 `penalty`；“是指/为同一作品”用 `definition`；计算和转适用规则用 `procedure`。
2. **主体**：义务/权限/权利主体与执法、适用依据、被规范对象区分。应税船舶与应税船舶负责人按条文用语分别保留；处罚规则以受处罚的应税船舶为 actor，海关作为执法者写入 consequence。定义主体统一为未标明。
3. **动作与后果**：action_key 去除条号、项号、连接词残片和整句自指；完整规范句保留在 action_text。滞纳金、罚款、不再补税等法律后果进入 consequence。
4. **条件、例外与期间**：“下列”替换为可验证清单指引；定义全文不复述为条件；但书进入 exceptions；二十四小时、一年、三年、三十日、三个月、施行日等进入 time_scope。
5. **阶段**：税款缴纳、滞纳金、处罚执行为 `execution`；执照填发、证明文件、退税、登记为 `service`；到达前担保为 `pre_decision`；定义、目的、税率计算和一般权利配置为 `general`。
6. **拆分/合并/拒绝**：同 span 虚假模态或重复残片拒绝；同句不同义务/权限保留拆分；列举成员直接继承实际主干，不串联相邻项；跨模态、跨场景不随意继承。

## 三、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 95 | 95% |
| rejected | 5 | 5% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **98**，medium **2**，low **0**。medium 分别为第43行执照补领申请主体和第91行登记缴费主体的语境补足，均已给出可执行修正。

| 字段 | 修正实例数 | 主要问题 |
|---|---:|---|
| modality | 53 | other/procedure/permission/penalty 与职责、效果、权利、定义、处罚混用 |
| actor_role | 82 | 部门、法律、组织、银行、国务院等错绑或主体截断 |
| action_key | 85 | 条号/项号、整句自指、连接词或数值残片 |
| stage | 38 | 一般、执行、服务、到达前阶段混用 |
| conditions | 89 | “下列”占位、整句自指、跨句污染或真实要件遗漏 |
| exceptions | 1 | 非机动驳船未入例外；出租权但书已保留但主规则优先级误标 |
| time_scope | 28 | 期限、起算日和计算期间漏提取 |
| inherited_from | 43 | 重复自继承、相邻项串联、跨句/跨模态错误继承 |
| consequence | 13 | 罚款、滞纳金、不再补税等后果未分离 |
| priority | 12 | 免税/出租权主规则与例外优先级混淆 |
| table | 7 | 表备注未语义化，税率七列列名错位 |

## 四、关键法律裁决

- **征收与执照程序（第6—8条）**：海关征收、制发凭证、填发执照与应税船舶/负责人申报、交验、缴费分别确定主体；第7条不可抗力句只含立即报告和原因消除后申报纳税两项义务，原禁止实例为虚假模态。
- **免税与延长执照（第9—11条）**：第九条十项免税均是一般纳税义务的例外，统一 `effect/应税船舶/免征吨税` 并 `priority=exception`；第（四）项排除非机动驳船。第十条两项延长执照情形直接继承主干，不串联相邻项。
- **担保与税款执行（第12—13条）**：到达前担保为 `pre_decision`；担保财产/权利清单为 permission，银行只是保函出具者。滞纳金、补征、追征、加征、退税通知和办理期限分别建模，三年追征期限不错误继承给滞纳金。
- **执照效力与处罚（第14—20条）**：修理改造或税率/船籍变化不使执照失效，属法律效果；第18条处罚以应税船舶为 actor，海关执法及罚款写入 consequence；不缴少缴罚款的二千元下限保留在 consequence，不误作例外。
- **定义、施行与表格（第21—22条）**：六个定义主体均为未标明。三条表备注恢复为折算/减半计征规范；四个税率行按“税目＋普通税率1年/90日/30日＋优惠税率1年/90日/30日”七列重建，原 table 列名错位已通过 `corrected_table` 修正。
- **软件条例定义与权利（第1—8条）**：立法目的、四项定义、保护要件、著作权取得、登记、收费标准及七项权利分别按 purpose/definition/effect/right/permission/power 建模；出租权但书进入 exceptions，主规则不再标 priority=exception。

## 五、拆分、合并与拒绝决定

- **拒绝5条**：
  - 第9行 `external-audit-ff8080816f135f46016f1d0fc5761317-a7-p4-root-17`：同span的虚假禁止实例：原文只有“立即向附近海关报告”义务，没有禁止内容；root-17与root-18重复，拒绝root-17并将其报告义务合并至root-18。
  - 第44行 `external-audit-ff8080816f135f46016f1d0fc5761317-a17-p0-root-52`：与root-53同span、同补税义务；root-52动作残片“自应税船舶”且自继承，拒绝该重复实例，统一由root-53承载。
  - 第58行 `external-audit-ff8080816f135f46016f1d0fc5761317-a21-p0-root-66`：第21条root-66仅为“下列用语的含义”的定义清单引领句，没有独立被定义语词或可适用规范；拒绝该结构实例，定义由root-67—72独立承载。
  - 第76行 `external-audit-ff8080816f3cbb3c016f404be4af02ad-a3-p0-root-3`：第3条root-3仅为“下列用语的含义”的结构引领，没有独立被定义语词；拒绝该引领实例，四项定义由root-4、7、8、10独立承载。
  - 第78行 `external-audit-ff8080816f3cbb3c016f404be4af02ad-a3-p1-一-5`：与root-4同span、同定义；root-5仅截取定义后段且自继承，属于重复残片，拒绝并合并至root-4。
- **保留拆分**：第7条立即报告/后申报纳税；第17条补征/追征/滞纳金/主动退款/申请退款/查实通知/办理退款；第18条列举处罚主干与两项行为分支；第22条表备注三条与税率行四条。
- **合并**：仅拒绝的重复/引领实例合并至保留实例；其余不同主体、模态、条件或阶段的实例不合并。
- **继承修复**：文件清单两项→root-14；延长执照两项→root-34；免税十项→root-22；担保清单四项→root-42；处罚两项→root-60；软件七项权利→root-20。清除第7条入境/出境并列继承、第14条证明义务对执照效力条件的过窄继承、第17条跨模态继承和自继承。
- **quote/table**：100/100引文准确，corrected_quote 均为 null；7个表格实例另给 `corrected_table`，不改变原 quote。

## 六、与两份历史缺陷报告的交叉核对

### 6.1 major-defects

major 两项分别针对劳动合同法赔偿责任和立法法第111条备案审查，本片无直接重叠；但失败模式同型：吨税第17—18条曾把执法/责任主体、动作和后果混在一起，软件第3、7、8条曾把定义内容中的组织/部门当 actor，均按“真实主体＋触发条件＋动作/效果＋阶段＋例外”重建。
### 6.2 skipped-fragments

skipped-fragments 报告明确要求恢复吨税第21条定义、第22条表备注和税率行。当前 inventory 的16个 skipped fragments 均为“附：”、表名、表头及执照期限列名等结构噪声，可继续隔离；本片7个表格实例不是 skipped fragment，但原 table 列名和动作键仍有语义缺陷，本轮给出 corrected_table 和完整动作。定义引领句 root-66、软件定义引领句 root-3 作为结构噪声拒绝。

## 七、置信度与限制

- high 98 条：主体、动作、条件、期间或表格列关系可由条文直接确定。
- medium 2 条：第43行 `external-audit-ff8080816f135f46016f1d0fc5761317-a16-p0-root-51` 与第91行 `external-audit-ff8080816f3cbb3c016f404be4af02ad-a7-p1-root-18` 的省略主体按同条上下文补足；没有实体法障碍，均给出可执行修正。
- 无 `needs_legal_review`。本报告只复核分配的100个实例，不把软件条例第8条第（八）（九）项及后续条款纳入本片裁决。

## 八、逐条覆盖索引

> 完整修正模板、applicability、继承、证据、corrected_table 和官方 URL 见 [norm-c180.jsonl](<reviews/round2/norm-review/results/norm-c180.jsonl>)。

| # | norm_id | 条/款/项 | verdict | confidence | 修正后核心判定 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-ff8080816f135f46016f1d0fc5761317-a6-p0-root-9` | 6/p0 | corrected | high | duty；海关；负责征收吨税 |
| 2 | `external-audit-ff8080816f135f46016f1d0fc5761317-a6-p0-root-10` | 6/p0 | corrected | high | duty；海关；制发缴款凭证 |
| 3 | `external-audit-ff8080816f135f46016f1d0fc5761317-a6-p1-root-11` | 6/p1 | corrected | high | procedure；海关；按照其申领的执照期限填发吨税执照 |
| 4 | `external-audit-ff8080816f135f46016f1d0fc5761317-a7-p0-root-12` | 7/p0 | corrected | high | duty；应税船舶；向海关申报纳税并领取吨税执照，或者交验吨税执照（或者申请核验吨税执照电子信息） |
| 5 | `external-audit-ff8080816f135f46016f1d0fc5761317-a7-p0-root-13` | 7/p0 | corrected | high | duty；应税船舶；向海关交验吨税执照（或者申请核验吨税执照电子信息） |
| 6 | `external-audit-ff8080816f135f46016f1d0fc5761317-a7-p1-root-14` | 7/p1 | corrected | high | duty；应税船舶负责人；向海关提供船舶国籍证书或者海事部门签发的船舶国籍证书收存证明、船舶吨位证明 |
| 7 | `external-audit-ff8080816f135f46016f1d0fc5761317-a7-p2-一-15` | 7/p2/一 | corrected | high | duty；应税船舶负责人；提供船舶国籍证书或者海事部门签发的船舶国籍证书收存证明 |
| 8 | `external-audit-ff8080816f135f46016f1d0fc5761317-a7-p3-二-16` | 7/p3/二 | corrected | high | duty；应税船舶负责人；提供船舶吨位证明 |
| 9 | `external-audit-ff8080816f135f46016f1d0fc5761317-a7-p4-root-17` | 7/p4 | rejected | high | 拒绝：同span的虚假禁止实例：原文只有“立即向附近海关报告”义务，没有禁止内容；root-17与root-18重复，拒绝root-17并将其报告义务合并至root-18。 |
| 10 | `external-audit-ff8080816f135f46016f1d0fc5761317-a7-p4-root-18` | 7/p4 | corrected | high | duty；船舶负责人；立即向附近海关报告 |
| 11 | `external-audit-ff8080816f135f46016f1d0fc5761317-a7-p4-root-19` | 7/p4 | corrected | high | duty；船舶负责人；在不可抗力原因消除后，依照本法规定向海关申报纳税 |
| 12 | `external-audit-ff8080816f135f46016f1d0fc5761317-a8-p0-root-20` | 8/p0 | corrected | high | effect；应税船舶；吨税纳税义务于进入港口当日发生 |
| 13 | `external-audit-ff8080816f135f46016f1d0fc5761317-a8-p1-root-21` | 8/p1 | corrected | high | duty；应税船舶；申领新的吨税执照，并自上一次执照期满的次日起续缴吨税 |
| 14 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p0-root-22` | 9/p0 | corrected | high | effect；应税船舶；免征吨税 |
| 15 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p1-一-23` | 9/p1/一 | corrected | high | effect；应税船舶；免征吨税 |
| 16 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p2-二-24` | 9/p2/二 | corrected | high | effect；应税船舶；免征吨税 |
| 17 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p3-三-25` | 9/p3/三 | corrected | high | effect；应税船舶；免征吨税 |
| 18 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p4-四-26` | 9/p4/四 | corrected | high | effect；应税船舶；免征吨税 |
| 19 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p5-五-27` | 9/p5/五 | corrected | high | effect；应税船舶；免征吨税 |
| 20 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p6-六-28` | 9/p6/六 | corrected | high | effect；应税船舶；免征吨税 |
| 21 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p7-七-29` | 9/p7/七 | corrected | high | effect；应税船舶；免征吨税 |
| 22 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p8-八-30` | 9/p8/八 | corrected | high | effect；应税船舶；免征吨税 |
| 23 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p9-九-31` | 9/p9/九 | corrected | high | effect；应税船舶；免征吨税 |
| 24 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p10-十-32` | 9/p10/十 | corrected | high | effect；应税船舶；免征吨税 |
| 25 | `external-audit-ff8080816f135f46016f1d0fc5761317-a9-p11-root-33` | 9/p11 | corrected | high | duty；国务院；将前款第十项免税规定报全国人民代表大会常务委员会备案 |
| 26 | `external-audit-ff8080816f135f46016f1d0fc5761317-a10-p0-root-34` | 10/p0 | corrected | high | procedure；海关；按照实际发生的天数批注延长吨税执照期限 |
| 27 | `external-audit-ff8080816f135f46016f1d0fc5761317-a10-p1-一-35` | 10/p1/一 | corrected | high | procedure；海关；按照实际发生的天数批注延长吨税执照期限 |
| 28 | `external-audit-ff8080816f135f46016f1d0fc5761317-a10-p2-二-36` | 10/p2/二 | corrected | high | procedure；海关；按照实际发生的天数批注延长吨税执照期限 |
| 29 | `external-audit-ff8080816f135f46016f1d0fc5761317-a11-p0-root-37` | 11/p0 | corrected | high | duty；应税船舶；提供海事部门、渔业船舶管理部门等部门、机构出具的具有法律效力的证明文件或者使用关系证明文件，申明免税或者延长吨税执照期限的依据和理由 |
| 30 | `external-audit-ff8080816f135f46016f1d0fc5761317-a12-p0-root-38` | 12/p0 | corrected | high | duty；应税船舶负责人；缴清税款 |
| 31 | `external-audit-ff8080816f135f46016f1d0fc5761317-a12-p0-root-39` | 12/p0 | corrected | high | duty；海关；按日加收滞纳税款万分之五的税款滞纳金 |
| 32 | `external-audit-ff8080816f135f46016f1d0fc5761317-a13-p0-root-40` | 13/p0 | corrected | high | duty；应税船舶负责人；向海关提供与其依法履行吨税缴纳义务相适应的担保 |
| 33 | `external-audit-ff8080816f135f46016f1d0fc5761317-a13-p0-root-41` | 13/p0 | corrected | high | duty；应税船舶；依照本法规定向海关申报纳税 |
| 34 | `external-audit-ff8080816f135f46016f1d0fc5761317-a13-p1-root-42` | 13/p1 | corrected | high | permission；应税船舶负责人；以下列财产、权利提供担保 |
| 35 | `external-audit-ff8080816f135f46016f1d0fc5761317-a13-p2-一-43` | 13/p2/一 | corrected | high | permission；应税船舶负责人；以人民币、可自由兑换货币提供担保 |
| 36 | `external-audit-ff8080816f135f46016f1d0fc5761317-a13-p3-二-44` | 13/p3/二 | corrected | high | permission；应税船舶负责人；以汇票、本票、支票、债券、存单提供担保 |
| 37 | `external-audit-ff8080816f135f46016f1d0fc5761317-a13-p4-三-45` | 13/p4/三 | corrected | high | permission；应税船舶负责人；以银行、非银行金融机构的保函提供担保 |
| 38 | `external-audit-ff8080816f135f46016f1d0fc5761317-a13-p5-四-46` | 13/p5/四 | corrected | high | permission；应税船舶负责人；以海关依法认可的其他财产、权利提供担保 |
| 39 | `external-audit-ff8080816f135f46016f1d0fc5761317-a14-p0-root-47` | 14/p0 | corrected | high | effect；应税船舶；吨税执照继续有效 |
| 40 | `external-audit-ff8080816f135f46016f1d0fc5761317-a14-p0-root-48` | 14/p0 | corrected | high | duty；应税船舶；提供船舶经过修理、改造的证明文件 |
| 41 | `external-audit-ff8080816f135f46016f1d0fc5761317-a15-p0-root-49` | 15/p0 | corrected | high | effect；应税船舶；吨税执照继续有效 |
| 42 | `external-audit-ff8080816f135f46016f1d0fc5761317-a15-p1-root-50` | 15/p1 | corrected | high | duty；应税船舶；提供船籍改变的证明文件 |
| 43 | `external-audit-ff8080816f135f46016f1d0fc5761317-a16-p0-root-51` | 16/p0 | corrected | medium | duty；应税船舶负责人；向原发照海关书面申请核发吨税执照副本 |
| 44 | `external-audit-ff8080816f135f46016f1d0fc5761317-a17-p0-root-52` | 17/p0 | rejected | high | 拒绝：与root-53同span、同补税义务；root-52动作残片“自应税船舶”且自继承，拒绝该重复实例，统一由root-53承载。 |
| 45 | `external-audit-ff8080816f135f46016f1d0fc5761317-a17-p0-root-53` | 17/p0 | corrected | high | duty；海关；补征税款 |
| 46 | `external-audit-ff8080816f135f46016f1d0fc5761317-a17-p0-root-54` | 17/p0 | corrected | high | permission；海关；追征税款 |
| 47 | `external-audit-ff8080816f135f46016f1d0fc5761317-a17-p0-root-55` | 17/p0 | corrected | high | duty；海关；按日加征少征或者漏征税款万分之五的税款滞纳金 |
| 48 | `external-audit-ff8080816f135f46016f1d0fc5761317-a17-p1-root-56` | 17/p1 | corrected | high | duty；海关；通知应税船舶办理退还手续，并加算银行同期活期存款利息 |
| 49 | `external-audit-ff8080816f135f46016f1d0fc5761317-a17-p2-root-57` | 17/p2 | corrected | high | permission；应税船舶；要求海关退还多缴的税款并加算银行同期活期存款利息 |
| 50 | `external-audit-ff8080816f135f46016f1d0fc5761317-a17-p2-root-58` | 17/p2 | corrected | high | duty；海关；查实并通知应税船舶办理退还手续 |
| 51 | `external-audit-ff8080816f135f46016f1d0fc5761317-a17-p3-root-59` | 17/p3 | corrected | high | duty；应税船舶；办理有关退还手续 |
| 52 | `external-audit-ff8080816f135f46016f1d0fc5761317-a18-p0-root-60` | 18/p0 | corrected | high | penalty；应税船舶；实施第十八条第一项或者第二项所列行为 |
| 53 | `external-audit-ff8080816f135f46016f1d0fc5761317-a18-p0-root-61` | 18/p0 | corrected | high | penalty；应税船舶；不缴或者少缴应纳税款 |
| 54 | `external-audit-ff8080816f135f46016f1d0fc5761317-a18-p1-一-62` | 18/p1/一 | corrected | high | penalty；应税船舶；未按照规定申报纳税、领取吨税执照 |
| 55 | `external-audit-ff8080816f135f46016f1d0fc5761317-a18-p2-二-63` | 18/p2/二 | corrected | high | penalty；应税船舶；未按照规定交验吨税执照（或者申请核验吨税执照电子信息）以及提供其他证明文件 |
| 56 | `external-audit-ff8080816f135f46016f1d0fc5761317-a19-p0-root-64` | 19/p0 | corrected | high | procedure；未标明；吨税税款、税款滞纳金、罚款以人民币计算 |
| 57 | `external-audit-ff8080816f135f46016f1d0fc5761317-a20-p0-root-65` | 20/p0 | corrected | high | procedure；未标明；依照有关税收征收管理的法律、行政法规的规定执行 |
| 58 | `external-audit-ff8080816f135f46016f1d0fc5761317-a21-p0-root-66` | 21/p0 | rejected | high | 拒绝：第21条root-66仅为“下列用语的含义”的定义清单引领句，没有独立被定义语词或可适用规范；拒绝该结构实例，定义由root-67—72独立承载。 |
| 59 | `external-audit-ff8080816f135f46016f1d0fc5761317-a21-p1-root-67` | 21/p1 | corrected | high | definition；未标明；净吨位是指由船籍国（地区）政府签发或者授权签发的船舶吨位证明书上标明的净吨位 |
| 60 | `external-audit-ff8080816f135f46016f1d0fc5761317-a21-p2-root-68` | 21/p2 | corrected | high | definition；未标明；非机动船舶是指自身没有动力装置，依靠外力驱动的船舶 |
| 61 | `external-audit-ff8080816f135f46016f1d0fc5761317-a21-p3-root-69` | 21/p3 | corrected | high | definition；未标明；非机动驳船是指在船舶登记机关登记为驳船的非机动船舶 |
| 62 | `external-audit-ff8080816f135f46016f1d0fc5761317-a21-p4-root-70` | 21/p4 | corrected | high | definition；未标明；捕捞、养殖渔船是指在中华人民共和国渔业船舶管理部门登记为捕捞船或者养殖船的船舶 |
| 63 | `external-audit-ff8080816f135f46016f1d0fc5761317-a21-p5-root-71` | 21/p5 | corrected | high | definition；未标明；拖船是指专门用于拖（推）动运输船舶的专业作业船舶 |
| 64 | `external-audit-ff8080816f135f46016f1d0fc5761317-a21-p6-root-72` | 21/p6 | corrected | high | definition；未标明；吨税执照期限是指按照公历年、日计算的期间 |
| 65 | `external-audit-ff8080816f135f46016f1d0fc5761317-a22-p0-root-73` | 22/p0 | corrected | high | effect；未标明；本法自2018年7月1日起施行 |
| 66 | `external-audit-ff8080816f135f46016f1d0fc5761317-a22-p0-root-74` | 22/p0 | corrected | high | effect；未标明；《中华人民共和国船舶吨税暂行条例》同时废止 |
| 67 | `external-audit-ff8080816f135f46016f1d0fc5761317-a22-p24-root-75` | 22/p24 | corrected | high | procedure；未标明；按照发动机功率每千瓦折合净吨位0.67吨；已修正table |
| 68 | `external-audit-ff8080816f135f46016f1d0fc5761317-a22-p24-root-76` | 22/p24 | corrected | high | procedure；未标明；按照发动机功率每千瓦折合净吨位0.05吨；已修正table |
| 69 | `external-audit-ff8080816f135f46016f1d0fc5761317-a22-p24-root-77` | 22/p24 | corrected | high | procedure；未标明；分别按相同净吨位船舶税率的50%计征税款；已修正table |
| 70 | `external-audit-ff8080816f135f46016f1d0fc5761317-a22-row-78` | 22/p17 | corrected | high | effect；未标明；不超过2000净吨船舶适用普通税率12.6/4.2/2.1元每净吨、优惠税率9.0/3.0/1.5元每净吨（分别对应1年、90日、30日执照）；已修正table |
| 71 | `external-audit-ff8080816f135f46016f1d0fc5761317-a22-row-79` | 22/p25 | corrected | high | effect；未标明；超过2000净吨，但不超过10000净吨船舶适用普通税率24.0/8.0/4.0元每净吨、优惠税率17.4/5.8/2.9元每净吨（分别对应1年、90日、30日执照）；已修正table |
| 72 | `external-audit-ff8080816f135f46016f1d0fc5761317-a22-row-80` | 22/p32 | corrected | high | effect；未标明；超过10000净吨，但不超过50000净吨船舶适用普通税率27.6/9.2/4.6元每净吨、优惠税率19.8/6.6/3.3元每净吨（分别对应1年、90日、30日执照）；已修正table |
| 73 | `external-audit-ff8080816f135f46016f1d0fc5761317-a22-row-81` | 22/p39 | corrected | high | effect；未标明；超过50000净吨船舶适用普通税率31.8/10.6/5.3元每净吨、优惠税率22.8/7.6/3.8元每净吨（分别对应1年、90日、30日执照）；已修正table |
| 74 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a1-p0-root-1` | 1/p0 | corrected | high | purpose；未标明；为了保护计算机软件著作权人的权益，调整计算机软件在开发、传播和使用中发生的利益关系，鼓励计算机软件的开发与应用，促进软件产业和国民经济信息化的发展，根据《中华人民共和国著作权法》，制定本条例 |
| 75 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a2-p0-root-2` | 2/p0 | corrected | high | definition；未标明；计算机软件（以下简称软件）是指计算机程序及其有关文档 |
| 76 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a3-p0-root-3` | 3/p0 | rejected | high | 拒绝：第3条root-3仅为“下列用语的含义”的结构引领，没有独立被定义语词；拒绝该引领实例，四项定义由root-4、7、8、10独立承载。 |
| 77 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a3-p1-一-4` | 3/p1/一 | corrected | high | definition；未标明；计算机程序是指为了得到某种结果而可以由计算机等具有信息处理能力的装置执行的代码化指令序列，或者可以被自动转换成代码化指令序列的符号化指令序列或者符号化语句序列 |
| 78 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a3-p1-一-5` | 3/p1/一 | rejected | high | 拒绝：与root-4同span、同定义；root-5仅截取定义后段且自继承，属于重复残片，拒绝并合并至root-4。 |
| 79 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a3-p1-一-6` | 3/p1/一 | corrected | high | definition；未标明；同一计算机程序的源程序和目标程序为同一作品 |
| 80 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a3-p2-二-7` | 3/p2/二 | corrected | high | definition；未标明；文档是指用来描述程序的内容、组成、设计、功能规格、开发情况、测试结果及使用方法的文字资料和图表等，如程序设计说明书、流程图、用户手册等 |
| 81 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a3-p3-三-8` | 3/p3/三 | corrected | high | definition；未标明；软件开发者是指实际组织开发、直接进行开发，并对开发完成的软件承担责任的法人或者其他组织 |
| 82 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a3-p3-三-9` | 3/p3/三 | corrected | high | definition；未标明；软件开发者还包括依靠自己具有的条件独立完成软件开发，并对软件承担责任的自然人 |
| 83 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a3-p4-四-10` | 3/p4/四 | corrected | high | definition；未标明；软件著作权人是指依照本条例的规定，对软件享有著作权的自然人、法人或者其他组织 |
| 84 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a4-p0-root-11` | 4/p0 | corrected | high | effect；软件；软件受本条例保护 |
| 85 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a5-p0-root-12` | 5/p0 | corrected | high | right；中国公民、法人或者其他组织；对其所开发的软件享有著作权 |
| 86 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a5-p1-root-13` | 5/p1 | corrected | high | right；外国人、无国籍人；对其软件享有著作权 |
| 87 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a5-p2-root-14` | 5/p2 | corrected | high | right；外国人、无国籍人；享有受本条例保护的著作权 |
| 88 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a6-p0-root-15` | 6/p0 | corrected | high | effect；未标明；软件著作权的保护不延及开发软件所用的思想、处理过程、操作方法或者数学概念等 |
| 89 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a7-p0-root-16` | 7/p0 | corrected | high | permission；软件著作权人；向国务院著作权行政管理部门认定的软件登记机构办理登记 |
| 90 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a7-p0-root-17` | 7/p0 | corrected | high | effect；软件登记机构；发放的登记证明文件是登记事项的初步证明 |
| 91 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a7-p1-root-18` | 7/p1 | corrected | medium | duty；软件著作权人；缴纳费用 |
| 92 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a7-p1-root-19` | 7/p1 | corrected | high | power；国务院著作权行政管理部门会同国务院价格主管部门；规定软件登记的收费标准 |
| 93 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p0-root-20` | 8/p0 | corrected | high | right；软件著作权人；享有发表权、署名权、修改权、复制权、发行权、出租权、信息网络传播权、翻译权和应当由软件著作权人享有的其他权利 |
| 94 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p1-一-21` | 8/p1/一 | corrected | high | right；软件著作权人；决定软件是否公之于众 |
| 95 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p2-二-22` | 8/p2/二 | corrected | high | right；软件著作权人；表明开发者身份，在软件上署名 |
| 96 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p3-三-23` | 8/p3/三 | corrected | high | right；软件著作权人；对软件进行增补、删节，或者改变指令、语句顺序 |
| 97 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p4-四-24` | 8/p4/四 | corrected | high | right；软件著作权人；将软件制作一份或者多份 |
| 98 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p5-五-25` | 8/p5/五 | corrected | high | right；软件著作权人；以出售或者赠与方式向公众提供软件的原件或者复制件 |
| 99 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p6-六-26` | 8/p6/六 | corrected | high | right；软件著作权人；有偿许可他人临时使用软件 |
| 100 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p7-七-27` | 8/p7/七 | corrected | high | right；软件著作权人；以有线或者无线方式向公众提供软件，使公众可以在其个人选定的时间和地点获得软件 |
