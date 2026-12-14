# norm-c223 规范实例复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c223.jsonl](<reviews/round2/norm-review/slices-compact/norm-c223.jsonl>) 全部 **100** 个实例，顺序与 `norm_id` 保持不变。
  - 《中华人民共和国资源税法》第6—17条及所附税目税率表，73条；
  - 《防治海洋工程建设项目污染损害海洋环境管理条例》第1—9条，27条。
- 逐条比对对应 [normalized 资源税法](<data/normalized/external-audit-ff8080816f3cbb3c016f4635be1b2873.json>)、[normalized 海洋工程条例](<data/normalized/external-audit-ff8080816f3e9784016f41d53efd00b7.json>) 与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。100/100 norm_id 唯一命中；原 quote 均为对应条文逐字连续子串，span 偏移与 inventory 一致。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 报告未直接点名本片两份文档，但本片同型存在主体错认、条号/序号残片、整句自指条件、错误串联继承和阶段误标；skipped-fragments 报告直接覆盖资源税法附表。
- 资源税法在专家报告的历史快照中有120个表区碎片（106个应恢复规范、1个定义、13个结构噪声）；当前 inventory v3 已重建33个税率行，仅余5个结构碎片（附注、表题、三个表头）。本片33个税率行全部保留，不因历史隔离记录而拒绝。海洋工程条例当前 `skipped_fragments=[]`。
- 33/33 税率行的单元格序列另与官方 DOCX 原表逐行交叉核对，全部匹配。海盐行的征税对象两格在官方原表中均为空白，inventory 将 `2％－5％` 错列为征税对象；本结果在 corrected_template/applicability 与 evidence 中记录正确映射。
- 未修改 inventory、黄金集、源码、normalized 或 raw 数据；仅输出本切片 JSONL 与本报告。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 3 |
| corrected | 91 |
| rejected | 6 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 98 |
| medium | 2 |
| low | 0 |

非空 `corrected_inherited_from`：26 条；`corrected_quote` 非空：2 条。所有继承目标均存在于 inventory，无自引用。

修正字段数（同一实例可计多字段；confirmed/rejected 不计）：

| 字段 | 修正数 |
|---|---:|
| modality | 27 |
| actor_role | 26 |
| action_key | 81 |
| stage | 7 |
| conditions | 81 |
| exceptions | 0 |
| time_scope | 9 |
| inherited_from | 31 |
| quote | 2 |
| consequence | 1 |
| priority | 1 |

修正后模态分布：applicability=1，definition=22，duty=18，effect=40，liability=1，other=1，permission=3，procedure=5，prohibition=1，purpose=1，rejected=6，right=1。

修正后阶段分布：execution=15，general=77，investigation=2，rejected=6。

## 三、主要缺陷与处理

1. **主体错认**：税务机关、自然资源等相关部门、合同企业、国家海洋主管部门、地方海洋主管部门、任何单位和个人等被泛标为“国家”“部门”“个人”“未标明”或对象替代，均按原文主语、被动句施事者或责任主体改正；原文确无主体的，保留“未标明”。
2. **模态与阶段**：免税减税决定、按次申报、举报分别保留 permission/permission/right；核算、申报、报告、缴费用 duty；否定免税、停征费用、纳税义务时点、废止及税率表用 effect；法律责任用 liability；定义、目的、适用范围、制度设定分别用 definition/purpose/applicability/other。纳税履行用 execution，举报调查用 investigation，定义和制度设定用 general。
3. **动作与条件分离**：清除“第X条”“（一）”等序号污染和整句自指条件；把触发情形、对象、期限、法源依据放入 applicability。第12条两项十五日义务、第11条申报义务确认正确。
4. **例外与时间**：第15条旧合同有效期内缴矿区使用费而不缴资源税设 `priority=exception` 并继承一般纳税义务；合同期满后恢复纳税。第10条两个纳税义务发生时点、第14条五年报告期、第17条生效/废止时点均完整保留，不把1993年暂行条例发布日当作废止时点。
5. **表格行**：33个税率行均为有效规范，不是结构噪声。effect/未标明/general 与 table 的 section、columns、cells 予以保留；action_key 改为“税目=……；征税对象=……；税率=……”的列名语义串，conditions 保留税目和征税对象。海盐行按官方 DOCX 修正为征税对象空白。
6. **拆分、合并与拒绝**：第7条两个适用情形并入 root-24，root-24 扩展引文；第9条八项报告内容并入 root-98，root-98 扩展引文；纯列举标题 root-48、root-4 拒绝。第3条九个定义成员保留为 definition 并直接继承总定义，不继承被拒绝标题或串联兄弟项。第7条提出—决定—备案、第4条监管—接受监督等复合程序受一实例一行限制保留完整动作，并在 evidence 提示可工程上继续拆分。
7. **需法律仲裁**：无 `needs_legal_review`。100条均可依仓库内现行条文和官方原表确定；省略主体的补全仅在确有同条上下文时进行，并标 medium。

## 四、逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后语义或确认/拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a6-p8-root-23` | 资源税法 / 6 | corrected | high | permission / 国务院 / 规定免征或者减征资源税，报全国人民代表大会常务委员会备案 |
| 2 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a7-p0-root-24` | 资源税法 / 7 | corrected | high | permission / 省、自治区、直辖市 / 决定免征或者减征资源税 |
| 3 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a7-p1-一-25` | 资源税法 / 7 | rejected | high | 第七条第（一）项只是省级机关决定免征或者减征资源税的适用情形，不是独立行为规范；并入root-24扩展后的完整条件。 |
| 4 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a7-p2-二-26` | 资源税法 / 7 | rejected | high | 第七条第（二）项只是决定免征或者减征资源税的适用情形；纳税人不是本项的独立义务主体，并入root-24。 |
| 5 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a7-p3-root-27` | 资源税法 / 7 | corrected | high | procedure / 省、自治区、直辖市人民政府；同级人民代表大会常务委员会；全国人民代表大会常务委员会；国务院 / 提出免征或者减征资源税的具体办法，报同级人民代表大会常务委员会决定，并报全国人民代表大会常务委员会和国务院备案 |
| 6 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a8-p0-root-28` | 资源税法 / 8 | corrected | high | duty / 纳税人 / 单独核算销售额或者销售数量 |
| 7 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a8-p0-root-29` | 资源税法 / 8 | corrected | high | effect / 纳税人 / 不予免税或者减税 |
| 8 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a9-p0-root-30` | 资源税法 / 9 | corrected | high | procedure / 税务机关 / 依照本法和《中华人民共和国税收征收管理法》征收管理资源税 |
| 9 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a9-p1-root-31` | 资源税法 / 9 | corrected | high | duty / 税务机关与自然资源等相关部门 / 建立工作配合机制，加强资源税征收管理 |
| 10 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a10-p0-root-32` | 资源税法 / 10 | corrected | high | effect / 纳税人 / 纳税义务发生于收讫销售款或者取得索取销售款凭据的当日 |
| 11 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a10-p0-root-33` | 资源税法 / 10 | corrected | high | effect / 纳税人 / 纳税义务发生于移送应税产品的当日 |
| 12 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a11-p0-root-34` | 资源税法 / 11 | confirmed_correct | high | 第11条纳税人向开采地或者生产地税务机关申报缴纳资源税的duty、actor、action、execution阶段、空条件/例外/期间及quote均正确。 |
| 13 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a12-p0-root-35` | 资源税法 / 12 | corrected | medium | duty / 纳税人 / 按月或者按季申报缴纳资源税 |
| 14 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a12-p0-root-36` | 资源税法 / 12 | corrected | high | permission / 纳税人 / 按次申报缴纳 |
| 15 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a12-p1-root-37` | 资源税法 / 12 | confirmed_correct | high | 第12条按月或者按季申报后的十五日内申报缴税义务，主体、动作、条件、十五日期间、execution阶段及quote均正确。 |
| 16 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a12-p1-root-38` | 资源税法 / 12 | confirmed_correct | high | 第12条按次申报后的十五日内申报缴税义务，主体、动作、条件、十五日期间、execution阶段及quote均正确。 |
| 17 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a13-p0-root-39` | 资源税法 / 13 | corrected | high | liability / 纳税人、税务机关及其工作人员 / 依照《中华人民共和国税收征收管理法》和有关法律法规的规定追究法律责任 |
| 18 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a14-p0-root-40` | 资源税法 / 14 | corrected | high | procedure / 国务院 / 根据国民经济和社会发展需要，依照本法的原则，对取用地表水或者地下水的单位和个人试点征收水资源税 |
| 19 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a14-p0-root-41` | 资源税法 / 14 | corrected | high | effect / 未标明 / 停止征收水资源费 |
| 20 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a14-p1-root-42` | 资源税法 / 14 | corrected | high | effect / 未标明 / 根据当地水资源状况、取用水类型和经济发展等情况实行差别税率 |
| 21 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a14-p2-root-43` | 资源税法 / 14 | corrected | high | procedure / 国务院 / 规定水资源税试点实施办法，报全国人民代表大会常务委员会备案 |
| 22 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a14-p3-root-44` | 资源税法 / 14 | corrected | high | duty / 国务院 / 就征收水资源税试点情况向全国人民代表大会常务委员会报告，并及时提出修改法律的建议 |
| 23 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a15-p0-root-45` | 资源税法 / 15 | corrected | high | duty / 中外合作开采陆上、海上石油资源的企业 / 依法缴纳资源税 |
| 24 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a15-p1-root-46` | 资源税法 / 15 | corrected | high | duty / 中外合作开采陆上、海上石油资源的企业 / 继续依照国家有关规定缴纳矿区使用费，不缴纳资源税 |
| 25 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a15-p1-root-47` | 资源税法 / 15 | corrected | high | duty / 中外合作开采陆上、海上石油资源的企业 / 依法缴纳资源税 |
| 26 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p0-root-48` | 资源税法 / 16 | rejected | high | “本法下列用语的含义是：”只是定义列举标题，无独立规范内容；具体用语由第（一）至（七）项定义承载，拒绝独立成例。 |
| 27 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p1-一-49` | 资源税法 / 16 | corrected | high | definition / 未标明 / 低丰度油气田包括陆上低丰度油田、陆上低丰度气田、海上低丰度油田、海上低丰度气田 |
| 28 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p1-一-50` | 资源税法 / 16 | corrected | high | definition / 未标明 / 陆上低丰度油田是指每平方公里原油可开采储量丰度低于二十五万立方米的油田 |
| 29 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p1-一-51` | 资源税法 / 16 | corrected | high | definition / 未标明 / 陆上低丰度气田是指每平方公里天然气可开采储量丰度低于二亿五千万立方米的气田 |
| 30 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p1-一-52` | 资源税法 / 16 | corrected | high | definition / 未标明 / 海上低丰度油田是指每平方公里原油可开采储量丰度低于六十万立方米的油田 |
| 31 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p1-一-53` | 资源税法 / 16 | corrected | high | definition / 未标明 / 海上低丰度气田是指每平方公里天然气可开采储量丰度低于六亿立方米的气田 |
| 32 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p2-二-54` | 资源税法 / 16 | corrected | high | definition / 未标明 / 高含硫天然气是指硫化氢含量在每立方米三十克以上的天然气 |
| 33 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p3-三-55` | 资源税法 / 16 | corrected | high | definition / 未标明 / 三次采油是指二次采油后继续以聚合物驱、复合驱、泡沫驱、气水交替驱、二氧化碳驱、微生物驱等方式进行采油 |
| 34 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p4-四-56` | 资源税法 / 16 | corrected | high | definition / 未标明 / 深水油气田是指水深超过三百米的油气田 |
| 35 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p5-五-57` | 资源税法 / 16 | corrected | high | definition / 未标明 / 稠油是指地层原油粘度大于或等于每秒五十毫帕或原油密度大于或等于每立方厘米零点九二克的原油 |
| 36 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p6-六-58` | 资源税法 / 16 | corrected | high | definition / 未标明 / 高凝油是指凝固点高于四十摄氏度的原油 |
| 37 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p7-七-59` | 资源税法 / 16 | corrected | high | definition / 未标明 / 衰竭期矿山是指设计开采年限超过十五年，且剩余可开采储量下降到原设计可开采储量的百分之二十以下或者剩余开采年限不超过五年的矿山 |
| 38 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a16-p7-七-60` | 资源税法 / 16 | corrected | high | definition / 未标明 / 以开采企业下属的单个矿山为单位确定衰竭期矿山 |
| 39 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-p0-root-61` | 资源税法 / 17 | corrected | high | effect / 本法 / 自2020年9月1日起施行 |
| 40 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-p0-root-62` | 资源税法 / 17 | corrected | high | effect / 《中华人民共和国资源税暂行条例》 / 同时废止 |
| 41 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-63` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=原油；征税对象=原矿；税率=6％ |
| 42 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-64` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=天然气、页岩气、天然气水合物；征税对象=原矿；税率=6％ |
| 43 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-65` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=煤；征税对象=原矿或者选矿；税率=2％－10％ |
| 44 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-66` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=煤成（层）气；征税对象=原矿；税率=1％－2％ |
| 45 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-67` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=铀、钍；征税对象=原矿；税率=4％ |
| 46 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-68` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=油页岩、油砂、天然沥青、石煤；征税对象=原矿或者选矿；税率=1％－4％ |
| 47 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-69` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=地热；征税对象=原矿；税率=1％－20％或者每立方米1－30元 |
| 48 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-70` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=铁、锰、铬、钒、钛；征税对象=原矿或者选矿；税率=1％－9％ |
| 49 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-71` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=铜、铅、锌、锡、镍、锑、镁、钴、铋、汞；征税对象=原矿或者选矿；税率=2％－10％ |
| 50 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-72` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=铝土矿；征税对象=原矿或者选矿；税率=2％－9％ |
| 51 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-73` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=钨；征税对象=选矿；税率=6. 5％ |
| 52 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-74` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=钼；征税对象=选矿；税率=8％ |
| 53 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-75` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=金、银；征税对象=原矿或者选矿；税率=2％－6％ |
| 54 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-76` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=铂、钯、钌、锇、铱、铑；征税对象=原矿或者选矿；税率=5％－10％ |
| 55 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-77` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=轻稀土；征税对象=选矿；税率=7％－12％ |
| 56 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-78` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=中重稀土；征税对象=选矿；税率=20％ |
| 57 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-79` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=铍、锂、锆、锶、铷、铯、铌、钽、锗、镓、铟、铊、铪、铼、镉、硒、碲；征税对象=原矿或者选矿；税率=2％－10％ |
| 58 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-80` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=高岭土；征税对象=原矿或者选矿；税率=1％－6％ |
| 59 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-81` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=石灰岩；征税对象=原矿或者选矿；税率=1％－6％或者每吨（或者每立方米）1－10元 |
| 60 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-82` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=磷；征税对象=原矿或者选矿；税率=3％－8％ |
| 61 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-83` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=石墨；征税对象=原矿或者选矿；税率=3％－12％ |
| 62 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-84` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=萤石、硫铁矿、自然硫；征税对象=原矿或者选矿；税率=1％－8％ |
| 63 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-85` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=天然石英砂、脉石英、粉石英、水晶、工业用金刚石、冰洲石、蓝晶石、硅线石（矽线石）、长石、滑石、刚玉、菱镁矿、颜料矿物、天然碱、芒硝、钠硝石、明矾石、砷、硼、碘、溴、膨润土、硅藻土、陶瓷土、耐火粘土、铁矾土、凹凸棒石粘土、海泡石粘土、伊利石粘土、累托石粘土；征税对象=原矿或者选矿；税率=1％－12％ |
| 64 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-86` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=叶蜡石、硅灰石、透辉石、珍珠岩、云母、沸石、重晶石、毒重石、方解石、蛭石、透闪石、工业用电气石、白垩、石棉、蓝石棉、红柱石、石榴子石、石膏；征税对象=原矿或者选矿；税率=2％－12％ |
| 65 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-87` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=其他粘土（铸型用粘土、砖瓦用粘土、陶粒用粘土、水泥配料用粘土、水泥配料用红土、水泥配料用黄土、水泥配料用泥岩、保温材料用粘土）；征税对象=原矿或者选矿；税率=1％－5％或者每吨（或者每立方）0.1－5元 |
| 66 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-88` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=大理岩、花岗岩、白云岩、石英岩、砂岩、辉绿岩、安山岩、闪长岩、板岩、玄武岩、片麻岩、角闪岩、页岩、浮石、凝灰岩、黑曜岩、霞石正长岩、蛇纹岩、麦饭石、泥灰岩、含钾岩石、含钾砂页岩、天然油石、橄榄岩、松脂岩、粗面岩、辉长岩、辉石岩、正长岩、火山灰、火山渣、泥炭；征税对象=原矿或者选矿；税率=1％－10％ |
| 67 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-89` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=砂石；征税对象=原矿或者选矿；税率=1％－5％或者每吨（或者每立方米）0.1－5元 |
| 68 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-90` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=宝石、玉石、宝石级金刚石、玛瑙、黄玉、碧玺；征税对象=原矿或者选矿；税率=4％－20％ |
| 69 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-91` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=二氧化碳气、硫化氢气、氦气、氡气；征税对象=原矿；税率=2％－5％ |
| 70 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-92` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=矿泉水；征税对象=原矿；税率=1％－20％或者每立方米1－30元 |
| 71 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-93` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=钠盐、钾盐、镁盐、锂盐；征税对象=选矿；税率=3％－15％ |
| 72 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-94` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=天然卤水；征税对象=原矿；税率=3％－15％或者每吨（或者每立方米）1－10元 |
| 73 | `external-audit-ff8080816f3cbb3c016f4635be1b2873-a17-row-95` | 资源税法 / 17 | corrected | high | effect / 未标明 / 税目=海盐；征税对象=（空白）；税率=2％－5％ |
| 74 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a1-p0-root-1` | 海洋工程条例 / 1 | corrected | high | purpose / 未标明 / 制定本条例 |
| 75 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a2-p0-root-2` | 海洋工程条例 / 2 | corrected | medium | applicability / 在中华人民共和国管辖海域内从事海洋工程污染损害海洋环境防治活动的单位和个人 / 适用本条例 |
| 76 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p0-root-3` | 海洋工程条例 / 3 | corrected | high | definition / 未标明 / 海洋工程是指以开发、利用、保护、恢复海洋资源为目的，并且工程主体位于海岸线向海一侧的新建、改建、扩建工程 |
| 77 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p0-root-4` | 海洋工程条例 / 3 | rejected | high | “具体包括：”只是海洋工程定义的列举标题，无独立规范谓语；拒绝独立成例，九个定义成员直接继承root-3。 |
| 78 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p1-一-5` | 海洋工程条例 / 3 | corrected | high | definition / 未标明 / 海洋工程包括围填海、海上堤坝工程 |
| 79 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p2-二-6` | 海洋工程条例 / 3 | corrected | high | definition / 未标明 / 海洋工程包括人工岛、海上和海底物资储藏设施、跨海桥梁、海底隧道工程 |
| 80 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p3-三-7` | 海洋工程条例 / 3 | corrected | high | definition / 未标明 / 海洋工程包括海底管道、海底电(光)缆工程 |
| 81 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p4-四-8` | 海洋工程条例 / 3 | corrected | high | definition / 未标明 / 海洋工程包括海洋矿产资源勘探开发及其附属工程 |
| 82 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p5-五-9` | 海洋工程条例 / 3 | corrected | high | definition / 未标明 / 海洋工程包括海上潮汐电站、波浪电站、温差电站等海洋能源开发利用工程 |
| 83 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p6-六-10` | 海洋工程条例 / 3 | corrected | high | definition / 未标明 / 海洋工程包括大型海水养殖场、人工鱼礁工程 |
| 84 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p7-七-11` | 海洋工程条例 / 3 | corrected | high | definition / 未标明 / 海洋工程包括盐田、海水淡化等海水综合利用工程 |
| 85 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p8-八-12` | 海洋工程条例 / 3 | corrected | high | definition / 未标明 / 海洋工程包括海上娱乐及运动、景观开发工程 |
| 86 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a3-p9-九-13` | 海洋工程条例 / 3 | corrected | high | definition / 未标明 / 海洋工程包括国家海洋主管部门会同国务院环境保护主管部门规定的其他海洋工程 |
| 87 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a4-p0-root-14` | 海洋工程条例 / 4 | corrected | high | duty / 国家海洋主管部门 / 负责全国海洋工程环境保护工作的监督管理，并接受国务院环境保护主管部门的指导、协调和监督 |
| 88 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a4-p0-root-15` | 海洋工程条例 / 4 | corrected | high | duty / 沿海县级以上地方人民政府海洋主管部门 / 负责本行政区域毗邻海域海洋工程环境保护工作的监督管理 |
| 89 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a5-p0-root-16` | 海洋工程条例 / 5 | corrected | high | duty / 未标明 / 符合海洋功能区划、海洋环境保护规划和国家有关环境保护标准 |
| 90 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a5-p0-root-17` | 海洋工程条例 / 5 | corrected | high | prohibition / 未标明 / 影响海洋功能区的环境质量或者损害相邻海域的功能 |
| 91 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a6-p0-root-18` | 海洋工程条例 / 6 | corrected | high | procedure / 国家海洋主管部门 / 根据国家重点海域污染物排海总量控制指标，分配重点海域海洋工程污染物排海控制数量 |
| 92 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a7-p0-root-19` | 海洋工程条例 / 7 | corrected | high | right / 任何单位和个人 / 向海洋主管部门举报海洋工程污染损害海洋环境、破坏海洋生态等违法行为 |
| 93 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a7-p1-root-20` | 海洋工程条例 / 7 | corrected | high | duty / 接到举报的海洋主管部门 / 依法进行调查处理，并为举报人保密 |
| 94 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a8-p0-root-21` | 海洋工程条例 / 8 | corrected | high | other / 国家 / 实行海洋工程环境影响评价制度 |
| 95 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a8-p1-root-22` | 海洋工程条例 / 8 | corrected | high | duty / 未标明 / 以工程对海洋环境和海洋资源的影响为重点进行综合分析、预测和评估，并提出相应的生态保护措施，预防、控制或者减轻工程对海洋环境和海洋资源造成的影响和破坏 |
| 96 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a8-p2-root-23` | 海洋工程条例 / 8 | corrected | high | duty / 未标明 / 依据海洋工程环境影响评价技术标准及其他相关环境保护标准编制海洋工程环境影响报告书 |
| 97 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a8-p2-root-24` | 海洋工程条例 / 8 | corrected | high | duty / 未标明 / 使用符合国家海洋主管部门要求的调查、监测资料 |
| 98 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a9-p0-root-25` | 海洋工程条例 / 9 | corrected | high | duty / 未标明 / 海洋工程环境影响报告书包括法定内容 |
| 99 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a9-p1-一-26` | 海洋工程条例 / 9 | rejected | high | 第九条第（一）项只是环境影响报告书必须包括的内容成员，不是独立行为规范；并入root-98扩展后的八项条件。 |
| 100 | `external-audit-ff8080816f3e9784016f41d53efd00b7-a9-p2-二-27` | 海洋工程条例 / 9 | rejected | high | 第九条第（二）项只是报告书内容成员，不是独立行为规范；并入root-98，原整句自指条件和串联继承一并清除。 |

## 五、官方文本来源

- 中华人民共和国资源税法：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f4635be1b2873
- 防治海洋工程建设项目污染损害海洋环境管理条例：https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f41d53efd00b7

结论以仓库内官方来源快照为准；未访问或引用二手法律文本。
