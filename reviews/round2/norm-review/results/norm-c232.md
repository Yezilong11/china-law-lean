# norm-c232 规范实例复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c232.jsonl](<reviews/round2/norm-review/slices-compact/norm-c232.jsonl>) 全部 **100** 个实例，覆盖《中华人民共和国商标法实施条例》第13—43条。
- 逐条比对 [normalized 文档](<data/normalized/external-audit-ff8080816f3e9784016f424ff3ad04e9.json>)、[inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。100个 norm_id 均唯一并精确命中；切片字段与 inventory 一致。
- 100/100 原 quote 均为对应 normalized 条文的逐字连续子串，且与 inventory span 偏移吻合；本片全部 region=main、table={}，故 corrected_quote 均为 null。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本文；本片仍按同一口径复核了对象/法源冒充主体、动作残片、整句自指条件、错误继承、责任/效果条件串联和清单碎片。
- 本文在 inventory 中 skipped_fragments=0，无附件或表格误隔离恢复问题。第13—43条在 inventory 中共有110个实例，本切片有序选取其中100个；未入切片的10个实例均为第13条前段申请材料规则，不在本次100条复核范围内。
- 官方文本链接取自 normalized 的 source.detail_url：https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f424ff3ad04e9
- 未修改 inventory、黄金集、源码或 normalized 数据；仅输出本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 99 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 96 |
| medium | 4 |
| low | 0 |

99个 corrected 实例的字段修正数如下（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 39 |
| actor_role | 94 |
| action_key | 73 |
| stage | 14 |
| conditions | 97 |
| exceptions | 10 |
| time_scope | 22 |
| inherited_from | 46 |
| consequence | 9 |
| priority | 9 |
| quote | 0 |
| table | 0 |

所有非空 corrected_inherited_from 均指向 inventory 已存在的 norm_id，无自引用；99个修正模板ID均唯一。

## 三、主要缺陷与处理

1. **主体错配**：商标局、商标评审委员会、申请人、异议人、转让人和受让人、商标注册人等真实主体被“未标明”“当事人”“权利人”“法律”等替代，均按原文主语、被动句施事者或明确省略中心语改正；定义条款无法定行为主体，保留“未标明”。
2. **模态与阶段**：应当归duty，不得归prohibition，可以归permission，享有归right，视为/以……为准归effect，定义归definition，适用范围延伸归applicability，受理、审查、驳回等机关程序归procedure；送达、补正、缴费通知归service，初审归review，驳回、视为核准等处置归decision。第35条申请资格归other，不虚构行为义务。
3. **动作与条件分离**：清除条号、项号、“也”等残片和整句自指条件；把申请场景、通知触发、期限起算、清单事由和选言/联言关系放入applicability。第24条清单子项与第26条不受理事由均作为总括规则分支保留，未当作噪声拒绝。
4. **跨条例外**：第50条第2项明确第22条、第30条第2款不适用于国际注册事宜，已补入第32—34行（第22条）和第63—65行（第30条第2款）的例外；第50条第3项排除国际注册转让的共同申请/办理规则，已补入第66—67行（第31条共同申请/办理规则）的例外。第68—70行不属该排除范围，未误加例外。
5. **期限与效果**：30日、15日、3个月等均补足起算事件；第28、47、65、70、74、92、93行同句含义务与法律效果/后果，受100行一一对应约束，以主义务为动作、拟制后果或附带义务放入consequence，并在evidence注明可工程上另拆。
6. **拆分、合并与拒绝**：第86—87行（第37条第2款）两个申请路径、第88—89行（第37条第3款）两个议定书路径是独立许可，保留拆分；第28、47、93行为复合句合并表示；第37—39、43—46行清单分支保留。无纯结构噪声、无重复实例，故rejected=0；无需法律审查的未决解释，needs_legal_review=0。

## 四、100条逐条裁决

| # | norm_id | 条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认理由 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p4-root-64` | 13 | corrected | high | duty / 商标注册申请人 / 以五线谱或者简谱对申请用作商标的声音加以描述并附加文字说明 |
| 2 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p4-root-65` | 13 | corrected | high | duty / 商标注册申请人 / 以文字描述申请用作商标的声音 |
| 3 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p4-root-66` | 13 | corrected | high | duty / 商标注册申请人 / 保证商标描述与声音样本一致 |
| 4 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p5-root-67` | 13 | corrected | high | duty / 集体商标、证明商标注册申请人 / 在申请书中予以声明，并提交主体资格证明文件和使用管理规则 |
| 5 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a13-p6-root-68` | 13 | corrected | high | duty / 商标注册申请人 / 说明商标的含义 |
| 6 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a14-p0-root-69` | 14 | corrected | high | duty / 商标注册申请人 / 提交其身份证明文件 |
| 7 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a14-p0-root-70` | 14 | corrected | high | duty / 商标注册申请人 / 保证其名义与所提交的证明文件一致 |
| 8 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a14-p1-root-71` | 14 | corrected | high | applicability / 办理其他商标事宜的申请人 / 提交其身份证明文件 |
| 9 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a15-p0-root-72` | 15 | corrected | high | duty / 商标注册申请人 / 按照商品和服务分类表中的类别号、名称填写商品或者服务项目名称 |
| 10 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a15-p0-root-73` | 15 | corrected | high | duty / 商标注册申请人 / 附送对该商品或者服务的说明 |
| 11 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a15-p1-root-74` | 15 | corrected | high | duty / 商标注册申请等有关文件的提交人 / 以打字或者印刷方式制作有关文件 |
| 12 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a15-p2-root-75` | 15 | corrected | high | applicability / 办理其他商标事宜的文件提交人 / 以打字或者印刷方式制作纸质有关文件 |
| 13 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a16-p0-root-76` | 16 | corrected | high | duty / 共同申请人 / 在申请书中指定一个代表人 |
| 14 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a16-p0-root-77` | 16 | corrected | high | effect / 共同申请人 / 以申请书中顺序排列的第一人为代表人 |
| 15 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a16-p1-root-78` | 16 | corrected | high | duty / 商标局和商标评审委员会 / 将文件送达代表人 |
| 16 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a17-p0-root-79` | 17 | corrected | high | duty / 申请人 / 向商标局办理变更手续 |
| 17 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a17-p1-root-80` | 17 | corrected | high | duty / 申请人 / 向商标局办理转让手续 |
| 18 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a18-p0-root-81` | 18 | corrected | high | effect / 商标注册申请 / 以商标局收到申请文件的日期为商标注册的申请日期 |
| 19 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a18-p1-root-82` | 18 | corrected | high | procedure / 商标局 / 予以受理并书面通知申请人 |
| 20 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a18-p1-root-83` | 18 | corrected | high | procedure / 商标局 / 不予受理，书面通知申请人并说明理由 |
| 21 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a18-p1-root-84` | 18 | corrected | medium | duty / 申请人 / 按照指定内容补正并交回商标局 |
| 22 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a18-p1-root-85` | 18 | corrected | high | effect / 商标注册申请人 / 保留申请日期 |
| 23 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a18-p1-root-86` | 18 | corrected | high | procedure / 商标局 / 不予受理并书面通知申请人 |
| 24 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a18-p2-root-87` | 18 | corrected | high | applicability / 办理其他商标事宜的人 / 按照本条第二款受理条件办理 |
| 25 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a19-p0-root-88` | 19 | corrected | high | duty / 各申请人 / 提交其申请注册前在先使用该商标的证据 |
| 26 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a19-p0-root-89` | 19 | corrected | high | permission / 同日使用或者均未使用的各申请人 / 自行协商，并将书面协议报送商标局 |
| 27 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a19-p0-root-90` | 19 | corrected | high | procedure / 商标局 / 通知各申请人以抽签方式确定一个申请人，并驳回其他人的注册申请 |
| 28 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a19-p0-root-91` | 19 | corrected | medium | duty / 商标局 / 书面通知未参加抽签的申请人 |
| 29 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a20-p0-root-92` | 20 | corrected | high | duty / 申请人 / 提交经受理该申请的商标主管机关证明并注明申请日期和申请号的第一次提出商标注册申请文件副本 |
| 30 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a21-p0-root-93` | 21 | corrected | high | procedure / 商标局 / 依照商标法及本条例的有关规定进行审查，对符合规定的申请予以初步审定并予以公告 |
| 31 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a21-p0-root-94` | 21 | corrected | high | procedure / 商标局 / 予以驳回或者驳回在部分指定商品上使用商标的注册申请，书面通知申请人并说明理由 |
| 32 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a22-p0-root-95` | 22 | corrected | high | permission / 申请人 / 将初步审定的部分申请分割成另一件申请 |
| 33 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a22-p1-root-96` | 22 | corrected | high | duty / 申请人 / 向商标局提出分割申请 |
| 34 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a22-p2-root-97` | 22 | corrected | high | duty / 商标局 / 将原申请分割为两件，对分割出来的初步审定申请生成新的申请号，并予以公告 |
| 35 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a23-p0-root-98` | 23 | corrected | high | duty / 申请人 / 作出说明或者修正 |
| 36 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a24-p0-root-99` | 24 | corrected | high | duty / 异议人 / 向商标局提交商标异议材料一式两份并标明正、副本 |
| 37 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a24-p1-一-100` | 24 | corrected | high | duty / 异议人 / 向商标局提交商标异议申请书 |
| 38 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a24-p2-二-101` | 24 | corrected | high | duty / 异议人 / 向商标局提交异议人的身份证明 |
| 39 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a24-p3-三-102` | 24 | corrected | high | duty / 异议人 / 向商标局提交异议人作为在先权利人或者利害关系人的证明 |
| 40 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a24-p4-root-103` | 24 | corrected | high | duty / 异议人 / 具有明确的请求和事实依据，并附送有关证据材料 |
| 41 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a25-p0-root-104` | 25 | corrected | high | procedure / 商标局 / 予以受理，向申请人发出受理通知书 |
| 42 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a26-p0-root-105` | 26 | corrected | high | procedure / 商标局 / 不予受理，书面通知申请人并说明理由 |
| 43 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a26-p1-一-106` | 26 | corrected | high | procedure / 商标局 / 不予受理，书面通知申请人并说明理由 |
| 44 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a26-p2-二-107` | 26 | corrected | high | procedure / 商标局 / 不予受理，书面通知申请人并说明理由 |
| 45 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a26-p3-三-108` | 26 | corrected | high | procedure / 商标局 / 不予受理，书面通知申请人并说明理由 |
| 46 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a26-p4-四-109` | 26 | corrected | high | procedure / 商标局 / 不予受理，书面通知申请人并说明理由 |
| 47 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a27-p0-root-110` | 27 | corrected | medium | duty / 商标局 / 将商标异议材料副本及时送交被异议人 |
| 48 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a27-p0-root-111` | 27 | corrected | high | procedure / 商标局 / 作出决定 |
| 49 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a27-p1-root-112` | 27 | corrected | high | duty / 当事人 / 在商标异议申请书或者答辩书中声明，并提交补充证据材料 |
| 50 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a27-p1-root-113` | 27 | corrected | high | effect / 当事人 / 放弃补充有关证据材料 |
| 51 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a27-p1-root-114` | 27 | corrected | high | permission / 商标局 / 采信在期满后提交的证据 |
| 52 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a28-p0-root-115` | 28 | corrected | high | definition / 未标明 / 不予注册决定包括在部分指定商品上不予注册决定 |
| 53 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a28-p1-root-116` | 28 | corrected | high | duty / 商标局 / 撤销该注册公告 |
| 54 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a28-p1-root-117` | 28 | corrected | high | duty / 商标局 / 重新公告 |
| 55 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a29-p0-root-118` | 29 | corrected | high | duty / 商标注册申请人或者商标注册人 / 向商标局提交更正申请书 |
| 56 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a29-p0-root-119` | 29 | corrected | high | procedure / 商标局 / 核准后更正相关内容 |
| 57 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a29-p0-root-120` | 29 | corrected | high | procedure / 商标局 / 不予核准，书面通知申请人并说明理由 |
| 58 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a29-p1-root-121` | 29 | corrected | high | duty / 商标局 / 刊发更正公告 |
| 59 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a30-p0-root-122` | 30 | corrected | high | duty / 商标注册人 / 向商标局提交变更申请书 |
| 60 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a30-p0-root-123` | 30 | corrected | high | duty / 商标注册人 / 提交有关登记机关出具的变更证明文件 |
| 61 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a30-p0-root-124` | 30 | corrected | high | procedure / 商标局 / 发给商标注册人相应证明，并予以公告 |
| 62 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a30-p0-root-125` | 30 | corrected | high | duty / 商标局 / 书面通知申请人并说明理由 |
| 63 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a30-p1-root-126` | 30 | corrected | high | duty / 商标注册人 / 将其全部注册商标一并变更 |
| 64 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a30-p1-root-127` | 30 | corrected | high | procedure / 商标局 / 通知其限期改正 |
| 65 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a30-p1-root-128` | 30 | corrected | high | duty / 商标局 / 书面通知申请人 |
| 66 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a31-p0-root-129` | 31 | corrected | high | duty / 转让人和受让人 / 向商标局提交转让注册商标申请书 |
| 67 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a31-p0-root-130` | 31 | corrected | high | duty / 转让人和受让人 / 共同办理转让注册商标申请手续 |
| 68 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a31-p0-root-131` | 31 | corrected | high | procedure / 商标局 / 发给受让人相应证明，并予以公告 |
| 69 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a31-p1-root-132` | 31 | corrected | high | procedure / 商标局 / 通知其限期改正 |
| 70 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a31-p1-root-133` | 31 | corrected | high | duty / 商标局 / 书面通知申请人 |
| 71 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a32-p0-root-134` | 32 | confirmed_correct | high | 确认正确；duty/当事人/凭有关证明文件或者法律文书到商标局办理注册商标专用权移转手续，条件、阶段、quote均准确。 |
| 72 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a32-p1-root-135` | 32 | corrected | high | duty / 注册商标专用权人 / 将同一种或者类似商品上注册的相同或者近似的商标一并移转 |
| 73 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a32-p1-root-136` | 32 | corrected | high | procedure / 商标局 / 通知其限期改正 |
| 74 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a32-p1-root-137` | 32 | corrected | high | duty / 商标局 / 书面通知申请人 |
| 75 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a32-p2-root-138` | 32 | corrected | high | procedure / 商标局 / 予以公告 |
| 76 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a32-p2-root-139` | 32 | corrected | high | right / 接受该注册商标专用权移转的当事人 / 享有商标专用权 |
| 77 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a33-p0-root-140` | 33 | corrected | high | duty / 商标注册人 / 向商标局提交商标续展注册申请书 |
| 78 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a33-p0-root-141` | 33 | corrected | high | procedure / 商标局 / 发给相应证明并予以公告 |
| 79 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a34-p0-root-142` | 34 | corrected | high | definition / 未标明 / 商标国际注册是指根据马德里协定、马德里议定书及共同实施细则的规定办理的马德里商标国际注册 |
| 80 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a34-p1-root-143` | 34 | corrected | high | definition / 未标明 / 马德里商标国际注册申请包括以中国为原属国的商标国际注册申请、指定中国的领土延伸申请及其他有关的申请 |
| 81 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a35-p0-root-144` | 35 | corrected | high | other / 以中国为原属国申请商标国际注册的申请人 / 具备在中国设有真实有效的营业所、在中国有住所或者拥有中国国籍的条件 |
| 82 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a36-p0-root-145` | 36 | corrected | high | permission / 符合本条例第三十五条规定的申请人 / 根据马德里协定申请办理该商标的国际注册 |
| 83 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a36-p1-root-146` | 36 | corrected | high | permission / 符合本条例第三十五条规定的申请人 / 根据马德里议定书申请办理该商标的国际注册 |
| 84 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a37-p0-root-147` | 37 | corrected | high | duty / 以中国为原属国申请商标国际注册的申请人 / 通过商标局向世界知识产权组织国际局申请办理 |
| 85 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a37-p1-root-148` | 37 | corrected | high | duty / 以中国为原属国的马德里协定商标国际注册相关申请人 / 通过商标局向国际局申请办理 |
| 86 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a37-p1-root-149` | 37 | corrected | high | permission / 以中国为原属国的马德里协定商标国际注册相关申请人 / 通过商标局向国际局申请办理 |
| 87 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a37-p1-root-150` | 37 | corrected | high | permission / 以中国为原属国的马德里协定商标国际注册相关申请人 / 直接向国际局申请办理 |
| 88 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a37-p2-root-151` | 37 | corrected | high | permission / 以中国为原属国的马德里议定书商标国际注册相关申请人 / 通过商标局向国际局申请办理 |
| 89 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a37-p2-root-152` | 37 | corrected | high | permission / 以中国为原属国的马德里议定书商标国际注册相关申请人 / 直接向国际局申请办理 |
| 90 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a38-p0-root-153` | 38 | corrected | high | duty / 通过商标局向国际局申请商标国际注册及办理其他有关申请的申请人 / 提交符合国际局和商标局要求的申请书和相关材料 |
| 91 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a39-p0-root-154` | 39 | corrected | high | prohibition / 商标国际注册申请人 / 超出国内基础申请或者基础注册的商品或者服务的范围 |
| 92 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a40-p0-root-155` | 40 | corrected | high | procedure / 商标局 / 不予受理 |
| 93 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a40-p1-root-156` | 40 | corrected | medium | duty / 申请人 / 予以补正 |
| 94 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a41-p0-root-157` | 41 | corrected | high | duty / 通过商标局向国际局申请商标国际注册及办理其他有关申请的申请人 / 按照规定缴纳费用 |
| 95 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a41-p1-root-158` | 41 | corrected | high | duty / 申请人 / 向商标局缴纳费用 |
| 96 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a41-p1-root-159` | 41 | corrected | high | procedure / 商标局 / 不受理其申请，书面通知申请人 |
| 97 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a42-p0-root-160` | 42 | corrected | high | procedure / 商标局 / 对指定中国的领土延伸申请进行审查，作出决定，并通知国际局 |
| 98 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a42-p0-root-161` | 42 | corrected | high | effect / 指定中国的领土延伸申请 / 视为核准 |
| 99 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a43-p0-root-162` | 43 | corrected | high | duty / 指定中国的领土延伸申请人 / 通过依法设立的商标代理机构，向商标局提交本条例第十三条规定的相关材料 |
| 100 | `external-audit-ff8080816f3e9784016f424ff3ad04e9-a43-p0-root-163` | 43 | corrected | high | procedure / 商标局 / 驳回该领土延伸申请 |

## 五、结论

100条已全覆盖：confirmed_correct 1，corrected 99，rejected 0，needs_legal_review 0。原quote无需修正；唯一确认正确项为第71行（第32条移转手续义务）。
