# norm-c248 规范实例复核报告

复核对象：`reviews/round2/norm-review/slices-compact/norm-c248.jsonl`，共 **100** 个规范实例，覆盖《中华人民共和国湿地保护法》第34—65条（76条）与《中华人民共和国工会法》第1—10条（24条）。

## 一、范围、方法与证据

- 逐条比对 slice、`data/semantic/inventory_v2.json` 对应实例及两份 `data/normalized/<document-id>.json` 条文；100/100 的 slice 字段与 inventory 对应记录一致。
- 100/100 原 quote 均为对应 normalized 条文的逐字连续子串；无截断、拼接或版本差异，故本批 `corrected_quote` 均为 null。
- 100/100 均为 `region=main`、`table={}`；不存在表格元数据错误。两份 legal-experts 报告均未直接涉及这两部法律，但本片复现了其揭示的同类问题：主体泛化或倒置、条号/项号残留、整句重复入条件、条件跨句误继承、法律后果充当动作、列表项主体错标、阶段误标。
- 官方文本来源：国家法律法规数据库。湿地保护法：<https://flk.npc.gov.cn/detail?id=ff8081817d99a651017deb6fd24533af>；工会法：<https://flk.npc.gov.cn/detail?id=ff8081817f072a2e017f0ae1a7f600f0>。
- 本报告与同名 JSONL 只写入 `reviews/round2/norm-review/results/`，未修改 inventory、黄金集、normalized 原文、源码或 Lean 文件。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 4 |
| corrected | 95 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 97 |
| medium | 3 |
| low | 0 |

修正字段分布（仅 corrected，同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 35 |
| actor_role | 86 |
| action_key | 77 |
| stage | 19 |
| conditions | 77 |
| exceptions | 3 |
| time_scope | 1 |
| inherited_from | 20 |
| consequence | 22 |
| quote | 0 |
| table | 0 |

## 三、关键法律判断

1. **禁止规范的主体与条件**：第34条第4款、第35条第3款的无主体禁止句不能沿用上一款政府或上一句建设项目条件；本片保留“未标明”，没有凭空造出义务主体。
2. **例外进入适用范围**：第35条第3款“因防灾减灾需要的除外”完整进入 exceptions；第57条第2款以“违反本法规定”为要件，故第158、159号实例同步保留该但书例外。
3. **法律责任的主体与后果分离**：第52—60条处罚对象均为相应违法行为人，处罚机关进入 consequence；加重分支（root-147/149/151/154/156/159/164）继承基础违法情形。
4. **阶段**：第45—49条监督检查维持 investigation；第52条强制执行、第53条责令恢复、第60条处罚及第62条治安/刑事责任归 execution或decision；第65条施行日期为 effect。
5. **定义与标题**：第63条“本法下列用语的含义：”是纯列表标题，予以拒绝；两个定义项不继承该标题，第二个定义也不继承第一个定义。
6. **工会法职责**：第2、3、5—9条的“代表、维护、组织、教育、服务、保护”等应表达为工会职责或义务，不能因句型陈述化而一律标 other；第3条劳动者权利为 right，第4条章程抵触禁令主体为工会会员全国代表大会。

## 四、拆分、合并与拒绝建议

- **现有拆分正确，应予保留**：第34条第4款三项禁止（root-98/99/100）、第40条修复与本地树种义务（root-116/117）、第47条配合与不得拒绝阻碍（root-134/135）、第54/56/57条基础处罚与严重结果分支、第62条治安处罚与刑事责任分支。
- **复合义务可保留但建议工程拆分**：第35条第1款“制定规划+采取保护措施”、第36条第2款两类财政动作、第43条第2款“验收+公开”。本批不新增行，保留完整复合动作并在 evidence 提示。
- **本引文漏拆**：工会法第4条第2款（root-8）同时含“制定/修改章程”和“章程不得抵触宪法法律”。本实例只覆盖禁止部分，建议另立制定/修改章程的 power/duty 实例。
- **拒绝**：仅 root-168（第63条定义列表标题）无独立规范内容。

## 五、逐条结果

| # | norm_id | 裁决 | 置信度 | 主要依据 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8081817d99a651017deb6fd24533af-a34-p2-root-97` | corrected | medium | 原quote与normalized连续原文逐字一致，region=main、table={}。义务由相关建设项目的实施主体承担，不是国家；原条件误把完整触发句写成条件尚可，但actor错。条件拆为水文情势改变与较大影响两个累积要件。 |
| 2 | `external-audit-ff8081817d99a651017deb6fd24533af-a34-p3-root-98` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本项是独立禁止规范；原actor“国家”错误，且错误继承上一句建设项目影响条件。本条未明示禁止对象，保留未标明。 |
| 3 | `external-audit-ff8081817d99a651017deb6fd24533af-a34-p3-root-99` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。与挖塘、投放种植并列的独立禁止规范；删除不属于本句的建设项目水文条件，actor不得为国家。 |
| 4 | `external-audit-ff8081817d99a651017deb6fd24533af-a34-p3-root-100` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本项规范对象是危害红树林物种的投放、种植；原条件属于上一句，actor“国家”亦错误。 |
| 5 | `external-audit-ff8081817d99a651017deb6fd24533af-a34-p3-root-101` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。这是科研、医药或保护需要下办理相关手续的条件性义务，不是国家义务；原条件基本正确，主体须改。 |
| 6 | `external-audit-ff8081817d99a651017deb6fd24533af-a35-p0-root-102` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体应完整保留“泥炭沼泽湿地所在地”；主体短语不是适用条件。规划编制与保护措施可在工程上拆为两项关联义务。 |
| 7 | `external-audit-ff8081817d99a651017deb6fd24533af-a35-p1-root-103` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本句未明示列入名录的主体，不能沿用上一款泥炭沼泽湿地所在地政府；重要湿地标准是真实适用条件。 |
| 8 | `external-audit-ff8081817d99a651017deb6fd24533af-a35-p2-root-104` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本句禁止开采泥炭或擅自开采地下水；原actor沿用上一款错误，重要湿地标准条件亦不属于本句。 |
| 9 | `external-audit-ff8081817d99a651017deb6fd24533af-a35-p2-root-105` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主规则是禁止向外排放，防灾减灾需要是但书例外；action_key不应吞并例外，exceptions不应只写“除外”，主规则priority不应标为exception。 |
| 10 | `external-audit-ff8081817d99a651017deb6fd24533af-a36-p0-root-106` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。“建立……制度”是国家承担的设立义务，不是无模态other；action_key残留条号。 |
| 11 | `external-audit-ff8081817d99a651017deb6fd24533af-a36-p1-root-107` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是国务院和省级人民政府并列，原仅写国务院不完整；两款财政动作可保留为复合义务。 |
| 12 | `external-audit-ff8081817d99a651017deb6fd24533af-a36-p2-root-108` | confirmed_correct | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本条是国家鼓励地区间生态保护补偿的鼓励性规范，other可接受；主体、行为、阶段及空条件/例外均与原文一致。 |
| 13 | `external-audit-ff8081817d99a651017deb6fd24533af-a36-p3-root-109` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。补偿义务主体是县级以上人民政府；原条件把主体写入条件，且未清楚分离公益需要与损害结果。 |
| 14 | `external-audit-ff8081817d99a651017deb6fd24533af-a37-p0-root-110` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体应写明县级以上人民政府，action_key不应含条号；其余义务内容完整。 |
| 15 | `external-audit-ff8081817d99a651017deb6fd24533af-a37-p1-root-111` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本款虽无“应当”，但承接上款并规定政府修复职责，应标duty而非other；整句不是适用条件。 |
| 16 | `external-audit-ff8081817d99a651017deb6fd24533af-a38-p0-root-112` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。义务主体是县级以上人民政府，不是动词“组织”；组织开展湿地保护与修复是适用前提。 |
| 17 | `external-audit-ff8081817d99a651017deb6fd24533af-a39-p0-root-113` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。具备恢复条件是适用前提，应进入conditions；action_key保留科学论证和恢复功能，不再吞并条件对象。 |
| 18 | `external-audit-ff8081817d99a651017deb6fd24533af-a39-p1-root-114` | confirmed_correct | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体、duty模态、按照湿地保护规划采取系列措施并增强生态与碳汇功能的动作、general阶段及空条件/例外均正确。 |
| 19 | `external-audit-ff8081817d99a651017deb6fd24533af-a39-p2-root-115` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本句未明示禁止对象，不能沿用上一款县级以上地方人民政府；禁止建设人工湿地的违法占用行为。 |
| 20 | `external-audit-ff8081817d99a651017deb6fd24533af-a40-p0-root-116` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体须含红树林湿地所在地；主体不是条件。动作末尾原多出“修复”残片，应去除；本地树种义务已由root-117单独成例。 |
| 21 | `external-audit-ff8081817d99a651017deb6fd24533af-a40-p0-root-117` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。这是修复红树林湿地时的独立义务；主体应具体化，并补修复适用范围，不以主体短语作条件。 |
| 22 | `external-audit-ff8081817d99a651017deb6fd24533af-a41-p0-root-118` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体应完整保留泥炭沼泽湿地所在地；原conditions只是主体重复。 |
| 23 | `external-audit-ff8081817d99a651017deb6fd24533af-a42-p0-root-119` | confirmed_correct | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本句确实未明示编制方案主体，未标明可接受；duty、编制湿地修复方案、general阶段及空条件/例外均正确。 |
| 24 | `external-audit-ff8081817d99a651017deb6fd24533af-a42-p1-root-120` | corrected | medium | 原quote与normalized连续原文逐字一致，region=main、table={}。报送批准主体是修复重要湿地并编制方案的主体，条文未直接具名，故继承root-119；方案是适用对象，主体不标未标明。 |
| 25 | `external-audit-ff8081817d99a651017deb6fd24533af-a42-p1-root-121` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体应明确为林业草原主管部门，而非泛称部门；条件只保留批准前这一时点。 |
| 26 | `external-audit-ff8081817d99a651017deb6fd24533af-a43-p0-root-122` | confirmed_correct | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本句未明示修复主体，未标明可接受；按照经批准方案修复的义务、general阶段及空条件/例外均正确。 |
| 27 | `external-audit-ff8081817d99a651017deb6fd24533af-a43-p1-root-123` | corrected | medium | 原quote与normalized连续原文逐字一致，region=main、table={}。验收合格与依法公开是修复完成后的复合义务；主体为修复主体，继承root-122，而不是未标明。 |
| 28 | `external-audit-ff8081817d99a651017deb6fd24533af-a43-p1-root-124` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是省级以上人民政府林业草原主管部门；本句独立规定后期管理监测，不应机械继承上一句“重要湿地修复完成后”条件。 |
| 29 | `external-audit-ff8081817d99a651017deb6fd24533af-a44-p0-root-125` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。责任主体是违法行为人，不是未标明；违法活动与湿地破坏是累积条件，原条件混入主体。 |
| 30 | `external-audit-ff8081817d99a651017deb6fd24533af-a44-p0-root-126` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体变更后由债权债务承继主体承担修复义务，模态为duty；原other、未标明及整句条件均不妥。 |
| 31 | `external-audit-ff8081817d99a651017deb6fd24533af-a44-p1-root-127` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。政府组织实施修复是法定替代义务，不是other；两个触发情形应进入条件，动作只保留组织实施修复。 |
| 32 | `external-audit-ff8081817d99a651017deb6fd24533af-a45-p0-root-128` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。监督检查与查处主体是六类县级以上主管部门，泛称部门丢失法定主体范围。 |
| 33 | `external-audit-ff8081817d99a651017deb6fd24533af-a46-p0-root-129` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。“有权采取下列措施”是可独立成规范的法律权力主干，不应拒绝；主体应为六类主管部门，“下列”不是条件。 |
| 34 | `external-audit-ff8081817d99a651017deb6fd24533af-a46-p1-一-130` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。列表项是主管部门的法定检查权力，不是个人义务；去除项号，主体继承第四十六条主干。 |
| 35 | `external-audit-ff8081817d99a651017deb6fd24533af-a46-p2-二-131` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。现场检查是主管部门权力；原other、个人主体、“下列”条件和项号均错误。 |
| 36 | `external-audit-ff8081817d99a651017deb6fd24533af-a46-p3-三-132` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。查阅复制与封存是主管部门的复合检查权力；去除项号并继承主干，不把整句作为条件。 |
| 37 | `external-audit-ff8081817d99a651017deb6fd24533af-a46-p4-四-133` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。查封扣押是主管部门的法定权力，不是个人行为；去除项号并继承第四十六条主干。 |
| 38 | `external-audit-ff8081817d99a651017deb6fd24533af-a47-p0-root-134` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。配合义务主体是有关单位和个人，不能只写个人；条件是主管部门依法履职。 |
| 39 | `external-audit-ff8081817d99a651017deb6fd24533af-a47-p0-root-135` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。禁止拒绝阻碍的主体是有关单位和个人；动作补足监督检查对象，条件与root-134相同。 |
| 40 | `external-audit-ff8081817d99a651017deb6fd24533af-a48-p0-root-136` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是国务院林业草原主管部门，不是国务院本身。 |
| 41 | `external-audit-ff8081817d99a651017deb6fd24533af-a48-p0-root-137` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是省级政府林业草原主管部门，不是省级政府本身。 |
| 42 | `external-audit-ff8081817d99a651017deb6fd24533af-a48-p1-root-138` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体为县级林业草原主管部门和有关部门，泛称部门不准确。 |
| 43 | `external-audit-ff8081817d99a651017deb6fd24533af-a48-p2-root-139` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体包括各级人民政府及其有关部门，不能仅标部门。 |
| 44 | `external-audit-ff8081817d99a651017deb6fd24533af-a49-p0-root-140` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。这是国家实行目标责任制并纳入绩效评价的制度义务，不是other；action_key去除条号。 |
| 45 | `external-audit-ff8081817d99a651017deb6fd24533af-a49-p1-root-141` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体应明确为省级以上林业草原主管部门；条件只保留问题突出、保护不力、群众反映强烈，不混入主体。 |
| 46 | `external-audit-ff8081817d99a651017deb6fd24533af-a50-p0-root-142` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。条文未明示实施纳入审计的主体，保留未标明；动作应带上“湿地的保护、修复和管理情况”对象，不能只留“纳入”。 |
| 47 | `external-audit-ff8081817d99a651017deb6fd24533af-a51-p0-root-143` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。责任承担者是直接负责的主管人员和其他直接责任人员；主管部门的发现举报、不查处及其他渎职行为是触发条件，处分是后果。 |
| 48 | `external-audit-ff8081817d99a651017deb6fd24533af-a52-p0-root-144` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。处罚对象是擅自占用国家重要湿地的违法行为人，处罚机关是林业草原等主管部门；动作应为违法行为，完整处罚包进入consequence。 |
| 49 | `external-audit-ff8081817d99a651017deb6fd24533af-a52-p0-root-145` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。这是处罚决定后的强制执行程序，阶段应为execution而非decision；条件是停止建设或逾期拆除的并列触发情形，并继承root-144基础处罚。 |
| 50 | `external-audit-ff8081817d99a651017deb6fd24533af-a53-p0-root-146` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本条是占用重要湿地后不恢复、重建的行政处罚，不是一般程序；主体为违法者，责令恢复是后果，阶段为decision。 |
| 51 | `external-audit-ff8081817d99a651017deb6fd24533af-a53-p0-root-147` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。这是逾期未改正后的代履行、费用承担与罚款加重后果；应继承root-146的基础违法情形，不能只把整句抄为条件。 |
| 52 | `external-audit-ff8081817d99a651017deb6fd24533af-a54-p0-root-148` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。处罚对象是开垦填埋自然湿地的违法者；动作去除条号并保留违法行为，停止、修复、没收和罚款进入consequence。 |
| 53 | `external-audit-ff8081817d99a651017deb6fd24533af-a54-p0-root-149` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。国家重要湿地是加重处罚条件，不是处罚主体；应继承root-148基础违法，另加并处罚款后果。 |
| 54 | `external-audit-ff8081817d99a651017deb6fd24533af-a54-p1-root-150` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是排干或截断水源的违法者，不是政府；完整处罚包应进入consequence，动作只保留违法行为。 |
| 55 | `external-audit-ff8081817d99a651017deb6fd24533af-a54-p1-root-151` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。严重后果是root-150基础违法之上的加重条件；本项只新增并处五十万至一百万元罚款，并应继承基础情形。 |
| 56 | `external-audit-ff8081817d99a651017deb6fd24533af-a55-p0-root-152` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。这是转致《生物安全法》等处理处罚的法律责任规范，不是程序；“法律”不是主体，主体是引进或放生外来物种的违法者。 |
| 57 | `external-audit-ff8081817d99a651017deb6fd24533af-a56-p0-root-153` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。处罚对象是红树林挖塘违法者；动作去除条号，停止、修复和按面积罚款进入consequence。 |
| 58 | `external-audit-ff8081817d99a651017deb6fd24533af-a56-p0-root-154` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。树木毁坏是挖塘处罚的加重结果，补种及株数计算是处罚后果，不是一般程序；应继承root-153基础违法。 |
| 59 | `external-audit-ff8081817d99a651017deb6fd24533af-a56-p1-root-155` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。处罚对象是投放、种植妨碍生长物种的违法者；动作与条件分离，停止清理和罚款进入consequence。 |
| 60 | `external-audit-ff8081817d99a651017deb6fd24533af-a56-p1-root-156` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。严重后果是root-155基础违法之上的加重条件；本项是十万至一百万元罚款，应继承基础情形。 |
| 61 | `external-audit-ff8081817d99a651017deb6fd24533af-a57-p0-root-157` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。处罚对象是采挖泥炭的违法者，不是国家或政府；动作保留违法行为，完整处罚包进入consequence。 |
| 62 | `external-audit-ff8081817d99a651017deb6fd24533af-a57-p1-root-158` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是向外排水的违法者；第35条第3款的防灾减灾但书通过“违反本法规定”进入本处罚适用例外，应保留。 |
| 63 | `external-audit-ff8081817d99a651017deb6fd24533af-a57-p1-root-159` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。情节严重是root-158基础违法之上的加重条件；继承基础情形及防灾减灾例外，本项新增并处罚款。 |
| 64 | `external-audit-ff8081817d99a651017deb6fd24533af-a58-p0-root-160` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是未按方案修复并造成破坏的违法者；违法情形与损害结果进入条件，责令改正和罚款进入consequence。 |
| 65 | `external-audit-ff8081817d99a651017deb6fd24533af-a59-p0-root-161` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。这是主管部门在两种不履行修复情形下委托他人代为履行的执行程序；费用承担是后果，原整句条件应拆解。 |
| 66 | `external-audit-ff8081817d99a651017deb6fd24533af-a59-p0-root-162` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。违法者丧失修复能力时由政府替代实施修复，是duty而非other；破产等丧失能力是条件。 |
| 67 | `external-audit-ff8081817d99a651017deb6fd24533af-a60-p0-root-163` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。拒绝阻碍监督检查的处罚阶段应为execution，不是investigation；主体是违法者，罚款为后果。 |
| 68 | `external-audit-ff8081817d99a651017deb6fd24533af-a60-p0-root-164` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。“可以责令停产停业整顿”是情节严重时的酌定处罚后果，不是一般权限；继承root-163基础违法。 |
| 69 | `external-audit-ff8081817d99a651017deb6fd24533af-a61-p0-root-165` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。权利主体是国家规定的机关或法律规定的组织，不是国家泛称；违法与生态损害是请求修复赔偿的前提。 |
| 70 | `external-audit-ff8081817d99a651017deb6fd24533af-a62-p0-root-166` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。这是治安管理处罚后果，不是other；公安机关是处罚主体，阶段应为execution。 |
| 71 | `external-audit-ff8081817d99a651017deb6fd24533af-a62-p0-root-167` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。刑事责任主体是犯罪行为人，不是公安机关；“构成犯罪”是条件，追究刑责是后果，且与治安处罚是并列分支。 |
| 72 | `external-audit-ff8081817d99a651017deb6fd24533af-a63-p0-root-168` | rejected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。“本法下列用语的含义：”仅是定义列表标题，无独立规范谓语；应拒绝，后续两个定义项不继承该标题。 |
| 73 | `external-audit-ff8081817d99a651017deb6fd24533af-a63-p1-一-169` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。定义模态与未标明主体可接受；去除项号，定义全文不是适用条件，且不继承已拒绝的列表标题。 |
| 74 | `external-audit-ff8081817d99a651017deb6fd24533af-a63-p2-二-170` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。去除项号与整句条件；本定义独立，不应继承前一个定义项root-169。 |
| 75 | `external-audit-ff8081817d99a651017deb6fd24533af-a64-p0-root-171` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。制定湿地保护具体办法的权限主体是所列省级和设区的市、自治州，不是未标明；主体不是条件。 |
| 76 | `external-audit-ff8081817d99a651017deb6fd24533af-a65-p0-root-172` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。施行日期是法律效果规范，模态应为effect；action_key去除条号，time_scope应保留完整生效日而非拆成三段。 |
| 77 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a1-p0-root-1` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。依据normalized元数据，本法由全国人民代表大会通过；立法目的不是适用条件，action_key不应含条号和目的全文。 |
| 78 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a2-p0-root-2` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本句界定工会性质与地位，应标definition；主体是工会，定义全文不是条件，并去除条号。 |
| 79 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a2-p1-root-3` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。代表和维护职工权益是工会义务，不是other；主体应为中华全国总工会及其各工会组织，整句不是条件。 |
| 80 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a3-p0-root-4` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。权利主体是符合条件的劳动者，不是企业；模态应为right，主体资格与非歧视条件进入conditions，动作去除条号。 |
| 81 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a3-p0-root-5` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。禁止主体是任何组织和个人，不能只写个人；动作补足对象，并继承root-4的劳动者依法参加组织工会情形。 |
| 82 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a3-p1-root-6` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是工会，不是企业；依法维护参加组织工会权利是义务，整句不是条件。 |
| 83 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a4-p0-root-7` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。义务主体是工会，不是未标明；action_key内容完整，保留复合义务。 |
| 84 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a4-p1-root-8` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本引文含两项规范：全国代表大会制定/修改章程，以及章程不得抵触宪法法律。本实例覆盖禁止部分，主体应为全国代表大会，不继承root-7；制定/修改章程应另立实例。 |
| 85 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a4-p2-root-9` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。国家保护工会合法权益是法定义务，不是other；整句不是适用条件。 |
| 86 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a5-p0-root-10` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是工会，不是组织；本项为工会职责义务，去除条号与整句条件。 |
| 87 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a5-p0-root-11` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。协助政府的主体仍是工会，不是政府；本句承接root-10，应继承同一主体，整句不是条件。 |
| 88 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a6-p0-root-12` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本条明确工会基本职责，模态应为duty；主体是工会，动作不应含条号，职责陈述不是条件。 |
| 89 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a6-p0-root-13` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是工会；这是履职义务，不是other，整句不是条件。与root-12无必须继承的适用条件。 |
| 90 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a6-p1-root-14` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是工会；原条件来自上一句但不构成必要条件，动作保留完整，不继承root-13。 |
| 91 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a6-p2-root-15` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是工会，不是“法律”；程序模态可保留，整句不是条件，动作完整。 |
| 92 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a6-p3-root-16` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本句是工会工作体系和服务义务，不是definition；主体是工会，整句不是条件。 |
| 93 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a7-p0-root-17` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是工会；动员组织职工和完成任务是职责义务，不是other，去除条号与整句条件。 |
| 94 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a7-p0-root-18` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本句继续履行工会教育职责，主体为工会；继承root-17，整句不是条件。 |
| 95 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a8-p0-root-19` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是工会；系列建设、维护与造就动作是职责义务，不是other，去除条号与整句条件。 |
| 96 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a9-p0-root-20` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是中华全国总工会；原则是行为方式而非条件，动作去除条号，模态为duty。 |
| 97 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a10-p0-root-21` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是工会各级组织；组织建设规则更适合作duty，去除条号，民主集中制是行为原则。 |
| 98 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a10-p1-root-22` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。本句确立委员会产生的民主程序，主体为选举机关会员大会或会员代表大会；不是泛称组织，动作补足产生对象。 |
| 99 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a10-p1-root-23` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。禁止对象是企业主要负责人的近亲属，不是企业；该身份已写入actor，不必重复为条件。 |
| 100 | `external-audit-ff8081817f072a2e017f0ae1a7f600f0-a10-p2-root-24` | corrected | high | 原quote与normalized连续原文逐字一致，region=main、table={}。主体是各级工会委员会，不是企业；原“企业主要负责人近亲属”条件与义务无关，应删除，动作完整。 |

## 六、结论

100条全覆盖：confirmed_correct 4，corrected 95，rejected 1，needs_legal_review 0。全部原引文准确、无表格问题；主要缺陷在主体、条件/例外、动作与法律后果的边界以及少数模态和阶段。
