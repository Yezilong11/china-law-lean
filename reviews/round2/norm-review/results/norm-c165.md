# norm-c165 规范实例复核报告

## 一、范围与依据

复核对象：`external-audit-2c909fdd678bf17901678bf78cff0785`（《中华人民共和国税收征收管理法》，国家法律法规数据库版本，现行有效）第十七条至第五十四条，共 **100** 个规范实例。

- 逐条对照切片与 `data/normalized/external-audit-2c909fdd678bf17901678bf78cff0785.json` 对应条文；100/100 quote 均为相应条文逐字连续引文，无版本或 span 偏差，故所有 corrected_quote 均为 null。
- 对照 `data/semantic/inventory_v2.json` 中对应 template/applicability/inherited_from/table；本片 100 条均为 region=main、table 为空，无表格或附件恢复问题。
- 已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两报告不直接涉及本法，但本片存在同型问题：法规文本被当作主体、列表条件未继承母规范、动作残留条号/连接词、把整句后果填入 consequence、条件错误继承。按报告口径逐项纠正，未把“审计候选数”作为正确性证明。
- 官方文本来源：[国家法律法规数据库](https://flk.npc.gov.cn/detail?id=external-audit-2c909fdd678bf17901678bf78cff0785)。未修改 inventory、黄金集或源码。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 10 |
| corrected | 89 |
| rejected | 0 |
| needs_legal_review | 1 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 99 |
| medium | 1 |
| low | 0 |

本片没有拒绝项：第三十五条第（一）至（六）项、第三十八条第（一）（二）项、第四十条第（一）（二）项均为母规范的法定条件或措施种类，已通过 inherited_from 与母规范关联，而非误当作独立义务；未将其直接拒绝。所有 corrected 均给出完整 template 与 applicability；confirmed_correct 的修正字段为 null。

## 三、主要问题

1. **主体错标**：第28条“行政法规”、第29/30/38/51/52/53/63/67/74/78/85/89/91/92/94/95/96/97/98/99条等把义务、权利或职权主体误标为纳税人、扣缴义务人、法规文本、国家或银行，统一回归税务机关等实际主体；第17、18、21、33条补全复合主体。
2. **动作与模态**：清理全部条号、序号及“也/但是/并”等截断残片；依法区分 duty、permission、right、prohibition、liability、procedure、other。第32条滞纳金、第45条税收优先顺位、第50条义务不免除、第52条期限例外分别按执行义务、法律效果、法律效果和追征期限规则处理。
3. **条件与继承**：第35条六项情形继承 root-83 核定权；第38条两项保全措施继承 root-99，扣缴/拍卖措施继承 root-104；第51条以后各句继承相应扣押语境；第46、51、52条清理错误条件继承。所有“下列”占位均展开为真实条件。
4. **例外与期限**：第29条法定征税主体、第31条三个月上限、第45条法律另有规定、第52条不得加收滞纳金及偷抗骗税不受期限限制均进入 exceptions/time_scope；禁止性实例不再把同一但书重复为例外。
5. **法律效果与责任**：第39、43、48条责任实例保留责任主体、违法行为/违约条件及损害条件，consequence 只写“依法承担赔偿责任”等法律后果，不再复制整条原文。
6. **需法律复核**：第28条第二款“农业税应纳税额……”仍存于2015年版本，但农业税已自2006年起废止；本切片仅抽取该款，现实适用性不能仅凭文本确认，故标记 needs_legal_review（medium），并给出文本层面的建议模板。

## 四、校验

- 输出 100 行，norm_id 与输入 100/100 一一对应且无重复。
- 每条均包含 verdict、confidence、evidence、official_url；corrected 实例的 corrected_template 和 corrected_applicability 字段完整，需继承项另给 corrected_inherited_from。
- 程序化校验所有 quote 均为对应 normalized 条文子串；本片无需更正 quote。
- 复核过程只读 inventory、normalized 与法律专家报告，只写本目录 results/norm-c165.jsonl 与本报告。
