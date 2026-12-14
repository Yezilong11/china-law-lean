# norm-c200 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c200.jsonl](<reviews/round2/norm-review/slices-compact/norm-c200.jsonl>) 全部 **100** 个实例：海洋石油勘探开发环境保护管理条例第22—31条36个，建设项目环境保护管理条例第1—20条64个。
- 逐条比对 [海洋石油条例 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f40f31d430d8b.json>)、[建设项目条例 normalized](<data/normalized/external-audit-ff8080816f3cbb3c016f40f37ba30da7.json>) 及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片文档；本片按同类原则复核了主体错配、对象冒充主体、动作残片、整句自指条件、错误继承、清单碎片、例外吞句和时间范围。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 对应条文连续子串一致；全部 region=main、table={}，无 skipped_fragments 恢复问题。
- 官方文本链接取自 normalized source.detail_url：[海洋石油条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40f31d430d8b)、[建设项目条例](https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f40f37ba30da7)。
- 未修改 inventory、黄金集、源码或 normalized 数据；仅写入本切片 [norm-c200.jsonl](<reviews/round2/norm-review/results/norm-c200.jsonl>) 与本报告。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 96 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 98 |
| medium | 2 |
| low | 0 |

修正模板ID共 96 个且全部唯一；所有 corrected_inherited_from 引用均为仓库已存在 norm_id，无自引用。

## 三、主要缺陷与处理

1. **主体错配**：受损害一方、申请清除费用者、被处罚企业、建设单位、技术机构、审批机关等真实主体，被“个人”“部门”“组织”“国家”“法律”“国务院”等泛称或对象替代，均按条文主语、职权主体或被动句施事者改正。
2. **模态重分层**：报告书内容、审批、备案、验收等“应/必须”归 duty；“可以”归 permission；“不得”归 prohibition；罚款归 penalty；视为审核同意、施行、表扬奖励归 effect；定义归 definition。
3. **动作与条件分离**：清除条号、项号、主语残片和整句自指条件；清单项继承共同主干而不是前一项；第27条各档罚款把违法行为入 conditions、金额入 consequence。
4. **例外与时间**：第23条“有商业合同者除外”完整入 exceptions；第17条保密但书入 exceptions；第9条60/30日、第12条5年/10日均补全起算点；第31条补“自发布之日起”。
5. **拆分、合并与拒绝**：第9条报批句与登记表备案句各保留一条完整实例，拒绝两条主体/动作残片重复实例；“罚款分为以下几种”纯分类引导拒绝独立成例；同句义务与禁止（技术机构负责/不得收费、验收如实查验/不得弄虚作假）保留为不同模态实例。
6. **表格与碎片**：本片无表格规范或 skipped_fragments 恢复问题，100条 table 均确认空对象。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a22-p1-一-73` | 海洋石油条例 / 22 | corrected | high | duty / 受损害一方 / 在污染损害索赔报告书中载明受石油勘探开发污染损害的时间、地点、范围、对象 / general；inherit=36 |
| 2 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a22-p2-二-74` | 海洋石油条例 / 22 | corrected | high | duty / 受损害一方 / 在污染损害索赔报告书中列入受污染损害的损失清单包括品名、数量、单价、计算方法以及养殖或自然等情况 / general；inherit=36 |
| 3 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a22-p3-三-75` | 海洋石油条例 / 22 | corrected | high | duty / 受损害一方 / 在污染损害索赔报告书中附有关科研部门鉴定或公证机关对损害情况的签证 / general；inherit=36 |
| 4 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a22-p4-四-76` | 海洋石油条例 / 22 | corrected | high | duty / 受损害一方 / 尽可能在污染损害索赔报告书中提供受污染损害的原始单证、有关情况的照片及其他有关索赔的证明单据、材料 / general；inherit=36 |
| 5 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a23-p0-root-77` | 海洋石油条例 / 23 | corrected | high | duty / 单位和个人 / 向主管部门提交索取清除费用报告书 / general；exception=有商业合同者 |
| 6 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a23-p0-root-78` | 海洋石油条例 / 23 | corrected | high | duty / 单位和个人 / 在索取清除费用报告书中包括法定内容 / general；inherit=77 |
| 7 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a23-p1-一-79` | 海洋石油条例 / 23 | corrected | high | duty / 单位和个人 / 在索取清除费用报告书中载明清除污染物的时间、地点、对象 / general；inherit=78 |
| 8 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a23-p2-二-80` | 海洋石油条例 / 23 | corrected | high | duty / 单位和个人 / 在索取清除费用报告书中列入投入的人力、机具、船只、清除材料的数量、单价、计算方法 / general；inherit=78 |
| 9 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a23-p3-三-81` | 海洋石油条例 / 23 | corrected | high | duty / 单位和个人 / 在索取清除费用报告书中列入组织清除的管理费、交通费及其他有关费用 / general；inherit=78 |
| 10 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a23-p4-四-82` | 海洋石油条例 / 23 | corrected | high | duty / 单位和个人 / 在索取清除费用报告书中载明清除效果及情况 / general；inherit=78 |
| 11 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a23-p5-五-83` | 海洋石油条例 / 23 | corrected | high | duty / 单位和个人 / 在索取清除费用报告书中提供其他有关的证据和证明材料 / general；inherit=78 |
| 12 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a24-p0-root-84` | 海洋石油条例 / 24 | corrected | high | duty / 企业、事业单位、作业者 / 向主管部门提交报告 / general |
| 13 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a24-p0-root-85` | 海洋石油条例 / 24 | corrected | high | duty / 企业、事业单位、作业者 / 在报告中证实污染损害属于《中华人民共和国海洋环境保护法》第四十三条所列的情况之一并经过及时采取合理措施仍不能避免 / general；inherit=84 |
| 14 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a25-p0-root-86` | 海洋石油条例 / 25 | corrected | high | permission / 主管部门 / 进行调解处理 / investigation |
| 15 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a25-p1-root-87` | 海洋石油条例 / 25 | confirmed_correct | high | 确认正确：permission / 当事人 / 按海洋环保法第41条处理 / investigation。 |
| 16 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a26-p0-root-88` | 海洋石油条例 / 26 | corrected | high | permission / 主管部门 / 责令其限期治理支付消除污染费用赔偿国家损失 / execution |
| 17 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a26-p0-root-89` | 海洋石油条例 / 26 | corrected | high | permission / 主管部门 / 责令其交纳排污费 / execution；inherit=88 |
| 18 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p0-root-90` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 予以警告或罚款处分 / execution |
| 19 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p1-root-91` | 海洋石油条例 / 27 | rejected | high | “罚款分为以下几种”只是罚款分类引导句，没有独立适用对象、违法行为或处罚效果；其金额档次由第（一）至（四）项实例承载，拒绝单独成例。 |
| 20 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p2-一-92` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 对造成海洋环境污染的企业、事业单位、作业者处以罚款 / execution；inherit=90 |
| 21 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p3-二-93` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 对企业、事业单位、作业者的下列违法行为处以罚款 / execution；inherit=90 |
| 22 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p4-root-94` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 对企业、事业单位、作业者处以罚款 / execution；inherit=93 |
| 23 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p5-root-95` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 对企业、事业单位、作业者处以罚款 / execution；inherit=93 |
| 24 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p6-三-96` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 对企业、事业单位、作业者的下列违法行为处以罚款 / execution；inherit=90 |
| 25 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p7-root-97` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 对企业、事业单位、作业者处以罚款 / execution；inherit=96 |
| 26 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p8-root-98` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 对企业、事业单位、作业者处以罚款 / execution；inherit=96 |
| 27 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p9-root-99` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 对企业、事业单位、作业者处以罚款 / execution；inherit=96 |
| 28 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p10-root-100` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 对企业、事业单位、作业者处以罚款 / execution；inherit=96 |
| 29 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a27-p11-四-101` | 海洋石油条例 / 27 | corrected | high | penalty / 主管部门 / 对有直接责任的个人处以罚款 / execution；inherit=90 |
| 30 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a28-p0-root-102` | 海洋石油条例 / 28 | corrected | medium | procedure / 当事人 / 按《中华人民共和国海洋环境保护法》第四十一条的规定处理 / review |
| 31 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a29-p0-root-103` | 海洋石油条例 / 29 | corrected | high | effect / 主管部门 / 给予表扬和奖励 / general |
| 32 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a30-p0-root-104` | 海洋石油条例 / 30 | corrected | high | definition / 未标明 / 界定本条例中下列用语的含义 / general |
| 33 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a30-p1-一-105` | 海洋石油条例 / 30 | corrected | high | definition / 未标明 / 固定式和移动式平台是指《中华人民共和国海洋环境保护法》中所称的钻井船、钻井平台和采油平台并包括其他平台 / general；inherit=104 |
| 34 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a30-p2-二-106` | 海洋石油条例 / 30 | corrected | high | definition / 未标明 / 海洋石油勘探开发是指海洋石油勘探、开发、生产储存和管线输送等作业活动 / general；inherit=104 |
| 35 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a30-p3-三-107` | 海洋石油条例 / 30 | corrected | high | definition / 未标明 / 作业者是指实施海洋石油勘探开发作业的实体 / general；inherit=104 |
| 36 | `external-audit-ff8080816f3cbb3c016f40f31d430d8b-a31-p0-root-108` | 海洋石油条例 / 31 | corrected | high | effect / 未标明 / 本条例自发布之日起施行 / general；time=自发布之日起 |
| 37 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a1-p0-root-1` | 建设项目条例 / 1 | corrected | medium | purpose / 国务院 / 制定本条例 / general |
| 38 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a2-p0-root-2` | 建设项目条例 / 2 | corrected | high | procedure / 建设单位 / 适用本条例 / general |
| 39 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a3-p0-root-3` | 建设项目条例 / 3 | corrected | high | duty / 建设单位 / 遵守污染物排放的国家标准和地方标准 / general |
| 40 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a3-p0-root-4` | 建设项目条例 / 3 | corrected | high | duty / 建设单位 / 符合重点污染物排放总量控制的要求 / general；inherit=3 |
| 41 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a4-p0-root-5` | 建设项目条例 / 4 | corrected | high | duty / 建设单位 / 采用能耗物耗小、污染物产生量少的清洁生产工艺合理利用自然资源防止环境污染和生态破坏 / general |
| 42 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a5-p0-root-6` | 建设项目条例 / 5 | corrected | high | duty / 建设单位 / 采取措施治理与该项目有关的原有环境污染和生态破坏 / general |
| 43 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a6-p0-root-7` | 建设项目条例 / 6 | corrected | high | other / 国家 / 实行建设项目环境影响评价制度 / general |
| 44 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a7-p0-root-8` | 建设项目条例 / 7 | corrected | high | other / 国家 / 对建设项目的环境保护实行分类管理 / general |
| 45 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a7-p1-一-9` | 建设项目条例 / 7 | corrected | high | duty / 建设单位 / 编制环境影响报告书对建设项目产生的污染和对环境的影响进行全面、详细的评价 / general；inherit=8 |
| 46 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a7-p2-二-10` | 建设项目条例 / 7 | corrected | high | duty / 建设单位 / 编制环境影响报告表对建设项目产生的污染和对环境的影响进行分析或者专项评价 / general；inherit=8 |
| 47 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a7-p3-三-11` | 建设项目条例 / 7 | corrected | high | duty / 建设单位 / 填报环境影响登记表 / general；inherit=8 |
| 48 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a7-p4-root-12` | 建设项目条例 / 7 | corrected | high | duty / 国务院环境保护行政主管部门 / 制定并公布建设项目环境影响评价分类管理名录 / general |
| 49 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a8-p0-root-13` | 建设项目条例 / 8 | corrected | high | duty / 建设单位 / 在建设项目环境影响报告书中包括下列内容 / general |
| 50 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a8-p1-一-14` | 建设项目条例 / 8 | corrected | high | duty / 建设单位 / 在建设项目环境影响报告书中载明建设项目概况 / general；inherit=13 |
| 51 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a8-p2-二-15` | 建设项目条例 / 8 | corrected | high | duty / 建设单位 / 在建设项目环境影响报告书中载明建设项目周围环境现状 / general；inherit=13 |
| 52 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a8-p3-三-16` | 建设项目条例 / 8 | corrected | high | duty / 建设单位 / 在建设项目环境影响报告书中载明建设项目对环境可能造成影响的分析和预测 / general；inherit=13 |
| 53 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a8-p4-四-17` | 建设项目条例 / 8 | corrected | high | duty / 建设单位 / 在建设项目环境影响报告书中载明环境保护措施及其经济、技术论证 / general；inherit=13 |
| 54 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a8-p5-五-18` | 建设项目条例 / 8 | corrected | high | duty / 建设单位 / 在建设项目环境影响报告书中载明环境影响经济损益分析 / general；inherit=13 |
| 55 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a8-p6-六-19` | 建设项目条例 / 8 | corrected | high | duty / 建设单位 / 在建设项目环境影响报告书中载明对建设项目实施环境监测的建议 / general；inherit=13 |
| 56 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a8-p7-七-20` | 建设项目条例 / 8 | corrected | high | duty / 建设单位 / 在建设项目环境影响报告书中载明环境影响评价结论 / general；inherit=13 |
| 57 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a8-p8-root-21` | 建设项目条例 / 8 | corrected | high | duty / 国务院环境保护行政主管部门 / 规定建设项目环境影响报告表、环境影响登记表的内容和格式 / general |
| 58 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a9-p0-root-22` | 建设项目条例 / 9 | rejected | high | 与root-23的document/article/paragraph/item/span/quote完全相同，是重复实例；root-23已保留完整报批动作。本行action_key只是主语残片且自引用，拒绝以保留root-23。 |
| 59 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a9-p0-root-23` | 建设项目条例 / 9 | corrected | high | duty / 建设单位 / 在开工建设前将环境影响报告书、环境影响报告表报有审批权的环境保护行政主管部门审批 / decision；time=开工建设前 |
| 60 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a9-p0-root-24` | 建设项目条例 / 9 | corrected | high | prohibition / 建设单位 / 开工建设 / general |
| 61 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a9-p1-root-25` | 建设项目条例 / 9 | corrected | high | duty / 环境保护行政主管部门 / 重点审查建设项目的环境可行性、环境影响分析预测评估的可靠性、环境保护措施的有效性、环境影响评价结论的科学性等并作出审批决定并书面通知建设单位 / decision；time=自收到环境影响报告书之日起60日内；自收到环境影响报告表之日起30日内 |
| 62 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a9-p2-root-26` | 建设项目条例 / 9 | corrected | high | permission / 环境保护行政主管部门 / 组织技术机构对建设项目环境影响报告书、环境影响报告表进行技术评估并承担相应费用 / decision |
| 63 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a9-p2-root-27` | 建设项目条例 / 9 | corrected | high | duty / 技术机构 / 对其提出的技术评估意见负责 / decision；inherit=26 |
| 64 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a9-p2-root-28` | 建设项目条例 / 9 | corrected | high | prohibition / 技术机构 / 向建设单位、从事环境影响评价工作的单位收取任何费用 / decision；inherit=26 |
| 65 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a9-p3-root-29` | 建设项目条例 / 9 | rejected | high | 与root-30的document/article/paragraph/item/span/quote完全相同，是重复实例；root-30已保留完整备案动作。本行actor误为机构且action_key只是主语残片，拒绝以保留root-30。 |
| 66 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a9-p3-root-30` | 建设项目条例 / 9 | corrected | high | duty / 建设单位 / 按照国务院环境保护行政主管部门的规定将环境影响登记表报建设项目所在地县级环境保护行政主管部门备案 / decision |
| 67 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a9-p4-root-31` | 建设项目条例 / 9 | corrected | high | duty / 环境保护行政主管部门 / 开展环境影响评价文件网上审批、备案和信息公开 / service |
| 68 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a10-p0-root-32` | 建设项目条例 / 10 | corrected | high | duty / 国务院环境保护行政主管部门 / 审批建设项目环境影响报告书、环境影响报告表 / decision |
| 69 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a10-p1-一-33` | 建设项目条例 / 10 | corrected | high | duty / 国务院环境保护行政主管部门 / 审批建设项目环境影响报告书、环境影响报告表 / decision；inherit=32 |
| 70 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a10-p2-二-34` | 建设项目条例 / 10 | corrected | high | duty / 国务院环境保护行政主管部门 / 审批建设项目环境影响报告书、环境影响报告表 / decision；inherit=32 |
| 71 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a10-p3-三-35` | 建设项目条例 / 10 | corrected | high | duty / 国务院环境保护行政主管部门 / 审批建设项目环境影响报告书、环境影响报告表 / decision；inherit=32 |
| 72 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a10-p4-root-36` | 建设项目条例 / 10 | corrected | high | duty / 省、自治区、直辖市人民政府 / 规定前款规定以外建设项目环境影响报告书、环境影响报告表的审批权限 / decision；inherit=32 |
| 73 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a10-p5-root-37` | 建设项目条例 / 10 | corrected | high | duty / 共同上一级环境保护行政主管部门 / 审批其环境影响报告书或者环境影响报告表 / decision |
| 74 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a11-p0-root-38` | 建设项目条例 / 11 | corrected | high | duty / 环境保护行政主管部门 / 对环境影响报告书、环境影响报告表作出不予批准的决定 / decision |
| 75 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a11-p1-一-39` | 建设项目条例 / 11 | corrected | high | duty / 环境保护行政主管部门 / 对环境影响报告书、环境影响报告表作出不予批准的决定 / decision；inherit=38 |
| 76 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a11-p2-二-40` | 建设项目条例 / 11 | corrected | high | duty / 环境保护行政主管部门 / 对环境影响报告书、环境影响报告表作出不予批准的决定 / decision；inherit=38 |
| 77 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a11-p3-三-41` | 建设项目条例 / 11 | corrected | high | duty / 环境保护行政主管部门 / 对环境影响报告书、环境影响报告表作出不予批准的决定 / decision；inherit=38 |
| 78 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a11-p4-四-42` | 建设项目条例 / 11 | corrected | high | duty / 环境保护行政主管部门 / 对环境影响报告书、环境影响报告表作出不予批准的决定 / decision；inherit=38 |
| 79 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a11-p5-五-43` | 建设项目条例 / 11 | corrected | high | duty / 环境保护行政主管部门 / 对环境影响报告书、环境影响报告表作出不予批准的决定 / decision；inherit=38 |
| 80 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a12-p0-root-44` | 建设项目条例 / 12 | corrected | high | duty / 建设单位 / 重新报批建设项目环境影响报告书、环境影响报告表 / decision |
| 81 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a12-p1-root-45` | 建设项目条例 / 12 | corrected | high | duty / 建设单位 / 报原审批部门重新审核 / decision；time=自批准之日起满5年 |
| 82 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a12-p1-root-46` | 建设项目条例 / 12 | corrected | high | duty / 原审批部门 / 将审核意见书面通知建设单位 / service；time=自收到之日起10日内；inherit=45 |
| 83 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a12-p1-root-47` | 建设项目条例 / 12 | corrected | high | effect / 未标明 / 视为审核同意 / decision；time=自收到建设项目环境影响报告书、环境影响报告表之日起10日内届满；inherit=46 |
| 84 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a12-p2-root-48` | 建设项目条例 / 12 | corrected | high | prohibition / 环境保护行政主管部门 / 收取任何费用 / service |
| 85 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a13-p0-root-49` | 建设项目条例 / 13 | corrected | high | permission / 建设单位 / 采取公开招标的方式选择从事环境影响评价工作的单位对建设项目进行环境影响评价 / general |
| 86 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a13-p1-root-50` | 建设项目条例 / 13 | corrected | high | prohibition / 行政机关 / 为建设单位指定从事环境影响评价工作的单位 / general |
| 87 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a14-p0-root-51` | 建设项目条例 / 14 | corrected | high | duty / 建设单位 / 依照有关法律规定征求建设项目所在地有关单位和居民的意见 / general |
| 88 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a15-p0-root-52` | 建设项目条例 / 15 | corrected | high | duty / 建设单位 / 使需要配套建设的环境保护设施与主体工程同时设计、同时施工、同时投产使用 / general；time=与主体工程同时设计、同时施工、同时投产使用 |
| 89 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a16-p0-root-53` | 建设项目条例 / 16 | corrected | high | duty / 建设单位 / 按照环境保护设计规范的要求编制环境保护篇章落实防治环境污染和生态破坏的措施以及环境保护设施投资概算 / general |
| 90 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a16-p1-root-54` | 建设项目条例 / 16 | corrected | high | duty / 建设单位 / 将环境保护设施建设纳入施工合同保证环境保护设施建设进度和资金并在项目建设过程中同时组织实施环境影响报告书、环境影响报告表及其审批部门审批决定中提出的环境保护对策措施 / general |
| 91 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a17-p0-root-55` | 建设项目条例 / 17 | corrected | high | duty / 建设单位 / 按照国务院环境保护行政主管部门规定的标准和程序对配套建设的环境保护设施进行验收编制验收报告 / general |
| 92 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a17-p1-root-56` | 建设项目条例 / 17 | corrected | high | duty / 建设单位 / 如实查验、监测、记载建设项目环境保护设施的建设和调试情况 / general；inherit=55 |
| 93 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a17-p1-root-57` | 建设项目条例 / 17 | corrected | high | prohibition / 建设单位 / 弄虚作假 / general；inherit=55 |
| 94 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a17-p2-root-58` | 建设项目条例 / 17 | corrected | high | duty / 建设单位 / 依法向社会公开验收报告 / general；exception=按照国家规定需要保密的情形；inherit=55 |
| 95 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a18-p0-root-59` | 建设项目条例 / 18 | corrected | high | duty / 建设单位 / 对相应的环境保护设施分期验收 / general |
| 96 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a19-p0-root-60` | 建设项目条例 / 19 | corrected | high | procedure / 建设单位 / 投入生产或者使用 / general |
| 97 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a19-p0-root-61` | 建设项目条例 / 19 | corrected | high | prohibition / 建设单位 / 投入生产或者使用 / general；inherit=60 |
| 98 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a19-p1-root-62` | 建设项目条例 / 19 | corrected | high | duty / 建设单位 / 按照国务院环境保护行政主管部门的规定开展环境影响后评价 / general；inherit=60 |
| 99 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a20-p0-root-63` | 建设项目条例 / 20 | corrected | high | duty / 环境保护行政主管部门 / 对建设项目环境保护设施设计、施工、验收、投入生产或者使用情况以及有关环境影响评价文件确定的其他环境保护措施的落实情况进行监督检查 / investigation |
| 100 | `external-audit-ff8080816f3cbb3c016f40f37ba30da7-a20-p1-root-64` | 建设项目条例 / 20 | corrected | high | duty / 环境保护行政主管部门 / 将建设项目有关环境违法信息记入社会诚信档案及时向社会公开违法者名单 / investigation |

## 五、校验

- 输入/输出 norm_id 顺序与集合完全一致，100/100 全覆盖，无重复、无遗漏。
- 所有非 confirmed_correct 且非 rejected 的实例均提供完整 corrected_template 与 corrected_applicability；rejected/confirmed_correct 的修正模板与适用性为 null。
- 所有原 quote 均通过 normalized 条文连续子串核验；本片无需扩展 corrected_quote。
