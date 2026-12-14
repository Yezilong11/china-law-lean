# norm-c171 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c171.jsonl](<reviews/round2/norm-review/slices-compact/norm-c171.jsonl>) 全部 **100** 个实例，编号尾号133—232，覆盖《中华人民共和国保险法》第41—73条。
- 原文依据：[external-audit-2c909fdd678bf17901678bf7c4060811.json](<data/normalized/external-audit-2c909fdd678bf17901678bf7c4060811.json>) 第41—73条（L533—945）。100/100原引文均为对应条文连续原文，且与 inventory span、quote_sha256 一致；本轮 `corrected_quote` 均为 null。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、文档数107、规范总数 **26,878**；本文件库存规范539条。100/100 `norm_id` 唯一匹配，compact 的 template、span、applicability、inherited_from、table 与 inventory 一致。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项 major 分别针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象不得替代主体、动作不得为条号/连接词残片、触发条件不得丢失、权限不得误作义务、例外不得自指、枚举项直接继承主干”的口径。skipped-fragments 的15个文档不含本保险法文件，本片100条均为 `region=main`、`table={}`。
- 官方法源：国家法律法规数据库 [《中华人民共和国保险法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf7c4060811>)，URL 取自 normalized 元数据。
- 本片核心问题：将触发行为人/规范对象误作责任主体；条号、项号和整句自指污染动作；条件跨句污染或“下列”占位；但书例外、期间起算点和列表主干继承遗漏；“国务院/公司/组织/法律”等泛称或截断主体。

## 二、裁决与字段统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 17 |
| corrected | 83 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

置信度：high **100**、medium **0**、low **0**。83条 corrected 均给出完整 corrected_template/applicability；17条 confirmed_correct 保持原实例；无 rejected、无 needs_legal_review。

修正后模态分布：definition=2、duty=49、effect=6、liability=6、permission=5、procedure=4、prohibition=7、right=4。

修正后阶段分布：decision=8、execution=24、general=6、pre_decision=21、review=1、service=23。

| 字段 | 修正实例数 | 主要问题 |
|---|---:|---|
| modality | 37 | other/procedure/liability 等未精确表达义务、禁止、权利、权限、效果、定义或计算规则 |
| actor_role | 52 | 触发行为人、规范对象或泛称替代责任/义务主体；复合机关被截断 |
| action_key | 59 | 条号/项号污染、整句自指、连接词残尾或动作对象缺失 |
| stage | 52 | 一般/服务阶段与事故后履行、争议审查、设立决策混用 |
| conditions | 83 | 整句自指、主体尾巴、跨句污染、“下列”占位或要件截断 |
| exceptions | 10 | 除书/但书未进入例外，或仅保留“除外”占位 |
| time_scope | 15 | 漏“以上/内”、起算点或把通知期限误作解约窗口 |
| inherited_from | 39 | 前款回指、列表主干或同段决定语境缺失 |
| priority | 8 | 例外关系未标识 |
| consequence | 15 | 遗产归属、无效、追偿限制或权限边界未单列 |
| quote | 0 | 100/100逐字准确，保留原span |
| table | 0 | 本片无表格，均保持 {} |

## 三、关键法律裁决

1. **第41—47条受益人与死亡给付**：第41条两项通知/同意义务原抽取正确；第42条主干及三项情形均以保险人为给付义务主体，“保险金作为遗产”为consequence，三项直接继承root-135；同事件死亡推定用effect。第43—45条免责主体是保险人，投保人/被保险人是触发行为人；第43、45条现金价值返还分别继承root-140/145，第44条无民事行为能力人但书进入例外。
2. **第46—58条事故、转让与合同解除**：第46条保留被保险人/受益人向第三者请求赔偿的right，并以consequence保全保险人给付后不享有追偿权；第48条无保险利益禁止请求赔偿确认正确。第49—52条转让通知、危险增加、加费/解约权限与免责条件分别建模，货物运输合同和另有约定合同进入例外。第53条两项减费退款分支直接继承root-164；第54—55条区分手续费、退款和赔偿计算标准；第56条重复保险定义、限额和比例分摊分别处理；第57条施救费用承担与保险金额上限分离；第58条投保人三十日解约窗口与保险人提前十五日通知义务不混用。
3. **第59—66条代位求偿与责任保险**：第59条全部/部分权利归属用effect；第60条代位求偿是保险人的right，被保险人未获赔部分请求权另列；第61条赔付前放弃请求权导致免责、赔付后未经同意放弃行为无效、故意/重大过失妨碍代位的扣减返还分别处理；第62条家庭成员故意造成事故为例外。第64—66条查勘定损费用、仲裁诉讼费用由保险人承担，第65条第三者直接请求权主体修正为“第三者”，合同另有约定例外保留。
4. **第67—73条设立监管**：设立申请人与国务院保险监督管理机构严格区分；第68条七项条件、第70条六项材料均作为依赖主干的duty分支，直接继承root-206/218，不在枚举项之间串联。第69条注册资本最低限额、调整权限和不得低于二亿元禁止分开；第71条六个月、第72条一年、第73条六十日期限保留完整起算点，批准/不批准的后续义务归入decision阶段。

## 四、拆分、合并与拒绝决定

- **拒绝0条**：100个实例均有独立规范价值或可作为主干的条件/材料分支；没有纯重复残片、结构噪声或不可规范片段。
- **同quote不同规范不合并**：第52条root-160/161（通知义务/加费解约权限）、第54条root-167/168（手续费/退款）、第58条root-184/185（解约权限/提前通知义务）、第69条root-215/216（调整权限/下限禁止）均保持分列。
- **列表项保留并直接继承主干**：第42条三项→root-135；第53条两项→root-164；第68条七项→root-206；第70条六项→root-218；第73条批准/不批准后续→root-230。未将列表成员拒绝或串联继承。
- **单实例内保留的复合规则**：root-135（遗产归属＋给付义务）、root-147（第三者赔偿请求权＋保险人无追偿权）、root-157（检查＋书面建议）、root-225（审查＋决定＋书面通知）受每行一个corrected_template限制，已在action/consequence中保全全部内容，建议工程侧后续拆分子动作。
- **quote不窄化**：同一 source span 支持多个分句实例时保留完整原文引文，通过动作键、条件、consequence和inherited_from恢复语义，不用改写文本替换quote。

## 五、版本、表格与适用限制

- 本片对应 normalized 的2015年版本。第42条原文引用《中华人民共和国继承法》，第67—73条使用“国务院保险监督管理机构”；本轮按所复核版本逐字保留，不用《民法典》或现行机构名改写历史引文。现行法上的继受与机构职权变化不属于本切片抽取复核范围。
- 100条均为 `region=main`、`table={}`，不存在附件/表格碎片恢复问题。
- `inherited_from` 表示规范主干/语境来源；子实例的modality、actor、action、conditions、time_scope以本行修正字段为准，不应把父节点的程序期限自动合入子节点。
- 本轮无 needs_legal_review：100条均可依所复核版本文本确定规范含义。
- 未修改 inventory、黄金集、源码、normalized 或 Lean 文件；仅新增本报告与同名 JSONL。

## 六、逐条覆盖索引

完整 corrected_template、corrected_applicability、继承与证据见 [norm-c171.jsonl](<reviews/round2/norm-review/results/norm-c171.jsonl>)。下表覆盖全部100条，顺序与输入一致。

| # | norm_id | 条 | verdict | modality | actor_role | action_key | confidence | 核心理由 |
|---:|---|---:|---|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf7c4060811-a41-p0-root-133` | 41 | confirmed_correct | duty | 保险人 | 在保险单或者其他保险凭证上批注或者附贴批单 | high | 保险人收到变更受益人书面通知后的批注/附贴批单义务，主体、动作、触发条件及service阶段均准确。 |
| 2 | `external-audit-2c909fdd678bf17901678bf7c4060811-a41-p1-root-134` | 41 | confirmed_correct | duty | 投保人 | 经被保险人同意 | high | 投保人变更受益人须经被保险人同意，duty、主体、动作及“变更受益人时”条件均准确。 |
| 3 | `external-audit-2c909fdd678bf17901678bf7c4060811-a42-p0-root-135` | 42 | corrected | duty | 保险人 | 依照《中华人民共和国继承法》的规定履行给付保险金的义务 | high | 原procedure/被保险人把遗产归属对象当作行为主体，动作整句自指；应改为保险人的给付义务，并将“保险金作为遗产”单列为法律后果。 |
| 4 | `external-audit-2c909fdd678bf17901678bf7c4060811-a42-p1-一-136` | 42 | corrected | duty | 保险人 | 依照《中华人民共和国继承法》的规定履行给付保险金的义务 | high | 第（一）项是第42条遗产给付的条件分支，不是受益人义务；补保险人主体、去项号并直接继承root-135。 |
| 5 | `external-audit-2c909fdd678bf17901678bf7c4060811-a42-p2-二-137` | 42 | corrected | duty | 保险人 | 依照《中华人民共和国继承法》的规定履行给付保险金的义务 | high | 第（二）项包含受益人先于被保险人死亡和无其他受益人两项并列要件，均触发保险人的遗产给付义务；原other/受益人错误。 |
| 6 | `external-audit-2c909fdd678bf17901678bf7c4060811-a42-p3-三-138` | 42 | corrected | duty | 保险人 | 依照《中华人民共和国继承法》的规定履行给付保险金的义务 | high | 第（三）项是遗产给付的条件分支，丧失/放弃受益权与无其他受益人均须保留，并继承root-135。 |
| 7 | `external-audit-2c909fdd678bf17901678bf7c4060811-a42-p4-root-139` | 42 | corrected | effect | 受益人 | 推定受益人死亡在先 | high | 这是死亡顺序推定规则，以effect表达；删除整句自指动作和自指条件，不列为独立义务。 |
| 8 | `external-audit-2c909fdd678bf17901678bf7c4060811-a43-p0-root-140` | 43 | corrected | liability | 保险人 | 不承担给付保险金的责任 | high | 责任承担主体是保险人，投保人是触发条件中的行为主体；原other/投保人及全句动作不准确。 |
| 9 | `external-audit-2c909fdd678bf17901678bf7c4060811-a43-p0-root-141` | 43 | corrected | duty | 保险人 | 按照合同约定向其他权利人退还保险单的现金价值 | high | 原字段基本正确，但条件混入保险人尾巴，且“二年以上”被窄化为“二年”；补齐期间、清理条件并继承root-140的免责语境。 |
| 10 | `external-audit-2c909fdd678bf17901678bf7c4060811-a43-p1-root-142` | 43 | corrected | effect | 受益人 | 丧失受益权 | high | 本条是受益权丧失的法律效果，不是受益人义务；以effect表达并分解触发行为。 |
| 11 | `external-audit-2c909fdd678bf17901678bf7c4060811-a44-p0-root-143` | 44 | corrected | liability | 保险人 | 不承担给付保险金的责任 | high | 原other/被保险人错误；应识别保险人的免责责任，完整保留合同类型、二年起算期间和自杀，并将无民事行为能力人但书列入例外。 |
| 12 | `external-audit-2c909fdd678bf17901678bf7c4060811-a44-p1-root-144` | 44 | corrected | duty | 保险人 | 按照合同约定退还保险单的现金价值 | high | 义务本身准确，但“前款”明确回指root-143，需补继承关系以恢复免责语境。 |
| 13 | `external-audit-2c909fdd678bf17901678bf7c4060811-a45-p0-root-145` | 45 | corrected | liability | 保险人 | 不承担给付保险金的责任 | high | 责任主体是保险人，犯罪行为/抗拒措施及伤残死亡结果是触发条件；原other/被保险人、动作整句自指。 |
| 14 | `external-audit-2c909fdd678bf17901678bf7c4060811-a45-p0-root-146` | 45 | corrected | duty | 保险人 | 按照合同约定退还保险单的现金价值 | high | 清理条件中的保险人尾巴，明确“二年以上”，并将保费返还归入事故后执行阶段，同时继承root-145的免责语境。 |
| 15 | `external-audit-2c909fdd678bf17901678bf7c4060811-a46-p0-root-147` | 46 | corrected | right | 被保险人或者受益人 | 向第三者请求赔偿 | high | 原条件在“仍”处截断；本行保留第三人赔偿请求权，并以consequence保全保险金给付后不享有追偿权的对应法律效果。 |
| 16 | `external-audit-2c909fdd678bf17901678bf7c4060811-a47-p0-root-148` | 47 | corrected | duty | 保险人 | 按照合同约定退还保险单的现金价值 | high | 动作中混入期间，条件中混入保险人尾巴；将三十日起算点完整移入time_scope。 |
| 17 | `external-audit-2c909fdd678bf17901678bf7c4060811-a48-p0-root-149` | 48 | confirmed_correct | prohibition | 被保险人 | 向保险人请求赔偿保险金 | high | 无保险利益时不得请求赔偿保险金，prohibition、被保险人主体、动作及“保险事故发生时”条件均准确。 |
| 18 | `external-audit-2c909fdd678bf17901678bf7c4060811-a49-p0-root-150` | 49 | corrected | effect | 保险标的的受让人 | 承继被保险人的权利和义务 | high | 转让的法律后果由受让人承继权利义务，主体不是被保险人；以effect替代other并去条号。 |
| 19 | `external-audit-2c909fdd678bf17901678bf7c4060811-a49-p1-root-151` | 49 | corrected | duty | 被保险人或者受让人 | 及时通知保险人 | high | 原主体漏受让人，动作混入但书，例外仅存“除外”；应完整列出两类例外。 |
| 20 | `external-audit-2c909fdd678bf17901678bf7c4060811-a49-p2-root-152` | 49 | corrected | permission | 保险人 | 按照合同约定增加保险费或者解除合同 | high | 权限主体和动作基本正确；补“前款”通知义务继承，并将三十日行使窗口从条件中精确分离。 |
| 21 | `external-audit-2c909fdd678bf17901678bf7c4060811-a49-p2-root-153` | 49 | corrected | duty | 保险人 | 将已收取的保险费按照合同约定扣除自保险责任开始之日起至合同解除之日止应收的部分后退还投保人 | high | 退款义务准确，但解除语境来自root-152；补继承并将条件改为“依照前款解除合同”。 |
| 22 | `external-audit-2c909fdd678bf17901678bf7c4060811-a49-p3-root-154` | 49 | corrected | liability | 保险人 | 不承担赔偿保险金的责任 | high | 原liability实例把触发行为人当作责任主体，动作键被截断；责任主体应为保险人，并继承通知义务和危险增加权限两项语境。 |
| 23 | `external-audit-2c909fdd678bf17901678bf7c4060811-a50-p0-root-155` | 50 | confirmed_correct | prohibition | 当事人 | 解除合同 | high | 货物运输/航程合同保险责任开始后禁止解除，prohibition、合同当事人、动作及时间条件均准确。 |
| 24 | `external-audit-2c909fdd678bf17901678bf7c4060811-a51-p0-root-156` | 51 | confirmed_correct | duty | 被保险人 | 遵守国家有关消防、安全、生产操作、劳动保护等方面的规定维护保险标的的安全 | high | 被保险人遵守消防、安全、生产操作、劳动保护等规定并维护保险标的安全，duty及复合动作完整。 |
| 25 | `external-audit-2c909fdd678bf17901678bf7c4060811-a51-p1-root-157` | 51 | confirmed_correct | permission | 保险人 | 按照合同约定对保险标的的安全状况进行检查及时向投保人、被保险人提出消除不安全因素和隐患的书面建议 | high | 保险人按合同检查安全状况并及时提出书面建议，permission、动作和investigation阶段准确。 |
| 26 | `external-audit-2c909fdd678bf17901678bf7c4060811-a51-p2-root-158` | 51 | confirmed_correct | right | 保险人 | 要求增加保险费或者解除合同 | high | 投保人、被保险人未履行安全责任时保险人有权加费或解约，right、主体、动作和触发条件准确。 |
| 27 | `external-audit-2c909fdd678bf17901678bf7c4060811-a51-p3-root-159` | 51 | confirmed_correct | permission | 保险人 | 采取安全预防措施 | high | 保险人为维护标的安全并经被保险人同意可采取预防措施，permission及两项条件准确。 |
| 28 | `external-audit-2c909fdd678bf17901678bf7c4060811-a52-p0-root-160` | 52 | corrected | duty | 被保险人 | 按照合同约定及时通知保险人 | high | 原动作尾部混入下一分句“保险人”；本行只保留被保险人的通知义务及两项适用条件。 |
| 29 | `external-audit-2c909fdd678bf17901678bf7c4060811-a52-p0-root-161` | 52 | corrected | permission | 保险人 | 按照合同约定增加保险费或者解除合同 | high | 权限本身准确，但条件混入被保险人尾巴；清理条件并与root-160共享合同有效期/危险增加要件。 |
| 30 | `external-audit-2c909fdd678bf17901678bf7c4060811-a52-p0-root-162` | 52 | corrected | duty | 保险人 | 将已收取的保险费按照合同约定扣除自保险责任开始之日起至合同解除之日止应收的部分后退还投保人 | high | 退款动作准确；解除权来自root-161，需补继承并明确解除语境。 |
| 31 | `external-audit-2c909fdd678bf17901678bf7c4060811-a52-p1-root-163` | 52 | corrected | liability | 保险人 | 不承担赔偿保险金的责任 | high | 原动作键残断、条件整句自指且主体错为被保险人；改为保险人的免责责任并继承前款通知义务。 |
| 32 | `external-audit-2c909fdd678bf17901678bf7c4060811-a53-p0-root-164` | 53 | corrected | duty | 保险人 | 降低保险费，并按日计算退还相应的保险费 | high | 原“有下列情形之一”不可验证，且遗漏“除合同另有约定外”和按日计算；补列表指引、例外与期间。 |
| 33 | `external-audit-2c909fdd678bf17901678bf7c4060811-a53-p1-一-165` | 53 | corrected | duty | 保险人 | 降低保险费，并按日计算退还相应的保险费 | high | 第（一）项是减费/退款义务的条件分支；去项号、补保险人主体、直接继承root-164并继承其合同例外。 |
| 34 | `external-audit-2c909fdd678bf17901678bf7c4060811-a53-p2-二-166` | 53 | corrected | duty | 保险人 | 降低保险费，并按日计算退还相应的保险费 | high | 第（二）项是减费/退款义务的条件分支；原other/整句自指应改为duty并直接继承root-164。 |
| 35 | `external-audit-2c909fdd678bf17901678bf7c4060811-a54-p0-root-167` | 54 | corrected | duty | 投保人 | 按照合同约定向保险人支付手续费 | high | 原动作尾部混入“保险人”；本行只保留投保人支付手续费义务及责任开始前解约两项条件。 |
| 36 | `external-audit-2c909fdd678bf17901678bf7c4060811-a54-p0-root-168` | 54 | confirmed_correct | duty | 保险人 | 退还保险费 | high | 保险责任开始前投保人解约时保险人退还保险费，duty、主体、动作及条件准确。 |
| 37 | `external-audit-2c909fdd678bf17901678bf7c4060811-a54-p0-root-169` | 54 | corrected | duty | 保险人 | 将已收取的保险费按照合同约定扣除自保险责任开始之日起至合同解除之日止应收的部分后退还投保人 | high | 动作完整，但条件中保险人尾巴应清理，并分解责任开始后与投保人要求解约两项要件。 |
| 38 | `external-audit-2c909fdd678bf17901678bf7c4060811-a55-p0-root-170` | 55 | corrected | procedure | 保险人 | 以约定的保险价值为赔偿计算标准 | high | 本条是赔偿计算标准而非投保人责任；以procedure表达，保险人作为赔偿义务主体，去除“赔偿·”残断动作。 |
| 39 | `external-audit-2c909fdd678bf17901678bf7c4060811-a55-p1-root-171` | 55 | corrected | procedure | 保险人 | 以保险事故发生时保险标的的实际价值为赔偿计算标准 | high | 未约定保险价值时按事故时实际价值计算；原liability/投保人及截断动作不准确。 |
| 40 | `external-audit-2c909fdd678bf17901678bf7c4060811-a55-p2-root-172` | 55 | corrected | prohibition | 未标明 | 使保险金额超过保险价值 | high | 这是保险金额上限的客观禁止，原条件错抄上一款实际价值规则；删除污染条件，不臆定单一义务主体。 |
| 41 | `external-audit-2c909fdd678bf17901678bf7c4060811-a55-p2-root-173` | 55 | corrected | duty | 保险人 | 退还相应的保险费 | high | 原条件混入保险人尾巴和无效后果；将“超过部分无效”单列consequence，并继承root-172的超额禁止。 |
| 42 | `external-audit-2c909fdd678bf17901678bf7c4060811-a55-p3-root-174` | 55 | corrected | procedure | 保险人 | 按照保险金额与保险价值的比例承担赔偿保险金的责任 | high | 原procedure方向正确但动作整句自指、例外遗漏；清理动作并单列合同例外。 |
| 43 | `external-audit-2c909fdd678bf17901678bf7c4060811-a56-p0-root-175` | 56 | confirmed_correct | duty | 投保人 | 将重复保险的有关情况通知各保险人 | high | 重复保险投保人向各保险人通知有关情况，duty、主体、动作及service阶段准确。 |
| 44 | `external-audit-2c909fdd678bf17901678bf7c4060811-a56-p1-root-176` | 56 | corrected | prohibition | 各保险人 | 使赔偿保险金的总和超过保险价值 | high | 原动作仅“超过保险价值”缺少行为对象；补“赔偿保险金总和”并明确各保险人主体。 |
| 45 | `external-audit-2c909fdd678bf17901678bf7c4060811-a56-p1-root-177` | 56 | corrected | procedure | 各保险人 | 按照其保险金额与保险金额总和的比例承担赔偿保险金的责任 | high | 原动作包含例外前缀、条件整句自指；改为按比例分摊责任，继承root-176的重复保险语境并单列例外。 |
| 46 | `external-audit-2c909fdd678bf17901678bf7c4060811-a56-p2-root-178` | 56 | confirmed_correct | permission | 投保人 | 就保险金额总和超过保险价值的部分请求各保险人按比例返还保险费 | high | 重复保险投保人可就超额部分请求按比例返还保险费，permission及动作、条件准确。 |
| 47 | `external-audit-2c909fdd678bf17901678bf7c4060811-a56-p3-root-179` | 56 | corrected | definition | 未标明 | 重复保险是指投保人对同一保险标的、同一保险利益、同一保险事故分别与两个以上保险人订立保险合同，且保险金额总和超过保险价值的保险 | high | 定义主体应为“未标明”，投保人是定义内部行为主体；删除整句自指条件，改列两项定义要件。 |
| 48 | `external-audit-2c909fdd678bf17901678bf7c4060811-a57-p0-root-180` | 57 | confirmed_correct | duty | 被保险人 | 尽力采取必要的措施防止或者减少损失 | high | 保险事故发生时被保险人应尽力采取必要措施防止或减少损失，duty、动作及条件准确。 |
| 49 | `external-audit-2c909fdd678bf17901678bf7c4060811-a57-p1-root-181` | 57 | corrected | duty | 保险人 | 承担被保险人为防止或者减少保险标的的损失所支付的必要的、合理费用 | high | 费用承担主体是保险人，不是支付费用的被保险人；以duty表达并分解事故后和费用用途条件。 |
| 50 | `external-audit-2c909fdd678bf17901678bf7c4060811-a57-p1-root-182` | 57 | corrected | prohibition | 保险人 | 使所承担的费用数额超过保险金额 | high | 原liability动作截断且条件自指；本条实质是施救费用计算上限，以prohibition表达并将“另行计算”入consequence。 |
| 51 | `external-audit-2c909fdd678bf17901678bf7c4060811-a58-p0-root-183` | 58 | confirmed_correct | permission | 投保人 | 解除合同 | high | 部分损失后投保人可在保险人赔偿之日起三十日内解约，permission、动作、条件和期间准确。 |
| 52 | `external-audit-2c909fdd678bf17901678bf7c4060811-a58-p0-root-184` | 58 | corrected | permission | 保险人 | 解除合同 | high | 原动作残留“但”，条件错抄投保人三十日窗口；保险人解约以部分损失为条件，合同例外单列，十五日属于通知义务而非解约窗口。 |
| 53 | `external-audit-2c909fdd678bf17901678bf7c4060811-a58-p0-root-185` | 58 | corrected | duty | 保险人 | 提前十五日通知投保人 | high | 通知义务本身准确，但条件错抄投保人三十日窗口；改为保险人解约，继承root-184并保留提前十五日。 |
| 54 | `external-audit-2c909fdd678bf17901678bf7c4060811-a58-p1-root-186` | 58 | corrected | duty | 保险人 | 将保险标的未受损失部分的保险费按照合同约定扣除自保险责任开始之日起至合同解除之日止应收的部分后退还投保人 | high | 退款动作完整，条件仅需“合同解除”；清理保险人尾巴。 |
| 55 | `external-audit-2c909fdd678bf17901678bf7c4060811-a59-p0-root-187` | 59 | corrected | effect | 保险人 | 受损保险标的的全部权利归于保险人 | high | 本条是全部权利归属的法律效果，不是other；以effect表达并保留全额支付与保险金额等于保险价值两项要件。 |
| 56 | `external-audit-2c909fdd678bf17901678bf7c4060811-a59-p0-root-188` | 59 | corrected | effect | 保险人 | 按照保险金额与保险价值的比例取得受损保险标的的部分权利 | high | 本条是部分权利按比例归属的效果，不是程序；以effect表达并保留不足额保险条件。 |
| 57 | `external-audit-2c909fdd678bf17901678bf7c4060811-a60-p0-root-189` | 60 | corrected | right | 保险人 | 在赔偿金额范围内代位行使被保险人对第三者请求赔偿的权利 | high | 代位求偿是保险人的法定权利，不是liability；删除“赔偿·”残断动作并保留事故原因和赔付后起算点。 |
| 58 | `external-audit-2c909fdd678bf17901678bf7c4060811-a60-p1-root-190` | 60 | confirmed_correct | permission | 保险人 | 相应扣减被保险人从第三者已取得的赔偿金额 | high | 被保险人已从第三者获赔时保险人可相应扣减，permission、动作、前款回指条件及继承root-189均准确。 |
| 59 | `external-audit-2c909fdd678bf17901678bf7c4060811-a60-p2-root-191` | 60 | corrected | right | 被保险人 | 就未取得赔偿的部分向第三者请求赔偿 | high | 本条保障被保险人对未获赔部分的请求权，主体不是保险人；以right表达并继承代位求偿主干。 |
| 60 | `external-audit-2c909fdd678bf17901678bf7c4060811-a61-p0-root-192` | 61 | corrected | liability | 保险人 | 不承担赔偿保险金的责任 | high | 原动作键残断、条件整句自指；责任主体保险人正确，需分解事故后、赔付前和放弃请求权三项条件。 |
| 61 | `external-audit-2c909fdd678bf17901678bf7c4060811-a61-p1-root-193` | 61 | corrected | effect | 被保险人 | 未经保险人同意放弃对第三者请求赔偿的权利 | high | 本条是放弃行为无效的法律效果，不是保险人的赔偿责任；以effect表达并保留赔付后和未经同意两项要件。 |
| 62 | `external-audit-2c909fdd678bf17901678bf7c4060811-a61-p2-root-194` | 61 | confirmed_correct | permission | 保险人 | 扣减或者要求返还相应的保险金 | high | 被保险人故意或重大过失妨碍代位求偿时保险人可扣减或要求返还，permission、主体、动作及条件准确。 |
| 63 | `external-audit-2c909fdd678bf17901678bf7c4060811-a62-p0-root-195` | 62 | corrected | prohibition | 保险人 | 对被保险人的家庭成员或者其组成人员行使代位请求赔偿的权利 | high | 原条件混入但书且例外为空；禁止规范与故意造成事故的例外应分离，并继承第六十条第一款代位求偿主干。 |
| 64 | `external-audit-2c909fdd678bf17901678bf7c4060811-a63-p0-root-196` | 63 | confirmed_correct | duty | 被保险人 | 向保险人提供必要的文件和所知道的有关情况 | high | 保险人行使代位求偿权时被保险人应提供必要文件和已知情况，duty、动作及条件准确。 |
| 65 | `external-audit-2c909fdd678bf17901678bf7c4060811-a64-p0-root-197` | 64 | corrected | duty | 保险人 | 承担为查明和确定保险事故的性质、原因和保险标的的损失程度所支付的必要的、合理费用 | high | 费用承担主体是保险人；原other及整句动作不精确，应改为duty并保留查勘定损用途和必要合理限制。 |
| 66 | `external-audit-2c909fdd678bf17901678bf7c4060811-a65-p0-root-198` | 65 | confirmed_correct | permission | 保险人 | 依照法律的规定或者合同的约定直接向该第三者赔偿保险金 | high | 责任保险中保险人可依法或依约直接向第三者赔付，permission、主体、动作及条件准确。 |
| 67 | `external-audit-2c909fdd678bf17901678bf7c4060811-a65-p1-root-199` | 65 | corrected | duty | 保险人 | 直接向该第三者赔偿保险金 | high | 义务本身正确；清理条件中的保险人尾巴，并完整保留损害、责任确定和被保险人请求三项要件。 |
| 68 | `external-audit-2c909fdd678bf17901678bf7c4060811-a65-p1-root-200` | 65 | corrected | right | 第三者 | 就其应获赔偿部分直接向保险人请求赔偿保险金 | high | 原主体错为被保险人；直接请求权主体是第三者，并应继承root-199的责任保险语境。 |
| 69 | `external-audit-2c909fdd678bf17901678bf7c4060811-a65-p2-root-201` | 65 | corrected | prohibition | 保险人 | 向被保险人赔偿保险金 | high | 禁止规范及动作正确；清理条件中的保险人尾巴并完整保留未向第三者赔付这一触发条件。 |
| 70 | `external-audit-2c909fdd678bf17901678bf7c4060811-a65-p3-root-202` | 65 | corrected | definition | 未标明 | 责任保险是指以被保险人对第三者依法应负的赔偿责任为保险标的的保险 | high | 定义主体应为“未标明”，被保险人是定义内部角色；删除整句自指条件，改列保险标的一项定义要件。 |
| 71 | `external-audit-2c909fdd678bf17901678bf7c4060811-a66-p0-root-203` | 66 | corrected | duty | 保险人 | 承担被保险人支付的仲裁或者诉讼费用以及其他必要的、合理费用 | high | 费用承担主体是保险人，不是被保险人；以duty表达并补“除合同另有约定外”例外，review阶段准确。 |
| 72 | `external-audit-2c909fdd678bf17901678bf7c4060811-a67-p0-root-204` | 67 | corrected | duty | 设立保险公司的申请人 | 经国务院保险监督管理机构批准 | high | 原“公司”过泛且遗漏设立申请语境；义务主体为设立保险公司的申请人，阶段应为批准前决策。 |
| 73 | `external-audit-2c909fdd678bf17901678bf7c4060811-a67-p1-root-205` | 67 | corrected | duty | 国务院保险监督管理机构 | 考虑保险业的发展和公平竞争的需要 | high | 原主体“国务院”截断；应为国务院保险监督管理机构，阶段为设立申请审查决策。 |
| 74 | `external-audit-2c909fdd678bf17901678bf7c4060811-a68-p0-root-206` | 68 | corrected | duty | 设立保险公司的申请人 | 具备本法第六十八条规定的设立条件 | high | 原“公司”过泛、“下列”条件不可验证；改为设立申请人的条件义务并引用第六十八条。 |
| 75 | `external-audit-2c909fdd678bf17901678bf7c4060811-a68-p1-一-207` | 68 | corrected | duty | 设立保险公司的申请人 | 具备本法第六十八条规定的设立条件 | high | 第（一）项是设立条件分支，义务主体是申请人而非公司；去项号、直接继承root-206并保留三年记录与净资产门槛。 |
| 76 | `external-audit-2c909fdd678bf17901678bf7c4060811-a68-p2-二-208` | 68 | corrected | duty | 设立保险公司的申请人 | 具备本法第六十八条规定的设立条件 | high | 第（二）项为设立章程条件；补申请人主体、去项号并直接继承root-206。 |
| 77 | `external-audit-2c909fdd678bf17901678bf7c4060811-a68-p3-三-209` | 68 | corrected | duty | 设立保险公司的申请人 | 具备本法第六十八条规定的设立条件 | high | 第（三）项为注册资本条件；补申请人主体、去项号并直接继承root-206。 |
| 78 | `external-audit-2c909fdd678bf17901678bf7c4060811-a68-p4-四-210` | 68 | corrected | duty | 设立保险公司的申请人 | 具备本法第六十八条规定的设立条件 | high | 第（四）项是申请人应满足的人员条件，不是“人员”义务；补申请人主体并继承root-206。 |
| 79 | `external-audit-2c909fdd678bf17901678bf7c4060811-a68-p5-五-211` | 68 | corrected | duty | 设立保险公司的申请人 | 具备本法第六十八条规定的设立条件 | high | 第（五）项是申请人的组织机构/管理制度条件，不是组织义务；补主体并继承root-206。 |
| 80 | `external-audit-2c909fdd678bf17901678bf7c4060811-a68-p6-六-212` | 68 | corrected | duty | 设立保险公司的申请人 | 具备本法第六十八条规定的设立条件 | high | 第（六）项是申请人的场所设施条件，不是组织义务；补主体并继承root-206。 |
| 81 | `external-audit-2c909fdd678bf17901678bf7c4060811-a68-p7-七-213` | 68 | corrected | duty | 设立保险公司的申请人 | 具备本法第六十八条规定的设立条件 | high | 第（七）项是其他法定设立条件，主体不是“法律”；补申请人主体并继承root-206。 |
| 82 | `external-audit-2c909fdd678bf17901678bf7c4060811-a69-p0-root-214` | 69 | corrected | duty | 设立保险公司的申请人 | 注册资本不低于人民币二亿元 | high | 本条设定最低注册资本要求，不是other；以申请人的duty表达并去条号。 |
| 83 | `external-audit-2c909fdd678bf17901678bf7c4060811-a69-p1-root-215` | 69 | corrected | permission | 国务院保险监督管理机构 | 调整保险公司的注册资本最低限额 | high | 原主体“国务院”截断、动作残留“但”；补全监管机关，并将不得低于二亿元作为权限边界/后果，继承root-214。 |
| 84 | `external-audit-2c909fdd678bf17901678bf7c4060811-a69-p1-root-216` | 69 | corrected | prohibition | 国务院保险监督管理机构 | 将调整后的注册资本最低限额降至人民币二亿元以下 | high | 原主体“国务院”截断、动作不完整；明确禁止监管机关将最低限额调至二亿元以下，并继承root-214。 |
| 85 | `external-audit-2c909fdd678bf17901678bf7c4060811-a69-p2-root-217` | 69 | corrected | duty | 保险公司 | 以实缴货币资本缴纳注册资本 | high | 原“公司”过泛、动作仅“为实缴货币资本”；明确保险公司主体及缴纳实缴货币资本的义务。 |
| 86 | `external-audit-2c909fdd678bf17901678bf7c4060811-a70-p0-root-218` | 70 | corrected | duty | 设立保险公司的申请人 | 向国务院保险监督管理机构提出书面申请，并提交下列材料 | high | 原“公司”过泛、“下列”条件不可验证；补申请人主体和申请设立语境，材料范围由列表项继承。 |
| 87 | `external-audit-2c909fdd678bf17901678bf7c4060811-a70-p1-一-219` | 70 | corrected | duty | 设立保险公司的申请人 | 在设立申请书中载明拟设立的保险公司的名称、注册资本、业务范围等 | high | 第（一）项含申请材料义务和载明事项义务；补申请人主体、去“下列”并继承root-218。 |
| 88 | `external-audit-2c909fdd678bf17901678bf7c4060811-a70-p2-二-220` | 70 | corrected | duty | 设立保险公司的申请人 | 提交可行性研究报告 | high | 第（二）项是申请材料分支，不是other；补提交动作、申请人主体并继承root-218。 |
| 89 | `external-audit-2c909fdd678bf17901678bf7c4060811-a70-p3-三-221` | 70 | corrected | duty | 设立保险公司的申请人 | 提交筹建方案 | high | 第（三）项是申请材料分支；补提交动作、申请人主体并继承root-218。 |
| 90 | `external-audit-2c909fdd678bf17901678bf7c4060811-a70-p4-四-222` | 70 | corrected | duty | 设立保险公司的申请人 | 提交投资人的营业执照或者其他背景资料，以及经会计师事务所审计的上一年度财务会计报告 | high | 第（四）项是两组申请材料；补提交动作、申请人主体，保留上一年度财务报告期间并继承root-218。 |
| 91 | `external-audit-2c909fdd678bf17901678bf7c4060811-a70-p5-五-223` | 70 | corrected | duty | 设立保险公司的申请人 | 提交投资人认可的筹备组负责人和拟任董事长、经理名单及本人认可证明 | high | 第（五）项是名单及认可证明的材料义务；补提交动作、申请人主体并继承root-218。 |
| 92 | `external-audit-2c909fdd678bf17901678bf7c4060811-a70-p6-六-224` | 70 | corrected | duty | 设立保险公司的申请人 | 提交国务院保险监督管理机构规定的其他材料 | high | 第（六）项是其他申请材料义务，主体不是国务院；补提交动作、申请人主体并继承root-218。 |
| 93 | `external-audit-2c909fdd678bf17901678bf7c4060811-a71-p0-root-225` | 71 | corrected | duty | 国务院保险监督管理机构 | 对设立保险公司的申请进行审查，自受理之日起六个月内作出批准或者不批准筹建的决定，并书面通知申请人 | high | 原主体“国务院”截断；补全监管机关，明确受理条件并将六个月起算点完整保留。 |
| 94 | `external-audit-2c909fdd678bf17901678bf7c4060811-a71-p0-root-226` | 71 | corrected | duty | 国务院保险监督管理机构 | 书面说明理由 | high | 义务本身准确；将“国务院”补全为国务院保险监督管理机构，条件明确为不批准筹建，并继承root-225的筹建决定。 |
| 95 | `external-audit-2c909fdd678bf17901678bf7c4060811-a72-p0-root-227` | 72 | corrected | duty | 申请人 | 完成筹建工作 | high | 原主体未标明；按同条上下文补为申请人，并将一年起算点完整移入time_scope。 |
| 96 | `external-audit-2c909fdd678bf17901678bf7c4060811-a72-p0-root-228` | 72 | corrected | prohibition | 申请人 | 从事保险经营活动 | high | 原主体未标明；按同条上下文补为申请人，保留筹建期间条件和root-227继承。 |
| 97 | `external-audit-2c909fdd678bf17901678bf7c4060811-a73-p0-root-229` | 73 | corrected | permission | 申请人 | 向国务院保险监督管理机构提出开业申请 | high | 原主体未标明；补申请人主体，并将开业申请阶段明确为pre_decision。 |
| 98 | `external-audit-2c909fdd678bf17901678bf7c4060811-a73-p1-root-230` | 73 | corrected | duty | 国务院保险监督管理机构 | 自受理开业申请之日起六十日内作出批准或者不批准开业的决定 | high | 原主体“国务院”截断，条件错抄申请人的筹建完成条件；应改为监管机关受理开业申请，并保留六十日。 |
| 99 | `external-audit-2c909fdd678bf17901678bf7c4060811-a73-p1-root-231` | 73 | corrected | duty | 国务院保险监督管理机构 | 颁发经营保险业务许可证 | high | 原procedure/整句动作不够精确；批准后颁证是监管机关duty，并继承root-230的开业决定。 |
| 100 | `external-audit-2c909fdd678bf17901678bf7c4060811-a73-p1-root-232` | 73 | corrected | duty | 国务院保险监督管理机构 | 书面通知申请人并说明理由 | high | 原主体“国务院”截断、stage=service不精确；补全监管机关，归入开业决策阶段并继承root-230。 |

## 七、输出校验

- JSONL共100行，norm_id与输入100个一一对应、顺序一致且唯一；每条含norm_id、verdict、corrected_template、corrected_applicability、corrected_quote、corrected_inherited_from、confidence、evidence、official_url。
- 83个corrected_template.id唯一；模板与适用性的actor_role、stage、priority一致；所有非空继承目标均存在于inventory，且无自引用。
- 所有conditions/exceptions scope均指向本片实际来源span；cross-article/同段条件已指向父节点scope。
