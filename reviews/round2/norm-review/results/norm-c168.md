# norm-c168 规范实例逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c168.jsonl](<reviews/round2/norm-review/slices-compact/norm-c168.jsonl>) 全部 **100** 个实例，均属《中华人民共和国邮政法》（`external-audit-2c909fdd678bf17901678bf7bb6307f3`）第三十八条至第六十七条。
- 原文依据：[normalized 文档](<data/normalized/external-audit-2c909fdd678bf17901678bf7bb6307f3.json>)。100/100 原 quote 均为对应条文的逐字连续子串，100 个 norm_id 均能在 [inventory_v2.json](<data/semantic/inventory_v2.json>) 中唯一对应。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接涉及邮政法；本片仍出现同型问题：主体错绑、动作残片、条件中的情态/主体误继承、列表成员或但书被独立升格。该文档 inventory 的 skipped_fragments 为 0，100 条均为 main 区域、table={}。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7bb6307f3>)。本轮未修改 inventory、黄金集、源码或 Lean 文件。
- 判定粒度：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则；纯列表条件成员、孤立但书和重复碎片拒绝或并入主干。复合规范在单实例 schema 下给出暂定完整修正，并在工程清单中标明应拆分之处。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 9 | 9% |
| corrected | 76 | 76% |
| rejected | 15 | 15% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **90**，medium **10**，low **0**。

## 三、需工程修复清单

### P0：主体、规范身份与动作

1. **列表主款合并、成员拒绝**：`a44-p0-root-128` 合并 129—131；`a46-p0-root-136` 合并但书 137；`a47-p0-root-138` 拒绝并并入 139—142；`a48-p0-root-145` 合并 146—149；`a52-p0-root-163` 合并 164—169。
2. **第三十八条列表项继承主款**：109—112 的 modality 均改为 prohibition，actor_role 均为“任何单位和个人”，inherited_from 指向 `a38-p0-root-107`，action_key 去序号。
3. **主体错绑修复**：重点包括 113—116、123—127、132、134—135、150—151、156、159—162、170—172、174—178、179—180、183、186—190、193—202、204—206、208。禁止把“法律”“国务院”“机构”“部门”等泛称或授权依据当作具体义务主体。
4. **动作残片/整句复用修复**：113—114、117—118、121—124、133—135、144—145、150—151、155、170—171、177、186—190、192—196、198、202、204—205、208。条号、序号、下一分句主语和“下列”不得残留为 action_key。

### P1：模态、阶段、条件与例外

1. **模态修正**：113—114 用 power；121—124、174—176、185、190、202 用 duty；133—134、186—189 用 applicability；208 用 power。原 other/procedure 在权限、义务或准用场景中均不够准确。
2. **阶段修正**：154、158、185 为 execution；170—172、176 为 pre_decision；174—177 为 service；192—196、197—202 为 investigation；144 保留 execution。
3. **条件重建**：115—116 补制定资费/部门要求前提；125 补售出后；126 补停止使用；128 合并三项择一状态；136 补平常邮件损失；139—142 补邮件类型和损失状态；145 合并三项免责原因；150—151 分清国内/国际；155 补未查询且未索赔；157 改收到查询；163 合并六类许可条件；170—172 补申请范围；177 拆持证/登记；192—196 补依法履职/负责人批准；198 补监督检查；202 补知悉商业秘密；205 改接到申诉；208 补服务不符合标准。
4. **例外归并**：136 的 exceptions 吸收 137；145 的 exceptions 吸收“保价给据邮件不可抗力”但书。141 的资费三倍上限属责任内容，未误列为 exception。
5. **time_scope 修正**：126 为停止使用九十日前；127 为公告之日起一年；150 为交寄之日起一年；151 为交寄之日起一百八十日；155 明确国内/国际两档；156 为汇款之日起一年；157 为查询之日起二十日；205 为接到申诉之日起三十日。

### P2：引文、继承与拆分

- **corrected_quote 扩展 4 条**：128（第四十四条主款及三项）、136（第四十六条主款及但书）、145（第四十八条主款、三项及但书）、163（第五十二条主款及六项）。应用时须同步扩展 span 并重算 quote_sha256。
- **inherited_from 修复**：109—112 增加 107；118 清空 117；126 清空 125；127 保留 126；143—144 增加被披露/被限制的赔偿规则；155 增加 150/151；186—189 增加被准用规范；193—196 增加 192。
- **复合规范建议拆分**：121（数量确定/备案）、122（提出计划/报审）、126（批准/公告停售）、144（两类触发条件）、185（告知/交回/处理快件）、190（协会四项职能）、196（查封/扣押/开拆检查）、208（责令改正/罚款）。
- **table metadata**：100/100 为空且正确；无需触发 skipped-fragments 恢复分支。

## 四、需仲裁/建模口径确认

本轮没有必须中止的 `needs_legal_review`，100 条均可依仓内现行条文确定。以下为已给出可落地修正、但建议法律/建模小组确认表示口径的事项：

| # | 口径 | 本轮处理 | 涉及实例 |
|---:|---|---|---|
| 1 | 第四十三条第二款省略主体，且同句含批准权与公告停售义务 | 暂用复合 procedure，actor=国务院邮政管理部门、邮政企业；建议拆两条 | `a43-p1-root-126` |
| 2 | 第四十七条第二项挂号信件规则是否受“未保价”限定 | 按款项文义暂限定为未保价挂号信件，confidence=medium | `a47-p2-二-142` |
| 3 | 第五十九条准用规范的 inherited_from 应列到主条还是全部拆分实例 | 本轮尽量列到具体 norm_id，保留准用范围 | `a59-p0-root-186`—`189` |
| 4 | 第六十条行业协会职能无“应当”字样 | 作为法定职能用 duty，confidence=medium | `a60-p0-root-190` |
| 5 | 第六十七条同句含责令改正与罚款权限 | 单实例用 power 承载，建议工程拆条 | `a67-p0-root-208` |

## 五、逐条覆盖索引

> 完整 corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、evidence 与 official_url 见 [norm-c168.jsonl](<reviews/round2/norm-review/results/norm-c168.jsonl>)。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 关键依据 |
|---:|---|---:|---|---|---|
| 1 | `a38-p2-二-109` | 38 | corrected | high | 第三十八条主款规定“任何单位和个人不得有下列行为”，本项是独立禁止规范；原other、企业主体及序号残留均错误，禁止模态和主体应自主款继承。 |
| 2 | `a38-p3-三-110` | 38 | corrected | high | 本项承接第三十八条“任何单位和个人不得”主款，构成独立禁止；原other、企业主体、序号残留及把本项全文当条件均不准确。 |
| 3 | `a38-p4-四-111` | 38 | corrected | high | 本项承接第三十八条禁止主款；原other、企业主体、序号残留和“下列”占位条件均错误。 |
| 4 | `a38-p5-五-112` | 38 | corrected | high | 本项承接第三十八条禁止主款，动作完整但须去序号并改正模态与主体；原条件重复全文不能作为适用前提。 |
| 5 | `a39-p0-root-113` | 39 | corrected | high | “由……制定”配置资费标准制定权限，宜用power；主体是三个国务院部门会同，而非泛称政府，action_key不应残留条号或整句。 |
| 6 | `a39-p1-root-114` | 39 | corrected | high | 本条确认邮政企业对其他业务资费的市场调节自主权，宜用power；action_key应删去重复主语并保留“其他业务资费”范围。 |
| 7 | `a40-p0-root-115` | 40 | corrected | high | “应当听取”是义务；主体应精确为国务院有关部门，条件是制定邮政业务资费标准，原conditions为空遗漏触发前提。 |
| 8 | `a40-p1-root-116` | 40 | corrected | high | 义务主体是邮政企业；三部门提出要求是触发条件，不应混入action_key，原conditions为空因此遗漏该前提。 |
| 9 | `a41-p0-root-117` | 41 | corrected | high | 本款是邮资交付表示方式的确认规则，other可保留；action_key须去条号并把全文移出conditions，条件应清空。 |
| 10 | `a41-p1-root-118` | 41 | corrected | high | 本款是“邮资凭证”的范围定义，definition正确；定义自足，不应继承上一款表示规则，也不应把上一款全文作为条件。 |
| 11 | `a41-p2-root-119` | 41 | corrected | high | 本分句是独立禁止，主体为任何单位和个人；上一款“邮资交付表示”不是本禁止的适用条件，应清空。 |
| 12 | `a41-p2-root-120` | 41 | corrected | high | 本分句与同句前一分句构成第二项独立禁止；主体、模态正确，但原conditions错误继承上一款表示规则。 |
| 13 | `a42-p0-root-121` | 42 | corrected | medium | 原procedure泛标企业且action残留条号；句中“确定数量”与“报备案”复合，单实例暂按duty承载，工程层宜拆为数量确定权限和备案义务。 |
| 14 | `a42-p0-root-122` | 42 | corrected | medium | “报……审定”是发行计划提出后的法定程序义务；原other、泛称企业及整句条件均不准确，单实例暂保留复合动作。 |
| 15 | `a42-p0-root-123` | 42 | corrected | high | “负责……审查”构成法定审查职责；主体应为国务院邮政管理部门，而非国务院，action_key不应重复主体。 |
| 16 | `a42-p1-root-124` | 42 | corrected | high | “实施监督”是法定义务；原other、泛称部门及整句复制作条件均不妥，action_key应去主体。 |
| 17 | `a43-p0-root-125` | 43 | corrected | high | 禁止主体是邮资凭证持有人，“售出后”是时间条件；原未标明主体且把主体塞入conditions不正确。 |
| 18 | `a43-p1-root-126` | 43 | corrected | medium | 同句包含国务院邮政管理部门批准权和邮政企业公告、停售义务，原文省略主体；单实例暂以复合procedure承载，工程层应拆分。原继承持有人禁止规范错误。 |
| 19 | `a43-p1-root-127` | 43 | corrected | high | 兑换权主体是邮资凭证持有人；期限为公告之日起一年，原未标明主体及错误继承条件应清。继承126可保留，因为公告是兑换权触发前提。 |
| 20 | `a44-p0-root-128` | 44 | corrected | high | 主款是独立禁止，原action仅“使用”过泛；三项是择一条件而非三条独立义务，应合并为主款conditions，并扩展quote保存完整规则。 |
| 21 | `a44-p1-一-129` | 44 | rejected | high | 本项只是第四十四条主款“不得使用”的择一条件成员，已并入root-128；独立升格会造成与主款重复。 |
| 22 | `a44-p2-二-130` | 44 | rejected | high | 本项只是第四十四条主款“不得使用”的择一条件成员，已并入root-128；盖销、划销是客体状态，不是独立规范。 |
| 23 | `a44-p3-三-131` | 44 | rejected | high | 本项只是第四十四条主款“不得使用”的择一条件成员，已并入root-128；原国务院主体错误，但不应通过独立成例修复。 |
| 24 | `a44-p4-root-132` | 44 | corrected | high | 本款是独立禁止，原actor错标国务院；从四类邮政资费用品剪下图案是适用条件，action_key应补足客体。 |
| 25 | `a45-p0-root-133` | 45 | corrected | high | 本款是法律适用规范，applicability较procedure准确；主体未标明，action_key不应残留条号，条件应为普遍服务业务范围内的邮件和汇款损失赔偿。 |
| 26 | `a45-p1-root-134` | 45 | corrected | high | 本款是法律适用规范；“有关民事法律”是适用依据而不是行为主体，原actor=法律错误，整句不应复制作条件。 |
| 27 | `a45-p2-root-135` | 45 | corrected | high | 本款是定义，definition正确；定义没有行为主体，原actor=法律错误，定义全文不应作为conditions。 |
| 28 | `a46-p0-root-136` | 46 | corrected | high | 主款是责任排除规则；但书必须并入主款exceptions，原主款遗漏例外且consequence重复条号。扩展quote以保存完整规则。 |
| 29 | `a46-p0-root-137` | 46 | rejected | high | 这是第四十六条主款的但书例外，不是独立规范；已并入root-136的exceptions，原other/exception实例应拒绝。 |
| 30 | `a47-p0-root-138` | 47 | rejected | high | 这是第四十七条赔偿规则的列表引导句，具体赔偿规范由139—142承载；抽象“赔偿·下列”不能独立成规则，已并入各赔偿实例。 |
| 31 | `a47-p1-一-139` | 47 | corrected | high | 保价给据邮件丢失或全部损毁的赔偿规则；原procedure、序号残留及整句条件均不妥，应把丢失/全部损毁作为择一条件。 |
| 32 | `a47-p1-一-140` | 47 | corrected | high | 本句承接保价给据邮件规则，适用条件是部分损毁或内件短少；原procedure和整句条件不准确。 |
| 33 | `a47-p2-二-141` | 47 | corrected | high | 未保价给据邮件损失按实际损失赔偿并受资费三倍上限约束；上限属责任内容，不应另造例外。原procedure、序号及整句条件错误。 |
| 34 | `a47-p2-二-142` | 47 | corrected | medium | 挂号信件规则位于第四十七条第二项“未保价的给据邮件”项内，按文义暂限定为未保价挂号信件丢失、损毁；原procedure及整句条件不妥。 |
| 35 | `a47-p3-root-143` | 47 | corrected | high | “前款规定”指本条第一款全部赔偿规则，并非仅挂号信件；原conditions错误缩限。应继承139—142作为披露内容来源。 |
| 36 | `a47-p4-root-144` | 47 | corrected | high | 原action_key在“本条第”处截断；故意/重大过失或未履行披露义务是两项择一触发条件，且分别指向赔偿规则和143。 |
| 37 | `a48-p0-root-145` | 48 | corrected | high | 主款与三项原因及不可抗力但书应合并为完整责任排除规则；原action“赔偿·下列”是残片，三项不能独立升格。 |
| 38 | `a48-p1-一-146` | 48 | rejected | high | 本项是第四十八条责任排除主款的择一原因，且含“保价给据邮件”但书；已并入root-145，独立prohibition/exception实例不成立。 |
| 39 | `a48-p1-一-147` | 48 | rejected | high | 与root-146同属第四十八条第一项的重复碎片，动作仅为“抗力造成的保价的给据邮件的损失除外”；已并入root-145。 |
| 40 | `a48-p2-二-148` | 48 | rejected | high | 本项是第四十八条责任排除主款的择一原因，已并入root-145；原other/企业/序号均非独立规范语义。 |
| 41 | `a48-p3-三-149` | 48 | rejected | high | 本项是第四十八条责任排除主款的择一原因，已并入root-145；寄件人、收件人的过错是免责事由，不是独立行为规范。 |
| 42 | `a49-p0-root-150` | 49 | corrected | high | 国内邮件查询权主体是用户；原action把“对国际邮件”拼入国内规则，time_scope也混入两种期限，应拆清。 |
| 43 | `a49-p0-root-151` | 49 | corrected | high | 国际邮件查询权主体是用户，不是邮政企业；原conditions误承国内邮件，time_scope应仅为一百八十日。 |
| 44 | `a49-p1-root-152` | 49 | confirmed_correct | high | 查询国际邮件或规定边远地区邮件时，邮政企业六十日内告知查询结果；duty、企业角色、动作、两类触发条件、pre_decision阶段及quote均正确。 |
| 45 | `a49-p1-root-153` | 49 | confirmed_correct | high | 查询其他邮件时，邮政企业三十日内告知查询结果；duty、企业角色、动作、触发条件、pre_decision阶段及quote均正确。 |
| 46 | `a49-p1-root-154` | 49 | corrected | high | 查复期满未查到邮件触发赔偿义务；赔偿履行属execution，原pre_decision不准确，consequence应明确赔偿内容。 |
| 47 | `a49-p2-root-155` | 49 | corrected | high | 原action_key截断；未查询且未提出赔偿要求是两项并列条件，期限应指向第一款国内一年、国际一百八十日，并继承150/151。 |
| 48 | `a50-p0-root-156` | 50 | corrected | high | 汇款查询权主体是汇款人；原未标明主体不正确，时间条件应分离到time_scope。 |
| 49 | `a50-p0-root-157` | 50 | corrected | high | 二十日答复义务自用户查询之日起算，触发条件是收到汇款人查询；原条件误承汇款人一年查询窗口。 |
| 50 | `a50-p0-root-158` | 50 | corrected | high | 查复期满未查到汇款触发退还义务；退款属execution，原pre_decision不准确。 |
| 51 | `a51-p0-root-159` | 51 | corrected | high | 经营快递业务者负有取得许可义务；原文省略主体，按文义补足为快递业务经营者，原未标明不利于规则适用。 |
| 52 | `a51-p0-root-160` | 51 | corrected | high | 禁止主体是任何单位和个人，未经许可是适用条件；原actor仅个人会漏单位。 |
| 53 | `a51-p1-root-161` | 51 | corrected | high | 本款是独立外资禁止，主体为外商；原actor=个人且错误继承上句“未经许可，任何单位和个人”条件。 |
| 54 | `a51-p2-root-162` | 51 | corrected | high | 本款是定义，definition正确；定义无行为主体，原actor=个人错误，定义全文不应作为conditions。 |
| 55 | `a52-p0-root-163` | 52 | corrected | high | 主款是许可条件义务，六项应全部并入conditions；资本要求按经营范围择一，不能写成同时满足。原“具备下列条件/下列”过泛。 |
| 56 | `a52-p1-一-164` | 52 | rejected | high | 本项仅是第五十二条许可条件之一，已并入root-163；独立other规范会重复主款。 |
| 57 | `a52-p2-二-165` | 52 | rejected | high | 本项含三类经营范围的择一资本门槛，已并入root-163的单一资本条件；不应把三个门槛同时作为独立义务。 |
| 58 | `a52-p3-三-166` | 52 | rejected | high | 本项仅是第五十二条许可条件之一，已并入root-163；原序号和整句条件不是独立规范。 |
| 59 | `a52-p4-四-167` | 52 | rejected | high | 本项仅是第五十二条许可条件之一，已并入root-163；原序号和整句条件不是独立规范。 |
| 60 | `a52-p5-五-168` | 52 | rejected | high | 本项仅是第五十二条许可条件之一，已并入root-163；原序号和整句条件不是独立规范。 |
| 61 | `a52-p6-六-169` | 52 | rejected | high | 本项仅是第五十二条许可条件之一，已并入root-163；法律、行政法规是条件来源而不是行为主体。 |
| 62 | `a53-p0-root-170` | 53 | corrected | high | 省内经营许可申请的义务主体是申请人；原action拼入跨省/国际分支，且stage应为pre_decision。 |
| 63 | `a53-p0-root-171` | 53 | corrected | high | 跨省或国际快递许可申请的义务主体是申请人，不是受理机构；原conditions误承省内经营条件。 |
| 64 | `a53-p0-root-172` | 53 | corrected | high | 提交材料义务主体是许可申请人；原actor=机构错误，申请时是时间条件，阶段应为pre_decision。 |
| 65 | `a53-p1-root-173` | 53 | confirmed_correct | high | 受理申请的邮政管理部门应在四十五日内审查并作出批准或不予批准决定；duty、部门角色、动作、decision阶段、四十五日及quote均正确。 |
| 66 | `a53-p1-root-174` | 53 | corrected | high | 批准后颁证是决定后的履行行为，stage应为service；原other/decision及整句条件不妥。 |
| 67 | `a53-p1-root-175` | 53 | corrected | high | 不予批准后的书面通知和说明理由是法定义务；原other、整句复制作条件不妥，service阶段可保留。 |
| 68 | `a53-p2-root-176` | 53 | corrected | high | 审查许可申请时考虑国家安全并征求意见属决定前审查义务，stage应为pre_decision而非service。 |
| 69 | `a53-p3-root-177` | 53 | corrected | high | 本款是凭许可证登记后经营的市场准入程序；主体是申请人，不是部门，条件应拆为持证和完成登记。 |
| 70 | `a54-p0-root-178` | 54 | corrected | high | 义务主体是第五十四条定义的快递企业，而非泛称机构；设立分支机构、合并、分立是择一触发事件。 |
| 71 | `a55-p0-root-179` | 55 | corrected | high | 禁止主体特定为快递企业；原actor=企业过宽，会把邮政企业专营本身也纳入禁止。 |
| 72 | `a55-p0-root-180` | 55 | corrected | high | 禁止主体是快递企业；原actor=企业过宽，动作、modal和general阶段可保留。 |
| 73 | `a56-p0-root-181` | 56 | confirmed_correct | high | 快递企业经营非专营信件快递业务时应在封套显著位置标注“信件”；duty、企业角色、动作、条件、general阶段及quote均正确。 |
| 74 | `a56-p1-root-182` | 56 | corrected | high | 第二款是独立禁止，不应继承第一款“经营邮政企业专营业务范围以外的信件快递业务”条件；原条件污染应清空。 |
| 75 | `a57-p0-root-183` | 57 | corrected | high | 本句省略主体，按文义补足为经营国际快递业务的企业；原未标明不利于确定义务主体。 |
| 76 | `a57-p0-root-184` | 57 | confirmed_correct | high | 邮政管理部门和有关部门可以要求国际快递企业提供报关数据；permission、部门角色、动作、对象条件、general阶段及quote均正确。 |
| 77 | `a58-p0-root-185` | 58 | corrected | high | 停止经营触发告知、交回、处理快件三项复合义务；原pre_decision不准确，且工程层宜拆为三条。 |
| 78 | `a59-p0-root-186` | 59 | corrected | medium | 本句是准用规范，applicability较procedure准确；原action残留条号，且未列出被准用的具体规范，inherited_from应补全。 |
| 79 | `a59-p0-root-187` | 59 | corrected | medium | 本句把邮件处理场所规则准用于快件处理场所；applicability较procedure准确，应继承第十一条root-29。 |
| 80 | `a59-p0-root-188` | 59 | corrected | medium | 本句是多条邮件规则的准用，适用主体随被准用规范而变化，不能固定为快递企业；applicability及被准用规范清单应补全。 |
| 81 | `a59-p0-root-189` | 59 | corrected | medium | 本句将第四十五条第二款民事法律赔偿规则准用于快件；applicability较procedure准确，应继承root-134。 |
| 82 | `a60-p0-root-190` | 60 | corrected | medium | 本款规定行业协会法定职能，duty较procedure准确；主体是行业协会而非企业，action_key不应残留条号。复合职能宜由工程层拆分。 |
| 83 | `a60-p1-root-191` | 60 | confirmed_correct | high | 经营快递业务的企业应加强从业人员法制、职业道德和业务技能培训；duty、企业角色、动作、主体条件、general阶段及quote均正确。 |
| 84 | `a61-p0-root-192` | 61 | corrected | high | 主款授予监督检查措施权限，permission正确；“依法履行监督管理职责”才是条件，“下列”不能作为有效条件。 |
| 85 | `a61-p1-一-193` | 61 | corrected | high | 本项是主款授权的现场检查权，不是other/企业义务；主体应为邮政管理部门，并继承主款条件。 |
| 86 | `a61-p2-二-194` | 61 | corrected | high | 本项是调查了解权，主体是邮政管理部门，不是被了解情况的单位或个人；应继承主款授权。 |
| 87 | `a61-p3-三-195` | 61 | corrected | high | 本项是查阅复制权，主体是邮政管理部门，不是资料持有人；应继承主款授权并删除序号。 |
| 88 | `a61-p4-四-196` | 61 | corrected | high | 本项是批准后采取的查封、扣押、开拆检查权，原prohibition和动作残片均错误；三项权力复合，工程层宜拆分。 |
| 89 | `a62-p0-root-197` | 62 | corrected | high | 本条属监督检查权，stage应为investigation；原execution不准确，权限主体和动作可保留。 |
| 90 | `a63-p0-root-198` | 63 | corrected | high | “不得少于二人”禁止的是监督检查人员少于二人的状态；原action仅“少于二人”是残片，主体应精确为监督检查人员。 |
| 91 | `a63-p0-root-199` | 63 | confirmed_correct | high | 监督检查人员应当出示执法证件；duty、人员角色、动作、监督检查条件、investigation阶段及quote均正确。 |
| 92 | `a63-p0-root-200` | 63 | corrected | high | 配合义务主体是有关单位和个人，原actor仅个人漏单位；action“配合”过泛，应补足配合对象。 |
| 93 | `a63-p0-root-201` | 63 | corrected | high | 禁止主体是有关单位和个人，原actor仅个人漏单位；action应补足拒绝、阻碍的对象。 |
| 94 | `a64-p0-root-202` | 64 | corrected | high | “负有保密义务”是duty，不是other；主体是邮政管理部门工作人员，原actor=部门过泛，action不应残留条号。 |
| 95 | `a65-p0-root-203` | 65 | confirmed_correct | high | 邮政企业和快递企业应及时、妥善处理用户服务质量异议；duty、企业角色、完整动作、无条件、general阶段及quote均正确。 |
| 96 | `a65-p0-root-204` | 65 | corrected | high | 申诉权主体是用户，不是企业；原action拼入下一分句主体，三十日是部门答复期限而非用户申诉期间。 |
| 97 | `a65-p0-root-205` | 65 | corrected | high | 部门义务在接到申诉后触发，而非仅以用户不满意为条件；原conditions应改，time_scope和动作可保留。 |
| 98 | `a66-p0-root-206` | 66 | corrected | high | 举报权主体是任何单位和个人，原actor仅个人漏单位；条件“对违反本法规定的行为”正确。 |
| 99 | `a66-p0-root-207` | 66 | confirmed_correct | high | 邮政管理部门接到举报后应及时依法处理；duty、部门角色、动作、触发条件、general阶段及quote均正确。 |
| 100 | `a67-p0-root-208` | 67 | corrected | medium | 原实例只抽取罚款，漏掉同句“责令改正”；本条配置行政执法权，power较单一permission完整。工程层宜拆为责令改正与罚款权限。 |

## 六、校验与限制

- 结构校验：输出 100 行，norm_id 顺序和唯一性与输入一致；corrected 行 template/applicability 成对且 actor_role、stage、priority 一致；confirmed_correct/rejected 行修正字段均为 null。
- 文本校验：100/100 原 quote 是 normalized 对应条文的连续子串；4 条 corrected_quote 扩展引文亦经逐字校验。
- 限制：只复核分配的 100 个实例，不推断该法其他未分配实例或全库错误率；未修改 inventory、黄金集、源码或其他复核文件。
