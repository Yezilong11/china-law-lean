# norm-c167 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c167.jsonl](<reviews/round2/norm-review/slices-compact/norm-c167.jsonl>) 全部 **100** 个实例，覆盖《中华人民共和国邮政法》第4—38条。
- 逐条比对 [normalized](<data/normalized/external-audit-2c909fdd678bf17901678bf7bb6307f3.json>) 对应条文、[inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template/applicability/span/inherited_from/table，并读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖邮政法；本片仍排查同类主体错配、动作残片、错误继承、清单碎片及附件误隔离风险。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；全部 region=main、table={}。本片无 skipped_fragments 或附件/表格恢复问题。第14、37、38条合并清单时扩展 corrected_quote，扩展部分均为同条完整连续原文。
- 官方文本链接取自 normalized 的 source.detail_url（国家法律法规数据库）。未修改 inventory、黄金集、源码或 normalized 数据。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 10 |
| corrected | 72 |
| rejected | 18 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 98 |
| medium | 2 |
| low | 0 |

## 三、主要缺陷与处理

1. **主体错配**：国务院、国家、机构、企业、政府、部门等泛称或错误主体改为条文中的邮政管理部门、邮政企业、海关、运输企业、场所经营主体、任何单位和个人等；未明示主体不臆造。
2. **动作与模态**：删除条号和“但/下列/关于”等残片；区分义务、禁止、许可、程序、法律效果和法律地位。第15条禁止规则后的公告补救报告、第28条禁行路段许可、第35条信息保密但书分别归位。
3. **条件、例外与时间**：清除跨款错承条件；第12条重新设置前、第15条不可抗力、第19条地域频次、第25条验视、第33条六个月、第34条六十日/两个一年期间、第35条法律另有规定、第36条国家安全或刑事追查需要均完整保留。
4. **清单合并**：第14条五项经营业务并入root-35，第37条七项禁止内容并入root-99，第38条五项禁止行为并入root-107；相应13个清单碎片实例拒绝。
5. **重复/假模态拒绝**：第15、24、26、28条共5个同span重复或把“禁止停车/禁止寄递”词语误作独立规范的实例拒绝，其中包含第28条第二分句的假许可。
6. **继承清理**：第9条不再继承场所清单；第12、15、19、33、34、36条按上下文补足必要继承；定义、地位宣告和独立义务不保留无意义继承。
7. **表格与版本**：本片全部table={}，无表格规范。第22条保留2015年版本原文中的《中华人民共和国合同法》；未用现行民事法律改写历史引文。

## 四、逐条裁决

| # | norm_id | 条 | 裁决 | 置信度 | 修正后模态/主体/动作或理由 |
|---:|---|---:|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a4-p0-root-9` | 4 | corrected | high | duty / 国务院邮政管理部门 / 对全国的邮政普遍服务和邮政市场实施监督管理 / general |
| 2 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a4-p1-root-10` | 4 | corrected | high | duty / 省、自治区、直辖市邮政管理机构 / 对本行政区域的邮政普遍服务和邮政市场实施监督管理 / general |
| 3 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a4-p2-root-11` | 4 | corrected | high | duty / 按照国务院规定设立的省级以下邮政管理机构 / 对本辖区的邮政普遍服务和邮政市场实施监督管理 / general |
| 4 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a4-p3-root-12` | 4 | corrected | high | duty / 国务院邮政管理部门、省、自治区、直辖市邮政管理机构以及省级以下邮政管理机构（以下统称邮政管理部门） / 遵循公开、公平、公正以及鼓励竞争、促进发展的原则 / general |
| 5 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a5-p0-root-13` | 5 | corrected | high | other / 邮政企业 / 专营国务院规定范围内的信件寄递业务 / general |
| 6 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a6-p0-root-14` | 6 | corrected | high | duty / 邮政企业 / 加强服务质量管理，完善安全保障措施，为用户提供迅速、准确、安全、方便的服务 / general |
| 7 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a7-p0-root-15` | 7 | corrected | high | duty / 邮政管理部门、公安机关、国家安全机关和海关 / 相互配合，建立健全安全保障机制，加强对邮政通信与信息安全的监督管理，确保邮政通信与信息安全 / general |
| 8 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a8-p0-root-16` | 8 | confirmed_correct | high | 字段语义、引文与适用范围核验通过。原文以“邮政设施的布局和建设”为受规制对象，未明示具体建设或管理主体，保留未标明；duty、动作、对象条件及general阶段均准确。 |
| 9 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a8-p1-root-17` | 8 | confirmed_correct | high | 字段语义、引文与适用范围核验通过。地方各级人民政府的规划纳入、建设支持和重点扶持义务均完整；原条件“邮政设施的布局和建设”标识规制对象，不构成实质错误。 |
| 10 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a8-p2-root-18` | 8 | corrected | high | duty / 未标明 / 同时建设配套的提供邮政普遍服务的邮政设施 / execution |
| 11 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a8-p3-root-19` | 8 | corrected | high | other / 未标明 / 提供邮政普遍服务的邮政设施等组成的邮政网络是国家重要的通信基础设施 / general |
| 12 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a9-p0-root-20` | 9 | corrected | high | duty / 未标明 / 邮政设施按照国家规定的标准设置 / general |
| 13 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a9-p1-root-21` | 9 | corrected | high | duty / 较大的车站、机场、港口、高等院校和宾馆 / 设置提供邮政普遍服务的邮政营业场所 / general |
| 14 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a9-p2-root-22` | 9 | corrected | high | duty / 邮政企业 / 事先书面告知邮政管理部门 / pre_decision |
| 15 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a9-p2-root-23` | 9 | corrected | high | duty / 邮政企业 / 经邮政管理部门批准并予以公告 / pre_decision |
| 16 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a10-p0-root-24` | 10 | corrected | high | duty / 机关、企业事业单位 / 设置接收邮件的场所 / general |
| 17 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a10-p0-root-25` | 10 | corrected | high | duty / 未标明 / 逐步设置村邮站或者其他接收邮件的场所 / general |
| 18 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a10-p1-root-26` | 10 | corrected | high | duty / 未标明 / 设置接收邮件的信报箱，并按照国家规定的标准验收 / execution |
| 19 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a10-p1-root-27` | 10 | corrected | high | procedure / 邮政管理部门 / 责令限期改正 / execution |
| 20 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a10-p1-root-28` | 10 | corrected | high | procedure / 邮政管理部门 / 指定其他单位设置信报箱 / execution |
| 21 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a11-p0-root-29` | 11 | confirmed_correct | high | 字段语义、引文与适用范围核验通过。邮件处理场所设计和建设应符合国家安全机关、海关履职要求；未明示义务主体，原未标明、duty、对象条件和execution阶段均准确。 |
| 22 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a12-p0-root-30` | 12 | corrected | high | duty / 城乡规划主管部门 / 根据保障邮政普遍服务的要求，对邮政营业场所或者邮件处理场所的重新设置作出妥善安排 / pre_decision |
| 23 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a12-p0-root-31` | 12 | corrected | medium | prohibition / 征收主体 / 征收邮政营业场所或者邮件处理场所 / pre_decision |
| 24 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a12-p1-root-32` | 12 | corrected | high | duty / 邮政企业 / 采取措施，保证邮政普遍服务的正常进行 / pre_decision |
| 25 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a13-p0-root-33` | 13 | corrected | high | duty / 邮政企业 / 对其设置的邮政设施进行经常性维护，保证邮政设施的正常使用 / general |
| 26 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a13-p1-root-34` | 13 | corrected | high | prohibition / 任何单位和个人 / 损毁邮政设施或者影响邮政设施的正常使用 / general |
| 27 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a14-p0-root-35` | 14 | corrected | high | other / 邮政企业 / 经营邮件寄递、邮政汇兑、邮政储蓄、邮票发行以及集邮票品制作销售、国内报刊图书等出版物发行和国家规定的其他业务 / general |
| 28 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a14-p1-一-36` | 14 | rejected | high | “邮件寄递”只是第14条经营业务清单成员，无独立谓语或独立规范效果；拒绝碎片实例，已并入a14-p0-root-35的完整业务范围及扩展引文。 |
| 29 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a14-p2-二-37` | 14 | rejected | high | “邮政汇兑、邮政储蓄”只是第14条经营业务清单成员，无独立谓语或独立规范效果；拒绝碎片实例，已并入a14-p0-root-35的完整业务范围及扩展引文。 |
| 30 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a14-p3-三-38` | 14 | rejected | high | “邮票发行以及集邮票品制作、销售”只是第14条经营业务清单成员，无独立谓语或独立规范效果；拒绝碎片实例，已并入a14-p0-root-35的完整业务范围及扩展引文。 |
| 31 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a14-p4-四-39` | 14 | rejected | high | “国内报刊、图书等出版物发行”只是第14条经营业务清单成员，无独立谓语或独立规范效果；拒绝碎片实例，已并入a14-p0-root-35的完整业务范围及扩展引文。 |
| 32 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a14-p5-五-40` | 14 | rejected | high | “国家规定的其他业务”只是第14条经营业务清单成员，无独立谓语或独立规范效果；拒绝碎片实例，已并入a14-p0-root-35的完整业务范围及扩展引文。 |
| 33 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a15-p0-root-41` | 15 | confirmed_correct | high | 字段语义、引文与适用范围核验通过。邮政企业对信件、不超过5千克印刷品、不超过10千克包裹寄递及邮政汇兑提供普遍服务的义务完整；企业角色、duty和general阶段正确。 |
| 34 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a15-p1-root-42` | 15 | corrected | high | duty / 邮政企业 / 按照国家规定办理机要通信、国家规定报刊的发行，以及义务兵平常信函、盲人读物和革命烈士遗物的免费寄递等特殊服务业务 / general |
| 35 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a15-p2-root-43` | 15 | corrected | high | prohibition / 邮政企业 / 停止办理或者限制办理前两款规定的业务 / general |
| 36 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a15-p2-root-44` | 15 | rejected | high | 与a15-p2-root-45同quote、同span。本条只有“应当及时公告、采取补救措施、报告”的义务，没有独立禁止规范；原禁止模态和动作残片应拒绝，由root-45承载。 |
| 37 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a15-p2-root-45` | 15 | corrected | high | duty / 邮政企业 / 及时公告，采取相应的补救措施，并向邮政管理部门报告 / general |
| 38 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a15-p3-root-46` | 15 | corrected | high | duty / 国务院邮政管理部门会同国务院有关部门 / 制定邮政普遍服务标准 / general |
| 39 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a15-p3-root-47` | 15 | corrected | high | duty / 国务院邮政管理部门 / 制定邮政普遍服务监督管理的具体办法 / general |
| 40 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a16-p0-root-48` | 16 | corrected | high | duty / 国家 / 对邮政企业提供邮政普遍服务、特殊服务给予补贴，并加强对补贴资金使用的监督 / general |
| 41 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a17-p0-root-49` | 17 | corrected | high | other / 国家 / 设立邮政普遍服务基金 / general |
| 42 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a17-p0-root-50` | 17 | corrected | high | duty / 国务院财政部门会同国务院有关部门 / 制定邮政普遍服务基金征收、使用和监督管理的具体办法，报国务院批准后公布施行 / general |
| 43 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a18-p0-root-51` | 18 | confirmed_correct | high | 字段语义、引文与适用范围核验通过。邮政企业普遍服务业务与竞争性业务分业经营的义务完整；企业角色、对象条件、duty及general阶段均正确。 |
| 44 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a19-p0-root-52` | 19 | corrected | high | duty / 邮政企业 / 每周的营业时间不少于六天，投递邮件每天至少一次 / general |
| 45 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a19-p0-root-53` | 19 | corrected | high | duty / 邮政企业 / 每周的营业时间不少于五天，投递邮件每周至少五次 / general |
| 46 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a19-p1-root-54` | 19 | corrected | high | permission / 国务院邮政管理部门 / 另行规定交通不便的边远地区和乡、镇其他地区的营业时间及投递邮件频次 / general |
| 47 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a20-p0-root-55` | 20 | confirmed_correct | high | 字段语义、引文与适用范围核验通过。邮政企业寄递邮件应符合国务院邮政管理部门规定的时限和服务规范；企业角色、duty、完整动作和general阶段均准确。 |
| 48 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a21-p0-root-56` | 21 | confirmed_correct | high | 字段语义、引文与适用范围核验通过。邮政企业公示或公布服务种类、营业时间、资费、查询赔偿及投诉办法的义务完整；企业角色、duty和general阶段正确。 |
| 49 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a22-p0-root-57` | 22 | corrected | high | procedure / 邮政企业 / 该格式条款适用《中华人民共和国合同法》关于合同格式条款的规定 / general |
| 50 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a23-p0-root-58` | 23 | corrected | high | duty / 用户 / 清楚、准确地填写收件人姓名、地址和邮政编码 / general |
| 51 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a23-p0-root-59` | 23 | corrected | high | duty / 邮政企业 / 在邮政营业场所免费为用户提供邮政编码查询服务 / general |
| 52 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a23-p1-root-60` | 23 | corrected | high | duty / 邮政企业 / 根据国务院邮政管理部门制定的编制规则编制邮政编码 / general |
| 53 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a23-p1-root-61` | 23 | corrected | high | duty / 邮政管理部门 / 依法对邮政编码的编制和使用实施监督 / general |
| 54 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a24-p0-root-62` | 24 | corrected | high | duty / 邮政企业；用户 / 遵守法律、行政法规以及国务院和国务院有关部门关于禁止寄递或者限制寄递物品的规定 / general |
| 55 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a24-p0-root-63` | 24 | rejected | high | 与a24-p0-root-62同quote、同span。全句只有一个“应当遵守”义务，“禁止寄递或者限制寄递”是所遵守规定的名称，不另生禁止规范；拒绝重复且主体错误的实例。 |
| 56 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a25-p0-root-64` | 25 | confirmed_correct | high | 字段语义、引文与适用范围核验通过。邮政企业依法建立并执行邮件收寄验视制度的义务完整；企业角色、duty和execution阶段正确。 |
| 57 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a25-p1-root-65` | 25 | corrected | high | permission / 邮政企业 / 要求用户开拆，进行验视 / investigation |
| 58 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a25-p1-root-66` | 25 | corrected | high | prohibition / 邮政企业 / 检查信件内容 / investigation |
| 59 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a25-p1-root-67` | 25 | corrected | high | other / 邮政企业 / 不予收寄 / investigation |
| 60 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a25-p2-root-68` | 25 | confirmed_correct | high | 字段语义、引文与适用范围核验通过。对信件以外邮件，邮政企业收寄时应当当场验视内件；原条件虽含主语但语义无错，企业角色、duty、动作和investigation阶段准确。 |
| 61 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a25-p2-root-69` | 25 | corrected | high | other / 邮政企业 / 不予收寄 / investigation |
| 62 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a26-p0-root-70` | 26 | rejected | high | 与a26-p0-root-71同quote、同span。全句只有“应当按照国家有关规定处理”的义务，“禁止寄递或者限制寄递”是物品属性，不另生禁止规范；拒绝重复且动作残片的实例。 |
| 63 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a26-p0-root-71` | 26 | corrected | high | duty / 邮政企业 / 按照国家有关规定处理 / general |
| 64 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a26-p1-root-72` | 26 | corrected | high | procedure / 海关 / 依法处理 / execution |
| 65 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a27-p0-root-73` | 27 | corrected | high | duty / 铁路、公路、水路、航空等运输企业 / 优先安排运输 / general |
| 66 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a27-p0-root-74` | 27 | corrected | high | duty / 车站、港口、机场 / 安排装卸场所和出入通道 / general |
| 67 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a28-p0-root-75` | 28 | confirmed_correct | high | 字段语义、引文与适用范围核验通过。带有邮政专用标志的车船进出港口、通过渡口时应当优先放行；原文未明示放行主体，原未标明、duty、条件和动作准确。 |
| 68 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a28-p1-root-76` | 28 | rejected | high | 与a28-p1-root-77同quote、同span。句末“可以通行或者停车”才是否定解除后的许可；“禁止停车的地点”是地点描述，不构成独立禁止规范。原禁止实例拒绝，由root-77承载。 |
| 69 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a28-p1-root-77` | 28 | corrected | medium | permission / 邮政企业 / 通行或者停车 / general |
| 70 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a28-p2-root-78` | 28 | corrected | high | prohibition / 邮政企业 / 利用带有邮政专用标志的车船从事邮件运递以外的经营性活动 / general |
| 71 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a28-p2-root-79` | 28 | corrected | high | prohibition / 邮政企业 / 以出租等方式允许其他单位或者个人使用带有邮政专用标志的车船 / general |
| 72 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a28-p2-root-80` | 28 | rejected | high | 与a28-p2-root-79同quote、同span。第二分句仍是“不得”禁止，不是许可；原permission实例拒绝，由root-79承载完整禁止规则。 |
| 73 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a29-p0-root-81` | 29 | corrected | high | other / 未标明 / 不参与分摊共同海损 / general |
| 74 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a30-p0-root-82` | 30 | corrected | high | duty / 海关 / 依照《中华人民共和国海关法》的规定，对进出境的国际邮袋、邮件集装箱和国际邮递物品实施监管 / general |
| 75 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a31-p0-root-83` | 31 | corrected | high | duty / 进出境检验检疫机构 / 依法实施进出境邮件的检疫 / general |
| 76 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a32-p0-root-84` | 32 | corrected | high | other / 邮政企业 / 采取按址投递、用户领取或者与用户协商的其他方式投递邮件 / general |
| 77 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a32-p1-root-85` | 32 | corrected | high | duty / 机关、企业事业单位、住宅小区管理单位等 / 为邮政企业投递邮件提供便利 / general |
| 78 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a32-p1-root-86` | 32 | corrected | high | duty / 单位用户 / 及时通知邮政企业 / service |
| 79 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a33-p0-root-87` | 33 | corrected | high | duty / 邮政企业 / 退回寄件人 / general |
| 80 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a33-p1-root-88` | 33 | corrected | high | duty / 邮政企业 / 在邮政管理部门的监督下销毁 / execution |
| 81 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a33-p1-root-89` | 33 | corrected | high | duty / 邮政企业 / 按照国务院邮政管理部门的规定处理 / execution |
| 82 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a33-p1-root-90` | 33 | corrected | high | procedure / 海关 / 依照《中华人民共和国海关法》的规定处理 / execution |
| 83 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a34-p0-root-91` | 34 | corrected | high | duty / 邮政汇款的收款人 / 自收到汇款通知之日起六十日内，凭有效身份证件到邮政企业兑领汇款 / service |
| 84 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a34-p1-root-92` | 34 | corrected | high | duty / 邮政企业 / 退回汇款人 / service |
| 85 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a34-p1-root-93` | 34 | corrected | high | duty / 邮政企业 / 上缴国库 / service |
| 86 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a35-p0-root-94` | 35 | corrected | high | prohibition / 任何单位和个人 / 私自开拆、隐匿、毁弃他人邮件 / general |
| 87 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a35-p1-root-95` | 35 | corrected | high | prohibition / 邮政企业及其从业人员 / 向任何单位或者个人泄露用户使用邮政服务的信息 / general |
| 88 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a36-p0-root-96` | 36 | corrected | high | permission / 公安机关、国家安全机关或者检察机关 / 依法检查、扣留有关邮件 / investigation |
| 89 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a36-p0-root-97` | 36 | corrected | high | permission / 公安机关、国家安全机关或者检察机关 / 要求邮政企业提供相关用户使用邮政服务的信息 / investigation |
| 90 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a36-p0-root-98` | 36 | corrected | high | duty / 邮政企业和有关单位 / 配合，并对有关情况予以保密 / investigation |
| 91 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a37-p0-root-99` | 37 | corrected | high | prohibition / 任何单位和个人 / 利用邮件寄递含有下列内容的物品 / general |
| 92 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a37-p1-一-100` | 37 | rejected | high | “煽动颠覆国家政权等危害国家安全”只是第37条禁止内容清单成员，不能独立成为other或另一禁止规范；拒绝碎片实例，已并入a37-p0-root-99的完整禁止范围及扩展引文。 |
| 93 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a37-p2-二-101` | 37 | rejected | high | “泄露国家秘密”只是第37条禁止内容清单成员，不能独立成为other或另一禁止规范；拒绝碎片实例，已并入a37-p0-root-99的完整禁止范围及扩展引文。 |
| 94 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a37-p3-三-102` | 37 | rejected | high | “散布谣言扰乱社会秩序”只是第37条禁止内容清单成员，不能独立成为other或另一禁止规范；拒绝碎片实例，已并入a37-p0-root-99的完整禁止范围及扩展引文。 |
| 95 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a37-p4-四-103` | 37 | rejected | high | “煽动民族仇恨、民族歧视”只是第37条禁止内容清单成员，不能独立成为other或另一禁止规范；拒绝碎片实例，已并入a37-p0-root-99的完整禁止范围及扩展引文。 |
| 96 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a37-p5-五-104` | 37 | rejected | high | “宣扬邪教或者迷信”只是第37条禁止内容清单成员，不能独立成为other或另一禁止规范；拒绝碎片实例，已并入a37-p0-root-99的完整禁止范围及扩展引文。 |
| 97 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a37-p6-六-105` | 37 | rejected | high | “散布淫秽、赌博、恐怖信息或者教唆犯罪”只是第37条禁止内容清单成员，不能独立成为other或另一禁止规范；拒绝碎片实例，已并入a37-p0-root-99的完整禁止范围及扩展引文。 |
| 98 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a37-p7-七-106` | 37 | rejected | high | “法律、行政法规禁止的其他内容”只是第37条禁止内容清单成员，不能独立成为other或另一禁止规范；拒绝碎片实例，已并入a37-p0-root-99的完整禁止范围及扩展引文。 |
| 99 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a38-p0-root-107` | 38 | corrected | high | prohibition / 任何单位和个人 / 实施下列行为 / general |
| 100 | `external-audit-2c909fdd678bf17901678bf7bb6307f3-a38-p1-一-108` | 38 | rejected | high | “扰乱邮政营业场所正常秩序”只是第38条禁止行为清单成员，无独立谓语；拒绝碎片实例，已并入a38-p0-root-107的完整禁止范围及扩展引文。 |

## 五、官方文本

- [中华人民共和国邮政法（国家法律法规数据库）](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7bb6307f3)
