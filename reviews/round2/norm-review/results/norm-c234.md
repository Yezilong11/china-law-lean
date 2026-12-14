# norm-c234 规范实例复核报告

## 一、范围与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c234.jsonl`，共 **100** 个实例，顺序与 `norm_id` 均保持不变。
- 文档范围：《中华人民共和国商标法实施条例》第76—98条（55条）、《民兵工作条例》第1—21条（45条）。
- 已逐条对照 normalized 条文、`inventory_v2.json` 对应模板/span/applicability/inherited_from，以及 `major-defects`、`skipped-fragments` 两份法律专家报告。两份文档在 inventory 中均无 `skipped_fragments`；本片所有 `table` 均为 `{}`，无需恢复表格规范。
- **100/100 原引文均为对应 normalized 条文的准确连续子串**，与 inventory span quote 一致，故本片 `corrected_quote` 均为 `null`。
- 未修改 inventory、黄金集、源码或 Lean 文件；只写本报告与同名 JSONL。

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 4 | 4% |
| corrected | 95 | 95% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| 文档 | confirmed_correct | corrected | rejected | needs_legal_review | 合计 |
|---|---:|---:|---:|---:|---:|
| 中华人民共和国商标法实施条例 | 0 | 55 | 0 | 0 | 55 |
| 民兵工作条例 | 4 | 40 | 1 | 0 | 45 |

置信度分布：high=85、medium=15、low=0。

## 二、主要复核发现

1. **动作残片与条号/项号污染**：大量 `action_key` 保留“第X条”“(一)”等结构标记，或只截取“知道”“按照有关规定进行”“与《商标注册簿》一致”等残片；修正版均给出完整动作。
2. **主体错绑**：常见把审查/处置对象、被处罚机构、文件格式或军事单位对象当成规范主体。典型包括商标法实施条例第80、84、87、89、90、95条，以及民兵工作条例第5、6、8、12—14、20条。
3. **条件污染与丢失**：整句规则被复制进 `conditions`，或错误继承上一分项/上一句条件。列表分项已改为直接继承 chapeau，禁止串行继承兄弟分项。
4. **例外自指与期间截断**：第92条两处但句原把自身整句写入 `exceptions`；修正后但句只保留触发条件并标 `priority=exception`。第90条 `time_scope` 由“6个月”补全为“6个月以上直至永久”。
5. **模态与阶段**：法律定义、行为定性、拟制知悉、施行等分别改为 `definition/effect`；查处、备案、训练、考核等分别标为 `execution`，停止/恢复受理标为 `decision`，公告发布/知悉标为 `service`。
6. **纯列表引导语拒绝**：民兵工作条例第3条主干“民兵工作的任务是：”没有独立规范内容，裁定为 `rejected`；三项任务分别保留为 `purpose`。

## 三、需工程修复清单

- **P0：拆分复合规范**。第80条“责令停止销售”与“通报提供者属地部门”应拆分；民兵条例第5条第四款“已设人民武装部负责”与“未设单位确定部门”应拆分；第11条第二句农村/城市编组应拆分；第13条首句“本单位提名”与“军事机关任命”应拆分。当前单行 JSONL 只能给出完整复合模板，不能在同一 `norm_id` 下伪造多个新实例。
- **P0：修正继承图**。第78、79、84、88条分项应直接继承各条 chapeau，不得继承前一兄弟分项；第85条禁止继承第85条定义；第92条第二段不得继承第一段但句。
- **P1：动作清洗**。删除条号、项号、连接词残片；定义/效果条款不得把全文复制到 `conditions`。
- **P1：主体解析**。区分行为主体、行为对象、文件格式、场所与后果承担者；对条文明示主体使用精确名称，对真正省略主体保留“未标明”并在 evidence 说明。
- **P1：例外与时间**。例外对象只填但书规则本身，不填包含该规则的整句；期间字段保留下限、上限、起算点和频率。
- **P2：阶段词表**。统一 `general/execution/decision/service/review` 的边界，尤其将商标执法、备案、军事训练、考核从 `general` 移到 `execution`。
- **P2：定义/禁止边界**。第76、79、88条及民兵第3条任务项具有“定义/目的”内容，但分别指向侵权构成、合法取得证明、不正当竞争和法定任务；是否一律转为禁止需由建模口径确认。

## 四、需仲裁清单（无 needs_legal_review）

- **复合主体的单行表示**：第5条首句（国务院、中央军委、总参谋部）、第13条首句（本单位、基层人民武装部/军事领导机关）以及第80条双动作，是扩 schema 还是拆成新实例。
- **省略主体的推断政策**：第79条销售者、第83条商标代理机构、第92条商标使用人、第97条缴费人、民兵第12条选拔主体、第14条编入主体、第21条考核主体。本稿对条义可确定者作明确推断，对不能确定者保留“未标明”。
- **阶段口径**：第78条违法经营额计算、第16—17条民兵政治工作、第21条考核是否统一归 `execution`；本稿按具体实施行为处理。
- **法律定性模态**：第76条侵权构成、第79条合法取得证明、第88条不正当行为分类，本稿采用 `definition`；分项按其规范功能分别采用 `definition/prohibition`。

以上均为实体法含义可依条文确定、但 schema 承载方式需统一的问题，因此没有 `needs_legal_review`；`medium` 只用于复合规则、省略主体或阶段边界。

## 五、100条逐条裁决

| # | norm_id | 条 | verdict | confidence | 关键依据 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a76-p0-root-264` | 76 | corrected | high | 第76条是侵权构成的法律定性，非可由未标明主体执行的 other；action_key 混入条号，四个构成要件应进入 conditions，法律定性放入 consequence。 |
| 2 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a77-p0-root-265` | 77 | corrected | high | 第77条权限主体是文首“任何人”，原 actor_role=未标明；条件不应把主体“任何人”混入，动作完整，quote 准确。 |
| 3 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a78-p0-root-266` | 78 | corrected | high | 第78条主干是计算违法经营额时的酌定考虑权限，动作应带计算对象；条件“下列”不可执行，六个分项应继承本主干。 |
| 4 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a78-p1-一-267` | 78 | corrected | high | 第78条分项是违法经营额计算因素，不是独立义务；去除项号，定义化处理，并直接继承主干 root-266，不应继承上一分项。 |
| 5 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a78-p2-二-268` | 78 | corrected | high | 第78条分项是违法经营额计算因素，不是独立义务；去除项号，定义化处理，并直接继承主干 root-266，不应继承上一分项。 |
| 6 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a78-p3-三-269` | 78 | corrected | high | 第78条分项是违法经营额计算因素，不是独立义务；去除项号，定义化处理，并直接继承主干 root-266，不应继承上一分项。 |
| 7 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a78-p4-四-270` | 78 | corrected | high | 第78条分项是违法经营额计算因素，不是独立义务；去除项号，定义化处理，并直接继承主干 root-266，不应继承上一分项。 |
| 8 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a78-p5-五-271` | 78 | corrected | high | 第78条分项是违法经营额计算因素，不是独立义务；去除项号，定义化处理，并直接继承主干 root-266，不应继承上一分项。 |
| 9 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a78-p6-六-272` | 78 | corrected | high | 第78条分项是违法经营额计算因素，不是独立义务；去除项号，定义化处理，并直接继承主干 root-266，不应继承上一分项。 |
| 10 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a79-p0-root-273` | 79 | corrected | high | 第79条主干是合法取得证明情形的法定分类，modality 应为 definition；主体按条义为销售者，条件“下列”无实体内容。 |
| 11 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a79-p1-一-274` | 79 | corrected | high | 第79条分项是合法取得证明情形，不是执行阶段动作；去除项号，直接继承主干 root-273，不应串行继承上一分项。 |
| 12 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a79-p2-二-275` | 79 | corrected | high | 第79条分项是合法取得证明情形，不是执行阶段动作；去除项号，直接继承主干 root-273，不应串行继承上一分项。 |
| 13 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a79-p3-三-276` | 79 | corrected | high | 第79条分项是合法取得证明情形，不是执行阶段动作；去除项号，直接继承主干 root-273，不应串行继承上一分项。 |
| 14 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a79-p4-四-277` | 79 | corrected | high | 第79条分项是合法取得证明情形，不是执行阶段动作；去除项号，直接继承主干 root-273，不应串行继承上一分项。 |
| 15 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a80-p0-root-278` | 80 | corrected | medium | 第80条是查处处置程序，主体是工商行政管理部门而非销售者；三项适用要件应分别保留。责令停止销售与通报属两个并联程序动作，单行 schema 暂合并，工程上应拆分。 |
| 16 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a81-p0-root-279` | 81 | corrected | high | 第81条定义商标权属争议情形，人民法院只是争议正在处理的场所之一，不是规范主体；两项要件应进入 conditions。 |
| 17 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a82-p0-root-280` | 82 | corrected | high | 第82条权限主体明确为工商行政管理部门，不能仅标泛称“部门”；查处过程是适用条件，阶段应为 execution。 |
| 18 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a83-p0-root-281` | 83 | corrected | high | 第83条是商标代理法定定义；action_key 不应含条号，定义全文不应重复写入 conditions。 |
| 19 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a84-p0-root-282` | 84 | corrected | high | 第84条首句定义商标代理机构范围；去除条号，定义内容不是适用条件。 |
| 20 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a84-p1-root-283` | 84 | corrected | high | 第84条第二款备案义务主体是商标代理机构；条件应为从事相关代理业务，而非“下列”。 |
| 21 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a84-p2-一-284` | 84 | corrected | high | 第84条第一项是备案义务，主体不是工商部门；去除项号，继承备案主干 root-283。 |
| 22 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a84-p3-二-285` | 84 | corrected | high | 第84条第二项主体是商标代理机构；动作完整，去除项号并继承备案主干 root-283。 |
| 23 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a84-p4-三-286` | 84 | corrected | high | 第84条第三项报送主体是商标代理机构而非从业人员；去除项号，继承备案主干 root-283。 |
| 24 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a84-p5-root-287` | 84 | corrected | high | 第84条末段前句主体明确为工商行政管理部门；条件“下列”是前段列表残留，应删除。 |
| 25 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a84-p5-root-288` | 84 | corrected | high | 第84条末段后句是监管处置，主体是商标局或者商标评审委员会，不是被处理的商标代理机构；触发条件应单列。 |
| 26 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a85-p0-root-289` | 85 | corrected | high | 第85条首句是法定定义；action_key 含条号，定义全文不应重复作为 conditions。 |
| 27 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a85-p1-root-290` | 85 | corrected | high | 第85条第二句禁止完整；主体定义应通过 inherited_from 继承 root-289，不应把定义全文复制为条件。 |
| 28 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a86-p0-root-291` | 86 | corrected | high | 第86条义务主体是商标代理机构；泛称“机构”应精确化，提交申请文件是适用条件，动作完整。 |
| 29 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a87-p0-root-292` | 87 | corrected | high | 第87条核心法律效果是商标局不予受理，主体不是申请行为的商标代理机构；单行暂保留为程序处置，工程上可另拆代理机构禁止性规范。 |
| 30 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a88-p0-root-293` | 88 | corrected | high | 第88条主干是行为定性，modality 应为 definition；条件“下列”无实体内容，分项应继承本主干。 |
| 31 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a88-p1-一-294` | 88 | corrected | high | 第88条第一项界定应禁止的不正当招徕行为，主体是商标代理机构；去除项号并直接继承主干 root-293。 |
| 32 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a88-p2-二-295` | 88 | corrected | high | 第88条第二项是禁止性行为，不是 other；主体为商标代理机构，直接继承主干 root-293，不应继承第一项。 |
| 33 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a88-p3-三-296` | 88 | corrected | high | 第88条第三项中“当事人”是委托对象，规范主体是接受委托的商标代理机构；原缺失主干继承应补 root-293。 |
| 34 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a89-p0-root-297` | 89 | corrected | high | 第89条查处主体是法条列明的县级以上工商行政管理部门，不是商标代理机构；触发行为与查处、通报动作应分开。 |
| 35 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a90-p0-root-298` | 90 | corrected | high | 第90条首句权限主体明确；time_scope 不能只保留下限“6个月”，应完整表达“6个月以上直至永久”。 |
| 36 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a90-p0-root-299` | 90 | corrected | high | 第90条第二句主体是商标局、商标评审委员会；期间届满是条件，恢复受理义务应继承停止受理决定主干 root-298。 |
| 37 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a90-p1-root-300` | 90 | corrected | high | 第90条第三款公告主体是两机关，不能泛标“机构”；决定条件是适用前提，动作完整。 |
| 38 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a91-p0-root-301` | 91 | corrected | high | 第91条义务主体明确为工商行政管理部门，泛称“部门”不足以承担规则身份；其余字段正确。 |
| 39 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a92-p0-root-302` | 92 | corrected | medium | 第92条第一段前句是继续使用许可；规范主体应为使用人而非商标标志本身，两个构成要件与截止日保留。 |
| 40 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a92-p0-root-303` | 92 | corrected | high | 第92条第一段但句是许可的例外禁止；原把整句复制进 exceptions 造成自指，应只保留触发条件并标 priority=exception。 |
| 41 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a92-p1-root-304` | 92 | corrected | medium | 第92条第二段是独立于1993年服务商标规则的继续使用许可；不应继承第一段但句 root-303，首次受理日应进入 time_scope。 |
| 42 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a92-p1-root-305` | 92 | corrected | high | 第92条第二段但句是第二项许可的例外；exceptions 不应自嵌整句，继承 root-304，保留首次受理日后中断3年以上的条件。 |
| 43 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a93-p0-root-306` | 93 | corrected | high | 第93条首句是商标局制定并公布义务，不是 other；action_key 去除条号，主体精确化。 |
| 44 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a93-p1-root-307` | 93 | corrected | high | 第93条第二句主体是商标局、商标评审委员会；与首句无继承依赖，整句不应重复作为条件。 |
| 45 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a93-p2-root-308` | 93 | corrected | high | 第93条第三句主体是国务院工商行政管理部门，不能仅标“国务院”；动作完整，定义性整句不应作为条件。 |
| 46 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a94-p0-root-309` | 94 | corrected | high | 第94条是商标局的法定职责，modality 应为 duty；action_key 去除条号，主体精确化。 |
| 47 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a95-p0-root-310` | 95 | corrected | high | 第95条首句是凭证法律定义，不是 other；去除条号，定义内容不应重复写入 conditions。 |
| 48 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a95-p0-root-311` | 95 | corrected | medium | 第95条第二句要求注册证记载与注册簿一致；条文未明示履行主体，保留未标明比误标权利人稳妥，并继承凭证定义主干。 |
| 49 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a95-p0-root-312` | 95 | corrected | high | 第95条第三句是证明力顺位法律效果；主体未明示，原误标权利人。但书“注册簿确有错误”才是例外，不能只混在条件中。 |
| 50 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a96-p0-root-313` | 96 | corrected | high | 第96条首句是商标局发布公告职责，非 other；action_key 去除条号，公告发布阶段宜标 service。 |
| 51 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a96-p1-root-314` | 96 | corrected | high | 第96条第二句规定公告形式，主体承接商标局；应继承 root-313，modality 改为 procedure。 |
| 52 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a96-p2-root-315` | 96 | corrected | medium | 第96条第三句是拟制知悉的法律效果，不是社会公众的 duty；“除送达公告外”是例外，发布之日起是 time_scope，原条件被截断。 |
| 53 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a97-p0-root-316` | 97 | corrected | high | 第97条首句缴费义务适用条件为申请注册或办理其他商标事宜，原 conditions 为空；主体条文未明示，保留未标明。 |
| 54 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a97-p0-root-317` | 97 | corrected | high | 第97条第二句制定主体是国务院财政部门和价格主管部门，不能仅标“国务院”；动作完整，整句不应作为条件。 |
| 55 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a98-p0-root-318` | 98 | corrected | high | 第98条是施行法律效果，非 other；action_key 去除条号，施行日完整保留。 |
| 56 | `external-audit-ff8080816f3e9784016f4253f35d051a-a1-p0-root-1` | 1 | corrected | high | 第1条是立法目的条款，制定主体为国务院；action_key 不应混入条号和目的全文，立法目的不是适用条件。 |
| 57 | `external-audit-ff8080816f3e9784016f4253f35d051a-a2-p0-root-2` | 2 | corrected | high | 第2条是民兵法定定义，非 other；actor_role 应为被定义的民兵，去除条号，定义全文不应重复作为条件。 |
| 58 | `external-audit-ff8080816f3e9784016f4253f35d051a-a3-p0-root-3` | 3 | rejected | high | 第3条主干“民兵工作的任务是：”仅是列表引导语，单独没有可执行规范内容；任务已由第（一）至（三）项分别承载，应拒绝该残片。 |
| 59 | `external-audit-ff8080816f3e9784016f4253f35d051a-a3-p1-一-4` | 3 | corrected | high | 第3条第一项是法定任务，宜标 purpose；主体条文未明示，不能误标“组织”；去除项号，主干已拒绝故不设置继承。 |
| 60 | `external-audit-ff8080816f3e9784016f4253f35d051a-a3-p2-二-5` | 3 | corrected | high | 第3条第二项是法定任务；原 conditions 错用第一项全文， inherited_from 也缺失。去除项号，主干已拒绝故不设置继承。 |
| 61 | `external-audit-ff8080816f3e9784016f4253f35d051a-a3-p3-三-6` | 3 | corrected | high | 第3条第三项是法定任务，非 other；主体未明示，去除项号，定义性任务全文不应作为条件。 |
| 62 | `external-audit-ff8080816f3e9784016f4253f35d051a-a4-p0-root-7` | 4 | confirmed_correct | high | 第4条 duty/未标明/完整动作/general/无条件例外/空期间与继承均正确，quote 逐字准确。 |
| 63 | `external-audit-ff8080816f3e9784016f4253f35d051a-a5-p0-root-8` | 5 | corrected | medium | 第5条首句包含领导与主管两种职能，主体不能仅标国务院；单行暂合并，工程上宜拆为领导关系和主管职责两条。 |
| 64 | `external-audit-ff8080816f3e9784016f4253f35d051a-a5-p1-root-9` | 5 | corrected | high | 第5条第二款主体是军区，不是国务院；“按照上级赋予的任务”是条件，负责本区域民兵工作是职责。 |
| 65 | `external-audit-ff8080816f3e9784016f4253f35d051a-a5-p2-root-10` | 5 | corrected | high | 第5条第三款主体是省军区、军分区、县人民武装部，不能误标国务院；动作应聚焦职责，括注定义不必混入 action_key。 |
| 66 | `external-audit-ff8080816f3e9784016f4253f35d051a-a5-p3-root-11` | 5 | corrected | medium | 第5条第四款含两个分支：已设人民武装部负责办理，未设单位确定部门办理。原 actor=企业过窄；单行暂合并，工程上必须拆分。 |
| 67 | `external-audit-ff8080816f3e9784016f4253f35d051a-a6-p0-root-12` | 6 | corrected | medium | 第6条是体制变动办理程序，条文未明示办理机关，不能把单位对象当主体；去除条号，变动事实作为条件。 |
| 68 | `external-audit-ff8080816f3e9784016f4253f35d051a-a7-p0-root-13` | 7 | confirmed_correct | high | 第7条首句 duty/地方各级人民政府/完整动作/general/无条件例外与继承均正确，quote 准确。 |
| 69 | `external-audit-ff8080816f3e9784016f4253f35d051a-a7-p0-root-14` | 7 | corrected | high | 第7条第二句主体是地方各级人民政府的有关部门，不是地方各级人民政府本身；主体不应重复写入 conditions。 |
| 70 | `external-audit-ff8080816f3e9784016f4253f35d051a-a7-p1-root-15` | 7 | corrected | high | 第7条第三句条件应是当地人民政府和本地区军事领导指挥机关的要求，原错承上一句“有关部门”；主体与动作正确。 |
| 71 | `external-audit-ff8080816f3e9784016f4253f35d051a-a8-p0-root-16` | 8 | corrected | high | 第8条义务主体明确为民兵，原未标明；动作完整，quote 准确。 |
| 72 | `external-audit-ff8080816f3e9784016f4253f35d051a-a9-p0-root-17` | 9 | corrected | high | 第9条是组建范围适用指引，procedure/execution 可成立；action_key 去除条号，整句不应重复作为条件。 |
| 73 | `external-audit-ff8080816f3e9784016f4253f35d051a-a10-p0-root-18` | 10 | confirmed_correct | high | 第10条 duty/公民/依照兵役法规定参加民兵组织/general/无条件例外与继承均正确，quote 准确。 |
| 74 | `external-audit-ff8080816f3e9784016f4253f35d051a-a11-p0-root-19` | 11 | corrected | high | 第11条首句是编组程序，动作完整；去除条号，原则已进入动作，不必把整句复制为条件。 |
| 75 | `external-audit-ff8080816f3e9784016f4253f35d051a-a11-p0-root-20` | 11 | corrected | medium | 第11条第二句含农村、城市两个并列编组规则，主体未明示而非企业；单行暂合并，工程上宜拆两条，并继承编组原则 root-19。 |
| 76 | `external-audit-ff8080816f3e9784016f4253f35d051a-a11-p1-root-21` | 11 | corrected | high | 第11条第三款是基干民兵编组程序，主体未明示；去除错误主体“企业”，继承编组原则 root-19。 |
| 77 | `external-audit-ff8080816f3e9784016f4253f35d051a-a11-p2-root-22` | 11 | corrected | high | 第11条第四款前句是组建程序，主体未明示；战备需要和现有武器装备是条件，不能误标企业。 |
| 78 | `external-audit-ff8080816f3e9784016f4253f35d051a-a11-p2-root-23` | 11 | corrected | high | 第11条第四款后句主体未明示；地点范围是条件，动作完整，继承编组原则 root-19。 |
| 79 | `external-audit-ff8080816f3e9784016f4253f35d051a-a11-p2-root-24` | 11 | corrected | medium | 第11条末句许可对象是民兵专业技术分队，原条件错承高炮营地点；办理编组的主体未明示，继承专业技术分队组建句 root-22。 |
| 80 | `external-audit-ff8080816f3e9784016f4253f35d051a-a12-p0-root-25` | 12 | corrected | high | 第12条首句是民兵干部任职资格定义，非 other；去除条号，资格全文不应重复作为条件。 |
| 81 | `external-audit-ff8080816f3e9784016f4253f35d051a-a12-p1-root-26` | 12 | corrected | medium | 第12条第二句“民兵干部”是被选拔对象，选择主体条文未明示，不能标“人员”；继承任职资格主干 root-25。 |
| 82 | `external-audit-ff8080816f3e9784016f4253f35d051a-a13-p0-root-27` | 13 | corrected | medium | 第13条首句含本单位提名与军事机关任命两个程序，原 actor=未标明过粗；单行暂合并，工程上应拆为提名、任命两条。 |
| 83 | `external-audit-ff8080816f3e9784016f4253f35d051a-a13-p1-root-28` | 13 | corrected | high | 第13条第二句是任职安排义务，主体是企业事业单位；条件应为职务范围，整句不应自作条件。 |
| 84 | `external-audit-ff8080816f3e9784016f4253f35d051a-a13-p2-root-29` | 13 | corrected | medium | 第13条第三句是基干民兵连长、营长兼任安排，原条件错承上一句；主体按义务对象设为基干民兵，具体兼任主体保留在动作中。 |
| 85 | `external-audit-ff8080816f3e9784016f4253f35d051a-a14-p0-root-30` | 14 | corrected | high | 第14条首句是每年整顿义务，非 other；action_key 去除条号，频次写入 time_scope。 |
| 86 | `external-audit-ff8080816f3e9784016f4253f35d051a-a14-p0-root-31` | 14 | corrected | high | 第14条第二句定义整顿内容，非独立条件；继承整顿义务 root-30，主体未明示。 |
| 87 | `external-audit-ff8080816f3e9784016f4253f35d051a-a14-p1-root-32` | 14 | corrected | medium | 第14条第三句是被动编入义务，办理主体条文未明示，不能误标组织；条件完整，动作明确。 |
| 88 | `external-audit-ff8080816f3e9784016f4253f35d051a-a15-p0-root-33` | 15 | confirmed_correct | high | 第15条 duty/未标明/完整动作/execution/无条件例外与继承均正确，quote 准确。 |
| 89 | `external-audit-ff8080816f3e9784016f4253f35d051a-a16-p0-root-34` | 16 | corrected | high | 第16条首句是政治教育内容义务，非 other；去除条号，教育内容不应重复作为条件。 |
| 90 | `external-audit-ff8080816f3e9784016f4253f35d051a-a16-p1-root-35` | 16 | corrected | high | 第16条第二句是政治教育实施方式，主体未明示；原条件错承教育内容，应继承 root-34 并将方式写入动作。 |
| 91 | `external-audit-ff8080816f3e9784016f4253f35d051a-a17-p0-root-36` | 17 | corrected | high | 第17条前句是平时政治工作义务；“平时”是时间范围，原条件混入主体“民兵政治教育”，应清理。 |
| 92 | `external-audit-ff8080816f3e9784016f4253f35d051a-a17-p0-root-37` | 17 | corrected | high | 第17条后句是战时义务，与平时义务互为时间分支；“战时”应入 time_scope，继承政治工作主干 root-36。 |
| 93 | `external-audit-ff8080816f3e9784016f4253f35d051a-a18-p0-root-38` | 18 | corrected | high | 第18条首句动作不能仅保留“按照有关规定进行”残片，应带培养、选拔、调整、配备对象；该对象不是条件。 |
| 94 | `external-audit-ff8080816f3e9784016f4253f35d051a-a18-p0-root-39` | 18 | corrected | high | 第18条第二句任免主体是本地区军事领导指挥机关，原未标明；任免权限是办理方式，继承干部管理主干 root-38。 |
| 95 | `external-audit-ff8080816f3e9784016f4253f35d051a-a19-p0-root-40` | 19 | corrected | high | 第19条首句是训练义务，阶段应为 execution；动作应完整保留大纲依据和规范化训练，不能只留介词短语。 |
| 96 | `external-audit-ff8080816f3e9784016f4253f35d051a-a19-p0-root-41` | 19 | corrected | high | 第19条第二句主体是总参谋部，原未标明；动作应区分规定任务与逐级下达，每年写入 time_scope。 |
| 97 | `external-audit-ff8080816f3e9784016f4253f35d051a-a20-p0-root-42` | 20 | corrected | high | 第20条首句是县人民武装部的训练组织职责，非 other；去除条号，主体精确化。 |
| 98 | `external-audit-ff8080816f3e9784016f4253f35d051a-a20-p0-root-43` | 20 | corrected | high | 第20条第二句主体是军分区，不是泛称组织；动作完整，整句不应作为条件。 |
| 99 | `external-audit-ff8080816f3e9784016f4253f35d051a-a20-p1-root-44` | 20 | corrected | high | 第20条第三款协助主体明确；原条件错承专职干部训练句，应删除，阶段应为 execution。 |
| 100 | `external-audit-ff8080816f3e9784016f4253f35d051a-a21-p0-root-45` | 21 | corrected | medium | 第21条首句考核主体条文未明示，保留未标明；条件完整，具体考核实施阶段宜标 execution。 |

## 六、输出校验

- JSONL 共 100 行，`norm_id` 100/100 唯一且与输入切片顺序一致。
- 每行均包含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 95 个 `corrected` 的模板与 applicability 均完整；4 个 `confirmed_correct` 与 1 个 `rejected` 的修正对象为 `null`。
- 所有非空 `corrected_inherited_from` 目标均在本片存在且无自引用。
- 所有 `official_url` 直接取 normalized 文档的国家法律法规数据库来源，未猜造 URL。

完整机器可读结果见 [norm-c234.jsonl](<reviews/round2/norm-review/results/norm-c234.jsonl>)。
