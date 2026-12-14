# norm-c243 规范实例逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c243.jsonl](<reviews/round2/norm-review/slices-compact/norm-c243.jsonl>) 全部 **100** 个实例，均为《中华人民共和国渔业法实施细则》第3—40条，实例序号10—109。
- 原文依据：[external-audit-ff808081777d07c50177b8d5366638be.json](<data/normalized/external-audit-ff808081777d07c50177b8d5366638be.json>)；并逐条对照 [inventory_v2.json](<data/semantic/inventory_v2.json>) 中对应模板、适用性、继承和跨度。程序校验确认：100/100 唯一、100/100 命中 inventory、100/100 原 quote 为对应条文连续子串，compact 字段与 inventory 一致。
- 已交叉读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖本片，但本片复现了“对象/来源作主体”“法律效果误作 other/procedure/duty”“连接词或条件残片”“列举项错误串联继承”等系统缺陷。
- 本片100条均为 `region=main`、`table={}`；目标文档 `skipped_fragments=0`，不涉及附件/附表恢复，table metadata 无需修正。
- 官方文本入口：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff808081777d07c50177b8d5366638be>)，URL 取自 normalized 元数据；本轮未另行网页抓取。
- 判定粒度：以“主体＋触发条件＋动作/法律效果＋阶段＋例外”为最小规则；纯标题、清单引导语和纯列举事由拒绝或并入主干，地理坐标/等深线等具有定义效力的事项保留为 definition。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 4 | 4% |
| corrected | 85 | 85% |
| rejected | 11 | 11% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **94**，medium **6**，low **0**。

修正字段分布（仅统计 corrected，字段可重叠；rejected 单列，不计入模板修正数）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 37 | other/procedure/duty/permission 泛化，definition、power、effect、penalty、liability 误判 |
| actor_role | 56 | 主体遗漏、对象/规范来源/被处罚人误作 actor |
| action_key | 66 | 条号/序号残留、动作截断、复合动作拆分 |
| consequence | 28 | 整句重复、第二层效果未分离 |
| stage | 39 | general/execution/investigation 与许可、处罚决定、审查错配 |
| priority | 2 | 豁免/例外权限未标 exception |
| conditions | 76 | 整句重复、主体残留、空泛“下列”、触发要件缺失 |
| exceptions | 1 | 第20条批准例外遗漏 |
| time_scope | 3 | 渔期、指定时间、培育期限缺失 |
| inherited_from | 31 | 自引用、错误串联、独立规则误继承、主干继承遗漏 |
| quote | 3 | 合并列举/例外后扩展连续原文 |

## 三、主要复核结论

1. **模态**：地理坐标与渔场划分改为 definition；监管、许可审批、格式制定改为 power/procedure；“视为荒芜”改为 effect；罚款整体改为 penalty；拆船赔偿和人员处分/刑责改为 liability；第18条免申请捕捞许可证改为 permission；第21条“禁止使用或者限制使用的渔具……”是“规定”的宾语，改为 duty。
2. **主体**：补全国务院/省级/县级渔业行政主管部门、渔政渔港监督管理机构、渔政检查人员、经营者、养殖单位、拆船单位等；删除把外国企业、受罚船长、法规名称或监测网当作义务主体的错误。
3. **动作与后果**：清除条号、列表序号和“捕捞的珍贵水生动物的”等残片；第33、36条不能只截取“可以并处罚款”，必须保留没收、吊销等必然后果；第37条把酌定罚款没收从驱逐义务移入 consequence。
4. **条件、例外与期间**：第14条坐标定义补全四个基点/两条等深线；第17、39条把纯列举事由并入主干；第20条补特定水域经批准例外；第24、25条补指定时间/渔期/培育期限；第35条整理为两组择一责任事由。
5. **阶段**：许可申请审批使用 pre_decision；罚款、没收、吊证、处分使用 decision；刑责使用 review；监测调查使用 investigation；捕捞、建造、保护措施使用 execution。
6. **继承**：清除第12条自引用、第14条坐标/等深线错误串联、第22条第二款错误继承内侧限定、第31/32条档次串联；仅保留确有上下文依赖的继承。

## 四、拆分、合并与拒绝决定

- **拒绝并合并**：第14条 `root-32/root-36/root-43` 为纯标题或清单引导语；第17条三项、第39条两项为纯触发事由，分别并入 `a17-p0-root-55`、`a39-p0-root-104/105`；第29/31/32条主干为罚款清单引导语，拒绝独立实例，具体罚款档次保留。
- **扩展引文**：`a17-p0-root-55`、`a20-p0-root-62`、`a39-p0-root-104` 为承载完整条件/例外，quote 扩展为所在条文连续全文；其余 corrected_quote 均为 null。
- **保留拆分**：第12条保护义务与禁止养殖场所、第15条作业义务与擅入近海禁止、第20条一般禁止与批准例外、第38/40条文书/处分/刑责均保持独立实例。
- **建议后续拆分**：第4条困难情形权限与国务院决定、第10条跨县协商与上级决定、第18条免申请与管理义务、第24条批准领证与捕捞执行、第25条培育义务与期限管理办法制定、第37条驱逐义务与酌定处罚，已分别在 consequence 中保留第二层效果。

## 五、confirmed_correct 清单

- `external-audit-ff808081777d07c50177b8d5366638be-a5-p0-root-16`：第5条首句“渔场和渔汛生产，应当……统筹安排”为一般执行义务；actor=未标明、action完整、stage=general、无条件/例外/期间及quote均成立。
- `external-audit-ff808081777d07c50177b8d5366638be-a12-p0-root-30`：同条“不得划作养殖场所”是独立禁止规范；actor=未标明可接受，action、保护对象条件、general阶段、继承root-29及quote均正确，table={}适当。
- `external-audit-ff808081777d07c50177b8d5366638be-a25-p0-root-73`：第25条首句禁止捕捞中国对虾苗种和春季亲虾；prohibition、未标明主体、完整动作、general阶段、空条件/例外/期间及quote均正确。
- `external-audit-ff808081777d07c50177b8d5366638be-a28-p0-root-79`：第28条首句在重点渔业水域不得从事拆船业；prohibition、未标明主体、动作、地域条件、general阶段、空例外/期间及quote均正确。

## 六、需工程修复清单

以下覆盖全部 corrected 与 rejected 实例；完整字段以 [norm-c243.jsonl](<reviews/round2/norm-review/results/norm-c243.jsonl>) 为准。

- `external-audit-ff808081777d07c50177b8d5366638be-a3-p2-root-10`（corrected）：跨行政区域内陆水域渔业存在“协商制定管理办法”与“上一级渔业行政主管部门及其渔政监督管理机构监督管理”两种并列路径；原actor只保留前一路径，conditions又重复整句。本行补全复合主体并仅保留地域对象条件，建议工程后续按两种路径拆分。
- `external-audit-ff808081777d07c50177b8d5366638be-a3-p2-root-11`（corrected）：“可以由国务院渔业行政主管部门监督管理”的权限主体是国务院渔业行政主管部门，不是县级以上地方人民政府；原action只剩“由国务院……监督管理”，缺失权限对象。
- `external-audit-ff808081777d07c50177b8d5366638be-a3-p3-root-12`（corrected）：这是国家统一管理职权的配置，宜为power而非other；conditions不应重复完整规范句，只保留资源类别条件。
- `external-audit-ff808081777d07c50177b8d5366638be-a3-p3-root-13`（corrected）：这是地方渔业行政主管部门的管理职权，actor应具体到渔业行政主管部门，modality应为power；条件仅保留定居性、小宗资源这一对象类别。
- `external-audit-ff808081777d07c50177b8d5366638be-a4-p0-root-14`（corrected）：本条配置有关省级渔业行政主管部门协商划定监管范围的职权；原actor漏“渔业行政主管部门”，action残留条号，conditions重复整句。
- `external-audit-ff808081777d07c50177b8d5366638be-a4-p0-root-15`（corrected）：“可划叠区或者共管区管理”是困难情形下的权限，不是由国务院决定的单纯程序；国务院决定只是必要时兜底。保留前段权限于action，后段决定放入consequence，并继承第4条前句监管范围语境。
- `external-audit-ff808081777d07c50177b8d5366638be-a5-p1-root-17`（corrected）：“由……安排”是对特定渔场、渔汛和跨海区管理线捕捞作业的行政安排义务；原other泛化，actor仅写国务院，conditions重复整句。
- `external-audit-ff808081777d07c50177b8d5366638be-a6-p0-root-18`（corrected）：本条明确渔政渔港监督管理机构代表国家行使监管权，属于职权配置；原actor误为国务院、modality=other，conditions把主体和动作重复写入。
- `external-audit-ff808081777d07c50177b8d5366638be-a6-p1-root-19`（corrected）：设立海区渔政监督管理机构是国务院渔业行政主管部门的组织义务；原other不宜，conditions不应重复主体和动作。
- `external-audit-ff808081777d07c50177b8d5366638be-a6-p1-root-20`（corrected）：第二分句省略的主体承前为国务院渔业行政主管部门，不是“机构”；“根据需要”是设立条件，不是独立义务模态。
- `external-audit-ff808081777d07c50177b8d5366638be-a7-p0-root-21`（corrected）：有权检查的权利主体是“渔政检查人员”，原actor=人员丢失法定限定；动作、调查阶段及无条件均正确。
- `external-audit-ff808081777d07c50177b8d5366638be-a7-p1-root-22`（corrected）：“合格者方可执行公务”是考核合格的前置程序，不是other；主体应为渔政检查人员，条件应拆出考核机关与合格两项，并继承检查职责语境。
- `external-audit-ff808081777d07c50177b8d5366638be-a8-p0-root-23`（corrected）：义务主体应完整保留“渔业行政主管部门及其所属的渔政监督管理机构”；该主体不是触发条件，原conditions应清空，其余协作监督义务及调查阶段成立。
- `external-audit-ff808081777d07c50177b8d5366638be-a9-p0-root-24`（corrected）：原action正确，但“在……业务指导下”是开展护渔管理工作的条件，不应丢失；actor补全为群众性护渔管理组织。
- `external-audit-ff808081777d07c50177b8d5366638be-a10-p0-root-25`（corrected）：申请义务主体是使用全民所有水面滩涂从事养殖生产的全民所有制单位和集体所有制单位，不是未标明；条件只保留使用全民所有水面滩涂。
- `external-audit-ff808081777d07c50177b8d5366638be-a10-p1-root-26`（corrected）：一县行政区域内水面滩涂的养殖使用证核发权配置给该县人民政府，宜为power；原actor=政府过泛，conditions重复整句。
- `external-audit-ff808081777d07c50177b8d5366638be-a10-p1-root-27`（corrected）：跨县时由有关县协商核发，必要时上级政府决定，是衔接上句的发证程序；actor应具体到有关县人民政府，上级决定放入consequence。
- `external-audit-ff808081777d07c50177b8d5366638be-a11-p0-root-28`（corrected）：“应当视为荒芜”是对特定事实的法律拟制效果，不是义务；主体为领取养殖使用证的单位，两项触发事由应分别保留。
- `external-audit-ff808081777d07c50177b8d5366638be-a12-p0-root-29`（corrected）：保护义务主体条文未明示，保留未标明；原inherited_from自引用本实例，必须清空。其余义务、动作、对象条件和一般阶段成立。
- `external-audit-ff808081777d07c50177b8d5366638be-a13-p0-root-31`（corrected）：“国家”是征用职权来源，不是具体actor_role；本条是征用办理程序。action应去除条号，条件仅保留国家建设征用集体水面滩涂。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p0-root-32`（rejected）：“第十四条　近海渔场与外海渔场的划分：”只是下列地理划分定义的引导句，无独立主体、行为或法律效果；拒绝为独立规范，划分语境由root-33至root-45各自definition承载。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p1-一-33`（corrected）：本项实质是近海渔场范围定义，不是other；action去除序号“一”，无需继承纯标题root-32。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p2-二-34`（corrected）：本句是东海近海渔场的坐标定义；原条件仅写“下列”，并错误继承渤海黄海定义root-33。应以四个基点坐标作为完整条件，不串联继承。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p2-二-35`（corrected）：本句是东海外海渔场坐标定义，四个基点条件承root-34；原“下列”条件无内容，模态other改为definition，action去连接残片。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p2-二-36`（rejected）：“四个基点是：”只是坐标清单引导语，无独立规范效果；四个基点由root-37至root-40分别定义为definition，拒绝本残片。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p3-root-37`（corrected）：坐标项是地理划分定义的组成成员，不是other；action去序号并补足其定义对象，不继承已拒绝的清单引导句root-36。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p4-root-38`（corrected）：坐标项应为definition，action去序号并补定义对象；与前一点是并列坐标，不应串联继承root-37。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p5-root-39`（corrected）：坐标项应为definition，action去序号并补定义对象；不应继承root-38。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p6-root-40`（corrected）：坐标项应为definition，action去序号并补定义对象；不应继承root-39。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p7-三-41`（corrected）：本句是南海近海渔场等深线定义；原条件仅“下列”，且错误继承东海第四基点root-40。应明确两条等深线条件。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p7-三-42`（corrected）：本句为南海外海渔场定义，等深线语境承root-41；模态改为definition，去除空泛“下列”条件。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p7-三-43`（rejected）：“两条等深线是：”只是等深线清单引导语，无独立规范主体或效果；两条等深线由root-44、root-45承载，拒绝本残片。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p8-root-44`（corrected）：等深线项是地理划分定义成员，不是other；action去序号并补定义对象，不继承已拒绝的root-43。
- `external-audit-ff808081777d07c50177b8d5366638be-a14-p9-root-45`（corrected）：等深线项应为definition，action去序号并补定义对象；与root-44并列，不应串联继承。
- `external-audit-ff808081777d07c50177b8d5366638be-a15-p0-root-46`（corrected）：捕捞许可制度是捕捞业准入程序制度，宜为procedure而非other；action去除条号，条件为空。
- `external-audit-ff808081777d07c50177b8d5366638be-a15-p1-root-47`（corrected）：本条是外海、远洋捕捞许可的申请、审核、报批程序；原other泛化、stage=general过宽，conditions重复整句。
- `external-audit-ff808081777d07c50177b8d5366638be-a15-p1-root-48`（corrected）：“从事外海生产的渔船”是受规制对象，义务承担者为其经营者；作业义务属执行阶段，批准的渔期应进入time_scope。
- `external-audit-ff808081777d07c50177b8d5366638be-a15-p1-root-49`（corrected）：禁止主体应为外海生产渔船经营者，不是泛称经营者；与root-48共享外海生产语境，应继承root-48，阶段为执行。
- `external-audit-ff808081777d07c50177b8d5366638be-a15-p2-root-50`（corrected）：本条配置近海大型拖网、围网许可证的批准发放权，宜为power；actor应具体到国务院渔业行政主管部门，阶段为许可决定前。
- `external-audit-ff808081777d07c50177b8d5366638be-a15-p2-root-51`（corrected）：本条是按船网工具控制指标审批近海其他作业许可证的程序；actor应完整到省级渔业行政主管部门，条件只保留作业类别。
- `external-audit-ff808081777d07c50177b8d5366638be-a15-p3-root-52`（corrected）：本条配置内陆水域捕捞许可证批准发放权，modality应为power；actor应具体到县级以上地方渔业行政主管部门，阶段为许可决定前。
- `external-audit-ff808081777d07c50177b8d5366638be-a15-p4-root-53`（corrected）：许可证格式制定权属国务院渔业行政主管部门，宜为power而非other；conditions不应重复整句。
- `external-audit-ff808081777d07c50177b8d5366638be-a16-p0-root-54`（corrected）：禁止主体是外商投资的渔业企业，不是国务院“部门”；“未经……批准”应作为否定条件，地域条件单独保留。
- `external-audit-ff808081777d07c50177b8d5366638be-a17-p0-root-55`（corrected）：主干“不得发放捕捞许可证”应完整承载第（一）至（三）项择一条件；原条件仅“有下列情形之一”。扩展quote至整条，三个列表实例遂作为非独立条件拒绝。
- `external-audit-ff808081777d07c50177b8d5366638be-a17-p1-一-56`（rejected）：本项只是第17条不得发证择一条件，无独立发证主体或规范谓语；已并入root-55 conditions，拒绝以免把条件名称误作独立禁止规范。
- `external-audit-ff808081777d07c50177b8d5366638be-a17-p2-二-57`（rejected）：本项是未按国家规定办理批准手续而制造、更新改造、购置或进口捕捞渔船的触发情形，应并入root-55；原other/国家没有独立规范意义。
- `external-audit-ff808081777d07c50177b8d5366638be-a17-p3-三-58`（rejected）：本项是未按国家规定领取法定证件的触发情形，应并入root-55；原other/国家及序号动作均不当，拒绝为独立规范。
- `external-audit-ff808081777d07c50177b8d5366638be-a18-p0-root-59`（corrected）：首句核心是两类活动免申请捕捞许可证的许可/豁免，不是单纯管理义务；本行保留豁免权限，并把“应当加强管理”作为第二层效果记录，建议工程另拆管理义务。
- `external-audit-ff808081777d07c50177b8d5366638be-a18-p0-root-60`（corrected）：具体管理办法制定主体是县级以上人民政府；原条件截断于“但”，应补足两类活动语境并继承root-59。
- `external-audit-ff808081777d07c50177b8d5366638be-a19-p0-root-61`（corrected）：特殊需要情形下的批准前置义务主体是从事相关捕捞或使用禁用渔具方法的单位个人，不是未标明；三类受规制活动应分别列入条件，阶段为批准前。
- `external-audit-ff808081777d07c50177b8d5366638be-a20-p0-root-62`（corrected）：一般禁止规范成立，但遗漏同条第二句的特定水域经批准例外；扩展quote至整条，将例外写入exceptions并保留其独立权限实例root-63。
- `external-audit-ff808081777d07c50177b8d5366638be-a20-p0-root-63`（corrected）：本句是root-62一般禁止的特定水域批准例外，但“必须经……批准”仍设定批准前置义务，模态应为duty而非permission；主体为电力或鱼鹰捕鱼使用者，priority标exception并继承一般禁止。
- `external-audit-ff808081777d07c50177b8d5366638be-a21-p0-root-64`（corrected）：义务主体应具体到县级以上人民政府渔业行政主管部门；第三条管理权限是确定品种及标准的条件，原conditions为空。
- `external-audit-ff808081777d07c50177b8d5366638be-a21-p0-root-65`（corrected）：“禁止使用或者限制使用的渔具……”是“规定”的宾语，不是对公众的独立禁止；主体承前为县级以上渔业行政主管部门，模态应为duty，并继承root-64。
- `external-audit-ff808081777d07c50177b8d5366638be-a22-p0-root-66`（corrected）：内侧建造人工鱼礁的批准前置义务主体是建造者，不是未标明；阶段为建造批准前，条件保留地域限定。
- `external-audit-ff808081777d07c50177b8d5366638be-a22-p1-root-67`（corrected）：第二款适用于所有建造人工鱼礁情形，不限于禁渔区线内侧；原继承root-66会错误缩窄适用条件，应清空。主体为建造者，阶段为建造执行。
- `external-audit-ff808081777d07c50177b8d5366638be-a23-p0-root-68`（corrected）：一般不得跨县作业的禁止主体是定置渔业从业者，不是未标明；“一般”未附具体例外，不臆造exceptions，阶段为作业执行。
- `external-audit-ff808081777d07c50177b8d5366638be-a23-p0-root-69`（corrected）：限制网桩数量、作业场所和规定禁渔期的主体是县级以上渔业行政主管部门；“其”指root-68定置渔业，应补条件并继承。
- `external-audit-ff808081777d07c50177b8d5366638be-a23-p0-root-70`（corrected）：禁止越出禁渔区线的主体是海洋定置渔业从业者，不是渔业主管部门；补足海洋定置渔业条件，动作保留完整线名。
- `external-audit-ff808081777d07c50177b8d5366638be-a24-p0-root-71`（corrected）：批准、领证和按区域/期间/限额捕捞是连续条件程序；原actor未标明且期间、区域、限额未结构化。本行保留复合程序，建议工程后续拆分批准义务与捕捞执行义务。
- `external-audit-ff808081777d07c50177b8d5366638be-a24-p0-root-72`（corrected）：本条把其他重要经济价值水生动物苗种捕捞批准权的规定权配置给省级渔业行政主管部门，宜为power；条件仅保留苗种范围。
- `external-audit-ff808081777d07c50177b8d5366638be-a25-p0-root-74`（corrected）：培育义务主体是养殖单位，不是未标明；本句是通过自行培育满足养殖需要，并非授权捕捞野生亲体，故删除对root-73的例外式继承。期限与管理制定权分属不同主体，后者暂记consequence并建议另拆。
- `external-audit-ff808081777d07c50177b8d5366638be-a26-p0-root-75`（corrected）：义务主体是任何单位和个人，不是个人；条件应去掉主体，仅保留重点产区直接引水用水，保护措施属执行义务。
- `external-audit-ff808081777d07c50177b8d5366638be-a27-p0-root-76`（corrected）：监测义务主体为各级渔业行政主管部门；监测属于调查/监督阶段，原general改为investigation，条件为空。
- `external-audit-ff808081777d07c50177b8d5366638be-a27-p0-root-77`（corrected）：“渔业环境保护监测网”是纳入行为的对象，不是义务主体；主体承前为各级渔业行政主管部门，应继承root-76。
- `external-audit-ff808081777d07c50177b8d5366638be-a27-p0-root-78`（corrected）：调查处理主体应明确为渔政渔港监督管理部门协同环保部门，不是泛称部门；污染致渔业损失是触发条件，调查阶段正确。
- `external-audit-ff808081777d07c50177b8d5366638be-a28-p0-root-80`（corrected）：这是拆船单位造成渔业资源损害后的赔偿责任的liability，不是procedure；主体应为拆船单位，条件拆为其他水域作业与资源损害，删除与root-79不同适用范围的继承。
- `external-audit-ff808081777d07c50177b8d5366638be-a29-p0-root-81`（rejected）：第29条主干只说明依照《渔业法》第28条罚款按下述规定执行，是处罚清单引导句；具体罚款规范由root-82至root-86承载，拒绝独立penalty以免空泛重复。
- `external-audit-ff808081777d07c50177b8d5366638be-a29-p1-一-82`（corrected）：本项是处罚规范，不是prohibition；原action截断为“捕捞的珍贵水生动物的……”，并丢失炸鱼毒鱼、违反禁渔区禁渔期等触发事由。补全三类择一条件和内陆/海洋两档罚款，阶段为处罚决定。
- `external-audit-ff808081777d07c50177b8d5366638be-a29-p2-二-83`（corrected）：敲䑩作业的罚款规范模态penalty正确，但action残留序号、conditions重复整句；应保留主干处罚依据和敲䑩作业触发条件，阶段为处罚决定。
- `external-audit-ff808081777d07c50177b8d5366638be-a29-p3-三-84`（corrected）：未经批准使用鱼鹰捕鱼的罚款规范应去序号，conditions只保留处罚依据与违法行为，不重复罚款后果；阶段为处罚决定。
- `external-audit-ff808081777d07c50177b8d5366638be-a29-p4-四-85`（corrected）：本项为电力捕鱼罚款规范；action去序号并保留两档海域罚款，conditions删除后果重复，补主干处罚依据。
- `external-audit-ff808081777d07c50177b8d5366638be-a29-p5-五-86`（corrected）：使用不合最小网目尺寸网具的罚款规范应去序号，conditions仅保留处罚依据和违法行为，阶段为处罚决定。
- `external-audit-ff808081777d07c50177b8d5366638be-a30-p0-root-87`（corrected）：本条设定《渔业法》第29条罚款的千元以下适用标准；action去除条号，conditions不再重复整句，阶段为处罚决定而非罚款收缴。
- `external-audit-ff808081777d07c50177b8d5366638be-a31-p0-root-88`（rejected）：第31条主干仅说明依照《渔业法》第30条罚款按下列规定执行，是罚款档次清单引导句；具体规范由root-89至root-91承载，拒绝独立实例。
- `external-audit-ff808081777d07c50177b8d5366638be-a31-p1-一-89`（corrected）：内陆渔业非机动渔船罚款档次应去序号，conditions补《渔业法》第30条处罚依据和船型条件；不继承已拒绝的root-88。
- `external-audit-ff808081777d07c50177b8d5366638be-a31-p2-二-90`（corrected）：本档罚款应去序号并补完整船型条件与主干处罚依据；与root-89是并列档次，不应串联继承。
- `external-audit-ff808081777d07c50177b8d5366638be-a31-p3-三-91`（corrected）：本档罚款应去序号，conditions补处罚依据和海洋渔业机动渔船条件；不应继承root-90。
- `external-audit-ff808081777d07c50177b8d5366638be-a32-p0-root-92`（rejected）：第32条主干仅说明依照《渔业法》第31条罚款按下列规定执行，是处罚档次清单引导句；具体规范由root-93至root-96承载，拒绝独立实例。
- `external-audit-ff808081777d07c50177b8d5366638be-a32-p1-一-93`（corrected）：内陆非机动渔船罚款档次应去序号，conditions补《渔业法》第31条处罚依据和船型条件；不继承已拒绝的root-92。
- `external-audit-ff808081777d07c50177b8d5366638be-a32-p2-二-94`（corrected）：本档罚款应去序号并补完整船型条件和主干处罚依据；与root-93并列，不应串联继承。
- `external-audit-ff808081777d07c50177b8d5366638be-a32-p3-三-95`（corrected）：本档罚款应去序号，conditions补处罚依据和海洋机动渔船条件；不应继承root-94。
- `external-audit-ff808081777d07c50177b8d5366638be-a32-p4-四-96`（corrected）：外海渔船擅入近海的罚款规范应去序号，conditions补主干处罚依据和违法行为；不应继承root-95。
- `external-audit-ff808081777d07c50177b8d5366638be-a33-p0-root-97`（corrected）：原permission只截取“可以并处罚款”，遗漏必须没收违法所得、吊销许可证；应整体为penalty，条件仅保留违法转让或涂改行为，阶段为处罚决定。
- `external-audit-ff808081777d07c50177b8d5366638be-a34-p0-root-98`（corrected）：对船长或单位负责人另处罚款是处罚机关酌定权限，permission成立；actor=未标明因本条未指明处罚机关。条件应保留四项处罚依据及受罚人身份，阶段为决定。
- `external-audit-ff808081777d07c50177b8d5366638be-a35-p0-root-99`（corrected）：本条是法律责任规范，但原conditions把第一触发行为拆成残片又重复整句。应合并为两组择一事由：违反保护义务造成资源损失；围湖造田或未经批准围垦沿海滩涂。
- `external-audit-ff808081777d07c50177b8d5366638be-a36-p0-root-100`（corrected）：原permission只保留可并处罚款，且把被处罚企业当作actor；应整体为penalty，actor因本条未明示处罚机关保留未标明，条件仅保留违反第16条。
- `external-audit-ff808081777d07c50177b8d5366638be-a37-p0-root-101`（corrected）：责令离开/驱逐是渔业行政主管部门或渔政监督管理机构的强制义务；可罚款和没收是并行酌定处罚，不应混入action。本行保留驱逐义务，第二层处罚放入consequence并建议另拆。
- `external-audit-ff808081777d07c50177b8d5366638be-a38-p0-root-102`（corrected）：填发处罚决定书义务主体应完整到渔业行政主管部门或其所属渔政监督管理机构，不是泛称机构；动作、处罚时条件和decision阶段正确。
- `external-audit-ff808081777d07c50177b8d5366638be-a38-p0-root-103`（corrected）：开具凭证并载明许可证是处罚决定/文书环节，不是罚款收缴执行；主体应具体到渔业行政主管部门或其所属渔政监督管理机构。
- `external-audit-ff808081777d07c50177b8d5366638be-a39-p0-root-104`（corrected）：主干是公安机关依治安管理处罚规定处罚的penalty，不是procedure；原条件仅“下列”，应扩展quote并纳入第（一）、（二）项择一行为，列表实例拒绝。
- `external-audit-ff808081777d07c50177b8d5366638be-a39-p0-root-105`（corrected）：刑事责任主体是司法机关（追诉/审判角色），条件是第39条所列行为之一且构成犯罪；原conditions重复后果，阶段general改为review，并继承root-104行为清单。
- `external-audit-ff808081777d07c50177b8d5366638be-a39-p1-一-106`（rejected）：拒绝、阻碍渔政检查人员依法执行职务只是第39条处罚/刑责的触发行为，不是以渔政检查人员为主体的独立规范；已并入root-104、root-105条件，拒绝。
- `external-audit-ff808081777d07c50177b8d5366638be-a39-p2-二-107`（rejected）：偷窃、哄抢或者破坏渔具渔船渔获物只是第39条处罚/刑责的触发行为；原other/人员无独立规范意义，已并入root-104、root-105条件。
- `external-audit-ff808081777d07c50177b8d5366638be-a40-p0-root-108`（corrected）：行政处分责任主体是渔政检查人员，不是泛称人员；所在单位或上级主管部门是处分实施者。条件只保留违法失职行为，阶段为处分决定。
- `external-audit-ff808081777d07c50177b8d5366638be-a40-p0-root-109`（corrected）：刑事责任主体承前为渔政检查人员；条件应承接root-108违法行为并增加构成犯罪，不能把行政处分作为刑责条件，阶段为review。

## 七、需仲裁/工程会商清单

本片无 `needs_legal_review`；以下 medium 项主要是复合规范粒度或未尽主体的工程会商，不是法条真伪或效力争议。

- `external-audit-ff808081777d07c50177b8d5366638be-a3-p2-root-10`：跨行政区域内陆水域渔业存在“协商制定管理办法”与“上一级渔业行政主管部门及其渔政监督管理机构监督管理”两种并列路径；原actor只保留前一路径，conditions又重复整句。本行补全复合主体并仅保留地域对象条件，建议工程后续按两种路径拆分。
- `external-audit-ff808081777d07c50177b8d5366638be-a4-p0-root-15`：“可划叠区或者共管区管理”是困难情形下的权限，不是由国务院决定的单纯程序；国务院决定只是必要时兜底。保留前段权限于action，后段决定放入consequence，并继承第4条前句监管范围语境。
- `external-audit-ff808081777d07c50177b8d5366638be-a18-p0-root-59`：首句核心是两类活动免申请捕捞许可证的许可/豁免，不是单纯管理义务；本行保留豁免权限，并把“应当加强管理”作为第二层效果记录，建议工程另拆管理义务。
- `external-audit-ff808081777d07c50177b8d5366638be-a24-p0-root-71`：批准、领证和按区域/期间/限额捕捞是连续条件程序；原actor未标明且期间、区域、限额未结构化。本行保留复合程序，建议工程后续拆分批准义务与捕捞执行义务。
- `external-audit-ff808081777d07c50177b8d5366638be-a25-p0-root-74`：培育义务主体是养殖单位，不是未标明；本句是通过自行培育满足养殖需要，并非授权捕捞野生亲体，故删除对root-73的例外式继承。期限与管理制定权分属不同主体，后者暂记consequence并建议另拆。
- `external-audit-ff808081777d07c50177b8d5366638be-a37-p0-root-101`：责令离开/驱逐是渔业行政主管部门或渔政监督管理机构的强制义务；可罚款和没收是并行酌定处罚，不应混入action。本行保留驱逐义务，第二层处罚放入consequence并建议另拆。

另需会商：第29—32条罚款的处罚机关条文未明示，本轮保守保留 `actor_role=未标明`，不臆造具体机关；第18条“加强管理”的主体依同条“县级以上人民政府制定具体管理办法”语境处理，但严格文本解释仍可能要求另拆管理义务实例。

## 八、校验与限制

- JSONL 共 **100** 行，`norm_id` 100/100 唯一且与输入顺序一致；verdict 分布为 confirmed_correct=4、corrected=85、rejected=11、needs_legal_review=0。
- 85 个 corrected 行均含完整 corrected_template 与 corrected_applicability；confirmed_correct/rejected 行修正对象均为 null。
- 85 个 corrected_template.id 均唯一；所有 corrected_inherited_from 目标均存在、非自引用且未被拒绝。
- 只复核分配的100个实例，不推断全库错误率；未修改 inventory、黄金集、源码或 Lean 文件。
