# 规范实例复核报告：norm-c190

## 一、范围与依据

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c190.jsonl`，共 **100** 条，顺序与 `norm_id` 全部保留。
- 文档A：`data/normalized/external-audit-ff8080816f3cbb3c016f40dd9c260826.json`《中国公民往来台湾地区管理办法》第16—41条，51条，实例尾号51—101。
- 文档B：`data/normalized/external-audit-ff8080816f3cbb3c016f40dea19f087a.json`《医疗废物管理条例》第1—20条，49条，实例尾号1—49。
- 语义基线：`data/semantic/inventory_v2.json`（schema_version=3）。100/100 norm_id 均在清单命中；compact切片与清单的模态、主体、动作、阶段、条件文本、例外、期间、继承、引文语义一致。
- 程序校验：100/100 原始引文与对应 normalized 条文及 inventory `span.quote` 逐字一致；100条均为 `region=main`、`table={}`。两份文档均不在 skipped-fragments 报告的15份文档清单中。
- 已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两份报告不直接覆盖本批文档；本复核沿用其“主体＋触发条件＋动作/效果＋阶段＋例外”粒度、反对对象冒充主体、反对条号/连接词残片、反对自引用条件与虚假继承、责任须保留触发行为等原则。
- 官方法源：[中国公民往来台湾地区管理办法](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40dd9c260826)；[医疗废物管理条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40dea19f087a)。
- 本轮只写入指定的 `norm-c190.jsonl` 与本报告，未修改 inventory、黄金集、源码或 normalized 原文。

## 二、统计

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 90 |
| rejected | 9 |
| needs_legal_review | 0 |
| 合计 | 100 |

| confidence | 数量 |
|---|---:|
| high | 92 |
| medium | 8 |
| low | 0 |

修正字段数量（仅统计90条 corrected，同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 33 |
| actor_role | 62 |
| action_key | 60 |
| stage | 44 |
| conditions | 60 |
| exceptions | 1 |
| time_scope | 18 |
| inherited_from | 26 |
| consequence | 14 |
| priority | 1 |
| quote | 7 |

修正后模态分布：definition=4、duty=42、effect=5、liability=2、other=2、penalty=8、permission=9、power=1、procedure=4、prohibition=9、purpose=1、right=3。

修正后阶段分布：decision=5、execution=43、general=28、investigation=6、review=2、service=6。

## 三、核心裁决

1. **列举条件项拒绝并合并**：《台湾办法》第19条五项不予批准事由、第21条四项阻止出境入境事由均无独立动作，9条实例拒绝独立成规范，分别并入 root-56、root-64；两个主干的 corrected_quote 扩展至全部列举项，条件以“有下列情形之一”保留择一关系。
2. **主体绑定纠错**：台湾居民、被处罚人、边防检查站、公安部、两类医疗废物机构、卫生/环境保护主管部门等取代“机构、国家、政府、部门、公民、人员、法律”等错绑或过泛角色；条文省略的处罚/发证主体保留“未标明”，不猜造机关。
3. **模态与效果分层**：处罚条款由 permission/other 改为 penalty；合法效果、证件有效期、申请受限、施行日期使用 effect；解释权使用 power；条件性水陆运输使用 permission+exception；“可以批准入境”属于第19条拒绝规则的例外权限。
4. **复合动作拆分**：第36条“申请复议”与“上一级公安机关作出最后裁决”主体和动作不同，root-91 仅承载被处罚人的复议申请权，最后裁决须另建规范；第12条登记义务与登记内容义务由 root-21/root-22 分担；第17条建设贮存设施与禁止露天存放由 root-39/root-40 分担。
5. **条件、例外与期间**：删除定义全文、条号、主体残留和整句自引用；第19条但书、第15条水陆运输例外单独保留；24/72小时、入境前、有效期、15日、6个月、每逾期1日、2天、至少3年、定期、及时等进入 time_scope。
6. **继承关系重建**：仅继承真实语义 antecedent，如第18条换发承root-54、第32条后款承root-84、第33条情节严重和直接责任人员处罚承root-86、第36条起诉承root-91、第37条立即遣送承root-93、第38条刑责承root-95，以及医疗废物条例各同条承句。清除水陆运输例外向后续独立禁止的错误扩散。
7. **表格与碎片**：本批无表内规范、无附件误隔离；所有 table metadata 正确，无需 corrected_table。

## 四、引文调整（7条）

| # | norm_id | 调整 |
|---:|---|---|
| 6 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56` | 扩展至第19条第五项，保留全部不予批准事由；但书仍由root-62承载。 |
| 14 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p0-root-64` | 扩展至第21条第四项，保留全部阻止事由。 |
| 41 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a36-p0-root-91` | 收窄至复议申请，拆出“上一级公安机关作出最后裁决”。 |
| 72 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a12-p0-root-21` | 收窄至“应当对医疗废物进行登记”。 |
| 73 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a12-p0-root-22` | 收窄至“登记内容应当包括……等项目”。 |
| 90 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a17-p0-root-39` | 收窄至“应当建立……设施、设备”。 |
| 91 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a17-p0-root-40` | 收窄至“不得露天存放医疗废物”。 |

## 五、拆分、合并与拒绝清单

### 5.1 拒绝并合并（9条）

| norm_id | 并入 |
|---|---|
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p1-一-57` | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56` |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p2-二-58` | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56` |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p3-三-59` | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56` |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p4-四-60` | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56` |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p5-五-61` | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56` |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p1-一-65` | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p0-root-64` |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p2-二-66` | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p0-root-64` |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p3-三-67` | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p0-root-64` |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p4-四-68` | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p0-root-64` |

### 5.2 必须新增的拆分实例

- `external-audit-ff8080816f3cbb3c016f40dd9c260826-a36-p0-root-91`：本实例 corrected 为“被处罚人在15日内申请复议”；同句“由上一级公安机关作出最后的裁决”须另建 `procedure/duty / 上一级公安机关 / 作出最后的裁决 / review` 实例，不能再与复议申请共用一个主体或动作。

### 5.3 已由现有实例分担的拆分

- 医疗废物条例第12条：root-21=登记义务，root-22=登记内容义务，root-23=登记资料至少保存3年。
- 医疗废物条例第17条：root-39=建立贮存设施设备，root-40=禁止露天存放，root-41=禁止贮存超过2天。

## 六、工程修复清单

| 优先级 | 问题 | 修复建议 | 本批证据 |
|---|---|---|---|
| P0 | 列举条件项误升格为独立规范 | 对“有下列情形之一”下属无独立动作项目拒绝独立实例，并入主干并保留择一条件 | 第19条5项、第21条4项 |
| P0 | 对象/规范来源冒充主体 | 禁止把国家安全、法律、政府主管部门、包装物、人员等对象自动绑定为actor | root-58/59/60/61、root-26/88等 |
| P0 | 处罚“可以”误判为行为人权限 | “可以单处/并处罚款”在处罚句中应标penalty，主体为处罚机关；行为人只进入触发条件 | 第30—35条 |
| P0 | 同句多主体/多动作未拆分 | 至少按“复议申请—最终裁决”“登记—登记内容”“建设—禁止”拆分 | root-91、root-21/22、root-39/40 |
| P1 | action_key保留条号、整句或残片 | 去除条号/序号/连接词，提取完整动作；禁止仅留“超过2天”“登记内容”等残片 | 第22—25、40条，医疗废物第12、17条 |
| P1 | 条件自引用或错承 | 定义/目的/适用范围不得整句重复入conditions；只保留真实触发和前提 | 第19、21、36条，医疗废物第1—4条 |
| P1 | 例外与权限混淆 | 但书“治病……除外”标exception；水陆运输“方可通过”标permission+exception，批准和措施作为条件 | root-62、医疗废物root-33 |
| P1 | time_scope拆碎或漏标 | 日期保留完整“1992年5月1日起”；相对期间、上限、定期/及时进入time_scope | 第41条、第16/18/36条，医疗废物第10/12/17条 |
| P1 | inherited_from链式误继承 | 独立分句清空继承；同条承句直接指向真实主干，不沿列举项逐项串联 | 第21条、第32条、医疗废物第15条 |
| P1 | 阶段过泛或关键词误判 | 处罚/遣送/执行用execution，复议诉讼用review，证件/报告通报用service，监督用investigation，决定用decision | 第26/27/36—39条，医疗废物第5/10/13条 |

## 七、需仲裁清单（8条，medium）

本轮没有 `needs_legal_review`：以下均为条文可确定但建模口径需统一的项，不是实体法疑义。

| norm_id | 当前处理 | 仲裁点 |
|---|---|---|
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a26-p0-root-76` | permission / 未标明 / 补发旅行证件 / service | 补发机关条文省略，是否允许据上下文补为原发证公安机关。 |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a27-p0-root-78` | permission / 未标明 / 允许重新申请或发一次有效出境证件 / service | 处置机关省略，且“允许重新申请”与“发给证件”是否需再拆为两个择一权限。 |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a28-p0-root-79` | effect / 未标明 / 吊销或宣布作废 / decision | 被动“应当予以吊销”是处罚义务还是证件法律效果；本报告按effect处理。 |
| `external-audit-ff8080816f3cbb3c016f40dd9c260826-a36-p0-root-91` | permission / 被处罚人 / 申请复议 / review | 同句最终裁决必须新增实例；若系统不支持增行，需先完成拆分再合入。 |
| `external-audit-ff8080816f3cbb3c016f40dea19f087a-a4-p2-root-9` | duty / 国家 / 对边远贫困地区设施建设给予支持 / general | 政策支持条款是否保留other而非duty。 |
| `external-audit-ff8080816f3cbb3c016f40dea19f087a-a7-p0-root-14` | duty / 两类机构 / 建立责任制 / execution；代表身份入consequence | 法定代表人“切实履行职责”是否另拆为代表义务。 |
| `external-audit-ff8080816f3cbb3c016f40dea19f087a-a15-p2-root-33` | permission / 未标明 / 通过水路运输 / execution；priority=exception | 有条件例外应整体标permission，还是拆出“须经批准并采取措施”的duty。 |
| `external-audit-ff8080816f3cbb3c016f40dea19f087a-a16-p1-root-37` | duty / 未标明 / 包装物容器设置警示标识说明 / execution | 包装物容器要求未明示履责主体，是否应补医疗卫生机构或生产者。 |

## 八、逐条复核

| # | norm_id | 判定 | 纠正后模态/主体/动作/阶段 | 置信度 | 证据与理由 |
|---:|---|---|---|---:|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a16-p0-root-51` | corrected | duty / 台湾居民本人或者亲友 / 到当地公安派出所或者户籍办公室办理暂住登记手续 / general | high | 《中国公民往来台湾地区管理办法》第16条：“由本人或者亲友”表明办理暂住登记是强制义务；主体不是机构，24小时与农村72小时均应保留，原条件整句自引用应清除。 |
| 2 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a17-p0-root-52` | corrected | duty / 台湾居民 / 在入境前向公安部出入境管理局派出的或者委托的有关机构提出申请，或者经由大陆亲属向拟定居地的市、县公安局提出申请 / general | high | 《中国公民往来台湾地区管理办法》第17条：申请主体是台湾居民；两种申请路径是择一关系，保留在同一条完整动作中，不能把“在入境前”仅留在动作而漏掉时间范围。 |
| 3 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a17-p0-root-53` | corrected | duty / 公安机关 / 发给定居证明 / service | high | 《中国公民往来台湾地区管理办法》第17条：批准定居后发证是公安机关的法定职责，不是无模态other；批准是条件，发证属证件服务阶段。 |
| 4 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a18-p0-root-54` | corrected | duty / 台湾居民 / 在所持旅行证件有效期之内按期离境 / execution | high | 《中国公民往来台湾地区管理办法》第18条：义务主体是来大陆的台湾居民；原主体未标明，且旅行证件有效期应进入time_scope。 |
| 5 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a18-p0-root-55` | corrected | duty / 台湾居民 / 向市、县公安局申请换发 / general | high | 《中国公民往来台湾地区管理办法》第18条：本句主体承前为台湾居民；两项条件须同时满足，继承前句主体上下文但不继承离境动作。 |
| 6 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56` | corrected | procedure / 未标明 / 不予批准 / decision | high | 《中国公民往来台湾地区管理办法》第19条：本条主干是不予批准的决定规则，五项是择一条件而非独立规范；批准机关条文中省略，保留未标明，阶段为decision。引文扩展至第五项，末句例外另由root-62承载。 |
| 7 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p1-一-57` | rejected | 拒绝独立实例；并入 external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56 | high | 《中国公民往来台湾地区管理办法》第19条：第（一）项仅是不予批准的择一事由，没有独立动作；拒绝独立实例并合并入root-56，由扩展引文和择一条件保留。 |
| 8 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p2-二-58` | rejected | 拒绝独立实例；并入 external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56 | high | 《中国公民往来台湾地区管理办法》第19条：第（二）项仅是不予批准的择一事由，“国家安全”不是行为主体；拒绝独立实例并合并入root-56。 |
| 9 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p3-三-59` | rejected | 拒绝独立实例；并入 external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56 | high | 《中国公民往来台湾地区管理办法》第19条：第（三）项仅是不予批准的择一事由，“国家”不是主体；拒绝独立实例并合并入root-56。 |
| 10 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p4-四-60` | rejected | 拒绝独立实例；并入 external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56 | high | 《中国公民往来台湾地区管理办法》第19条：第（四）项仅列患者情形，原条件还错成泛称“有下列情形之一”；拒绝独立实例并合并入root-56。 |
| 11 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p5-五-61` | rejected | 拒绝独立实例；并入 external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p0-root-56 | high | 《中国公民往来台湾地区管理办法》第19条：第（五）项仅列其他法定不予批准情形，“法律”不是主体；拒绝独立实例并合并入root-56。 |
| 12 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a19-p6-root-62` | corrected | permission / 未标明 / 批准入境 / decision | high | 《中国公民往来台湾地区管理办法》第19条：这是对第19条不予批准规则的但书例外，不是以“法律”为主体的权限；治病或其他特殊原因是批准条件，批准机关省略，继承root-56。 |
| 13 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a20-p0-root-63` | corrected | duty / 大陆居民和台湾居民 / 向开放的或者指定的出入境口岸边防检查站出示证件，填交出境、入境登记卡，接受查验 / investigation | high | 《中国公民往来台湾地区管理办法》第20条：条文明确两类往来主体，不能标未标明；出示证件、填交登记卡和接受查验是同一边境查验义务，investigation阶段正确。 |
| 14 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p0-root-64` | corrected | right / 边防检查站 / 阻止出境、入境 / investigation | high | 《中国公民往来台湾地区管理办法》第21条：有权阻止出境、入境的主体是边防检查站；四项是择一触发条件，拒绝把条件项升格为独立规范，引文扩展至第四项。 |
| 15 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p1-一-65` | rejected | 拒绝独立实例；并入 external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p0-root-64 | high | 《中国公民往来台湾地区管理办法》第21条：第（一）项仅列有权阻止出境、入境的触发情形；合并入root-64，不独立成规范。 |
| 16 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p2-二-66` | rejected | 拒绝独立实例；并入 external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p0-root-64 | high | 《中国公民往来台湾地区管理办法》第21条：第（二）项仅是阻止权的触发情形；原继承链指向上一条列举项不准确，合并入root-64。 |
| 17 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p3-三-67` | rejected | 拒绝独立实例；并入 external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p0-root-64 | high | 《中国公民往来台湾地区管理办法》第21条：第（三）项仅是阻止权的触发情形；合并入root-64，不独立成规范。 |
| 18 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p4-四-68` | rejected | 拒绝独立实例；并入 external-audit-ff8080816f3cbb3c016f40dd9c260826-a21-p0-root-64 | high | 《中国公民往来台湾地区管理办法》第21条：第（四）项仅援引第12、19条的不予批准情形；合并入root-64，不独立成规范。 |
| 19 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a22-p0-root-69` | corrected | definition / 未标明 / 大陆居民往来台湾的旅行证件是指大陆居民往来台湾通行证和其他有效旅行证件 / general | high | 《中国公民往来台湾地区管理办法》第22条：定义模态正确；action_key残留条号，定义全文不应重复放入conditions，定义主体记为未标明。 |
| 20 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a23-p0-root-70` | corrected | definition / 未标明 / 台湾居民来往大陆的旅行证件是指台湾居民来往大陆通行证和其他有效旅行证件 / general | high | 《中国公民往来台湾地区管理办法》第23条：定义模态正确；action_key残留条号，定义全文不应重复放入conditions，定义主体记为未标明。 |
| 21 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a24-p0-root-71` | corrected | effect / 未标明 / 有效期为10年 / general | high | 《中国公民往来台湾地区管理办法》第24条：本句是通行证有效期法律效果，不是无模态other；action_key去条号，10年保留为time_scope。 |
| 22 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a24-p0-root-72` | corrected | effect / 未标明 / 分为5年有效和3个月一次有效两种 / general | high | 《中国公民往来台湾地区管理办法》第24条：本句是台湾居民来往大陆通行证有效期类型的效果规则；与root-71主体对象不同，不必继承，两个期间均须保留。 |
| 23 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a25-p0-root-73` | corrected | other / 未标明 / 实行逐次签注 / general | high | 《中国公民往来台湾地区管理办法》第25条：逐次签注是通行证管理制度，other可保留；action_key仅需去除条号，条件为空。 |
| 24 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a25-p0-root-74` | corrected | definition / 未标明 / 签注分一次往返有效和多次往返有效 / general | high | 《中国公民往来台湾地区管理办法》第25条：本句界定签注的两种有效类型，宜标definition；继承root-73的签注语境，不新增条件或期间。 |
| 25 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a26-p0-root-75` | corrected | duty / 大陆居民 / 向原发证的公安机关报失 / service | high | 《中国公民往来台湾地区管理办法》第26条：报失主体是遗失旅行证件的大陆居民；报失属通知服务，遗失是适用条件。 |
| 26 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a26-p0-root-76` | corrected | permission / 未标明 / 补发给相应的旅行证件 / service | medium | 《中国公民往来台湾地区管理办法》第26条：“可补发”是发证权限而非other；补发主体条文省略，保留未标明。动作是调查后的补发，阶段应为service而不是investigation。 |
| 27 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a27-p0-root-77` | corrected | duty / 台湾居民 / 向当地的市、县公安机关报失 / service | high | 《中国公民往来台湾地区管理办法》第27条：报失主体是在大陆遗失旅行证件的台湾居民；报失属通知服务，遗失地点和事实是条件。 |
| 28 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a27-p0-root-78` | corrected | permission / 未标明 / 允许重新申请领取相应的旅行证件，或者发给一次有效的出境通行证件 / service | medium | 《中国公民往来台湾地区管理办法》第27条：“可以允许重新申请”或“发给”是公安机关层面的处置权限，主体省略；动作应保留“允许”，阶段是调查后的证件服务而非investigation。 |
| 29 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a28-p0-root-79` | corrected | effect / 未标明 / 吊销或者宣布作废 / decision | medium | 《中国公民往来台湾地区管理办法》第28条：这是持证人有第12、19条情形时产生的证件吊销或作废效果；处分机关省略，不能把持有人当作义务主体，阶段为decision。 |
| 30 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a29-p0-root-80` | corrected | right / 审批签发旅行证件的机关 / 吊销或者宣布作废 / decision | high | 《中国公民往来台湾地区管理办法》第29条：有权吊销或宣布作废的主体明示为审批签发旅行证件的机关；对象是已发出的旅行证件，阶段为decision。 |
| 31 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a29-p0-root-81` | corrected | permission / 公安部 / 变更签注、吊销旅行证件或者宣布作废 / decision | high | 《中国公民往来台湾地区管理办法》第29条：权限主体是公安部，不是未标明；必要时是条件，继承root-80的旅行证件处置语境。 |
| 32 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a30-p0-root-82` | corrected | penalty / 未标明 / 对持用伪造、涂改等无效的旅行证件或者冒用他人的旅行证件出境、入境者单处或者并处100元以上500元以下罚款 / execution | high | 《中国公民往来台湾地区管理办法》第30条：“可以”是处罚机关对违法者的裁量权限，不是公民权利；应标penalty，动作保留违法触发，原“除……处罚外”是并处前提而非例外。 |
| 33 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a31-p0-root-83` | corrected | penalty / 未标明 / 对伪造、涂改、转让、倒卖旅行证件者单处或者并处500元以上3000元以下罚款 / execution | high | 《中国公民往来台湾地区管理办法》第31条：处罚机关省略，不能标公民；应标penalty并在动作中保留伪造、涂改、转让、倒卖的触发行为，第二十四条处罚是并处前提。 |
| 34 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a32-p0-root-84` | corrected | penalty / 未标明 / 对编造情况、提供假证明或者以行贿等手段获取旅行证件者单处或者并处100元以上500元以下罚款 / execution | high | 《中国公民往来台湾地区管理办法》第32条：应标处罚而非公民权限；动作须承载各项获取证件的违法触发，第二十五条处罚是并处前提。 |
| 35 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a32-p1-root-85` | corrected | effect / 未标明 / 在处罚执行完毕6个月以内不受理其出境、入境申请 / execution | high | 《中国公民往来台湾地区管理办法》第32条：这是第32条前款违法行为引发的申请受限效果，不是公民的other；“前款”要求继承root-84，六个月期间应完整保留。 |
| 36 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a33-p0-root-86` | corrected | penalty / 机关、团体、企业、事业单位 / 暂停出证权 / execution | high | 《中国公民往来台湾地区管理办法》第33条：本句是对违法出证单位的处罚，主体是完整复合主体而非仅企业；动作应提炼为暂停出证权，触发条件保留在条件中。 |
| 37 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a33-p0-root-87` | corrected | penalty / 机关、团体、企业、事业单位 / 取消出证资格 / execution | high | 《中国公民往来台湾地区管理办法》第33条：取消资格是情节严重时的递进处罚；主体承root-86，不是仅企业，须继承同一违法触发。 |
| 38 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a33-p0-root-88` | corrected | penalty / 未标明 / 对直接责任人员单处或者并处500元以上1000元以下罚款 / execution | high | 《中国公民往来台湾地区管理办法》第33条：直接责任人员是被处罚对象，不是权限主体；处罚机关省略，须标penalty并继承root-86的单位违法触发，第二十五条处罚是并处前提。 |
| 39 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a34-p0-root-89` | corrected | penalty / 未标明 / 对不办理暂住登记者处以警告或者100元以上500元以下罚款 / execution | high | 《中国公民往来台湾地区管理办法》第34条：处罚机关省略；action_key不应重复条号和整句，应保留不办理暂住登记的触发，后果进入consequence。 |
| 40 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a35-p0-root-90` | corrected | penalty / 未标明 / 对逾期非法居留者处以警告，并可以单处或者并处每逾期1日100元的罚款 / execution | high | 《中国公民往来台湾地区管理办法》第35条：本句含警告和按日罚款两类处罚，不是单纯permission；处罚机关省略，期间“每逾期1日”须保留。 |
| 41 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a36-p0-root-91` | corrected | permission / 被处罚人 / 在接到处罚通知之日起15日内向上一级公安机关申请复议 / review | medium | 《中国公民往来台湾地区管理办法》第36条：申请复议权属于被处罚人，不是公安机关；同句“由上一级公安机关作出最后的裁决”是另一机关的裁决义务，必须拆分，本实例仅承载复议申请权。 |
| 42 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a36-p0-root-92` | corrected | permission / 被处罚人 / 直接向人民法院提起诉讼 / review | high | 《中国公民往来台湾地区管理办法》第36条：提起诉讼的主体是同句被处罚人，不是公安机关；“对公安机关处罚不服”承root-91，15日复议期间不当然适用于起诉。 |
| 43 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a37-p0-root-93` | corrected | permission / 公安机关 / 缩短其停留期限、限期离境或者遣送出境 / execution | high | 《中国公民往来台湾地区管理办法》第37条：权限主体公安机关正确；条件应去除主体并完整保留违法触发和“除……处罚外”的并处前提，阶段为execution。 |
| 44 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a37-p1-root-94` | corrected | duty / 公安机关 / 立即遣送出境 / execution | high | 《中国公民往来台湾地区管理办法》第37条：主体承前款公安机关，原继承遗漏；“立即”是法定时限，阶段应为execution。 |
| 45 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a38-p0-root-95` | corrected | liability / 执行本办法的国家工作人员 / 由主管部门予以行政处分 / execution | high | 《中国公民往来台湾地区管理办法》第38条：责任主体是执行本办法的国家工作人员，不是国家；轻微情节的行政处分应保留触发行为并进入consequence。 |
| 46 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a38-p0-root-96` | corrected | liability / 执行本办法的国家工作人员 / 依照《中华人民共和国刑法》的有关规定追究刑事责任 / execution | high | 《中国公民往来台湾地区管理办法》第38条：刑事责任主体承root-95为国家工作人员，不是国家；应标liability，保留违法、情节严重和构成犯罪三项条件。 |
| 47 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a39-p0-root-97` | corrected | duty / 未标明 / 予以追缴或者责令退赔 / execution | high | 《中国公民往来台湾地区管理办法》第39条：追缴退赔义务正确，但阶段应为execution；条件应避免“对”字残句，明确财物来源。 |
| 48 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a39-p0-root-98` | corrected | duty / 未标明 / 没收 / execution | high | 《中国公民往来台湾地区管理办法》第39条：用于犯罪的本人财物没收与root-97的违法所得追缴对象不同，不应继承；义务主体省略，动作和条件可保留。 |
| 49 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a39-p1-root-99` | corrected | duty / 未标明 / 上缴国库 / execution | high | 《中国公民往来台湾地区管理办法》第39条：本句是罚款及没收财物上缴国库的处置义务，不是penalty；条件不应自引用整句，且不必继承root-98。 |
| 50 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a40-p0-root-100` | corrected | power / 公安部 / 负责解释本办法 / general | high | 《中国公民往来台湾地区管理办法》第40条：“由公安部负责解释”配置解释权，主体不是未标明；action_key去条号并保留解释对象。 |
| 51 | `external-audit-ff8080816f3cbb3c016f40dd9c260826-a41-p0-root-101` | corrected | effect / 未标明 / 自1992年5月1日起施行 / general | high | 《中国公民往来台湾地区管理办法》第41条：本句是施行日期法律效果，不是other；time_scope不应拆成1992年、5月、1日三个孤立值。 |
| 52 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a1-p0-root-1` | corrected | purpose / 国务院 / 制定本条例 / general | high | 《医疗废物管理条例》第1条：立法主体是国务院；制定目的和依据不应混入action_key或applicability条件，purpose模态保留。 |
| 53 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a2-p0-root-2` | corrected | definition / 未标明 / 医疗废物是指医疗卫生机构在医疗、预防、保健以及其他相关活动中产生的具有直接或者间接感染性、毒性以及其他危害性的废物 / general | high | 《医疗废物管理条例》第2条：定义中没有“机构”作为规范行为主体；action_key去条号，定义全文不应重复作为条件。 |
| 54 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a2-p1-root-3` | corrected | duty / 国务院卫生行政主管部门和环境保护行政主管部门 / 共同制定、公布医疗废物分类目录 / general | high | 《医疗废物管理条例》第2条：制定公布分类目录是两主管部门的共同职责，主体不能仅标国务院；other改为duty，条件清空。 |
| 55 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a3-p0-root-4` | corrected | procedure / 未标明 / 适用于医疗废物的收集、运送、贮存、处置以及监督管理等活动 / general | high | 《医疗废物管理条例》第3条：适用范围规则可用procedure；action_key去条号，适用对象已进入动作，不应再整句自引用为条件。 |
| 56 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a3-p1-root-5` | corrected | procedure / 医疗卫生机构 / 按照医疗废物进行管理和处置 / execution | high | 《医疗废物管理条例》第3条：管理处置主体是医疗卫生机构，不是泛称机构；生活垃圾范围是条件，动作不再重复整句。 |
| 57 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a3-p2-root-6` | corrected | procedure / 医疗卫生机构 / 依照有关法律、行政法规和国家有关规定、标准执行管理 / execution | high | 《医疗废物管理条例》第3条：主体是医疗卫生机构；药品及相关废物范围是条件，执行依据保留在动作中。 |
| 58 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a4-p0-root-7` | corrected | other / 国家 / 推行医疗废物集中无害化处置并鼓励有关医疗废物安全处置技术的研究与开发 / general | high | 《医疗废物管理条例》第4条：国家政策规则other可保留；action_key去条号并整合推行与鼓励，目的性全文不再作为条件。 |
| 59 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a4-p1-root-8` | corrected | duty / 县级以上地方人民政府 / 组织建设医疗废物集中处置设施 / general | high | 《医疗废物管理条例》第4条：组织建设设施是地方政府的法定职责，不是other；原条件错承上款国家政策，应清空。 |
| 60 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a4-p2-root-9` | corrected | duty / 国家 / 对边远贫困地区建设医疗废物集中处置设施给予适当的支持 / general | medium | 《医疗废物管理条例》第4条：国家对边远贫困地区设施建设的支持是职责，宜标duty；条件只保留适用事项，不再整句自引用。 |
| 61 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a5-p0-root-10` | corrected | duty / 县级以上各级人民政府卫生行政主管部门 / 对医疗废物收集、运送、贮存、处置活动中的疾病防治工作实施统一监督管理 / investigation | high | 《医疗废物管理条例》第5条：监督主体是卫生行政主管部门，不是泛称政府；统一监督管理属于investigation，动作去条号并保留监督对象。 |
| 62 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a5-p0-root-11` | corrected | duty / 环境保护行政主管部门 / 对医疗废物收集、运送、贮存、处置活动中的环境污染防治工作实施统一监督管理 / investigation | high | 《医疗废物管理条例》第5条：监督主体是环境保护行政主管部门，不是泛称部门；统一监督管理属于investigation，条件清空。 |
| 63 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a5-p1-root-12` | corrected | duty / 县级以上各级人民政府其他有关部门 / 在各自的职责范围内负责与医疗废物处置有关的监督管理工作 / investigation | high | 《医疗废物管理条例》第5条：监督主体是县级以上其他有关部门，不是政府；“在各自的职责范围内”是权限条件，阶段为investigation。 |
| 64 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a6-p0-root-13` | corrected | right / 任何单位和个人 / 对医疗卫生机构、医疗废物集中处置单位和监督管理部门及其工作人员的违法行为进行举报、投诉、检举和控告 / general | high | 《医疗废物管理条例》第6条：权利主体是“任何单位和个人”，不能仅标个人；动作和一般阶段正确。 |
| 65 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a7-p0-root-14` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 建立、健全医疗废物管理责任制并切实履行职责，防止因医疗废物导致传染病传播和环境污染事故 / execution | medium | 《医疗废物管理条例》第7条：义务主体是两类机构；法定代表人为第一责任人是身份效果，放入consequence，避免把代表人士与机构混为同一动作主体。 |
| 66 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a8-p0-root-15` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 制定与医疗废物安全处置有关的规章制度和在发生意外事故时的应急方案 / general | high | 《医疗废物管理条例》第8条：主体应明确为两类机构，不能用泛称机构；动作、一般阶段和空条件正确。 |
| 67 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a8-p0-root-16` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 设置监控部门或者专(兼)职人员，负责检查、督促、落实本单位医疗废物的管理工作，防止违反本条例的行为发生 / investigation | high | 《医疗废物管理条例》第8条：“设置”的宾语监控部门不是行为主体；本句承前句“应当”，主体是两类机构，模态应为duty并继承root-15。 |
| 68 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a9-p0-root-17` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 对本单位从事医疗废物收集、运送、贮存、处置等工作的人员和管理人员进行相关法律和专业技术、安全防护以及紧急处理等知识的培训 / execution | high | 《医疗废物管理条例》第9条：培训义务主体是两类机构；培训属执行阶段，动作完整，条件为空。 |
| 69 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a10-p0-root-18` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 采取有效的职业卫生防护措施，为从事医疗废物收集、运送、贮存、处置等工作的人员和管理人员配备必要的防护用品，定期进行健康检查 / execution | high | 《医疗废物管理条例》第10条：主体应为两类机构；健康检查不是investigation，“定期”须进入time_scope。 |
| 70 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a10-p0-root-19` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 对有关人员进行免疫接种，防止其受到健康损害 / execution | high | 《医疗废物管理条例》第10条：人员是接种对象而非义务主体；本句承前句两类机构的防护义务，必要时是条件，模态应为duty。 |
| 71 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a11-p0-root-20` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 依照《中华人民共和国固体废物污染环境防治法》的规定执行危险废物转移联单管理制度 / execution | high | 《医疗废物管理条例》第11条：义务主体是两类机构；转移联单执行属于execution，动作完整。 |
| 72 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a12-p0-root-21` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 对医疗废物进行登记 / execution | high | 《医疗废物管理条例》第12条：同句含登记与登记内容两项义务，原action_key截成“登记内容”；本条实例仅承载登记义务，引文收窄至“进行登记”。 |
| 73 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a12-p0-root-22` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 在登记内容中包括医疗废物的来源、种类、重量或者数量、交接时间、处置方法、最终去向以及经办人签名等项目 / execution | high | 《医疗废物管理条例》第12条：本实例承载登记内容义务，不应重复整句引文；主体承root-21，动作完整列明八类登记事项。 |
| 74 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a12-p0-root-23` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 至少保存登记资料3年 / execution | high | 《医疗废物管理条例》第12条：登记资料保存是义务不是procedure；主体承登记义务root-21，至少3年必须完整保留。 |
| 75 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a13-p0-root-24` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 采取有效措施防止医疗废物流失、泄漏、扩散 / execution | high | 《医疗废物管理条例》第13条：主体应明确为两类机构；预防流失、泄漏、扩散属日常执行义务，动作完整。 |
| 76 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a13-p1-root-25` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 采取减少危害的紧急处理措施，对致病人员提供医疗救护和现场救援 / execution | high | 《医疗废物管理条例》第13条：紧急处置主体是两类机构；条件应只保留事故发生，不能混入主体，阶段为execution。 |
| 77 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a13-p1-root-26` | corrected | duty / 医疗卫生机构和医疗废物集中处置单位 / 同时向所在地的县级人民政府卫生行政主管部门、环境保护行政主管部门报告，并向可能受到危害的单位和居民通报 / service | high | 《医疗废物管理条例》第13条：报告通报义务承root-25的两类机构，政府主管部门是接收对象而非主体；报告通报属service。 |
| 78 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a14-p0-root-27` | corrected | prohibition / 任何单位和个人 / 转让、买卖医疗废物 / general | high | 《医疗废物管理条例》第14条：禁止主体条文明示为任何单位和个人，不能标未标明；动作完整，阶段一般可保留。 |
| 79 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a14-p1-root-28` | corrected | prohibition / 任何单位和个人 / 在运送过程中丢弃医疗废物 / general | high | 《医疗废物管理条例》第14条：主体承第14条首句任何单位和个人；动作完整，继承root-27合理。 |
| 80 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a14-p1-root-29` | corrected | prohibition / 任何单位和个人 / 在非贮存地点倾倒、堆放医疗废物或者将医疗废物混入其他废物和生活垃圾 / general | high | 《医疗废物管理条例》第14条：主体承首句任何单位和个人；本项是独立禁止，不应仅继承上一条禁止而应直接继承主体主干root-27。 |
| 81 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a15-p0-root-30` | confirmed_correct | 维持原实例 | high | 《医疗废物管理条例》第15条：第15条“禁止邮寄医疗废物”已正确标为prohibition；条文未明示主体，未标明可接受；动作完整，阶段general、空条件/例外/期间、无继承及引文均正确。 |
| 82 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a15-p1-root-31` | corrected | prohibition / 未标明 / 通过铁路、航空运输医疗废物 / general | high | 《医疗废物管理条例》第15条：禁止模态、动作和未标明主体可接受；本句是独立运输禁止，不必继承root-30的邮寄禁止，清空虚假继承。 |
| 83 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a15-p2-root-32` | corrected | prohibition / 未标明 / 通过水路运输医疗废物 / general | high | 《医疗废物管理条例》第15条：禁止模态和动作正确；有陆路通道是条件，且本句不应继承root-31的铁路航空禁止。 |
| 84 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a15-p2-root-33` | corrected | permission / 未标明 / 通过水路运输医疗废物 / execution | medium | 《医疗废物管理条例》第15条：本句是水陆运输禁止的有条件例外，核心效果是“方可通过水路运输”；批准和严格措施是许可条件，主体省略，继承root-32。 |
| 85 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a15-p3-root-34` | corrected | prohibition / 未标明 / 将医疗废物与旅客在同一运输工具上载运 / general | high | 《医疗废物管理条例》第15条：禁止模态和动作正确；原条件错承水陆运输例外，且本句独立于root-33，均应清除。 |
| 86 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a15-p4-root-35` | corrected | prohibition / 未标明 / 在饮用水源保护区的水体上运输医疗废物 / general | high | 《医疗废物管理条例》第15条：禁止模态和动作正确；原条件错承水陆运输例外，且本句是独立禁止，不继承root-34。 |
| 87 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a16-p0-root-36` | corrected | duty / 医疗卫生机构 / 及时收集本单位产生的医疗废物，并按照类别分置于防渗漏、防锐器穿透的专用包装物或者密闭的容器内 / execution | high | 《医疗废物管理条例》第16条：本条主体仅为医疗卫生机构，不是泛称机构；及时收集和分类包装是同一执行义务，及时保留为时间范围。 |
| 88 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a16-p1-root-37` | corrected | duty / 未标明 / 在医疗废物专用包装物、容器上设置明显的警示标识和警示说明 / execution | medium | 《医疗废物管理条例》第16条：本句是包装物、容器的标识要求，条文未明示具体履责主体；保留未标明比泛称机构更稳妥，条件保留包装物容器对象。 |
| 89 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a16-p2-root-38` | corrected | duty / 国务院卫生行政主管部门和环境保护行政主管部门 / 共同制定医疗废物专用包装物、容器的标准和警示标识的规定 / general | high | 《医疗废物管理条例》第16条：制定主体是两个具体主管部门，不能仅标国务院；规则制定属general，other改为duty。 |
| 90 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a17-p0-root-39` | corrected | duty / 医疗卫生机构 / 建立医疗废物的暂时贮存设施、设备 / execution | high | 《医疗废物管理条例》第17条：同句含建设义务和露天存放禁止，已由root-40分别承载；本实例引文收窄至建设义务，避免两个模态重复同一整句。 |
| 91 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a17-p0-root-40` | corrected | prohibition / 医疗卫生机构 / 露天存放医疗废物 / execution | high | 《医疗废物管理条例》第17条：本实例承载同句禁止规范；主体为医疗卫生机构，引文收窄至“不得露天存放医疗废物”，不重复建设义务。 |
| 92 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a17-p0-root-41` | corrected | prohibition / 医疗卫生机构 / 将医疗废物暂时贮存超过2天 / execution | high | 《医疗废物管理条例》第17条：原action_key仅“超过2天”缺少贮存对象；主体承root-39，二天上限进入time_scope。 |
| 93 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a17-p1-root-42` | corrected | duty / 医疗卫生机构 / 远离医疗区、食品加工区和人员活动区以及生活垃圾存放场所，并设置明显的警示标识和防渗漏、防鼠、防蚊蝇、防蟑螂、防盗以及预防儿童接触等安全措施 / execution | high | 《医疗废物管理条例》第17条：主体承root-39为医疗卫生机构；设施设备是条件对象，动作完整，阶段为execution。 |
| 94 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a17-p2-root-43` | corrected | duty / 医疗卫生机构 / 定期消毒和清洁 / execution | high | 《医疗废物管理条例》第17条：主体承root-39；定期消毒清洁是执行义务，定期应进入time_scope。 |
| 95 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a18-p0-root-44` | corrected | duty / 医疗卫生机构 / 使用防渗漏、防遗撒的专用运送工具，按照本单位确定的内部医疗废物运送时间、路线，将医疗废物收集、运送至暂时贮存地点 / execution | high | 《医疗废物管理条例》第18条：主体仅为医疗卫生机构；运送时间路线已进入动作，单位确定的时间另记为time_scope。 |
| 96 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a18-p1-root-45` | corrected | duty / 医疗卫生机构 / 在医疗卫生机构内指定的地点及时消毒和清洁 / execution | high | 《医疗废物管理条例》第18条：主体承root-44；使用后及时消毒清洁是执行义务，时间和条件分别保留。 |
| 97 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a19-p0-root-46` | corrected | duty / 医疗卫生机构 / 根据就近集中处置的原则及时将医疗废物交由医疗废物集中处置单位处置 / execution | high | 《医疗废物管理条例》第19条：主体仅为医疗卫生机构；就近集中原则是条件，及时是时间范围，阶段为execution。 |
| 98 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a19-p1-root-47` | corrected | duty / 医疗卫生机构 / 就地消毒 / execution | high | 《医疗废物管理条例》第19条：主体承root-46；高危险废物范围和处置前时点必须同时保留，阶段为execution。 |
| 99 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a20-p0-root-48` | corrected | duty / 医疗卫生机构 / 按照国家规定严格消毒 / execution | high | 《医疗废物管理条例》第20条：主体仅为医疗卫生机构；消毒对象是条件，执行阶段和动作正确。 |
| 100 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a20-p0-root-49` | corrected | permission / 医疗卫生机构 / 排入污水处理系统 / execution | high | 《医疗废物管理条例》第20条：“国家”是标准来源不是行为主体；本句是达到排放标准后方可排放的有条件许可，主体承root-48。 |

## 九、校验结论

- JSONL 行数：**100**；唯一 norm_id：**100**；输入覆盖：**100/100**；inventory 命中：**100/100**。
- 原始引文逐字命中 normalized 条文：**100/100**；7条 corrected_quote 均为对应条文连续子串。
- corrected 行均含完整 template/applicability；rejected 行 template/applicability/quote 均为 null，并以 corrected_inherited_from 指向合并目标；confirmed 行修正字段均为 null。
- 所有行均含 norm_id、verdict、confidence、evidence、official_url；verdict 与 confidence 枚举合法。
- 未修改 inventory、黄金集、源码、normalized 或其他复核文件。
