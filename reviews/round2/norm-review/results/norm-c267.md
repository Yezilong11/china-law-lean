# norm-c267 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c267.jsonl](<reviews/round2/norm-review/slices-compact/norm-c267.jsonl>) 全部 **100** 个实例，均为《中华人民共和国立法法》2023年修正文本第18—63条。
- 逐条比对 [legislation-law-2023.json](<data/normalized/legislation-law-2023.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from 与 table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major报告直接覆盖的同文档第111条不在本片，但其揭示的‘对象冒充主体、根据/并残片、需要误作义务、阶段丢失’模式已在本片逐条检查；skipped-fragments报告不涉及本片，本片100条均为region=main、table={}。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；仅第48条解释权主干行扩展 corrected_quote 以吸收两款法定情形，扩展引文仍为对应条文连续子串。
- 官方文本链接取自 normalized 的 source.detail_url：[国家法律法规数据库](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E7%AB%8B%E6%B3%95%E6%B3%95&id=ff808181865edc140186d9d6f1cb2503)。
- 版本提示：normalized 元数据为 official_status=有效、published=2023-03-13、effective=2023-03-15；本报告按仓内2023年修正文本复核。
- 未修改 inventory、黄金集、源码或 normalized 数据；输出仅为本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 93 |
| rejected | 3 |
| needs_legal_review | 2 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 94 |
| medium | 6 |
| low | 0 |

修正模板ID共 95 个且全部唯一；所有非空 corrected_inherited_from 引用均为仓库已存在 norm_id，无自引用。

## 三、复核口径与主要缺陷

1. **主体还原**：将提案人、主席团常务主席、委员长会议、宪法和法律委员会、有关专门委员会、常委会工作机构、国家主席等真实主体，与法律案、法律、主席令等规范对象区分；并列主体完整保留，不再只取首个‘国务院’或泛称‘法律’。
2. **模态分层**：明确‘可以’为permission，‘有权’为right，‘应当/负责’为duty，法定授权为power，程序链为procedure，标准文本和同等效力为effect；‘认为必须制定’是条件，不构成duty。
3. **动作与条件分离**：清除条号、‘也/并/根据需要’等残片；将‘必要时’‘根据需要’‘经……决定’‘意见不一致’‘列入会议议程’等移入conditions；将‘除特殊情况外’‘经委员长会议决定不公布’‘由其他法律规定废止’等移入exceptions。
4. **时间范围**：保留‘会议举行的一个月前’‘会议举行的七日前’‘一般不少于三十日’‘搁置审议满两年/经过两年没有再次列入议程’等完整相对边界；不把只约束前项义务的期限错误继承给后项许可。
5. **阶段**：一般性、组织性、辅助性规则保留general；表决前审议、征求意见、评估、单独表决决定等归pre_decision；表决、通过、撤回终止、授权决定和公布决定归decision。原stage=service多由‘交付表决’误触发，‘交付表决’不是送达，已纠正。
6. **继承清理**：对‘前款规定’‘也可以’‘其中’以及省略主语的报告、反馈、公布、重新提出等句子补足inherited_from；同时清除第39条第三款错误继承的‘听证情况’。
7. **拆分、合并与拒绝**：第18、19、29、30、60条等复合句在一行内以主体动作承载核心规范，将后续议程/审议/说明程序放入consequence，避免主体错配；第48条两项法定情形并入解释权主干，两个清单成员拒绝独立成例；第60条‘制定该法律’误抽duty拒绝并并入重新提案条件。
8. **表格与碎片**：本片无表格规范或 skipped_fragments 恢复问题，table均确认空对象；两份专家报告中的附件、税率表、事故表误隔离不适用于本片。

## 四、需法律复核的省略主语

- 第40条三句省略公布、期限和通报主体，暂按本款审议机关‘常务委员会’处理，confidence=medium。
- 第60条最后一句‘应当提请全国人民代表大会审议决定’省略主语，暂按前句最近的主席团、委员长会议处理；是否应严格限定为主席团，需法律复核。
- 第62条第二款刊载义务省略主语，暂按全国人大常委会处理，confidence=medium。
- 第63条第二款‘应当公布新的法律文本’省略主体，标为‘未标明’，需法律复核确定发布机关或国家主席。

## 五、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `legislation-law-2023-a18-p0-root-46` | legislation-law-2023 / 18 | corrected | high | permission / 一个代表团或者三十名以上的代表联名 / 向全国人民代表大会提出法律案 / pre_decision；consequence=由主席团决定是否列入会议议程，或者先交有关的专门委员会审议、提出是否列入会议议程的意见，再决定是否列入会议议程 |
| 2 | `legislation-law-2023-a18-p1-root-47` | legislation-law-2023 / 18 | confirmed_correct | high | 专门委员会审议时邀请提案人列席发表意见的权限、主体、动作和条件均与条文一致；quote准确，无需修正。 |
| 3 | `legislation-law-2023-a19-p0-root-48` | legislation-law-2023 / 19 | corrected | high | permission / 提案人 / 先向常务委员会提出法律案 / pre_decision；consequence=经常务委员会会议依照本法第二章第三节规定的有关程序审议后，决定提请全国人民代表大会审议，由常务委员会向大会全体会议作说明，或者由提案人向大会全体会议作说明 |
| 4 | `legislation-law-2023-a19-p1-root-49` | legislation-law-2023 / 19 | corrected | high | duty / 常务委员会 / 通过多种形式征求全国人民代表大会代表的意见，并将有关情况予以反馈 / pre_decision |
| 5 | `legislation-law-2023-a19-p1-root-50` | legislation-law-2023 / 19 | corrected | high | permission / 专门委员会和常务委员会工作机构 / 邀请有关的全国人民代表大会代表参加立法调研 / general |
| 6 | `legislation-law-2023-a20-p0-root-51` | legislation-law-2023 / 20 | corrected | high | duty / 常务委员会 / 在会议举行的一个月前将法律草案发给代表 / pre_decision |
| 7 | `legislation-law-2023-a20-p0-root-52` | legislation-law-2023 / 20 | corrected | high | permission / 常务委员会 / 适时组织代表研读讨论，征求代表的意见 / pre_decision |
| 8 | `legislation-law-2023-a21-p0-root-53` | legislation-law-2023 / 21 | corrected | high | procedure / 各代表团 / 进行审议 / pre_decision |
| 9 | `legislation-law-2023-a21-p1-root-54` | legislation-law-2023 / 21 | corrected | high | duty / 提案人 / 派人听取意见，回答询问 / pre_decision |
| 10 | `legislation-law-2023-a21-p2-root-55` | legislation-law-2023 / 21 | corrected | high | duty / 有关机关、组织 / 派人介绍情况 / pre_decision |
| 11 | `legislation-law-2023-a22-p0-root-56` | legislation-law-2023 / 22 | corrected | high | procedure / 有关的专门委员会 / 进行审议，向主席团提出审议意见，并印发会议 / pre_decision |
| 12 | `legislation-law-2023-a23-p0-root-57` | legislation-law-2023 / 23 | corrected | high | procedure / 宪法和法律委员会 / 根据各代表团和有关的专门委员会的审议意见进行统一审议，向主席团提出审议结果报告和法律草案修改稿，对涉及的合宪性问题以及重要的不同意见在审议结果报告中予以说明，经主席团会议审议通过后印发会议 / pre_decision |
| 13 | `legislation-law-2023-a24-p0-root-58` | legislation-law-2023 / 24 | corrected | high | permission / 主席团常务主席 / 召开各代表团团长会议，就法律案中的重大问题听取各代表团的审议意见，进行讨论，并将讨论的情况和意见向主席团报告 / pre_decision |
| 14 | `legislation-law-2023-a24-p1-root-59` | legislation-law-2023 / 24 | corrected | high | permission / 主席团常务主席 / 召集代表团推选的有关代表进行讨论，并将讨论的情况和意见向主席团报告 / pre_decision |
| 15 | `legislation-law-2023-a25-p0-root-60` | legislation-law-2023 / 25 | corrected | high | duty / 提案人 / 说明理由，经主席团同意，并向大会报告 / decision；consequence=对该法律案的审议即行终止 |
| 16 | `legislation-law-2023-a26-p0-root-61` | legislation-law-2023 / 26 | corrected | high | power / 大会全体会议 / 授权常务委员会根据代表的意见进一步审议，作出决定，并将决定情况向全国人民代表大会下次会议报告 / decision |
| 17 | `legislation-law-2023-a26-p0-root-62` | legislation-law-2023 / 26 | corrected | high | power / 大会全体会议 / 授权常务委员会根据代表的意见进一步审议，提出修改方案，提请全国人民代表大会下次会议审议决定 / decision |
| 18 | `legislation-law-2023-a27-p0-root-63` | legislation-law-2023 / 27 | corrected | high | procedure / 宪法和法律委员会、主席团、大会全体会议 / 根据各代表团的审议意见修改法律草案，提出法律草案表决稿，由主席团提请大会全体会议表决，由全体代表的过半数通过 / decision |
| 19 | `legislation-law-2023-a28-p0-root-64` | legislation-law-2023 / 28 | corrected | high | duty / 国家主席 / 签署主席令予以公布全国人民代表大会通过的法律 / decision |
| 20 | `legislation-law-2023-a29-p0-root-65` | legislation-law-2023 / 29 | corrected | high | permission / 委员长会议 / 向常务委员会提出法律案 / pre_decision；consequence=由常务委员会会议审议 |
| 21 | `legislation-law-2023-a29-p1-root-66` | legislation-law-2023 / 29 | corrected | high | permission / 国务院、中央军事委员会、国家监察委员会、最高人民法院、最高人民检察院、全国人民代表大会各专门委员会 / 向常务委员会提出法律案 / pre_decision；consequence=由委员长会议决定列入常务委员会会议议程，或者先交有关的专门委员会审议、提出报告，再决定列入常务委员会会议议程 |
| 22 | `legislation-law-2023-a29-p1-root-67` | legislation-law-2023 / 29 | corrected | high | permission / 委员长会议 / 建议提案人修改完善后再向常务委员会提出 / pre_decision |
| 23 | `legislation-law-2023-a30-p0-root-68` | legislation-law-2023 / 30 | corrected | high | permission / 常务委员会组成人员十人以上联名 / 向常务委员会提出法律案 / pre_decision；consequence=由委员长会议决定是否列入常务委员会会议议程，或者先交有关的专门委员会审议、提出是否列入会议议程的意见，再决定是否列入常务委员会会议议程 |
| 24 | `legislation-law-2023-a30-p0-root-69` | legislation-law-2023 / 30 | corrected | high | duty / 委员长会议 / 向常务委员会会议报告或者向提案人说明不列入会议议程的情况 / pre_decision |
| 25 | `legislation-law-2023-a30-p1-root-70` | legislation-law-2023 / 30 | corrected | high | permission / 专门委员会 / 邀请提案人列席会议，发表意见 / general |
| 26 | `legislation-law-2023-a31-p0-root-71` | legislation-law-2023 / 31 | corrected | high | duty / 常务委员会 / 在会议举行的七日前将法律草案发给常务委员会组成人员 / pre_decision |
| 27 | `legislation-law-2023-a31-p1-root-72` | legislation-law-2023 / 31 | corrected | high | duty / 常务委员会 / 邀请有关的全国人民代表大会代表列席会议 / pre_decision |
| 28 | `legislation-law-2023-a32-p0-root-73` | legislation-law-2023 / 32 | corrected | high | duty / 常务委员会 / 经三次常务委员会会议审议后再交付表决 / decision |
| 29 | `legislation-law-2023-a32-p1-root-74` | legislation-law-2023 / 32 | corrected | high | procedure / 常务委员会会议、分组会议 / 在全体会议上听取提案人的说明，由分组会议进行初步审议 / pre_decision |
| 30 | `legislation-law-2023-a32-p2-root-75` | legislation-law-2023 / 32 | corrected | high | procedure / 常务委员会会议、分组会议 / 在全体会议上听取宪法和法律委员会关于法律草案修改情况和主要问题的汇报，由分组会议进一步审议 / pre_decision |
| 31 | `legislation-law-2023-a32-p3-root-76` | legislation-law-2023 / 32 | corrected | high | procedure / 常务委员会会议、分组会议 / 在全体会议上听取宪法和法律委员会关于法律草案审议结果的报告，由分组会议对法律草案修改稿进行审议 / pre_decision |
| 32 | `legislation-law-2023-a32-p4-root-77` | legislation-law-2023 / 32 | corrected | high | permission / 常务委员会 / 召开联组会议或者全体会议，对法律草案中的主要问题进行讨论 / pre_decision |
| 33 | `legislation-law-2023-a33-p0-root-78` | legislation-law-2023 / 33 | corrected | high | permission / 常务委员会 / 经两次常务委员会会议审议后交付表决 / decision |
| 34 | `legislation-law-2023-a33-p0-root-79` | legislation-law-2023 / 33 | corrected | high | permission / 常务委员会 / 经一次常务委员会会议审议即交付表决 / decision |
| 35 | `legislation-law-2023-a34-p0-root-80` | legislation-law-2023 / 34 | corrected | high | duty / 提案人 / 派人听取意见，回答询问 / pre_decision |
| 36 | `legislation-law-2023-a34-p1-root-81` | legislation-law-2023 / 34 | corrected | high | duty / 有关机关、组织 / 派人介绍情况 / pre_decision |
| 37 | `legislation-law-2023-a35-p0-root-82` | legislation-law-2023 / 35 | corrected | high | procedure / 有关的专门委员会 / 进行审议，提出审议意见，印发常务委员会会议 / pre_decision |
| 38 | `legislation-law-2023-a35-p1-root-83` | legislation-law-2023 / 35 | corrected | high | permission / 有关的专门委员会 / 邀请其他专门委员会的成员列席会议，发表意见 / general |
| 39 | `legislation-law-2023-a36-p0-root-84` | legislation-law-2023 / 36 | corrected | high | procedure / 宪法和法律委员会 / 根据常务委员会组成人员、有关的专门委员会的审议意见和各方面提出的意见进行统一审议，提出修改情况的汇报或者审议结果报告和法律草案修改稿，对涉及的合宪性问题以及重要的不同意见在修改情况的汇报或者审议结果报告中予以说明 / pre_decision |
| 40 | `legislation-law-2023-a36-p0-root-85` | legislation-law-2023 / 36 | corrected | high | duty / 宪法和法律委员会 / 向有关的专门委员会反馈未采纳的审议意见 / pre_decision |
| 41 | `legislation-law-2023-a36-p1-root-86` | legislation-law-2023 / 36 | corrected | high | duty / 宪法和法律委员会 / 邀请有关的专门委员会的成员列席会议，发表意见 / pre_decision |
| 42 | `legislation-law-2023-a37-p0-root-87` | legislation-law-2023 / 37 | corrected | high | duty / 专门委员会 / 召开全体会议审议 / general |
| 43 | `legislation-law-2023-a37-p0-root-88` | legislation-law-2023 / 37 | corrected | high | permission / 专门委员会 / 要求有关机关、组织派有关负责人说明情况 / general |
| 44 | `legislation-law-2023-a38-p0-root-89` | legislation-law-2023 / 38 | corrected | high | duty / 意见不一致的专门委员会 / 向委员长会议报告 / general |
| 45 | `legislation-law-2023-a39-p0-root-90` | legislation-law-2023 / 39 | corrected | high | duty / 宪法和法律委员会、有关的专门委员会和常务委员会工作机构 / 听取各方面的意见 / pre_decision |
| 46 | `legislation-law-2023-a39-p0-root-91` | legislation-law-2023 / 39 | corrected | high | permission / 宪法和法律委员会、有关的专门委员会和常务委员会工作机构 / 采取座谈会、论证会、听证会等多种形式听取意见 / pre_decision |
| 47 | `legislation-law-2023-a39-p1-root-92` | legislation-law-2023 / 39 | corrected | high | duty / 宪法和法律委员会、有关的专门委员会和常务委员会工作机构 / 召开论证会，听取有关专家、部门和全国人民代表大会代表等方面的意见 / pre_decision |
| 48 | `legislation-law-2023-a39-p1-root-93` | legislation-law-2023 / 39 | corrected | high | duty / 宪法和法律委员会、有关的专门委员会和常务委员会工作机构 / 向常务委员会报告论证情况 / pre_decision |
| 49 | `legislation-law-2023-a39-p2-root-94` | legislation-law-2023 / 39 | corrected | high | duty / 宪法和法律委员会、有关的专门委员会和常务委员会工作机构 / 召开听证会，听取有关基层和群体代表、部门、人民团体、专家、全国人民代表大会代表和社会有关方面的意见 / pre_decision |
| 50 | `legislation-law-2023-a39-p2-root-95` | legislation-law-2023 / 39 | corrected | high | duty / 宪法和法律委员会、有关的专门委员会和常务委员会工作机构 / 向常务委员会报告听证情况 / pre_decision |
| 51 | `legislation-law-2023-a39-p3-root-96` | legislation-law-2023 / 39 | corrected | high | duty / 常务委员会工作机构 / 将法律草案发送相关领域的全国人民代表大会代表、地方人民代表大会常务委员会以及有关部门、组织和专家征求意见 / pre_decision |
| 52 | `legislation-law-2023-a40-p0-root-97` | legislation-law-2023 / 40 | corrected | medium | duty / 常务委员会 / 在常务委员会会议后将法律草案及其起草、修改的说明等向社会公布，征求意见 / pre_decision |
| 53 | `legislation-law-2023-a40-p0-root-98` | legislation-law-2023 / 40 | corrected | medium | duty / 常务委员会 / 向社会公布征求意见 / pre_decision |
| 54 | `legislation-law-2023-a40-p0-root-99` | legislation-law-2023 / 40 | corrected | medium | duty / 常务委员会 / 向社会通报征求意见的情况 / pre_decision |
| 55 | `legislation-law-2023-a41-p0-root-100` | legislation-law-2023 / 41 | corrected | high | duty / 常务委员会工作机构 / 收集整理分组审议的意见和各方面提出的意见以及其他有关资料，分送宪法和法律委员会、有关的专门委员会，并根据需要印发常务委员会会议 / pre_decision |
| 56 | `legislation-law-2023-a42-p0-root-101` | legislation-law-2023 / 42 | corrected | high | permission / 常务委员会工作机构 / 对法律草案中主要制度规范的可行性、法律出台时机、法律实施的社会效果和可能出现的问题等进行评估 / pre_decision |
| 57 | `legislation-law-2023-a42-p0-root-102` | legislation-law-2023 / 42 | corrected | high | procedure / 宪法和法律委员会 / 在审议结果报告中予以说明评估情况 / pre_decision |
| 58 | `legislation-law-2023-a43-p0-root-103` | legislation-law-2023 / 43 | corrected | high | duty / 提案人 / 说明理由，经委员长会议同意，并向常务委员会报告 / decision；consequence=对该法律案的审议即行终止 |
| 59 | `legislation-law-2023-a44-p0-root-104` | legislation-law-2023 / 44 | corrected | high | procedure / 宪法和法律委员会、委员长会议、常务委员会全体会议 / 根据常务委员会组成人员的审议意见进行修改，提出法律草案表决稿，由委员长会议提请常务委员会全体会议表决，由常务委员会全体组成人员的过半数通过 / decision |
| 60 | `legislation-law-2023-a44-p1-root-105` | legislation-law-2023 / 44 | corrected | high | permission / 委员长会议 / 决定将个别意见分歧较大的重要条款提请常务委员会会议单独表决 / pre_decision |
| 61 | `legislation-law-2023-a44-p2-root-106` | legislation-law-2023 / 44 | corrected | high | permission / 委员长会议 / 决定将法律草案表决稿交付表决 / decision |
| 62 | `legislation-law-2023-a44-p2-root-107` | legislation-law-2023 / 44 | corrected | high | permission / 委员长会议 / 决定暂不付表决，交宪法和法律委员会、有关的专门委员会进一步审议 / decision |
| 63 | `legislation-law-2023-a45-p0-root-108` | legislation-law-2023 / 45 | corrected | high | permission / 委员长会议 / 决定终止审议，并向常务委员会报告 / decision |
| 64 | `legislation-law-2023-a45-p0-root-109` | legislation-law-2023 / 45 | corrected | high | permission / 委员长会议 / 决定延期审议 / decision |
| 65 | `legislation-law-2023-a46-p0-root-110` | legislation-law-2023 / 46 | corrected | high | permission / 委员长会议 / 合并表决 / decision |
| 66 | `legislation-law-2023-a46-p0-root-111` | legislation-law-2023 / 46 | corrected | high | permission / 委员长会议 / 分别表决 / decision |
| 67 | `legislation-law-2023-a47-p0-root-112` | legislation-law-2023 / 47 | corrected | high | duty / 国家主席 / 签署主席令予以公布常务委员会通过的法律 / decision |
| 68 | `legislation-law-2023-a48-p0-root-113` | legislation-law-2023 / 48 | corrected | high | power / 全国人民代表大会常务委员会 / 解释法律 / general |
| 69 | `legislation-law-2023-a48-p1-root-114` | legislation-law-2023 / 48 | corrected | high | power / 全国人民代表大会常务委员会 / 解释法律 / general |
| 70 | `legislation-law-2023-a48-p2-一-115` | legislation-law-2023 / 48 | rejected | high | 仅是第48条法律解释法定情形清单成员‘需要进一步明确具体含义’，无独立规范谓语；已并入legislation-law-2023-a48-p1-root-114的conditions和corrected_quote。 |
| 71 | `legislation-law-2023-a48-p3-二-116` | legislation-law-2023 / 48 | rejected | high | 仅是第48条法律解释法定情形清单成员‘法律制定后出现新的情况，需要明确适用法律依据’，无独立规范谓语；已并入legislation-law-2023-a48-p1-root-114的conditions和corrected_quote。 |
| 72 | `legislation-law-2023-a49-p0-root-117` | legislation-law-2023 / 49 | corrected | high | permission / 国务院、中央军事委员会、国家监察委员会、最高人民法院、最高人民检察院、全国人民代表大会各专门委员会 / 向全国人民代表大会常务委员会提出法律解释要求或者提出相关法律案 / general |
| 73 | `legislation-law-2023-a49-p1-root-118` | legislation-law-2023 / 49 | corrected | high | permission / 省、自治区、直辖市的人民代表大会常务委员会 / 向全国人民代表大会常务委员会提出法律解释要求 / general |
| 74 | `legislation-law-2023-a50-p0-root-119` | legislation-law-2023 / 50 | corrected | high | procedure / 常务委员会工作机构、委员长会议 / 研究拟订法律解释草案，由委员长会议决定列入常务委员会会议议程 / pre_decision |
| 75 | `legislation-law-2023-a51-p0-root-120` | legislation-law-2023 / 51 | corrected | high | procedure / 宪法和法律委员会 / 根据常务委员会组成人员的审议意见进行审议、修改，提出法律解释草案表决稿 / pre_decision |
| 76 | `legislation-law-2023-a52-p0-root-121` | legislation-law-2023 / 52 | corrected | high | procedure / 常务委员会 / 由常务委员会全体组成人员的过半数通过法律解释草案表决稿，由常务委员会发布公告予以公布 / decision |
| 77 | `legislation-law-2023-a53-p0-root-122` | legislation-law-2023 / 53 | corrected | high | effect / 全国人民代表大会常务委员会 / 法律解释同法律具有同等效力 / general |
| 78 | `legislation-law-2023-a54-p0-root-123` | legislation-law-2023 / 54 | corrected | high | duty / 全国人民代表大会及其常务委员会 / 加强对立法工作的组织协调，发挥在立法工作中的主导作用 / general |
| 79 | `legislation-law-2023-a55-p0-root-124` | legislation-law-2023 / 55 | corrected | high | other / 全国人民代表大会及其常务委员会 / 坚持科学立法、民主立法、依法立法，通过制定、修改、废止、解释法律和编纂法典等多种形式，增强立法的系统性、整体性、协同性、时效性 / general |
| 80 | `legislation-law-2023-a56-p0-root-125` | legislation-law-2023 / 56 | corrected | high | procedure / 全国人民代表大会常务委员会 / 通过立法规划和年度立法计划、专项立法计划等形式，加强对立法工作的统筹安排 / general |
| 81 | `legislation-law-2023-a56-p0-root-126` | legislation-law-2023 / 56 | corrected | high | duty / 全国人民代表大会常务委员会 / 认真研究代表议案和建议，广泛征集意见，科学论证评估，根据经济社会发展和民主法治建设的需要，按照加强重点领域、新兴领域、涉外领域立法的要求，确定立法项目 / general |
| 82 | `legislation-law-2023-a56-p0-root-127` | legislation-law-2023 / 56 | corrected | high | procedure / 委员长会议 / 通过立法规划和立法计划并向社会公布 / general |
| 83 | `legislation-law-2023-a56-p1-root-128` | legislation-law-2023 / 56 | corrected | high | duty / 全国人民代表大会常务委员会工作机构 / 负责编制立法规划、拟订立法计划，并按照全国人民代表大会常务委员会的要求，督促立法规划和立法计划的落实 / general |
| 84 | `legislation-law-2023-a57-p0-root-129` | legislation-law-2023 / 57 | corrected | high | duty / 全国人民代表大会有关的专门委员会、常务委员会工作机构 / 提前参与有关方面的法律草案起草工作 / general |
| 85 | `legislation-law-2023-a57-p0-root-130` | legislation-law-2023 / 57 | corrected | high | permission / 有关的专门委员会或者常务委员会工作机构 / 组织起草综合性、全局性、基础性的重要法律草案 / general |
| 86 | `legislation-law-2023-a57-p1-root-131` | legislation-law-2023 / 57 | corrected | high | permission / 有关的专门委员会或者常务委员会工作机构 / 吸收相关领域的专家参与起草工作，或者委托有关专家、教学科研单位、社会组织起草 / general |
| 87 | `legislation-law-2023-a58-p0-root-132` | legislation-law-2023 / 58 | corrected | high | duty / 提案人 / 同时提出法律草案文本及其说明，并提供必要的参阅资料 / general |
| 88 | `legislation-law-2023-a58-p0-root-133` | legislation-law-2023 / 58 | corrected | high | duty / 提案人 / 提交修改前后的对照文本 / general |
| 89 | `legislation-law-2023-a58-p0-root-134` | legislation-law-2023 / 58 | corrected | high | duty / 提案人 / 在法律草案的说明中包括制定或者修改法律的必要性、可行性和主要内容，涉及合宪性问题的相关意见以及起草过程中对重大分歧意见的协调处理情况 / general |
| 90 | `legislation-law-2023-a59-p0-root-135` | legislation-law-2023 / 59 | corrected | high | right / 提案人 / 撤回法律案 / general |
| 91 | `legislation-law-2023-a60-p0-root-136` | legislation-law-2023 / 60 | rejected | high | ‘如果提案人认为必须制定该法律’是提案人主观判断条件，不是要求制定法律的独立义务；原duty/制定该法律为误抽，已并入legislation-law-2023-a60-p0-root-137的conditions。 |
| 92 | `legislation-law-2023-a60-p0-root-137` | legislation-law-2023 / 60 | corrected | high | permission / 提案人 / 按照法律规定的程序重新提出法律案 / pre_decision；consequence=由主席团、委员长会议决定是否列入会议议程 |
| 93 | `legislation-law-2023-a60-p0-root-138` | legislation-law-2023 / 60 | needs_legal_review | medium | duty / 主席团、委员长会议 / 提请全国人民代表大会审议决定 / decision |
| 94 | `legislation-law-2023-a61-p0-root-139` | legislation-law-2023 / 61 | confirmed_correct | high | 法律应当明确规定施行日期的义务、主体‘法律’、动作和空条件均正确；quote准确，无需修正。 |
| 95 | `legislation-law-2023-a62-p0-root-140` | legislation-law-2023 / 62 | corrected | high | other / 主席令 / 载明该法律的制定机关、通过和施行日期 / general |
| 96 | `legislation-law-2023-a62-p1-root-141` | legislation-law-2023 / 62 | corrected | medium | duty / 全国人民代表大会常务委员会 / 及时在全国人民代表大会常务委员会公报和中国人大网以及在全国范围内发行的报纸上刊载 / general |
| 97 | `legislation-law-2023-a62-p2-root-142` | legislation-law-2023 / 62 | corrected | high | effect / 在常务委员会公报上刊登的法律文本 / 作为标准文本 / general |
| 98 | `legislation-law-2023-a63-p0-root-143` | legislation-law-2023 / 63 | corrected | high | procedure / 法律 / 适用本章的有关规定 / general |
| 99 | `legislation-law-2023-a63-p1-root-144` | legislation-law-2023 / 63 | needs_legal_review | medium | duty / 未标明 / 公布新的法律文本 / general |
| 100 | `legislation-law-2023-a63-p2-root-145` | legislation-law-2023 / 63 | corrected | high | duty / 国家主席 / 签署主席令予以公布法律被废止的事项 / general |
