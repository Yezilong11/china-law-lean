# norm-c161 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c161.jsonl](<reviews/round2/norm-review/slices-compact/norm-c161.jsonl>) 全部 **100** 个实例，norm_id 尾号 **30—129**，覆盖《中华人民共和国海岛保护法》第 **11—57** 条中本切片所含全部分句、款项和定义项。
- 原文依据：[external-audit-2c909fdd678bf17901678bf707d50569.json](<data/normalized/external-audit-2c909fdd678bf17901678bf707d50569.json>)；程序校验确认 **100/100 quote 与对应条文连续原文及 inventory span 逐字一致**，因此所有 `corrected_quote` 均为 `null`。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`；100/100 norm_id 唯一匹配。compact 切片与 inventory 的 template、applicability、span、inherited_from、table 一致（conditions/exceptions 仅存储形式不同）。本片100条均为 `region=main`、`table={}`。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法、立法法第111条，不直接涉及本片；沿用其“对象不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、权限不得误作义务、例外不得自指、责任后果不得单独充当动作”的口径。skipped-fragments 所示表格/附件误隔离问题不涉及本片正文。
- 官方法源：国家法律法规数据库 [《中华人民共和国海岛保护法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf707d50569>)，URL 取自 normalized 元数据，未猜造。
- 总体结论：**confirmed_correct 11，corrected 87，rejected 2，needs_legal_review 0**。置信度 **high 96，medium 4，low 0**。全部100条已覆盖。

## 二、判定口径

1. **模态**：“可以/有权”分别为 permission/right；“应当/必须/国家建立、支持、安排、保护”为 duty；“不得/禁止”为 prohibition；“严格限制”不绝对化，保留 other 并以 exceptions 表示确需程序；审批、备案、审查、制定办法为 procedure/duty；豁免、无效等法律效果为 effect；处罚为 penalty；民事、刑事、处分责任为 liability。
2. **主体**：只把实际义务、权限、程序或责任承受主体写入 actor_role。条文明示的复合主体完整保留；一般禁止未明示行为人时用“未标明”，不臆造国家机关；条文明示“任何单位和个人”时不得缩为“个人”。
3. **动作**：action_key 去除条号、项号、主体尾巴和整句自指，保留可验证行为及对象；action_text 保留原 quote。
4. **条件、例外与继承**：真实触发要件、对象范围与程序前提分列；“下列”及整句本身不作为条件。但书和“确需”程序进入 exceptions；主规则 priority 一般留空，独立例外实例标 exception。继承只表示真实语境依赖，禁止自引用、跨段错误串联和枚举项串联。
5. **阶段**：规划编制为 general；审批、备案、同意为 decision；调查、环境影响评价、监督检查、监视监测为 investigation；修复、拆除、缴费、处罚和责任承担为 execution；法律效果与定义为 general/execution。
6. **拆分/合并/拒绝**：第24条第二款同span的 root-58 无独立禁止内容，拒绝并并入 root-57；第57条引导句 root-128 拒绝为结构噪声。root-61、root-75 含多个主体/模态，受单行一个 template 限制以复合 procedure 保全，并在证据中提示工程侧继续拆分。
7. **quote/table**：100/100引文准确，全部 table={} 且正确；无 corrected_quote 非空行。

## 三、裁决与字段统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 11 |
| corrected | 87 |
| rejected | 2 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **96**，medium **4**，low **0**。

修正后模态分布（仅 corrected）：definition=1、duty=38、effect=2、liability=4、other=5、penalty=10、permission=2、procedure=8、prohibition=15、right=2。

修正后阶段分布（仅 corrected）：decision=8、execution=21、general=46、investigation=12。

| 字段 | 修正实例数 | 主要问题 |
|---|---:|---|
| modality | 29 | other/procedure泛化，权限、义务、效果、责任和处罚未精确区分 |
| actor_role | 57 | 复合主体缺失、对象替代主体、机关泛称或错误继承 |
| action_key | 53 | 条号/项号、整句自指、动作不完整或主体尾巴残留 |
| stage | 27 | 调查、审批、执行和法律效果阶段混用 |
| conditions | 62 | 整句自指、跨款污染、对象范围或触发要件遗漏 |
| exceptions | 7 | 但书和“确需”程序未进入例外 |
| time_scope | 2 | 施行前建设、国防用途终止等时点遗漏 |
| priority | 0 | 独立例外 root-79 原已标识 exception，无需修正 |
| consequence | 15 | 处罚、责令改正、修复费用等后果遗漏或未分离 |
| inherited_from | 26 | 自引用、错误跨段继承、共同主体/trigger依赖遗漏 |
| quote | 0 | 100/100逐字准确 |
| table | 0 | 全部为空且正确 |

### 3.1 拒绝（2条）

- `external-audit-2c909fdd678bf17901678bf707d50569-a24-p2-root-58`：与 root-57 同 span、同 quote，全文只有积极义务，无独立禁止内容，拒绝并并入 root-57。
- `external-audit-2c909fdd678bf17901678bf707d50569-a57-p0-root-128`：仅为“下列用语的含义”的定义引导句，不独立设立规范，拒绝为结构引导。

## 四、关键法律裁决

1. **第11条规划编制**：root-30 的许可主体是省、自治区人民政府；root-31—33 的主体分别是沿海城市/镇与县级人民政府，不能把第一款“根据实际情况”跨款继承为后续条款条件。
2. **国家职责与一般禁止**：第14—22条“国家建立、支持、安排、保护”按 duty 处理；第16条禁止句未明示行为人，不能继承上款“国务院”。第18条科研禁止主体是在海岛从事科研活动者。
3. **第24条拆分与拒绝**：root-53—57 分别承载调查评价、环境容量禁止、指标合规、技术优先和区域保护义务；root-58 是 root-57 的重复误判，拒绝。
4. **第25条复合修复规范**：root-61 同句包含政府责令停建、指定部门修复的权限和致害单位承担费用，单行复合保全，建议工程侧拆为三例。
5. **严格限制与但书**：第26、27、29条的“严格限制”不是绝对禁止；root-62/65/67/72 的 exceptions 分别恢复“确需”建造、采挖、填海连岛、科研采集的审批程序。
6. **第30条审批链**：root-75 包含申请、审查、审批三主体程序；root-76 是国务院审批的特别升级规则，root-77 是国务院制定具体办法的职责。
7. **第31条使用金例外**：root-78 主规则恢复公益事业例外；root-79 作为独立 effect/exception 保留，明确豁免主体与“免缴”效果。
8. **第37条主体与条件**：root-90 主体为省级人民政府；root-91 条件为领海基点及保护范围周边；root-92 条件为保护范围且 root-93 是但书程序；root-94—96 清除错承的工程例外条件；root-96/97 主体均为任何单位和个人。
9. **法律责任**：第44、47—55条按责任主体、trigger行为、责任后果分层；转致处罚条文的 actor 是违法行为人，不是“法律”或处罚机关。第53条 root-122 是批准文件无效效果，root-123 是责任人员处分。
10. **第56—57条**：低潮高地条为准用规范；root-128 拒绝为定义引导，root-129 保留完整法定定义且不再继承被拒绝实例。

## 五、需工程修复清单

1. **复合主体词典**：增加“国务院和沿海地方各级人民政府”“国务院、国务院有关部门和沿海省、自治区、直辖市人民政府”“国务院财政部门会同国务院海洋主管部门”“海洋主管部门及其海监机构”“任何单位和个人”等，禁止缩为单数或泛称。
2. **动作清洗**：去除条号、项号、主体尾巴和整句自指；禁止仅保留“划定”“免缴”等残片而不补对象，禁止以“并”结尾。
3. **条件/例外分离**：第11条不得跨款继承条件；第26、27、29条的“确需”程序必须进入 exceptions；第31条但书必须同时反映在 root-78 的 exceptions 与 root-79 的独立例外实例。
4. **继承图校验**：禁止 self-reference；兄弟禁止、独立条款、不同段责任不得错误串联。root-106→105、root-109→108、root-111→110、root-123→122 等真实依赖应保留。
5. **阶段枚举**：监视监测/监督检查/调查评价=investigation；审批/备案/同意=decision；修复/拆除/缴费/处罚/责任=execution；准用与定义=general。
6. **复合规范拆分**：root-61 建议拆为政府停建职责、指定修复权限、费用承担三例；root-75 建议拆为申请提交义务与审查审批程序。拆分时复用本条 conditions 和 scope。
7. **责任模板**：第44、47—55条应以“责任主体+trigger行为+责任类型/后果+阶段”为模板粒度，通用“处罚/承担责任”不得单独充当 action_key。
8. **拒绝结构引导**：root-128 不生成独立规范；定义项直接保留 term/text/scope，避免把“下列”作为条件。

## 六、需仲裁清单

本轮 needs_legal_review=0。medium 共 **4** 条，均为条文未明示主体或复合规范表示口径，不是实体法疑义：

- `external-audit-2c909fdd678bf17901678bf707d50569-a13-p0-root-35`：修改规划须依原审批程序报批；主体虽未明示，但第九至十一条确定为有关规划编制机关，不能停留于未标明。
- `external-audit-2c909fdd678bf17901678bf707d50569-a25-p1-root-61`：同句包含政府责令停止建设的强制职责、指定部门组织修复的权限及致害单位承担费用的法律效果；单行以procedure保全，工程上应拆为三例。
- `external-audit-2c909fdd678bf17901678bf707d50569-a30-p1-root-75`：同句包含申请人申请提交义务、海洋主管部门审查程序和省级政府审批；单行以复合procedure保全，工程上应按主体拆为申请与审查审批两例。
- `external-audit-2c909fdd678bf17901678bf707d50569-a37-p1-root-93`：这是禁止规范的保护性工程例外程序；主体按条文语境补为工程建设单位，工程上应保留与root-92的例外关系。

## 七、逐条覆盖索引

完整修正模板、适用条件、例外、继承、证据和官方链接见 [norm-c161.jsonl](<reviews/round2/norm-review/results/norm-c161.jsonl>)。下表覆盖全部100条，顺序与输入一致。

| # | norm_id | 条/款/项 | verdict | modality | actor_role | stage | action_key | confidence |
|---:|---|---|---|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf707d50569-a11-p0-root-30` | 11/p0 | corrected | permission | 省、自治区人民政府 | general | 要求沿海县人民政府组织编制县域海岛保护规划 | high |
| 2 | `external-audit-2c909fdd678bf17901678bf707d50569-a11-p1-root-31` | 11/p1 | corrected | duty | 沿海城市、镇人民政府；沿海县人民政府 | general | 符合全国海岛保护规划和省域海岛保护规划 | high |
| 3 | `external-audit-2c909fdd678bf17901678bf707d50569-a11-p2-root-32` | 11/p2 | corrected | duty | 沿海城市、镇人民政府 | general | 征求上一级人民政府海洋主管部门的意见 | high |
| 4 | `external-audit-2c909fdd678bf17901678bf707d50569-a11-p3-root-33` | 11/p3 | corrected | procedure | 沿海城县人民政府 | decision | 将县域海岛保护规划报省、自治区人民政府审批，并报国务院海洋主管部门备案 | high |
| 5 | `external-audit-2c909fdd678bf17901678bf707d50569-a12-p0-root-34` | 12/p0 | corrected | permission | 沿海县级人民政府 | general | 组织编制全国海岛保护规划确定的可利用无居民海岛的保护和利用规划 | high |
| 6 | `external-audit-2c909fdd678bf17901678bf707d50569-a13-p0-root-35` | 13/p0 | corrected | duty | 海岛保护规划编制机关 | general | 依照本法第九条、第十条、第十一条规定的审批程序报经批准 | medium |
| 7 | `external-audit-2c909fdd678bf17901678bf707d50569-a14-p0-root-36` | 14/p0 | corrected | duty | 国家 | investigation | 建立完善海岛统计调查制度 | high |
| 8 | `external-audit-2c909fdd678bf17901678bf707d50569-a14-p0-root-37` | 14/p0 | corrected | procedure | 国务院海洋主管部门 | investigation | 拟定海岛综合统计调查计划，依法经批准后组织实施，并发布海岛统计调查公报 | high |
| 9 | `external-audit-2c909fdd678bf17901678bf707d50569-a15-p0-root-38` | 15/p0 | corrected | duty | 国家 | investigation | 建立海岛管理信息系统，开展海岛自然资源调查评估，对海岛保护与利用等状况实施监视、监测 | high |
| 10 | `external-audit-2c909fdd678bf17901678bf707d50569-a16-p0-root-39` | 16/p0 | corrected | duty | 国务院和沿海地方各级人民政府 | general | 采取措施保护海岛的自然资源、自然景观以及历史、人文遗迹 | high |
| 11 | `external-audit-2c909fdd678bf17901678bf707d50569-a16-p1-root-40` | 16/p1 | corrected | prohibition | 未标明 | general | 改变自然保护区内海岛的海岸线 | high |
| 12 | `external-audit-2c909fdd678bf17901678bf707d50569-a16-p1-root-41` | 16/p1 | corrected | prohibition | 未标明 | general | 采挖、破坏珊瑚和珊瑚礁 | high |
| 13 | `external-audit-2c909fdd678bf17901678bf707d50569-a16-p1-root-42` | 16/p1 | corrected | prohibition | 未标明 | general | 砍伐海岛周边海域的红树林 | high |
| 14 | `external-audit-2c909fdd678bf17901678bf707d50569-a17-p0-root-43` | 17/p0 | corrected | duty | 国家 | general | 保护海岛植被，促进海岛淡水资源的涵养 | high |
| 15 | `external-audit-2c909fdd678bf17901678bf707d50569-a17-p0-root-44` | 17/p0 | corrected | duty | 国家 | general | 支持有居民海岛淡水储存、海水淡化和岛外淡水引入工程设施建设 | high |
| 16 | `external-audit-2c909fdd678bf17901678bf707d50569-a18-p0-root-45` | 18/p0 | corrected | duty | 国家 | general | 支持利用海岛开展科学研究活动 | high |
| 17 | `external-audit-2c909fdd678bf17901678bf707d50569-a18-p0-root-46` | 18/p0 | corrected | prohibition | 在海岛从事科学研究活动者 | general | 造成海岛及其周边海域生态系统破坏 | high |
| 18 | `external-audit-2c909fdd678bf17901678bf707d50569-a19-p0-root-47` | 19/p0 | corrected | duty | 国家 | general | 开展海岛物种登记，依法保护和管理海岛生物物种 | high |
| 19 | `external-audit-2c909fdd678bf17901678bf707d50569-a20-p0-root-48` | 20/p0 | corrected | duty | 国家 | general | 支持在海岛建立可再生能源开发利用、生态建设等实验基地 | high |
| 20 | `external-audit-2c909fdd678bf17901678bf707d50569-a21-p0-root-49` | 21/p0 | corrected | duty | 国家 | general | 安排海岛保护专项资金，用于海岛保护、生态修复和科学研究活动 | high |
| 21 | `external-audit-2c909fdd678bf17901678bf707d50569-a22-p0-root-50` | 22/p0 | corrected | prohibition | 未标明 | general | 破坏、危害设置在海岛的军事设施 | high |
| 22 | `external-audit-2c909fdd678bf17901678bf707d50569-a22-p1-root-51` | 22/p1 | corrected | prohibition | 未标明 | general | 损毁或者擅自移动依法设置在海岛的助航导航、测量、气象观测、海洋监测和地震监测等公益设施，妨碍其正常使用 | high |
| 23 | `external-audit-2c909fdd678bf17901678bf707d50569-a23-p0-root-52` | 23/p0 | confirmed_correct | duty | 未标明 | general | 遵守有关城乡规划、环境保护、土地管理、海域使用管理、水资源和森林保护等法律、法规的规定保护海岛及其周边海域生态系统 | high |
| 24 | `external-audit-2c909fdd678bf17901678bf707d50569-a24-p0-root-53` | 24/p0 | confirmed_correct | duty | 未标明 | investigation | 对海岛土地资源、水资源及能源状况进行调查评估依法进行环境影响评价 | high |
| 25 | `external-audit-2c909fdd678bf17901678bf707d50569-a24-p0-root-54` | 24/p0 | corrected | prohibition | 未标明 | general | 超出海岛的环境容量 | high |
| 26 | `external-audit-2c909fdd678bf17901678bf707d50569-a24-p0-root-55` | 24/p0 | corrected | duty | 未标明 | general | 符合海岛主要污染物排放、建设用地和用水总量控制指标的要求 | high |
| 27 | `external-audit-2c909fdd678bf17901678bf707d50569-a24-p1-root-56` | 24/p1 | corrected | duty | 未标明 | general | 优先采用风能、海洋能、太阳能等可再生能源和雨水集蓄、海水淡化、污水再生利用等技术 | high |
| 28 | `external-audit-2c909fdd678bf17901678bf707d50569-a24-p2-root-57` | 24/p2 | corrected | duty | 未标明 | general | 划定禁止开发、限制开发区域，并采取措施保护海岛生物栖息地，防止海岛植被退化和生物多样性降低 | high |
| 29 | `external-audit-2c909fdd678bf17901678bf707d50569-a24-p2-root-58` | 24/p2 | rejected | — | — | — | 拒绝/合并 | high |
| 30 | `external-audit-2c909fdd678bf17901678bf707d50569-a25-p0-root-59` | 25/p0 | confirmed_correct | duty | 未标明 | general | 坚持先规划后建设、生态保护设施优先建设或者与工程项目同步建设的原则 | high |
| 31 | `external-audit-2c909fdd678bf17901678bf707d50569-a25-p1-root-60` | 25/p1 | corrected | duty | 造成生态破坏的单位、个人 | general | 负责修复生态破坏 | high |
| 32 | `external-audit-2c909fdd678bf17901678bf707d50569-a25-p1-root-61` | 25/p1 | corrected | procedure | 县级以上人民政府；造成生态破坏的单位、个人 | execution | 责令停止建设；可以指定有关部门组织修复；由造成生态破坏的单位、个人承担修复费用 | medium |
| 33 | `external-audit-2c909fdd678bf17901678bf707d50569-a26-p0-root-62` | 26/p0 | corrected | other | 未标明 | general | 严格限制在有居民海岛沙滩建造建筑物或者设施 | high |
| 34 | `external-audit-2c909fdd678bf17901678bf707d50569-a26-p0-root-63` | 26/p0 | confirmed_correct | duty | 未标明 | execution | 依照有关城乡规划、土地管理、环境保护等法律、法规的规定执行 | high |
| 35 | `external-audit-2c909fdd678bf17901678bf707d50569-a26-p0-root-64` | 26/p0 | corrected | duty | 未标明 | execution | 依法拆除 | high |
| 36 | `external-audit-2c909fdd678bf17901678bf707d50569-a26-p1-root-65` | 26/p1 | corrected | other | 未标明 | general | 严格限制在有居民海岛沙滩采挖海砂 | high |
| 37 | `external-audit-2c909fdd678bf17901678bf707d50569-a26-p1-root-66` | 26/p1 | confirmed_correct | duty | 未标明 | execution | 依照有关海域使用管理、矿产资源的法律、法规的规定执行 | high |
| 38 | `external-audit-2c909fdd678bf17901678bf707d50569-a27-p0-root-67` | 27/p0 | corrected | other | 未标明 | general | 严格限制填海、围海等改变有居民海岛海岸线的行为，严格限制填海连岛工程建设 | high |
| 39 | `external-audit-2c909fdd678bf17901678bf707d50569-a27-p0-root-68` | 27/p0 | corrected | duty | 项目申请人 | decision | 提交项目论证报告、经批准的环境影响评价报告等申请文件，依照《中华人民共和国海域使用管理法》的规定报经批准 | high |
| 40 | `external-audit-2c909fdd678bf17901678bf707d50569-a27-p1-root-69` | 27/p1 | corrected | duty | 海岛所在省、自治区、直辖市人民政府海洋主管部门 | execution | 制定生态修复方案，报本级人民政府批准后组织实施 | high |
| 41 | `external-audit-2c909fdd678bf17901678bf707d50569-a28-p0-root-70` | 28/p0 | confirmed_correct | duty | 未标明 | general | 维持现状 | high |
| 42 | `external-audit-2c909fdd678bf17901678bf707d50569-a28-p0-root-71` | 28/p0 | confirmed_correct | prohibition | 未标明 | general | 采石、挖海砂、采伐林木以及进行生产、建设、旅游等活动 | high |
| 43 | `external-audit-2c909fdd678bf17901678bf707d50569-a29-p0-root-72` | 29/p0 | corrected | other | 未标明 | general | 严格限制在无居民海岛采集生物和非生物样本 | high |
| 44 | `external-audit-2c909fdd678bf17901678bf707d50569-a29-p0-root-73` | 29/p0 | corrected | duty | 因教学、科学研究确需采集的单位或者个人 | decision | 报经海岛所在县级以上地方人民政府海洋主管部门批准 | high |
| 45 | `external-audit-2c909fdd678bf17901678bf707d50569-a30-p0-root-74` | 30/p0 | confirmed_correct | duty | 未标明 | general | 遵守可利用无居民海岛保护和利用规划采取严格的生态保护措施避免造成海岛及其周边海域生态系统破坏 | high |
| 46 | `external-audit-2c909fdd678bf17901678bf707d50569-a30-p1-root-75` | 30/p1 | corrected | procedure | 开发利用申请人；省、自治区、直辖市人民政府海洋主管部门；省、自治区、直辖市人民政府 | decision | 向省、自治区、直辖市人民政府海洋主管部门提出申请并提交项目论证报告、开发利用具体方案等申请文件；由海洋主管部门组织有关部门和专家审查，提出审查意见，报省、自治区、直辖市人民政府审批 | medium |
| 47 | `external-audit-2c909fdd678bf17901678bf707d50569-a30-p2-root-76` | 30/p2 | corrected | procedure | 国务院 | decision | 审批涉及特殊用途海岛、填海连岛以及其他严重改变海岛自然地形、地貌的无居民海岛开发利用 | high |
| 48 | `external-audit-2c909fdd678bf17901678bf707d50569-a30-p3-root-77` | 30/p3 | corrected | duty | 国务院 | general | 规定无居民海岛开发利用审查批准的具体办法 | high |
| 49 | `external-audit-2c909fdd678bf17901678bf707d50569-a31-p0-root-78` | 31/p0 | corrected | duty | 经批准开发利用无居民海岛的单位或者个人 | execution | 依法缴纳使用金 | high |
| 50 | `external-audit-2c909fdd678bf17901678bf707d50569-a31-p0-root-79` | 31/p0 | corrected | effect | 因国防、公务、教学、防灾减灾、非经营性公用基础设施建设和基础测绘、气象观测等公益事业使用无居民海岛的单位或者个人 | execution | 免缴无居民海岛使用金 | high |
| 51 | `external-audit-2c909fdd678bf17901678bf707d50569-a31-p1-root-80` | 31/p1 | corrected | procedure | 国务院财政部门会同国务院海洋主管部门 | execution | 规定无居民海岛使用金征收使用管理办法 | high |
| 52 | `external-audit-2c909fdd678bf17901678bf707d50569-a32-p0-root-81` | 32/p0 | corrected | duty | 经批准在可利用无居民海岛建造建筑物或者设施的单位或者个人 | general | 按照可利用无居民海岛保护和利用规划限制建筑物、设施的建设总量、高度以及与海岸线的距离，使其与周围植被和景观相协调 | high |
| 53 | `external-audit-2c909fdd678bf17901678bf707d50569-a33-p0-root-82` | 33/p0 | corrected | duty | 无居民海岛利用者 | general | 按照规定进行处理和排放 | high |
| 54 | `external-audit-2c909fdd678bf17901678bf707d50569-a33-p1-root-83` | 33/p1 | corrected | duty | 无居民海岛利用者 | general | 按照规定进行无害化处理、处置 | high |
| 55 | `external-audit-2c909fdd678bf17901678bf707d50569-a33-p1-root-84` | 33/p1 | corrected | prohibition | 无居民海岛利用者 | general | 在无居民海岛弃置固体废物或者向其周边海域倾倒 | high |
| 56 | `external-audit-2c909fdd678bf17901678bf707d50569-a34-p0-root-85` | 34/p0 | corrected | prohibition | 临时性利用无居民海岛的单位或者个人 | general | 在所利用的海岛建造永久性建筑物或者设施 | high |
| 57 | `external-audit-2c909fdd678bf17901678bf707d50569-a35-p0-root-86` | 35/p0 | corrected | prohibition | 未标明 | general | 建造居民定居场所 | high |
| 58 | `external-audit-2c909fdd678bf17901678bf707d50569-a35-p0-root-87` | 35/p0 | corrected | prohibition | 未标明 | general | 从事生产性养殖活动 | high |
| 59 | `external-audit-2c909fdd678bf17901678bf707d50569-a35-p0-root-88` | 35/p0 | corrected | duty | 未标明 | general | 在编制可利用无居民海岛保护和利用规划中确定相应的污染防治措施 | high |
| 60 | `external-audit-2c909fdd678bf17901678bf707d50569-a36-p0-root-89` | 36/p0 | corrected | duty | 国家 | general | 对领海基点所在海岛、国防用途海岛、海洋自然保护区内的海岛等具有特殊用途或者特殊保护价值的海岛实行特别保护 | high |
| 61 | `external-audit-2c909fdd678bf17901678bf707d50569-a37-p0-root-90` | 37/p0 | corrected | procedure | 海岛所在省、自治区、直辖市人民政府 | decision | 划定保护范围，报国务院海洋主管部门备案 | high |
| 62 | `external-audit-2c909fdd678bf17901678bf707d50569-a37-p0-root-91` | 37/p0 | corrected | duty | 未标明 | general | 设置明显标志 | high |
| 63 | `external-audit-2c909fdd678bf17901678bf707d50569-a37-p1-root-92` | 37/p1 | corrected | prohibition | 未标明 | general | 在领海基点保护范围内进行工程建设以及其他可能改变该区域地形、地貌的活动 | high |
| 64 | `external-audit-2c909fdd678bf17901678bf707d50569-a37-p1-root-93` | 37/p1 | corrected | duty | 工程建设单位 | decision | 经过科学论证，报国务院海洋主管部门同意后依法办理审批手续 | medium |
| 65 | `external-audit-2c909fdd678bf17901678bf707d50569-a37-p2-root-94` | 37/p2 | corrected | prohibition | 未标明 | general | 损毁或者擅自移动领海基点标志 | high |
| 66 | `external-audit-2c909fdd678bf17901678bf707d50569-a37-p3-root-95` | 37/p3 | corrected | duty | 县级以上人民政府海洋主管部门 | investigation | 按照国家规定，对领海基点所在海岛及其周边海域生态系统实施监视、监测 | high |
| 67 | `external-audit-2c909fdd678bf17901678bf707d50569-a37-p4-root-96` | 37/p4 | corrected | duty | 任何单位和个人 | general | 保护海岛领海基点 | high |
| 68 | `external-audit-2c909fdd678bf17901678bf707d50569-a37-p4-root-97` | 37/p4 | corrected | duty | 任何单位和个人 | general | 及时向当地人民政府或者海洋主管部门报告 | high |
| 69 | `external-audit-2c909fdd678bf17901678bf707d50569-a38-p0-root-98` | 38/p0 | confirmed_correct | prohibition | 未标明 | general | 破坏国防用途无居民海岛的自然地形、地貌和有居民海岛国防用途区域及其周边的地形、地貌 | high |
| 70 | `external-audit-2c909fdd678bf17901678bf707d50569-a38-p1-root-99` | 38/p1 | corrected | prohibition | 未标明 | general | 将国防用途无居民海岛用于与国防无关的目的 | high |
| 71 | `external-audit-2c909fdd678bf17901678bf707d50569-a38-p1-root-100` | 38/p1 | corrected | duty | 未标明 | general | 将海岛及其有关生态保护的资料等一并移交该海岛所在省、自治区、直辖市人民政府 | high |
| 72 | `external-audit-2c909fdd678bf17901678bf707d50569-a39-p0-root-101` | 39/p0 | corrected | procedure | 国务院、国务院有关部门和沿海省、自治区、直辖市人民政府 | decision | 依法批准设立海洋自然保护区或者海洋特别保护区 | high |
| 73 | `external-audit-2c909fdd678bf17901678bf707d50569-a40-p0-root-102` | 40/p0 | corrected | duty | 县级以上人民政府有关部门 | investigation | 依法对有居民海岛保护和开发、建设进行监督检查 | high |
| 74 | `external-audit-2c909fdd678bf17901678bf707d50569-a41-p0-root-103` | 41/p0 | corrected | duty | 海洋主管部门 | investigation | 依法对无居民海岛保护和合理利用情况进行监督检查 | high |
| 75 | `external-audit-2c909fdd678bf17901678bf707d50569-a41-p1-root-104` | 41/p1 | corrected | duty | 海洋主管部门及其海监机构 | investigation | 依法对海岛周边海域生态系统保护情况进行监督检查 | high |
| 76 | `external-audit-2c909fdd678bf17901678bf707d50569-a42-p0-root-105` | 42/p0 | corrected | right | 海洋主管部门 | investigation | 要求被检查单位和个人就海岛利用的有关问题作出说明，提供海岛利用的有关文件和资料 | high |
| 77 | `external-audit-2c909fdd678bf17901678bf707d50569-a42-p0-root-106` | 42/p0 | corrected | right | 海洋主管部门 | investigation | 进入被检查单位和个人所利用的海岛实施现场检查 | high |
| 78 | `external-audit-2c909fdd678bf17901678bf707d50569-a42-p1-root-107` | 42/p1 | confirmed_correct | duty | 人员 | investigation | 出示有效的执法证件 | high |
| 79 | `external-audit-2c909fdd678bf17901678bf707d50569-a42-p1-root-108` | 42/p1 | corrected | duty | 有关单位和个人 | investigation | 予以配合，如实反映情况，提供有关文件和资料等 | high |
| 80 | `external-audit-2c909fdd678bf17901678bf707d50569-a42-p1-root-109` | 42/p1 | corrected | prohibition | 有关单位和个人 | investigation | 拒绝或者阻碍检查工作 | high |
| 81 | `external-audit-2c909fdd678bf17901678bf707d50569-a43-p0-root-110` | 43/p0 | confirmed_correct | duty | 人员 | investigation | 忠于职守、秉公执法、清正廉洁、文明服务并依法接受监督 | high |
| 82 | `external-audit-2c909fdd678bf17901678bf707d50569-a43-p0-root-111` | 43/p0 | corrected | duty | 检查人员 | investigation | 向其任免机关或者监察机关提出处分建议 | high |
| 83 | `external-audit-2c909fdd678bf17901678bf707d50569-a44-p0-root-112` | 44/p0 | corrected | liability | 海洋主管部门或者其他对海岛保护负有监督管理职责的部门；直接负责的主管人员和其他直接责任人员 | execution | 发现违法行为或者接到举报后不依法查处，或者有其他未依照本法规定履行职责的行为 | high |
| 84 | `external-audit-2c909fdd678bf17901678bf707d50569-a45-p0-root-113` | 45/p0 | corrected | penalty | 违反本法规定的行为人 | execution | 改变自然保护区内海岛的海岸线、填海围海改变海岛海岸线或者进行填海连岛 | high |
| 85 | `external-audit-2c909fdd678bf17901678bf707d50569-a46-p0-root-114` | 46/p0 | corrected | penalty | 违反本法规定的行为人 | execution | 采挖、破坏珊瑚、珊瑚礁或者砍伐海岛周边海域红树林 | high |
| 86 | `external-audit-2c909fdd678bf17901678bf707d50569-a47-p0-root-115` | 47/p0 | corrected | penalty | 违反本法规定的行为人 | execution | 在无居民海岛采石、挖海砂、采伐林木或者采集生物、非生物样本 | high |
| 87 | `external-audit-2c909fdd678bf17901678bf707d50569-a47-p1-root-116` | 47/p1 | corrected | penalty | 违反本法规定的行为人 | execution | 在无居民海岛进行生产、建设活动或者组织开展旅游活动 | high |
| 88 | `external-audit-2c909fdd678bf17901678bf707d50569-a48-p0-root-117` | 48/p0 | corrected | penalty | 违反本法规定的行为人 | execution | 严重改变无居民海岛自然地形、地貌 | high |
| 89 | `external-audit-2c909fdd678bf17901678bf707d50569-a49-p0-root-118` | 49/p0 | corrected | penalty | 在海岛及其周边海域违法排放污染物的行为人 | execution | 在海岛及其周边海域违法排放污染物 | high |
| 90 | `external-audit-2c909fdd678bf17901678bf707d50569-a50-p0-root-119` | 50/p0 | corrected | penalty | 违反本法规定的行为人 | execution | 在领海基点保护范围内进行工程建设或者其他可能改变该区域地形、地貌活动；在临时性利用的无居民海岛建造永久性建筑物或者设施；在依法确定为开展旅游活动的可利用无居民海岛建造居民定居场所 | high |
| 91 | `external-audit-2c909fdd678bf17901678bf707d50569-a51-p0-root-120` | 51/p0 | corrected | penalty | 损毁或者擅自移动领海基点标志的行为人 | execution | 损毁或者擅自移动领海基点标志 | high |
| 92 | `external-audit-2c909fdd678bf17901678bf707d50569-a52-p0-root-121` | 52/p0 | corrected | penalty | 违反本法规定的行为人 | execution | 破坏、危害设置在海岛的军事设施，或者损毁、擅自移动设置在海岛的助航导航、测量、气象观测、海洋监测和地震监测等公益设施 | high |
| 93 | `external-audit-2c909fdd678bf17901678bf707d50569-a53-p0-root-122` | 53/p0 | corrected | effect | 违法作出的批准文件 | execution | 无效 | high |
| 94 | `external-audit-2c909fdd678bf17901678bf707d50569-a53-p0-root-123` | 53/p0 | corrected | liability | 直接负责的主管人员和其他直接责任人员 | execution | 依法给予处分 | high |
| 95 | `external-audit-2c909fdd678bf17901678bf707d50569-a54-p0-root-124` | 54/p0 | corrected | penalty | 违反本法规定的行为人 | execution | 拒绝海洋主管部门监督检查、在接受监督检查时弄虚作假或者不提供有关文件和资料 | high |
| 96 | `external-audit-2c909fdd678bf17901678bf707d50569-a55-p0-root-125` | 55/p0 | corrected | liability | 违反本法规定并构成犯罪的行为人 | execution | 依法追究刑事责任 | high |
| 97 | `external-audit-2c909fdd678bf17901678bf707d50569-a55-p1-root-126` | 55/p1 | corrected | liability | 造成海岛及其周边海域生态系统破坏的单位或者个人 | execution | 依法承担民事责任 | high |
| 98 | `external-audit-2c909fdd678bf17901678bf707d50569-a56-p0-root-127` | 56/p0 | corrected | other | 未标明 | general | 比照本法有关规定执行 | high |
| 99 | `external-audit-2c909fdd678bf17901678bf707d50569-a57-p0-root-128` | 57/p0 | rejected | — | — | — | 拒绝/合并 | high |
| 100 | `external-audit-2c909fdd678bf17901678bf707d50569-a57-p1-一-129` | 57/p1/一 | corrected | definition | 未标明 | general | 海岛及其周边海域生态系统是指由维持海岛存在的岛体、海岸线、沙滩、植被、淡水和周边海域等生物群落和非生物环境组成的有机复合体 | high |

## 八、完整性与非修改声明

- JSONL共 **100行**，norm_id与输入100个一一对应、顺序一致且唯一；87条 corrected 均含完整 corrected_template 与 corrected_applicability，2条 rejected 的修正对象均为 null。
- 程序校验：100/100引文与normalized及inventory一致；所有 corrected 的 scope 均存在于当前inventory；继承id均存在且无自引用；所有保留实例table均为空。
- 本轮仅写入 [norm-c161.jsonl](<reviews/round2/norm-review/results/norm-c161.jsonl>) 与本报告 [norm-c161.md](<reviews/round2/norm-review/results/norm-c161.md>)，未修改 inventory、黄金集、normalized、源码或 Lean 文件。
