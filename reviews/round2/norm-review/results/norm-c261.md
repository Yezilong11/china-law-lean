# norm-c261 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c261.jsonl` 全部 **100** 个实例，norm_id 唯一、无缺漏，覆盖《中华人民共和国劳动合同法》第18—45条。
- 原文依据：`data/normalized/labor-contract-law-2012.json`。100/100 输入引文均为对应条文连续原文，且与 `data/semantic/inventory_v2.json` 的 `span.quote` 逐字一致；本轮无需修正引文。
- 语义基线：`data/semantic/inventory_v2.json` 中该文档309个规范实例；本片100条全部可定位，逐项核对 template、applicability、span、inherited_from 与 table。该文档 `skipped_fragments=[]`。
- 交叉材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。major报告未直接覆盖本片第18—45条，但本轮沿用其“主体—动作—触发—例外—阶段”粒度、反对对象冒充主体、反对介词/连接词残片、反对条件污染的原则；skipped-fragments报告未列出劳动合同法，本片100条均为 `region=main`、`table={}`，不存在附件/表格误隔离问题。
- 官方法源：[中华人民共和国劳动合同法（国家法律法规数据库）](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf74d7106b3)。本轮以 normalized 的2012年版本为准，未以其他版本替换条文。
- 未修改 inventory、黄金集、源码或 normalized 原文；仅写入本结果 JSONL 和本报告。

## 2. 结论汇总

| 判定 | 数量 |
|---|---:|
| confirmed_correct | 14 |
| corrected | 86 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度分布：high=84，medium=16，low=0。

86个 corrected 实例的字段修正分布（同一实例可涉及多个字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 50 |
| actor_role | 50 |
| action_key | 65 |
| stage | 38 |
| conditions | 80 |
| exceptions | 3 |
| time_scope | 17 |
| inherited_from | 53 |
| quote | 0 |
| table | 0 |

### 关键发现

1. **主体纠偏**：试用期约定与工资支付主体改为用人单位；国家有关规定、法律/行政法规、人员、劳动行政部门等法源或对象不再冒充行为主体；工会、法院、承继用人单位等主体补全。
2. **列表项继承**：第26、38、39、40、41、42、44条列表项分别继承本条主干的无效、解除、裁员、禁止解除或终止规范，不再把项号文本当作独立动作，也不再串行继承上一并列项。
3. **模态与动作**：无效、部分有效、试用期包含、名称变更不影响履行、合并分立效果、拒绝违章指挥不视为违约等改为 effect；解除权限列表项恢复 permission；试用期“只能一次”和竞业限制人员范围按限制性规则处理。
4. **条件、例外与期间**：第21条两项解除例外、第25条两项违约金例外完整进入 exceptions；第45条但书不再同时复述为条件和例外；第19、24、37、40、41、42条期间补全相对起算点和上限。
5. **择一条件**：第38条末款暴力强迫劳动与违章冒险作业之间是“或者”，已合并为一个完整择一条件，避免被误建模为累积要件。
6. **拆分/合并/拒绝**：提出3项拆分建议（第23条第二款竞业限制与补偿、第24条第一款约定与禁止、第34条合同效力与承继履行）；无合并、无拒绝、无需外部法律仲裁。全部100条均为真实规范内容。
7. **引文与表格**：100/100引文准确，全部为正文区、空 table metadata；本轮 corrected_quote 与 corrected_table 均为 null。

## 3. 需工程修复清单

- **列表项父规则继承**：对“下列……无效/可以解除/不得解除/终止”结构，以本条主干为直接 inherited_from；禁止继承上一并列项。重点回归第26、38、39、40、41、42、44条。
- **主体—对象分离**：不得把“国家有关规定”“法律、行政法规”“劳动行政部门”“人员”等法源、接收机关或范围对象当作义务主体；工资支付、试用期约定、竞业限制适用主体应为用人单位。
- **动作边界**：删除本条号、项号及下一主体尾巴；禁止以“超过一个月/二年”“被依法追究刑事责任”等缺少规范动作的残片独立成例。
- **例外结构化**：第21条“除……外”的两项情形、第25条“除第22、23条外”的两项情形必须完整进入 exceptions；第45条但书作为独立 exception 规则，不再自我复制。
- **择一/累积关系**：保留“或者”与“且”的逻辑差异；第38条末款两类紧迫情形为择一，第40、41、42条多项要件为累积。
- **期间完整化**：time_scope 应保留“提前三十日”“试用期内提前三日”“竞业限制期限不得超过二年”“至相应情形消失时”等完整口径，不能只抽数字。
- **阶段映射**：工资支付、违约金、合同履行、续延归 execution；解除/裁员前置通知与报告归 pre_decision；法院确认无效、签发支付令归 decision；通知工会保留 service；一般合同规则归 general。
- **复合规范拆分**：至少落实第23条第二款、第24条第一款、第34条三项 split_note；当前一行结果已给出主规范，未擅自新增 norm_id。

## 4. 需仲裁清单

以下16条已给出可执行修正，但主体范围或阶段枚举属于建模口径选择，建议项目首席复核统一：

- `labor-contract-law-2012-a18-p0-root-50`：procedure / 用人单位与劳动者 / 适用集体合同规定 / general。本句是重新协商不成后的集体合同 fallback；动作不应复述条件，并应继承第18条首句的争议语境。
- `labor-contract-law-2012-a18-p0-root-51`：procedure / 用人单位与劳动者 / 实行同工同酬 / general。同工同酬是劳动报酬的确定规则，不是泛化other；主体为合同双方，条件保留无集体合同或未规定报酬。
- `labor-contract-law-2012-a18-p0-root-52`：procedure / 用人单位与劳动者 / 适用国家有关规定 / general。国家有关规定是适用法源，不是行为主体；本句主体应为合同双方，动作与条件分离。
- `labor-contract-law-2012-a19-p3-root-58`：effect / 用人单位与劳动者 / 试用期包含在劳动合同期限内 / general。本句确认试用期与劳动合同期限的包含关系，属于法律效果；定义内容不应复述为条件。
- `labor-contract-law-2012-a19-p3-root-59`：effect / 用人单位与劳动者 / 试用期不成立该期限为劳动合同期限 / general。仅约定试用期产生试用期不成立和期限转为劳动合同期限的法律效果，不是other。
- `labor-contract-law-2012-a22-p1-root-66`：prohibition / 用人单位与劳动者 / 约定或者要求支付超过用人单位提供的培训费用的违约金 / execution。本条限制违约金总额，不是劳动者单方禁止；应继承违反服务期触发语境，主体为约定/要求违约金的双方。
- `labor-contract-law-2012-a22-p2-root-68`：effect / 用人单位与劳动者 / 按照正常的工资调整机制提高劳动者在服务期期间的劳动报酬 / execution。本句是服务期不影响正常调薪的法律效果，不是procedure；动作提取提高劳动报酬，条件仅保留服务期约定。
- `labor-contract-law-2012-a24-p0-root-72`：other / 用人单位 / 将竞业限制适用于高级管理人员、高级技术人员和其他负有保密义务的人员 / general。本条限定竞业限制的人员范围，不是人员自身的规范；主体应为适用竞业限制的用人单位，动作去条号。
- `labor-contract-law-2012-a24-p1-root-74`：prohibition / 用人单位与劳动者 / 约定超过二年的竞业限制期限 / general。期限上限适用于双方约定的竞业限制；动作补全，并继承人员范围和约定语境。
- `labor-contract-law-2012-a28-p0-root-83`：procedure / 用人单位 / 参照本单位相同或者相近岗位劳动者的劳动报酬确定劳动报酬数额 / execution。报酬数额确定规则主体为支付报酬的用人单位，不是劳动者；应继承root-82的无效合同和已付出劳动语境。
- `labor-contract-law-2012-a34-p0-root-94`：effect / 承继其权利和义务的用人单位 / 原劳动合同继续有效并继续履行 / execution。合并、分立同时产生原合同继续有效和承继主体继续履行两个效果；本行以承继主体承载，并建议拆分。
- `labor-contract-law-2012-a40-p0-root-116`：permission / 用人单位 / 解除劳动合同 / pre_decision。解除权主体是用人单位，不是劳动者；通知或代通知金是解除前程序，阶段应为pre_decision。
- `labor-contract-law-2012-a41-p5-root-125`：duty / 用人单位 / 优先留用劳动者 / pre_decision。优先留用义务主体是用人单位，不是人员；动作明确留用对象，阶段为裁员决定前。
- `labor-contract-law-2012-a41-p9-root-129`：duty / 用人单位 / 通知被裁减的人员并在同等条件下优先招用被裁减的人员 / execution。本款是裁员后重新招用的通知与优先招用义务，阶段宜为execution，并继承root-120的裁员语境。
- `labor-contract-law-2012-a45-p0-root-147`：duty / 用人单位与劳动者 / 续延至相应的情形消失时终止 / execution。本条强制续延合同至保护情形消失，主体为合同双方，阶段为履行执行；应继承第42条保护情形。
- `labor-contract-law-2012-a45-p0-root-148`：procedure / 用人单位与劳动者 / 按照国家有关工伤保险的规定执行劳动合同终止 / execution。但书是对root-147续延规则的例外，不应把整句同时复制为条件和例外；主体为合同双方，按工伤保险规定执行终止。

## 5. 拆分、合并与拒绝汇总

| 类型 | 数量 | 处理 |
|---|---:|---|
| 建议拆分 | 3 | 见下列split_note |
| 合并 | 0 | 未发现应并入其他实例的独立残片 |
| 拒绝 | 0 | 100条均为规范内容 |
| needs_legal_review | 0 | 本地官方法源足以确认 |

- `labor-contract-law-2012-a23-p1-root-70`：建议拆为：用人单位约定竞业限制条款的permission；以及约定竞业限制后按月支付经济补偿的duty。
- `labor-contract-law-2012-a24-p0-root-73`：建议拆为：双方约定竞业限制范围、地域、期限的permission/procedure；以及竞业限制约定不得违反法律、法规的prohibition。
- `labor-contract-law-2012-a34-p0-root-94`：建议拆为：用人单位发生合并或分立时原劳动合同继续有效；承继其权利和义务的用人单位继续履行原劳动合同。

## 6. 逐条覆盖索引

| # | norm_id | 判定 | 置信度 | 纠正后语义/处理 | 证据与理由 |
|---:|---|---|---|---|---|
| 1 | `labor-contract-law-2012-a18-p0-root-49` | corrected | high | permission / 用人单位与劳动者 / 重新协商 / general | 原条件尾部混入主体，应只保留约定不明确并引发争议的触发事实。 依据：normalized《中华人民共和国劳动合同法》第18条；inventory原span labor-contract-law-2012#18/p0/root:0-49，原引文与条文逐字一致。region=main、table={}适当。 |
| 2 | `labor-contract-law-2012-a18-p0-root-50` | corrected | medium | procedure / 用人单位与劳动者 / 适用集体合同规定 / general；继承=1条 | 本句是重新协商不成后的集体合同 fallback；动作不应复述条件，并应继承第18条首句的争议语境。 依据：normalized《中华人民共和国劳动合同法》第18条；inventory原span labor-contract-law-2012#18/p0/root:49-64，原引文与条文逐字一致。region=main、table={}适当。 |
| 3 | `labor-contract-law-2012-a18-p0-root-51` | corrected | medium | procedure / 用人单位与劳动者 / 实行同工同酬 / general；继承=1条 | 同工同酬是劳动报酬的确定规则，不是泛化other；主体为合同双方，条件保留无集体合同或未规定报酬。 依据：normalized《中华人民共和国劳动合同法》第18条；inventory原span labor-contract-law-2012#18/p0/root:64-92，原引文与条文逐字一致。region=main、table={}适当。 |
| 4 | `labor-contract-law-2012-a18-p0-root-52` | corrected | medium | procedure / 用人单位与劳动者 / 适用国家有关规定 / general；继承=1条 | 国家有关规定是适用法源，不是行为主体；本句主体应为合同双方，动作与条件分离。 依据：normalized《中华人民共和国劳动合同法》第18条；inventory原span labor-contract-law-2012#18/p0/root:92-125，原引文与条文逐字一致。region=main、table={}适当。 |
| 5 | `labor-contract-law-2012-a19-p0-root-53` | corrected | high | prohibition / 用人单位 / 约定超过一个月的试用期 / general；期间=劳动合同期限三个月以上不满一年、试用期不得超过一个月 | 试用期由用人单位约定，原未标明及动作超过一个月缺少对象；补全禁止动作和完整期间。 依据：normalized《中华人民共和国劳动合同法》第19条；inventory原span labor-contract-law-2012#19/p0/root:0-33，原引文与条文逐字一致。region=main、table={}适当。 |
| 6 | `labor-contract-law-2012-a19-p0-root-54` | corrected | high | prohibition / 用人单位 / 约定超过二个月的试用期 / general；期间=劳动合同期限一年以上不满三年、试用期不得超过二个月 | 本项与上一项是平行合同期限档位，不应串行继承；主体应为用人单位，动作补全。 依据：normalized《中华人民共和国劳动合同法》第19条；inventory原span labor-contract-law-2012#19/p0/root:33-60，原引文与条文逐字一致。region=main、table={}适当。 |
| 7 | `labor-contract-law-2012-a19-p0-root-55` | corrected | high | prohibition / 用人单位 / 约定超过六个月的试用期 / general；期间=三年以上、试用期不得超过六个月 | 本项是独立期限档位，原继承上一项错误；补全禁止动作并保留三年以上及六个月上限。 依据：normalized《中华人民共和国劳动合同法》第19条；inventory原span labor-contract-law-2012#19/p0/root:60-91，原引文与条文逐字一致。region=main、table={}适当。 |
| 8 | `labor-contract-law-2012-a19-p1-root-56` | corrected | high | prohibition / 用人单位 / 重复约定试用期 / general | 只能约定一次是限制性禁止，不是other；原条件错抄上一款，改为同一用人单位与同一劳动者。 依据：normalized《中华人民共和国劳动合同法》第19条；inventory原span labor-contract-law-2012#19/p1/root:92-114，原引文与条文逐字一致。region=main、table={}适当。 |
| 9 | `labor-contract-law-2012-a19-p2-root-57` | confirmed_correct | high | 维持原实例 | 试用期禁止模态、用人单位主体、动作、条件、三个月期间及引文均正确。 依据：normalized《中华人民共和国劳动合同法》第19条；inventory原span labor-contract-law-2012#19/p2/root:115-155，原引文与条文逐字一致。region=main、table={}适当。 |
| 10 | `labor-contract-law-2012-a19-p3-root-58` | corrected | medium | effect / 用人单位与劳动者 / 试用期包含在劳动合同期限内 / general | 本句确认试用期与劳动合同期限的包含关系，属于法律效果；定义内容不应复述为条件。 依据：normalized《中华人民共和国劳动合同法》第19条；inventory原span labor-contract-law-2012#19/p3/root:156-170，原引文与条文逐字一致。region=main、table={}适当。 |
| 11 | `labor-contract-law-2012-a19-p3-root-59` | corrected | medium | effect / 用人单位与劳动者 / 试用期不成立该期限为劳动合同期限 / general | 仅约定试用期产生试用期不成立和期限转为劳动合同期限的法律效果，不是other。 依据：normalized《中华人民共和国劳动合同法》第19条；inventory原span labor-contract-law-2012#19/p3/root:170-200，原引文与条文逐字一致。region=main、table={}适当。 |
| 12 | `labor-contract-law-2012-a20-p0-root-60` | corrected | high | prohibition / 用人单位 / 支付低于本单位相同岗位最低档工资或者劳动合同约定工资百分之八十的试用期工资 / execution | 工资支付义务主体是用人单位，不是劳动者；动作须完整保留最低档工资或约定工资百分之八十下限。 依据：normalized《中华人民共和国劳动合同法》第20条；inventory原span labor-contract-law-2012#20/p0/root:0-68，原引文与条文逐字一致。region=main、table={}适当。 |
| 13 | `labor-contract-law-2012-a20-p0-root-61` | corrected | high | prohibition / 用人单位 / 支付低于用人单位所在地最低工资标准的试用期工资 / execution | 第二个累计下限的支付主体同样是用人单位；与root-60为并列禁止，不相互继承。 依据：normalized《中华人民共和国劳动合同法》第20条；inventory原span labor-contract-law-2012#20/p0/root:0-68，原引文与条文逐字一致。region=main、table={}适当。 |
| 14 | `labor-contract-law-2012-a21-p0-root-62` | corrected | high | prohibition / 用人单位 / 解除劳动合同 / general | 除但书外用人单位在试用期中不得解除；两项法定例外必须进入exceptions，不能混入条件。 依据：normalized《中华人民共和国劳动合同法》第21条；inventory原span labor-contract-law-2012#21/p0/root:0-56，原引文与条文逐字一致。region=main、table={}适当。 |
| 15 | `labor-contract-law-2012-a21-p0-root-63` | confirmed_correct | high | 维持原实例 | 试用期解除时说明理由的义务主体、动作、条件及一般阶段均正确。 依据：normalized《中华人民共和国劳动合同法》第21条；inventory原span labor-contract-law-2012#21/p0/root:56-83，原引文与条文逐字一致。region=main、table={}适当。 |
| 16 | `labor-contract-law-2012-a22-p0-root-64` | confirmed_correct | high | 维持原实例 | 专项培训后订立服务期协议的许可、主体、动作、条件及引文均正确。 依据：normalized《中华人民共和国劳动合同法》第22条；inventory原span labor-contract-law-2012#22/p0/root:0-53，原引文与条文逐字一致。region=main、table={}适当。 |
| 17 | `labor-contract-law-2012-a22-p1-root-65` | corrected | high | duty / 劳动者 / 按照约定向用人单位支付违约金 / execution | 违约金支付属于违约执行义务，stage应由general改为execution；主体、动作和触发条件正确。 依据：normalized《中华人民共和国劳动合同法》第22条；inventory原span labor-contract-law-2012#22/p1/root:54-83，原引文与条文逐字一致。region=main、table={}适当。 |
| 18 | `labor-contract-law-2012-a22-p1-root-66` | corrected | medium | prohibition / 用人单位与劳动者 / 约定或者要求支付超过用人单位提供的培训费用的违约金 / execution；继承=1条 | 本条限制违约金总额，不是劳动者单方禁止；应继承违反服务期触发语境，主体为约定/要求违约金的双方。 依据：normalized《中华人民共和国劳动合同法》第22条；inventory原span labor-contract-law-2012#22/p1/root:83-105，原引文与条文逐字一致。region=main、table={}适当。 |
| 19 | `labor-contract-law-2012-a22-p1-root-67` | corrected | high | prohibition / 用人单位 / 要求劳动者支付超过服务期尚未履行部分所应分摊的培训费用的违约金 / execution；继承=1条 | 动作应完整表达要求支付的违约金上限，并继承root-65的违反服务期条件；与root-66是累计上限。 依据：normalized《中华人民共和国劳动合同法》第22条；inventory原span labor-contract-law-2012#22/p1/root:105-143，原引文与条文逐字一致。region=main、table={}适当。 |
| 20 | `labor-contract-law-2012-a22-p2-root-68` | corrected | medium | effect / 用人单位与劳动者 / 按照正常的工资调整机制提高劳动者在服务期期间的劳动报酬 / execution | 本句是服务期不影响正常调薪的法律效果，不是procedure；动作提取提高劳动报酬，条件仅保留服务期约定。 依据：normalized《中华人民共和国劳动合同法》第22条；inventory原span labor-contract-law-2012#22/p2/root:144-190，原引文与条文逐字一致。region=main、table={}适当。 |
| 21 | `labor-contract-law-2012-a23-p0-root-69` | confirmed_correct | high | 维持原实例 | 双方约定保密事项的许可、主体、动作及引文均正确。 依据：normalized《中华人民共和国劳动合同法》第23条；inventory原span labor-contract-law-2012#23/p0/root:0-49，原引文与条文逐字一致。region=main、table={}适当。 |
| 22 | `labor-contract-law-2012-a23-p1-root-70` | corrected | high | permission / 用人单位 / 在劳动合同或者保密协议中与劳动者约定竞业限制条款并约定在解除或者终止劳动合同后在竞业限制期限内按月给予劳动者经济补偿 / general；期间=解除或者终止劳动合同后、竞业限制期限内、按月；建议拆分 | 主规范是约定竞业限制及补偿的许可；但补偿月在解除或终止后履行，理想上应拆出独立补偿义务，时间范围须保留。 依据：normalized《中华人民共和国劳动合同法》第23条；inventory原span labor-contract-law-2012#23/p1/root:50-129，原引文与条文逐字一致。region=main、table={}适当。 |
| 23 | `labor-contract-law-2012-a23-p1-root-71` | corrected | high | duty / 劳动者 / 按照约定向用人单位支付违约金 / execution；继承=1条 | 违反竞业限制的违约金支付属于执行义务，并应继承root-70的竞业限制约定语境。 依据：normalized《中华人民共和国劳动合同法》第23条；inventory原span labor-contract-law-2012#23/p1/root:129-159，原引文与条文逐字一致。region=main、table={}适当。 |
| 24 | `labor-contract-law-2012-a24-p0-root-72` | corrected | medium | other / 用人单位 / 将竞业限制适用于高级管理人员、高级技术人员和其他负有保密义务的人员 / general | 本条限定竞业限制的人员范围，不是人员自身的规范；主体应为适用竞业限制的用人单位，动作去条号。 依据：normalized《中华人民共和国劳动合同法》第24条；inventory原span labor-contract-law-2012#24/p0/root:0-46，原引文与条文逐字一致。region=main、table={}适当。 |
| 25 | `labor-contract-law-2012-a24-p0-root-73` | corrected | high | prohibition / 用人单位与劳动者 / 作出违反法律法规规定的竞业限制约定 / general；建议拆分 | 同句前段是范围、地域、期限的约定许可，后段是约定不得违法的禁止；本行承载禁止并建议拆分前段许可。 依据：normalized《中华人民共和国劳动合同法》第24条；inventory原span labor-contract-law-2012#24/p0/root:46-91，原引文与条文逐字一致。region=main、table={}适当。 |
| 26 | `labor-contract-law-2012-a24-p1-root-74` | corrected | medium | prohibition / 用人单位与劳动者 / 约定超过二年的竞业限制期限 / general；期间=竞业限制期限不得超过二年；继承=2条 | 期限上限适用于双方约定的竞业限制；动作补全，并继承人员范围和约定语境。 依据：normalized《中华人民共和国劳动合同法》第24条；inventory原span labor-contract-law-2012#24/p1/root:92-186，原引文与条文逐字一致。region=main、table={}适当。 |
| 27 | `labor-contract-law-2012-a25-p0-root-75` | corrected | high | prohibition / 用人单位 / 与劳动者约定由劳动者承担违约金 / general | 除第22、23条情形外禁止约定劳动者违约金；两项例外应从条件移至exceptions。 依据：normalized《中华人民共和国劳动合同法》第25条；inventory原span labor-contract-law-2012#25/p0/root:0-49，原引文与条文逐字一致。region=main、table={}适当。 |
| 28 | `labor-contract-law-2012-a26-p0-root-76` | corrected | high | effect / 未标明 / 劳动合同无效或者部分无效 / general | 本条是劳动合同无效或部分无效的法律效果主干，不是other；动作去除条号。 依据：normalized《中华人民共和国劳动合同法》第26条；inventory原span labor-contract-law-2012#26/p0/root:0-21，原引文与条文逐字一致。region=main、table={}适当。 |
| 29 | `labor-contract-law-2012-a26-p1-一-77` | corrected | high | effect / 未标明 / 劳动合同无效或者部分无效 / general；继承=1条 | 本项只是第26条无效效果的第一种触发情形，应继承root-76，不能以欺诈手段本身充当动作。 依据：normalized《中华人民共和国劳动合同法》第26条；inventory原span labor-contract-law-2012#26/p1/一:22-67，原引文与条文逐字一致。region=main、table={}适当。 |
| 30 | `labor-contract-law-2012-a26-p2-二-78` | corrected | high | effect / 未标明 / 劳动合同无效或者部分无效 / general；继承=1条 | 本项是无效效果的第二项触发条件；用人单位是条件中的行为主体，不是无效效果主体，应继承root-76。 依据：normalized《中华人民共和国劳动合同法》第26条；inventory原span labor-contract-law-2012#26/p2/二:68-94，原引文与条文逐字一致。region=main、table={}适当。 |
| 31 | `labor-contract-law-2012-a26-p3-三-79` | corrected | high | effect / 未标明 / 劳动合同无效或者部分无效 / general；继承=1条 | 法律、行政法规则是无效判断标准，不是行为主体；本项应继承root-76，阶段不为execution。 依据：normalized《中华人民共和国劳动合同法》第26条；inventory原span labor-contract-law-2012#26/p3/三:95-114，原引文与条文逐字一致。region=main、table={}适当。 |
| 32 | `labor-contract-law-2012-a26-p4-root-80` | corrected | high | procedure / 劳动争议仲裁机构或者人民法院 / 确认劳动合同无效或者部分无效 / decision；继承=1条 | 确认主体是劳动争议仲裁机构或者人民法院，动作是确认无效，不是泛化other；确认属裁判决定阶段。 依据：normalized《中华人民共和国劳动合同法》第26条；inventory原span labor-contract-law-2012#26/p4/root:115-152，原引文与条文逐字一致。region=main、table={}适当。 |
| 33 | `labor-contract-law-2012-a27-p0-root-81` | corrected | high | effect / 未标明 / 其他部分仍然有效 / general | 本条确认部分无效不影响其他部分效力的法律效果；动作只提取其他部分仍然有效。 依据：normalized《中华人民共和国劳动合同法》第27条；inventory原span labor-contract-law-2012#27/p0/root:0-35，原引文与条文逐字一致。region=main、table={}适当。 |
| 34 | `labor-contract-law-2012-a28-p0-root-82` | corrected | high | duty / 用人单位 / 向劳动者支付劳动报酬 / execution | 无效合同已付出劳动的报酬支付义务主体明确为用人单位；支付属execution，条件去除主体尾巴。 依据：normalized《中华人民共和国劳动合同法》第28条；inventory原span labor-contract-law-2012#28/p0/root:0-43，原引文与条文逐字一致。region=main、table={}适当。 |
| 35 | `labor-contract-law-2012-a28-p0-root-83` | corrected | medium | procedure / 用人单位 / 参照本单位相同或者相近岗位劳动者的劳动报酬确定劳动报酬数额 / execution；继承=1条 | 报酬数额确定规则主体为支付报酬的用人单位，不是劳动者；应继承root-82的无效合同和已付出劳动语境。 依据：normalized《中华人民共和国劳动合同法》第28条；inventory原span labor-contract-law-2012#28/p0/root:43-75，原引文与条文逐字一致。region=main、table={}适当。 |
| 36 | `labor-contract-law-2012-a29-p0-root-84` | confirmed_correct | high | 维持原实例 | 双方按劳动合同约定全面履行义务：duty、复合主体、动作、execution阶段及引文均正确。 依据：normalized《中华人民共和国劳动合同法》第29条；inventory原span labor-contract-law-2012#29/p0/root:0-36，原引文与条文逐字一致。region=main、table={}适当。 |
| 37 | `labor-contract-law-2012-a30-p0-root-85` | corrected | high | duty / 用人单位 / 按照劳动合同约定和国家规定向劳动者及时足额支付劳动报酬 / execution | 劳动报酬支付属于劳动合同履行义务，stage应由general改为execution；其余字段正确。 依据：normalized《中华人民共和国劳动合同法》第30条；inventory原span labor-contract-law-2012#30/p0/root:0-40，原引文与条文逐字一致。region=main、table={}适当。 |
| 38 | `labor-contract-law-2012-a30-p1-root-86` | corrected | high | permission / 劳动者 / 依法向当地人民法院申请支付令 / general | 原动作尾部混入下一主体人民法院；申请支付令的主体是劳动者，应截断动作。 依据：normalized《中华人民共和国劳动合同法》第30条；inventory原span labor-contract-law-2012#30/p1/root:41-94，原引文与条文逐字一致。region=main、table={}适当。 |
| 39 | `labor-contract-law-2012-a30-p1-root-87` | corrected | high | duty / 人民法院 / 依法发出支付令 / decision；继承=1条 | 法院签发支付令是决定行为，且须以劳动者依法申请为条件；原条件遗漏申请前提。 依据：normalized《中华人民共和国劳动合同法》第30条；inventory原span labor-contract-law-2012#30/p1/root:41-94，原引文与条文逐字一致。region=main、table={}适当。 |
| 40 | `labor-contract-law-2012-a31-p0-root-88` | confirmed_correct | high | 维持原实例 | 用人单位严格执行劳动定额标准的义务及execution阶段正确。 依据：normalized《中华人民共和国劳动合同法》第31条；inventory原span labor-contract-law-2012#31/p0/root:0-39，原引文与条文逐字一致。region=main、table={}适当。 |
| 41 | `labor-contract-law-2012-a31-p0-root-89` | confirmed_correct | high | 维持原实例 | 用人单位不得强迫或变相强迫加班的禁止规范正确。 依据：normalized《中华人民共和国劳动合同法》第31条；inventory原span labor-contract-law-2012#31/p0/root:0-39，原引文与条文逐字一致。region=main、table={}适当。 |
| 42 | `labor-contract-law-2012-a31-p0-root-90` | confirmed_correct | high | 维持原实例 | 用人单位安排加班后按国家规定支付加班费的义务正确。 依据：normalized《中华人民共和国劳动合同法》第31条；inventory原span labor-contract-law-2012#31/p0/root:39-69，原引文与条文逐字一致。region=main、table={}适当。 |
| 43 | `labor-contract-law-2012-a32-p0-root-91` | corrected | high | effect / 劳动者 / 不视为违反劳动合同 / general | 拒绝违章指挥、强令冒险作业不视为违约是法律效果，不是other；动作去除条号和整句复述。 依据：normalized《中华人民共和国劳动合同法》第32条；inventory原span labor-contract-law-2012#32/p0/root:0-42，原引文与条文逐字一致。region=main、table={}适当。 |
| 44 | `labor-contract-law-2012-a32-p1-root-92` | confirmed_correct | high | 维持原实例 | 劳动者对危害生命安全和身体健康的劳动条件提出批评、检举和控告的权利规范正确。 依据：normalized《中华人民共和国劳动合同法》第32条；inventory原span labor-contract-law-2012#32/p1/root:43-82，原引文与条文逐字一致。region=main、table={}适当。 |
| 45 | `labor-contract-law-2012-a33-p0-root-93` | corrected | high | effect / 用人单位 / 不影响劳动合同的履行 / execution | 名称等事项变更不影响履行是法律效果；动作与条件分离，阶段保持合同履行。 依据：normalized《中华人民共和国劳动合同法》第33条；inventory原span labor-contract-law-2012#33/p0/root:0-46，原引文与条文逐字一致。region=main、table={}适当。 |
| 46 | `labor-contract-law-2012-a34-p0-root-94` | corrected | medium | effect / 承继其权利和义务的用人单位 / 原劳动合同继续有效并继续履行 / execution；建议拆分 | 合并、分立同时产生原合同继续有效和承继主体继续履行两个效果；本行以承继主体承载，并建议拆分。 依据：normalized《中华人民共和国劳动合同法》第34条；inventory原span labor-contract-law-2012#34/p0/root:0-55，原引文与条文逐字一致。region=main、table={}适当。 |
| 47 | `labor-contract-law-2012-a35-p0-root-95` | confirmed_correct | high | 维持原实例 | 双方协商一致变更劳动合同的许可、主体、动作、条件及阶段正确。 依据：normalized《中华人民共和国劳动合同法》第35条；inventory原span labor-contract-law-2012#35/p0/root:0-33，原引文与条文逐字一致。region=main、table={}适当。 |
| 48 | `labor-contract-law-2012-a35-p0-root-96` | corrected | high | duty / 用人单位与劳动者 / 采用书面形式 / general；继承=1条 | 书面形式的适用条件是变更劳动合同，不是重复协商一致；应继承root-95的变更语境。 依据：normalized《中华人民共和国劳动合同法》第35条；inventory原span labor-contract-law-2012#35/p0/root:33-49，原引文与条文逐字一致。region=main、table={}适当。 |
| 49 | `labor-contract-law-2012-a35-p1-root-97` | corrected | high | duty / 用人单位与劳动者 / 各执一份变更后的劳动合同文本 / general；继承=1条 | 各执一份是双方义务，不是other；主体补全，条件改为变更劳动合同并继承书面形式规则。 依据：normalized《中华人民共和国劳动合同法》第35条；inventory原span labor-contract-law-2012#35/p1/root:50-74，原引文与条文逐字一致。region=main、table={}适当。 |
| 50 | `labor-contract-law-2012-a36-p0-root-98` | confirmed_correct | high | 维持原实例 | 双方协商一致解除劳动合同的许可、主体、动作、条件及阶段正确。 依据：normalized《中华人民共和国劳动合同法》第36条；inventory原span labor-contract-law-2012#36/p0/root:0-28，原引文与条文逐字一致。region=main、table={}适当。 |
| 51 | `labor-contract-law-2012-a37-p0-root-99` | corrected | high | permission / 劳动者 / 解除劳动合同 / service；期间=提前三十日 | 实体权利与通知程序正确，但time_scope应保留提前三十日，而非仅三十日。 依据：normalized《中华人民共和国劳动合同法》第37条；inventory原span labor-contract-law-2012#37/p0/root:0-35，原引文与条文逐字一致。region=main、table={}适当。 |
| 52 | `labor-contract-law-2012-a37-p0-root-100` | corrected | high | permission / 劳动者 / 解除劳动合同 / service；期间=试用期内提前三日 | 试用期解除权正确；time_scope应完整保留试用期内提前三日。 依据：normalized《中华人民共和国劳动合同法》第37条；inventory原span labor-contract-law-2012#37/p0/root:35-63，原引文与条文逐字一致。region=main、table={}适当。 |
| 53 | `labor-contract-law-2012-a38-p0-root-101` | confirmed_correct | high | 维持原实例 | 劳动者在用人单位具备第38条所列情形时解除劳动合同的权限主干正确。 依据：normalized《中华人民共和国劳动合同法》第38条；inventory原span labor-contract-law-2012#38/p0/root:0-31，原引文与条文逐字一致。region=main、table={}适当。 |
| 54 | `labor-contract-law-2012-a38-p1-一-102` | corrected | high | permission / 劳动者 / 解除劳动合同 / general；继承=1条 | 本项是第38条解除权的触发情形，不是独立procedure；应继承root-101并去除项号。 依据：normalized《中华人民共和国劳动合同法》第38条；inventory原span labor-contract-law-2012#38/p1/一:32-58，原引文与条文逐字一致。region=main、table={}适当。 |
| 55 | `labor-contract-law-2012-a38-p2-二-103` | corrected | high | permission / 劳动者 / 解除劳动合同 / general；继承=1条 | 本项为解除权触发情形，应继承root-101；动作、主体和模态随之修正。 依据：normalized《中华人民共和国劳动合同法》第38条；inventory原span labor-contract-law-2012#38/p2/二:59-75，原引文与条文逐字一致。region=main、table={}适当。 |
| 56 | `labor-contract-law-2012-a38-p3-三-104` | corrected | high | permission / 劳动者 / 解除劳动合同 / general；继承=1条 | 本项为解除权触发情形，不是execution独立义务；应继承root-101。 依据：normalized《中华人民共和国劳动合同法》第38条；inventory原span labor-contract-law-2012#38/p3/三:76-95，原引文与条文逐字一致。region=main、table={}适当。 |
| 57 | `labor-contract-law-2012-a38-p4-四-105` | corrected | high | permission / 劳动者 / 解除劳动合同 / general；继承=1条 | 用人单位是违法行为条件中的主体，解除权主体是劳动者；应继承root-101。 依据：normalized《中华人民共和国劳动合同法》第38条；inventory原span labor-contract-law-2012#38/p4/四:96-128，原引文与条文逐字一致。region=main、table={}适当。 |
| 58 | `labor-contract-law-2012-a38-p5-五-106` | corrected | high | permission / 劳动者 / 解除劳动合同 / general；继承=1条 | 本项是合同无效导致解除权的触发情形，应继承root-101，阶段不为execution。 依据：normalized《中华人民共和国劳动合同法》第38条；inventory原span labor-contract-law-2012#38/p5/五:129-158，原引文与条文逐字一致。region=main、table={}适当。 |
| 59 | `labor-contract-law-2012-a38-p6-六-107` | corrected | high | permission / 劳动者 / 解除劳动合同 / general；继承=1条 | 本项是兜底解除情形；原条件仅有下列情形之一丢失具体内容，应继承root-101。 依据：normalized《中华人民共和国劳动合同法》第38条；inventory原span labor-contract-law-2012#38/p6/六:159-188，原引文与条文逐字一致。region=main、table={}适当。 |
| 60 | `labor-contract-law-2012-a38-p7-root-108` | corrected | high | permission / 劳动者 / 立即解除劳动合同不需事先告知用人单位 / general | 两项紧迫违法情形下劳动者享有立即解除且无需事先告知的权限；动作与条件分离，阶段不为pre_decision。 依据：normalized《中华人民共和国劳动合同法》第38条；inventory原span labor-contract-law-2012#38/p7/root:189-274，原引文与条文逐字一致。region=main、table={}适当。 |
| 61 | `labor-contract-law-2012-a39-p0-root-109` | confirmed_correct | high | 维持原实例 | 劳动者具备第39条所列情形时用人单位解除劳动合同的权限主干正确。 依据：normalized《中华人民共和国劳动合同法》第39条；inventory原span labor-contract-law-2012#39/p0/root:0-31，原引文与条文逐字一致。region=main、table={}适当。 |
| 62 | `labor-contract-law-2012-a39-p1-一-110` | corrected | high | permission / 用人单位 / 解除劳动合同 / general；期间=试用期间；继承=1条 | 本项是第39条解除权的第一种情形，应继承root-109；不是孤立other。 依据：normalized《中华人民共和国劳动合同法》第39条；inventory原span labor-contract-law-2012#39/p1/一:32-52，原引文与条文逐字一致。region=main、table={}适当。 |
| 63 | `labor-contract-law-2012-a39-p2-二-111` | corrected | high | permission / 用人单位 / 解除劳动合同 / general；继承=1条 | 本项为解除权触发情形，应继承root-109并去除项号。 依据：normalized《中华人民共和国劳动合同法》第39条；inventory原span labor-contract-law-2012#39/p2/二:53-71，原引文与条文逐字一致。region=main、table={}适当。 |
| 64 | `labor-contract-law-2012-a39-p3-三-112` | corrected | high | permission / 用人单位 / 解除劳动合同 / general；继承=1条 | 本项为解除权触发情形，应继承root-109；严重失职等是条件而非动作。 依据：normalized《中华人民共和国劳动合同法》第39条；inventory原span labor-contract-law-2012#39/p3/三:72-98，原引文与条文逐字一致。region=main、table={}适当。 |
| 65 | `labor-contract-law-2012-a39-p4-四-113` | corrected | high | permission / 用人单位 / 解除劳动合同 / general；继承=1条 | 本项为解除权触发情形，应继承root-109；两种择一条件完整保留。 依据：normalized《中华人民共和国劳动合同法》第39条；inventory原span labor-contract-law-2012#39/p4/四:99-155，原引文与条文逐字一致。region=main、table={}适当。 |
| 66 | `labor-contract-law-2012-a39-p5-五-114` | corrected | high | permission / 用人单位 / 解除劳动合同 / general；继承=1条 | 本项为解除权触发情形，应继承root-109；不是孤立other。 依据：normalized《中华人民共和国劳动合同法》第39条；inventory原span labor-contract-law-2012#39/p5/五:156-188，原引文与条文逐字一致。region=main、table={}适当。 |
| 67 | `labor-contract-law-2012-a39-p6-六-115` | corrected | high | permission / 用人单位 / 解除劳动合同 / general；继承=1条 | 被依法追究刑事责任是本项解除条件，不是解除规范的consequence；模态应继承root-109的permission。 依据：normalized《中华人民共和国劳动合同法》第39条；inventory原span labor-contract-law-2012#39/p6/六:189-203，原引文与条文逐字一致。region=main、table={}适当。 |
| 68 | `labor-contract-law-2012-a40-p0-root-116` | corrected | medium | permission / 用人单位 / 解除劳动合同 / pre_decision；期间=提前三十日、额外支付一个月工资 | 解除权主体是用人单位，不是劳动者；通知或代通知金是解除前程序，阶段应为pre_decision。 依据：normalized《中华人民共和国劳动合同法》第40条；inventory原span labor-contract-law-2012#40/p0/root:0-60，原引文与条文逐字一致。region=main、table={}适当。 |
| 69 | `labor-contract-law-2012-a40-p1-一-117` | corrected | high | permission / 用人单位 / 解除劳动合同 / pre_decision；期间=规定的医疗期满后；继承=1条 | 本项是第40条解除权的医疗期满情形，应继承root-116并保留不能从事原工作及另行安排工作的双重要件。 依据：normalized《中华人民共和国劳动合同法》第40条；inventory原span labor-contract-law-2012#40/p1/一:61-113，原引文与条文逐字一致。region=main、table={}适当。 |
| 70 | `labor-contract-law-2012-a40-p2-二-118` | corrected | high | permission / 用人单位 / 解除劳动合同 / pre_decision；继承=1条 | 本项是解除权触发情形，应继承root-116；培训或调整后仍不能胜任是累积条件。 依据：normalized《中华人民共和国劳动合同法》第40条；inventory原span labor-contract-law-2012#40/p2/二:114-149，原引文与条文逐字一致。region=main、table={}适当。 |
| 71 | `labor-contract-law-2012-a40-p3-三-119` | corrected | high | permission / 用人单位 / 解除劳动合同 / pre_decision；继承=1条 | 本项是解除权触发情形，应继承root-116；客观变化、无法履行和协商未成均须保留。 依据：normalized《中华人民共和国劳动合同法》第40条；inventory原span labor-contract-law-2012#40/p3/三:150-215，原引文与条文逐字一致。region=main、table={}适当。 |
| 72 | `labor-contract-law-2012-a41-p0-root-120` | corrected | high | permission / 用人单位 / 裁减人员 / pre_decision；期间=提前三十日 | 劳动行政部门是报告接收机关，不是裁减主体；应补足人数门槛、说明听取意见和报告程序，阶段为pre_decision。 依据：normalized《中华人民共和国劳动合同法》第41条；inventory原span labor-contract-law-2012#41/p0/root:0-110，原引文与条文逐字一致。region=main、table={}适当。 |
| 73 | `labor-contract-law-2012-a41-p1-一-121` | corrected | high | permission / 用人单位 / 裁减人员 / pre_decision；继承=1条 | 本项是经济性裁员的触发情形，不是企业重整程序；应继承root-120。 依据：normalized《中华人民共和国劳动合同法》第41条；inventory原span labor-contract-law-2012#41/p1/一:111-129，原引文与条文逐字一致。region=main、table={}适当。 |
| 74 | `labor-contract-law-2012-a41-p2-二-122` | corrected | high | permission / 用人单位 / 裁减人员 / pre_decision；继承=1条 | 本项是经济性裁员的触发情形，应继承root-120；动作、主体和模态随之修正。 依据：normalized《中华人民共和国劳动合同法》第41条；inventory原span labor-contract-law-2012#41/p2/二:130-145，原引文与条文逐字一致。region=main、table={}适当。 |
| 75 | `labor-contract-law-2012-a41-p3-三-123` | corrected | high | permission / 用人单位 / 裁减人员 / pre_decision；继承=1条 | 本项是经济性裁员的触发情形，应继承root-120并保留变更劳动合同后仍需裁员的累积条件。 依据：normalized《中华人民共和国劳动合同法》第41条；inventory原span labor-contract-law-2012#41/p3/三:146-186，原引文与条文逐字一致。region=main、table={}适当。 |
| 76 | `labor-contract-law-2012-a41-p4-四-124` | corrected | high | permission / 用人单位 / 裁减人员 / pre_decision；继承=1条 | 本项是经济性裁员的兜底触发情形，应继承root-120；不是execution独立义务。 依据：normalized《中华人民共和国劳动合同法》第41条；inventory原span labor-contract-law-2012#41/p4/四:187-229，原引文与条文逐字一致。region=main、table={}适当。 |
| 77 | `labor-contract-law-2012-a41-p5-root-125` | corrected | medium | duty / 用人单位 / 优先留用劳动者 / pre_decision | 优先留用义务主体是用人单位，不是人员；动作明确留用对象，阶段为裁员决定前。 依据：normalized《中华人民共和国劳动合同法》第41条；inventory原span labor-contract-law-2012#41/p5/root:230-247，原引文与条文逐字一致。region=main、table={}适当。 |
| 78 | `labor-contract-law-2012-a41-p6-一-126` | corrected | high | duty / 用人单位 / 优先留用劳动者 / pre_decision；继承=1条 | 本项是优先留用义务的第一类人员，应继承root-125；不是孤立other。 依据：normalized《中华人民共和国劳动合同法》第41条；inventory原span labor-contract-law-2012#41/p6/一:248-272，原引文与条文逐字一致。region=main、table={}适当。 |
| 79 | `labor-contract-law-2012-a41-p7-二-127` | corrected | high | duty / 用人单位 / 优先留用劳动者 / pre_decision；继承=1条 | 本项是优先留用义务的第二类人员，应继承root-125。 依据：normalized《中华人民共和国劳动合同法》第41条；inventory原span labor-contract-law-2012#41/p7/二:273-293，原引文与条文逐字一致。region=main、table={}适当。 |
| 80 | `labor-contract-law-2012-a41-p8-三-128` | corrected | high | duty / 用人单位 / 优先留用劳动者 / pre_decision；继承=1条 | 本项是优先留用义务的第三类人员，应继承root-125；主体不应为人员。 依据：normalized《中华人民共和国劳动合同法》第41条；inventory原span labor-contract-law-2012#41/p8/三:294-323，原引文与条文逐字一致。region=main、table={}适当。 |
| 81 | `labor-contract-law-2012-a41-p9-root-129` | corrected | medium | duty / 用人单位 / 通知被裁减的人员并在同等条件下优先招用被裁减的人员 / execution；期间=六个月内；继承=1条 | 本款是裁员后重新招用的通知与优先招用义务，阶段宜为execution，并继承root-120的裁员语境。 依据：normalized《中华人民共和国劳动合同法》第41条；inventory原span labor-contract-law-2012#41/p9/root:324-384，原引文与条文逐字一致。region=main、table={}适当。 |
| 82 | `labor-contract-law-2012-a42-p0-root-130` | confirmed_correct | high | 维持原实例 | 第42条禁止用人单位依第40、41条解除劳动合同的主干规范正确。 依据：normalized《中华人民共和国劳动合同法》第42条；inventory原span labor-contract-law-2012#42/p0/root:0-48，原引文与条文逐字一致。region=main、table={}适当。 |
| 83 | `labor-contract-law-2012-a42-p1-一-131` | corrected | high | prohibition / 用人单位 / 依照本法第四十条、第四十一条的规定解除劳动合同 / general；期间=离岗前、诊断或者医学观察期间；继承=1条 | 本项是第42条禁止解除的保护情形，不是调查阶段孤立规范；应继承root-130并保留择一条件。 依据：normalized《中华人民共和国劳动合同法》第42条；inventory原span labor-contract-law-2012#42/p1/一:49-102，原引文与条文逐字一致。region=main、table={}适当。 |
| 84 | `labor-contract-law-2012-a42-p2-二-132` | corrected | high | prohibition / 用人单位 / 依照本法第四十条、第四十一条的规定解除劳动合同 / general；继承=1条 | 本项是禁止解除的保护情形，应继承root-130；阶段不为investigation。 依据：normalized《中华人民共和国劳动合同法》第42条；inventory原span labor-contract-law-2012#42/p2/二:103-138，原引文与条文逐字一致。region=main、table={}适当。 |
| 85 | `labor-contract-law-2012-a42-p3-三-133` | corrected | high | prohibition / 用人单位 / 依照本法第四十条、第四十一条的规定解除劳动合同 / general；期间=规定的医疗期内；继承=1条 | 本项是禁止解除的保护情形，应继承root-130并保留法定医疗期。 依据：normalized《中华人民共和国劳动合同法》第42条；inventory原span labor-contract-law-2012#42/p3/三:139-162，原引文与条文逐字一致。region=main、table={}适当。 |
| 86 | `labor-contract-law-2012-a42-p4-四-134` | corrected | high | prohibition / 用人单位 / 依照本法第四十条、第四十一条的规定解除劳动合同 / general；期间=孕期、产期、哺乳期；继承=1条 | 本项是禁止解除的保护情形，应继承root-130并保留三期范围。 依据：normalized《中华人民共和国劳动合同法》第42条；inventory原span labor-contract-law-2012#42/p4/四:163-181，原引文与条文逐字一致。region=main、table={}适当。 |
| 87 | `labor-contract-law-2012-a42-p5-五-135` | corrected | high | prohibition / 用人单位 / 依照本法第四十条、第四十一条的规定解除劳动合同 / general；期间=连续工作满十五年、距法定退休年龄不足五年；继承=1条 | 本项是禁止解除的保护情形，应继承root-130并保留连续工龄与退休年龄双要件。 依据：normalized《中华人民共和国劳动合同法》第42条；inventory原span labor-contract-law-2012#42/p5/五:182-212，原引文与条文逐字一致。region=main、table={}适当。 |
| 88 | `labor-contract-law-2012-a42-p6-六-136` | corrected | high | prohibition / 用人单位 / 依照本法第四十条、第四十一条的规定解除劳动合同 / general；继承=1条 | 法律、行政法规是兜底情形来源，不是主体；本项应继承root-130。 依据：normalized《中华人民共和国劳动合同法》第42条；inventory原span labor-contract-law-2012#42/p6/六:213-231，原引文与条文逐字一致。region=main、table={}适当。 |
| 89 | `labor-contract-law-2012-a43-p0-root-137` | corrected | high | duty / 用人单位 / 事先将理由通知工会 / service | 原条件为空，遗漏单方解除劳动合同这一适用前提；通知工会阶段保留service。 依据：normalized《中华人民共和国劳动合同法》第43条；inventory原span labor-contract-law-2012#43/p0/root:0-31，原引文与条文逐字一致。region=main、table={}适当。 |
| 90 | `labor-contract-law-2012-a43-p0-root-138` | corrected | high | right / 工会 / 要求用人单位纠正 / general | 有权要求纠正的主体是工会，不是用人单位；条件去除工会尾巴，阶段为一般监督而非service。 依据：normalized《中华人民共和国劳动合同法》第43条；inventory原span labor-contract-law-2012#43/p0/root:31-69，原引文与条文逐字一致。region=main、table={}适当。 |
| 91 | `labor-contract-law-2012-a43-p0-root-139` | corrected | high | duty / 用人单位 / 研究工会的意见并将处理结果书面通知工会 / service；继承=1条 | 本句承接工会纠正要求，原条件错误继承该要求句；应继承root-138并仅保留工会提出要求这一触发条件。 依据：normalized《中华人民共和国劳动合同法》第43条；inventory原span labor-contract-law-2012#43/p0/root:69-96，原引文与条文逐字一致。region=main、table={}适当。 |
| 92 | `labor-contract-law-2012-a44-p0-root-140` | corrected | high | effect / 未标明 / 劳动合同终止 / general | 本条是劳动合同终止的法律效果主干，不是other；动作去除条号。 依据：normalized《中华人民共和国劳动合同法》第44条；inventory原span labor-contract-law-2012#44/p0/root:0-22，原引文与条文逐字一致。region=main、table={}适当。 |
| 93 | `labor-contract-law-2012-a44-p1-一-141` | corrected | high | effect / 未标明 / 劳动合同终止 / general；继承=1条 | 本项是合同期满终止的触发情形，应继承root-140；原other和项号动作不准。 依据：normalized《中华人民共和国劳动合同法》第44条；inventory原span labor-contract-law-2012#44/p1/一:23-34，原引文与条文逐字一致。region=main、table={}适当。 |
| 94 | `labor-contract-law-2012-a44-p2-二-142` | corrected | high | effect / 未标明 / 劳动合同终止 / general；继承=1条 | 本项是开始享受基本养老保险待遇的终止情形，应继承root-140。 依据：normalized《中华人民共和国劳动合同法》第44条；inventory原span labor-contract-law-2012#44/p2/二:35-57，原引文与条文逐字一致。region=main、table={}适当。 |
| 95 | `labor-contract-law-2012-a44-p3-三-143` | corrected | high | effect / 未标明 / 劳动合同终止 / general；继承=1条 | 本项是死亡或被宣告死亡、失踪的终止情形，应继承root-140。 依据：normalized《中华人民共和国劳动合同法》第44条；inventory原span labor-contract-law-2012#44/p3/三:58-86，原引文与条文逐字一致。region=main、table={}适当。 |
| 96 | `labor-contract-law-2012-a44-p4-四-144` | corrected | high | effect / 未标明 / 劳动合同终止 / general；继承=1条 | 本项是用人单位被宣告破产的终止情形，应继承root-140。 依据：normalized《中华人民共和国劳动合同法》第44条；inventory原span labor-contract-law-2012#44/p4/四:87-103，原引文与条文逐字一致。region=main、table={}适当。 |
| 97 | `labor-contract-law-2012-a44-p5-五-145` | corrected | high | effect / 未标明 / 劳动合同终止 / general；继承=1条 | 本项是雇主资格终止或决定解散的终止情形，不是procedure；应继承root-140。 依据：normalized《中华人民共和国劳动合同法》第44条；inventory原span labor-contract-law-2012#44/p5/五:104-140，原引文与条文逐字一致。region=main、table={}适当。 |
| 98 | `labor-contract-law-2012-a44-p6-六-146` | corrected | high | effect / 未标明 / 劳动合同终止 / general；继承=1条 | 法律、行政法规是兜底情形来源，不是主体；本项应继承root-140。 依据：normalized《中华人民共和国劳动合同法》第44条；inventory原span labor-contract-law-2012#44/p6/六:141-159，原引文与条文逐字一致。region=main、table={}适当。 |
| 99 | `labor-contract-law-2012-a45-p0-root-147` | corrected | medium | duty / 用人单位与劳动者 / 续延至相应的情形消失时终止 / execution；期间=至相应的情形消失时；继承=1条 | 本条强制续延合同至保护情形消失，主体为合同双方，阶段为履行执行；应继承第42条保护情形。 依据：normalized《中华人民共和国劳动合同法》第45条；inventory原span labor-contract-law-2012#45/p0/root:0-49，原引文与条文逐字一致。region=main、table={}适当。 |
| 100 | `labor-contract-law-2012-a45-p0-root-148` | corrected | medium | procedure / 用人单位与劳动者 / 按照国家有关工伤保险的规定执行劳动合同终止 / execution；继承=1条 | 但书是对root-147续延规则的例外，不应把整句同时复制为条件和例外；主体为合同双方，按工伤保险规定执行终止。 依据：normalized《中华人民共和国劳动合同法》第45条；inventory原span labor-contract-law-2012#45/p0/root:49-104，原引文与条文逐字一致。region=main、table={}适当。 |
