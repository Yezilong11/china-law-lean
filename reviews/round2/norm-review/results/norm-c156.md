# norm-c156 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c156.jsonl](<reviews/round2/norm-review/slices-compact/norm-c156.jsonl>) 全部 **100** 个实例，编号尾号46—145，覆盖《中华人民共和国澳门特别行政区基本法》第22—55条。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5d0280195.json](<data/normalized/external-audit-2c909fdd678bf17901678bf5d0280195.json>) 第22—55条（L274—682）。100/100原引文均为对应条文连续原文，且与 inventory span、quote_sha256 一致；本轮 `corrected_quote` 均为 null。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、文档数107、规范总数 **26,878**；本文件库存规范 422 条。100/100 `norm_id` 唯一匹配，compact 的 template、span、applicability（条件对象/字符串仅表示形式不同）、inherited_from、table 与 inventory 一致。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、权限不得误作义务、例外不得自指、枚举项直接继承主干”的口径。skipped-fragments 所列本文件92个碎片位于附件/表格（代表为第144/145条），本片100条均为 `region=main`、`table={}`，不存在被隔离碎片恢复问题。
- 官方法源：国家法律法规数据库 [《中华人民共和国澳门特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5d0280195>)，URL 取自 normalized 元数据。
- 本片核心问题：把“法律/国家/政府/人员”等规范依据或对象误作主体；动作保留条号、项号或整句自指；权利、义务、权限、权力、定义和效果模态混淆；条件跨句污染或“下列”占位；枚举项缺主干继承、相邻项错误串联、自引用；但书例外和任职/届期期间遗漏。

## 二、裁决与字段统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 100 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **89**、medium **11**、low **0**。100条 corrected 均给出完整 corrected_template/applicability；无 rejected、无 needs_legal_review。

本片没有 `confirmed_correct`：每个保留实例至少在 modality、actor_role、action_key、stage、conditions、exceptions、time_scope、priority、consequence 或 inherited_from 中有一项实质问题；**并非引文错误**。

修正后模态分布：duty=16、permission=7、definition=12、right=28、prohibition=10、effect=1、procedure=3、applicability=2、power=21。

修正后阶段分布：general=68、review=4、investigation=1、execution=27。

| 字段 | 修正实例数 | 主要问题 |
|---|---:|---|
| modality | 82 | other/procedure 等未精确表达权利、义务、权限、权力、定义、效果或适用指引 |
| actor_role | 92 | 法律、国家、政府、人员、个人等错绑；权利主体或义务主体遗漏 |
| action_key | 90 | 条号/项号污染、整句自指、关系残片、条件混入动作 |
| stage | 10 | 一般阶段与审判/调查/执行/任职程序混用 |
| conditions | 93 | 整句自指、“下列”占位、跨句污染、要件截断 |
| exceptions | 4 | 除书/但书未进入例外 |
| time_scope | 19 | 漏任职期、届期、程序期限或把年龄要件误当时期 |
| inherited_from | 43 | 枚举项缺继承、相邻项串联、自引用、无效继承 |
| priority | 4 | 例外关系未标识 |
| consequence | 1 | 继续有效效果未单列 |
| quote | 0 | 原引文均准确，无修改 |
| table | 0 | 本片无表格，均保持 {} |

## 三、关键法律裁决

1. **第22—23条中央关系与立法义务**：入境批准义务和定居人数确定程序分别补足主体；“可”是许可。第23条是澳门特别行政区“自行立法禁止”的义务，三类行为是禁止立法的内容，不是直接以外国组织、澳门组织或“未标明”为主体的禁止规范。
2. **第24条居民身份定义**：居民、永久性居民六项、非永久性居民均按 definition 处理；六项直接继承永久性居民定义主干，连续居住“七年以上”进入 time_scope，第（六）项分解第（五）项居民、出生事实和未满十八周岁三项要件。
3. **第25—44条权利与禁止**：平等、选举、自由、人格尊严、住宅、通讯、迁徙、信仰、职业、司法救济、文化、婚姻家庭、社会福利等以 right 表达；逮捕、搜查、酷刑、侮辱诽谤、侵入住宅、侵犯通讯等以 prohibition 表达。第29条罪刑法定、第32条通讯检查、第33条离境、第40条权利限制的但书均进入 exceptions。
4. **第40—44条公约实施与义务**：公约规定继续有效通过澳门法律实施，以 effect 表达并单列 consequence；第40条第二款两项禁止分别成例；第43条非澳门居民权利、第44条守法义务分别保留。
5. **第45—49条行政长官地位与资格**：首长/代表地位为 definition，负责义务为 duty，任职资格为 definition；“不得具有外国居留权”“不得从事私人赢利活动”为独立 prohibition，清除 root-105 自引用和相邻禁止的串联继承；财产申报为就任时 duty。
6. **第50条职权清单**：主干和十八项均为行政长官 power，阶段 execution；所有项直接继承 root-108。未标项号的预算案/备案续段继承主干；第（六）项建议免职的“上述官员”具体化为五类主要官员；第（九）至（十一）项法定程序进入条件。
7. **第51—54条立法关系与辞职**：第51条发回重议为 permission，再次通过后三十日内处理为 duty；第52条解散立法会主干及两项情形均为 permission，两项直接继承主干；第54条辞职主干及三项情形均为 duty，三项直接继承主干，不在情形之间串联。
8. **第55条职务代理**：短期不能履职由各司司长按排列顺序代理；出缺后一百二十日内产生新行政长官；出缺期间代理依第一款并报中央批准；代理行政长官遵守第49条。各句主体、条件、期间和继承分别恢复。

## 四、拆分、合并与拒绝决定

- **拒绝0条**：没有纯重复残片、结构噪声或不可规范的片段；定义主干和枚举项均有独立规范价值。
- **合并且删除0条**：不同模态、主体、动作或条件的实例均保留；同 span 的第23条三类立法禁止、第40条第二款两项禁止、第49条两项禁止、第50条各项职权不得合并。
- **枚举/清单直接继承**：第24条六项→root-52；第50条各项→root-108；第52条两项→root-131；第54条三项→root-137。取消第54条 root-139→root-138、root-140→root-139 的相邻串联。
- **单实例内保留的复合规则**：root-46（入境批准+定居人数确定）、root-70（尽早审判+无罪推定）、root-92（公约继续有效+实施）、root-96（利益保护+习俗尊重）、root-102（本地产生+中央任命）、root-112（预算签署+备案）、root-120（提名报任+建议免职）、root-134（征询意见+说明理由）、root-144（代理+报批）均在现有100个 norm_id 内保留完整内容，并在 evidence 中建议工程侧后续拆分子动作。
- **quote不窄化**：同一 source span 支持多个分句实例时保留完整原文引文；动作键与条件已分句，未用改写文本替换 quote。

## 五、需工程修复清单

1. **主体词典与上下文补足**：增加澳门特别行政区、中央人民政府主管部门、各司司长、代理行政长官、有效旅行证件持有人、第（一）至（六）项所列永久性居民等角色；第55条省略主体按同条上下文补足。
2. **动作清洗**：去条号、项号、整句自指和“下列”占位；拆分“除……外”“并由”“并报”“建议……”等连接结构；禁止把“根据/依照/与……抵触”等关系词单独当作动作。
3. **模态词典**：权利=right，义务=duty，裁量许可=permission，法定职权=power，身份/范围=definition，法律效果=effect，程序=procedure，附件/法律指引=applicability，禁止=prohibition。
4. **条件与继承**：清理第28条拘留/监禁条件向后两款污染；第52、54条枚举项直接继承主干；清除第49条自引用；第50条所有职权项补主干继承。
5. **期间与例外**：第24条连续七年、第46条连续二十年、第48条五年、第49条任职期、第51条九十日/三十日、第54条三十日、第55条一百二十日均保留；第29、32、33、40条但书进入 exceptions。
6. **附件适用指引**：root-103、root-142 使用 applicability；若现有枚举不支持，应映射为 procedure/reference，而不能退回 other 或以“法律”为主体。

## 六、置信度与法律复核

- 本轮 **无 needs_legal_review**：100条均可依现行基本法文本确定规范含义。
- medium 的11条为省略主体或复合规则的表示口径：root-46、59、70、92、96、102、112、120、134、142、143；均已给出可执行修正，不构成实体法疑义。
- 原引文100/100准确，corrected_quote 均为 null；table 100/100保持 `{}`。

## 七、逐条覆盖索引

完整 corrected_template、corrected_applicability、继承与证据见 [norm-c156.jsonl](<reviews/round2/norm-review/results/norm-c156.jsonl>)。

| # | norm_id | 条 | verdict | modality | actor_role | action_key | confidence | 核心理由 |
|---:|---|---:|---|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf5d0280195-a22-p3-root-46` | 22 | corrected | duty | 各省、自治区、直辖市的人；中央人民政府主管部门 | 办理进入澳门特别行政区的批准手续；中央人民政府主管部门征求澳门特别行政区政府意见后确定进入澳门特别行政区定居的人数 | medium | 同句包含入境批准手续义务与定居人数确定程序，原动作粘连且条件截断；本行保留复合规则，主体分别补足，工程侧可再拆为两条。 |
| 2 | `external-audit-2c909fdd678bf17901678bf5d0280195-a22-p4-root-47` | 22 | corrected | permission | 澳门特别行政区 | 在北京设立办事机构 | high | “可”构成许可；原 actor=机构、动作整句自指且条件重复全句均不准确，应明确澳门特别行政区为许可主体并删除自指条件。 |
| 3 | `external-audit-2c909fdd678bf17901678bf5d0280195-a23-p0-root-48` | 23 | corrected | duty | 澳门特别行政区 | 自行立法禁止叛国、分裂国家、煽动叛乱、颠覆中央人民政府及窃取国家机密的行为 | high | 本条是澳门特别行政区自行立法的义务，所列行为是立法禁止的对象，不是以“未标明”为主体的直接禁止；模态与主体均须修正。 |
| 4 | `external-audit-2c909fdd678bf17901678bf5d0280195-a23-p0-root-49` | 23 | corrected | duty | 澳门特别行政区 | 自行立法禁止外国的政治性组织或团体在澳门特别行政区进行政治活动 | high | 外国政治性组织或团体是禁止立法规制的对象，不是义务主体；本条义务主体为澳门特别行政区，动作应保留“自行立法禁止”。 |
| 5 | `external-audit-2c909fdd678bf17901678bf5d0280195-a23-p0-root-50` | 23 | corrected | duty | 澳门特别行政区 | 自行立法禁止澳门特别行政区的政治性组织或团体与外国的政治性组织或团体建立联系 | high | 联系行为是立法禁止的内容，义务主体仍是澳门特别行政区；原 actor=组织 把规制对象误作主体。 |
| 6 | `external-audit-2c909fdd678bf17901678bf5d0280195-a24-p0-root-51` | 24 | corrected | definition | 未标明 | 澳门居民包括永久性居民和非永久性居民 | high | 这是居民概念的范围定义；删除条号污染，定义全文留在动作字段，不重复充当适用条件。 |
| 7 | `external-audit-2c909fdd678bf17901678bf5d0280195-a24-p1-root-52` | 24 | corrected | definition | 未标明 | 界定澳门特别行政区永久性居民的范围 | high | 本句是永久性居民定义主干，不是 other；以六项人员范围替代“下列”缺失，并保留对居民定义主干的继承。 |
| 8 | `external-audit-2c909fdd678bf17901678bf5d0280195-a24-p2-一-53` | 24 | corrected | definition | 未标明 | 认定为澳门特别行政区永久性居民 | high | 第（一）项是永久性居民定义分支；去项号、以定义模态表达，并直接继承永久性居民定义主干。 |
| 9 | `external-audit-2c909fdd678bf17901678bf5d0280195-a24-p3-二-54` | 24 | corrected | definition | 未标明 | 认定为澳门特别行政区永久性居民 | high | 第（二）项包含通常居住七年和子女两类要件；去项号并继承定义主干，七年是居住期限而非程序时限。 |
| 10 | `external-audit-2c909fdd678bf17901678bf5d0280195-a24-p4-三-55` | 24 | corrected | definition | 未标明 | 认定为澳门特别行政区永久性居民 | high | 第（三）项是永久性居民定义分支；葡萄牙人是定义对象，不是义务主体，去项号并继承主干。 |
| 11 | `external-audit-2c909fdd678bf17901678bf5d0280195-a24-p5-四-56` | 24 | corrected | definition | 未标明 | 认定为澳门特别行政区永久性居民 | high | 第（四）项保留连续居住七年以上和永久居住地两项要件，去项号并直接继承定义主干。 |
| 12 | `external-audit-2c909fdd678bf17901678bf5d0280195-a24-p6-五-57` | 24 | corrected | definition | 未标明 | 认定为澳门特别行政区永久性居民 | high | 第（五）项是“其他人”的永久性居民定义分支；去项号并继承主干，保留七年居住期限。 |
| 13 | `external-audit-2c909fdd678bf17901678bf5d0280195-a24-p7-六-58` | 24 | corrected | definition | 未标明 | 认定为澳门特别行政区永久性居民 | high | 第（六）项以第（五）项居民、出生事实和未成年三项要件定义子女身份；去项号并直接继承定义主干。 |
| 14 | `external-audit-2c909fdd678bf17901678bf5d0280195-a24-p8-root-59` | 24 | corrected | right | 第（一）至（六）项所列永久性居民 | 在澳门特别行政区享有居留权并有资格领取澳门特别行政区永久性居民身份证 | medium | “以上居民”指第（一）至（六）项永久性居民；本句是居留权和领证资格的权利/效果，不是整句自指条件，依赖定义主干。 |
| 15 | `external-audit-2c909fdd678bf17901678bf5d0280195-a24-p9-root-60` | 24 | corrected | definition | 未标明 | 澳门特别行政区非永久性居民是指有资格依照澳门特别行政区法律领取澳门居民身份证但没有居留权的人 | high | 本句是非永久性居民定义，不是程序；删除整句自指条件，分解领证资格与无居留权两项要件。 |
| 16 | `external-audit-2c909fdd678bf17901678bf5d0280195-a25-p0-root-61` | 25 | corrected | right | 澳门居民 | 在法律面前一律平等，不因国籍、血统、种族、性别、语言、宗教、政治或思想信仰、文化程度、经济状况或社会条件受到歧视 | high | 平等和非歧视是居民权利；原 actor=法律 错把规范依据作主体，动作去条号并不再重复全句条件。 |
| 17 | `external-audit-2c909fdd678bf17901678bf5d0280195-a26-p0-root-62` | 26 | corrected | right | 澳门特别行政区永久性居民 | 依法享有选举权和被选举权 | high | 选举权和被选举权主体是永久性居民；原 actor=未标明 遗漏权利主体，模态 other 应改为 right。 |
| 18 | `external-audit-2c909fdd678bf17901678bf5d0280195-a27-p0-root-63` | 27 | corrected | right | 澳门居民 | 享有言论、新闻、出版的自由，结社、集会、游行、示威的自由，组织和参加工会、罢工的权利和自由 | high | 本条列举居民自由与权利；原 actor=组织 把行为对象误作主体，去条号并删除整句自指条件。 |
| 19 | `external-audit-2c909fdd678bf17901678bf5d0280195-a28-p0-root-64` | 28 | corrected | right | 澳门居民 | 人身自由不受侵犯 | high | 人身自由不受侵犯是居民权利；原动作含条号、条件整句自指且主体未标明，均应修正。 |
| 20 | `external-audit-2c909fdd678bf17901678bf5d0280195-a28-p1-root-65` | 28 | corrected | right | 澳门居民 | 不受任意或非法的逮捕、拘留、监禁 | high | 本句继续保障人身自由；原 other/未标明 和整句自指条件不准确，且无需继承前句作为条件。 |
| 21 | `external-audit-2c909fdd678bf17901678bf5d0280195-a28-p1-root-66` | 28 | corrected | right | 澳门居民 | 向法院申请颁发人身保护令 | high | 人身保护令是居民司法救济权；条件只保留任意或非法拘留、监禁，主体补为澳门居民，删除对前句的无效继承。 |
| 22 | `external-audit-2c909fdd678bf17901678bf5d0280195-a28-p2-root-67` | 28 | corrected | prohibition | 未标明 | 非法搜查居民的身体、剥夺或者限制居民的人身自由 | high | 本句是独立禁止规范；原条件“对任意或非法的拘留、监禁，居民”属于上一句污染，且无需继承人身保护令实例。 |
| 23 | `external-audit-2c909fdd678bf17901678bf5d0280195-a28-p3-root-68` | 28 | corrected | prohibition | 未标明 | 对居民施行酷刑或予以非人道的对待 | high | 本句是独立禁止规范；清除上一句拘留/监禁条件污染，并取消对前一条禁止实例的串联继承。 |
| 24 | `external-audit-2c909fdd678bf17901678bf5d0280195-a29-p0-root-69` | 29 | corrected | right | 澳门居民 | 不受刑罚处罚 | high | 这是罪刑法定层面的居民权利；除书构成例外，原 procedure/法律 错把法律当主体，动作去条号并分离例外。 |
| 25 | `external-audit-2c909fdd678bf17901678bf5d0280195-a29-p1-root-70` | 29 | corrected | right | 澳门居民 | 享有尽早接受法院审判的权利，并在法院判罪之前被假定无罪 | medium | 本句含尽早审判和无罪推定两项关联权利；原 other/法律 错误，本行保留复合规则并分解两项时间条件，工程侧可再拆。 |
| 26 | `external-audit-2c909fdd678bf17901678bf5d0280195-a30-p0-root-71` | 30 | corrected | right | 澳门居民 | 人格尊严不受侵犯 | high | 人格尊严不受侵犯是居民权利；删除条号污染和整句自指条件，主体补为澳门居民。 |
| 27 | `external-audit-2c909fdd678bf17901678bf5d0280195-a30-p0-root-72` | 30 | corrected | prohibition | 未标明 | 用任何方法对居民进行侮辱、诽谤和诬告陷害 | high | 本句是独立禁止规范；原条件抄自人格尊严句，不是本禁止的适用条件，取消对前句的继承。 |
| 28 | `external-audit-2c909fdd678bf17901678bf5d0280195-a30-p1-root-73` | 30 | corrected | right | 澳门居民 | 享有个人的名誉权、私人生活和家庭生活的隐私权 | high | 本条是名誉权和隐私权；原 actor=个人 不如澳门居民准确，模态 other 应改为 right，并删除整句自指条件。 |
| 29 | `external-audit-2c909fdd678bf17901678bf5d0280195-a31-p0-root-74` | 31 | corrected | right | 澳门居民 | 住宅和其他房屋不受侵犯 | high | 住宅和其他房屋不受侵犯是居民权利；原动作含条号、条件自指且主体未标明，均须修正。 |
| 30 | `external-audit-2c909fdd678bf17901678bf5d0280195-a31-p0-root-75` | 31 | corrected | prohibition | 未标明 | 任意或非法搜查、侵入居民的住宅和其他房屋 | high | 本句是独立禁止规范；原条件“住宅不受侵犯”是原则句内容而非搜查禁止条件，取消对前句的继承。 |
| 31 | `external-audit-2c909fdd678bf17901678bf5d0280195-a32-p0-root-76` | 32 | corrected | right | 澳门居民 | 通讯自由和通讯秘密受法律保护 | high | 通讯自由和秘密受保护是居民权利；原 actor=法律 错把保护依据作主体，去条号并删除自指条件。 |
| 32 | `external-audit-2c909fdd678bf17901678bf5d0280195-a32-p0-root-77` | 32 | corrected | prohibition | 任何部门或个人 | 以任何理由侵犯居民的通讯自由和通讯秘密 | high | 除书是依法检查通讯的例外，不应混入条件；禁止主体为任何部门或个人，阶段为调查，原个人主体不完整。 |
| 33 | `external-audit-2c909fdd678bf17901678bf5d0280195-a33-p0-root-78` | 33 | corrected | right | 澳门居民 | 在澳门特别行政区境内迁徙的自由和移居其他国家和地区的自由 | high | 迁徙和移居自由主体是澳门居民；原 actor=国家 错误，去条号并删除整句自指条件。 |
| 34 | `external-audit-2c909fdd678bf17901678bf5d0280195-a33-p0-root-79` | 33 | corrected | right | 澳门居民 | 旅行和出入境的自由以及依照法律取得各种旅行证件的权利 | high | 本句是旅行、出入境和旅行证件权利；原 procedure/法律 错误，动作去粘连并保留两项权利内容。 |
| 35 | `external-audit-2c909fdd678bf17901678bf5d0280195-a33-p0-root-80` | 33 | corrected | permission | 有效旅行证件持有人 | 自由离开澳门特别行政区，无需特别批准 | high | “除非受到法律制止”是例外；主体为有效旅行证件持有人，模态为许可，原条件错抄上一句且例外缺失。 |
| 36 | `external-audit-2c909fdd678bf17901678bf5d0280195-a34-p0-root-81` | 34 | corrected | right | 澳门居民 | 有信仰的自由 | high | 信仰自由是居民权利；去条号、补主体并删除整句自指条件。 |
| 37 | `external-audit-2c909fdd678bf17901678bf5d0280195-a34-p1-root-82` | 34 | corrected | right | 澳门居民 | 有宗教信仰的自由，有公开传教和举行、参加宗教活动的自由 | high | 本款具体化信仰自由；主体应为澳门居民，模态 right，去粘连并保留对信仰自由主干的继承。 |
| 38 | `external-audit-2c909fdd678bf17901678bf5d0280195-a35-p0-root-83` | 35 | corrected | right | 澳门居民 | 有选择职业和工作的自由 | high | 选择职业和工作自由主体是澳门居民；原未标明主体和整句自指条件须修正。 |
| 39 | `external-audit-2c909fdd678bf17901678bf5d0280195-a36-p0-root-84` | 36 | corrected | right | 澳门居民 | 诉诸法律，向法院提起诉讼，得到律师的帮助以保护自己的合法权益，以及获得司法补救 | high | 本句是居民司法救济权；原 actor=未标明 遗漏主体，动作去条号式粘连并保留诉诸法律、律师帮助和司法补救。 |
| 40 | `external-audit-2c909fdd678bf17901678bf5d0280195-a36-p1-root-85` | 36 | corrected | right | 澳门居民 | 对行政部门和行政人员的行为向法院提起诉讼 | high | 本款是行政诉讼权利；主体补为澳门居民，保留对一般司法救济权的继承，动作不再以条件整句自指。 |
| 41 | `external-audit-2c909fdd678bf17901678bf5d0280195-a37-p0-root-86` | 37 | corrected | right | 澳门居民 | 有从事教育、学术研究、文学艺术创作和其他文化活动的自由 | high | 教育、研究和文化活动自由主体是澳门居民；原未标明主体、条号污染和自指条件均须修正。 |
| 42 | `external-audit-2c909fdd678bf17901678bf5d0280195-a38-p0-root-87` | 38 | corrected | right | 澳门居民 | 婚姻自由、成立家庭和自愿生育的权利受法律保护 | high | 本条是居民婚姻、家庭和生育权利；原 actor=法律 错把保护依据作主体，模态改 right 并去条号。 |
| 43 | `external-audit-2c909fdd678bf17901678bf5d0280195-a38-p1-root-88` | 38 | corrected | right | 妇女 | 合法权益受澳门特别行政区的保护 | high | 本句是妇女权益保障；以妇女为权利主体、澳门特别行政区为保护主体，原 actor=法律 不准确。 |
| 44 | `external-audit-2c909fdd678bf17901678bf5d0280195-a38-p2-root-89` | 38 | corrected | right | 未成年人、老年人和残疾人 | 受澳门特别行政区的关怀和保护 | high | 本句是三类群体的受关怀保护地位；原 actor=法律 错误，模态改 right 并删除整句自指条件。 |
| 45 | `external-audit-2c909fdd678bf17901678bf5d0280195-a39-p0-root-90` | 39 | corrected | right | 澳门居民 | 依法享受社会福利 | high | 社会福利是居民权利；原 actor=未标明 遗漏主体，去条号并删除自指条件。 |
| 46 | `external-audit-2c909fdd678bf17901678bf5d0280195-a39-p0-root-91` | 39 | corrected | right | 劳工 | 福利待遇和退休保障受法律保护 | high | 劳工福利和退休保障是受法律保护的权利；原 actor=法律 错把依据作主体，模态改 right。 |
| 47 | `external-audit-2c909fdd678bf17901678bf5d0280195-a40-p0-root-92` | 40 | corrected | effect | 澳门特别行政区 | 通过澳门特别行政区的法律实施有关公约适用于澳门的规定 | medium | 本句包含公约规定继续有效和通过澳门法律实施两个层面；以效果规范表达，继续有效单列 consequence，原 procedure/公民 错误。 |
| 48 | `external-audit-2c909fdd678bf17901678bf5d0280195-a40-p1-root-93` | 40 | corrected | prohibition | 澳门特别行政区 | 限制澳门居民享有的权利和自由 | high | “除依法规定外”是限制权利的法定例外；原动作“限制此种限制”不通，主体不是公民，应删除自指条件并单列例外。 |
| 49 | `external-audit-2c909fdd678bf17901678bf5d0280195-a40-p1-root-94` | 40 | corrected | prohibition | 澳门特别行政区 | 作出与本条第一款规定抵触的限制 | high | 本句禁止限制与第一款抵触；原动作是关系残片，补足限制主体和对象，并继承同句第一禁止规范。 |
| 50 | `external-audit-2c909fdd678bf17901678bf5d0280195-a41-p0-root-95` | 41 | corrected | right | 澳门居民 | 享有澳门特别行政区法律保障的其他权利和自由 | high | 本条是其他权利和自由的保障；原 actor=法律 错误，去条号并删除整句自指条件。 |
| 51 | `external-audit-2c909fdd678bf17901678bf5d0280195-a42-p0-root-96` | 42 | corrected | duty | 澳门特别行政区 | 保护在澳门的葡萄牙后裔居民的利益并尊重其习俗和文化传统 | medium | 本条兼有利益保护和习俗文化尊重；原 other/未标明 过粗，本行以澳门特别行政区为义务主体保留复合规则，工程侧可再拆。 |
| 52 | `external-audit-2c909fdd678bf17901678bf5d0280195-a43-p0-root-97` | 43 | corrected | right | 在澳门特别行政区境内的澳门居民以外的其他人 | 依法享有本章规定的澳门居民的权利和自由 | high | 非澳门居民在澳门境内依法享有本章权利自由；补足主体并分解地域与依法条件，去条号和自指条件。 |
| 53 | `external-audit-2c909fdd678bf17901678bf5d0280195-a44-p0-root-98` | 44 | corrected | duty | 澳门居民和在澳门的其他人 | 遵守澳门特别行政区实行的法律 | high | 这是遵守法律的义务；原 other/法律 把义务对象当主体，去条号并删除整句自指条件。 |
| 54 | `external-audit-2c909fdd678bf17901678bf5d0280195-a45-p0-root-99` | 45 | corrected | definition | 未标明 | 澳门特别行政区行政长官是澳门特别行政区的首长并代表澳门特别行政区 | high | 本句界定行政长官的宪法地位和代表职能；原 other/未标明 不如 definition 精确，去条号并删除自指条件。 |
| 55 | `external-audit-2c909fdd678bf17901678bf5d0280195-a45-p1-root-100` | 45 | corrected | duty | 澳门特别行政区行政长官 | 依照本法规定对中央人民政府和澳门特别行政区负责 | high | 这是行政长官的负责义务；原 procedure/政府 错误，条件错抄前句，补主体并仅保留本法依据。 |
| 56 | `external-audit-2c909fdd678bf17901678bf5d0280195-a46-p0-root-101` | 46 | corrected | definition | 未标明 | 担任澳门特别行政区行政长官 | high | 本句规定行政长官任职资格；以定义表达，分解年龄、居住期限和身份三项要件，去条号并删除整句自指条件。 |
| 57 | `external-audit-2c909fdd678bf17901678bf5d0280195-a47-p0-root-102` | 47 | corrected | procedure | 澳门特别行政区、中央人民政府 | 在当地通过选举或协商产生澳门特别行政区行政长官，并由中央人民政府任命 | medium | 本句含本地选举/协商产生和中央任命两个程序环节；原 actor=政府 过粗，本行保留复合程序，工程侧可再拆。 |
| 58 | `external-audit-2c909fdd678bf17901678bf5d0280195-a47-p1-root-103` | 47 | corrected | applicability | 澳门特别行政区 | 依照附件一《澳门特别行政区行政长官的产生办法》确定行政长官产生办法 | high | 本句是附件一对行政长官产生办法的适用指引，不是 other；以 applicability 表达并继承第47条产生任命主干。 |
| 59 | `external-audit-2c909fdd678bf17901678bf5d0280195-a48-p0-root-104` | 48 | corrected | definition | 未标明 | 澳门特别行政区行政长官任期五年，可连任一次 | high | 本句界定任期和连任限制；原 other/未标明 可改为 definition，去条号并保留五年期间。 |
| 60 | `external-audit-2c909fdd678bf17901678bf5d0280195-a49-p0-root-105` | 49 | corrected | prohibition | 澳门特别行政区行政长官 | 具有外国居留权 | high | 本句禁止行政长官任职期间具有外国居留权；原主体未标明且 inherited_from 自引用，应清除自引用并补足主体和期间。 |
| 61 | `external-audit-2c909fdd678bf17901678bf5d0280195-a49-p0-root-106` | 49 | corrected | prohibition | 澳门特别行政区行政长官 | 从事私人赢利活动 | high | 本句是独立的营利活动禁止；补行政长官主体和任职期间，取消对相邻禁止实例的串联继承。 |
| 62 | `external-audit-2c909fdd678bf17901678bf5d0280195-a49-p0-root-107` | 49 | corrected | duty | 澳门特别行政区行政长官 | 就任时向澳门特别行政区终审法院院长申报财产并记录在案 | high | 这是就任时的财产申报义务；原 other/未标明 错误，条件不应整句自指，取消对前款禁止规范的继承。 |
| 63 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p0-root-108` | 50 | corrected | power | 澳门特别行政区行政长官 | 行使行政长官职权 | high | 本条是行政长官职权主干；模态 other 改 power，补主体，删除“下列”占位和条号污染。 |
| 64 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p1-一-109` | 50 | corrected | power | 澳门特别行政区行政长官 | 领导澳门特别行政区政府 | high | 第（一）项是职权分支；去项号，主体为行政长官而非政府，并直接继承职权主干。 |
| 65 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p2-二-110` | 50 | corrected | power | 澳门特别行政区行政长官 | 负责执行本法和依照本法适用于澳门特别行政区的其他法律 | high | 第（二）项是执行法律的职权；原 procedure/法律 把法律当主体，去项号并继承职权主干。 |
| 66 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p3-三-111` | 50 | corrected | power | 澳门特别行政区行政长官 | 签署立法会通过的法案，公布法律 | high | 第（三）项是签署公布法律的职权；原 actor=法律 错误，去项号并继承职权主干。 |
| 67 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p4-root-112` | 50 | corrected | power | 澳门特别行政区行政长官 | 签署立法会通过的财政预算案，将财政预算、决算报中央人民政府备案 | medium | 本句是第（三）项未标项号的续段，包含签署预算案和报送备案；本行保留复合职权并直接继承职权主干，工程侧可再拆。 |
| 68 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p5-四-113` | 50 | corrected | power | 澳门特别行政区行政长官 | 决定政府政策，发布行政命令 | high | 第（四）项是决定政策、发布命令的职权；去项号及“下列”占位，补行政长官主体并继承主干。 |
| 69 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p6-五-114` | 50 | corrected | power | 澳门特别行政区行政长官 | 制定行政法规并颁布执行 | high | 第（五）项是制定并执行行政法规的职权；原 actor=行政法规 把规范对象当主体，去项号并继承主干。 |
| 70 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p7-六-115` | 50 | corrected | power | 澳门特别行政区行政长官 | 提名并报请中央人民政府任命各司司长、廉政专员、审计长、警察部门主要负责人和海关主要负责人 | high | 第（六）项首句是提名报任主要官员的职权；补行政长官主体，删除“下列”占位和项号，直接继承职权主干。 |
| 71 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p7-六-116` | 50 | corrected | power | 澳门特别行政区行政长官 | 建议中央人民政府免除上述主要官员职务 | high | 第（六）项次句是建议免职的独立职权；“上述官员”须具体化为前句五类官员，不能以“下列”为条件，直接继承职权主干。 |
| 72 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p8-七-117` | 50 | corrected | power | 澳门特别行政区行政长官 | 委任部分立法会议员 | high | 第（七）项是委任部分议员的职权；去项号和“下列”占位，补主体并继承职权主干。 |
| 73 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p9-八-118` | 50 | corrected | power | 澳门特别行政区行政长官 | 任免行政会委员 | high | 第（八）项是任免行政会委员的职权；去项号和“下列”占位，补主体并继承职权主干。 |
| 74 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p10-九-119` | 50 | corrected | power | 澳门特别行政区行政长官 | 依照法定程序任免各级法院院长和法官，任免检察官 | high | 第（九）项是任免司法人员的职权；原 procedure 可改 power，法定程序作为条件，去项号并继承主干。 |
| 75 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p11-十-120` | 50 | corrected | power | 澳门特别行政区行政长官 | 依照法定程序提名并报请中央人民政府任命检察长，建议中央人民政府免除检察长职务 | medium | 第（十）项包含提名报任与建议免职两项关联职权；本行保留复合规则，法定程序作条件，去项号并继承主干。 |
| 76 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p12-十一-121` | 50 | corrected | power | 澳门特别行政区行政长官 | 依照法定程序任免公职人员 | high | 第（十一）项是任免公职人员的职权；原 actor=人员 把任免对象当主体，法定程序作条件并继承主干。 |
| 77 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p13-十二-122` | 50 | corrected | power | 澳门特别行政区行政长官 | 执行中央人民政府就本法规定的有关事务发出的指令 | high | 第（十二）项是执行中央指令的职权；去项号，将指令事项从动作拆为条件，并继承职权主干。 |
| 78 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p14-十三-123` | 50 | corrected | power | 澳门特别行政区行政长官 | 代表澳门特别行政区政府处理中央授权的对外事务和其他事务 | high | 第（十三）项是处理授权事务的职权；去项号，中央授权作为条件，并继承职权主干。 |
| 79 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p15-十四-124` | 50 | corrected | power | 澳门特别行政区行政长官 | 批准向立法会提出有关财政收入或支出的动议 | high | 第（十四）项是批准财政动议的职权；去项号，将动议事项作为条件并继承职权主干。 |
| 80 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p16-十五-125` | 50 | corrected | power | 澳门特别行政区行政长官 | 决定政府官员或其他负责政府公务的人员是否向立法会或其所属的委员会作证和提供证据 | high | 第（十五）项是作证提供证据的决定职权；原 actor=国家 错误，安全或重大公共利益需要作条件，去项号并继承主干。 |
| 81 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p17-十六-126` | 50 | corrected | power | 澳门特别行政区行政长官 | 依法颁授澳门特别行政区奖章和荣誉称号 | high | 第（十六）项是颁授奖章和荣誉称号的职权；原 actor=国家 错误，去项号并将依法作条件，继承主干。 |
| 82 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p18-十七-127` | 50 | corrected | power | 澳门特别行政区行政长官 | 依法赦免或减轻刑事罪犯的刑罚 | high | 第（十七）项是赦免或减刑的职权；原 actor=国家 错误，去项号并将依法作条件，继承主干。 |
| 83 | `external-audit-2c909fdd678bf17901678bf5d0280195-a50-p19-十八-128` | 50 | corrected | power | 澳门特别行政区行政长官 | 处理请愿、申诉事项 | high | 第（十八）项是处理请愿申诉的职权；原 actor=国家 错误，去项号和“下列”占位并继承主干。 |
| 84 | `external-audit-2c909fdd678bf17901678bf5d0280195-a51-p0-root-129` | 51 | corrected | permission | 澳门特别行政区行政长官 | 提出书面理由并将法案发回立法会重议 | high | “可”表示发回重议权限；原 other/未标明 错误，动作去条号并分离整体利益条件和九十日期限。 |
| 85 | `external-audit-2c909fdd678bf17901678bf5d0280195-a51-p0-root-130` | 51 | corrected | duty | 澳门特别行政区行政长官 | 签署公布法案或者依照本法第五十二条的规定处理 | high | 再次以三分之二多数通过原案后，行政长官负有三十日内处理义务；补主体，删除条件尾部主体，保留对发回重议规则的继承。 |
| 86 | `external-audit-2c909fdd678bf17901678bf5d0280195-a52-p0-root-131` | 52 | corrected | permission | 澳门特别行政区行政长官 | 解散立法会 | high | 本条是附条件解散立法会的权限；原 other/未标明 错误，动作去条号并引用两项法定情形。 |
| 87 | `external-audit-2c909fdd678bf17901678bf5d0280195-a52-p1-一-132` | 52 | corrected | permission | 澳门特别行政区行政长官 | 解散立法会 | high | 第（一）项不是独立拒绝签署义务，而是解散立法的条件分支；模态 permission、动作解散立法会并直接继承主干。 |
| 88 | `external-audit-2c909fdd678bf17901678bf5d0280195-a52-p2-二-133` | 52 | corrected | permission | 澳门特别行政区行政长官 | 解散立法会 | high | 第（二）项是解散权限的条件分支；去项号，补行政长官主体，保留法案/预算与协商未果两项条件并直接继承主干。 |
| 89 | `external-audit-2c909fdd678bf17901678bf5d0280195-a52-p3-root-134` | 52 | corrected | duty | 澳门特别行政区行政长官 | 在解散立法会前征询行政会意见，解散时向公众说明理由 | medium | 本句含解散前征询意见和解散时说明理由两项义务；原动作粘连且只保留一个时间条件，本行保留复合规则并分解时间点。 |
| 90 | `external-audit-2c909fdd678bf17901678bf5d0280195-a52-p4-root-135` | 52 | corrected | prohibition | 澳门特别行政区行政长官 | 在其一任任期内解散立法会超过一次 | high | “只能一次”是任期内解散次数的禁止性限制；原 other 不精确，动作改为禁止超过一次并保留任期期间。 |
| 91 | `external-audit-2c909fdd678bf17901678bf5d0280195-a53-p0-root-136` | 53 | corrected | permission | 澳门特别行政区行政长官 | 批准临时短期拨款 | high | “可”表示预算未通过时的拨款权限；补行政长官主体，分解未通过预算和开支标准条件，阶段为执行。 |
| 92 | `external-audit-2c909fdd678bf17901678bf5d0280195-a54-p0-root-137` | 54 | corrected | duty | 澳门特别行政区行政长官 | 辞职 | high | 本条是法定辞职义务主干；原 duty 可保留但主体未标明，去“下列”占位并引用三项情形。 |
| 93 | `external-audit-2c909fdd678bf17901678bf5d0280195-a54-p1-一-138` | 54 | corrected | duty | 澳门特别行政区行政长官 | 辞职 | high | 第（一）项是辞职义务的条件分支，不是独立疾病规范；动作改辞职，补主体并直接继承义务主干。 |
| 94 | `external-audit-2c909fdd678bf17901678bf5d0280195-a54-p2-二-139` | 54 | corrected | duty | 澳门特别行政区行政长官 | 辞职 | high | 第（二）项是辞职条件分支；原 other、动作条件化和继承前一项均错误，改为辞职义务并直接继承主干，保留三十日。 |
| 95 | `external-audit-2c909fdd678bf17901678bf5d0280195-a54-p3-三-140` | 54 | corrected | duty | 澳门特别行政区行政长官 | 辞职 | high | 第（三）项是辞职条件分支；动作改辞职，补主体并直接继承义务主干，不串联第（二）项。 |
| 96 | `external-audit-2c909fdd678bf17901678bf5d0280195-a55-p0-root-141` | 55 | corrected | procedure | 各司司长 | 按各司的排列顺序临时代理行政长官职务 | high | 本句是短期不能履职时的职务代理安排；主体是各司司长而非未标明，动作去条号并保留排列顺序和期间。 |
| 97 | `external-audit-2c909fdd678bf17901678bf5d0280195-a55-p0-root-142` | 55 | corrected | applicability | 澳门特别行政区 | 依法规定各司的排列顺序 | medium | 本句是排列顺序的法律适用指引，不是 other/法律；本行以 applicability 表达并继承职务代理主干，具体立法主体可由工程侧细化。 |
| 98 | `external-audit-2c909fdd678bf17901678bf5d0280195-a55-p1-root-143` | 55 | corrected | duty | 澳门特别行政区 | 依照本法第四十七条的规定产生新的行政长官 | medium | 本句规定出缺后产生新行政长官的期限义务；原文省略主体，本行以澳门特别行政区为程序承担者，条件与期限分离。 |
| 99 | `external-audit-2c909fdd678bf17901678bf5d0280195-a55-p1-root-144` | 55 | corrected | procedure | 各司司长 | 依照本条第一款办理行政长官出缺期间的职务代理，并报中央人民政府批准 | high | 本句是出缺期间代理及报批程序；主体由第一款补足为各司司长，动作去整句自指并继承代理主干。 |
| 100 | `external-audit-2c909fdd678bf17901678bf5d0280195-a55-p1-root-145` | 55 | corrected | duty | 代理行政长官 | 遵守本法第四十九条的规定 | high | 这是代理行政长官遵守第49条的义务；原 other/政府 错误，补代理行政长官主体并删除整句自指条件。 |

## 八、限制

- 本轮只复核分配的100个实例，不对本文件其他条文或全库同类缺陷发生率作推断。
- 未修改 inventory、黄金集、源码或 Lean 文件；仅新增本报告与同名 JSONL。
