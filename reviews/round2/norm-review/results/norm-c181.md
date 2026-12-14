# norm-c181 规范实例逐条复核报告

## 一、范围、依据与核验

- 复核对象：[norm-c181.jsonl](<reviews/round2/norm-review/slices-compact/norm-c181.jsonl>) 全部 **100** 个唯一实例。第1—77条覆盖《计算机软件保护条例》第8—33条，第78—100条覆盖《现役军人和人民武装警察居民身份证申领发放办法》第1—14条。
- 原文依据：[计算机软件保护条例 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f404be4af02ad.json>)、[现役军人和人民武装警察居民身份证申领发放办法 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f4052ddb0031e.json>)。逐条读取所在条文上下文，未只按关键词判断。
- 库存依据：[inventory_v2.json](<data/semantic/inventory_v2.json>) 当前 `schema_version=3`、107个文档、26,878个规范。100/100 `norm_id` 唯一匹配；compact切片的template、applicability、span、inherited_from、table与inventory一致。
- 引文与区域：**100/100原quote**与inventory span及normalized条文连续子串逐字一致；100条均为`region=main`、`table={}`。仅第20、95行为合并被拒清单而扩展`corrected_quote`，扩展引文同样为对应条文连续子串；其余`corrected_quote=null`。
- 专家材料：已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两项major针对劳动合同法、立法法，不直接涉及本片；本片沿用其“对象/依据不得冒充主体、动作不得为条号或连接词残片、触发条件不得丢失、权限不得误作义务、责任后果不得单独充当规则身份”的口径。两部文档在inventory中均无`skipped_fragments`，无需恢复附件或表格规范。
- 官方法源链接取自normalized元数据：[计算机软件保护条例](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f404be4af02ad>)、[现役军人和人民武装警察居民身份证申领发放办法](<https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f4052ddb0031e>)。
- 版本边界：软件条例第25—27条对《著作权法》第49—51条的引用按仓内2013年文本保留，未以现行著作权法条号倒灌；第33条施行与废止日期按本条正文处理。

## 二、裁决统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 3 | 3% |
| corrected | 88 | 88% |
| rejected | 9 | 9% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：**high 93，medium 7，low 0**。3条confirmed分别为第38、39、44行；9条rejected均为重复碎片或清单条件成员；无`needs_legal_review`。

修正字段分布（仅统计88条corrected，同一实例可涉及多字段）：

| 字段 | 修正数 | 主要问题 |
|---|---:|---|
| modality | 42 | other/procedure/purpose等未精确表达权利、效果、责任、处罚或目的 |
| actor_role | 78 | 未标明、部门、政府、组织、人员等泛称或对象错绑 |
| action_key | 69 | 条号/项号污染、整句自指、宾语残片、连接词残留 |
| stage | 19 | 一般条款与办证、执行、争议解决阶段混用 |
| conditions | 85 | 整句复述、主体残留、条件截断、清单遗漏 |
| exceptions | 12 | 但书自指、真正例外丢失或范围过宽 |
| time_scope | 17 | 发生、保护、诉前、施行及废止期间遗漏 |
| inherited_from | 35 | 自引用、相邻项串联、跨句错误继承或主干遗漏 |
| consequence | 14 | 责任或罚款后果与动作混写 |
| priority | 9 | 但书/例外优先级漏标或自指 |
| quote | 2 | 仅扩展合并清单的主干引文，非原文纠错 |
| table | 0 | 100条均保持空对象 |

修正后模态分布（88条corrected）：duty=16、effect=13、other=11、liability=11、permission=10、prohibition=10、right=8、penalty=4、procedure=2、purpose=1、definition=1、power=1。

修正后阶段分布（88条corrected）：general=69、service=10、review=5、execution=4。

## 三、关键法律裁决

1. **权利与权限**：第8条翻译权、剩余权利及许可/转让报酬分别按right/permission建模；第16条合法复制品所有人的安装、备份、修改为right，备份提供禁止与销毁义务分开；第17条学习研究使用、第21条合同登记确认正确。
2. **归属与期间**：第9—15条的开发者、合作开发者、受托人、任务接受单位、继承人、权利义务承受者及国家分别补全；第14条发生时点、自然人终生及死亡后50年、合作开发最后死亡者、法人首次发表后50年及未发表例外完整保留。
3. **责任分层**：第23条六项民事侵权保留独立责任分支并直接继承root-73；第24条民事、行政、刑事三层分离，root-81补回责令停止、没收违法所得、没收销毁侵权复制品，罚款另按penalty建模；第28条合法授权/来源证明不能的责任主体补全。
4. **除外与豁免**：第9条“本条例另有规定”、第14条未发表、第16条合同另约、第23/24条另法规定分别进入真正例外；第29条有限表达、第30条善意持有人免责按effect处理，停止销毁与付费继续使用分别成duty/permission。
5. **争议解决与时间**：第31条调解、仲裁、诉讼均属review，仲裁协议条件与无协议起诉条件完整；第32条施行前侵权行为保留时间范围；第33条1991年日期是旧条例发布日期，废止起算继承2002年施行日。
6. **军人身份证办法**：第1条purpose、第2条适用范围other、第3条definition；第4—10条补全团级以上单位、属地公安机关等办证主体并细化service；第11条身份证明方式不能误作execution；第12—13条档案记载与保密义务主体补全；第14条纪律处分按liability并合并五项行为条件。

## 四、拆分、合并与拒绝

| 行 | norm_id | 处理 | 理由/合并目标 |
|---:|---|---|---|
| 11 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a10-p0-root-38` | rejected | 与root-37为同一连续引文、同一权限、同一主体和条件，仅动作切分为宾语残片“单独享有著作权”；完整规则已由root-37承载，拒绝重复实例。 合并目标：root-37 |
| 21 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a13-p1-一-48` | rejected | 第13条第（一）项仅是“有下列情形之一”的择一触发条件，无独立主体、义务或后果；已完整并入root-47的合并条件，拒绝独立升格。 合并目标：root-47 |
| 22 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a13-p2-二-49` | rejected | 第13条第（二）项仅是任职软件确权的择一触发条件；内容已并入root-47，不能作为独立规范，亦不应串联继承第（一）项。 合并目标：root-47 |
| 23 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a13-p3-三-50` | rejected | 第13条第（三）项是物质技术条件及组织责任事实，不是liability；已并入root-47择一条件，拒绝把条件成员误作责任规范。 合并目标：root-47 |
| 96 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p1-一-19` | rejected | 第（一）项是第14条处分规则的触发情形，无独立处分主体或后果；已完整并入root-18条件，拒绝独立升格。 合并目标：root-18 |
| 97 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p2-二-20` | rejected | 第（二）项是处分规则的行为清单成员；已并入root-18，且不应串联继承第（一）项。 合并目标：root-18 |
| 98 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p3-三-21` | rejected | 第（三）项是处分规则的行为清单成员；已并入root-18，不能作为独立other规范。 合并目标：root-18 |
| 99 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p4-四-22` | rejected | 第（四）项是处分规则的行为清单成员；已并入root-18，不能作为独立other规范。 合并目标：root-18 |
| 100 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p5-五-23` | rejected | 第（五）项是处分规则的行为清单成员；已并入root-18，不能作为独立other规范。 合并目标：root-18 |

- **保留的合理拆分**：第8条许可/报酬、转让/报酬；第10条单独确权/禁止扩张/收益分配；第16条备份权利/禁止提供/销毁义务/修改权利/禁止提供修改软件；第23条六项侵权；第24条民事/行政/刑事及两类罚款；第30条免责/停止销毁/付费继续使用；第31条调解/仲裁/诉讼；第8条不再换领/登记备案；第9条代申请/公安办理；第12条制度建设/档案记载。
- **合并**：第13条root-47扩展引文并合并第（一）至（三）项；第14条root-18扩展引文并合并第（一）至（五）项。两项合并主干的`corrected_quote`非空。
- **单实例内保全的复合规则**：root-47以effect承载确权、以consequence保留可选奖励；root-40共同共有与协商行使；军办法第5条填表与代申请。证据中已建议工程侧进一步原子化，未擅改100个既有norm_id之外的身份。

## 五、需工程修复清单

1. **主体词典与上下文继承**：增加软件著作权人、合作开发者、被许可人、合法复制品所有人、著作权行政管理部门、复制品经营者、团级以上单位、属地县级公安机关等复合角色；禁止把法律依据、规制对象、发布者或上级机关当作行为主体。
2. **动作清洗**：删除条号、项号、“下列”“赔偿·”“并”等残片；动作键不得复述整条，也不得只保留“行使”“视为非专”等不完整片段。
3. **模态字典**：权利配置用right，授予权限用permission，职权用power，义务用duty，禁止用prohibition，民事/刑事/纪律责任用liability，行政处罚用penalty，归属/免责/生效废止用effect，立法目的用purpose，登记项目用definition。
4. **条件与例外**：不得把整句规范复制为condition；第10条不能协商一致、第14条未发表、第16条合同另约、第23/24条另法规定、第26/27条紧急性与证据风险、第30条重大损失等必须可分别验证。
5. **期间**：提取软件开发完成、首次发表、自然人死亡后50年、保护期内、诉前、本条例施行前、2002年施行及1991旧条例废止起算；不得把旧条例发布日期当作废止日。
6. **继承**：第8条两项直接继承root-20，第16条各项直接继承root-58，第23条六项直接继承root-73，第24条五项直接继承root-80；清除自引用、相邻项串联和跨句错误继承。任何保留实例不得继承被拒碎片。
7. **清单策略**：对无独立谓语/后果的清单成员（第13条三项、第14条五项）合并入主干条件；对具有独立侵权类型或权利内容的清单（第23条六项、第24条五项、第16条三项）保留独立规则。
8. **模板键**：按JSONL中的`corrected_template.id`重建，ID已纳入模态、主体、阶段、优先级、scope、条件、例外与动作；88个修正模板ID全部唯一。
9. **版本元数据**：保留软件条例第25—27条的旧法条号引用，后续若做现行法映射应另建版本化引用关系，不得静默改写原文。

## 六、需仲裁清单

- **无`needs_legal_review`实例**：100条均可依仓内条文确定法律含义。以下为schema/工程粒度争点，不是实体法疑义。
- 第13行root-40：共同共有归属与协商一致行使是否拆为effect+duty；本稿以other保全。
- 第18行root-45：任务开发归属由项目任务书/合同规定，条文未明示行为主体，是否继续保留`未标明`。
- 第20行root-47：任职软件确权effect与可选奖励permission已分别放入action/consequence，建议另建奖励实例。
- 第72行root-99：调解主体由纠纷语境推为“软件著作权侵权纠纷当事人”，是否允许推定角色。
- 第81—83行：第4条“由单位统一组织”取duty、第5条双义务复合、第6条签发取power，需统一办证职责与职权的边界。
- 第24条五项采用prohibition而非逐项liability，依赖主干root-80承担民事责任；若下游只继承modal而忽略consequence，应改为逐项liability或显式继承后果。
- 第13/14条清单成员采用reject并合并条件，而非保留条件型norm；需与全库清单建模口径统一。

## 七、100条逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见 [norm-c181.jsonl](<reviews/round2/norm-review/results/norm-c181.jsonl>)。下表顺序与输入一致。

| # | norm_id | 文档/条/项 | verdict/置信度 | 核心裁决 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p8-八-28` | 软/8/八 | corrected/high | right／软件著作权人／将原软件从一种自然语言文字转换成另一种自然语言文字 |
| 2 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p9-九-29` | 软/8/九 | corrected/high | right／软件著作权人／享有应当由软件著作权人享有的其他权利 |
| 3 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p10-root-30` | 软/8/root | corrected/high | permission／软件著作权人／许可他人行使其软件著作权 |
| 4 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p10-root-31` | 软/8/root | corrected/high | right／软件著作权人／获得报酬 |
| 5 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p11-root-32` | 软/8/root | corrected/high | permission／软件著作权人／全部或者部分转让其软件著作权 |
| 6 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a8-p11-root-33` | 软/8/root | corrected/high | right／软件著作权人／获得报酬 |
| 7 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a9-p0-root-34` | 软/9/root | corrected/high | effect／软件开发者／软件著作权属于软件开发者 |
| 8 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a9-p1-root-35` | 软/9/root | corrected/high | other／未标明／在软件上署名的自然人、法人或者其他组织为开发者 |
| 9 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a10-p0-root-36` | 软/10/root | corrected/high | other／合作开发者／签订书面合同约定合作开发软件的著作权归属 |
| 10 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a10-p0-root-37` | 软/10/root | corrected/high | permission／合作开发者／对各自开发的部分单独享有著作权 |
| 11 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a10-p0-root-38` | 软/10/root | rejected/high | 与root-37为同一连续引文、同一权限、同一主体和条件，仅动作切分为宾语残片“单独享有著作权”；完整规则已由root-37承载，拒绝重复实例。 |
| 12 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a10-p0-root-39` | 软/10/root | corrected/high | prohibition／合作开发者／将行使著作权扩展到合作开发的软件整体的著作权 |
| 13 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a10-p0-root-40` | 软/10/root | corrected/medium | other／各合作开发者／共同享有合作开发软件的著作权，并通过协商一致行使 |
| 14 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a10-p0-root-41` | 软/10/root | corrected/high | prohibition／任何一方合作开发者／阻止他方行使除转让权以外的其他权利 |
| 15 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a10-p0-root-42` | 软/10/root | corrected/high | duty／行使权利的合作开发者／将所得收益合理分配给所有合作开发者 |
| 16 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a11-p0-root-43` | 软/11/root | corrected/high | other／委托人与受托人／签订书面合同约定委托开发软件的著作权归属 |
| 17 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a11-p0-root-44` | 软/11/root | corrected/high | effect／受托人／享有委托开发软件的著作权 |
| 18 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a12-p0-root-45` | 软/12/root | corrected/medium | other／未标明／由项目任务书或者合同规定国家下达任务开发软件的著作权归属与行使 |
| 19 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a12-p0-root-46` | 软/12/root | corrected/high | effect／接受任务的法人或者其他组织／享有国家下达任务开发软件的软件著作权 |
| 20 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a13-p0-root-47` | 软/13/root | corrected/medium | effect／法人或者其他组织／享有自然人在任职期间开发的符合第13条三项情形之一软件的著作权；扩展引文合并清单 |
| 21 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a13-p1-一-48` | 软/13/一 | rejected/high | 第13条第（一）项仅是“有下列情形之一”的择一触发条件，无独立主体、义务或后果；已完整并入root-47的合并条件，拒绝独立升格。 |
| 22 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a13-p2-二-49` | 软/13/二 | rejected/high | 第13条第（二）项仅是任职软件确权的择一触发条件；内容已并入root-47，不能作为独立规范，亦不应串联继承第（一）项。 |
| 23 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a13-p3-三-50` | 软/13/三 | rejected/high | 第13条第（三）项是物质技术条件及组织责任事实，不是liability；已并入root-47择一条件，拒绝把条件成员误作责任规范。 |
| 24 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a14-p0-root-51` | 软/14/root | corrected/high | effect／软件著作权人／软件著作权自软件开发完成之日起产生 |
| 25 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a14-p1-root-52` | 软/14/root | corrected/high | other／自然人／软件著作权保护期为自然人终生及其死亡后50年，截止于自然人死亡后第50年的12月31日 |
| 26 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a14-p1-root-53` | 软/14/root | corrected/high | other／未标明／合作开发软件的著作权保护期截止于最后死亡的自然人死亡后第50年的12月31日 |
| 27 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a14-p2-root-54` | 软/14/root | corrected/high | other／法人或者其他组织／软件著作权保护期为50年，截止于软件首次发表后第50年的12月31日 |
| 28 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a15-p0-root-55` | 软/15/root | corrected/high | permission／软件著作权的继承人／依照《中华人民共和国继承法》的有关规定，继承本条例第八条规定的除署名权以外的其他权利 |
| 29 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a15-p1-root-56` | 软/15/root | corrected/high | effect／承受其权利义务的法人或者其他组织／享有原法人或者其他组织的软件著作权 |
| 30 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a15-p1-root-57` | 软/15/root | corrected/high | effect／国家／享有法人或者其他组织变更、终止后的软件著作权 |
| 31 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a16-p0-root-58` | 软/16/root | corrected/high | right／软件的合法复制品所有人／享有合法复制品所有人的安装、备份和必要修改权利 |
| 32 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a16-p1-一-59` | 软/16/一 | corrected/high | right／软件的合法复制品所有人／根据使用的需要把该软件装入计算机等具有信息处理能力的装置内 |
| 33 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a16-p2-二-60` | 软/16/二 | corrected/high | right／软件的合法复制品所有人／制作备份复制品 |
| 34 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a16-p2-二-61` | 软/16/二 | corrected/high | prohibition／软件的合法复制品所有人／通过任何方式把备份复制品提供给他人使用 |
| 35 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a16-p2-二-62` | 软/16/二 | corrected/high | duty／软件的合法复制品所有人／销毁备份复制品 |
| 36 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a16-p3-三-63` | 软/16/三 | corrected/high | right／软件的合法复制品所有人／对软件进行必要的修改 |
| 37 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a16-p3-三-64` | 软/16/三 | corrected/high | prohibition／软件的合法复制品所有人／向任何第三方提供修改后的软件 |
| 38 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a17-p0-root-65` | 软/17/root | confirmed_correct/high | 第17条“可以不经许可、不支付报酬”为permission；学习和研究目的及安装、显示、传输、存储方式已完整入条件。条文未列名具体使用人，未标明可接受；动作、general阶段、空例外/期间/继承及quote均正确。 |
| 39 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a18-p0-root-66` | 软/18/root | confirmed_correct/high | 第18条第一款“许可他人行使软件著作权的，应当订立许可使用合同”为duty；动作与条件完整，条文未明示许可人身份，未标明可接受；无例外、期间或继承问题，quote准确。 |
| 40 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a18-p1-root-67` | 软/18/root | corrected/high | prohibition／被许可人／行使软件著作权人未明确许可的权利 |
| 41 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a19-p0-root-68` | 软/19/root | corrected/high | duty／当事人／订立书面合同 |
| 42 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a19-p1-root-69` | 软/19/root | corrected/high | effect／被许可人／被许可行使的权利视为非专有权利 |
| 43 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a20-p0-root-70` | 软/20/root | corrected/high | duty／当事人／订立书面合同 |
| 44 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a21-p0-root-71` | 软/21/root | confirmed_correct/high | 第21条“可以向……登记”为permission；专有许可合同与转让合同两项条件完整，登记机构与动作准确。条文未列名申请主体，未标明可接受；无例外、期间或继承问题，quote准确。 |
| 45 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a22-p0-root-72` | 软/22/root | corrected/high | duty／中国公民、法人或者其他组织／遵守《中华人民共和国技术进出口管理条例》的有关规定 |
| 46 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a23-p0-root-73` | 软/23/root | corrected/high | liability／侵权行为人／实施第二十三条第一款第一至第六项侵权行为之一 |
| 47 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a23-p1-一-74` | 软/23/一 | corrected/high | liability／侵权行为人／发表或者登记软件著作权人的软件 |
| 48 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a23-p2-二-75` | 软/23/二 | corrected/high | liability／侵权行为人／将他人软件作为自己的软件发表或者登记 |
| 49 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a23-p3-三-76` | 软/23/三 | corrected/high | liability／侵权行为人／将与他人合作开发的软件作为自己单独完成的软件发表或者登记 |
| 50 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a23-p4-四-77` | 软/23/四 | corrected/high | liability／侵权行为人／在他人软件上署名或者更改他人软件上的署名 |
| 51 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a23-p5-五-78` | 软/23/五 | corrected/high | liability／侵权行为人／修改或者翻译软件著作权人的软件 |
| 52 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a23-p6-六-79` | 软/23/六 | corrected/high | liability／侵权行为人／实施其他侵犯软件著作权的行为 |
| 53 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p0-root-80` | 软/24/root | corrected/high | liability／侵权行为人／实施第二十四条第一款第一至第五项侵权行为之一 |
| 54 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p0-root-81` | 软/24/root | corrected/high | penalty／著作权行政管理部门／责令停止侵权行为，没收违法所得，没收、销毁侵权复制品 |
| 55 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p0-root-82` | 软/24/root | corrected/high | penalty／著作权行政管理部门／没收主要用于制作侵权复制品的材料、工具、设备等 |
| 56 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p0-root-83` | 软/24/root | corrected/high | liability／侵权行为人／实施第二十四条第一款规定的犯罪行为 |
| 57 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p1-一-84` | 软/24/一 | corrected/high | prohibition／侵权行为人／复制或者部分复制著作权人的软件 |
| 58 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p2-二-85` | 软/24/二 | corrected/high | prohibition／侵权行为人／向公众发行、出租、通过信息网络传播著作权人的软件 |
| 59 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p3-三-86` | 软/24/三 | corrected/high | prohibition／侵权行为人／故意避开或者破坏著作权人为保护其软件著作权而采取的技术措施 |
| 60 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p4-四-87` | 软/24/四 | corrected/high | prohibition／侵权行为人／故意删除或者改变软件权利管理电子信息 |
| 61 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p5-五-88` | 软/24/五 | corrected/high | prohibition／侵权行为人／转让或者许可他人行使著作权人的软件著作权 |
| 62 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p6-root-89` | 软/24/root | corrected/high | penalty／著作权行政管理部门／并处每件100元或者货值金额1倍以上5倍以下的罚款 |
| 63 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a24-p6-root-90` | 软/24/root | corrected/high | penalty／著作权行政管理部门／并处20万元以下的罚款 |
| 64 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a25-p0-root-91` | 软/25/root | corrected/high | procedure／未标明／依照《中华人民共和国著作权法》第四十九条的规定确定侵犯软件著作权的赔偿数额 |
| 65 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a26-p0-root-92` | 软/26/root | corrected/high | permission／软件著作权人／依照《中华人民共和国著作权法》第五十条的规定，在提起诉讼前向人民法院申请采取责令停止有关行为和财产保全的措施 |
| 66 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a27-p0-root-93` | 软/27/root | corrected/high | permission／软件著作权人／依照《中华人民共和国著作权法》第五十一条的规定，在提起诉讼前向人民法院申请保全证据 |
| 67 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a28-p0-root-94` | 软/28/root | corrected/high | liability／软件复制品的出版者、制作者、发行者、出租者／不能证明出版、制作有合法授权或者发行、出租的复制品有合法来源 |
| 68 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a29-p0-root-95` | 软/29/root | corrected/high | effect／软件开发者／不构成对已经存在的软件著作权的侵犯 |
| 69 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a30-p0-root-96` | 软/30/root | corrected/high | effect／软件的复制品持有人／不承担赔偿责任 |
| 70 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a30-p0-root-97` | 软/30/root | corrected/high | duty／软件的复制品持有人／停止使用、销毁该侵权复制品 |
| 71 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a30-p0-root-98` | 软/30/root | corrected/high | permission／复制品使用人／在向软件著作权人支付合理费用后继续使用侵权复制品 |
| 72 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a31-p0-root-99` | 软/31/root | corrected/medium | permission／软件著作权侵权纠纷当事人／通过调解解决软件著作权侵权纠纷 |
| 73 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a31-p1-root-100` | 软/31/root | corrected/high | permission／软件著作权合同纠纷当事人／依据合同中的仲裁条款或者事后达成的书面仲裁协议，向仲裁机构申请仲裁 |
| 74 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a31-p2-root-101` | 软/31/root | corrected/high | permission／当事人／直接向人民法院提起诉讼 |
| 75 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a32-p0-root-102` | 软/32/root | corrected/high | procedure／未标明／依照侵权行为发生时的国家有关规定处理 |
| 76 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a33-p0-root-103` | 软/33/root | corrected/high | effect／未标明／本条例自2002年1月1日起施行 |
| 77 | `external-audit-ff8080816f3cbb3c016f404be4af02ad-a33-p0-root-104` | 软/33/root | corrected/high | effect／未标明／1991年6月4日国务院发布的《计算机软件保护条例》同时废止 |
| 78 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a1-p0-root-1` | 军/1/root | corrected/high | purpose／未标明／规范现役军人、人民武装警察居民身份证的申领和发放，制定本办法 |
| 79 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a2-p0-root-2` | 军/2/root | corrected/high | other／未标明／现役军人、人民武装警察居民身份证的申领和发放适用本办法 |
| 80 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a3-p0-root-3` | 军/3/root | corrected/high | definition／未标明／现役军人、人民武装警察居民身份证登记项目包括姓名、性别、民族、出生日期、长期固定住址、公民身份号码、本人相片、证件的有效期和签发机关 |
| 81 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a4-p0-root-4` | 军/4/root | corrected/medium | duty／本人所在团级以上单位／统一组织文字信息和人像信息的采集、录入、审核 |
| 82 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a5-p0-root-5` | 军/5/root | corrected/medium | duty／现役军人、人民武装警察、本人所在团级以上单位／填写《现役军人、人民武装警察居民身份证申领登记表》，并由本人所在团级以上单位向本人长期固定住址所在地的县级人民政府公安机关代为申请 |
| 83 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a6-p0-root-6` | 军/6/root | corrected/medium | power／本人长期固定住址所在地的县级人民政府公安机关／签发现役军人、人民武装警察居民身份证 |
| 84 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a7-p0-root-7` | 军/7/root | corrected/high | duty／公安机关／依照《中华人民共和国居民身份证法》第十二条第一款的规定办理 |
| 85 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a8-p0-root-8` | 军/8/root | corrected/high | effect／现役军人、人民武装警察／不再换领新证 |
| 86 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a8-p0-root-9` | 军/8/root | corrected/high | duty／现役军人、人民武装警察／向其所在团级以上单位登记备案 |
| 87 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a9-p0-root-10` | 军/9/root | corrected/high | duty／本人所在团级以上单位／代为申请领取临时居民身份证 |
| 88 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a9-p0-root-11` | 军/9/root | corrected/high | duty／公安机关／依照《中华人民共和国临时居民身份证管理办法》的规定办理 |
| 89 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a10-p0-root-12` | 军/10/root | corrected/high | duty／军队、武装警察部队团级以上单位／及时发给本人 |
| 90 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a11-p0-root-13` | 军/11/root | corrected/high | other／现役军人、人民武装警察／凭居民身份证证明公民身份 |
| 91 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a11-p0-root-14` | 军/11/root | corrected/high | other／现役军人、人民武装警察／凭军队、武装警察部队制发的身份证件证明身份 |
| 92 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a12-p0-root-15` | 军/12/root | corrected/high | duty／军队、武装警察部队团级以上单位／建立健全所属人员居民身份证的申领登记、备案等制度 |
| 93 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a12-p0-root-16` | 军/12/root | corrected/high | duty／军队、武装警察部队团级以上单位／在所属人员的本人档案中载明其公民身份号码 |
| 94 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a13-p0-root-17` | 军/13/root | corrected/high | duty／公安机关、军队、武装警察部队及其有关人员／对所涉及的国家秘密和知悉的个人信息予以保密 |
| 95 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p0-root-18` | 军/14/root | corrected/high | liability／现役军人、人民武装警察／实施第十四条第一至第五项行为之一；扩展引文合并清单 |
| 96 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p1-一-19` | 军/14/一 | rejected/high | 第（一）项是第14条处分规则的触发情形，无独立处分主体或后果；已完整并入root-18条件，拒绝独立升格。 |
| 97 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p2-二-20` | 军/14/二 | rejected/high | 第（二）项是处分规则的行为清单成员；已并入root-18，且不应串联继承第（一）项。 |
| 98 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p3-三-21` | 军/14/三 | rejected/high | 第（三）项是处分规则的行为清单成员；已并入root-18，不能作为独立other规范。 |
| 99 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p4-四-22` | 军/14/四 | rejected/high | 第（四）项是处分规则的行为清单成员；已并入root-18，不能作为独立other规范。 |
| 100 | `external-audit-ff8080816f3cbb3c016f4052ddb0031e-a14-p5-五-23` | 军/14/五 | rejected/high | 第（五）项是处分规则的行为清单成员；已并入root-18，不能作为独立other规范。 |

## 八、校验与结论

- JSONL共100行，`norm_id` 100/100唯一且与输入顺序一致；每条均含`norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
- 88条corrected的template/applicability成对且字段完整；3条confirmed与9条rejected的纠正字段均为null。所有非空继承目标均存在、无自引用、不指向被拒实例。
- 原引文100/100准确；2条扩展引文均为normalized连续子串；100条`table={}`。
- 本轮只写 [norm-c181.jsonl](<reviews/round2/norm-review/results/norm-c181.jsonl>) 与本报告，未修改inventory、黄金集、源码、normalized原文或Lean文件。
