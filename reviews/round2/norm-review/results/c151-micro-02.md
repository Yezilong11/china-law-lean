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
