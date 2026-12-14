# norm-c088 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c088.jsonl](<reviews/round2/norm-review/slices-compact/norm-c088.jsonl>) 全部 **100** 个实例，对应《中华人民共和国公司法》2023年文本第121—147条。
- 逐条比对 [company-law-2023.json](<data/normalized/company-law-2023.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的template、applicability、span、inherited_from与table；输入切片与inventory紧凑字段 100/100 一致。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片；本片仍出现同类“对象/法源冒充主体、动作残片、整句条件、错误继承、清单成员误升格”缺陷。
- 引文核验：100/100原quote与inventory span及normalized条文连续子串一致；34条因去条号或收窄到实际分句给出corrected_quote。100条均为region=main、table={}。
- 材料差异：skipped-fragments报告统计company-law-2023有5个历史表号误隔离碎片，但当前inventory该文档skipped_fragments=[]；本片100条均来自main区，不受该差异影响。
- 官方文本链接取自normalized的source.detail_url：https://flk.npc.gov.cn/detail?id=ff8081818c9108eb018cb6922f750c07 。本轮按仓内2023年公司法有效文本快照复核。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 4 |
| corrected | 82 |
| rejected | 14 |
| needs_legal_review | 0 |
| **合计** | **100** |

| confidence | 数量 |
|---|---:|
| high | 87 |
| medium | 13 |
| low | 0 |

非空corrected_inherited_from共 **30** 条；所有继承目标均存在于inventory，无自引用。corrected_template.id按修正后的模态、主体、阶段、优先级、条件、例外和动作重建并含norm_id，100条内唯一。

corrected实例字段修正数（同一实例可涉及多个字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 36 |
| actor_role | 73 |
| action_key | 60 |
| consequence | 3 |
| stage | 3 |
| conditions | 67 |
| exceptions | 4 |
| time_scope | 5 |
| priority | 2 |
| inherited_from | 38 |
| quote | 34 |

## 三、主要缺陷与处理

1. **主体错配**：审计委员会、董事、董事长、副董事长、经理、监事会主席、全体监事、出席会议董事/监事、关联董事、认购人、任何单位或者个人等，分别替换原“公司/未标明/个人/人员/法律”等泛化或对象主体。
2. **模态与阶段**：会议举行、决议通过、一人一票、选举、准用、任免等归procedure；组织设置、最低人数、记录签名归duty；通知、提议、召集归service；替代履职归execution；上市公司与股票定义归definition。
3. **动作残片**：清除条号、序号、末尾“也/外，还/代理人/出席会议的董事”等残片；补全年度会议频次、公平公正原则、发行条件和价格、监事会构成、无关联董事出席门槛等。
4. **条件、例外与继承**：删除定义、法律效果和整句自指条件；清除第125条委托出席条件向责任条款、第130条职工代表选举条件向主席规则、第132条章程程序条件向决议门槛等错误继承。第130条两款例外、第144条公开发行前例外、第121/132条法定程序优先分别进入exceptions。
5. **拆分、合并与拒绝**：保留同span异义规则（会议记录/签名、委托许可/委托书义务、两项表决禁止、信息披露/信息质量、表决权禁止/及时处分、第146条两项累积程序）；拒绝第137条4项、第144条4项、第145条5项清单成员及第144条pure但书root-520，共14条，全部明确并入主干条件或例外。拒绝不是否认清单内容效力。
6. **时间范围**：第123条补“每年度至少两次”和“每次会议召开十日前/自接到提议后十日内”；第132条补“每六个月至少一次”；第135条保留一年；第139、141条保留“及时”。

## 四、需工程修复清单

1. **清单与替代范围建模**：第137条四项议决事项、第144条四类别股范围是替代性触发范围，扁平conditions会被误读为AND；应增加OR组或scope group。第145条五项章程载明内容是累积义务，可保持并列。
2. **同句多规则拆分**：第122条root-436“可以设副董事长”、root-438“检查决议实施”、root-439“协助董事长”与替代履职；第123条root-441会议频次与通知；第126条root-456设经理与聘任解聘、root-457问责与授权行使职权；第130条root-465构成与章程比例、root-468“可以设副主席”；第136条root-487证券监管机构办法制定权；第138条root-494设董事会秘书与秘书职责；第139条root-498出席门槛与决议通过门槛，均建议后续拆成独立实例。本轮已在单行保全内容并在evidence标注。
3. **主体词表**：补充审计委员会、董事会秘书、公司职工、认购人、任何单位或者个人、公司章程等主体；禁止把国务院、法律、个人、人员等对象/法源当作义务主体。
4. **动作切分**：连接词“也/外，还”不得成为动作结尾；条号、清单序号不得进入action_key；“相同”“真实、准确、完整”等必须补足动作对象。
5. **继承与scope**：第121条审计委员会规则继承root-428；第130/131条准用继承第77—80条；第136条继承第95条主干root-330；第146条继承第116条第3款root-418并在两项程序间建立累积继承。条件scope应指向真实来源，不得只复制当前span。
6. **自引用与误继承**：清除root-448/451/452自引用；删除root-453继承root-452、root-473误继承root-472、root-509误用root-508条件、root-530误用root-528/529条件等。

## 五、需仲裁清单

- 无需法律仲裁。100条规范内容均可由仓内official normalized文本确定；medium置信度仅用于提示复合规则拆分或替代清单的表示限制，不表示法条含义不明。

## 六、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作/阶段或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `company-law-2023-a121-p2-root-432` | company-law-2023 / 121 | corrected | high | procedure / 审计委员会 / 作出决议时经审计委员会成员的过半数通过 / general |
| 2 | `company-law-2023-a121-p3-root-433` | company-law-2023 / 121 | corrected | high | procedure / 审计委员会成员 / 对审计委员会决议一人一票行使表决权 / general |
| 3 | `company-law-2023-a121-p4-root-434` | company-law-2023 / 121 | corrected | high | procedure / 股份有限公司 / 由公司章程规定审计委员会的议事方式和表决程序 / general |
| 4 | `company-law-2023-a121-p5-root-435` | company-law-2023 / 121 | corrected | high | permission / 公司 / 按照公司章程的规定在董事会中设置其他委员会 / general |
| 5 | `company-law-2023-a122-p0-root-436` | company-law-2023 / 122 | corrected | medium | duty / 股份有限公司董事会 / 设董事长一人 / general |
| 6 | `company-law-2023-a122-p0-root-437` | company-law-2023 / 122 | corrected | high | procedure / 董事会 / 以全体董事的过半数选举产生董事长和副董事长 / general |
| 7 | `company-law-2023-a122-p1-root-438` | company-law-2023 / 122 | corrected | medium | duty / 董事长 / 召集和主持董事会会议，检查董事会决议的实施情况 / general |
| 8 | `company-law-2023-a122-p1-root-439` | company-law-2023 / 122 | corrected | medium | duty / 副董事长 / 协助董事长工作；董事长不能履行职务或者不履行职务时，履行董事长职务 / execution |
| 9 | `company-law-2023-a122-p1-root-440` | company-law-2023 / 122 | corrected | high | procedure / 过半数的董事 / 共同推举一名董事履行董事长职务 / execution |
| 10 | `company-law-2023-a123-p0-root-441` | company-law-2023 / 123 | corrected | medium | duty / 股份有限公司董事会 / 每年度至少召开两次会议，并于每次会议召开十日前通知全体董事和监事 / service |
| 11 | `company-law-2023-a123-p1-root-442` | company-law-2023 / 123 | corrected | high | permission / 代表十分之一以上表决权的股东、三分之一以上董事或者监事会 / 提议召开临时董事会会议 / service |
| 12 | `company-law-2023-a123-p1-root-443` | company-law-2023 / 123 | corrected | high | duty / 董事长 / 自接到提议后十日内召集和主持董事会会议 / service |
| 13 | `company-law-2023-a123-p2-root-444` | company-law-2023 / 123 | corrected | high | permission / 董事会 / 另定召集董事会的通知方式和通知时限 / service |
| 14 | `company-law-2023-a124-p0-root-445` | company-law-2023 / 124 | corrected | high | procedure / 股份有限公司董事会 / 有过半数的董事出席时举行董事会会议 / general |
| 15 | `company-law-2023-a124-p0-root-446` | company-law-2023 / 124 | corrected | high | procedure / 股份有限公司董事会 / 作出决议时经全体董事的过半数通过 / general |
| 16 | `company-law-2023-a124-p1-root-447` | company-law-2023 / 124 | corrected | high | procedure / 董事 / 对董事会决议一人一票行使表决权 / general |
| 17 | `company-law-2023-a124-p2-root-448` | company-law-2023 / 124 | corrected | high | duty / 股份有限公司董事会 / 对所议事项的决定作成会议记录 / general |
| 18 | `company-law-2023-a124-p2-root-449` | company-law-2023 / 124 | corrected | high | duty / 出席会议的董事 / 在会议记录上签名 / general |
| 19 | `company-law-2023-a125-p0-root-450` | company-law-2023 / 125 | corrected | high | duty / 董事 / 本人出席董事会会议 / general |
| 20 | `company-law-2023-a125-p0-root-451` | company-law-2023 / 125 | corrected | high | permission / 董事 / 因故不能出席时书面委托其他董事代为出席 / general |
| 21 | `company-law-2023-a125-p0-root-452` | company-law-2023 / 125 | corrected | high | duty / 董事 / 在委托书中载明授权范围 / general |
| 22 | `company-law-2023-a125-p1-root-453` | company-law-2023 / 125 | corrected | high | liability / 董事 / 对董事会的决议承担责任 / general |
| 23 | `company-law-2023-a125-p1-root-454` | company-law-2023 / 125 | corrected | high | liability / 参与决议的董事 / 对公司负赔偿责任 / general |
| 24 | `company-law-2023-a125-p1-root-455` | company-law-2023 / 125 | corrected | high | permission / 参与决议的董事 / 免除责任 / general |
| 25 | `company-law-2023-a126-p0-root-456` | company-law-2023 / 126 | corrected | medium | procedure / 股份有限公司、董事会 / 设经理，由董事会决定聘任或者解聘 / general |
| 26 | `company-law-2023-a126-p1-root-457` | company-law-2023 / 126 | corrected | medium | duty / 经理 / 对董事会负责，并根据公司章程的规定或者董事会的授权行使职权 / general |
| 27 | `company-law-2023-a126-p1-root-458` | company-law-2023 / 126 | corrected | high | duty / 经理 / 列席董事会会议 / general |
| 28 | `company-law-2023-a127-p0-root-459` | company-law-2023 / 127 | corrected | high | permission / 公司董事会 / 决定由董事会成员兼任经理 / general |
| 29 | `company-law-2023-a128-p0-root-460` | company-law-2023 / 128 | confirmed_correct | high | 维持原实例：permission / 公司 / 不设董事会设一名董事行使本法规定的董事会的职权 / general |
| 30 | `company-law-2023-a128-p0-root-461` | company-law-2023 / 128 | corrected | high | permission / 董事 / 兼任公司经理 / general |
| 31 | `company-law-2023-a129-p0-root-462` | company-law-2023 / 129 | confirmed_correct | high | 维持原实例：duty / 公司 / 定期向股东披露董事、监事、高级管理人员从公司获得报酬的情况 / general |
| 32 | `company-law-2023-a130-p0-root-463` | company-law-2023 / 130 | corrected | high | duty / 股份有限公司 / 设监事会 / general |
| 33 | `company-law-2023-a130-p1-root-464` | company-law-2023 / 130 | corrected | high | duty / 股份有限公司 / 使监事会成员人数为三人以上 / general |
| 34 | `company-law-2023-a130-p1-root-465` | company-law-2023 / 130 | corrected | medium | duty / 股份有限公司 / 使监事会成员包括股东代表和适当比例的公司职工代表，具体比例由公司章程规定 / general |
| 35 | `company-law-2023-a130-p1-root-466` | company-law-2023 / 130 | corrected | high | prohibition / 股份有限公司 / 将监事会职工代表的比例降至三分之一以下 / general |
| 36 | `company-law-2023-a130-p1-root-467` | company-law-2023 / 130 | corrected | high | procedure / 公司职工 / 通过职工代表大会、职工大会或者其他形式民主选举产生监事会中的职工代表 / general |
| 37 | `company-law-2023-a130-p2-root-468` | company-law-2023 / 130 | corrected | medium | duty / 股份有限公司监事会 / 设主席一人 / general |
| 38 | `company-law-2023-a130-p2-root-469` | company-law-2023 / 130 | corrected | high | procedure / 全体监事 / 以过半数选举产生监事会主席和副主席 / general |
| 39 | `company-law-2023-a130-p2-root-470` | company-law-2023 / 130 | corrected | high | duty / 监事会主席 / 召集和主持监事会会议 / general |
| 40 | `company-law-2023-a130-p2-root-471` | company-law-2023 / 130 | corrected | high | procedure / 监事会副主席 / 召集和主持监事会会议 / execution |
| 41 | `company-law-2023-a130-p2-root-472` | company-law-2023 / 130 | corrected | high | procedure / 过半数的监事 / 共同推举一名监事召集和主持监事会会议 / execution |
| 42 | `company-law-2023-a130-p3-root-473` | company-law-2023 / 130 | corrected | high | prohibition / 董事、高级管理人员 / 兼任监事 / general |
| 43 | `company-law-2023-a130-p4-root-474` | company-law-2023 / 130 | corrected | high | procedure / 股份有限公司监事 / 适用本法第七十七条关于有限责任公司监事任期的规定 / general |
| 44 | `company-law-2023-a131-p0-root-475` | company-law-2023 / 131 | corrected | high | procedure / 股份有限公司监事会 / 适用本法第七十八条至第八十条的规定 / general |
| 45 | `company-law-2023-a131-p1-root-476` | company-law-2023 / 131 | corrected | high | duty / 公司 / 承担监事会行使职权所必需的费用 / general |
| 46 | `company-law-2023-a132-p0-root-477` | company-law-2023 / 132 | corrected | high | duty / 监事会 / 每六个月至少召开一次会议 / general |
| 47 | `company-law-2023-a132-p0-root-478` | company-law-2023 / 132 | corrected | high | permission / 监事 / 提议召开临时监事会会议 / general |
| 48 | `company-law-2023-a132-p1-root-479` | company-law-2023 / 132 | corrected | high | procedure / 股份有限公司 / 由公司章程规定监事会的议事方式和表决程序 / general |
| 49 | `company-law-2023-a132-p2-root-480` | company-law-2023 / 132 | corrected | high | procedure / 监事会 / 决议经全体监事的过半数通过 / general |
| 50 | `company-law-2023-a132-p3-root-481` | company-law-2023 / 132 | corrected | high | procedure / 监事 / 对监事会决议一人一票行使表决权 / general |
| 51 | `company-law-2023-a132-p4-root-482` | company-law-2023 / 132 | corrected | high | duty / 监事会 / 对所议事项的决定作成会议记录 / general |
| 52 | `company-law-2023-a132-p4-root-483` | company-law-2023 / 132 | corrected | high | duty / 出席会议的监事 / 在会议记录上签名 / general |
| 53 | `company-law-2023-a133-p0-root-484` | company-law-2023 / 133 | confirmed_correct | high | 维持原实例：permission / 公司 / 不设监事会设一名监事行使本法规定的监事会的职权 / general |
| 54 | `company-law-2023-a134-p0-root-485` | company-law-2023 / 134 | corrected | high | definition / 上市公司 / 上市公司是指其股票在证券交易所上市交易的股份有限公司 / general |
| 55 | `company-law-2023-a135-p0-root-486` | company-law-2023 / 135 | corrected | high | procedure / 上市公司 / 由股东会作出决议，并经出席会议的股东所持表决权的三分之二以上通过 / general |
| 56 | `company-law-2023-a136-p0-root-487` | company-law-2023 / 136 | corrected | medium | duty / 上市公司 / 设独立董事 / general |
| 57 | `company-law-2023-a136-p1-root-488` | company-law-2023 / 136 | corrected | high | duty / 上市公司 / 除载明本法第九十五条规定的事项外，依照法律、行政法规的规定，在公司章程中载明董事会专门委员会的组成、职权以及董事、监事、高级管理人员薪酬考核机制等事项 / general |
| 58 | `company-law-2023-a137-p0-root-489` | company-law-2023 / 137 | corrected | medium | procedure / 上市公司董事会 / 对下列事项作出决议前，经审计委员会全体成员过半数通过 / general |
| 59 | `company-law-2023-a137-p1-一-490` | company-law-2023 / 137 | rejected | high | 第137条第一项只是董事会议决事项清单成员；独立other/公司实例没有完整模态和程序主体，已并入root-489条件。 |
| 60 | `company-law-2023-a137-p2-二-491` | company-law-2023 / 137 | rejected | high | 第137条第二项只是董事会议决事项清单成员；独立other/公司实例割裂预先通过程序，已并入root-489条件。 |
| 61 | `company-law-2023-a137-p3-三-492` | company-law-2023 / 137 | rejected | high | 第137条第三项只是董事会议决事项清单成员；“披露财务会计报告”本身不能替代本条董事会决议前审计委员会通过程序，已并入root-489。 |
| 62 | `company-law-2023-a137-p4-四-493` | company-law-2023 / 137 | rejected | high | 第137条第四项是证券监管机构规定的其他议决事项，不是国务院作为义务主体；已并入root-489条件。 |
| 63 | `company-law-2023-a138-p0-root-494` | company-law-2023 / 138 | corrected | medium | duty / 上市公司董事会秘书 / 负责公司股东会和董事会会议的筹备、文件保管以及公司股东资料的管理，办理信息披露事务等事宜 / general |
| 64 | `company-law-2023-a139-p0-root-495` | company-law-2023 / 139 | corrected | high | duty / 上市公司董事 / 及时向董事会书面报告 / general |
| 65 | `company-law-2023-a139-p0-root-496` | company-law-2023 / 139 | corrected | high | prohibition / 有关联关系的董事 / 对该项决议行使表决权 / general |
| 66 | `company-law-2023-a139-p0-root-497` | company-law-2023 / 139 | corrected | high | prohibition / 有关联关系的董事 / 代理其他董事对该项决议行使表决权 / general |
| 67 | `company-law-2023-a139-p0-root-498` | company-law-2023 / 139 | corrected | medium | procedure / 董事会 / 由过半数的无关联关系董事出席即可举行会议，决议须经无关联关系董事过半数通过 / general |
| 68 | `company-law-2023-a139-p0-root-499` | company-law-2023 / 139 | corrected | high | duty / 董事会 / 将该事项提交上市公司股东会审议 / general |
| 69 | `company-law-2023-a140-p0-root-500` | company-law-2023 / 140 | corrected | high | duty / 上市公司 / 依法披露股东、实际控制人的信息 / general |
| 70 | `company-law-2023-a140-p0-root-501` | company-law-2023 / 140 | corrected | high | duty / 上市公司 / 确保披露的股东、实际控制人相关信息真实、准确、完整 / general |
| 71 | `company-law-2023-a140-p1-root-502` | company-law-2023 / 140 | corrected | high | prohibition / 任何单位或者个人 / 违反法律、行政法规的规定代持上市公司股票 / general |
| 72 | `company-law-2023-a141-p0-root-503` | company-law-2023 / 141 | corrected | high | prohibition / 上市公司控股子公司 / 取得该上市公司的股份 / general |
| 73 | `company-law-2023-a141-p1-root-504` | company-law-2023 / 141 | corrected | high | prohibition / 上市公司控股子公司 / 行使因公司合并、质权行使等原因持有的上市公司股份对应的表决权 / general |
| 74 | `company-law-2023-a141-p1-root-505` | company-law-2023 / 141 | corrected | high | duty / 上市公司控股子公司 / 及时处分相关上市公司股份 / general |
| 75 | `company-law-2023-a142-p0-root-506` | company-law-2023 / 142 | corrected | high | other / 公司 / 将资本划分为股份 / general |
| 76 | `company-law-2023-a142-p0-root-507` | company-law-2023 / 142 | corrected | high | duty / 公司 / 根据公司章程的规定，对全部股份择一采用面额股或者无面额股 / general |
| 77 | `company-law-2023-a142-p0-root-508` | company-law-2023 / 142 | corrected | high | duty / 公司 / 采用面额股时，使每一股的金额相等 / general |
| 78 | `company-law-2023-a142-p1-root-509` | company-law-2023 / 142 | corrected | high | permission / 公司 / 根据公司章程的规定，将已发行的面额股全部转换为无面额股或者将无面额股全部转换为面额股 / general |
| 79 | `company-law-2023-a142-p2-root-510` | company-law-2023 / 142 | confirmed_correct | high | 维持原实例：duty / 公司 / 将发行股份所得股款的二分之一以上计入注册资本 / general |
| 80 | `company-law-2023-a143-p0-root-511` | company-law-2023 / 143 | corrected | high | duty / 公司 / 股份发行实行公平、公正原则，并保障同类别的每一股份具有同等权利 / general |
| 81 | `company-law-2023-a143-p1-root-512` | company-law-2023 / 143 | corrected | high | duty / 公司 / 使同次发行的同类别股份每股的发行条件和价格相同 / general |
| 82 | `company-law-2023-a143-p1-root-513` | company-law-2023 / 143 | corrected | high | duty / 认购人 / 就所认购股份的每一股支付相同价额 / general |
| 83 | `company-law-2023-a144-p0-root-514` | company-law-2023 / 144 | corrected | medium | permission / 公司 / 按照公司章程的规定发行下列与普通股权利不同的类别股 / general |
| 84 | `company-law-2023-a144-p1-一-515` | company-law-2023 / 144 | rejected | high | 第144条第一项只是许可发行的类别股范围成员；独立other/公司实例不含完整许可动作，已并入root-514条件。 |
| 85 | `company-law-2023-a144-p2-二-516` | company-law-2023 / 144 | rejected | high | 第144条第二项只是类别股范围成员；独立other实例割裂许可主干，已并入root-514条件。 |
| 86 | `company-law-2023-a144-p3-三-517` | company-law-2023 / 144 | rejected | high | 第144条第三项只是类别股范围成员；“转让须经公司同意”不是本条独立义务，已并入root-514条件。 |
| 87 | `company-law-2023-a144-p4-四-518` | company-law-2023 / 144 | rejected | high | 第144条第四项是国务院规定的其他类别股范围，不是国务院作为义务主体；已并入root-514条件。 |
| 88 | `company-law-2023-a144-p5-root-519` | company-law-2023 / 144 | corrected | high | prohibition / 公开发行股份的公司 / 发行前款第二项、第三项规定的类别股 / general |
| 89 | `company-law-2023-a144-p5-root-520` | company-law-2023 / 144 | rejected | high | “公开发行前已发行的除外”是root-519禁止规则的纯但书，不独立构成规范；已并入root-519.exceptions。 |
| 90 | `company-law-2023-a144-p6-root-521` | company-law-2023 / 144 | corrected | high | duty / 公司 / 发行本条第一款第二项规定的类别股时，在监事或者审计委员会成员的选举和更换中，使类别股与普通股每一股的表决权数相同 / general |
| 91 | `company-law-2023-a145-p0-root-522` | company-law-2023 / 145 | corrected | high | duty / 发行类别股的公司 / 在公司章程中载明以下事项 / general |
| 92 | `company-law-2023-a145-p1-一-523` | company-law-2023 / 145 | rejected | high | 第145条第一项只是章程应载事项清单成员；独立other实例没有“应在章程载明”的完整义务，已并入root-522。 |
| 93 | `company-law-2023-a145-p2-二-524` | company-law-2023 / 145 | rejected | high | 第145条第二项只是章程应载事项清单成员；已并入root-522，不能把表决权数本身误作独立规范动作。 |
| 94 | `company-law-2023-a145-p3-三-525` | company-law-2023 / 145 | rejected | high | 第145条第三项只是章程应载事项清单成员；已并入root-522。 |
| 95 | `company-law-2023-a145-p4-四-526` | company-law-2023 / 145 | rejected | high | 第145条第四项只是章程应载事项清单成员；已并入root-522。 |
| 96 | `company-law-2023-a145-p5-五-527` | company-law-2023 / 145 | rejected | high | 第145条第五项只是章程应载事项清单成员；“股东会认为需要”是范围限定，不是独立other规范，已并入root-522。 |
| 97 | `company-law-2023-a146-p0-root-528` | company-law-2023 / 146 | corrected | high | procedure / 发行类别股的公司 / 依照本法第一百一十六条第三款的规定经股东会决议 / general |
| 98 | `company-law-2023-a146-p0-root-529` | company-law-2023 / 146 | corrected | high | procedure / 发行类别股的公司 / 经出席类别股股东会议的股东所持表决权的三分之二以上通过 / general |
| 99 | `company-law-2023-a146-p1-root-530` | company-law-2023 / 146 | corrected | high | permission / 公司章程 / 对需经类别股股东会议决议的其他事项作出规定 / general |
| 100 | `company-law-2023-a147-p0-root-531` | company-law-2023 / 147 | corrected | high | other / 公司 / 股份采取股票的形式 / general |

## 七、校验与限制

- JSONL共100行，norm_id顺序与输入完全一致且100/100唯一；每条均含norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- corrected行的template与applicability成对且字段完整；confirmed_correct与rejected行的修正模板、适用性、引文和继承均为null。
- 本轮只复核分配切片，不推断全库错误率；未修改inventory、黄金集、源码、normalized原文或Lean文件。机器可读修正见 [norm-c088.jsonl](<reviews/round2/norm-review/results/norm-c088.jsonl>)。
