# norm-c251 规范实例复核报告

复核对象：`reviews/round2/norm-review/slices-compact/norm-c251.jsonl`，共 **100** 个规范实例，全部来自《中华人民共和国野生动物保护法》第3—27条。

## 一、范围、方法与证据

- 逐条比对 slice、`data/semantic/inventory_v2.json` 对应记录及 `data/normalized/external-audit-ff80818185567186018562ddd6a70690.json` 条文；100/100 的 slice 字段与 inventory 对应记录一致。
- 100/100 原 quote 均为对应 normalized 条文的逐字连续子串；程序同时校验 inventory span 偏移与 quote_sha256，全部吻合，故本批 `corrected_quote` 均为 null。
- 100/100 均为 `region=main`、`table={}`。inventory 中本法 `skipped_fragments=0`，与 skipped-fragments 报告一致，本批不涉及附件、表格隔离或恢复。
- 已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。两份报告未直接涉及野生动物保护法，但本片复现其揭示的系统性问题：法规/对象误作主体、整句重复入条件、条件跨句继承、条号/项号残片、法律效果与义务混淆、自引用和重复实例。
- 官方文本来源：国家法律法规数据库，<https://flk.npc.gov.cn/detail?id=ff80818185567186018562ddd6a70690>。normalized 元数据载明2022-12-30公布、2023-05-01施行、现行有效，官方条文数64。
- 本报告与同名 JSONL 只写入 `reviews/round2/norm-review/results/`；未修改 inventory、黄金集、normalized 原文、源码或 Lean 文件。

## 二、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 2 |
| corrected | 97 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 91 |
| medium | 9 |
| low | 0 |

修正字段分布（仅 corrected，同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 29 |
| actor_role | 81 |
| action_key | 72 |
| stage | 14 |
| conditions | 73 |
| exceptions | 4 |
| time_scope | 3 |
| inherited_from | 22 |
| priority | 1 |
| consequence | 4 |
| quote | 0 |
| table | 0 |

## 三、关键法律判断

1. **主体回归**：第5—27条大量义务主体被泛化为“政府/部门/国家/组织/法律”。本稿分别修正为县级以上人民政府、各级人民政府、教育行政部门和学校、新闻媒体、国务院或地方野生动物保护主管部门、猎捕者、人工繁育者、收容救护机构、中央财政等；无明示主体的禁止和适用规则保留“未标明”，不把法规文本当主体。
2. **条件不得跨句/跨款误继承**：第6条保护义务、第8条信息公开、第12条不具备保护地条件、第13条规划编制、第15条突发事件、第19条补偿、第23条作业完成、第25条重要陆生野生动物备案等条件均被错误带入无关实例，已逐条删除；真实条件补入第6条接到举报、第13条无法避让及环评审批、第14条发现危害、第26条保护需要等。
3. **定义、效果与适用指引**：第3条资源权属、 第19条第三款免责分别按 effect；第5、10、25条定义按 definition；第16条及第26条第三款“适用……”按 applicability。定义和适用指引没有义务主体，不再标“国家/部门/法律”。
4. **动作边界**：删除全部条号、项号及“包括下列内容”之类的残片；第9条表彰奖励、第18条种群调控、第26条第一款分别把受奖对象、保障目的、后续条件从句移出 action_key；第14条监测与调查处理、第26条正向义务与两项禁止保持拆分。
5. **例外与期间**：第20条例外完整保留“法律法规另有规定的除外”；第24条例外同时覆盖工具与方法两条禁止；第25条审批机关但书进入 exceptions；第10条定期评估为“每五年”，及时调整权限为“及时”；第11条“定期”进入 time_scope。
6. **阶段**：调查监测评估及基于调查的种群调控保留 investigation；第13条环评文件审批改 decision；名录确定、保护地划定、许可备案、补偿、救助等一般管理义务归 general，不再因同条出现调查词汇而全条继承 investigation。

## 四、拆分、合并与拒绝

- **拒绝重复**：`a13-p1-root-50` 与 `a13-p1-root-49` 同 quote、同 span、同义，且原主体“法律”和动作“建设的项目”均为残片；拒绝 root-50，保留修正后的 root-49。
- **保留有效拆分**：第6条举报权与处理义务（root-17/18）；第13条禁止建设、选址避让、无法避让措施、两类物种征求意见；第14条监测与调查处理；第18条调控权限、处理利用、办法制定；第23条持证猎捕、备案、专业承担、地方组织、持枪证；第24条工具禁止与方法禁止；第26条正向义务、违法猎捕/破坏种群禁止、虐待禁止。
- **合并但书而非另成实例**：第20、24、25条的但书分别并入对应禁止/许可实例的 exceptions；第19条第三款本身是独立免责效果，保留为 effect/exception，而不是拒绝。
- **清单成员处理**：第11条四项是“应当包括”的调查内容义务成员，保留为 duty 并继承调查监测评估主干；它们不是第23条工会法那类“触发情形”清单，故不按纯证据成员拒绝。
- **自引用清理**：第24条 root-88 的 inherited_from 含自身，第26条 root-100/101/102 相互自引用和串联，均删除；仅保留有实际语法或规范范围承接关系的继承。
- **本片范围外遗漏提示**：第27条第二句“人工繁育的野生动物造成他人损害、危害公共安全或者破坏生态的，饲养人、管理人等应当依法承担法律责任”不在本批100条 slice 中；本稿不虚增第101条，但建议后续切片补抽该责任实例。

## 五、需首席复核确认的建模口径

本批无 `needs_legal_review`。以下 medium 项主体、阶段或复合规范表达存在合理建模空间，但不妨碍按本稿口径落地：

| norm_id | 确认点 | 本稿暂定 |
|---|---|---|
| `external-audit-ff80818185567186018562ddd6a70690-a7-p1-root-20` | 本款包含地方人民政府负责与两类主管部门主管两个层次，主体和动作应完整对应。 | other / 县级以上地方人民政府及其林业草原、渔业主管部门 / general |
| `external-audit-ff80818185567186018562ddd6a70690-a10-p1-root-31` | 程序主体是国务院野生动物保护主管部门，国务院是批准公布机关但不能取代主管机关；删除整句自我条件。 | procedure / 国务院野生动物保护主管部门 / general |
| `external-audit-ff80818185567186018562ddd6a70690-a10-p4-root-35` | 义务主体是本条两类名录的制定/公布机关，不能只标省级政府；周期为每五年，动作补足调整。 | duty / 国务院野生动物保护主管部门、省、自治区、直辖市人民政府 / general |
| `external-audit-ff80818185567186018562ddd6a70690-a10-p4-root-36` | “可以”是名录调整权限，主体同root-35；该权限不受每五年周期约束，time_scope应改为及时。 | permission / 国务院野生动物保护主管部门、省、自治区、直辖市人民政府 / general |
| `external-audit-ff80818185567186018562ddd6a70690-a12-p2-root-46` | 一般禁止/限制规范不是政府调查行为；删除上款误继承条件，保留自然保护地空间范围。 | prohibition / 未标明 / general |
| `external-audit-ff80818185567186018562ddd6a70690-a13-p2-root-53` | 主体是环评文件审批部门；三项累积前提应完整保留，审批环评文件属决定阶段而非一般阶段。 | duty / 环境影响评价文件的审批部门 / decision |
| `external-audit-ff80818185567186018562ddd6a70690-a13-p2-root-54` | 主体仍是环评审批部门；承接上一分句的影响与审批前提，并增加地方重点保护野生动物条件。 | duty / 环境影响评价文件的审批部门 / decision |
| `external-audit-ff80818185567186018562ddd6a70690-a19-p2-root-74` | 这是紧急避险致害的免责法律效果，不是“法律”主体的行为；两个要件须同时保留。 | effect / 未标明 / general |
| `external-audit-ff80818185567186018562ddd6a70690-a26-p0-root-100` | 本行承载所有正向作为义务，主体是人工繁育者；原动作仅截取目的且自引用/跨行继承错误。 | duty / 人工繁育者 / general |

## 六、逐条结果

| # | norm_id | 裁决 | 置信度 | 主要依据 |
|---:|---|---|---|---|
| 1 | `external-audit-ff80818185567186018562ddd6a70690-a3-p0-root-6` | corrected | high | 资源权属是法律效果而非一般政策陈述；删除action_key中的条号。 |
| 2 | `external-audit-ff80818185567186018562ddd6a70690-a3-p1-root-7` | corrected | high | 主体和国家保障义务正确；整句不是适用条件，应删除conditions中的自我重复。 |
| 3 | `external-audit-ff80818185567186018562ddd6a70690-a4-p0-root-8` | corrected | high | 属于国家保护政策与原则宣告，保留other；删除条号及整句自我条件。 |
| 4 | `external-audit-ff80818185567186018562ddd6a70690-a5-p0-root-9` | corrected | high | 国家保护职责明确；删除条号，conditions为空。 |
| 5 | `external-audit-ff80818185567186018562ddd6a70690-a5-p0-root-10` | corrected | high | 义务主体应具体为县级以上人民政府，不能仅泛称政府；两项动作完整。 |
| 6 | `external-audit-ff80818185567186018562ddd6a70690-a5-p1-root-11` | corrected | high | 国家鼓励支持属于职责表达；整句不是适用条件，删除自我重复。 |
| 7 | `external-audit-ff80818185567186018562ddd6a70690-a5-p2-root-12` | corrected | high | 定义没有义务主体，actor不应为国家；删除“本法规定的”残片及整句自我条件。 |
| 8 | `external-audit-ff80818185567186018562ddd6a70690-a6-p0-root-13` | corrected | high | 法条明示“任何组织和个人”负有保护义务，模态应为duty；主体补全个人，删除条号和整句自我条件。 |
| 9 | `external-audit-ff80818185567186018562ddd6a70690-a6-p0-root-14` | corrected | high | 禁止主体承接本款“任何组织和个人”；上一句保护义务不是本禁止规范的条件，删除误继承条件。 |
| 10 | `external-audit-ff80818185567186018562ddd6a70690-a6-p0-root-15` | corrected | high | 与root-14同源但动作不同，保留为独立禁止；主体补全个人并删除无关条件。 |
| 11 | `external-audit-ff80818185567186018562ddd6a70690-a6-p1-root-16` | corrected | high | 义务主体是社会公众，不是组织；上一款保护义务不是本款条件。 |
| 12 | `external-audit-ff80818185567186018562ddd6a70690-a6-p2-root-17` | corrected | high | 举报权主体应包含组织和个人；action_key不得吞并后句处理机关，且不受上一款义务条件限制。 |
| 13 | `external-audit-ff80818185567186018562ddd6a70690-a6-p2-root-18` | corrected | high | 处理义务主体是接到举报的机关；真实条件为接到举报，不是上一款保护义务。 |
| 14 | `external-audit-ff80818185567186018562ddd6a70690-a7-p0-root-19` | corrected | high | 主体是两类国务院主管部门，不是国务院本身；删除条号。 |
| 15 | `external-audit-ff80818185567186018562ddd6a70690-a7-p1-root-20` | corrected | medium | 本款包含地方人民政府负责与两类主管部门主管两个层次，主体和动作应完整对应。 |
| 16 | `external-audit-ff80818185567186018562ddd6a70690-a7-p2-root-21` | corrected | high | 这是部门法定职责，宜标duty；主体补全为县级以上人民政府有关部门。 |
| 17 | `external-audit-ff80818185567186018562ddd6a70690-a8-p0-root-22` | corrected | high | 义务主体是各级人民政府；两项动作完整，无额外条件。 |
| 18 | `external-audit-ff80818185567186018562ddd6a70690-a8-p0-root-23` | corrected | high | 本分句承接同款“各级人民政府应当”，模态应为duty，不是other/组织。 |
| 19 | `external-audit-ff80818185567186018562ddd6a70690-a8-p0-root-24` | corrected | high | 本分句承接同款政府义务，模态应为duty；整句不是条件。 |
| 20 | `external-audit-ff80818185567186018562ddd6a70690-a8-p1-root-25` | corrected | high | 主体是教育行政部门和学校，不是泛称部门；上一款信息公开义务与本款无关。 |
| 21 | `external-audit-ff80818185567186018562ddd6a70690-a8-p2-root-26` | corrected | high | 义务主体是新闻媒体；删除跨款误继承的信息公开条件。 |
| 22 | `external-audit-ff80818185567186018562ddd6a70690-a9-p0-root-27` | corrected | high | 表彰奖励主体是县级以上人民政府，成绩显著是条件；组织和个人的受奖身份不是义务主体，删除条号。 |
| 23 | `external-audit-ff80818185567186018562ddd6a70690-a10-p0-root-28` | corrected | high | 分类分级保护政策主体正确；仅需删除action_key中的条号。 |
| 24 | `external-audit-ff80818185567186018562ddd6a70690-a10-p1-root-29` | corrected | high | 国家重点保护是职责表达；删除整句自我条件。 |
| 25 | `external-audit-ff80818185567186018562ddd6a70690-a10-p1-root-30` | corrected | high | 这是保护等级的法律分类，宜标definition；没有义务主体，删除整句自我条件。 |
| 26 | `external-audit-ff80818185567186018562ddd6a70690-a10-p1-root-31` | corrected | medium | 程序主体是国务院野生动物保护主管部门，国务院是批准公布机关但不能取代主管机关；删除整句自我条件。 |
| 27 | `external-audit-ff80818185567186018562ddd6a70690-a10-p2-root-32` | corrected | high | 主体应具体为国务院野生动物保护主管部门；完整保留征求意见、论证评估、制定公布程序，删除整句自我条件。 |
| 28 | `external-audit-ff80818185567186018562ddd6a70690-a10-p3-root-33` | corrected | high | 定义没有义务主体；删除整句自我条件，保留国家重点保护以外的范围限定。 |
| 29 | `external-audit-ff80818185567186018562ddd6a70690-a10-p3-root-34` | corrected | high | 地方名录制定主体正确；删除整句自我条件，保留程序顺序。 |
| 30 | `external-audit-ff80818185567186018562ddd6a70690-a10-p4-root-35` | corrected | medium | 义务主体是本条两类名录的制定/公布机关，不能只标省级政府；周期为每五年，动作补足调整。 |
| 31 | `external-audit-ff80818185567186018562ddd6a70690-a10-p4-root-36` | corrected | medium | “可以”是名录调整权限，主体同root-35；该权限不受每五年周期约束，time_scope应改为及时。 |
| 32 | `external-audit-ff80818185567186018562ddd6a70690-a11-p0-root-37` | corrected | high | 主体应具体为县级以上人民政府野生动物保护主管部门；“定期”是调查监测评估的时间范围。 |
| 33 | `external-audit-ff80818185567186018562ddd6a70690-a11-p1-root-38` | corrected | high | 调查监测评估内容清单的义务主体承接上款；action_key不应仅为“包括下列内容”，conditions不应为裸“下列”。 |
| 34 | `external-audit-ff80818185567186018562ddd6a70690-a11-p2-一-39` | corrected | high | 第（一）项是“应当包括”的调查内容，作为duty成员保留；补全行为并去掉项号。 |
| 35 | `external-audit-ff80818185567186018562ddd6a70690-a11-p3-二-40` | corrected | high | 第（二）项是调查内容义务成员；补全行为并去掉项号，不把内容本身重复作条件。 |
| 36 | `external-audit-ff80818185567186018562ddd6a70690-a11-p4-三-41` | corrected | high | 第（三）项是调查内容义务成员；模态应为duty，补全行为并去掉项号。 |
| 37 | `external-audit-ff80818185567186018562ddd6a70690-a11-p5-四-42` | corrected | high | 第（四）项包含人工繁育情况及兜底内容，仍是调查义务成员；模态改为duty并去掉项号。 |
| 38 | `external-audit-ff80818185567186018562ddd6a70690-a12-p0-root-43` | corrected | high | 名录确定发布主体是国务院野生动物保护主管部门；调查监测评估结果是真实前提，调查阶段可保留。 |
| 39 | `external-audit-ff80818185567186018562ddd6a70690-a12-p1-root-44` | corrected | high | 这是保护地划定与生境改善职责，不是调查阶段；删除整句自我条件。 |
| 40 | `external-audit-ff80818185567186018562ddd6a70690-a12-p1-root-45` | corrected | high | 许可主体和措施正确；条件应去掉主体短语，仅保留不具备划定自然保护地条件，阶段改一般保护。 |
| 41 | `external-audit-ff80818185567186018562ddd6a70690-a12-p2-root-46` | corrected | medium | 一般禁止/限制规范不是政府调查行为；删除上款误继承条件，保留自然保护地空间范围。 |
| 42 | `external-audit-ff80818185567186018562ddd6a70690-a12-p3-root-47` | corrected | high | 本款第二句是主管部门保护职责；第一句自然保护地管理依据是范围说明，不能作为主体或整句条件。 |
| 43 | `external-audit-ff80818185567186018562ddd6a70690-a13-p0-root-48` | corrected | high | 主体应完整保留人民政府及其有关部门；原条件正确，动作完整。 |
| 44 | `external-audit-ff80818185567186018562ddd6a70690-a13-p1-root-49` | corrected | high | 与root-50同span同义，保留本行并补全“项目”；禁止主体未明示，不误标部门，删除规划编制条件。 |
| 45 | `external-audit-ff80818185567186018562ddd6a70690-a13-p1-root-50` | rejected | high | 与root-49的quote、span和规范内容完全相同，属于重复实例；且原actor“法律”、action“建设的项目”均为残片，拒绝本行，保留修正后的root-49。 |
| 46 | `external-audit-ff80818185567186018562ddd6a70690-a13-p1-root-51` | corrected | high | 选址选线义务未明示主体，不能标法律；原条件准确标识适用项目范围。 |
| 47 | `external-audit-ff80818185567186018562ddd6a70690-a13-p1-root-52` | corrected | high | 本句承接root-51的选址选线义务；主体未明示，不能标法律，应继承避让义务语境。 |
| 48 | `external-audit-ff80818185567186018562ddd6a70690-a13-p2-root-53` | corrected | medium | 主体是环评文件审批部门；三项累积前提应完整保留，审批环评文件属决定阶段而非一般阶段。 |
| 49 | `external-audit-ff80818185567186018562ddd6a70690-a13-p2-root-54` | corrected | medium | 主体仍是环评审批部门；承接上一分句的影响与审批前提，并增加地方重点保护野生动物条件。 |
| 50 | `external-audit-ff80818185567186018562ddd6a70690-a14-p0-root-55` | corrected | high | 本行只承载监测义务；原action吞并触发条件和处理动作，应拆出root-56。 |
| 51 | `external-audit-ff80818185567186018562ddd6a70690-a14-p0-root-56` | corrected | high | 处理义务以发现危害为触发条件，原条件为空；主体与监测职责同源。 |
| 52 | `external-audit-ff80818185567186018562ddd6a70690-a15-p0-root-57` | corrected | high | 义务主体是当地人民政府，不是国家；条件应去掉主体尾巴，保留受威胁物种和突发事件两项前提。 |
| 53 | `external-audit-ff80818185567186018562ddd6a70690-a15-p1-root-58` | corrected | high | 能力建设是国家职责表达；不得继承上一款突发事件应急条件。 |
| 54 | `external-audit-ff80818185567186018562ddd6a70690-a15-p1-root-59` | corrected | high | 主体是县级以上野生动物保护主管部门；删除跨款应急条件，保留两项并列职责。 |
| 55 | `external-audit-ff80818185567186018562ddd6a70690-a15-p2-root-60` | corrected | high | 义务主体是收容救护机构；实际需要是适用前提，不能继承上一款突发事件条件。 |
| 56 | `external-audit-ff80818185567186018562ddd6a70690-a15-p3-root-61` | corrected | high | 禁止性规则未限定仅适用于收容救护机构，主体宜保留未标明；删除跨款应急条件。 |
| 57 | `external-audit-ff80818185567186018562ddd6a70690-a16-p0-root-62` | corrected | high | 这是法律适用指引，不是程序或“法律”主体的行为；保留适用事项作为范围条件。 |
| 58 | `external-audit-ff80818185567186018562ddd6a70690-a17-p0-root-63` | corrected | high | 国家保护政策表达可保留other；删除条号及整句自我条件。 |
| 59 | `external-audit-ff80818185567186018562ddd6a70690-a17-p1-root-64` | corrected | high | 主体是国务院野生动物保护主管部门；上一款政策不是条件，三项职责完整。 |
| 60 | `external-audit-ff80818185567186018562ddd6a70690-a18-p0-root-65` | corrected | high | 原动作完整，但“根据实际情况和需要”是采取措施的适用前提，应进入conditions。 |
| 61 | `external-audit-ff80818185567186018562ddd6a70690-a18-p1-root-66` | corrected | high | 权限主体和两项前提正确；保障安全目的是法律效果/目的，不应混入action_key。 |
| 62 | `external-audit-ff80818185567186018562ddd6a70690-a18-p1-root-67` | corrected | high | 处理综合利用义务承接种群调控猎捕；条内未明示执行主体，保留未标明，条件去掉整句自我重复。 |
| 63 | `external-audit-ff80818185567186018562ddd6a70690-a18-p1-root-68` | corrected | high | 具体办法制定是法定义务，主体应具体为国务院野生动物保护主管部门；继承种群调控范围而非整句条件。 |
| 64 | `external-audit-ff80818185567186018562ddd6a70690-a19-p0-root-69` | corrected | high | 补偿义务主体是当地人民政府；受害人员不是义务主体，触发原因和损失结果是条件。 |
| 65 | `external-audit-ff80818185567186018562ddd6a70690-a19-p0-root-70` | corrected | high | 这是补偿具体办法制定义务，不是other；继承root-69的补偿事项而非其条件。 |
| 66 | `external-audit-ff80818185567186018562ddd6a70690-a19-p0-root-71` | corrected | high | 保险推动权限独立于补偿义务，不得继承上一句补偿条件。 |
| 67 | `external-audit-ff80818185567186018562ddd6a70690-a19-p1-root-72` | corrected | high | 补助主体是中央财政，不是地方人民政府；地方措施与补偿经费是补助范围条件。 |
| 68 | `external-audit-ff80818185567186018562ddd6a70690-a19-p1-root-73` | corrected | high | 办法制定主体应具体为国务院财政部门；继承上一款补助事项而非其整句条件。 |
| 69 | `external-audit-ff80818185567186018562ddd6a70690-a19-p2-root-74` | corrected | medium | 这是紧急避险致害的免责法律效果，不是“法律”主体的行为；两个要件须同时保留。 |
| 70 | `external-audit-ff80818185567186018562ddd6a70690-a20-p0-root-75` | corrected | high | 禁止动作与空间/时间条件正确；例外必须完整保留“法律法规另有规定的除外”，不得混入action_key。 |
| 71 | `external-audit-ff80818185567186018562ddd6a70690-a20-p1-root-76` | confirmed_correct | high | 迁徙洄游期间、前款规定区域外通道的范围条件、禁止猎捕并严格限制其他活动的动作、继承root-75及未标明主体均正确。 |
| 72 | `external-audit-ff80818185567186018562ddd6a70690-a20-p1-root-77` | corrected | high | 义务主体是人民政府或者其主管部门，不能仅标部门；迁徙期间条件只约束root-76，不约束本款。 |
| 73 | `external-audit-ff80818185567186018562ddd6a70690-a21-p0-root-78` | confirmed_correct | high | 禁止猎捕、杀害国家重点保护野生动物；未明示主体、禁止模态、一般阶段及空条件/例外均正确。 |
| 74 | `external-audit-ff80818185567186018562ddd6a70690-a21-p1-root-79` | corrected | high | 申请义务主体是猎捕申请人，不是国家；特殊原因和一级保护动物需要是累积条件。 |
| 75 | `external-audit-ff80818185567186018562ddd6a70690-a21-p1-root-80` | corrected | high | 申请主体是猎捕申请人；本分句针对二级保护动物，不能误标国家。 |
| 76 | `external-audit-ff80818185567186018562ddd6a70690-a22-p0-root-81` | corrected | high | 义务主体是猎捕者；原适用动物范围条件正确，动作完整。 |
| 77 | `external-audit-ff80818185567186018562ddd6a70690-a23-p0-root-82` | corrected | high | 主体是猎捕者，不是未标明；动作完整，无额外条件。 |
| 78 | `external-audit-ff80818185567186018562ddd6a70690-a23-p0-root-83` | corrected | high | 备案主体承接猎捕者；作业完成时间条件与继承关系正确。 |
| 79 | `external-audit-ff80818185567186018562ddd6a70690-a23-p0-root-84` | corrected | high | 这是猎捕管理具体办法制定义务，不是other；作业完成条件只约束备案，不约束办法制定。 |
| 80 | `external-audit-ff80818185567186018562ddd6a70690-a23-p0-root-85` | corrected | high | “应当由专业机构和人员承担”的义务主体是专业机构和人员，不是国家；不得继承作业完成条件。 |
| 81 | `external-audit-ff80818185567186018562ddd6a70690-a23-p0-root-86` | corrected | high | 许可主体是有条件的地方的专业机构，不是国家；两个范围条件应保留。 |
| 82 | `external-audit-ff80818185567186018562ddd6a70690-a23-p1-root-87` | corrected | high | 义务主体是持枪猎捕者，不是国家；条件和动作完整。 |
| 83 | `external-audit-ff80818185567186018562ddd6a70690-a24-p0-root-88` | corrected | high | 工具禁止动作完整；但书应完整进入exceptions，删除自引用inherited_from。 |
| 84 | `external-audit-ff80818185567186018562ddd6a70690-a24-p0-root-89` | corrected | high | 方法禁止与root-88不同，保留独立实例；动作去掉但书，例外完整保留并删除对root-88的继承。 |
| 85 | `external-audit-ff80818185567186018562ddd6a70690-a24-p1-root-90` | corrected | high | 这是地方政府的法定制定公布义务，不是禁止模态；主体应具体，并继承前款工具方法禁令范围。 |
| 86 | `external-audit-ff80818185567186018562ddd6a70690-a25-p0-root-91` | corrected | high | 分类分级管理是制度性规则，未明示义务主体；删除条号。 |
| 87 | `external-audit-ff80818185567186018562ddd6a70690-a25-p0-root-92` | corrected | high | 国家支持职责可保留other；删除整句自我条件。 |
| 88 | `external-audit-ff80818185567186018562ddd6a70690-a25-p1-root-93` | corrected | high | 许可制度宣告没有明定义务主体；删除误继承的科研支持条件。 |
| 89 | `external-audit-ff80818185567186018562ddd6a70690-a25-p1-root-94` | corrected | high | 义务主体是人工繁育者，不是国家；但书是审批机关例外，应从动作移入exceptions。 |
| 90 | `external-audit-ff80818185567186018562ddd6a70690-a25-p2-root-95` | corrected | high | 备案主体是人工繁育者，不是国家；原适用条件正确。 |
| 91 | `external-audit-ff80818185567186018562ddd6a70690-a25-p3-root-96` | corrected | high | 本款适用于所有人工繁育野生动物，不是仅有重要生态、科学、社会价值的陆生野生动物；删除误继承条件。 |
| 92 | `external-audit-ff80818185567186018562ddd6a70690-a25-p3-root-97` | corrected | high | 野外种源是人工繁育子代义务的例外情形；继承root-96并保留目的与确需条件。 |
| 93 | `external-audit-ff80818185567186018562ddd6a70690-a25-p4-root-98` | corrected | high | 定义没有义务主体，不能标国家；删除“本法所称”及整句自我条件。 |
| 94 | `external-audit-ff80818185567186018562ddd6a70690-a25-p5-root-99` | corrected | high | 办法制定是法定义务，不是other；删除整句自我条件。 |
| 95 | `external-audit-ff80818185567186018562ddd6a70690-a26-p0-root-100` | corrected | medium | 本行承载所有正向作为义务，主体是人工繁育者；原动作仅截取目的且自引用/跨行继承错误。 |
| 96 | `external-audit-ff80818185567186018562ddd6a70690-a26-p0-root-101` | corrected | high | 本行只承载两项禁止，后续确保空间、设施、防疫是正向义务，已归root-100；删除自引用和跨行继承。 |
| 97 | `external-audit-ff80818185567186018562ddd6a70690-a26-p0-root-102` | corrected | high | 禁止虐待主体是人工繁育者；删除自引用及与root-100/101的错误串联继承。 |
| 98 | `external-audit-ff80818185567186018562ddd6a70690-a26-p1-root-103` | corrected | high | 许可主体和动作正确，但遗漏“根据保护需要”的权限条件。 |
| 99 | `external-audit-ff80818185567186018562ddd6a70690-a26-p2-root-104` | corrected | high | 这是放归野外环境的法律适用指引，不是部门程序；主体为人工繁育者并继承前款排除范围。 |
| 100 | `external-audit-ff80818185567186018562ddd6a70690-a27-p0-root-105` | corrected | high | 义务主体由“人工繁育野生动物”语境确定为人工繁育者，不是未标明；动作和条件正确。 |

## 七、结论

100条全覆盖：confirmed_correct 2，corrected 97，rejected 1，needs_legal_review 0。全部原引文准确、无表格问题；主要缺陷在主体、条件/例外、动作与效果边界、阶段及继承关系。
