# norm-c013 法律规范逐条复核结果

## 一、范围与方法

- 复核对象：[norm-c013.jsonl](<china-law-lean/reviews/round2/norm-review/slices-compact/norm-c013.jsonl>) 全部 **100/100** 个实例，norm_id 唯一且无缺漏。
- 原文依据：[civil-code-2020.json](<china-law-lean/data/normalized/civil-code-2020.json>) 第46—88条；语义字段依据：[inventory_v2.json](<china-law-lean/data/semantic/inventory_v2.json>) 对应100条记录。100条 quote 与 normalized 条文偏移逐字一致，inherited_from 引用均存在，region 均为 main，table 均为 `{}`。修正稿中承接前句的条件/例外通过 `scope` 指向其来源规范。
- 专家材料：[major-defects.md](<china-law-lean/reviews/legal-experts/major-defects.md>) / [major-defects.json](<china-law-lean/reviews/legal-experts/major-defects.json>) 用于责任主体、触发行为、动作残片与模板粒度复核；[skipped-fragments.md](<china-law-lean/reviews/legal-experts/skipped-fragments.md>) / [skipped-fragments.json](<china-law-lean/reviews/legal-experts/skipped-fragments.json>) 用于表格/附件隔离复核。民法典本片无 skipped_fragments，故不涉及误隔离恢复。
- 官方来源：国家法律法规数据库《中华人民共和国民法典》详情页 https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E6%B0%91%E6%B3%95%E5%85%B8&id=ff808081729d1efe01729d50b5c500bf 。本轮以仓库 normalized 官方文本为准，未猜造外部URL。

## 二、统计

| 裁决 | 数量 | 说明 |
|---|---:|---|
| confirmed_correct | 10 | 模态、主体、动作、阶段、条件/例外/期间、继承及引文均无实质错误 |
| corrected | 88 | 给出完整 corrected_template 与 corrected_applicability；继承需要修正时给 corrected_inherited_from |
| rejected | 0 | 本片无纯非规范片段；款项均含规范内容，采用扩展而非丢弃 |
| needs_legal_review | 2 | 已给出建议修正，但法律条件作用域或规范粒度需仲裁 |
| **合计** | **100** | **100%覆盖** |

修正后模态分布：definition=9、duty=16、effect=36、liability=8、permission=8、power=3、procedure=11、prohibition=7、right=2。

确认无误的10条：`civil-code-2020-a58-p0-root-126`、`civil-code-2020-a58-p1-root-127`、`civil-code-2020-a63-p0-root-138`、`civil-code-2020-a64-p0-root-139`、`civil-code-2020-a74-p0-root-168`、`civil-code-2020-a77-p0-root-177`、`civil-code-2020-a80-p0-root-181`、`civil-code-2020-a81-p0-root-183`、`civil-code-2020-a83-p0-root-188`、`civil-code-2020-a83-p1-root-190`。

## 三、主要法律判断

1. **列举款项不是独立动作。** 第46、68、69条的项号片段已按父规范扩展为完整权限/效果规范；并列项继承父规范，不继承前一项。第68、69条“之一”关系在条件文本中保留，避免扁平列表被误读为全部必备。
2. **宣告死亡例外与效果。** 第46条第3款是二年时限的例外权限，不是禁止；第48、49、51条是死亡日期、行为效力、婚姻关系消除/恢复等法律效果，不是机关职责或程序。
3. **第53条拆分返还与赔偿。** 同引文下的返还财产义务与损害赔偿责任分别成例；删除115/116的自继承，赔偿规范继承返还义务。
4. **定义与效果模态。** 第54、55、57、61、70、76、87条等定义性条文改为 definition；债务承担、资格取得、终止、决议效力等改为 effect；权力机构职权改为 power。
5. **责任主体和触发行为。** 第56、62、70、74、83、84条分别明确个体工商户/农村承包经营户、法人、清算义务人、出资人及复合高管群体；责任条件保留触发行为与损害，禁止规范通过 inherited_from 关联，不重复当作事实条件。
6. **例外作用域。** 第51条配偶再婚/书面声明、第67条另有约定、第70条合并分立及另有规定、第72条法律另有规定、第85条善意相对人均进入 exceptions 或独立例外效果，不把“但是”一律判为 exception。
7. **阶段。** 人民法院宣告/撤销死亡及确定死亡日期为 decision；决议撤销诉讼为 review；公司治理职权与法定代表人职务责任为 general，避免把“执行职务”“检查财务”等词误标为 execution/investigation。
8. **引文与表格。** 100条引文无需改写；本片全部为正文，table metadata `{}` 正确。

## 四、需工程修复清单

- **E1 款项扩展与继承**：101、102、145—147、150—154；父规范100虽不在本片，101/102的继承已指出。
- **E2 定义/效果/权力模态**：105—107、109—111、117、119—125、130、132—133、137、142—147、149—154、165—167、171—173、179、182、184、186—187、195、197—198、200。
- **E3 主体精确化**：103、112—116、118—124、129、132、135—136、141—143、148、155—159、169—174、178、180、185—187、192—193、196、199—200。
- **E4 责任粒度**：115/116、131、135、158、170、189、191、193；trigger、harm、consequence 分列，禁止规范作为继承来源。
- **E5 例外**：103、110/111、143、155/156/157、164、195。
- **E6 阶段**：104—106、108、135—136、182、184、187、194—195。
- **E7 继承错误**：102改为继承100；115/116删除自继承，116继承115；其他款项/效果按条文关系补继承。
- **E8 复合规范建议拆分**：171（财产先行承担/不足补充承担）、173（设立人承受后果/二人以上连带）、196（四项义务）；本片单行输出先给完整复合模板，避免信息丢失。

## 五、需仲裁清单

- `civil-code-2020-a70-p2-root-159`：申请权主体是“主管机关或者利害关系人”复合主体；分号后申请权是否仍以“造成损害”为条件需仲裁，本稿暂保留损害条件。核对：data/normalized/civil-code-2020.json第70条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。
- `civil-code-2020-a74-p1-root-171`：“也可以”主体依前句为法人；本句同时含财产先行承担与不足补充承担，单模板是否拆分需仲裁，本稿提出复合effect。核对：data/normalized/civil-code-2020.json第74条与data/semantic/inventory_v2.json对应span逐字一致，region=main，table={}。

## 六、逐条裁决表

| # | norm_id | 裁决 | 修正后模态/主体 | 主要依据 |
|---:|---|---|---|---|
| 1 | `civil-code-2020-a46-p1-一-101` | corrected | permission / 利害关系人 | 款项不是独立动作，而是第46条申请宣告死亡权限的适用情形；按父规范扩展为完整权限，并保留四年期间。 |
| 2 | `civil-code-2020-a46-p2-二-102` | corrected | permission / 利害关系人 | 款项是第46条第二项适用条件；应继承父规范100而非兄弟项101，避免把并列情形误作前后继承。 |
| 3 | `civil-code-2020-a46-p3-root-103` | corrected | permission / 利害关系人 | “不受二年时间的限制”是第46条第二项时限的例外，不是禁止；有关机关是证明主体，不是申请权主体。 |
| 4 | `civil-code-2020-a47-p0-root-104` | corrected | duty / 人民法院 | 义务主体、动作正确；补全两项并列事实条件，并将人民法院宣告死亡标识为decision阶段。 |
| 5 | `civil-code-2020-a48-p0-root-105` | corrected | effect / 被宣告死亡的人 | 该句确定死亡日期的法律效果，不是人民法院的职责动作；主体应为被宣告死亡的人，时间口径为判决作出之日。 |
| 6 | `civil-code-2020-a48-p0-root-106` | corrected | effect / 被宣告死亡的人 | 意外事件下落不明时以事件发生日为死亡日，是第48条的特殊法律效果，不是一般程序。 |
| 7 | `civil-code-2020-a49-p0-root-107` | corrected | effect / 自然人 | “但是并未死亡”是适用条件而非例外；条文确认民事法律行为效力不受影响，模态应为effect，主体不是“法律”。 |
| 8 | `civil-code-2020-a50-p0-root-108` | corrected | duty / 人民法院 | 撤销死亡宣告是人民法院义务；补全重新出现与申请两项条件，阶段应为decision。 |
| 9 | `civil-code-2020-a51-p0-root-109` | corrected | effect / 被宣告死亡的人 | 死亡宣告导致婚姻关系消除，是法律效果；动作键应保留“自死亡宣告之日起”的时间起点。 |
| 10 | `civil-code-2020-a51-p0-root-110` | corrected | effect / 被宣告死亡的人 | 撤销后婚姻关系自行恢复，但受配偶再婚或书面声明不愿恢复两项例外限制；例外应附着主规范。 |
| 11 | `civil-code-2020-a51-p0-root-111` | corrected | effect / 被宣告死亡的人 | 但书是不予恢复的例外法律效果，不是程序；两项拒复原因须用“或者”保持选择关系。 |
| 12 | `civil-code-2020-a52-p0-root-112` | corrected | prohibition / 被宣告死亡的人 | 禁止主体是死亡宣告被撤销后的被宣告死亡人；须同时保留收养发生期间、依法收养和撤销后三个要件。 |
| 13 | `civil-code-2020-a53-p0-root-113` | corrected | right / 被撤销死亡宣告的人 | 享有返还请求权的是被撤销死亡宣告的人，不是未标明主体；请求对象和财产取得依据须完整保留。 |
| 14 | `civil-code-2020-a53-p0-root-114` | corrected | duty / 依照本法第六编取得其财产的民事主体 | 无法返还时的补偿义务人是依照第六编取得财产的民事主体；条件应继承死亡宣告撤销与无法返还。 |
| 15 | `civil-code-2020-a53-p1-root-115` | corrected | duty / 利害关系人 | 同句含返还财产与赔偿两项规范：本实例只保留返还义务，删除“返还财产外，还”残片及自继承。 |
| 16 | `civil-code-2020-a53-p1-root-116` | corrected | liability / 利害关系人 | 赔偿规范须保留隐瞒真实情况、致死宣告、取得财产、造成损失四要件；“除应当返还财产外”表示并行义务，不是例外。 |
| 17 | `civil-code-2020-a54-p0-root-117` | corrected | definition / 未标明 | 该句是个体工商户法定定义，模态应为definition；动作键应直接表达构成要件，而不是复述条号。 |
| 18 | `civil-code-2020-a54-p0-root-118` | corrected | permission / 个体工商户 | 起字号的权利主体是个体工商户；定义条件应通过inherited_from关联，而不是标为未标明。 |
| 19 | `civil-code-2020-a55-p0-root-119` | corrected | definition / 农村集体经济组织的成员 | 该句是农村承包经营户定义；农村集体经济组织不是规范主体，实际主体为其成员，模态应为definition。 |
| 20 | `civil-code-2020-a56-p0-root-120` | corrected | effect / 个体工商户 | 个人经营时以个人财产承担债务是责任财产法律效果，模态应为effect，主体为个体工商户。 |
| 21 | `civil-code-2020-a56-p0-root-121` | corrected | effect / 个体工商户 | 家庭经营规则承接个体工商户债务语境；应继承120，动作键补全债务主体和家庭财产后果。 |
| 22 | `civil-code-2020-a56-p0-root-122` | corrected | effect / 个体工商户 | 无法区分时准用家庭财产责任，是独立法律效果；须继承个体工商户债务语境并明确区分不能的情形。 |
| 23 | `civil-code-2020-a56-p1-root-123` | corrected | effect / 农村承包经营户 | 农村承包经营户债务由农户财产承担是法律效果；主体不是个人，模态应为effect。 |
| 24 | `civil-code-2020-a56-p1-root-124` | corrected | effect / 农村承包经营户 | 部分成员实际经营时以该部分成员财产承担，是前款特殊法律效果；应继承123并明确实际经营成员范围。 |
| 25 | `civil-code-2020-a57-p0-root-125` | corrected | definition / 法人 | 第57条是法人法定定义，模态应为definition；条件应分解为权利能力、行为能力与独立权义，而不是整句复述。 |
| 26 | `civil-code-2020-a58-p0-root-126` | confirmed_correct | duty / 法人 | 第58条“法人应当依法成立”为duty，主体法人、动作依法成立、阶段general均正确，无例外或期间。 |
| 27 | `civil-code-2020-a58-p1-root-127` | confirmed_correct | duty / 法人 | 第58条要求法人自有名称、组织机构、住所、财产或者经费；duty、法人主体和动作完整正确。 |
| 28 | `civil-code-2020-a58-p1-root-128` | corrected | procedure / 法人 | 该句是成立条件与程序的指引规范，不是定义；动作键应保留“依照法律、行政法规”的适用结构。 |
| 29 | `civil-code-2020-a58-p2-root-129` | corrected | duty / 设立人 | 法律、行政法规定批准要求，不是行为主体；批准义务主体为设立人，条件须同时保留设立法人与须经批准。 |
| 30 | `civil-code-2020-a59-p0-root-130` | corrected | effect / 法人 | 权利能力与行为能力的起止是法律效果；时间范围应完整表达成立至终止，而非留空。 |
| 31 | `civil-code-2020-a60-p0-root-131` | corrected | liability / 法人 | 责任模态liability正确；删除条号并把“全部财产”“独立”纳入动作键，完整责任条文置于consequence。 |
| 32 | `civil-code-2020-a61-p0-root-132` | corrected | definition / 法人 | 该句是法定代表人定义，不是程序；法律或章程是任职依据，不是主体。 |
| 33 | `civil-code-2020-a61-p1-root-133` | corrected | effect / 法人 | 法律后果由法人承受，是effect；继承法定代表人定义，条件只保留以法人名义从事民事活动。 |
| 34 | `civil-code-2020-a61-p2-root-134` | corrected | prohibition / 法人 | 禁止模态正确，但动作键须完整指向“以前款代表权限制对抗善意相对人”，不能只剩通用对抗动作。 |
| 35 | `civil-code-2020-a62-p0-root-135` | corrected | liability / 法人 | 责任主体是法人；“执行职务”是触发行为而非责任执行阶段，stage宜为general，条件须保留职务行为与损害。 |
| 36 | `civil-code-2020-a62-p1-root-136` | corrected | permission / 法人 | 追偿权以法人先承担责任、法律或章程依据及法定代表人有过错为条件；继承135，阶段general。 |
| 37 | `civil-code-2020-a63-p0-root-137` | corrected | effect / 法人 | 住所 determination 是法律效果，模态应为effect；动作键去掉条号并保留主要办事机构所在地。 |
| 38 | `civil-code-2020-a63-p0-root-138` | confirmed_correct | duty / 法人 | 依法需要办理法人登记时，法人应将主要办事机构所在地登记为住所；duty、主体、动作与条件均正确。 |
| 39 | `civil-code-2020-a64-p0-root-139` | confirmed_correct | duty / 法人 | 法人存续期间登记事项变化时依法申请变更登记；duty、法人主体、动作及条件完整正确。 |
| 40 | `civil-code-2020-a65-p0-root-140` | corrected | prohibition / 法人 | 禁止模态正确；动作键应完整表达以实际情况与登记不一致对抗善意相对人，条件保持单一。 |
| 41 | `civil-code-2020-a66-p0-root-141` | corrected | duty / 登记机关 | 条文明确义务主体为登记机关，不能标为未标明；动作、及时性和依法要件正确。 |
| 42 | `civil-code-2020-a67-p0-root-142` | corrected | effect / 合并后的法人 | 合并后权利义务概括承继是法律效果；主体应为合并后的法人，而非泛称法人。 |
| 43 | `civil-code-2020-a67-p1-root-143` | corrected | effect / 分立后的法人 | 分立后的法人享有连带债权、承担连带债务，是effect；债权人和债务人另有约定为例外须单列。 |
| 44 | `civil-code-2020-a68-p0-root-144` | corrected | effect / 法人 | 第68条主干是法人终止法律效果；三项原因须保持“之一”的选择关系，并同时保留依法清算与注销登记。 |
| 45 | `civil-code-2020-a68-p1-一-145` | corrected | effect / 法人 | 第一项不是独立终止动作，扩展为“法人解散+依法清算+注销登记→法人终止”的完整效果规范，继承144。 |
| 46 | `civil-code-2020-a68-p2-二-146` | corrected | effect / 法人 | 第二项是破产终止情形，扩展为完整效果规范并继承144的清算、登记共同要件。 |
| 47 | `civil-code-2020-a68-p3-三-147` | corrected | effect / 法人 | 第三项是法定其他终止原因，不是以“法律”为主体的动作；扩展为完整效果规范并继承144。 |
| 48 | `civil-code-2020-a68-p4-root-148` | corrected | procedure / 法人 | 法律、行政法规不是行为主体；本句是法人终止的批准程序指引，应继承144并保留须经批准条件。 |
| 49 | `civil-code-2020-a69-p0-root-149` | corrected | effect / 法人 | 第69条主干是解散法律效果；五种情形必须在一个“之一”条件中保持选择关系，避免扁平条件被误读为并列必备。 |
| 50 | `civil-code-2020-a69-p1-一-150` | corrected | effect / 法人 | 第一项包含届满与其他解散事由的“或者”关系；扩展为完整解散效果并继承149。 |
| 51 | `civil-code-2020-a69-p2-二-151` | corrected | effect / 法人 | 权力机构决议解散是第69条第二项情形，不是权力机构单独动作；扩展为完整解散效果并继承149。 |
| 52 | `civil-code-2020-a69-p3-三-152` | corrected | effect / 法人 | 因合并或分立需要解散是适用情形；扩展为完整解散效果并继承149。 |
| 53 | `civil-code-2020-a69-p4-四-153` | corrected | effect / 法人 | 吊证、责令关闭、撤销是解散事由，不是程序动作；须保留各项选择关系并继承149。 |
| 54 | `civil-code-2020-a69-p5-五-154` | corrected | effect / 法人 | 法定其他情形是解散事由，不是以“法律”为主体的动作；扩展为完整效果并继承149。 |
| 55 | `civil-code-2020-a70-p0-root-155` | corrected | duty / 清算义务人 | 义务主体是清算义务人不是法人；“除合并或者分立的情形外”是例外，必须进入exceptions。 |
| 56 | `civil-code-2020-a70-p1-root-156` | corrected | definition / 法人 | 本句定义清算义务人，模态应为definition；法律、行政法规另有规定为例外，不应标为其他。 |
| 57 | `civil-code-2020-a70-p1-root-157` | corrected | procedure / 法人 | 本句是清算义务人定义的例外指引，主体不是法律；继承156并保留另有规定条件。 |
| 58 | `civil-code-2020-a70-p2-root-158` | corrected | liability / 清算义务人 | 责任主体为清算义务人；触发行为与损害须分列，继承155的清算义务，责任全文置于consequence。 |
| 59 | `civil-code-2020-a70-p2-root-159` | needs_legal_review | permission / 主管机关或者利害关系人 | 申请权主体是“主管机关或者利害关系人”复合主体；分号后申请权是否仍以“造成损害”为条件需仲裁，本稿暂保留损害条件。 |
| 60 | `civil-code-2020-a71-p0-root-160` | corrected | procedure / 法人 | 清算程序与清算组职权依有关法律确定，是程序指引；动作键应避免条号和整句复述。 |
| 61 | `civil-code-2020-a71-p0-root-161` | corrected | procedure / 法人 | 公司法律是被参照适用规范，不是主体；适用前提是有关法律没有规定，继承160。 |
| 62 | `civil-code-2020-a72-p0-root-162` | corrected | prohibition / 法人 | “但是不得”是主禁令而非例外；必须补入清算期间条件，priority不应为exception。 |
| 63 | `civil-code-2020-a72-p1-root-163` | corrected | procedure / 法人 | 剩余财产处理是程序规范；动作键应完整保留章程或权力机构决议两种处理依据，并补清算后有剩余财产条件。 |
| 64 | `civil-code-2020-a72-p1-root-164` | corrected | procedure / 法人 | 法律另有规定是剩余财产处理规范的例外指引，应继承163并单列priority=exception。 |
| 65 | `civil-code-2020-a72-p2-root-165` | corrected | effect / 法人 | 清算结束并注销登记导致法人终止，是法律效果而非程序；两个要件与时间口径须完整。 |
| 66 | `civil-code-2020-a72-p2-root-166` | corrected | effect / 法人 | 不需登记法人自清算结束时终止，是第72条特殊法律效果；不需登记是条件，不是例外。 |
| 67 | `civil-code-2020-a73-p0-root-167` | corrected | effect / 法人 | 破产清算加注销登记导致终止，是法律效果；动作键应保留完整终止要件，模态改为effect。 |
| 68 | `civil-code-2020-a74-p0-root-168` | confirmed_correct | permission / 法人 | 法人可以依法设立分支机构；permission、法人主体、依法设立分支机构动作及general阶段正确。 |
| 69 | `civil-code-2020-a74-p0-root-169` | corrected | duty / 法人 | 法律、行政法规不是登记义务主体；义务主体为法人，条件是分支机构依法应当登记，继承168。 |
| 70 | `civil-code-2020-a74-p1-root-170` | corrected | liability / 法人 | 分支机构活动产生的民事责任由法人承担，模态应为liability；主体不是分支机构。 |
| 71 | `civil-code-2020-a74-p1-root-171` | needs_legal_review | effect / 法人 | “也可以”主体依前句为法人；本句同时含财产先行承担与不足补充承担，单模板是否拆分需仲裁，本稿提出复合effect。 |
| 72 | `civil-code-2020-a75-p0-root-172` | corrected | effect / 法人 | 法人承受设立行为后果是effect；与下句“法人未成立”对照，应补法人成立条件。 |
| 73 | `civil-code-2020-a75-p0-root-173` | corrected | effect / 设立人 | 法人未成立时后果由设立人承受，主体不是法人；二人以上连带债权债务为叠加效果，工程上宜再拆分。 |
| 74 | `civil-code-2020-a75-p1-root-174` | corrected | right / 第三人 | 选择请求权主体是第三人，不是法人；须保留以设立人自己名义从事活动并产生民事责任的条件。 |
| 75 | `civil-code-2020-a76-p0-root-175` | corrected | definition / 法人 | 第76条是营利法人法定定义，模态应为definition；出资人是利润分配对象，不是定义主体。 |
| 76 | `civil-code-2020-a76-p1-root-176` | corrected | definition / 营利法人 | “包括”用于列举营利法人范围，模态definition正确；主体应明确为营利法人并继承175。 |
| 77 | `civil-code-2020-a77-p0-root-177` | confirmed_correct | procedure / 法人 | 营利法人经依法登记成立；procedure、营利法人主体、登记成立动作及条件完整正确。 |
| 78 | `civil-code-2020-a78-p0-root-178` | corrected | procedure / 登记机关 | 发给营业执照的主体是登记机关，不是营利法人；本句为登记发照程序。 |
| 79 | `civil-code-2020-a78-p0-root-179` | corrected | effect / 营利法人 | 营业执照签发日确定为成立日是法律效果；继承发照程序并保留签发日期口径。 |
| 80 | `civil-code-2020-a79-p0-root-180` | corrected | duty / 设立人 | 设立营利法人时制定章程的义务主体是设立人，不是尚未成立的营利法人；条件为设立营利法人。 |
| 81 | `civil-code-2020-a80-p0-root-181` | confirmed_correct | duty / 法人 | 营利法人应当设权力机构；duty、营利法人主体、设权力机构动作正确。 |
| 82 | `civil-code-2020-a80-p1-root-182` | corrected | power / 权力机构 | 权力机构行使法定职权属于power，不是other；删除条号并完整列举修改章程、选任成员与其他职权。 |
| 83 | `civil-code-2020-a81-p0-root-183` | confirmed_correct | duty / 法人 | 营利法人应当设执行机构；duty、营利法人主体、设执行机构动作正确。 |
| 84 | `civil-code-2020-a81-p1-root-184` | corrected | power / 执行机构 | 执行机构行使职权应标power；stage不是责任execution而是一般公司治理，继承183并完整列举职权。 |
| 85 | `civil-code-2020-a81-p2-root-185` | corrected | procedure / 董事长、执行董事或者经理 | 任职主体是董事长、执行董事或者经理，不是执行机构；本句为依章程确定法定代表人的程序规范。 |
| 86 | `civil-code-2020-a81-p2-root-186` | corrected | effect / 法人章程规定的主要负责人 | 未设董事会或执行董事时，章程规定的主要负责人兼任执行机构和法定代表人，是effect；主体不是泛称法人。 |
| 87 | `civil-code-2020-a82-p0-root-187` | corrected | power / 监督机构 | 监督机构检查财务、监督职务属于power；财务检查不是调查阶段，主体应为监督机构，保留设立监督机构条件。 |
| 88 | `civil-code-2020-a83-p0-root-188` | confirmed_correct | prohibition / 出资人 | 营利法人的出资人不得滥用出资人权利损害法人或者其他出资人利益；prohibition、主体、动作与条件正确。 |
| 89 | `civil-code-2020-a83-p0-root-189` | corrected | liability / 出资人 | 责任主体与触发行为须分别保留；禁止规范188不是事实条件，应通过inherited_from关联，赔偿全文入consequence。 |
| 90 | `civil-code-2020-a83-p1-root-190` | confirmed_correct | prohibition / 出资人 | 营利法人的出资人不得滥用法人独立地位和出资人有限责任损害法人债权人利益；prohibition及主体、动作、条件正确。 |
| 91 | `civil-code-2020-a83-p1-root-191` | corrected | liability / 出资人 | 连带责任须保留滥用、逃债、严重损害三要件；禁止规范190应作为继承来源而非重复条件。 |
| 92 | `civil-code-2020-a84-p0-root-192` | corrected | prohibition / 营利法人的控股出资人、实际控制人、董事、监事、高级管理人员 | 禁止主体是控股出资人、实际控制人、董事、监事、高级管理人员的复合群体，不能泛标为人员。 |
| 93 | `civil-code-2020-a84-p0-root-193` | corrected | liability / 营利法人的控股出资人、实际控制人、董事、监事、高级管理人员 | 赔偿责任主体须与禁止规范192一致；触发行为与法人损失分列，删除以“赔偿·”拼接的截断动作键。 |
| 94 | `civil-code-2020-a85-p0-root-194` | corrected | permission / 出资人 | 请求人民法院撤销决议属review阶段；程序违法与内容违法须保持“或者”关系，不能变成必备并列条件。 |
| 95 | `civil-code-2020-a85-p0-root-195` | corrected | effect / 营利法人 | 但书确认善意相对人法律关系不受撤销影响，是例外法律效果；继承194并保持review阶段。 |
| 96 | `civil-code-2020-a86-p0-root-196` | corrected | duty / 营利法人 | 本条是营利法人的四项作为义务，不是liability；主体应明确为营利法人，责任全文不应放入consequence，工程上可拆为四项义务。 |
| 97 | `civil-code-2020-a87-p0-root-197` | corrected | definition / 法人 | 第87条是非营利法人法定定义；出资人、设立人、会员是利润分配限制对象，不是主体，模态应为definition。 |
| 98 | `civil-code-2020-a87-p1-root-198` | corrected | definition / 非营利法人 | “包括”列举非营利法人类型，definition正确；主体应明确为非营利法人并继承197。 |
| 99 | `civil-code-2020-a88-p0-root-199` | corrected | procedure / 事业单位 | 事业单位经登记取得法人资格是程序规范；主体应明确为事业单位，条件分解为法人条件、公益服务目的与依法登记。 |
| 100 | `civil-code-2020-a88-p0-root-200` | corrected | effect / 事业单位 | 不需登记的事业单位自成立时具有法人资格，是effect；继承199并保留成立之日起时间口径。 |

## 七、置信度与边界

- 除159、171为 medium 外，其余98条均为 high；判断直接基于条文语义、上下文与 inventory span。
- 未修改 inventory、黄金集、源码或 normalized 原文；仅生成本结果 JSONL 与本说明。
- `corrected_quote` 均为 null，因为100条原引文均逐字准确；`corrected_template` / `corrected_applicability` 在 confirmed_correct 时为 null。
