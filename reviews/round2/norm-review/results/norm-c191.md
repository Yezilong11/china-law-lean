# 《医疗废物管理条例》规范实例逐条复核：norm-c191

## 一、范围、依据与核验

- 复核对象：[norm-c191.jsonl](<reviews/round2/norm-review/slices-compact/norm-c191.jsonl>) 全部 **100** 个唯一实例，覆盖《医疗废物管理条例》第21—54条。
- 原文依据：[normalized 文档](<data/normalized/external-audit-ff8080816f3cbb3c016f40dea19f087a.json>)。逐条读取第21—54条上下文；100/100 原quote与对应条文及 inventory span.quote 逐字一致，均为连续原文。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>)。100/100 norm_id唯一匹配；compact切片的template、applicability、span、inherited_from、table与inventory一致。文档共有152个规范实例，本片取其第50—149号。
- 区域与碎片：100条均为 `region=main`、`table={}`；本片文档在inventory中无 `skipped_fragments`，不存在需要恢复的附件或表格规范。全部 `corrected_quote=null`，因为原引文无需纠错，也未实施跨项合并。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项major不直接涉及本文，但本片沿用其“真实主体＋触发条件＋动作/效果＋阶段＋例外”的粒度，重点纠正对象/法源冒充主体、条号项号残片、自指条件、自引用和跨模态虚假继承。
- 官方法源：[医疗废物管理条例](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40dea19f087a>)。链接取自normalized元数据。本轮只写指定结果文件，未修改inventory、黄金集、源码或normalized原文。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 100 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：**high 98**，**medium 2**，**low 0**。
本片是启发式抽取的高缺陷切片：即使部分条文的粗粒度模态可接受，主体仍多为“未标明/机构/部门/政府/人员”等泛称或错绑，动作常带条号/项号，条件常整句自指。因此100条均需至少一个字段纠正；这不是引文错误。

修正字段数量（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 44 |
| actor_role | 98 |
| action_key | 94 |
| stage | 37 |
| conditions | 91 |
| exceptions | 0 |
| time_scope | 10 |
| inherited_from | 60 |
| consequence | 53 |
| priority | 0 |

纠正后模态分布：penalty=43、duty=33、liability=8、power=7、prohibition=5、permission=3、procedure=1。
纠正后阶段分布：execution=65、general=20、investigation=15。

## 三、关键法律裁决

1. **主体归位**：第21条农村医疗卫生机构、第22—31条集中处置单位、第34—39条卫生/环境保护行政主管部门、第42—53条受处罚对象与执法者分别归位。法源、规制对象、被配备人员、上级政府不再冒充行为主体。
2. **义务与权力分层**：第21条三项基本要求、第23条四项许可条件均恢复duty并继承各自主干；第39条“有权采取”五项措施恢复部门power，不再把相对人当主体。
3. **运行与监督阶段**：收集、运送、贮存、处置、收费等运行义务归execution；监督检查、举报核查和现场措施归investigation；事故应急处置归execution；行政处罚和行政处分归execution，民事/刑事责任的一般归责规则归general。
4. **处罚结构**：第42—53条均以受处罚对象为actor，执法者、处罚依据和法律效果入consequence。第46条不能只截取“可以并处5000元以下罚款”，第52条不能遗漏责令停止和没收违法所得。
5. **责任条件**：第43条行政处分与刑事责任、第47—51条各层责任均只继承基础违法事实，不把前一罚款、吊证或行政处分误作后续责任的前置条件。第54条民事赔偿完整保留违法、事故、损害三项累积要件。
6. **期间**：第25条“至少每2天一次”、第28条“经常”、第30条“定期/每半年一次”、第33条“自本条例施行之日起1年/2年”及过渡方案期间、第35—37条“定期或者不定期/定期”均进入time_scope。

## 四、拆分、合并与拒绝

- **拒绝：0**。未发现同span、同主体、同模态、同条件的重复残片。第27条root-68/69与第41条root-94/95/96虽共享引文，但分别表达义务与不同禁止分支，均为合理拆分，不能作为重复实例拒绝。
- **合并：0**。第21、23、39、45、46、47条的清单项均有具体规范内容，保留为独立触发规则并直接继承主干；未把清单成员并入泛化主干，故无需扩展corrected_quote。
- **已保留的拆分**：第27条确保安全/禁止丢弃遗撒；第41条配合检查/禁止拒绝阻碍/禁止提供虚假材料；第42—53条不同法律效果分实例；第45—47条清单事由分实例。
- **建议工程侧进一步原子化**：第25条收集运送与贮存处置、第26条root-64运输合规与专用车辆使用、第28条安装与持续正常运行、第30条root-73存档与半年报告、第40条应急措施与依需要暂停作业，可在不改变本轮100个norm_id的前提下另建子实例。
- **继承重建**：第21条三项→root-51；第23条四项→root-57；第39条五项→root-87；第45条七项→root-104；第46条四项→root-113；第47条六项→root-119。后续罚款/吊证/刑责只继承本条基础违法主干，不清除自引用、相邻项串联或跨层责任条件。

## 五、需工程修复清单

1. **主体词典与上下文继承**：增加“医疗卫生机构”“医疗废物集中处置单位”“设区的市级以上城市”“县级市”“有关地方人民政府”“卫生行政主管部门、环境保护行政主管部门”等复合角色；禁止从“国家有关规定”“国务院部门”“人员”等修饰语截取伪主体。
2. **动作清洗**：删除条号、项号、“赔偿·”等残片；第54条动作恢复为“依法承担民事赔偿责任”，不得截断为“环境污染事”。
3. **条件去自指**：禁止把整句规范、处罚后果、前一法律责任或“下列”占位直接复制为conditions。第45—47条主干使用事由指引，清单项填写具体违法事实；第48—51条基础违法与加重事实分列。
4. **继承关系**：清除root-68自引用；root-66/67直接继承root-64而非相邻款；root-100/101共同继承root-99；root-122/132/135/139/143直接继承本条基础违法主干，不串联前一制裁。
5. **处罚/责任结构**：penalty的actor为受处罚对象，consequence保存执法者与处罚内容；liability区分行政处分、刑事责任和民事赔偿；“可以”处分保留permission，“可以并处”嵌入penalty而不是独立截断规则。
6. **阶段枚举**：确认一般许可/设施建设用general，运行义务用execution，监督检查用investigation，应急处置用execution；避免把所有责任条款误标investigation或把所有运行义务留在general。

## 六、需仲裁清单（schema/工程口径，不是实体法疑义）

- 第31条root-74“按照国家有关规定收取处置费用”本稿保留procedure；若项目将收费统一作为义务，可映射为duty，主体、动作和条件不变。
- 第33条root-79“由省、自治区、直辖市人民政府规定”本稿记power；若项目把“由……规定”统一记强制性职责，可映射为duty。
- 第39条“有权采取”本稿记power而非right；若下游schema把国家机关“有权”统一映射为right，应做口径映射，不能把相对人当主体。
- 第45—47条清单成员本稿保留为penalty子规则而非拒绝合并；若全库采取“只有主干、清单仅作条件”的策略，应同步合并这些成员并扩展主干引文，不能单独丢弃。

## 七、100条逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见 [norm-c191.jsonl](<reviews/round2/norm-review/results/norm-c191.jsonl>)。下表顺序与输入一致。

| # | norm_id | 条/项 | verdict/置信度 | 纠正后模态／主体／动作／阶段 | 核心理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a21-p0-root-50` | 21/root | corrected/high | duty／医疗卫生机构／按照县级人民政府卫生行政主管部门、环境保护行政主管部门的要求，自行就地处置其产生的医疗废物／execution | 义务主体是农村医疗卫生机构，不是泛称“机构”；“不具备集中处置条件”是地域/设施条件，不能把主体本身复制进条件。 |
| 2 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a21-p0-root-51` | 21/root | corrected/high | duty／医疗卫生机构／自行处置医疗废物时符合下列基本要求／execution | 本句是第21条基本要求的总义务，不是只有“下列”的占位条件；主体和适用语境承第21条前句，三项要求分别继承本主干。 |
| 3 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a21-p1-一-52` | 21/一 | corrected/high | duty／医疗卫生机构／对使用后的一次性医疗器具和容易致人损伤的医疗废物进行消毒并作毁形处理／execution | 第（一）项是消毒并毁形的具体义务；主体应继承自行处置医疗废物的医疗卫生机构，不能保留泛称“机构”。 |
| 4 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a21-p2-二-53` | 21/二 | corrected/high | duty／医疗卫生机构／及时焚烧能够焚烧的医疗废物／execution | 第（二）项以“能够焚烧”为适用条件，动作是及时焚烧；主体承第21条医疗卫生机构。 |
| 5 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a21-p3-三-54` | 21/三 | corrected/high | duty／医疗卫生机构／对不能焚烧的医疗废物先消毒再集中填埋／execution | 第（三）项虽无“应当”，但受“应当符合下列基本要求”统辖，是义务而非other；动作须去项号并保留消毒后集中填埋的先后顺序。 |
| 6 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a22-p0-root-55` | 22/root | corrected/high | duty／从事医疗废物集中处置活动的单位／向县级以上人民政府环境保护行政主管部门申请领取经营许可证／general | 条文明确许可申请主体为从事集中处置活动的单位，不能标“未标明”；动作完整，阶段为一般许可管理。 |
| 7 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a22-p0-root-56` | 22/root | corrected/high | prohibition／未取得经营许可证的单位／从事有关医疗废物集中处置的活动／general | 禁止主体是未取得经营许可证的单位；本分句独立设定禁止，不必继承前句申请义务。 |
| 8 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a23-p0-root-57` | 23/root | corrected/high | duty／医疗废物集中处置单位／符合医疗废物集中处置单位应当具备的法定条件／general | 主干明确主体为医疗废物集中处置单位；“下列”不是适用条件，四项许可条件应分别继承本主干。 |
| 9 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a23-p1-一-58` | 23/一 | corrected/high | duty／医疗废物集中处置单位／具有符合环境保护和卫生要求的医疗废物贮存、处置设施或者设备／general | 第（一）项是许可条件中的设施、设备要求，应记义务并去掉项号；主体是集中处置单位，不是“未标明”。 |
| 10 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a23-p2-二-59` | 23/二 | corrected/high | duty／医疗废物集中处置单位／具有经过培训的技术人员以及相应的技术工人／general | 第（二）项是人员条件，义务主体仍是集中处置单位；原actor=人员把被要求配备的人员当作规范主体。 |
| 11 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a23-p3-三-60` | 23/三 | corrected/high | duty／医疗废物集中处置单位／具有负责医疗废物处置效果检测、评价工作的机构和人员／general | 第（三）项是检测评价机构和人员配置条件，主体是集中处置单位，不是该检测机构。 |
| 12 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a23-p4-四-61` | 23/四 | corrected/high | duty／医疗废物集中处置单位／具有保证医疗废物安全处置的规章制度／general | 第（四）项是规章制度条件，主体是集中处置单位；原other和项号动作均须纠正。 |
| 13 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a24-p0-root-62` | 24/root | corrected/high | duty／医疗废物集中处置单位／使贮存、处置设施远离居（村）民居住区、水源保护区和交通干道，与工厂、企业等工作场所有适当安全防护距离，并符合国务院环境保护行政主管部门的规定／general | 义务主体是集中处置单位，设施是行为对象；原文三项选址、距离和合规要求应完整保留，不能标“未标明”。 |
| 14 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a25-p0-root-63` | 25/root | corrected/high | duty／医疗废物集中处置单位／至少每2天到医疗卫生机构收集、运送一次医疗废物，并负责医疗废物的贮存、处置／execution | 主体明确为集中处置单位；收集运送频率“至少每2天一次”应入time_scope，贮存处置职责须完整保留。 |
| 15 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a26-p0-root-64` | 26/root | corrected/high | duty／医疗废物集中处置单位／运送医疗废物时遵守国家有关危险货物运输管理的规定，使用有明显医疗废物标识的专用车辆／execution | 主体是集中处置单位；运输合规和专用车辆使用是复合运行义务，原“未标明”不正确。 |
| 16 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a26-p0-root-65` | 26/root | corrected/high | duty／医疗废物集中处置单位／使医疗废物专用车辆达到防渗漏、防遗撒以及其他环境保护和卫生要求／execution | 本句主体承前为集中处置单位，义务对象是专用车辆；继承root-64可承载运输语境。 |
| 17 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a26-p1-root-66` | 26/root | corrected/high | duty／医疗废物集中处置单位／在医疗废物集中处置场所内及时对使用后的运送医疗废物专用车辆进行消毒和清洁／execution | 主体承前为集中处置单位；条件是专用车辆使用后，动作须保留处置场所内和及时两个限定，不应串联继承root-65。 |
| 18 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a26-p2-root-67` | 26/root | corrected/high | prohibition／医疗废物集中处置单位／使用运送医疗废物的专用车辆运送其他物品／execution | 禁止主体是集中处置单位，对象是其运送医疗废物专用车辆；本款独立，不必继承上一款消毒义务。 |
| 19 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a27-p0-root-68` | 27/root | corrected/high | duty／医疗废物集中处置单位／在运送医疗废物过程中确保安全／execution | 主体明确为集中处置单位；原inherited_from指向自身，必须清除自引用。 |
| 20 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a27-p0-root-69` | 27/root | corrected/high | prohibition／医疗废物集中处置单位／在运送医疗废物过程中丢弃、遗撒医疗废物／execution | 同句第二分支是禁止丢弃、遗撒；与root-68同span但模态不同，属合理拆分而非重复。 |
| 21 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a28-p0-root-70` | 28/root | corrected/high | duty／医疗废物集中处置单位／安装污染物排放在线监控装置，并确保监控装置经常处于正常运行状态／execution | 主体明确为集中处置单位；安装与保持正常运行是两个并列义务，单实例应完整保全，工程上可再拆分。 |
| 22 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a29-p0-root-71` | 29/root | corrected/high | duty／医疗废物集中处置单位／处置医疗废物时符合国家规定的环境保护、卫生标准、规范／execution | 主体明确为集中处置单位；“处置医疗废物”是适用语境，不能因缺省而标“未标明”。 |
| 23 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a30-p0-root-72` | 30/root | corrected/high | duty／医疗废物集中处置单位／按照环境保护行政主管部门和卫生行政主管部门的规定，定期对医疗废物处置设施的环境污染防治和卫生学效果进行检测、评价／execution | 主体是集中处置单位；定期检测评价是运行义务，部门名称是规定制定/监督主体，不是行为主体。 |
| 24 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a30-p0-root-73` | 30/root | corrected/high | duty／医疗废物集中处置单位／将检测、评价结果存入医疗废物集中处置单位档案，每半年向所在地环境保护行政主管部门和卫生行政主管部门报告一次／execution | 主体承前为集中处置单位，不是“部门”；存档与半年报告是后续义务，modality应由other改为duty。 |
| 25 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a31-p0-root-74` | 31/root | corrected/medium | procedure／医疗废物集中处置单位／处置医疗废物时按照国家有关规定向医疗卫生机构收取医疗废物处置费用／execution | 收费主体是集中处置单位，“国家有关规定”是收费依据而非主体；按收费程序规则保留procedure，动作须去条号。 |
| 26 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a31-p1-root-75` | 31/root | corrected/high | permission／医疗卫生机构／将按照规定支付的医疗废物处置费用纳入医疗成本／execution | 许可主体是医疗卫生机构；条件只保留“按照规定支付”，不能把主体重复写入条件。 |
| 27 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a32-p0-root-76` | 32/root | corrected/high | duty／各地区／利用和改造现有固体废物处置设施和其他设施，对医疗废物进行集中处置，并达到基本的环境保护和卫生要求／general | “各地区”是条文明确的责任主体；不能标“未标明”，三项设施利用改造、集中处置和达标要求应完整保留。 |
| 28 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a33-p0-root-77` | 33/root | corrected/high | duty／设区的市级以上城市／建成医疗废物集中处置设施／general | 责任主体是设区的市级以上城市；条件是无设施或能力不足，时间起算和1年期限须完整写入time_scope。 |
| 29 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a33-p0-root-78` | 33/root | corrected/high | duty／县级市／建成医疗废物集中处置设施／general | 本分句主体是县级市，不能沿用“设区的市级以上城市”；共同的无设施/能力不足条件承前句，期限为施行之日起2年。 |
| 30 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a33-p0-root-79` | 33/root | corrected/medium | power／省、自治区、直辖市人民政府／规定县（旗）医疗废物集中处置设施的建设／general | “由省级人民政府规定”是地方设施建设规范的制定权限，宜记power；动作应去条号并保留县（旗）对象。 |
| 31 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a33-p1-root-80` | 33/root | corrected/high | duty／有关地方人民政府／组织制定符合环境保护和卫生要求的医疗废物过渡性处置方案，确定医疗废物收集、运送、处置方式和处置单位／general | 主体是有关地方人民政府；条件是设施尚未建成，期间应入time_scope，方案制定与方式、单位确定须完整保留。 |
| 32 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a34-p0-root-81` | 34/root | corrected/high | duty／县级以上地方人民政府卫生行政主管部门、环境保护行政主管部门／依照本条例规定，按照职责分工，对医疗卫生机构和医疗废物集中处置单位进行监督检查／investigation | 义务主体是两个县级以上地方行政主管部门，不是“县级以上地方人民政府”；阶段为监督检查。 |
| 33 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a35-p0-root-82` | 35/root | corrected/high | duty／县级以上地方人民政府卫生行政主管部门／对医疗卫生机构和医疗废物集中处置单位从事医疗废物收集、运送、贮存、处置中的疾病防治工作以及工作人员的卫生防护等情况进行定期监督检查或者不定期抽查／investigation | 主体是卫生行政主管部门，不是本级人民政府；疾病防治与卫生防护监督范围应完整保留。 |
| 34 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a36-p0-root-83` | 36/root | corrected/high | duty／县级以上地方人民政府环境保护行政主管部门／对医疗卫生机构和医疗废物集中处置单位从事医疗废物收集、运送、贮存、处置中的环境污染防治工作进行定期监督检查或者不定期抽查／investigation | 主体是环境保护行政主管部门；原actor=政府把监督机关与政府混同，环境污染防治监督范围应完整保留。 |
| 35 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a37-p0-root-84` | 37/root | corrected/high | duty／卫生行政主管部门、环境保护行政主管部门／定期交换监督检查和抽查结果／investigation | 主体是两个行政主管部门；交换监督结果属于调查监督阶段，原泛称“部门”应具体化。 |
| 36 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a37-p0-root-85` | 37/root | corrected/high | duty／卫生行政主管部门、环境保护行政主管部门／责令立即消除隐患／investigation | 责令主体承前为两个行政主管部门，不是“机构”；条件是监督检查中发现隐患。 |
| 37 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a38-p0-root-86` | 38/root | corrected/high | duty／卫生行政主管部门、环境保护行政主管部门／及时核实举报、投诉、检举和控告，依法作出处理，并将处理结果予以公布／investigation | 主体是两个行政主管部门，不是“工作人员”；举报投诉处理属于监督调查阶段，原general不准确。 |
| 38 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a39-p0-root-87` | 39/root | corrected/high | power／卫生行政主管部门、环境保护行政主管部门／在履行监督检查职责时采取下列措施／investigation | “有权采取”配置的是部门监督检查权，宜记power；“下列”不是条件，五项具体措施继承本主干。 |
| 39 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a39-p1-一-88` | 39/一 | corrected/high | power／卫生行政主管部门、环境保护行政主管部门／对有关单位进行实地检查，了解情况，现场监测，调查取证／investigation | 第（一）项是部门现场检查监测取证权，不是other；主体和履职条件承主干，动作去项号。 |
| 40 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a39-p2-二-89` | 39/二 | corrected/high | power／卫生行政主管部门、环境保护行政主管部门／查阅或者复制医疗废物管理的有关资料，采集样品／investigation | 第（二）项是资料查阅复制和样品采集权；主体为部门，原other及项号动作应纠正。 |
| 41 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a39-p3-三-90` | 39/三 | corrected/high | power／卫生行政主管部门、环境保护行政主管部门／责令违反本条例规定的单位和个人停止违法行为／investigation | 第（三）项是部门责令停止违法行为的权力，不是“个人”的procedure；违法单位/个人是相对人。 |
| 42 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a39-p4-四-91` | 39/四 | corrected/high | power／卫生行政主管部门、环境保护行政主管部门／查封或者暂扣涉嫌违反本条例规定的场所、设备、运输工具和物品／investigation | 第（四）项是部门查封暂扣权，不是个人other；主体继承主干，条件保留涉嫌违法。 |
| 43 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a39-p5-五-92` | 39/五 | corrected/high | power／卫生行政主管部门、环境保护行政主管部门／对违反本条例规定的行为进行查处／investigation | 第（五）项是部门查处权；原actor=个人错误，动作去项号并保留违法事实条件。 |
| 44 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a40-p0-root-93` | 40/root | corrected/high | duty／卫生行政主管部门、环境保护行政主管部门／采取临时控制措施，疏散人员，控制现场，并根据需要责令暂停导致或者可能导致传染病传播或者环境污染事故的作业／execution | 主体是两个行政主管部门；两类事故触发事实为或者关系，应急措施与“根据需要”暂停作业须完整保留，阶段宜为应急处置执行。 |
| 45 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a41-p0-root-94` | 41/root | corrected/high | duty／医疗卫生机构和医疗废物集中处置单位／对有关部门的检查、监测、调查取证予以配合／investigation | 义务主体是医疗卫生机构和集中处置单位，不是“部门”；检查监测调查取证是配合义务的适用语境。 |
| 46 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a41-p0-root-95` | 41/root | corrected/high | prohibition／医疗卫生机构和医疗废物集中处置单位／拒绝和阻碍有关部门的检查、监测、调查取证／investigation | 与root-94同span但是独立禁止分支；主体应为被检查单位，原actor=部门错误。 |
| 47 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a41-p0-root-96` | 41/root | corrected/high | prohibition／医疗卫生机构和医疗废物集中处置单位／向有关部门提供虚假材料／investigation | 本分支禁止提供虚假材料；主体是医疗卫生机构和集中处置单位，不能标“部门”。 |
| 48 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a42-p0-root-97` | 42/root | corrected/high | penalty／县级以上地方人民政府／受到上级人民政府通报批评，并被责令限期建成医疗废物集中处置设施或者组织制定医疗废物过渡性处置方案／execution | 这是对违法地方政府的行政处罚，不是procedure；受罚主体是县级以上地方人民政府，执法者上级人民政府应入consequence。 |
| 49 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a42-p0-root-98` | 42/root | corrected/high | permission／上级人民政府／对政府主要领导人、负有责任的主管人员依法给予行政处分／execution | “可以”是上级人民政府的处分权限，不是地方政府的权限；条件承第42条违法事实，不能把通报批评和责令改正当作处分条件。 |
| 50 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a43-p0-root-99` | 43/root | corrected/high | penalty／县级以上各级人民政府卫生行政主管部门、环境保护行政主管部门或者其他有关部门／受到本级人民政府或者上级人民政府有关部门责令改正、通报批评／execution | 受罚主体是失职的有关部门，不是“政府”；多种监督失职行为是触发条件，阶段应为责任执行而非investigation。 |
| 51 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a43-p0-root-100` | 43/root | corrected/high | liability／主要负责人、负有责任的主管人员和其他直接责任人员／受到降级、撤职、开除的行政处分／execution | 行政处分对象是三类责任人员；条件为第43条监督失职并造成事故，不能把处分后果本身复制为条件。 |
| 52 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a43-p0-root-101` | 43/root | corrected/high | liability／主要负责人、负有责任主管人员和其他直接责任人员／被依法追究刑事责任／general | 刑事责任主体仍是三类责任人员；只需第43条违法事实和构成犯罪，行政处分不是追刑前置条件。 |
| 53 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a44-p0-root-102` | 44/root | corrected/high | penalty／县级以上人民政府环境保护行政主管部门／受到本级人民政府或者上级人民政府环境保护行政主管部门通报批评，并被责令收回违法发给的证书／execution | 受罚主体是违法发证的环境保护行政主管部门，不是“政府”；违法发证是触发事实，执法者入consequence。 |
| 54 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a44-p0-root-103` | 44/root | corrected/high | permission／本级人民政府或者上级人民政府环境保护行政主管部门／对主要负责人、负有责任的主管人员和其他直接责任人员依法给予行政处分／execution | 处分权限主体是本级或上级有权机关，不是原actor=政府；条件承违法发证事实。 |
| 55 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a45-p0-root-104` | 45/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告／execution | 本条是行政处罚主干，不是procedure；受罚主体是两类被监管单位，执法者及处罚后果入consequence，“下列”改为实质事由指引。 |
| 56 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a45-p0-root-105` | 45/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／逾期不改正被处2000元以上5000元以下罚款／execution | 逾期罚款主体是两类被监管单位；条件是第45条事由且逾期不改正，不能把整句罚款复制为条件。 |
| 57 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a45-p1-一-106` | 45/一 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告／execution | 第45条第（一）项是具体处罚事由，不是部门或人员的独立other/procedure；主体应为两类被监管单位，行为事实入条件，并继承root-104的处罚主干。 |
| 58 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a45-p2-二-107` | 45/二 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告／execution | 第45条第（二）项是具体处罚事由，不是部门或人员的独立other/procedure；主体应为两类被监管单位，行为事实入条件，并继承root-104的处罚主干。 |
| 59 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a45-p3-三-108` | 45/三 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告／execution | 第45条第（三）项是具体处罚事由，不是部门或人员的独立other/procedure；主体应为两类被监管单位，行为事实入条件，并继承root-104的处罚主干。 |
| 60 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a45-p4-四-109` | 45/四 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告／execution | 第45条第（四）项是具体处罚事由，不是部门或人员的独立other/procedure；主体应为两类被监管单位，行为事实入条件，并继承root-104的处罚主干。 |
| 61 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a45-p5-五-110` | 45/五 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告／execution | 第45条第（五）项是具体处罚事由，不是部门或人员的独立other/procedure；主体应为两类被监管单位，行为事实入条件，并继承root-104的处罚主干。 |
| 62 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a45-p6-六-111` | 45/六 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告／execution | 第45条第（六）项是具体处罚事由，不是部门或人员的独立other/procedure；主体应为两类被监管单位，行为事实入条件，并继承root-104的处罚主干。 |
| 63 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a45-p7-七-112` | 45/七 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告／execution | 第45条第（七）项是具体处罚事由，不是部门或人员的独立other/procedure；主体应为两类被监管单位，行为事实入条件，并继承root-104的处罚主干。 |
| 64 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a46-p0-root-113` | 46/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，可以并处5000元以下罚款／execution | 原实例只截取“可以并处”且把部门当主体，丢失责令改正、警告；完整主干应为被监管单位的行政处罚。 |
| 65 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a46-p0-root-114` | 46/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／逾期不改正被处5000元以上3万元以下罚款／execution | 逾期罚款主体是两类被监管单位，不是部门；条件是第46条事由且逾期不改正。 |
| 66 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a46-p1-一-115` | 46/一 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，可以并处5000元以下罚款／execution | 第46条第（一）项是具体处罚事由，不是部门other/procedure；主体为两类被监管单位，事由入条件并继承root-113。 |
| 67 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a46-p2-二-116` | 46/二 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，可以并处5000元以下罚款／execution | 第46条第（二）项是具体处罚事由，不是部门other/procedure；主体为两类被监管单位，事由入条件并继承root-113。 |
| 68 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a46-p3-三-117` | 46/三 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，可以并处5000元以下罚款／execution | 第46条第（三）项是具体处罚事由，不是部门other/procedure；主体为两类被监管单位，事由入条件并继承root-113。 |
| 69 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a46-p4-四-118` | 46/四 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，可以并处5000元以下罚款／execution | 第46条第（四）项是具体处罚事由，不是部门other/procedure；主体为两类被监管单位，事由入条件并继承root-113。 |
| 70 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a47-p0-root-119` | 47/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，并处5000元以上1万元以下罚款／execution | 主干是行政处罚，受罚主体为两类被监管单位；“下列”应替换为第47条事由指引，执法者入consequence。 |
| 71 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a47-p0-root-120` | 47/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／逾期不改正被处1万元以上3万元以下罚款／execution | 逾期罚款主体是两类被监管单位；第47条事由和逾期不改正是两项条件，不能自指整句。 |
| 72 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a47-p0-root-121` | 47/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／被原发证部门暂扣或者吊销执业许可证件或者经营许可证件／execution | 吊证属于行政处罚，不是other；主体是两类被监管单位，条件是第47条事由并造成事故。 |
| 73 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a47-p0-root-122` | 47/root | corrected/high | liability／医疗卫生机构、医疗废物集中处置单位／被依法追究刑事责任／general | 刑事责任主体是两类被监管单位，不是“部门”；只需第47条违法事由和构成犯罪，不以逾期罚款或吊证为前置条件。 |
| 74 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a47-p1-一-123` | 47/一 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，并处5000元以上1万元以下罚款／execution | 第47条第（一）项是具体处罚事由，不是部门/个人/国家的other或procedure；主体为两类被监管单位，事由入条件并继承root-119。 |
| 75 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a47-p2-二-124` | 47/二 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，并处5000元以上1万元以下罚款／execution | 第47条第（二）项是具体处罚事由，不是部门/个人/国家的other或procedure；主体为两类被监管单位，事由入条件并继承root-119。 |
| 76 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a47-p3-三-125` | 47/三 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，并处5000元以上1万元以下罚款／execution | 第47条第（三）项是具体处罚事由，不是部门/个人/国家的other或procedure；主体为两类被监管单位，事由入条件并继承root-119。 |
| 77 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a47-p4-四-126` | 47/四 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，并处5000元以上1万元以下罚款／execution | 第47条第（四）项是具体处罚事由，不是部门/个人/国家的other或procedure；主体为两类被监管单位，事由入条件并继承root-119。 |
| 78 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a47-p5-五-127` | 47/五 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，并处5000元以上1万元以下罚款／execution | 第47条第（五）项是具体处罚事由，不是部门/个人/国家的other或procedure；主体为两类被监管单位，事由入条件并继承root-119。 |
| 79 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a47-p6-六-128` | 47/六 | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令限期改正、警告，并处5000元以上1万元以下罚款／execution | 第47条第（六）项是具体处罚事由，不是部门/个人/国家的other或procedure；主体为两类被监管单位，事由入条件并继承root-119。 |
| 80 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a48-p0-root-129` | 48/root | corrected/high | penalty／医疗卫生机构／受到责令限期改正、警告，并处5000元以上1万元以下罚款／execution | 受罚主体是医疗卫生机构；完整违法行为应入条件，动作去条号，执法者建设行政主管部门入consequence。 |
| 81 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a48-p0-root-130` | 48/root | corrected/high | penalty／医疗卫生机构／逾期不改正被处1万元以上3万元以下罚款／execution | 逾期罚款主体仍是医疗卫生机构；条件是第48条违法且逾期不改正，不是把整句罚款作为条件。 |
| 82 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a48-p0-root-131` | 48/root | corrected/high | penalty／医疗卫生机构／被原发证部门暂扣或者吊销执业许可证件／execution | 吊证是行政处罚，不是other；主体为医疗卫生机构，条件是第48条违法并造成事故。 |
| 83 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a48-p0-root-132` | 48/root | corrected/high | liability／医疗卫生机构／被依法追究刑事责任／general | 刑事责任主体是医疗卫生机构，不是“部门”；条件为第48条违法且构成犯罪，不能串联吊证条件。 |
| 84 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a49-p0-root-133` | 49/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令改正、警告，并处1万元以上3万元以下罚款／execution | 受罚主体是两类被监管单位；未采取紧急措施与未及时报告是或者关系，须保留，不能自指整句。 |
| 85 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a49-p0-root-134` | 49/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／被原发证部门暂扣或者吊销执业许可证件或者经营许可证件／execution | 吊证属于行政处罚；主体为两类被监管单位，条件是第49条违法并造成事故。 |
| 86 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a49-p0-root-135` | 49/root | corrected/high | liability／医疗卫生机构、医疗废物集中处置单位／被依法追究刑事责任／general | 刑事责任主体是两类被监管单位，不是部门；条件为第49条违法且构成犯罪，不以吊证为前置。 |
| 87 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a50-p0-root-136` | 50/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到责令改正、警告／execution | 本条是阻碍执法的行政处罚，不是procedure；受罚主体为两类被监管单位，无正当理由及三类阻碍行为须保留，阶段为责任执行。 |
| 88 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a50-p0-root-137` | 50/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／被原发证部门暂扣或者吊销执业许可证件或者经营许可证件／execution | 吊证属于行政处罚，不是other；主体为两类被监管单位，条件是第50条违法且拒不改正。 |
| 89 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a50-p0-root-138` | 50/root | corrected/high | penalty／医疗卫生机构、医疗废物集中处置单位／受到公安机关依法处罚／execution | 治安处罚的受罚主体是两类被监管单位，不是公安机关；公安机关是执法者，应入consequence。 |
| 90 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a50-p0-root-139` | 50/root | corrected/high | liability／医疗卫生机构、医疗废物集中处置单位／被依法追究刑事责任／general | 刑事责任主体是两类被监管单位，不是公安机关；条件为第50条违法且构成犯罪，不能串联治安处罚。 |
| 91 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a51-p0-root-140` | 51/root | corrected/high | penalty／医疗卫生机构／受到责令限期改正、警告／execution | 受罚主体是农村医疗卫生机构；农村无集中处置条件和未按要求处置是两项触发事实，原整句自指条件应拆解。 |
| 92 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a51-p0-root-141` | 51/root | corrected/high | penalty／医疗卫生机构／逾期不改正被处1000元以上5000元以下罚款／execution | 逾期罚款主体是医疗卫生机构；条件是第51条违法且逾期不改正，不能自指整句。 |
| 93 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a51-p0-root-142` | 51/root | corrected/high | penalty／医疗卫生机构／被原发证部门暂扣或者吊销执业许可证件／execution | 吊证是行政处罚，不是other；主体为医疗卫生机构，条件是第51条违法并造成事故。 |
| 94 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a51-p0-root-143` | 51/root | corrected/high | liability／医疗卫生机构／被依法追究刑事责任／general | 刑事责任主体是医疗卫生机构，不是部门；条件为第51条违法且构成犯罪，不能以逾期罚款或吊证为前置。 |
| 95 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a52-p0-root-144` | 52/root | corrected/high | penalty／未取得经营许可证的单位或者个人／被责令立即停止违法行为、没收违法所得，可以并处违法所得1倍以下罚款／execution | 原实例只保留可并处罚款且把部门当主体；完整规则应包括被处罚的无证经营者、强制停止、没收及可选罚款。 |
| 96 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a53-p0-root-145` | 53/root | corrected/high | penalty／转让、买卖双方、邮寄人、托运人／被责令立即停止违法行为、给予警告、没收违法所得／execution | 受罚主体是转让买卖双方、邮寄人、托运人，不是政府；三类违法运输方式为或者关系，执法者入consequence。 |
| 97 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a53-p0-root-146` | 53/root | corrected/high | penalty／转让、买卖双方、邮寄人、托运人／被并处违法所得2倍以上5倍以下罚款／execution | 主体承第53条违法相对人；条件是第53条违法且违法所得5000元以上，不能自指整句罚款。 |
| 98 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a53-p0-root-147` | 53/root | corrected/high | penalty／转让、买卖双方、邮寄人、托运人／被并处5000元以上2万元以下罚款／execution | 主体仍是第53条违法相对人；无违法所得或不足5000元是替代条件，不是政府责任。 |
| 99 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a53-p1-root-148` | 53/root | corrected/high | penalty／承运人／按照第53条第一款规定受到处罚／execution | 受罚主体是承运人，不是政府；两类承运违法行为为或者关系，处罚内容通过“按照前款”引用root-145。 |
| 100 | `external-audit-ff8080816f3cbb3c016f40dea19f087a-a54-p0-root-149` | 54/root | corrected/high | liability／医疗卫生机构、医疗废物集中处置单位／依法承担民事赔偿责任／general | 民事赔偿主体是两类被监管单位；违法、事故和他人损害是累积条件，原action_key截断且整句自指条件须纠正。 |
