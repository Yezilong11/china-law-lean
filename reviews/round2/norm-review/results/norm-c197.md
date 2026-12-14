# 《乡村医生从业管理条例》《民用运力国防动员条例》规范实例逐条复核：norm-c197

## 一、范围、依据与核验

- 复核对象：[norm-c197.jsonl](<reviews/round2/norm-review/slices-compact/norm-c197.jsonl>) 全部 **100** 个唯一实例：前20条为《乡村医生从业管理条例》第39—49条，后80条为《民用运力国防动员条例》第1—37条。
- 原文依据：[乡村医生从业管理条例 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f40e3cfa70969.json>)、[民用运力国防动员条例 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f40e7c6ac0a43.json>)。100/100 原quote与对应条文及 inventory span.quote 逐字一致，均为连续原文。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>)。100/100 norm_id唯一匹配；compact切片的template、applicability、span、inherited_from、table与inventory一致。两文档分别有121、118个规范实例，本片取其第102—121号、第1—80号。
- 区域与碎片：100条均为 `region=main`、`table={}`；两文档在inventory中均无 `skipped_fragments`，不存在需要恢复的附件或表格规范。全部 `corrected_quote=null`，因为原引文无需纠错，也未实施跨项合并。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项major不直接涉及本文，但本片沿用其“真实主体＋触发条件＋动作/效果＋阶段＋例外”的粒度，重点纠正法源/执法者/受害者冒充主体、条号项号残片、自指条件、自引用和跨模态虚假继承。
- 官方法源：[乡村医生从业管理条例](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40e3cfa70969>)、[民用运力国防动员条例](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40e7c6ac0a43>)。链接取自normalized元数据。本轮只写指定结果文件，未修改inventory、黄金集、源码或normalized原文。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 100 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：**high 92**，**medium 8**，**low 0**。本片是启发式抽取的高缺陷切片：多数action_key带条号、项号、整句自指或残片，主体亦存在泛称、错绑或缺失，因此100条均需至少一个字段纠正；这不是引文错误。

修正字段数量（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 39 |
| actor_role | 90 |
| action_key | 91 |
| stage | 30 |
| conditions | 84 |
| exceptions | 0 |
| time_scope | 14 |
| inherited_from | 24 |
| consequence | 21 |
| priority | 0 |

纠正后模态分布：definition=1、duty=47、effect=1、liability=8、other=1、penalty=10、permission=4、power=2、procedure=14、prohibition=2、purpose=1、right=9。

纠正后阶段分布：execution=35、general=57、service=8。

## 三、关键法律裁决

1. **处罚主体与执法者分离**：乡村医生条例第39—47条以乡村医生、未注册行医者、失职卫生部门或责任人员为actor，县级卫生部门、发证部门、公安机关等执法者入consequence；不能把“部门/政府”一律当作受罚主体。
2. **责任条件不串联**：第41、42条民事赔偿和刑事责任只继承基础违法事实，再分别增加患者人身损害或构成犯罪条件；不把收缴、罚款、民事赔偿当作后续责任的前置条件。
3. **国家权力与相对人义务分离**：民用运力条例第2条国家统一组织调用权、第27条征用权、第33条紧急就地征用权分别归power/permission；被征用单位和个人、使用单位、有关部门的配合、补报、交接、保障义务另归duty/prohibition。
4. **预案与动员阶段分层**：第10、17—26条预案拟订、审批、备案、预征准备、论证试验、训练和动态管理归general/service；第28—37条动员实施、征用、集结、交接、加装改造和事后统计归execution。
5. **权利与待遇恢复**：第3条第二款补偿抚恤权、第9条表彰奖励权及五项事由、第25条训练人员待遇均恢复为right；不能把受益对象当作程序或义务主体。
6. **时间范围完整化**：乡村医生条例第49条保留“2004年1月1日起”；民用运力条例第14条保留“每年1月31日前/上一年度”，第23、25、30、32、33条分别保留规定时限、训练期间、规定时限内、按期、同时等时间限定。

## 四、拆分、合并与拒绝

- **拒绝：0**。未发现同span、同主体、同模态、同条件的重复残片。第14条root-31/32与第33条root-75/76虽共享引文，但分别表达权限与禁止、权限与补报义务，均为合理拆分，不能作为重复实例拒绝。
- **合并：0**。第9条主干与五项事由、第41—42条各层责任、第31条各集结分支均保留为独立规则并直接继承主干；未把清单成员并入泛化主干，故无需扩展corrected_quote。
- **已保留的拆分**：第41条证书收缴/民事赔偿/刑责；第42条取缔没收及两档罚款/民事赔偿/刑责；第14条重报权限/拒绝禁止；第31条集结指挥/来不及集结/交接；第33条紧急征用/同时补报。
- **建议工程侧进一步原子化**：第44条root-113含部门制裁与责任人员处分；第31条root-72含使用单位负责与地方政府协助；第13条root-29含验收义务与交付前提。本片在单一norm_id内明示复合主体/效果，未擅自新增实例。
- **继承重建**：第39条root-102继承inventory中root-101的基础违法事实；第41条root-105/106共同继承root-104；第42条root-109/110共同继承root-107；第43—47条责任人员只继承本条基础违法主干；第14条root-32经root-31承接前款范围；第15条root-35、第18条root-43、第22条root-49/50、第25条root-56、第29条root-66、第33条root-76均重建为有效上下文继承。

## 五、需工程修复清单

1. **主体词典与上下文继承**：增加“国家国防交通主管机构”“军区国防交通主管机构”“省、自治区、直辖市人民政府国防交通主管机构”“军兵种主管国防交通工作的机构”“被征民用运力的单位和个人”等复合角色；禁止从法源、批准机关、执法者、受害者或修饰语截取伪主体。
2. **动作清洗**：删除条号、项号、“赔偿·”等残片；第33条root-75不得以“但”结尾；第34条root-77应补“对设施使用要求”对象。
3. **条件去自指**：禁止把整句规范、处罚后果、前一法律责任或主体本身复制为conditions。第2、3、10、14、17、22、25、29、33条的条件分别还原为时空、任务、批准、资料不合规、预案依据等实质要件。
4. **继承关系**：清除第33条root-75自引用；root-76继承root-75。第17条root-41不得继承军区款条件，第42条低罚款分支不得继承高罚款条件。
5. **处罚/责任结构**：penalty的actor为受罚对象，consequence保存执法者与处罚内容；liability区分行政处分、刑事责任和民事赔偿；right保留补偿抚恤、表彰奖励和训练待遇的受益主体。
6. **阶段枚举**：预案制定、预征准备、资料管理用general；通知、验收、集结、交接用service；动员实施、征用、加装改造、事后清算用execution；刑罚一般归责用general。

## 六、需仲裁清单（schema/工程口径，不是实体法疑义）

- 第2条第二款“国家在和平时期进行准备”未出现“应当/必须”，本稿保留other；若项目把国家准备职能统一映射为duty，可只改modality。
- 第8条国家支持鼓励并给予扶持、第9条表彰奖励，本稿分别记duty、right；若下游把政策支持和授益统一记other，应保持主体、条件和动作不变。
- 第27条第三款补偿计价结算未明示付款主体，本稿保留“未标明”；第28条实施依据以“国家”概括，避免把决定发布者直接当作执行者。
- 第31条交接义务和第44条复合责任当前保留在一个norm_id内；若全库要求一主体一模态，应另建子实例并同步拆分quote/span。

## 七、100条逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见 [norm-c197.jsonl](<reviews/round2/norm-review/results/norm-c197.jsonl>)。下表顺序与输入一致。

| # | norm_id | 条/项 | verdict/置信度 | 纠正后模态／主体／动作／阶段 | 核心理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a39-p0-root-102` | 39/root | corrected/high | penalty／乡村医生／被原发证部门暂扣或者吊销乡村医生执业证书／execution | 本条是第39条加重行政处罚，受罚主体是乡村医生，原发证部门是执法者；触发行为应承第39条前段，不能把处罚整句复制为条件。 |
| 2 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a40-p0-root-103` | 40/root | corrected/high | penalty／乡村医生／受到警告并被责令限期办理变更注册手续／execution | 本条是变更注册违法的行政处罚，不是一般程序；乡村医生是受罚主体，县级卫生行政主管部门是执法者。 |
| 3 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a41-p0-root-104` | 41/root | corrected/high | penalty／乡村医生／被发证部门收缴乡村医生执业证书／execution | “收缴证书”是行政制裁，主体是以不正当手段取得证书的乡村医生，发证部门是制裁实施者。 |
| 4 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a41-p0-root-105` | 41/root | corrected/high | liability／乡村医生／依法承担民事赔偿责任／execution | 民事赔偿责任须同时具备不正当取证和患者人身损害；原动作“赔偿·”残片和串联条件应清除，基础违法事实继承root-104。 |
| 5 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a41-p0-root-106` | 41/root | corrected/high | liability／乡村医生／依法追究刑事责任／general | 刑事责任以构成犯罪为条件，只继承不正当取得证书的基础事实，不把收缴证书或民事赔偿当作追刑前置条件。 |
| 6 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a42-p0-root-107` | 42/root | corrected/high | penalty／未注册在村医疗卫生机构从事医疗活动者／被取缔，没收违法所得以及药品、医疗器械；违法所得5000元以上的并处罚款／execution | 本条是未注册行医的行政处罚主干，受罚对象不是卫生部门或泛称机构；5000元以上仅是罚款分支条件，取缔和没收不受该金额条件限制，故阈值保留在动作和后果中。 |
| 7 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a42-p0-root-108` | 42/root | corrected/high | penalty／未注册在村医疗卫生机构从事医疗活动者／被并处1000元以上3000元以下罚款／execution | 这是与root-107择一适用的罚款分支，适用条件是没有违法所得或不足5000元；不能继承root-107的5000元以上条件。 |
| 8 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a42-p0-root-109` | 42/root | corrected/high | liability／未注册在村医疗卫生机构从事医疗活动者／依法承担民事赔偿责任／execution | 民事赔偿主体是未注册行医者；条件是基础违法事实并造成患者人身损害，不要求先达到某一罚款金额。 |
| 9 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a42-p0-root-110` | 42/root | corrected/high | liability／未注册在村医疗卫生机构从事医疗活动者／依法追究刑事责任／general | 刑事责任主体是未注册行医者；只继承基础违法事实并增加构成犯罪条件，罚款和民事赔偿不是其前置条件。 |
| 10 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a43-p0-root-111` | 43/root | corrected/high | penalty／县级人民政府卫生行政主管部门／被责令改正／execution | 失职部门是受监督对象，本级或上级机关是执法者；本条是责令改正的行政制裁，不是政府的一般程序。 |
| 11 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a43-p0-root-112` | 43/root | corrected/high | liability／直接负责的主管人员和其他直接责任人员／被依法给予行政处分／execution | 行政处分对象是两类责任人员，不是泛称人员；情节严重叠加在部门失职事实之上，继承root-111。 |
| 12 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a44-p0-root-113` | 44/root | corrected/medium | penalty／县级人民政府卫生行政主管部门；直接负责的主管人员和其他直接责任人员／被责令改正并收回或者补发乡村医生执业证书；相关责任人员被依法给予行政处分／execution | 原实例把部门制裁与责任人员处分合为一体。当前保留完整复合效果并将两类主体明示；工程上应按“部门处罚/人员处分”再拆子实例。 |
| 13 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a45-p0-root-114` | 45/root | corrected/high | penalty／县级人民政府卫生行政主管部门／被责令限期改正／execution | 本条是注册审核、公告失职的行政制裁；两项失职是或者关系，应放在同一个条件中表达。 |
| 14 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a45-p0-root-115` | 45/root | corrected/high | liability／直接负责的主管人员和其他直接责任人员／被依法给予行政处分／execution | 处分对象是责任人员；条件是第45条失职且经责令限期改正后逾期不改，不能把处分后果复制成条件。 |
| 15 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a46-p0-root-116` | 46/root | corrected/high | penalty／卫生行政主管部门／被责令限期改正／execution | 违法主体是未履行核实、调查处理或公布职责的卫生行政主管部门；阶段应归责任执行，而非一般调查阶段。 |
| 16 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a46-p0-root-117` | 46/root | corrected/high | liability／直接负责的主管人员和其他直接责任人员／被依法给予行政处分／execution | 处分主体是责任人员；继承第46条基础失职并增加逾期不改正条件。 |
| 17 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a47-p0-root-118` | 47/root | corrected/high | penalty／寻衅滋事、阻碍乡村医生依法执业或者侮辱、诽谤、威胁、殴打乡村医生者／被公安机关依法予以处罚／execution | 乡村医生是受保护对象，不是处罚主体；实际主体是实施扰乱、阻碍、侮辱、威胁、殴打行为者。 |
| 18 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a47-p0-root-119` | 47/root | corrected/high | liability／寻衅滋事、阻碍乡村医生依法执业或者侮辱、诽谤、威胁、殴打乡村医生者／依法追究刑事责任／general | 刑事责任主体同root-118；条件是同一组行为构成犯罪，不以治安处罚已生效为前提。 |
| 19 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a48-p0-root-120` | 48/root | corrected/high | power／国务院卫生行政主管部门／规定乡村医生执业证书格式／general | “由……规定”配置的是证书格式制定权，主体是国务院卫生行政主管部门，不是乡村医生。 |
| 20 | `external-audit-ff8080816f3cbb3c016f40e3cfa70969-a49-p0-root-121` | 49/root | corrected/high | effect／未标明／自2004年1月1日起施行／general | 施行日期是独立法律效果，不是other；动作应去条号，time_scope应保留完整日期而非三个孤立值。 |
| 21 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a1-p0-root-1` | 1/root | corrected/high | purpose／国务院／制定本条例／general | 目的条款的立法主体是国务院；“国家主权、统一、领土完整和安全”是目的内容，不是行为主体，action_key不应夹带条号和全文。 |
| 22 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a2-p0-root-2` | 2/root | corrected/high | definition／未标明／民用运力国防动员包括动员准备和动员实施／general | 本条界定民用运力国防动员的范围，定义内容不是适用条件；action_key仅需去除条号。 |
| 23 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a2-p1-root-3` | 2/root | corrected/high | power／国家／依法统一组织和调用单位和个人拥有或者管理的民用运载工具及相关设备、设施、人员／execution | “国家有权”配置的是国家统一组织、调用权，宜记power；单位和个人是运力所有者或管理者，不是权力主体，条件须去掉误抄的“国家”。 |
| 24 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a2-p2-root-4` | 2/root | corrected/medium | other／国家／在和平时期进行民用运力国防动员准备，增强动员潜力，保障战时及平时特殊情况下实施民用运力国防动员的需要／general | 本条描述国家在和平时期的动员准备职能，未出现“应当/必须”；保留other，但应把和平时期写入条件和时间范围，不能整句自指。 |
| 25 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a3-p0-root-5` | 3/root | corrected/high | duty／拥有或者管理民用运力的单位和个人／依法履行民用运力国防动员义务／execution | 义务主体包括一切拥有或者管理民用运力的单位和个人，不能仅标“个人”；主体限定已进入actor_role，不再复制为条件。 |
| 26 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a3-p1-root-6` | 3/root | corrected/high | right／因履行民用运力国防动员义务而遭受直接财产损失、人员伤亡的单位和个人／依法享有获得补偿、抚恤的权利／execution | 本条是受损失、伤亡的单位和个人的补偿抚恤权，不是other；主体不能缩为“人员”，触发事实应分为履约和损害两项。 |
| 27 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a4-p0-root-7` | 4/root | corrected/high | duty／国家国防动员机构／在国务院和中央军事委员会领导下，组织领导全国的民用运力国防动员工作／general | “负责组织领导”是法定职责，主体是国家国防动员机构；领导关系是履职条件，不能混入泛称国家。 |
| 28 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a4-p1-root-8` | 4/root | corrected/high | duty／军区国防动员机构／组织领导本区域的民用运力国防动员工作／general | 本款主体明确为军区国防动员机构，“负责组织领导”是职责而非other。 |
| 29 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a4-p2-root-9` | 4/root | corrected/high | duty／县级以上地方各级国防动员机构／组织领导本行政区域的民用运力国防动员工作／general | 本款主体是县级以上地方各级国防动员机构，对象和地域范围应完整保留。 |
| 30 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a5-p0-root-10` | 5/root | corrected/high | duty／国家国防交通主管机构／具体实施全国的民用运力国防动员工作／general | 本款主体是国家国防交通主管机构，不是泛称国家；具体实施职责宜记duty。 |
| 31 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a5-p1-root-11` | 5/root | corrected/high | duty／军区国防交通主管机构／具体实施本区域的有关民用运力国防动员工作／general | 本款主体是军区国防交通主管机构，动作应保留“本区域”和“有关”范围。 |
| 32 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a5-p2-root-12` | 5/root | corrected/high | duty／县级以上地方各级人民政府国防交通主管机构／具体实施本行政区域的民用运力国防动员工作／general | 本款主体是县级以上地方各级人民政府国防交通主管机构，不能截成“地方各级人民政府”。 |
| 33 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a6-p0-root-13` | 6/root | corrected/high | duty／各级国民经济动员机构、人民武装动员机构和县级以上人民政府交通运输管理部门以及其他有关部门／在各自职责范围内负责有关的民用运力国防动员工作／general | 本条并列多类机构，主体不能泛称“机构”；“各自职责范围内”是适用边界。 |
| 34 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a7-p0-root-14` | 7/root | corrected/high | duty／县级以上各级人民政府／采取有效措施，加强民用运力国防动员准备工作，将准备工作纳入国民经济和社会发展计划，增强动员潜力，支持和督促有关部门依法履行职责，落实各项工作／execution | 县级以上各级人民政府是准备工作的义务主体，动作中的系列措施应完整保留。 |
| 35 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a8-p0-root-15` | 8/root | corrected/medium | duty／国家／支持、鼓励单位和个人建造、购买、经营平战结合的民用运载工具及相关设备，并按照有关规定给予扶持／general | 本条是国家扶持、鼓励职责，不是一般程序；单位和个人是扶持对象，主体应为国家。 |
| 36 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a9-p0-root-16` | 9/root | corrected/high | right／在民用运力国防动员工作中做出突出贡献的单位和个人／依照国家和地方有关规定获得表彰、奖励／general | 本条为符合条件的单位和个人设置表彰奖励利益，宜记right；主体不是表彰奖励的实施机关，五项情形是具体适用条件。 |
| 37 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a9-p1-一-17` | 9/一 | corrected/high | right／在民用运力国防动员工作中做出突出贡献的单位和个人／获得表彰、奖励／general | 第（一）项是root-16的具体授奖条件，主体仍是有关单位和个人，动作应去项号并继承授奖效果。 |
| 38 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a9-p2-二-18` | 9/二 | corrected/high | right／在民用运力国防动员工作中做出突出贡献的单位和个人／获得表彰、奖励／general | 第（二）项是root-16的具体授奖条件，不是组织独立实施某一行为。 |
| 39 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a9-p3-三-19` | 9/三 | corrected/high | right／在民用运力国防动员工作中做出突出贡献的单位和个人／获得表彰、奖励／general | 第（三）项是root-16的具体授奖条件，不能把“组织”当作主体或把命令执行本身当作独立义务。 |
| 40 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a9-p4-四-20` | 9/四 | corrected/high | right／在民用运力国防动员工作中做出突出贡献的单位和个人／获得表彰、奖励／general | 第（四）项是root-16的具体授奖条件，避免重大损失是条件的一部分。 |
| 41 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a9-p5-五-21` | 9/五 | corrected/high | right／在民用运力国防动员工作中做出突出贡献的单位和个人／获得表彰、奖励／general | 第（五）项是root-16的具体授奖条件，应保留发明创造和显著效益两项要求。 |
| 42 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a10-p0-root-22` | 10/root | corrected/high | duty／国家国防交通主管机构／会同国家国民经济动员机构、国务院交通运输管理部门和其他有关部门、军队有关部门，根据设计、建造情况拟订总体规划并报国家国防动员机构批准／general | 主体是国家国防交通主管机构，其他部门是会同主体；拟订和报批是完整职责，设计建造情况是规划基础。 |
| 43 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a10-p1-root-23` | 10/root | corrected/high | duty／国家国民经济动员机构／根据批准的总体规划拟订新建民用运载工具及相关设备贯彻国防要求的具体实施计划并组织实施／general | 原条件只写主体本身，应改为“总体规划已经批准”；主体是国家国民经济动员机构。 |
| 44 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a11-p0-root-24` | 11/root | corrected/high | duty／国务院交通运输管理部门和其他有关部门、省、自治区、直辖市人民政府／加强本行业、本行政区域内设计、建造贯彻国防要求工作的管理和指导，为承担任务的单位和个人提供政策和技术支持，保障国防要求落实／general | 本条并列国务院部门和省级人民政府，不能仅标“国务院”；支持对象是设计建造单位和个人。 |
| 45 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a12-p0-root-25` | 12/root | corrected/high | duty／设计、建造列入贯彻国防要求具体实施计划的民用运载工具及相关设备的单位和个人／严格按照贯彻国防要求的设计标准和技术规范进行设计、建造／general | 义务主体是承担列入计划项目的单位和个人，不是仅个人；主体限定已完整，无需重复写入条件。 |
| 46 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a12-p1-root-26` | 12/root | corrected/high | prohibition／出资建造民用运载工具及相关设备的单位和个人／阻碍设计、建造单位和个人为贯彻国防要求所进行的设计、建造活动／general | 禁止主体是出资建造的单位和个人，不能缩为个人；被阻碍的设计建造单位是行为对象。 |
| 47 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a12-p2-root-27` | 12/root | corrected/high | duty／中央财政和县级以上地方各级财政／对因贯彻国防要求所发生的设计、建造费用给予适当补助／general | 本条是财政补助职责，主体不是设计建造个人；适用事项是因贯彻国防要求发生的费用。 |
| 48 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a12-p2-root-28` | 12/root | corrected/high | duty／国家国防交通主管机构会同国务院财政部门／制定设计、建造民用运载工具及相关设备因贯彻国防要求所发生费用的补助具体办法／general | “由……制定”是规则制定职责，主体是国家国防交通主管机构会同国务院财政部门，不是泛称国家。 |
| 49 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a13-p0-root-29` | 13/root | corrected/medium | duty／下达任务的机构和有关国防交通主管机构／参加验收并签署意见／service | 参加验收并签署意见的主体是两类机构；后句是交付使用的前提条件，不是同一主体承担的另一动作。当前把交付前提放入consequence，工程上可另拆交付限制实例。 |
| 50 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a14-p0-root-30` | 14/root | corrected/high | duty／县级以上人民政府交通运输管理部门、公安交通管理部门和其他有关部门／结合本部门年度交通工具统计、登记和审验（核）工作，按照动员准备登记要求向同级国防交通主管机构报送上一年度民用运力登记资料和情况／general | 义务主体是交通、公安交通及其他有关部门，不能泛称部门；每年1月31日前和上一年度应完整进入时间范围。 |
| 51 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a14-p1-root-31` | 14/root | corrected/high | permission／国防交通主管机构／要求前款所列有关部门按照规定要求重新提供民用运力资料和情况／general | 可以要求重报的是国防交通主管机构；“前款所列有关部门”的范围承第14条前款，条件是不符合规定要求。 |
| 52 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a14-p1-root-32` | 14/root | corrected/high | prohibition／前款所列有关部门／拒绝按照规定要求重新提供民用运力资料和情况／general | 本分支禁止有关部门拒绝重报；与root-31同span但模态、主体不同，是合理拆分而非重复。 |
| 53 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a15-p0-root-33` | 15/root | corrected/high | duty／各级国防交通主管机构／对民用运力资料和情况分类整理、登记造册、妥善保管、及时更新／general | 主体是各级国防交通主管机构，四项资料管理动作应完整保留。 |
| 54 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a15-p0-root-34` | 15/root | corrected/high | duty／下级国防交通主管机构／按照民用运力国防动员要求将本级民用运力情况报送上一级国防交通主管机构／general | 本句主体是下级国防交通主管机构，不能沿用泛称机构；报送对象和依据应完整。 |
| 55 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a15-p0-root-35` | 15/root | corrected/high | duty／下级国防交通主管机构／根据需要及时向军队有关单位通报本地区的民用运力情况／general | “同时根据需要”承前款下级机构，是有条件的通报义务，不是other；原整句自指条件应清除。 |
| 56 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a15-p1-root-36` | 15/root | corrected/high | duty／国防交通主管机构以及获得情况通报的军队有关单位／对民用运力资料和情况履行保密义务／general | “负有保密义务”明确是duty，主体包括国防交通主管机构和获得通报的军队有关单位。 |
| 57 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a16-p0-root-37` | 16/root | corrected/high | duty／军队、人民武装警察部队、民兵组织／根据所担负任务评估和测算动员需求，并按规定程序报送所需运载工具及相关设备的类型、数量、技术要求等情况／general | 主体是军队、人民武装警察部队、民兵组织，不是泛称组织；任务依据和报送程序应保留。 |
| 58 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a17-p0-root-38` | 17/root | corrected/high | duty／国防交通主管机构／根据民用运力情况和使用单位提出的需求组织拟订民用运力国防动员预案／general | 主体是国防交通主管机构；运力情况和使用单位需求是拟订依据，不是主体本身。 |
| 59 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a17-p1-root-39` | 17/root | corrected/high | procedure／国家国防交通主管机构会同国务院有关部门和军队有关部门／拟订全国民用运力国防动员预案并报国家国防动员机构批准／general | 本款是全国预案的拟订、报批程序，主体为国家国防交通主管机构等，不是泛称国家。 |
| 60 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a17-p2-root-40` | 17/root | corrected/high | procedure／军区国防交通主管机构／根据全国预案会同军区有关部门和区域内省级政府有关部门拟订军区预案，报军区国防动员机构批准并报国家国防交通主管机构备案／general | 本款主体是军区国防交通主管机构；原条件误抄军区预案自身，应改为全国预案依据。 |
| 61 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a17-p3-root-41` | 17/root | corrected/high | procedure／省、自治区、直辖市人民政府国防交通主管机构／根据军区预案会同本级政府有关部门和同级军事机关拟订省级预案，报本级国防动员机构批准并报军区国防交通主管机构备案／general | 本款主体是省级国防交通主管机构，不是省级政府本身；依据是军区预案，不能误用前一款条件。 |
| 62 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a18-p0-root-42` | 18/root | corrected/high | procedure／军兵种主管国防交通工作的机构会同有关军区和省、自治区、直辖市人民政府的国防交通主管机构以及其他有关部门／拟订需要单独制定的民用运力国防动员预案／general | 单独预案的拟订主体是军兵种主管国防交通工作的机构等；特殊任务需要和国家主管机构同意是两项前置条件。 |
| 63 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a18-p0-root-43` | 18/root | corrected/high | procedure／军兵种主管国防交通工作的机构会同有关军区和省、自治区、直辖市人民政府的国防交通主管机构以及其他有关部门／将单独制定的预案经所属军兵种审核同意后报国家国防动员机构批准／general | 本句承root-42的拟订主体，动作是审核同意后报批；不能把批准机关国家国防动员机构误作主体。 |
| 64 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a19-p0-root-44` | 19/root | corrected/high | duty／民用运力国防动员预案拟订机关／明确动员的任务、程序、要求和保障措施，便于操作执行并满足军事行动需要／general | 本条约束预案内容，主体由第17条拟订程序确定为预案拟订机关；内容要求不是适用条件。 |
| 65 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a20-p0-root-45` | 20/root | corrected/high | procedure／民用运力国防动员预案调整机关／按照原拟订程序和批准权限调整民用运力国防动员预案／general | 本条是预案调整程序，主体为相应调整机关；原拟订程序和批准权限是动作依据，不应整句自指为条件。 |
| 66 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a21-p0-root-46` | 21/root | corrected/high | duty／国防交通主管机构／会同人民武装动员机构，根据预案组织和指导有关部门确定预征民用运力，并通知有关单位和个人预征设备类型、数量、技术标准及操作保障人员要求／service | 主体是国防交通主管机构，人民武装动员机构是会同主体；预征确定和通知是完整服务职责。 |
| 67 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a21-p1-root-47` | 21/root | corrected/high | duty／接到通知的单位和个人／按照要求做好预征民用运力的组织、技术保障等准备工作／service | 义务主体是接到通知的单位和个人；通知要件已进入主体，条件只需保留“接到通知”的适用语境。 |
| 68 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a22-p0-root-48` | 22/root | corrected/high | procedure／国防交通主管机构会同同级国民经济动员机构／根据民用运力国防动员预案制定预征运载工具及相关设备加装改造论证和试验的实施方案并组织实施／general | 有条件启动的论证试验程序，主体是国防交通主管机构会同同级国民经济动员机构，不是泛称机构。 |
| 69 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a22-p0-root-49` | 22/root | corrected/high | duty／国防交通主管机构会同同级国民经济动员机构／将重大论证课题和试验项目的实施方案报国家国防动员机构批准／general | 本句只针对重大论证课题和试验项目，主体承root-48；报批是义务，条件不能自指。 |
| 70 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a22-p0-root-50` | 22/root | corrected/high | procedure／国防交通主管机构会同同级国民经济动员机构／按照武器装备加装改造的有关规定办理涉及加装武器装备的事项／general | 本句是特别程序指引，主体承root-48；条件是涉及加装武器装备。 |
| 71 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a23-p0-root-51` | 23/root | corrected/high | duty／承担民用运载工具及相关设备加装改造论证课题和试验项目的单位／按照规定的时间与要求完成论证和试验任务，并将论证结论和试验结果资料报送国防交通主管机构和国民经济动员机构／general | 主体是承担论证试验项目的单位，不是未标明；完成、报送两个动作和外部时限要求应保留。 |
| 72 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a23-p1-root-52` | 23/root | corrected/high | duty／拥有或者管理需要加装改造的预征民用运载工具及相关设备的单位和个人／向承担论证试验项目的单位提供原始资料和情况，为论证试验顺利实施提供方便／general | 主体是拥有或管理需加装改造预征运力的单位和个人，不能缩为个人。 |
| 73 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a24-p0-root-53` | 24/root | corrected/high | duty／国民经济动员机构和国防交通主管机构／根据加装改造任务要求，指导、帮助有关单位建立和完善技术、材料及相关设备储备制度／general | 主体是两类机构；原条件只抄主体本身，应改为加装改造任务要求。 |
| 74 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a25-p0-root-54` | 25/root | corrected/high | duty／人民武装动员机构／会同国防交通主管机构和军队负责军事交通运输工作的部门，结合预征运力运输生产任务组织必要的军事训练和专业技术训练／general | 主体是人民武装动员机构，其他单位是会同、协作主体；训练动作和任务依据应完整。 |
| 75 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a25-p1-root-55` | 25/root | corrected/high | right／参加预征民用运力训练的人员／依照国家有关民兵参加军事训练的规定获得训练期间的误工补贴或者原单位工资、奖金、福利待遇以及伙食补助、往返差旅费等／execution | 本条是训练人员的待遇规则，不是训练人员的程序义务；纳入民兵组织时适用“依照”民兵训练规定。 |
| 76 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a25-p1-root-56` | 25/root | corrected/high | right／参加预征民用运力训练但未纳入民兵组织的人员／参照国家有关民兵参加军事训练的规定获得训练期间相关待遇／execution | 未纳入民兵组织时适用“参照”规定，是与root-55择一的待遇分支；主体和适用条件须明确。 |
| 77 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a26-p0-root-57` | 26/root | corrected/high | duty／国防交通主管机构／会同同级人民政府交通运输管理部门和其他有关部门，加强预征民用运力动态管理，建立管理制度并采用先进科技手段收集、掌握动态信息／general | 主体是国防交通主管机构，不是泛称机构；动态管理、制度建设和信息掌握应完整。 |
| 78 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a26-p1-root-58` | 26/root | corrected/high | duty／拥有或者管理预征民用运力的单位和个人／按照规定及时向国防交通主管机构报送预征民用运力的变动情况／general | 主体是拥有或者管理预征民用运力的单位和个人，不能仅标个人；“及时”应进入时间范围。 |
| 79 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a27-p0-root-59` | 27/root | corrected/high | permission／国防交通主管机构／征用民用运力／general | “可以征用”是权限，权限主体由第27条第二款明确为国防交通主管机构；批准军事训练、演习是适用条件。 |
| 80 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a27-p1-root-60` | 27/root | corrected/high | procedure／国防交通主管机构／按照中央军事委员会规定的程序报军区级以上单位批准后，根据民用运力国防动员预案组织实施军事训练、演习所需民用运力征用／execution | 本条是报批后实施征用的程序，主体是国防交通主管机构；批准是前置条件，阶段为动员实施。 |
| 81 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a27-p2-root-61` | 27/root | corrected/medium | procedure／未标明／按照租用方式对军事训练、演习征用民用运力的补偿费用计价结算／general | 本条只规定补偿费用的计价结算方式，未明示付款或结算主体；保留未标明比擅填“机构”更稳妥。 |
| 82 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a27-p2-root-62` | 27/root | corrected/high | duty／国务院财政部门会同国务院有关部门和军队有关部门／制定军事训练、演习征用民用运力补偿费用计价结算的具体办法／general | 具体办法制定主体是国务院财政部门等，不是泛称国务院；规则对象承root-61。 |
| 83 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a28-p0-root-63` | 28/root | corrected/high | procedure／国家／依据国家主席发布的动员令实施战时民用运力国防动员／execution | 本条规定战时动员的实施依据，国家主席是动员令发布者而非一般执行主体；用国家作概括主体，避免把发布者与执行者混同。 |
| 84 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a28-p1-root-64` | 28/root | corrected/medium | procedure／国家／依据国务院、中央军事委员会发布的民用运力国防动员决定实施平时特殊情况下的民用运力国防动员／execution | 本条是平时特殊情况动员的实施依据；国务院、中央军委是决定发布者，不能直接当作执行主体，暂以国家概括。 |
| 85 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a29-p0-root-65` | 29/root | corrected/high | duty／国防交通主管机构／根据上级下达的动员任务和使用单位申请，按照快速动员要求迅速启动、实施民用运力国防动员预案／execution | 主体是国防交通主管机构；上级任务和使用单位申请是启动依据，阶段应归动员实施。 |
| 86 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a29-p1-root-66` | 29/root | corrected/high | procedure／国防交通主管机构／按照规定程序、权限调整民用运力国防动员预案／execution | 实施中调整预案是程序规则，主体承root-65；需要调整是条件，程序、权限是动作依据。 |
| 87 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a30-p0-root-67` | 30/root | corrected/high | duty／国防交通主管机构／会同人民武装动员机构，按照上级动员要求通知被征单位和个人，明确设备类型数量、操作保障人员以及集结时间地点方式／service | 主体是国防交通主管机构，人民武装动员机构是会同主体；通知和明确集结要素是完整动作。 |
| 88 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a30-p1-root-68` | 30/root | corrected/high | duty／被征民用运力的单位和个人／按照通知要求组织被征民用运力在规定时限内到达集结地点，并保证设备技术状态和操作、保障人员技能符合军事行动要求／service | 义务主体是被征民用运力的单位和个人，不是仅个人；规定时限和军事行动技术要求须保留。 |
| 89 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a31-p0-root-69` | 31/root | corrected/high | duty／被征民用运力集结地的人民武装动员机构／会同国防交通主管机构及有关部门组成指挥机构，对集结后民用运力登记编组、查验整备、组织应急训练，保证按时交付使用单位／service | 主体是集结地人民武装动员机构，不能泛称机构；登记编组、查验、训练和交付保证应完整。 |
| 90 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a31-p0-root-70` | 31/root | corrected/high | permission／人民武装动员机构／与使用单位商定报到时间和地点，并立即通知被征民用运力的单位和个人／service | “可以”是授权，主体是人民武装动员机构；条件是来不及集结，立即通知是授权动作的必备部分。 |
| 91 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a31-p0-root-71` | 31/root | corrected/medium | duty／民用运力交付义务人和使用单位／办理被征民用运力交接手续／service | 交接义务由交付、接收双方共同承担，条文未逐一点名；当前用“交付义务人和使用单位”概括，工程上可拆双方义务。 |
| 92 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a31-p1-root-72` | 31/root | corrected/medium | duty／使用单位；其执行任务所在地的人民政府／负责被征民用运载工具及相关设备的安全防护、后勤保障和装备维修等，并予以协助／execution | 本条含两类主体：使用单位负责保障，任务所在地政府协助；当前保留复合主体和完整效果，工程上宜拆“负责/协助”两例。 |
| 93 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a32-p0-root-73` | 32/root | corrected/high | procedure／国民经济动员机构／会同国防交通主管机构和使用单位，按照动员预案确定的加装改造方案组织实施被征运载工具及相关设备加装改造／execution | 主体是国民经济动员机构，其他单位是会同主体；需要加装改造是条件，阶段为动员实施。 |
| 94 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a32-p1-root-74` | 32/root | corrected/high | duty／承担民用运载工具及相关设备加装改造任务的单位和个人／严格按照国家安全技术标准和国防要求进行加装改造，保证按期交付使用／execution | 主体是承担加装改造任务的单位和个人；按期交付是时间要求，阶段应为实施而非一般服务。 |
| 95 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a33-p0-root-75` | 33/root | corrected/high | permission／使用单位／按照民用运力国防动员预案直接在当地征用所需的民用运力／execution | 紧急就地征用权限主体是使用单位；原actor未标明和自引用继承错误，动作还残留连接词“但”，均应清除。 |
| 96 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a33-p0-root-76` | 33/root | corrected/high | duty／使用单位／同时按照规定的程序补报／execution | 补报是使用单位在行使紧急征用权时同时承担的义务；与root-75同span但模态不同，继承root-75的条件而非自引用。 |
| 97 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a34-p0-root-77` | 34/root | corrected/high | duty／有关部门和单位／对国防交通主管机构提出的港口、码头、机场、车站和其他设施使用要求予以配合、支持／execution | 义务主体是有关部门和单位，国防交通主管机构是提出使用要求者；原动作仅“予以配合、支持”过泛，条件混入主体。 |
| 98 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a35-p0-root-78` | 35/root | corrected/high | duty／使用民用运力的单位／尽最大可能保证人员安全，并尽量避免民用运载工具及相关设备、设施受到损毁／execution | 主体明确为使用民用运力的单位，不是未标明；安全和避免损毁是两项执行义务。 |
| 99 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a36-p0-root-79` | 36/root | corrected/high | duty／被实施民用运力管制的单位和个人／服从管制指挥机构的统一指挥，保证其拥有或者管理的民用运载工具及相关设备、设施和保障系统处于良好状态／execution | 义务主体是被实施管制的单位和个人，国务院、中央军委是管制决定者，不能作为本行为主体。 |
| 100 | `external-audit-ff8080816f3cbb3c016f40e7c6ac0a43-a37-p0-root-80` | 37/root | corrected/high | duty／使用民用运力的单位／收拢民用运力，清查数量，统计设备设施损失损坏和人员伤亡，按规定办理移交手续并出具使用、损毁情况证明／execution | 主体是使用民用运力的单位，不是未标明；任务完成是触发时点，收拢、清查、统计、移交和出具证明应完整。 |
