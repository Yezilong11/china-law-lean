# norm-c238 规范实例逐条复核报告

## 一、范围、证据与口径

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c238.jsonl` 全部 **100** 个实例，覆盖《奥林匹克标志保护条例》44 个和《中华人民共和国对外国籍船舶管理规则》56 个。
- 原文：逐条读取两份 `data/normalized/<document-id>.json`；100/100 条 quote 均为对应条文的逐字连续子串，且与 inventory 的 `span.quote` 一致。
- 语义清单：读取 `data/semantic/inventory_v2.json`（当前 `schema_version=3`），核对目标实例的 template、applicability、span、inherited_from、table。两文档分别有 61、96 个规范实例，本片分别覆盖 44、56 个。
- 专家材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。两份报告均未直接涉及本片两份文档；本片同样出现其揭示的“对象/法规文本作主体、动作残片、条件整句自指、列表项错误串联、自引用、可以误作 duty”等系统性缺陷。
- 表格与隔离：两文档目标实例全部 `region=main`、`table={}`；inventory 中两文档 `skipped_fragments` 均为 0，故无需恢复附件/表格碎片。
- 判定粒度：以“主体＋触发条件／例外＋动作＋法律后果＋程序阶段”为最小规则；条件枚举合并入主干，独立职权枚举保留，重复残片拒绝。每行仍对应一个输入 `norm_id`，不新增或删除输入行。
- 官方来源：国家法律法规数据库，URL 见 JSONL `official_url`，与 normalized 的 `source.detail_url` 一致。船舶规则 normalized 的 `effective` 为空，本报告不臆造生效日期，并保留原文“交通部”“港务监督”等历史称名。

## 二、总体统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 84 |
| rejected | 15 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review | 合计 |
|---|---:|---:|---:|---:|---:|
| 奥林匹克标志保护条例 | 1 | 39 | 4 | 0 | 44 |
| 中华人民共和国对外国籍船舶管理规则 | 0 | 45 | 11 | 0 | 56 |

置信度：high 93，medium 7，low 0。

| 字段 | 发生变化的 corrected 实例数 |
|---|---:|
| modality | 46 |
| actor_role | 71 |
| action_key | 68 |
| stage | 20 |
| conditions | 76 |
| exceptions | 4 |
| time_scope | 21 |
| quote | 0（100/100 原文准确） |
| table | 0（100/100 为空且正确） |

修正后模态分布：definition=3，duty=39，effect=7，liability=1，penalty=3，permission=5，procedure=2，prohibition=11，purpose=1，right=13。
修正后阶段分布：execution=8，general=50，investigation=13，pre_decision=4，review=10。

## 三、关键法律判断

1. **第五条两项是定义，不是义务。** “制造或者销售奥林匹克标志”“其他以营利为目的利用奥林匹克标志的行为”仅用于界定商业目的使用，均应继承 `a5-p0-root-13`，不能读作独立禁止。
2. **第十二条处罚与调解须分型。** 罚款两分支均为 penalty，条件分别≥5万元与无／不足5万元；调解是部门依申请的 permission，原 root-40/41 为同句重复残片，拒绝并并入 root-39。
3. **第十三条调查职权与当事人义务不得混主体。** 询问、查阅复制、现场检查、检查物品、查封扣押的权利主体均为市场监督管理部门；当事人仅承担协助义务和不得拒绝、阻挠。
4. **第八条五项情况合并入港务监督职权。** 五个列表项无独立规范谓语，全部拒绝为独立实例，但原文完整保留在 root-16 的择一条件中，避免信息丢失。
5. **第二十条五项活动合并入事先批准义务。** 五个列表项拒绝独立成例；root-41 保留五项择一条件。“进船厂修理的除外”仅豁免烧焊，不豁免甲板明火作业。
6. **例外必须移入 exceptions。** 艇筏救生、航行安全必须鸣放声号、航程不足24小时的替代报告时点、进船厂修理的烧焊，均从条件残片改为完整例外。
7. **法律效果不与行为禁止混同。** 有效期、赔偿计算、免责、施行日期、残奥会参照适用分别用 effect；船舶规则中的船舶灯光影响安全与强光遮蔽、危险货物一般义务与同舱禁止，均不在同一 action_key 中混装。

## 四、拒绝与合并清单

| 输入实例 | 处理 | 合并目标／理由 |
|---|---|---|
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-40` | rejected | 与 external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-39 同句重复，且把“就侵犯奥林匹克标志专”截成动作；真正的调解权限已由 root-39 承载，本实例拒绝。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-41` | rejected | 与 external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-39 同句重复；“的赔偿数额进行调解”不是当事人的独立权利动作，合并入 root-39。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p0-root-44` | rejected | 与 external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p0-root-45 共用同一 quote，原动作“的行为市场监督管理部门”是无独立规范语义的残片；合并入 root-45。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-46` | rejected | 与 external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-47 同句重复，原动作“的行为进行查处时”只是条件残片；列表主干由 root-47 承载。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-17` | rejected | 与 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16 同句重复；该句是港务监督的职权，不是对船舶的独立 prohibition，合并入 root-16。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p1-root-18` | rejected | “处于不适航状态”只是 root-16 职权的择一条件，不独立成规范；已并入 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16 的 conditions。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p2-root-19` | rejected | “违反中华人民共和国的法律或规章”只是 root-16 职权的择一条件，且法律不是主体；已并入 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p3-root-20` | rejected | “发生海损事故”只是 root-16 职权的择一条件，原条件还错承第二项；已并入 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p4-root-21` | rejected | “未缴付款项又未提供适当担保”只是 root-16 职权的择一条件，不是法律主体的动作；已并入 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p5-root-22` | rejected | “其它需要禁止航行的情况”只是 root-16 职权的兜底条件，不是独立 prohibition；已并入 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p1-root-42` | rejected | “拆修锅炉、主机、锚机、舵机、电台”是 external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41 批准义务的择一条件，不独立成规范。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p2-root-43` | rejected | “试航、试车”是 external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41 批准义务的择一条件，不独立成规范。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p3-root-44` | rejected | “放艇(筏)进行救生演习”是 external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41 批准义务的择一条件，不独立成规范。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p4-root-45` | rejected | “烧焊或者在甲板明火作业”是 external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41 的条件项；其“进船厂修理的除外”已并入 root-41 的 exceptions，不再独立成例。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p5-root-46` | rejected | “悬挂彩灯”是 external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41 批准义务的择一条件，原条件错承第四项，应合并入 root-41。 |

拒绝总数 15：奥林匹克条例 4（root-40、41、44、46），船舶规则 11（a8 的 root-17 及五项条件、a20 的五项条件）。所有被拒绝片段均已在保留主干的 conditions/exceptions 或重复主干中覆盖。

## 五、继承修正

本次明确输出 `corrected_inherited_from` 的 corrected 实例共 31 个：

| 实例 | corrected_inherited_from | 说明 |
|---|---|---|
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a5-p5-五-18` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a5-p0-root-13` | 第五条是“商业目的使用”的定义，第（五）项只是定义范围，不是独立义务或禁止；删除序号，继承定义主干 root-13，不再串联第（四）项。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a5-p6-六-19` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a5-p0-root-13` | 第（六）项是定义中的兜底类型，modality 应为 definition；删除序号和整句自指条件，继承 root-13。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a9-p1-root-25` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a9-p0-root-24` | 动作仅保留办理续展手续；12个月申请窗口和10年续展效力移入 time_scope，并继承 root-24 的有效期主干。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a9-p1-root-26` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a9-p1-root-25` | 公告主体是国务院知识产权主管部门，不是泛称“国务院”；本义务以续展为上下文，继承 root-25。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a10-p0-root-28` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a10-p0-root-27` | 披露义务主体是权利人；条件应落在权利人已经许可他人使用，而不是被许可人取得许可这一前句条件。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a10-p1-root-29` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a10-p0-root-27` | 义务主体由权利人改为被许可人；合同约定的种类、项目、时限和地域既是行为边界，也将时限单独记入 time_scope。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-32` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-31` | 诉讼主体须补全为权利人或者利害关系人；删除动作尾部连接词“也”，救济模态用 right，条件保留协商不成和侵权纠纷。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-33` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-31` | 人民法院是审判机关，不是请求处理的权利主体；主体改为权利人或者利害关系人，请求行政处理阶段为 execution。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-35` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-34` | “可以并处”是处罚裁量而非单纯许可；本分支只适用于违法经营额5万元以上，原条件漏掉侵权成立前提，动作还混入另一罚款分支。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-36` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-34` | 本分支条件是无违法经营额或不足5万元，不能继承“5万元以上”； modality 应为 penalty，并补侵权成立前提。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-42` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-39` | 删除条件中的主体残留，诉讼以调解不成为前提；救济模态用 right，并继承调解 root-39。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p2-一-48` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-47` | 询问和调查职权主体是市场监督管理部门，不是当事人；补足动作对象并继承列表主干 root-47。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p3-二-49` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-47` | 查阅、复制权属市场监督管理部门，不是 other；删除序号和整句自指条件，继承 root-47。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p4-三-50` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-47` | 现场检查主体是市场监督管理部门，当事人只是场所涉嫌关联人；补全动作并删除截断条件。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p5-四-51` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-47` | 检查物品是独立调查职权，不是 other；主体改为市场监督管理部门并继承列表主干。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p5-四-52` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-47` | 查封、扣押主体是市场监督管理部门；必须保留“有证据证明是侵权物品”的特别前提，不能仅继承第（四）项检查物品条件。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p6-root-53` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-47` | 义务主体当事人正确；条件删去主体残留，仅保留部门依法行使职权，并继承前款职权列表主干。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p6-root-54` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-47` | 禁止主体和动作正确；条件删去主体残留，并继承前款职权列表主干。 |
| `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a15-p1-root-58` | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a15-p0-root-56` | 这是销售者免责法律效果，不是 right；误承的“难以确定赔偿数额”条件必须删除，改列不知道、合法取得证明和说明提供者三项要件。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a3-p0-root-6` | `external-audit-ff8080816f3e98bd016f4241e4b20407-a3-p0-root-5` | 报告主体继承前句船长或船舶所有人；条件只保留到港时间变化，随时作为 time_scope。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a3-p0-root-7` | `external-audit-ff8080816f3e98bd016f4241e4b20407-a3-p0-root-5` | 义务主体不是外轮代理公司；保留特殊事由和临时进港或者返航条件，事先作为时限。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a5-p0-root-11` | `[]` | 出口报告和查验许可属于离港前程序；原 inherited_from 错接进口抵港句，应清除。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a6-p0-root-13` | `[]` | 许可仅在危急情况下成立；原动作“使用但在使用后”混入下一义务，主体补为船舶，并清除自引用。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a6-p0-root-14` | `external-audit-ff8080816f3e98bd016f4241e4b20407-a6-p0-root-13` | 报告义务主体承接前句为船舶；条件改为实际使用信号设备，时限为使用后，不再自引用或错误继承武器封存句。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16` | `[]` | 权力主体是港务监督；五项情况是择一触发条件，应合并入主干。原自引用清除，阶段改为 execution。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p2-root-29` | `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p1-root-28` | 主体是船舶，不是公司；删除序号和整句自指条件，及时作为时限并继承 root-28。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p3-root-30` | `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p1-root-28` | 遵守规定、接受检查询问和听从指挥的主体是船舶，不是当地部门；继承港口外避风列表主干。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p4-root-31` | `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p1-root-28` | 禁止登陆主体是船上人员；删除序号，补全港口外避风和未经批准两项条件。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p4-root-32` | `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p1-root-28` | 装卸货物与登陆是两项独立禁止，主体均为船上人员；条件补全港口外避风和未经批准。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a14-p0-root-33` | `[]` | 值班义务主体是船舶；原动作混入下一紧急情形的船员主体，且 inherited_from 自引用，应清除。 |
| `external-audit-ff8080816f3e98bd016f4241e4b20407-a25-p0-root-53` | `[]` | 报告义务主体是船舶；条件仅保留需要试笛，事先作为时限；与禁止随意鸣号不是同一规范，清除错误继承。 |

重点清除自引用：船舶规则 `a6-p0-root-13`、`a8-p0-root-16`、`a14-p0-root-33`；清除无关继承：`a5-p0-root-11`、`a25-p0-root-53`。定义列表、调查职权列表、港口外避风列表均直接继承同条主干，不再逐项串联。

## 六、工程补充分拆建议（不改变本片100行覆盖）

- 奥林匹克条例第八条：权利人提交义务与知识产权主管部门公告义务应拆为两个实例；本片仅有一个输入实例，故公告暂记 consequence。
- 奥林匹克条例第十二条 root-31：侵权 effect 与协商 procedure 可在支持多后果时再拆；本片以协商为动作、侵权为 consequence。
- 奥林匹克条例第九条 root-25：续展申请 permission 与续展有效期 effect 可再拆；本片用 time_scope 完整保留两种期间。
- 船舶规则第三条 root-5：进口申请批准与到港报告宜拆为两个 duty；本片保留复合动作并分别记录时限。
- 船舶规则第九条 root-23：危害国家安全和权益的 prohibition 与遵守海峡水道航线禁航区规定的 duty 应拆开。
- 船舶规则第十八条 root-39：灯光影响安全的 prohibition 与强灯光遮蔽 duty 应拆开。
- 船舶规则第二十三条 root-49：白天悬挂船籍国国旗与进出港口、移泊时加挂信号，触发条件不同，宜拆为两项 duty。
- 船舶规则第二十四条 root-50：注意港口信号台呼号和信号，与使用视觉信号时遵守沿海港口信号规定，触发条件不同，宜拆为两项 duty。
- 船舶规则第二十七条 root-55：悬挂信号、遵守危险货物运输规定、采取安全措施、性能相抵触货物不许混装、爆炸物与发火物／易燃物不得同舱，应拆为多项义务／禁止。
- 船舶规则第二十八条 root-56：原文第二句“出口船舶载运上述危险货物，应在开始装载的三天以前，申请办理签证，经许可后才可装运”未进入本100条切片，应作为独立出口签证 duty 补抽；本行只修正第一句。

## 七、逐条裁决表

> 实例 ID 保留完整形式；完整 corrected_template/applicability 和 evidence 见同目录 `norm-c238.jsonl`。

| # | 文档 | 实例 | 裁决 | 修正要点 |
|---:|---|---|---|---|
| 1 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a5-p5-五-18` | corrected | definition / 未标明 / 制造或者销售奥林匹克标志 / general |
| 2 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a5-p6-六-19` | corrected | definition / 未标明 / 其他以营利为目的利用奥林匹克标志的行为 / general |
| 3 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a6-p0-root-20` | corrected | procedure / 未标明 / 依照《中华人民共和国反不正当竞争法》处理 / execution |
| 4 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a7-p0-root-21` | corrected | duty / 国务院市场监督管理部门、知识产权主管部门 / 负责全国的奥林匹克标志保护工作 / general |
| 5 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a7-p1-root-22` | corrected | duty / 县级以上地方市场监督管理部门 / 负责本行政区域内的奥林匹克标志保护工作 / general |
| 6 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a8-p0-root-23` | corrected | duty / 奥林匹克标志权利人 / 将奥林匹克标志提交国务院知识产权主管部门 / general |
| 7 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a9-p0-root-24` | corrected | effect / 未标明 / 奥林匹克标志有效期为10年 / general |
| 8 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a9-p1-root-25` | corrected | permission / 奥林匹克标志权利人 / 办理续展手续 / general |
| 9 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a9-p1-root-26` | corrected | duty / 国务院知识产权主管部门 / 对续展的奥林匹克标志予以公告 / general |
| 10 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a10-p0-root-27` | corrected | duty / 奥林匹克标志使用人 / 订立使用许可合同 / general |
| 11 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a10-p0-root-28` | corrected | duty / 奥林匹克标志权利人 / 及时披露许可使用信息 / general |
| 12 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a10-p1-root-29` | corrected | duty / 被许可人 / 在许可合同约定范围内使用奥林匹克标志 / general |
| 13 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a11-p0-root-30` | corrected | permission / 已经依法使用奥林匹克标志的人 / 在原有范围内继续使用奥林匹克标志 / general |
| 14 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-31` | corrected | procedure / 当事人 / 协商解决侵犯奥林匹克标志专有权的纠纷 / review |
| 15 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-32` | corrected | right / 奥林匹克标志权利人或者利害关系人 / 向人民法院提起诉讼 / review |
| 16 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-33` | corrected | right / 奥林匹克标志权利人或者利害关系人 / 请求市场监督管理部门处理 / execution |
| 17 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-34` | corrected | penalty / 市场监督管理部门 / 责令立即停止侵权行为，没收、销毁侵权商品和工具 / execution |
| 18 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-35` | corrected | penalty / 市场监督管理部门 / 并处违法经营额5倍以下的罚款 / execution |
| 19 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-36` | corrected | penalty / 市场监督管理部门 / 并处25万元以下的罚款 / execution |
| 20 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-37` | corrected | right / 当事人 / 申请行政复议 / review |
| 21 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-38` | confirmed_correct | modality=permission、actor=当事人、动作、条件和 review 阶段均符合原文；quote 逐字准确，无需修正。 |
| 22 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-39` | corrected | permission / 进行处理的市场监督管理部门 / 就侵犯奥林匹克标志专有权的赔偿数额进行调解 / review |
| 23 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-40` | rejected | 与 external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-39 同句重复，且把“就侵犯奥林匹克标志专”截成动作；真正的调解权限已由 root-39 承载，本实例拒绝。 |
| 24 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-41` | rejected | 与 external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-39 同句重复；“的赔偿数额进行调解”不是当事人的独立权利动作，合并入 root-39。 |
| 25 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p0-root-42` | corrected | right / 当事人 / 依照《中华人民共和国民事诉讼法》向人民法院提起诉讼 / review |
| 26 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a12-p1-root-43` | corrected | liability / 利用奥林匹克标志进行诈骗等活动的人 / 依法追究刑事责任 / review |
| 27 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p0-root-44` | rejected | 与 external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p0-root-45 共用同一 quote，原动作“的行为市场监督管理部门”是无独立规范语义的残片；合并入 root-45。 |
| 28 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p0-root-45` | corrected | right / 市场监督管理部门 / 依法查处侵犯奥林匹克标志专有权的行为 / investigation |
| 29 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-46` | rejected | 与 external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-47 同句重复，原动作“的行为进行查处时”只是条件残片；列表主干由 root-47 承载。 |
| 30 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p1-root-47` | corrected | right / 市场监督管理部门 / 行使查处涉嫌侵权行为的调查职权 / investigation |
| 31 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p2-一-48` | corrected | right / 市场监督管理部门 / 询问有关当事人并调查相关情况 / investigation |
| 32 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p3-二-49` | corrected | right / 市场监督管理部门 / 查阅、复制与侵权活动有关的资料 / investigation |
| 33 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p4-三-50` | corrected | right / 市场监督管理部门 / 对涉嫌侵权活动的场所实施现场检查 / investigation |
| 34 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p5-四-51` | corrected | right / 市场监督管理部门 / 检查与侵权活动有关的物品 / investigation |
| 35 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p5-四-52` | corrected | right / 市场监督管理部门 / 对有证据证明属于侵权物品予以查封或者扣押 / investigation |
| 36 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p6-root-53` | corrected | duty / 当事人 / 予以协助、配合 / investigation |
| 37 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a13-p6-root-54` | corrected | prohibition / 当事人 / 拒绝、阻挠 / investigation |
| 38 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a14-p0-root-55` | corrected | right / 海关 / 参照海关法及知识产权海关保护条例规定的权限和程序查处 / investigation |
| 39 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a15-p0-root-56` | corrected | effect / 未标明 / 确定侵犯奥林匹克标志专有权的赔偿数额 / review |
| 40 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a15-p0-root-57` | corrected | effect / 未标明 / 参照奥林匹克标志许可使用费合理确定赔偿数额 / review |
| 41 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a15-p1-root-58` | corrected | effect / 销售者 / 不承担赔偿责任 / review |
| 42 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a16-p0-root-59` | corrected | effect / 未标明 / 依照其他法律、行政法规获得保护 / general |
| 43 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a17-p0-root-60` | corrected | effect / 未标明 / 对残奥会有关标志的保护参照本条例执行 / general |
| 44 | 奥林匹克条例 | `external-audit-ff8080816f3e98bd016f423fc6ee03e1-a18-p0-root-61` | corrected | effect / 未标明 / 本条例自2018年7月31日起施行 / general |
| 45 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a1-p0-root-1` | corrected | purpose / 国务院 / 制定本规则 / general |
| 46 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a2-p0-root-2` | corrected | duty / 外国籍船舶 / 遵守本规则以及中华人民共和国一切有关法令、规章和规定 / general |
| 47 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a2-p0-root-3` | corrected | duty / 船舶 / 接受港务监督检查 / investigation |
| 48 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a2-p1-root-4` | corrected | definition / 未标明 / 沿海水域是指属于中华人民共和国的内水和领海以及国家规定的管辖水域 / general |
| 49 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a3-p0-root-5` | corrected | duty / 船长或船舶所有人 / 办理进口申请批准手续并报告预计到港情况 / pre_decision |
| 50 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a3-p0-root-6` | corrected | duty / 船长或船舶所有人 / 随时报告预计到港时间变化 / general |
| 51 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a3-p0-root-7` | corrected | duty / 船长或船舶所有人 / 事先向港务监督报告临时进港或者返航 / general |
| 52 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a4-p0-root-8` | corrected | duty / 船舶 / 由港务监督指派引航员引航 / general |
| 53 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a4-p0-root-9` | corrected | duty / 船舶 / 按照《海港引航工作规定》办理引航具体事项 / general |
| 54 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a5-p0-root-10` | corrected | duty / 船舶 / 呈报进口报告书及有关表报，交验船舶证书及文书并接受检查 / investigation |
| 55 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a5-p0-root-11` | corrected | duty / 船舶 / 呈报出口报告书及有关表报，经检查取得出口许可证后出口 / pre_decision |
| 56 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a6-p0-root-12` | corrected | duty / 港务监督 / 对船舶上的武器、弹药予以封存 / execution |
| 57 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a6-p0-root-13` | corrected | permission / 船舶 / 使用无线电报发射机、无线电话发射机、火箭信号、火焰信号、信号枪 / general |
| 58 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a6-p0-root-14` | corrected | duty / 船舶 / 向港务监督报告 / general |
| 59 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a7-p0-root-15` | corrected | prohibition / 未标明 / 射击、游泳、钓鱼、鸣放鞭炮或焰火以及其它危及港口安全秩序的行为 / general |
| 60 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16` | corrected | right / 港务监督 / 禁止船舶出港或者令其停航、改航、返航 / execution |
| 61 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-17` | rejected | 与 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16 同句重复；该句是港务监督的职权，不是对船舶的独立 prohibition，合并入 root-16。 |
| 62 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p1-root-18` | rejected | “处于不适航状态”只是 root-16 职权的择一条件，不独立成规范；已并入 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16 的 conditions。 |
| 63 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p2-root-19` | rejected | “违反中华人民共和国的法律或规章”只是 root-16 职权的择一条件，且法律不是主体；已并入 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16。 |
| 64 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p3-root-20` | rejected | “发生海损事故”只是 root-16 职权的择一条件，原条件还错承第二项；已并入 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16。 |
| 65 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p4-root-21` | rejected | “未缴付款项又未提供适当担保”只是 root-16 职权的择一条件，不是法律主体的动作；已并入 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16。 |
| 66 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p5-root-22` | rejected | “其它需要禁止航行的情况”只是 root-16 职权的兜底条件，不是独立 prohibition；已并入 external-audit-ff8080816f3e98bd016f4241e4b20407-a8-p0-root-16。 |
| 67 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a9-p0-root-23` | corrected | prohibition / 船舶 / 进行危害中华人民共和国安全和权益的活动 / general |
| 68 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a10-p0-root-24` | corrected | prohibition / 船舶 / 以危及其它船舶和港口设施安全的速度航行 / general |
| 69 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a11-p0-root-25` | corrected | prohibition / 船舶附属的艇(筏) / 在港内航行 / general |
| 70 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a12-p0-root-26` | corrected | prohibition / 船舶 / 伸出舷外 / general |
| 71 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p0-root-27` | corrected | duty / 船舶 / 向港务监督申请批准并在指定地点避风 / general |
| 72 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p1-root-28` | corrected | duty / 船舶 / 办理申请批准手续并遵守避风或者临时停泊规定 / general |
| 73 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p2-root-29` | corrected | duty / 船舶 / 及时向就近的港务监督报告抛锚时间、位置和驶离时间 / general |
| 74 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p3-root-30` | corrected | duty / 船舶 / 遵守当地有关部门的规定，接受检查和询问并听从指挥 / investigation |
| 75 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p4-root-31` | corrected | prohibition / 船上人员 / 登陆 / general |
| 76 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a13-p4-root-32` | corrected | prohibition / 船上人员 / 装卸货物 / general |
| 77 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a14-p0-root-33` | corrected | duty / 船舶 / 留有足以保证船舶安全操纵的船员值班 / general |
| 78 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a14-p0-root-34` | corrected | duty / 全体船员 / 立即回船采取防范、应急等措施 / general |
| 79 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a15-p0-root-35` | corrected | duty / 船舶 / 设置稳固并有栏杆或者攀索的舷梯 / general |
| 80 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a15-p0-root-36` | corrected | duty / 船舶 / 使用牢固安全的软梯并在夜间提供足够照明 / general |
| 81 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a16-p0-root-37` | corrected | duty / 船舶 / 注意尾部周围环境并在不危及其他船舶和港口设施安全的情况下活车 / general |
| 82 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a17-p0-root-38` | corrected | duty / 船舶 / 给出水口加盖复罩 / general |
| 83 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a18-p0-root-39` | corrected | prohibition / 船舶 / 影响其他船舶的航行安全 / general |
| 84 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a19-p0-root-40` | corrected | duty / 船舶 / 为装卸操作提供安全良好的条件并确保装卸设备合格 / general |
| 85 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41` | corrected | duty / 船舶 / 事先向港务监督申请批准 / pre_decision |
| 86 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p1-root-42` | rejected | “拆修锅炉、主机、锚机、舵机、电台”是 external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41 批准义务的择一条件，不独立成规范。 |
| 87 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p2-root-43` | rejected | “试航、试车”是 external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41 批准义务的择一条件，不独立成规范。 |
| 88 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p3-root-44` | rejected | “放艇(筏)进行救生演习”是 external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41 批准义务的择一条件，不独立成规范。 |
| 89 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p4-root-45` | rejected | “烧焊或者在甲板明火作业”是 external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41 的条件项；其“进船厂修理的除外”已并入 root-41 的 exceptions，不再独立成例。 |
| 90 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p5-root-46` | rejected | “悬挂彩灯”是 external-audit-ff8080816f3e98bd016f4241e4b20407-a20-p0-root-41 批准义务的择一条件，原条件错承第四项，应合并入 root-41。 |
| 91 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a21-p0-root-47` | corrected | duty / 船舶 / 采取严密安全措施并悬挂港口规定的信号 / general |
| 92 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a22-p0-root-48` | corrected | duty / 船舶 / 遵守港务监督关于移泊或者提前、推迟开航的决定 / execution |
| 93 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a23-p0-root-49` | corrected | duty / 船舶 / 悬挂船籍国国旗并加挂船名呼号旗和港口规定的有关信号 / general |
| 94 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a24-p0-root-50` | corrected | duty / 船舶 / 注意港口信号台的呼号和信号并遵守沿海港口信号规定 / general |
| 95 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a24-p0-root-51` | corrected | duty / 船舶 / 依照《国际信号规则》办理沿海港口未曾规定的信号 / general |
| 96 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a25-p0-root-52` | corrected | prohibition / 船舶 / 随意鸣放声号 / general |
| 97 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a25-p0-root-53` | corrected | duty / 船舶 / 事先向港务监督报告试笛 / general |
| 98 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a26-p0-root-54` | corrected | duty / 船舶 / 遵守《关于外轮使用甚高频无线电话暂行办法》 / general |
| 99 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a27-p0-root-55` | corrected | prohibition / 船舶 / 将爆炸物品与发火物、易燃物品装载于同一舱内 / general |
| 100 | 船舶规则 | `external-audit-ff8080816f3e98bd016f4241e4b20407-a28-p0-root-56` | corrected | duty / 船舶 / 列具危险货物信息、附具性质说明书并申请办理签证 / pre_decision |

## 八、校验与限制

- 程序化校验：100 行输入与 100 行输出 ID 完全一致、无重复、无遗漏；84 个 corrected template ID 唯一；template 与 applicability 的 actor/stage/priority 一致；所有 corrected_inherited_from 均指向 inventory 已有实例且无自引用。
- quote：100/100 为 normalized 对应条文连续子文，无需 corrected_quote；table：100/100 为空且正确；skipped_fragments：两文档均为 0。
- 受每行对应一个输入实例的格式约束，对复合规范采用“主动作＋consequence／time_scope”保留全部内容，并单列工程补充分拆建议；未擅自增加第101行。
- 置信度 medium 主要用于条文未明示处理主体、立法目的主体推断，以及复合规范拆分边界；这些均不涉及原文真实性或 quote 偏差。
- 本轮只写 `reviews/round2/norm-review/results/norm-c238.jsonl` 和 `norm-c238.md`，未修改 inventory、黄金集、normalized 原文或源码。
