# norm-c250 规范实例复核报告

## 范围与方法

- 复核对象：[norm-c250.jsonl](<reviews/round2/norm-review/slices-compact/norm-c250.jsonl>)，共 **100** 条：40条《中华人民共和国工会法》（2021修订）第43—58条，55条《中华人民共和国海关统计条例》第1—22条，5条《中华人民共和国野生动物保护法》（2022修订）第1—2条。
- 逐条对照三份 [data/normalized](<data/normalized>) 原文、[inventory_v2.json](<data/semantic/inventory_v2.json>) 中对应模板、span、applicability、inherited_from 和 table，并读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。
- 两份法律专家报告的直接缺陷对象不包含本切片；本轮适用其“主体不得由规范对象替代”“条件不得截断、错抄或误继承”“复合动作不得留残片”“规范优先于结构隔离”等口径。
- 100条均为 `region=main`、`table={}`；原引文100/100与normalized条文逐字相符，故 `corrected_quote` 均为null。未修改inventory、黄金集、源码、Lean或其他切片。

## 统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 98 | 98% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 76 |
| medium | 24 |
| low | 0 |

| document | 数量 |
|---|---:|
| 中华人民共和国工会法 (`external-audit-ff8081817f072a2e017f0ae1a7f600f0`) | 40 |
| 中华人民共和国海关统计条例 (`external-audit-ff80818180e0a61301811e3e6c391f6f`) | 55 |
| 中华人民共和国野生动物保护法 (`external-audit-ff80818185567186018562ddd6a70690`) | 5 |

- `rejected=1`：第90行《海关统计条例》第20条 `root-50` 把条件句单独抽成duty，没有独立规范动作，且与下一查询权实例重复，故拒绝；其余列表主干和列举项均有规范价值，保留并修正。
- `needs_legal_review=0`：100条均可依仓库内现行条文确定含义；medium仅表示省略主体、效果归属或复合模板拆分口径需统一，不是实体法疑义。
- 明确修正 `inherited_from` 的条目：**42** 条；所有继承目标均存在且无自引用。

## 确认正确

- 第17行 `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a50-p0-root-141`：《工会法》第50条工会提请处理、提起诉讼权；right、工会、完整动作、review阶段、违法侵权条件、空例外/期间及引文均正确。

## 逐条裁决

| 行 | norm_id | 条 | verdict | 模态/主体 | confidence | 关键依据与修正 |
|---:|---|---:|---|---|---|---|
| 1 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p4-四-125` | 43 | corrected | definition/未标明 | high | 第四项是工会经费来源类别；人民政府是补助来源而非行动主体，删除项号并继承第四十三条主干，不把来源名称本身当条件。 |
| 2 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p5-五-126` | 43 | corrected | definition/未标明 | high | 第五项是工会经费来源类别；原条件错抄第四项且政府主体无依据，应继承第四十三条主干。 |
| 3 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p6-root-127` | 43 | corrected | effect/企业、事业单位、社会组织 | high | 税前列支是税收法律效果；主体覆盖企业、事业单位、社会组织，条件指前款第二项而非第五项。 |
| 4 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p7-root-128` | 43 | corrected | duty/工会 | medium | “主要用于”是对工会经费用途的约束，义务主体为工会；删除整句条件重复。 |
| 5 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a43-p7-root-129` | 43 | corrected | duty/中华全国总工会 | high | 由中华全国总工会制定具体办法是规范性义务，主体不是企业；属于规范制定的一般阶段。 |
| 6 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a44-p0-root-130` | 44 | corrected | permission/基层工会或者上级工会 | high | 申请支付令权属于基层工会或者上级工会；拖延或者拒缴是企业等触发条件，不能把主体写入条件。 |
| 7 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a44-p0-root-131` | 44 | corrected | permission/工会 | high | 工会是申请强制执行主体；拒不执行支付令是条件，并继承支付令主干。 |
| 8 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a45-p0-root-132` | 45 | corrected | duty/工会 | high | 工会是建立预算、决算和经费审查监督制度的义务主体，原文“应当”不能遗漏。 |
| 9 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a45-p1-root-133` | 45 | corrected | duty/各级工会 | high | 各级工会建立经费审查委员会是制度性义务，不是无所指的other。 |
| 10 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a45-p2-root-134` | 45 | corrected | duty/各级工会 | medium | 各级工会为义务主体；动作包括审查、定期报告和接受监督，经费收支情况是对象而非条件。 |
| 11 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a45-p2-root-135` | 45 | corrected | right/工会会员大会或者会员代表大会 | high | 工会会员大会或者会员代表大会是提出意见权主体；经费使用情况是对象，删除错承的经费收支条件。 |
| 12 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a45-p3-root-136` | 45 | corrected | duty/工会 | medium | 工会经费使用应依法接受国家监督，义务主体补为工会；保留“工会经费的使用”范围条件。 |
| 13 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a46-p0-root-137` | 46 | corrected | duty/各级人民政府和用人单位 | high | 义务主体包括各级人民政府和用人单位，不能仅留用人单位。 |
| 14 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a47-p0-root-138` | 47 | corrected | prohibition/任何组织和个人 | high | 任何组织和个人均受禁止，不能仅标个人；动作应带完整行为对象。 |
| 15 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a48-p0-root-139` | 48 | corrected | prohibition/未标明 | high | 条文未明示改变隶属关系的主体；企业、事业单位是隶属关系所指对象，不能作actor。 |
| 16 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a49-p0-root-140` | 49 | corrected | effect/县级以上各级工会的离休、退休人员 | medium | 待遇同等对待是法律效果；离休、退休人员为受益主体，不是泛指人员。 |
| 17 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a50-p0-root-141` | 50 | confirmed_correct | right/工会（维持） | high | 工会享有提请处理或提起诉讼的权利；模态、主体、动作、审查阶段、条件、空例外/期间及引文均正确。 |
| 18 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a51-p0-root-142` | 51 | corrected | liability/劳动行政部门 | high | 责令改正是劳动行政部门对违法阻挠采取的责任措施；条件保留第三条、第十二条及两类阻挠行为。 |
| 19 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a51-p0-root-143` | 51 | corrected | liability/劳动行政部门 | high | 劳动行政部门提请政府处理，以拒不改正为条件并继承前句违法阻挠条件。 |
| 20 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a51-p0-root-144` | 51 | corrected | liability/未标明 | medium | 刑责条款未明示追诉主体，不能标劳动行政部门；须同时具备暴力威胁阻挠、严重后果和构成犯罪。 |
| 21 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a52-p0-root-145` | 52 | corrected | liability/劳动行政部门 | high | 劳动行政部门是责令改正、恢复原工作主体；工作人员是保护对象，触发条件完整保留。 |
| 22 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a52-p0-root-146` | 52 | corrected | liability/未标明 | medium | 赔偿义务主体条文未明示，不能标受害工作人员；以造成损失为条件并继承前句打击报复触发。 |
| 23 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a52-p1-root-147` | 52 | corrected | liability/未标明 | medium | 侮辱、诽谤、人身伤害并构成犯罪时追责，责任主体未明示；工作人员是行为对象。 |
| 24 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a52-p1-root-148` | 52 | corrected | liability/公安机关 | high | 公安机关是处罚主体；尚未构成犯罪是前句行为的分支条件，并继承侮辱、诽谤、人身伤害语境。 |
| 25 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a53-p0-root-149` | 53 | corrected | liability/劳动行政部门 | high | 恢复工作、补发报酬或二倍年收入赔偿是法律责任；条件完整包括同条两项择一情形。 |
| 26 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a53-p1-一-150` | 53 | corrected | liability/劳动行政部门 | high | 第一项是主干责任的适用情形，不是独立other；继承劳动行政部门的恢复工作、补发报酬或赔偿动作。 |
| 27 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a53-p2-二-151` | 53 | corrected | liability/劳动行政部门 | high | 第二项是主干责任的适用情形；继承第五十三条主干，主体不是工会工作人员本人。 |
| 28 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a54-p0-root-152` | 54 | corrected | liability/县级以上人民政府 | high | 县级以上人民政府责令改正、依法处理；条件完整包括同条四项择一情形。 |
| 29 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a54-p1-一-153` | 54 | corrected | liability/县级以上人民政府 | high | 第一项是第五十四条责任主干的触发情形，不是独立other；主体为县级以上人民政府并继承主干。 |
| 30 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a54-p2-二-154` | 54 | corrected | liability/县级以上人民政府 | high | 第二项是责任主干的触发情形；删除项号，主体为县级以上人民政府并继承主干。 |
| 31 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a54-p3-三-155` | 54 | corrected | liability/县级以上人民政府 | high | 第三项是责任主干的触发情形；“调查处理”是触发行为内容，不使阶段变成investigation。 |
| 32 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a54-p4-四-156` | 54 | corrected | liability/县级以上人民政府 | high | 第四项是责任主干的触发情形；“无正当理由”属于触发条件，不是主干规范的例外。 |
| 33 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a55-p0-root-157` | 55 | corrected | right/工会 | high | 工会提起诉讼并请求返还、赔偿是权利，不是单纯许可；条件为违反第四十七条且拒不返还。 |
| 34 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a56-p0-root-158` | 56 | corrected | liability/同级工会或者上级工会 | high | 同级工会或者上级工会是责令改正、处分主体；工会工作人员是责任对象。 |
| 35 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a56-p0-root-159` | 56 | corrected | liability/同级工会或者上级工会 | medium | 罢免以情节严重为条件，执行主体延续同级或上级工会，不是工作人员本人。 |
| 36 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a56-p0-root-160` | 56 | corrected | liability/工会工作人员 | high | 工会工作人员是赔偿义务主体；须违反本法、损害权益且造成损失，不能把前置处理措施当必要条件。 |
| 37 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a56-p0-root-161` | 56 | corrected | liability/工会工作人员 | high | 工会工作人员是刑责主体；条件为违反本法、损害权益且构成犯罪，不能把赔偿损失作为必要前提。 |
| 38 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a57-p0-root-162` | 57 | corrected | duty/中华全国总工会会同有关国家机关 | high | 中华全国总工会会同有关国家机关是制定办法主体，不能泛标国家。 |
| 39 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a58-p0-root-163` | 58 | corrected | effect/未标明 | high | 施行日期是法律效果，time_scope应为“自公布之日起”。 |
| 40 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a58-p0-root-164` | 58 | corrected | effect/未标明 | medium | 同时废止是法律效果；1950年日期是被废止法律颁布日，不是本规范time_scope，应承接本法公布施行。 |
| 41 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a1-p0-root-1` | 1 | corrected | purpose/未标明 | high | 制定条例是立法目的动作；目的和立法根据不应整体复制为适用条件。 |
| 42 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a2-p0-root-2` | 2 | corrected | definition/未标明 | high | 本条定义海关统计性质；删除整句条件重复，主体未标明。 |
| 43 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a2-p1-root-3` | 2 | corrected | duty/海关 | medium | 任务条款为海关职责；动作完整列举统计调查、分析、监督、监测预警、资料公布和服务，不是单一调查阶段。 |
| 44 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a3-p0-root-4` | 3 | corrected | duty/海关总署 | high | 海关总署是组织、管理全国海关统计工作的主体，不能标“组织”。 |
| 45 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a3-p1-root-5` | 3 | corrected | duty/海关统计机构、统计人员 | high | 主体包括海关统计机构和统计人员，不能仅标人员。 |
| 46 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a4-p0-root-6` | 4 | corrected | procedure/海关 | medium | 海关统计范围规则，货物是对象；实际进出境和引起存量变化为两个累计条件。 |
| 47 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a4-p1-root-7` | 4 | corrected | procedure/海关 | medium | 超过自用、合理数量的进出境物品列入统计，并继承货物统计范围主干。 |
| 48 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a5-p0-root-8` | 5 | corrected | procedure/海关 | medium | 本条是海关统计排除范围主干；动作应明确为“不将下列进出口货物列入海关统计”。 |
| 49 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a5-p1-一-9` | 5 | corrected | procedure/海关 | medium | 第一项是排除范围主干的适用情形；主体为海关，继承主干。 |
| 50 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a5-p2-二-10` | 5 | corrected | procedure/海关 | medium | 第二项是排除范围主干的适用情形；删除项号并继承主干。 |
| 51 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a5-p3-三-11` | 5 | corrected | procedure/海关 | medium | 第三项是排除范围主干的适用情形；不能把前一项当条件来源。 |
| 52 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a5-p4-四-12` | 5 | corrected | procedure/海关 | medium | 第四项是排除范围主干的适用情形；“租赁期1年以下”是货物资格条件，不是规范自身施行期间。 |
| 53 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a5-p5-五-13` | 5 | corrected | procedure/海关 | medium | 第五项是排除范围主干的适用情形；免费补偿或更换的原因和货物范围须保留。 |
| 54 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a5-p6-六-14` | 5 | corrected | procedure/海关 | medium | 第六项是排除范围主干的兜底情形；海关总署是规则制定来源，不是统计行为主体。 |
| 55 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p0-root-15` | 6 | corrected | definition/未标明 | high | 本条是统计项目范围定义主干；“包括”后由十项具体化，不能把整句当条件。 |
| 56 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p1-一-16` | 6 | corrected | definition/未标明 | high | 第一项是统计项目定义的一部分；继承第六条主干，删除项号。 |
| 57 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p2-二-17` | 6 | corrected | definition/未标明 | high | 第二项是统计项目定义的一部分；条件应继承主干而非保留错误短语。 |
| 58 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p3-三-18` | 6 | corrected | definition/未标明 | high | 第三项是统计项目定义的一部分；收发货人是统计项目，不是义务主体。 |
| 59 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p4-四-19` | 6 | corrected | definition/未标明 | high | 第四项是统计项目定义的一部分；继承主干。 |
| 60 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p5-五-20` | 6 | corrected | definition/未标明 | high | 第五项是统计项目定义的一部分；继承主干。 |
| 61 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p6-六-21` | 6 | corrected | definition/未标明 | high | 第六项是统计项目定义的一部分；原条件重复本项，应删除并继承主干。 |
| 62 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p7-七-22` | 6 | corrected | definition/未标明 | high | 第七项是统计项目定义的一部分；原条件重复本项，应删除并继承主干。 |
| 63 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p8-八-23` | 6 | corrected | definition/未标明 | high | 第八项是统计项目定义的一部分；原条件错抄第七项，应删除并继承主干。 |
| 64 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p9-九-24` | 6 | corrected | definition/未标明 | high | 第九项是统计项目定义的一部分；原条件错抄第七项，应删除并继承主干。 |
| 65 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p10-十-25` | 6 | corrected | definition/未标明 | high | 第十项是统计项目定义的兜底部分；继承主干，不把项号当动作。 |
| 66 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a6-p11-root-26` | 6 | corrected | permission/海关总署 | high | 海关总署享有统计项目调整权；“根据”引导条件而不是动作，主体不能未标明。 |
| 67 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a7-p0-root-27` | 7 | corrected | procedure/海关 | high | 海关按商品目录归类统计；条号不应进入动作，统计方法不是适用条件。 |
| 68 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a7-p1-root-28` | 7 | corrected | procedure/海关 | high | 海关按目录规定计量单位统计数量；删除整句条件重复并承前句统计方法语境。 |
| 69 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a7-p2-root-29` | 7 | corrected | duty/海关总署 | high | 目录公布义务主体是海关总署；前句数量统计方法不是本句条件。 |
| 70 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a8-p0-root-30` | 8 | corrected | procedure/海关 | high | 海关按法定构成统计进口价格；价格构成是动作内容，不是条件。 |
| 71 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a8-p1-root-31` | 8 | corrected | procedure/海关 | medium | 出口价格统计与扣除出口关税是两个相连动作；受一行一结果限制保留复合模板，工程上应拆为“价格构成”和“税额扣除”两例。 |
| 72 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a9-p0-root-32` | 9 | corrected | duty/海关 | high | 海关是分别统计义务主体；原产国、启运国和境内目的地是动作对象。 |
| 73 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a9-p1-root-33` | 9 | corrected | duty/海关 | high | 海关是分别统计义务主体；最终目的国、运抵国和境内货源地是动作对象。 |
| 74 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a10-p0-root-34` | 10 | corrected | procedure/海关 | medium | 收发货人是统计对象，法人等是分类依据；统计主体应为海关，不能标法人。 |
| 75 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a11-p0-root-35` | 11 | corrected | procedure/海关 | medium | 海关按监管要求分类统计贸易方式；条号不应进入动作。 |
| 76 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a12-p0-root-36` | 12 | corrected | procedure/海关 | medium | 本条同时规定统计方法和运输方式枚举，不是纯定义；主体为海关。 |
| 77 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a13-p0-root-37` | 13 | corrected | procedure/海关 | high | 海关按放行日期统计进口货物日期；条号不应进入动作。 |
| 78 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a13-p0-root-38` | 13 | corrected | procedure/海关 | high | 海关按办结手续日期统计出口货物日期；继承同条进口日期统计语境。 |
| 79 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a14-p0-root-39` | 14 | corrected | duty/接受申报的海关 | high | 接受申报的海关是负责统计的主体，动作和条件均应围绕其统计职责。 |
| 80 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a15-p0-root-40` | 15 | corrected | definition/未标明 | high | 海关统计资料范围定义；删除条号和整句条件重复。 |
| 81 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a15-p1-root-41` | 15 | corrected | definition/未标明 | high | “所称”引出海关统计原始资料定义；继承上款资料范围语境。 |
| 82 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a16-p0-root-42` | 16 | corrected | duty/海关总署 | high | 海关总署是定期、无偿提供综合统计资料义务主体。 |
| 83 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a16-p1-root-43` | 16 | corrected | duty/直属海关 | high | 直属海关是提供资料义务主体；与海关总署条款同型但主体不同，不能混并。 |
| 84 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a17-p0-root-44` | 17 | corrected | duty/海关 | high | 海关负有建立公布制度和向社会公布信息两项复合义务；工程上可拆分。 |
| 85 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a17-p1-root-45` | 17 | corrected | permission/海关 | high | 海关根据社会公众需要提供统计服务，属服务阶段许可；原条件缺失。 |
| 86 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a18-p0-root-46` | 18 | corrected | duty/海关统计人员 | high | 保密义务主体是海关统计人员；“负有保密义务”应标duty而非other。 |
| 87 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a19-p0-root-47` | 19 | corrected | right/当事人 | high | 当事人查询权仅覆盖保存期限和自身申报资料；原动作误并入下一分句，time_scope应保留保存期限。 |
| 88 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a19-p0-root-48` | 19 | corrected | right/当事人 | high | 当事人对查询结果有疑问时可申请核实；承接查询权语境，标right而非孤立permission。 |
| 89 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a19-p0-root-49` | 19 | corrected | duty/海关 | high | 海关是核实、解答义务主体；条件来自当事人申请核实分句，不能标当事人。 |
| 90 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a20-p0-root-50` | 20 | rejected | rejected/非独立条件片段 | high | 本实例把“海关对当事人依法应当申报的项目有疑问的”这一条件单独抽成duty，未形成独立规范动作；同一分句的查询权已由下一实例承载，应拒绝为重复/非规范碎片。 |
| 91 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a20-p0-root-51` | 20 | corrected | permission/海关 | high | 海关对申报项目有疑问时有权查询；主体是海关，不是当事人。 |
| 92 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a20-p0-root-52` | 20 | corrected | duty/当事人 | high | 当事人答复义务以海关提出查询为条件；原动作残片和错承条件须修正。 |
| 93 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a21-p0-root-53` | 21 | corrected | liability/海关 | high | 未申报或申报不实并影响准确性时，海关责令更正；原动作和条件均残断。 |
| 94 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a21-p0-root-54` | 21 | corrected | liability/海关 | high | 需要行政处罚时依专门条例处罚；继承前句未申报或申报不实且影响准确性的触发条件。 |
| 95 | `external-audit-ff80818180e0a61301811e3e6c391f6f-a22-p0-root-55` | 22 | corrected | effect/未标明 | high | 按本条原文，施行日期为2006年3月1日；normalized元数据的2022-05-01是当前修订版本信息，不应据此改写本款。 |
| 96 | `external-audit-ff80818185567186018562ddd6a70690-a1-p0-root-1` | 1 | corrected | purpose/未标明 | high | 制定本法是立法目的动作；保护目的全文不应充当action_key主体或条件。 |
| 97 | `external-audit-ff80818185567186018562ddd6a70690-a2-p0-root-2` | 2 | corrected | procedure/未标明 | medium | 本条是地域和行为范围的法律适用规范；主体未明示，条件应拆为地域与活动两项。 |
| 98 | `external-audit-ff80818185567186018562ddd6a70690-a2-p1-root-3` | 2 | corrected | definition/未标明 | high | “是指”引出受保护野生动物定义；删除整句条件重复并继承适用范围语境。 |
| 99 | `external-audit-ff80818185567186018562ddd6a70690-a2-p2-root-4` | 2 | corrected | definition/未标明 | high | “是指”引出野生动物及其制品定义；与上款定义独立，不必人为继承。 |
| 100 | `external-audit-ff80818185567186018562ddd6a70690-a2-p3-root-5` | 2 | corrected | procedure/未标明 | high | 其他水生野生动物保护转适用渔业法等法律；法律是适用依据而非actor，条件保留排除范围。 |

## 重点修正与拆分/合并/拒绝判断

1. **主体纠错**：工会法第44—48、52—58条纠正把政府、企业、工作人员、法律等对象或来源当主体的问题；海关统计条例纠正把“组织”“法人”“人员”“未标明”等泛化或错绑主体。
2. **模态纠错**：税前列支、待遇同等对待、施行与废止改effect；工会经费用途、统计任务、保密等改duty；诉讼救济改right；法律责任条款统一liability；定义、目的和许可按文义保留或纠正。
3. **动作去残片**：删除条号、项号、尾部主体和“根据/并/予以”等残片；列表项继承主干动作，不再以“一、……”“四……”作为动作。
4. **条件、例外与期间**：第43条第二项税收效果回指第（二）项；第51—56条责任条件保留触发行为、结果和犯罪要件；第53/54条chapeau完整纳入列举项；海关条例第5、6条列举项分别继承主干；租赁期1年以下、保存期限、施行日期按各自语义处理。本片无真正但书例外，`exceptions` 均为空。
5. **拆分建议**：海关统计条例第8条第二款应拆为“出口价格构成”和“出口关税税额扣除”两例；第17条第一款可拆为“建立定期公布制度”和“向社会公布信息”两例。受一行一结果限制，本轮以完整复合模板保留，未丢动作。
6. **合并/拒绝**：同一分句内的复合动作保留在一条完整模板中；列表项与主干不合并，因为各自条件不同。第20条 `root-50` 是条件句误抽，应拒绝；查询权与答复义务分别由 `root-51`、`root-52` 承载。

## 需工程修复清单

1. 列表chapeau与列举项必须建立明确继承；第53/54条chapeau条件范围应指向各列举项span，列举项动作继承主干。
2. 条件scope必须指向实际来源句；第19条核实义务、第20条答复义务、第21条处罚分支的条件来自前一分句，不能继续指向自身或错抄前项。
3. `time_scope` 应区分规范施行期间与对象期限：第58条1950年日期不是本规范time_scope；海关条例第5条租赁期、第19条保存期限分别作为条件/权利期间。
4. 海关统计条例第22条原文为2006年3月1日施行；normalized元数据effective=2022-05-01可能表示修订版本施行信息。工程上应保留本条原文期间，并另存版本元数据，不能静默覆盖。
5. 对省略主体的规范保留“未标明”或按明确上下文补足；对第52条赔偿义务人、第51条刑责追诉主体不得臆造。
6. 若落库修正，需同步重算 `template.id`、span、quote_sha256和scope；本结果未修改inventory。

## 需仲裁清单（无needs_legal_review）

- 工会法第43条“主要用于”按duty还是较弱的用途指引表示；本稿取duty，但保留“主要”而非“仅”。
- 工会法第49条待遇同等对待的actor取受益的离休、退休人员；若schema要求actor只表示义务人，可改为“未标明”并另存受益对象。
- 海关统计条例第8条第二款和第17条第一款是否强制拆成两条；本稿按输入一行一条保留复合动作。
- 海关统计条例第22条原文施行日期与当前修订版本元数据的版本层级需在数据模型中区分。

## 校验与限制

- JSONL共100行，norm_id 100/100唯一且与输入顺序一致；每条包含规定字段。
- 98个corrected均提供完整template与applicability；confirmed_correct与rejected的修正对象为null；无非空corrected_quote。
- 所有corrected_inherited_from目标存在且无自引用；所有条件scope可由inventory span解析。
- 本轮只复核分配的100个实例，不推断全库缺陷率；所有可落地修正以 [norm-c250.jsonl](<reviews/round2/norm-review/results/norm-c250.jsonl>) 为准。
