# norm-c020 规范实例逐条复核报告

## 一、范围、依据与总体结论

- 复核对象：[norm-c020.jsonl](<reviews/round2/norm-review/slices-compact/norm-c020.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国民法典》（`civil-code-2020`，2020 年公布，2021 年 1 月 1 日施行，仓内标记为现行有效）第三百四十八条至第三百九十三条，实例序号 801—900。
- 原文依据：[civil-code-2020.json](<data/normalized/civil-code-2020.json>)。100/100 条原 `quote` 均为对应条文的逐字连续子串，quote SHA-256 与 inventory 一致；100 个 `norm_id` 与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 唯一对应，slice 与 inventory 的模板、span、applicability、继承和 table 字段逐项比对无不一致。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告均未直接覆盖民法典本片；本片仍出现其揭示的同型系统缺陷，详见第七节。
- 本片 100 条均为 `region=main`、`table={}`；inventory 中 `civil-code-2020` 的 `skipped_fragments` 为 0，不涉及附件/附表恢复。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff808081729d1efe01729d50b5c500bf>)。本轮未修改 inventory、黄金集、源码或 Lean 文件。
- 判定口径：以“主体＋触发条件＋动作/法律效果＋程序阶段＋例外”为最小规则粒度；法律效果不冒充程序或责任，列表分项继承主干模态，纯连接词、条号、序号和占位条件不构成动作。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 0 | 0% |
| corrected | 99 | 99% |
| rejected | 1 | 1% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 90，medium 10，low 0**。本片没有 `confirmed_correct`，因为每个保留实例至少在 modality、actor、action_key、stage、conditions、exceptions、time_scope、priority、consequence 或 inherited_from 中有一项需要修正；**并非引文错误**。原引文 100/100 准确，故 100 条 `corrected_quote` 均为 `null`。

修正字段分布如下（仅统计 99 个 corrected，同一实例可计多字段；template 与 applicability 中同值的 priority 只计一次）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 44 | `other`/`procedure` 泛化，法律效果、权利、禁止、定义和列表分项误判 |
| actor_role | 65 | 法规文本作主体、泛称当事人/权利人、明确主语或省略主体未具体化 |
| action_key | 60 | 条号/序号残留、连接词截断、条件或主体混入动作、客体缺失 |
| conditions | 86 | “下列/有下列情形之一”占位、整句重复、主体混入、跨句共同前提遗漏 |
| inherited_from | 29 | 自引用、跨模态继承、列表分项未继承主干、平行分项错误串联 |
| time_scope | 18 | 登记时点、期限上限、催告期间、履行期未届满等时间维度未结构化 |
| stage | 17 | 登记申请/注销、抵押权实现等执行阶段混用 general |
| exceptions | 9 | 但书未入例外、纯限制误作例外、例外文本不准确 |
| priority | 9 | 主规则误标 `exception`；但书应进入 exceptions 而非抬高主规则 priority |
| consequence | 4 | 法律效果或责任全文复制到 consequence，或消灭后果未与解除动作分离 |
| quote | 0 | 100/100 原引文准确，无需扩展或替换 |
| table | 0 | 100/100 为空且正确 |

修正后的模态分布（99 个 corrected）：definition 18、duty 23、effect 27、prohibition 9、right 10、procedure 5、permission 6、liability 1。阶段分布：general 79、execution 20。

## 三、主要缺陷与修正

### 3.1 模态：法律效果、权利与定义不得泛化为 other/procedure

- 第 349、352、356—357、364、368、370、374、377—378、380—383、388、391、393 条等主要规定物权设立、变动、归属、消灭、对抗效力或合同效力，均改为 `effect`；第 356—357 条原 `liability` 及全文复制 consequence 的做法已清除。
- 第 353、362、366、372、386、390 条的“有权/可以优先受偿”是权利配置，分别保留或改为 `right`；第 375 条“应当允许”不是 permission。
- 第 348、367、373 条合同一般条款及其分项统一为 `definition`；第 384、393 条列举分项继承主干的 `right`/`effect`，不再标 `other`。
- 第 359 条的续期费用/非住宅续期、第 363、371、387 条反担保等法律适用规则保留 `procedure`，但主体不得写成“法律”；第 388 条过错责任保留 `liability`，并具体化有过错的责任主体。

### 3.2 主体：法规文本、泛称和省略主体错位

- “法律、行政法规”多处不是义务主体，而是适用依据；第 359、363、383、387—388、391 条相关 actor 已改为真实权利/义务/责任主体或“未标明”。
- 第 350—353、366、372、379、384、386—387、390—392 条等明确主语或可由条文确定的关系人，已从“未标明/当事人/权利人/法律”具体化为建设用地使用权人、居住权人、地役权人、供役地权利人、担保物权人、债权人、担保人等。
- 第 361、364、370、371 条原文省略具体行为人，本轮保留“未标明”，不把未明示主体臆测为特定机关；第 358 条提前收回的补偿/退费义务主体概括为“国家”，置信度 medium。

### 3.3 action_key：去条号、去序号、去截断、补足客体

- 清理“第三百四十九条”“第三百七十七条”“一/二/三”等版面残留，典型如第 348、367、373、384、393 条全部分项。
- 修复“按照合同约定”“人享有地役权……”“……也”等残片；第 375 条 root-860 补为“允许地役权人利用其不动产”，第 392 条 root-894 补为“就物的担保实现债权”，第 378 条 root-866 补为“继续享有或者负担已经设立的地役权”。
- 第 380—381 条禁止动作补足客体“地役权”；第 384 条解除动作与“地役权消灭”后果分离；第 393 条各分项统一以“担保物权消灭”为动作、以具体事由为条件。

### 3.4 条件、例外与期间

- 删除“下列”“有下列情形之一”等占位条件，删除整句定义/效果/义务重复入条件，清理第 354、360、379、386、392 条等条件中的主语混入。
- 第 352—353、368—369、380、386、388 条的但书进入 `exceptions`，主规则 `priority` 恢复为空；第 354、377 条的“不得超过”是实体限制，不归入例外，而进入动作条件和/或 `time_scope`。
- 第 392 条后三个分句补回同句开头“既有物的担保又有人的担保”的共同前提；第 391 条补回“未经担保人书面同意”和“债权人允许债务人转移债务”两个关键要件。
- 时间维度已落到 `time_scope`：登记设立/注销时点、第 354/377 条剩余期限上限、第 384 条两次催告期间、第 390 条履行期未届满、第 392 条承担担保责任后追偿等。

### 3.5 阶段与继承

- 登记申请、变更/注销登记、发证、抵押权实现和担保责任执行使用 `execution`；物权设立/变动/归属/消灭等一般法律效果使用 `general`。
- 清除第 350 条 root-806 自引用、第 349 条 root-804 从申请义务继承、第 380—381 条从禁止规范继承、第 388 条从定义/义务继承等跨模态关系。
- 补建列表分项对主干的继承：第 348 条两项→`root-795`，第 367 条五项→`root-833`，第 373 条六项→`root-850`，第 384 条两项→`root-874`，第 393 条三项→`root-897`；第 393 条 root-899/900 不再串联前一项。
- 合同条款分项同时保留合同类型语境条件，避免“解决争议的方法”“当事人的姓名或者名称和住所”等同文分项生成相同 template.id；本片 99 个 corrected template.id 全部唯一。

## 四、拆分、合并与拒绝决定

| 类型 | 实例 | 处理 |
|---|---|---|
| 拒绝重复且模态相反的切分 | `a375-p0-root-860/861/862` | root-861 与 root-860 同引文、同一允许利用动作，且把“应当”误作 permission，拒绝 root-861；root-860 承载 duty，root-862 单独承载 prohibition。 |
| 保留拆分 | `a350-p0-root-806/807/808` | 合理利用义务、不得改变用途禁止、需要改变用途时的批准义务三者主体/模态/条件不同，保留三例。 |
| 保留拆分，不合并 | `a377-p0-root-864/865` | root-864 是当事人约定期限的效果，root-865 是剩余期限上限的禁止；后者不是纯但书，不能拒绝或并入例外。 |
| 保留列举主干与触发分项 | `a384-p0-root-874`、`a384-p1-一-875`、`a384-p2-二-876` | 主干为供役地权利人解除权，两项为触发情形；分项继承 right，不标 other。 |
| 保留选择权限拆分 | `a392-p0-root-894/895` | 就物的担保实现债权与请求保证人承担保证责任是两项可选权限，保留两例并修复 root-894 的“也”残片。 |
| 保留列举主干与消灭事由 | `a393-p0-root-897` 至 `a393-p3-三-900` | 主干为担保物权消灭效果，三项为消灭事由；分项直接继承 root-897。 |
| 保留双向一并处分规则 | `a356-p0-root-815`、`a357-p0-root-816` | 房地一并处分与地随房一并处分是方向不同的两个法律效果，不合并、不标 liability。 |
| 暂保留复合义务，建议后续拆分 | `a358-p0-root-817`、`a376-p0-root-863` | 补偿＋退费、按约定利用＋尽量减少限制均含两个义务；受单实例槽位限制，本轮以复合 duty 承载，evidence 已提示后续拆分。 |
| 无引文扩展或合并 | 全部 100 条 | 原引文均准确，无需 corrected_quote；但书已在同一条完整引文中表达，并结构化进入 exceptions 或限制字段。 |

## 五、已拒绝清单

| norm_id | 原文 | 理由 |
|---|---|---|
| `civil-code-2020-a375-p0-root-861` | 第三百七十五条　供役地权利人应当按照合同约定，允许地役权人利用其不动产，不得妨害地役权人行使权利。 | 与 root-860 同引文、同一核心动作；原文只有“应当”，没有“可以”，该 permission 是重复且模态相反的切分，拒绝并由 root-860 承载义务。 |

## 六、需建模口径确认（无 needs_legal_review）

本轮没有 `needs_legal_review`：100 条均可依现行民法典文本确定法律含义。以下 10 条为 medium confidence，属于省略主体或复合规范的建模口径，不是实体法疑义。

| norm_id | 暂定处理 | 备选/后续 |
|---|---|---|
| `civil-code-2020-a355-p0-root-814` | duty / 当事人 / 申请变更登记 | 条文省略申请主体，按交易关系统一为当事人；若建模要求严格明示，可保留“未标明”。 |
| `civil-code-2020-a358-p0-root-817` | duty / 国家 / 补偿并退还出让金 | 提前收回的补偿义务主体省略，暂概括为国家；复合义务后续宜拆为补偿与退费两条。 |
| `civil-code-2020-a359-p0-root-819` | procedure / 住宅建设用地使用权人 / 办理续期费用缴纳或减免 | 主体承接第359条住宅续期语境；若严格只认明示主体，可保留“未标明”。 |
| `civil-code-2020-a359-p1-root-821` | effect / 当事人 / 按约定确定房屋等不动产归属 | 约定双方在条文中未列名，暂概括为当事人；非住宅续期语境已写入条件。 |
| `civil-code-2020-a359-p1-root-822` | effect / 当事人 / 依法确定房屋等不动产归属 | 同上；无约定或约定不明时依法确定归属。 |
| `civil-code-2020-a364-p0-root-829` | duty / 未标明 / 依法重新分配宅基地 | 原文省略分配主体，保留未标明，不臆测为特定机关或集体组织。 |
| `civil-code-2020-a365-p0-root-830` | duty / 当事人 / 办理变更或注销登记 | 登记义务主体按交易关系概括为当事人；严格口径可保留未标明。 |
| `civil-code-2020-a370-p0-root-845` | duty / 未标明 / 及时办理注销登记 | 原文省略办理主体，保留未标明；不继承 root-844 的消灭效果。 |
| `civil-code-2020-a376-p0-root-863` | duty / 地役权人 / 按约定利用并尽量减少物权限制 | 两项义务暂以复合 duty 承载，后续建议拆分。 |
| `civil-code-2020-a385-p0-root-877` | duty / 当事人 / 办理变更或注销登记 | 登记义务主体按交易关系概括为当事人；严格口径可保留未标明。 |

## 七、与两份历史缺陷报告的交叉核对

### 7.1 major-defects

[major-defects.md](<reviews/legal-experts/major-defects.md>) 的两项 major 分别针对劳动合同法通用赔偿责任和立法法第 111 条备案审查，本片没有直接重叠；但失败模式同型：

- **条件/来源词被当作主体**：本片“法律、行政法规”大量错标为 actor，与立法法第 111 条“地方性法规、政府”被当作审查主体同源。
- **情态词与动作边界误判**：本片把“应当允许”切成 permission、把法律效果切成 procedure/other，与 major-defects 所述“需要误作 duty”同类。
- **动作残片**：本片“按照合同约定”“人享有……”“……也”等截断，与立法法第 111 条“根据/并”残片同型。
- **责任身份过粗或条件污染**：第 388 条已按“有过错主体＋合同无效＋过错＋责任”重建，第 356—357 条不再用 liability 承载一并处分效果。

### 7.2 skipped-fragments

[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>) 统计的 1,009 个碎片不包含 `civil-code-2020`；inventory 中该文档 `skipped_fragments=0`。本片 100 条全部 `region=main`、`table={}`，故无需触发附件三、税率表、事故等级表或定义碎片恢复分支。

## 八、逐条覆盖索引

> 完整修正模板、applicability、引文、继承、证据和官方 URL 见 [norm-c020.jsonl](<reviews/round2/norm-review/results/norm-c020.jsonl>)。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 | 修正后动作/处理 |
|---:|---|---:|---|---|---|
| 1 | `a348-p7-六-801` | 348 | corrected | high | 出让金等费用及其支付方式 |
| 2 | `a348-p8-七-802` | 348 | corrected | high | 解决争议的方法 |
| 3 | `a349-p0-root-803` | 349 | corrected | high | 向登记机构申请建设用地使用权登记 |
| 4 | `a349-p0-root-804` | 349 | corrected | high | 建设用地使用权自登记时设立 |
| 5 | `a349-p0-root-805` | 349 | corrected | high | 向建设用地使用权人发放权属证书 |
| 6 | `a350-p0-root-806` | 350 | corrected | high | 合理利用土地 |
| 7 | `a350-p0-root-807` | 350 | corrected | high | 改变土地用途 |
| 8 | `a350-p0-root-808` | 350 | corrected | high | 依法经有关行政主管部门批准 |
| 9 | `a351-p0-root-809` | 351 | corrected | high | 依照法律规定以及合同约定支付出让金等费用 |
| 10 | `a352-p0-root-810` | 352 | corrected | high | 建筑物、构筑物及其附属设施的所有权属于建设用地使用权人 |
| 11 | `a353-p0-root-811` | 353 | corrected | high | 将建设用地使用权转让、互换、出资、赠与或者抵押 |
| 12 | `a354-p0-root-812` | 354 | corrected | high | 采用书面形式订立相应的合同 |
| 13 | `a354-p0-root-813` | 354 | corrected | high | 约定超过建设用地使用权剩余期限的使用期限 |
| 14 | `a355-p0-root-814` | 355 | corrected | medium | 向登记机构申请变更登记 |
| 15 | `a356-p0-root-815` | 356 | corrected | high | 附着于该土地上的建筑物、构筑物及其附属设施一并处分 |
| 16 | `a357-p0-root-816` | 357 | corrected | high | 该建筑物、构筑物及其附属设施占用范围内的建设用地使用权一并处分 |
| 17 | `a358-p0-root-817` | 358 | corrected | medium | 依据本法第二百四十三条的规定给予补偿并退还相应的出让金 |
| 18 | `a359-p0-root-818` | 359 | corrected | high | 住宅建设用地使用权期限届满时自动续期 |
| 19 | `a359-p0-root-819` | 359 | corrected | medium | 依照法律、行政法规的规定办理续期费用的缴纳或者减免 |
| 20 | `a359-p1-root-820` | 359 | corrected | high | 依照法律规定办理续期 |
| 21 | `a359-p1-root-821` | 359 | corrected | medium | 按照约定确定该土地上的房屋以及其他不动产的归属 |
| 22 | `a359-p1-root-822` | 359 | corrected | medium | 依照法律、行政法规的规定确定该土地上的房屋以及其他不动产的归属 |
| 23 | `a360-p0-root-823` | 360 | corrected | high | 及时办理注销登记 |
| 24 | `a360-p0-root-824` | 360 | corrected | high | 收回权属证书 |
| 25 | `a361-p0-root-825` | 361 | corrected | high | 依照土地管理的法律规定办理 |
| 26 | `a362-p0-root-826` | 362 | corrected | high | 依法利用该土地建造住宅及其附属设施 |
| 27 | `a363-p0-root-827` | 363 | corrected | high | 适用土地管理的法律和国家有关规定 |
| 28 | `a364-p0-root-828` | 364 | corrected | high | 宅基地使用权消灭 |
| 29 | `a364-p0-root-829` | 364 | corrected | medium | 依法重新分配宅基地 |
| 30 | `a365-p0-root-830` | 365 | corrected | medium | 及时办理变更登记或者注销登记 |
| 31 | `a366-p0-root-831` | 366 | corrected | high | 对他人的住宅享有占有、使用的用益物权 |
| 32 | `a367-p0-root-832` | 367 | corrected | high | 采用书面形式订立居住权合同 |
| 33 | `a367-p1-root-833` | 367 | corrected | high | 居住权合同一般包括下列条款 |
| 34 | `a367-p2-一-834` | 367 | corrected | high | 当事人的姓名或者名称和住所 |
| 35 | `a367-p3-二-835` | 367 | corrected | high | 住宅的位置 |
| 36 | `a367-p4-三-836` | 367 | corrected | high | 居住的条件和要求 |
| 37 | `a367-p5-四-837` | 367 | corrected | high | 居住权期限 |
| 38 | `a367-p6-五-838` | 367 | corrected | high | 解决争议的方法 |
| 39 | `a368-p0-root-839` | 368 | corrected | high | 居住权无偿设立 |
| 40 | `a368-p0-root-840` | 368 | corrected | high | 向登记机构申请居住权登记 |
| 41 | `a368-p0-root-841` | 368 | corrected | high | 居住权自登记时设立 |
| 42 | `a369-p0-root-842` | 369 | corrected | high | 转让、继承居住权 |
| 43 | `a369-p0-root-843` | 369 | corrected | high | 出租设立居住权的住宅 |
| 44 | `a370-p0-root-844` | 370 | corrected | high | 居住权消灭 |
| 45 | `a370-p0-root-845` | 370 | corrected | medium | 及时办理注销登记 |
| 46 | `a371-p0-root-846` | 371 | corrected | high | 参照适用本章的有关规定 |
| 47 | `a372-p0-root-847` | 372 | corrected | high | 利用他人的不动产，以提高自己的不动产的效益 |
| 48 | `a372-p1-root-848` | 372 | corrected | high | 他人的不动产为供役地，自己的不动产为需役地 |
| 49 | `a373-p0-root-849` | 373 | corrected | high | 采用书面形式订立地役权合同 |
| 50 | `a373-p1-root-850` | 373 | corrected | high | 地役权合同一般包括下列条款 |
| 51 | `a373-p2-一-851` | 373 | corrected | high | 当事人的姓名或者名称和住所 |
| 52 | `a373-p3-二-852` | 373 | corrected | high | 供役地和需役地的位置 |
| 53 | `a373-p4-三-853` | 373 | corrected | high | 利用目的和方法 |
| 54 | `a373-p5-四-854` | 373 | corrected | high | 地役权期限 |
| 55 | `a373-p6-五-855` | 373 | corrected | high | 费用及其支付方式 |
| 56 | `a373-p7-六-856` | 373 | corrected | high | 解决争议的方法 |
| 57 | `a374-p0-root-857` | 374 | corrected | high | 地役权自地役权合同生效时设立 |
| 58 | `a374-p0-root-858` | 374 | corrected | high | 向登记机构申请地役权登记 |
| 59 | `a374-p0-root-859` | 374 | corrected | high | 未经登记不得对抗善意第三人 |
| 60 | `a375-p0-root-860` | 375 | corrected | high | 允许地役权人利用其不动产 |
| 61 | `a375-p0-root-861` | 375 | rejected | high | 拒绝：重复且模态相反的 permission |
| 62 | `a375-p0-root-862` | 375 | corrected | high | 妨害地役权人行使权利 |
| 63 | `a376-p0-root-863` | 376 | corrected | medium | 按照合同约定的利用目的和方法利用供役地，并尽量减少对供役地权利人物权的限制 |
| 64 | `a377-p0-root-864` | 377 | corrected | high | 地役权期限由当事人约定 |
| 65 | `a377-p0-root-865` | 377 | corrected | high | 约定超过土地承包经营权、建设用地使用权等用益物权剩余期限的地役权期限 |
| 66 | `a378-p0-root-866` | 378 | corrected | high | 继续享有或者负担已经设立的地役权 |
| 67 | `a379-p0-root-867` | 379 | corrected | high | 设立地役权 |
| 68 | `a380-p0-root-868` | 380 | corrected | high | 单独转让地役权 |
| 69 | `a380-p0-root-869` | 380 | corrected | high | 地役权一并转让 |
| 70 | `a381-p0-root-870` | 381 | corrected | high | 单独抵押地役权 |
| 71 | `a381-p0-root-871` | 381 | corrected | high | 地役权一并转让 |
| 72 | `a382-p0-root-872` | 382 | corrected | high | 同时享有地役权 |
| 73 | `a383-p0-root-873` | 383 | corrected | high | 地役权对受让人具有法律约束力 |
| 74 | `a384-p0-root-874` | 384 | corrected | high | 解除地役权合同 |
| 75 | `a384-p1-一-875` | 384 | corrected | high | 解除地役权合同 |
| 76 | `a384-p2-二-876` | 384 | corrected | high | 解除地役权合同 |
| 77 | `a385-p0-root-877` | 385 | corrected | medium | 及时办理变更登记或者注销登记 |
| 78 | `a386-p0-root-878` | 386 | corrected | high | 就担保财产优先受偿 |
| 79 | `a387-p0-root-879` | 387 | corrected | high | 依照本法和其他法律的规定设立担保物权 |
| 80 | `a387-p1-root-880` | 387 | corrected | high | 要求债务人提供反担保 |
| 81 | `a387-p1-root-881` | 387 | corrected | high | 反担保适用本法和其他法律的规定 |
| 82 | `a388-p0-root-882` | 388 | corrected | high | 依照本法和其他法律的规定订立担保合同 |
| 83 | `a388-p0-root-883` | 388 | corrected | high | 担保合同包括抵押合同、质押合同和其他具有担保功能的合同 |
| 84 | `a388-p0-root-884` | 388 | corrected | high | 担保合同是主债权债务合同的从合同 |
| 85 | `a388-p0-root-885` | 388 | corrected | high | 担保合同无效 |
| 86 | `a388-p1-root-886` | 388 | corrected | high | 根据其过错各自承担相应的民事责任 |
| 87 | `a389-p0-root-887` | 389 | corrected | high | 担保物权的担保范围包括主债权及其利息、违约金、损害赔偿金、保管担保财产和实现担保物权的费用 |
| 88 | `a389-p0-root-888` | 389 | corrected | high | 按照约定确定担保物权的担保范围 |
| 89 | `a390-p0-root-889` | 390 | corrected | high | 就获得的保险金、赔偿金或者补偿金等优先受偿 |
| 90 | `a390-p0-root-890` | 390 | corrected | high | 提存该保险金、赔偿金或者补偿金等 |
| 91 | `a391-p0-root-891` | 391 | corrected | high | 不再承担相应的担保责任 |
| 92 | `a392-p0-root-892` | 392 | corrected | high | 按照约定实现债权 |
| 93 | `a392-p0-root-893` | 392 | corrected | high | 先就该物的担保实现债权 |
| 94 | `a392-p0-root-894` | 392 | corrected | high | 就物的担保实现债权 |
| 95 | `a392-p0-root-895` | 392 | corrected | high | 请求保证人承担保证责任 |
| 96 | `a392-p0-root-896` | 392 | corrected | high | 向债务人追偿 |
| 97 | `a393-p0-root-897` | 393 | corrected | high | 担保物权消灭 |
| 98 | `a393-p1-一-898` | 393 | corrected | high | 担保物权消灭 |
| 99 | `a393-p2-二-899` | 393 | corrected | high | 担保物权消灭 |
| 100 | `a393-p3-三-900` | 393 | corrected | high | 担保物权消灭 |

## 九、置信度与限制

- **high 90 条**：主体、动作、条件、阶段或例外可由条文直接验证。
- **medium 10 条**：主要为省略主体（第 358 条国家主体、第 359 条续期语境、第 364/370 条未标明主体、第 355/365/385 条当事人概括）及第 376 条复合义务。
- **low 0 条**：无。
- 限制：只复核分配的 100 个实例，不推断民法典其他未分配实例或全库缺陷率；第 348 条 root-795、第 393 条第（四）项等不在本切片。所有可落地修正以 [norm-c020.jsonl](<reviews/round2/norm-review/results/norm-c020.jsonl>) 为准。
