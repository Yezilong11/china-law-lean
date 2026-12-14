# norm-c231 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c231.jsonl](<china-law-lean/reviews/round2/norm-review/slices-compact/norm-c231.jsonl>) 全部 **100** 个实例，覆盖《废弃电器电子产品回收处理管理条例》第15—35条（37个实例）与《中华人民共和国商标法实施条例》第1—13条（63个实例）。
- 原文依据：逐条读取 [废弃电器电子产品回收处理管理条例](<china-law-lean/data/normalized/external-audit-ff8080816f3e9784016f424f1b4a04d9.json>) 与 [商标法实施条例](<china-law-lean/data/normalized/external-audit-ff8080816f3e9784016f424ff3ad04e9.json>)。程序校验确认 **100/100 原 quote 与对应条文及 inventory span 逐字一致**；仅合并枚举条件时将 corrected_quote 扩展至完整条文。
- 库存核对：已解析 [inventory_v2.json](<china-law-lean/data/semantic/inventory_v2.json>)（schema_version=3），100/100 norm_id 均存在；compact 字段与 inventory 一致。全部实例为 `region=main`、`table={}`，两文档均无 skipped_fragments。
- 专家意见：已读取 [major-defects.md](<china-law-lean/reviews/legal-experts/major-defects.md>)/[major-defects.json](<china-law-lean/reviews/legal-experts/major-defects.json>) 与 [skipped-fragments.md](<china-law-lean/reviews/legal-experts/skipped-fragments.md>)/[skipped-fragments.json](<china-law-lean/reviews/legal-experts/skipped-fragments.json>)。major 两项针对劳动合同法、立法法，不直接涉及本切片；沿用其“主体不得由规制对象替代、动作不得为条号/连接词残片、触发条件不得丢失、枚举条件不得独立升格”的口径。skipped-fragments 的15个文档不含本切片两文档，无需恢复隔离碎片。
- 版本边界：仅复核仓内 normalized 版本，不把后续修正内容倒灌；未修改 inventory、黄金集、源码或其他报告。
- 官方来源：国家法律法规数据库《废弃电器电子产品回收处理管理条例》<https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f424f1b4a04d9>；《中华人民共和国商标法实施条例》<https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f424ff3ad04e9>。

## 二、判定口径

1. **模态**：义务、禁止、许可/权利按规范词区分；日期确定、视为送达/未提交、期限排除与施行日期用 `effect`；职权配置用 `power`；处罚用 `penalty`；处分/刑责用 `liability`；定义与立法目的分别用 `definition`、`purpose`。
2. **主体**：只把实际行为人、权利人、义务人或责任主体写入 actor_role。省级/市级生态环境主管部门、商标局、商标评审委员会、控制组织等不得泛化为政府、国家、企业、法律文件。
3. **动作与后果**：action_key 去条号、项号、主体前缀和残片；处罚的违法行为与责令改正、罚款、吊证等后果分字段；法律拟制效果可同时保留在 action_key 与 consequence。
4. **条件与继承**：申请前提、提交方式、但书例外、期限起算点分别入 conditions/exceptions/time_scope；同条并列资格条件、回避情形、期限排除期间合并至主干，拒绝独立枚举实例。
5. **拆分/合并**：第17条建立系统与报送数据、第4条证明商标要求使用与组织允许、第13条图样形式与尺寸等保留复合或分列现状，并在证据中标注工程上宜拆；第23条四项条件、第7条三项回避情形、第11条五类期间整体合并。
6. **quote/table**：100条原引文均准确，无表格误判；仅第23条、第7条、第11条主干扩展 corrected_quote 以覆盖被合并的枚举原文。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 2 | 2% |
| corrected | 86 | 86% |
| rejected | 12 | 12% |
| needs_legal_review | 0 | 0% |
| 合计 | 100 | 100% |

置信度：high **94**，medium **6**，low **0**。

### 拒绝实例（均非内容删除，而是合并至主干）

| norm_id | 合并目标 | 理由 |
|---|---|---|
| external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p1-一-44 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p0-root-43 | 本项只是第23条资格申请条件之一，无独立行为模态；已并入root-43的conditions。 |
| external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p2-二-45 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p0-root-43 | 本项只是第23条资格申请条件之一，无独立行为模态；已并入root-43的conditions，原继承root-44不成立。 |
| external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p3-三-46 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p0-root-43 | 本项只是第23条资格申请条件之一，无独立行为模态；已并入root-43的conditions，原继承root-45不成立。 |
| external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p4-四-47 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p0-root-43 | 本项只是第23条资格申请条件之一，无独立行为模态；已并入root-43的conditions；专业技术人员是条件内容，不是义务主体。 |
| external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p1-一-22 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p0-root-20 | 本项只是第7条回避情形之一，无独立行为规范；已并入root-20的duty与root-21的permission条件。 |
| external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p2-二-23 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p0-root-20 | 本项只是第7条回避情形之一，无独立行为规范；已并入root-20的duty与root-21的permission条件。 |
| external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p3-三-24 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p0-root-20 | 本项只是第7条回避情形之一，无独立行为规范；已并入root-20的duty与root-21的permission条件。 |
| external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p1-一-44 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p0-root-43 | 本项只是第11条不计入期限的期间之一，无独立行为规范；已并入root-43的conditions。 |
| external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p2-二-45 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p0-root-43 | 本项只是第11条不计入期限的期间之一，无独立行为规范；已并入root-43的conditions。 |
| external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p3-三-46 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p0-root-43 | 本项只是第11条不计入期限的期间之一，无独立行为规范；已并入root-43的conditions。 |
| external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p4-四-47 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p0-root-43 | 本项只是第11条不计入期限的期间之一，无独立行为规范；已并入root-43的conditions。 |
| external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p5-五-48 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p0-root-43 | 本项只是第11条不计入期限的期间之一，无独立行为规范；已并入root-43的conditions。 |

## 四、重点修复

- **主体错绑**：废弃电器条例第20、22、27—34条及商标条例第4、5、10条的主体错位；特别纠正“国务院/政府/国家/部门/法律文件/快递企业”等非实际规范主体。
- **模态与阶段**：处罚条目由 procedure/permission/other 改为 penalty；日期、视为送达、期限排除、施行日期改为 effect；许可申请、审查、调查、送达分别标 pre_decision、review/decision、investigation、service。
- **条件与例外**：第22条资格禁止的第34条例外、第9条提交日期第18条例外、邮戳/收寄日证据但书、第10条实际收到日/电子系统日期但书、第12条第二款特别计算均已结构化。
- **枚举合并**：第23条四项资格条件、第7条三项回避情形、第11条五类不计入期限期间分别并入主干，拒绝12个独立碎片。
- **动作残片**：清除条号、项号、以“并/的/该团体”等结尾的残片；第13条三维标志、图样形式/尺寸、声音标志等动作补全。
- **继承纠正**：第23条枚举链、第12条特别有效期对节假日顺延的错误继承、第13条不指定颜色/颜色组合/声音标志对前种标志的错误继承均已修正或清除。

## 五、建议回归断言

1. 第23条 root-43 必须含四项资格条件，root-44—47不得独立成规范；第7条 root-20/21必须各含三项回避情形，root-22—24拒绝；第11条 root-43必须含五类期间，root-44—48拒绝。
2. 第17条 root-35模态为duty、time_scope=不少于3年，不得为prohibition/少于3年。
3. 第22条 root-42 exceptions必须含本条例第三十四条；root-41三项准入条件不得合并成整句条件。
4. 第27—32条处罚主体必须是生产者/收货人/代理人、单位个人或处理企业，不得为处罚机关；第31、32条可以罚款仍为penalty。
5. 商标条例第9条日期规则均为effect，第18条例外与邮戳/收寄日证据但书不得丢失；第10条送达主体必须为商标局或商标评审委员会。
6. 第12条 root-87/88不得把一月/一日当time_scope；root-90不得继承root-89节假日顺延。
7. 第13条 root-94继承root-92而非root-56；root-99/100不得继承前种标志规则；root-96/98/100不得自引用。
8. 全部原quote保持与normalized逐字一致；四处合并主干的corrected_quote必须仍为对应条文连续子串。

## 六、逐条覆盖索引

完整修正模板、适用条件、继承、证据与官方链接见同目录 [norm-c231.jsonl](<china-law-lean/reviews/round2/norm-review/results/norm-c231.jsonl>)。

| # | norm_id | 条/款/项 | verdict | 模态/主体/阶段 | 核心判断 |
|---:|---|---|---|---|---|
| 1 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a15-p0-root-31 | 15/p0 | corrected | duty/未标明/general | 条文未明示处理行为主体，保留未标明；补处理活动条件，去除条号后动作完整。 |
| 2 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a15-p1-root-32 | 15/p1 | corrected | prohibition/未标明/general | 禁止规范主体在条文中省略，保留未标明；继承第15条处理活动语境，不把国家明令淘汰的对象属性当作主体。 |
| 3 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a16-p0-root-33 | 16/p0 | confirmed_correct | 保持原字段 | 第16条义务主体为处理企业，建立日常环境监测制度动作完整，阶段为一般执行义务，条件、例外、时间与继承均无实质错误。 |
| 4 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a17-p0-root-34 | 17/p0 | corrected | duty/处理企业/general | 去除条号并补足报送对象；同句含建立系统与报送数据两项义务，本行保留复合规则，工程上宜拆为两条。 |
| 5 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a17-p0-root-35 | 17/p0 | corrected | duty/处理企业/general | 不得少于3年是最低保存期限义务，不是禁止碎片；动作补保存对象，时间统一为不少于3年，并继承处理企业数据义务语境。 |
| 6 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a18-p0-root-36 | 18/p0 | corrected | right/处理企业/general | 享受税收优惠是处理企业依条件享有的权利，不是程序动作；去除条号并保留处理活动条件。 |
| 7 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a19-p0-root-37 | 19/p0 | corrected | duty/单位和个人/general | 原主体仅个人，遗漏单位；四类活动是适用条件，不应整体复制为条件文本。 |
| 8 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a20-p0-root-38 | 20/p0 | corrected | power/国务院资源综合利用、市场监督管理、生态环境、工业信息产业等主管部门/general | 国务院是各主管部门的上位限定而非规范主体；制定政策和技术规范属职权配置，改为power并去条号。 |
| 9 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a21-p0-root-39 | 21/p0 | corrected | duty/省级人民政府生态环境主管部门会同同级资源综合利用、商务、工业信息产业主管部门/general | 主体应为省级生态环境主管部门及会同的同级部门，不是泛称政府；去条号，编制与备案两个关联动作完整保留。 |
| 10 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a21-p1-root-40 | 21/p1 | confirmed_correct | 保持原字段 | 第21条第二款地方人民政府将回收处理基础设施纳入城乡规划的义务，主体、动作与一般阶段均正确。 |
| 11 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a22-p0-root-41 | 22/p0 | corrected | permission/企业/general | 本句是满足资格、登记、注明经营范围三项前提后的活动许可，不是单纯程序；主体不是公司专属，三项前提分别入conditions。 |
| 12 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a22-p1-root-42 | 22/p1 | corrected | prohibition/单位和个人/general | 禁止主体是未取得资格的单位和个人，不是公司；第34条集中处理场规定是但书例外，应移入exceptions。 |
| 13 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p0-root-43 | 23/p0 | corrected | duty/申请废弃电器电子产品处理资格的单位或者个人/pre_decision | 申请资格主体依条款语境补足；四项法定条件全部合并，不再仅以下列为条件，阶段为许可决定前。 |
| 14 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p1-一-44 | 23/p1/一 | rejected | 拒绝独立实例 | 本项只是第23条资格申请条件之一，无独立行为模态；已并入root-43的conditions。 |
| 15 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p2-二-45 | 23/p2/二 | rejected | 拒绝独立实例 | 本项只是第23条资格申请条件之一，无独立行为模态；已并入root-43的conditions，原继承root-44不成立。 |
| 16 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p3-三-46 | 23/p3/三 | rejected | 拒绝独立实例 | 本项只是第23条资格申请条件之一，无独立行为模态；已并入root-43的conditions，原继承root-45不成立。 |
| 17 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a23-p4-四-47 | 23/p4/四 | rejected | 拒绝独立实例 | 本项只是第23条资格申请条件之一，无独立行为模态；已并入root-43的conditions；专业技术人员是条件内容，不是义务主体。 |
| 18 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a24-p0-root-48 | 24/p0 | corrected | duty/申请废弃电器电子产品处理资格的单位或者个人/pre_decision | 申请义务主体不是未标明；补申请资格条件，阶段为许可申请。 |
| 19 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a24-p0-root-49 | 24/p0 | corrected | duty/受理申请的设区的市级人民政府生态环境主管部门/decision | 60日期限起算点是收到完整申请材料；动作补审查对象与两类决定，主体为受理机关。 |
| 20 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a25-p0-root-50 | 25/p0 | corrected | duty/县级以上地方人民政府生态环境主管部门/investigation | 原主体遗漏生态环境主管部门；监督检查阶段应为investigation。 |
| 21 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a26-p0-root-51 | 26/p0 | corrected | right/任何单位和个人/general | 检举权主体是任何单位和个人，不是仅个人；补违法行为条件。 |
| 22 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a26-p0-root-52 | 26/p0 | corrected | duty/有关部门/investigation | 保密与处理义务主体是有关部门；补收到检举条件，阶段为调查处理。 |
| 23 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a27-p0-root-53 | 27/p0 | corrected | penalty/电器电子产品生产者、进口电器电子产品的收货人或者其代理人/execution | 受罚主体应包括生产者、进口收货人及其代理人；违法行为与责令改正、罚款后果分字段，去条号；time_scope保留限期改正的期限属性。 |
| 24 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a28-p0-root-54 | 28/p0 | corrected | penalty/单位和个人/execution | 政府是处罚机关而非受罚主体；主体为单位和个人，违法行为与处罚后果分离。 |
| 25 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a29-p0-root-55 | 29/p0 | corrected | penalty/单位和个人/execution | 本条是行政处罚规范，不是程序；国家是技术工艺淘汰属性，不是主体，去条号并分离后果；time_scope保留限期改正的期限属性。 |
| 26 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a29-p0-root-56 | 29/p0 | corrected | penalty/具有废弃电器电子产品处理资格的处理企业/execution | 情节严重档继承root-55的违法行为；暂停、撤销处理资格只能适用于有资格的处理企业，处罚主体是市级生态环境主管部门，规范模态为penalty。 |
| 27 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a30-p0-root-57 | 30/p0 | corrected | penalty/单位和个人/execution | 政府是处罚机关，不是行为主体；污染处理行为与援引处罚后果分字段，模态为penalty。 |
| 28 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a31-p0-root-58 | 31/p0 | corrected | penalty/处理企业/execution | 主体是违法的处理企业，部门是处罚机关；可以罚款不改变整条penalty性质，四类违法行为完整保留；time_scope保留限期改正的期限属性。 |
| 29 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a32-p0-root-59 | 32/p0 | corrected | penalty/处理企业/execution | 主体是处理企业；两类违法行为与处罚后果分离，继承第16条日常监测义务语境；time_scope保留限期改正的期限属性。 |
| 30 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a33-p0-root-60 | 33/p0 | corrected | liability/有关行政主管部门的工作人员/general | 工作人员是责任主体；触发行为、犯罪条件与刑责后果分层，去条号。 |
| 31 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a33-p0-root-61 | 33/p0 | corrected | liability/有关行政主管部门的工作人员/general | 本分句是同一违法行为不构成犯罪时的处分责任，应继承root-60主体与行为，不能把刑责条件混入本行。 |
| 32 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a34-p0-root-62 | 34/p0 | corrected | permission/未标明/pre_decision | 条文未明示设立申请主体，保留未标明；省级政府是批准机关，设立许可条件单列。 |
| 33 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a34-p0-root-63 | 34/p0 | corrected | duty/废弃电器电子产品集中处理场/general | 义务主体是集中处理场，不是政府或国家；设施与达标两项要求完整保留。 |
| 34 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a34-p0-root-64 | 34/p0 | corrected | duty/废弃电器电子产品集中处理场/general | 同句第三项义务主体是集中处理场，不是国家；与root-63拆分正确。 |
| 35 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a34-p1-root-65 | 34/p1 | corrected | duty/废弃电器电子产品集中处理场/general | 规划符合义务主体是集中处理场，不是国家；去条号并保留批准设立语境。 |
| 36 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a34-p1-root-66 | 34/p1 | corrected | duty/废弃电器电子产品集中处理场/general | 产业升级义务主体是集中处理场，不是国家；与root-65为同条不同动作。 |
| 37 | external-audit-ff8080816f3e9784016f424f1b4a04d9-a35-p0-root-67 | 35/p0 | corrected | effect/未标明/general | 施行日期是法律效果，改为effect；去条号，time_scope保留完整起算日期。 |
| 38 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a1-p0-root-1 | 1/p0 | corrected | purpose/国务院/general | 行政法规制定主体是国务院；商标法是立法依据，不是主体；去条号并提取制定本条例。 |
| 39 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a2-p0-root-2 | 2/p0 | corrected | effect/未标明/general | 本句是商品商标规范向服务商标的适用扩展，改为effect并去条号；适用对象作为条件。 |
| 40 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a3-p0-root-3 | 3/p0 | corrected | duty/商标持有人/review | 商标持有人是义务主体，不是未标明；请求驰名保护是适用条件，阶段为审查。 |
| 41 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a3-p0-root-4 | 3/p0 | corrected | duty/商标局、商标评审委员会/review | 认定主体是商标局、商标评审委员会；审查需要与证据材料是认定依据，不能误承商标持有人的请求条件，故清除root-3继承。 |
| 42 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a4-p0-root-5 | 4/p0 | corrected | permission/未标明/service | 去条号；地理标志是可申请注册的客体，不是主体，申请注册阶段为service。 |
| 43 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a4-p1-root-6 | 4/p1 | corrected | permission/商品符合使用该地理标志条件的自然人、法人或者其他组织/general | 原主体错为控制组织；要求使用权属于符合条件的自然人、法人或其他组织，控制组织允许义务写入consequence，工程上宜另拆duty。 |
| 44 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a4-p1-root-7 | 4/p1 | corrected | permission/商品符合使用该地理标志条件的自然人、法人或者其他组织/general | 要求参加权主体是符合条件的自然人、法人或其他组织，不是组织；动作截断处补全。 |
| 45 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a4-p1-root-8 | 4/p1 | corrected | duty/该团体、协会或者其他组织/general | 接纳义务主体是团体、协会或者其他组织；补集体商标与商品符合条件，并继承root-44的请求语境。 |
| 46 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a4-p1-root-9 | 4/p1 | corrected | permission/不要求参加集体商标组织且商品符合使用该地理标志条件的自然人、法人或者其他组织/general | 正当使用权主体是不参加组织的合格使用人，不是组织；无权禁止作为法律后果，条件补足。 |
| 47 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a5-p0-root-10 | 5/p0 | corrected | duty/当事人/service | 提交代理委托书义务的委托条件不能缺失；阶段为商标申请服务。 |
| 48 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a5-p0-root-11 | 5/p0 | corrected | duty/当事人/service | 代理委托书内容义务承前款委托当事人；补条件并去除句号，阶段为service。 |
| 49 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a5-p0-root-12 | 5/p0 | corrected | duty/外国人或者外国企业/service | 主体不能仅标企业，遗漏外国人；补外国代理委托书条件并继承root-48。 |
| 50 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a5-p1-root-13 | 5/p1 | corrected | procedure/外国人或者外国企业/service | 公证认证是按对等原则办理的程序，主体为外国人或者外国企业；原整句条件改为材料范围。 |
| 51 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a5-p2-root-14 | 5/p2 | corrected | duty/申请商标注册或者转让商标的外国人或者外国企业/service | 主体不能仅标企业；区分申请注册或转让及外国人/外国企业两项条件，动作完整。 |
| 52 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a5-p2-root-15 | 5/p2 | corrected | procedure/商标局、商标评审委员会/service | 送达主体是商标局、商标评审委员会，不是法律文件；补指定接收人条件并继承root-51。 |
| 53 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a5-p3-root-16 | 5/p3 | corrected | definition/外国人或者外国企业/general | 定义模态正确，但阶段不是service；定义对象作为actor，定义内容不再重复入conditions，并清除无关继承。 |
| 54 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a6-p0-root-17 | 6/p0 | corrected | duty/商标注册申请人或者办理其他商标事宜的当事人/service | 中文使用义务主体是申请人或办理事宜的当事人；补申请/办事条件，阶段为service。 |
| 55 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a6-p1-root-18 | 6/p1 | corrected | duty/商标注册申请人或者办理其他商标事宜的当事人/service | 外文材料是附送译文义务的触发条件；主体承中文使用规则，阶段为service。 |
| 56 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a6-p1-root-19 | 6/p1 | corrected | effect/商标注册申请人或者办理其他商标事宜的当事人/service | 未附送产生视为未提交的法律效果，改为effect；条件保留外文材料与未附送两项。 |
| 57 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p0-root-20 | 7/p0 | corrected | duty/商标局、商标评审委员会工作人员/review | 回避义务主体是商标局、商标评审委员会工作人员；三类回避情形全部合并，阶段为review。 |
| 58 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p0-root-21 | 7/p0 | corrected | permission/当事人或者利害关系人/review | 要求回避权主体是当事人或者利害关系人；三类情形完整合并，阶段为review。 |
| 59 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p1-一-22 | 7/p1/一 | rejected | 拒绝独立实例 | 本项只是第7条回避情形之一，无独立行为规范；已并入root-20的duty与root-21的permission条件。 |
| 60 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p2-二-23 | 7/p2/二 | rejected | 拒绝独立实例 | 本项只是第7条回避情形之一，无独立行为规范；已并入root-20的duty与root-21的permission条件。 |
| 61 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a7-p3-三-24 | 7/p3/三 | rejected | 拒绝独立实例 | 本项只是第7条回避情形之一，无独立行为规范；已并入root-20的duty与root-21的permission条件。 |
| 62 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a8-p0-root-25 | 8/p0 | corrected | duty/以数据电文方式提交商标注册申请等有关文件的申请人/service | 义务主体是提交申请的申请人；数据电文提交是适用条件，阶段为service。 |
| 63 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a9-p0-root-26 | 9/p0 | corrected | effect/当事人/service | 本条是提交日期法律效果，不是other；第18条例外应入exceptions，直接递交条件单列。 |
| 64 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a9-p0-root-27 | 9/p0 | corrected | effect/当事人/service | 邮寄日期规则为effect；补提交对象与邮寄条件，第18条例外入exceptions。 |
| 65 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a9-p0-root-28 | 9/p0 | corrected | effect/当事人/service | 日期拟制规则为effect；但书实际邮戳日证据是例外，第18条排除亦应保留。 |
| 66 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a9-p0-root-29 | 9/p0 | corrected | effect/当事人/service | 快递企业是递交方式，不是规范主体；提交日期规则为effect，第18条例外入exceptions。 |
| 67 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a9-p0-root-30 | 9/p0 | corrected | effect/当事人/service | 收寄日不明时实际收到日规则为effect；两类例外分别保留，主体是递交文件的当事人。 |
| 68 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a9-p0-root-31 | 9/p0 | corrected | effect/当事人/service | 电子系统进入日期是提交日期法律效果；补数据电文条件与第18条例外。 |
| 69 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a9-p1-root-32 | 9/p1 | corrected | duty/当事人/service | 原条件错抄数据电文日期规则；本款义务是以给据邮件邮寄，阶段为service。 |
| 70 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a9-p2-root-33 | 9/p2 | corrected | effect/当事人/service | 本款是书面提交日期的证据规则，改为effect并去条号式整句，条件仅保留书面提交。 |
| 71 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a9-p2-root-34 | 9/p2 | corrected | effect/当事人/service | 数据库记录日期规则为effect；记录错误证据但书是例外，不再混入动作。 |
| 72 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a10-p0-root-35 | 10/p0 | corrected | permission/商标局或者商标评审委员会/service | 送达方式选择权主体是商标局或者商标评审委员会，不是未标明；去条号并保留文件条件。 |
| 73 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a10-p0-root-36 | 10/p0 | corrected | duty/商标局或者商标评审委员会/service | 征求同意义务主体是送达机关，不是当事人；补数据电文送达条件并继承root-72。 |
| 74 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a10-p0-root-37 | 10/p0 | corrected | effect/商标局或者商标评审委员会/service | 这是送达拟制效果，不是程序；主体为送达机关，条件为委托代理机构。 |
| 75 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a10-p1-root-38 | 10/p1 | corrected | effect/商标局或者商标评审委员会/service | 邮寄送达日期规则为effect；主体是送达机关，条件是邮寄送达。 |
| 76 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a10-p1-root-39 | 10/p1 | corrected | effect/商标局或者商标评审委员会/service | 15日视为送达是法律效果；实际收到日证明是例外，时间起算点完整保留。 |
| 77 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a10-p1-root-40 | 10/p1 | corrected | effect/商标局或者商标评审委员会/service | 直接递交日期规则为effect；主体为送达机关，不是当事人。 |
| 78 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a10-p1-root-41 | 10/p1 | corrected | effect/商标局或者商标评审委员会/service | 数据电文送达的15日拟制为effect；电子系统进入日证明是例外，主体为送达机关。 |
| 79 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a10-p1-root-42 | 10/p1 | corrected | permission/商标局或者商标评审委员会/service | 公告送达权主体是商标局或者商标评审委员会；无法送达是条件，30日视为送达作为后果。 |
| 80 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p0-root-43 | 11/p0 | corrected | effect/商标局、商标评审委员会/review | 本条是审查审理期限排除效果，不是other；五类期间全部合并，阶段为review。 |
| 81 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p1-一-44 | 11/p1/一 | rejected | 拒绝独立实例 | 本项只是第11条不计入期限的期间之一，无独立行为规范；已并入root-43的conditions。 |
| 82 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p2-二-45 | 11/p2/二 | rejected | 拒绝独立实例 | 本项只是第11条不计入期限的期间之一，无独立行为规范；已并入root-43的conditions。 |
| 83 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p3-三-46 | 11/p3/三 | rejected | 拒绝独立实例 | 本项只是第11条不计入期限的期间之一，无独立行为规范；已并入root-43的conditions。 |
| 84 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p4-四-47 | 11/p4/四 | rejected | 拒绝独立实例 | 本项只是第11条不计入期限的期间之一，无独立行为规范；已并入root-43的conditions。 |
| 85 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a11-p5-五-48 | 11/p5/五 | rejected | 拒绝独立实例 | 本项只是第11条不计入期限的期间之一，无独立行为规范；已并入root-43的conditions。 |
| 86 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a12-p0-root-49 | 12/p0 | corrected | effect/未标明/general | 期限起算规则为effect；本条第二款特别规定是例外，原整句条件拆分为适用范围与例外。 |
| 87 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a12-p0-root-50 | 12/p0 | corrected | effect/未标明/general | 一月是计算单位而非time_scope；年/月期限届满规则为effect，条件单列。 |
| 88 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a12-p0-root-51 | 12/p0 | corrected | effect/未标明/general | 一日是届满日规则而非time_scope；补年/月期限前提，继承root-87。 |
| 89 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a12-p0-root-52 | 12/p0 | corrected | effect/未标明/general | 节假日顺延规则为effect；时间不是模糊的一个工作日，而是节假日后第一个工作日，继承一般起算规则。 |
| 90 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a12-p1-root-53 | 12/p1 | corrected | effect/未标明/general | 本款是注册商标有效期的特别计算规则，不继承root-89节假日顺延；一月/一日不是time_scope，动作完整保留。 |
| 91 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p0-root-54 | 13/p0 | corrected | duty/商标注册申请人/service | 填报义务主体是商标注册申请人；补申请条件，阶段为service。 |
| 92 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p0-root-55 | 13/p0 | corrected | duty/商标注册申请人/service | 主体不是未标明；每件申请的材料与数量义务完整，继承分类填报语境。 |
| 93 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p0-root-56 | 13/p0 | corrected | duty/商标注册申请人/service | 颜色组合或着色图样申请的材料义务；主体补申请人，条件与数量保留。 |
| 94 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p0-root-57 | 13/p0 | corrected | duty/商标注册申请人/service | 不指定颜色是root-56的替代情形，不应继承root-56；本行继承一般申请材料义务root-92。 |
| 95 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p1-root-58 | 13/p1 | corrected | duty/商标注册申请人/service | 原条件不指定颜色仅适用于前句；图样清晰、材质与照片替代是一组要求，尺寸另由root-59承载。 |
| 96 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p1-root-59 | 13/p1 | corrected | duty/商标注册申请人/service | 尺寸要求独立成动作；主体补申请人，条件改为提交商标图样，清除自引用继承。 |
| 97 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p2-root-60 | 13/p2 | corrected | duty/商标注册申请人/service | 动作末尾的提交的商标图样是残片；三维标志声明、使用方式与三面形状图样要求完整保留。 |
| 98 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p2-root-61 | 13/p2 | corrected | duty/商标注册申请人/service | 三面视图要求与root-60拆分正确；清除自引用继承，主体补申请人。 |
| 99 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p3-root-62 | 13/p3 | corrected | duty/商标注册申请人/service | 颜色组合申请是独立情形，不应继承三维标志root-61；主体补申请人并清除错误继承。 |
| 100 | external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p4-root-63 | 13/p4 | corrected | duty/商标注册申请人/service | 声音标志申请是独立情形，不应继承颜色组合root-62；主体补申请人并清除错误继承。 |

## 七、校验

- JSONL：100行；norm_id 与输入切片顺序、集合完全一致；无重复、无遗漏。
- 字段：每行含 norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、confidence、evidence、official_url；需要时含 corrected_inherited_from。
- 原文：100/100 原quote与normalized及inventory span一致；4条 corrected_quote扩展均为完整条文连续原文。
- 保护范围：仅写入本报告与 norm-c231.jsonl，未修改 inventory、黄金集、源码。
