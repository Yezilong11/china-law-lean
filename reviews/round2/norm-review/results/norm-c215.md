# norm-c215 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c215.jsonl](<reviews/round2/norm-review/slices-compact/norm-c215.jsonl>) 的 **100/100** 个实例，全部属于《民用爆炸物品安全管理条例》（`external-audit-ff8080816f3cbb3c016f4136f7ed1d4f`）第十二条至第三十九条。
- 原文依据：[normalized 文档](<data/normalized/external-audit-ff8080816f3cbb3c016f4136f7ed1d4f.json>)。100/100 条原 quote 均为对应条文的逐字连续子串，且与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 `span.quote` 一致；100 个 `norm_id` 均唯一对应 inventory。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接涉及本条例，但本片复现了其揭示的同类问题：法规/标准文本被当作主体、条件中的情态词误触发、动作在连接词处截断、条件错误继承、列表项名词化以及复合规范未拆分。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中该文档 `skipped_fragments=0`，与 skipped-fragments 报告一致，不涉及附件/附表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f4136f7ed1d4f>)。本轮以仓库内官方来源快照为准，未修改 inventory、黄金集、源码或 Lean 文件。

## 二、统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 98 | 98% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high=99，medium=1，low=0。

修正字段分布（仅统计 corrected，同一实例可涉及多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 31 |
| actor_role | 94 |
| action_key | 80 |
| stage | 81 |
| conditions | 86 |
| exceptions | 0 |
| time_scope | 17 |
| inherited_from | 33 |
| quote | 14 |

## 三、主要缺陷

1. **主体错标**：国务院民用爆炸物品行业主管部门被缩为“国务院”；“国家”“法律”“银行”“部门”“人员”等规范依据或条件成分被当作义务主体；进出口单位、收货单位、爆破作业单位等明确主体被标为“未标明”。
2. **模态泛化**：不予核发并书面说明理由被标为 `other/procedure`，实为机关作为义务；规则制定条款被标为 `procedure/other`，实为 `power`；许可证记载义务的条件错误继承“不予核发”。
3. **动作残片**：`在许`、`外的地点经停`、`超过当班用量作业后剩余的民用爆炸物品` 等为截断片段；`符合法律、行政法规的规定以及相关标准` 缺包装对象；多个 action_key 把下一分句主体拼入。
4. **阶段过泛或错配**：许可申请、材料提交、审查应为 `pre_decision`；不予核发/不予批准及许可证记载应为 `decision`；生产、交易、运输、爆破作业及事后备案应为 `execution`；爆破后排查未引爆物品不是 `investigation`。
5. **条件与继承污染**：`下列` 被当作条件；许可证记载义务继承“不予核发”条件；备案义务继承上一款“方可销售/方可从事”；`inherited_from` 出现自引用或无实质继承的前款串联。
6. **列表项与复合规范**：第十八、二十一、二十六、二十八、三十一条的列表项应继承各条主干并作为条件组成，不能把“国家/银行/人员”等当主体；同句多义务应拆分，至少在 evidence 中明确拆分点。

## 四、需工程修复清单

### P0：拒绝误触发碎片

- `a28-p5-五-96`：由“许可以外”中的“许可”误触发，应拒绝；真实禁止规范由 `a28-p5-五-95` 承载。

### P0：主体与动作

- 补全机关主体：`a12-p0-root-33/34`、`a13-p0-root-38`、`a19-p0-root-55/56`、`a25-p0-root-78/79`、`a32-p0-root-110/111/112`、`a35-p0-root-120/121/122/123`。
- 纠正把规范依据当主体：`a18-p2-二-50`、`a18-p5-五-53`、`a21-p3-三-64`、`a21-p4-四-65`、`a28-p2-二-91` 至 `a28-p6-六-97`、`a31-p2-二-105` 至 `a31-p6-六-109`。
- 补足动作对象、去残片：`a16-p0-root-45`、`a20-p1-root-60`、`a22-p1-root-71`、`a23-p0-root-73`、`a28-p5-五-95/96`、`a37-p0-root-126/127`。

### P1：阶段、条件与继承

- 许可申请/审查/条件列表：`a12`、`a13`、`a18`、`a19`、`a21`、`a26`、`a31`、`a32`、`a35` 相关实例统一为 `pre_decision`；不予核发/不予批准及许可证记载为 `decision`。
- 生产、交易、运输、爆破作业、记录保存、事后报告：`a14`—`a17`、`a20`、`a22`—`a24`、`a27`—`a30`、`a33`、`a36`—`a39` 相关实例归 `execution`；资格/规则制定保留 `general`。
- 列表项继承主干：`a18-p1-一-49` 至 `a18-p5-五-53` → `a18-p0-root-48`；`a21-p1-一-62` 至 `a21-p4-四-65` → `a21-p0-root-61`；`a26-p1-一-81` 至 `a26-p4-四-84` → `a26-p0-root-80`；`a28` 各分项 → `a28-p0-root-89`；`a31-p1-一-104` 至 `a31-p6-六-109` → `a31-p0-root-103`。
- 清除错误继承：`a17-p0-root-47`、`a30-p1-root-101/102`、`a37-p0-root-126/127`、`a37-p1-root-128`、`a38-p0-root-130`、`a39-p1-root-132`。

### P1：引文收窄与拆分

- 已收窄引文 14 条：`a14-p0-root-40/41`、`a23-p0-root-72/73`、`a28-p2-二-91`、`a28-p5-五-94/95`、`a28-p6-六-97`、`a30-p1-root-101/102`、`a34-p0-root-117/118`、`a37-p0-root-126/127`。
- 仍需工程拆分的复合规范：`a28-p2-二-91`（装载义务 + 车厢载人禁止）、`a28-p6-六-97`（按规程装卸/设置警戒义务 + 无关人员禁止）、`a35-p1-root-123`（安全监理企业义务 + 公安机关警戒义务）、`a29-p0-root-99`（验收签注 + 交回核销）、`a38-p0-root-129`（安全标准 + 警示标志 + 警戒人员）。

## 五、需仲裁/建模口径确认

- **列表项粒度**：本报告沿用“chapeau + 条件分项”的口径，分项继承主干模态与动作；若汇总层要求一个 chapeau 带结构化 sub-items，可将分项改为元数据，但不得保留 `other/国家/银行/人员` 之类主体。
- **复合许可审查与核发**：`a12-root-33`、`a13-root-38`、`a19-root-55`、`a21-root-66`、`a26-root-85`、`a32-root-111` 同时包含审查和核发。本报告按决定前复合程序暂定 `pre_decision`；更精确的模型应拆为审查义务与核发决定/送达。
- **备案阶段**：本报告将交易后备案归 `execution`、登记后备案归 `general`，不把一般“备案”混同于 major-defects 所指的“备案审查” `record_review`。
- **复合义务单实例**：`a35-p1-root-123` 以复合主体和复合动作保留，confidence=medium；法律内容明确，但 Lean 建模时宜拆两条。

## 六、逐条覆盖索引

| # | norm_id（省略文档前缀） | 条 | verdict | confidence | 关键依据 |
|---:|---|---:|---|---|---|
| 1 | `a12-p0-root-33` | 12 | corrected | high | 主体应为完整的国务院民用爆炸物品行业主管部门；审查、核发属许可决定前程序，原general过泛，条件应落到生产许可申请。 |
| 2 | `a12-p0-root-34` | 12 | corrected | high | 不予核发并书面说明理由是机关的作为义务，不是other；原条件重复整句，应改为审查不符合条件，阶段为决定。 |
| 3 | `a12-p1-root-35` | 12 | corrected | high | 义务主体是民用爆炸物品生产企业；改建、扩建后申请许可证属决定前程序，原general应改为pre_decision。 |
| 4 | `a12-p2-root-36` | 12 | corrected | high | 主体和程序模态可成立，但action_key重复全句、conditions重复规范自身；应拆出登记与备案动作，以已取得生产许可证为条件并保留3日期限。 |
| 5 | `a13-p0-root-37` | 13 | corrected | high | 申请安全生产许可是决定前程序；主体应保留取得生产许可证的限定，基本建设完成应单列为条件。 |
| 6 | `a13-p0-root-38` | 13 | corrected | high | 主体漏掉民用爆炸物品行业主管部门；查验、核发属许可决定前程序，条件应明确企业已申请安全生产许可。 |
| 7 | `a13-p0-root-39` | 13 | corrected | high | “方可”表示生产许可的前置程序条件，不是other；动作应只保留生产，取得安全生产许可证应进入conditions。 |
| 8 | `a14-p0-root-40` | 14 | corrected | high | 本条第一分句义务独立；原action_key尾部混入下一分句“生产作业”，应收窄引文并补全生产主体。 |
| 9 | `a14-p0-root-41` | 14 | corrected | high | 本条第二分句是生产作业安全义务；原conditions为空，收窄引文以避免与root-40重复，并补生产作业条件。 |
| 10 | `a15-p0-root-42` | 15 | corrected | high | 标识、打号是生产过程中的持续安全义务，stage应由general改为execution；主体和复合动作完整。 |
| 11 | `a15-p0-root-43` | 15 | corrected | high | “由……会同……规定”配置的是规则制定权限，不是procedure；主体应保留两个会同机关，动作去掉整句重复。 |
| 12 | `a16-p0-root-44` | 16 | corrected | high | 产品检验与质量保证是生产执行义务，原general过泛；主体、动作可保留并细化阶段。 |
| 13 | `a16-p0-root-45` | 16 | corrected | high | 原action_key缺少“包装”这一行为对象，conditions又仅写包装；应补全义务动作，并把包装情境作为条件，阶段归execution。 |
| 14 | `a17-p0-root-46` | 17 | corrected | high | 条文未明示主体，保留未标明；原action_key缺“试验或者试制”对象，conditions为空，阶段应为作业执行。 |
| 15 | `a17-p0-root-47` | 17 | corrected | high | 禁止模态和动作正确，但阶段应为execution，条件应点明试验或者试制；本句已自足，无需继承root-46。 |
| 16 | `a18-p0-root-48` | 18 | corrected | high | 列表引导句不是以“下列”为条件；应改为销售企业申请许可前具备法定条件，阶段为pre_decision。 |
| 17 | `a18-p1-一-49` | 18 | corrected | high | 第一项是销售许可条件的组成，不是other；去序号、继承主干，条件保留规划要求。 |
| 18 | `a18-p2-二-50` | 18 | corrected | high | 主体不是国家，国家是标准来源；本项应继承销售许可条件主干，阶段pre_decision。 |
| 19 | `a18-p3-三-51` | 18 | corrected | high | 人员是条件内容而非义务主体；本项应作为销售许可条件继承主干，不能保留other。 |
| 20 | `a18-p4-四-52` | 18 | corrected | high | 主体不是人员；本项是销售企业许可条件，应继承主干并去掉序号。 |
| 21 | `a18-p5-五-53` | 18 | corrected | high | 法律、行政法规是条件依据而非主体；兜底条件应继承销售许可主干。 |
| 22 | `a19-p0-root-54` | 19 | corrected | high | 提交申请材料属决定前程序，原general应改为pre_decision；主体和动作完整。 |
| 23 | `a19-p0-root-55` | 19 | corrected | high | 主体应补全行业主管部门；审查、查验、核发是许可决定前复合程序，30日期限保留。 |
| 24 | `a19-p0-root-56` | 19 | corrected | high | 不予核发并说明理由属决定阶段作为义务，不是other；原conditions重复整句。 |
| 25 | `a19-p1-root-57` | 19 | corrected | high | “方可”表示销售的前置程序条件；动作应只保留销售，持证并办理工商登记进入conditions，主体补为销售企业。 |
| 26 | `a19-p2-root-58` | 19 | corrected | high | 备案义务主体正确；原条件误承上一款“方可销售”，应改为已办理工商登记，并保留3日期限。 |
| 27 | `a20-p0-root-59` | 20 | corrected | high | 许可模态正确，但遗漏“凭生产许可证”这一核心适用条件，主体应明确为生产企业。 |
| 28 | `a20-p1-root-60` | 20 | corrected | high | 禁止动作应补“销售本企业生产的民用爆炸物品”，不能只写“超出核定的品种、产量”；阶段归交易执行。 |
| 29 | `a21-p0-root-61` | 21 | corrected | high | 义务主体是使用单位，不是未标明；购买申请与材料提交属决定前程序，“下列”不是条件。 |
| 30 | `a21-p1-一-62` | 21 | corrected | high | 事业单位法人证书只是申请材料，不是主体；本项应继承购买申请主干并作为材料条件。 |
| 31 | `a21-p2-二-63` | 21 | corrected | high | 许可证或合法使用证明是材料条件，不是独立other规范；主体应为使用单位并继承主干。 |
| 32 | `a21-p3-三-64` | 21 | corrected | high | 银行只是账户信息中的名词，不是义务主体；本项是购买申请材料条件。 |
| 33 | `a21-p4-四-65` | 21 | corrected | high | 主体不是银行；本项是购买申请材料条件，应继承主干并去序号。 |
| 34 | `a21-p5-root-66` | 21 | corrected | high | conditions不应写主体自身；应改为受理购买申请，阶段为许可决定前，保留5日期限。 |
| 35 | `a21-p5-root-67` | 21 | corrected | high | 不予核发并说明理由是决定阶段义务，不是other；条件应精简为审查不符合条件。 |
| 36 | `a21-p6-root-68` | 21 | corrected | high | 许可证记载义务正确，但conditions错误继承不予核发决定；应改为颁发许可证，阶段为decision。 |
| 37 | `a22-p0-root-69` | 22 | corrected | high | 本条并列三类购买主体，不能只标企业；原条件尾部截断为“还”，应完整保留三类替代情形。 |
| 38 | `a22-p1-root-70` | 22 | corrected | high | 查验义务主体、动作正确；属于销售交易执行阶段，原general应改为execution，条件无需重复主体。 |
| 39 | `a22-p1-root-71` | 22 | corrected | high | 动作应补销售对象；持购买许可证购买是适用条件，阶段为交易执行。 |
| 40 | `a23-p0-root-72` | 23 | corrected | high | 义务主体是交易双方，不是未标明；本行只承载银行账户交易义务，收窄引文并补交易条件。 |
| 41 | `a23-p0-root-73` | 23 | corrected | high | 禁止主体是交易双方，银行只是账户工具；动作补交易对象，收窄引文以隔离义务与禁止。 |
| 42 | `a23-p1-root-74` | 23 | corrected | high | 保存备查是销售后持续义务，阶段应归execution；2年期限单列，动作去掉时间状语。 |
| 43 | `a24-p0-root-75` | 24 | corrected | high | 交易备案属执行阶段；动作与3日期限分离，条件明确买卖成交。 |
| 44 | `a24-p1-root-76` | 24 | corrected | high | 主体是购买单位而非仅企业；交易备案阶段为execution，条件与3日期限应完整。 |
| 45 | `a25-p0-root-77` | 25 | corrected | high | 进出口审批是决定前程序，主体应依同条下一款为进出口单位，不能保留未标明。 |
| 46 | `a25-p0-root-78` | 25 | corrected | high | 本条配置审批办法制定权限，不是procedure；主体应保留三个会同机关。 |
| 47 | `a25-p1-root-79` | 25 | corrected | high | 主体错误标为国务院；应为进出口单位，备案是进出口执行阶段义务。 |
| 48 | `a26-p0-root-80` | 26 | corrected | high | 申请主体是收货单位，不是未标明；运输许可申请属决定前程序，“下列”不是条件。 |
| 49 | `a26-p1-一-81` | 26 | corrected | high | 本项是运输申请材料条件，不能以企业为主体；应继承收货单位申请主干。 |
| 50 | `a26-p2-二-82` | 26 | corrected | high | 本项是材料内容，不是独立other；主体应为收货单位并继承运输申请主干。 |
| 51 | `a26-p3-三-83` | 26 | corrected | high | 本项是运输申请材料条件；去序号并继承主干，主体不能泛标企业。 |
| 52 | `a26-p4-四-84` | 26 | corrected | high | 本项是运输申请材料条件；主体应为收货单位，阶段pre_decision。 |
| 53 | `a26-p5-root-85` | 26 | corrected | high | conditions不应重复机关主体；应改为受理运输申请，审查核发属决定前程序，保留3日。 |
| 54 | `a26-p5-root-86` | 26 | corrected | high | 不予核发并说明理由属决定义务，不是other；原条件重复整句。 |
| 55 | `a26-p6-root-87` | 26 | corrected | high | 记载义务正确，但conditions错误继承不予核发；应改为颁发运输许可证，阶段decision。 |
| 56 | `a27-p0-root-88` | 27 | corrected | high | 主体应明确为运输单位或者个人；凭许可证按许可品种数量运输是执行义务，原general过泛。 |
| 57 | `a28-p0-root-89` | 28 | corrected | high | 列表引导句应改为道路运输安全义务，不能以“下列”为条件；主体为道路运输单位或者个人，阶段execution。 |
| 58 | `a28-p1-一-90` | 28 | corrected | high | 携带许可证是道路运输执行义务，不是other；去序号并继承道路运输主干。 |
| 59 | `a28-p2-二-91` | 28 | corrected | high | 禁止主体不是国家；本行承载“车厢内不得载人”，收窄引文。装载符合标准另应拆为独立义务。 |
| 60 | `a28-p3-三-92` | 28 | corrected | high | 国家是标准来源而非义务主体；本项应继承道路运输主干，阶段execution。 |
| 61 | `a28-p4-四-93` | 28 | corrected | high | 义务主体是道路运输单位或者个人，不是国家；车辆安全车速义务应继承主干。 |
| 62 | `a28-p5-五-94` | 28 | corrected | high | 本行承载路线、看守、远离义务；主体不是国家，收窄引文以隔离下一分句禁止。 |
| 63 | `a28-p5-五-95` | 28 | corrected | high | 原action_key“在许”是残片；应补全为在许可以外的地点经停，并收窄引文隔离禁止规范。 |
| 64 | `a28-p5-五-96` | 28 | rejected | high | 该实例由“许可以外”中的“许可”误触发，action_key“外的地点经停”不构成权限；真实规范是root-95的禁止在许可以外的地点经停，故拒绝为重复/误解析碎片。 |
| 65 | `a28-p6-六-97` | 28 | corrected | high | 禁止主体是无关人员，不是国家；本行只承载禁止进入，收窄引文。按规程装卸和设置警戒另应拆为运输单位义务。 |
| 66 | `a28-p7-七-98` | 28 | corrected | high | 公安机关是报告对象而非义务主体；模态应为duty，条件为出现危险情况，立即作为时间要求。 |
| 67 | `a29-p0-root-99` | 29 | corrected | high | 主体未标明错误，应为收货单位；验收、签注、交回核销属运输执行阶段，3日期限保留。 |
| 68 | `a30-p0-root-100` | 30 | confirmed_correct | high | 一般禁止规范未列名具体主体，actor=未标明可成立；prohibition、完整禁止行为、general阶段、空条件/例外/期间/继承及准确引文均正确。 |
| 69 | `a30-p1-root-101` | 30 | corrected | high | 禁止邮寄规范独立且字段正确；原inherited_from同时含前款和自身，属错误继承，应清空并收窄引文。 |
| 70 | `a30-p1-root-102` | 30 | corrected | high | 禁止夹带规范独立；原继承含自身和前款，均应删除，并收窄引文隔离两个禁止。 |
| 71 | `a31-p0-root-103` | 31 | corrected | high | 引导句应改为爆破作业许可条件义务，主体不是未标明，“下列”不是条件，阶段pre_decision。 |
| 72 | `a31-p1-一-104` | 31 | corrected | high | 本项是爆破作业许可条件，不是other；应继承主干，主体为申请单位。 |
| 73 | `a31-p2-二-105` | 31 | corrected | high | 国家是标准来源，不是主体；本项应作为许可条件继承主干。 |
| 74 | `a31-p3-三-106` | 31 | corrected | high | 人员是条件内容；主体应为申请爆破作业的单位，本项继承许可条件主干。 |
| 75 | `a31-p4-四-107` | 31 | corrected | high | 主体不是人员；本项是申请单位应具备的许可条件，应继承主干。 |
| 76 | `a31-p5-五-108` | 31 | corrected | high | 国家是标准来源；本项为许可条件，主体应为申请单位并继承主干。 |
| 77 | `a31-p6-六-109` | 31 | corrected | high | 法律、行政法规不是主体；兜底条件应继承爆破作业许可主干。 |
| 78 | `a32-p0-root-110` | 32 | corrected | high | 主体错误标为未标明；应为申请从事爆破作业的单位，申请与提供材料属决定前程序。 |
| 79 | `a32-p0-root-111` | 32 | corrected | high | conditions不应重复机关主体；应改为受理爆破作业许可申请，阶段pre_decision并保留20日。 |
| 80 | `a32-p0-root-112` | 32 | corrected | high | 不予核发并说明理由是决定阶段义务，不是other；条件应精简为审查不符合条件。 |
| 81 | `a32-p1-root-113` | 32 | corrected | high | 主体不是部门；本条是持证并登记后从事营业性爆破作业的前置程序，动作与条件应分离。 |
| 82 | `a32-p2-root-114` | 32 | corrected | high | 主体不是部门；原条件误承上一款“方可从事”，应改为已办理工商登记并保留3日。 |
| 83 | `a33-p0-root-115` | 33 | corrected | high | 义务主体明确为爆破作业单位；专业技术培训属安全执行义务，原未标明和general应修正。 |
| 84 | `a33-p0-root-116` | 33 | corrected | high | 主体应具体为爆破作业人员；考核合格、取证是从业资格条件，动作应完整，阶段general。 |
| 85 | `a34-p0-root-117` | 34 | corrected | high | 第一分句主体是爆破作业单位，不是未标明；原action_key尾部混入“爆破作业人员”，应收窄引文并归execution。 |
| 86 | `a34-p0-root-118` | 34 | corrected | high | 第二分句独立；主体、动作正确，但阶段应由general改为execution，并收窄引文隔离第一分句。 |
| 87 | `a34-p0-root-119` | 34 | corrected | high | “由国务院公安部门规定”是规则制定权限，不是other；conditions不应重复整句。 |
| 88 | `a35-p0-root-120` | 35 | corrected | high | 申请义务主体是实施爆破作业的单位，不是未标明；位置条件正确，阶段应为pre_decision。 |
| 89 | `a35-p0-root-121` | 35 | corrected | high | conditions不应写机关自身；应明确受理特定区域爆破申请，批准决定阶段decision可成立。 |
| 90 | `a35-p0-root-122` | 35 | corrected | high | 不予批准并说明理由是决定阶段作为义务，不是procedure；原条件重复整句。 |
| 91 | `a35-p1-root-123` | 35 | corrected | medium | 同句有两个义务主体：安全监理企业负责监理，县级公安机关负责组织安全警戒；不能只标公安机关，阶段应由decision改为execution。理想上拆为两条。 |
| 92 | `a36-p0-root-124` | 36 | corrected | high | 主体是爆破作业单位，不是未标明；跨省作业的事先报告属作业前程序，原general应改pre_decision。 |
| 93 | `a37-p0-root-125` | 37 | corrected | high | 义务主体明确为爆破作业单位；记载义务属执行阶段，原未标明和general应修正。 |
| 94 | `a37-p0-root-126` | 37 | corrected | high | 本行只承载不得超过当班用量的禁止；原action_key混入下一分句，且inherited_from含自身，应清空并收窄引文。 |
| 95 | `a37-p0-root-127` | 37 | corrected | high | 本行承载当班清退回库义务；原条件误承“领取数量”，继承含自身，应修正并收窄引文。 |
| 96 | `a37-p1-root-128` | 37 | corrected | high | 主体是爆破作业单位，不是未标明；原条件误承领取数量，继承root-127无必要，保存记录属execution。 |
| 97 | `a38-p0-root-129` | 38 | corrected | high | 主体是实施爆破作业的单位或者个人；安全标准、警示标志、警戒、防止进入均属作业执行义务，原general过泛。 |
| 98 | `a38-p0-root-130` | 38 | corrected | high | 爆破结束后排查未引爆物品是作业执行，不是investigation；主体应明确，及时作为时间要求，继承前句非必要。 |
| 99 | `a39-p0-root-131` | 39 | corrected | high | 主体是爆破作业单位，不是未标明；剩余物品登记、报请监督销毁属执行阶段。 |
| 100 | `a39-p1-root-132` | 39 | corrected | high | 义务主体是发现、拣拾者；本款独立于上一款销毁规则，原继承root-131应删除，立即报告属execution。 |

## 七、校验与限制

- JSONL 共 100 行，`norm_id` 100/100 唯一且与输入顺序一致；每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 99 个 corrected 的 template/applicability 均完整；confirmed_correct 与 rejected 的修正对象为 null。所有非空 `corrected_inherited_from` 目标均存在且无自引用。
- 原引文 100/100 准确；14 个 corrected_quote 均为对应条文的逐字连续子串，用于隔离同句独立义务/禁止。
- 本轮只复核分配的 100 个实例，不推断全库缺陷率；未修改 inventory、黄金集、源码或 Lean 文件。
