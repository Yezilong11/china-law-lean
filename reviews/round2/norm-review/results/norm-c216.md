# norm-c216 规范逐条复核报告

## 一、范围、依据与结论

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c216.jsonl` 全部 **100** 个实例，覆盖《民用爆炸物品安全管理条例》第40—55条（81个实例）和《中国公民因私事往来香港地区或者澳门地区的暂行管理办法》第1—8条（19个实例）中本切片所含全部分句、款项和枚举项。
- 原文依据：逐条读取 `data/normalized/external-audit-ff8080816f3cbb3c016f4136f7ed1d4f.json` 与 `data/normalized/external-audit-ff8080816f3cbb3c016f414169611f09.json`。程序校验确认 **100/100 quote 与对应条文逐字一致**，因此所有 `corrected_quote` 均为 null。
- 库存核对：逐条比对 `data/semantic/inventory_v2.json` 对应 template、applicability、span、inherited_from、table；compact 切片的模态、主体、动作、阶段、条件、例外、时间、继承字段与 inventory 一致。100条均为 `region=main`、`table={}`。
- 专家意见：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。major 两项缺陷针对劳动合同法、立法法，不直接涉及本切片；本报告沿用其“主体不得由规制对象或处罚机关替代、动作不得为条号/整句残片、触发条件不得丢失、枚举条件不得独立升格、不同模态不得相互继承”的口径。skipped-fragments 统计的15份文档不含本切片两份文档，且本切片无 table/appendix 隔离碎片，故无需恢复 skipped fragment。
- 官方来源：《民用爆炸物品安全管理条例》<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f4136f7ed1d4f>；《中国公民因私事往来香港地区或者澳门地区的暂行管理办法》<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f414169611f09>。

## 二、判定口径

1. **模态**：命令性义务用 `duty`，禁止用 `prohibition`，授权/申请资格用 `permission`，行政处罚用 `penalty`，刑事责任用 `liability`，权限配置用 `power`，适用范围用 `applicability`，定义用 `definition`，立法依据/目的用 `purpose`，施行/废止法律效果保留 `other`。
2. **主体**：义务主体、被处罚行为人、处罚机关、发证机关分别识别。第44条不得把民用爆炸物品行业主管部门/公安机关当作被处罚主体；第54条不得把“国务院”“人员”当作式样规定主体；港澳办法第4条不得把公安机关当作通行主体。
3. **动作与后果**：`action_key` 去除条号、项号和整句自指，保留构成行为；处罚、没收、吊销、刑责、行政处分等写入 `consequence`。同句不同处罚档保留为同一实例时，在证据中明确后续拆分建议。
4. **阶段**：日常储存、爆破、通行、申请资格等一般合规阶段统一为 `general`；行政处罚执行用 `execution`；立法依据条款用 `legislation`。原第41条及第49条部分 `investigation` 不符合条文性质。
5. **条件与继承**：“下列”“有下列情形之一”必须展开为具体替代条件；加重/转档条件继承基础规则。 “构成犯罪”与“尚不构成犯罪”是互斥分支，不得互相继承犯罪条件。自继承、跨项链式继承一律清除。
6. **拆分/合并/拒绝**：第41条统领句拒绝，四项具体义务保留；第45—50条枚举项是替代触发条件，拒绝独立成例并合并入引领句 conditions；第7、8条资格项同样合并。第52条末句和第48条末款含两类主体/两档后果，当前完整保留并建议后续拆分。
7. **时间、表格与引文**：第55条“同时废止”的时点为2006年9月1日，1984年日期仅为旧法发布信息。100条引文精确、均在正文、无表格，故不改 quote/table。

## 三、总体统计

| 指标 | 数量 | 占比 |
|---|---:|---:|
| 复核实例 | 100 | 100% |
| confirmed_correct | 5 | 5% |
| corrected | 52 | 52% |
| rejected | 43 | 43% |
| needs_legal_review | 0 | 0% |

置信度：high **100**，medium **0**，low **0**。所有判断均可由仓内条文确定；需后续拆分属于工程粒度建议，不构成实体法律争议。

## 四、重点修复

- **主体错绑**：第44条152、153由处罚机关改为被处罚行为人；154补全“民用爆炸物品行业主管部门、公安机关”；第52条206补“从业单位主要负责人”；第53条208、209落到三部门工作人员；第54条210、211分别落到国务院民用爆炸物品行业主管部门、国务院公安部门；港澳办法第4条改为港澳同胞。
- **模态纠正**：第44条150、第45—50条加重处罚档由 other/procedure 改为 penalty；第49条191由只截取“可以并处罚款”的 permission 改为完整行政处罚；第54条改为 power；港澳办法第2条改为 applicability，第3条口岸说明改为 definition，第1条改为 purpose。
- **动作残片与整句**：清除所有条号、项号和“有下列情形之一”空转动作；第44、51、52、53条把违法行为入 action_key、法律后果入 consequence；第41条三项拆分动作分别修正。
- **条件补全**：第45条8项、第46条7项、第47条7项、第48条4项、第49条4项、第50条3项全部合并入基础处罚规则；港澳办法第7条5项、第8条5项全部合并入申请资格规则，第8条第（五）项虽未单列也恢复。
- **继承清理**：第41条跨项/自继承、第42条145自继承、第44条151错误继承150、第52/53条“构成犯罪”分支与“尚不构成犯罪”分支互斥等均已修正。
- **时间范围**：第55条212、213均以“自2006年9月1日起”为 time_scope；1984年1月6日仅作为旧法发布条件。

## 五、拒绝实例及合并去向

| 范围 | norm_id 序号 | 数量 | 处理 |
|---|---|---:|---|
| 第41条统领句 | 2 | 1 | 拒绝“遵守下列规定”空转父规则，四项具体义务由3—12承载 |
| 第45条第（一）至（八）项 | 26—33 | 8 | 合并入23 conditions，并由24、25继承 |
| 第46条第（一）至（七）项 | 36—42 | 7 | 合并入34 conditions，并由35继承 |
| 第47条第（一）至（七）项 | 44—50 | 7 | 合并入43 conditions |
| 第48条第（一）至（四）项 | 54—57 | 4 | 合并入51 conditions，并由52、53继承 |
| 第49条第（一）至（四）项 | 62—65 | 4 | 合并入59 conditions，并由60、61继承 |
| 第50条第（一）至（三）项 | 69—71 | 3 | 合并入66 conditions，并由67、68继承 |
| 港澳办法第7条第（一）至（五）项 | 91—95 | 5 | 合并入90 conditions |
| 港澳办法第8条第（一）至（四）项 | 97—100 | 4 | 合并入96 conditions |

## 六、后续拆分建议

1. 第41条第（一）项135可再拆为“建立出入库检查、登记制度”与“收存发放登记并账物相符”两条义务。
2. 第48条末款190应拆为“责令限期改正”基础处罚与“情节严重吊销《爆破作业人员许可证》”加重处罚两实例。
3. 第49条191可再拆为“责令限期改正”义务与“可以并处罚款”权限/处罚两实例。
4. 第52条末句207应按“主要负责人撤职处分”与“个人经营投资人罚款”拆成两个主体/后果不同的实例。

## 七、校验结果

- 输入/输出各100行，norm_id 顺序与集合完全一致，无遗漏、无重复。
- 100/100 quote 是相应 normalized 条文文本的连续子串；compact 与 inventory 字段无差异。
- 所有 corrected_template 均含完整8字段，corrected_applicability 均含完整6字段；conditions 均含 text/polarity/scope。
- 所有继承目标均存在，且无自继承；互斥刑事/非刑事分支未继承“构成犯罪”条件。
- 未修改 inventory、黄金集、源码或其他复核文件。

## 八、逐条覆盖索引

下表列出全部100条；每条完整修正模板、适用条件、继承、证据和官方链接见同目录 `norm-c216.jsonl`。

| # | norm_id | 条/款/项 | verdict | 核心处理 |
|---:|---|---|---|---|
| 1 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a40-p0-root-133 | 40/p0 | confirmed_correct | 字段与原文、库存一致，确认 |
| 2 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p0-root-134 | 41/p0 | rejected | 拒绝“遵守下列规定”空转统领句；四项具体义务由3—12承载 |
| 3 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p1-一-135 | 41/p1/一 | corrected | duty；主体=民用爆炸物品储存单位或者个人；动作=建立出入库检查、登记制度，收存和发放民用爆炸物品进行登记并做到账目清楚、账物相符；stage=general；条件1项 |
| 4 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p2-二-136 | 41/p2/二 | corrected | prohibition；主体=民用爆炸物品储存单位或者个人；动作=超过储存设计容量；stage=general；条件1项 |
| 5 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p2-二-137 | 41/p2/二 | corrected | duty；主体=民用爆炸物品储存单位或者个人；动作=分库储存；stage=general；条件1项 |
| 6 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p2-二-138 | 41/p2/二 | corrected | prohibition；主体=民用爆炸物品储存单位或者个人；动作=在库房内存放其他物品；stage=general；条件1项 |
| 7 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p3-三-139 | 41/p3/三 | corrected | duty；主体=民用爆炸物品储存单位或者个人；动作=指定专人管理、看护；stage=general；条件1项 |
| 8 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p3-三-140 | 41/p3/三 | corrected | prohibition；主体=无关人员；动作=无关人员进入仓库区内；stage=general；条件1项 |
| 9 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p3-三-141 | 41/p3/三 | corrected | prohibition；主体=人员；动作=在仓库区内吸烟和用火；stage=general；条件1项 |
| 10 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p3-三-142 | 41/p3/三 | corrected | prohibition；主体=人员；动作=把其他容易引起燃烧、爆炸的物品带入仓库区内；stage=general；条件1项 |
| 11 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p3-三-143 | 41/p3/三 | corrected | prohibition；主体=人员；动作=在库房内住宿和进行其他活动；stage=general；条件1项 |
| 12 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a41-p4-四-144 | 41/p4/四 | corrected | duty；主体=民用爆炸物品储存单位或者个人；动作=立即报告当地公安机关；stage=general；条件1项 |
| 13 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a42-p0-root-145 | 42/p0 | corrected | duty；主体=爆破作业单位；动作=具备临时存放民用爆炸物品的条件并设专人管理、看护；stage=general；条件1项 |
| 14 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a42-p0-root-146 | 42/p0 | confirmed_correct | 字段与原文、库存一致，确认 |
| 15 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a43-p0-root-147 | 43/p0 | confirmed_correct | 字段与原文、库存一致，确认 |
| 16 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a43-p0-root-148 | 43/p0 | confirmed_correct | 字段与原文、库存一致，确认 |
| 17 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a44-p0-root-149 | 44/p0 | corrected | liability；主体=单位或者个人；动作=非法制造、买卖、运输、储存民用爆炸物品；stage=general；条件2项 |
| 18 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a44-p0-root-150 | 44/p0 | corrected | penalty；主体=单位或者个人；动作=非法制造、买卖、运输、储存民用爆炸物品；stage=general；条件3项 |
| 19 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a44-p1-root-151 | 44/p1 | corrected | liability；主体=单位或者个人；动作=在生产、储存、运输、使用民用爆炸物品中发生重大事故，造成严重后果或者后果特别严重；stage=general；条件4项 |
| 20 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a44-p2-root-152 | 44/p2 | corrected | penalty；主体=未经许可生产、销售民用爆炸物品的单位或者个人；动作=未经许可生产、销售民用爆炸物品；stage=execution；条件2项 |
| 21 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a44-p3-root-153 | 44/p3 | corrected | penalty；主体=未经许可购买、运输民用爆炸物品或者从事爆破作业的单位或者个人；动作=未经许可购买、运输民用爆炸物品或者从事爆破作业；stage=execution；条件2项 |
| 22 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a44-p4-root-154 | 44/p4 | corrected | duty；主体=民用爆炸物品行业主管部门、公安机关；动作=组织销毁；stage=execution；条件1项 |
| 23 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p0-root-155 | 45/p0 | corrected | penalty；主体=生产、销售民用爆炸物品的企业；动作=实施第45条列举行为之一；stage=execution；条件8项 |
| 24 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p0-root-156 | 45/p0 | corrected | penalty；主体=生产、销售民用爆炸物品的企业；动作=实施第45条列举行为之一且逾期不改正；stage=execution；条件9项；修正继承 |
| 25 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p0-root-157 | 45/p0 | corrected | penalty；主体=生产、销售民用爆炸物品的企业；动作=实施第45条列举行为之一且情节严重；stage=execution；条件9项；修正继承 |
| 26 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p1-一-158 | 45/p1/一 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 27 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p2-二-159 | 45/p2/二 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 28 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p3-三-160 | 45/p3/三 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 29 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p4-四-161 | 45/p4/四 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 30 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p5-五-162 | 45/p5/五 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 31 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p6-六-163 | 45/p6/六 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 32 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p7-七-164 | 45/p7/七 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 33 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a45-p8-八-165 | 45/p8/八 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 34 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a46-p0-root-166 | 46/p0 | corrected | penalty；主体=民用爆炸物品从业单位或者个人；动作=实施第46条列举情形之一；stage=execution；条件7项 |
| 35 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a46-p0-root-167 | 46/p0 | corrected | penalty；主体=民用爆炸物品从业单位或者个人；动作=实施第46条列举情形之一且逾期不改正；stage=execution；条件8项；修正继承 |
| 36 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a46-p1-一-168 | 46/p1/一 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 37 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a46-p2-二-169 | 46/p2/二 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 38 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a46-p3-三-170 | 46/p3/三 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 39 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a46-p4-四-171 | 46/p4/四 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 40 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a46-p5-五-172 | 46/p5/五 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 41 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a46-p6-六-173 | 46/p6/六 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 42 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a46-p7-七-174 | 46/p7/七 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 43 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a47-p0-root-175 | 47/p0 | corrected | penalty；主体=经由道路运输民用爆炸物品的单位或者个人；动作=经由道路运输民用爆炸物品并实施第47条列举情形之一；stage=execution；条件8项 |
| 44 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a47-p1-一-176 | 47/p1/一 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 45 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a47-p2-二-177 | 47/p2/二 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 46 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a47-p3-三-178 | 47/p3/三 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 47 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a47-p4-四-179 | 47/p4/四 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 48 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a47-p5-五-180 | 47/p5/五 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 49 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a47-p6-六-181 | 47/p6/六 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 50 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a47-p7-七-182 | 47/p7/七 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 51 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a48-p0-root-183 | 48/p0 | corrected | penalty；主体=从事爆破作业的单位；动作=从事爆破作业并实施第48条列举情形之一；stage=execution；条件4项 |
| 52 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a48-p0-root-184 | 48/p0 | corrected | penalty；主体=从事爆破作业的单位；动作=实施第48条列举情形之一且逾期不改正；stage=execution；条件5项；修正继承 |
| 53 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a48-p0-root-185 | 48/p0 | corrected | penalty；主体=从事爆破作业的单位；动作=实施第48条列举情形之一且情节严重；stage=execution；条件5项；修正继承 |
| 54 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a48-p1-一-186 | 48/p1/一 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 55 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a48-p2-二-187 | 48/p2/二 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 56 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a48-p3-三-188 | 48/p3/三 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 57 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a48-p4-四-189 | 48/p4/四 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 58 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a48-p5-root-190 | 48/p5 | corrected | penalty；主体=爆破作业人员；动作=违反国家有关标准和规范的规定实施爆破作业；stage=execution；条件1项 |
| 59 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a49-p0-root-191 | 49/p0 | corrected | penalty；主体=民用爆炸物品储存单位或者个人；动作=实施第49条列举情形之一；stage=execution；条件4项 |
| 60 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a49-p0-root-192 | 49/p0 | corrected | penalty；主体=民用爆炸物品储存单位或者个人；动作=实施第49条列举情形之一且逾期不改正；stage=execution；条件5项；修正继承 |
| 61 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a49-p0-root-193 | 49/p0 | corrected | penalty；主体=民用爆炸物品储存单位或者个人；动作=实施第49条列举情形之一且情节严重；stage=execution；条件5项；修正继承 |
| 62 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a49-p1-一-194 | 49/p1/一 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 63 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a49-p2-二-195 | 49/p2/二 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 64 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a49-p3-三-196 | 49/p3/三 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 65 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a49-p4-四-197 | 49/p4/四 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 66 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a50-p0-root-198 | 50/p0 | corrected | penalty；主体=民用爆炸物品从业单位；动作=实施第50条列举情形之一；stage=execution；条件3项 |
| 67 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a50-p0-root-199 | 50/p0 | corrected | penalty；主体=民用爆炸物品从业单位；动作=实施第50条列举情形之一且情节严重；stage=execution；条件4项；修正继承 |
| 68 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a50-p0-root-200 | 50/p0 | corrected | penalty；主体=民用爆炸物品从业单位；动作=实施第50条列举情形之一且有违反治安管理行为；stage=execution；条件4项；修正继承 |
| 69 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a50-p1-一-201 | 50/p1/一 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 70 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a50-p2-二-202 | 50/p2/二 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 71 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a50-p3-三-203 | 50/p3/三 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 72 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a51-p0-root-204 | 51/p0 | corrected | liability；主体=单位或者个人；动作=携带民用爆炸物品搭乘公共交通工具或者进入公共场所，邮寄或者在托运的货物、行李、包裹、邮件中夹带民用爆炸物品；stage=general；条件3项 |
| 73 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a51-p0-root-205 | 51/p0 | corrected | penalty；主体=单位或者个人；动作=携带民用爆炸物品搭乘公共交通工具或者进入公共场所，邮寄或者在托运的货物、行李、包裹、邮件中夹带民用爆炸物品；stage=execution；条件3项 |
| 74 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a52-p0-root-206 | 52/p0 | corrected | liability；主体=民用爆炸物品从业单位的主要负责人；动作=未履行本条例规定的安全管理责任，导致发生重大伤亡事故或者造成其他严重后果；stage=general；条件3项 |
| 75 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a52-p0-root-207 | 52/p0 | corrected | penalty；主体=主要负责人、个人经营的投资人；动作=未履行本条例规定的安全管理责任，导致发生重大伤亡事故或者造成其他严重后果；stage=execution；条件3项 |
| 76 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a53-p0-root-208 | 53/p0 | corrected | liability；主体=民用爆炸物品行业主管部门、公安机关、工商行政管理部门的工作人员；动作=在民用爆炸物品安全监督管理工作中滥用职权、玩忽职守或者徇私舞弊；stage=general；条件2项 |
| 77 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a53-p0-root-209 | 53/p0 | corrected | penalty；主体=民用爆炸物品行业主管部门、公安机关、工商行政管理部门的工作人员；动作=在民用爆炸物品安全监督管理工作中滥用职权、玩忽职守或者徇私舞弊；stage=general；条件2项 |
| 78 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a54-p0-root-210 | 54/p0 | corrected | power；主体=国务院民用爆炸物品行业主管部门；动作=规定《民用爆炸物品生产许可证》《民用爆炸物品销售许可证》的式样；stage=general；条件0项 |
| 79 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a54-p0-root-211 | 54/p0 | corrected | power；主体=国务院公安部门；动作=规定《民用爆炸物品购买许可证》《民用爆炸物品运输许可证》《爆破作业单位许可证》《爆破作业人员许可证》的式样；stage=general；条件0项 |
| 80 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a55-p0-root-212 | 55/p0 | corrected | other；主体=未标明；动作=本条例自2006年9月1日起施行；stage=general；条件0项 |
| 81 | external-audit-ff8080816f3cbb3c016f4136f7ed1d4f-a55-p0-root-213 | 55/p0 | corrected | other；主体=未标明；动作=《中华人民共和国民用爆炸物品管理条例》同时废止；stage=general；条件1项；修正继承 |
| 82 | external-audit-ff8080816f3cbb3c016f414169611f09-a1-p0-root-1 | 1/p0 | corrected | purpose；主体=国务院；动作=根据《中华人民共和国公民出境入境管理法》第十七条的规定制定本办法；stage=legislation；条件1项 |
| 83 | external-audit-ff8080816f3cbb3c016f414169611f09-a2-p0-root-2 | 2/p0 | corrected | applicability；主体=内地公民、港澳同胞；动作=适用于内地公民因私事往来香港地区或者澳门地区以及港澳同胞来往内地；stage=general；条件0项 |
| 84 | external-audit-ff8080816f3cbb3c016f414169611f09-a3-p0-root-3 | 3/p0 | corrected | duty；主体=内地公民；动作=凭我国公安机关签发的前往港澳通行证或者往来港澳通行证从指定的口岸通行；stage=general；条件1项 |
| 85 | external-audit-ff8080816f3cbb3c016f414169611f09-a3-p0-root-4 | 3/p0 | corrected | permission；主体=内地公民；动作=从其他对外开放的口岸通行；stage=general；条件1项；修正继承 |
| 86 | external-audit-ff8080816f3cbb3c016f414169611f09-a3-p1-root-5 | 3/p1 | corrected | definition；主体=未标明；动作=指定的口岸：往香港是深圳，往澳门是拱北；stage=general；条件0项；修正继承 |
| 87 | external-audit-ff8080816f3cbb3c016f414169611f09-a4-p0-root-6 | 4/p0 | corrected | duty；主体=港澳同胞；动作=凭我国公安机关签发的港澳同胞回乡证或者入出境通行证，从中国对外开放的口岸通行；stage=general；条件1项 |
| 88 | external-audit-ff8080816f3cbb3c016f414169611f09-a5-p0-root-7 | 5/p0 | corrected | procedure；主体=内地公民；动作=前往香港、澳门定居实行定额审批；stage=general；条件1项 |
| 89 | external-audit-ff8080816f3cbb3c016f414169611f09-a6-p0-root-8 | 6/p0 | confirmed_correct | 字段与原文、库存一致，确认 |
| 90 | external-audit-ff8080816f3cbb3c016f414169611f09-a7-p0-root-9 | 7/p0 | corrected | permission；主体=内地公民；动作=申请前往香港、澳门定居；stage=general；条件5项 |
| 91 | external-audit-ff8080816f3cbb3c016f414169611f09-a7-p1-一-10 | 7/p1/一 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 92 | external-audit-ff8080816f3cbb3c016f414169611f09-a7-p2-二-11 | 7/p2/二 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 93 | external-audit-ff8080816f3cbb3c016f414169611f09-a7-p3-三-12 | 7/p3/三 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 94 | external-audit-ff8080816f3cbb3c016f414169611f09-a7-p4-四-13 | 7/p4/四 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 95 | external-audit-ff8080816f3cbb3c016f414169611f09-a7-p5-五-14 | 7/p5/五 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 96 | external-audit-ff8080816f3cbb3c016f414169611f09-a8-p0-root-15 | 8/p0 | corrected | permission；主体=内地公民；动作=申请短期前往香港、澳门；stage=general；条件5项 |
| 97 | external-audit-ff8080816f3cbb3c016f414169611f09-a8-p1-一-16 | 8/p1/一 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 98 | external-audit-ff8080816f3cbb3c016f414169611f09-a8-p2-二-17 | 8/p2/二 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 99 | external-audit-ff8080816f3cbb3c016f414169611f09-a8-p3-三-18 | 8/p3/三 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
| 100 | external-audit-ff8080816f3cbb3c016f414169611f09-a8-p4-四-19 | 8/p4/四 | rejected | 拒绝独立碎片；触发/资格条件合并入父规则 |
