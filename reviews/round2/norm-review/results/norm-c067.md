# norm-c067 法律规范逐条复核报告

## 一、范围、依据与口径

- 复核对象：[norm-c067.jsonl](<../slices-compact/norm-c067.jsonl>) 全部 **100** 个实例，尾号761—860，属《中华人民共和国民事诉讼法》（`civil-procedure-law-2023`，2023-09-01公布，2024-01-01施行）第250—282条。
- 原文核对：逐条读取 [civil-procedure-law-2023.json](<../../../../data/normalized/civil-procedure-law-2023.json>) 第250—282条；程序校验结果：**100/100** 原引文均为对应条文连续原文，quote SHA-256 与 inventory 一致，无 span mismatch。
- 库存核对：100/100 实例均存在于 [inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)，逐条比对 template、applicability、span、inherited_from 与 table。本法 `skipped_fragments=[]`；本片100条均为 `region=main`、`table={}`。
- 交叉资料：已读取 [major-defects.md](<../../../../reviews/legal-experts/major-defects.md>)、[major-defects.json](<../../../../reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<../../../../reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<../../../../reviews/legal-experts/skipped-fragments.json>)。两份报告不直接覆盖本片，但本片重复出现其揭示的对象/法源冒充主体、整句条件、连接词或宾语残片、列表成员误升格、自引用与错误继承。
- 官方文本来源：[国家法律法规数据库《中华人民共和国民事诉讼法》](<https://flk.npc.gov.cn/detail?id=ff8081818a21dc13018b425303b7086d>)。本轮以仓内 normalized 官方来源快照为准，未另行联网改写原文。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；同句不同主体动作拆分，纯清单成员并入主干，主规则与但书例外分离，法律效果不冒充行为动作。
- 本轮只写本报告及 [norm-c067.jsonl](<norm-c067.jsonl>)，未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。

## 二、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 1 | 1% |
| corrected | 78 | 78% |
| rejected | 21 | 21% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 93 |
| medium | 7 |
| low | 0 |

- 原引文100/100准确；5条清单/例外主干因吸收成员而扩展 `corrected_quote`，其余 corrected 行为null。
- 无 `needs_legal_review`：所有实体法要件均可由现行条文确定；medium表示省略主体或程序建模口径需汇总层确认，不是法律疑义。
- 21条拒绝均为同span重复残片或清单/例外成员，已明确合并目标；未将不同主体、不同模态的有效拆分误拒。

### corrected 行纠正后模态分布

| modality | 数量 |
|---|---:|
| definition | 2 |
| duty | 34 |
| effect | 6 |
| permission | 18 |
| procedure | 12 |
| prohibition | 1 |
| right | 5 |

### corrected 行纠正后阶段分布

| stage | 数量 |
|---|---:|
| decision | 11 |
| execution | 46 |
| general | 3 |
| pre_decision | 8 |
| review | 6 |
| service | 4 |

### 引文扩展

| norm_id | 吸收范围 |
|---|---|
| `civil-procedure-law-2023-a267-p0-root-818` | 第267条主干及第（一）至（五）项 |
| `civil-procedure-law-2023-a268-p0-root-825` | 第268条主干及第（一）至（六）项 |
| `civil-procedure-law-2023-a279-p0-root-845` | 第279条主干及第（一）至（三）项 |
| `civil-procedure-law-2023-a281-p0-root-852` | 第281条主干及第（一）至（二）项例外 |
| `civil-procedure-law-2023-a282-p0-root-858` | 第282条主干及第（一）至（五）项同时条件 |

## 三、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 同span重复拒绝 | `a253-p0-root-769/770`、`a254-p0-root-773/774`、`a255-p0-root-778/779` | 保留禁止/权利主干，拒绝“履行义务的范围”“履行义务部分的收入/财产”等补义务残片。 |
| 条件清单合并 | `a267-p0-root-818`；拒绝`819—823` | 第267条五项中止情形全部进入主干conditions。 |
| 条件清单合并 | `a268-p0-root-825`；拒绝`826—831` | 第268条六项终结情形全部进入主干conditions。 |
| 专属管辖清单合并 | `a279-p0-root-845`；拒绝`846—848` | 第279条三类专属管辖案件进入主干conditions。 |
| 主规则/例外分离 | `a281-p0-root-852`；拒绝`853—854` | 两项中止诉讼例外进入exceptions，主规则priority不再标exception。 |
| 同时条件清单合并 | `a282-p0-root-858`；拒绝`859—860` | 第282条五项同时条件进入主干；本切片未抽出的第（三）至（五）项由扩展引文补全。 |
| 同句不同主体拆分 | `a251-root-763/764`、`a253-p1-root-771/772`、`a254-p1-root-776/777`、`a262-root-810/811` | 法院与执行员、有关单位的义务/权限分别保留，纠正第二实例主体错绑。 |
| 法律效果/后果分离 | `784、789、804、809、832、844`；`800、812、838、840`；`851、856、857` | 前者改effect并分离“不影响执行/承担损失/立即生效/视为管辖”；中段费用、公告签发、效力进入consequence；末段为法院法定义务而非other。 |

## 四、主要系统性问题

1. **主体错绑**：第252—256、260—266、273—276、280条大量出现“法律/组织/公民/当事人/人民法院”等法源、对象或泛称冒充主体；已分别落到执行员、被执行人、人民法院、有关单位、债权人、外国当事人等真实角色。
2. **动作残片与整句复述**：条号、“也/但/有关规定/履行义务的范围”等残片及整句条件混入action_key；已补足“计算、通知、办理、交付、恢复、驳回”等谓语和完整宾语。
3. **条件污染**：第253—258、261—266、280—282条普遍把“人民法院”等主语残留写入条件，或错误承袭上一句措施；已按各句真实触发点重建。
4. **阶段错配**：财产查询、扣押、变价、报告、迟延履行等归execution；通知到场归service；裁定、签发搜查令归decision；管辖与应诉拟制归pre_decision；一般适用规则归general。
5. **继承链失真**：清除第251条root-763自继承；为同条平行句、但书、清单主干和后续法律效果补足真实语境继承。
6. **模态与效果混淆**：other大量改为duty/permission/right/procedure/definition/effect；第271、281条主规则priority不再误标exception；重复补义务实例拒绝。

## 五、拒绝清单

| norm_id | 合并目标 | 理由 |
|---|---|---|
| `civil-procedure-law-2023-a253-p0-root-770` | `civil-procedure-law-2023-a253-p0-root-769` | 第253条同span第二条是“不得超出义务范围”的补义务表述，并非独立动作；原action_key“履行义务的范围”只是宾语残片。与root-769的禁止规范合并，删除重复实例。 |
| `civil-procedure-law-2023-a254-p0-root-774` | `civil-procedure-law-2023-a254-p0-root-773` | 第254条同span第二条只是“应当履行义务部分的收入”这一宾语片段，不独立构成法院义务；与root-773的扣留、提取权合并，拒绝残片实例。 |
| `civil-procedure-law-2023-a255-p0-root-779` | `civil-procedure-law-2023-a255-p0-root-778` | 第255条同span第二条仅“履行义务部分的财产”是宾语残片，不构成独立义务；与root-778的查封、扣押、冻结、拍卖、变卖权合并。 |
| `civil-procedure-law-2023-a267-p1-一-819` | `civil-procedure-law-2023-a267-p0-root-818` | 第267条第（一）项“申请人表示可以延期执行”只是中止执行触发情形，不是独立规范；并入root-818的完整中止执行义务。 |
| `civil-procedure-law-2023-a267-p2-二-820` | `civil-procedure-law-2023-a267-p0-root-818` | 第267条第（二）项案外人异议只是中止执行触发情形，不是独立规范；并入root-818的完整中止执行义务。 |
| `civil-procedure-law-2023-a267-p3-三-821` | `civil-procedure-law-2023-a267-p0-root-818` | 第267条第（三）项公民死亡等待继承人只是中止执行触发情形，不是独立规范；并入root-818的完整中止执行义务。 |
| `civil-procedure-law-2023-a267-p4-四-822` | `civil-procedure-law-2023-a267-p0-root-818` | 第267条第（四）项组织终止未确定承受人只是中止执行触发情形，不是独立规范；并入root-818的完整中止执行义务。 |
| `civil-procedure-law-2023-a267-p5-五-823` | `civil-procedure-law-2023-a267-p0-root-818` | 第267条第（五）项“人民法院认为应当中止执行的其他情形”是兜底触发情形，不是独立的“中止执行的其他情形”动作；并入root-818。 |
| `civil-procedure-law-2023-a268-p1-一-826` | `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（一）项申请人撤销申请只是终结执行触发情形，不是独立规范；并入root-825。 |
| `civil-procedure-law-2023-a268-p2-二-827` | `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（二）项法律文书被撤销只是终结执行触发情形，不是法律主体的独立规范；并入root-825。 |
| `civil-procedure-law-2023-a268-p3-三-828` | `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（三）项公民死亡且无遗产、无义务承担人只是终结执行触发情形；并入root-825。 |
| `civil-procedure-law-2023-a268-p4-四-829` | `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（四）项权利人死亡只是终结执行触发情形，不是权利人独立动作；并入root-825。 |
| `civil-procedure-law-2023-a268-p5-五-830` | `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（五）项生活困难、无收入、丧失劳动能力只是终结执行触发情形；并入root-825。 |
| `civil-procedure-law-2023-a268-p6-六-831` | `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（六）项是法院认定其他终结情形的兜底条件，不是独立的“终结执行的其他情形”动作；并入root-825。 |
| `civil-procedure-law-2023-a279-p1-一-846` | `civil-procedure-law-2023-a279-p0-root-845` | 第279条第（一）项只是专属管辖的案件范围，不是法人独立行为规范；并入root-845。 |
| `civil-procedure-law-2023-a279-p2-二-847` | `civil-procedure-law-2023-a279-p0-root-845` | 第279条第（二）项只是专属管辖的案件范围，不是法人独立行为规范；并入root-845。 |
| `civil-procedure-law-2023-a279-p3-三-848` | `civil-procedure-law-2023-a279-p0-root-845` | 第279条第（三）项只是专属管辖的案件范围，不是企业独立行为规范；并入root-845。 |
| `civil-procedure-law-2023-a281-p1-一-853` | `civil-procedure-law-2023-a281-p0-root-852` | 第281条第（一）项是中止诉讼权限的例外情形，不是当事人独立规范；并入root-852的exceptions。 |
| `civil-procedure-law-2023-a281-p2-二-854` | `civil-procedure-law-2023-a281-p0-root-852` | 第281条第（二）项是中止诉讼权限的例外情形，不是法院独立规范；并入root-852的exceptions。 |
| `civil-procedure-law-2023-a282-p1-一-859` | `civil-procedure-law-2023-a282-p0-root-858` | 第282条第（一）项只是驳回起诉权限的同时条件之一，不是法院独立规范；并入root-858。 |
| `civil-procedure-law-2023-a282-p2-二-860` | `civil-procedure-law-2023-a282-p0-root-858` | 第282条第（二）项只是驳回起诉权限的同时条件之一，不是当事人独立规范；并入root-858。 |

## 六、与两份历史缺陷报告的交叉核对

- **major-defects**：本片无劳动合同法赔偿责任或立法法第111条直接实例；但第253—258、261—266、280—282条再次出现对象/法源作主体、权限误作义务、条件清单误升格和动作残片。本稿逐条重建主体、触发、动作/效果、阶段与例外。
- **skipped-fragments**：报告统计的1,009个碎片不包含本片；本法 `skipped_fragments=[]`，全部为正文且table为空。第267、268、279、281、282条是正文清单合并问题，不是附件/表格误隔离。

## 七、工程缺口与需汇总层确认

1. 第267、268、279、281、282条主干已通过 `corrected_quote` 扩展吸收清单/例外；应用修正时须同步更新span与quote SHA-256。
2. 第282条原切片仅含第（一）、（二）项，缺少第（三）至（五）项实例；本稿在root-858条件中补全。该条最后一段“裁定驳回起诉后外国法院拒绝管辖/未采取必要措施/未合理期限审结，当事人又起诉的，人民法院应当受理”完全未进入本片，应另建法院受理义务实例。
3. 第263条“费用由被执行人承担”、第273条“费用由当事人承担”、第261条“由院长签发公告”本稿以consequence保留；如要求一模态一动作，应另拆费用义务/签发程序。
4. 第256、260、261条“由在场人/被交付人签名或者盖章”涉及其他主体的随附程序，本稿保留在复合动作中；严格拆分时可另建签名盖章义务。
5. 第250条root-761/762引用slice外root-760作为期间语境；须与c066对root-760的修正保持一致。
6. medium共7条：root-793、root-800、root-836、root-838、root-841、root-845、root-858；均为省略主体或程序模态建模口径，非实体法疑义。
7. **需仲裁清单：无**。本片没有需要外部法律仲裁才能确定的条文要件；如汇总层对procedure/effect或法院省略主体有不同本体约定，可按上述medium条目统一。

## 八、建议回归断言

1. 第251条root-763不得自继承；root-763/764主体均为执行员，条件均含接到申请执行书或移交执行书。
2. 第253条root-769禁止动作必须包含“超出被执行人应当履行义务的范围”；root-770不得保留。
3. 第253、254、262条第二实例主体必须为有关单位，不得为人民法院。
4. 第254、255条“生活必需费用/用品”必须作为法院义务保留，不得因但书而丢弃。
5. 第256、261条到场通知主体为人民法院；拒不到场不影响执行必须建模为effect。
6. 第263条action_key不得含“费用由被执行人承担”，该内容须在consequence。
7. 第267条五项、第268条六项情形必须完整进入主干conditions，成员实例不得独立保留。
8. 第271、281条主规则priority不得为exception；第281条两项例外必须完整写入exceptions。
9. 第279条三类专属管辖案件必须完整进入root-845，不得以法人/企业为主体独立成例。
10. 第280—282条管辖、受理、不予受理、驳回起诉、中止诉讼必须区分权限与法定义务，并正确区分pre_decision/decision/review。
11. 第282条root-858必须包含五项同时条件；缺失的最后一段受理义务须另行补建。
12. 所有非null `corrected_quote` 必须是对应normalized条文连续子串。

## 九、逐条裁决索引

| # | norm_id | 条 | verdict | confidence | 纠正后核心或合并目标 | 证据/修正要点 |
|---:|---|---:|---|---|---|---|
| 1 | `civil-procedure-law-2023-a250-p1-root-761` | 250 | corrected | high | definition / 未标明 / 从最后一期履行期限届满之日起计算申请执行期间 / execution | 第250条本句是申请执行期间的起算规则，不是“法律”这一主体的行为；other、actor_role=法律及整句条件均不成立。条件只保留分期履行，起算点进入动作，并继承同条root-760的期间语境。 |
| 2 | `civil-procedure-law-2023-a250-p1-root-762` | 250 | corrected | high | definition / 未标明 / 从法律文书生效之日起计算申请执行期间 / execution | 第250条本句是未规定履行期间时的起算规则；原other、主体“法律”和整句条件错误。条件与起算点分离，继承root-760的申请执行期间语境。 |
| 3 | `civil-procedure-law-2023-a251-p0-root-763` | 251 | corrected | high | duty / 执行员 / 向被执行人发出执行通知 / service | 第251条义务主体明示为执行员，原“未标明”过泛；条件原为空，须补“接到申请执行书或者移交执行书”。清除原自继承root-763。 |
| 4 | `civil-procedure-law-2023-a251-p0-root-764` | 251 | corrected | high | permission / 执行员 / 立即采取强制执行措施 / execution | 第251条“可以立即采取”主体仍是执行员，不是未标明；该权限以接到申请执行书或移交执行书为条件。立即采取强制措施属于执行阶段，不是通知送达阶段。 |
| 5 | `civil-procedure-law-2023-a252-p0-root-765` | 252 | corrected | high | duty / 被执行人 / 报告当前以及收到执行通知之日前一年的财产情况 / execution | 第252条报告义务主体是被执行人，原actor_role=法律错误；条件正确，time_scope应由“一年”补全为报告区间。财产报告是执行措施，stage改execution。 |
| 6 | `civil-procedure-law-2023-a252-p0-root-766` | 252 | corrected | high | permission / 人民法院 / 对被执行人或者其法定代理人、有关单位的主要负责人或者直接责任人员予以罚款、拘留 / execution | 第252条制裁权限主体正确；原条件末尾“人民法院”是主体残留，应删除并保留拒绝报告或虚假报告及情节轻重标准。制裁属于执行程序，继承报告义务root-765。 |
| 7 | `civil-procedure-law-2023-a253-p0-root-767` | 253 | corrected | high | right / 人民法院 / 向有关单位查询被执行人的存款、债券、股票、基金份额等财产情况 / execution | 第253条查询权主体、动作正确；条件末尾“人民法院”应删除。查询是执行措施，stage由service改execution。 |
| 8 | `civil-procedure-law-2023-a253-p0-root-768` | 253 | corrected | high | right / 人民法院 / 根据不同情形扣押、冻结、划拨、变价被执行人的财产 / execution | 第253条第二句承首句的未履行触发条件，原条件末尾“人民法院”是主体残留。动作完整，stage=execution，并继承root-767的共同执行语境。 |
| 9 | `civil-procedure-law-2023-a253-p0-root-769` | 253 | corrected | high | prohibition / 人民法院 / 使查询、扣押、冻结、划拨、变价的财产超出被执行人应当履行义务的范围 / execution | 第253条“不得超出”是禁止性规范，主体正确；原action_key仅“超出被执行人”为残片，须补足措施和“应当履行义务的范围”。该限制同时约束查询与处置措施。 |
| 10 | `civil-procedure-law-2023-a253-p0-root-770` | 253 | rejected | high | 并入 `civil-procedure-law-2023-a253-p0-root-769` | 第253条同span第二条是“不得超出义务范围”的补义务表述，并非独立动作；原action_key“履行义务的范围”只是宾语残片。与root-769的禁止规范合并，删除重复实例。 |
| 11 | `civil-procedure-law-2023-a253-p1-root-771` | 253 | corrected | high | duty / 人民法院 / 作出裁定，并发出协助执行通知书 / decision | 第253条第二款法院义务主体正确；原条件错误承袭上一句“查询、扣押、冻结、划拨、变价的财产”，应改为本句“决定扣押、冻结、划拨、变价财产”。动作删除尾部“有关单位”。 |
| 12 | `civil-procedure-law-2023-a253-p1-root-772` | 253 | corrected | high | duty / 有关单位 / 根据协助执行通知书办理扣押、冻结、划拨、变价财产相关协助执行事项 / execution | 第253条“有关单位必须办理”的义务主体是有关单位，不是人民法院；原动作仅“办理”过简，条件也错误承袭上一句。应保留协助执行通知书前提并继承root-771。 |
| 13 | `civil-procedure-law-2023-a254-p0-root-773` | 254 | corrected | high | right / 人民法院 / 扣留、提取被执行人应当履行义务部分的收入 / execution | 第254条法院扣留、提取收入权正确；原action_key截为“扣留、提取被执行人”，丢失收入及义务范围，条件末尾“人民法院”应删除，stage改execution。 |
| 14 | `civil-procedure-law-2023-a254-p0-root-774` | 254 | rejected | high | 并入 `civil-procedure-law-2023-a254-p0-root-773` | 第254条同span第二条只是“应当履行义务部分的收入”这一宾语片段，不独立构成法院义务；与root-773的扣留、提取权合并，拒绝残片实例。 |
| 15 | `civil-procedure-law-2023-a254-p0-root-775` | 254 | corrected | high | duty / 人民法院 / 保留被执行人及其所扶养家属的生活必需费用 / execution | 第254条但书是法院在扣留、提取收入时保留生活必需费用的独立义务，不是一般例外标记；条件须补足本句触发行为并删除主体残留，继承root-773。 |
| 16 | `civil-procedure-law-2023-a254-p1-root-776` | 254 | corrected | high | duty / 人民法院 / 作出裁定，并发出协助执行通知书 / decision | 第254条第二款法院义务正确；原action_key尾部混入协助单位名称，条件基本正确但需删除主语重复的表述。裁定与通知属decision阶段，继承root-773。 |
| 17 | `civil-procedure-law-2023-a254-p1-root-777` | 254 | corrected | high | duty / 被执行人所在单位、银行、信用合作社和其他有储蓄业务的单位 / 根据协助执行通知书办理扣留、提取收入相关事项 / execution | 第254条“必须办理”的主体是被执行人所在单位、银行、信用合作社和其他有储蓄业务的单位，不是人民法院；原动作仅“办理”不完整。须以协助执行通知书为条件并继承root-776。 |
| 18 | `civil-procedure-law-2023-a255-p0-root-778` | 255 | corrected | high | right / 人民法院 / 查封、扣押、冻结、拍卖、变卖被执行人应当履行义务部分的财产 / execution | 第255条法院执行措施权正确；原action_key截为“查封、扣押、冻结、拍卖、变卖被执行人”，丢失财产及义务范围，条件末尾“人民法院”应删除，stage改execution。 |
| 19 | `civil-procedure-law-2023-a255-p0-root-779` | 255 | rejected | high | 并入 `civil-procedure-law-2023-a255-p0-root-778` | 第255条同span第二条仅“履行义务部分的财产”是宾语残片，不构成独立义务；与root-778的查封、扣押、冻结、拍卖、变卖权合并。 |
| 20 | `civil-procedure-law-2023-a255-p0-root-780` | 255 | corrected | high | duty / 人民法院 / 保留被执行人及其所扶养家属的生活必需品 / execution | 第255条但书是法院采取措施时保留生活必需品的独立义务；原条件末尾“人民法院”为残留，须补足本句措施范围并继承root-778。 |
| 21 | `civil-procedure-law-2023-a255-p1-root-781` | 255 | corrected | high | duty / 人民法院 / 作出裁定 / decision | 第255条第二款义务主体、动作正确；原条件“采取前款措施，人民法院”混入主体，应恢复为采取第一款执行措施，并继承root-778。 |
| 22 | `civil-procedure-law-2023-a256-p0-root-782` | 256 | confirmed_correct | high | 全部字段确认正确 | 第256条首句逐字段核对无误：人民法院在查封、扣押财产时，被执行人是公民的，应当通知被执行人或者其成年家属到场；duty、主体、动作、service阶段、条件、空例外/时效/继承及table={}均正确。 |
| 23 | `civil-procedure-law-2023-a256-p0-root-783` | 256 | corrected | high | duty / 人民法院 / 通知其法定代表人或者主要负责人到场 / service | 第256条第二分句与首句共享“人民法院查封、扣押财产时”的语境，通知主体是人民法院，不是组织；补足条件并继承root-782。 |
| 24 | `civil-procedure-law-2023-a256-p0-root-784` | 256 | corrected | high | effect / 人民法院 / 继续执行 / execution | 第256条“不影响执行”是程序法律效果，不是以组织为主体的other动作；动作与效果分离，条件覆盖两类被执行人的到场人拒不到场，继承两项通知义务。 |
| 25 | `civil-procedure-law-2023-a256-p0-root-785` | 256 | corrected | high | duty / 被执行人的工作单位或者财产所在地的基层组织 / 派人参加 / execution | 第256条义务主体应具体为被执行人的工作单位或财产所在地基层组织，原“组织”过泛；条件补足查封、扣押语境，动作和execution阶段正确。 |
| 26 | `civil-procedure-law-2023-a256-p1-root-786` | 256 | corrected | high | duty / 执行员 / 造具清单，由在场人签名或者盖章后，交被执行人一份 / execution | 第256条第二款“执行员必须造具清单”的主体是执行员，不是组织；原条件末尾“执行员”为残留。造清单、签名盖章、交付属执行阶段。 |
| 27 | `civil-procedure-law-2023-a256-p1-root-787` | 256 | corrected | high | permission / 执行员 / 将清单交给其成年家属一份 / execution | 第256条“也可以交他的成年家属”的权限主体是承前句的执行员，不是公民；条件删除连接词“也”，动作补足清单交付，继承root-786。 |
| 28 | `civil-procedure-law-2023-a257-p0-root-788` | 257 | corrected | high | permission / 执行员 / 指定被执行人负责保管 / execution | 第257条“执行员可以指定”主体明示为执行员，原“未标明”错误；条件只保留财产被查封，删除主体残留。权限及execution阶段正确。 |
| 29 | `civil-procedure-law-2023-a257-p0-root-789` | 257 | corrected | high | effect / 被执行人 / 因被执行人的过错造成损失 / execution | 第257条后句是过错损失归属的法律效果，不是未标明主体的other；将触发事实与“由被执行人承担损失”分离，并继承root-788的保管语境。 |
| 30 | `civil-procedure-law-2023-a258-p0-root-790` | 258 | corrected | high | duty / 执行员 / 责令被执行人在指定期间履行法律文书确定的义务 / execution | 第258条义务主体是执行员，原“未标明”错误；条件删除主体残留，指定期间单列time_scope。动作与execution阶段正确。 |
| 31 | `civil-procedure-law-2023-a258-p0-root-791` | 258 | corrected | high | duty / 人民法院 / 拍卖被查封、扣押的财产 / execution | 第258条法院拍卖义务正确；条件删除“人民法院”残留并补足查封、扣押及逾期不履行语境。不宜拍卖或双方同意不拍卖属但书例外，继承root-790。 |
| 32 | `civil-procedure-law-2023-a258-p0-root-792` | 258 | corrected | high | permission / 人民法院 / 委托有关单位变卖或者自行变卖 / execution | 第258条变卖权限主体、动作正确；条件删除末尾“人民法院”主体残留，保留两种替代触发情形，继承root-791的拍卖义务语境。 |
| 33 | `civil-procedure-law-2023-a258-p0-root-793` | 258 | corrected | medium | procedure / 人民法院 / 将国家禁止自由买卖的物品交有关单位按照国家规定的价格收购 / execution | 第258条末句不是“国家”不得自由买卖的禁止规范，而是法院对禁止自由买卖物品的强制处置程序；原条件错误承袭变卖条件。主体人民法院为程序上补足，故置信度medium。 |
| 34 | `civil-procedure-law-2023-a259-p0-root-794` | 259 | corrected | high | right / 人民法院 / 发出搜查令，对被执行人及其住所或者财产隐匿地进行搜查 / execution | 第259条搜查权主体、动作正确；条件末尾“人民法院”应删除。搜查属执行措施，stage=execution。 |
| 35 | `civil-procedure-law-2023-a259-p1-root-795` | 259 | corrected | high | procedure / 院长 / 签发搜查令 / decision | 第259条第二款“由院长签发搜查令”是搜查令的法定签发程序，主体是院长而非人民法院泛称；other及整句动作不成立，继承root-794。 |
| 36 | `civil-procedure-law-2023-a260-p0-root-796` | 260 | corrected | high | procedure / 执行员 / 传唤双方当事人当面交付，或者转交法律文书指定交付的财物或者票证，并由被交付人签收 / execution | 第260条首句是执行员交付程序，不是“法律”主体的other；去除条号整句复述，区分当面交付/转交与签收，stage由service改execution。 |
| 37 | `civil-procedure-law-2023-a260-p1-root-797` | 260 | corrected | high | duty / 有关单位 / 根据人民法院的协助执行通知书转交该项财物或者票证，并由被交付人签收 / execution | 第260条第二款义务主体是持有财物或票证的有关单位，不是法律；条件正确，动作补足转交对象，stage归execution并继承root-796。 |
| 38 | `civil-procedure-law-2023-a260-p2-root-798` | 260 | corrected | high | procedure / 人民法院 / 通知持有该项财物或者票证的有关公民交出 / execution | 第260条第三款“人民法院通知其交出”的行为主体是人民法院，不是公民；other整句动作改为通知程序，条件只保留公民持有财物或票证。 |
| 39 | `civil-procedure-law-2023-a260-p2-root-799` | 260 | corrected | high | procedure / 人民法院 / 对拒不交出的有关公民强制执行 / execution | 第260条“拒不交出的，强制执行”是法院执行程序，不是公民的other行为；补足通知后仍拒交的条件，继承root-798。 |
| 40 | `civil-procedure-law-2023-a261-p0-root-800` | 261 | corrected | medium | procedure / 人民法院 / 责令被执行人在指定期间履行强制迁出房屋或者强制退出土地的义务 / execution | 第261条首句是强制迁出房屋/退出土地程序，不是含条号的other；法院责令履行与院长签发公告分列动作和consequence，避免把院长签名误作全部程序主体。法院主体属程序补足，置信度medium。 |
| 41 | `civil-procedure-law-2023-a261-p0-root-801` | 261 | corrected | high | procedure / 执行员 / 强制执行 / execution | 第261条“由执行员强制执行”主体明示为执行员，原未标明错误；other改为程序规范，条件补足逾期不履行义务，继承root-800。 |
| 42 | `civil-procedure-law-2023-a261-p1-root-802` | 261 | corrected | high | duty / 人民法院 / 通知被执行人或者他的成年家属到场 / service | 第261条第二款通知义务主体是人民法院，不是公民；条件正确，stage=service，继承root-801的强制执行语境。 |
| 43 | `civil-procedure-law-2023-a261-p1-root-803` | 261 | corrected | high | duty / 人民法院 / 通知其法定代表人或者主要负责人到场 / service | 第261条第二分句通知主体是人民法院，不是组织；补足“强制执行时”的共同语境并继承root-802。 |
| 44 | `civil-procedure-law-2023-a261-p1-root-804` | 261 | corrected | high | effect / 人民法院 / 继续强制执行 / execution | 第261条“拒不到场的不影响执行”是法律效果，不是组织other；主体纠为法院，动作与效果分离，继承两类到场通知义务。 |
| 45 | `civil-procedure-law-2023-a261-p1-root-805` | 261 | corrected | high | duty / 被执行人的工作单位或者房屋、土地所在地的基层组织 / 派人参加 / execution | 第261条义务主体应具体为工作单位或房屋、土地所在地基层组织，原“组织”过泛；条件补足强制执行语境，动作正确。 |
| 46 | `civil-procedure-law-2023-a261-p1-root-806` | 261 | corrected | high | duty / 执行员 / 将强制执行情况记入笔录，由在场人签名或者盖章 / execution | 第261条笔录义务主体是执行员，不是组织；原条件错误承袭“被执行人是公民的，其工作单位或者房屋、土地所在地的基层组织”，应恢复为强制执行时。 |
| 47 | `civil-procedure-law-2023-a261-p2-root-807` | 261 | corrected | high | procedure / 人民法院 / 派人将强制迁出房屋被搬出的财物运至指定处所，交给被执行人 / execution | 第261条第三款是法院搬运并交付财物的程序，不是other整句；条件与动作分离，stage=execution，继承root-800的强制迁出语境。 |
| 48 | `civil-procedure-law-2023-a261-p2-root-808` | 261 | corrected | high | permission / 人民法院 / 将强制迁出房屋被搬出的财物交给其成年家属 / execution | 第261条“也可以交给他的成年家属”的权限主体是法院，不是公民；条件删除“也”，动作补足被搬出财物，继承root-807。 |
| 49 | `civil-procedure-law-2023-a261-p2-root-809` | 261 | corrected | high | effect / 被执行人 / 因拒绝接收被搬出的财物而造成损失 / execution | 第261条末句是拒绝接收损失的归属效果，不是公民other；触发事实与责任后果分离，继承root-807/808的交付语境。 |
| 50 | `civil-procedure-law-2023-a262-p0-root-810` | 262 | corrected | high | permission / 人民法院 / 向有关单位发出协助执行通知书 / execution | 第262条法院发通知权限正确；原动作尾部“有关单位”是另一主体，条件末尾“人民法院”为残留。证照转移协助属execution而非service。 |
| 51 | `civil-procedure-law-2023-a262-p0-root-811` | 262 | corrected | high | duty / 有关单位 / 办理有关财产权证照转移手续 / execution | 第262条“有关单位必须办理”的义务主体是有关单位，不是人民法院；动作补足证照转移，条件补协助执行通知书前提，继承root-810。 |
| 52 | `civil-procedure-law-2023-a263-p0-root-812` | 263 | corrected | high | permission / 人民法院 / 强制执行，或者委托有关单位或者其他人完成法律文书指定的行为 / execution | 第263条权限主体正确；原动作把“费用由被执行人承担”混入action_key，条件末尾“人民法院”为残留。费用属consequence，stage由decision改execution。 |
| 53 | `civil-procedure-law-2023-a264-p0-root-813` | 264 | corrected | high | duty / 被执行人 / 加倍支付迟延履行期间的债务利息 / execution | 第264条金钱给付迟延义务主体是被执行人，不是法律；条件正确，stage由decision改execution，迟延履行期间单列time_scope。 |
| 54 | `civil-procedure-law-2023-a264-p0-root-814` | 264 | corrected | high | duty / 被执行人 / 支付迟延履行金 / execution | 第264条其他义务迟延金主体是被执行人，不是法律；条件正确，stage由decision改execution，并保留迟延履行期间。 |
| 55 | `civil-procedure-law-2023-a265-p0-root-815` | 265 | corrected | high | duty / 被执行人 / 继续履行义务 / execution | 第265条“应当继续履行义务”的主体是被执行人，不是人民法院；条件正确，stage=execution，并引用第253—255条主措施实例作为语境继承。 |
| 56 | `civil-procedure-law-2023-a265-p0-root-816` | 265 | corrected | high | permission / 债权人 / 随时请求人民法院执行 / execution | 第265条请求执行权限主体是债权人，不是人民法院；条件正确，time_scope补“随时”，继承root-815的继续履行语境。 |
| 57 | `civil-procedure-law-2023-a266-p0-root-817` | 266 | corrected | high | permission / 人民法院 / 对其采取或者通知有关单位协助采取限制出境，在征信系统记录、通过媒体公布不履行义务信息以及法律规定的其他措施 / execution | 第266条权限主体正确；条件末尾“人民法院”应删除。限制出境、征信记录、媒体公布等属执行措施，stage由service改execution。 |
| 58 | `civil-procedure-law-2023-a267-p0-root-818` | 267 | corrected | high | duty / 人民法院 / 裁定中止执行 / decision | 第267条主干是法院应当裁定中止执行的义务；原条件仅“有下列情形之一”过泛。本行扩展引文并吸收第（一）至（五）项，五项成员819—823不再独立成例；各项为或选关系，条件文本保留“有下列情形之一”。 |
| 59 | `civil-procedure-law-2023-a267-p1-一-819` | 267 | rejected | high | 并入 `civil-procedure-law-2023-a267-p0-root-818` | 第267条第（一）项“申请人表示可以延期执行”只是中止执行触发情形，不是独立规范；并入root-818的完整中止执行义务。 |
| 60 | `civil-procedure-law-2023-a267-p2-二-820` | 267 | rejected | high | 并入 `civil-procedure-law-2023-a267-p0-root-818` | 第267条第（二）项案外人异议只是中止执行触发情形，不是独立规范；并入root-818的完整中止执行义务。 |
| 61 | `civil-procedure-law-2023-a267-p3-三-821` | 267 | rejected | high | 并入 `civil-procedure-law-2023-a267-p0-root-818` | 第267条第（三）项公民死亡等待继承人只是中止执行触发情形，不是独立规范；并入root-818的完整中止执行义务。 |
| 62 | `civil-procedure-law-2023-a267-p4-四-822` | 267 | rejected | high | 并入 `civil-procedure-law-2023-a267-p0-root-818` | 第267条第（四）项组织终止未确定承受人只是中止执行触发情形，不是独立规范；并入root-818的完整中止执行义务。 |
| 63 | `civil-procedure-law-2023-a267-p5-五-823` | 267 | rejected | high | 并入 `civil-procedure-law-2023-a267-p0-root-818` | 第267条第（五）项“人民法院认为应当中止执行的其他情形”是兜底触发情形，不是独立的“中止执行的其他情形”动作；并入root-818。 |
| 64 | `civil-procedure-law-2023-a267-p6-root-824` | 267 | corrected | high | duty / 人民法院 / 恢复执行 / execution | 第267条末句“恢复执行”是法院在中止情形消失后的义务，不是other整句；条件与动作分离，继承root-818的中止执行规范。 |
| 65 | `civil-procedure-law-2023-a268-p0-root-825` | 268 | corrected | high | duty / 人民法院 / 裁定终结执行 / decision | 第268条主干是法院裁定终结执行的义务，原other及含条号动作错误。本行扩展引文并吸收第（一）至（六）项，826—831不再独立成例；各项为或选关系，条件文本保留“有下列情形之一”。 |
| 66 | `civil-procedure-law-2023-a268-p1-一-826` | 268 | rejected | high | 并入 `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（一）项申请人撤销申请只是终结执行触发情形，不是独立规范；并入root-825。 |
| 67 | `civil-procedure-law-2023-a268-p2-二-827` | 268 | rejected | high | 并入 `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（二）项法律文书被撤销只是终结执行触发情形，不是法律主体的独立规范；并入root-825。 |
| 68 | `civil-procedure-law-2023-a268-p3-三-828` | 268 | rejected | high | 并入 `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（三）项公民死亡且无遗产、无义务承担人只是终结执行触发情形；并入root-825。 |
| 69 | `civil-procedure-law-2023-a268-p4-四-829` | 268 | rejected | high | 并入 `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（四）项权利人死亡只是终结执行触发情形，不是权利人独立动作；并入root-825。 |
| 70 | `civil-procedure-law-2023-a268-p5-五-830` | 268 | rejected | high | 并入 `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（五）项生活困难、无收入、丧失劳动能力只是终结执行触发情形；并入root-825。 |
| 71 | `civil-procedure-law-2023-a268-p6-六-831` | 268 | rejected | high | 并入 `civil-procedure-law-2023-a268-p0-root-825` | 第268条第（六）项是法院认定其他终结情形的兜底条件，不是独立的“终结执行的其他情形”动作；并入root-825。 |
| 72 | `civil-procedure-law-2023-a269-p0-root-832` | 269 | corrected | high | effect / 未标明 / 中止和终结执行的裁定送达当事人 / decision | 第269条是裁定送达后立即生效的法律效果，不是当事人程序动作；动作与效果分离，主体未标明，time_scope保留“送达后立即”。 |
| 73 | `civil-procedure-law-2023-a270-p0-root-833` | 270 | corrected | high | procedure / 未标明 / 适用本编规定 / general | 第270条是涉外民事诉讼的编内适用规则，不是含条号的程序动作；条件只保留地域和涉外诉讼，stage由review改general。 |
| 74 | `civil-procedure-law-2023-a270-p0-root-834` | 270 | corrected | high | procedure / 未标明 / 适用本法其他有关规定 / general | 第270条后句是编内无规定时的补充适用规则；条件与动作分离，stage=general，继承root-833。 |
| 75 | `civil-procedure-law-2023-a271-p0-root-835` | 271 | corrected | high | procedure / 未标明 / 适用该国际条约的规定 / general | 第271条是国际条约优先适用规则；原priority=exception错误，主规则不是例外。动作删除条号及但书，条件与完整保留条款例外分离。 |
| 76 | `civil-procedure-law-2023-a272-p0-root-836` | 272 | corrected | medium | duty / 人民法院 / 依照中华人民共和国有关法律和中华人民共和国缔结或者参加的国际条约的规定办理 / review | 第272条“应当依照……办理”的程序主体是受理法院，不是外交特权对象“组织”；条件正确。法院主体属条文省略补足，置信度medium。 |
| 77 | `civil-procedure-law-2023-a273-p0-root-837` | 273 | corrected | high | duty / 人民法院 / 使用中华人民共和国通用的语言、文字 / review | 第273条主体、义务正确；原conditions为空，漏“审理涉外民事案件”的适用范围，stage由general改review。 |
| 78 | `civil-procedure-law-2023-a273-p0-root-838` | 273 | corrected | medium | permission / 人民法院 / 提供翻译 / review | 第273条“可以提供”的权限主体是法院，不是提出要求的当事人；费用承担是consequence。法院为省略主体，置信度medium，继承root-837的涉外语境。 |
| 79 | `civil-procedure-law-2023-a274-p0-root-839` | 274 | corrected | high | duty / 外国人、无国籍人、外国企业和组织 / 委托中华人民共和国的律师 / review | 第274条“必须委托”的义务主体是外国人、无国籍人、外国企业和组织，不是人民法院；条件正确，动作和review阶段保留。 |
| 80 | `civil-procedure-law-2023-a275-p0-root-840` | 275 | corrected | high | duty / 外国人、无国籍人、外国企业和组织 / 使授权委托书经所在国公证机关证明，并经中华人民共和国驻该国使领馆认证，或者履行中华人民共和国与该所在国订立的有关条约中规定的证明手续 / review | 第275条是境外寄交授权委托书的证明、认证或条约手续义务，主体为外国当事人，不是组织泛称；stage由execution改review，效力后果入consequence。 |
| 81 | `civil-procedure-law-2023-a276-p0-root-841` | 276 | corrected | medium | permission / 合同签订地、合同履行地、诉讼标的物所在地、可供扣押财产所在地、侵权行为地、代表机构住所地人民法院 / 管辖 / pre_decision | 第276条是列举法院的管辖配置，不是执行阶段；actor_role=机构过泛，须列出六类法院。以permission表示“可以管辖”的授权，非法院实体处置，置信度medium。 |
| 82 | `civil-procedure-law-2023-a276-p1-root-842` | 276 | corrected | high | permission / 人民法院 / 管辖 / pre_decision | 第276条第二款是其他适当联系下的管辖规则，actor_role=机构过泛；条件正确，stage由execution改pre_decision，继承root-841。 |
| 83 | `civil-procedure-law-2023-a277-p0-root-843` | 277 | corrected | high | permission / 人民法院 / 管辖 / pre_decision | 第277条是协议管辖规则，主体、动作、条件正确；stage由general改pre_decision。 |
| 84 | `civil-procedure-law-2023-a278-p0-root-844` | 278 | corrected | high | effect / 当事人 / 应诉答辩或者提出反诉 / pre_decision | 第278条是应诉答辩或反诉产生管辖权的法律拟制；动作主体仍是当事人，原actor_role=当事人并无不当，但other、含条号整句动作及general阶段错误。条件保留未提出管辖异议，动作与“视为人民法院有管辖权”效果分离，stage归pre_decision。 |
| 85 | `civil-procedure-law-2023-a279-p0-root-845` | 279 | corrected | medium | procedure / 人民法院 / 对下列民事案件行使专属管辖 / pre_decision | 第279条是专属管辖的强制性程序配置，不是含条号的other；本行扩展引文并吸收三项案件范围，846—848并入；三类案件为专属管辖范围成员，条件文本保留清单关系。以procedure表示管辖配置，置信度medium。 |
| 86 | `civil-procedure-law-2023-a279-p1-一-846` | 279 | rejected | high | 并入 `civil-procedure-law-2023-a279-p0-root-845` | 第279条第（一）项只是专属管辖的案件范围，不是法人独立行为规范；并入root-845。 |
| 87 | `civil-procedure-law-2023-a279-p2-二-847` | 279 | rejected | high | 并入 `civil-procedure-law-2023-a279-p0-root-845` | 第279条第（二）项只是专属管辖的案件范围，不是法人独立行为规范；并入root-845。 |
| 88 | `civil-procedure-law-2023-a279-p3-三-848` | 279 | rejected | high | 并入 `civil-procedure-law-2023-a279-p0-root-845` | 第279条第（三）项只是专属管辖的案件范围，不是企业独立行为规范；并入root-845。 |
| 89 | `civil-procedure-law-2023-a280-p0-root-849` | 280 | corrected | high | permission / 人民法院 / 受理 / pre_decision | 第280条“可以受理”的权限主体是人民法院，不是当事人；动作补为受理，条件保留平行诉讼与本院管辖权，stage归pre_decision。 |
| 90 | `civil-procedure-law-2023-a280-p0-root-850` | 280 | corrected | high | permission / 人民法院 / 裁定不予受理 / pre_decision | 第280条法院不予受理权限正确；原条件末尾“人民法院”为残留，三项法定条件应分别保留，stage归pre_decision。 |
| 91 | `civil-procedure-law-2023-a280-p0-root-851` | 280 | corrected | high | duty / 人民法院 / 裁定驳回起诉 / decision | 第280条“已经受理的，裁定驳回起诉”是法院在已受理情况下的法定后果，不是other整句；条件补足前句三项限制并继承root-850。 |
| 92 | `civil-procedure-law-2023-a281-p0-root-852` | 281 | corrected | high | permission / 人民法院 / 裁定中止诉讼 / decision | 第281条主干是法院中止诉讼权限，原priority=exception错误，动作混入但书，条件仅“有下列情形之一”错误。本行扩展引文并吸收两项例外，853—854并入；两项例外为或选关系，例外文本保留“有下列情形之一”；主规则priority留空。 |
| 93 | `civil-procedure-law-2023-a281-p1-一-853` | 281 | rejected | high | 并入 `civil-procedure-law-2023-a281-p0-root-852` | 第281条第（一）项是中止诉讼权限的例外情形，不是当事人独立规范；并入root-852的exceptions。 |
| 94 | `civil-procedure-law-2023-a281-p2-二-854` | 281 | rejected | high | 并入 `civil-procedure-law-2023-a281-p0-root-852` | 第281条第（二）项是中止诉讼权限的例外情形，不是法院独立规范；并入root-852的exceptions。 |
| 95 | `civil-procedure-law-2023-a281-p3-root-855` | 281 | corrected | high | duty / 人民法院 / 恢复诉讼 / review | 第281条恢复诉讼义务主体、动作正确；原条件末尾“人民法院”为残留，须保留外国法院行为或期限条件与书面申请，并继承root-852。 |
| 96 | `civil-procedure-law-2023-a281-p4-root-856` | 281 | corrected | high | duty / 人民法院 / 裁定不予受理 / decision | 第281条后段是法院对重复起诉已获承认部分的法定处理，不是“法律”主体的other；动作与条件分离，stage=decision。 |
| 97 | `civil-procedure-law-2023-a281-p4-root-857` | 281 | corrected | high | duty / 人民法院 / 裁定驳回起诉 / decision | 第281条“已经受理的，裁定驳回起诉”是root-856已受理后的法律后果，不是法律主体other；补足条件并继承root-856。 |
| 98 | `civil-procedure-law-2023-a282-p0-root-858` | 282 | corrected | medium | permission / 人民法院 / 裁定驳回起诉，并告知原告向更为方便的外国法院提起诉讼 / pre_decision | 第282条主干是法院不便管辖驳回权限，原条件仅“下列”严重不完整。本行扩展引文并吸收全部五项同时条件，859—860并入；驳回并告知为复合程序动作，置信度medium。 |
| 99 | `civil-procedure-law-2023-a282-p1-一-859` | 282 | rejected | high | 并入 `civil-procedure-law-2023-a282-p0-root-858` | 第282条第（一）项只是驳回起诉权限的同时条件之一，不是法院独立规范；并入root-858。 |
| 100 | `civil-procedure-law-2023-a282-p2-二-860` | 282 | rejected | high | 并入 `civil-procedure-law-2023-a282-p0-root-858` | 第282条第（二）项只是驳回起诉权限的同时条件之一，不是当事人独立规范；并入root-858。 |
