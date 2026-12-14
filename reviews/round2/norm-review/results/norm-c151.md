# norm-c151 合并复核报告

- 总数：100

## c151-micro-01
# c151-micro-01 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c151-micro-01.jsonl](<../slices-compact/c151-micro-01.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第22条第3、4款及第23条。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)（`schema_version=3`）。使用 Python 流式 JSON 解析器按 `norm_id` 逐个解码 `documents[].norms[]` 对象，未整读大 JSON；5/5 ID 唯一命中。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。同样以流式方式只提取第22、23条，未整读文件。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 与 normalized 元数据 `source.detail_url` 一致；本轮以仓内 `version=2026-12-10` 的 normalized 文本为复核基准。
- 机械核验：5/5 compact 记录的模态、主体、动作、阶段、条件、例外、时间、继承和 table 与 inventory 对应字段一致；5/5 原 `quote` 均为 normalized 对应条文的连续原文；5/5 `quote_sha256` 复算一致。全部 `region=main`、`table={}`。
- 复核口径：区分“义务主体—义务内容—禁止对象”，不把禁止内容误作直接行为主体；条件删除整句自指与重复主体；同句不同主体、不同动作且不能无损合并时拆分。

## 二、结论汇总

| 项目 | 结果 |
|---|---:|
| 输入实例 | 5 |
| `confirmed_correct` | 0 |
| `corrected` | 5 |
| `rejected` | 0 |
| `needs_legal_review` | 0 |
| 置信度 `high` | 5 |
| 拆分新增建议实例 | 1（置于 root-50 的 `additional_norms`） |

修正后模态：`duty=4`、`permission=1`；阶段：`general=4`、`decision=1`。5 行均包含要求的九个字段；所有主实例 `corrected_quote=null`，因为原引文本身准确，无需改写。

| root | 条/款 | 判定 | 修正后模态 | 修正后主体 | 修正后阶段 | 继承 | 置信度 |
|---:|---|---|---|---|---|---|---|
| 50 | 22/3 | corrected；拆分 | duty | 中国其他地区的人 | general | 无 | high |
| 51 | 22/4 | corrected | permission | 香港特别行政区 | decision | 无 | high |
| 52 | 23 | corrected | duty | 香港特别行政区 | general | 无 | high |
| 53 | 23 | corrected | duty | 香港特别行政区 | general | root-52 | high |
| 54 | 23 | corrected | duty | 香港特别行政区 | general | root-52 | high |

## 三、逐条复核

### 1. root-50：第22条第3款入境批准与定居人数确定应拆分

原文：

> 中国其他地区的人进入香港特别行政区须办理批准手续，其中进入香港特别行政区定居的人数由中央人民政府主管部门征求香港特别行政区政府的意见后确定。

字段判断：

- **modality**：第一分句是强制性入境批准义务，`duty` 正确。
- **actor_role**：由泛称“人员”改为“中国其他地区的人”。
- **action/stage**：主例只保留“办理批准手续”，阶段 `general` 合理。
- **conditions**：保留“进入香港特别行政区”，删除重复主体“中国其他地区的人”。
- **exceptions/time_scope**：无但书或独立期间，均为空。
- **inherited_from**：主例无前款依赖，`[]`。
- **table/quote**：非表格，`table={}`；原 quote 与 normalized 第22条第3款逐字一致，`corrected_quote=null`。
- **拆分决定**：原 action 把两个不同主体、两个不同动作拼成一个规范，不能无损表达。主例承载入境批准义务；第二项以 `additional_norms[0]` 建议新增 `...-root-50-split1`，主体为“中央人民政府主管部门”，动作为“征求香港特别行政区政府的意见后确定进入香港特别行政区定居的人数”，模态为 `duty`，阶段 `general`，继承 root-50。第二项引文取连续原文“其中……确定。”，对应 span 186–231，并复算 `quote_sha256`。

### 2. root-51：第22条第4款是香港特别行政区的机构设置许可

原文：

> 香港特别行政区可在北京设立办事机构。

字段判断：

- **modality**：“可”赋予选择空间，由 `other` 改为 `permission`。
- **actor_role**：由待设的“机构”改为“香港特别行政区”。
- **action**：由整句自指改为“在北京设立办事机构”；“在北京”是行动地点，保留在动作中。
- **stage**：设立办事机构属于机构设置决定，由 `general` 改为 `decision`。
- **conditions**：删除整句自指条件，改为 `[]`。
- **exceptions/time_scope/inherited_from**：均为空。
- **table/quote**：`table={}`；原 quote 准确，`corrected_quote=null`。

### 3. root-52：第23条第一项是香港特别行政区的立法义务

字段判断：

- **modality**：由 `prohibition` 改为 `duty`。条文主干是“香港特别行政区**应自行立法禁止**”，直接义务是完成立法，不是对未标明主体直接下达禁止。
- **actor_role**：由“未标明”改为“香港特别行政区”。
- **action**：补足“自行立法禁止任何叛国、分裂国家、煽动叛乱、颠覆中央人民政府及窃取国家机密的行为”。所列行为是立法禁止的内容，不是本条义务主体。
- **stage**：保留 `general`；这是持续性宪法立法职责，不是个案决定阶段。
- **conditions/exceptions/time_scope**：均为空。
- **inherited_from**：本项是系列义务首项，`[]`。
- **table/quote**：`table={}`；原 quote 是第23条完整原文，准确，`corrected_quote=null`。

### 4. root-53：第23条第二项仍以香港特别行政区为义务主体

- **modality/actor_role**：由 `prohibition/国家` 改为 `duty/香港特别行政区`。“外国的政治性组织或团体”是被禁止进行政治活动的对象，不是基本法本条的立法义务主体。
- **action**：补足“自行立法禁止外国的政治性组织或团体在香港特别行政区进行政治活动”。
- **stage**：保留 `general`。
- **conditions/exceptions/time_scope**：均为空。
- **inherited_from**：第二项与第一项共享句首“香港特别行政区应自行立法”的主语和模态，继承 root-52。
- **table/quote**：`table={}`；原 quote 准确，`corrected_quote=null`。

### 5. root-54：第23条第三项仍以香港特别行政区为义务主体

- **modality/actor_role**：由 `prohibition/组织` 改为 `duty/香港特别行政区`。香港及外国政治性组织、团体是被禁止建立联系的主体，不是基本法本条的立法义务主体。
- **action**：补足“自行立法禁止香港特别行政区的政治性组织或团体与外国的政治性组织或团体建立联系”。
- **stage**：保留 `general`。
- **conditions/exceptions/time_scope**：均为空。
- **inherited_from**：继承 root-52 的共同立法义务语境。
- **table/quote**：`table={}`；原 quote 准确，`corrected_quote=null`。

## 四、拆分、合并与拒绝决定

1. **拆分 1 组**：root-50 拆为“入境批准手续”和“征求特区政府意见后确定定居人数”两个规范；第二项只作为建议实例写入 `additional_norms`，不修改 inventory。
2. **保留既有拆分**：root-52、53、54 分别承载三类不同禁止内容的立法义务。虽然主体和模态相同，但禁止对象不同，不能合并为一条无差别动作。
3. **不拆分**：root-51 只有一个许可动作，无需拆分。
4. **合并 0 组**：没有跨条重复实例需要合并。
5. **拒绝 0 条**：5 条均有独立规范内容；不存在纯标题、纯日期或完全重复碎片。

## 五、引文、表格与继承核验

- 5/5 原引文均为 normalized 对应条文的连续原文，故主实例 `corrected_quote` 均为 `null`。
- root-50 的建议拆分实例使用第二分句连续原文，span 为 186–231；其引文哈希已重新计算。
- 5/5 主实例及建议拆分实例均为 `region=main`、`table={}`，无表格行或附件继承问题。
- 明确继承只有两条：root-53、root-54 ← root-52；建议的 root-50-split1 ← root-50。未发现错误跨句继承。

## 六、输出与边界

- JSONL：[c151-micro-01.jsonl](<c151-micro-01.jsonl>)
- 本报告：[c151-micro-01.md](<c151-micro-01.md>)
- 本轮只写上述两个复核结果文件；未修改 inventory、normalized、黄金集、源码或 Lean 文件。


## c151-micro-02
# c151-micro-02 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[c151-micro-02.jsonl](<reviews/round2/norm-review/slices-compact/c151-micro-02.jsonl>) 的 **5** 个实例，对应《中华人民共和国香港特别行政区基本法》第二十四条第一款及第（一）至（三）项。
- 数据核对：使用 Python 对 38 MB 的 [inventory_v2.json](<data/semantic/inventory_v2.json>) 按 5 个 `norm_id` 流式过滤，未整文件载入 JSON；**5/5 唯一命中**。compact 切片与 inventory 的 template、span、applicability、`inherited_from`、`table` 一致。
- 原文核对：按文档 ID 读取 [normalized 原文](<data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)，定位第二十四条全文。5/5 原引文均为连续原文，偏移、长度及 SHA-256 与 inventory 一致：0–38、39–53、54–83、84–121、122–153。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>) 与 [skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)。两项 major 分别针对劳动合同法责任和立法法备案审查，不直接涉及本片；本片沿用“对象不得替代主体、动作不得为条号/项号残片、条件不得丢失、枚举项直接继承主干”的口径。5 个实例均为 `region=main`、`table={}`，不涉及被隔离碎片恢复。
- 官方来源：国家法律法规数据库 [《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 取自 normalized 元数据；本轮以仓内 2026-12-10 官方来源快照为准，未导入外部后续变化。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 5 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：`high` **5**，`medium` **0**，`low` **0**。

5 条均需修正，但**原引文全部准确**，所以 `corrected_quote` 均为 `null`。缺陷在主体、动作、模态、条件、期间和继承，不在引文或表格。

## 三、逐条裁决

| # | norm_id 后缀 | 裁决 | 修正后核心 | 核心理由 |
|---:|---|---|---|---|
| 1 | `a24-p0-root-55` | corrected | definition / 香港特别行政区居民 / 香港特别行政区居民简称香港居民包括永久性居民和非永久性居民 / general | 居民范围总定义。definition、general、无条件、无例外、无期间、无继承及空表正确；主体应落到被定义概念，动作清除条号。 |
| 2 | `a24-p1-root-56` | corrected | definition / 香港特别行政区永久性居民 / 香港特别行政区永久性居民是指第（一）至（六）项所列人员 / general | 永久性居民定义主干。原 `other` 和“为”字残片错误；以六项分支补足范围，保留对居民总定义 root-55 的继承。 |
| 3 | `a24-p2-一-57` | corrected | definition / 中国公民 / 属于香港特别行政区永久性居民 / general | 第（一）项是定义分支。主体具体化为中国公民；成立前后在香港出生为条件；补继承 root-56。 |
| 4 | `a24-p3-二-58` | corrected | definition / 中国公民 / 属于香港特别行政区永久性居民 / general | 第（二）项是定义分支。保留成立前后、通常居住连续七年以上两项条件；`time_scope` 由“七年”修正为“连续七年以上”；补继承 root-56。 |
| 5 | `a24-p4-三-59` | corrected | definition / 中国籍子女 / 属于香港特别行政区永久性居民 / general | 第（三）项是定义分支。父母范围保留第（一）项**或者**第（二）项的择一关系；在香港以外出生另为条件；补继承 root-56、root-57、root-58。 |

## 四、字段复核要点

1. **modality**：root-55 原 `definition` 正确；root-56 至 root-59 原 `other` 均修正为 `definition`。四者均规定永久性居民的身份范围，不是义务、权利或程序。
2. **actor_role**：root-55 由“未标明”改为“香港特别行政区居民”；root-56 由“未标明”改为“香港特别行政区永久性居民”；第（一）、（二）项由泛称“公民”改为“中国公民”；第（三）项由“公民”改为“中国籍子女”。被分类人员是定义规则的适用对象，不是义务主体。
3. **action_key / action_text**：删除“第二十四条”“（一）”“（二）”“（三）”等编号污染；root-55 保留完整居民范围定义；root-56 补足六项范围；三个分支统一使用“属于香港特别行政区永久性居民”表达分类效果。
4. **stage / consequence / priority**：均为身份范围定义，`stage=general` 正确；无独立法律后果或优先关系，`consequence=""`、`priority=""`。
5. **conditions / exceptions**：第（一）项保留成立前后在香港出生；第（二）项分离成立前后与连续通常居住七年以上；第（三）项保留父母类别择一和香港以外出生。五条均无但书例外，`exceptions=[]`。
6. **time_scope**：仅第（二）项有居住资格期间，修正为“连续七年以上”。“成立以前或以后”不是程序期限，第（一）、（三）项保持空期间。
7. **inherited_from**：root-56 对 root-55 的继承正确；三个分支原均为空，补直接定义主干 root-56。第（三）项还明确引用第（一）、（二）项，故同时继承 root-57、root-58。所有引用均存在于 inventory，无自引用。
8. **table / quote**：5/5 `table={}` 正确；5/5 `region=main`。原引文逐字准确，无需修改，`corrected_quote=null`。

## 五、拆分、合并与拒绝

- **拒绝 0 条**：五段均具有独立定义价值，不是纯标题、重复 span 或结构噪声。
- **合并 0 条**：root-55 定义“香港居民”总范围，root-56 定义“永久性居民”主干，三个分支分别规定不同人员类别，语义层级和条件不同，不应合并。
- **拆分 0 条**：本片每个实例只承载一个定义命题；第（三）项的父母类别择一和出生地是同一分类规则的要件，不拆成独立义务。
- **清单处理**：第二十四条后续六项是永久性居民定义的并列分支，不是“应载事项”式纯清单成员。本片三个分支保留为 definition，并直接继承主干；其余第（四）至（六）项不在本片范围，未作裁决。

## 六、需工程修复清单

1. 将 root-56 至 root-59 的 `modality` 从 `other` 改为 `definition`。
2. 按本报告 `corrected_template` 更新定义主体和完整动作，清除条号、项号残片。
3. 按 `corrected_applicability` 分离出生、居住、父母类别与出生地条件；第（三）项必须保留 OR 语义，不得把第（一）、（二）项建模成 AND。
4. 将 root-58 的 `time_scope` 修正为“连续七年以上”。
5. 为 root-57、root-58、root-59 补定义主干继承；root-59 增列 root-57、root-58 的明示引用依赖。
6. 保留原 quote、span、`region=main` 和 `table={}`；不要因模板文字去编号而改动原文引文。

## 七、需仲裁清单与限制

- **需法律仲裁：0 条。** 五条均可由基本法第二十四条文本确定。
- 本片仅复核分配的 5 个实例，不推断全库错误率，也不对第二十四条第（四）至（六）项及后续条款作裁决。
- 未修改 inventory、黄金集、normalized 原文、源码或 Lean 文件。
- 机器可读的完整修正模板、适用性、继承、证据和官方链接见 [c151-micro-02.jsonl](<reviews/round2/norm-review/results/c151-micro-02.jsonl>)。


## c151-micro-03
# c151-micro-03 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：[c151-micro-03.jsonl](<../slices-compact/c151-micro-03.jsonl>) 全部 **5** 个实例，覆盖《中华人民共和国香港特别行政区基本法》第24条第（四）至（六）项及第24条后两款，norm_id 唯一、顺序与输入一致。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>) 第24条。官方法源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。本轮以仓内 normalized 版本为准，未导入外部后续修正。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。按任务要求使用 Python 分块扫描，仅对命中的5个 norm_id 执行对象级 `raw_decode`，未整读约38 MB的库存文件；normalized 由 Python 按文档 ID 匹配后只取第24条。
- 程序核验：5/5 实例与库存唯一匹配；compact 的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from 与库存一致；5/5 原 quote 均是第24条连续原文，并与库存 span、`quote_sha256` 一致；5/5 均为 `region=main`、`table={}`。
- 判定口径：类别界定用 `definition`；实体权利用 `right`，附随资格/效果放入 `consequence`；定义内容写入 action，不复述为 conditions；类别边界或否定性定义要素不误作 exceptions；继承只指向真正提供定义框架或明文援引要件的上位实例。

## 2. 总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=4，medium=1，low=0。5条均给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`；原引文均准确，`corrected_quote` 均为 `null`。

### 关键发现

1. **定义被误标为 other/procedure**：第（四）至（六）项是永久性居民类别的组成定义，应改为 `definition`；非永久性居民定义同样不是 `procedure`。
2. **主体错绑**：三项原 `actor_role=公民` 未表达所定义的永久性居民类别；后两款原 `actor_role=法律` 把规范依据当作主体，分别改为永久性居民、非永久性居民。
3. **动作残片与条件自指**：原 action_key 残留项号，conditions 整句自指。修正后 action_key 补足统领句并去除项号，定义内容进入 action，conditions 清空。
4. **时间范围不完整**：第（四）项“七年”补为“成立以前或以后；通常居住连续七年以上”；第（五）项补“成立以前或以后；未满二十一周岁”；第（六）项补“成立以前”。
5. **继承修复**：第（四）（六）项继承永久性居民统领句 root-56；第（五）项同时继承明文援引的 root-60；第24条后款继承 root-56 至 root-62；非永久性居民定义继承首款 root-55。
6. **例外与拆分**：第（六）项“以外”是剩余类别的边界，第24条后款“但没有居留权”是定义要素，均不进入 exceptions。5条均保留；root-63 的复合内容以 `right+consequence` 承载，并注明工程层可拆但本轮不新增 ID。

## 3. 逐条裁定

下表 norm_id 省略共同前缀 `external-audit-2c909fdd678bf17901678bf5c6680131-`；完整字段见 [c151-micro-03.jsonl](<c151-micro-03.jsonl>)。

| # | norm_id 后缀 | verdict | modality | actor_role | stage | time_scope | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|
| 1 | `a24-p5-四-60` | corrected | definition | 香港特别行政区永久性居民 | general | 成立以前或以后；通常居住连续七年以上 | root-56 | high |
| 2 | `a24-p6-五-61` | corrected | definition | 香港特别行政区永久性居民 | general | 成立以前或以后；未满二十一周岁 | root-56、root-60 | high |
| 3 | `a24-p7-六-62` | corrected | definition | 香港特别行政区永久性居民 | general | 成立以前 | root-56 | high |
| 4 | `a24-p8-root-63` | corrected | right | 香港特别行政区永久性居民 | general | 空 | root-56至root-62 | medium |
| 5 | `a24-p9-root-64` | corrected | definition | 香港特别行政区非永久性居民 | general | 空 | root-55 | high |

### 3.1 `a24-p5-四-60`

> （四）在香港特别行政区成立以前或以后持有效旅行证件进入香港、在香港通常居住连续七年以上并以香港为永久居住地的非中国籍的人；

- **modality/actor**：改为 `definition`；主体是受定义的永久性居民类别，不是“公民”。
- **action**：去除项号并补足“香港特别行政区永久性居民为”统领句；进入香港、连续居住七年以上、以香港为永久居住地三项累积要件全部保留。
- **stage/conditions/exceptions**：`stage=general`；定义内容进入 action，`conditions=[]`；无例外，`exceptions=[]`。
- **time_scope**：`在香港特别行政区成立以前或以后；在香港通常居住连续七年以上`。
- **inherited_from**：`[root-56]`，即“香港特别行政区永久性居民为：”统领句。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 154-215 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：三项要件共同界定一个类别，不拆；不与第（五）（六）项合并；拒绝=否。

### 3.2 `a24-p6-五-61`

> （五）在香港特别行政区成立以前或以后第（四）项所列居民在香港所生的未满二十一周岁的子女；

- **modality/actor**：改为 `definition`；主体为永久性居民类别。
- **action**：补足统领句并保留第（四）项居民、在香港所生、未满二十一周岁三项累积要件。
- **stage/conditions/exceptions**：`stage=general`；`conditions=[]`、`exceptions=[]`。
- **time_scope**：`在香港特别行政区成立以前或以后；未满二十一周岁`。
- **inherited_from**：`[root-56, root-60]`；root-60 是明文援引的第（四）项，不能只串行继承上一列表项或留空。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 216-260 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：父母类别、出生地、年龄共同界定子类别，不拆；虽依赖第（四）项但人群不同，不合并；拒绝=否。

### 3.3 `a24-p7-六-62`

> （六）第（一）至（五）项所列居民以外在香港特别行政区成立以前只在香港有居留权的人。

- **modality/actor**：改为 `definition`；主体为永久性居民类别。
- **action**：补足统领句，保留“第（一）至（五）项所列居民以外”和“成立以前只在香港有居留权”。
- **stage/conditions/exceptions**：`stage=general`；`conditions=[]`；“以外”是类别边界而非一般规范的例外，`exceptions=[]`。
- **time_scope**：`在香港特别行政区成立以前`。
- **inherited_from**：`[root-56]`。不继承被排除的 root-57 至 root-61，避免把前五项要件错误导入本剩余类别。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 261-302 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：排除范围与成立前居留权事实共同界定类别，不拆；不并入前五项；拒绝=否。

### 3.4 `a24-p8-root-63`

> 以上居民在香港特别行政区享有居留权和有资格依照香港特别行政区法律取得载明其居留权的永久性居民身份证。

- **modality/actor**：主规范为永久性居民在香港特别行政区的实体居留权，采用 `right`，不是 `procedure`；actor 改为永久性居民，“法律”不是主体。
- **action/consequence**：action 提取“在香港特别行政区享有居留权”；consequence 完整保留“有资格依照香港特别行政区法律取得载明其居留权的永久性居民身份证”。
- **stage/conditions/exceptions/time_scope**：`stage=general`；`conditions=[]`、`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-56, root-57, root-58, root-59, root-60, root-61, root-62]`。“以上居民”总括第（一）至（六）项，root-56 为永久性居民统领句。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 303-353 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：源句含居留权与身份证资格两层。本行以 `right+consequence` 完整承载；工程层若允许新增 ID 可拆为两例，本轮不拆、不新增 ID；不与 root-64 合并；拒绝=否。medium 置信度反映 right/effect 分类及复合句拆分口径。

### 3.5 `a24-p9-root-64`

> 香港特别行政区非永久性居民为：有资格依照香港特别行政区法律取得香港居民身份证，但没有居留权的人。

- **modality/actor**：改为 `definition`；主体为非永久性居民，“法律”是取得身份证的依据。
- **action**：保留“有资格依照香港特别行政区法律取得香港居民身份证”和“但没有居留权”两项累积要件。
- **stage/conditions/exceptions/time_scope**：`stage=general`；`conditions=[]`；“没有居留权”是否定性定义要素而非例外，`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[root-55]`，即第24条首款居民总定义；不继承 root-63 的永久性居民居留权。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 354-402 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：身份证资格与没有居留权共同定义非永久性居民，不拆；不与 root-63 合并；拒绝=否。

## 4. 拆分、合并与拒绝决定

| norm_id 后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a24-p5-四-60` | 否 | 否 | 否 | 三项累积要件共同界定第（四）类永久性居民。 |
| `a24-p6-五-61` | 否 | 否 | 否 | 依赖第（四）项但界定不同子女类别，保留独立定义。 |
| `a24-p7-六-62` | 否 | 否 | 否 | 剩余类别定义，不能并入前五项。 |
| `a24-p8-root-63` | 工程层可拆，本轮不拆 | 否 | 否 | 以 right 承载居留权，consequence 承载身份证资格；不新增规范 ID。 |
| `a24-p9-root-64` | 否 | 否 | 否 | 两项要素共同界定非永久性居民，不与永久性居民规则合并。 |

## 5. 保护性校验

- 输出 [c151-micro-03.jsonl](<c151-micro-03.jsonl>) 共5行，norm_id 与输入5/5一致、顺序一致且无重复。
- 5条 `verdict=corrected`，均含完整 `corrected_template` 与 `corrected_applicability`；`corrected_quote` 均为 `null`。
- `corrected_inherited_from` 目标均存在于库存，无自继承；root-63 的7个 antecedent 与“以上居民”的总括范围对应。
- 仅写入本报告与 [c151-micro-03.jsonl](<c151-micro-03.jsonl>)；未修改 inventory、黄金集、源码或 normalized 原文。


## c151-micro-04
# c151-micro-04 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a25-p0-root-65

- verdict: corrected
- confidence: high
- evidence: ['第25条确认香港居民在法律面前一律平等，是实体权利；modality应由other改为right，actor_role由“法律”改为“香港居民”。', 'action_key删除条号，保留“在法律面前一律平等”；原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、inherited_from=[]均适当。', '依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第25条；inventory_v2对应span 0-20。原quote与normalized连续原文、inventory span及quote_sha256一致，region=main、table={}，corrected_quote=null。', '拆分/合并/拒绝：本条只有一个平等权命题，不拆；不与第26—28条的不同权利合并；拒绝=否。']

## external-audit-2c909fdd678bf17901678bf5c6680131-a26-p0-root-66

- verdict: corrected
- confidence: high
- evidence: ['第26条明确香港特别行政区永久性居民依法享有选举权和被选举权；modality应由other改为right，actor_role由“未标明”改为“香港特别行政区永久性居民”。', 'action_key删除条号，完整保留选举权和被选举权；“依法”是权利行使的法定限定，已保留在动作中，不再复述为条件。conditions=[]、exceptions=[]、time_scope=""；stage=general、inherited_from=[]。', '依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第26条；inventory_v2对应span 0-31。原quote与normalized连续原文、inventory span及quote_sha256一致，region=main、table={}，corrected_quote=null。', '拆分/合并/拒绝：选举权与被选举权主体、模态、阶段和适用条件完全相同，本条合并表达不损失规范内容，不拆；不与其他条文合并；拒绝=否。']

## external-audit-2c909fdd678bf17901678bf5c6680131-a27-p0-root-67

- verdict: corrected
- confidence: high
- evidence: ['第27条列举香港居民享有的自由和权利；modality应由other改为right，actor_role由“组织”改为“香港居民”，“组织”只是参加工会这一动作中的对象。', 'action_key删除条号并完整保留言论、新闻、出版、结社、集会、游行、示威以及组织、参加工会和罢工的全部内容；原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、inherited_from=[]。', '依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第27条；inventory_v2对应span 0-56。原quote与normalized连续原文、inventory span及quote_sha256一致，region=main、table={}，corrected_quote=null。', '拆分/合并/拒绝：本条各项自由权利具有同一主体、同一权利模态和同一适用框架，单条可无损承载；不拆、不与其他条文合并；拒绝=否。']

## external-audit-2c909fdd678bf17901678bf5c6680131-a28-p0-root-68

- verdict: corrected
- confidence: high
- evidence: ['第28条首句确认香港居民的人身自由不受侵犯，是实体权利；modality应由other改为right，actor_role由“未标明”改为“香港居民”。', 'action_key删除条号，保留“人身自由不受侵犯”；原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、inherited_from=[]。', '依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第28条；inventory_v2对应span 0-20。原quote与normalized连续原文、inventory span及quote_sha256一致，region=main、table={}，corrected_quote=null。', '拆分/合并/拒绝：本条是人身自由总括性权利，不拆；root-69及root-70/71分别承载同款后续具体保障和禁止，不与本条合并；拒绝=否。']

## external-audit-2c909fdd678bf17901678bf5c6680131-a28-p1-root-69

- verdict: corrected
- confidence: high
- evidence: ['第28条第二句确认香港居民不受任意或非法逮捕、拘留、监禁；modality应由other改为right，actor_role由“未标明”改为“香港居民”。', 'action_key已完整且无条号，可保留；原conditions“香港居民的人身自由不受侵犯”抄自上一句，属于跨句污染，清空为[]；“任意或非法”是权利保障的限定语，不是例外，exceptions=[]；time_scope=""；stage=general。', 'inherited_from原指向root-68，但本句并未明文援引或适用root-68的定义要件，前句原则不构成继承依赖，改为[]。依据：normalized第28条；inventory_v2对应span 21-41。原quote仅本句，与normalized连续原文、inventory span及quote_sha256一致，region=main、table={}，corrected_quote=null。', '拆分/合并/拒绝：逮捕、拘留、监禁三项并列保护可在一个权利命题中无损表达，不拆；不并入root-68，也不并入后两句禁止规范（库存root-70、root-71，均不在本切片）；拒绝=否。']


## c151-micro-05
# c151-micro-05 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a28-p1-root-70

- verdict: corrected
- confidence: high
- evidence: 香港基本法第28条。按规范主体、模态和动作重建，清除条号、整句自指条件及错误串联继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a28-p1-root-71

- verdict: corrected
- confidence: high
- evidence: 香港基本法第28条。按规范主体、模态和动作重建，清除条号、整句自指条件及错误串联继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a29-p0-root-72

- verdict: corrected
- confidence: high
- evidence: 香港基本法第29条。按规范主体、模态和动作重建，清除条号、整句自指条件及错误串联继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a29-p0-root-73

- verdict: corrected
- confidence: high
- evidence: 香港基本法第29条。按规范主体、模态和动作重建，清除条号、整句自指条件及错误串联继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a30-p0-root-74

- verdict: corrected
- confidence: high
- evidence: 香港基本法第30条。按规范主体、模态和动作重建，清除条号、整句自指条件及错误串联继承；原quote与normalized/inventory span逐字一致。


## c151-micro-06
# c151-micro-06 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[c151-micro-06.jsonl](<reviews/round2/norm-review/slices-compact/c151-micro-06.jsonl>) 全部 **5** 个实例，均为《中华人民共和国香港特别行政区基本法》第30条第二句、第31条及第32条首句。
- 已用 Python 按 `norm_id` 流式过滤 [inventory_v2.json](<data/semantic/inventory_v2.json>)（38,169,454 字节，未整文件载入），并按条号过滤 [normalized 文档](<data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>) 第30—32条。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告不直接覆盖本片正文条款；本片重点复核了主体错配、法源冒充主体、整句自指条件、但书作用域及阶段误标。
- 引文与元数据校验：**5/5** 原 `quote` 与 normalized 条文连续子串、inventory `span.quote` 及 `quote_sha256` 一致；5条均为 `region=main`、`table={}`，无需修正引文或表格元数据。
- 官方文本链接取自 normalized 文档登记的 `source.detail_url`：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。本轮未访问外网，未猜造法条或URL。
- 仅写入本报告及 [c151-micro-06.jsonl](<reviews/round2/norm-review/results/c151-micro-06.jsonl>)，未修改 inventory、黄金集、源码、normalized 或其他切片。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 5 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

| 置信度 | 数量 |
|---|---:|
| high | 5 |
| medium | 0 |
| low | 0 |

## 三、逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作 |
|---:|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf5c6680131-a30-p0-root-75` | external-audit-2c909fdd678bf17901678bf5c6680131 / 30 | corrected | high | prohibition / 任何部门或个人 / 以任何理由侵犯居民的通讯自由和通讯秘密 / general |
| 2 | `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-76` | external-audit-2c909fdd678bf17901678bf5c6680131 / 31 | corrected | high | right / 香港居民 / 在香港特别行政区境内迁徙的自由和移居其他国家和地区的自由 / general |
| 3 | `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-77` | external-audit-2c909fdd678bf17901678bf5c6680131 / 31 | corrected | high | right / 香港居民 / 旅行和出入境的自由 / general |
| 4 | `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-78` | external-audit-2c909fdd678bf17901678bf5c6680131 / 31 | corrected | high | permission / 有效旅行证件的持有人 / 自由离开香港特别行政区，无需特别批准 / general |
| 5 | `external-audit-2c909fdd678bf17901678bf5c6680131-a32-p0-root-79` | external-audit-2c909fdd678bf17901678bf5c6680131 / 32 | corrected | high | right / 香港居民 / 有信仰的自由 / general |

## 四、字段复核要点

1. **modality**：第30条禁止规范保留 `prohibition`；第31条迁徙/移居、旅行/出入境及第32条信仰自由改为 `right`；第31条“可自由离开……无需特别批准”改为 `permission`。
2. **actor_role**：第30条补全“任何部门或个人”；第31、32条权利/许可主体分别为“香港居民”或“有效旅行证件的持有人”，纠正“国家”“法律”“未标明”。
3. **action_key**：删除“第三十一条”“第三十二条”等条号污染和主体/例外粘连；完整保留迁徙、移居、旅行、出入境、离开及无需特别批准的内容。
4. **stage**：第30条由 `investigation` 改为 `general`；调查只是但书例外情境。其余四条 `general` 正确。
5. **conditions/exceptions**：第30条将依法检查通讯的但书移入 `exceptions`；第31条离开许可保留“持有有效旅行证件”条件和“受到法律制止”例外；其他整句自指条件清空。
6. **time_scope/inherited_from/table/quote**：五条 `time_scope=""`、`corrected_inherited_from=[]`；均无需继承其他实例。五条 `table={}`、原引文准确，`corrected_quote=null`。
7. **拆分/合并/拒绝**：五条均为有效规范，不拒绝。同一主体、同一模态、同一适用框架的并列自由/权利保留为复合命题；不同条句之间不合并。

## 五、需工程修复清单

- `external-audit-2c909fdd678bf17901678bf5c6680131-a30-p0-root-75`：模板改为 `prohibition / 任何部门或个人 / 以任何理由侵犯居民的通讯自由和通讯秘密 / general`；conditions=`[]`；exceptions=`因公共安全和追查刑事犯罪的需要，由有关机关依照法律程序对通讯进行检查`；time_scope=`""`；inherited_from=`[]`。
- `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-76`：模板改为 `right / 香港居民 / 在香港特别行政区境内迁徙的自由和移居其他国家和地区的自由 / general`；conditions=`[]`；exceptions=`[]`；time_scope=`""`；inherited_from=`[]`。
- `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-77`：模板改为 `right / 香港居民 / 旅行和出入境的自由 / general`；conditions=`[]`；exceptions=`[]`；time_scope=`""`；inherited_from=`[]`。
- `external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-78`：模板改为 `permission / 有效旅行证件的持有人 / 自由离开香港特别行政区，无需特别批准 / general`；conditions=`持有有效旅行证件`；exceptions=`受到法律制止`；time_scope=`""`；inherited_from=`[]`。
- `external-audit-2c909fdd678bf17901678bf5c6680131-a32-p0-root-79`：模板改为 `right / 香港居民 / 有信仰的自由 / general`；conditions=`[]`；exceptions=`[]`；time_scope=`""`；inherited_from=`[]`。

## 六、需仲裁清单

- 无。五条规范语义、主体、但书及粒度判断均有明确条文依据，置信度均为 high。

## 七、逐条证据

### external-audit-2c909fdd678bf17901678bf5c6680131-a30-p0-root-75

- verdict: `corrected`
- confidence: `high`
- official_url: https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131
- 第30条第二句是通讯自由和通讯秘密的禁止规范，modality=prohibition正确；施为主体是“任何部门或个人”，原actor=个人遗漏“任何部门”。action_key完整，保留“以任何理由”的禁止范围。
- stage应为general：调查仅是但书中依法检查通讯的例外情境，不是禁止规范的作用阶段。conditions清空；将“因公共安全和追查刑事犯罪的需要，由有关机关依照法律程序对通讯进行检查”移入exceptions；time_scope=""、priority=""、inherited_from=[]。
- 依据：normalized 第30条；inventory_v2对应span 26-92。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
- 拆分/合并/拒绝：不拆；不与同条root-74的通讯自由权利确认句合并；拒绝=否。

### external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-76

- verdict: `corrected`
- confidence: `high`
- official_url: https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131
- 第31条首句确认香港居民的迁徙自由和移居自由，modality应由other改为right，actor_role应由国家改为香港居民；action_key删除条号并完整保留两项自由。
- 原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、priority=""、inherited_from=[]均适当。
- 依据：normalized 第31条；inventory_v2对应span 0-41。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
- 拆分/合并/拒绝：迁徙与移居两项自由具有同一主体、同一权利模态和同一适用框架，单条可无损承载，不拆；不与root-77的旅行出入境自由或root-78的离开许可合并；拒绝=否。

### external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-77

- verdict: `corrected`
- confidence: `high`
- official_url: https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131
- 第31条第二句确认香港居民的旅行和出入境自由，modality应由other改为right，actor_role应由国家改为香港居民；action_key删除主体重复，保留完整自由内容。
- 原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、priority=""、inherited_from=[]均适当。
- 依据：normalized 第31条；inventory_v2对应span 41-56。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
- 拆分/合并/拒绝：旅行与出入境自由并列于同一权利命题，不拆；不与root-76或root-78合并；拒绝=否。

### external-audit-2c909fdd678bf17901678bf5c6680131-a31-p0-root-78

- verdict: `corrected`
- confidence: `high`
- official_url: https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131
- 第31条第三句以“可自由离开……无需特别批准”配置离开香港特别行政区的许可，modality应由other改为permission；actor_role应为有效旅行证件的持有人，原“法律”只是例外依据而非主体。
- action_key删除主体和例外粘连，保留“自由离开香港特别行政区，无需特别批准”；conditions只保留持有有效旅行证件，exceptions保留受到法律制止；stage=general、time_scope=""、priority=""、inherited_from=[]。
- 依据：normalized 第31条；inventory_v2对应span 56-96。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
- 拆分/合并/拒绝：“无需特别批准”是同一离开许可的规范内容，不另拆；不与root-77的旅行出入境自由合并；拒绝=否。

### external-audit-2c909fdd678bf17901678bf5c6680131-a32-p0-root-79

- verdict: `corrected`
- confidence: `high`
- official_url: https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131
- 第32条首句确认香港居民的信仰自由，modality应由other改为right，actor_role应由未标明改为香港居民；action_key删除条号，保留“有信仰的自由”。
- 原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、priority=""、inherited_from=[]均适当。
- 依据：normalized 第32条；inventory_v2对应span 0-17。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
- 拆分/合并/拒绝：不拆；不与同条第二款root-80的宗教信仰及宗教活动自由合并，root-80不在本切片；拒绝=否。


## c151-micro-07
# c151-micro-07 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a32-p1-root-80

- verdict: corrected
- confidence: high
- evidence: 香港基本法第32条。主体为香港居民，模态为right；清除条号、整句自指条件和无关继承，保留该项自由/诉讼权利。原quote与normalized及inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a33-p0-root-81

- verdict: corrected
- confidence: high
- evidence: 香港基本法第33条。主体为香港居民，模态为right；清除条号、整句自指条件和无关继承，保留该项自由/诉讼权利。原quote与normalized及inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a34-p0-root-82

- verdict: corrected
- confidence: high
- evidence: 香港基本法第34条。主体为香港居民，模态为right；清除条号、整句自指条件和无关继承，保留该项自由/诉讼权利。原quote与normalized及inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a35-p0-root-83

- verdict: corrected
- confidence: high
- evidence: 香港基本法第35条。主体为香港居民，模态为right；清除条号、整句自指条件和无关继承，保留该项自由/诉讼权利。原quote与normalized及inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a35-p1-root-84

- verdict: corrected
- confidence: high
- evidence: 香港基本法第35条。主体为香港居民，模态为right；清除条号、整句自指条件和无关继承，保留该项自由/诉讼权利。原quote与normalized及inventory span逐字一致。


## c151-micro-08
# c151-micro-08 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a36-p0-root-85

- verdict: corrected
- confidence: high
- evidence: 香港基本法第36条。重建主体、模态、动作及例外，清除条号和整句自指条件；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a36-p0-root-86

- verdict: corrected
- confidence: high
- evidence: 香港基本法第36条。重建主体、模态、动作及例外，清除条号和整句自指条件；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a37-p0-root-87

- verdict: corrected
- confidence: high
- evidence: 香港基本法第37条。重建主体、模态、动作及例外，清除条号和整句自指条件；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a38-p0-root-88

- verdict: corrected
- confidence: high
- evidence: 香港基本法第38条。重建主体、模态、动作及例外，清除条号和整句自指条件；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a39-p0-root-89

- verdict: corrected
- confidence: high
- evidence: 香港基本法第39条。重建主体、模态、动作及例外，清除条号和整句自指条件；原quote与normalized/inventory span逐字一致。


## c151-micro-09
# c151-micro-09 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a39-p1-root-90

- verdict: corrected
- confidence: high
- evidence: 香港基本法第39条。重建主体、模态、动作及例外，清除条号和整句自指条件；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a39-p1-root-91

- verdict: corrected
- confidence: high
- evidence: 香港基本法第39条。重建主体、模态、动作及例外，清除条号和整句自指条件；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a40-p0-root-92

- verdict: corrected
- confidence: high
- evidence: 香港基本法第40条。重建主体、模态、动作及例外，清除条号和整句自指条件；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a41-p0-root-93

- verdict: corrected
- confidence: high
- evidence: 香港基本法第41条。重建主体、模态、动作及例外，清除条号和整句自指条件；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a42-p0-root-94

- verdict: corrected
- confidence: high
- evidence: 香港基本法第42条。重建主体、模态、动作及例外，清除条号和整句自指条件；原quote与normalized/inventory span逐字一致。


## c151-micro-10
# c151-micro-10 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c151-micro-10.jsonl](<../slices-compact/c151-micro-10.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第43条两款、第44条及第45条两款。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)（`schema_version=3`）。使用 Python 以 64 KiB 分块流式扫描，仅按5个 `norm_id` 命中的规范对象执行对象级 `raw_decode`，未整读约38 MB的库存 JSON；**5/5唯一命中**。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。同样以 Python 流式按 `number=43/44/45` 提取条文对象，只读取第43—45条，未整读 normalized 文档。
- 机械核验：5/5 compact 的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from 与 inventory 对应字段一致；5/5 原 quote 均为 normalized 对应条文的连续原文，并与 inventory span、顶层 `quote_sha256` 一致；5/5 均为 `region=main`、`table={}`。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 与 normalized 元数据 `source.detail_url` 一致；本轮以仓内 `version=2026-12-10` 的 normalized 文本为复核基准，未导入外部后续变化。
- 判定口径：宪法地位和任职资格用 `definition`；宪法负责义务用 `duty`；产生与任命用 `procedure`；规定原则和目标用 `purpose`。条号不进入动作，整句自指不作为条件；资格要件、程序依据、目标条件分别归位；无明示前款依赖时不虚构继承。

## 二、总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=3，medium=2，low=0。5条均给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`；原引文全部准确，`corrected_quote` 均为 `null`。

### 关键发现

1. **宪法地位误标**：第43条第1款“首长／代表”地位应由 `other` 改为 `definition`，主体落到香港特别行政区行政长官。
2. **负责义务误标**：第43条第2款是行政长官的宪法负责义务，应由 `procedure/政府` 改为 `duty/香港特别行政区行政长官`。
3. **资格定义未结构化**：第44条应由 `other/公民` 改为 `definition/香港特别行政区行政长官`，四项累积资格分列；时间范围由“二十年”改为“连续满二十年”。
4. **产生任命程序泛化**：第45条第1款应由 `other/政府` 改为 `procedure`，恢复本地产生与中央任命两个环节的复合主体。
5. **目标条款误标**：第45条第2款应由 `other` 改为 `purpose`，把实际情况、循序渐进原则放入条件，把普选目标放入 consequence，并继承 root-98。
6. **引文与表格无缺陷**：5/5 quote、span、SHA-256 均通过核验；5/5 非表格，`table={}` 保持。

## 三、逐条裁定

下表 norm_id 省略共同前缀 `external-audit-2c909fdd678bf17901678bf5c6680131-`；完整字段见 [c151-micro-10.jsonl](<c151-micro-10.jsonl>)。

| # | norm_id 后缀 | verdict | modality | actor_role | stage | time_scope | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|
| 1 | `a43-p0-root-95` | corrected | definition | 香港特别行政区行政长官 | general | 空 | 无 | high |
| 2 | `a43-p1-root-96` | corrected | duty | 香港特别行政区行政长官 | general | 空 | 无 | high |
| 3 | `a44-p0-root-97` | corrected | definition | 香港特别行政区行政长官 | general | 连续满二十年 | 无 | high |
| 4 | `a45-p0-root-98` | corrected | procedure | 香港特别行政区、中央人民政府 | general | 空 | 无 | medium |
| 5 | `a45-p1-root-99` | corrected | purpose | 未标明 | general | 最终 | root-98 | medium |

### 3.1 `a43-p0-root-95`：第43条第1款首长与代表地位

> 第四十三条　香港特别行政区行政长官是香港特别行政区的首长，代表香港特别行政区。

- **modality/actor**：改为 `definition`；主体是香港特别行政区行政长官，不是“未标明”。
- **action**：删除“第四十三条”，保留“首长”地位与“代表香港特别行政区”两项完整内容。
- **stage/conditions/exceptions/time_scope**：`stage=general`；定义内容进入 action，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本款独立界定地位，不依赖同条第二款负责义务。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 0–39 及 SHA-256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：首长地位与代表职能共同构成同一宪法地位界定，不拆；不与负责义务或任职资格合并；拒绝=否。

### 3.2 `a43-p1-root-96`：第43条第2款宪法负责义务

> 香港特别行政区行政长官依照本法的规定对中央人民政府和香港特别行政区负责。

- **modality/actor**：改为 `duty`；主体为香港特别行政区行政长官，不是泛称“政府”。
- **action**：保留“依照本法的规定对中央人民政府和香港特别行政区负责”，无条号残片。
- **stage/conditions/exceptions/time_scope**：`stage=general`；条件只保留“依照本法的规定”；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本款主体和动作完整，无需继承地位定义 root-95。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 40–76 及 SHA-256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：两个负责对象共享同一义务主体与负责动作，不拆；不与 root-95 或第44条资格合并；拒绝=否。

### 3.3 `a44-p0-root-97`：第44条任职资格

> 第四十四条　香港特别行政区行政长官由年满四十周岁，在香港通常居住连续满二十年并在外国无居留权的香港特别行政区永久性居民中的中国公民担任。

- **modality/actor**：改为 `definition`；主体为受资格规则约束的香港特别行政区行政长官，不是泛称“公民”。
- **action**：`action_key` 为“担任香港特别行政区行政长官”；`action_text` 保留完整资格句。
- **conditions**：分列“年满四十周岁”“在香港通常居住连续满二十年”“在外国无居留权”“是香港特别行政区永久性居民中的中国公民”四项累积要件。
- **exceptions/time_scope**：无外国居留权是否定性资格要件，不是例外，`exceptions=[]`；年龄门槛不进入 `time_scope`，期间修正为“连续满二十年”；`stage=general`。
- **inherited_from**：`[]`。本条没有明示前款依赖。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 0–68 及 SHA-256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：四项要件共同界定同一任职资格，不拆；不与第43条地位/负责义务或第45条产生任命程序合并；拒绝=否。

### 3.4 `a45-p0-root-98`：第45条第1款产生与任命

> 第四十五条　香港特别行政区行政长官在当地通过选举或协商产生，由中央人民政府任命。

- **modality/actor**：改为 `procedure`；主体由过泛的“政府”改为“香港特别行政区、中央人民政府”，对应本地产生和中央任命两个环节。
- **action**：删除条号并补足对象，完整保留“在当地通过选举或协商产生”和“由中央人民政府任命”。
- **stage/conditions/exceptions/time_scope**：`stage=general`；地点与产生方式已进入动作，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本款是第45条程序主干。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 0–40 及 SHA-256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：两个环节主体、动作不同，工程层宜拆为两例；受本轮一行一ID、不新增规范ID约束，本行以复合 `procedure` 完整承载，故 confidence=medium。不与 root-99 的目标原则合并；拒绝=否。

### 3.5 `a45-p1-root-99`：第45条第2款产生办法原则与普选目标

> 行政长官的产生办法根据香港特别行政区的实际情况和循序渐进的原则而规定，最终达至由一个有广泛代表性的提名委员会按民主程序提名后普选产生的目标。

- **modality/actor**：改为 `purpose`；条文未明示具体行为人，actor 保留“未标明”，不虚构成政府单主体义务。
- **action/consequence**：`action_key` 为“规定行政长官的产生办法”；`action_text` 保留全句；consequence 完整承载广泛代表性提名委员会、民主程序提名后普选的目标。
- **conditions/time_scope**：条件仅保留“根据香港特别行政区的实际情况”和“循序渐进”；`time_scope="最终"` 表示目标终点而非固定期限；`stage=general`；`exceptions=[]`；`priority=""`。
- **inherited_from**：`[root-98]`，承接同条产生任命程序语境。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 41–111 及 SHA-256 一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：规定原则与最终目标可由工程层后续拆分；本行以 `purpose+conditions+consequence` 无损承载，不新增ID。不得与 root-98 合并，因为目标原则不是产生任命动作；拒绝=否。medium 反映 purpose 映射、复合句粒度及“最终”的时间字段口径。

## 四、拆分、合并与拒绝决定

| norm_id 后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a43-p0-root-95` | 否 | 否 | 否 | 首长地位与代表职能共同构成宪法地位定义。 |
| `a43-p1-root-96` | 否 | 否 | 否 | 两个负责对象共享同一义务主体和动作。 |
| `a44-p0-root-97` | 否 | 否 | 否 | 四项资格要件共同界定任职资格。 |
| `a45-p0-root-98` | 工程层可拆，本轮不拆 | 否 | 否 | 本地产生与中央任命以复合 procedure 承载，不新增ID。 |
| `a45-p1-root-99` | 工程层可拆，本轮不拆 | 否 | 否 | 规定原则与普选目标以 purpose+consequence 承载。 |

- **拒绝0条**：5条均有独立规范内容，不是纯标题、纯日期或重复噪声。
- **跨条合并0组**：地位、负责义务、任职资格、产生任命程序、目标原则分属不同规范层，不能合并。
- **拆分建议2处**：root-98 的产生/任命、root-99 的规定原则/目标均为工程粒度问题；本轮不新增规范ID。

## 五、需工程修复清单

1. 将 root-95、root-97 的 modality 从 `other` 改为 `definition`，并分别恢复主体“香港特别行政区行政长官”。
2. 将 root-96 从 `procedure/政府` 改为 `duty/香港特别行政区行政长官`，条件只保留“依照本法的规定”。
3. 将 root-97 的四项资格结构化，删除整句自指条件，time_scope 改为“连续满二十年”。
4. 将 root-98 改为 `procedure`，主体改为“香港特别行政区、中央人民政府”，动作去条号并保留两个程序环节。
5. 将 root-99 改为 `purpose`，动作提取“规定行政长官的产生办法”，普选目标移入 consequence，并补 root-98 继承。
6. 保留原 quote、span、`region=main` 和 `table={}`；不要因模板文字去编号而改动原文引文。

## 六、需仲裁清单与限制

- **需法律仲裁：0条。** 5条均可由基本法第43—45条文本确定。
- **建模口径待汇总层确认：2条。** root-98 的复合程序是否新增拆分实例；root-99 的 purpose 映射、复合句表示及“最终”是否作为 time_scope。两者不影响本轮流式语义修正。
- 本片仅复核分配的5个实例，不推断全库缺陷率，也不对第45条第3款附件一适用指引等其他实例作裁决。
- 本轮只写本报告与 [c151-micro-10.jsonl](<c151-micro-10.jsonl>)；未修改 inventory、normalized、黄金集、源码或 Lean 文件。

## 七、保护性校验

- JSONL 共5行，norm_id 与输入5/5一致、顺序一致且无重复。
- 5条 `verdict=corrected`，均含完整 `corrected_template`、`corrected_applicability`、`corrected_inherited_from`、`confidence`、`evidence` 和 `official_url`。
- `corrected_quote` 均为 `null`；所有非空继承目标 root-98 存在且无自继承。
- 所有条件 scope 使用 inventory 已核验的 span key；5条原 quote 的 SHA-256 均与 inventory 顶层 `quote_sha256` 一致。


## c151-micro-11
# c151-micro-11 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：[c151-micro-11.jsonl](<../slices-compact/c151-micro-11.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第45条第二款、第46条、第47条两款及第48条引言。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。按任务要求使用 Python `JSONDecoder` 分块流式处理，仅对命中的5个 `norm_id` 执行对象级解析，未整读约38 MB的库存JSON。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。Python按文档ID定位后仅提取第43—49条作为上下文，其中本片实际使用第45—48条。
- 官方法源：[国家法律法规数据库：中华人民共和国香港特别行政区基本法](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL取自normalized元数据；本轮以仓内2026-12-10版本为准。
- 程序核验：5/5实例与库存唯一匹配；compact的modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from、region和table均与库存一致；5/5原quote均为normalized对应条文的连续原文，并与库存span及`quote_sha256`一致；5/5均为`region=main`、`table={}`。
- 判定口径：法源指定/转致规则无行为主体时保留“未标明”；任期与连任上限按`definition`表达；强制职责用`duty`；职权清单主干用`power`。条件删除整句自指和“下列”占位；仅在同一条文存在真实语境依赖时保留继承。

## 2. 总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=4，medium=1，low=0。5条均给出完整`corrected_template`、`corrected_applicability`和`corrected_inherited_from`；原引文均准确，`corrected_quote`均为`null`。

修正后模态分布：`other=1`、`definition=1`、`duty=2`、`power=1`。修正后阶段分布：`general=4`、`decision=1`。

### 关键发现

1. **法源指定句错绑政府**：第45条第二款没有“政府”这一行为主体，“附件一”是规范来源，不是行为人。
2. **任期定义被泛化为other**：第46条应改为`definition`，主体为香港特别行政区行政长官，并去除条号。
3. **义务主体遗漏**：第47条两款的义务主体均是香港特别行政区行政长官；第二款“应”表明`duty`，不是`other`。
4. **条件自指与错误继承**：第47条第二款原条件复述整句，且无必要继承前款廉洁奉公义务；修正后仅保留“就任时”，继承清空。
5. **职权主干模态过泛**：第48条引言是行政长官职权配置主干，应为`power`，不能保留“下列”作为适用条件。

## 3. 逐条裁定

下表norm_id省略共同前缀`external-audit-2c909fdd678bf17901678bf5c6680131-`；完整字段见[c151-micro-11.jsonl](<c151-micro-11.jsonl>)。

| # | norm_id后缀 | 条/款 | verdict | modality | actor_role | stage | time_scope | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | `a45-p2-root-100` | 45/2 | corrected | other | 未标明 | general | 空 | 空 | high |
| 2 | `a46-p0-root-101` | 46 | corrected | definition | 香港特别行政区行政长官 | general | 五年 | 空 | high |
| 3 | `a47-p0-root-102` | 47/1 | corrected | duty | 香港特别行政区行政长官 | general | 空 | 空 | high |
| 4 | `a47-p1-root-103` | 47/2 | corrected | duty | 香港特别行政区行政长官 | decision | 就任时 | 空 | medium |
| 5 | `a48-p0-root-104` | 48引言 | corrected | power | 香港特别行政区行政长官 | general | 空 | 空 | high |

### 3.1 `a45-p2-root-100`

> 行政长官产生的具体办法由附件一《香港特别行政区行政长官的产生办法》规定。

- **modality/actor**：保留`other`，作为法源指定/转致性规则；`actor_role`由“政府”改为“未标明”。“行政长官”是产生办法的对象，“附件一”是规范来源，均非行为人。
- **action**：`action_key`保留完整转致内容，`action_text`保持原句，不添加不存在的政府行为。
- **stage/conditions/exceptions/time_scope**：`stage=general`；删除整句自指条件，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本句独立指定具体办法的法源，不需要继承第45条前两款。
- **table/quote**：`table={}`；原quote与normalized第45条、库存span 112-148及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆；没有独立行为或独立要件。不与其他款合并；不拒绝。若schema另设`reference`模态可后续细化，但本轮不改作政府义务。

### 3.2 `a46-p0-root-101`

> 第四十六条　香港特别行政区行政长官任期五年，可连任一次。

- **modality/actor**：`other`改为`definition`；主体由“未标明”改为“香港特别行政区行政长官”。
- **action**：去除条号，`action_key="任期五年，可连任一次"`，完整保留任期和连任上限。
- **stage/conditions/exceptions/time_scope**：`stage=general`；`conditions=[]`；`exceptions=[]`；`time_scope="五年"`。“一次”是连任次数上限，不写入期间字段。
- **inherited_from**：`[]`。本条独立规定行政长官任期。
- **table/quote**：`table={}`；原quote与normalized第46条、库存span 0-28及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆。任期与连任上限具有同一主体、同一任职规则，以复合action无损承载；不与其他条合并；不拒绝。

### 3.3 `a47-p0-root-102`

> 第四十七条　香港特别行政区行政长官必须廉洁奉公、尽忠职守。

- **modality/actor**：`duty`正确；“必须”是义务模态。`actor_role`由“未标明”补为“香港特别行政区行政长官”。
- **action**：`action_key="廉洁奉公、尽忠职守"`准确；`action_text`补足主体和“必须”。
- **stage/conditions/exceptions/time_scope**：`stage=general`；`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本款是独立的一般廉洁义务。
- **table/quote**：`table={}`；原quote与normalized第47条、库存span 0-29及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆。“廉洁奉公”与“尽忠职守”是同一主体的并列义务；不与第二款财产申报义务合并；不拒绝。

### 3.4 `a47-p1-root-103`

> 行政长官就任时应向香港特别行政区终审法院首席法官申报财产，记录在案。

- **modality/actor**：`other`改为`duty`；`actor_role`补为“香港特别行政区行政长官”。
- **action**：`action_key="向香港特别行政区终审法院首席法官申报财产，记录在案"`，删除整句自指。“记录在案”作为同一申报程序的后续环节保留，不虚造记录机关。
- **stage/conditions/exceptions/time_scope**：`stage=decision`，归入就任程序；`conditions=[{"text":"就任时","polarity":"positive",...}]`；`time_scope="就任时"`；`exceptions=[]`。
- **inherited_from**：原指向`a47-p0-root-102`，但本款主体和义务均明示，与前款廉洁奉公义务无文本依赖，修正为`[]`。
- **table/quote**：`table={}`；原quote与normalized第47条、库存span 30-64及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆、不合并、不拒绝。申报与记录在案作为连续程序环节保留；medium主要反映就任程序的`stage`归类。

### 3.5 `a48-p0-root-104`

> 第四十八条　香港特别行政区行政长官行使下列职权：

- **modality/actor**：`other`改为`power`；`actor_role`补为“香港特别行政区行政长官”。
- **action**：去除条号，`action_key="行使下列职权"`，保留职权清单主干。
- **stage/conditions/exceptions/time_scope**：`stage=general`。十三项职权包含多种程序阶段，不宜把主干统一标为`execution`；删除“下列”占位，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：`[]`。本条是职权主干，无前款继承。
- **table/quote**：`table={}`；原quote与normalized第48条、库存span 0-24及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆。引言是独立权力配置主干，十三项职权已另为实例；不合并入任何分项；不拒绝。

## 4. 拆分、合并与拒绝决定

| norm_id后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a45-p2-root-100` | 否 | 否 | 否 | 法源指定规则独立保留，无行为主体可拆。 |
| `a46-p0-root-101` | 否 | 否 | 否 | 任期与连任上限以复合定义action承载。 |
| `a47-p0-root-102` | 否 | 否 | 否 | 两项廉洁义务并列，不拆、不与财产申报合并。 |
| `a47-p1-root-103` | 否 | 否 | 否 | 申报与记录在案为连续程序环节；清除无效继承。 |
| `a48-p0-root-104` | 否 | 否 | 否 | 保留职权主干，与十三项分项形成上下层结构。 |

本片没有需要新增的`additional_norms`，也没有需要删除的伪规范。

## 5. 保护性校验

- 输出[c151-micro-11.jsonl](<c151-micro-11.jsonl>)共5行，norm_id与输入5/5一致、顺序一致且无重复。
- 每行均含`norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 5条`verdict=corrected`，均含完整修正模板和适用字段；`corrected_quote`均为`null`。
- `corrected_inherited_from`均为`[]`，不存在自继承或无效目标。
- 仅写入本报告和[c151-micro-11.jsonl](<c151-micro-11.jsonl>)；未修改inventory、黄金集、源码或normalized原文。


## c151-micro-12
# c151-micro-12 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：[c151-micro-12.jsonl](<../slices-compact/c151-micro-12.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第48条第（一）至（四）项及预算案、备案复合段。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。按任务要求使用 Python 分块扫描精确 `{"id":"<norm_id>"}` 偏移，仅对命中的5个目标对象及继承上下文 `a48-p0-root-104` 解码128 KiB窗口；未整读约38 MB的库存JSON。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。Python按文档ID定位后提取第47—49条上下文，实际裁定使用第48条；版本 `2026-12-10`，官方状态“有效”。
- 官方法源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL与normalized元数据 `source.detail_url` 一致。
- 机械核验：5/5目标ID唯一命中；compact字段与库存一致；5/5原quote均为normalized第48条连续原文，span及 `quote_sha256` 复算一致；5/5均为 `region=main`、`table={}`。
- 裁定口径：第48条引言“香港特别行政区行政长官行使下列职权”同时统领本片五项，故分项主体补为行政长官、模态统一为 `power`，并继承引言 `root-104`；阶段按具体动作区分，不把“执行法律”与“签署/公布/备案”混为一谈。

## 2. 总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：`high=4`、`medium=1`、`low=0`。5条均给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`。原引文本身均准确；唯 `root-108` 因拆分需要将主实例引文收窄至第一分句，故其 `corrected_quote` 非空，其余4条均为 `null`。

修正后主实例模态：`power=5`；阶段：`general=1`、`execution=1`、`decision=3`。另有1个 `additional_norms` 建议实例，模态为 `power`、阶段为 `record_review`。

| # | norm_id后缀 | 条/项 | verdict | modality | actor_role | stage | conditions | exceptions | time_scope | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `a48-p1-一-105` | 48/（一） | corrected | power | 香港特别行政区行政长官 | general | [] | [] | 空 | root-104 | high |
| 2 | `a48-p2-二-106` | 48/（二） | corrected | power | 香港特别行政区行政长官 | execution | [] | [] | 空 | root-104 | high |
| 3 | `a48-p3-三-107` | 48/（三）前段 | corrected | power | 香港特别行政区行政长官 | decision | [] | [] | 空 | root-104 | high |
| 4 | `a48-p4-root-108` | 48/（三）后段 | corrected；拆分 | power | 香港特别行政区行政长官 | decision | [] | [] | 空 | root-104 | medium |
| 5 | `a48-p5-四-109` | 48/（四） | corrected | power | 香港特别行政区行政长官 | decision | [] | [] | 空 | root-104 | high |

## 3. 逐条裁定

### 3.1 `a48-p1-一-105`

> （一）领导香港特别行政区政府；

- **modality/actor**：`other/政府` 改为 `power/香港特别行政区行政长官`。引言已明定职权主体和权力框架，“政府”是领导对象，不是本条主体。
- **action**：`action_key="领导香港特别行政区政府"`，`action_text="香港特别行政区行政长官领导香港特别行政区政府。"`，去除项号“一”。
- **stage/conditions/exceptions/time_scope**：`stage=general`；删除“下列”占位，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：由 `[]` 补为 `[root-104]`。分项不能脱离“行使下列职权”的引言独立解释。
- **table/quote**：`table={}`；原quote准确，span 25-40，SHA-256为 `400de54e0dce8af9ae1cf9a40bc6c7e3c67ff0198910f251db33f2be172c49c4`，`corrected_quote=null`。
- **拆分/合并/拒绝**：单一领导职权，不拆；不与其他分项合并；不拒绝。

### 3.2 `a48-p2-二-106`

> （二）负责执行本法和依照本法适用于香港特别行政区的其他法律；

- **modality/actor**：`procedure/法律` 改为 `power/香港特别行政区行政长官`。“法律”是执行对象，不是程序主体。
- **action**：`action_key="负责执行本法和依照本法适用于香港特别行政区的其他法律"`，完整保留两类法律及“依照本法适用于香港特别行政区”的限定，去除项号“二”。
- **stage/conditions/exceptions/time_scope**：`stage=execution` 正确；原conditions复述整句，清为 `[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：补 `[root-104]`。
- **table/quote**：`table={}`；原quote准确，span 41-71，SHA-256为 `08fce6b7396c8bf3bda48b688b7a9ea094dd66d631f989e34e3f9d1656e0a9f6`，`corrected_quote=null`。
- **拆分/合并/拒绝**：两类法律是同一执行职权的对象范围，不拆；不与其他项合并；不拒绝。

### 3.3 `a48-p3-三-107`

> （三）签署立法会通过的法案，公布法律；

- **modality/actor**：`other/法律` 改为 `power/香港特别行政区行政长官`。
- **action**：`action_key="签署立法会通过的法案，公布法律"`，`action_text="香港特别行政区行政长官签署立法会通过的法案，公布法律。"`，去除项号“三”，完整保留签署与公布两个动作。
- **stage/conditions/exceptions/time_scope**：现有枚举无 `legislation`，签署、公布属于法案处理的决定环节，`stage` 由 `execution` 改为 `decision`。原conditions整句自指，清为 `[]`；“立法会通过”已作为法案限定保留在action中；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：补 `[root-104]`。
- **table/quote**：`table={}`；原quote准确，span 72-91，SHA-256为 `794e3979e3c384885b4e7b9d010e0d11a205a951f50bbb752aef048a556ee5db`，`corrected_quote=null`。
- **拆分/合并/拒绝**：两动作主体、权力模态和决定阶段相同且直接衔接，以复合action无损承载，不拆；不与 `root-108` 的预算案动作合并；不拒绝。

### 3.4 `a48-p4-root-108`

> 签署立法会通过的财政预算案，将财政预算、决算报中央人民政府备案；

- **modality/actor**：`procedure/政府` 改为 `power/香港特别行政区行政长官`。本段承接第（三）项，主体仍是行政长官。
- **action/stage拆分**：签署预算案是决定环节，报送备案是 `record_review` 环节，不能用一个 `execution` 模板准确覆盖。主实例保留 `action_key="签署立法会通过的财政预算案"`、`stage=decision`；第二动作以 `additional_norms` 新增 `power/record_review` 实例，动作为“将财政预算、决算报中央人民政府备案”。
- **conditions/exceptions/time_scope**：主实例和新增实例均为 `conditions=[]`、`exceptions=[]`、`time_scope=""`。原conditions复述整句，删除；“立法会通过”保留在签署动作中。
- **inherited_from**：主实例与新增实例均继承 `[root-104]`。第二动作不继承签署动作作为前提，因为原文未作这种条件依赖。
- **table/quote**：均为 `region=main`、`table={}`。原整句span 92-124及SHA-256 `314a3832ddf1339ca86a0d5a8b025ccb38829fdb7f29475fce8fad804cbdf716` 核验一致；主实例 `corrected_quote="签署立法会通过的财政预算案，"`，新span 92-106，SHA-256为 `a9fc4860c00931da179aeaa53827036cc059e11f54418a491898b7d2a8fba828`；新增实例quote为“将财政预算、决算报中央人民政府备案；”，span 106-124，SHA-256为 `e879f02892f7381a4e269fa370746a82b25fd8584cd79c11790c3ec4d01ebe78`。
- **拆分/合并/拒绝**：拆分为两个规范；不与 `root-107` 合并；不拒绝。`medium` 主要反映现有stage枚举无预算专类，以及新增实例需工程汇总器支持。

### 3.5 `a48-p5-四-109`

> （四）决定政府政策和发布行政命令；

- **modality/actor**：`procedure/政府` 改为 `power/香港特别行政区行政长官`。
- **action**：`action_key="决定政府政策和发布行政命令"`，`action_text="香港特别行政区行政长官决定政府政策和发布行政命令。"`，去除项号“四”。
- **stage/conditions/exceptions/time_scope**：`stage` 由 `execution` 改为 `decision`；删除“下列”占位，`conditions=[]`；`exceptions=[]`；`time_scope=""`。
- **inherited_from**：补 `[root-104]`。
- **table/quote**：`table={}`；原quote准确，span 125-142，SHA-256为 `933e43759e812c8eeaaa3cfe85f66c00b41ca311c213409401b8b69c1029484a`，`corrected_quote=null`。
- **拆分/合并/拒绝**：两动作同一主体、权力模态和决定阶段，不拆；不与其他项合并；不拒绝。

## 4. 拆分、合并与拒绝决定

| norm_id后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a48-p1-一-105` | 否 | 否 | 否 | 单一领导职权。 |
| `a48-p2-二-106` | 否 | 否 | 否 | 两类法律共享同一执行职权。 |
| `a48-p3-三-107` | 否 | 否 | 否 | 签署与公布为同主体、同模态、同阶段的连续动作。 |
| `a48-p4-root-108` | 是，新增1例 | 否 | 否 | 签署预算案为 `decision`，报送备案为 `record_review`。 |
| `a48-p5-四-109` | 否 | 否 | 否 | 政策决定与命令发布共享决定阶段。 |

本片无跨实例合并建议，无需拒绝的伪规范。新增实例完整写入 `root-108` 的 `additional_norms`，未直接修改库存。

## 5. 需工程修复清单

1. 应用5条 `corrected_template` 与 `corrected_applicability`，并将5条 `inherited_from` 设为 `[root-104]`。
2. 对 `root-108` 应用 `corrected_quote`，将主实例span收窄为92-106；加入 `additional_norms[0]`，span为106-124。
3. 汇总/应用时应重算被改动引文的 `quote_sha256`；现有 `apply_norm_review_corrections.py` 已按新quote重算主实例哈希，新增实例哈希已在本JSONL给出。
4. **依赖父实例修正**：`root-104` 的库存模板仍为 `other/未标明`。本片继承目标ID不变，但需与 `c151-micro-11` 对 `root-104` 的 `power/香港特别行政区行政长官` 修正一并落地，避免继承指向未修正的语义主干。
5. 无需修改table；5个主实例及新增实例均非表格规范，`table={}`。

## 6. 需仲裁清单

- **法律仲裁：无。** 5条均有明确规范内容，无需 `needs_legal_review` 或 `rejected`。
- **工程口径仲裁1项**：`root-108` 的拆分需要汇总器保留 `additional_norms`。若项目不允许新增实例，则应保留复合 `power` 模板并增加多阶段表示，不能继续用单一 `execution` 掩盖签署与备案两个阶段；本轮已提供可直接落地的拆分实例。

## 7. 保护性校验与边界

- 输出[c151-micro-12.jsonl](<c151-micro-12.jsonl>)共5行，norm_id与输入5/5一致、顺序一致且无重复。
- 每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`；仅 `root-108` 额外含 `additional_norms`。
- 5条均为 `corrected`；4条 `corrected_quote=null`，`root-108` 的收窄引文已按normalized连续原文核对。
- 仅写入本报告和[c151-micro-12.jsonl](<c151-micro-12.jsonl>)；未修改inventory、normalized、黄金集、源码或Lean文件。


## c151-micro-13
# c151-micro-13 规范实例复核报告

## 1. 范围、依据与方法

- 复核对象：[c151-micro-13.jsonl](<../slices-compact/c151-micro-13.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第48条第（五）项的两个分句及第（六）至（八）项。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。使用 Python 分块流式扫描，仅对命中的5个 `norm_id` 及职权主干 `a48-p0-root-104` 执行对象级解析，未整读约38 MB的库存 JSON；**5/5唯一命中**。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。Python 按文档 ID 定位后仅提取第47—49条作为上下文，本片实际使用第48条全文。
- 官方法源：[国家法律法规数据库：中华人民共和国香港特别行政区基本法](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 与 normalized 元数据 `source.detail_url` 一致；本轮以仓内 `version=2026-12-10` 的 normalized 文本为复核基准。
- 机械核验：compact 的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from、region 和 table 与 inventory 对应字段一致；5/5 原 quote 均为 normalized 第48条的连续原文，并与 inventory span、`quote_sha256` 一致；5/5 均为 `region=main`、`table={}`。
- 判定口径：第48条引言已将下列各项配置为香港特别行政区行政长官职权，故各项主模态为 `power`；“依照法定程序”是职权行使方式，不另改为程序规范。任免、提名和免除建议归 `decision`，执行指令归 `execution`。清单项继承职权主干；“上述官员”另继承其明文指代的任免清单项。

## 2. 总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=5，medium=0，low=0。5条均给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`；原引文均准确，`corrected_quote` 均为 `null`。

修正后模态均为 `power`；阶段分布为 `decision=4`、`execution=1`。原引文和表格元数据无需修正。

### 关键发现

1. **职权主体错绑**：5条原主体均为“政府”或“人员”；实际主体均是第48条引言中的香港特别行政区行政长官。
2. **模态过泛或错置**：第（五）项两个分句及第（八）项的 `other` 应改为 `power`；第（六）（七）项的 `procedure` 只描述任免方式，主模态仍是职权。
3. **动作残留项号**：第（五）项前句、第（六）至（八）项的 `action_key` 含“五/六/七/八”序号，应删除并保留完整规范内容。
4. **阶段过粗**：前4条均涉及人事任免或免职建议，应由 `execution` 改为 `decision`；第（八）条执行指令保留 `execution`。
5. **条件污染与继承遗漏**：“下列”及整句自指条件均应清除；5条均继承职权主干 `root-104`，第（五）项后句还因“上述官员”继承 `root-110`。

## 3. 逐条裁定

下表 norm_id 省略共同前缀 `external-audit-2c909fdd678bf17901678bf5c6680131-`；完整字段见 [c151-micro-13.jsonl](<c151-micro-13.jsonl>)。

| # | norm_id后缀 | 条/项 | verdict | modality | actor_role | stage | conditions | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | `a48-p6-五-110` | 48/五前句 | corrected | power | 香港特别行政区行政长官 | decision | 空 | root-104 | high |
| 2 | `a48-p6-五-111` | 48/五后句 | corrected | power | 香港特别行政区行政长官 | decision | 空 | root-104、root-110 | high |
| 3 | `a48-p7-六-112` | 48/六 | corrected | power | 香港特别行政区行政长官 | decision | 空 | root-104 | high |
| 4 | `a48-p8-七-113` | 48/七 | corrected | power | 香港特别行政区行政长官 | decision | 空 | root-104 | high |
| 5 | `a48-p9-八-114` | 48/八 | corrected | power | 香港特别行政区行政长官 | execution | 空 | root-104 | high |

### 3.1 `a48-p6-五-110`

> （五）提名并报请中央人民政府任命下列主要官员：各司司长、副司长，各局局长，廉政专员，审计署署长，警务处处长，入境事务处处长，海关关长；

- **modality/actor**：改为 `power`；主体由“政府”改为“香港特别行政区行政长官”。本项是行政长官职权清单中的官员任免权限，不是一般政府行为。
- **action**：删除项号“五”，保留“提名并报请中央人民政府任命”的完整行为及全部官员清单；`action_text` 补足职权主体。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；原条件“下列”只是同句清单提示，删除为 `conditions=[]`；`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-104]`。主体和职权模态来自第48条引言。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 143-210 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：官员清单是同一任免权限的对象范围，不拆；不与后句免除建议合并；不拒绝。

### 3.2 `a48-p6-五-111`

> 建议中央人民政府免除上述官员职务；

- **modality/actor**：改为 `power`；主体由“政府”改为“香港特别行政区行政长官”。这是行政长官的免职建议权，不是中央人民政府自身的免职决定。
- **action**：原 `action_key` 已完整，保留“建议中央人民政府免除上述官员职务”；`action_text` 补足职权主体。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；原条件“下列”从上一分句错抄，清为 `conditions=[]`；`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-104, root-110]`。root-104 提供职权主干，root-110 提供“上述官员”的明文指代范围。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 210-227 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：免除建议与提名任命是不同权限，不拆也不合并；不拒绝。

### 3.3 `a48-p7-六-112`

> （六）依照法定程序任免各级法院法官；

- **modality/actor**：改为 `power`；主体由“政府”改为“香港特别行政区行政长官”。“依照法定程序”是职权行使方式，不足以把本项变成独立程序规范。
- **action**：删除项号“六”，保留“依照法定程序任免各级法院法官”；`action_text` 补足职权主体。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；删除错抄的“下列”，`conditions=[]`；`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 228-246 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：“任免”是同一职权的双向内容，不拆；不与第（七）项公职人员任免合并；不拒绝。

### 3.4 `a48-p8-七-113`

> （七）依照法定程序任免公职人员；

- **modality/actor**：改为 `power`；原 `actor_role=人员` 把任免对象当作主体，改为“香港特别行政区行政长官”。
- **action**：删除项号“七”，保留“依照法定程序任免公职人员”；`action_text` 补足职权主体。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；删除错抄的“下列”，`conditions=[]`；`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 247-263 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：“任免”是同一职权的双向内容，不拆；不与第（六）项法官任免合并；不拒绝。

### 3.5 `a48-p9-八-114`

> （八）执行中央人民政府就本法规定的有关事务发出的指令；

- **modality/actor**：改为 `power`；主体由泛称“政府”改为“香港特别行政区行政长官”。本项仍受第48条职权清单语境支配。
- **action**：删除项号“八”，保留“执行中央人民政府就本法规定的有关事务发出的指令”，尤其保留“就本法规定的有关事务”的范围限定。
- **stage/conditions/exceptions/time_scope**：`stage=execution` 正确，可保留；原条件复述整句，属于自指，清为 `conditions=[]`；`exceptions=[]`、`time_scope=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、库存 span 264-291 及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：单一执行权限，不拆、不与其他职权合并、不拒绝。

## 4. 拆分、合并与拒绝决定

| norm_id后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a48-p6-五-110` | 否 | 否 | 否 | 官员清单是同一任免权限的对象范围。 |
| `a48-p6-五-111` | 否 | 否 | 否 | 免除建议与提名任命分开保留，但互相建立指代继承。 |
| `a48-p7-六-112` | 否 | 否 | 否 | 法官任免是一个复合职权。 |
| `a48-p8-七-113` | 否 | 否 | 否 | 公职人员任免是一个复合职权，不与法官任免合并。 |
| `a48-p9-八-114` | 否 | 否 | 否 | 单一执行权限。 |

本片没有需要新增的 `additional_norms`，也没有需要删除的伪规范。

## 5. 需工程修复清单

1. 将5条主体统一为“香港特别行政区行政长官”，删除“政府”“人员”等错绑角色。
2. 将5条模态统一为 `power`；第（六）（七）项的法定程序限定保留在动作中。
3. 删除第（五）项前句及第（六）至（八）项动作键中的项号。
4. 将前4条阶段改为 `decision`，第（八）项保留 `execution`。
5. 清空5条无效 conditions；保持 `exceptions=[]`、`time_scope=""`。
6. 为5条补 `root-104` 继承；为 `a48-p6-五-111` 另补 `root-110` 继承。
7. 不需要更改 quote、span 或 table 元数据；应用修正时应按完整 `corrected_template` 重新生成模板 ID。

## 6. 需仲裁清单

无 `needs_legal_review`。5条均可依第48条引言及各项文义确定。唯一需要统一的是建模口径：职权清单中的“依照法定程序”保留为动作方式，不另升为独立 `procedure` 模态；这不影响本条裁决。

## 7. 保护性校验

- 输出 [c151-micro-13.jsonl](<c151-micro-13.jsonl>) 共5行，norm_id 与输入5/5一致、顺序一致且无重复。
- 每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 5条 `verdict=corrected`，均含完整修正模板和适用字段；`corrected_quote` 均为 `null`。
- `corrected_inherited_from` 目标均存在于 inventory，无自继承。
- 仅写入本报告和 [c151-micro-13.jsonl](<c151-micro-13.jsonl>)；未修改 inventory、黄金集、源码或 normalized 原文。


## c151-micro-14
# c151-micro-14 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c151-micro-14.jsonl](<../slices-compact/c151-micro-14.jsonl>) 全部 **5** 个实例，顺序与输入一致，均属《中华人民共和国香港特别行政区基本法》第48条第（九）至（十三）项。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。按任务要求使用 Python `mmap` 定位后仅对5个 `norm_id` 命中的规范对象作分块 `JSONDecoder.raw_decode`，未整读约38 MB的库存 JSON；5/5唯一命中。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。使用 Python 按 `number=48` 定位并仅提取第48条对象，未整读 normalized 文档。
- 机械核验：5/5 compact 字段与 inventory 对应字段一致；5/5原 quote 均为 normalized 第48条的连续原文，且与 inventory span、`quote_sha256` 一致；5/5均为 `region=main`、`table={}`。
- 继承核验：5条均应继承同条职权主干 `external-audit-2c909fdd678bf17901678bf5c6680131-a48-p0-root-104`；Python按ID确认该目标存在，span 为0–24。该主干的独立复核见 [c151-micro-11.jsonl](<c151-micro-11.jsonl>) 与 [c151-micro-11.md](<c151-micro-11.md>)。
- 官方法源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL取自 normalized 元数据 `source.detail_url`；本轮以仓内 `version=2026-12-10` 文本为复核基准。
- 判定口径：第48条引言明确主体为“香港特别行政区行政长官”，并配置“职权”，故五项均为 `power`，不是 `other` 或以“政府”为主体的执行义务。一般外事、请愿申诉处理用 `general`；批准、作证决定、赦免或减轻刑罚用 `decision`。条号、项号不进入动作；整句自指及“下列”占位不作条件；明示权限边界或判断标准进入 conditions。

## 二、总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=5，medium=0，low=0。5条均给出完整 `corrected_template`、`corrected_applicability` 和 `corrected_inherited_from`；原引文全部准确，`corrected_quote` 均为 `null`。

修正后模态均为 `power`；主体均为“香港特别行政区行政长官”；阶段为 `general=2`、`decision=3`。

### 关键发现

1. **主体错绑政府**：五项均是行政长官职权，不是香港特别行政区政府职权；第（九）项中的“香港特别行政区政府”只是代表对象。
2. **模态过泛**：五项应由 `other` 改为 `power`；第（十一）项虽含“决定”，但整体是决定权配置，不应标为 `procedure`。
3. **阶段误继承执行**：批准动议、决定是否作证、赦免或减轻刑罚均属决定阶段；外事处理和请愿申诉处理为一般职权。
4. **条件残片**：第（九）项应提取“中央授权”权限边界；第（十一）项应提取“根据安全和重大公共利益的考虑”判断标准；第（十三）项的“下列”应删除。
5. **继承遗漏**：五项均遗漏第48条职权主干 root-104，应补入 `corrected_inherited_from`。
6. **引文与表格无缺陷**：5/5 quote、span、SHA-256通过核验；5/5非表格，`table={}` 保持。

## 三、逐条裁定

下表 norm_id 省略共同前缀 `external-audit-2c909fdd678bf17901678bf5c6680131-`；完整字段见 [c151-micro-14.jsonl](<c151-micro-14.jsonl>)。

| # | norm_id 后缀 | verdict | modality | actor_role | stage | conditions | inherited_from | confidence |
|---:|---|---|---|---|---|---|---|---|
| 1 | `a48-p10-九-115` | corrected | power | 香港特别行政区行政长官 | general | 中央授权 | root-104 | high |
| 2 | `a48-p11-十-116` | corrected | power | 香港特别行政区行政长官 | decision | 无 | root-104 | high |
| 3 | `a48-p12-十一-117` | corrected | power | 香港特别行政区行政长官 | decision | 根据安全和重大公共利益的考虑 | root-104 | high |
| 4 | `a48-p13-十二-118` | corrected | power | 香港特别行政区行政长官 | decision | 无 | root-104 | high |
| 5 | `a48-p14-十三-119` | corrected | power | 香港特别行政区行政长官 | general | 无 | root-104 | high |

### 3.1 `a48-p10-九-115`：代表特区政府处理授权事务

> （九）代表香港特别行政区政府处理中央授权的对外事务和其他事务；

- **modality/actor**：改为 `power`；主体为香港特别行政区行政长官。“香港特别行政区政府”是代表对象，不是本项权力主体。
- **action**：删除项号；`action_key="代表香港特别行政区政府处理对外事务和其他事务"`；`action_text` 保留完整“中央授权”限定。
- **stage/conditions/exceptions/time_scope**：`stage=general`；`conditions=[{"text":"中央授权","polarity":"positive",...}]`；`exceptions=[]`；`time_scope=""`；`priority=""`。
- **inherited_from**：`[root-104]`，承接第48条职权主干。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 292–323及 SHA-256一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：对外事务和其他事务共享同一代表主体、处理动作和授权条件，不拆；不与其他项合并；拒绝=否。

### 3.2 `a48-p11-十-116`：批准财政收支动议

> （十）批准向立法会提出有关财政收入或支出的动议；

- **modality/actor**：改为 `power`；主体为香港特别行政区行政长官。立法会是动议提出程序的对象机关。
- **action**：删除项号，`action_key="批准向立法会提出有关财政收入或支出的动议"`，完整保留财政收支范围。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；`conditions=[]`；`exceptions=[]`；`time_scope=""`；`priority=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 324–348及 SHA-256一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：单一批准权力，不拆、不合并、不拒绝。

### 3.3 `a48-p12-十一-117`：决定有关人员是否作证和提供证据

> （十一）根据安全和重大公共利益的考虑，决定政府官员或其他负责政府公务的人员是否向立法会或其属下的委员会作证和提供证据；

- **modality/actor**：改为 `power`，不是 `procedure`；主体为香港特别行政区行政长官。政府官员或其他负责政府公务的人员是决定对象，立法会及其委员会是作证程序对象。
- **action**：删除项号及判断标准，`action_key="决定政府官员或其他负责政府公务的人员是否向立法会或其属下的委员会作证和提供证据"`。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；`conditions=[{"text":"根据安全和重大公共利益的考虑","polarity":"positive",...}]`；`exceptions=[]`；`time_scope=""`；`priority=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 349–408及 SHA-256一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：是否作证和是否提供证据由同一决定覆盖，多个对象和受理机关不构成独立规范，不拆、不合并、不拒绝。

### 3.4 `a48-p13-十二-118`：赦免或减轻刑罚

> （十二）赦免或减轻刑事罪犯的刑罚；

- **modality/actor**：改为 `power`；主体为香港特别行政区行政长官，刑事罪犯是职权作用对象。
- **action**：删除项号，`action_key="赦免或减轻刑事罪犯的刑罚"`。
- **stage/conditions/exceptions/time_scope**：`stage=decision`；`conditions=[]`；`exceptions=[]`；`time_scope=""`；`priority=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 409–426及 SHA-256一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：赦免与减轻刑罚是同一主体、同一对象上的择一职权，以“或”完整承载，不拆、不合并、不拒绝。

### 3.5 `a48-p14-十三-119`：处理请愿、申诉

> （十三）处理请愿、申诉事项。

- **modality/actor**：改为 `power`；主体为香港特别行政区行政长官。
- **action**：删除项号，`action_key="处理请愿、申诉事项"`。
- **stage/conditions/exceptions/time_scope**：`stage=general`；原条件“下列”只是清单占位，清空为 `conditions=[]`；`exceptions=[]`；`time_scope=""`；`priority=""`。
- **inherited_from**：`[root-104]`。
- **table/quote**：`table={}`；原 quote 与 normalized、inventory span 427–441及 SHA-256一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：请愿与申诉共享同一处理主体和动作，不拆、不合并、不拒绝。

## 四、拆分、合并与拒绝决定

| norm_id 后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a48-p10-九-115` | 否 | 否 | 否 | 对外事务和其他事务共享代表主体、处理动作及授权条件。 |
| `a48-p11-十-116` | 否 | 否 | 否 | 单一财政收支动议批准权。 |
| `a48-p12-十一-117` | 否 | 否 | 否 | 同一决定覆盖作证和提供证据，多对象不构成多规范。 |
| `a48-p13-十二-118` | 否 | 否 | 否 | 赦免与减轻刑罚为择一职权。 |
| `a48-p14-十三-119` | 否 | 否 | 否 | 请愿与申诉为同一处理职权的对象。 |

- **拒绝0条**：五项均有独立规范内容。
- **跨条合并0组**：五项权力内容不同，不能合并。
- **新增拆分0处**：各项内部并列或择一内容可由单条完整承载。

## 五、需工程修复清单

1. 将五项 modality 从 `other` 改为 `power`，actor_role 从“政府”改为“香港特别行政区行政长官”。
2. 将第（十一）项从 `procedure` 改为 `power`，保留决定权语义。
3. 删除五项 `action_key` 中的项号；第（九）、（十一）项把明示权限边界/判断标准移入 conditions。
4. 将第（十）至（十二）项 stage 从 `execution` 改为 `decision`；第（九）、（十三）项设为 `general`。
5. 删除第（十三）项条件“下列”；五项均不设 exceptions、time_scope、priority。
6. 为五项补入 `corrected_inherited_from=[external-audit-2c909fdd678bf17901678bf5c6680131-a48-p0-root-104]`。
7. 保留原 quote、span、`region=main` 和 `table={}`；不要因模板动作去编号而改动原文引文。

## 六、需仲裁清单与限制

- **需法律仲裁：0条。** 五项主体、权力模态、对象和阶段可由第48条引言及各项文本确定。
- **建模口径提示：1处。** 第（九）项“中央授权”同时保留在 action_text 并结构化为 condition，以避免权限边界丢失；如汇总层规定条件不得与动作文字重复，可仅保留 condition，但不得删除授权限定。
- 本片仅复核分配的5个实例，不推断全库缺陷率，也不对第48条其他职权项作裁决。
- 本轮只写本报告与 [c151-micro-14.jsonl](<c151-micro-14.jsonl>)；未修改 inventory、normalized、黄金集、源码或 Lean 文件。

## 七、保护性校验

- JSONL共5行，norm_id与输入5/5一致、顺序一致且无重复。
- 每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 5条 `verdict=corrected`，均含完整修正模板和适用字段；`corrected_quote` 均为 `null`。
- 所有非空继承目标均为 root-104，目标存在且无自继承。
- 所有条件 scope 使用 inventory 已核验的 span key；5条原 quote 的 SHA-256 均与 inventory 顶层 `quote_sha256` 一致。


## c151-micro-15
# c151-micro-15 规范复核

## 范围与方法

- 复核 `reviews/round2/norm-review/slices-compact/c151-micro-15.jsonl` 的5个规范。
- 使用 Python 流式读取 `data/semantic/inventory_v2.json`，仅按5个 `norm_id` 抽取对应记录，未整读大JSON。
- 按 `document` 读取对应 normalized 文件，并按第49—51条过滤条文；同时核对第48条上下文及第51条第二句的独立规范 `a51-p0-root-125`。
- 法源：normalized 元数据所列国家法律法规数据库详情页 <https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>。

## 统计

| verdict | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |

全部5项 `confidence=high`。5条 quote 均为对应 normalized 条文的准确子串，无需改写；所有 `inherited_from=[]`、`table={}` 均正确。

## 逐条结论

### 1. `external-audit-2c909fdd678bf17901678bf5c6680131-a49-p0-root-120`

- **裁决：corrected**。
- modality 保持 `duty`；actor 由“未标明”改为“香港特别行政区行政长官”。
- 条件改为连续触发链：行政长官认为法案不符合整体利益并在三个月内发回重议；立法会又以不少于全体议员三分之二多数通过原案。
- `time_scope` 保留“三个月|一个月”。句末“或”是履行方式选择，不拆分；本ID只覆盖再通过后的义务。
- quote 准确；无例外、无表格、无继承。

### 2. `external-audit-2c909fdd678bf17901678bf5c6680131-a50-p0-root-121`

- **裁决：corrected**。
- modality 由 `other` 改为 `permission`；actor 由“政府”改为“香港特别行政区行政长官”。
- action_key 由整句残片改为“解散立法会”。
- 条件明确保留两类择一触发事由，以及共同条件“经协商仍不能取得一致意见”。不拆分为两条，避免丢失共同程序条件；条件文本中保留“或者”，不能误读为同时满足。
- quote 准确；无例外、无期限、无表格、无继承。

### 3. `external-audit-2c909fdd678bf17901678bf5c6680131-a50-p1-root-122`

- **裁决：corrected**。
- modality 保持 `duty`；actor 改为“香港特别行政区行政长官”。
- action_key“征询行政会议的意见”完整；条件为“解散立法会前”。
- 程序时点不是期限，`time_scope` 保持为空。quote 准确；无例外、无表格、无继承。

### 4. `external-audit-2c909fdd678bf17901678bf5c6680131-a50-p1-root-123`

- **裁决：corrected**。
- modality 由 `other` 改为 `prohibition`，规范化为“在其一任任期内再次解散立法会”的禁止。
- actor 改为“香港特别行政区行政长官”；条件为“本任期内已解散立法会一次”，`time_scope` 改为“一任任期”。
- 该句与同款征询义务相互独立，不合并。quote 准确；无例外、无表格、无继承。

### 5. `external-audit-2c909fdd678bf17901678bf5c6680131-a51-p0-root-124`

- **裁决：corrected**。
- modality 由 `other` 改为 `permission`；actor 改为“香港特别行政区行政长官”。
- action_key 改为“向立法会申请临时拨款”；条件为“香港特别行政区立法会拒绝批准政府提出的财政预算案”。
- 当前 quote 是第51条首句的准确子串；第二句已由 `a51-p0-root-125` 独立覆盖，故不扩大 quote、不合并。
- 无例外、无期限、无表格、无继承。

## 需工程修复清单

1. 主体解析：第49条“未标明”及第50、51条“政府”均应解析为行政长官，不能把政府提出的法案误作行为主体。
2. 模态解析：补充“可”对应 `permission`；“只能……一次”应转写为 `prohibition` 并保留次数限制，而非落入 `other`。
3. 动作字段：第50、51条 action_key 不得包含条号和整句条件；条件字段也不得重复完整行为。
4. 时间范围：第50条第二款“一任任期”应进入 `time_scope`；第49条三个月发回期限与一个月签署期限均应保留。
5. 拆分策略：第50条首句的或择一事由共享主体、行为与协商失败条件，保留一条并显式保留“或者”；第49条句末“或”是履行方式，不拆义务。
6. 第49条前半句“可在三个月内将法案发回立法会重议”另有独立许可内容，本切片ID未覆盖；如需全条覆盖，应另行补抽，不能并入当前的再通过后义务。

## 需仲裁清单

无。5项均有明确条文文本支持，无需升级为 `needs_legal_review`。


## c151-micro-16
# c151-micro-16 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c151-micro-16.jsonl](<../slices-compact/c151-micro-16.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第51条第二句及第52条引言、第（一）至（三）项。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)（`schema_version=3`）。使用 Python 分块流式扫描，仅按5个 `norm_id` 命中的规范对象执行对象级解析，未整读约38 MB的库存 JSON；**5/5唯一命中**。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。以 Python 流式按 `number=51/52` 提取条文对象；本片实际使用第51、52条。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL 与 normalized 元数据 `source.detail_url` 一致；本轮以仓内 `version=2026-12-10` 的 normalized 文本为复核基准。
- 机械核验：5/5 compact 的 modality、actor、action、stage、conditions、exceptions、time_scope、inherited_from、region、table 与 inventory 对应字段一致；5/5 原 quote 均为 normalized 对应条文的连续原文，偏移、长度及 `quote_sha256` 全部一致；5/5 均为 `region=main`、`table={}`。
- 判定口径：“可”为 `permission`，“必须”为 `duty`；主体必须是实际义务人，不得以“政府”替代行政长官；整句自指和“下列”占位不作为有效条件；同条列表分支只继承共同引言，不串联继承上一分支；源引文准确时 `corrected_quote=null`。

## 二、总体结论

| 判定 | 数量 |
|---|---:|
| corrected | 5 |
| confirmed_correct | 0 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **5** |

置信度：high=5。修正后模态：`permission=1`、`duty=4`；阶段：`decision=1`、`general=4`。5行均包含要求的九个字段，所有 `corrected_quote=null`。

| root | 条/项 | verdict | modality | actor_role | stage | time_scope | inherited_from |
|---:|---|---|---|---|---|---|---|
| 125 | 51/第二句 | corrected | permission | 香港特别行政区行政长官 | decision | 选出新的立法会前的一段时期内 | 无 |
| 126 | 52/引言 | corrected | duty | 香港特别行政区行政长官 | general | 空 | 无 |
| 127 | 52/（一） | corrected | duty | 香港特别行政区行政长官 | general | 空 | root-126 |
| 128 | 52/（二） | corrected | duty | 香港特别行政区行政长官 | general | 空 | root-126 |
| 129 | 52/（三） | corrected | duty | 香港特别行政区行政长官 | general | 空 | root-126 |

## 三、逐条字段复核

### 1. root-125：第51条临时短期拨款批准

> 如果由于立法会已被解散而不能批准拨款，行政长官可在选出新的立法会前的一段时期内，按上一财政年度的开支标准，批准临时短期拨款。

- **modality**：`other` → `permission`。“可”赋予附条件的选择空间，不是一般义务。
- **actor_role**：`政府` → `香港特别行政区行政长官`。本条直接批准主体是行政长官。
- **action/stage**：动作提取为“批准临时短期拨款”，`action_text`保留完整原句；阶段由 `general` 改为 `decision`，因为这是具体拨款批准决定。
- **conditions**：原整句自指改为两项累积条件：“立法会已被解散而不能批准拨款”“按上一财政年度的开支标准”。
- **exceptions**：`[]`，无但书。
- **time_scope**：由空改为“选出新的立法会前的一段时期内”。
- **inherited_from**：`[]`，本句独立。
- **table/quote**：`table={}`；原 quote 与 normalized 第51条连续原文、inventory span 48–110及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：不拆；不与同条前句“申请临时拨款”合并；不拒绝。

### 2. root-126：第52条辞职义务引言

> 第五十二条　香港特别行政区行政长官如有下列情况之一者必须辞职：

- **modality**：`duty` 正确，“必须”是义务模态。
- **actor_role**：`未标明` → `香港特别行政区行政长官`。
- **action/stage**：`action_key="辞职"`，`action_text`补足完整义务句；`stage=general`。
- **conditions**：占位词“下列”改为“有下列情况之一”，保留三项择一触发结构。
- **exceptions**：`[]`。
- **time_scope**：`""`，无独立期间。
- **inherited_from**：`[]`，本条是上位义务。
- **table/quote**：`table={}`；原 quote 与 normalized 第52条连续原文、inventory span 0–31及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：保留为三项共同上位义务；三项分别成例，不合并；不拒绝。

### 3. root-127：第52条第（一）项

> （一）因严重疾病或其他原因无力履行职务；

- **modality**：`other` → `duty`。本项是辞职义务的触发条件，不是独立“其他”规范。
- **actor_role**：`未标明` → `香港特别行政区行政长官`，主体由引言继承。
- **action/stage**：动作由带项号的条件残片改为“辞职”；`action_text`合成完整义务句；阶段由 `execution` 改为 `general`。
- **conditions**：删除项号，保留“因严重疾病或其他原因无力履行职务”。
- **exceptions**：`[]`。
- **time_scope**：`""`。
- **inherited_from**：保留 root-126；不继承其他列表项。
- **table/quote**：`table={}`；原 quote 与 normalized 第52条连续原文、inventory span 32–52及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：严重疾病与其他原因是同一触发项内的择一事由，不拆；不与其他项合并；不拒绝。

### 4. root-128：第52条第（二）项

> （二）因两次拒绝签署立法会通过的法案而解散立法会，重选的立法会仍以全体议员三分之二多数通过所争议的原案，而行政长官仍拒绝签署；

- **modality**：`other` → `duty`。本项整体触发同一辞职义务。
- **actor_role**：`未标明` → `香港特别行政区行政长官`。
- **action/stage**：动作为“辞职”，`action_text`保留两次拒签、解散立法会、重选通过原案、再次拒签的完整事实链；阶段由 `execution` 改为 `general`。
- **conditions**：分为三项累积条件：①行政长官两次拒绝签署立法会通过的法案并因此解散立法会；②重选的立法会仍以全体议员三分之二多数通过所争议的原案；③行政长官仍拒绝签署所争议的原案。
- **exceptions**：`[]`。
- **time_scope**：`""`。
- **inherited_from**：由错误的 root-127 改为 root-126；第（一）项与第（二）项是并列触发，不存在前后继承。
- **table/quote**：`table={}`；原 quote 与 normalized 第52条连续原文、inventory span 53–116及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：三个事实要件共同触发同一义务，不拆；不与其他项合并；不拒绝。

### 5. root-129：第52条第（三）项

> （三）因立法会拒绝通过财政预算案或其他重要法案而解散立法会，重选的立法会继续拒绝通过所争议的原案。

- **modality**：`other` → `duty`。本项是引言辞职义务的触发分支。
- **actor_role**：`未标明` → `香港特别行政区行政长官`。
- **action/stage**：动作为“辞职”，`action_text`完整承载拒批、解散、重选继续拒批及辞职后果；阶段由 `execution` 改为 `general`。
- **conditions**：分为两项累积条件：①立法会拒绝通过财政预算案或其他重要法案，行政长官因此解散立法会；②重选的立法会继续拒绝通过所争议的原案。保留“财政预算案或其他重要法案”的择一关系。
- **exceptions**：`[]`。
- **time_scope**：`""`。
- **inherited_from**：由错误的 root-128 改为 root-126；本项不依赖第（二）项。
- **table/quote**：`table={}`；原 quote 与 normalized 第52条连续原文、inventory span 117–166及哈希一致，`corrected_quote=null`。
- **拆分/合并/拒绝**：两个累积要件共同触发同一义务，不拆；不与其他项合并；不拒绝。

## 四、拆分、合并与拒绝决定

| norm_id后缀 | 拆分 | 合并 | 拒绝 | 说明 |
|---|---|---|---|---|
| `a51-p0-root-125` | 否 | 否 | 否 | 一个附条件批准动作；与同条前句申请拨款不合并。 |
| `a52-p0-root-126` | 否 | 否 | 否 | 保留为三项择一触发的上位义务。 |
| `a52-p1-一-127` | 否 | 否 | 否 | 一个独立触发分支；不拆严重疾病/其他原因。 |
| `a52-p2-二-128` | 否 | 否 | 否 | 三个累积要件共同触发同一辞职义务。 |
| `a52-p3-三-129` | 否 | 否 | 否 | 两个累积要件共同触发同一辞职义务。 |

- **拆分0组、合并0组、拒绝0条**。本片5条均有独立规范内容；第52条三项是不同择一触发，不能合并成一项，也不应拒绝。
- **继承修正**：root-128、root-129 原串联指向上一列表项，均改为共同引言 root-126；root-127 原继承 root-126 正确。

## 五、保护性校验

- 输出 [c151-micro-16.jsonl](<c151-micro-16.jsonl>) 共5行，norm_id 与输入5/5一致、顺序一致且无重复。
- 每行均含 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 5条均为 `corrected`，均含完整修正模板和适用字段；`corrected_quote` 均为 `null`。
- 所有非空 `corrected_inherited_from` 目标均为 root-126，目标存在且无自继承。
- 仅写入本报告和 [c151-micro-16.jsonl](<c151-micro-16.jsonl>)；未修改 inventory、normalized、黄金集、源码或 Lean 文件。


## c151-micro-17
# c151-micro-17 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a53-p0-root-130

- verdict: corrected
- confidence: high
- evidence: 香港基本法第53条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误串联继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a53-p1-root-131

- verdict: corrected
- confidence: high
- evidence: 香港基本法第53条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误串联继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a53-p1-root-132

- verdict: corrected
- confidence: high
- evidence: 香港基本法第53条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误串联继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a54-p0-root-133

- verdict: corrected
- confidence: high
- evidence: 香港基本法第54条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误串联继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a55-p0-root-134

- verdict: corrected
- confidence: high
- evidence: 香港基本法第55条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误串联继承；原quote与normalized/inventory span逐字一致。


## c151-micro-18
# c151-micro-18 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a55-p0-root-135

- verdict: corrected
- confidence: high
- evidence: 香港基本法第55条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a55-p1-root-136

- verdict: corrected
- confidence: high
- evidence: 香港基本法第55条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a55-p2-root-137

- verdict: corrected
- confidence: high
- evidence: 香港基本法第55条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a56-p0-root-138

- verdict: corrected
- confidence: high
- evidence: 香港基本法第56条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a56-p1-root-139

- verdict: corrected
- confidence: high
- evidence: 香港基本法第56条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。


## c151-micro-19
# c151-micro-19 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a56-p2-root-140

- verdict: corrected
- confidence: high
- evidence: 香港基本法第56条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a57-p0-root-141

- verdict: corrected
- confidence: high
- evidence: 香港基本法第57条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a58-p0-root-142

- verdict: corrected
- confidence: high
- evidence: 香港基本法第58条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a59-p0-root-143

- verdict: corrected
- confidence: high
- evidence: 香港基本法第59条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a60-p0-root-144

- verdict: corrected
- confidence: high
- evidence: 香港基本法第60条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。


## c151-micro-20
# c151-micro-20 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a60-p1-root-145

- verdict: corrected
- confidence: high
- evidence: 香港基本法第60条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a61-p0-root-146

- verdict: corrected
- confidence: high
- evidence: 香港基本法第61条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a62-p0-root-147

- verdict: corrected
- confidence: high
- evidence: 香港基本法第62条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a62-p1-一-148

- verdict: corrected
- confidence: high
- evidence: 香港基本法第62条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。

## external-audit-2c909fdd678bf17901678bf5c6680131-a62-p2-二-149

- verdict: corrected
- confidence: high
- evidence: 香港基本法第62条。重建主体、模态、动作、条件/例外和期间，清除条号、自指条件及错误继承；原quote与normalized/inventory span逐字一致。
