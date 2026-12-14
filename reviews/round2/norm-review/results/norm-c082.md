# norm-c082 规范实例复核报告

复核对象：`company-law-2018`（《中华人民共和国公司法》，2018年修正文本）第一百五十三条至第一百八十四条，切片共 **100** 个规范实例。

## 一、范围、材料与方法

- 逐条读取 `reviews/round2/norm-review/slices-compact/norm-c082.jsonl`，与 `data/normalized/company-law-2018.json` 对应条文、`data/semantic/inventory_v2.json` 对应实例的模板、适用性、span、继承和表格字段比对。
- 已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。major报告的两个历史案例不直接涉及公司法，但本片同样存在“条件从句主体误作义务主体”“动作残片”“整句复述入条件”“错误继承”等 systemic 问题，按同一原则纠正。
- 100/100 条引文均为 normalized 对应条文的逐字连续子串，且与 inventory 的 `span.quote` 完全一致；因此所有 `corrected_quote` 均为 `null`。
- 100条均为 `region=main`、`table={}`，不存在表格行重建或附件适用问题。
- 版本提示：normalized 元数据标记 `official_status=已修改`、`effective=2018-10-26`。本报告复核的是仓库所载2018年修正文本，不把该历史文本宣称为2024年新公司法下的现行条文。
- 官方文本来源：[国家法律法规数据库](https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f1cc98ad81134)（URL取自 normalized 的 `source.detail_url`）。
- 材料间差异：skipped-fragments报告统计 `company-law-2018` 有5个隔离碎片，但当前 inventory 该文档的 `skipped_fragments=[]`。本片100条均来自 main 区，不受该差异影响。

## 二、总体统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 19 |
| corrected | 81 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 98 |
| medium | 2 |
| low | 0 |

81个 corrected 实例的字段修正数如下（同一实例可涉及多个字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 40 | `other` 泛化；职权误作其他行为；法律效果、定义、权力、权利未区分 |
| actor_role | 36 | 核准机关、财政部门、人民法院等对象/实施机关误作主体；股东、债权人、清算组等真实主体遗漏 |
| action_key | 66 | 条号或序号残留、整句复述、连接词截断、动作对象缺失 |
| stage | 11 | 转让、增资缴款、清算执行与决策、送达阶段混用 |
| conditions | 71 | “下列”占位、定义/主体/本项内容自指、上款错误继承、真实触发条件缺失 |
| exceptions | 5 | 但书未入例外、只存“除外”残片、整句重复为例外 |
| time_scope | 8 | 会计年度、章程期限、决议日起算期间缺失或仅存裸数字 |
| priority | 0 | 原有 exception 标记均成立；本轮新增/调整0条 |

非空 `corrected_inherited_from` 共 **29** 条：第154条10项、第157条4项、第176条例外1条、第180条5项、第181条2类公司、第183条法院受理1条、第184条6项。所有继承目标均在本切片内存在，无自引用。

## 三、主要复核结论

### 3.1 模态与主体

- 第154、157、184条列表项不是泛化的 `other`：前两组是公司债券发行/记载义务，应为 `duty`；第184条是清算组法定职权，应为 `power`，主体均为清算组。
- 第172条两类合并、第183条清算组组成是定义性规范，改为 `definition`；第175、176、180条及无记名债券交付效力是法律效果，改为 `effect`。
- 第154条公告义务主体是公司而非核准部门；第167条列资本公积金义务主体是股份有限公司而非国务院财政部门；第166条违规利润退还主体是股东；第182条解散请求主体是达到10%表决权门槛的股东；第183条指定清算组申请主体是债权人。
- 第169条“应当允许会计师事务所陈述意见”是 `duty`，不是 `permission`。

### 3.2 动作、条件、期间与例外

- 清理所有动作键中的条号、列表序号和连接词残片；补足“发行记名/无记名公司债券”“制作财务会计报告”“采取吸收合并或者新设合并”等动作对象。
- 删除“下列”占位条件；列表项继承父实例，并以真实语境（募集办法、记名债券发行、清算期间等）作为条件。
- 第162条债券持有人的转换选择权进入 `exceptions`；第166条章程另定分配方式、第168条资本公积金禁补亏损、第176条书面协议另定清偿均按但书处理。
- 第164、165、173、175、177、183条的会计年度、章程期限或决议日起算期间补入 `time_scope`，避免只存“十日|三十日”而丢失起算点。

### 3.3 拆分、合并与拒绝

- **保留同文异义实例**：第156条 `root-592/593` 引文相同，但分别许可发行记名债券与无记名债券；第170条 `root-631/632` 同一引文分别表达提供资料义务与禁止拒绝隐匿谎报；第181条 `root-663/664` 分别适用两类公司的不同表决权标准。均非重复，不拒绝。
- **保留列举主干与分项**：第154、157、180、184条主干有独立规范功能，分项通过 `inherited_from` 继承主干，不合并为不可分解的长模板。
- **无 rejected**：100条均有规范内容或规范结构功能，未发现纯噪声、误触发残片或完全重复实例。
- **建议的后续工程拆分（不改变本轮100条覆盖）**：第159条 `root-602` 的“转让价格由转让人与受让人约定”宜另建价格约定效果/程序实例；第161条 `root-607` 的“在募集办法中规定具体转换办法”如建模体系区分权限与义务，宜再拆分。本轮分别按转让许可和“可以……并……”整体权限处理。
- **切片边界**：inventory 还存在 `company-law-2018-a184-p7-七-677`“代表公司参与民事诉讼活动”，但 compact 切片在第184条第六项后结束，100条中不含 root-677。本轮不增第101条，建议由相邻切片覆盖。

## 四、需建模口径确认（无 needs_legal_review）

- `root-602`（第159条）：单实例保留转让许可，价格约定另拆；置信度 medium。
- `root-626`（第168条首句）：公积金三类用途建模为 permission，并吸收资本公积金禁补亏损例外；置信度 medium。

两条均可依仓库官方文本确定含义，未留 `needs_legal_review`。其余98条为 high。

## 五、逐条复核明细

| # | norm_id | 条 | 裁决 | 置信度 | 复核结论 |
|---:|---|---:|---|---|---|
| 1 | `company-law-2018-a153-p0-root-577` | 153 | corrected | high | definition/公司/公司债券是指公司依照法定程序发行、约定在一定期限还本付息的有价证券；定义条文的actor可保留公司；action_key残留条号，定义全文被误作适用条件，应删除该条件。核对：data/normalized/company-law-2018.json第153条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 2 | `company-law-2018-a153-p1-root-578` | 153 | corrected | high | duty/公司/符合《中华人民共和国证券法》规定的发行条件；发行条件义务主体是发行公司债券的公司；conditions错误继承上条公司债券定义，应改为发行公司债券这一适用前提。核对：data/normalized/company-law-2018.json第153条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 3 | `company-law-2018-a154-p0-root-579` | 154 | corrected | high | duty/公司/公告公司债券募集办法；公告义务主体是申请发行公司债券的公司，不是核准机关“国务院授权的部门”；核准后是程序条件。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 4 | `company-law-2018-a154-p1-root-580` | 154 | corrected | high | duty/公司/载明公司债券募集办法的主要事项；“下列”不是可验证条件；动作应落到募集办法应载明主要事项，适用语境为公司债券募集办法。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 5 | `company-law-2018-a154-p2-一-581` | 154 | corrected | high | duty/公司/载明公司名称；第154条第二项是募集办法必须载明内容的组成义务，不是other；去除序号并继承父实例580的公司债券募集办法语境。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 6 | `company-law-2018-a154-p3-二-582` | 154 | corrected | high | duty/公司/载明债券募集资金的用途；第154条第三项是募集办法载明义务；去除序号，不能把本项内容本身作为条件，应继承580。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 7 | `company-law-2018-a154-p4-三-583` | 154 | corrected | high | duty/公司/载明债券总额和债券的票面金额；第154条第四项是募集办法载明义务；去除序号并继承580，条件不应重复本项内容。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 8 | `company-law-2018-a154-p5-四-584` | 154 | corrected | high | duty/公司/载明债券利率的确定方式；第154条第五项是募集办法载明义务；去除序号并继承580，条件不应重复本项内容。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 9 | `company-law-2018-a154-p6-五-585` | 154 | corrected | high | duty/公司/载明还本付息的期限和方式；第154条第六项是募集办法载明义务；去除序号并继承580，条件不应重复本项内容。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 10 | `company-law-2018-a154-p7-六-586` | 154 | corrected | high | duty/公司/载明债券担保情况；第154条第七项是募集办法载明义务；去除序号并继承580，条件不应重复本项内容。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 11 | `company-law-2018-a154-p8-七-587` | 154 | corrected | high | duty/公司/载明债券的发行价格和发行的起止日期；第154条第八项是募集办法载明义务；去除序号并继承580，条件不应重复本项内容。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 12 | `company-law-2018-a154-p9-八-588` | 154 | corrected | high | duty/公司/载明公司净资产额；第154条第九项是募集办法载明义务；“下列”应落实为募集办法语境并继承580。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 13 | `company-law-2018-a154-p10-九-589` | 154 | corrected | high | duty/公司/载明已发行的尚未到期的公司债券总额；第154条第十项是募集办法载明义务；去除序号并继承580，条件不应重复本项内容。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 14 | `company-law-2018-a154-p11-十-590` | 154 | corrected | high | duty/公司/载明公司债券的承销机构；第154条第十一项是募集办法载明义务；去除序号并继承580，条件不应重复本项内容。核对：data/normalized/company-law-2018.json第154条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 15 | `company-law-2018-a155-p0-root-591` | 155 | confirmed_correct | high | 维持原实例；第155条实物券发行公司债券的，公司必须在债券载明事项并由法定代表人签名、公司盖章；duty、公司主体、完整动作、实物券条件、general阶段及空例外/期间均正确。核对：data/normalized/company-law-2018.json第155条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 16 | `company-law-2018-a156-p0-root-592` | 156 | corrected | high | permission/公司/发行记名公司债券；第156条前半句授予发行记名公司债券的选择；action_key在原抽取中截成“为记名债券也”，应补足发行行为。核对：data/normalized/company-law-2018.json第156条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 17 | `company-law-2018-a156-p0-root-593` | 156 | corrected | high | permission/公司/发行无记名公司债券；第156条后半句授予发行无记名公司债券的选择；与592引文相同但规范对象不同，不是重复实例，不应拒绝。核对：data/normalized/company-law-2018.json第156条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 18 | `company-law-2018-a157-p0-root-594` | 157 | confirmed_correct | high | 维持原实例；第157条公司发行公司债券应置备存根簿；duty、公司主体、置备动作、无条件、general阶段及空例外/期间均正确。核对：data/normalized/company-law-2018.json第157条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 19 | `company-law-2018-a157-p1-root-595` | 157 | corrected | high | duty/公司/在公司债券存根簿上载明记名公司债券的事项；“下列”不是条件；父实例应明确记名公司债券存根簿载明义务，真实前提是发行记名公司债券。核对：data/normalized/company-law-2018.json第157条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 20 | `company-law-2018-a157-p2-一-596` | 157 | corrected | high | duty/公司/载明债券持有人的姓名或者名称及住所；第157条第二项是记名债券存根簿载明义务的组成内容，不是other；去除序号并继承595。核对：data/normalized/company-law-2018.json第157条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 21 | `company-law-2018-a157-p3-二-597` | 157 | corrected | high | duty/公司/载明债券持有人取得债券的日期及债券的编号；第157条第三项是记名债券存根簿载明义务的组成内容；去除序号、删除自指条件并继承595。核对：data/normalized/company-law-2018.json第157条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 22 | `company-law-2018-a157-p4-三-598` | 157 | corrected | high | duty/公司/载明债券总额、债券的票面金额、利率、还本付息的期限和方式；第157条第四项是记名债券存根簿载明义务的组成内容；去除序号、删除自指条件并继承595。核对：data/normalized/company-law-2018.json第157条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 23 | `company-law-2018-a157-p5-四-599` | 157 | corrected | high | duty/公司/载明债券的发行日期；第157条第五项是记名债券存根簿载明义务的组成内容；去除序号、删除自指条件并继承595。核对：data/normalized/company-law-2018.json第157条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 24 | `company-law-2018-a157-p6-root-600` | 157 | confirmed_correct | high | 维持原实例；第157条末款发行无记名公司债券应在存根簿载明指定事项；duty、公司主体、完整载明动作、无记名发行条件均正确。核对：data/normalized/company-law-2018.json第157条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 25 | `company-law-2018-a158-p0-root-601` | 158 | corrected | high | duty/记名公司债券的登记结算机构/建立债券登记、存管、付息、兑付等相关制度；义务主体是记名公司债券的登记结算机构，不能泛化为“机构”；主体名称不是独立适用条件。核对：data/normalized/company-law-2018.json第158条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 26 | `company-law-2018-a159-p0-root-602` | 159 | corrected | medium | permission/债券转让人/转让公司债券；公司债券可以转让是转让人的许可；action_key混入价格约定。引文同时含“转让价格由转让人与受让人约定”，单实例只抽取转让许可，价格约定宜另建效果/程序实例。核对：data/normalized/company-law-2018.json第159条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 27 | `company-law-2018-a159-p1-root-603` | 159 | corrected | high | procedure/债券转让人/按照证券交易所的交易规则转让公司债券；上市交易债券按交易所规则转让是转让程序；主体是转让人而非公司，条件不应复述整句，阶段应为转让执行。核对：data/normalized/company-law-2018.json第159条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 28 | `company-law-2018-a160-p0-root-604` | 160 | corrected | high | procedure/债券持有人/以背书方式或者法律、行政法规规定的其他方式转让记名公司债券；记名债券转让由债券持有人以背书或法定其他方式完成；actor错标公司、modality泛化为other，action_key残留条号。核对：data/normalized/company-law-2018.json第160条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 29 | `company-law-2018-a160-p0-root-605` | 160 | corrected | high | duty/公司/将受让人的姓名或者名称及住所记载于公司债券存根簿；转让后由公司办理存根簿记载是程序义务，不是other；条件应仅为记名公司债券转让后。核对：data/normalized/company-law-2018.json第160条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 30 | `company-law-2018-a160-p1-root-606` | 160 | corrected | high | effect/债券持有人/交付无记名公司债券并发生转让效力；交付导致转让效力发生是法律效果；主体是债券持有人而非公司，阶段为转让执行，action_key不应复述全句。核对：data/normalized/company-law-2018.json第160条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 31 | `company-law-2018-a161-p0-root-607` | 161 | confirmed_correct | high | 维持原实例；第161条上市公司经股东大会决议可以发行可转换公司债券并规定转换办法；permission、公司主体、发行及规定办法动作、股东大会决议条件均正确。核对：data/normalized/company-law-2018.json第161条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 32 | `company-law-2018-a161-p0-root-608` | 161 | confirmed_correct | high | 维持原实例；第161条上市公司发行可转换公司债券应报国务院证券监督管理机构核准；duty、公司主体、报核准动作及发行条件均正确。核对：data/normalized/company-law-2018.json第161条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 33 | `company-law-2018-a161-p1-root-609` | 161 | confirmed_correct | high | 维持原实例；第161条第二款发行可转换公司债券应在债券标明字样并在存根簿载明数额；duty、公司主体、复合动作及发行条件均正确。核对：data/normalized/company-law-2018.json第161条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 34 | `company-law-2018-a162-p0-root-610` | 162 | corrected | high | duty/公司/按照其转换办法向债券持有人换发股票；“但”后债券持有人的选择权是公司换发股票义务的实质限制，应进入exceptions；action_key不应把但书并入动作，条件不应以“公司”残片结尾。核对：data/normalized/company-law-2018.json第162条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 35 | `company-law-2018-a163-p0-root-611` | 163 | confirmed_correct | high | 维持原实例；第163条公司应依法建立财务会计制度；duty、公司主体、完整动作、无条件、general阶段均正确。核对：data/normalized/company-law-2018.json第163条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 36 | `company-law-2018-a164-p0-root-612` | 164 | corrected | high | duty/公司/在每一会计年度终了时编制财务会计报告并依法经会计师事务所审计；每一会计年度终了时是编制报告的时间范围，原time_scope为空；动作与主体原抽取正确。核对：data/normalized/company-law-2018.json第164条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 37 | `company-law-2018-a164-p1-root-613` | 164 | corrected | high | duty/公司/依照法律、行政法规和国务院财政部门的规定制作财务会计报告；动作键缺少“财务会计报告”对象，仅留“依照……规定制作”不完整；主体公司正确。核对：data/normalized/company-law-2018.json第164条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 38 | `company-law-2018-a165-p0-root-614` | 165 | corrected | high | duty/有限责任公司/依照公司章程规定的期限将财务会计报告送交各股东；义务主体应具体为有限责任公司；公司章程规定的期限属于time_scope，原字段为空。核对：data/normalized/company-law-2018.json第165条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 39 | `company-law-2018-a165-p1-root-615` | 165 | corrected | high | duty/股份有限公司/将财务会计报告置备于本公司，供股东查阅；主体应为股份有限公司；二十日前是相对股东大会年会的时间范围，条件不应复述财务会计报告主体。核对：data/normalized/company-law-2018.json第165条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 40 | `company-law-2018-a165-p1-root-616` | 165 | corrected | high | duty/公开发行股票的股份有限公司/公告其财务会计报告；主体应完整保留“公开发行股票的股份有限公司”；该主体不是条件，conditions应清空。核对：data/normalized/company-law-2018.json第165条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 41 | `company-law-2018-a166-p0-root-617` | 166 | confirmed_correct | high | 维持原实例；第166条公司分配当年税后利润应提取百分之十列入法定公积金；duty、公司主体、提取动作、当年税后利润分配条件均正确。核对：data/normalized/company-law-2018.json第166条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 42 | `company-law-2018-a166-p0-root-618` | 166 | corrected | high | permission/公司/不再提取法定公积金；“不再提取”的对象是法定公积金，动作键应补足；百分之五十以上条件原抽取正确。核对：data/normalized/company-law-2018.json第166条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 43 | `company-law-2018-a166-p1-root-619` | 166 | confirmed_correct | high | 维持原实例；第166条第二款法定公积金不足以弥补以前年度亏损时应先用当年利润弥补亏损；duty、公司主体、弥补动作及完整条件均正确。核对：data/normalized/company-law-2018.json第166条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 44 | `company-law-2018-a166-p2-root-620` | 166 | corrected | high | permission/公司/从税后利润中提取任意公积金；conditions尾部残留连接词“还”，应删去；任意公积金权限以已提取法定公积金及股东会/股东大会决议为条件。核对：data/normalized/company-law-2018.json第166条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 45 | `company-law-2018-a166-p3-root-621` | 166 | corrected | high | procedure/有限责任公司/依照本法第三十四条的规定分配税后利润；本条是有限责任公司税后利润分配程序；actor应具体为有限责任公司，action_key不应复述全句。核对：data/normalized/company-law-2018.json第166条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 46 | `company-law-2018-a166-p3-root-622` | 166 | corrected | high | procedure/股份有限公司/按照股东持有的股份比例分配税后利润；主体应为股份有限公司；但书是章程另定分配方式的例外，exceptions不应只存“除外”，action_key不应混入但书。核对：data/normalized/company-law-2018.json第166条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 47 | `company-law-2018-a166-p4-root-623` | 166 | corrected | high | duty/股东/将违反规定分配的利润退还公司；退还义务主体是取得违规分配利润的股东，不是公司；触发条件应保留违法分配行为，不能以“股东”残片结尾。核对：data/normalized/company-law-2018.json第166条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 48 | `company-law-2018-a166-p5-root-624` | 166 | confirmed_correct | high | 维持原实例；第166条末款公司持有的本公司股份不得分配利润；prohibition、公司主体、分配利润动作及股份范围条件均正确。核对：data/normalized/company-law-2018.json第166条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 49 | `company-law-2018-a167-p0-root-625` | 167 | corrected | high | duty/股份有限公司/列为公司资本公积金；列为资本公积金的义务主体是股份有限公司；'国务院财政部门'只是其他收入的规范来源，不是义务主体。核对：data/normalized/company-law-2018.json第167条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 50 | `company-law-2018-a168-p0-root-626` | 168 | corrected | medium | permission/公司/将公司公积金用于弥补公司亏损、扩大公司生产经营或者转为增加公司资本；本句规定公积金的三类允许用途，宜建模为permission；action_key不应残留条号或复述全句，资本公积金禁补亏损应作为但书例外。核对：data/normalized/company-law-2018.json第168条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 51 | `company-law-2018-a168-p0-root-627` | 168 | corrected | high | prohibition/公司/将资本公积金用于弥补公司亏损；这是资本公积金用途的独立禁止规范；conditions不应继承整句用途清单，exceptions不应再重复本句，priority=exception适当。核对：data/normalized/company-law-2018.json第168条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 52 | `company-law-2018-a168-p1-root-628` | 168 | corrected | high | prohibition/公司/留存法定公积金少于转增前公司注册资本的百分之二十五；禁止的是转增后留存低于百分之二十五；action_key应表达完整禁止行为，conditions只保留法定公积金转为资本时。核对：data/normalized/company-law-2018.json第168条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 53 | `company-law-2018-a169-p0-root-629` | 169 | corrected | high | procedure/股东会、股东大会或者董事会/依照公司章程的规定决定聘用或者解聘承办公司审计业务的会计师事务所；决定主体是股东会、股东大会或者董事会，不是公司；聘用/解聘决定属于决策阶段，action_key不应残留条号。核对：data/normalized/company-law-2018.json第169条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 54 | `company-law-2018-a169-p1-root-630` | 169 | corrected | high | duty/股东会、股东大会或者董事会/允许会计师事务所陈述意见；“应当允许”是义务不是许可；义务主体是表决机关，条件为解聘会计师事务所表决时。核对：data/normalized/company-law-2018.json第169条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 55 | `company-law-2018-a170-p0-root-631` | 170 | confirmed_correct | high | 维持原实例；第170条公司应向聘用会计师事务所提供真实完整会计资料；duty、公司主体、提供动作、无条件均正确。核对：data/normalized/company-law-2018.json第170条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 56 | `company-law-2018-a170-p0-root-632` | 170 | confirmed_correct | high | 维持原实例；第170条公司不得拒绝、隐匿、谎报会计资料；prohibition、公司主体、完整禁止动作、无条件均正确。核对：data/normalized/company-law-2018.json第170条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 57 | `company-law-2018-a171-p0-root-633` | 171 | confirmed_correct | high | 维持原实例；第171条公司除法定会计账簿外不得另立会计账簿；prohibition、公司主体、另立账簿动作及法定账簿范围条件均正确。核对：data/normalized/company-law-2018.json第171条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 58 | `company-law-2018-a171-p1-root-634` | 171 | corrected | high | prohibition/公司/以任何个人名义开立账户存储公司资产；第二款独立禁止以个人名义存储公司资产；conditions错误继承上款“除法定的会计账簿外”，应改为公司资产这一行为对象范围。核对：data/normalized/company-law-2018.json第171条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 59 | `company-law-2018-a172-p0-root-635` | 172 | corrected | high | permission/公司/采取吸收合并或者新设合并；公司合并可采取两类法定形式；action_key在原抽取中于“新设合”处截断，应补为“新设合并”。核对：data/normalized/company-law-2018.json第172条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 60 | `company-law-2018-a172-p1-root-636` | 172 | corrected | high | definition/公司/吸收合并是指一个公司吸收其他公司，被吸收的公司解散；本句界定吸收合并及被吸收公司解散的法律效果，宜作definition；action_key不应残留条号或复述标点。核对：data/normalized/company-law-2018.json第172条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 61 | `company-law-2018-a172-p1-root-637` | 172 | corrected | high | definition/公司/新设合并是指两个以上公司合并设立一个新的公司，合并各方解散；本句界定新设合并及合并各方解散的法律效果，宜作definition；action_key不应复述整句。核对：data/normalized/company-law-2018.json第172条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 62 | `company-law-2018-a173-p0-root-638` | 173 | corrected | high | duty/合并各方/签订合并协议并编制资产负债表及财产清单；义务主体是合并各方；动作应保留签订协议与编制报表清单两个并列行为，conditions不应为空。核对：data/normalized/company-law-2018.json第173条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 63 | `company-law-2018-a173-p0-root-639` | 173 | corrected | high | duty/公司/自作出合并决议之日起十日内通知债权人，并于三十日内在报纸上公告；通知公告义务适用于公司合并；十日、三十日应以合并决议日为起算点，time_scope不应只有裸期间。核对：data/normalized/company-law-2018.json第173条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 64 | `company-law-2018-a173-p0-root-640` | 173 | corrected | high | right/债权人/要求公司清偿债务或者提供相应的担保；可以要求清偿或担保是债权人的权利，不是公司的权限；两类起算日应完整保留。核对：data/normalized/company-law-2018.json第173条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 65 | `company-law-2018-a174-p0-root-641` | 174 | corrected | high | effect/合并后存续的公司或者新设的公司/承继合并各方的债权、债务；债权债务由合并后公司承继是法律效果；主体是合并后存续公司或新设公司，不是泛称公司。核对：data/normalized/company-law-2018.json第174条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 66 | `company-law-2018-a175-p0-root-642` | 175 | corrected | high | effect/公司/公司分立时其财产作相应的分割；分立财产分割是法律效果而非泛化other；action_key不应残留条号。核对：data/normalized/company-law-2018.json第175条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 67 | `company-law-2018-a175-p1-root-643` | 175 | corrected | high | duty/公司/编制资产负债表及财产清单；编制报表清单义务适用于公司分立；conditions错误继承上款财产分割，应改为公司分立。核对：data/normalized/company-law-2018.json第175条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 68 | `company-law-2018-a175-p1-root-644` | 175 | corrected | high | duty/公司/自作出分立决议之日起十日内通知债权人，并于三十日内在报纸上公告；通知公告义务适用于公司分立；十日、三十日应以分立决议日为起算点，不能只存裸期间。核对：data/normalized/company-law-2018.json第175条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 69 | `company-law-2018-a176-p0-root-645` | 176 | corrected | high | effect/分立后的公司/对公司分立前的债务承担连带责任；分立后公司对分立前债务承担连带责任是法律效果；主体应明确为分立后的公司，并吸收同条但书例外。核对：data/normalized/company-law-2018.json第176条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 70 | `company-law-2018-a176-p0-root-646` | 176 | corrected | high | effect/公司与债权人/按照分立前达成的书面协议约定清偿债务；但书不是无意义重复，而是债务清偿的约定例外；应删除开头“但是”和结尾“除外”残片，继承主规则645并标priority=exception。核对：data/normalized/company-law-2018.json第176条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 71 | `company-law-2018-a177-p0-root-647` | 177 | confirmed_correct | high | 维持原实例；第177条公司需要减少注册资本时必须编制资产负债表及财产清单；duty、公司主体、编制动作、减资条件均正确。核对：data/normalized/company-law-2018.json第177条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 72 | `company-law-2018-a177-p1-root-648` | 177 | corrected | high | duty/公司/自作出减少注册资本决议之日起十日内通知债权人，并于三十日内在报纸上公告；减资通知公告义务的条件不应只写“需要减少注册资本”；十日、三十日均以减资决议日为起算点。核对：data/normalized/company-law-2018.json第177条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 73 | `company-law-2018-a177-p1-root-649` | 177 | corrected | high | right/债权人/要求公司清偿债务或者提供相应的担保；有权要求清偿或担保的主体是债权人，不是公司；其余条件、权利模态及service阶段正确。核对：data/normalized/company-law-2018.json第177条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 74 | `company-law-2018-a178-p0-root-650` | 178 | corrected | high | procedure/股东/依照本法设立有限责任公司缴纳出资的有关规定认缴新增资本的出资；增资时认缴新增资本出资的是股东，不是公司；本句是依照设立缴资规定的执行程序。核对：data/normalized/company-law-2018.json第178条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 75 | `company-law-2018-a178-p1-root-651` | 178 | corrected | high | procedure/股东/依照本法设立股份有限公司缴纳股款的有关规定认购新股；认购新股的是股东，不是公司；本句是依照设立缴股款规定的执行程序。核对：data/normalized/company-law-2018.json第178条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 76 | `company-law-2018-a179-p0-root-652` | 179 | confirmed_correct | high | 维持原实例；第179条公司合并或分立导致登记事项变更应依法办理变更登记；duty、公司主体、变更登记动作及完整条件均正确。核对：data/normalized/company-law-2018.json第179条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 77 | `company-law-2018-a179-p0-root-653` | 179 | confirmed_correct | high | 维持原实例；第179条公司解散应依法办理注销登记；duty、公司主体、注销登记动作、解散条件均正确。核对：data/normalized/company-law-2018.json第179条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 78 | `company-law-2018-a179-p0-root-654` | 179 | confirmed_correct | high | 维持原实例；第179条设立新公司应依法办理设立登记；duty、公司主体、设立登记动作、设立新公司条件均正确。核对：data/normalized/company-law-2018.json第179条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 79 | `company-law-2018-a179-p1-root-655` | 179 | corrected | high | duty/公司/依法向公司登记机关办理变更登记；conditions错误继承同条“设立新公司的”，本条适用前提是公司增加或者减少注册资本。核对：data/normalized/company-law-2018.json第179条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 80 | `company-law-2018-a180-p0-root-656` | 180 | corrected | high | effect/公司/因法定原因解散；本条是解散法律效果的列举主干，不是other；删除“下列”占位条件，动作应表达因法定原因解散。核对：data/normalized/company-law-2018.json第180条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 81 | `company-law-2018-a180-p1-一-657` | 180 | corrected | high | effect/公司/因公司章程规定的营业期限届满或者公司章程规定的其他解散事由出现而解散；第一项是法定解散事由及解散效果，不是other；去除序号并继承列举主干656。核对：data/normalized/company-law-2018.json第180条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 82 | `company-law-2018-a180-p2-二-658` | 180 | corrected | high | effect/公司/因股东会或者股东大会决议而解散；第二项是法定解散事由及解散效果；去除序号，“下列”应落实为具体决议事由并继承656。核对：data/normalized/company-law-2018.json第180条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 83 | `company-law-2018-a180-p3-三-659` | 180 | corrected | high | effect/公司/因公司合并或者分立需要而解散；第三项是法定解散事由及解散效果，不是other；去除序号并继承656。核对：data/normalized/company-law-2018.json第180条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 84 | `company-law-2018-a180-p4-四-660` | 180 | corrected | high | effect/公司/被依法吊销营业执照、责令关闭或者被撤销而解散；第四项是法定解散事由及解散效果，不是程序；去除序号并继承656。核对：data/normalized/company-law-2018.json第180条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 85 | `company-law-2018-a180-p5-五-661` | 180 | corrected | high | effect/公司/被人民法院依照本法第一百八十二条的规定解散；第五项中人民法院是解散的实施机关，公司才是解散效果主体；去除序号并继承656。核对：data/normalized/company-law-2018.json第180条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 86 | `company-law-2018-a181-p0-root-662` | 181 | confirmed_correct | high | 维持原实例；第181条公司具有第180条第一项情形可修改章程存续；permission、公司主体、修改章程存续动作及条件均正确。核对：data/normalized/company-law-2018.json第181条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 87 | `company-law-2018-a181-p1-root-663` | 181 | corrected | high | duty/有限责任公司/经持有三分之二以上表决权的股东通过修改公司章程；有限责任公司修改章程须经持有三分之二以上表决权的股东通过；action_key混入股份有限公司残片，应拆清两类主体。核对：data/normalized/company-law-2018.json第181条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 88 | `company-law-2018-a181-p1-root-664` | 181 | corrected | high | duty/股份有限公司/经出席股东大会会议的股东所持表决权的三分之二以上通过修改公司章程；股份有限公司适用出席股东大会股东所持表决权三分之二以上标准；conditions不应写有限责任公司。核对：data/normalized/company-law-2018.json第181条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 89 | `company-law-2018-a182-p0-root-665` | 182 | corrected | high | permission/持有公司全部股东表决权百分之十以上的股东/请求人民法院解散公司；请求解散公司的主体是达到表决权门槛的股东，不是公司；三项实体条件应分别保留，股东门槛留在actor_role。核对：data/normalized/company-law-2018.json第182条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 90 | `company-law-2018-a183-p0-root-666` | 183 | confirmed_correct | high | 维持原实例；第183条公司因指定法定事由解散应在十五日内成立清算组并开始清算；duty、公司主体、完整动作、解散事由条件及十五日期间均正确。核对：data/normalized/company-law-2018.json第183条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 91 | `company-law-2018-a183-p0-root-667` | 183 | corrected | high | definition/清算组/有限责任公司的清算组由股东组成，股份有限公司的清算组由董事或者股东大会确定的人员组成；本句界定两类公司清算组的组成，宜作definition；actor应为清算组，conditions不应复述全句。核对：data/normalized/company-law-2018.json第183条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 92 | `company-law-2018-a183-p0-root-668` | 183 | corrected | high | permission/债权人/申请人民法院指定有关人员组成清算组进行清算；申请指定清算组的权利主体是债权人，不是公司；conditions应删除主体残片，仅保留逾期未成立清算组。核对：data/normalized/company-law-2018.json第183条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 93 | `company-law-2018-a183-p0-root-669` | 183 | corrected | high | duty/人民法院/受理债权人指定清算组的申请并及时组织清算组进行清算；“该申请”指债权人指定清算组申请，应继承668并补全受理及及时组织清算动作，不能只保留债权人一个条件。核对：data/normalized/company-law-2018.json第183条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。 |
| 94 | `company-law-2018-a184-p0-root-670` | 184 | corrected | high | power/清算组/在清算期间行使下列职权；清算组在清算期间行使法定职权是权力配置，不是other；actor不能标未标明，“下列”不是条件。 |
| 95 | `company-law-2018-a184-p1-一-671` | 184 | corrected | high | power/清算组/清理公司财产并分别编制资产负债表和财产清单；第一项是清算组职权，不是公司的other行为；去除序号并继承670的清算期间语境。 |
| 96 | `company-law-2018-a184-p2-二-672` | 184 | corrected | high | power/清算组/通知、公告债权人；第二项是清算组通知公告职权；去除序号并继承670，service阶段可保留。 |
| 97 | `company-law-2018-a184-p3-三-673` | 184 | corrected | high | power/清算组/处理与清算有关的公司未了结的业务；第三项是清算组处理未了结业务的职权；去除序号并继承670，阶段应为清算执行而非service。 |
| 98 | `company-law-2018-a184-p4-四-674` | 184 | corrected | high | power/清算组/清缴所欠税款以及清算过程中产生的税款；第四项是清算组清缴税款职权；去除序号并继承670，阶段应为清算执行而非service。 |
| 99 | `company-law-2018-a184-p5-五-675` | 184 | corrected | high | power/清算组/清理债权、债务；第五项是清算组清理债权债务职权；去除序号并继承670，阶段应为清算执行而非service。 |
| 100 | `company-law-2018-a184-p6-六-676` | 184 | corrected | high | power/清算组/处理公司清偿债务后的剩余财产；第六项是清算组处理剩余财产职权；去除序号并继承670，另保留公司清偿债务后这一顺位条件。 |

## 六、输出与只读约束

- 输出 `reviews/round2/norm-review/results/norm-c082.jsonl`，共100行，norm_id与输入一一对应，无重复、无遗漏。
- 81条 corrected 均提供完整 `corrected_template` 与 `corrected_applicability`；19条 confirmed_correct 的修正字段为 null。所有 corrected 均显式给出 `corrected_inherited_from`（无继承时为[]）。
- 未修改 inventory、黄金集、源码、normalized 或其他复核报告。
