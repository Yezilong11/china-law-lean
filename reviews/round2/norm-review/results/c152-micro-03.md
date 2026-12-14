# c152-micro-03 规范实例复核报告

## 一、范围、依据与方法

- 复核对象：[c152-micro-03.jsonl](<../slices-compact/c152-micro-03.jsonl>) 全部 **5** 个实例，顺序与输入一致，覆盖《中华人民共和国香港特别行政区基本法》第82—85条。
- 库存依据：[inventory_v2.json](<../../../../data/semantic/inventory_v2.json>)。使用 Python `mmap` 按5个 `norm_id` 精确定位并只解码对应 `documents[].norms[]` 对象，未整读38MB大JSON；5/5唯一命中。
- 原文依据：[external-audit-2c909fdd678bf17901678bf5c6680131.json](<../../../../data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json>)。同样只按条号提取第82—85条，未整读文件。
- 官方来源：国家法律法规数据库[《中华人民共和国香港特别行政区基本法》](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。URL与normalized元数据 `source.detail_url` 一致；本轮以仓内 `version=2026-12-10` 的normalized文本为复核基准。
- 机械核验：5/5 compact记录的模态、主体、动作、阶段、条件、例外、时间、继承和table与inventory对应字段一致；5/5原quote均为normalized对应条文的连续原文，`quote_sha256`复算一致。全部 `region=main`、`table={}`。
- 复核口径：区分权力配置、许可、程序、职责和法律效果；条件不整句自复述；同句不同主体或不同模态且不能无损合并时拆分。

## 二、结论汇总

| 项目 | 结果 |
|---|---:|
| 输入实例 | 5 |
| `confirmed_correct` | 0 |
| `corrected` | 5 |
| `rejected` | 0 |
| `needs_legal_review` | 0 |
| 置信度 `high` | 5 |
| 拆分新增建议实例 | 2 |

主实例修正后模态：`power=1`、`permission=1`、`other=1`、`procedure=1`、`duty=1`；阶段：`general=4`、`decision=1`。5行均包含要求的九个字段；root-213、root-214因拆分需要 narrowed quote，其余3行 `corrected_quote=null`。

| root | 条 | 判定 | 修正后模态 | 修正后主体 | 修正后阶段 | 继承 | 置信度 |
|---:|---:|---|---|---|---|---|---|
| 210 | 82 | corrected | power | 香港特别行政区终审法院 | general | 无 | high |
| 211 | 82 | corrected | permission | 香港特别行政区终审法院 | general | root-210 | high |
| 212 | 83 | corrected | other | 香港特别行政区各级法院 | general | 无 | high |
| 213 | 84 | corrected；拆分 | procedure | 香港特别行政区法院 | decision | 无 | high |
| 214 | 85 | corrected；拆分 | duty | 香港特别行政区法院 | general | 无 | high |

## 三、逐条复核

### 1. root-210：第82条第一句配置终审权

原文：

> 第八十二条　香港特别行政区的终审权属于香港特别行政区终审法院。

- **modality**：由 `other` 改为 `power`。这是把终审权配置给终审法院，不是无主体的事实陈述。
- **actor_role**：由“未标明”改为“香港特别行政区终审法院”。
- **action/stage**：动作去条号，改为“享有香港特别行政区的终审权”；`general` 保留，属于常态权力配置。
- **conditions**：原条件整句自复述，改为 `[]`。
- **exceptions/time_scope/inherited_from**：均为空。
- **table/quote**：非表格，`table={}`；原quote准确，`corrected_quote=null`。
- **拆分/合并**：与第二句分别为权力配置和法官邀请许可，保留既有拆分，不合并。

### 2. root-211：第82条第二句是法官邀请许可

原文：

> 终审法院可根据需要邀请其他普通法适用地区的法官参加审判。

- **modality**：由 `procedure` 改为 `permission`；“可”赋予选择空间。
- **actor_role**：补全为“香港特别行政区终审法院”。
- **action/stage**：动作保留“根据需要邀请其他普通法适用地区的法官参加审判”；`general` 保留。
- **conditions**：仅保留“根据需要”，删除整句自指。
- **exceptions/time_scope**：均为空。
- **inherited_from**：保留 `[root-210]`。第二句使用简称“终审法院”，需要继承上一句确定的完整机构身份；不是继承其终审权动作。
- **table/quote**：`table={}`；原quote准确，`corrected_quote=null`。

### 3. root-212：第83条是法院组织和职权的法律保留

原文：

> 第八十三条　香港特别行政区各级法院的组织和职权由法律规定。

- **modality**：`other` 可保留；这是组织和职权的法律保留/配置宣示。
- **actor_role**：由“组织”改为“香港特别行政区各级法院”。
- **action/stage**：动作去条号后为“组织和职权由法律规定”；`general` 保留。
- **conditions**：删除整句自复述，改为 `[]`。
- **exceptions/time_scope/inherited_from**：均为空。
- **table/quote**：`table={}`；原quote准确，`corrected_quote=null`。

### 4. root-213：第84条应拆为审判程序与判例参考许可

原文：

> 第八十四条　香港特别行政区法院依照本法第十八条所规定的适用于香港特别行政区的法律审判案件，其他普通法适用地区的司法判例可作参考。

- **modality/actor_role**：主例保留 `procedure`，主体由“法律”改为“香港特别行政区法院”。
- **action/stage**：主例动作只保留“依照本法第十八条所规定的适用于香港特别行政区的法律审判案件”；阶段由 `general` 改为 `decision`。
- **conditions/exceptions/time_scope**：主例条件删除整句自指，改为 `[]`；例外和时间均为空。
- **inherited_from**：主例无前款依赖，`[]`。
- **table/quote**：`table={}`；原整条quote本身准确，但拆分后主例引文收窄为前半句连续原文。
- **拆分决定**：后半句“其他普通法适用地区的司法判例可作参考”是同主体的 `permission`，与前半句强制性 `procedure` 模态不同，不能揉成一个动作。新增建议实例 `...-a84-p0-root-213-split1`，动作为“参考其他普通法适用地区的司法判例”，阶段 `decision`，继承 root-213。

### 5. root-214：第85条应拆为法院独立审判职责与司法人员履职免责

原文：

> 第八十五条　香港特别行政区法院独立进行审判，不受任何干涉，司法人员履行审判职责的行为不受法律追究。

- **modality/actor_role**：主例由 `liability/法人` 改为 `duty/香港特别行政区法院`。这是法院独立审判职责，不是责任规范。
- **action/consequence/stage**：主动作保留“独立进行审判”，“不受任何干涉”放入consequence；阶段由 `execution` 改为 `general`。
- **conditions/exceptions/time_scope**：删除整句自指条件，改为 `[]`；例外和时间均为空。
- **inherited_from**：主例无前款依赖，`[]`。
- **table/quote**：`table={}`；原整条quote本身准确，拆分后主例引文收窄为前半句连续原文。
- **拆分决定**：后半句主体变为“司法人员”，内容是履职行为不受法律追究，属于 `effect`（履职免责），不是 `liability`。新增建议实例 `...-a85-p0-root-214-split1`，主体“司法人员”，动作“履行审判职责”，consequence“履行审判职责的行为不受法律追究”，继承 root-214。

## 四、拆分、合并与拒绝决定

1. **拆分2组**：第84条拆为审判程序与判例参考许可；第85条拆为法院独立审判职责与司法人员履职免责。建议实例只写入对应行的 `additional_norms`，未修改inventory，也未擅自占用其他root编号。
2. **保留既有拆分**：第82条两句分别为终审权配置与法官邀请许可，不合并。
3. **不拆分**：第83条只有一个法律保留内容。
4. **合并0组**：没有跨条重复实例需要合并。
5. **拒绝0条**：5条均有独立规范内容；不存在纯标题、纯日期或完全重复碎片。

## 五、引文、表格与继承核验

- 5/5原引文均为normalized对应条文的连续原文，原 `quote_sha256` 均复算一致。
- root-213、root-214因拆分，主实例 `corrected_quote` 分别收窄为第84、85条前半句；两个 `additional_norms` 使用后半句精确引文并复算 `quote_sha256`。
- 5/5主实例及2个建议拆分实例均为 `region=main`、`table={}`。
- root-211 ← root-210 为机构简称的主体继承；两个拆分实例分别 ← root-213、root-214，承接同句主体/程序语境。无自继承、无错误跨条继承。

## 六、需工程修复清单与仲裁清单

- **工程修复**：应用 root-210/211/212/213/214 的完整template、applicability与继承修正；应用 root-213/214 的 narrowed quote；如需保持第84、85条完整覆盖，导入两行 `additional_norms`。
- **需仲裁**：无。所有判定均有仓内normalized原文和inventory字段支持；未使用外部推测条号或URL。

## 七、输出与边界

- JSONL：[c152-micro-03.jsonl](<c152-micro-03.jsonl>)
- 本报告：[c152-micro-03.md](<c152-micro-03.md>)
- 本轮只写上述两个复核结果文件；未修改inventory、normalized、黄金集、源码或Lean文件。
