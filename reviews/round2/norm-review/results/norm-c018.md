# norm-c018 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c018.jsonl](<reviews/round2/norm-review/slices-compact/norm-c018.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国民法典》（`civil-code-2020`，2020 年公布，2021 年 1 月 1 日施行，仓内标记为现行有效）第二百六十二条至第三百零四条，实例序号 601—700。
- 原文依据：[civil-code-2020.json](<data/normalized/civil-code-2020.json>)。100/100 条原 `quote` 均为对应条文的逐字连续子串，100 个 `norm_id` 均与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 唯一对应；slice 与 inventory 的模板、span、applicability、继承及 table 字段逐项比对无不一致。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖民法典本片；本片仍出现其揭示的同类系统缺陷，包括法规文本作主体、条件残片、动作截断、对象/主体错位、自引用与错误串联。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中 `civil-code-2020` 的 `skipped_fragments` 为 0，不涉及附件/附表恢复。第262条列举主干 `root-600` 在上一切片，第304条第二款 `root-701` 在下一切片，均非本片漏抽。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf>)。本轮只写入本报告及同名 JSONL，未修改 inventory、黄金集、源码或 Lean 文件。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；列表分项继承主干，法律效果不冒充程序，纯条件不独立成规范，同文同义重复实例拒绝其一。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 96 | 96% |
| rejected | 3 | 3% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 88**，**medium 12**，**low 0**。

唯一 `confirmed_correct` 为第276条 `root-628`：义务主体法条未明示，保留 `未标明`，其余模态、动作、条件、阶段、引文、例外和继承均正确。其余保留实例至少有一项需要修正；**原引文 100/100 准确，本轮无 `corrected_quote` 非空行**。

修正字段分布如下（仅统计 96 个 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 43 | `other`/`procedure`/`liability` 泛化，权利、效果、权力、义务与禁止误判 |
| actor_role | 93 | 法规文本作主体、复合主体遗漏、未标明未补、对象作主体 |
| action_key | 59 | 条号/序号残留、连接词截断、条件或主体混入动作、对象缺失 |
| stage | 11 | 一般物权效果、决策程序、执行义务与争议救济混用 |
| conditions | 79 | “下列”占位、整句重复、主体混入、跨句污染、触发要件遗漏 |
| exceptions | 2 | 但书未入例外、例外范围不准 |
| priority | 5 | 主规则误标 `exception` |
| time_scope | 0 | 本片均无法定期间，无需修正 |
| inherited_from | 25 | 自引用、sibling 串联、列表分项未继承主干、错误跨模态继承 |
| consequence | 1 | 条文误复制为责任后果 |

## 三、主要缺陷与修正

### 3.1 模态与主体

- 第262条三项是集体所有权行使权限配置，改为 `power`，并继承上一切片 `root-600`；第263、266、269—271、274—275、280—283、297—302、304条等“享有权利”“属于所有”“受法律保护”“一并转让”“适用规定”分别归入 `right` 或 `effect`，不再泛化为 `other`/`procedure`/`liability`。
- “法律、法规”“国家”“企业”“个人”“政府”等在多处是规则来源、对象或背景，不是规范主体；已改为城镇集体、出资人、营利法人、业主、受侵害业主、有关行政主管部门等真实角色。
- 第278条九项共同决定事项由 `other` 改为 `duty`，主体统一为业主，并直接继承 `root-632`；第286条报告投诉与主管机关处理、第287条民事责任请求分别保留不同主体和模态。

### 3.2 动作、条件、例外与阶段

- 清理“第X条”“一/二/三”等版面残留，修复“利承担义务”“自行管理……也”“向……报告或者投诉有关行政主管部门”等截断或粘连动作。
- 删除“下列”占位、整句定义/效果重复入条件以及跨句污染；补入第292、295、304条等遗漏的法定触发条件。
- 第274、301、303条但书进入 `exceptions`，主规则 `priority` 恢复为空；第303条重大理由分割权限作为 root-692 的例外分支，不再把主义务标为 exception。
- 表决门槛、撤销请求权、物权保护请求、民事责任请求使用 `decision`/`review`；物业服务履约、应急处置配合、报告投诉处理使用 `execution`；一般归属与权能配置使用 `general`。

### 3.3 继承与拆分/合并

| 类型 | 实例 | 处理 |
|---|---|---|
| 列表继承 | 601—603 → root-600；633—641 → root-632 | 分项直接继承列举主干，不串接前一平级分项 |
| 同句不同动作 | 618/619；661/662；656/657；665/666 | 分别对应不同禁止、义务、权限或主体，保留拆分 |
| 同句不同主体/条件 | 694/695 | 按份共有人随时请求分割与共同共有人附条件请求分割分例 |
| 拒绝同文重复 | 675 | 与 676 同 span 同义务，675 动作为残片，拒绝并保留 676 |
| 拒绝条件误作禁止 | 691 | 不得分割约定是 692 的适用条件，非独立禁止；保留 692 义务与 693 例外权限 |
| 拒绝能力误作权限 | 698 | “可以分割”是实物可分割性，非许可；保留 699 的实物分割义务 |
| 同主体复合规范暂合并 | 616、620、659、687 | 权利/义务或同阶段多项义务共享主体与适用前提，本轮以完整复合模板承载并标 medium |

## 四、逐条复核表

完整 `corrected_template`、`corrected_applicability`、证据与官方链接见 [norm-c018.jsonl](<reviews/round2/norm-review/results/norm-c018.jsonl>)。下表列出每条裁决与关键修正。

| # | norm_id | 裁决 | 关键复核结论 | 置信度 |
|---:|---|---|---|---|
| 1 | `civil-code-2020-a262-p1-一-601` | corrected | power/村集体经济组织或者村民委员会/依法代表集体行使所有权/general；条件=属于村农民集体所有的；继承=600 | high |
| 2 | `civil-code-2020-a262-p2-二-602` | corrected | power/村内各该集体经济组织或者村民小组/依法代表集体行使所有权/general；条件=分别属于村内两个以上农民集体所有的；继承=600 | high |
| 3 | `civil-code-2020-a262-p3-三-603` | corrected | power/乡镇集体经济组织/代表集体行使所有权/general；条件=属于乡镇农民集体所有的；继承=600 | high |
| 4 | `civil-code-2020-a263-p0-root-604` | corrected | right/城镇集体/依照法律、行政法规的规定享有占有、使用、收益和处分的权利/general；条件=城镇集体所有的不动产和动产 | high |
| 5 | `civil-code-2020-a264-p0-root-605` | corrected | duty/农村集体经济组织或者村民委员会、村民小组/依照法律、行政法规以及章程、村规民约向本集体成员公布集体财产的状况/general | high |
| 6 | `civil-code-2020-a264-p0-root-606` | corrected | right/集体成员/查阅、复制相关资料/general | high |
| 7 | `civil-code-2020-a265-p0-root-607` | corrected | prohibition/任何组织或者个人/侵占、哄抢、私分、破坏集体所有的财产/general | high |
| 8 | `civil-code-2020-a265-p1-root-608` | corrected | right/受侵害的集体成员/请求人民法院予以撤销/review；条件=农村集体经济组织、村民委员会或者其负责人作出的决定侵害集体成员合法权益 | high |
| 9 | `civil-code-2020-a266-p0-root-609` | corrected | right/私人/对其合法的收入、房屋、生活用品、生产工具、原材料等不动产和动产享有所有权/general | high |
| 10 | `civil-code-2020-a267-p0-root-610` | corrected | prohibition/任何组织或者个人/侵占、哄抢、破坏私人的合法财产/general | high |
| 11 | `civil-code-2020-a268-p0-root-611` | corrected | permission/国家、集体和私人/出资设立有限责任公司、股份有限公司或者其他企业/general；条件=依法 | high |
| 12 | `civil-code-2020-a268-p0-root-612` | corrected | effect/出资人/按照约定或者出资比例享有资产收益、重大决策以及选择经营管理者等权利并履行义务/general；条件=国家、集体和私人所有的不动产或者动产投到企业的 | medium |
| 13 | `civil-code-2020-a269-p0-root-613` | corrected | right/营利法人/依照法律、行政法规以及章程对其不动产和动产享有占有、使用、收益和处分的权利/general | high |
| 14 | `civil-code-2020-a269-p1-root-614` | corrected | effect/营利法人以外的法人/对其不动产和动产的权利适用有关法律、行政法规以及章程的规定/general | high |
| 15 | `civil-code-2020-a270-p0-root-615` | corrected | effect/社会团体法人、捐助法人/依法所有的不动产和动产受法律保护/general | high |
| 16 | `civil-code-2020-a271-p0-root-616` | corrected | right/业主/对建筑物内的住宅、经营性用房等专有部分享有所有权，对专有部分以外的共有部分享有共有和共同管理的权利/general | medium |
| 17 | `civil-code-2020-a272-p0-root-617` | corrected | right/业主/对其建筑物专有部分享有占有、使用、收益和处分的权利/general | high |
| 18 | `civil-code-2020-a272-p0-root-618` | corrected | prohibition/业主/危及建筑物的安全/general；条件=业主行使权利；继承=617 | high |
| 19 | `civil-code-2020-a272-p0-root-619` | corrected | prohibition/业主/损害其他业主的合法权益/general；条件=业主行使权利；继承=617 | high |
| 20 | `civil-code-2020-a273-p0-root-620` | corrected | right/业主/对建筑物专有部分以外的共有部分享有权利，承担义务/general | medium |
| 21 | `civil-code-2020-a273-p0-root-621` | corrected | prohibition/业主/以放弃权利为由不履行义务/general | high |
| 22 | `civil-code-2020-a273-p1-root-622` | corrected | effect/业主/转让建筑物内的住宅、经营性用房时，其对共有部分享有的共有和共同管理的权利一并转让/general；条件=业主转让建筑物内的住宅、经营性用房；继承=620 | high |
| 23 | `civil-code-2020-a274-p0-root-623` | corrected | effect/业主/建筑区划内的道路属于业主共有/general；条件=建筑区划内的道路；例外=但是属于城镇公共道路的除外 | high |
| 24 | `civil-code-2020-a274-p0-root-624` | corrected | effect/业主/建筑区划内的绿地属于业主共有/general；条件=建筑区划内的绿地；例外=但是属于城镇公共绿地或者明示属于个人的除外 | high |
| 25 | `civil-code-2020-a274-p0-root-625` | corrected | effect/业主/建筑区划内的其他公共场所、公用设施和物业服务用房属于业主共有/general；条件=建筑区划内的其他公共场所、公用设施和物业服务用房 | high |
| 26 | `civil-code-2020-a275-p0-root-626` | corrected | effect/当事人/通过出售、附赠或者出租等方式约定规划用于停放汽车的车位、车库的归属/general；条件=建筑区划内，规划用于停放汽车的车位、车库 | high |
| 27 | `civil-code-2020-a275-p1-root-627` | corrected | effect/业主/占用业主共有的道路或者其他场地用于停放汽车的车位属于业主共有/general；条件=占用业主共有的道路或者其他场地用于停放汽车 | high |
| 28 | `civil-code-2020-a276-p0-root-628` | confirmed_correct | duty/未标明/首先满足业主的需要；条件完整，原抽取正确 | high |
| 29 | `civil-code-2020-a277-p0-root-629` | corrected | permission/业主/设立业主大会，选举业主委员会/general | high |
| 30 | `civil-code-2020-a277-p0-root-630` | corrected | effect/未标明/业主大会、业主委员会成立的具体条件和程序依照法律、法规的规定/general | medium |
| 31 | `civil-code-2020-a277-p1-root-631` | corrected | duty/地方人民政府有关部门、居民委员会/对设立业主大会和选举业主委员会给予指导和协助/general | high |
| 32 | `civil-code-2020-a278-p0-root-632` | corrected | duty/业主/共同决定下列事项/general | high |
| 33 | `civil-code-2020-a278-p1-一-633` | corrected | duty/业主/决定制定和修改业主大会议事规则/general；继承=632 | high |
| 34 | `civil-code-2020-a278-p2-二-634` | corrected | duty/业主/决定制定和修改管理规约/general；继承=632 | high |
| 35 | `civil-code-2020-a278-p3-三-635` | corrected | duty/业主/决定选举业主委员会或者更换业主委员会成员/general；继承=632 | high |
| 36 | `civil-code-2020-a278-p4-四-636` | corrected | duty/业主/决定选聘和解聘物业服务企业或者其他管理人/general；继承=632 | high |
| 37 | `civil-code-2020-a278-p5-五-637` | corrected | duty/业主/决定使用建筑物及其附属设施的维修资金/general；继承=632 | high |
| 38 | `civil-code-2020-a278-p6-六-638` | corrected | duty/业主/决定筹集建筑物及其附属设施的维修资金/general；继承=632 | high |
| 39 | `civil-code-2020-a278-p7-七-639` | corrected | duty/业主/决定改建、重建建筑物及其附属设施/general；继承=632 | high |
| 40 | `civil-code-2020-a278-p8-八-640` | corrected | duty/业主/决定改变共有部分的用途或者利用共有部分从事经营活动/general；继承=632 | high |
| 41 | `civil-code-2020-a278-p9-九-641` | corrected | duty/业主/决定有关共有和共同管理权利的其他重大事项/general；继承=632 | high |
| 42 | `civil-code-2020-a278-p10-root-642` | corrected | duty/业主/由专有部分面积占比三分之二以上的业主且人数占比三分之二以上的业主参与表决/decision；条件=业主共同决定事项 | high |
| 43 | `civil-code-2020-a278-p10-root-643` | corrected | duty/业主/经参与表决专有部分面积四分之三以上的业主且参与表决人数四分之三以上的业主同意/decision；条件=决定前款第六项至第八项规定的事项 | high |
| 44 | `civil-code-2020-a278-p10-root-644` | corrected | duty/业主/经参与表决专有部分面积过半数的业主且参与表决人数过半数的业主同意/decision；条件=决定前款其他事项 | high |
| 45 | `civil-code-2020-a279-p0-root-645` | corrected | prohibition/业主/违反法律、法规以及管理规约将住宅改变为经营性用房/general | high |
| 46 | `civil-code-2020-a279-p0-root-646` | corrected | duty/业主/遵守法律、法规以及管理规约，并经有利害关系的业主一致同意/general；条件=业主将住宅改变为经营性用房 | high |
| 47 | `civil-code-2020-a280-p0-root-647` | corrected | effect/业主大会或者业主委员会/决定对业主具有法律约束力/general；条件=业主大会或者业主委员会的决定 | high |
| 48 | `civil-code-2020-a280-p1-root-648` | corrected | right/受侵害的业主/请求人民法院予以撤销/review；条件=业主大会或者业主委员会作出的决定侵害业主合法权益 | high |
| 49 | `civil-code-2020-a281-p0-root-649` | corrected | effect/业主/建筑物及其附属设施的维修资金属于业主共有/general | high |
| 50 | `civil-code-2020-a281-p0-root-650` | corrected | permission/业主/将建筑物及其附属设施的维修资金用于电梯、屋顶、外墙、无障碍设施等共有部分的维修、更新和改造/general；条件=经业主共同决定 | medium |
| 51 | `civil-code-2020-a281-p0-root-651` | corrected | duty/未标明/定期公布建筑物及其附属设施的维修资金的筹集、使用情况/general；继承=清空 | medium |
| 52 | `civil-code-2020-a281-p1-root-652` | corrected | permission/业主大会或者业主委员会/依法申请使用建筑物及其附属设施的维修资金/general；条件=紧急情况下需要维修建筑物及其附属设施；继承=清空 | high |
| 53 | `civil-code-2020-a282-p0-root-653` | corrected | effect/业主/建设单位、物业服务企业或者其他管理人等利用业主的共有部分产生的收入，在扣除合理成本之后属于业主共有/general；条件=建设单位、物业服务企业或者其他管理人等利用业主的共有部分产生的收入；扣除合理成本之后 | high |
| 54 | `civil-code-2020-a283-p0-root-654` | corrected | effect/业主/有约定时按照约定分摊费用、分配收益等/general；条件=建筑物及其附属设施的费用分摊、收益分配等事项；有约定 | high |
| 55 | `civil-code-2020-a283-p0-root-655` | corrected | effect/业主/按照业主专有部分面积所占比例确定费用分摊、收益分配等/general；条件=没有约定或者约定不明确；继承=654 | high |
| 56 | `civil-code-2020-a284-p0-root-656` | corrected | permission/业主/自行管理建筑物及其附属设施/general；继承=清空 | high |
| 57 | `civil-code-2020-a284-p0-root-657` | corrected | permission/业主/委托物业服务企业或者其他管理人管理建筑物及其附属设施/general；继承=清空 | high |
| 58 | `civil-code-2020-a284-p1-root-658` | corrected | right/业主/依法更换建设单位聘请的物业服务企业或者其他管理人/general；条件=对建设单位聘请的物业服务企业或者其他管理人 | high |
| 59 | `civil-code-2020-a285-p0-root-659` | corrected | duty/物业服务企业或者其他管理人/依照本法第三编有关物业服务合同的规定管理建筑区划内的建筑物及其附属设施，接受业主的监督，并及时答复业主对物业服务情况提出的询问/execution；条件=根据业主的委托 | high |
| 60 | `civil-code-2020-a285-p1-root-660` | corrected | duty/物业服务企业或者其他管理人/执行政府依法实施的应急处置措施和其他管理措施，积极配合开展相关工作/execution；条件=政府依法实施的应急处置措施和其他管理措施 | high |
| 61 | `civil-code-2020-a286-p0-root-661` | corrected | duty/业主/遵守法律、法规以及管理规约/general | high |
| 62 | `civil-code-2020-a286-p0-root-662` | corrected | duty/业主/使相关行为符合节约资源、保护生态环境的要求/general | high |
| 63 | `civil-code-2020-a286-p0-root-663` | corrected | duty/业主/依法予以配合/execution；条件=物业服务企业或者其他管理人执行政府依法实施的应急处置措施和其他管理措施 | high |
| 64 | `civil-code-2020-a286-p1-root-664` | corrected | right/业主大会或者业主委员会/依照法律、法规以及管理规约请求行为人停止侵害、排除妨碍、消除危险、恢复原状、赔偿损失/review；条件=任意弃置垃圾、排放污染物或者噪声、违反规定饲养动物、违章搭建、侵占通道、拒付物业费等损害他人合法权益的行为 | high |
| 65 | `civil-code-2020-a286-p2-root-665` | corrected | right/有关当事人/向有关行政主管部门报告或者投诉/execution；条件=业主或者其他行为人拒不履行相关义务 | high |
| 66 | `civil-code-2020-a286-p2-root-666` | corrected | duty/有关行政主管部门/依法处理/execution；条件=业主或者其他行为人拒不履行相关义务；向有关行政主管部门报告或者投诉 | high |
| 67 | `civil-code-2020-a287-p0-root-667` | corrected | right/业主/请求建设单位、物业服务企业或者其他管理人以及其他业主承担民事责任/review；条件=建设单位、物业服务企业或者其他管理人以及其他业主侵害自己合法权益 | high |
| 68 | `civil-code-2020-a288-p0-root-668` | corrected | duty/不动产的相邻权利人/按照有利生产、方便生活、团结互助、公平合理的原则正确处理相邻关系/general | high |
| 69 | `civil-code-2020-a289-p0-root-669` | corrected | effect/不动产的相邻权利人/法律、法规对处理相邻关系有规定的，依照其规定/general；条件=法律、法规对处理相邻关系有规定 | medium |
| 70 | `civil-code-2020-a289-p0-root-670` | corrected | permission/不动产的相邻权利人/按照当地习惯/general；条件=法律、法规没有规定；继承=669 | medium |
| 71 | `civil-code-2020-a290-p0-root-671` | corrected | duty/不动产权利人/为相邻权利人用水、排水提供必要的便利/general | high |
| 72 | `civil-code-2020-a290-p1-root-672` | corrected | duty/不动产的相邻权利人/在不动产的相邻权利人之间合理分配自然流水的利用/general；条件=对自然流水的利用 | high |
| 73 | `civil-code-2020-a290-p1-root-673` | corrected | duty/不动产的相邻权利人/尊重自然流向/general；条件=对自然流水的排放 | high |
| 74 | `civil-code-2020-a291-p0-root-674` | corrected | duty/不动产权利人/提供必要的便利/general；条件=相邻权利人因通行等必须利用其土地 | high |
| 75 | `civil-code-2020-a292-p0-root-675` | rejected | 与 root-676 引文、span、主体和“提供必要便利”义务完全相同；本实例 action_key 只是条件与主体拼接残片，应拒绝重复实例，保留 root-676 作为唯一规范。 | high |
| 76 | `civil-code-2020-a292-p0-root-676` | corrected | duty/该土地、建筑物的权利人/提供必要的便利/general；条件=不动产权利人因建造、修缮建筑物以及铺设电线、电缆、水管、暖气和燃气管线等必须利用相邻土地、建筑物 | high |
| 77 | `civil-code-2020-a293-p0-root-677` | corrected | prohibition/建造建筑物的人/违反国家有关工程建设标准/general；条件=建造建筑物 | medium |
| 78 | `civil-code-2020-a293-p0-root-678` | corrected | prohibition/建造建筑物的人/妨碍相邻建筑物的通风、采光和日照/general；条件=建造建筑物 | medium |
| 79 | `civil-code-2020-a294-p0-root-679` | corrected | prohibition/不动产权利人/违反国家规定弃置固体废物，排放大气污染物、水污染物、土壤污染物、噪声、光辐射、电磁辐射等有害物质/general | high |
| 80 | `civil-code-2020-a295-p0-root-680` | corrected | prohibition/不动产权利人/危及相邻不动产的安全/general；条件=挖掘土地、建造建筑物、铺设管线以及安装设备等 | high |
| 81 | `civil-code-2020-a296-p0-root-681` | corrected | duty/不动产权利人/尽量避免对相邻的不动产权利人造成损害/general；条件=不动产权利人因用水、排水、通行、铺设管线等利用相邻不动产的 | high |
| 82 | `civil-code-2020-a297-p0-root-682` | corrected | permission/两个以上组织、个人/共有不动产或者动产/general | high |
| 83 | `civil-code-2020-a297-p0-root-683` | corrected | definition/未标明/共有包括按份共有和共同共有/general；继承=682 | high |
| 84 | `civil-code-2020-a298-p0-root-684` | corrected | right/按份共有人/对共有的不动产或者动产按照其份额享有所有权/general | high |
| 85 | `civil-code-2020-a299-p0-root-685` | corrected | right/共同共有人/对共有的不动产或者动产共同享有所有权/general | high |
| 86 | `civil-code-2020-a300-p0-root-686` | corrected | effect/共有人/按照约定管理共有的不动产或者动产/general | high |
| 87 | `civil-code-2020-a300-p0-root-687` | corrected | right/各共有人/对共有的不动产或者动产享有管理的权利并承担管理的义务/general；条件=没有约定或者约定不明确；继承=686 | medium |
| 88 | `civil-code-2020-a301-p0-root-688` | corrected | duty/共有人/经占份额三分之二以上的按份共有人或者全体共同共有人同意/general；条件=处分共有的不动产或者动产以及对共有的不动产或者动产作重大修缮、变更性质或者用途；例外=但是共有人之间另有约定的除外 | high |
| 89 | `civil-code-2020-a302-p0-root-689` | corrected | effect/共有人/有约定时按照约定负担共有物的管理费用以及其他负担/general；条件=共有人对共有物的管理费用以及其他负担；有约定 | high |
| 90 | `civil-code-2020-a302-p0-root-690` | corrected | duty/按份共有人、共同共有人/按照份额或者共同负担共有物的管理费用以及其他负担/general；条件=没有约定或者约定不明确；继承=689 | high |
| 91 | `civil-code-2020-a303-p0-root-691` | rejected | “共有人约定不得分割……以维持共有关系”是 root-692 义务的适用条件，不是法条另设的独立禁止；本实例把条件误切为 prohibition 且自引用，应拒绝，完整义务由 root-692 承载。 | high |
| 92 | `civil-code-2020-a303-p0-root-692` | corrected | duty/共有人/按照约定不分割共有的不动产或者动产/general；条件=共有人约定不得分割共有的不动产或者动产，以维持共有关系；例外=共有人有重大理由需要分割的，可以请求分割；继承=清空 | high |
| 93 | `civil-code-2020-a303-p0-root-693` | corrected | permission/共有人/请求分割/general；条件=共有人有重大理由需要分割；继承=692 | high |
| 94 | `civil-code-2020-a303-p0-root-694` | corrected | permission/按份共有人/随时请求分割/general；条件=没有约定或者约定不明确；继承=清空 | high |
| 95 | `civil-code-2020-a303-p0-root-695` | corrected | permission/共同共有人/请求分割/general；条件=没有约定或者约定不明确；共有的基础丧失或者有重大理由需要分割；继承=清空 | high |
| 96 | `civil-code-2020-a303-p0-root-696` | corrected | duty/因分割造成其他共有人损害的共有人/给予赔偿/general；条件=因分割造成其他共有人损害；继承=694,695 | medium |
| 97 | `civil-code-2020-a304-p0-root-697` | corrected | permission/共有人/协商确定分割方式/general | high |
| 98 | `civil-code-2020-a304-p0-root-698` | rejected | “可以分割且不会因分割减损价值”描述实物能否分割，不是许可；同一句的“应当对实物予以分割”已由 root-699 承载，本权限实例重复且 action_key 只是条件残片，应拒绝。 | high |
| 99 | `civil-code-2020-a304-p0-root-699` | corrected | duty/共有人/对实物予以分割/general；条件=达不成协议；共有的不动产或者动产可以分割且不会因分割减损价值；继承=697 | high |
| 100 | `civil-code-2020-a304-p0-root-700` | corrected | duty/共有人/对折价或者拍卖、变卖取得的价款予以分割/general；条件=难以分割或者因分割会减损价值；继承=699 | high |

## 五、校验与边界

- JSONL 共 100 行，`norm_id` 100/100 唯一且与输入切片顺序一致；每条均含 `norm_id`、`verdict`、`corrected_template`、`corrected_applicability`、`corrected_quote`、`corrected_inherited_from`、`confidence`、`evidence`、`official_url`。
- 96 个 corrected 的模板与 applicability 均完整；confirmed_correct 与 rejected 的修正对象为 null。所有非空继承目标均存在，且无自引用。
- 本片原引文、quote_sha256、span 与 normalized 条文一致；本轮未发现需要扩展引文或改动 table 的实例。
- 对法条未明示义务主体的第276、281条公布义务等，保留 `未标明` 而非臆断；对句义可确定的建造人、造成损害的共有人等，补足角色并标 medium confidence。
