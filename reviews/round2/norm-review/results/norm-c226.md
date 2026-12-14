# norm-c226 规范实例复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c226.jsonl](<reviews/round2/norm-review/slices-compact/norm-c226.jsonl>) 全部 **100** 个规范实例，覆盖三部行政法规：
  - 《金融机构撤销条例》第16—38条，48条；
  - 《卫星地面接收设施接收外国卫星传送电视节目管理办法》第1—16条，42条；
  - 《工人考核条例》第1—7条，10条。
- 逐条比对对应 [normalized 文档](<data/normalized/>) 条文与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。100个 norm_id 均唯一并精确命中；切片字段与 inventory 一致。
- 100/100 原 quote 均为对应 normalized 条文的逐字连续子串，且与 inventory span 偏移及 quote_sha256 吻合；本片全部 region=main、table={}。3条因合并列表触发项而扩展 corrected_quote，扩展文本仍为完整条文连续子串。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片三部文档；本片仍按同一口径复核了对象/法源冒充主体、动作残片、整句自指条件、错误继承、责任条件串联、列表触发项和复合规范。
- 三部文档在 inventory 中 skipped_fragments 均为0，不涉及附件/附表误隔离恢复问题。
- 官方法源链接均取自 normalized 的 source.detail_url：
  - [金融机构撤销条例](https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f41ea30ce0195)
  - [卫星地面接收设施接收外国卫星传送电视节目管理办法](https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f4237f6770351)
  - [工人考核条例](https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f4243e3530414)
- 未修改 inventory、黄金集、源码或 normalized 数据；仅输出本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 91 |
| rejected | 9 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 94 |
| medium | 6 |
| low | 0 |

91个 corrected 实例的字段修正数如下（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 38 |
| actor_role | 83 |
| action_key | 64 |
| stage | 42 |
| conditions | 80 |
| exceptions | 1 |
| time_scope | 16 |
| inherited_from | 38 |
| quote | 3 |
| consequence | 14 |
| priority | 2 |
| table | 0 |

所有非空 corrected_inherited_from 均指向 inventory 已存在的 norm_id，无自引用；91个修正模板ID均唯一。9个 rejected 实例的 corrected_template、corrected_applicability、corrected_quote 均为 null。

| 文档 | 实例数 | corrected | rejected |
|---|---:|---:|---:|
| 金融机构撤销条例 | 48 | 44 | 4 |
| 卫星地面接收设施接收外国卫星传送电视节目管理办法 | 42 | 37 | 5 |
| 工人考核条例 | 10 | 10 | 0 |

## 三、主要复核结论

1. **主体纠偏**：清算组、未知债权人、审计机关、指定保管机构、责任人员、申请单位、持证单位、执法机关、工人等按原文落实；“国家”“政府”“机构”“部门”“人员”“银行”等泛称或对象替代主体均纠正。条文未明示且上下文不足以唯一确定时保留“未标明”，不臆造主体。
2. **模态与阶段**：停止计息、行为无效、免交税费、处罚生效、施行日期归 effect；刑事、纪律、行政、民事责任归 liability；复议、起诉归 right；解释归 power；监管、执行、service、review、investigation 按程序场景区分。
3. **动作与条件分离**：删除条号、项号和“所称”等残片；把“下列”占位替换为真实条件；主体不再重复写入 conditions；刑法罪名、法律依据不与违法触发条件混排。
4. **时间范围**：撤销决定生效日起算、清算期间、分配结束前、注销登记后、终身任职禁止、十五日复议起诉期限、2001年12月15日施行日等分别进入 time_scope 或条件，避免丢失起算点。
5. **列表触发项合并**：第33条四项行为并入刑事与纪律两个总规范，四项独立 other 实例拒绝；第5条五项申请条件并入总义务，五个条件碎片拒绝。三份总规范实例的 corrected_quote 均扩展到完整条文。
6. **继承关系修复**：第16条逾期申报语境、第18条清算财产范围、第20条有效资产定义、第22—25条清算清偿顺位、第30—36条刑事责任与行政处分分层、第8—9条许可使用与录制例外、第11—13条处罚与程序关系均补足或删除错误继承。
7. **复合规范**：第27条注销登记与股东资格终止/解散/公告，第30条纪律处分与终身任职禁止，第37条民事责任与纪律处分，第10条监督检查与制止权，第7条独立操作资格与工资确定，均在一行内以主规范加 consequence 保留，并在证据中提示工程上进一步拆分。

## 四、需工程修复清单

1. **列表合并器**：对“有下列行为/条件之一”条款，将列表项写入总规范 conditions，拒绝列表项独立 other；总规范 quote 扩展至完整条文。优先回归金融条例第33条、卫星办法第5条。
2. **主体解析**：扩展被动句施事者、复合机关和责任主体识别；禁止把法规对象、被监管机构、司法机关、国家标准等当作行为主体。
3. **法律效果识别**：将“无效、生效、停止计算、免交、施行、废止”等从 procedure/other 改判 effect；将“追究刑事责任、给予处分、承担民事责任”统一为 liability。
4. **条件继承**：刑事与行政处分共享触发违法条件，但刑事结果不得成为行政处分条件；补足“前款、上述、由此”指向，删除并列分支之间的错误继承。
5. **时间解析**：保留完整起算点和终点，区分规范生效日、行为时点、程序期限和终身限制。
6. **复合规范拆分**：第27、30、37条及卫星办法第10条、工人考核条例第7条应在下游模型支持一效果一实例后拆分；本轮受100行一一对应约束，以 consequence 保存附属效果。
7. **模板ID**：按 document/modality/actor/stage/condition signature/exception signature/action_key 生成，确保主体、触发条件或阶段不同的规范不共用模板ID。

## 五、需仲裁清单

| # | norm_id | 问题 | 本轮处理 | 建议 |
|---:|---|---|---|---|
| 25 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a27-p0-root-70` | 注销登记义务与股东资格终止、解散、公告同句 | corrected / medium；主规范加 consequence | 拆为注销登记、资格终止、解散、公告四例 |
| 29 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a30-p0-root-74` | 纪律处分与终身任职禁止同句 | corrected / medium；主规范加 consequence | 拆为纪律处分与终身任职禁止两例 |
| 41 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a34-p0-root-86` | 第34条刑事条文未另列直接责任人员，单位主体粒度待确认 | corrected / medium；主规范加 consequence | 由法律专家确认单位犯罪/直接责任人员主体口径 |
| 47 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a37-p0-root-92` | 托管机构民事责任与人员纪律处分同句 | corrected / medium；主规范加 consequence | 拆为托管机构民事责任与人员纪律处分两例 |
| 74 | `external-audit-ff8080816f3e9784016f4237f6770351-a10-p0-root-26` | 监督检查职责与制止权力同句 | corrected / medium；主规范加 consequence | 拆为监督检查 duty 与制止 power 两例 |
| 99 | `external-audit-ff8080816f3e9784016f4243e3530414-a7-p0-root-9` | 独立操作资格与工资等级确定同句 | corrected / medium；主规范加 consequence | 拆为独立操作资格与工资确定两例 |

## 六、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 纠正后模态 / 主体 / 动作 / 阶段或拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a16-p0-root-46` | 金融机构撤销条例 / 16 | corrected | high | procedure / 清算组 / 处理未在规定期限内申报债权的债权 / execution |
| 2 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a16-p1-一-47` | 金融机构撤销条例 / 16 | corrected | high | duty / 清算组 / 列入清算范围 / execution；继承=16-p0-root-46 |
| 3 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a16-p2-二-48` | 金融机构撤销条例 / 16 | corrected | high | permission / 未知债权人 / 请求清偿 / service；time_scope=在被撤销的金融机构的清算财产分配结束前；继承=16-p0-root-46 |
| 4 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a16-p2-二-49` | 金融机构撤销条例 / 16 | corrected | high | effect / 未知债权人 / 不再予以清偿 / service；time_scope=清算财产分配结束后；继承=16-p0-root-46、16-p2-二-48 |
| 5 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a17-p0-root-50` | 金融机构撤销条例 / 17 | corrected | high | effect / 被撤销的金融机构债务 / 停止计算利息 / execution；time_scope=自撤销决定生效之日起 |
| 6 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a18-p0-root-51` | 金融机构撤销条例 / 18 | corrected | high | definition / 未标明 / 确定清偿债务的清算财产范围 / execution |
| 7 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a18-p1-一-52` | 金融机构撤销条例 / 18 | corrected | high | definition / 未标明 / 清算开始之日起被撤销的金融机构全部财产包括其股东的出资及其他权益其全资子公司的财产和其投资入股的股份属于清算财产 / execution；time_scope=清算开始之日起；继承=18-p0-root-51 |
| 8 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a18-p2-二-53` | 金融机构撤销条例 / 18 | corrected | high | definition / 未标明 / 清算期间被撤销的金融机构依法取得的财产属于清算财产 / execution；time_scope=清算期间；继承=18-p0-root-51 |
| 9 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a18-p3-三-54` | 金融机构撤销条例 / 18 | corrected | high | definition / 未标明 / 被撤销的金融机构的其他财产属于清算财产 / execution；继承=18-p0-root-51 |
| 10 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a18-p4-root-55` | 金融机构撤销条例 / 18 | corrected | high | effect / 被撤销的金融机构 / 恶意转移或者变相转移财产的行为无效 / execution；time_scope=撤销决定生效之日前 |
| 11 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a18-p4-root-56` | 金融机构撤销条例 / 18 | corrected | high | duty / 清算组 / 追回转移和变相转移的财产并入清算财产 / execution；time_scope=撤销决定生效之日前；继承=18-p4-root-55 |
| 12 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a19-p0-root-57` | 金融机构撤销条例 / 19 | corrected | high | duty / 清算组 / 依法评估其财产的实际价值 / execution |
| 13 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a19-p0-root-58` | 金融机构撤销条例 / 19 | corrected | high | duty / 清算组 / 核实损失数额 / execution；继承=19-p0-root-57 |
| 14 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a20-p0-root-59` | 金融机构撤销条例 / 20 | corrected | high | permission / 清算组 / 依法变卖被撤销的金融机构的有效资产 / execution |
| 15 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a20-p0-root-60` | 金融机构撤销条例 / 20 | corrected | high | duty / 清算组 / 按照具有资产评估业务资格的中介机构出具的评估结果确定拍卖底价 / execution；继承=20-p0-root-59 |
| 16 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a20-p1-root-61` | 金融机构撤销条例 / 20 | corrected | high | definition / 未标明 / 有效资产是指被撤销的金融机构经清理核实后具有实际价值的财产 / execution；继承=20-p0-root-59、20-p0-root-60 |
| 17 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a21-p0-root-62` | 金融机构撤销条例 / 21 | corrected | high | effect / 被撤销的金融机构 / 免交税收和行政性收费 / execution |
| 18 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a22-p0-root-63` | 金融机构撤销条例 / 22 | corrected | high | duty / 清算组 / 制作清算方案 / execution |
| 19 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a22-p1-root-64` | 金融机构撤销条例 / 22 | corrected | high | duty / 清算组 / 包括债权人情况、债权数额、清算财产数额、支付个人储蓄存款的本金和合法利息的数额、清偿其他债务的数额等内容并附资产负债表、财产清单、资产评估报告等材料 / execution；继承=22-p0-root-63 |
| 20 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a22-p2-root-65` | 金融机构撤销条例 / 22 | corrected | high | procedure / 清算组 / 与债权人协商清算方案后报中国人民银行确认 / execution；继承=22-p1-root-64 |
| 21 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a23-p0-root-66` | 金融机构撤销条例 / 23 | corrected | high | duty / 清算组 / 先支付个人储蓄存款的本金和合法利息 / execution；继承=22-p2-root-65 |
| 22 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a24-p0-root-67` | 金融机构撤销条例 / 24 | corrected | high | duty / 清算组 / 清偿法人和其他组织的债务 / execution；继承=23-p0-root-66 |
| 23 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a25-p0-root-68` | 金融机构撤销条例 / 25 | corrected | high | duty / 清算组 / 按照股东的出资比例或者持有的股份比例分配 / execution；继承=24-p0-root-67 |
| 24 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a26-p0-root-69` | 金融机构撤销条例 / 26 | corrected | high | duty / 清算组 / 制作清算报告、清算期内收支报表和各种财务账册报中国人民银行确认 / execution |
| 25 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a27-p0-root-70` | 金融机构撤销条例 / 27 | corrected | medium | duty / 清算组 / 向工商行政管理机关办理注销登记手续 / execution |
| 26 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a28-p0-root-71` | 金融机构撤销条例 / 28 | corrected | high | duty / 中国人民银行指定的机构 / 负责保管 / execution |
| 27 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a29-p0-root-72` | 金融机构撤销条例 / 29 | corrected | high | duty / 审计机关 / 对被撤销的金融机构负责人进行审计 / investigation |
| 28 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a30-p0-root-73` | 金融机构撤销条例 / 30 | corrected | high | liability / 被撤销的金融机构的高级管理人员和其他有关人员 / 依法追究刑事责任 / general |
| 29 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a30-p0-root-74` | 金融机构撤销条例 / 30 | corrected | medium | liability / 被撤销的金融机构的高级管理人员和其他有关人员 / 给予撤职直至开除的纪律处分并终身不得在任何金融机构担任高级管理职务或者与原职务相当的职务 / general；time_scope=终身；继承=30-p0-root-73 |
| 30 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a31-p0-root-75` | 金融机构撤销条例 / 31 | corrected | high | liability / 中国人民银行的工作人员 / 依法追究刑事责任 / general |
| 31 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a31-p0-root-76` | 金融机构撤销条例 / 31 | corrected | high | liability / 中国人民银行的工作人员 / 给予记大过、降级或者撤职的行政处分 / general；继承=31-p0-root-75 |
| 32 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a32-p0-root-77` | 金融机构撤销条例 / 32 | corrected | high | liability / 任何国家机关工作人员 / 依法追究刑事责任 / general |
| 33 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a32-p0-root-78` | 金融机构撤销条例 / 32 | corrected | high | liability / 任何国家机关工作人员 / 给予记大过、降级或者撤职的行政处分 / general；继承=32-p0-root-77 |
| 34 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a33-p0-root-79` | 金融机构撤销条例 / 33 | corrected | high | liability / 被撤销的金融机构工作人员 / 依法追究刑事责任 / general |
| 35 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a33-p0-root-80` | 金融机构撤销条例 / 33 | corrected | high | liability / 被撤销的金融机构工作人员 / 给予撤职直至开除的纪律处分 / general；继承=33-p0-root-79 |
| 36 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a33-p1-一-81` | 金融机构撤销条例 / 33 | rejected | high | 拒绝独立实例；第33条第（一）项只是“有下列行为之一”的触发情形，已并入root-79刑事责任和root-80纪律处分条件。 |
| 37 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a33-p2-二-82` | 金融机构撤销条例 / 33 | rejected | high | 拒绝独立实例；第33条第（二）项仅是拒绝或虚假提供情况的触发枚举，已并入root-79和root-80。 |
| 38 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a33-p3-三-83` | 金融机构撤销条例 / 33 | rejected | high | 拒绝独立实例；第33条第（三）项仅是抽逃资金、隐匿财产、逃避债务的触发枚举，已并入root-79和root-80。 |
| 39 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a33-p4-四-84` | 金融机构撤销条例 / 33 | rejected | high | 拒绝独立实例；第33条第（四）项仅是恶意或变相转移财产的触发枚举，已并入root-79和root-80。 |
| 40 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a34-p0-root-85` | 金融机构撤销条例 / 34 | corrected | high | procedure / 中国人民银行 / 依照《非法金融机构和非法金融业务活动取缔办法》予以取缔 / execution；time_scope=撤销决定生效后 |
| 41 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a34-p0-root-86` | 金融机构撤销条例 / 34 | corrected | medium | liability / 被撤销的金融机构 / 依法追究刑事责任 / general；继承=34-p0-root-85 |
| 42 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a34-p0-root-87` | 金融机构撤销条例 / 34 | corrected | high | liability / 被撤销的金融机构 / 依法给予行政处罚 / execution；继承=34-p0-root-85 |
| 43 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a35-p0-root-88` | 金融机构撤销条例 / 35 | corrected | high | liability / 清算组的工作人员 / 依法追究刑事责任 / general |
| 44 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a35-p0-root-89` | 金融机构撤销条例 / 35 | corrected | high | liability / 清算组的工作人员 / 给予降级直至开除的行政处分或者纪律处分 / general；继承=35-p0-root-88 |
| 45 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a36-p0-root-90` | 金融机构撤销条例 / 36 | corrected | high | liability / 中国人民银行工作人员及其他有关人员 / 依法追究刑事责任 / general |
| 46 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a36-p0-root-91` | 金融机构撤销条例 / 36 | corrected | high | liability / 中国人民银行工作人员及其他有关人员 / 给予降级直至开除的行政处分或者纪律处分 / general；继承=36-p0-root-90 |
| 47 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a37-p0-root-92` | 金融机构撤销条例 / 37 | corrected | medium | liability / 托管机构 / 依法承担民事责任 / execution |
| 48 | `external-audit-ff8080816f3e9784016f41ea30ce0195-a38-p0-root-93` | 金融机构撤销条例 / 38 | corrected | high | effect / 本条例 / 自2001年12月15日起施行 / general；time_scope=2001年12月15日起 |
| 49 | `external-audit-ff8080816f3e9784016f4237f6770351-a1-p0-root-1` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 1 | corrected | high | purpose / 国务院 / 制定本办法 / general |
| 50 | `external-audit-ff8080816f3e9784016f4237f6770351-a2-p0-root-2` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 2 | corrected | high | definition / 未标明 / 卫星地面接收设施接收外国卫星传送的电视节目是指单位利用已有的卫星地面接收设施或者设置专门的卫星地面接收设施接收与本单位业务工作有直接关系的外国卫星传送的电视节目 / general |
| 51 | `external-audit-ff8080816f3e9784016f4237f6770351-a3-p0-root-3` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 3 | corrected | high | duty / 国务院广播电视行政管理部门 / 负责全国卫星地面接收设施接收外国卫星传送的电视节目的管理工作 / general |
| 52 | `external-audit-ff8080816f3e9784016f4237f6770351-a3-p1-root-4` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 3 | corrected | high | duty / 省、自治区、直辖市人民政府广播电视行政管理部门 / 负责本行政区内卫星地面接收设施接收外国卫星传送的电视节目的管理工作 / general |
| 53 | `external-audit-ff8080816f3e9784016f4237f6770351-a4-p0-root-5` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 4 | corrected | high | permission / 教育、科研、新闻、金融、经贸以及其他确因业务工作需要的单位 / 按照本办法的规定申请利用已有的卫星地面接收设施或者设置专门的卫星地面接收设施接收外国卫星传送的电视节目 / general |
| 54 | `external-audit-ff8080816f3e9784016f4237f6770351-a4-p1-root-6` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 4 | corrected | high | permission / 常住外国人的涉外宾馆(饭店)、公寓 / 按照本办法的规定申请设置专门接收外国卫星传送的电视节目的卫星地面接收设施 / general |
| 55 | `external-audit-ff8080816f3e9784016f4237f6770351-a4-p2-root-7` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 4 | corrected | high | duty / 广播电视行政管理部门 / 组织提供安装和维修服务 / service |
| 56 | `external-audit-ff8080816f3e9784016f4237f6770351-a5-p0-root-8` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 5 | corrected | high | duty / 申请单位 / 具备接收外国卫星传送电视节目的法定申请条件 / general |
| 57 | `external-audit-ff8080816f3e9784016f4237f6770351-a5-p1-一-9` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 5 | rejected | high | 拒绝独立实例；第5条第（一）项只是申请条件“业务工作确有必要”，已并入root-8的conditions。 |
| 58 | `external-audit-ff8080816f3e9784016f4237f6770351-a5-p2-二-10` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 5 | rejected | high | 拒绝独立实例；第5条第（二）项只是接收方位、内容和收视对象范围条件，已并入root-8；对第（一）项的继承应改为总规则。 |
| 59 | `external-audit-ff8080816f3e9784016f4237f6770351-a5-p3-三-11` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 5 | rejected | high | 拒绝独立实例；第5条第（三）项只是符合国家标准技术设备条件，已并入root-8，主体不是国家。 |
| 60 | `external-audit-ff8080816f3e9784016f4237f6770351-a5-p4-四-12` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 5 | rejected | high | 拒绝独立实例；第5条第（四）项只是合格专职管理人员条件，已并入root-8，主体不是人员。 |
| 61 | `external-audit-ff8080816f3e9784016f4237f6770351-a5-p5-五-13` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 5 | rejected | high | 拒绝独立实例；第5条第（五）项只是健全管理制度条件，已并入root-8，主体不是人员。 |
| 62 | `external-audit-ff8080816f3e9784016f4237f6770351-a6-p0-root-14` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 6 | corrected | high | duty / 利用已有的或者设置专门的卫星地面接收设施接收外国卫星传送的电视节目的单位 / 向省级以上主管部门提出书面申请经审查同意的由申请单位报所在省自治区直辖市人民政府广播电视行政管理部门审批 / execution |
| 63 | `external-audit-ff8080816f3e9784016f4237f6770351-a6-p0-root-15` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 6 | corrected | high | procedure / 省、自治区、直辖市人民政府广播电视行政管理部门 / 发给《卫星地面接收设施接收外国卫星传送的电视节目许可证》并由审批机关报国务院广播电视行政管理部门、公安部门、国家安全部门备案 / service；继承=6-p0-root-14 |
| 64 | `external-audit-ff8080816f3e9784016f4237f6770351-a7-p0-root-16` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 7 | corrected | high | prohibition / 已有卫星地面接收设施且未持有《许可证》的单位 / 接收外国卫星传送的电视节目 / general |
| 65 | `external-audit-ff8080816f3e9784016f4237f6770351-a7-p0-root-17` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 7 | corrected | high | prohibition / 其他未持有《许可证》的单位 / 设置卫星地面接收设施接收外国卫星传送的电视节目 / general |
| 66 | `external-audit-ff8080816f3e9784016f4237f6770351-a8-p0-root-18` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 8 | corrected | high | duty / 持有《许可证》的单位 / 严格按照《许可证》载明的接收目的、接收内容、接收方位、接收方式和收视对象的范围等要求接收和使用外国电视节目 / general |
| 67 | `external-audit-ff8080816f3e9784016f4237f6770351-a8-p1-root-19` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 8 | corrected | high | prohibition / 持有《许可证》的单位 / 涂改或者转让《许可证》 / general；继承=8-p0-root-18 |
| 68 | `external-audit-ff8080816f3e9784016f4237f6770351-a8-p1-root-20` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 8 | corrected | high | duty / 持有《许可证》的单位 / 及时报请审批机关换发或者注销《许可证》 / service；继承=8-p0-root-18 |
| 69 | `external-audit-ff8080816f3e9784016f4237f6770351-a9-p0-root-21` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 9 | corrected | high | permission / 持有《许可证》的单位 / 在本单位业务工作中使用接收的外国卫星传送的电视节目 / general |
| 70 | `external-audit-ff8080816f3e9784016f4237f6770351-a9-p0-root-22` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 9 | corrected | high | prohibition / 持有《许可证》的单位 / 录制 / general；例外=本单位领导批准；继承=9-p0-root-21 |
| 71 | `external-audit-ff8080816f3e9784016f4237f6770351-a9-p0-root-23` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 9 | corrected | high | prohibition / 持有《许可证》的单位 / 将所接收的外国卫星传送的电视节目在国内电视台、有线电视台、录像放映点播放或者以其他方式进行传播 / general；继承=9-p0-root-21 |
| 72 | `external-audit-ff8080816f3e9784016f4237f6770351-a9-p1-root-24` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 9 | corrected | high | duty / 持有《许可证》的单位 / 定期报所在地的广播电视行政管理部门、公安机关、国家安全机关备案 / service；继承=9-p0-root-22 |
| 73 | `external-audit-ff8080816f3e9784016f4237f6770351-a9-p2-root-25` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 9 | corrected | high | duty / 持有《许可证》的单位 / 指定专人严格保管 / general；继承=9-p1-root-24 |
| 74 | `external-audit-ff8080816f3e9784016f4237f6770351-a10-p0-root-26` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 10 | corrected | medium | duty / 广播电视行政管理部门、公安机关、国家安全机关 / 监督检查卫星地面接收设施接收外国卫星传送的电视节目的管理工作 / investigation |
| 75 | `external-audit-ff8080816f3e9784016f4237f6770351-a11-p0-root-27` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 11 | corrected | high | penalty / 省、自治区、直辖市人民政府广播电视行政管理部门会同公安机关、国家安全机关 / 给予警告、二万元以下的罚款、直至吊销《许可证》的处罚 / execution |
| 76 | `external-audit-ff8080816f3e9784016f4237f6770351-a11-p0-root-28` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 11 | corrected | high | permission / 省、自治区、直辖市人民政府广播电视行政管理部门会同公安机关、国家安全机关 / 同时没收其使用的卫星地面接收设施 / execution；继承=11-p0-root-27 |
| 77 | `external-audit-ff8080816f3e9784016f4237f6770351-a11-p0-root-29` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 11 | corrected | high | permission / 省、自治区、直辖市人民政府广播电视行政管理部门、公安机关、国家安全机关 / 建议其主管部门给予行政处分 / execution；继承=11-p0-root-27 |
| 78 | `external-audit-ff8080816f3e9784016f4237f6770351-a11-p0-root-30` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 11 | corrected | high | liability / 单位的直接负责的主管人员和其他直接责任人员 / 依法追究刑事责任 / general；继承=11-p0-root-27 |
| 79 | `external-audit-ff8080816f3e9784016f4237f6770351-a12-p0-root-31` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 12 | corrected | high | penalty / 省、自治区、直辖市人民政府广播电视行政管理部门会同公安机关、国家安全机关 / 没收其卫星地面接收设施并处以五万元以下的罚款 / execution |
| 80 | `external-audit-ff8080816f3e9784016f4237f6770351-a12-p0-root-32` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 12 | corrected | high | permission / 省、自治区、直辖市人民政府广播电视行政管理部门会同公安机关、国家安全机关 / 建议其主管部门给予行政处分 / execution；继承=12-p0-root-31 |
| 81 | `external-audit-ff8080816f3e9784016f4237f6770351-a12-p0-root-33` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 12 | corrected | high | liability / 单位的直接负责的主管人员和其他直接责任人员 / 依法追究刑事责任 / general；继承=12-p0-root-31 |
| 82 | `external-audit-ff8080816f3e9784016f4237f6770351-a13-p0-root-34` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 13 | corrected | high | right / 当事人 / 向同级人民政府申请复议 / review；time_scope=自收到处罚决定书之日起十五日内 |
| 83 | `external-audit-ff8080816f3e9784016f4237f6770351-a13-p0-root-35` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 13 | corrected | high | right / 当事人 / 向人民法院起诉 / review；time_scope=自收到处罚决定书之日起十五日内 |
| 84 | `external-audit-ff8080816f3e9784016f4237f6770351-a13-p0-root-36` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 13 | corrected | high | right / 当事人 / 向人民法院起诉 / review；time_scope=自收到复议决定书之日起十五日内；继承=13-p0-root-34 |
| 85 | `external-audit-ff8080816f3e9784016f4237f6770351-a13-p0-root-37` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 13 | corrected | high | effect / 吊销许可证的处罚 / 生效 / review；time_scope=法定十五日期限届满后；继承=13-p0-root-34、13-p0-root-35 |
| 86 | `external-audit-ff8080816f3e9784016f4237f6770351-a13-p0-root-38` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 13 | corrected | high | procedure / 作出处罚决定的机关 / 申请人民法院强制执行罚款的处罚 / execution；time_scope=法定十五日期限届满后；继承=13-p0-root-34、13-p0-root-35 |
| 87 | `external-audit-ff8080816f3e9784016f4237f6770351-a14-p0-root-39` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 14 | corrected | high | duty / 军队有关部门、国务院公安部门、国务院国家安全部门 / 分别制定措施进行管理 / general |
| 88 | `external-audit-ff8080816f3e9784016f4237f6770351-a14-p1-root-40` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 14 | corrected | high | procedure / 外国驻华使(领)馆以及其他享有外交特权与豁免的机构 / 通过外交途径办理设置卫星地面接收设施接收外国卫星传送的电视节目事项 / general |
| 89 | `external-audit-ff8080816f3e9784016f4237f6770351-a15-p0-root-41` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 15 | corrected | high | power / 国务院广播电视行政管理部门 / 解释本办法 / general |
| 90 | `external-audit-ff8080816f3e9784016f4237f6770351-a16-p0-root-42` | 卫星地面接收设施接收外国卫星传送电视节目管理办法 / 16 | corrected | high | effect / 本办法 / 自发布之日起施行 / general；time_scope=自发布之日起 |
| 91 | `external-audit-ff8080816f3e9784016f4243e3530414-a1-p0-root-1` | 工人考核条例 / 1 | corrected | high | purpose / 国务院 / 制定本条例 / general |
| 92 | `external-audit-ff8080816f3e9784016f4243e3530414-a2-p0-root-2` | 工人考核条例 / 2 | corrected | high | other / 全民所有制企业、事业单位和国家机关 / 适用本条例 / general |
| 93 | `external-audit-ff8080816f3e9784016f4243e3530414-a3-p0-root-3` | 工人考核条例 / 3 | corrected | high | procedure / 国家 / 实行工人考核制度 / general |
| 94 | `external-audit-ff8080816f3e9784016f4243e3530414-a3-p0-root-4` | 工人考核条例 / 3 | corrected | high | duty / 未标明 / 将工人的考核与使用相结合并按照国家有关规定确定其工资待遇 / general |
| 95 | `external-audit-ff8080816f3e9784016f4243e3530414-a4-p0-root-5` | 工人考核条例 / 4 | corrected | high | duty / 未标明 / 从实际出发统筹安排严格标准保证质量 / general |
| 96 | `external-audit-ff8080816f3e9784016f4243e3530414-a5-p0-root-6` | 工人考核条例 / 5 | corrected | high | definition / 未标明 / 工人考核分为录用考核、转正定级考核、上岗转岗考核、本等级考核、升级考核以及技师、高级技师任职资格的考评 / general |
| 97 | `external-audit-ff8080816f3e9784016f4243e3530414-a6-p0-root-7` | 工人考核条例 / 6 | corrected | high | duty / 企业、事业单位和国家机关 / 经工人考核组织的录用考核后择优录用 / general |
| 98 | `external-audit-ff8080816f3e9784016f4243e3530414-a7-p0-root-8` | 工人考核条例 / 7 | corrected | high | duty / 未标明 / 经转正定级考核 / general |
| 99 | `external-audit-ff8080816f3e9784016f4243e3530414-a7-p0-root-9` | 工人考核条例 / 7 | corrected | medium | procedure / 工人 / 经考核合格并取得相应证书后上生产工作岗位独立操作 / general；继承=7-p0-root-8 |
| 100 | `external-audit-ff8080816f3e9784016f4243e3530414-a7-p0-root-10` | 工人考核条例 / 7 | corrected | high | permission / 考核不合格者 / 延期补考 / general；继承=7-p0-root-8 |

## 七、校验结论

- JSONL 100行，100个唯一 norm_id，顺序与输入切片完全一致；verdict、confidence 均在允许枚举内。
- 91个 corrected 均含完整 template 与 applicability；模板ID公式、actor/stage/priority 一致性、conditions/exceptions 字段和 polarity 全部通过校验。
- 3个 corrected_quote 均为对应 normalized 条文的完整连续子串；所有 inherited_from 均存在且无自引用。
- 本片无 confirmed_correct、needs_legal_review、low confidence；6个 medium 均为复合规范拆分或主体粒度问题，已列入仲裁清单。
