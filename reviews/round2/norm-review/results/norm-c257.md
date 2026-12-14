# norm-c257 规范实例复核报告

## 一、范围与结论

逐条复核 `reviews/round2/norm-review/slices-compact/norm-c257.jsonl` 的 **100** 个规范实例，并逐项比对 `data/semantic/inventory_v2.json` 与对应 `data/normalized/<document-id>.json` 原文。覆盖：

| 文档 | 名称 | 本片实例数 | 官方来源 |
|---|---|---:|---|
| `external-audit-ff8081819cf9f396019d89be423b53a2` | 《中华人民共和国反外国不当域外管辖条例》 | 45 | https://flk.npc.gov.cn/detail?id=ff8081819cf9f396019d89be423b53a2 |
| `external-audit-ff8081819e48b493019ef8abe4021c0c` | 《国务院关于产业链供应链安全的规定》 | 50 | https://flk.npc.gov.cn/detail?id=ff8081819e48b493019ef8abe4021c0c |
| `external-audit-ff8081819ff541ea01a0ae8ea0603d55` | 《消耗臭氧层物质管理条例》 | 5 | https://flk.npc.gov.cn/detail?id=ff8081819ff541ea01a0ae8ea0603d55 |

- **100/100** 在 inventory 中存在，且 slice 与 inventory 的 modality、actor_role、action_key、consequence、stage、priority、conditions、exceptions、time_scope、inherited_from、table 全部一致。
- **100/100** quote 与 inventory `span.quote` 一致，并且是对应 normalized 条文的逐字连续子串；本片无需修正 quote。
- 100 条均为 `region=main`、`table={}`；三份文档在 inventory 中 `skipped_fragments` 均为 0。`skipped-fragments.md/json` 所列附表、附件误隔离问题不直接涉及本片。
- 已读取 `major-defects.md/json` 与 `skipped-fragments.json`。前者揭示的“对象/法规文本作主体、根据/按照残片、条件丢失、阶段错标”在本片多处以同型方式出现；后者未要求恢复本片任何碎片。
- 仅写入本报告及同名 JSONL；未修改 inventory、黄金集、源码或 normalized 原文。

## 二、裁决统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 91 |
| rejected | 8 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 83 |
| medium | 17 |
| low | 0 |

 corrected 实例的字段变化数（同一实例可计多字段）：

| 字段 | 变化数 |
|---|---:|
| modality | 39 |
| actor_role | 75 |
| action_key | 68 |
| action_text | 57 |
| stage | 24 |
| conditions | 71 |
| exceptions | 3 |
| time_scope | 4 |
| consequence | 5 |
| priority | 0 |
| inherited_from | 29 |
| quote | 0 |
| table | 0 |

## 三、主要缺陷与处理

1. **列表主干丢失**：反外国不当域外管辖条例第六条识别因素、第八条反制措施均未正确继承主干。第（三）（四）项应继承 `a6-p1-root-13`；第八条九项应继承 `a8-p0-root-23`，不能彼此串联。第八条末款“前款规定措施”应继承主干，而非仅继承第（九）项。
2. **措施内容误作禁止**：第八条、第十七条以及产业链供应链规定第十四、十五、十六条中的“禁止或者限制”多为有权机关可采取措施的内容。原实例把 `actor_role` 写成国务院/人员并标 prohibition，法律方向倒置；本报告就具体措施保留为 power，罚款保留 penalty 并单列 consequence。
3. **条件从句产生假规范**：第十一条“被禁止或者限制的相关活动”、第十三条“作出禁止执行……决定”、产业链供应链规定第十四条“歧视性禁止、限制”均被误切为独立禁止。共拒绝 8 个重复/残片实例，详见第五节。
4. **主体缺失或对象作主体**：如“中国公民、组织”只剩组织/个人，“国务院有关部门和省、自治区、直辖市人民政府”只剩国务院，“企业、行业协会商会等”只剩企业；法条渊源“法律”“国家另有规定”被当作actor。
5. **阶段混用**：公告、列清单、禁执令、调查后措施属 decision；收到决定后实施、遵守禁执令、执行反制措施属 execution；诉讼权属 review；施行日期属 effect/general。
6. **条件与例外失真**：“下列”占位、整句定义/主体重复入条件、上句条件跨段错误继承较为普遍。第十一条、第十九条及产业链供应链规定第十一条的转致/例外规则已改为 procedure，priority=exception，并保留 exceptions。
7. **同句复合义务**：产业链供应链规定第十一条首句含“国家建立健全制度”和“国务院有关部门制定预案”两个动作，建议工程侧拆为两条；本次单实例结果完整保留复合语义。消耗臭氧层物质管理条例第三条第二款还有“使用”定义未进入本片，建议补抽。

## 四、已确认正确

| # | norm_id | 理由 |
|---:|---|---|
| 72 | `external-audit-ff8081819e48b493019ef8abe4021c0c-a12-p1-root-27` | “有关部门应当加强指导和培训”的duty模态、部门主体、动作、general阶段及空条件/例外均与原文一致；quote准确，table为空。 |

## 五、已拒绝实例

| # | norm_id | 原文核心 | 拒绝理由 |
|---:|---|---|---|
| 25 | `external-audit-ff8081819cf9f396019d89be423b53a2-a11-p0-root-40` | 被禁止或者限制的相关活动 | “被禁止或者限制的相关活动”是特殊情况从句中的修饰语，不构成独立禁止规范；同句的申请义务和经同意后活动权限已由a11-p0-root-41/42承载，原action_key为残片。 |
| 33 | `external-audit-ff8081819cf9f396019d89be423b53a2-a13-p1-root-48` | 执行外国不当域外管辖措施的决定（以下称禁执令） | “执行外国不当域外管辖措施的决定（以下称禁执令）”是root-47的宾语和定义，不是对国务院的独立禁止；真正遵守义务由root-49表达。 |
| 74 | `external-audit-ff8081819e48b493019ef8abe4021c0c-a14-p0-root-29` | 歧视性禁止、限制或者其他类似措施 | “歧视性禁止、限制或者其他类似措施”是在描述外国国家、地区和国际组织的行为，并非本条例对组织设定的禁止；原actor=组织、action_key均为条件残片，真正规范由root-30承载。 |
| 77 | `external-audit-ff8081819e48b493019ef8abe4021c0c-a14-p1-root-32` | 禁止或者限制有关货物、技术进出口或者国际服务贸易 | “禁止或者限制……收取特别费用等”是root-31中“可以采取”的措施内容，不是对国务院有关部门的独立禁止；与root-31同句重复。 |
| 84 | `external-audit-ff8081819e48b493019ef8abe4021c0c-a15-p2-root-39` | 禁止或者限制其从事与我国有关的进出口活动 | 该实例是root-38措施清单被连接词切出的 prohibition 残片；措施均由国务院有关部门根据调查结果决定采取，不是对国务院的独立禁止。root-38已完整覆盖，应拒绝重复碎片。 |
| 85 | `external-audit-ff8081819e48b493019ef8abe4021c0c-a15-p2-root-40` | 禁止或者限制其在我国境内投资 | 该实例是root-38措施清单被连接词切出的 prohibition 残片；措施均由国务院有关部门根据调查结果决定采取，不是对国务院的独立禁止。root-38已完整覆盖，应拒绝重复碎片。 |
| 86 | `external-audit-ff8081819e48b493019ef8abe4021c0c-a15-p2-root-41` | 禁止或者限制我国境内的组织、个人与其进行有关交易、合作等活动 | 该实例是root-38措施清单被连接词切出的 prohibition 残片；措施均由国务院有关部门根据调查结果决定采取，不是对国务院的独立禁止。root-38已完整覆盖，应拒绝重复碎片。 |
| 87 | `external-audit-ff8081819e48b493019ef8abe4021c0c-a15-p2-root-42` | 禁止或者限制相关人员、交通运输工具等入境，取消或者限制相关人员在我国境内工作、停留或者居留资格 | 该实例是root-38措施清单被连接词切出的 prohibition 残片；措施均由国务院有关部门根据调查结果决定采取，不是对国务院的独立禁止。root-38已完整覆盖，应拒绝重复碎片。 |

## 六、逐条复核清单

### 《中华人民共和国反外国不当域外管辖条例》

| # | norm_id | 裁决/置信度 | 修正后模态·主体·阶段 | 证据与处理 |
|---:|---|---|---|---|
| 1 | `a6-p4-三-16` | corrected/medium | duty·国务院法治部门会同其他有关机关·investigation | 第（三）项是第六条“应当综合考虑”的识别因素，不是主体为国家的独立规则；应继承识别工作主干，去掉序号和“下列”占位。 |
| 2 | `a6-p5-四-17` | corrected/medium | duty·国务院法治部门会同其他有关机关·investigation | 第（四）项同为识别工作应考虑的兜底因素；原actor=国家、conditions=[下列]均未表达第六条的义务主体和语境。 |
| 3 | `a6-p6-root-18` | corrected/high | permission·国务院法治部门·decision | 公告主体是国务院法治部门；“经识别……构成……”是公告的真实前提，不应把主体拼入条件；公告属于识别后的决定阶段。 |
| 4 | `a6-p6-root-19` | corrected/high | prohibition·任何组织、个人·execution | 禁止义务独立适用于任何组织、个人；原conditions复制上句“经识别……”，但原文并未以公告或识别为禁止义务的生效要件。 |
| 5 | `a6-p7-root-20` | corrected/high | duty·中国公民、组织·execution | 义务主体应保留“中国公民、组织”；action_key原把“按照工作机制决策程序经同意后”残片并入申请义务。该款是第六条禁止执行的特殊申请程序。 |
| 6 | `a6-p7-root-21` | corrected/high | permission·中国公民、组织·execution | 可以执行的主体是申请并获得同意的中国公民、组织，不是“部门”；许可须同时满足特殊需要和决策程序同意，并继承一般禁止与申请义务。 |
| 7 | `a7-p0-root-22` | corrected/high | permission·中国政府·general | 主体应为“中国政府”；评估风险等级与依法采取反制限制措施均处于同一“可以”范围，action_key应完整保留。 |
| 8 | `a8-p0-root-23` | corrected/high | permission·国务院有关部门·decision | 第八条主干是列入恶意实体清单、决定措施并公告的授权；stage应为decision，conditions不应仅为“下列”，外国组织、个人是行为对象而非主体。 |
| 9 | `a8-p1-一-24` | corrected/medium | power·国务院有关部门·decision | 该分项受第八条“可以……决定采取”支配，是国务院有关部门可采取的措施内容，不是对国务院或外国人员的独立禁止；应继承主干并去掉序号。 |
| 10 | `a8-p2-二-25` | corrected/medium | power·国务院有关部门·decision | 该分项受第八条“可以……决定采取”支配，是国务院有关部门可采取的措施内容，不是对国务院或外国人员的独立禁止；应继承主干并去掉序号。 |
| 11 | `a8-p3-三-26` | corrected/medium | power·国务院有关部门·decision | 该分项受第八条“可以……决定采取”支配，是国务院有关部门可采取的措施内容，不是对国务院或外国人员的独立禁止；应继承主干并去掉序号。 |
| 12 | `a8-p4-四-27` | corrected/medium | power·国务院有关部门·decision | 该分项受第八条“可以……决定采取”支配，是国务院有关部门可采取的措施内容，不是对国务院或外国人员的独立禁止；应继承主干并去掉序号。 |
| 13 | `a8-p5-五-28` | corrected/medium | power·国务院有关部门·decision | 该分项受第八条“可以……决定采取”支配，是国务院有关部门可采取的措施内容，不是对国务院或外国人员的独立禁止；应继承主干并去掉序号。 |
| 14 | `a8-p6-六-29` | corrected/medium | power·国务院有关部门·decision | 该分项受第八条“可以……决定采取”支配，是国务院有关部门可采取的措施内容，不是对国务院或外国人员的独立禁止；应继承主干并去掉序号。 |
| 15 | `a8-p7-七-30` | corrected/medium | power·国务院有关部门·decision | 该分项受第八条“可以……决定采取”支配，是国务院有关部门可采取的措施内容，不是对国务院或外国人员的独立禁止；应继承主干并去掉序号。 |
| 16 | `a8-p8-八-31` | corrected/high | penalty·国务院有关部门·decision | 该分项受第八条“可以……决定采取”支配，是国务院有关部门可采取的措施内容，不是对国务院或外国人员的独立禁止；应继承主干并去掉序号。罚款为处罚措施，consequence应单列。 |
| 17 | `a8-p9-九-32` | corrected/medium | power·国务院有关部门·decision | 该分项受第八条“可以……决定采取”支配，是国务院有关部门可采取的措施内容，不是对国务院或外国人员的独立禁止；应继承主干并去掉序号。 |
| 18 | `a8-p10-root-33` | corrected/high | permission·国务院有关部门·decision | “前款规定措施”指第八条全部一种或者几种措施，不是仅继承第（九）项“其他必要措施”；主体是采取措施的国务院有关部门，stage应为decision。 |
| 19 | `a9-p0-root-34` | corrected/high | permission·被采取反制和限制措施的组织、个人·decision | 申请权主体应完整保留“被采取反制和限制措施的组织、个人”；action_key末尾“申请时”是下一义务的时间提示，不应并入。 |
| 20 | `a9-p0-root-35` | corrected/high | duty·被采取反制和限制措施的组织、个人·decision | 提供事实和理由的义务主体是申请人，不是“部门”；应明确以提出暂停、变更或取消申请为条件，并保留“申请时”。 |
| 21 | `a9-p1-root-36` | corrected/high | permission·作出采取反制和限制措施决定的国务院有关部门·decision | 主体应完整为作出措施决定的国务院有关部门；“根据实际情况”是评估权限的条件，主体本身不应重复写入conditions。 |
| 22 | `a9-p2-root-37` | corrected/high | permission·作出采取反制和限制措施决定的国务院有关部门·decision | 评估结果或申请审查是作出暂停、变更、取消决定的两种触发依据，decision阶段正确；conditions应去掉主体并保留程序条件。 |
| 23 | `a10-p0-root-38` | corrected/high | duty·作出采取、暂停、变更或者取消反制和限制措施决定的国务院有关部门·decision | “需要国务院其他部门实施”是通报义务的触发条件；主体应保留采取措施决定的国务院有关部门，不能把整段主体并入条件。 |
| 24 | `a10-p1-root-39` | corrected/high | duty·国务院有关部门·execution | 本款是收到决定后的实施义务，stage应为execution而非decision；条件是收到决定，actor不应仅为泛称政府部门而丢失语境。 |
| 25 | `a11-p0-root-40` | rejected/high | — | “被禁止或者限制的相关活动”是特殊情况从句中的修饰语，不构成独立禁止规范；同句的申请义务和经同意后活动权限已由a11-p0-root-41/42承载，原action_key为残片。 |
| 26 | `a11-p0-root-41` | corrected/high | duty·有关组织、个人·decision | 义务主体是“有关组织、个人”；action_key应止于申请并提供事实理由，不能把“按照工作机制决策程序经同意后”并入。 |
| 27 | `a11-p0-root-42` | corrected/high | permission·有关组织、个人·decision | 经同意后可以活动的主体是有关组织、个人，不是国务院有关部门；特殊需要与同意均为许可条件。 |
| 28 | `a12-p0-root-43` | corrected/high | permission·国务院有关部门·investigation | 检查权限主体是国务院有关部门；涉嫌执行或协助执行是检查对象的状态，应作为条件保留，actor应具体到有关部门。 |
| 29 | `a12-p0-root-44` | corrected/high | duty·有关组织、个人·investigation | 协助义务主体是“有关组织、个人”，不仅是个人；条件是有关部门依法检查，应继承上句检查权限。 |
| 30 | `a12-p0-root-45` | corrected/high | prohibition·有关组织、个人·investigation | 禁止拒绝、阻碍的主体是有关组织、个人；检查情境不能丢失，actor应补全组织。 |
| 31 | `a13-p0-root-46` | corrected/high | permission·国务院有关部门·execution | 约谈、责令改正权限主体是国务院有关部门；执行或协助执行是措施对象的状态，actor不应只写国务院。 |
| 32 | `a13-p1-root-47` | corrected/high | permission·国务院法治部门·decision | 原action_key在“作出”处截断；完整动作是作出禁执令，主体为国务院法治部门，并保留决策程序。 |
| 33 | `a13-p1-root-48` | rejected/high | — | “执行外国不当域外管辖措施的决定（以下称禁执令）”是root-47的宾语和定义，不是对国务院的独立禁止；真正遵守义务由root-49表达。 |
| 34 | `a13-p1-root-49` | corrected/high | duty·有关组织、个人·execution | 遵守禁执令是决定作出后的执行义务，stage应为execution；应继承root-47的禁执令决定语境。 |
| 35 | `a14-p0-root-50` | corrected/high | right·中国公民、组织·review | 可以提起诉讼是程序性权利而非一般许可；主体应含中国公民和组织，阶段为诉讼审查review，条件应保留侵权触发行为。 |
| 36 | `a15-p0-root-51` | corrected/high | duty·省级以上人民政府有关部门·general | “按照职责分工……提供指导和服务”是职责义务，不是空泛procedure；action_key不应残留第十五条条号。 |
| 37 | `a16-p0-root-52` | corrected/high | duty·行业协会商会·general | 行业协会商会承担自律、协调和服务职责，宜标duty；action_key去条号，条件仅保留“依照法律法规和章程”。 |
| 38 | `a17-p0-root-53` | corrected/high | power·国务院有关部门·execution | 本条授权国务院有关部门对违反措施或禁执令者采取制裁；原prohibition把措施内容误作对国务院的禁止。两个触发条件为“或者”关系。 |
| 39 | `a17-p0-root-54` | corrected/high | power·国务院有关部门·execution | 本条授权国务院有关部门对违反措施或禁执令者采取制裁；原prohibition把措施内容误作对国务院的禁止。两个触发条件为“或者”关系。 |
| 40 | `a17-p0-root-55` | corrected/high | power·国务院有关部门·execution | 本条授权国务院有关部门对违反措施或禁执令者采取制裁；原prohibition把措施内容误作对国务院的禁止。两个触发条件为“或者”关系。 |
| 41 | `a17-p0-root-56` | corrected/high | power·国务院有关部门·execution | 本条授权国务院有关部门对违反措施或禁执令者采取制裁；原prohibition把措施内容误作对国务院的禁止。两个触发条件为“或者”关系。罚款应进入consequence。 |
| 42 | `a18-p0-root-57` | corrected/high | liability·未标明·general | 这是刑事责任条款，actor未具体指明；action_key去条号，conditions应分别保留违反本条例与构成犯罪，consequence单列。 |
| 43 | `a19-p0-root-58` | corrected/high | procedure·未标明·general | “法律”是规范渊源而非行为主体；本款是特别法优先适用的例外/转致规则，不是由法律实施的程序。 |
| 44 | `a19-p1-root-59` | corrected/high | procedure·未标明·general | “不当禁止或者限制”描述外国国家的行为，不是本条例设定的禁止；本款是国家另有规定时的转致规则，actor应为未标明。 |
| 45 | `a20-p0-root-60` | corrected/high | effect·未标明·general | 施行日期是法律效果而非other；time_scope应保留“自公布之日起”，条号不应进入action_key。 |

### 《国务院关于产业链供应链安全的规定》

| # | norm_id | 裁决/置信度 | 修正后模态·主体·阶段 | 证据与处理 |
|---:|---|---|---|---|
| 46 | `a1-p0-root-1` | corrected/high | purpose·国务院·general | 本规定的制定主体是国务院；立法目的不是适用条件，action_key不应保留第一条和全部目的文本。 |
| 47 | `a2-p0-root-2` | corrected/high | other·未标明·general | 本条是工作指导思想，未指明具体行为主体；actor=国家缺乏原文依据，action_key应去条号。 |
| 48 | `a3-p0-root-3` | corrected/high | duty·国家·general | “建立健全……统筹协调”是国家职责，other过泛；action_key去条号。 |
| 49 | `a3-p1-root-4` | corrected/high | duty·国务院有关部门·general | 部门按照职责分工承担工作属于职责义务，不是纯procedure；action_key去条号并保留职责分工。 |
| 50 | `a3-p1-root-5` | corrected/high | duty·国务院有关部门·general | 协同配合是国务院有关部门的职责要求，宜标duty；action_key去条号。 |
| 51 | `a3-p2-root-6` | corrected/high | duty·省、自治区、直辖市人民政府·general | 地方政府承担本行政区域工作属于职责义务；“在国家统筹协调下”是适用条件，整句不应重复写入conditions。 |
| 52 | `a4-p0-root-7` | corrected/high | duty·国家·general | 国家引导、推进、提升和促进是治理职责，other过泛；action_key去条号。 |
| 53 | `a4-p1-root-8` | corrected/medium | other·企业·general | 本条是鼓励、支持企业的政策规范，不构成企业强制义务；保留other，但action_key应去掉鼓励支持状语和条号，只列企业行为。 |
| 54 | `a5-p0-root-9` | corrected/high | duty·国家·general | 国家国际合作职责宜标duty；action_key去第五条条号。 |
| 55 | `a6-p0-root-10` | corrected/high | duty·国务院有关部门和省、自治区、直辖市人民政府·general | 义务主体漏掉省、自治区、直辖市人民政府；“在有关规划制定过程中”是真实适用条件，不应把主体并入条件。 |
| 56 | `a7-p0-root-11` | corrected/high | duty·国家·general | 国家保障职责宜标duty；action_key仅去条号，其他字段正确。 |
| 57 | `a7-p0-root-12` | corrected/high | duty·国务院有关部门·general | 制定、调整清单并维护稳定持续运行是国务院有关部门职责；原conditions重复整句，other过泛。 |
| 58 | `a8-p0-root-13` | corrected/high | duty·国务院有关部门·general | 信息共享、平台支撑和数据安全保障均为部门职责，宜标duty；action_key去条号。 |
| 59 | `a9-p0-root-14` | corrected/high | duty·国家·general | 建立健全监测预警制度是国家职责；action_key去条号，other改为duty。 |
| 60 | `a9-p0-root-15` | corrected/high | duty·国务院有关部门·general | 评估监测、识别风险和发布预警是部门职责；原conditions重复整句，procedure不能表达职责内容。 |
| 61 | `a9-p1-root-16` | corrected/high | permission·企业、行业协会商会等·general | 报告权主体漏掉行业协会商会等；“发现影响产业链供应链安全情形”是真实条件，原条号无需进入action_key。 |
| 62 | `a10-p0-root-17` | corrected/high | duty·国家·general | 国家建立健全防范制度是职责规范；action_key去条号，other改duty。 |
| 63 | `a10-p0-root-18` | corrected/high | duty·国务院有关部门·general | 储备、研发和提升抗风险能力是部门职责；原other及整句conditions均不准确。 |
| 64 | `a10-p1-root-19` | corrected/high | duty·国务院有关部门和地方人民政府·general | 义务主体漏掉地方人民政府；“结合本行业、本地区特点”是行为方式，不是需要另列的条件。 |
| 65 | `a11-p0-root-20` | corrected/medium | duty·国家、国务院有关部门·general | 同句包含“国家建立健全制度”和“国务院有关部门制定预案”两个主体、两个动作，正式建模应拆为两条；本次完整保留复合语义，避免丢失预案义务。 |
| 66 | `a11-p0-root-21` | corrected/medium | permission·国务院或者国务院授权的部门·decision | 紧急处置须同时出现安全情形、危及稳定和安全并经法定主体决定；决定主体是国务院或其授权部门，stage应为decision。 |
| 67 | `a11-p0-root-22` | corrected/high | procedure·未标明·general | “法律、行政法规”不是行为主体；本句是紧急处置的法律依据转致/例外规则，应继承root-21的紧急处置语境。 |
| 68 | `a11-p1-root-23` | corrected/high | duty·国务院有关部门和地方人民政府·execution | 实施和终止处置是执行义务；原conditions错误继承上句“法律、行政法规另有规定”，应删除并保留情形消除后及时终止的时间范围。 |
| 69 | `a11-p1-root-24` | corrected/high | duty·有关组织、个人·execution | 配合义务以应急处置措施实施为语境；原conditions错误继承法律依据转致句，应改为实际实施条件。 |
| 70 | `a12-p0-root-25` | corrected/medium | other·未标明·general | 本条是鼓励引导性政策规范，未明确行为主体；保留other，去条号并清除把整句作为条件的做法。 |
| 71 | `a12-p1-root-26` | corrected/high | duty·企业、科研机构等·general | 义务主体漏掉科研机构等；action_key完整，stage=general正确。 |
| 72 | `a12-p1-root-27` | confirmed_correct/high | duty·部门·general | “有关部门应当加强指导和培训”的duty模态、部门主体、动作、general阶段及空条件/例外均与原文一致；quote准确，table为空。 |
| 73 | `a13-p0-root-28` | corrected/medium | duty·有关部门·execution | 处理主体是有关部门，不是实施调查等信息收集的组织、个人；触发条件是违法信息收集活动，stage应为execution。条文未用“可以”，按职责性处理义务建模。 |
| 74 | `a14-p0-root-29` | rejected/high | — | “歧视性禁止、限制或者其他类似措施”是在描述外国国家、地区和国际组织的行为，并非本条例对组织设定的禁止；原actor=组织、action_key均为条件残片，真正规范由root-30承载。 |
| 75 | `a14-p0-root-30` | corrected/high | right·国务院有关部门·investigation | 开展调查的是国务院有关部门；right模态正确，但conditions不应以“歧视性”残片结束，应完整保留外国措施及损害我国供应链安全的条件。 |
| 76 | `a14-p1-root-31` | corrected/medium | permission·国务院有关部门·decision | root-31是第十四条第一款调查后的措施授权，应继承调查语境；action_key补足“相应措施”及示例内容，stage由investigation改为decision。 |
| 77 | `a14-p1-root-32` | rejected/high | — | “禁止或者限制……收取特别费用等”是root-31中“可以采取”的措施内容，不是对国务院有关部门的独立禁止；与root-31同句重复。 |
| 78 | `a14-p2-root-33` | corrected/high | permission·国务院有关部门·decision | 列入反制清单并采取反制措施是决定阶段权限；参与本条第一款措施或行为是列名对象范围，应继承第一款调查语境。 |
| 79 | `a15-p0-root-34` | corrected/high | right·国务院有关部门·investigation | right模态和调查阶段正确；条件应去掉主体尾缀，并区分违法交易行为与实质损害/威胁两个要件。 |
| 80 | `a15-p1-root-35` | corrected/high | permission·国务院有关部门·investigation | 调查方式权限主体是国务院有关部门；action_key不应以“有关当事人”结尾，条件应是调查正在进行，并继承root-34。 |
| 81 | `a15-p1-root-36` | corrected/high | duty·有关当事人·investigation | 配合义务主体是有关当事人；条件应为调查程序，而非重复外国行为条件，并继承调查方式权限。 |
| 82 | `a15-p1-root-37` | corrected/high | permission·当事人·investigation | 陈述申辩是当事人在调查期间的权利；原conditions未保留“调查期间”，且混入主体。 |
| 83 | `a15-p2-root-38` | corrected/high | permission·国务院有关部门·decision | root-38是调查后采取措施的完整授权，原action_key仅“对外国组织、个人采取”；应补足全部措施并以“根据调查结果”为条件，stage=decision。 |
| 84 | `a15-p2-root-39` | rejected/high | — | 该实例是root-38措施清单被连接词切出的 prohibition 残片；措施均由国务院有关部门根据调查结果决定采取，不是对国务院的独立禁止。root-38已完整覆盖，应拒绝重复碎片。 |
| 85 | `a15-p2-root-40` | rejected/high | — | 该实例是root-38措施清单被连接词切出的 prohibition 残片；措施均由国务院有关部门根据调查结果决定采取，不是对国务院的独立禁止。root-38已完整覆盖，应拒绝重复碎片。 |
| 86 | `a15-p2-root-41` | rejected/high | — | 该实例是root-38措施清单被连接词切出的 prohibition 残片；措施均由国务院有关部门根据调查结果决定采取，不是对国务院的独立禁止。root-38已完整覆盖，应拒绝重复碎片。 |
| 87 | `a15-p2-root-42` | rejected/high | — | 该实例是root-38措施清单被连接词切出的 prohibition 残片；措施均由国务院有关部门根据调查结果决定采取，不是对国务院的独立禁止。root-38已完整覆盖，应拒绝重复碎片。 |
| 88 | `a15-p2-root-43` | corrected/high | permission·国务院有关部门·decision | “有关措施”承接root-38的全部调查后措施，不是仅适用于被列名外国主体本身；应继承root-38，stage为decision。 |
| 89 | `a16-p0-root-44` | corrected/high | duty·我国境内的组织、个人·execution | 义务主体漏掉“组织”；action_key完整，执行阶段正确，不应把主体本身作为条件。 |
| 90 | `a16-p1-root-45` | corrected/high | power·国务院有关部门·execution | 本项是国务院有关部门对违反前款者采取的措施权限，不是对国务院的prohibition；应继承root-44的执行义务并保留违反前款条件。 |
| 91 | `a16-p1-root-46` | corrected/high | power·国务院有关部门·execution | 本项是国务院有关部门对违反前款者采取的措施权限，不是对国务院的prohibition；应继承root-44的执行义务并保留违反前款条件。 |
| 92 | `a16-p1-root-47` | corrected/high | power·国务院有关部门·execution | 本项是国务院有关部门对违反前款者采取的措施权限，不是对国务院的prohibition；应继承root-44的执行义务并保留违反前款条件。 |
| 93 | `a16-p1-root-48` | corrected/high | power·国务院有关部门·execution | 本项是国务院有关部门对违反前款者采取的措施权限，不是对国务院的prohibition；应继承root-44的执行义务并保留违反前款条件。 |
| 94 | `a17-p0-root-49` | corrected/medium | other·律师事务所、公证机构等专业服务机构·general | 本条鼓励、支持专业服务机构提供服务，不构成其强制义务；保留other，去条号，conditions不应重复整句。 |
| 95 | `a18-p0-root-50` | corrected/high | effect·未标明·general | 施行日期是法律效果；time_scope应保留“自公布之日起”，action_key去条号。 |

### 《消耗臭氧层物质管理条例》

| # | norm_id | 裁决/置信度 | 修正后模态·主体·阶段 | 证据与处理 |
|---:|---|---|---|---|
| 96 | `a1-p0-root-1` | corrected/high | purpose·国务院·general | 制定主体是国务院；立法目的不是适用条件，stage不应为execution，action_key去条号和目的全文。 |
| 97 | `a2-p0-root-2` | corrected/high | definition·未标明·general | 定义模态正确；action_key去第二条条号，定义本身不应重复写入conditions。 |
| 98 | `a2-p1-root-3` | corrected/high | duty·国务院生态环境主管部门会同国务院有关部门·general | 制定、调整和公布清单是主管部门会同有关部门的职责，不是other；原conditions错误继承上一定义。 |
| 99 | `a3-p0-root-4` | corrected/high | procedure·未标明·general | 本条例适用范围条款的actor未指明；conditions应只保留境内与活动范围，不应重复整句，action_key去条号。 |
| 100 | `a3-p1-root-5` | corrected/high | definition·未标明·general | 定义动作应去“前款所称”并直接表达生产定义；conditions不应重复定义。继承root-34正确。另：同条下一句“使用”定义未进入本片，建议补抽。 |

## 七、校验与限制

- 输出 JSONL 共 100 行，norm_id 与原切片一一对应且无重复；每个 corrected 均含完整 template 与 applicability，rejected/confirmed 的修正字段为 null。
- 所有 official_url 取自对应 normalized 文档的 `source.detail_url`，未猜造链接。
- 本复核以所提供的国家法律法规数据库 normalized 文本为准，未对文库元数据、版本时效或未纳入切片的条文作外部重新取证。
- `needs_legal_review=0` 表示本片语义均可依原文确定；medium 主要用于政策鼓励条款的隐含主体、措施列表的权力建模及复合义务拆分选择。
