# norm-c089 规范实例复核报告

## 一、范围与基线

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c089.jsonl`，共 **100** 个实例，顺序与输入一致。
- 文档：`company-law-2023`（《中华人民共和国公司法》2023年修订，2024-07-01施行），条文范围第147—173条。
- 已读取并核对：normalized 对应条文、`inventory_v2.json` 对应100个规范、`major-defects.md/json`、`skipped-fragments.md/json`。
- 基线校验：100/100 norm_id 唯一且存在于 inventory；compact字段与inventory一致（exceptions仅紧凑字符串与结构化对象的表示差异）；100/100原引文均为对应条文连续原文，故本轮 `corrected_quote` 均为 `null`。
- 本片无 table 实例；公司法被误隔离的5个片段位于第62、110、123条，不在本片范围。未修改 inventory、黄金集、源码或 Lean 文件。

## 二、判定统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 4 | 4% |
| corrected | 95 | 95% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **95**，medium **5**，low **0**。medium仅用于发行主体省略、形式规则或组织运行规范的建模口径，不表示实体法疑义。

## 三、confirmed_correct 清单

- `company-law-2023-a147-p1-root-533`：第147条第二款：公司发行的股票应当为记名股票；duty、公司、为记名股票、条件“公司发行的股票”、general、空例外/期间及引文均正确。
- `company-law-2023-a149-p6-root-543`：第149条末款：发起人股票采用纸面形式时，公司应标明“发起人股票”字样；duty、公司、动作、条件、general及引文均正确。
- `company-law-2023-a150-p0-root-545`：第150条第二款：公司成立前不得向股东交付股票；prohibition、公司、交付动作、成立前条件、service及引文均正确。
- `company-law-2023-a159-p1-root-576`：第159条第二款：股东会召开前二十日内或股利分配基准日前五日内不得变更股东名册；prohibition、公司、动作、两类条件、期间及引文均正确。

## 四、需工程修复清单

1. **定义与一般规则区分**：532、622、625改为definition/未标明，定义句不得复制为conditions；537、616、626等去除条号残片并修正主体。
2. **列表项继承**：539—541继承538；547—551继承546；559—564继承558；587—589继承586。列表项不能保留other、序号残片或“下列”残片条件。
3. **并列权限/禁止拆分**：148条保留两个permission（534、535）和一个prohibition（536），三者互不继承；157条保留向股东内/外转让两个permission（570、571）。
4. **复合动作去污染**：542保留记载、签名、盖章；557保留注册与公告；564是“记载撤回说明”的duty，不是撤回permission；609/610/611分离禁止、许可与10%上限。
5. **责任触发条件**：613主体改为负有责任的董事、监事、高级管理人员，conditions保留“违反前两款规定”和“给公司造成损失”，并继承609/610；符合major-defects关于责任最小规则粒度的要求。
6. **回购例外结构**：592写入594—599六项例外；593作为纯引导句rejected；594—599改为permission并继承592。600/601补前款各项继承，602—605补处置期间与情形继承。
7. **时间起算点**：553、578、582、583、585、590、591、602、603、605补齐“内”及起算事件；581补“每年”；587保留“五年”。
8. **阶段修正**：591由review改execution；608由execution改general；544/545的service、568/569/606/607的execution、590/614/615的review维持。
9. **特别规定适用条款**：577、579、619不得以“法律”或“公司”为行为主体；按procedure/exception建模并继承主规则。
10. **官方来源**：全部实例使用normalized记录的国家法律法规数据库详情页URL，未猜造链接。

## 五、需仲裁清单

- `needs_legal_review`：**0**。100条均可依现行公司法条文确定法律含义，无需外部事实或效力争议裁决。
- 建议统一建模口径（不影响verdict）：534/535的发行主体在条文中省略，本稿按股份发行语境建模为“股份有限公司”；537的法定形式规则采用procedure；616的交易行为人未明文，保留“未标明”；626的组织运行规范采用procedure。以上均为medium confidence。
- 593的拒绝属于规范粒度选择：若下游必须保留每个列举引导句，可将其作为592的结构化例外元数据，但不应生成独立动作规范。

## 六、逐条裁决总表

| # | norm_id | 条 | verdict | confidence | 关键修正/依据 |
|---:|---|---:|---|---|---|
| 1 | `company-law-2023-a147-p0-root-532` | 147 | corrected | high | 第147条（normalized L1874）本句法定义股票，不是公司行为义务；原 other、actor=公司及将定义句复制为 conditions 均不妥，改为 definition/未标明、条件为空。 definition/未标明；action=股票是公司签发的证明股东所持股份的凭证 |
| 2 | `company-law-2023-a147-p1-root-533` | 147 | confirmed_correct | high | 第147条第二款：公司发行的股票应当为记名股票；duty、公司、为记名股票、条件“公司发行的股票”、general、空例外/期间及引文均正确。 维持原实例；各字段与引文正确 |
| 3 | `company-law-2023-a148-p0-root-534` | 148 | corrected | medium | 第148条（L1887）规范面额股发行价的两个可选区间之一；删除动作末尾残片“也”，按股份发行语境将发行主体建模为股份有限公司，且本条不是从535继承的并列规则。 permission/股份有限公司；action=按票面金额确定发行价格；conditions=面额股股票的发行价格 |
| 4 | `company-law-2023-a148-p0-root-535` | 148 | corrected | medium | 第148条“可以超过票面金额”是独立的发行价格权限；删除末尾“但”的残片，主体为发行公司，并列权限之间不作继承。 permission/股份有限公司；action=超过票面金额确定发行价格；conditions=面额股股票的发行价格 |
| 5 | `company-law-2023-a148-p0-root-536` | 148 | corrected | high | 第148条“不得低于票面金额”是禁止规范，不是许可；动作须保留“低于票面金额”的完整否定对象，主体为发行公司。 prohibition/股份有限公司；action=低于票面金额确定发行价格；conditions=面额股股票的发行价格 |
| 6 | `company-law-2023-a149-p0-root-537` | 149 | corrected | medium | 第149条首句（L1900）规定股票法定形式及替代形式，不是国务院自身的行为；去除条号残片，按形式规则记为 procedure，主体为发行公司。 procedure/股份有限公司；action=采用纸面形式或者国务院证券监督管理机构规定的其他形式 |
| 7 | `company-law-2023-a149-p1-root-538` | 149 | corrected | high | 第149条第二款：纸面股票应载明事项的义务主体是发行公司，不是国务院；条件应保留“股票采用纸面形式的”，删除无意义“下列”。 duty/股份有限公司；action=载明下列主要事项；conditions=股票采用纸面形式的 |
| 8 | `company-law-2023-a149-p2-一-539` | 149 | corrected | high | 第149条第二款第一项是纸面股票记载义务的内容；继承538的duty和适用条件，去除序号残片。 duty/股份有限公司；action=载明公司名称；conditions=股票采用纸面形式的；inherit=538 |
| 9 | `company-law-2023-a149-p3-二-540` | 149 | corrected | high | 第149条第二款第二项应继承纸面股票记载义务；原other、序号动作及自引条件错误。 duty/股份有限公司；action=载明公司成立日期或者股票发行的时间；conditions=股票采用纸面形式的；inherit=538 |
| 10 | `company-law-2023-a149-p4-三-541` | 149 | corrected | high | 第149条第二款第三项是记载义务，包含面额股与无面额股的替代内容；继承538并删除项号，不能把无面额股条件误加给全部内容。 duty/股份有限公司；action=载明股票种类、票面金额及代表的股份数；发行无面额股的，载明股份数；conditions=股票采用纸面形式的；inherit=538 |
| 11 | `company-law-2023-a149-p5-root-542` | 149 | corrected | high | 第149条第五款（L1900）含公司记载编号、公司盖章及法定代表人签名的复合义务；补全复合主体，保留纸面形式条件。 duty/股份有限公司、法定代表人；action=载明股票的编号，由法定代表人签名，公司盖章；conditions=股票采用纸面形式的 |
| 12 | `company-law-2023-a149-p6-root-543` | 149 | confirmed_correct | high | 第149条末款：发起人股票采用纸面形式时，公司应标明“发起人股票”字样；duty、公司、动作、条件、general及引文均正确。 维持原实例；各字段与引文正确 |
| 13 | `company-law-2023-a150-p0-root-544` | 150 | corrected | high | 第150条首句（L1913）“成立后，即向股东正式交付股票”设定交付义务；原other、条号动作及整句条件错误，service阶段正确。 duty/股份有限公司；action=向股东正式交付股票；conditions=股份有限公司成立后 |
| 14 | `company-law-2023-a150-p0-root-545` | 150 | confirmed_correct | high | 第150条第二款：公司成立前不得向股东交付股票；prohibition、公司、交付动作、成立前条件、service及引文均正确。 维持原实例；各字段与引文正确 |
| 15 | `company-law-2023-a151-p0-root-546` | 151 | corrected | high | 第151条首句（L1926）决议主体是股东会而非公司；条件应保留“公司发行新股”，不是“下列”。 duty/股东会；action=对下列事项作出决议；conditions=公司发行新股 |
| 16 | `company-law-2023-a151-p1-一-547` | 151 | corrected | high | 第151条第一项继承股东会决议义务；原other及序号残片错误，补全“对新股种类及数额作出决议”。 duty/股东会；action=对新股种类及数额作出决议；conditions=公司发行新股；inherit=546 |
| 17 | `company-law-2023-a151-p2-二-548` | 151 | corrected | high | 第151条第二项是股东会应决议的新股发行价格事项；继承546并改为duty。 duty/股东会；action=对新股发行价格作出决议；conditions=公司发行新股；inherit=546 |
| 18 | `company-law-2023-a151-p3-三-549` | 151 | corrected | high | 第151条第三项是决议内容，不是决议期间；继承546，time_scope保持空，起止日期属于决议对象。 duty/股东会；action=对新股发行的起止日期作出决议；conditions=公司发行新股；inherit=546 |
| 19 | `company-law-2023-a151-p4-四-550` | 151 | corrected | high | 第151条第四项继承股东会决议义务；原other、序号及自引条件错误。 duty/股东会；action=对向原有股东发行新股的种类及数额作出决议；conditions=公司发行新股；inherit=546 |
| 20 | `company-law-2023-a151-p5-五-551` | 151 | corrected | high | 第151条第五项仅针对发行无面额股的情形；继承546，并保留“发行无面额股的”条件。 duty/股东会；action=对发行无面额股时新股发行所得股款计入注册资本的金额作出决议；conditions=公司发行新股；发行无面额股的；inherit=546 |
| 21 | `company-law-2023-a151-p6-root-552` | 151 | corrected | high | 第151条末句（L1926）是公司发行新股时的作价权限；原条件错抄第五项，应改为“公司发行新股”。 permission/公司；action=根据公司经营情况和财务状况确定其作价方案；conditions=公司发行新股 |
| 22 | `company-law-2023-a152-p0-root-553` | 152 | corrected | high | 第152条首句（L1939）授权主体是公司章程或者股东会，不是公司；保留三年和已发行股份百分之五十的双重限制。 permission/公司章程或者股东会；action=授权董事会在三年内决定发行不超过已发行股份百分之五十的股份；time=三年内 |
| 23 | `company-law-2023-a152-p0-root-554` | 152 | corrected | high | 第152条“但”句是对董事会授权权限的保留：以非货币财产作价出资仍须股东会决议；主体改为股东会并标记例外优先级。 duty/股东会；action=对以非货币财产作价出资作出决议；conditions=以非货币财产作价出资；inherit=553 |
| 24 | `company-law-2023-a152-p1-root-555` | 152 | corrected | high | 第152条第二款（L1939）是董事会按授权发行后修改章程记载事项的表决豁免；原公司主体、整句条件及缺失继承错误。 procedure/董事会；action=修改公司章程该项记载事项不需再由股东会表决；conditions=董事会依照前款规定决定发行股份；导致公司注册资本、已发行股份数发生变化；inherit=553 |
| 25 | `company-law-2023-a153-p0-root-556` | 153 | corrected | high | 第153条（L1952）决议主体是董事会；条件完整保留章程或股东会授权，决议通过门槛为全体董事三分之二以上。 duty/董事会；action=经全体董事三分之二以上通过；conditions=公司章程或者股东会授权董事会决定发行新股 |
| 26 | `company-law-2023-a154-p0-root-557` | 154 | corrected | high | 第154条首句（L1965）含注册和公告两项义务，适用条件为公司向社会公开募集股份；原conditions为空。 duty/股份有限公司；action=经国务院证券监督管理机构注册，公告招股说明书；conditions=公司向社会公开募集股份 |
| 27 | `company-law-2023-a154-p1-root-558` | 154 | corrected | high | 第154条第二款是招股说明书内容义务；删除无意义“下列”条件，继承557的公开募集条件并补足公司章程附件要求。 duty/股份有限公司；action=附有公司章程并载明下列事项；conditions=公司向社会公开募集股份；inherit=557 |
| 28 | `company-law-2023-a154-p2-一-559` | 154 | corrected | high | 第154条第一项是招股说明书必备内容，不是other；继承558的记载义务和557的公开募集条件。 duty/股份有限公司；action=在招股说明书中载明发行的股份总数；conditions=公司向社会公开募集股份；inherit=558 |
| 29 | `company-law-2023-a154-p3-二-560` | 154 | corrected | high | 第154条第二项是招股说明书必备内容；保留面额股与无面额股的择一表述，继承558。 duty/股份有限公司；action=在招股说明书中载明面额股的票面金额和发行价格或者无面额股的发行价格；conditions=公司向社会公开募集股份；inherit=558 |
| 30 | `company-law-2023-a154-p4-三-561` | 154 | corrected | high | 第154条第三项是募集资金用途的法定记载内容；原other和自引条件错误。 duty/股份有限公司；action=在招股说明书中载明募集资金的用途；conditions=公司向社会公开募集股份；inherit=558 |
| 31 | `company-law-2023-a154-p5-四-562` | 154 | corrected | high | 第154条第四项是招股说明书必备内容；改为duty并继承558。 duty/股份有限公司；action=在招股说明书中载明认股人的权利和义务；conditions=公司向社会公开募集股份；inherit=558 |
| 32 | `company-law-2023-a154-p6-五-563` | 154 | corrected | high | 第154条第五项是招股说明书必备内容；删除“下列”残片条件并继承558。 duty/股份有限公司；action=在招股说明书中载明股份种类及其权利和义务；conditions=公司向社会公开募集股份；inherit=558 |
| 33 | `company-law-2023-a154-p7-六-564` | 154 | corrected | high | 第154条第六项（L1965）不是赋予公司撤回权，而是要求在招股说明书中记载逾期未募足时认股人的撤回说明；模态必须为duty。 duty/股份有限公司；action=在招股说明书中载明本次募股的起止日期及逾期未募足时认股人可以撤回所认股份的说明；conditions=公司向社会公开募集股份；inherit=558 |
| 34 | `company-law-2023-a154-p8-root-565` | 154 | corrected | high | 第154条末句是设立时发行股份的招股说明书补充记载义务；保留设立时条件并继承558的公开募集语境。 duty/股份有限公司；action=载明发起人认购的股份数；conditions=公司设立时发行股份的；公司向社会公开募集股份；inherit=558 |
| 35 | `company-law-2023-a155-p0-root-566` | 155 | corrected | high | 第155条（L1978）义务主体是公开募集股份的公司；原缺失适用条件，补入“公司向社会公开募集股份”。 duty/股份有限公司；action=由依法设立的证券公司承销，签订承销协议；conditions=公司向社会公开募集股份 |
| 36 | `company-law-2023-a156-p0-root-567` | 156 | corrected | high | 第156条首句（L1991）适用前提是公司向社会公开募集股份；原条件为空。 duty/股份有限公司；action=同银行签订代收股款协议；conditions=公司向社会公开募集股份 |
| 37 | `company-law-2023-a156-p1-root-568` | 156 | corrected | high | 第156条第二款：义务主体是代收股款的银行，动作完整；把主体重复作为condition不妥，改为空条件，execution阶段保留。 duty/银行；action=按照协议代收和保存股款，向缴纳股款的认股人出具收款单据，并向有关部门出具收款证明 |
| 38 | `company-law-2023-a156-p2-root-569` | 156 | corrected | high | 第156条第三款“募足股款后，应予公告”是公告义务；原other、整句动作和整句条件错误。 duty/公司；action=公告；conditions=公司发行股份募足股款后 |
| 39 | `company-law-2023-a157-p0-root-570` | 157 | corrected | high | 第157条首句（L2004）权利主体是股份有限公司股东，不是公司；删除动作末尾“也”，保留向其他股东转让的权限。 permission/股份有限公司的股东；action=向其他股东转让股份 |
| 40 | `company-law-2023-a157-p0-root-571` | 157 | corrected | high | 第157条首句的第二个独立许可：股东可向股东以外的人转让股份；原公司主体错误。 permission/股份有限公司的股东；action=向股东以外的人转让股份 |
| 41 | `company-law-2023-a157-p0-root-572` | 157 | corrected | high | 第157条后句（L2004）是章程限制股份转让时的程序规则；主体为转让股东，继承570/571两项转让许可。 procedure/股份有限公司的股东；action=按照公司章程的规定转让股份；conditions=公司章程对股份转让有限制；inherit=570,571 |
| 42 | `company-law-2023-a158-p0-root-573` | 158 | corrected | high | 第158条（L2017）明文主体为股东；原“未标明”错误，动作已完整，空条件适当。 duty/股东；action=在依法设立的证券交易场所进行或者按照国务院规定的其他方式进行转让 |
| 43 | `company-law-2023-a159-p0-root-574` | 159 | corrected | high | 第159条首句（L2030）是股票转让方式规则，主体为股东，不是“法律”；去除条号残片并保留法定替代方式。 procedure/股东；action=以背书方式或者法律、行政法规规定的其他方式转让股票；conditions=股票的转让 |
| 44 | `company-law-2023-a159-p0-root-575` | 159 | corrected | high | 第159条首句后段“转让后由公司……”设定股东名册记载义务；原other和整句条件错误。 duty/公司；action=将受让人的姓名或者名称及住所记载于股东名册；conditions=转让后 |
| 45 | `company-law-2023-a159-p1-root-576` | 159 | confirmed_correct | high | 第159条第二款：股东会召开前二十日内或股利分配基准日前五日内不得变更股东名册；prohibition、公司、动作、两类条件、期间及引文均正确。 维持原实例；各字段与引文正确 |
| 46 | `company-law-2023-a159-p1-root-577` | 159 | corrected | high | 第159条第二款末句是上市公司股东名册变更的特别法适用规则，不是“法律”自身行为；继承576并删除重复的例外条件。 procedure/上市公司；action=对上市公司股东名册变更适用法律、行政法规或者国务院证券监督管理机构的另行规定；conditions=法律、行政法规或者国务院证券监督管理机构对上市公司股东名册变更另有规定；inherit=576 |
| 47 | `company-law-2023-a160-p0-root-578` | 160 | corrected | high | 第160条首句（L2043）含“不得”，应为prohibition；主体为持股股东，期间须保留证券交易所上市交易之日起的起算点。 prohibition/股东；action=转让公司公开发行股份前已发行的股份；conditions=公司股票在证券交易所上市交易；time=自公司股票在证券交易所上市交易之日起一年内 |
| 48 | `company-law-2023-a160-p0-root-579` | 160 | corrected | high | 第160条首句末段是上市公司股东、实际控制人股份转让的特别规定适用条款；原actor=法律错误，继承578。 procedure/上市公司的股东、实际控制人；action=转让本公司股份时适用法律、行政法规或者国务院证券监督管理机构的另行规定；conditions=法律、行政法规或者国务院证券监督管理机构对上市公司的股东、实际控制人转让其所持有的本公司股份另有规定；inherit=578 |
| 49 | `company-law-2023-a160-p1-root-580` | 160 | corrected | high | 第160条第二款首段（L2043）义务主体是董事、监事、高级管理人员；原公司主体及错抄例外条件错误，年度转让上限由581单独承载。 duty/公司董事、监事、高级管理人员；action=向公司申报所持有的本公司的股份及其变动情况 |
| 50 | `company-law-2023-a160-p1-root-581` | 160 | corrected | high | 第160条第二款首段后段是董事、监事、高级管理人员年度转让上限；删除错抄的特别规定条件，补“每年”期间并继承580的主体。 prohibition/公司董事、监事、高级管理人员；action=在就任时确定的任职期间每年转让超过其所持有本公司股份总数百分之二十五的股份；conditions=在就任时确定的任职期间；time=每年；inherit=580 |
| 51 | `company-law-2023-a160-p1-root-582` | 160 | corrected | high | 第160条第二款“所持本公司股份……”继承580的主体，含“不得”却标为other；补上市交易之日起一年内期间。 prohibition/公司董事、监事、高级管理人员；action=转让所持本公司股份；conditions=公司股票上市交易；time=自公司股票上市交易之日起一年内；inherit=580 |
| 52 | `company-law-2023-a160-p1-root-583` | 160 | corrected | high | 第160条第二款“上述人员”指董事、监事、高级管理人员；原actor=人员过泛、缺半年期间，并应继承580而非仅继承582。 prohibition/公司董事、监事、高级管理人员；action=转让其所持有的本公司股份；conditions=上述人员离职后；time=离职后半年内；inherit=580 |
| 53 | `company-law-2023-a160-p1-root-584` | 160 | corrected | high | 第160条第二款末句赋予章程设置其他限制的权限；原公司主体和“离职后半年内”条件错误，本句明文列明主体无需继承。 permission/公司章程；action=对公司董事、监事、高级管理人员转让其所持有的本公司股份作出其他限制性规定 |
| 54 | `company-law-2023-a160-p2-root-585` | 160 | corrected | high | 第160条第三款（L2043）义务主体是质权人，不是行政法规；补限制转让期限期间并保留出质前提。 prohibition/质权人；action=在限制转让期限内行使质权；conditions=股份在法律、行政法规规定的限制转让期限内出质；time=限制转让期限内 |
| 55 | `company-law-2023-a161-p0-root-586` | 161 | corrected | high | 第161条首句（L2056）权利主体是投反对票股东；原未标明、动作混入除外、条件遗漏反对票要件，且例外应由“公开发行股份的公司除外”精确表达。 permission/对股东会该项决议投反对票的股东；action=请求公司按照合理的价格收购其股份；conditions=对股东会该项决议投反对票；有下列情形之一；exceptions=公开发行股份的公司除外 |
| 56 | `company-law-2023-a161-p1-一-587` | 161 | corrected | high | 第161条第一项（L2056）是回购请求权的触发情形而非独立公司义务；继承586，保留连续五年、盈利及符合分配条件三项要件和例外。 other/公司；action=连续五年不向股东分配利润而该五年连续盈利并且符合本法规定的分配利润条件；conditions=对股东会该项决议投反对票；公司连续五年不向股东分配利润；公司该五年连续盈利；符合本法规定的分配利润条件；exceptions=公开发行股份的公司除外；time=五年；inherit=586 |
| 57 | `company-law-2023-a161-p2-二-588` | 161 | corrected | high | 第161条第二项是“公司转让主要财产”触发回购请求权；原“有下列情形之一”残片条件应改为完整trigger并继承586。 other/公司；action=转让主要财产；conditions=对股东会该项决议投反对票；公司转让主要财产；exceptions=公开发行股份的公司除外；inherit=586 |
| 58 | `company-law-2023-a161-p3-三-589` | 161 | corrected | high | 第161条第三项是复合触发情形，含公司解散事由和股东会存续决议；补全复合主体、条件并继承586。 other/公司、股东会；action=章程规定的营业期限届满或者其他解散事由出现时，股东会通过决议修改章程使公司存续；conditions=对股东会该项决议投反对票；公司章程规定的营业期限届满或者章程规定的其他解散事由出现；股东会通过决议修改章程使公司存续；exceptions=公开发行股份的公司除外；inherit=586 |
| 59 | `company-law-2023-a161-p4-root-590` | 161 | corrected | high | 第161条第四款（L2056）诉讼主体是股东；保留60日协商失败条件和90日起诉期间，并继承586的回购请求权要件及例外。 permission/股东；action=自股东会决议作出之日起九十日内向人民法院提起诉讼；conditions=自股东会决议作出之日起六十日内，股东与公司不能达成股份收购协议；对股东会该项决议投反对票；有下列情形之一；exceptions=公开发行股份的公司除外；time=自股东会决议作出之日起九十日内；inherit=586 |
| 60 | `company-law-2023-a161-p5-root-591` | 161 | corrected | high | 第161条第五款是收购后股份处置义务，不是诉讼阶段；改为execution，期间写为六个月内并继承586。 duty/公司；action=在六个月内依法转让或者注销；conditions=公司因本条第一款规定的情形收购的本公司股份；time=六个月内；inherit=586 |
| 61 | `company-law-2023-a162-p0-root-592` | 162 | corrected | high | 第162条首句（L2069）原则性禁止正确，但同条列明六项例外；将六项例外写入applicability并链接594—599，避免主禁令被无条件适用。 prohibition/公司；action=收购本公司股份；exceptions=减少公司注册资本；与持有本公司股份的其他公司合并；将股份用于员工持股计划或者股权激励；股东因对股东会作出的公司合并、分立决议持异议，要求公司收购其股份；将股份用于转换公司发行的可转换为股票的公司债券；上市公司为维护公司价值及股东权益所必需 |
| 62 | `company-law-2023-a162-p0-root-593` | 162 | rejected | high | 第162条“但是，有下列情形之一的除外：”仅是连接主禁令与六项例外的引导句，无独立动作；其实体内容由592及594—599承载，拒绝为避免重复和“除外”残片规范。 拒绝：纯例外引导句，无独立规范动作 |
| 63 | `company-law-2023-a162-p1-一-594` | 162 | corrected | high | 第162条第一项（L2069）是禁止收购原则的法定例外，实质为公司可为此收购；删除项号，继承592。 permission/公司；action=收购本公司股份；conditions=减少公司注册资本；inherit=592 |
| 64 | `company-law-2023-a162-p2-二-595` | 162 | corrected | high | 第162条第二项是合并情形下收购禁止的例外；改为permission并继承592。 permission/公司；action=收购本公司股份；conditions=与持有本公司股份的其他公司合并；inherit=592 |
| 65 | `company-law-2023-a162-p3-三-596` | 162 | corrected | high | 第162条第三项是员工持股计划或股权激励用途的收购例外；删除项号并继承592。 permission/公司；action=收购本公司股份；conditions=将股份用于员工持股计划或者股权激励；inherit=592 |
| 66 | `company-law-2023-a162-p4-四-597` | 162 | corrected | high | 第162条第四项是异议股东请求收购的例外情形；改为permission，条件保留合并/分立决议、异议和要求收购。 permission/公司；action=收购本公司股份；conditions=股东因对股东会作出的公司合并、分立决议持异议，要求公司收购其股份；inherit=592 |
| 67 | `company-law-2023-a162-p5-五-598` | 162 | corrected | high | 第162条第五项是可转债转换用途的收购例外；删除项号并继承592。 permission/公司；action=收购本公司股份；conditions=将股份用于转换公司发行的可转换为股票的公司债券；inherit=592 |
| 68 | `company-law-2023-a162-p6-六-599` | 162 | corrected | high | 第162条第六项仅适用于上市公司且以为维护公司价值及股东权益所必需为条件；补主体并继承592。 permission/上市公司；action=收购本公司股份；conditions=为维护公司价值及股东权益所必需；inherit=592 |
| 69 | `company-law-2023-a162-p7-root-600` | 162 | corrected | high | 第162条第二款首段（L2069）字段本身正确，但“前款第一项、第二项”指向594/595，原继承为空；补全继承。 duty/公司；action=经股东会决议；conditions=公司因前款第一项、第二项规定的情形收购本公司股份的；inherit=594,595 |
| 70 | `company-law-2023-a162-p7-root-601` | 162 | corrected | high | 第162条第二款后段字段正确，但“前款第三项、第五项、第六项”指向596/598/599，原继承为空；补全继承。 permission/公司；action=按照公司章程或者股东会的授权，经三分之二以上董事出席的董事会会议决议；conditions=公司因前款第三项、第五项、第六项规定的情形收购本公司股份的；inherit=596,598,599 |
| 71 | `company-law-2023-a162-p8-root-602` | 162 | corrected | high | 第162条第三款首段（L2069）期间须保留“自收购之日起”起算点；继承主规则592和第一项594。 duty/公司；action=自收购之日起十日内注销；conditions=公司依照本条第一款规定收购本公司股份后，属于第一项情形的；time=自收购之日起十日内；inherit=592,594 |
| 72 | `company-law-2023-a162-p8-root-603` | 162 | corrected | high | 第162条第三款中段承接上段收购后处置规则，并对应第二、四项；补六个月期间及602/595/597继承。 duty/公司；action=在六个月内转让或者注销；conditions=属于第二项、第四项情形的；time=六个月内；inherit=602,595,597 |
| 73 | `company-law-2023-a162-p8-root-604` | 162 | corrected | high | 第162条第三款后段首句是10%持股上限；原动作遗漏“合计持有”对象，并应继承602的处置语境及596/598/599情形。 prohibition/公司；action=合计持有超过本公司已发行股份总数百分之十的本公司股份；conditions=属于第三项、第五项、第六项情形的；inherit=602,596,598,599 |
| 74 | `company-law-2023-a162-p8-root-605` | 162 | corrected | high | 第162条第三款后段末句是三年处置义务；期间改为“三年内”，补602及三项情形的继承。 duty/公司；action=在三年内转让或者注销；conditions=属于第三项、第五项、第六项情形的；time=三年内；inherit=602,596,598,599 |
| 75 | `company-law-2023-a162-p9-root-606` | 162 | corrected | high | 第162条第四款首句（L2069）义务主体明确为上市公司；原泛称公司应修正，其余动作、条件和execution阶段正确。 duty/上市公司；action=依照《中华人民共和国证券法》的规定履行信息披露义务；conditions=上市公司收购本公司股份的 |
| 76 | `company-law-2023-a162-p9-root-607` | 162 | corrected | high | 第162条第四款后句主体为上市公司；除补主体外，“第一款第三项、第五项、第六项”应链接596/598/599。 duty/上市公司；action=通过公开的集中交易方式进行；conditions=上市公司因本条第一款第三项、第五项、第六项规定的情形收购本公司股份的；inherit=596,598,599 |
| 77 | `company-law-2023-a162-p10-root-608` | 162 | corrected | high | 第162条末款（L2069）是一般性质权标的禁止；原条件错抄上一句，阶段应为general而非仅execution。 prohibition/公司；action=接受本公司的股份作为质权的标的 |
| 78 | `company-law-2023-a163-p0-root-609` | 163 | corrected | high | 第163条首句（L2082）原动作混入“除外”、例外仅存“除外”残片；应将员工持股计划完整写入exceptions并净化禁止动作。 prohibition/公司；action=为他人取得本公司或者其母公司的股份提供赠与、借款、担保以及其他财务资助；exceptions=公司实施员工持股计划的除外 |
| 79 | `company-law-2023-a163-p1-root-610` | 163 | corrected | high | 第163条第二款首段（L2082）是附公司利益和决议程序的财务资助许可；10%上限由611单独承载，原动作混入上限，继承609的禁止例外关系。 permission/公司；action=为他人取得本公司或者其母公司的股份提供财务资助；conditions=为公司利益；经股东会决议，或者董事会按照公司章程或者股东会的授权作出决议；inherit=609 |
| 80 | `company-law-2023-a163-p1-root-611` | 163 | corrected | high | 第163条第二款首段“但”后是累计资助总额10%上限；补“使财务资助的累计总额”对象，并继承610的两项程序条件。 prohibition/公司；action=使财务资助的累计总额超过已发行股本总额的百分之十；conditions=为公司利益；经股东会决议，或者董事会按照公司章程或者股东会的授权作出决议；inherit=610 |
| 81 | `company-law-2023-a163-p1-root-612` | 163 | corrected | high | 第163条第二款后段（L2082）决议主体是董事会，不是公司；条件应限定于按章程或股东会授权作出财务资助决议，继承610。 duty/董事会；action=作出决议经全体董事的三分之二以上通过；conditions=董事会按照公司章程或者股东会的授权作出决议；公司可以为他人取得本公司或者其母公司的股份提供财务资助；inherit=610 |
| 82 | `company-law-2023-a163-p2-root-613` | 163 | corrected | high | 第163条第三款（L2082）责任主体是负有责任的董事、监事、高级管理人员；按major-defects的责任粒度要求，保留违反前两款规定和造成损失两项触发条件，继承609/610。 liability/负有责任的董事、监事、高级管理人员；action=承担赔偿责任；conditions=违反前两款规定；给公司造成损失；inherit=609,610 |
| 83 | `company-law-2023-a164-p0-root-614` | 164 | corrected | high | 第164条首句（L2095）权利主体是股东，不是未标明；条件是股票被盗、遗失或灭失，review阶段正确。 permission/股东；action=依照《中华人民共和国民事诉讼法》规定的公示催告程序，请求人民法院宣告该股票失效；conditions=股票被盗、遗失或者灭失 |
| 84 | `company-law-2023-a164-p0-root-615` | 164 | corrected | high | 第164条后句申请主体是股东，不是人民法院；保留法院宣告失效后的条件并继承614程序链。 permission/股东；action=向公司申请补发股票；conditions=人民法院宣告该股票失效后；inherit=614 |
| 85 | `company-law-2023-a165-p0-root-616` | 165 | corrected | medium | 第165条（L2108）“上市公司的股票”是适用对象而非行为主体，原公司主体错误；条文未明示交易行为人，保留未标明，去除条号残片。 procedure/未标明；action=依照有关法律、行政法规及证券交易所交易规则上市交易；conditions=上市公司的股票 |
| 86 | `company-law-2023-a166-p0-root-617` | 166 | corrected | high | 第166条（L2121）义务主体明确为上市公司；原泛称公司应修正，其余字段正确。 duty/上市公司；action=依照法律、行政法规的规定披露相关信息 |
| 87 | `company-law-2023-a167-p0-root-618` | 167 | corrected | high | 第167条首句（L2134）权利主体是自然人股东的合法继承人；原未标明错误，死亡后条件正确。 permission/自然人股东的合法继承人；action=继承股东资格；conditions=自然人股东死亡后 |
| 88 | `company-law-2023-a167-p0-root-619` | 167 | corrected | high | 第167条“但是”句是股东资格继承许可的章程例外；原整句动作/条件重复，改为章程另行规定适用规则并继承618。 procedure/股份转让受限的股份有限公司；action=股东资格继承适用公司章程的另行规定；conditions=股份转让受限的股份有限公司的章程另有规定；inherit=618 |
| 89 | `company-law-2023-a168-p0-root-620` | 168 | corrected | high | 第168条首句（L2147）适用主体是国家出资公司的组织机构，不是国家；去除条号残片并净化动作。 procedure/国家出资公司；action=组织机构适用本章规定 |
| 90 | `company-law-2023-a168-p0-root-621` | 168 | corrected | high | 第168条首句后段是本章无规定时的补充适用规则；主体应为国家出资公司，继承620。 procedure/国家出资公司；action=适用本法其他规定；conditions=本章没有规定；inherit=620 |
| 91 | `company-law-2023-a168-p1-root-622` | 168 | corrected | high | 第168条第二款（L2147）是“国家出资公司”的法定定义；原actor=国家及将定义句复制为条件错误，改为definition/未标明、条件为空。 definition/未标明；action=国家出资公司是指国家出资的国有独资公司、国有资本控股公司，包括国家出资的有限责任公司、股份有限公司 |
| 92 | `company-law-2023-a169-p0-root-623` | 169 | corrected | high | 第169条首句（L2159）配置国务院或地方人民政府代表国家履行出资人职责并享有权益的权力；原国家主体和条号残片错误。 power/国务院或者地方人民政府；action=代表国家依法履行出资人职责，享有出资人权益；conditions=国家出资公司 |
| 93 | `company-law-2023-a169-p0-root-624` | 169 | corrected | high | 第169条首句后段授权主体包括国务院和地方人民政府，原仅写国务院；继承623并保留本级政府授权结构。 permission/国务院或者地方人民政府；action=授权国有资产监督管理机构或者其他部门、机构代表本级人民政府对国家出资公司履行出资人职责；conditions=国家出资公司；inherit=623 |
| 94 | `company-law-2023-a169-p1-root-625` | 169 | corrected | high | 第169条第二款（L2159）“以下统称为”是法定定义；原other、政府主体及自引条件错误。 definition/未标明；action=代表本级人民政府履行出资人职责的机构、部门统称为履行出资人职责的机构 |
| 95 | `company-law-2023-a170-p0-root-626` | 170 | corrected | medium | 第170条（L2171）规范中共组织在国家出资公司中的组织运行；原国家主体和条号残片错误，procedure表示组织职能运行。 procedure/国家出资公司中中国共产党的组织；action=按照中国共产党章程的规定发挥领导作用，研究讨论公司重大经营管理事项，支持公司的组织机构依法行使职权 |
| 96 | `company-law-2023-a171-p0-root-627` | 171 | corrected | high | 第171条（L2183）“由履行出资人职责的机构制定”配置章程制定权；原公司主体、other及条号残片错误。 power/履行出资人职责的机构；action=制定国有独资公司章程 |
| 97 | `company-law-2023-a172-p0-root-628` | 172 | corrected | high | 第172条首句（L2195）是国有独资公司的组织机构安排；主体不是公司泛称，动作应完整保留不设股东会及职权代行。 procedure/国有独资公司；action=不设股东会，由履行出资人职责的机构行使股东会职权 |
| 98 | `company-law-2023-a172-p0-root-629` | 172 | corrected | high | 第172条后句（L2195）是部分职权授权权限，原动作混入但书保留事项；将保留事项完整写入exceptions并继承628。 permission/履行出资人职责的机构；action=授权公司董事会行使股东会的部分职权；exceptions=公司章程的制定和修改，公司的合并、分立、解散、申请破产，增加或者减少注册资本，分配利润，应当由履行出资人职责的机构决定；inherit=628 |
| 99 | `company-law-2023-a172-p0-root-630` | 172 | corrected | high | 第172条“但”后是不得授权董事会的保留决定事项；主体应为履行出资人职责的机构，原公司主体错误，继承629。 duty/履行出资人职责的机构；action=决定公司章程的制定和修改、公司的合并、分立、解散、申请破产、增加或者减少注册资本、分配利润；inherit=629 |
| 100 | `company-law-2023-a173-p0-root-631` | 173 | corrected | high | 第173条首句（L2207）主体是国有独资公司的董事会；原公司泛称和条号残片错误，其余procedure/general正确。 procedure/国有独资公司的董事会；action=依照本法规定行使职权 |

## 七、完整性校验

- JSONL共100行；norm_id 100/100唯一、与输入顺序一致；verdict统计合计100。
- 95个corrected行均含完整corrected_template与corrected_applicability；confirmed_correct/rejected行修正对象均为null。
- 所有corrected_inherited_from使用完整norm_id、目标存在、无自引用且继承关系无环；conditions/exceptions的scope指向实际来源条文区间。
- 原引文100/100准确，未扩展或伪造quote；table metadata均无需修正。
- 本报告仅覆盖分配切片，不推断全库错误率。完整机器可读裁决见 [norm-c089.jsonl](<reviews/round2/norm-review/results/norm-c089.jsonl>)。
