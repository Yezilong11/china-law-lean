# norm-c175 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c175.jsonl](<reviews/round2/norm-review/slices-compact/norm-c175.jsonl>) 全部 **100** 个规范实例。其中《中华人民共和国保险法》第182—185条 7 条，《中华人民共和国航道法》第1—35条 93 条。
- 原文依据：[保险法 normalized](<data/normalized/external-audit-2c909fdd678bf17901678bf7c4060811.json>)、[航道法 normalized](<data/normalized/external-audit-2c909fdd678bf17901678bf81e8c090b.json>)；规范身份、span、template、applicability 与继承关系依据 [inventory_v2.json](<data/semantic/inventory_v2.json>)。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。
- 官方文本来源：国家法律法规数据库 [保险法](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7c4060811>)、[航道法](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf81e8c090b>)。
- 覆盖校验：100/100 个 `norm_id` 唯一且顺序一致；100/100 原 `quote` 与 normalized 条文及 inventory span 逐字一致；100/100 均为 `region=main`、`table={}`。本片无 quote 改写，无表格/附件恢复问题。
- 本轮只写 [norm-c175.jsonl](<reviews/round2/norm-review/results/norm-c175.jsonl>) 与本报告，未修改 inventory、黄金集、源码或 Lean 文件。

判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度。定义不复制为条件，法律效果不冒充程序动作；纯但书进入 exceptions；列举分项继承实际主干；同 span 的虚假权限或重复残片拒绝；复合效果保留在一行时以 `consequence` 承载，避免制造重复规范身份。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 4 | 4% |
| corrected | 93 | 93% |
| rejected | 3 | 3% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 90**，**medium 10**，**low 0**。

修正字段分布如下（仅统计 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 31 | 定义、责任、生效效果、职权、政策条款与 other/procedure 泛化混用；条件中的“可以/允许”误作权限 |
| actor_role | 80 | 法律/对象/审查对象作主体，复合机关缺失，或仅标“部门/机构/政府” |
| action_key | 72 | 条号/序号残留、整句自指、条件复述、连接词或对象残片 |
| stage | 55 | 一般条款过泛，建设/养护/保护、评价审核、批准决定等阶段未区分 |
| conditions | 82 | 主体残留、整句重复、前款错误继承、真实触发条件缺失 |
| exceptions | 7 | 但书丢失、仅保留“除外”、主规则误标 exception，或例外作用域未限定 |
| time_scope | 17 | “及时、提前、事先、尽快、验收前、六十日”等未提取或起算式不完整 |
| inherited_from | 28 | 自引用、继承错误分项/前款，或应继承主干却未继承 |
| consequence | 4 | 费用承担、合格后投入使用等法律效果混入动作 |
| priority | 8 | 含但书的主规则与例外规则本身混淆 |

修正后模态分布：duty 48、procedure 24、prohibition 8、definition 4、liability 3、power 2、purpose 1、effect 1、permission 1、other 1。阶段分布：execution 46、general 34、pre_decision 9、investigation 3、decision 1。

## 三、主要缺陷与修正

### 3.1 模态与主体

- 保险法第182—185条：转致规范分离条件与动作；第183条补全三类保险公司主体；第184条“国家支持”保留政策条款 other，未拔高为具体 duty；第185条施行日期改为 effect。
- 航道法第2条“是指/包括”恢复 definition；第5条主管职权改为 power；第7条评定规则改为 procedure；第14、31、33条损坏/费用责任改为 liability。
- 第25条 root-58、第30条 root-79 的“可以/允许”均是条件或对象修饰，不是权限，已拒绝；真正权限仅第28条 root-72“可以进行补充或者修改，重新报送”。
- 主体错位包括：法律/行政法规当作 actor，国务院代替交通运输主管部门，省级人民政府代替规划编制机关，政府代替船舶所有人/经营人，机构代替负责航道管理的部门与海事管理机构。复合主体均按条文补全。

### 3.2 动作、条件、例外与期间

- 删除“第一条/第八条/第二十二条”等条号、分项序号、尾部“还/但/除外/建设单位”等残片；动作补足对象，如“依照执行”“评定技术等级”“审核航道通航条件影响评价”。
- 条件从“主体残留＋整句复述”改为可验证触发要件，例如第17条发现尺度不足或不符合安全要求、第21条沉没且影响通航、第28条未评价或审核不符、第35条影响通航建筑物正常运行。
- 第27条特殊工程、第28条三项除外、第30条水文条件、第31条防洪抢险、第25条国家另有规定均进入完整 exceptions；第25条例外明确仅适用于建设费用承担，不豁免建设义务。
- 提取“自验收合格之日起六十日内、及时、提前、事先、尽快、工程可行性研究阶段、竣工验收前”等 time_scope；固定期间保持原文。

### 3.3 阶段与继承

- 规划编制、养护、建设、保护、运行义务归 general/execution；巡查监督归 investigation；影响评价与补充修改归 pre_decision；政府投资项目不予批准归 decision。
- 第28条三项例外直接继承 root-68，不再链式继承前一分项；第35条三项禁止直接继承 root-90；第13条沿海报送继承验收合格及六十日期限；第31条恢复与费用承担继承临时调整主干。
- 清除第2、14、25、30条的自引用或错误跨款继承；对不适用的前款场景改为空继承。

## 四、拆分、合并与拒绝决定

| 实例 | 处理 | 理由 |
|---|---|---|
| a2 root-2/root-3 | 保留 root-2，拒绝 root-3 | 同 span、同 quote 的完整定义重复；root-3 无独立规范身份 |
| a14 root-33/34/35 | 保留拆分 | 维护河势与防洪义务、禁止危及安全、损坏后修复赔偿责任分别成立 |
| a17 root-40/41 | 保留拆分 | 巡查义务与发现不符后的维护、通告、通报义务触发条件不同 |
| a21 p1 root-50/51 | 保留拆分 | 立即报告/设置标志与限定期限内打捞清除是两项义务 |
| a25 p2 root-58/59 | 拒绝 root-58，修正 root-59 | “可以通航”非许可；root-59 承载建设义务，费用承担放入 consequence |
| a25 p3 root-60/61/62 | 保留拆分 | 运行适配、方案审批公布、维护保养分别成例 |
| a28 root-68 与三项 | 保留主干＋三项例外 | 三项均直接继承 root-68，不相互链式继承 |
| a30 p1 root-79/80 | 拒绝 root-79，修正 root-80 | “允许的水位变化”非权限；真实规范是应当征求意见 |
| a31 root-82/83/84 | 保留拆分 | 临时调整、影响消除后恢复、费用承担及防洪抢险例外分别成立 |
| a35 root-90 与三项 | 保留主干＋三项禁止 | 三项均直接继承禁止主干，模态由 other 修正为 prohibition |

未新增合并实例。对同一 span 内真实复合效果（如第25条费用承担、第31条费用、第34条费用）使用 `consequence` 保留，不另造重复规则身份。

## 五、与两份历史缺陷报告的交叉核对

### 5.1 major-defects

[major-defects.md](<reviews/legal-experts/major-defects.md>) 的两项 major 分别针对劳动合同法通用赔偿责任和立法法第111条备案审查，本片无直接重叠；但失败模式同型：

- **对象/主体错位**：法律、行政法规、国务院、省级政府、船舶/设施等被误作行为主体，与立法法第111条“地方性法规/政府”错作审查主体同源。
- **动作残片与条件污染**：条号、序号、自指、整句复述、错误前款继承，与“根据/并”残片及专项审查条件丢失同型。
- **情态误判**：第25条“可以通航”、第30条“允许的水位变化”误作 permission，与“‘需要’误判为 duty”同类。
- **责任身份过粗**：第14、31、33条已补全责任主体、触发行为、阶段与例外，未继续只以“赔偿/费用”或 other 作为规则身份。

### 5.2 skipped-fragments

[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) 统计的 1,009 个碎片不包含本片两份文档；inventory 中两文档 `skipped_fragments=[]`。100 条全部 `region=main`、`table={}`，不涉及附件三、税率表、事故等级表或定义碎片恢复分支。

## 六、置信度与限制

- high 90 条：主体、动作、条件、期间和阶段可由条文直接确定。
- medium 10 条：a13-p0-root-30、a24-p0-root-54、a25-p3-root-60、a25-p3-root-61、a26-p0-root-63、a26-p1-root-66、a30-p0-root-78、a30-p1-root-80、a30-p2-root-81、a33-p0-root-86。均为条文省略主体或主体需结合同条/同章 context 补足，已在 JSONL evidence 中注明。
- 无 low、无 needs_legal_review。medium 是建模主体提示，不是无法处理的实体法障碍。
- 本轮只复核分配的100个实例，不对第35条第四、五项或两条法律其他未分配条文作额外完整性裁决。

## 七、逐条覆盖索引

> 完整修正模板、applicability、继承、证据和官方 URL 见 [norm-c175.jsonl](<reviews/round2/norm-review/results/norm-c175.jsonl>)。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 修正后动作/处理 |
|---:|---|---:|---|---|---|
| 1 | `a182-p0-root-533` | 182 | corrected | high | 适用本法的有关规定 |
| 2 | `a183-p0-root-534` | 183 | corrected | high | 适用本法规定 |
| 3 | `a183-p0-root-535` | 183 | corrected | high | 适用其规定 |
| 4 | `a184-p0-root-536` | 184 | corrected | high | 支持发展为农业生产服务的保险事业 |
| 5 | `a184-p0-root-537` | 184 | corrected | high | 由法律、行政法规另行规定 |
| 6 | `a184-p1-root-538` | 184 | corrected | high | 适用其规定 |
| 7 | `a185-p0-root-539` | 185 | corrected | high | 本法自2009年10月1日起施行 |
| 8 | `a1-p0-root-1` | 1 | corrected | high | 制定本法 |
| 9 | `a2-p0-root-2` | 2 | corrected | high | 航道是指中华人民共和国领域内的江河、湖泊等内陆水域中可以供船舶通航的通道，以及内海、领海中经建设、养护可以供船舶通航的通道 |
| 10 | `a2-p0-root-3` | 2 | rejected | high | 拒绝：重复定义 |
| 11 | `a2-p0-root-4` | 2 | corrected | high | 航道包括通航建筑物、航道整治建筑物和航标等航道设施 |
| 12 | `a3-p0-root-5` | 3 | corrected | high | 根据经济社会发展和国防建设的需要，遵循综合利用和保护水资源、保护生态环境的原则，服从综合交通运输体系建设和防洪总体安排，统筹兼顾供水、灌溉、发电、渔业等需求，发挥水资源的综合效益 |
| 13 | `a4-p0-root-6` | 4 | corrected | high | 加强对航道工作的领导，组织、协调、督促有关部门采取措施，保持和改善航道通航条件，保护航道安全，维护航道网络完整和畅通 |
| 14 | `a4-p1-root-7` | 4 | corrected | high | 在财政预算中合理安排航道建设和养护资金 |
| 15 | `a5-p0-root-8` | 5 | corrected | high | 主管全国航道管理工作；按照国务院的规定直接管理跨省、自治区、直辖市的重要干线航道和国际、国境河流航道等重要航道 |
| 16 | `a5-p1-root-9` | 5 | corrected | high | 主管所辖航道的管理工作 |
| 17 | `a5-p2-root-10` | 5 | corrected | high | 承担本法规定的航道管理工作 |
| 18 | `a6-p0-root-11` | 6 | corrected | high | 航道规划分为全国航道规划、流域航道规划、区域航道规划和省、自治区、直辖市航道规划 |
| 19 | `a6-p1-root-12` | 6 | corrected | high | 航道规划包括航道的功能定位、规划目标、发展规划技术等级、规划实施步骤以及保障措施等内容 |
| 20 | `a6-p2-root-13` | 6 | corrected | high | 航道规划符合依法制定的流域、区域综合规划，符合水资源规划、防洪规划和海洋功能区划，并与涉及水资源综合利用的相关专业规划以及依法制定的城乡规划、环境保护规划等其他相关规划和军事… |
| 21 | `a7-p0-root-14` | 7 | confirmed_correct | high | 划分技术等级 |
| 22 | `a7-p0-root-15` | 7 | confirmed_correct | high | 航道技术等级包括现状技术等级和发展规划技术等级 |
| 23 | `a7-p0-root-16` | 7 | corrected | high | 评定航道发展规划技术等级 |
| 24 | `a8-p0-root-17` | 8 | corrected | high | 编制全国航道规划，报国务院批准公布 |
| 25 | `a8-p0-root-18` | 8 | corrected | high | 编制并公布流域航道规划、区域航道规划 |
| 26 | `a8-p1-root-19` | 8 | corrected | high | 编制省、自治区、直辖市航道规划，报省、自治区、直辖市人民政府会同国务院交通运输主管部门批准公布 |
| 27 | `a8-p2-root-20` | 8 | corrected | high | 征求有关部门和有关军事机关的意见，并依法进行环境影响评价 |
| 28 | `a8-p2-root-21` | 8 | corrected | high | 有同级海洋主管部门、渔业行政主管部门参加 |
| 29 | `a8-p2-root-22` | 8 | corrected | high | 征求相关省、自治区、直辖市人民政府的意见 |
| 30 | `a8-p3-root-23` | 8 | corrected | high | 流域航道规划、区域航道规划和省、自治区、直辖市航道规划符合全国航道规划 |
| 31 | `a9-p0-root-24` | 9 | corrected | high | 依照依法制定并公布的航道规划执行 |
| 32 | `a9-p0-root-25` | 9 | corrected | high | 依照规划编制程序办理航道规划修改 |
| 33 | `a10-p0-root-26` | 10 | confirmed_correct | high | 遵守法律、行政法规关于建设工程质量管理、安全管理和生态环境保护的规定符合航道规划执行有关的国家标准、行业标准和技术规范依法办理相关手续 |
| 34 | `a11-p0-root-27` | 11 | corrected | high | 根据航道建设工程的技术要求，依法通过招标等方式选择具有相应资质的勘察、设计、施工和监理单位进行工程建设，对工程质量和安全进行监督检查，并对工程质量和安全负责 |
| 35 | `a11-p1-root-28` | 11 | corrected | high | 依照法律、行政法规的规定取得相应的资质，并在其资质等级许可的范围内从事航道工程建设活动，依法对勘察、设计、施工、监理的质量和安全负责 |
| 36 | `a12-p0-root-29` | 12 | corrected | high | 加强对航道建设工程质量和安全的监督检查，保障航道建设工程的质量和安全 |
| 37 | `a13-p0-root-30` | 13 | corrected | medium | 按照国家有关规定组织竣工验收 |
| 38 | `a13-p1-root-31` | 13 | corrected | high | 将竣工测量图报送负责航道管理的部门 |
| 39 | `a13-p1-root-32` | 13 | corrected | high | 将沿海航道的竣工测量图报送海军航海保证部门 |
| 40 | `a14-p0-root-33` | 14 | corrected | high | 维护河势稳定，符合防洪要求 |
| 41 | `a14-p0-root-34` | 14 | corrected | high | 危及依法建设的其他工程或者设施的安全 |
| 42 | `a14-p0-root-35` | 14 | corrected | high | 予以修复或者依法赔偿 |
| 43 | `a15-p0-root-36` | 15 | corrected | high | 制定航道养护技术规范 |
| 44 | `a15-p1-root-37` | 15 | corrected | high | 按照航道养护技术规范进行航道养护，保证航道处于良好通航技术状态 |
| 45 | `a16-p0-root-38` | 16 | corrected | high | 根据航道现状技术等级或者航道自然条件确定并公布航道维护尺度和内河航道图 |
| 46 | `a16-p1-root-39` | 16 | corrected | high | 航道维护尺度是指航道在不同水位期应当保持的水深、宽度、弯曲半径等技术要求 |
| 47 | `a17-p0-root-40` | 17 | corrected | high | 按照国务院交通运输主管部门的规定对航道进行巡查 |
| 48 | `a17-p0-root-41` | 17 | corrected | high | 进行维护，及时发布航道通告并通报海事管理机构 |
| 49 | `a18-p0-root-42` | 18 | corrected | high | 及时通报负责航道管理的部门，并采取必要的安全保障措施 |
| 50 | `a18-p1-root-43` | 18 | corrected | high | 及时报告负责航道管理的部门或者海事管理机构 |
| 51 | `a19-p0-root-44` | 19 | corrected | high | 合理安排航道养护作业，避免限制通航的集中作业和在通航高峰期作业 |
| 52 | `a19-p1-root-45` | 19 | corrected | high | 设置明显的作业标志，采取必要的安全措施，并提前通报海事管理机构，保证过往船舶通行以及依法建设的工程设施的安全 |
| 53 | `a19-p1-root-46` | 19 | corrected | high | 及时清除影响航道通航条件的作业标志及其他残留物，恢复正常通航 |
| 54 | `a20-p0-root-47` | 20 | corrected | high | 会同海事管理机构事先通报相关区域负责航道管理的部门和海事管理机构，共同制定船舶疏导方案，并向社会公告 |
| 55 | `a21-p0-root-48` | 21 | corrected | high | 按照突发事件应急预案尽快修复抢通 |
| 56 | `a21-p0-root-49` | 21 | corrected | high | 组织尽快修复抢通 |
| 57 | `a21-p1-root-50` | 21 | corrected | high | 立即报告负责航道管理的部门和海事管理机构；按照规定自行或者委托负责航道管理的部门或者海事管理机构代为设置标志 |
| 58 | `a21-p1-root-51` | 21 | corrected | high | 打捞清除 |
| 59 | `a22-p0-root-52` | 22 | corrected | high | 依照有关法律、行政法规和国家标准或者行业标准的规定执行 |
| 60 | `a23-p0-root-53` | 23 | corrected | high | 给予必要的支持和协助 |
| 61 | `a24-p0-root-54` | 24 | corrected | medium | 符合该航道发展规划技术等级对通航净高、净宽、埋设深度等航道通航条件的要求 |
| 62 | `a25-p0-root-55` | 25 | corrected | high | 按照航道发展规划技术等级建设通航建筑物 |
| 63 | `a25-p0-root-56` | 25 | corrected | high | 通航建筑物与主体工程同步规划、同步设计、同步建设、同步验收、同步投入使用 |
| 64 | `a25-p1-root-57` | 25 | corrected | high | 采取修建临时航道、安排翻坝转运等补救措施 |
| 65 | `a25-p2-root-58` | 25 | rejected | high | 拒绝：虚假permission |
| 66 | `a25-p2-root-59` | 25 | corrected | high | 同步建设通航建筑物或者预留通航建筑物位置 |
| 67 | `a25-p3-root-60` | 25 | corrected | medium | 通航建筑物的运行适应船舶通行需要 |
| 68 | `a25-p3-root-61` | 25 | corrected | medium | 将运行方案报负责航道管理的部门同意并公布 |
| 69 | `a25-p3-root-62` | 25 | corrected | high | 按照规定维护保养通航建筑物，保持其正常运行 |
| 70 | `a26-p0-root-63` | 26 | corrected | medium | 符合该航道通航条件的要求 |
| 71 | `a26-p1-root-64` | 26 | corrected | high | 划定航道保护范围，报本级人民政府批准公布 |
| 72 | `a26-p1-root-65` | 26 | corrected | high | 划定公布国务院交通运输主管部门直接管理的航道的航道保护范围 |
| 73 | `a26-p1-root-66` | 26 | corrected | medium | 分别会同同级海洋主管部门、渔业行政主管部门划定 |
| 74 | `a27-p0-root-67` | 27 | corrected | high | 因工程建设降低航道通航条件 |
| 75 | `a28-p0-root-68` | 28 | corrected | high | 就建设项目对航道通航条件的影响作出评价，并报送有审核权的交通运输主管部门或者航道管理机构审核 |
| 76 | `a28-p1-一-69` | 28 | corrected | high | 排除航道通航条件影响评价及审核义务 |
| 77 | `a28-p2-二-70` | 28 | corrected | high | 排除航道通航条件影响评价及审核义务 |
| 78 | `a28-p3-三-71` | 28 | corrected | high | 排除航道通航条件影响评价及审核义务 |
| 79 | `a28-p4-root-72` | 28 | corrected | high | 补充或者修改航道通航条件影响评价材料，重新报送审核部门审核 |
| 80 | `a28-p5-root-73` | 28 | corrected | high | 建设 |
| 81 | `a28-p5-root-74` | 28 | corrected | high | 不予批准 |
| 82 | `a29-p0-root-75` | 29 | corrected | high | 审核航道通航条件影响评价 |
| 83 | `a29-p0-root-76` | 29 | corrected | high | 审核航道通航条件影响评价 |
| 84 | `a30-p0-root-77` | 30 | confirmed_correct | high | 符合国家规定的通航标准和技术要求 |
| 85 | `a30-p0-root-78` | 30 | corrected | medium | 在设计、施工和调度运行中统筹考虑下游航道设计最低通航水位所需的下泄流量 |
| 86 | `a30-p1-root-79` | 30 | rejected | high | 拒绝：虚假permission |
| 87 | `a30-p1-root-80` | 30 | corrected | medium | 征求负责航道管理的部门的意见 |
| 88 | `a30-p2-root-81` | 30 | corrected | medium | 通报负责航道管理的部门和海事管理机构，给船舶避让留出合理的时间 |
| 89 | `a31-p0-root-82` | 31 | corrected | high | 根据需要对航标或者航道的位置、走向进行临时调整 |
| 90 | `a31-p0-root-83` | 31 | corrected | high | 及时恢复航标或者航道的位置、走向 |
| 91 | `a31-p0-root-84` | 31 | corrected | high | 承担所需费用 |
| 92 | `a32-p0-root-85` | 32 | corrected | high | 及时清除影响航道通航条件的临时设施及其残留物 |
| 93 | `a33-p0-root-86` | 33 | corrected | medium | 危及航道安全 |
| 94 | `a33-p1-root-87` | 33 | corrected | high | 予以修复或者依法赔偿 |
| 95 | `a34-p0-root-88` | 34 | corrected | high | 按照国家有关规定和技术要求设置航标等设施 |
| 96 | `a34-p1-root-89` | 34 | corrected | high | 管理维护桥区水上航标 |
| 97 | `a35-p0-root-90` | 35 | corrected | high | 从事危害航道通航安全的行为 |
| 98 | `a35-p1-一-91` | 35 | corrected | high | 在航道内设置渔具或者水产养殖设施 |
| 99 | `a35-p2-二-92` | 35 | corrected | high | 在航道和航道保护范围内倾倒砂石、泥土、垃圾以及其他废弃物 |
| 100 | `a35-p3-三-93` | 35 | corrected | high | 在通航建筑物及其引航道和船舶调度区内从事货物装卸、水上加油、船舶维修、捕鱼等 |
