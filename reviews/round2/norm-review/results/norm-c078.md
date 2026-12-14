# norm-c078 规范复核报告

## 一、范围与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c078.jsonl` 全部 **100/100** 个实例，均为《中华人民共和国公司法》（`company-law-2018`，2018年修正文本）第46条（七）至（十一）项、第47—71条相关实例。
- 逐条对照 `data/normalized/company-law-2018.json` 的条文、`data/semantic/inventory_v2.json` 的同名实例及 `reviews/legal-experts/major-defects.md/json`、`reviews/legal-experts/skipped-fragments.md/json`。切片字段与 inventory 对应字段 **0处差异**；100个原引文均为相应 normalized 条文的连续原文。
- 本片100条均为 `region=main`、`table={}`。专家碎片报告记载 `company-law-2018` 曾有5个 `table` 碎片，但当前 inventory 该文档 `skipped_fragments=0`；这是报告与当前清单的版本差异，不影响本片100条的区域判定。
- 结论：**confirmed_correct 1，corrected 99，rejected 0，needs_legal_review 0**。本片没有纯噪声或完全无规范效果的片段，故不拒绝；复合规范在修正模板中以 `consequence` 保留关联效果，并在下文列出工程拆分建议。
- 版本限定：本报告解释的是2018年修正文本，不把2023年新《公司法》的规则倒灌入2018年条号。官方来源：国家法律法规数据库该版本详情页。

## 二、统计

### 2.1 裁决与置信度

| 项目 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 99 |
| rejected | 0 |
| needs_legal_review | 0 |
| confidence=high | 83 |
| confidence=medium | 17 |
| confidence=low | 0 |
| corrected_quote 非空 | 9 |
| inherited_from 变化 | 62 |

### 2.2 修正后模态分布

| modality | 数量 |
|---|---:|
| duty | 28 |
| power | 25 |
| procedure | 19 |
| permission | 11 |
| prohibition | 9 |
| definition | 3 |
| right | 2 |
| effect | 1 |
| liability | 1 |
| other | 1 |

### 2.3 修正后阶段分布

| stage | 数量 |
|---|---:|
| general | 52 |
| decision | 27 |
| execution | 14 |
| investigation | 3 |
| review | 3 |
| service | 1 |

## 三、主要法律与抽取问题

1. **职权主体被泛化或错标**：第46条各项应为董事会，第49条各项应为经理，第53条各项应为监事会或不设监事会公司的监事；第66—70条应区分国有资产监督管理机构、董事会、职工代表大会和公司。
2. **other/procedure 泛化**：组织机构的法定职权改用 `power`，经理列席等地位改用 `right`，视为同意等法律效果改用 `effect`，会议记录、签名、费用承担等改用 `duty`。
3. **条件重复与误继承**：删除‘下列’、整个职权句和整句定义作 conditions；把‘除本法有规定的外’、职工代表选举但书、资产监督管理机构同意等移入 `exceptions`；把董事长不能履职、经营异常、财产不能独立等真实触发条件保留下来。
4. **列表继承缺失**：第46、49、53条分项分别继承主干 `a46-p0-root-170`、`a49-p0-root-190`、`a53-p0-root-216`；第47、51、66—71条的替补、但书和交易规则也补齐了前后依赖。
5. **阶段过泛或错绑**：会议、表决、聘任、提案归 `decision`；经营管理、财务会计、股权转让归 `execution`；监督检查归 `review/investigation`；通知归 `service`；组织设置、定义和适用范围归 `general`。
6. **时间与数量口径**：第52条监事任期改为‘每届三年’，第55条年度会议改为‘每年度至少一次’，第62条补‘每一会计年度终了时’，第67条补‘每届不得超过三年’，第71条补三十日通知答复时限。
7. **引文过宽**：对同一原文拆出的多个义务，`corrected_quote` 收缩到对应连续分句，涉及第48条记录/签名、第49条经理负责、第51条组成/比例、第66条授权/保留决定、第70条人数/比例。

## 四、需工程拆分/合并的清单

下列实例的法律内容已修正，但一个输入实例仍承载两个主体、两个动作或不同条件；后续工程应按此拆分，不应把本报告的复合修正模板视为最终最小规则粒度：

- `company-law-2018-a46-p9-九-179`
- `company-law-2018-a49-p0-root-189`
- `company-law-2018-a51-p0-root-204`
- `company-law-2018-a51-p1-root-206`
- `company-law-2018-a51-p1-root-207`
- `company-law-2018-a53-p2-二-218`
- `company-law-2018-a53-p4-四-220`
- `company-law-2018-a55-p0-root-227`
- `company-law-2018-a65-p0-root-247`
- `company-law-2018-a66-p0-root-248`
- `company-law-2018-a66-p0-root-249`
- `company-law-2018-a66-p0-root-250`
- `company-law-2018-a67-p2-root-258`
- `company-law-2018-a70-p0-root-265`
- `company-law-2018-a71-p1-root-272`

合并/例外关联：第49条 `a49-p9-root-199` 应作为191—198的章程例外；第51条 `a51-p0-root-205` 是204的小规模公司例外；第67条 `a67-p1-root-257` 是256的职工代表选举例外；第70条 `a70-p1-root-267` 是266的职工代表选举例外；第66条 `a66-p0-root-250` 是249的保留决定权但书。

## 五、100条逐条索引

完整 `corrected_template`、`corrected_applicability`、`corrected_quote`、`corrected_inherited_from`、证据和官方URL见同目录 `norm-c078.jsonl`。下表顺序与输入一致。

| # | norm_id | verdict | modality / actor / action / stage | confidence | 关键依据 |
|---:|---|---|---|---|---|
| 1 | `company-law-2018-a46-p7-七-177` | corrected | power / 董事会 / 制订公司合并、分立、解散或者变更公司形式的方案 / decision | high | 第46条主干明确职权主体为董事会；本项是董事会制订重大组织变更方案的职权，不是公司的一般执行行为。删除项号及整句重复条件，继承主干170。 |
| 2 | `company-law-2018-a46-p8-八-178` | corrected | power / 董事会 / 决定公司内部管理机构的设置 / decision | high | 本项配置董事会决定内部管理机构设置的职权；原procedure/公司/execution及整句条件均未准确表达职权主体和决策阶段。 |
| 3 | `company-law-2018-a46-p9-九-179` | corrected | power / 董事会 / 决定聘任或者解聘公司经理及其报酬事项，并根据经理的提名决定聘任或者解聘公司副经理、财务负责人及其报酬事项 / decision | medium | 本项主体是董事会，模态为职权而非一般程序；第二动作以经理提名为条件。当前一个实例保留复合职权，工程上宜拆为经理聘任与副经理、财务负责人聘任两条。 |
| 4 | `company-law-2018-a46-p10-十-180` | corrected | power / 董事会 / 制定公司的基本管理制度 / decision | high | 本项是董事会制定公司基本管理制度的职权；删除项号，conditions不得复制整个职权句。 |
| 5 | `company-law-2018-a46-p11-十一-181` | corrected | power / 董事会 / 行使公司章程规定的其他职权 / general | high | 本项是董事会行使章程授予的其他职权，属于兜底职权；主体继承第46条主干，不能标为泛化公司。 |
| 6 | `company-law-2018-a47-p0-root-182` | corrected | duty / 董事长 / 召集和主持董事会会议 / decision | high | 董事长是法定召集、主持主体；原未标明主体和含条号动作不准确，会议决策阶段应为decision。 |
| 7 | `company-law-2018-a47-p0-root-183` | corrected | duty / 副董事长 / 召集和主持董事会会议 / decision | high | 副董事长仅在董事长不能或不愿履职时承接召集主持职责；触发条件应单独保留，不能混入action。 |
| 8 | `company-law-2018-a47-p0-root-184` | corrected | duty / 半数以上董事 / 共同推举一名董事召集和主持董事会会议 / decision | high | 本句是副董事长不能或不愿履职后的替补程序，行为主体为半数以上董事，推举出的董事承担召集主持；原未标明主体错误。 |
| 9 | `company-law-2018-a48-p0-root-185` | corrected | procedure / 董事会 / 依照公司章程规定董事会议事方式和表决程序 / decision | medium | 这是董事会程序的公司章程补充规则，不是公司自身的履行义务；‘除本法有规定的外’应进入exceptions，整句不应重复作conditions。 |
| 10 | `company-law-2018-a48-p1-root-186` | corrected | duty / 董事会 / 对所议事项的决定作成会议记录 / decision | high | 本实例仅承载会议记录义务；原quote覆盖两个义务、action截断且conditions误取第48条第一款。 corrected_quote收缩为第一分句。 |
| 11 | `company-law-2018-a48-p1-root-187` | corrected | duty / 出席会议的董事 / 在会议记录上签名 / decision | high | 签名义务主体是出席会议的董事，不是公司；与会议记录义务相关但应独立成例，quote收缩为第二分句。 |
| 12 | `company-law-2018-a48-p2-root-188` | corrected | procedure / 董事会 / 按一人一票表决 / decision | high | 这是法定的董事会表决规则，属于程序；主体为董事会，conditions不应重复整句，并继承第48条第一款程序主干。 |
| 13 | `company-law-2018-a49-p0-root-189` | corrected | permission / 有限责任公司 / 设经理 / general | medium | 首句是有限责任公司设经理的许可；聘任解聘由董事会另行承担。当前实例用consequence保留后一法律效果，工程上宜拆为设经理许可与董事会聘任义务。 |
| 14 | `company-law-2018-a49-p0-root-190` | corrected | duty / 经理 / 对董事会负责 / general | high | 主干中‘经理对董事会负责’是独立责任关系；‘行使下列职权’是列表引领，具体职权由191—198承载。原公司主体和‘下列’条件不成立。 |
| 15 | `company-law-2018-a49-p1-一-191` | corrected | power / 经理 / 主持公司的生产经营管理工作，组织实施董事会决议 / execution | high | 本项主体继承第49条主干为经理，模态为职权；主持生产经营和组织实施决议属于经营执行。 |
| 16 | `company-law-2018-a49-p2-二-192` | corrected | power / 经理 / 组织实施公司年度经营计划和投资方案 / execution | high | 原actor=组织错误；组织实施年度经营计划和投资方案是经理职权，不是组织这一主体的行为。 |
| 17 | `company-law-2018-a49-p3-三-193` | corrected | power / 经理 / 拟订公司内部管理机构设置方案 / execution | high | 本项为经理拟订内部管理机构设置方案的职权；‘下列’不是条件，主体应继承经理主干。 |
| 18 | `company-law-2018-a49-p4-四-194` | corrected | power / 经理 / 拟订公司的基本管理制度 / execution | high | 本项为经理拟订基本管理制度的职权；删除项号，conditions不得复制整个职权句。 |
| 19 | `company-law-2018-a49-p5-五-195` | corrected | power / 经理 / 制定公司的具体规章 / execution | high | 本项为经理制定具体规章的职权；原公司主体和整句条件不准确。 |
| 20 | `company-law-2018-a49-p6-六-196` | corrected | power / 经理 / 提请聘任或者解聘公司副经理、财务负责人 / decision | high | 本项是经理的提请职权，不是公司直接决定聘任；阶段应为decision。 |
| 21 | `company-law-2018-a49-p7-七-197` | corrected | power / 经理 / 决定聘任或者解聘负责管理人员 / decision | high | 经理仅对董事会负责人员以外的负责管理人员享有聘任解聘职权；原人员主体错误，排除范围应保留为适用条件。 |
| 22 | `company-law-2018-a49-p8-八-198` | corrected | power / 经理 / 行使董事会授予的其他职权 / general | high | 本项是董事会授权产生的兜底经理职权；原人员主体错误，授权条件应明确。 |
| 23 | `company-law-2018-a49-p9-root-199` | corrected | procedure / 公司 / 适用公司章程对经理职权的另行规定 / general | high | 本条是经理职权的章程例外/适用规则，不是重复的实体职权；priority=exception，conditions只保留章程另有规定。 |
| 24 | `company-law-2018-a49-p10-root-200` | corrected | right / 经理 / 列席董事会会议 / decision | high | 经理列席董事会是与其职务相伴的权利/程序地位，原other/公司及整句条件不准确。 |
| 25 | `company-law-2018-a50-p0-root-201` | corrected | permission / 有限责任公司 / 设一名执行董事，不设董事会 / general | high | 本句是符合条件公司设执行董事而不设董事会的许可；属于组织机构设置，stage不应为execution。 |
| 26 | `company-law-2018-a50-p0-root-202` | corrected | permission / 执行董事 / 兼任公司经理 / general | high | 兼任权限主体是执行董事，不是公司；适用前提继承第50条首句的小规模公司条件。 |
| 27 | `company-law-2018-a50-p1-root-203` | corrected | procedure / 执行董事 / 依照公司章程规定行使职权 / general | medium | 本句是执行董事职权的章程确定规则，宜建模为职权适用程序；原other/公司/execution及整句重复条件不准确。 |
| 28 | `company-law-2018-a51-p0-root-204` | corrected | duty / 有限责任公司 / 设监事会并确保监事会成员不少于三人 / general | medium | 首句同时包含设监事会的组织要求和三人最低人数限制；当前仅抽成‘少于三人’丢失组织要求。工程上宜拆为组织义务与人数禁止。 |
| 29 | `company-law-2018-a51-p0-root-205` | corrected | permission / 有限责任公司 / 设一至二名监事，不设监事会 / general | high | 这是小规模公司不设监事会、改设一至二名监事的例外许可；主体应明确为有限责任公司，并继承一般监事会主干。 |
| 30 | `company-law-2018-a51-p1-root-206` | corrected | duty / 有限责任公司 / 使监事会包括股东代表和适当比例的公司职工代表 / general | high | 本实例承载监事会组成义务；原conditions误继承小规模公司例外，quote应收缩为组成分句。 |
| 31 | `company-law-2018-a51-p1-root-207` | corrected | prohibition / 有限责任公司 / 监事会职工代表比例低于三分之一 / general | high | 本实例承载职工代表比例下限；原conditions误取小规模公司条件，action混入章程程序。quote收缩为比例与章程确定分句。 |
| 32 | `company-law-2018-a51-p1-root-208` | corrected | procedure / 公司职工 / 通过职工代表大会、职工大会或者其他形式民主选举产生监事会中的职工代表 / decision | high | 职工代表由公司职工民主选举产生，行为主体不是公司；这是选举程序，stage=decision。 |
| 33 | `company-law-2018-a51-p2-root-209` | corrected | procedure / 全体监事 / 过半数选举产生监事会主席 / decision | high | 主席由全体监事过半数选举产生；原conditions误取职工代表选举句，且公司不是选举主体。 |
| 34 | `company-law-2018-a51-p2-root-210` | corrected | duty / 监事会主席 / 召集和主持监事会会议 / decision | high | 主席召集主持监事会会议是职务义务；原conditions误取职工代表选举句，应继承主席产生规则。 |
| 35 | `company-law-2018-a51-p2-root-211` | corrected | duty / 半数以上监事 / 共同推举一名监事召集和主持监事会会议 / decision | high | 主席不能或不愿履职时由半数以上监事推举替补；原公司主体和整句条件不准确。 |
| 36 | `company-law-2018-a51-p3-root-212` | corrected | prohibition / 董事、高级管理人员 / 兼任监事 / general | high | 这是董事、高级管理人员的兼任禁止；原conditions误继承主席替补句，stage=execution也不符合组织任职规则。 |
| 37 | `company-law-2018-a52-p0-root-213` | corrected | other / 监事 / 任期每届为三年 / general | high | 这是监事任期规则；主体应明确为监事，conditions不得重复整句，time_scope应完整表示为每届三年。 |
| 38 | `company-law-2018-a52-p0-root-214` | corrected | permission / 监事 / 连选可以连任 / general | high | 连任权限主体是监事，并以任期届满为条件；原未标明主体不准确。 |
| 39 | `company-law-2018-a52-p1-root-215` | corrected | duty / 原监事 / 依照法律、行政法规和公司章程的规定履行监事职务 / execution | high | 延期履职义务主体是原监事；两项触发条件和‘改选出的监事就任前’时限应完整保留，原条件被截断。 |
| 40 | `company-law-2018-a53-p0-root-216` | corrected | power / 监事会、不设监事会的公司的监事 / 行使下列职权 / general | high | 这是两类监督主体的职权配置主干，不是公司的一般行为；217—223均应继承本主干。 |
| 41 | `company-law-2018-a53-p1-一-217` | corrected | power / 监事会、不设监事会的公司的监事 / 检查公司财务 / investigation | high | 检查财务是监事会或不设监事会公司监事的法定职权；‘下列’不是条件，主体继承主干。 |
| 42 | `company-law-2018-a53-p2-二-218` | corrected | power / 监事会、不设监事会的公司的监事 / 监督董事、高级管理人员执行公司职务，并对违反法律、行政法规、公司章程或者股东会决议者提出罢免建议 / review | medium | 主体是监事会或监事，不是泛化人员；监督与罢免建议为复合职权，违法条件仅限定第二动作。工程上宜拆为监督权与罢免建议权。 |
| 43 | `company-law-2018-a53-p3-三-219` | corrected | power / 监事会、不设监事会的公司的监事 / 要求董事、高级管理人员纠正损害公司利益的行为 / review | high | 纠偏职权主体是监事会或监事；损害公司利益是触发条件，不能混入action。 |
| 44 | `company-law-2018-a53-p4-四-220` | corrected | power / 监事会、不设监事会的公司的监事 / 提议召开临时股东会会议；在董事会不履行本法规定的召集和主持股东会会议职责时召集和主持股东会会议 / decision | medium | 本项包含提议权与董事会缺位时的召集主持权，主体均为监事会或监事；条件仅限定第二动作。工程上宜拆为两条。 |
| 45 | `company-law-2018-a53-p5-五-221` | corrected | power / 监事会、不设监事会的公司的监事 / 向股东会会议提出提案 / decision | high | 提案权主体是监事会或监事；‘下列’不是条件，stage应为决策阶段。 |
| 46 | `company-law-2018-a53-p6-六-222` | corrected | power / 监事会、不设监事会的公司的监事 / 依照本法第一百五十一条的规定对董事、高级管理人员提起诉讼 / review | high | 起诉职权主体是监事会或监事；第一百五十一条是权限行使的法定依据，保留在action中，不重复作整句条件。 |
| 47 | `company-law-2018-a53-p7-七-223` | corrected | power / 监事会、不设监事会的公司的监事 / 行使公司章程规定的其他职权 / general | high | 这是监事会或监事的兜底职权；原公司主体、review阶段及整句条件均不准确。 |
| 48 | `company-law-2018-a54-p0-root-224` | corrected | permission / 监事 / 列席董事会会议，并对董事会决议事项提出质询或者建议 / decision | high | 权限主体是监事，不是未标明；列席、质询、建议发生于董事会决策阶段。 |
| 49 | `company-law-2018-a54-p1-root-225` | corrected | permission / 监事会、不设监事会的公司的监事 / 进行调查 / investigation | high | 调查权限主体是监事会或监事；原actor=公司错误，异常经营发现条件正确。 |
| 50 | `company-law-2018-a54-p1-root-226` | corrected | permission / 监事会、不设监事会的公司的监事 / 聘请会计师事务所等协助工作 / investigation | high | 聘请协助权限属于监事会或监事，费用承担才是公司的法律效果；原把两者混为action且主体错误。 |
| 51 | `company-law-2018-a55-p0-root-227` | corrected | duty / 监事会 / 每年度至少召开一次会议 / decision | medium | 首句是监事会年度会议义务，次句是监事的临时会议提议权；当前仅保留权限而漏掉义务。实例以consequence保留次句，工程上宜拆为两条。 |
| 52 | `company-law-2018-a55-p1-root-228` | corrected | procedure / 监事会 / 依照公司章程规定监事会议事方式和表决程序 / decision | medium | 这是监事会程序的章程补充规则；‘除本法有规定的外’应进入exceptions，整句不应重复作conditions。 |
| 53 | `company-law-2018-a55-p2-root-229` | corrected | procedure / 监事会 / 经半数以上监事通过决议 / decision | high | 这是监事会决议的法定表决规则，主体为监事会；原conditions误取程序主干，阶段应为decision。 |
| 54 | `company-law-2018-a55-p3-root-230` | corrected | duty / 监事会 / 对所议事项的决定作成会议记录 / decision | high | 会议记录义务主体是监事会；原conditions误取第55条第二款程序规则，action也不完整。 |
| 55 | `company-law-2018-a55-p3-root-231` | corrected | duty / 出席会议的监事 / 在会议记录上签名 / decision | high | 签名义务主体是出席会议的监事；与会议记录义务相关但独立，原公司主体和错误条件应剔除。 |
| 56 | `company-law-2018-a56-p0-root-232` | corrected | duty / 公司 / 承担监事会、不设监事会的公司的监事行使职权所必需的费用 / execution | high | 这是公司的费用承担义务，不是other；动作不应残留条号，条件只保留职权必要性。 |
| 57 | `company-law-2018-a57-p0-root-233` | corrected | procedure / 一人有限责任公司 / 适用本节规定 / general | high | 这是本节适用范围规则；action不应残留条号，条件限定为设立和组织机构事项。 |
| 58 | `company-law-2018-a57-p0-root-234` | corrected | procedure / 一人有限责任公司 / 适用本章第一节、第二节的规定 / general | high | 这是本节无规定时的补充适用规则；条件应仅保留‘本节没有规定’，并继承第57条首句。 |
| 59 | `company-law-2018-a57-p1-root-235` | corrected | definition / 未标明 / 一人有限责任公司是指只有一个自然人股东或者一个法人股东的有限责任公司 / general | high | 定义没有独立行为主体，actor宜为未标明；定义全文应进入action_key，conditions不得重复定义。 |
| 60 | `company-law-2018-a58-p0-root-236` | corrected | prohibition / 一个自然人 / 投资设立一个以上一人有限责任公司 / general | high | ‘只能’是数量禁止，不是other；义务主体是一个自然人，不是公司。 |
| 61 | `company-law-2018-a58-p0-root-237` | corrected | prohibition / 一人有限责任公司 / 投资设立新的一人有限责任公司 / general | high | ‘不能’是禁止；主体是该一人有限责任公司，并继承首句自然人数额限制的语境。 |
| 62 | `company-law-2018-a59-p0-root-238` | confirmed_correct | duty / 公司 / 在公司登记中注明自然人独资或者法人独资并在公司营业执照中载明 / general | high | 第59条要求一人有限责任公司在公司登记中注明自然人独资或法人独资，并在营业执照中载明；duty/公司、动作、空条件、general阶段、引文及table={}均与2018年条文一致。章节语境已限定为一人有限责任公司。 |
| 63 | `company-law-2018-a60-p0-root-239` | corrected | duty / 股东 / 制定一人有限责任公司章程 / general | medium | ‘由股东制定’是股东承担的法定义务；原other/公司及含条号动作不准确。 |
| 64 | `company-law-2018-a61-p0-root-240` | corrected | prohibition / 一人有限责任公司 / 设股东会 / general | medium | ‘不设股东会’是组织机构禁止性安排，不是other；主体应明确为一人有限责任公司。 |
| 65 | `company-law-2018-a61-p0-root-241` | corrected | duty / 股东 / 采用书面形式，并由股东签名后置备于公司 / decision | high | 义务主体是股东，不是公司；条件保留第37条第一款决定事项，阶段为decision。 |
| 66 | `company-law-2018-a62-p0-root-242` | corrected | duty / 一人有限责任公司 / 在每一会计年度终了时编制财务会计报告，并经会计师事务所审计 / execution | high | 义务主体应明确为一人有限责任公司；‘每一会计年度终了时’是法定时限，原time_scope缺失。 |
| 67 | `company-law-2018-a63-p0-root-243` | corrected | liability / 一人有限责任公司的股东 / 对公司债务承担连带责任 / general | high | 责任主体是一人有限责任公司的股东，不是未标明；不能证明财产独立是责任触发条件，consequence只保留连带责任效果。 |
| 68 | `company-law-2018-a64-p0-root-244` | corrected | procedure / 国有独资公司 / 适用本节规定 / general | high | 这是国有独资公司本节适用范围规则；action删除条号，条件限定设立和组织机构。 |
| 69 | `company-law-2018-a64-p0-root-245` | corrected | procedure / 国有独资公司 / 适用本章第一节、第二节的规定 / general | high | 这是本节无规定时的补充适用规则；条件只保留‘本节没有规定’，并继承第64条首句。 |
| 70 | `company-law-2018-a64-p1-root-246` | corrected | definition / 未标明 / 国有独资公司是指国家单独出资、由国务院或者地方人民政府授权本级人民政府国有资产监督管理机构履行出资人职责的有限责任公司 / general | high | 定义没有独立行为主体；原definition正确但actor=公司、stage=execution及整句条件不准确。 |
| 71 | `company-law-2018-a65-p0-root-247` | corrected | procedure / 国有资产监督管理机构、董事会 / 制定国有独资公司章程，或者由董事会制订报国有资产监督管理机构批准 / general | medium | 本句包含机构直接制定与董事会制订后报批两条替代程序；当前复合保留，工程上宜按主体拆分。 |
| 72 | `company-law-2018-a66-p0-root-248` | corrected | power / 国有资产监督管理机构 / 行使股东会职权 / general | medium | 股东会职权主体是国有资产监督管理机构，不是公司；‘不设股东会’是组织效果。当前以consequence保留，工程上宜拆为组织规则与职权配置。 |
| 73 | `company-law-2018-a66-p0-root-249` | corrected | permission / 国有资产监督管理机构 / 授权公司董事会行使股东会的部分职权，决定公司的重大事项 / general | high | 这是资产监督管理机构的授权权限；但书所列重大事项是不得授出的保留事项，应进入exceptions，不能塞入action。 |
| 74 | `company-law-2018-a66-p0-root-250` | corrected | duty / 国有资产监督管理机构 / 决定公司的合并、分立、解散、增加或者减少注册资本和发行公司债券 / general | high | 保留决定权主体是国有资产监督管理机构，不是公司；本条是授权权限的但书例外，quote收缩为但书分句。 |
| 75 | `company-law-2018-a66-p0-root-251` | corrected | duty / 国有资产监督管理机构、本级人民政府 / 审核后报本级人民政府批准 / general | medium | 重要国有独资公司重大事项须经资产监督管理机构审核、本级人民政府批准；原公司主体错误，两个机关及审核批准顺序应保留。 |
| 76 | `company-law-2018-a66-p1-root-252` | corrected | definition / 未标明 / 重要的国有独资公司按照国务院的规定确定 / general | high | 这是‘重要的国有独资公司’的法定定义/判定规则，无独立行为主体；stage=general，conditions不重复定义。 |
| 77 | `company-law-2018-a67-p0-root-253` | corrected | power / 董事会 / 依照本法第四十六条、第六十六条的规定行使职权 / general | high | 主体是国有独资公司董事会；设董事会是组织效果，职权内容由第46、66条确定，不能标为泛化公司程序。 |
| 78 | `company-law-2018-a67-p0-root-254` | corrected | prohibition / 董事 / 每届任期超过三年 / general | high | 任期限制主体是董事，不是公司；action应完整表达‘超过三年’的禁止对象，time_scope保留每届上限。 |
| 79 | `company-law-2018-a67-p0-root-255` | corrected | duty / 国有独资公司 / 确保董事会成员中有公司职工代表 / general | high | 职工代表最低组成要求主体是国有独资公司；原conditions误取职权主干，action‘有公司职工代表’过简。 |
| 80 | `company-law-2018-a67-p1-root-256` | corrected | procedure / 国有资产监督管理机构 / 委派董事会成员 / general | high | 委派主体是国有资产监督管理机构；职工代表由职工代表大会选举是但书例外，应进入exceptions。 |
| 81 | `company-law-2018-a67-p1-root-257` | corrected | procedure / 公司职工代表大会 / 选举产生董事会成员中的职工代表 / general | high | 但书规则的行为主体是公司职工代表大会，不是公司；这是对董事委派程序的例外，priority=exception。 |
| 82 | `company-law-2018-a67-p2-root-258` | corrected | duty / 董事会 / 设董事长一人 / general | medium | 首句强制设董事长一人，次句许可设副董事长；当前仅保留副董事长许可而漏掉董事长义务。实例以consequence保留次句，工程上宜拆为两条。 |
| 83 | `company-law-2018-a67-p2-root-259` | corrected | procedure / 国有资产监督管理机构 / 从董事会成员中指定董事长、副董事长 / general | high | 指定主体是国有资产监督管理机构；原conditions误取职工代表但书，应继承董事长、副董事长设置规则。 |
| 84 | `company-law-2018-a68-p0-root-260` | corrected | duty / 董事会 / 聘任或者解聘经理 / general | high | 聘任解聘义务主体是董事会，不是公司；设经理是组织效果，当前以consequence保留。 |
| 85 | `company-law-2018-a68-p0-root-261` | corrected | power / 经理 / 依照本法第四十九条规定行使职权 / general | high | 这是经理职权准用规则，模态为power而非procedure；主体是经理，并继承第68条首句组织语境。 |
| 86 | `company-law-2018-a68-p1-root-262` | corrected | permission / 董事会成员 / 兼任经理 / general | high | 兼任权限主体是董事会成员，不是机构；资产监督管理机构同意是前提条件。 |
| 87 | `company-law-2018-a69-p0-root-263` | corrected | prohibition / 国有独资公司的董事长、副董事长、董事、高级管理人员 / 在其他有限责任公司、股份有限公司或者其他经济组织兼职 / general | high | 禁止兼职的主体是国有独资公司所列人员，不是机构；经机构同意是例外，应进入exceptions。 |
| 88 | `company-law-2018-a70-p0-root-264` | corrected | prohibition / 国有独资公司 / 监事会成员少于五人 / general | high | 第70条首句是国有独资公司监事会成员五人最低人数的禁止性规定，不是设监事会的组织义务；原action‘少于五人其中职工代表的比例’残缺且混入下一分句。 |
| 89 | `company-law-2018-a70-p0-root-265` | corrected | prohibition / 国有独资公司 / 监事会职工代表比例低于三分之一 / general | high | 本实例承载职工代表比例下限；原action混入章程程序，quote应收缩为比例与章程确定分句。 |
| 90 | `company-law-2018-a70-p1-root-266` | corrected | procedure / 国有资产监督管理机构 / 委派监事会成员 / general | high | 委派主体是国有资产监督管理机构；职工代表选举是但书例外，应进入exceptions。 |
| 91 | `company-law-2018-a70-p1-root-267` | corrected | procedure / 公司职工代表大会 / 选举产生监事会成员中的职工代表 / general | high | 但书规则主体是公司职工代表大会，不是公司；这是对监事会成员委派程序的例外。 |
| 92 | `company-law-2018-a70-p1-root-268` | corrected | procedure / 国有资产监督管理机构 / 从监事会成员中指定监事会主席 / general | high | 指定主体是国有资产监督管理机构；原conditions误取职工代表但书，应继承监事会设置规则。 |
| 93 | `company-law-2018-a70-p2-root-269` | corrected | power / 监事会 / 行使本法第五十三条第（一）项至第（三）项规定的职权和国务院规定的其他职权 / general | high | 职权主体是国有独资公司监事会，不是国务院；第53条职权和国务院其他职权均为行使内容。 |
| 94 | `company-law-2018-a71-p0-root-270` | corrected | permission / 有限责任公司的股东 / 相互转让其全部或者部分股权 / execution | high | 许可主体是股东，不是公司；股权转让属于交易执行阶段，stage=general过泛。 |
| 95 | `company-law-2018-a71-p1-root-271` | corrected | duty / 股东 / 向股东以外的人转让股权前经其他股东过半数同意 / execution | high | 义务主体是转让股东；过半数同意是向外部人转让股权的法定条件，stage应为execution。 |
| 96 | `company-law-2018-a71-p1-root-272` | corrected | duty / 股东 / 就其股权转让事项书面通知其他股东征求同意 / service | medium | 首句是股东通知义务，次句是三十日不答复的视为同意效果；原other及整句条件不准确。实例以consequence保留效果，工程上宜拆为两条。 |
| 97 | `company-law-2018-a71-p1-root-273` | corrected | duty / 不同意的股东 / 购买该转让的股权 / execution | high | 购买义务主体是不同意的股东，不是公司；stage=service错误，应为股权交易执行。 |
| 98 | `company-law-2018-a71-p1-root-274` | corrected | effect / 不同意的股东 / 不购买该转让的股权 / execution | medium | 这是不购买时视为同意转让的法律效果，不是独立other义务；主体为不同意的股东，并继承其购买义务语境。 |
| 99 | `company-law-2018-a71-p2-root-275` | corrected | right / 其他股东 / 在同等条件下优先购买经股东同意转让的股权 / execution | high | 优先购买权主体是其他股东，不是公司；须同时具备股东同意与同等条件，stage应为execution。 |
| 100 | `company-law-2018-a71-p2-root-276` | corrected | duty / 两个以上主张行使优先购买权的股东 / 协商确定各自的购买比例 / execution | high | 协商义务主体是主张优先购买权的两个以上股东；原other/公司/service不准确，应继承优先购买权规则。 |

## 六、校验与限制

- 输出JSONL共100行，norm_id与输入100/100唯一且顺序一致；corrected行均含完整template/applicability，confirmed_correct行的修正字段为null。
- 所有非空 `corrected_quote` 均经断言为对应 normalized 条文的唯一连续子串；模板和适用性的actor_role、stage、priority一致。
- `major-defects` 报告针对劳动合同法和立法法，本片无直接同条实例；本报告采用其‘主体＋触发条件＋法律效果’拆分、禁止对象作主体、条件不得丢失等复核原则。
- `skipped-fragments` 报告的表号正则误命中问题不落在本片；本片没有table实例，未因专家报告而把正文规范误判为表格。
- 本轮只写 `reviews/round2/norm-review/results/norm-c078.jsonl` 与本报告，未修改 inventory、黄金集、normalized、源码或Lean文件。
