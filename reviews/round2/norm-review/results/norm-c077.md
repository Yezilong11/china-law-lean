# norm-c077 规范实例逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c077.jsonl](<reviews/round2/norm-review/slices-compact/norm-c077.jsonl>) 的100个实例，覆盖《中华人民共和国公司法》（2018）第25—46条。
- 原文与库存：逐条核对 [company-law-2018.json](<data/normalized/company-law-2018.json>) 第25—46条和 [inventory_v2.json](<data/semantic/inventory_v2.json>) 对应100条norm；compact切片的template、applicability、span、inherited_from、table与inventory一致。
- 交叉材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项major分别针对劳动合同法赔偿责任和立法法第111条备案审查，本片无直接候选；本片沿用其“主体＋触发条件＋动作/法律效果＋阶段＋例外”的粒度，重点清理法源/对象冒充主体、条号/项号残片、整句复述条件、错误继承和清单成员误升格。
- 碎片情况：当前inventory的 `company-law-2018.skipped_fragments=[]`，本片100条均为 `region=main`、`table={}`。专家报告记载的公司法历史表号误隔离问题不在当前切片中形成缺失实例；第43条“代表三分之二”规则已作为正文规范存在。
- 版本口径：normalized标注 `official_status=已修改`，本报告复核2018年版本快照，不把2023年新公司法内容回填。官方法源：[国家法律法规数据库《中华人民共和国公司法》](<https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1cc98ad81134>)。
- 裁决：**78条 corrected，21条 rejected，1条 confirmed_correct，0条 needs_legal_review**。拒绝项均为内容清单成员、同许可碎片或纯但书，已明确合并去向，并非否认其法律内容。
- 原引文100/100准确；10条因吸收例外、合并清单或收窄到实际分句而设置 `corrected_quote`。全部修正以 [norm-c077.jsonl](<reviews/round2/norm-review/results/norm-c077.jsonl>) 为准。

## 二、统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 78 | 78% |
| rejected | 21 | 21% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 92 |
| medium | 8 |
| low | 0 |

### corrected行的模态分布

| modality | 数量 |
|---|---:|
| duty | 22 |
| effect | 4 |
| permission | 9 |
| prohibition | 4 |
| liability | 2 |
| procedure | 12 |
| right | 4 |
| definition | 2 |
| power | 19 |

### corrected行的阶段分布

| stage | 数量 |
|---|---:|
| general | 29 |
| execution | 15 |
| review | 1 |
| decision | 32 |
| service | 1 |

### 字段修正分布

同一corrected实例可涉及多个字段；统计以输入切片/inventory现值为基线。

| 字段 | 修正数 |
|---|---:|
| modality | 39 |
| actor_role | 67 |
| action_key | 51 |
| stage | 41 |
| conditions | 67 |
| exceptions | 8 |
| time_scope | 5 |
| inherited_from | 37 |
| quote | 10 |
| consequence | 2 |
| priority | 1 |

## 三、主要缺陷与处理

1. **主体错配**：将股东、董事会、股东会、副董事长、执行董事、监事会/监事、出席会议股东、原董事等具体角色从“公司”“未标明”“法律、行政法规”等泛化或法源主体中恢复。
2. **动作残片与整句复述**：清除条号、项号及“也”“外还”“但是”等残片；把条件从动作中分离，避免整句复述条件自指。
3. **模态和阶段校准**：股东会/董事会职权用 `power`，组成与分类用 `definition`，权力机构地位用 `effect`，查阅权/分红权/优先认缴权用 `right`，会议召集、表决、决议、记录归入 `decision`，出资履行与登记归入 `execution`，通知归入 `service`，司法救济归入 `review`。
4. **条件、例外与期间**：补足非货币出资低估、未按期出资、公司新增资本、特别决议事项、职工代表适用公司类型等触发条件；将第34、41、42、44条例外并入主规则；保留第33条十五日、第41条十五日前、第43条三分之二、第44条三人至十三人、第45条三年及就任前期间。
5. **继承清理**：第25条签名不再继承第八项；第27条清除自继承；第28条非货币出资改为继承一般出资义务；第31条盖章不再继承第五项；第32条登记不再错误继承股东名册权利条件；第37、46条职权项直接继承各自主干。
6. **责任粒度**：第28条区分向公司足额缴纳的 `duty` 与向已足额出资股东承担违约责任的 `liability`；第30条区分交付出资股东补足差额与公司设立时其他股东连带责任，并把低估事实继承给连带责任。

## 四、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 内容清单合并 | `a25-p4-四-77`—`a25-p8-八-81` | 五项均为章程法定记载内容，拒绝独立实例，合并至切片外主干 `company-law-2018-a25-p0-root-73`。 |
| 同许可过度拆分 | `a27-p0-root-86/87/88/89` | root-85重建完整货币/非货币出资许可并吸收但书；86—88为对象/资格片段，89为纯但书，均并入root-85。 |
| 内容清单合并 | `a31-p2-一-103`—`a31-p6-五-107` | 五项均为出资证明书记载内容，并入 `a31-p1-root-102`。 |
| 内容清单合并 | `a32-p1-一-110`—`a32-p3-三-112` | 三项均为股东名册记载内容，并入 `a32-p0-root-109`。 |
| 纯但书拒绝 | `a34-p0-root-125` | 并入root-123、root-124的分红权/优先认缴权例外。 |
| 同句拆分 | `a33-p1-root-120/121` | 120保留公司拒绝查阅权限；121保留公司十五日内书面答复并说明理由的义务。 |
| 同句拆分 | `a41-p1-root-154/155` | 154保留股东会制作会议记录义务；155保留出席会议股东签名义务，并分别收窄引文。 |
| 同句拆分 | `a28-p1-root-96/97` | 96保留向公司足额缴纳义务；97保留向已足额出资股东承担违约责任。 |
| 同句拆分 | `a30-p0-root-99/100` | 99保留交付出资股东补足差额义务；100保留公司设立时其他股东连带责任。 |
| 纯但书拒绝 | `a41-p0-root-153` | 并入root-152的会议通知例外。 |
| 纯但书拒绝 | `a42-p0-root-157` | 并入root-156的章程例外。 |
| 纯但书拒绝 | `a44-p0-root-161` | 并入root-160的第50条例外。 |
| 职权清单保留 | `a37`第（一）—（十一）项、`a46`第（一）—（六）项 | 各项含独立职权动作，拒绝按内容清单处理；改为power并直接继承股东会/董事会主干。 |

### corrected_quote 扩展/收窄清单

| norm_id | 处理 |
|---|---|
| `company-law-2018-a27-p0-root-85` | 扩展至第27条首句完整许可及但书。 |
| `company-law-2018-a31-p1-root-102` | 扩展至出资证明书五项法定记载内容。 |
| `company-law-2018-a32-p0-root-109` | 扩展至股东名册三项法定记载内容。 |
| `company-law-2018-a34-p0-root-123` | 扩展至第34条全文以吸收但书。 |
| `company-law-2018-a34-p0-root-124` | 扩展至第34条全文以吸收但书。 |
| `company-law-2018-a41-p0-root-152` | 扩展至第41条首句完整通知义务及但书。 |
| `company-law-2018-a41-p1-root-154` | 收窄至股东会制作会议记录分句。 |
| `company-law-2018-a41-p1-root-155` | 收窄至出席会议股东签名分句。 |
| `company-law-2018-a42-p0-root-156` | 扩展至第42条全文以吸收章程例外。 |
| `company-law-2018-a44-p0-root-160` | 扩展至第44条首句完整组成规则及但书。 |

## 五、需工程修复清单

| 优先级 | 问题 | 涉及实例/处理 |
|---|---|---|
| P0 | 被拒实例的合并落点 | 将21个rejected从独立norm身份移除，并把内容/例外写回各自主干；第25条主干root-73在本切片外，需由相邻切片或全量汇总落实。 |
| P0 | 清单主干引文与条件 | root-102、root-109已扩展引文；root-73需在切片外扩展至八项章程内容。不得把“下列”保留为实质条件。 |
| P1 | 主体词典/角色解析 | 增加股东、董事会、股东会、董事长、副董事长、执行董事、监事会/监事、出席会议股东、原董事、交付该出资的股东、公司设立时的其他股东等角色；禁止法律/行政法规成为行为主体。 |
| P1 | 条件与动作分离 | 清除整句复述、主体残留和“的”尾残片；将触发事实、对象、例外、期间分别放入conditions/exceptions/time_scope。 |
| P1 | 继承解析 | 职权项直接继承主干，不用上一项串接；替代主持继承前段主规则；责任规则继承触发规则；禁止自继承。 |
| P2 | 同句复合规则拆分 | `a40-p0-root-146`含董事会召集与董事长主持；`a37-p12-root-141`含不开会决定权限与全体股东签章义务。当前单行用复合actor/动作保留，工程层宜拆成两条。 |
| P2 | 100行边界造成的未覆盖分支 | `a44-p2-root-165`只保留设副董事长许可，漏“董事会设董事长一人”强制组成；`a45-p0-root-167`只保留三年上限，漏“董事任期由公司章程规定”。需另设实例，不可视为已完整覆盖。 |
| P2 | 省略主体 | 第27条评估作价、第39条会议召开、第41条通知义务句内未明示主体，当前保留“未标明”；如项目要求上下文补全，应制定统一规则。 |
| P2 | 版本隔离 | 2018年snapshot已修改；汇总时不得与2023年公司法同名条号混合。 |

## 六、需仲裁清单

本轮没有 `needs_legal_review`：以下均为条文含义明确、但分类或建模口径需首席复核的事项，已给出可落地暂定处理。

| norm_id | 争点 | 本稿处理 |
|---|---|---|
| `company-law-2018-a27-p1-root-90/91` | 评估作价义务主体是否由上下文补为股东/评估机构 | 条文未明示，保留“未标明”，不把法律、行政法规当主体。 |
| `company-law-2018-a36-p0-root-127` | 股东会组成规则归definition还是other | 归definition，主体为有限责任公司股东会。 |
| `company-law-2018-a36-p0-root-128` | 股东会权力机构地位归effect还是procedure | 归effect，并继承组成规则root-127。 |
| `company-law-2018-a39-p1-root-144/145` | 定期/临时会议召开义务主体是否补为董事会 | 句内未明示，保留“未标明”，条件分别净化为定期会议/提议事实。 |
| `company-law-2018-a40-p0-root-146` | 董事会召集与董事长主持是否必须拆行 | 当前以复合actor和配对动作保留，建议工程层拆分。 |
| `company-law-2018-a41-p0-root-152` | 通知义务主体是否补为会议召集人 | 句内未明示，保留“未标明”，不臆造主体。 |
| `company-law-2018-a43-p0-root-158` | 章程规定议事方式/表决程序的主体是股东会还是公司 | 暂记股东会，procedure，例外单列。 |
| `company-law-2018-a44-p2-root-165` | 设董事长一人与设副董事长许可的拆分 | 当前保留许可分支，强制组成分支列入工程缺口。 |
| `company-law-2018-a45-p0-root-167` | 章程规定任期与三年上限的拆分 | 当前保留禁止分支，章程授权分支列入工程缺口。 |

## 七、100条逐条裁决索引

| # | norm_id | 裁决 | confidence | 修正后模态/主体/动作/阶段或拒绝理由 | 关键依据 |
|---:|---|---|---|---|---|
| 1 | `company-law-2018-a25-p4-四-77` | rejected | high | 拒绝独立实例；《公司法》第25条第（四）项“股东的姓名或者名称”是章程记载内容清单成员；已并入root-73。 合并目标：company-law-2018-a25-p0-root-73。 | 《公司法》第25条第（四）项“股东的姓名或者名称”是章程记载内容清单成员；已并入root-73。 合并目标：company-law-2018-a25-p0-root-73。 |
| 2 | `company-law-2018-a25-p5-五-78` | rejected | high | 拒绝独立实例；《公司法》第25条第（五）项股东出资方式、出资额和出资时间是章程记载内容清单成员；已并入root-73。 合并目标：company-law-2018-a25-p0-root-73。 | 《公司法》第25条第（五）项股东出资方式、出资额和出资时间是章程记载内容清单成员；已并入root-73。 合并目标：company-law-2018-a25-p0-root-73。 |
| 3 | `company-law-2018-a25-p6-六-79` | rejected | high | 拒绝独立实例；《公司法》第25条第（六）项公司机构及其产生办法、职权、议事规则是章程记载内容清单成员；已并入root-73。 合并目标：company-law-2018-a25-p0-root-73。 | 《公司法》第25条第（六）项公司机构及其产生办法、职权、议事规则是章程记载内容清单成员；已并入root-73。 合并目标：company-law-2018-a25-p0-root-73。 |
| 4 | `company-law-2018-a25-p7-七-80` | rejected | high | 拒绝独立实例；《公司法》第25条第（七）项“公司法定代表人”是章程记载内容清单成员；已并入root-73。 合并目标：company-law-2018-a25-p0-root-73。 | 《公司法》第25条第（七）项“公司法定代表人”是章程记载内容清单成员；已并入root-73。 合并目标：company-law-2018-a25-p0-root-73。 |
| 5 | `company-law-2018-a25-p8-八-81` | rejected | high | 拒绝独立实例；《公司法》第25条第（八）项股东会认为需要规定的其他事项是章程记载内容清单成员；已并入root-73。 合并目标：company-law-2018-a25-p0-root-73。 | 《公司法》第25条第（八）项股东会认为需要规定的其他事项是章程记载内容清单成员；已并入root-73。 合并目标：company-law-2018-a25-p0-root-73。 |
| 6 | `company-law-2018-a25-p9-root-82` | corrected | high | duty / 股东 / 在公司章程上签名、盖章 / general | 《公司法》第25条：章程签名盖章义务主体是股东，不是公司；原条件错误继承第八项内容，应清除并继承章程主干。 |
| 7 | `company-law-2018-a26-p0-root-83` | corrected | high | effect / 有限责任公司 / 以在公司登记机关登记的全体股东认缴的出资额确定注册资本 / general | 《公司法》第26条是注册资本法定计算规则，属法律效果，不是procedure；原动作含条号并复述全句。 |
| 8 | `company-law-2018-a26-p1-root-84` | corrected | high | effect / 有限责任公司 / 适用法律、行政法规以及国务院决定关于注册资本实缴、注册资本最低限额的特别规定 / general | 《公司法》第26条：本条是注册资本一般规则的特别适用指引，主体不应是“法律”；应改为效果规范并继承root-83，exceptions不再复述本句。 |
| 9 | `company-law-2018-a27-p0-root-85` | corrected | high | permission / 股东 / 以货币出资，或者以实物、知识产权、土地使用权等可以用货币估价并可以依法转让的非货币财产作价出资 / general | 《公司法》第27条首句是一个完整出资许可，不应拆成四个残片；主体为股东，原actor=未标明、自继承及“也”尾残片均需修正，但书并入例外并扩展引文。 |
| 10 | `company-law-2018-a27-p0-root-86` | rejected | high | 拒绝独立实例；《公司法》第27条首句“用实物、知识产权、土地使用权等”只是root-85出资许可的对象片段，不是独立权限；已并入root-85。 合并目标：company-law-2018-a27-p0-root-85。 | 《公司法》第27条首句“用实物、知识产权、土地使用权等”只是root-85出资许可的对象片段，不是独立权限；已并入root-85。 合并目标：company-law-2018-a27-p0-root-85。 |
| 11 | `company-law-2018-a27-p0-root-87` | rejected | high | 拒绝独立实例；《公司法》第27条首句“用货币估价”只是非货币财产出资的资格条件，不是独立许可；已并入root-85。 合并目标：company-law-2018-a27-p0-root-85。 | 《公司法》第27条首句“用货币估价”只是非货币财产出资的资格条件，不是独立许可；已并入root-85。 合并目标：company-law-2018-a27-p0-root-85。 |
| 12 | `company-law-2018-a27-p0-root-88` | rejected | high | 拒绝独立实例；《公司法》第27条首句“依法转让的非货币财产作价出资”只是同一出资许可的组成部分；已并入root-85。 合并目标：company-law-2018-a27-p0-root-85。 | 《公司法》第27条首句“依法转让的非货币财产作价出资”只是同一出资许可的组成部分；已并入root-85。 合并目标：company-law-2018-a27-p0-root-85。 |
| 13 | `company-law-2018-a27-p0-root-89` | rejected | high | 拒绝独立实例；《公司法》第27条首句但书是root-85出资许可的例外范围，不是以“法律、行政法规”为主体的独立禁止；已并入root-85的exceptions。 合并目标：company-law-2018-a27-p0-root-85。 | 《公司法》第27条首句但书是root-85出资许可的例外范围，不是以“法律、行政法规”为主体的独立禁止；已并入root-85的exceptions。 合并目标：company-law-2018-a27-p0-root-85。 |
| 14 | `company-law-2018-a27-p1-root-90` | corrected | high | duty / 未标明 / 评估作价，核实财产 / execution | 《公司法》第27条：评估作价、核实财产是非货币出资义务；原文未明示评估主体，不能把“法律、行政法规”当actor，保留未标明并继承非货币出资语境。 |
| 15 | `company-law-2018-a27-p1-root-91` | corrected | high | prohibition / 未标明 / 高估或者低估作价 / execution | 《公司法》第27条：禁止高估或低估的主体在句内未明示，不能标为“法律、行政法规”；禁止动作正确，应继承评估作价义务。 |
| 16 | `company-law-2018-a27-p1-root-92` | corrected | high | effect / 未标明 / 适用法律、行政法规关于评估作价的规定 / general | 《公司法》第27条：本条是评估作价规则的特别适用指引，不是以“法律”为主体的procedure；主体句内未明示，保留未标明并继承评估作价规范。 |
| 17 | `company-law-2018-a28-p0-root-93` | corrected | high | duty / 股东 / 按期足额缴纳公司章程中规定的各自所认缴的出资额 / execution | 《公司法》第28条：缴纳出资义务主体是股东，不是未标明；原duty和动作正确，但遗漏“按期”的时间范围。 |
| 18 | `company-law-2018-a28-p0-root-94` | corrected | high | duty / 股东 / 将货币出资足额存入有限责任公司在银行开设的账户 / execution | 《公司法》第28条：货币出资存入义务主体是股东，不是未标明；条件和动作正确，继承一般出资义务。 |
| 19 | `company-law-2018-a28-p0-root-95` | corrected | high | duty / 股东 / 依法办理其财产权的转移手续 / execution | 《公司法》第28条：非货币财产权转移义务主体是股东，不是未标明；原错误继承货币出资行root-94，应改为继承一般出资义务root-93。 |
| 20 | `company-law-2018-a28-p1-root-96` | corrected | high | duty / 股东 / 向公司足额缴纳出资 / execution | 《公司法》第28条：未按期出资时的补足义务主体是股东；原动作残留“外还”，条件截断，并错误自继承，应继承一般出资义务。 |
| 21 | `company-law-2018-a28-p1-root-97` | corrected | high | liability / 股东 / 向已按期足额缴纳出资的股东承担违约责任 / execution | 《公司法》第28条：违约责任主体是未按期出资的股东，不是未标明；原条件混入补足义务并自继承，应只保留违法缴纳触发事实并继承root-93。 |
| 22 | `company-law-2018-a29-p0-root-98` | corrected | high | procedure / 全体股东指定的代表或者共同委托的代理人 / 向公司登记机关报送公司登记申请书、公司章程等文件，申请设立登记 / general | 《公司法》第29条：设立登记申请主体是全体股东指定的代表或共同委托的代理人，不是公司；原动作含条号并复述全句。 |
| 23 | `company-law-2018-a30-p0-root-99` | corrected | high | duty / 交付该出资的股东 / 补足其差额 / general | 《公司法》第30条：补足差额义务主体是交付该出资的股东，不是公司；原stage=service不当，应为公司设立中的出资履行/责任阶段，本稿归general。 |
| 24 | `company-law-2018-a30-p0-root-100` | corrected | high | liability / 公司设立时的其他股东 / 承担连带责任 / general | 《公司法》第30条：连带责任主体是公司设立时的其他股东，不是公司；原other、条件自指且未继承前句补足差额规则。 |
| 25 | `company-law-2018-a31-p0-root-101` | corrected | high | duty / 公司 / 向股东签发出资证明书 / execution | 《公司法》第31条：签发出资证明书是公司成立后的义务；原duty、主体和条件正确，阶段应由一般改为出资证明书签发执行。 |
| 26 | `company-law-2018-a31-p1-root-102` | corrected | high | duty / 公司 / 在出资证明书中载明法定事项 / execution | 《公司法》第31条五项均为出资证明书法定记载内容，已合并入主干并扩展引文；原条件仅“下列”，并应继承签发义务。 |
| 27 | `company-law-2018-a31-p2-一-103` | rejected | high | 拒绝独立实例；《公司法》第31条第（一）项“公司名称”是出资证明书记载内容清单成员；已并入root-102。 合并目标：company-law-2018-a31-p1-root-102。 | 《公司法》第31条第（一）项“公司名称”是出资证明书记载内容清单成员；已并入root-102。 合并目标：company-law-2018-a31-p1-root-102。 |
| 28 | `company-law-2018-a31-p3-二-104` | rejected | high | 拒绝独立实例；《公司法》第31条第（二）项“公司成立日期”是出资证明书记载内容清单成员；已并入root-102。 合并目标：company-law-2018-a31-p1-root-102。 | 《公司法》第31条第（二）项“公司成立日期”是出资证明书记载内容清单成员；已并入root-102。 合并目标：company-law-2018-a31-p1-root-102。 |
| 29 | `company-law-2018-a31-p4-三-105` | rejected | high | 拒绝独立实例；《公司法》第31条第（三）项“公司注册资本”是出资证明书记载内容清单成员；已并入root-102。 合并目标：company-law-2018-a31-p1-root-102。 | 《公司法》第31条第（三）项“公司注册资本”是出资证明书记载内容清单成员；已并入root-102。 合并目标：company-law-2018-a31-p1-root-102。 |
| 30 | `company-law-2018-a31-p5-四-106` | rejected | high | 拒绝独立实例；《公司法》第31条第（四）项股东姓名/名称、缴纳出资额和出资日期是出资证明书记载内容清单成员；已并入root-102。 合并目标：company-law-2018-a31-p1-root-102。 | 《公司法》第31条第（四）项股东姓名/名称、缴纳出资额和出资日期是出资证明书记载内容清单成员；已并入root-102。 合并目标：company-law-2018-a31-p1-root-102。 |
| 31 | `company-law-2018-a31-p6-五-107` | rejected | high | 拒绝独立实例；《公司法》第31条第（五）项出资证明书编号和核发日期是出资证明书记载内容清单成员；已并入root-102。 合并目标：company-law-2018-a31-p1-root-102。 | 《公司法》第31条第（五）项出资证明书编号和核发日期是出资证明书记载内容清单成员；已并入root-102。 合并目标：company-law-2018-a31-p1-root-102。 |
| 32 | `company-law-2018-a31-p7-root-108` | corrected | high | duty / 公司 / 在出资证明书上盖章 / execution | 《公司法》第31条：出资证明书盖章是公司的程序义务，不是other；原条件错误继承第五项内容，应改为签发证明书语境。 |
| 33 | `company-law-2018-a32-p0-root-109` | corrected | high | duty / 公司 / 置备股东名册并记载法定事项 / execution | 《公司法》第32条三项均为股东名册法定记载内容，已合并入主干并扩展引文；原条件仅“下列”，动作应明确置备名册并记载。 |
| 34 | `company-law-2018-a32-p1-一-110` | rejected | high | 拒绝独立实例；《公司法》第32条第（一）项股东姓名/名称及住所是股东名册记载内容清单成员；已并入root-109。 合并目标：company-law-2018-a32-p0-root-109。 | 《公司法》第32条第（一）项股东姓名/名称及住所是股东名册记载内容清单成员；已并入root-109。 合并目标：company-law-2018-a32-p0-root-109。 |
| 35 | `company-law-2018-a32-p2-二-111` | rejected | high | 拒绝独立实例；《公司法》第32条第（二）项股东出资额是股东名册记载内容清单成员；已并入root-109。 合并目标：company-law-2018-a32-p0-root-109。 | 《公司法》第32条第（二）项股东出资额是股东名册记载内容清单成员；已并入root-109。 合并目标：company-law-2018-a32-p0-root-109。 |
| 36 | `company-law-2018-a32-p3-三-112` | rejected | high | 拒绝独立实例；《公司法》第32条第（三）项出资证明书编号是股东名册记载内容清单成员；已并入root-109。 合并目标：company-law-2018-a32-p0-root-109。 | 《公司法》第32条第（三）项出资证明书编号是股东名册记载内容清单成员；已并入root-109。 合并目标：company-law-2018-a32-p0-root-109。 |
| 37 | `company-law-2018-a32-p4-root-113` | corrected | high | right / 股东 / 依股东名册主张行使股东权利 / general | 《公司法》第32条：依股东名册主张权利的主体是记载于名册的股东，不是公司；modality宜为right而非一般permission，并继承名册置备规则。 |
| 38 | `company-law-2018-a32-p5-root-114` | corrected | high | duty / 公司 / 将股东的姓名或者名称向公司登记机关登记 / execution | 《公司法》第32条：股东姓名/名称登记义务主体是公司；原条件“记载于股东名册的股东”是上一句权利主体残留，本句并无该触发条件。 |
| 39 | `company-law-2018-a32-p5-root-115` | corrected | high | duty / 公司 / 办理变更登记 / execution | 《公司法》第32条：登记事项变更的变更登记义务正确；原阶段过泛，且“登记事项”承接root-114，应补继承。 |
| 40 | `company-law-2018-a32-p5-root-116` | corrected | high | prohibition / 公司 / 对抗第三人 / general | 《公司法》第32条：未经登记或变更登记不得对抗第三人的禁止规范正确；为明确其登记语境，补继承初始登记与变更登记两条规则。 |
| 41 | `company-law-2018-a33-p0-root-117` | corrected | high | right / 股东 / 查阅、复制公司章程、股东会会议记录、董事会会议决议、监事会会议决议和财务会计报告 / general | 《公司法》第33条：查阅复制权主体是股东，不是未标明；right模态和动作正确，补全主体即可。 |
| 42 | `company-law-2018-a33-p1-root-118` | corrected | high | permission / 股东 / 要求查阅公司会计账簿 / general | 第33条第二款首句赋予股东要求查阅公司会计账簿的权限；原actor_role“未标明”且继承root117没有必要，本句可独立适用。 |
| 43 | `company-law-2018-a33-p1-root-119` | corrected | high | duty / 股东 / 向公司提出书面请求说明目的 / general | 第33条第二款第二句的义务主体是提出请求的股东，公司只是书面请求的送达对象；原actor_role“公司”错误，条件应去掉句末“的”。 |
| 44 | `company-law-2018-a33-p1-root-120` | corrected | high | permission / 公司 / 拒绝提供查阅 / general | 第33条第二款第三句前段是公司拒绝查阅的权限，主体和动作正确；但十五日期限属于后段答复义务，不应写入本拒绝权限的time_scope。 |
| 45 | `company-law-2018-a33-p1-root-121` | confirmed_correct | high | 维持原实例：duty / 公司 / 自股东提出书面请求之日起十五日内书面答复股东并说明理由 / general | 第33条第二款第三句后段：公司在有合理根据认定不正当目的并可能损害公司合法利益时，负自书面请求之日起十五日内书面答复股东并说明理由的义务；模态、主体、动作、条件、期限和引文均完整。 |
| 46 | `company-law-2018-a33-p1-root-122` | corrected | high | permission / 股东 / 请求人民法院要求公司提供查阅 / review | 第33条末句是股东在公司拒绝查阅后请求法院提供查阅的司法救济权限；原actor_role“公司”错误，条件混入“股东”，阶段应为review。 |
| 47 | `company-law-2018-a34-p0-root-123` | corrected | high | right / 股东 / 按照实缴的出资比例分取红利 / general | 第34条首句是股东按实缴出资比例分取红利的权利，不是程序；动作应去除条号，原整句复述条件应删除，末句但书已并入本规则例外。 |
| 48 | `company-law-2018-a34-p0-root-124` | corrected | high | right / 股东 / 优先按照实缴的出资比例认缴出资 / general | 第34条第二句是股东在公司新增资本时的优先认缴权；actor_role应为股东而非公司，条件仅保留“公司新增资本时”，但书例外并入。 |
| 49 | `company-law-2018-a34-p0-root-125` | rejected | high | 拒绝独立实例；第34条末句仅为前两项分红权和优先认缴权的但书例外，没有独立动作或模态；已并入root-123、root-124，不保留独立procedure实例。 | 第34条末句仅为前两项分红权和优先认缴权的但书例外，没有独立动作或模态；已并入root-123、root-124，不保留独立procedure实例。 |
| 50 | `company-law-2018-a35-p0-root-126` | corrected | high | prohibition / 股东 / 抽逃出资 / general | 第35条禁止股东在公司成立后抽逃出资；原actor_role“公司”错误，条件应只保留“公司成立后”，删除主体残留。 |
| 51 | `company-law-2018-a36-p0-root-127` | corrected | medium | definition / 有限责任公司股东会 / 由全体股东组成 / general | 第36条首句界定有限责任公司股东会的法定组成，宜作definition；actor_role应为有限责任公司股东会，动作去除条号整句复述。 |
| 52 | `company-law-2018-a36-p0-root-128` | corrected | medium | effect / 股东会 / 是公司的权力机构依照本法行使职权 / general | 第36条第二句确认股东会作为公司权力机构的法律地位及职权效果，不是procedure；主体应为股东会，原整句条件删除并继承组成规则root-127。 |
| 53 | `company-law-2018-a37-p0-root-129` | corrected | high | power / 股东会 / 行使下列职权 / general | 第37条主干是股东会的职权配置，应采用power；actor_role应为股东会，动作去除条号，不能把“下列”当作适用条件。 |
| 54 | `company-law-2018-a37-p1-一-130` | corrected | high | power / 股东会 / 决定公司的经营方针和投资计划 / decision | 第37条第（一）项是股东会决定经营方针和投资计划的职权；去除项号，主体继承主干股东会，原整句条件删除。 |
| 55 | `company-law-2018-a37-p2-二-131` | corrected | high | power / 股东会 / 选举和更换非由职工代表担任的董事、监事决定有关董事、监事的报酬事项 / decision | 第37条第（二）项是股东会选举、更换董事监事并决定报酬的职权；动作去除项号，主体为股东会，原整句复述条件删除。 |
| 56 | `company-law-2018-a37-p3-三-132` | corrected | high | power / 股东会 / 审议批准董事会的报告 / decision | 第37条第（三）项是股东会审议批准董事会报告的职权，不是other；动作去项号并继承股东会主干。 |
| 57 | `company-law-2018-a37-p4-四-133` | corrected | high | power / 股东会 / 审议批准监事会或者监事的报告 / decision | 第37条第（四）项是股东会审议批准监事会或者监事报告的职权；模态、主体、动作和继承关系应据此重构。 |
| 58 | `company-law-2018-a37-p5-五-134` | corrected | high | power / 股东会 / 审议批准公司的年度财务预算方案、决算方案 / decision | 第37条第（五）项是股东会审议批准年度财务预算、决算方案的职权；不是other，动作去除项号。 |
| 59 | `company-law-2018-a37-p6-六-135` | corrected | high | power / 股东会 / 审议批准公司的利润分配方案和弥补亏损方案 / decision | 第37条第（六）项是股东会审议批准利润分配和弥补亏损方案的职权；原other及整句条件不准确。 |
| 60 | `company-law-2018-a37-p7-七-136` | corrected | high | power / 股东会 / 对公司增加或者减少注册资本作出决议 / decision | 第37条第（七）项是股东会就增减注册资本作出决议的职权；动作去除项号，条件“下列”删除并继承主干。 |
| 61 | `company-law-2018-a37-p8-八-137` | corrected | high | power / 股东会 / 对发行公司债券作出决议 / decision | 第37条第（八）项是股东会对发行公司债券作出决议的职权；不是other，条件“下列”应删除。 |
| 62 | `company-law-2018-a37-p9-九-138` | corrected | high | power / 股东会 / 对公司合并、分立、解散、清算或者变更公司形式作出决议 / decision | 第37条第（九）项是股东会对合并、分立、解散、清算或变更形式作出决议的职权；动作去除项号并继承主干。 |
| 63 | `company-law-2018-a37-p10-十-139` | corrected | high | power / 股东会 / 修改公司章程 / decision | 第37条第（十）项是股东会修改公司章程的职权；不是other，条件“下列”删除。 |
| 64 | `company-law-2018-a37-p11-十一-140` | corrected | high | power / 股东会 / 行使公司章程规定的其他职权 / decision | 第37条第（十一）项是股东会行使章程规定的其他职权的兜底授权；主体为股东会，动作补“行使”，条件与动作分离。 |
| 65 | `company-law-2018-a37-p12-root-141` | corrected | high | permission / 全体股东 / 不召开股东会会议直接作出决定并由全体股东在决定文件上签名、盖章 / decision | 第37条末款是全体股东在书面一致同意前提下不召开会议直接作出决定的权限；actor_role应为全体股东而非公司，并继承前款职权主干root-129。 |
| 66 | `company-law-2018-a38-p0-root-142` | corrected | high | procedure / 出资最多的股东 / 召集和主持首次股东会会议 / decision | 第38条规定首次股东会会议由出资最多的股东召集和主持；原未标明主体、条号整句动作和整句条件均应重构，“依照本法行使职权”是会议本身的规则。 |
| 67 | `company-law-2018-a39-p0-root-143` | corrected | high | definition / 股东会会议 / 分为定期会议和临时会议 / general | 第39条首句是股东会会议的法定分类，宜作definition；actor_role应为股东会会议，动作去除条号。 |
| 68 | `company-law-2018-a39-p1-root-144` | corrected | medium | duty / 未标明 / 依照公司章程的规定按时召开 / decision | 第39条第二款首句规定定期会议应按章程按时召开；条文未明示召集义务主体，保留未标明，条件应为“定期会议”并删除无关的主干继承。 |
| 69 | `company-law-2018-a39-p1-root-145` | corrected | medium | duty / 未标明 / 召开临时会议 / decision | 第39条第二款后句是临时会议召集义务；条文未明示义务主体，原“公司”过泛，条件保留三类提议主体，阶段应为decision。 |
| 70 | `company-law-2018-a40-p0-root-146` | corrected | medium | procedure / 董事会、董事长 / 董事会召集股东会会议董事长主持股东会会议 / decision | 第40条首句在设董事会时分别配置董事会召集、董事长主持两项程序角色；以复合actor保留同模态规则，条件仅保留“设立董事会”，去除条号。 |
| 71 | `company-law-2018-a40-p0-root-147` | corrected | high | procedure / 副董事长 / 主持股东会会议 / decision | 第40条首句第二分句是董事长不能或不愿履职时由副董事长主持；actor_role应为副董事长，条件删除动作复述，阶段改为decision。 |
| 72 | `company-law-2018-a40-p0-root-148` | corrected | high | procedure / 半数以上董事共同推举的一名董事 / 主持股东会会议 / decision | 第40条首句第三分句是副董事长不能或不愿履职时由半数以上董事共同推举一名董事主持；主体、条件应分离并继承前段替代主持规则。 |
| 73 | `company-law-2018-a40-p1-root-149` | corrected | high | procedure / 执行董事 / 召集和主持股东会会议 / decision | 第40条第二款是不设董事会时由执行董事召集和主持股东会会议；actor_role应为执行董事，条件删除动作复述，阶段为decision。 |
| 74 | `company-law-2018-a40-p2-root-150` | corrected | high | procedure / 监事会或者不设监事会的公司的监事 / 召集和主持股东会会议 / decision | 第40条第三款首句是董事会或执行董事不履行召集职责时由监事会或者监事召集和主持；主体应为监事会或者监事，而非公司。 |
| 75 | `company-law-2018-a40-p2-root-151` | corrected | high | permission / 代表十分之一以上表决权的股东 / 自行召集和主持股东会会议 / decision | 第40条末句赋予达到表决权比例的股东在监事会或者监事不履职时自行召集和主持会议的权限；原actor_role“公司”错误，条件去掉主体残留并继承root-150。 |
| 76 | `company-law-2018-a41-p0-root-152` | corrected | high | duty / 未标明 / 于会议召开十五日前通知全体股东 / service | 第41条首句是会议通知义务；条件补“召开股东会会议”，time_scope精确为会议召开十五日前，末句但书并入例外，义务主体条文未明示故保留未标明。 |
| 77 | `company-law-2018-a41-p0-root-153` | rejected | high | 拒绝独立实例；第41条首句末段仅为通知义务的但书例外；已并入root-152，不独立成other实例。 | 第41条首句末段仅为通知义务的但书例外；已并入root-152，不独立成other实例。 |
| 78 | `company-law-2018-a41-p1-root-154` | corrected | high | duty / 股东会 / 对所议事项的决定作成会议记录 / decision | 第41条第二款第一分句是股东会制作会议记录的义务；原动作粘连“出席会议的股东”，且误承上一款通知例外，现拆分并收窄引文。 |
| 79 | `company-law-2018-a41-p1-root-155` | corrected | high | duty / 出席会议的股东 / 在会议记录上签名 / decision | 第41条第二款第二分句是出席会议股东在会议记录上签名的义务；主体不是公司，动作与记录义务拆分，阶段为decision。 |
| 80 | `company-law-2018-a42-p0-root-156` | corrected | high | procedure / 股东 / 按照出资比例行使表决权 / decision | 第42条首句是股东在股东会会议上按出资比例行使表决权的程序规则；动作去除条号，末句章程例外并入。 |
| 81 | `company-law-2018-a42-p0-root-157` | rejected | high | 拒绝独立实例；第42条末句仅为按出资比例表决规则的章程例外；已并入root-156，不独立成other实例。 | 第42条末句仅为按出资比例表决规则的章程例外；已并入root-156，不独立成other实例。 |
| 82 | `company-law-2018-a43-p0-root-158` | corrected | medium | procedure / 股东会 / 由公司章程规定股东会的议事方式和表决程序 / decision | 第43条首句将议事方式和表决程序授权公司章程规定，本法有规定的部分除外；actor_role应为股东会，动作提取“由公司章程规定”，例外单列。 |
| 83 | `company-law-2018-a43-p1-root-159` | corrected | high | procedure / 股东会 / 经代表三分之二以上表决权的股东通过 / decision | 第43条第二款是特别决议的法定通过程序，主体为股东会；原duty/公司不准，条件完整。专家报告所列“代表三分之二”误隔离在当前inventory未出现，本实例region=main、table={}。 |
| 84 | `company-law-2018-a44-p0-root-160` | corrected | high | duty / 有限责任公司 / 设董事会其成员为三人至十三人 / general | 第44条首句同时规定设董事会和三人至十三人人数要求，宜合并为一项duty；原other、条号整句动作不准确，第50条例外并入。 |
| 85 | `company-law-2018-a44-p0-root-161` | rejected | high | 拒绝独立实例；第44条首句末段仅为设董事会及人数规则的引用例外；已并入root-160，不独立成other实例。 | 第44条首句末段仅为设董事会及人数规则的引用例外；已并入root-160，不独立成other实例。 |
| 86 | `company-law-2018-a44-p1-root-162` | corrected | high | duty / 有限责任公司 / 在董事会成员中设公司职工代表 / general | 第44条第二款首句要求特定国有投资设立的有限责任公司在董事会中设职工代表；条件应删除“其董事会成员中”主体/动作残留，主体明确为有限责任公司。 |
| 87 | `company-law-2018-a44-p1-root-163` | corrected | high | permission / 其他有限责任公司 / 在董事会成员中设公司职工代表 / general | 第44条第二款第二句允许其他有限责任公司董事会设职工代表；原条件错误继承上一句特定国有公司条件，应删除，actor_role改为其他有限责任公司。 |
| 88 | `company-law-2018-a44-p1-root-164` | corrected | high | procedure / 公司职工 / 通过职工代表大会、职工大会或者其他形式民主选举产生董事会中的职工代表 / decision | 第44条第二款第三句是职工代表由公司职工民主选举产生的程序；actor_role应为公司职工，动作提取选举产生，删除整句复述条件。 |
| 89 | `company-law-2018-a44-p2-root-165` | corrected | medium | permission / 董事会 / 设副董事长 / general | 第44条第三款首句后半赋予董事会设副董事长的许可；原条件错误继承职工代表选举规则。“董事会设董事长一人”是另一强制组成要求，应另拆，见报告工程缺口。 |
| 90 | `company-law-2018-a44-p2-root-166` | corrected | high | procedure / 公司 / 由公司章程规定董事长、副董事长的产生办法 / general | 第44条末句是董事长、副董事长产生办法由章程规定的授权程序；动作应提取“由公司章程规定”，删除整句复述条件。 |
| 91 | `company-law-2018-a45-p0-root-167` | corrected | medium | prohibition / 董事 / 每届任期超过三年 / general | 第45条首句后段禁止董事每届任期超过三年；actor_role应为董事而非公司，time_scope保留每届三年。首句“任期由章程规定”是另一授权规则，应另拆。 |
| 92 | `company-law-2018-a45-p0-root-168` | corrected | high | permission / 董事 / 连任 / general | 第45条第二句允许董事任期届满后连选连任；actor_role应为董事，条件补“董事任期届满”。 |
| 93 | `company-law-2018-a45-p1-root-169` | corrected | high | duty / 原董事 / 依照法律、行政法规和公司章程的规定履行董事职务 / execution | 第45条第二款规定延期履职义务主体是原董事；两类触发情形与就任前期间应分别表达，删除条件末尾“原董事仍”残留。 |
| 94 | `company-law-2018-a46-p0-root-170` | corrected | high | power / 董事会 / 对股东会负责行使下列职权 / general | 第46条主干是董事会向股东会负责并行使职权的权力配置；actor_role应为董事会，动作去除条号，不能把“下列”当条件。 |
| 95 | `company-law-2018-a46-p1-一-171` | corrected | high | power / 董事会 / 召集股东会会议并向股东会报告工作 / decision | 第46条第（一）项是董事会召集股东会会议并报告工作的职权；主体继承主干董事会，动作去除项号，原“下列”条件删除。 |
| 96 | `company-law-2018-a46-p2-二-172` | corrected | high | power / 董事会 / 执行股东会的决议 / execution | 第46条第（二）项是董事会执行股东会决议的职权；应直接继承主干root-170而非上一项root-171，主体为董事会，阶段为execution。 |
| 97 | `company-law-2018-a46-p3-三-173` | corrected | high | power / 董事会 / 决定公司的经营计划和投资方案 / decision | 第46条第（三）项是董事会决定经营计划和投资方案的职权；动作去除项号，主体为董事会并继承主干。 |
| 98 | `company-law-2018-a46-p4-四-174` | corrected | high | power / 董事会 / 制订公司的年度财务预算方案、决算方案 / decision | 第46条第（四）项是董事会制订年度财务预算、决算方案的职权；不是other，动作和条件应分离。 |
| 99 | `company-law-2018-a46-p5-五-175` | corrected | high | power / 董事会 / 制订公司的利润分配方案和弥补亏损方案 / decision | 第46条第（五）项是董事会制订利润分配和弥补亏损方案的职权；模态应为power，动作去除项号。 |
| 100 | `company-law-2018-a46-p6-六-176` | corrected | high | power / 董事会 / 制订公司增加或者减少注册资本以及发行公司债券的方案 / decision | 第46条第（六）项是董事会制订增减资本及发行债券方案的职权；不是other，应继承主干。 |

## 八、校验与限制

- JSONL共100行，norm_id顺序与输入完全一致且100%唯一；无遗漏、无新增输入外实例。
- 100/100原引文与inventory span一致，且为对应normalized条文连续原文；10个corrected_quote均为原文连续子串。
- 78个corrected_template.id唯一；template/applicability字段完整，actor_role、stage、priority在两者间一致。
- 所有非空corrected_inherited_from目标均存在于inventory，无自引用；confirmed_correct/rejected的修正对象均为null。
- 本片100条均为main区域、table={}；未涉及附件三、税率表、事故等级表等碎片恢复。
- 本轮只复核分配切片，不推断全库错误率；未修改inventory、黄金集、源码、normalized原文或Lean文件。
- 机器可读的完整修正模板、适用性、证据与官方链接见 [norm-c077.jsonl](<reviews/round2/norm-review/results/norm-c077.jsonl>)。
