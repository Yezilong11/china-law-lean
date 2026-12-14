# norm-c211 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c211.jsonl` 全部 **100** 个实例，覆盖《畜禽规模养殖污染防治条例》第11—44条（62条）、《征收教育费附加的暂行规定》第1—13条（26条）、《放射性同位素与射线装置安全和防护条例》第1—6条（12条）。
- 原文依据：逐条读取三份 `data/normalized/<document-id>.json` 对应条文；程序校验确认 **100/100 quote 均为对应条文连续原文**，故所有 `corrected_quote` 均为 null。
- 库存核对：逐条比对 `data/semantic/inventory_v2.json` 的 template、applicability、span、inherited_from、table；compact 切片与 inventory 一致。100条均为 `region=main`、`table={}`。
- 专家意见：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。major 两项针对劳动合同法、立法法，不直接涉及本切片；沿用其“主体不得由规制对象/依据替代、动作不得为条号或连接词残片、触发条件不得丢失、枚举不得独立升格”的口径。skipped-fragments 的15份文档不含本切片三份文档，故无 skipped fragment 需恢复。
- 版本边界：仅复核仓内 normalized 文本，不把后续修正/废止内容倒灌；官方链接取三份 normalized 的 `source.detail_url`。

## 二、判定口径

1. **模态**：义务/禁止/许可按句义区分；鼓励支持和优惠受益分别用 other/right；行政处罚、行政处分、刑责分别用 penalty/liability；立法目的、定义、生效日期分别用 purpose/definition/procedure。
2. **主体**：明定主体写入 actor_role；条文省略且不能可靠确定时保留“未标明”。国务院、国务院部门、省级政府、审批机关、缴款人、受益人等不得互相替代。
3. **动作与后果**：action_key 去条号、项号和整句处罚/条件拼接；完整 quote 保存在 action_text。罚款、处分、刑责、责令处理等写入 consequence。
4. **条件、例外与继承**：行为范围、情节、程序前提入 conditions；“除……外”入 exceptions。加重/后续规则仅继承真正的前置规则，定义、独立义务和错误重复实例不继承。
5. **阶段**：日常合规/许可/补偿多为 general；税费缴纳、价格/成本执行为 execution；监督检查、整改核查为 investigation；责任追究为 execution。
6. **拆分/合并/拒绝**：第11条四项区域枚举合并到 root-22；第40条两项行为枚举合并到 root-78；第38条 root-75 为重复 right 碎片，拒绝并由 root-74 承载。其他同句不同模态（第5条增长/不得抵顶、第10条返还/禁止撤并、第11条两项禁止、第21条处理/禁止随意处置）保留拆分。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 8 | 8% |
| corrected | 86 | 86% |
| rejected | 6 | 6% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high **93**，medium **7**，low **0**。medium 主要见于政策/分类规范的模态归属及第11条教育附加复合句的工程拆分；无实体法律争议，故无 needs_legal_review。

### 分文档统计

| 文档 | confirmed | corrected | rejected | 合计 |
|---|---:|---:|---:|---:|
| 畜禽规模养殖污染防治条例 | 7 | 49 | 6 | 62 |
| 征收教育费附加的暂行规定 | 0 | 26 | 0 | 26 |
| 放射性同位素与射线装置安全和防护条例 | 1 | 11 | 0 | 12 |

### 拒绝实例

| norm_id | 处理 |
|---|---|
| external-audit-ff8080816f3cbb3c016f41202fec18bf-a11-p2-二-24 | 第11条第（二）项只是“禁止在下列区域内建设”的择一区域条件，没有独立行为模态；应拒绝独立实例并合并入 a11-p0-root-22 的 conditions，不得把 other/区域名词升格为规范。 |
| external-audit-ff8080816f3cbb3c016f41202fec18bf-a11-p3-三-25 | 第11条第（三）项只是禁止建设的区域枚举，原条件仅余“下列”、动作以项号开头；应合并入 a11-p0-root-22 的 conditions，不单独成例。 |
| external-audit-ff8080816f3cbb3c016f41202fec18bf-a11-p4-四-26 | 第11条第（四）项是“法律、法规规定的其他禁止养殖区域”的兜底区域条件；“法律”不是行为主体，原 prohibition/养殖区域残片应拒绝并合并入 a11-p0-root-22。 |
| external-audit-ff8080816f3cbb3c016f41202fec18bf-a38-p0-root-75 | 与 root-74 同 quote、同 span，是同一“责令停止建设，限期补办手续”规则的重复抽取；right/审批机关动作均不能成立，拒绝重复实例，由 root-74 承载。 |
| external-audit-ff8080816f3cbb3c016f41202fec18bf-a40-p1-一-79 | 第40条第（一）项只是“有下列行为之一”的处罚触发枚举，不独立设立规范；应拒绝 other/政府实例并合并入 root-78 的 conditions。 |
| external-audit-ff8080816f3cbb3c016f41202fec18bf-a40-p2-二-80 | 第40条第（二）项只是处罚触发枚举，原 actor 县级以上地方人民政府和项号动作均不成立；应合并入 root-78 的 conditions。 |

## 四、重点修复

- **主体错绑**：第12条环评重点的“国务院”、第21条禁止随意处置的“部门”、第25条补偿的 prohibition/未标明、第29—31、34条优惠的“国家”、教育附加第2条“国务院”、第4/8条“银行”、第11条“部门”漏学校、放射性第3/6条泛“国务院”等均已纠正。
- **模态与阶段**：第25条补偿改 duty；第36—42条责任/处罚改 liability/penalty/procedure；教育附加征收、支付、费率与上缴改 execution duty/prohibition；放射性监管职责改 investigation duty。
- **动作残片**：删除所有条号开头动作；修复第25条“养殖区域……”、第37条“养殖区域内……”、第38条“进行环境影响评价而未进行的由”、放射性第2条“例所称……”等截断。
- **条件污染/遗漏**：第12条“其他”不得继承“重大影响大型”；第27条国家鼓励不得继承规划编制条件；教育附加第5/10/11条多项错承前句；放射性第2条定义不得继承适用条件。
- **例外**：教育附加第2条农村教育事业费附加、第3条国务院另有规定、第4条中央财政上缴，放射性第6条中央/省级发证范围，均从整句条件移入 exceptions。
- **table/quote**：100/100 quote 精确匹配，table 均为空且 region=main，无需 corrected_quote 或表格重建。

## 五、建议回归断言

1. 第11条区域项不得独立成规范；root-22 conditions 应完整包含饮用水水源保护区/风景名胜区、自然保护区核心区和缓冲区、人口集中区域、其他法定禁养区域。
2. 第12条“其他”登记表实例不得继承“重大影响大型”条件；环评重点主体不得为国务院。
3. 第21条“不得随意处置”的 actor 不得为国务院农牧主管部门；同句 duty 与 prohibition 可分例。
4. 第25条必须为补偿 duty，条件保留关闭/搬迁、经济损害及三类政策/整治触发。
5. 第36—42条罚款、责令处理、处分、刑责必须分字段，不得只抽“可以处……罚款”或把处罚机关当作违法主体。
6. 第38条 root-74 与 root-75 不得同时作为不同规范；root-76 应继承 root-74。
7. 第40条 root-78 conditions 必须含两项行为；root-79/80 不得独立升格。
8. 教育附加第2条主体为单位和个人，农村教育事业费附加为例外；第3/4条税率/上缴规则须保留3%和中央/地方财政分流。
9. 教育附加第5条增长教育经费 duty 与不得抵顶 prohibition 不得互相污染条件；第10条返还为 permission，第11条两项禁止须保留。
10. 放射性第2条定义 action 不得以“例”开头且不得继承上一款条件；第3条三款主体应为国务院生态环境主管部门、国务院公安/卫生等部门、地方生态环境主管部门和其他有关部门。
11. 放射性第6条中央发证与省级发证的主体、对象和例外必须互为补充，不能都由“国务院”审批。

## 六、逐条覆盖索引

| # | norm_id | 条/款/项 | verdict | 置信度 | 核心判断 |
|---:|---|---|---|---|---|
| 1 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a11-p2-二-24 | 11/p2/二 | rejected | high | 拒绝独立实例；合并/去重 |
| 2 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a11-p3-三-25 | 11/p3/三 | rejected | high | 拒绝独立实例；合并/去重 |
| 3 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a11-p4-四-26 | 11/p4/四 | rejected | high | 拒绝独立实例；合并/去重 |
| 4 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a12-p0-root-27 | 12/p0 | corrected | high | duty；主体=畜禽养殖场、养殖小区；动作=符合畜牧业发展规划、畜禽养殖污染防治规划，满足动物防疫条件，并进行环境影响评价 |
| 5 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a12-p0-root-28 | 12/p0 | corrected | high | duty；主体=畜禽养殖场、养殖小区；动作=编制环境影响报告书 |
| 6 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a12-p0-root-29 | 12/p0 | corrected | high | duty；主体=畜禽养殖场、养殖小区；动作=填报环境影响登记表；修正继承 |
| 7 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a12-p0-root-30 | 12/p0 | corrected | high | procedure；主体=国务院环境保护主管部门、国务院农牧主管部门；动作=确定大型畜禽养殖场、养殖小区的管理目录 |
| 8 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a12-p1-root-31 | 12/p1 | corrected | high | duty；主体=畜禽养殖场、养殖小区；动作=在环境影响评价中包括废弃物种类和数量、综合利用和无害化处理方案和措施、消纳处理及直接排放情况、对水体土壤和人体健康的影响及控制减少影响的方案和措施 |
| 9 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a13-p0-root-32 | 13/p0 | corrected | high | duty；主体=畜禽养殖场、养殖小区；动作=建设相应的畜禽粪便、污水与雨水分流设施，畜禽粪便、污水的贮存设施，粪污厌氧消化和堆沤、有机肥加工、制取沼气、沼渣沼液分离和输送、污水处理、畜禽尸体处理等综合利用和无害化处理设施 |
| 10 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a13-p0-root-33 | 13/p0 | confirmed_correct | high | 确认正确 |
| 11 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a13-p1-root-34 | 13/p1 | corrected | high | prohibition；主体=畜禽养殖场、养殖小区；动作=投入生产或者使用 |
| 12 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a13-p2-root-35 | 13/p2 | corrected | high | duty；主体=畜禽养殖场、养殖小区；动作=确保污染防治配套设施正常运行；修正继承 |
| 13 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a14-p0-root-36 | 14/p0 | corrected | high | duty；主体=畜禽养殖者；动作=采取科学的饲养方式和废弃物处理工艺等有效措施，减少畜禽养殖废弃物的产生量和向环境的排放量 |
| 14 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a15-p0-root-37 | 15/p0 | corrected | high | other；主体=国家；动作=鼓励和支持采取粪肥还田、制取沼气、制造有机肥等方法，对畜禽养殖废弃物进行综合利用 |
| 15 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a16-p0-root-38 | 16/p0 | corrected | high | other；主体=国家；动作=鼓励和支持采取种植和养殖相结合的方式消纳利用畜禽养殖废弃物，促进畜禽粪便、污水等废弃物就地就近利用 |
| 16 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a17-p0-root-39 | 17/p0 | corrected | high | other；主体=国家；动作=鼓励和支持沼气制取、有机肥生产等废弃物综合利用以及沼渣沼液输送和施用、沼气发电等相关配套设施建设 |
| 17 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a18-p0-root-40 | 18/p0 | confirmed_correct | high | 确认正确 |
| 18 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a19-p0-root-41 | 19/p0 | corrected | high | duty；主体=从事畜禽养殖活动和畜禽养殖废弃物处理活动的单位或者个人；动作=及时对畜禽粪便、畜禽尸体、污水等进行收集、贮存、清运，防止恶臭和畜禽养殖废弃物渗出、泄漏 |
| 19 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a20-p0-root-42 | 20/p0 | confirmed_correct | high | 确认正确 |
| 20 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a20-p0-root-43 | 20/p0 | confirmed_correct | high | 确认正确 |
| 21 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a21-p0-root-44 | 21/p0 | confirmed_correct | high | 确认正确 |
| 22 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a21-p0-root-45 | 21/p0 | corrected | high | prohibition；主体=未标明；动作=随意处置 |
| 23 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a22-p0-root-46 | 22/p0 | corrected | high | duty；主体=畜禽养殖场、养殖小区；动作=定期将畜禽养殖品种、规模以及畜禽养殖废弃物的产生、排放和综合利用等情况，报县级人民政府环境保护主管部门备案 |
| 24 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a22-p0-root-47 | 22/p0 | corrected | high | duty；主体=环境保护主管部门；动作=定期将备案情况抄送同级农牧主管部门 |
| 25 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a23-p0-root-48 | 23/p0 | confirmed_correct | high | 确认正确 |
| 26 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a23-p1-root-49 | 23/p1 | corrected | high | duty；主体=乡镇人民政府、基层群众自治组织；动作=及时制止和报告 |
| 27 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a24-p0-root-50 | 24/p0 | corrected | high | duty；主体=市、县人民政府；动作=制定综合整治方案，采取组织建设畜禽养殖废弃物综合利用和无害化处理设施、有计划搬迁或者关闭畜禽养殖场所等措施，对畜禽养殖污染进行治理 |
| 28 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a25-p0-root-51 | 25/p0 | corrected | medium | duty；主体=县级以上地方人民政府；动作=依法予以补偿 |
| 29 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a26-p0-root-52 | 26/p0 | confirmed_correct | high | 确认正确 |
| 30 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a27-p0-root-53 | 27/p0 | corrected | high | duty；主体=县级以上地方人民政府；动作=统筹安排，将规模化畜禽养殖用地纳入规划，落实养殖用地 |
| 31 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a27-p1-root-54 | 27/p1 | corrected | high | other；主体=国家；动作=鼓励利用废弃地和荒山、荒沟、荒丘、荒滩等未利用地开展规模化、标准化畜禽养殖 |
| 32 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a27-p2-root-55 | 27/p2 | corrected | medium | other；主体=未标明；动作=畜禽养殖用地按农用地管理，并按照国家有关规定确定生产设施用地和必要的污染防治等附属设施用地 |
| 33 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a28-p0-root-56 | 28/p0 | corrected | high | permission；主体=畜禽养殖场、养殖小区；动作=按照国家规定申请包括污染治理贷款贴息补助在内的环境保护等相关资金支持 |
| 34 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a29-p0-root-57 | 29/p0 | corrected | high | right；主体=进行畜禽养殖污染防治或者从事畜禽养殖废弃物综合利用活动的单位和个人；动作=享受国家规定的相关税收优惠政策 |
| 35 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a30-p0-root-58 | 30/p0 | corrected | high | right；主体=利用畜禽养殖废弃物生产有机肥产品的单位和个人；动作=享受国家关于化肥运力安排等支持政策 |
| 36 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a30-p0-root-59 | 30/p0 | corrected | high | right；主体=购买使用有机肥产品的单位和个人；动作=享受不低于国家关于化肥的使用补贴等优惠政策 |
| 37 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a30-p1-root-60 | 30/p1 | corrected | high | other；主体=畜禽养殖场、养殖小区；动作=畜禽养殖污染防治设施运行用电执行农业用电价格 |
| 38 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a31-p0-root-61 | 31/p0 | corrected | high | other；主体=国家；动作=鼓励和支持利用畜禽养殖废弃物进行沼气发电，自发自用、多余电量接入电网 |
| 39 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a31-p0-root-62 | 31/p0 | corrected | high | duty；主体=电网企业；动作=依照法律和国家有关规定为沼气发电提供无歧视的电网接入服务，并全额收购其电网覆盖范围内符合并网技术标准的多余电量 |
| 40 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a31-p1-root-63 | 31/p1 | corrected | high | right；主体=利用畜禽养殖废弃物进行沼气发电的单位和个人；动作=依法享受国家规定的上网电价优惠政策 |
| 41 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a31-p1-root-64 | 31/p1 | corrected | high | right；主体=利用畜禽养殖废弃物制取沼气或进而制取天然气的单位和个人；动作=依法享受新能源优惠政策 |
| 42 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a32-p0-root-65 | 32/p0 | corrected | high | permission；主体=地方各级人民政府；动作=对畜禽养殖场、养殖小区支出的建设项目环境影响咨询费用给予补助 |
| 43 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a33-p0-root-66 | 33/p0 | corrected | medium | other；主体=国家；动作=鼓励和支持对染疫畜禽、病死或者死因不明畜禽尸体进行集中无害化处理，并按照国家有关规定对处理费用、养殖损失给予适当补助 |
| 44 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a34-p0-root-67 | 34/p0 | corrected | medium | duty；主体=县级人民政府、县级以上人民政府；动作=按照国家有关规定给予奖励，并优先列入环境保护和畜禽养殖发展相关财政资金扶持范围 |
| 45 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a35-p0-root-68 | 35/p0 | corrected | high | permission；主体=畜禽养殖户；动作=依照本条例规定享受相关激励和扶持政策 |
| 46 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a36-p0-root-69 | 36/p0 | corrected | high | liability；主体=直接负责的主管人员和其他直接责任人员；动作=未依照本条例规定履行职责 |
| 47 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a36-p0-root-70 | 36/p0 | corrected | high | liability；主体=直接负责的主管人员和其他直接责任人员；动作=构成犯罪；修正继承 |
| 48 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a37-p0-root-71 | 37/p0 | corrected | high | procedure；主体=县级以上地方人民政府环境保护主管部门；动作=责令停止违法行为 |
| 49 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a37-p0-root-72 | 37/p0 | corrected | high | penalty；主体=县级以上地方人民政府环境保护主管部门、县级以上人民政府；动作=拒不停止违法行为；修正继承 |
| 50 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a37-p0-root-73 | 37/p0 | corrected | high | penalty；主体=县级以上地方人民政府环境保护主管部门、有批准权的人民政府；动作=在饮用水水源保护区建设畜禽养殖场、养殖小区 |
| 51 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a38-p0-root-74 | 38/p0 | corrected | high | procedure；主体=有权审批该项目环境影响评价文件的环境保护主管部门；动作=责令停止建设，限期补办手续；修正继承 |
| 52 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a38-p0-root-75 | 38/p0 | rejected | high | 拒绝独立实例；合并/去重 |
| 53 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a38-p0-root-76 | 38/p0 | corrected | high | penalty；主体=有权审批该项目环境影响评价文件的环境保护主管部门；动作=逾期不补办手续；修正继承 |
| 54 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a39-p0-root-77 | 39/p0 | corrected | high | penalty；主体=县级以上人民政府环境保护主管部门；动作=投入生产、使用或者污染防治配套设施未正常运行 |
| 55 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a40-p0-root-78 | 40/p0 | corrected | high | procedure；主体=县级以上地方人民政府环境保护主管部门；动作=责令停止违法行为，限期采取治理措施消除污染，并依照《中华人民共和国水污染防治法》《中华人民共和国固体废物污染环境防治法》的有关规定予以处罚 |
| 56 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a40-p1-一-79 | 40/p1/一 | rejected | high | 拒绝独立实例；合并/去重 |
| 57 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a40-p2-二-80 | 40/p2/二 | rejected | high | 拒绝独立实例；合并/去重 |
| 58 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a41-p0-root-81 | 41/p0 | corrected | high | penalty；主体=县级以上地方人民政府环境保护主管部门；动作=违法排放畜禽养殖废弃物 |
| 59 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a41-p0-root-82 | 41/p0 | corrected | high | duty；主体=县级以上地方人民政府环境保护主管部门；动作=会同同级人民政府农牧等有关部门对整改措施的落实情况及时进行核查，并向社会公布核查结果；修正继承 |
| 60 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a42-p0-root-83 | 42/p0 | corrected | high | penalty；主体=动物卫生监督机构；动作=未按照规定对染疫畜禽和病害畜禽养殖废弃物进行无害化处理 |
| 61 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a43-p0-root-84 | 43/p0 | corrected | high | procedure；主体=省级人民政府；动作=确定畜禽养殖场、养殖小区的具体规模标准，并报国务院环境保护主管部门和国务院农牧主管部门备案 |
| 62 | external-audit-ff8080816f3cbb3c016f41202fec18bf-a44-p0-root-85 | 44/p0 | corrected | high | procedure；主体=未标明；动作=本条例自2014年1月1日起施行 |
| 63 | external-audit-ff8080816f3cbb3c016f412396fc1973-a1-p0-root-1 | 1/p0 | corrected | high | purpose；主体=未标明；动作=为贯彻落实《中共中央关于教育体制改革的决定》，加快发展地方教育事业，扩大地方教育经费的资金来源，特制定本规定 |
| 64 | external-audit-ff8080816f3cbb3c016f412396fc1973-a2-p0-root-2 | 2/p0 | corrected | high | duty；主体=缴纳消费税、增值税、营业税的单位和个人；动作=依照本规定缴纳教育费附加；含例外 |
| 65 | external-audit-ff8080816f3cbb3c016f412396fc1973-a3-p0-root-3 | 3/p0 | corrected | high | duty；主体=缴纳税款的单位和个人；动作=以实际缴纳的增值税、营业税、消费税税额为计征依据，按3%费率分别与相应税种同时缴纳教育费附加 |
| 66 | external-audit-ff8080816f3cbb3c016f412396fc1973-a3-p1-root-4 | 3/p1 | corrected | high | prohibition；主体=任何地区、部门；动作=擅自提高或者降低教育费附加率；含例外 |
| 67 | external-audit-ff8080816f3cbb3c016f412396fc1973-a4-p0-root-5 | 4/p0 | corrected | high | duty；主体=其余单位和个人；动作=就地上缴地方财政；含例外 |
| 68 | external-audit-ff8080816f3cbb3c016f412396fc1973-a5-p0-root-6 | 5/p0 | corrected | high | duty；主体=税务机关；动作=征收教育费附加 |
| 69 | external-audit-ff8080816f3cbb3c016f412396fc1973-a5-p1-root-7 | 5/p1 | corrected | high | duty；主体=未标明；动作=将教育费附加纳入预算管理，作为教育专项资金，根据先收后支、列收列支、收支平衡原则使用和管理；修正继承 |
| 70 | external-audit-ff8080816f3cbb3c016f412396fc1973-a5-p1-root-8 | 5/p1 | corrected | high | duty；主体=地方各级人民政府；动作=依照国家有关规定，使预算内教育事业费逐步增长；修正继承 |
| 71 | external-audit-ff8080816f3cbb3c016f412396fc1973-a5-p1-root-9 | 5/p1 | corrected | high | prohibition；主体=地方各级人民政府；动作=因教育费附加纳入预算专项资金管理而抵顶教育事业费拨款；修正继承 |
| 72 | external-audit-ff8080816f3cbb3c016f412396fc1973-a6-p0-root-10 | 6/p0 | corrected | high | procedure；主体=税务机关；动作=按照消费税、增值税、营业税的有关规定办理教育费附加征收管理 |
| 73 | external-audit-ff8080816f3cbb3c016f412396fc1973-a7-p0-root-11 | 7/p0 | corrected | high | duty；主体=企业；动作=在销售收入（或营业收入）中支付教育费附加 |
| 74 | external-audit-ff8080816f3cbb3c016f412396fc1973-a8-p0-root-12 | 8/p0 | corrected | high | prohibition；主体=地方教育部门；动作=将地方征收的教育费附加用于职工福利和发放奖金 |
| 75 | external-audit-ff8080816f3cbb3c016f412396fc1973-a8-p1-root-13 | 8/p1 | corrected | high | procedure；主体=国家教育委员会；动作=按年度提出分配方案，商财政部同意后，将铁道系统、中国人民银行总行、各专业银行总行、保险总公司随同营业税上缴的教育费附加用于基础教育的薄弱环节 |
| 76 | external-audit-ff8080816f3cbb3c016f412396fc1973-a8-p2-root-14 | 8/p2 | corrected | high | procedure；主体=未标明；动作=将地方征收的教育费附加主要留归当地安排使用 |
| 77 | external-audit-ff8080816f3cbb3c016f412396fc1973-a8-p2-root-15 | 8/p2 | corrected | high | permission；主体=省、自治区、直辖市；动作=适当提取一部分数额用于地区之间的调剂、平衡 |
| 78 | external-audit-ff8080816f3cbb3c016f412396fc1973-a9-p0-root-16 | 9/p0 | corrected | high | duty；主体=地方各级教育部门；动作=每年定期向当地人民政府、上级主管部门和财政部门报告教育费附加收支情况 |
| 79 | external-audit-ff8080816f3cbb3c016f412396fc1973-a10-p0-root-17 | 10/p0 | corrected | high | duty；主体=办有职工子弟学校的单位；动作=先按本规定缴纳教育费附加 |
| 80 | external-audit-ff8080816f3cbb3c016f412396fc1973-a10-p0-root-18 | 10/p0 | corrected | high | permission；主体=教育部门；动作=根据办学情况酌情返还给办学单位，作为对所办学校经费的补贴；修正继承 |
| 81 | external-audit-ff8080816f3cbb3c016f412396fc1973-a10-p0-root-19 | 10/p0 | corrected | high | prohibition；主体=办学单位；动作=借口缴纳教育费附加而撤并学校或者缩小办学规模 |
| 82 | external-audit-ff8080816f3cbb3c016f412396fc1973-a11-p0-root-20 | 11/p0 | corrected | high | prohibition；主体=地方各级教育部门和学校；动作=以任何名目向学生家长和单位集资或者变相集资 |
| 83 | external-audit-ff8080816f3cbb3c016f412396fc1973-a11-p0-root-21 | 11/p0 | corrected | high | prohibition；主体=地方各级教育部门和学校；动作=以任何借口不让学生入学 |
| 84 | external-audit-ff8080816f3cbb3c016f412396fc1973-a11-p1-root-22 | 11/p1 | corrected | medium | procedure；主体=上级教育部门；动作=对违反前款规定者予以制止 |
| 85 | external-audit-ff8080816f3cbb3c016f412396fc1973-a11-p1-root-23 | 11/p1 | corrected | high | right；主体=单位和个人；动作=拒缴；修正继承 |
| 86 | external-audit-ff8080816f3cbb3c016f412396fc1973-a12-p0-root-24 | 12/p0 | corrected | high | duty；主体=财政部；动作=解释本规定 |
| 87 | external-audit-ff8080816f3cbb3c016f412396fc1973-a12-p0-root-25 | 12/p0 | corrected | high | permission；主体=各省、自治区、直辖市人民政府；动作=结合当地实际情况制定实施办法 |
| 88 | external-audit-ff8080816f3cbb3c016f412396fc1973-a13-p0-root-26 | 13/p0 | corrected | high | procedure；主体=未标明；动作=本规定自1986年7月1日起施行 |
| 89 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a1-p0-root-1 | 1/p0 | corrected | high | purpose；主体=未标明；动作=加强对放射性同位素、射线装置安全和防护的监督管理，促进放射性同位素、射线装置的安全应用，保障人体健康，保护环境，制定本条例 |
| 90 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a2-p0-root-2 | 2/p0 | confirmed_correct | high | 确认正确 |
| 91 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a2-p1-root-3 | 2/p1 | corrected | high | definition；主体=未标明；动作=放射性同位素包括放射源和非密封放射性物质；修正继承 |
| 92 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a3-p0-root-4 | 3/p0 | corrected | high | duty；主体=国务院生态环境主管部门；动作=对全国放射性同位素、射线装置的安全和防护工作实施统一监督管理 |
| 93 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a3-p1-root-5 | 3/p1 | corrected | high | duty；主体=国务院公安、卫生等部门；动作=按照职责分工和本条例的规定，对有关放射性同位素、射线装置的安全和防护工作实施监督管理 |
| 94 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a3-p2-root-6 | 3/p2 | corrected | high | duty；主体=县级以上地方人民政府生态环境主管部门和其他有关部门；动作=按照职责分工和本条例的规定，对本行政区域内放射性同位素、射线装置的安全和防护工作实施监督管理 |
| 95 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a4-p0-root-7 | 4/p0 | corrected | high | other；主体=国家；动作=对放射源和射线装置实行分类管理 |
| 96 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a4-p0-root-8 | 4/p0 | corrected | medium | procedure；主体=国务院生态环境主管部门；动作=根据放射源、射线装置对人体健康和环境的潜在危害程度，从高到低将放射源分为Ⅰ类、Ⅱ类、Ⅲ类、Ⅳ类、Ⅴ类，并制定具体分类办法 |
| 97 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a4-p0-root-9 | 4/p0 | corrected | medium | procedure；主体=国务院生态环境主管部门会同国务院卫生主管部门；动作=根据放射源、射线装置对人体健康和环境的潜在危害程度，将射线装置分为Ⅰ类、Ⅱ类、Ⅲ类，并商国务院卫生主管部门制定具体分类办法 |
| 98 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a5-p0-root-10 | 5/p0 | corrected | high | duty；主体=生产、销售、使用放射性同位素和射线装置的单位；动作=依照本章规定取得许可证 |
| 99 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a6-p0-root-11 | 6/p0 | corrected | high | procedure；主体=国务院生态环境主管部门；动作=审批颁发许可证；含例外 |
| 100 | external-audit-ff8080816f3cbb3c016f412c3e031b23-a6-p1-root-12 | 6/p1 | corrected | high | procedure；主体=省、自治区、直辖市人民政府生态环境主管部门；动作=审批颁发其他单位的许可证；含例外 |

## 七、结论

本切片100条全部覆盖：8条确认正确、86条修正、6条拒绝、0条待法律审查。所有文本引证准确；主要问题集中在主体错绑、模态/阶段、条号或残片动作、条件污染/遗漏、例外未结构化、重复/枚举实例升格。本轮仅写本报告与 `norm-c211.jsonl`，未修改 inventory、黄金集、源码或 normalized 原文。
