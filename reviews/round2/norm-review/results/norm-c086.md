# norm-c086 逐条规范复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c086.jsonl](<reviews/round2/norm-review/slices-compact/norm-c086.jsonl>) 的100个实例，对应《中华人民共和国公司法》（2023）第68—95条。
- 核对依据：[company-law-2023.json](<data/normalized/company-law-2023.json#L852-L1207>) 第68—95条全文、[inventory_v2.json](<data/semantic/inventory_v2.json>) 中相应100条记录，以及 [major-defects.md](<reviews/legal-experts/major-defects.md>) / [major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) / [skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。
- 两份专家报告未列出本切片的独立major候选；碎片报告所列公司法第62条等误隔离不在第68—95条。本片100条均为`region=main`、`table={}`，无需恢复表格或附件规范。
- 100/100原引文与inventory span.quote一致，且为normalized对应条文的连续原文；`corrected_quote`仅用于收窄到被修正分句，未创造新文本。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff8081818c9108eb018cb6922f750c07>)（URL取自normalized元数据）。normalized标记`official_status=有效`、`effective=2024-07-01`。

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 3 |
| corrected | 94 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 90 |
| medium | 10 |
| low | 0 |

94条corrected的字段修正数如下（同一实例可涉及多个字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 50 |
| actor_role | 86 |
| action_key | 70 |
| stage | 8 |
| conditions | 77 |
| exceptions | 6 |
| time_scope | 12 |
| inherited_from | 35 |
| consequence | 14 |
| priority | 5 |

## 二、主要复核结论

1. **主体错标**：董事、监事、董事长、副董事长、经理、出席会议董事/监事、职工、股东、转让人/受让人、发起人等具体主体替换泛称“公司”“人员”“未标明”；第88条责任主体区分为转让人与转让人/受让人。
2. **模态重分类**：组织人数、会议记录、通知义务归duty；会议人数、表决、选举、协商购买比例归procedure；监事会职权及调查、聘请、要求报告归power；监事列席/质询和受让人主张股东权利归right；监事任期和设立方式定义归definition；逾期不行权、免表决、章程另定归effect；补充/连带/单独责任归liability。
3. **条件与例外**：删除“下列”“整句复述”“主体尾部”等伪条件；第68条300人以上职工代表义务的监事会例外、第76条第69/83条例外、第73/81条法律另定例外进入exceptions并标priority=exception；第88条受让人不知情、第90条章程另定则作为独立exception规则继承主干并标priority=exception。
4. **期间与阶段**：第70/77条就任前继续履职、第81条每年度一次、第84/85条通知后不行权期间、第89条六十日协商与九十日起诉、第89条六个月转让/注销均补全起算点；诉讼、调查、通知、执行与一般组织法阶段分别处理。
5. **拆分、合并与拒绝**：第68条人数义务与职工代表权限、第74条设经理许可与聘任程序、第84/85条通知义务与优先购买权、第78条复合职权等保留在单行并提示工程拆分；第89条三项纯触发条件拒绝独立成例，已并入root-313的择一conditions。第95条第（一）项作为章程载明义务的继承实例保留。
6. **同文异义实例**：第70条root-242/243分别承载书面通知/生效与继续履职；第73条root-253/254分别承载记录作成与签名；第76条root-262/263分别承载组成义务与比例禁止；第80条root-284/285分别承载提供义务与妨碍禁止；第81条root-290/291分别承载记录与签名；第92条root-325/326分别承载人数与住所要求，均非重复。

## 三、需工程修复清单

### P0：规范身份、主体与责任触发条件

1. 落实3条拒绝：将`company-law-2023-a89-p1-一-314`、`company-law-2023-a89-p2-二-315`、`company-law-2023-a89-p3-三-316`从独立norms移除，把三项择一条件并入`company-law-2023-a89-p0-root-313`。
2. 修正第88条：root-310为转让人补充责任，root-311为转让人与受让人连带责任，root-312为受让人不知道且不应当知道时转让人单独担责；不得丢失否定词与“出资不足范围”。
3. 修正第76条例外作用域：root-260的exceptions具体指向第69条审计委员会与第83条小型/少股东公司替代；root-261至root-266以“公司设监事会”为条件并继承root-260。
4. 修正第70/77条继续履职：root-241/271主体为原董事/原监事，root-243继承root-241，不能把辞任生效与继续履职混为同一义务。

### P1：动作、条件、继承与quote/span同步

1. 清除动作键中的条号、项号、连接词残片与整句复述；尤其修复root-232、root-239、root-262、root-286、root-325等截断动作。
2. 列表项直接继承chapeau：第78条七项继承root-272，第95条第（一）项继承root-330；不得串接上一列表项或把“下列”当条件。
3. 对提供`corrected_quote`的行同步收窄span并重算quote_sha256；未提供者保持原span。所有table metadata维持`{}`。
4. 按corrected_template的modality、actor、stage、conditions、exceptions、action_key重建模板id，避免沿用旧错误模板身份。

### P2：建议的后续拆分（不改变本轮100条覆盖）

- root-232：董事会三人以上义务与职工代表许可。
- root-237：设置审计委员会许可与行使监事会职权/不设监事会效果。
- root-255：设经理许可与董事会聘任/解聘程序。
- root-265：设一名主席义务与全体监事过半数选举程序。
- root-276：提议临时股东会权与董事会不履职时召集主持权。
- root-282：聘请会计师事务所权限与公司承担费用义务。
- root-296、root-301：转让股东/法院通知义务与其他股东优先购买权。
- root-307：注销原证明、签发出资证明、修改章程及股东名册可拆为三个duty。

## 四、需仲裁清单（无needs_legal_review）

本片100条均可依仓内官方条文确定法律含义，故`needs_legal_review=0`。以下10条为medium confidence，属于复合规范拆分或省略主体的建模口径，不是实体法疑义：

| norm_id | 需确认的建模口径 |
|---|---|
| `company-law-2023-a68-p0-root-232` | 第68条首句同时包含“董事会成员为三人以上”的组织义务与“可以有公司职工代表”的权限。原实例仅保留后者，漏掉法定最低人数；本行先承载人数义务，职工代表权限宜另立实例。 |
| `company-law-2023-a69-p0-root-237` | 第69条前句授予设置审计委员会的许可，并以章程规定为条件；“行使监事会职权、不设监事会或者监事”是伴随法律效果。原条件缺失，单行保留复合规范，后续可拆权限与效果。 |
| `company-law-2023-a74-p0-root-255` | 第74条首句前段是公司设经理的许可，后段是董事会聘任/解聘程序。原行把两者揉成权限动作；本行保留许可并把聘任解聘效果放入consequence，后续宜另立程序实例。 |
| `company-law-2023-a76-p2-root-265` | 第76条第三款前段同时规定一名主席的设置与全体监事过半数选举程序；单行以选举程序承载“一名”组成要求，后续可在工程层拆为组成义务与选举程序。 |
| `company-law-2023-a78-p2-二-274` | 第78条第（二）项包含监督权与针对违反法律、行政法规、公司章程或者股东会决议人员的解任建议权；原actor=人员把监督对象当作主体。单行保留复合职权，后续可拆为两个power。 |
| `company-law-2023-a78-p4-四-276` | 第78条第（四）项含提议权与董事会不履职时的召集主持权；后一权限有其自身触发条件，不能把整句复述为条件。单行保留复合职权，后续宜拆分。 |
| `company-law-2023-a79-p1-root-282` | 第79条第二款后句包括监事会聘请职权与公司承担费用效果；原公司主体、动作混入费用及缺失继承均应修正。单行以power承载聘请，费用效果放入consequence，后续宜另例。 |
| `company-law-2023-a84-p1-root-296` | 第84条第二款前段是转让股东的书面通知义务，后段是其他股东的优先购买权。原公司主体和混合动作不准确；本行承载通知义务并把优先购买权效果放入consequence，后续宜另立right。 |
| `company-law-2023-a85-p0-root-301` | 第85条前段是人民法院通知义务，后段是其他股东优先购买权。原动作把两者合并；本行承载通知义务并把优先购买权效果放入consequence，后续宜另立right。 |
| `company-law-2023-a91-p0-root-322` | 第91条首句允许设立股份有限公司时采取发起设立或募集设立；原公司主体过泛，条件缺失。设立方式选择主体在条文中省略，本稿按组织法主题补为股份有限公司，置信度medium。 |

## 五、100条逐条裁决

完整修正模板、适用性、quote、继承、证据与官方URL见 [norm-c086.jsonl](<reviews/round2/norm-review/results/norm-c086.jsonl>)。下表顺序与输入一致。

| # | norm_id | 条 | 裁决 | 置信度 | 复核结论 |
|---:|---|---:|---|---|---|
| 1 | `company-law-2023-a68-p0-root-232` | 68 | corrected | medium | duty / 有限责任公司 / 使董事会成员为三人以上。第68条首句同时包含“董事会成员为三人以上”的组织义务与“可以有公司职工代表”的权限。原实例仅保留后者，漏掉法定最低人数；本行先承载人数义务，职工代表权限宜另立实例。 核对：normalized第68条与inventory span 0-37逐字一致；region=main，table={}。 |
| 2 | `company-law-2023-a68-p0-root-233` | 68 | corrected | high | duty / 有限责任公司 / 使董事会成员中有公司职工代表。第68条第二句的义务主体是职工人数三百人以上的有限责任公司；“除……外”是实质例外，不应混入正向条件，条件尾部“其董事会成员中”亦应删除。 核对：normalized第68条与inventory span 37-89逐字一致；region=main，table={}。 |
| 3 | `company-law-2023-a68-p0-root-234` | 68 | corrected | high | procedure / 公司职工 / 通过职工代表大会、职工大会或者其他形式民主选举产生董事会中的职工代表。第68条第三句规定职工代表选举程序，主体是公司职工而非公司；整句复述既不是动作也不是条件。 核对：normalized第68条与inventory span 89-129逐字一致；region=main，table={}。 |
| 4 | `company-law-2023-a68-p1-root-235` | 68 | corrected | high | duty / 董事会 / 设董事长一人。第68条第二款前段是设置一名董事长的义务；原实例只抽取“可以设副董事长”，且错误继承职工代表选举条件。副董事长权限宜另例。 核对：normalized第68条与inventory span 130-148逐字一致；region=main，table={}。 |
| 5 | `company-law-2023-a68-p1-root-236` | 68 | corrected | high | procedure / 公司 / 由公司章程规定董事长、副董事长的产生办法。第68条末句把董事长、副董事长产生办法交给公司章程，属于组织程序；原other、整句动作和自指条件均不准确。 核对：normalized第68条与inventory span 148-169逐字一致；region=main，table={}。 |
| 6 | `company-law-2023-a69-p0-root-237` | 69 | corrected | medium | permission / 有限责任公司 / 按照公司章程的规定在董事会中设置由董事组成的审计委员会并行使本法规定的监事会的职权。第69条前句授予设置审计委员会的许可，并以章程规定为条件；“行使监事会职权、不设监事会或者监事”是伴随法律效果。原条件缺失，单行保留复合规范，后续可拆权限与效果。 核对：normalized第69条与inventory span 0-66逐字一致；region=main，table={}。 |
| 7 | `company-law-2023-a69-p0-root-238` | 69 | corrected | high | permission / 公司董事会成员中的职工代表 / 成为审计委员会成员。第69条后句的主体是公司董事会成员中的职工代表，不是公司；该许可以公司已设审计委员会为语境，应继承root-237。 核对：normalized第69条与inventory span 66-91逐字一致；region=main，table={}。 |
| 8 | `company-law-2023-a70-p0-root-239` | 70 | corrected | high | prohibition / 董事 / 每届任期超过三年。第70条首句后段禁止董事每届任期超过三年；actor应为董事而非公司。首句“任期由公司章程规定”是另一授权/效果规则，宜另拆。 核对：normalized第70条与inventory span 0-29逐字一致；region=main，table={}。 |
| 9 | `company-law-2023-a70-p0-root-240` | 70 | corrected | high | permission / 董事 / 连任。第70条首句末句允许董事任期届满后连选连任；主体是董事，条件应保留“董事任期届满”，不能以公司作为连任主体。 核对：normalized第70条与inventory span 29-43逐字一致；region=main，table={}。 |
| 10 | `company-law-2023-a70-p1-root-241` | 70 | corrected | high | duty / 原董事 / 依照法律、行政法规和公司章程的规定履行董事职务。第70条第二款的延期履职义务主体是原董事；两类择一触发情形与就任前期间应保留，删除条件尾部“原董事仍”。 核对：normalized第70条与inventory span 44-123逐字一致；region=main，table={}。 |
| 11 | `company-law-2023-a70-p2-root-242` | 70 | corrected | high | duty / 董事 / 辞任时以书面形式通知公司。第70条第三款前段是董事的书面通知义务及辞任生效时点；原动作把生效效果和但书混入，主体也错标为公司。 核对：normalized第70条与inventory span 124-177逐字一致；region=main，table={}。 |
| 12 | `company-law-2023-a70-p2-root-243` | 70 | corrected | high | duty / 董事 / 继续履行董事职务。第70条第三款但书规定辞任生效后特定情形下仍须履职；应继承第一款root-241，标记为例外性继续义务，阶段为execution而非service。 核对：normalized第70条与inventory span 124-177逐字一致；region=main，table={}。 |
| 13 | `company-law-2023-a71-p0-root-244` | 71 | corrected | high | power / 股东会 / 决议解任董事。第71条首句配置股东会解任董事的权力，并规定决议作出之日生效；原未标明主体、permission泛化及动作/效果混杂均应修正。 核对：normalized第71条与inventory span 0-29逐字一致；region=main，table={}。 |
| 14 | `company-law-2023-a71-p1-root-245` | 71 | corrected | high | permission / 该董事 / 要求公司予以赔偿。第71条第二款的主体是无正当理由被任期届满前解任的董事；两项触发条件应分别保留，并继承解任规则root-244。 核对：normalized第71条与inventory span 30-62逐字一致；region=main，table={}。 |
| 15 | `company-law-2023-a72-p0-root-246` | 72 | corrected | high | duty / 董事长 / 召集和主持董事会会议。第72条首句明确董事长为召集、主持主体；原other/未标明及条号残片不准确。 核对：normalized第72条与inventory span 0-21逐字一致；region=main，table={}。 |
| 16 | `company-law-2023-a72-p0-root-247` | 72 | corrected | high | procedure / 副董事长 / 召集和主持董事会会议。第72条第二句是董事长不能或不愿履职时的副董事长替代程序；条件不应复述整句，并应继承root-246。 核对：normalized第72条与inventory span 21-50逐字一致；region=main，table={}。 |
| 17 | `company-law-2023-a72-p0-root-248` | 72 | corrected | high | procedure / 过半数的董事 / 共同推举一名董事召集和主持董事会会议。第72条第三句的主体是过半数董事，动作包含推举及被推举董事的召集主持；应继承副董事长替代规则root-247。 核对：normalized第72条与inventory span 50-90逐字一致；region=main，table={}。 |
| 18 | `company-law-2023-a73-p0-root-249` | 73 | corrected | high | procedure / 公司 / 由公司章程规定董事会的议事方式和表决程序。第73条首句是章程程序自治规则，“除本法有规定的外”应进入exceptions；原整句动作、自指条件和other模态不准确。 核对：normalized第73条与inventory span 0-37逐字一致；region=main，table={}。 |
| 19 | `company-law-2023-a73-p1-root-250` | 73 | corrected | high | procedure / 董事会 / 在有过半数董事出席时举行董事会会议。第73条第二款前段是董事会会议举行的法定人数程序；原duty尚可，但错误继承首款章程规定条件，主体应明确为董事会。 核对：normalized第73条与inventory span 38-59逐字一致；region=main，table={}。 |
| 20 | `company-law-2023-a73-p1-root-251` | 73 | corrected | high | procedure / 董事会 / 作出决议时经全体董事的过半数通过。第73条第二款后段是决议通过程序，分母为全体董事；原条件错误继承首款，模态宜为procedure。 核对：normalized第73条与inventory span 59-81逐字一致；region=main，table={}。 |
| 21 | `company-law-2023-a73-p2-root-252` | 73 | corrected | high | procedure / 董事 / 对董事会决议一人一票表决。第73条第三款规定董事一人一票表决；原other、公司主体和整句动作不准确。 核对：normalized第73条与inventory span 82-98逐字一致；region=main，table={}。 |
| 22 | `company-law-2023-a73-p3-root-253` | 73 | corrected | high | duty / 董事会 / 对所议事项的决定作成会议记录。第73条第四款前段是董事会作成会议记录义务；原动作混入出席董事签名，且错误继承表决条件。签名义务由root-254单独承载。 核对：normalized第73条与inventory span 99-137逐字一致；region=main，table={}。 |
| 23 | `company-law-2023-a73-p3-root-254` | 73 | corrected | high | duty / 出席会议的董事 / 在会议记录上签名。第73条第四款后段的签名主体是出席会议的董事；应继承会议记录作成义务root-253，而不是继承表决规则。 核对：normalized第73条与inventory span 99-137逐字一致；region=main，table={}。 |
| 24 | `company-law-2023-a74-p0-root-255` | 74 | corrected | medium | permission / 有限责任公司 / 设经理。第74条首句前段是公司设经理的许可，后段是董事会聘任/解聘程序。原行把两者揉成权限动作；本行保留许可并把聘任解聘效果放入consequence，后续宜另立程序实例。 核对：normalized第74条与inventory span 0-31逐字一致；region=main，table={}。 |
| 25 | `company-law-2023-a74-p1-root-256` | 74 | corrected | high | duty / 经理 / 对董事会负责并依照公司章程的规定或者董事会的授权行使职权。第74条第二款前段明确经理对董事会负责并按章程或授权行权；原other/公司及整句复述条件不准确。 核对：normalized第74条与inventory span 32-63逐字一致；region=main，table={}。 |
| 26 | `company-law-2023-a74-p1-root-257` | 74 | corrected | high | duty / 经理 / 列席董事会会议。第74条第二款后段是经理列席董事会会议义务；主体不是公司，整句不应复述为条件。 核对：normalized第74条与inventory span 63-73逐字一致；region=main，table={}。 |
| 27 | `company-law-2023-a75-p0-root-258` | 75 | confirmed_correct | high | 维持原实例；各字段与原文相符。第75条原实例的permission、公司主体、完整动作、规模较小或股东人数较少条件、general阶段及空例外/期间/继承均正确；table={}，引文准确。 核对：normalized第75条与inventory span 0-54逐字一致；region=main，table={}。 |
| 28 | `company-law-2023-a75-p0-root-259` | 75 | corrected | high | permission / 该董事 / 兼任公司经理。第75条后句的“该董事”指依前句不设董事会而设的一名董事；原公司主体不准确，应继承root-258并保留小型/少股东公司条件。 核对：normalized第75条与inventory span 54-66逐字一致；region=main，table={}。 |
| 29 | `company-law-2023-a76-p0-root-260` | 76 | corrected | high | duty / 有限责任公司 / 设监事会。第76条首句是设监事会的组织义务；第69条、第83条是明确例外，应具体化并标priority=exception，不能只保留“另有规定的除外”残片。 核对：normalized第76条与inventory span 0-38逐字一致；region=main，table={}。 |
| 30 | `company-law-2023-a76-p1-root-261` | 76 | corrected | high | duty / 有限责任公司 / 使监事会成员为三人以上。第76条第二款前段规定监事会最低人数，属于组织义务；原other及继承的整句条件不准确，应继承设监事会规则root-260。 核对：normalized第76条与inventory span 39-50逐字一致；region=main，table={}。 |
| 31 | `company-law-2023-a76-p1-root-262` | 76 | corrected | high | duty / 有限责任公司 / 使监事会成员包括股东代表和适当比例的公司职工代表。第76条第二款中段是监事会组成义务；原动作在“其中职工代表的比例”处截断。最低比例禁止由root-263承载，章程具体比例确定宜另例。 核对：normalized第76条与inventory span 50-106逐字一致；region=main，table={}。 |
| 32 | `company-law-2023-a76-p1-root-263` | 76 | corrected | high | prohibition / 有限责任公司 / 将监事会中的职工代表比例设为低于三分之一。第76条第二款中段禁止职工代表比例低于三分之一；原动作把“具体比例由公司章程规定”误并入禁止对象，应删除并继承root-260。 核对：normalized第76条与inventory span 50-106逐字一致；region=main，table={}。 |
| 33 | `company-law-2023-a76-p1-root-264` | 76 | corrected | high | procedure / 公司职工 / 通过职工代表大会、职工大会或者其他形式民主选举产生监事会中的职工代表。第76条第二款后段是职工代表民主选举程序，主体为公司职工；原other/公司及自指条件不准确，应继承设监事会语境。 核对：normalized第76条与inventory span 106-146逐字一致；region=main，table={}。 |
| 34 | `company-law-2023-a76-p2-root-265` | 76 | corrected | medium | procedure / 全体监事 / 过半数选举产生一名监事会主席。第76条第三款前段同时规定一名主席的设置与全体监事过半数选举程序；单行以选举程序承载“一名”组成要求，后续可在工程层拆为组成义务与选举程序。 核对：normalized第76条与inventory span 147-169逐字一致；region=main，table={}。 |
| 35 | `company-law-2023-a76-p2-root-266` | 76 | corrected | high | duty / 监事会主席 / 召集和主持监事会会议。第76条第三款中段的主语是监事会主席；原公司主体及职工代表选举条件均错误，应继承设监事会规则。 核对：normalized第76条与inventory span 169-185逐字一致；region=main，table={}。 |
| 36 | `company-law-2023-a76-p2-root-267` | 76 | corrected | high | procedure / 过半数的监事 / 共同推举一名监事召集和主持监事会会议。第76条第三款后段是主席不能或不愿履职时的替代程序；主体为过半数监事，条件只保留触发情形并继承root-266。 核对：normalized第76条与inventory span 185-231逐字一致；region=main，table={}。 |
| 37 | `company-law-2023-a76-p3-root-268` | 76 | corrected | high | prohibition / 董事、高级管理人员 / 兼任监事。第76条末款是董事、高级管理人员兼任监事的禁止；原“人员”过泛，且错误继承主席替代条件，阶段应为一般组织法general。 核对：normalized第76条与inventory span 232-248逐字一致；region=main，table={}。 |
| 38 | `company-law-2023-a77-p0-root-269` | 77 | corrected | high | definition / 监事 / 任期每届为三年。第77条首句界定监事每届任期长度，宜作definition；主体为监事，动作去条号，原整句条件应删除，time_scope保留三年。 核对：normalized第77条与inventory span 0-17逐字一致；region=main，table={}。 |
| 39 | `company-law-2023-a77-p0-root-270` | 77 | corrected | high | permission / 监事 / 连任。第77条第二句允许监事任期届满后连选连任；主体为监事，条件保留任期届满并继承任期定义root-269。 核对：normalized第77条与inventory span 17-31逐字一致；region=main，table={}。 |
| 40 | `company-law-2023-a77-p1-root-271` | 77 | corrected | high | duty / 原监事 / 依照法律、行政法规和公司章程的规定履行监事职务。第77条第二款的延期履职主体是原监事；两类择一触发情形与就任前期间应保留，并清除错误继承root-270。 核对：normalized第77条与inventory span 32-111逐字一致；region=main，table={}。 |
| 41 | `company-law-2023-a78-p0-root-272` | 78 | corrected | high | power / 监事会 / 行使下列职权。第78条条首配置监事会法定职权，模态应为power、主体为监事会；“下列”只是列表引导，不是可验证条件。 核对：normalized第78条与inventory span 0-16逐字一致；region=main，table={}。 |
| 42 | `company-law-2023-a78-p1-一-273` | 78 | corrected | high | power / 监事会 / 检查公司财务。第78条第（一）项是监事会检查财务的职权；去除项号，直接继承职权条首root-272，阶段为investigation。 核对：normalized第78条与inventory span 17-27逐字一致；region=main，table={}。 |
| 43 | `company-law-2023-a78-p2-二-274` | 78 | corrected | medium | power / 监事会 / 对董事、高级管理人员执行职务的行为进行监督，并对违反法律、行政法规、公司章程或者股东会决议的董事、高级管理人员提出解任的建议。第78条第（二）项包含监督权与针对违反法律、行政法规、公司章程或者股东会决议人员的解任建议权；原actor=人员把监督对象当作主体。单行保留复合职权，后续可拆为两个power。 核对：normalized第78条与inventory span 28-93逐字一致；region=main，table={}。 |
| 44 | `company-law-2023-a78-p3-三-275` | 78 | corrected | high | power / 监事会 / 要求董事、高级管理人员予以纠正。第78条第（三）项是损害公司利益时要求纠正的职权；主体为监事会，触发条件应单独保留并继承root-272。 核对：normalized第78条与inventory span 94-135逐字一致；region=main，table={}。 |
| 45 | `company-law-2023-a78-p4-四-276` | 78 | corrected | medium | power / 监事会 / 提议召开临时股东会会议，并在董事会不履行本法规定的召集和主持股东会会议职责时召集和主持股东会会议。第78条第（四）项含提议权与董事会不履职时的召集主持权；后一权限有其自身触发条件，不能把整句复述为条件。单行保留复合职权，后续宜拆分。 核对：normalized第78条与inventory span 136-187逐字一致；region=main，table={}。 |
| 46 | `company-law-2023-a78-p5-五-277` | 78 | corrected | high | power / 监事会 / 向股东会会议提出提案。第78条第（五）项是监事会提案权；原other/人员及“下列”条件不准确，应直接继承职权条首。 核对：normalized第78条与inventory span 188-202逐字一致；region=main，table={}。 |
| 47 | `company-law-2023-a78-p6-六-278` | 78 | corrected | high | power / 监事会 / 依照本法第一百八十九条的规定对董事、高级管理人员提起诉讼。第78条第（六）项是监事会依第189条提起诉讼的职权，不是procedure泛化；主体为监事会，阶段为review，并继承root-272。 核对：normalized第78条与inventory span 203-236逐字一致；region=main，table={}。 |
| 48 | `company-law-2023-a78-p7-七-279` | 78 | corrected | high | power / 监事会 / 行使公司章程规定的其他职权。第78条第（七）项是监事会职权的章程兜底配置，应为power；原review阶段和公司主体不准确，应继承职权条首。 核对：normalized第78条与inventory span 237-252逐字一致；region=main，table={}。 |
| 49 | `company-law-2023-a79-p0-root-280` | 79 | corrected | high | right / 监事 / 列席董事会会议，并对董事会决议事项提出质询或者建议。第79条首句赋予监事列席、质询、建议权利；原未标明主体应补为监事，复合权利可保留在同一行。 核对：normalized第79条与inventory span 0-36逐字一致；region=main，table={}。 |
| 50 | `company-law-2023-a79-p1-root-281` | 79 | corrected | high | power / 监事会 / 进行调查。第79条第二款前句是监事会的调查职权，主体不是公司；异常经营情况是触发条件，阶段investigation正确。 核对：normalized第79条与inventory span 37-58逐字一致；region=main，table={}。 |
| 51 | `company-law-2023-a79-p1-root-282` | 79 | corrected | medium | power / 监事会 / 聘请会计师事务所等协助其工作。第79条第二款后句包括监事会聘请职权与公司承担费用效果；原公司主体、动作混入费用及缺失继承均应修正。单行以power承载聘请，费用效果放入consequence，后续宜另例。 核对：normalized第79条与inventory span 58-87逐字一致；region=main，table={}。 |
| 52 | `company-law-2023-a80-p0-root-283` | 80 | corrected | high | power / 监事会 / 要求董事、高级管理人员提交执行职务的报告。第80条首句配置监事会要求执行职务报告的职权；原未标明应补全，执行职务报告对象和动作完整。 核对：normalized第80条与inventory span 0-31逐字一致；region=main，table={}。 |
| 53 | `company-law-2023-a80-p1-root-284` | 80 | corrected | high | duty / 董事、高级管理人员 / 如实向监事会提供有关情况和资料。第80条第二款前段是董事、高级管理人员的如实提供义务；原“人员”过泛，动作不应混入下一禁止句。 核对：normalized第80条与inventory span 32-75逐字一致；region=main，table={}。 |
| 54 | `company-law-2023-a80-p1-root-285` | 80 | corrected | high | prohibition / 董事、高级管理人员 / 妨碍监事会或者监事行使职权。第80条第二款后段是独立禁止规范；主体应为董事、高级管理人员，禁止动作完整，quote收窄至该分句。 核对：normalized第80条与inventory span 32-75逐字一致；region=main，table={}。 |
| 55 | `company-law-2023-a81-p0-root-286` | 81 | corrected | high | duty / 监事会 / 每年度至少召开一次会议。第81条首句前段是年度会议频次义务，原实例只抽取监事提议临时会议权限，漏掉主干义务；提议权限宜另例。 核对：normalized第81条与inventory span 0-37逐字一致；region=main，table={}。 |
| 56 | `company-law-2023-a81-p1-root-287` | 81 | corrected | high | procedure / 公司 / 由公司章程规定监事会的议事方式和表决程序。第81条第二款是章程程序自治规则；法律另有规定应进入exceptions，原other、整句动作及自指条件不准确。 核对：normalized第81条与inventory span 38-69逐字一致；region=main，table={}。 |
| 57 | `company-law-2023-a81-p2-root-288` | 81 | corrected | high | procedure / 监事会 / 决议经全体监事的过半数通过。第81条第三款是监事会决议通过程序，分母为全体监事；原duty/公司及错误继承章程规定条件均应修正。 核对：normalized第81条与inventory span 70-89逐字一致；region=main，table={}。 |
| 58 | `company-law-2023-a81-p3-root-289` | 81 | corrected | high | procedure / 监事 / 对监事会决议一人一票表决。第81条第四款规定监事一人一票表决；原other、公司主体和整句动作不准确。 核对：normalized第81条与inventory span 90-106逐字一致；region=main，table={}。 |
| 59 | `company-law-2023-a81-p4-root-290` | 81 | corrected | high | duty / 监事会 / 对所议事项的决定作成会议记录。第81条第五款前段是监事会作成会议记录义务；原动作混入签名且错误继承表决条件，签名由root-291单独承载。 核对：normalized第81条与inventory span 107-145逐字一致；region=main，table={}。 |
| 60 | `company-law-2023-a81-p4-root-291` | 81 | corrected | high | duty / 出席会议的监事 / 在会议记录上签名。第81条第五款后段的签名主体是出席会议的监事；应继承会议记录作成义务root-290，而非表决规则。 核对：normalized第81条与inventory span 107-145逐字一致；region=main，table={}。 |
| 61 | `company-law-2023-a82-p0-root-292` | 82 | corrected | high | duty / 公司 / 承担监事会行使职权所必需的费用。第82条是公司承担监事会履职必要费用的义务；原other、条号动作及整句自指条件不准确。 核对：normalized第82条与inventory span 0-26逐字一致；region=main，table={}。 |
| 62 | `company-law-2023-a83-p0-root-293` | 83 | confirmed_correct | high | 维持原实例；各字段与原文相符。第83条前句原实例的permission、公司主体、不设监事会并设一名监事行使职权的完整动作、规模较小或股东人数较少条件、general阶段及空例外/期间/继承均正确；table={}，引文准确。 核对：normalized第83条与inventory span 0-54逐字一致；region=main，table={}。 |
| 63 | `company-law-2023-a83-p0-root-294` | 83 | corrected | high | permission / 有限责任公司 / 不设监事。第83条后句以全体股东一致同意为条件，允许不设监事；原条件尾部“也”应删除，并继承前句小型/少股东公司监事会替代语境root-293。 核对：normalized第83条与inventory span 54-72逐字一致；region=main，table={}。 |
| 64 | `company-law-2023-a84-p0-root-295` | 84 | corrected | high | permission / 有限责任公司的股东 / 相互转让其全部或者部分股权。第84条首句的转让主体是有限责任公司股东，不是公司；股东之间是适用关系条件，原动作完整。 核对：normalized第84条与inventory span 0-33逐字一致；region=main，table={}。 |
| 65 | `company-law-2023-a84-p1-root-296` | 84 | corrected | medium | duty / 转让股东 / 将股权转让的数量、价格、支付方式和期限等事项书面通知其他股东。第84条第二款前段是转让股东的书面通知义务，后段是其他股东的优先购买权。原公司主体和混合动作不准确；本行承载通知义务并把优先购买权效果放入consequence，后续宜另立right。 核对：normalized第84条与inventory span 34-99逐字一致；region=main，table={}。 |
| 66 | `company-law-2023-a84-p1-root-297` | 84 | corrected | high | effect / 其他股东 / 视为放弃优先购买权。第84条第二款第二句是逾期不答复视为放弃优先购买权的法律效果；主体为其他股东，原公司主体、整句动作/条件及裸“三十日”均应修正。 核对：normalized第84条与inventory span 99-130逐字一致；region=main，table={}。 |
| 67 | `company-law-2023-a84-p1-root-298` | 84 | corrected | high | procedure / 两个以上行使优先购买权的股东 / 协商确定各自的购买比例。第84条第二款第三句规定多名股东协商确定购买比例的程序；主体不是公司，整句不应复述为条件，应继承优先购买权语境root-296。 核对：normalized第84条与inventory span 130-157逐字一致；region=main，table={}。 |
| 68 | `company-law-2023-a84-p1-root-299` | 84 | corrected | high | procedure / 两个以上行使优先购买权的股东 / 按照转让时各自的出资比例行使优先购买权。第84条第二款末句是协商不成时的法定购买比例程序；条件只需“协商不成”，并直接继承协商规则root-298。 核对：normalized第84条与inventory span 157-183逐字一致；region=main，table={}。 |
| 69 | `company-law-2023-a84-p2-root-300` | 84 | corrected | high | other / 有限责任公司 / 遵守公司章程对股权转让的另行规定。第84条第三款是章程另定规则优先于法定转让规则的冲突规范，不是程序义务；应保留priority=exception并继承股东间转让、对外转让主干。 核对：normalized第84条与inventory span 184-204逐字一致；region=main，table={}。 |
| 70 | `company-law-2023-a85-p0-root-301` | 85 | corrected | medium | duty / 人民法院 / 通知公司及全体股东。第85条前段是人民法院通知义务，后段是其他股东优先购买权。原动作把两者合并；本行承载通知义务并把优先购买权效果放入consequence，后续宜另立right。 核对：normalized第85条与inventory span 0-61逐字一致；region=main，table={}。 |
| 71 | `company-law-2023-a85-p0-root-302` | 85 | corrected | high | effect / 其他股东 / 视为放弃优先购买权。第85条后句的逾期不行权效果主体是其他股东，不是人民法院；应保留法院通知起算点并继承root-301。 核对：normalized第85条与inventory span 61-99逐字一致；region=main，table={}。 |
| 72 | `company-law-2023-a86-p0-root-303` | 86 | corrected | high | duty / 股东 / 书面通知公司并请求变更股东名册。第86条首句前段的义务主体是转让股东；原未标明应补为股东，通知与变更名册请求动作完整。 核对：normalized第86条与inventory span 0-32逐字一致；region=main，table={}。 |
| 73 | `company-law-2023-a86-p0-root-304` | 86 | corrected | high | duty / 股东 / 请求公司向公司登记机关办理变更登记。第86条首句后段承接股东通知义务，需要变更登记时另负请求公司登记之责；原公司主体、procedure泛化及整句自指条件均应修正。 核对：normalized第86条与inventory span 32-61逐字一致；region=main，table={}。 |
| 74 | `company-law-2023-a86-p0-root-305` | 86 | corrected | high | permission / 转让人、受让人 / 依法向人民法院提起诉讼。第86条首句末段的起诉主体是转让人、受让人，不是公司；条件应删除主体尾部“转让人、受让人”，并继承通知/登记请求语境。 核对：normalized第86条与inventory span 61-100逐字一致；region=main，table={}。 |
| 75 | `company-law-2023-a86-p1-root-306` | 86 | corrected | high | right / 受让人 / 向公司主张行使股东权利。第86条第二款赋予受让人自股东名册记载时起向公司主张股东权利；原公司主体错误，阶段并非诉讼review而是一般股东权general。 核对：normalized第86条与inventory span 101-134逐字一致；region=main，table={}。 |
| 76 | `company-law-2023-a87-p0-root-307` | 87 | confirmed_correct | high | 维持原实例；各字段与原文相符。第87条前句原实例的duty、公司主体、注销原出资证明书/签发出资证明书/修改章程和股东名册的完整复合动作、转让后条件、general阶段及空例外/固定期间/继承均正确；“及时”已保留在动作中，table={}，引文准确。 核对：normalized第87条与inventory span 0-74逐字一致；region=main，table={}。 |
| 77 | `company-law-2023-a87-p0-root-308` | 87 | corrected | high | effect / 公司 / 公司章程的该项修改不需再由股东会表决。第87条后句是免于股东会表决的法律效果，不是other；应明确“该项修改”指转让后章程中股东及出资额记载的修改，并继承root-307。 核对：normalized第87条与inventory span 74-94逐字一致；region=main，table={}。 |
| 78 | `company-law-2023-a88-p0-root-309` | 88 | corrected | high | duty / 受让人 / 承担缴纳该出资的义务。第88条首句前段把未届期出资的缴纳义务配置给受让人；原other/未标明及整句动作条件不准确。 核对：normalized第88条与inventory span 0-42逐字一致；region=main，table={}。 |
| 79 | `company-law-2023-a88-p0-root-310` | 88 | corrected | high | liability / 转让人 / 承担补充责任。第88条首句后段是转让人的补充责任；主体不是未标明，触发条件为受让人未按期足额缴纳，责任范围限于未按期缴纳出资，并继承root-309。 核对：normalized第88条与inventory span 42-78逐字一致；region=main，table={}。 |
| 80 | `company-law-2023-a88-p1-root-311` | 88 | corrected | high | liability / 转让人与受让人 / 在出资不足的范围内承担连带责任。第88条第二款前段是出资不足时转让人与受让人的连带责任，不是procedure；两项择一触发事由与“出资不足范围”必须保留。 核对：normalized第88条与inventory span 79-157逐字一致；region=main，table={}。 |
| 81 | `company-law-2023-a88-p1-root-312` | 88 | corrected | high | liability / 转让人 / 承担责任。第88条第二款后段是受让人不知道且不应当知道时由转让人单独担责的例外；原动作丢失否定词“不”，主体错为公司，应继承连带责任root-311并标exception。 核对：normalized第88条与inventory span 157-186逐字一致；region=main，table={}。 |
| 82 | `company-law-2023-a89-p0-root-313` | 89 | corrected | high | permission / 对股东会该项决议投反对票的股东 / 请求公司按照合理的价格收购其股权。第89条条首赋予反对决议股东请求公司收购股权的权限；主体应是投反对票的股东，“下列”应落实为三项择一触发条件。三项纯条件实例root-314至root-316并入本行。 核对：normalized第89条与inventory span 0-49逐字一致；region=main，table={}。 |
| 83 | `company-law-2023-a89-p1-一-314` | 89 | rejected | high | 拒绝独立成例；见证据中的合并去向。第89条第（一）项仅是“连续五年不分红且连续盈利并符合分配条件”的收购请求权触发条件，没有独立主体动作；已并入root-313的corrected_applicability.conditions，拒绝独立成例。 核对：normalized第89条与inventory span 50-95逐字一致；region=main，table={}。 |
| 84 | `company-law-2023-a89-p2-二-315` | 89 | rejected | high | 拒绝独立成例；见证据中的合并去向。第89条第（二）项仅是“公司合并、分立、转让主要财产”的收购请求权触发条件；已并入root-313的择一conditions，拒绝独立成例。 核对：normalized第89条与inventory span 96-114逐字一致；region=main，table={}。 |
| 85 | `company-law-2023-a89-p3-三-316` | 89 | rejected | high | 拒绝独立成例；见证据中的合并去向。第89条第（三）项仅是营业期限届满/其他解散事由出现且股东会决议修改章程存续的触发条件；已并入root-313的择一conditions，拒绝独立成例。 核对：normalized第89条与inventory span 115-164逐字一致；region=main，table={}。 |
| 86 | `company-law-2023-a89-p4-root-317` | 89 | corrected | high | permission / 股东 / 自股东会决议作出之日起九十日内向人民法院提起诉讼。第89条第四款规定协商期六十日与起诉期九十日，均自股东会决议作出日起算；原公司主体、条件尾部股东残留及裸期间均应修正，并继承收购请求权root-313。 核对：normalized第89条与inventory span 165-227逐字一致；region=main，table={}。 |
| 87 | `company-law-2023-a89-p5-root-318` | 89 | corrected | high | right / 其他股东 / 请求公司按照合理的价格收购其股权。第89条第五款是其他股东在控股股东滥用权利并造成严重损害时的收购请求权；主体不是公司，两项要件应分别保留。 核对：normalized第89条与inventory span 228-281逐字一致；region=main，table={}。 |
| 88 | `company-law-2023-a89-p6-root-319` | 89 | corrected | high | duty / 公司 / 在六个月内依法转让或者注销。第89条第六款要求公司对依本条第一款、第三款收购的股权在六个月内转让或注销；期间应补收购起算点，阶段为execution，并继承root-313。 核对：normalized第89条与inventory span 282-324逐字一致；region=main，table={}。 |
| 89 | `company-law-2023-a90-p0-root-320` | 90 | corrected | high | permission / 合法继承人 / 继承股东资格。第90条首句的股东资格继承权限主体是合法继承人；原未标明及条件中的主体尾部应修正，条件只保留自然人股东死亡。 核对：normalized第90条与inventory span 0-29逐字一致；region=main，table={}。 |
| 90 | `company-law-2023-a90-p0-root-321` | 90 | corrected | high | effect / 公司 / 适用公司章程另有规定的股东资格继承规则。第90条但书是章程另定继承规则的优先适用效果，不是无主体other；应继承root-320并标priority=exception，删除整句自指条件/例外。 核对：normalized第90条与inventory span 29-44逐字一致；region=main，table={}。 |
| 91 | `company-law-2023-a91-p0-root-322` | 91 | corrected | medium | permission / 股份有限公司 / 采取发起设立或者募集设立的方式。第91条首句允许设立股份有限公司时采取发起设立或募集设立；原公司主体过泛，条件缺失。设立方式选择主体在条文中省略，本稿按组织法主题补为股份有限公司，置信度medium。 核对：normalized第91条与inventory span 0-33逐字一致；region=main，table={}。 |
| 92 | `company-law-2023-a91-p1-root-323` | 91 | corrected | high | definition / 发起设立 / 由发起人认购设立公司时应发行的全部股份而设立公司。第91条第二款是“发起设立”的法定定义；actor应为被定义术语而非公司，动作去条号，整句不应复述为条件。 核对：normalized第91条与inventory span 34-66逐字一致；region=main，table={}。 |
| 93 | `company-law-2023-a91-p2-root-324` | 91 | corrected | high | definition / 募集设立 / 由发起人认购设立公司时应发行股份的一部分，其余股份向特定对象募集或者向社会公开募集而设立公司。第91条第三款是“募集设立”的法定定义；actor应为被定义术语，删除整句自指条件并保留两类募集对象。 核对：normalized第91条与inventory span 67-121逐字一致；region=main，table={}。 |
| 94 | `company-law-2023-a92-p0-root-325` | 92 | corrected | high | duty / 发起人 / 有一人以上二百人以下为发起人。第92条前段规定发起人人数范围；原动作在“其中”处截断，主体应为发起人，条件为设立股份有限公司。 核对：normalized第92条与inventory span 0-59逐字一致；region=main，table={}。 |
| 95 | `company-law-2023-a92-p0-root-326` | 92 | corrected | high | duty / 发起人 / 使半数以上的发起人在中华人民共和国境内有住所。第92条后段是半数以上发起人境内住所的累积义务；原公司主体、空条件及整句引文未区分动作，应单独修正。 核对：normalized第92条与inventory span 0-59逐字一致；region=main，table={}。 |
| 96 | `company-law-2023-a93-p0-root-327` | 93 | corrected | high | duty / 股份有限公司发起人 / 承担公司筹办事务。第93条首句明确股份有限公司发起人承担筹办事务；原other/公司及条号动作不准确。 核对：normalized第93条与inventory span 0-24逐字一致；region=main，table={}。 |
| 97 | `company-law-2023-a93-p1-root-328` | 93 | corrected | high | duty / 发起人 / 签订发起人协议，明确各自在公司设立过程中的权利和义务。第93条第二款是发起人签订协议并明确权利义务的义务；原公司主体错误，动作本身完整。 核对：normalized第93条与inventory span 25-57逐字一致；region=main，table={}。 |
| 98 | `company-law-2023-a94-p0-root-329` | 94 | corrected | high | duty / 发起人 / 共同制订公司章程。第94条的共同制订主体是发起人，不是公司；条件应保留设立股份有限公司。 核对：normalized第94条与inventory span 0-30逐字一致；region=main，table={}。 |
| 99 | `company-law-2023-a95-p0-root-330` | 95 | corrected | high | duty / 股份有限公司 / 在公司章程中载明下列事项。第95条条首是股份有限公司章程法定记载义务；原动作基本正确，但“下列”是列表引导而非实质条件，应清空。 核对：normalized第95条与inventory span 0-23逐字一致；region=main，table={}。 |
| 100 | `company-law-2023-a95-p1-一-331` | 95 | corrected | high | duty / 股份有限公司 / 在公司章程中载明公司名称和住所。第95条第（一）项是章程必须载明公司名称和住所的组成义务，不是other；去项号并直接继承条首root-330。 核对：normalized第95条与inventory span 24-35逐字一致；region=main，table={}。 |

## 六、校验与只读约束

- JSONL共100行，norm_id顺序与输入完全一致且100%唯一；输入、输出一一对应，无遗漏。
- 94个corrected_template.id唯一；corrected_template与corrected_applicability成对且字段完整；所有非空继承目标均存在于inventory，无自引用。
- confirmed_correct与rejected行的纠正模板、适用性、引文与继承均为null；corrected行显式给出corrected_inherited_from（无继承时为[]）。
- 本轮只复核分配切片，不推断全库错误率；未修改inventory、黄金集、源码、normalized原文或Lean文件。
