# norm-c154 规范实例逐条复核报告

## 一、范围、依据与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c154.jsonl` 全部 **100** 个实例，覆盖《中华人民共和国香港特别行政区基本法》第158、159、160条及第160条所含附件一、附件二、附件三和历次修正/纳入决定。
- 原文依据：逐条读取 `data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json` 第158—160条。程序校验确认 **100/100 quote 均为对应条文的逐字连续引文**；其中449原引文虽真实但只截取首句，本报告为完整承载废止效果而扩展为第142段全文。
- 库存核对：逐条比对 `data/semantic/inventory_v2.json` 对应 template、applicability、span、inherited_from、table。100条均能在当前inventory定位；compact与inventory字段一致（377的exceptions仅为字符串/对象存储形式差异）。
- 专家材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。major两项针对劳动合同法、立法法，不直接涉及本片；沿用其‘对象不得替代主体、连接词/依据状语不得成为动作残片、条件中的情态词不得独立触发模态、触发条件不得丢失’口径。
- skipped-fragments：该文档当前inventory仅余 **13** 个 skipped_fragments，全部是附件标记、附件标题或图案说明，均不在本片100条内；专家报告统计的173与当前inventory不一致，应以当前库存为准。当前inventory已将附件三纳入清单、选举/表决规则及组成表行恢复为norm，本片无需新增skipped恢复。
- 专家报告勘误：`skipped-fragments.md/json` 代表性第5项把维护国家安全法纳入决定误写为‘第十二届’；normalized第100段和inventory均明确为 **第十三届全国人大常委会第二十次会议**。本报告以normalized原文为准。
- 官方来源：国家法律法规数据库《中华人民共和国香港特别行政区基本法》<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>。

## 二、判定口径

1. **模态**：权限配置用power，义务用duty，禁止用prohibition，准许/选择用permission，程序用procedure，组成/等同/范围界定用definition，任期、继续效力、废止等法律结果用effect。bare附件三列名项在纳入/删除主干语境下按applicability/incorporation保留为procedure，不因缺少谓语而误当纯目录。
2. **主体**：只把实际行为人写入actor_role。‘法律’‘选举法’‘国家财政部’‘中国科学院’等在多条中分别是规范来源、聘任主体或候选人pool，不能替代提名/适用主体；未明示提名机关时记‘未标明’。
3. **动作与后果**：action_key去除条号、项号、会议名称和整句复述，保留行为核心；任命、报批/备案、通过、废止等次级法律效果放入consequence。复合行为建议后续拆分，本报告受一行一实例约束，以主actor+action+consequence完整承载。
4. **条件与例外**：删除‘下列’占位和整句自指条件；展开人数、席次、表决比例、期限、名单/投票方式等真实要件。‘除……外’按作用分别进入conditions或exceptions，不得整句重复。
5. **阶段**：第158条案件解释、法案表决及资格审查用decision；解释/修改/列入议程前的征询、听取意见用pre_decision；禁止诉讼用review；附件三地方公布或立法实施用execution；权限、组成、选举程序、修法与效力衔接用general。
6. **版本时间**：1990年附件一/二标注2010修正前，2010修正案标注2012选举适用，2021修订版标注2021年3月31日起。决定通过日期不轻率等同于被纳入法律的生效日；仅在原文明确时写实施日期。
7. **table/quote**：100条原table均为{}且适当。362、399、406的组成表由inventory中的a160-row-482—485、491—494、497—501单独承载；410—414是行内枚举，不是表格对象。100条原quote均逐字准确，仅449需扩展引文以覆盖同段废止效果。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| 复核实例 | 100 | 100% |
| confirmed_correct | 0 | 0% |
| corrected | 96 | 96% |
| rejected | 4 | 4% |
| needs_legal_review | 0 | 0% |

置信度：high **88**，medium **12**，low **0**。所有100条均作出实体可执行判定；复合规则拆分、少数未明示主体和阶段映射标为medium。

### 拒绝实例

| norm_id | 处理 |
|---|---|
| `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p26-一-374` | 纯组成表引领句，自身不规定任何议员类别或人数；第二届、第三届组成由后续a160-row-486至490等表格行承载，应合并入表格行/373的组成语境，不独立成规范。 |
| `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p122-root-409` | 纯名额表引领句，自身不含任何界别或席数；具体划分及名额由410至414承载，应合并为这些定义/组成规则的条件，不独立成规范。 |
| `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p128-root-415` | 纯产生方式引领句，自身不含委员类别、提名主体或选举办法；应把‘四、选举委员会以下列方式产生’语境并入416至433，不独立成规范。 |
| `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p135-root-438` | 与437同quote、同span的重复碎片，action仅为‘不少于15名’，没有独立主体或完整动作；应合并入437的每界别15名条件，拒绝重复实例。 |


## 四、重点修复与证据

- **第158条**：350的义务主体应为香港终审法院，模态为duty；351的‘以……为准’主体是香港法院；352是解释前判决不受影响的例外效果；353是解释前征询程序。
- **第159条**：354、355分别配置修改权和修改提案权；356的提出主体是香港特区出席全国人大会议的代表团，三项同意条件不得丢失；357主体是基本法委员会；358禁止条件被截断。
- **第160条主干**：359、360的调整对象不能充当主体；旧法采用、继续有效和抵触处理须区分效果与程序。
- **附件一、二**：361—380普遍存在other泛化、政府/全国人大/个人错绑、‘下列’占位和错误继承。376原继承375应清除；378、379应继承377的程序范围及例外。
- **附件三**：381—394的 bare 列名项是规范性纳入成员，应按applicability/incorporation恢复；384原列名文件又被396删去，必须保留历史链条；389—393应同时继承388和394。
- **2010/2021版本**：399—402属2010修正案，405—449属2021修订版；不能把历史版和现行版混为同一时间范围。
- **2021附件一**：410—414的actor应为选举委员会；416长主语中的全国人大常委会不能成为主体；429的选举法列明者是例外；437必须同时保留188名和每界别15名，438为重复碎片应拒绝；440的投票程序和750票门槛宜拆分；444禁止诉讼stage应为review；445的conditions不得继承444；449须扩展quote覆盖旧附件废止。

## 五、拆分、合并与回归断言

1. 共拒绝四个实例：374、409、415三个纯引领句分别并入组成表行、410—414和416—433；438重复碎片并入437。
2. 建议拆分359（采用效果/后续处置）、361与405（选举/任命）、373（人数组成/第一届产生）、404（增加纳入/地方公布实施）、436（总召集人资格/指定权）、440（投票程序/750票门槛）、443（判断/出具意见书）。
3. 第158条任何实例不得以‘政府’或‘全国人大常委会’替代香港法院的引用/终审移送义务；352必须保留解释前判决例外。
4. 第159条356必须保留三分之二多数、行政长官同意和代表团提出三项程序；358条件不得仅为‘本法的任何修改，均’。
5. 附件三列名项不得以‘下列’为唯一条件；389—393必须继承388、394并保留1997年7月1日实施方式；384必须链接396的删除效果。
6. 362/399/406的table={}不得被误改成表头实例；其组成数据由row-482—485、491—494、497—501承载。
7. 第2021版437必须同时含188名与每界别15名；438不得独立存在；440必须保留一人一票、无记名投票和超过750票。
8. 444的禁止对象是资格确认决定引发诉讼，stage=review；445、446、447、448、449均不得继承444的资格确认条件。
9. 449的corrected_quote必须包含‘原附件一及有关修正案不再施行’，time_scope为2021年3月31日起。

## 六、逐条覆盖索引

下表列出全部100条；完整修正模板、适用条件、继承、证据和官方链接见同目录 `norm-c154.jsonl`。

| # | norm_id | 条/款/项 | verdict | 核心判定 |
|---:|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf5c6680131-a158-p2-root-350` | 158/p2 | corrected | duty；香港特别行政区终审法院；请全国人民代表大会常务委员会对本法有关条款作出解释；stage=decision |
| 2 | `external-audit-2c909fdd678bf17901678bf5c6680131-a158-p2-root-351` | 158/p2 | corrected | duty；香港特别行政区法院；引用该条款时，以全国人民代表大会常务委员会的解释为准；stage=decision |
| 3 | `external-audit-2c909fdd678bf17901678bf5c6680131-a158-p2-root-352` | 158/p2 | corrected | effect；香港特别行政区法院；全国人民代表大会常务委员会的解释不影响其在此以前作出的判决；stage=decision |
| 4 | `external-audit-2c909fdd678bf17901678bf5c6680131-a158-p3-root-353` | 158/p3 | corrected | duty；全国人民代表大会常务委员会；对本法进行解释前，征询其所属的香港特别行政区基本法委员会的意见；stage=pre_decision |
| 5 | `external-audit-2c909fdd678bf17901678bf5c6680131-a159-p0-root-354` | 159/p0 | corrected | power；全国人民代表大会；行使本法修改权；stage=general |
| 6 | `external-audit-2c909fdd678bf17901678bf5c6680131-a159-p1-root-355` | 159/p1 | corrected | power；全国人民代表大会常务委员会、国务院、香港特别行政区；行使本法修改提案权；stage=general |
| 7 | `external-audit-2c909fdd678bf17901678bf5c6680131-a159-p1-root-356` | 159/p1 | corrected | procedure；香港特别行政区出席全国人民代表大会的代表团；向全国人民代表大会提出香港特别行政区的修改议案；stage=general |
| 8 | `external-audit-2c909fdd678bf17901678bf5c6680131-a159-p2-root-357` | 159/p2 | corrected | procedure；香港特别行政区基本法委员会；研究并提出对本法修改议案的意见；stage=pre_decision |
| 9 | `external-audit-2c909fdd678bf17901678bf5c6680131-a159-p3-root-358` | 159/p3 | corrected | prohibition；全国人民代表大会；使本法的任何修改同中华人民共和国对香港既定的基本方针政策相抵触；stage=general |
| 10 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p0-root-359` | 160/p0 | corrected | procedure；香港特别行政区；将香港原有法律采用为香港特别行政区法律，并对以后发现抵触的法律依法定程序处理；stage=general |
| 11 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p1-root-360` | 160/p1 | corrected | effect；香港特别行政区；承认并保护在香港原有法律下有效的文件、证件、契约和权利义务；stage=general |
| 12 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p4-root-361` | 160/p4 | corrected | procedure；选举委员会；根据本法选出行政长官；stage=general |
| 13 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p5-root-362` | 160/p5 | corrected | definition；选举委员会；由800名委员组成；stage=general |
| 14 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p15-root-363` | 160/p15 | corrected | effect；选举委员会；每届任期五年；stage=general |
| 15 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p16-root-364` | 160/p16 | corrected | power；香港特别行政区；根据民主、开放的原则制定选举法，规定各界别划分及可产生选举委员的组织名额；stage=general |
| 16 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p17-root-365` | 160/p17 | corrected | procedure；各界别法定团体；根据选举法规定的分配名额和选举办法自行选出选举委员会委员；stage=general |
| 17 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p18-root-366` | 160/p18 | corrected | procedure；选举委员；以个人身份投票；stage=general |
| 18 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p19-root-367` | 160/p19 | corrected | permission；选举委员；联合提名行政长官候选人；stage=general |
| 19 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p19-root-368` | 160/p19 | corrected | permission；选举委员；提出一名行政长官候选人；stage=general |
| 20 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p20-root-369` | 160/p20 | corrected | procedure；选举委员会；根据提名的名单，经一人一票无记名投票选出行政长官候任人；stage=general |
| 21 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p20-root-370` | 160/p20 | corrected | procedure；香港特别行政区；以选举法规定具体选举办法；stage=general |
| 22 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p21-root-371` | 160/p21 | corrected | procedure；未标明；按照《全国人民代表大会关于香港特别行政区第一届政府和立法会产生办法的决定》产生第一任行政长官；stage=general |
| 23 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p22-root-372` | 160/p22 | corrected | procedure；香港特别行政区；修改二〇〇七年以后各任行政长官的产生办法；stage=general |
| 24 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p26-一-373` | 160/p26/一 | corrected | procedure；香港特别行政区立法会；每届由60名议员组成；stage=general |
| 25 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p26-一-374` | 160/p26/一 | rejected | 拒绝：纯组成表引领句，自身不规定任何议员类别或人数；第二届、第三届组成由后续a160-row-486至490等表格行承载，应合并入表格行/373的组成语境，不独立成规范。 |
| 26 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p39-二-375` | 160/p39/二 | corrected | definition；未标明；除第一届立法会外，上述选举委员会即本法附件一规定的选举委员会；stage=general |
| 27 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p39-二-376` | 160/p39/二 | corrected | procedure；香港特别行政区政府、立法会；由香港特别行政区政府提出并经立法会通过选举法，规定分区直接选举、功能界别、法定团体、议员名额分配及选举委员会选举议员等办法；stage=general |
| 28 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p41-root-377` | 160/p41 | corrected | procedure；香港特别行政区立法会；对法案和议案采取下列表决程序；stage=general |
| 29 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p42-root-378` | 160/p42 | corrected | procedure；香港特别行政区立法会；表决政府提出的法案；stage=decision |
| 30 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p43-root-379` | 160/p43 | corrected | procedure；香港特别行政区立法会；分别经两类出席会议议员各过半数通过立法会议员个人提出的议案、法案和对政府法案的修正案；stage=decision |
| 31 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p45-root-380` | 160/p45 | corrected | procedure；香港特别行政区；修改立法会的产生办法和法案、议案的表决程序；stage=general |
| 32 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p48-root-381` | 160/p48 | corrected | procedure；香港特别行政区；自一九九七年七月一日起在当地公布或立法实施附件三所列全国性法律；stage=execution |
| 33 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p49-root-382` | 160/p49 | corrected | procedure；香港特别行政区；在当地公布或立法实施《关于中华人民共和国国都、纪年，国歌、国旗的决议》；stage=execution |
| 34 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p50-root-383` | 160/p50 | corrected | procedure；香港特别行政区；在当地公布或立法实施《关于中华人民共和国国庆日的决议》；stage=execution |
| 35 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p51-root-384` | 160/p51 | corrected | procedure；香港特别行政区；在当地公布或立法实施《中央人民政府公布中华人民共和国国徽的命令》附国徽图案、说明、使用办法；stage=execution |
| 36 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p52-root-385` | 160/p52 | corrected | procedure；香港特别行政区；在当地公布或立法实施《中华人民共和国政府关于领海的声明》；stage=execution |
| 37 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p53-root-386` | 160/p53 | corrected | procedure；香港特别行政区；在当地公布或立法实施《中华人民共和国国籍法》；stage=execution |
| 38 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p54-root-387` | 160/p54 | corrected | procedure；香港特别行政区；在当地公布或立法实施《中华人民共和国外交特权与豁免条例》；stage=execution |
| 39 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p59-root-388` | 160/p59 | corrected | procedure；全国人民代表大会常务委员会；在附件三中增加国旗法、领事特权与豁免条例、国徽法、领海及毗连区法、香港特别行政区驻军法；stage=general |
| 40 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p60-root-389` | 160/p60 | corrected | procedure；全国人民代表大会常务委员会；将《中华人民共和国国旗法》列入附件三；stage=general |
| 41 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p61-root-390` | 160/p61 | corrected | procedure；全国人民代表大会常务委员会；将《中华人民共和国领事特权与豁免条例》列入附件三；stage=general |
| 42 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p62-root-391` | 160/p62 | corrected | procedure；全国人民代表大会常务委员会；将《中华人民共和国国徽法》列入附件三；stage=general |
| 43 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p63-root-392` | 160/p63 | corrected | procedure；全国人民代表大会常务委员会；将《中华人民共和国领海及毗连区法》列入附件三；stage=general |
| 44 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p64-root-393` | 160/p64 | corrected | procedure；全国人民代表大会常务委员会；将《中华人民共和国香港特别行政区驻军法》列入附件三；stage=general |
| 45 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p65-root-394` | 160/p65 | corrected | procedure；香港特别行政区；公布或立法实施1997年决定增加的五项全国性法律；stage=execution |
| 46 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p66-root-395` | 160/p66 | corrected | procedure；全国人民代表大会常务委员会；从附件三中删去所列全国性法律；stage=general |
| 47 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p67-root-396` | 160/p67 | corrected | procedure；全国人民代表大会常务委员会；将《中央人民政府公布中华人民共和国国徽的命令》附国徽图案、说明、使用办法从附件三删去；stage=general |
| 48 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p70-root-397` | 160/p70 | corrected | procedure；全国人民代表大会常务委员会；决定在附件三中增加《中华人民共和国专属经济区和大陆架法》；stage=general |
| 49 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p73-root-398` | 160/p73 | corrected | procedure；全国人民代表大会常务委员会；决定在附件三中增加《中华人民共和国外国中央银行财产司法强制措施豁免法》；stage=general |
| 50 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p76-root-399` | 160/p76 | corrected | definition；选举委员会；由1200名委员组成，用于二〇一二年第四任行政长官人选的选举；stage=general |
| 51 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p86-root-400` | 160/p86 | corrected | effect；选举委员会；每届任期五年；stage=general |
| 52 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p87-root-401` | 160/p87 | corrected | permission；选举委员；联合提名行政长官候选人；stage=general |
| 53 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p87-root-402` | 160/p87 | corrected | permission；选举委员；提出一名行政长官候选人；stage=general |
| 54 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p97-root-403` | 160/p97 | corrected | procedure；全国人民代表大会常务委员会；决定在附件三中增加《中华人民共和国国歌法》；stage=general |
| 55 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p100-root-404` | 160/p100 | corrected | procedure；全国人民代表大会常务委员会；决定在附件三中增加《中华人民共和国香港特别行政区维护国家安全法》；stage=general |
| 56 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p103-root-405` | 160/p103 | corrected | procedure；选举委员会；根据本法选出行政长官；stage=general |
| 57 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p104-root-406` | 160/p104 | corrected | definition；选举委员会；由1500名委员组成；stage=general |
| 58 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p120-root-407` | 160/p120 | corrected | duty；选举委员；由香港特别行政区永久性居民担任；stage=general |
| 59 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p121-root-408` | 160/p121 | corrected | effect；选举委员会；每届任期五年；stage=general |
| 60 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p122-root-409` | 160/p122 | rejected | 拒绝：纯名额表引领句，自身不含任何界别或席数；具体划分及名额由410至414承载，应合并为这些定义/组成规则的条件，不独立成规范。 |
| 61 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p123-root-410` | 160/p123 | corrected | definition；选举委员会；第一界别设十八个界别分组并分配相应席次；stage=general |
| 62 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p124-root-411` | 160/p124 | corrected | definition；选举委员会；第二界别设十个界别分组并各分配30席；stage=general |
| 63 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p125-root-412` | 160/p125 | corrected | definition；选举委员会；第三界别设五个界别分组并各分配60席；stage=general |
| 64 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p126-root-413` | 160/p126 | corrected | definition；选举委员会；第四界别设五个界别分组并分配相应席次；stage=general |
| 65 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p127-root-414` | 160/p127 | corrected | definition；选举委员会；第五界别设两个界别分组并分配相应席次；stage=general |
| 66 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p128-root-415` | 160/p128 | rejected | 拒绝：纯产生方式引领句，自身不含委员类别、提名主体或选举办法；应把‘四、选举委员会以下列方式产生’语境并入416至433，不独立成规范。 |
| 67 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p129-一-416` | 160/p129/一 | corrected | definition；香港特别行政区全国人大代表、香港特别行政区全国政协委员、全国人民代表大会常务委员会香港特别行政区基本法委员会香港委员、立法会议员、大学校长或者学校董事会或者校务委员会主席，以及指定界别分组的法定机构、咨询组织及相关团体负责人；担任相应界别分组的选举委员会委员；stage=general |
| 68 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p130-root-417` | 160/p130 | corrected | permission；香港特别行政区全国人大代表和香港特别行政区全国政协委员；在其有密切联系的选举委员会其他界别分组登记为委员；stage=general |
| 69 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p130-root-418` | 160/p130 | corrected | procedure；选举委员会；将登记为其他界别分组委员的全国人大代表和全国政协委员计入相应界别分组名额，并相应减少该界别分组按本款第三项产生的委员名额；stage=general |
| 70 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p130-root-419` | 160/p130 | corrected | procedure；选举委员会；在该届选举委员会任期内，维持各界别分组按本款第一、二、三项产生的委员名额不变；stage=general |
| 71 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p131-二-420` | 160/p131/二 | corrected | procedure；未标明；以提名方式产生宗教界界别分组的选举委员会委员；stage=general |
| 72 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p131-二-421` | 160/p131/二 | corrected | procedure；未标明；从中国科学院、中国工程院香港院士中提名产生科技创新界界别分组的部分委员；stage=general |
| 73 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p131-二-422` | 160/p131/二 | corrected | procedure；未标明；从国家财政部聘任的香港会计咨询专家中提名产生会计界界别分组的部分委员；stage=general |
| 74 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p131-二-423` | 160/p131/二 | corrected | procedure；未标明；从中国法学会香港理事中提名产生法律界界别分组的部分委员；stage=general |
| 75 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p131-二-424` | 160/p131/二 | corrected | procedure；中国香港体育协会暨奥林匹克委员会、中国文学艺术界联合会香港会员总会、香港出版总会；分别提名产生体育演艺文化及出版界界别分组的部分委员；stage=general |
| 76 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p131-二-425` | 160/p131/二 | corrected | procedure；未标明；从世界中医药学会联合会香港理事中提名产生中医界界别分组的部分委员；stage=general |
| 77 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p131-二-426` | 160/p131/二 | corrected | procedure；各内地港人团体；提名产生内地港人团体的代表界别分组的委员；stage=general |
| 78 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p132-三-427` | 160/p132/三 | corrected | procedure；相应界别分组的合资格团体选民；选出除本款第一、二项规定以外的其他选举委员会委员；stage=general |
| 79 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p132-三-428` | 160/p132/三 | corrected | definition；未标明；各界别分组的合资格团体选民由法律规定的具有代表性的机构、组织、团体或企业构成；stage=general |
| 80 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p132-三-429` | 160/p132/三 | corrected | procedure；有关团体和企业；获得其所在界别分组相应资格并持续运作三年以上后，成为该界别分组选民；stage=general |
| 81 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p132-三-430` | 160/p132/三 | corrected | permission；个人选民；选出第四界别和第五界别指定界别分组的选举委员会委员；stage=general |
| 82 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p132-三-431` | 160/p132/三 | corrected | duty；选举委员会委员候选人；获得其所在界别分组5个选民的提名；stage=general |
| 83 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p132-三-432` | 160/p132/三 | corrected | permission；每个选民；提名候选人；stage=general |
| 84 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p132-三-433` | 160/p132/三 | corrected | procedure；选举委员会各界别分组选民；根据提名的名单，以无记名投票选举产生该界别分组的选举委员会委员；stage=general |
| 85 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p133-root-434` | 160/p133 | corrected | procedure；香港特别行政区；以选举法规定上款涉及委员的具体产生办法，包括法定机构、咨询组织、相关团体和合资格团体选民界定、候选人提名办法、投票办法等；stage=general |
| 86 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p134-root-435` | 160/p134 | corrected | duty；选举委员会；设置召集人制度，必要时召集选举委员会会议并办理有关事宜；stage=general |
| 87 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p134-root-436` | 160/p134 | corrected | procedure；总召集人；在选举委员会每个界别各指定若干名召集人；stage=general |
| 88 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p135-root-437` | 160/p135 | corrected | duty；行政长官候选人；获得不少于188名选举委员会委员提名，且五个界别中每个界别参与提名的委员不少于15名；stage=general |
| 89 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p135-root-438` | 160/p135 | rejected | 拒绝：与437同quote、同span的重复碎片，action仅为‘不少于15名’，没有独立主体或完整动作；应合并入437的每界别15名条件，拒绝重复实例。 |
| 90 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p135-root-439` | 160/p135 | corrected | permission；每名选举委员会委员；提出一名候选人；stage=general |
| 91 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p136-root-440` | 160/p136 | corrected | procedure；选举委员会；根据提名的名单，经一人一票无记名投票选出行政长官候任人；stage=general |
| 92 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p136-root-441` | 160/p136 | corrected | procedure；香港特别行政区；以选举法规定具体选举办法；stage=general |
| 93 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p137-root-442` | 160/p137 | corrected | duty；香港特别行政区候选人资格审查委员会；审查并确认选举委员会委员候选人和行政长官候选人的资格；stage=decision |
| 94 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p137-root-443` | 160/p137 | corrected | duty；香港特别行政区维护国家安全委员会；根据警务处维护国家安全部门的审查情况，判断候选人是否符合拥护基本法、效忠香港特别行政区的法定要求和条件，并就不符合者向候选人资格审查委员会出具审查意见书；stage=decision |
| 95 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p138-root-444` | 160/p138 | corrected | prohibition；选举委员会委员候选人和行政长官候选人；对候选人资格确认决定提起诉讼；stage=review |
| 96 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p139-root-445` | 160/p139 | corrected | duty；香港特别行政区；采取措施，依法规管操纵、破坏选举的行为；stage=general |
| 97 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p140-root-446` | 160/p140 | corrected | power；全国人民代表大会常务委员会；依法行使本办法的修改权；stage=general |
| 98 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p140-root-447` | 160/p140 | corrected | duty；全国人民代表大会常务委员会；作出修改前，以适当形式听取香港社会各界意见；stage=pre_decision |
| 99 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p141-root-448` | 160/p141 | corrected | effect；依据原办法产生的选举委员会；任期终止；stage=general |
| 100 | `external-audit-2c909fdd678bf17901678bf5c6680131-a160-p142-root-449` | 160/p142 | corrected | effect；未标明；本办法自2021年3月31日起施行；stage=general；扩展quote |

## 七、置信度与限制

- high **88**：文本、库存和同段上下文足以直接确定主体、动作、条件或拒绝理由。
- medium **12**：主要为复合规范的一行粒度、未明示主体按上下文补足、阶段枚举映射及历史版本时间范围；均已在对应evidence中说明。
- 本轮仅复核分配的100个实例，不修改inventory、黄金集、源码或其他报告；不把后续外部修正内容倒灌入仓内normalized版本。
- 所有修正建议以 `norm-c154.jsonl` 的 `corrected_template` / `corrected_applicability` / `corrected_quote` / `corrected_inherited_from` 为准。
