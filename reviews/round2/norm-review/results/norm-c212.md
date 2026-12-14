# 《放射性同位素与射线装置安全和防护条例》规范实例复核：norm-c212

## 一、范围、依据与口径

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c212.jsonl` 全部 **100** 个实例，覆盖本条例第6—37条，尾号13—112。
- 原文核对：逐条比对 `data/normalized/external-audit-ff8080816f3cbb3c016f412c3e031b23.json` 对应条文；100/100原引文均为对应条文连续原文。
- inventory核对：逐条读取 `data/semantic/inventory_v2.json` 对应100条norm；100/100的template、applicability、span与compact切片一致。该文档 `skipped_fragments=[]`。
- 交叉资料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两项major分别针对劳动合同法赔偿责任和立法法第111条备案审查，本片无直接重叠；但本片重复出现对象/法源冒充主体、连接词残片、条件污染、模态误判和自继承，按“主体＋触发条件＋动作/法律效果＋阶段＋例外”逐条重建。
- 碎片情况：本片100条均为 `region=main`、`table={}`，不涉及附件三、税率表、事故等级表或表格碎片恢复。第7、10、12、17、19条情形/内容清单按正文清单处理，不适用skipped-fragment恢复规则。
- 官方法源：[国家法律法规数据库《放射性同位素与射线装置安全和防护条例》](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f412c3e031b23)。链接取自normalized来源元数据；本轮以仓内官方来源快照为准，未另行联网改写原文。
- 判定口径：纯条件/内容清单成员拒绝独立成例并并入主干；含独立子义务的清单项保留并细化；同句多主体/多模态且schema只能给一条corrected_template时，本行保留主要规则，其余放入consequence或列入工程缺口；独立但书义务保留为exception优先规则。
- 只写本报告及 `norm-c212.jsonl`，未修改inventory、黄金集、源码、normalized原文或Lean文件。

## 二、总体统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 4 | 4% |
| corrected | 81 | 81% |
| rejected | 15 | 15% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 92 |
| medium | 8 |
| low | 0 |

- 原引文100/100准确；13条因清单合并或同句拆分而扩展/收窄 `corrected_quote`，其余为null。
- 4条confirmed：第15条首句、第33条、第36条首句、第37条首句。
- 15条rejected均为纯清单成员，已并入对应主干，不是无法识别或疑义。
- 无 `needs_legal_review`；8条medium表示隐含主体或复合规则拆分口径需首席确认，不是实体法疑义。

### corrected行纠正后模态分布

| modality | 数量 |
|---|---:|
| duty | 65 |
| definition | 2 |
| prohibition | 6 |
| procedure | 5 |
| effect | 3 |

### corrected行纠正后阶段分布

| stage | 数量 |
|---|---:|
| pre_decision | 16 |
| service | 16 |
| general | 40 |
| decision | 5 |
| review | 1 |
| investigation | 1 |
| execution | 2 |

## 三、拆分、合并与拒绝

| 类型 | 实例 | 处理 |
|---|---|---|
| 条件清单合并 | 第7条 `root-15` 及 `root-16—20` | root-15扩展完整五项条件；五个清单成员拒绝独立other实例。 |
| 内容定义清单合并 | 第10条 `root-25` 及 `root-26—29` | root-25扩展许可证四项主要内容；四个清单成员拒绝独立实例。 |
| 触发情形清单合并 | 第12条 `root-31` 及 `root-32—33` | root-31扩展两种重新申领情形；两个清单成员拒绝独立实例。 |
| 进口要求清单合并 | 第17条 `root-44` 及 `root-45` | root-44扩展四项要求；第（一）项纯条件拒绝，含子义务的第（二）（三）（四）项保留并细化。 |
| 转让要求清单合并 | 第19条 `root-57` 及 `root-58—60` | root-57扩展三项要求；三个清单成员拒绝独立实例。 |
| 同句拆分 | 第17条 `root-47/48/49` | 基础标号说明义务、Ⅰ-Ⅲ类刻制义务、Ⅳ-Ⅴ类记录义务分别保留，48/49收窄quote。 |
| 同句拆分 | 第22条 `root-67/68/69` | 基础标号说明义务、Ⅰ-Ⅲ类刻制义务、Ⅳ-Ⅴ类记录义务分别保留，68/69收窄quote。 |
| 同句拆分 | 第26条 `root-75/76` | 出口单位提供证明义务与生态环境主管部门办理出口手续程序分别保留，均收窄quote。 |
| 同句拆分 | 第34条 `root-99/100` | 场所放射性标志义务与入口处安全设施义务分别保留，均收窄quote。 |
| 同句拆分 | 第35条 `root-105/106` | root-105保留单独存放并指定专人，root-106仅保留禁止混合存放，删除误并入的指定专人动作。 |
| 复合规则保留主干 | 第14条 `root-38`、第24条 `root-73`、第27条 `root-78` | 本行分别保留申请、备案、安全防护主义务；后续机关程序/编码/责任放入consequence，另列工程缺口。 |

## 四、主要工程修复清单

| 字段/问题 | 典型实例与修复 |
|---|---|
| actor_role | 将泛称“国务院/部门/国家/政府”改为国务院生态环境主管部门、生态环境主管部门、海关、省级生态环境主管部门等；将“国家/机构/人员”等对象或法源清除；补全持证单位、进口单位、出口单位、生产单位、使用单位、变更后单位等真实主体。 |
| modality | 第16条目录制定和目录外进口手续由prohibition改duty/procedure；第10、13条由other改definition；第31条效果条款由other改effect/duty/prohibition；第26条出口手续由permission改procedure；第34条“应当一并设置”由other改duty。 |
| action_key | 去除条号、项号；补全“提供进口方可以合法持有放射性同位素的证明材料”“按照国家有关规定设置明显的放射性标志”等残片；删除跨分句吞入的“其入口处”“Ⅳ类、Ⅴ类放射源的标号”“并指定专人负责保管”等。 |
| stage | 许可申请/征求意见改pre_decision；审查、批准、签发许可证改decision；通报、备案、通知改service；个人剂量监测、登记检查、年度评估等经常性义务由investigation改general；遗留废物处理改execution。 |
| conditions | 删除无效“下列”、主体残留和动作自复述；修复第6、18、22、28、35条跨款/跨句污染；第22条禁止对象用“或者”保留未列入台账同位素与未编码放射源两类，避免误设为并列必备。 |
| exceptions/priority | 第31条root-90约定优先规则与root-91不得免除处理义务但书分别建为exception优先效果/禁止，保留其对默认责任分配和约定优先的双重限制。 |
| time_scope | 补全20/15/10个工作日、变更登记20日、延续届满30日前、转让完成20日、施行之日起6个月；定期、每年、立即、事先、及时等非数字期间也纳入。 |
| inherited_from | 删除root-47、root-75、root-87、root-105等自继承；取消清单项继承上一项；补全第17、18、20、22、26、28、30、31、32、34条真正的主干/基础义务依赖。 |
| quote | 13条扩展/收窄引文；全部通过对应normalized条文连续子串校验。 |
| table | 100条原table均为{}且region=main，本片无表格metadata错误。 |

### 抽取缺口（不改变本片100行覆盖）

1. 第14条“由原发证机关核查合格后，予以变更或者注销许可证”宜另建原发证机关审查处置实例；root-38已在consequence保留。
2. 第24条“省、自治区、直辖市人民政府生态环境主管部门应当对放射源进行统一编码”宜另建编码义务；root-73已在consequence保留。
3. 第27条“依法对其造成的放射性危害承担责任”宜另建liability实例，触发条件为造成放射性危害；root-78已在consequence保留。
4. 第37条第二款“不合格的产品不得出厂和销售”不在本片100条中，应新增独立prohibition实例。
5. 第16条第二款进口单位须先取得国务院生态环境主管部门审查批准的前置义务，可与root-42的签发许可证程序进一步分建。
6. 第17条第二项处理方案义务与Ⅰ-Ⅲ类放射源回收承诺子义务可由root-46再拆为两条，以避免复合动作共享同一模态身份。

## 五、与两份历史缺陷报告的交叉核对

- **major-defects**：本片无劳动合同法赔偿责任或立法法第111条直接实例；但第16、18、20、22、26、28、35条再次出现同类问题，包括对象/法源作主体、条件清单误作独立动作、连接词残片、条件污染、模态误判与自继承。本稿按“主体—触发—动作/效果—阶段—例外”逐条重建。
- **skipped-fragments**：该报告统计的1,009个碎片不包含本片；本片全部为正文、table为空，无需恢复附件或表格规范。第7、10、12、17、19条为正文条件/内容清单合并，不是skipped fragment。

## 六、需仲裁/首席确认清单

无实体法疑义，故无 `needs_legal_review`。以下8条为schema建模口径，建议首席复核：

| 行 | norm_id | 问题 | 本稿建议 |
|---:|---|---|---|
| 31 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a16-p1-root-43` | 目录外进口手续条文未明示行为主体 | procedure / 进口单位 / service |
| 43 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a18-p2-root-55` | 包装检疫转适用条款未明示行为主体 | procedure / 未标明 / service |
| 61 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a24-p0-root-73` | 同句持有单位备案与主管部门编码双义务 | duty / 放射性同位素持有单位 / service |
| 66 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a27-p0-root-78` | 同句安全防护职责与危害责任 | duty / 生产、销售、使用放射性同位素和射线装置的单位 / general |
| 70 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a28-p1-root-82` | 关键岗位任职义务的用工主体未明示 | duty / 未标明 / general |
| 78 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a31-p0-root-90` | 约定优先规则的效果/exception建模 | effect / 变更前当事人 / general |
| 79 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a31-p0-root-91` | 但书禁止的exception优先级建模 | prohibition / 当事人 / general |
| 84 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a32-p0-root-96` | 无法交回时替代处置的duty模态 | duty / 使用放射源的单位 / general |

## 七、逐条裁决索引

| 行 | norm_id | 条 | verdict | confidence | 纠正后模态/主体/动作/阶段 | 证据与理由 |
|---:|---|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a6-p2-root-13` | 6 | corrected | high | duty / 国务院生态环境主管部门 / 将申请材料印送其行业主管部门征求意见 / pre_decision | 第6条第3款义务主体应为国务院生态环境主管部门，而非泛称国务院；颁发许可证前征求意见属决定前程序，stage=pre_decision。 核对 normalized 第6条、inventory span 158-209；原引文为连续原文，region=main、table={}。 |
| 2 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a6-p3-root-14` | 6 | corrected | high | duty / 生态环境主管部门 / 将审批颁发许可证的情况通报同级公安部门卫生主管部门 / service | 第6条第4款为生态环境主管部门的通报义务；原conditions错承第3款颁发许可证前，且部门泛称，通报阶段宜service。 核对 normalized 第6条、inventory span 210-247；原引文为连续原文，region=main、table={}。 |
| 3 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a7-p0-root-15` | 7 | corrected | high | duty / 生产、销售、使用放射性同位素和射线装置的单位 / 具备下列条件 / general | 第7条主干为许可条件具备义务，主体明确；扩展quote纳入五项条件，删除无效conditions=[下列]，五项作为完整positive conditions。 核对 normalized 第7条、inventory span 0-43；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 0-271）。 |
| 4 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a7-p1-一-16` | 7 | rejected | high | 拒绝独立实例 | 第7条第（一）项仅为许可条件清单成员，无独立动作；已并入root-15的完整许可条件规则，拒绝独立other实例。 核对 normalized 第7条、inventory span 44-96；原引文为连续原文，region=main、table={}。 |
| 5 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a7-p2-二-17` | 7 | rejected | high | 拒绝独立实例 | 第7条第（二）项仅为许可条件清单成员，“国家”是标准来源不是主体；已并入root-15，拒绝独立实例。 核对 normalized 第7条、inventory span 97-135；原引文为连续原文，region=main、table={}。 |
| 6 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a7-p3-三-18` | 7 | rejected | high | 拒绝独立实例 | 第7条第（三）项仅为许可条件清单成员，“机构”是条件内容不是主体；已并入root-15，拒绝独立实例。 核对 normalized 第7条、inventory span 136-185；原引文为连续原文，region=main、table={}。 |
| 7 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a7-p4-四-19` | 7 | rejected | high | 拒绝独立实例 | 第7条第（四）项仅为许可条件清单成员；已并入root-15，拒绝独立实例。 核对 normalized 第7条、inventory span 186-214；原引文为连续原文，region=main、table={}。 |
| 8 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a7-p5-五-20` | 7 | rejected | high | 拒绝独立实例 | 第7条第（五）项仅为许可条件清单成员；已并入root-15，拒绝独立实例。 核对 normalized 第7条、inventory span 215-271；原引文为连续原文，region=main、table={}。 |
| 9 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a8-p0-root-21` | 8 | corrected | high | duty / 生产、销售、使用放射性同位素和射线装置的单位 / 事先向有审批权的生态环境主管部门提出许可申请并提交符合本条例第七条规定条件的证明材料 / pre_decision | 第8条第一款申请主体明确；事先为时间要求，许可申请阶段pre_decision；conditions不应复述主体。 核对 normalized 第8条、inventory span 0-73；原引文为连续原文，region=main、table={}。 |
| 10 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a8-p1-root-22` | 8 | corrected | high | duty / 使用放射性同位素和射线装置进行放射诊疗的医疗卫生机构 / 获得放射源诊疗技术和医用辐射机构许可 / pre_decision | 第8条第二款主体为进行放射诊疗的医疗卫生机构；删除条件尾词“还”，阶段pre_decision。 核对 normalized 第8条、inventory span 74-123；原引文为连续原文，region=main、table={}。 |
| 11 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a9-p0-root-23` | 9 | corrected | high | duty / 生态环境主管部门 / 完成审查符合条件的颁发许可证并予以公告 / decision | 第9条首句为生态环境主管部门审查并在符合条件时颁证公告；20个工作日应入time_scope，stage=decision。 核对 normalized 第9条、inventory span 0-52；原引文为连续原文，region=main、table={}。 |
| 12 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a9-p0-root-24` | 9 | corrected | high | duty / 生态环境主管部门 / 书面通知申请单位并说明理由 / service | 第9条后句不符合条件时书面通知并说明理由是duty而非other；条件仅“不符合条件”，通知阶段service，并继承审查期限语境。 核对 normalized 第9条、inventory span 52-73；原引文为连续原文，region=main、table={}。 |
| 13 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a10-p0-root-25` | 10 | corrected | high | definition / 未标明 / 许可证包括下列主要内容 / general | 第10条为许可证内容定义；action去条号，conditions“下列”无效；扩展quote纳入四项内容。 核对 normalized 第10条、inventory span 0-16；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 0-74）。 |
| 14 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a10-p1-一-26` | 10 | rejected | high | 拒绝独立实例 | 第10条第（一）项仅为许可证内容定义清单成员；已并入root-25，拒绝独立other实例。 核对 normalized 第10条、inventory span 17-35；原引文为连续原文，region=main、table={}。 |
| 15 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a10-p2-二-27` | 10 | rejected | high | 拒绝独立实例 | 第10条第（二）项仅为许可证内容定义清单成员；已并入root-25，不应继承上一项，拒绝独立实例。 核对 normalized 第10条、inventory span 36-51；原引文为连续原文，region=main、table={}。 |
| 16 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a10-p3-三-28` | 10 | rejected | high | 拒绝独立实例 | 第10条第（三）项仅为许可证内容定义清单成员；已并入root-25，拒绝独立实例。 核对 normalized 第10条、inventory span 52-60；原引文为连续原文，region=main、table={}。 |
| 17 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a10-p4-四-29` | 10 | rejected | high | 拒绝独立实例 | 第10条第（四）项仅为许可证内容定义清单成员；已并入root-25，拒绝独立实例。 核对 normalized 第10条、inventory span 61-74；原引文为连续原文，region=main、table={}。 |
| 18 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a11-p0-root-30` | 11 | corrected | high | duty / 持证单位 / 向原发证机关申请办理许可证变更手续 / service | 第11条主体持证单位；变更登记之日起20日完整入time_scope，办理变更手续阶段service。 核对 normalized 第11条、inventory span 0-59；原引文为连续原文，region=main、table={}。 |
| 19 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a12-p0-root-31` | 12 | corrected | high | duty / 持证单位 / 按照原申请程序重新申请领取许可证 / pre_decision | 第12条主干为持证单位重新申领义务；扩展quote纳入两种触发情形，conditions落地两项。 核对 normalized 第12条、inventory span 0-38；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 0-87）。 |
| 20 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a12-p1-一-32` | 12 | rejected | high | 拒绝独立实例 | 第12条第（一）项仅为重新申领许可证的触发情形；已并入root-31，拒绝独立other实例。 核对 normalized 第12条、inventory span 39-58；原引文为连续原文，region=main、table={}。 |
| 21 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a12-p2-二-33` | 12 | rejected | high | 拒绝独立实例 | 第12条第（二）项仅为重新申领许可证的触发情形；已并入root-31，拒绝独立other实例。 核对 normalized 第12条、inventory span 59-87；原引文为连续原文，region=main、table={}。 |
| 22 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a13-p0-root-34` | 13 | corrected | high | definition / 未标明 / 许可证有效期为5年 / general | 第13条首句是许可证有效期定义，不是other；去条号，5年入time_scope。 核对 normalized 第13条、inventory span 0-15；原引文为连续原文，region=main、table={}。 |
| 23 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a13-p0-root-35` | 13 | corrected | high | duty / 持证单位 / 向原发证机关提出延续申请 / pre_decision | 第13条延续申请主体持证单位；条件为有效期届满且需要延续；30日前完整入time_scope，阶段pre_decision。 核对 normalized 第13条、inventory span 15-60；原引文为连续原文，region=main、table={}。 |
| 24 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a13-p0-root-36` | 13 | corrected | high | duty / 原发证机关 / 完成审查符合条件的予以延续 / decision | 第13条审查延续主体原发证机关；action保留审查与符合条件予以延续，time_scope为受理之日起至届满前，stage=decision。 核对 normalized 第13条、inventory span 60-104；原引文为连续原文，region=main、table={}。 |
| 25 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a13-p0-root-37` | 13 | corrected | high | duty / 原发证机关 / 书面通知申请单位并说明理由 / service | 第13条不予延续通知为duty；主体原发证机关，条件不符合条件，stage=service，继承root-36。 核对 normalized 第13条、inventory span 104-125；原引文为连续原文，region=main、table={}。 |
| 26 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a14-p0-root-38` | 14 | corrected | high | duty / 持证单位 / 向原发证机关提出部分变更或者注销许可证申请 / service | 第14条本行保留持证单位申请义务；原发证机关核查后变更/注销属后续程序结果，放入consequence并需另拆，避免主体混杂。 核对 normalized 第14条、inventory span 0-90；原引文为连续原文，region=main、table={}。 |
| 27 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a15-p0-root-39` | 15 | confirmed_correct | high | 维持原实例 | 第15条首句为一般禁止规范；prohibition、未标明主体、完整禁止动作、general阶段、空条件/例外/期间/继承及准确引文均成立。 核对 normalized 第15条、inventory span 0-52；原引文为连续原文，region=main、table={}。 |
| 28 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a15-p1-root-40` | 15 | corrected | high | prohibition / 未标明 / 伪造变造转让许可证 / general | 第15条第二款为独立禁止，不依赖第一款无证经营禁止；删除无必要继承，其余字段正确。 核对 normalized 第15条、inventory span 53-67；原引文为连续原文，region=main、table={}。 |
| 29 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a16-p0-root-41` | 16 | corrected | high | duty / 国务院对外贸易主管部门 / 会同国务院生态环境主管部门海关总署和生产放射性同位素的单位的行业主管部门制定并公布限制进出口放射性同位素目录和禁止进出口放射性同位素目录 / general | 第16条第一款是制定并公布目录的职责，不是禁止；主体为国务院对外贸易主管部门（会同其他机关），action补全两类目录。 核对 normalized 第16条、inventory span 0-86；原引文为连续原文，region=main、table={}。 |
| 30 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a16-p1-root-42` | 16 | corrected | high | procedure / 国务院对外贸易主管部门 / 依据国家对外贸易的有关规定签发进口许可证 / decision | 第16条第二款签发进口许可证主体为国务院对外贸易主管部门；前置审查批准是条件，stage=decision，继承目录规则。 核对 normalized 第16条、inventory span 87-159；原引文为连续原文，region=main、table={}。 |
| 31 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a16-p1-root-43` | 16 | corrected | medium | procedure / 进口单位 / 依据国家对外贸易的有关规定办理进口手续 / service | 第16条第三款是目录外进口手续程序，不是禁止；主体按进口语境为进口单位，条件补全目录外范围，stage=service。 核对 normalized 第16条、inventory span 159-206；原引文为连续原文，region=main、table={}。 |
| 32 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a17-p0-root-44` | 17 | corrected | high | duty / 申请进口列入限制进出口目录的放射性同位素的单位 / 符合下列要求 / pre_decision | 第17条主干为申请进口限制目录放射性同位素应符合要求；扩展quote纳入四项要求，主体明确，阶段pre_decision。 核对 normalized 第17条、inventory span 0-35；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 0-268）。 |
| 33 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a17-p1-一-45` | 17 | rejected | high | 拒绝独立实例 | 第17条第（一）项仅为进口许可要求清单成员；已并入root-44的完整要求规则，拒绝独立other实例。 核对 normalized 第17条、inventory span 36-60；原引文为连续原文，region=main、table={}。 |
| 34 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a17-p2-二-46` | 17 | corrected | high | duty / 进口单位 / 具有进口放射性同位素使用期满后的处理方案进口Ⅰ类Ⅱ类Ⅲ类放射源的还应当具有原出口方负责回收的承诺文件 / pre_decision | 第17条第二项含处理方案义务和Ⅰ-Ⅲ类源回收承诺子义务；原action只取后半，补全为完整复合义务，主体进口单位。 核对 normalized 第17条、inventory span 61-125；原引文为连续原文，region=main、table={}。 |
| 35 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a17-p3-三-47` | 17 | corrected | high | duty / 进口单位 / 使进口的放射源具有明确标号和必要说明文件 / pre_decision | 第17条第三项基础义务是进口放射源有明确标号和说明文件；删除自继承及前项继承，仅继承主干。 核对 normalized 第17条、inventory span 126-210；原引文为连续原文，region=main、table={}。 |
| 36 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a17-p3-三-48` | 17 | corrected | high | duty / 进口单位 / 将Ⅰ类Ⅱ类Ⅲ类放射源的标号刻制在放射源本体或者密封包壳体上 / pre_decision | 第17条第三项Ⅰ-Ⅲ类源标号刻制义务；收窄quote，条件限定Ⅰ-Ⅲ类，动作补完整，继承基础标号义务。 核对 normalized 第17条、inventory span 126-210；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 150-185）。 |
| 37 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a17-p3-三-49` | 17 | corrected | high | duty / 进口单位 / 将Ⅳ类Ⅴ类放射源的标号记录在相应说明文件中 / pre_decision | 第17条第三项Ⅳ-Ⅴ类源标号记录义务；收窄quote，条件限定Ⅳ-Ⅴ类，动作补完整，继承基础标号义务。 核对 normalized 第17条、inventory span 126-210；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 186-209）。 |
| 38 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a17-p4-四-50` | 17 | corrected | high | duty / 进口单位 / 具有与使用单位签订的书面协议以及使用单位取得的许可证复印件 / pre_decision | 第17条第四项为转售情形下的额外材料义务；条件补全销售给其他单位使用，继承主干而非上一项。 核对 normalized 第17条、inventory span 211-268；原引文为连续原文，region=main、table={}。 |
| 39 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a18-p0-root-51` | 18 | corrected | high | duty / 进口列入限制进出口目录的放射性同位素的单位 / 向国务院生态环境主管部门提出进口申请并提交符合本条例第十七条规定要求的证明材料 / pre_decision | 第18条第一款主体为进口单位；提交第十七条证明材料，阶段pre_decision，并显式继承第十七条要求主干。 核对 normalized 第18条、inventory span 0-70；原引文为连续原文，region=main、table={}。 |
| 40 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a18-p1-root-52` | 18 | corrected | high | duty / 国务院生态环境主管部门 / 完成审查符合条件的予以批准 / decision | 第18条第二款审查批准主体国务院生态环境主管部门；10个工作日入time_scope，stage=decision，继承进口申请。 核对 normalized 第18条、inventory span 71-115；原引文为连续原文，region=main、table={}。 |
| 41 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a18-p1-root-53` | 18 | corrected | high | duty / 国务院生态环境主管部门 / 书面通知申请单位并说明理由 / service | 第18条第二款拒绝通知为duty而非other；条件仅不符合条件，stage=service，继承审查批准。 核对 normalized 第18条、inventory span 115-136；原引文为连续原文，region=main、table={}。 |
| 42 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a18-p2-root-54` | 18 | corrected | high | procedure / 海关 / 验凭放射性同位素进口许可证办理有关进口手续 / service | 第18条第三款海关验凭许可证办理进口手续为procedure；原conditions错承拒绝通知，stage=service。 核对 normalized 第18条、inventory span 137-161；原引文为连续原文，region=main、table={}。 |
| 43 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a18-p2-root-55` | 18 | corrected | medium | procedure / 未标明 / 依照国家有关检疫法律法规的规定执行 / service | 第18条第三款包装检疫是转适用程序，国家不是行为主体；法未明示主体，保留未标明，条件限定依法需检疫。 核对 normalized 第18条、inventory span 161-203；原引文为连续原文，region=main、table={}。 |
| 44 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a18-p3-root-56` | 18 | corrected | high | duty / 国务院生态环境主管部门 / 同时确定与其标号相对应的放射源编码 / service | 第18条第四款主体国务院生态环境主管部门；对进口放射源确定编码是duty，条件仅进口放射源，stage=service。 核对 normalized 第18条、inventory span 204-244；原引文为连续原文，region=main、table={}。 |
| 45 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a19-p0-root-57` | 19 | corrected | high | duty / 申请转让放射性同位素的单位 / 符合下列要求 / pre_decision | 第19条主干为转让申请要求；扩展quote纳入三项要求，主体为申请转让单位，阶段pre_decision。 核对 normalized 第19条、inventory span 0-25；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 0-97）。 |
| 46 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a19-p1-一-58` | 19 | rejected | high | 拒绝独立实例 | 第19条第（一）项仅为转让许可要求清单成员；已并入root-57，拒绝独立other实例。 核对 normalized 第19条、inventory span 26-51；原引文为连续原文，region=main、table={}。 |
| 47 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a19-p2-二-59` | 19 | rejected | high | 拒绝独立实例 | 第19条第（二）项仅为转让许可要求清单成员；已并入root-57，不应继承上一项，拒绝独立实例。 核对 normalized 第19条、inventory span 52-78；原引文为连续原文，region=main、table={}。 |
| 48 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a19-p3-三-60` | 19 | rejected | high | 拒绝独立实例 | 第19条第（三）项仅为转让许可要求清单成员；已并入root-57，拒绝独立实例。 核对 normalized 第19条、inventory span 79-97；原引文为连续原文，region=main、table={}。 |
| 49 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a20-p0-root-61` | 20 | corrected | high | duty / 转入单位 / 向其所在地省自治区直辖市人民政府生态环境主管部门提出申请并提交符合本条例第十九条规定要求的证明材料 / pre_decision | 第20条第一款提出转让申请主体是转入单位，不是省级政府；modality=duty，阶段pre_decision，继承第十九条要求。 核对 normalized 第20条、inventory span 0-72；原引文为连续原文，region=main、table={}。 |
| 50 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a20-p1-root-62` | 20 | corrected | high | duty / 省、自治区、直辖市人民政府生态环境主管部门 / 完成审查符合条件的予以批准 / decision | 第20条第二款审查批准主体省级生态环境主管部门；15个工作日入time_scope，stage=decision，继承转让申请。 核对 normalized 第20条、inventory span 73-127；原引文为连续原文，region=main、table={}。 |
| 51 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a20-p1-root-63` | 20 | corrected | high | duty / 省、自治区、直辖市人民政府生态环境主管部门 / 书面通知申请单位并说明理由 / service | 第20条第二款拒绝通知为duty；主体省级生态环境主管部门，条件不符合条件，stage=service。 核对 normalized 第20条、inventory span 127-148；原引文为连续原文，region=main、table={}。 |
| 52 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a21-p0-root-64` | 21 | corrected | high | duty / 放射性同位素的转出、转入单位 / 分别向其所在地省自治区直辖市人民政府生态环境主管部门备案 / service | 第21条备案主体为转出、转入单位；time_scope补全转让活动完成之日起20日内，stage=service。 核对 normalized 第21条、inventory span 0-68；原引文为连续原文，region=main、table={}。 |
| 53 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a22-p0-root-65` | 22 | corrected | high | duty / 生产放射性同位素的单位 / 建立放射性同位素产品台账并按照国务院生态环境主管部门制定的编码规则对生产的放射源统一编码 / general | 第22条第一款主体生产放射性同位素单位；建立台账并统一编码为duty，阶段general。 核对 normalized 第22条、inventory span 0-67；原引文为连续原文，region=main、table={}。 |
| 54 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a22-p0-root-66` | 22 | corrected | high | duty / 生产放射性同位素的单位 / 将放射性同位素产品台账和放射源编码清单报国务院生态环境主管部门备案 / service | 第22条第二款备案主体承前为生产单位；action补台账和编码清单对象，stage=service，继承root-65。 核对 normalized 第22条、inventory span 67-102；原引文为连续原文，region=main、table={}。 |
| 55 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a22-p1-root-67` | 22 | corrected | high | duty / 生产放射性同位素的单位 / 使生产的放射源具有明确标号和必要说明文件 / general | 第22条第三款生产的放射源标号义务主体为生产单位；删除错承备案义务，改继承root-65。 核对 normalized 第22条、inventory span 103-124；原引文为连续原文，region=main、table={}。 |
| 56 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a22-p1-root-68` | 22 | corrected | high | duty / 生产放射性同位素的单位 / 将Ⅰ类Ⅱ类Ⅲ类放射源的标号刻制在放射源本体或者密封包壳体上 / general | 第22条第三款Ⅰ-Ⅲ类源标号刻制义务；收窄quote，条件限定生产Ⅰ-Ⅲ类源，继承基础标号义务。 核对 normalized 第22条、inventory span 124-184；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 124-159）。 |
| 57 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a22-p1-root-69` | 22 | corrected | high | duty / 生产放射性同位素的单位 / 将Ⅳ类Ⅴ类放射源的标号记录在相应说明文件中 / general | 第22条第三款Ⅳ-Ⅴ类源标号记录义务；收窄quote，条件限定生产Ⅳ-Ⅴ类源，继承基础标号义务。 核对 normalized 第22条、inventory span 124-184；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 160-183）。 |
| 58 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a22-p2-root-70` | 22 | corrected | high | duty / 国务院生态环境主管部门 / 建立放射性同位素备案信息管理系统与有关部门实行信息共享 / general | 第22条第四款主体国务院生态环境主管部门；建立备案系统并共享信息为职责duty，删除Ⅰ-Ⅲ类条件污染。 核对 normalized 第22条、inventory span 185-227；原引文为连续原文，region=main、table={}。 |
| 59 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a22-p3-root-71` | 22 | corrected | high | prohibition / 生产放射性同位素的单位 / 出厂和销售 / general | 第22条第五款禁止主体是生产单位，不是国务院；条件用“或者”保留两类对象，避免误写为并列必备，继承台账编码义务。 核对 normalized 第22条、inventory span 228-259；原引文为连续原文，region=main、table={}。 |
| 60 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a23-p0-root-72` | 23 | corrected | high | duty / 持有放射源的单位 / 向其所在地省自治区直辖市人民政府生态环境主管部门备案 / service | 第23条备案主体持有放射源单位；time_scope补活动完成之日起20日内，stage=service。 核对 normalized 第23条、inventory span 0-96；原引文为连续原文，region=main、table={}。 |
| 61 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a24-p0-root-73` | 24 | corrected | medium | duty / 放射性同位素持有单位 / 到其所在地省自治区直辖市人民政府生态环境主管部门办理备案手续 / service | 第24条同句含持有单位备案和主管部门编码两项义务；本行保留持有单位备案并保留6个月期间，编码结果入consequence，需另拆编码义务。 核对 normalized 第24条、inventory span 0-117；原引文为连续原文，region=main、table={}。 |
| 62 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a25-p0-root-74` | 25 | corrected | high | duty / 使用放射性同位素的单位 / 持许可证复印件向使用地省自治区直辖市人民政府生态环境主管部门备案并接受当地生态环境主管部门的监督管理 / service | 第25条跨省使用备案主体为使用单位；action完整，阶段service。 核对 normalized 第25条、inventory span 0-99；原引文为连续原文，region=main、table={}。 |
| 63 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a26-p0-root-75` | 26 | corrected | high | duty / 出口列入限制进出口目录的放射性同位素的单位 / 提供进口方可以合法持有放射性同位素的证明材料 / pre_decision | 第26条第一款前段义务主体为出口单位；原action截断为“提供进口方”，补全合法持有证明材料，删除自继承。 核对 normalized 第26条、inventory span 0-97；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 6-49）。 |
| 64 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a26-p0-root-76` | 26 | corrected | high | procedure / 国务院生态环境主管部门 / 依照有关法律和我国缔结或者参加的国际条约协定的规定办理有关手续 / review | 第26条一款后段是国务院生态环境主管部门办理出口手续的强制程序，不是permission；收窄quote并继承前段证据义务。 核对 normalized 第26条、inventory span 0-97；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 50-96）。 |
| 65 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a26-p1-root-77` | 26 | corrected | high | duty / 出口放射性同位素的单位 / 遵守国家对外贸易的有关规定 / general | 第26条第二款适用于所有出口放射性同位素，不限限制目录；主体为出口单位，删除错误继承。 核对 normalized 第26条、inventory span 98-122；原引文为连续原文，region=main、table={}。 |
| 66 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a27-p0-root-78` | 27 | corrected | medium | duty / 生产、销售、使用放射性同位素和射线装置的单位 / 对本单位的放射性同位素射线装置的安全和防护工作负责 / general | 第27条首句前半为单位安全防护职责，后半为放射性危害责任；本行保留duty，责任入consequence，避免liability动作混杂。 核对 normalized 第27条、inventory span 0-76；原引文为连续原文，region=main、table={}。 |
| 67 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a27-p1-root-79` | 27 | corrected | high | duty / 生产放射性同位素的单位的行业主管部门 / 加强对生产单位安全和防护工作的管理并定期对其执行法律法规和国家标准的情况进行监督检查 / investigation | 第27条第二款主体为行业主管部门；定期监督检查，time_scope=定期，investigation适当。 核对 normalized 第27条、inventory span 77-143；原引文为连续原文，region=main、table={}。 |
| 68 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a28-p0-root-80` | 28 | corrected | high | duty / 生产、销售、使用放射性同位素和射线装置的单位 / 对直接从事生产销售使用活动的工作人员进行安全和防护知识教育培训并进行考核 / general | 第28条首句主体为单位；培训考核义务完整，阶段general。 核对 normalized 第28条、inventory span 0-71；原引文为连续原文，region=main、table={}。 |
| 69 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a28-p0-root-81` | 28 | corrected | high | prohibition / 考核不合格的工作人员 / 上岗 / general | 第28条考核不合格不得上岗，主体为考核不合格工作人员；条件仅考核不合格，继承培训考核。 核对 normalized 第28条、inventory span 71-83；原引文为连续原文，region=main、table={}。 |
| 70 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a28-p1-root-82` | 28 | corrected | medium | duty / 未标明 / 由注册核安全工程师担任辐射安全关键岗位 / general | 第28条第二款是关键岗位任职资格义务，不是考核不合格条件；法未明示用工主体，保留未标明，action改为由注册核安全工程师担任关键岗位。 核对 normalized 第28条、inventory span 84-106；原引文为连续原文，region=main、table={}。 |
| 71 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a28-p1-root-83` | 28 | corrected | high | duty / 国务院生态环境主管部门 / 商国务院有关部门制定并公布辐射安全关键岗位名录 / general | 第28条第三款名录制定公布主体为国务院生态环境主管部门；other改duty，删除考核条件污染。 核对 normalized 第28条、inventory span 106-142；原引文为连续原文，region=main、table={}。 |
| 72 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a29-p0-root-84` | 29 | corrected | high | duty / 生产、销售、使用放射性同位素和射线装置的单位 / 严格按照国家关于个人剂量监测和健康管理的规定对直接从事生产销售使用活动的工作人员进行个人剂量监测和职业健康检查建立个人剂量档案和职业健康监护档案 / general | 第29条个人剂量监测和职业健康检查是经常性安全管理，不是调查；stage=general，主体单位明确。 核对 normalized 第29条、inventory span 0-108；原引文为连续原文，region=main、table={}。 |
| 73 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a30-p0-root-85` | 30 | corrected | high | duty / 生产、销售、使用放射性同位素和射线装置的单位 / 对本单位的放射性同位素射线装置的安全和防护状况进行年度评估 / general | 第30条年度评估义务主体单位；time_scope=每年。 核对 normalized 第30条、inventory span 0-61；原引文为连续原文，region=main、table={}。 |
| 74 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a30-p0-root-86` | 30 | corrected | high | duty / 生产、销售、使用放射性同位素和射线装置的单位 / 立即进行整改 / general | 第30条发现隐患立即整改；条件仅发现安全隐患，time_scope=立即，继承评估义务。 核对 normalized 第30条、inventory span 61-78；原引文为连续原文，region=main、table={}。 |
| 75 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a31-p0-root-87` | 31 | corrected | high | duty / 生产、销售、使用放射性同位素和射线装置的单位 / 事先对本单位的放射性同位素和放射性废物进行清理登记作出妥善处理 / general | 第31条首句终止前清理处理义务；删除自继承，time_scope=事先。 核对 normalized 第31条、inventory span 0-78；原引文为连续原文，region=main、table={}。 |
| 76 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a31-p0-root-88` | 31 | corrected | high | prohibition / 生产、销售、使用放射性同位素和射线装置的单位 / 留有安全隐患 / general | 第31条首句不得留有安全隐患为独立禁止；action仅留有安全隐患，继承清理处理义务。 核对 normalized 第31条、inventory span 0-78；原引文为连续原文，region=main、table={}。 |
| 77 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a31-p0-root-89` | 31 | corrected | high | effect / 变更后的单位 / 承担处理责任 / general | 第31条第二句是变更后单位承担处理责任的法律效果；other改effect，条件与动作分离，继承终止处理语境。 核对 normalized 第31条、inventory span 78-120；原引文为连续原文，region=main、table={}。 |
| 78 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a31-p0-root-90` | 31 | corrected | medium | effect / 变更前当事人 / 适用变更前当事人对此作出的约定 / general | 第31条第三句约定优先于默认变更责任分配，是exception优先法律效果；conditions只留另有约定，继承root-89。 核对 normalized 第31条、inventory span 120-139；原引文为连续原文，region=main、table={}。 |
| 79 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a31-p0-root-91` | 31 | corrected | medium | prohibition / 当事人 / 在约定中免除当事人的处理义务 / general | 第31条但书是当事人不得以免除处理义务的禁止规范，构成对约定优先的限制；priority=exception，继承root-90。 核对 normalized 第31条、inventory span 139-158；原引文为连续原文，region=main、table={}。 |
| 80 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a31-p1-root-92` | 31 | corrected | high | duty / 所在地省、自治区、直辖市人民政府生态环境主管部门 / 提出处理方案及时进行处理 / execution | 第31条第二款对施行前已终止单位遗留废物，省级生态环境主管部门有提出方案并及时处理义务；other改duty，stage=execution。 核对 normalized 第31条、inventory span 159-252；原引文为连续原文，region=main、table={}。 |
| 81 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a31-p1-root-93` | 31 | corrected | high | effect / 省级以上人民政府 / 承担处理所需经费 / execution | 第31条第二款末句经费由省级以上人民政府承担，是财政负担效果；other改effect，条件具体到遗留废物处理，继承root-92。 核对 normalized 第31条、inventory span 252-268；原引文为连续原文，region=main、table={}。 |
| 82 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a32-p0-root-94` | 32 | corrected | high | duty / 生产、进口放射源的单位 / 与使用放射源的单位签订废旧放射源返回协议 / general | 第32条第一款主体生产、进口放射源单位；条件限定销售Ⅰ-Ⅲ类源给其他单位使用。 核对 normalized 第32条、inventory span 0-62；原引文为连续原文，region=main、table={}。 |
| 83 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a32-p0-root-95` | 32 | corrected | high | duty / 使用放射源的单位 / 按照废旧放射源返回协议规定将废旧放射源交回生产单位或者返回原出口方 / general | 第32条第一款后句主体使用放射源单位；按返回协议交回义务，继承root-94。 核对 normalized 第32条、inventory span 62-106；原引文为连续原文，region=main、table={}。 |
| 84 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a32-p0-root-96` | 32 | corrected | medium | duty / 使用放射源的单位 / 送交有相应资质的放射性废物集中贮存单位贮存 / general | 第32条第二句是无法交回时的强制替代处置，other改duty；条件仅确实无法交回或返回，继承root-95。 核对 normalized 第32条、inventory span 106-148；原引文为连续原文，region=main、table={}。 |
| 85 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a32-p1-root-97` | 32 | corrected | high | duty / 使用放射源的单位 / 按照国务院生态环境主管部门的规定将Ⅳ类Ⅴ类废旧放射源进行包装整备后送交有相应资质的放射性废物集中贮存单位贮存 / general | 第32条第二款Ⅳ-Ⅴ类废旧源包装整备并送交义务；独立于上一款无法交回条件，删除错误继承。 核对 normalized 第32条、inventory span 149-216；原引文为连续原文，region=main、table={}。 |
| 86 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a33-p0-root-98` | 33 | confirmed_correct | high | 维持原实例 | 第33条退役义务：duty、法未明示主体而保留未标明、action=依法实施退役、general阶段、三类适用对象条件及准确引文均成立。 核对 normalized 第33条、inventory span 0-64；原引文为连续原文，region=main、table={}。 |
| 87 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a34-p0-root-99` | 34 | corrected | high | duty / 未标明 / 按照国家有关规定设置明显的放射性标志 / general | 第34条首句前段场所标志义务；原action以“其入口处”残片结尾，收窄quote并补完整动作。 核对 normalized 第34条、inventory span 0-108；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 6-52）。 |
| 88 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a34-p0-root-100` | 34 | corrected | high | duty / 未标明 / 按照国家有关安全和防护标准的要求设置安全和防护设施以及必要的防护安全联锁报警装置或者工作信号 / general | 第34条首句后段入口处安全设施义务；主体不是国家，保留未标明，收窄quote并继承场所义务。 核对 normalized 第34条、inventory span 0-108；原引文为连续原文，region=main、table={}。 corrected_quote 为同条连续子串（偏移 53-107）。 |
| 89 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a34-p0-root-101` | 34 | corrected | high | duty / 未标明 / 具有防止误操作防止工作人员和公众受到意外照射的安全措施 / general | 第34条第二句调试使用场所安全措施义务；主体不是国家，保留未标明。 核对 normalized 第34条、inventory span 108-154；原引文为连续原文，region=main、table={}。 |
| 90 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a34-p1-root-102` | 34 | corrected | high | duty / 未标明 / 设置明显的放射性标识和中文警示说明 / general | 第34条第三款首句包装容器、设备装置标识说明义务；主体不是国家，保留未标明。 核对 normalized 第34条、inventory span 155-203；原引文为连续原文，region=main、table={}。 |
| 91 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a34-p1-root-103` | 34 | corrected | high | duty / 未标明 / 一并设置放射性标识 / general | 第34条第三款第二句能够设置时应一并设置为duty而非other；主体不是国家，条件仅能够设置。 核对 normalized 第34条、inventory span 203-225；原引文为连续原文，region=main、table={}。 |
| 92 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a34-p1-root-104` | 34 | corrected | high | duty / 未标明 / 按照国家有关规定设置明显的放射性标志或者显示危险信号 / general | 第34条第三款末句运输工具标志或危险信号义务；主体不是国家，保留未标明。 核对 normalized 第34条、inventory span 225-276；原引文为连续原文，region=main、table={}。 |
| 93 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a35-p0-root-105` | 35 | corrected | high | duty / 未标明 / 单独存放并指定专人负责保管 / general | 第35条首句前半单独存放与指定专人义务；原action遗漏指定专人且自继承，补全并删除自继承。 核对 normalized 第35条、inventory span 0-49；原引文为连续原文，region=main、table={}。 |
| 94 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a35-p0-root-106` | 35 | corrected | high | prohibition / 未标明 / 与易燃易爆腐蚀性物品等一起存放 / general | 第35条首句禁止与易燃易爆腐蚀物品一起存放；原action误并入指定专人，收窄禁止动作。 核对 normalized 第35条、inventory span 0-49；原引文为连续原文，region=main、table={}。 |
| 95 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a35-p0-root-107` | 35 | corrected | high | duty / 未标明 / 进行登记检查做到账物相符 / general | 第35条第二句登记检查账物相符是经常性保管义务，不是调查；stage=general，条件保留四类时点。 核对 normalized 第35条、inventory span 49-85；原引文为连续原文，region=main、table={}。 |
| 96 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a35-p0-root-108` | 35 | corrected | high | duty / 未标明 / 采取防火防水防盗防丢失防破坏防射线泄漏的安全措施 / general | 第35条第三句贮存场所安全措施义务；原条件错承存取用还时点，改为贮存场所，stage=general。 核对 normalized 第35条、inventory span 85-128；原引文为连续原文，region=main、table={}。 |
| 97 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a35-p1-root-109` | 35 | corrected | high | duty / 未标明 / 根据其潜在危害的大小建立相应的多层防护和安全措施并对可移动的放射源定期进行盘存确保其处于指定位置具有可靠的安全保障 / general | 第35条第二款放射源多层防护和定期盘存义务；原条件错承上句，time_scope=定期，stage=general。 核对 normalized 第35条、inventory span 129-198；原引文为连续原文，region=main、table={}。 |
| 98 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a36-p0-root-110` | 36 | confirmed_correct | high | 维持原实例 | 第36条首句室外野外使用安全防护义务：duty、未标明主体、完整动作（含必要时警戒）、general阶段、条件及准确引文均成立。 核对 normalized 第36条、inventory span 0-72；原引文为连续原文，region=main、table={}。 |
| 99 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a36-p1-root-111` | 36 | corrected | high | duty / 未标明 / 经省级以上人民政府生态环境主管部门商同级有关部门批准后进行放射性同位素示踪试验 / pre_decision | 第36条第二款野外示踪试验须经批准；action补“进行示踪试验”，stage=pre_decision，删除错承室外野外一般义务。 核对 normalized 第36条、inventory span 73-123；原引文为连续原文，region=main、table={}。 |
| 100 | `external-audit-ff8080816f3cbb3c016f412c3e031b23-a37-p0-root-112` | 37 | confirmed_correct | high | 维持原实例 | 第37条首句产品符合辐射防护要求义务：duty、未标明主体、完整动作、general阶段、产品范围条件及准确引文均成立。 核对 normalized 第37条、inventory span 0-66；原引文为连续原文，region=main、table={}。 |

## 八、校验结论

- 输出JSONL共100行，norm_id与输入100/100一致、无重复、无遗漏，顺序一致。
- 所有原引文及13个非null `corrected_quote` 均通过对应normalized条文连续子串校验。
- 81条corrected均给出完整template与applicability；4条confirmed和15条rejected的修正对象均为null。
- 所有非空 `corrected_inherited_from` 目标均存在于inventory，无自引用；81个corrected_template.id均唯一。
- 判定统计：confirmed_correct=4，corrected=81，rejected=15，needs_legal_review=0；confidence=high 92、medium 8、low 0。
- 本复核是语义抽取审计，不构成对具体案件适用结论的法律意见；stage细分枚举属于工程建模选择。
