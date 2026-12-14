# norm-c266 规范实例逐条复核报告

## 一、范围、依据与版本边界

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c266.jsonl` 全部 **100** 个实例，norm_id 唯一且顺序完整；其中《中华人民共和国立法法》2015年文本第95—105条55个实例，2023年修正文本第1—17条45个实例。
- 原文依据：逐条核对 `data/normalized/legislation-law-2015.json`、`data/normalized/legislation-law-2023.json`，并逐条定位 `data/semantic/inventory_v2.json` 的 template、applicability、span、inherited_from、table。compact 切片与 inventory 的模态、主体、动作、阶段、时间、继承字段逐项一致。
- 程序校验：**100/100** 原 quote 均为对应 normalized 条文的连续子串，且与 inventory span.quote 逐字一致；全部 `region=main`、`table={}`；两部法在 inventory 中 `skipped_fragments=0`。因此无表格元数据修正，也无附件/附表碎片恢复。
- 交叉材料：已读取 `reviews/legal-experts/major-defects.md/json` 与 `reviews/legal-experts/skipped-fragments.md/json`。REP-0001 不在本片；REP-0019 针对2023年第111条，不在本片，但其“审查对象冒充主体、根据/并残片、需要误作义务、备案审查阶段缺失”的同型风险已按第95—102条逐项核对。skipped-fragments 报告未列出本片两部法。
- 版本边界：2015年文本元数据为 `official_status=已修改`，2023年文本为 `official_status=有效`。本轮只复核仓内对应版本，不用2023年修正内容倒灌2015年条文；第105条按2015年文本保留“2000年7月1日”。
- 官方法源：2015年文本 [国家法律法规数据库《中华人民共和国立法法》](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E7%AB%8B%E6%B3%95%E6%B3%95&id=2c909fdd678bf17901678bf783fc0767)；2023年文本 [国家法律法规数据库《中华人民共和国立法法》](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E7%AB%8B%E6%B3%95%E6%B3%95&id=ff808181865edc140186d9d6f1cb2503)。URL 均取自 normalized 的 `source.detail_url`。
- 只写本报告及同名 JSONL；未修改 inventory、黄金集、源码、normalized 原文或 Lean 文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 98 |
| rejected | 2 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 84 |
| medium | 16 |
| low | 0 |

修正字段分布（同一实例可计多字段；按原 inventory 字段比较）：

| 字段 | 修正数 |
|---|---:|
| modality | 39 |
| actor_role | 86 |
| action_key | 68 |
| consequence | 6 |
| stage | 49 |
| priority | 1 |
| conditions | 82 |
| exceptions | 4 |
| time_scope | 17 |
| inherited_from | 48 |
| quote | 6 |
| table | 0 |

本片没有完整满足全部字段的 `confirmed_correct` 实例：即使原模态、主体或动作局部正确，也在条件、阶段、继承、动作残片或主体范围上存在实质缺陷。

## 三、主要复核结论

1. **第95条裁决链恢复为三个不同动作。** 第（二）项原第一实例只是“适用地方性法规的”条件残片；现恢复为国务院提出意见，第3、4号实例分别承载决定适用地方性法规和提请全国人大常委会裁决两个分支。第4号主体由“部门”改为国务院，并扩展引文以覆盖主语来源。
2. **第96—97条区分程序引领句、触发事由与权限分项。** 第96条主干及五个事由均以“有关机关”为主体、以第九十七条权限为后果；第97条纯列表标题拒绝，七个分项分别恢复全国人大、全国人大常委会、国务院、省级人大、地方人大常委会、省级政府和授权机关的权限。
3. **第98条备案义务不再以法规文本为主体。** 补全自治条例、单行条例和规章，恢复制定/报送机关，区分接收机关与报送主体，并把“公布后的三十日内”完整继承到各备案分项。
4. **第99—102条统一进入 record_review。** 第99条要求主体和建议主体名单补全，工作机构分送/研究/送审从提案权限中分离；第100条恢复法律委员会、制定机关和审查机构的真实主体，区分审查意见、反馈、审查终止效果和撤销议案；第101条公开权限继承反馈规则；第102条改为审查程序制定权限。
5. **第103—105条纠正法源/对象冒充主体。** 军事法规制定权、军事规章制定权、内部实施效果和办法制定权分别建模；两高司法解释义务、备案和两高以外机关禁止解释分别成例；施行日期改为 effect。
6. **2023年第1—17条清理整句动作与残片。** 第3—9条义务主体补为“立法主体”；第10条国家立法权、基本法律制定权、其他法律制定权、闭会期间修改禁止和授权制定相关法律分别建模；第11条十一项法律保留均继承主干；第12条授权决定权与国务院制定行政法规权限分离。
7. **第13条第二个“应当”不是独立义务。** root-33 只是授权决定必须写明的“被授权机关实施授权决定应当遵循的原则”，已拒绝并并入 root-32；期限上限、报告义务和继续授权意见分别继承授权决定主干，不再错误串联。
8. **第14—17条区分义务、效果、许可和提案程序。** 条件成熟时制定法律为 duty，法律制定后授权终止为 effect，转授禁止、暂时调整/停止适用授权、延长授权或恢复施行、主席团及各提案主体权限均按原文重建。

## 四、拆分、合并与拒绝

### 4.1 拆分

- 第95条第（二）项：同一段三个规范由现有第2—4号实例承载，分别为“提出意见—决定适用地方性法规—提请全国人大常委会裁决”；第3、4项是择一分支，不相互继承。
- 第99条第一款：第36号实例的“提出审查要求”与“常委会工作机构分送有关专门委员会审查”主体不同，已在 consequence 中分离，并标记工程上应进一步拆成两条；本轮保持100行输入映射，不新增 norm_id。
- 第100条：第39、40号实例为两种审查意见路径，第41号实例为制定机关反馈，第42号实例为审查终止效果，第43号实例为不予修改后的撤销议案，均保持独立实例。
- 第12条：第85号实例为授权决定权，第86号实例为国务院制定行政法规权限；第13条期限、报告、继续授权意见分为第89—91号实例；第16条及时修改与延长/恢复分为第97、98号实例。

### 4.2 合并

- 第88号实例 `legislation-law-2023-a13-p0-root-33` → 第87号实例 `legislation-law-2023-a13-p0-root-32`：第二个“应当”修饰授权决定应写明的原则，不是被授权机关独立义务。
- 第13号实例 `legislation-law-2015-a97-p0-root-252` 是纯列表标题，拒绝后由第14—24号实例分别承载，不把标题重复作为各分项条件。

### 4.3 拒绝

- 第13项 `legislation-law-2015-a97-p0-root-252`：“改变或者撤销……的权限是：”只是列表标题，未指定独立主体或具体权限动作；七项权限已由 norm_id 尾号253—263的11个实例分别承载，拒绝独立成例，避免与分项重复。
- 第88项 `legislation-law-2023-a13-p0-root-33`：同句第二个“应当”只修饰“被授权机关实施授权决定应当遵循的原则”，是授权决定必须写明的内容，并非被授权机关的独立义务；action_key“遵循的原则等”是无独立规范内容的残片，应并入第87号实例。

## 五、引文扩展与继承清理

- corrected_quote 非空 **6** 条：第4、30、52、71、91、98项。扩展内容均为对应 normalized 条文的连续段落，用于覆盖原 span 之外但实际决定主体/分支的前句，不是拼接引文。
- 删除自引用：第87号实例原 `inherited_from` 指向自身，现清空。
- 纠正错误继承：第89号实例改接第87号实例，不再继承已拒绝的第88号实例；第90号实例同样改接授权决定主干；第91号实例继承报告义务；第98号实例继承第96号授权试验主干，不串行继承第97号修改义务。
- 补全实际继承：第3、4号实例继承第2号国务院意见规则；第8—12号继承第7号改变/撤销引领句；第15、17、18、24号继承同项首句主体；第26—35号按款/项继承第25号备案主干；第40—45号按审查路径继承；第63、65、71、74—86、93、95、97、98号按实际上下文继承。

## 六、需统一口径但无需法律仲裁的事项

- 本片 `needs_legal_review=0`。medium 项主要涉及法条未逐字明示的主体概括或阶段命名，不是条文含义不明。
- 备案义务主体：第25、26、31、32、34、35号按“制定机关/报送机关”职能恢复；若项目实行“仅允许条文明示主体”的保守政策，可统一改为“未标明”，但不得继续把法规文本或接收机关当主体。
- 立法原则义务主体：第59—67号使用“立法主体”这一概括角色；若角色枚举不允许，应扩充角色表，而不是保留“未标明”或把“法律”当主体。
- 阶段口径：第95—96条使用 decision，第98—102条及第104条备案实例使用 record_review；第103—105条及一般立法权限/原则使用 general。建议项目固化该口径，避免把备案审查退回 general。
- 第42号审查终止效果按条文展开为全国人大法律委员会、有关专门委员会和常委会工作机构，不另设抽象的“审查机关”角色。

## 七、100条逐条覆盖索引

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后语义/处理 |
|---:|---|---|---|---|---|
| 1 | `legislation-law-2015-a95-p1-一-240` | legislation-law-2015 / 95 | corrected | high | power / 制定机关 / 对新的一般规定与旧的特别规定之间的不一致作出裁决 |
| 2 | `legislation-law-2015-a95-p2-二-241` | legislation-law-2015 / 95 | corrected | high | procedure / 国务院 / 提出地方性法规与部门规章适用不一致的处理意见 |
| 3 | `legislation-law-2015-a95-p2-二-242` | legislation-law-2015 / 95 | corrected | high | duty / 国务院 / 决定在该地方适用地方性法规的规定；继承=legislation-law-2015-a95-p2-二-241 |
| 4 | `legislation-law-2015-a95-p2-二-243` | legislation-law-2015 / 95 | corrected | high | duty / 国务院 / 提请全国人民代表大会常务委员会裁决；继承=legislation-law-2015-a95-p2-二-241；扩展quote |
| 5 | `legislation-law-2015-a95-p3-三-244` | legislation-law-2015 / 95 | corrected | high | power / 国务院 / 对部门规章之间、部门规章与地方政府规章之间对同一事项的规定不一致作出裁决 |
| 6 | `legislation-law-2015-a95-p4-root-245` | legislation-law-2015 / 95 | corrected | high | power / 全国人民代表大会常务委员会 / 对根据授权制定的法规与法律规定的不一致作出裁决 |
| 7 | `legislation-law-2015-a96-p0-root-246` | legislation-law-2015 / 96 | corrected | high | procedure / 有关机关 / 依照本法第九十七条规定的权限予以改变或者撤销 |
| 8 | `legislation-law-2015-a96-p1-一-247` | legislation-law-2015 / 96 | corrected | high | procedure / 有关机关 / 依照本法第九十七条规定的权限予以改变或者撤销；继承=legislation-law-2015-a96-p0-root-246 |
| 9 | `legislation-law-2015-a96-p2-二-248` | legislation-law-2015 / 96 | corrected | high | procedure / 有关机关 / 依照本法第九十七条规定的权限予以改变或者撤销；继承=legislation-law-2015-a96-p0-root-246 |
| 10 | `legislation-law-2015-a96-p3-三-249` | legislation-law-2015 / 96 | corrected | high | procedure / 有关机关 / 依照本法第九十七条规定的权限予以改变或者撤销；继承=legislation-law-2015-a96-p0-root-246 |
| 11 | `legislation-law-2015-a96-p4-四-250` | legislation-law-2015 / 96 | corrected | high | procedure / 有关机关 / 依照本法第九十七条规定的权限予以改变或者撤销；继承=legislation-law-2015-a96-p0-root-246 |
| 12 | `legislation-law-2015-a96-p5-五-251` | legislation-law-2015 / 96 | corrected | high | procedure / 有关机关 / 依照本法第九十七条规定的权限予以改变或者撤销；继承=legislation-law-2015-a96-p0-root-246 |
| 13 | `legislation-law-2015-a97-p0-root-252` | legislation-law-2015 / 97 | rejected | high | 拒绝：“改变或者撤销……的权限是：”只是列表标题，未指定独立主体或具体权限动作；七项权限已由 norm_id 尾号253—263的11个实例分别承载，拒绝独立成例，避免与分项重复。 |
| 14 | `legislation-law-2015-a97-p1-一-253` | legislation-law-2015 / 97 | corrected | high | right / 全国人民代表大会 / 改变或者撤销它的常务委员会制定的不适当的法律 |
| 15 | `legislation-law-2015-a97-p1-一-254` | legislation-law-2015 / 97 | corrected | high | right / 全国人民代表大会 / 撤销全国人民代表大会常务委员会批准的违背宪法和本法第七十五条第二款规定的自治条例和单行条例；继承=legislation-law-2015-a97-p1-一-253 |
| 16 | `legislation-law-2015-a97-p2-二-255` | legislation-law-2015 / 97 | corrected | high | right / 全国人民代表大会常务委员会 / 撤销同宪法和法律相抵触的行政法规 |
| 17 | `legislation-law-2015-a97-p2-二-256` | legislation-law-2015 / 97 | corrected | high | right / 全国人民代表大会常务委员会 / 撤销同宪法、法律和行政法规相抵触的地方性法规；继承=legislation-law-2015-a97-p2-二-255 |
| 18 | `legislation-law-2015-a97-p2-二-257` | legislation-law-2015 / 97 | corrected | high | right / 全国人民代表大会常务委员会 / 撤销省、自治区、直辖市的人民代表大会常务委员会批准的违背宪法和本法第七十五条第二款规定的自治条例和单行条例；继承=legislation-law-2015-a97-p2-二-255 |
| 19 | `legislation-law-2015-a97-p3-三-258` | legislation-law-2015 / 97 | corrected | high | right / 国务院 / 改变或者撤销不适当的部门规章和地方政府规章 |
| 20 | `legislation-law-2015-a97-p4-四-259` | legislation-law-2015 / 97 | corrected | high | right / 省、自治区、直辖市的人民代表大会 / 改变或者撤销它的常务委员会制定的和批准的不适当的地方性法规 |
| 21 | `legislation-law-2015-a97-p5-五-260` | legislation-law-2015 / 97 | corrected | high | right / 地方人民代表大会常务委员会 / 撤销本级人民政府制定的不适当的规章 |
| 22 | `legislation-law-2015-a97-p6-六-261` | legislation-law-2015 / 97 | corrected | high | right / 省、自治区的人民政府 / 改变或者撤销下一级人民政府制定的不适当的规章 |
| 23 | `legislation-law-2015-a97-p7-七-262` | legislation-law-2015 / 97 | corrected | high | right / 授权机关 / 撤销被授权机关制定的超越授权范围或者违背授权目的的法规 |
| 24 | `legislation-law-2015-a97-p7-七-263` | legislation-law-2015 / 97 | corrected | high | permission / 授权机关 / 撤销授权；继承=legislation-law-2015-a97-p7-七-262 |
| 25 | `legislation-law-2015-a98-p0-root-264` | legislation-law-2015 / 98 | corrected | medium | duty / 行政法规、地方性法规、自治条例和单行条例、规章的制定机关 / 在公布后的三十日内依照下列规定报有关机关备案；time_scope=公布后的三十日内 |
| 26 | `legislation-law-2015-a98-p1-一-265` | legislation-law-2015 / 98 | corrected | medium | duty / 国务院 / 将行政法规报全国人民代表大会常务委员会备案；time_scope=公布后的三十日内；继承=legislation-law-2015-a98-p0-root-264 |
| 27 | `legislation-law-2015-a98-p2-二-266` | legislation-law-2015 / 98 | corrected | high | duty / 省、自治区、直辖市的人民代表大会及其常务委员会 / 将制定的地方性法规报全国人民代表大会常务委员会和国务院备案；time_scope=公布后的三十日内；继承=legislation-law-2015-a98-p0-root-264 |
| 28 | `legislation-law-2015-a98-p2-二-267` | legislation-law-2015 / 98 | corrected | high | duty / 省、自治区的人民代表大会常务委员会 / 将设区的市、自治州的人民代表大会及其常务委员会制定的地方性法规报全国人民代表大会常务委员会和国务院备案；time_scope=公布后的三十日内；继承=legislation-law-2015-a98-p0-root-264 |
| 29 | `legislation-law-2015-a98-p3-三-268` | legislation-law-2015 / 98 | corrected | high | duty / 省、自治区、直辖市的人民代表大会常务委员会 / 将自治州、自治县的人民代表大会制定的自治条例和单行条例报全国人民代表大会常务委员会和国务院备案；time_scope=公布后的三十日内；继承=legislation-law-2015-a98-p0-root-264 |
| 30 | `legislation-law-2015-a98-p3-三-269` | legislation-law-2015 / 98 | corrected | high | duty / 省、自治区、直辖市的人民代表大会常务委员会 / 说明对法律、行政法规、地方性法规作出变通的情况；time_scope=报送备案时；继承=legislation-law-2015-a98-p3-三-268；扩展quote |
| 31 | `legislation-law-2015-a98-p4-四-270` | legislation-law-2015 / 98 | corrected | medium | duty / 国务院部门和地方人民政府 / 将部门规章和地方政府规章报国务院备案；time_scope=公布后的三十日内；继承=legislation-law-2015-a98-p0-root-264 |
| 32 | `legislation-law-2015-a98-p4-四-271` | legislation-law-2015 / 98 | corrected | medium | duty / 地方人民政府 / 将地方政府规章同时报本级人民代表大会常务委员会备案；time_scope=公布后的三十日内；继承=legislation-law-2015-a98-p0-root-264 |
| 33 | `legislation-law-2015-a98-p4-四-272` | legislation-law-2015 / 98 | corrected | high | duty / 设区的市、自治州的人民政府 / 将制定的规章同时报省、自治区的人民代表大会常务委员会和人民政府备案；time_scope=公布后的三十日内；继承=legislation-law-2015-a98-p0-root-264 |
| 34 | `legislation-law-2015-a98-p5-五-273` | legislation-law-2015 / 98 | corrected | medium | duty / 根据授权制定法规的机关 / 将根据授权制定的法规报授权决定规定的机关备案；time_scope=公布后的三十日内；继承=legislation-law-2015-a98-p0-root-264 |
| 35 | `legislation-law-2015-a98-p5-五-274` | legislation-law-2015 / 98 | corrected | medium | duty / 经济特区法规的制定机关 / 说明对法律、行政法规、地方性法规作出变通的情况；time_scope=报送备案时；继承=legislation-law-2015-a98-p5-五-273 |
| 36 | `legislation-law-2015-a99-p0-root-275` | legislation-law-2015 / 99 | corrected | high | permission / 国务院、中央军事委员会、最高人民法院、最高人民检察院和各省、自治区、直辖市的人民代表大会常务委员会 / 向全国人民代表大会常务委员会书面提出进行审查的要求 |
| 37 | `legislation-law-2015-a99-p1-root-276` | legislation-law-2015 / 99 | corrected | high | permission / 前款规定以外的其他国家机关和社会团体、企业事业组织以及公民 / 向全国人民代表大会常务委员会书面提出进行审查的建议；继承=legislation-law-2015-a99-p0-root-275 |
| 38 | `legislation-law-2015-a99-p2-root-277` | legislation-law-2015 / 99 | corrected | high | permission / 有关的专门委员会和常务委员会工作机构 / 对报送备案的规范性文件进行主动审查 |
| 39 | `legislation-law-2015-a100-p0-root-278` | legislation-law-2015 / 100 | corrected | high | permission / 全国人民代表大会专门委员会、常务委员会工作机构 / 向制定机关提出书面审查意见、研究意见 |
| 40 | `legislation-law-2015-a100-p0-root-279` | legislation-law-2015 / 100 | corrected | high | permission / 法律委员会与有关的专门委员会、常务委员会工作机构 / 召开联合审查会议，要求制定机关到会说明情况，再向制定机关提出书面审查意见；继承=legislation-law-2015-a100-p0-root-278 |
| 41 | `legislation-law-2015-a100-p0-root-280` | legislation-law-2015 / 100 | corrected | high | duty / 制定机关 / 在两个月内研究提出是否修改的意见，并向全国人民代表大会法律委员会和有关的专门委员会或者常务委员会工作机构反馈；time_scope=两个月内；继承=legislation-law-2015-a100-p0-root-278,legislation-law-2015-a100-p0-root-279 |
| 42 | `legislation-law-2015-a100-p1-root-281` | legislation-law-2015 / 100 | corrected | high | effect / 全国人民代表大会法律委员会、有关的专门委员会、常务委员会工作机构 / 审查终止；继承=legislation-law-2015-a100-p0-root-278,legislation-law-2015-a100-p0-root-279 |
| 43 | `legislation-law-2015-a100-p2-root-282` | legislation-law-2015 / 100 | corrected | high | duty / 全国人民代表大会法律委员会、有关的专门委员会、常务委员会工作机构 / 向委员长会议提出予以撤销的议案、建议；继承=legislation-law-2015-a100-p0-root-278 |
| 44 | `legislation-law-2015-a101-p0-root-283` | legislation-law-2015 / 101 | corrected | high | duty / 全国人民代表大会有关的专门委员会和常务委员会工作机构 / 按照规定要求将审查、研究情况向提出审查建议的国家机关、社会团体、企业事业组织以及公民反馈 |
| 45 | `legislation-law-2015-a101-p0-root-284` | legislation-law-2015 / 101 | corrected | high | permission / 全国人民代表大会有关的专门委员会和常务委员会工作机构 / 向社会公开；继承=legislation-law-2015-a101-p0-root-283 |
| 46 | `legislation-law-2015-a102-p0-root-285` | legislation-law-2015 / 102 | corrected | high | power / 其他接受备案的机关 / 规定对报送备案的地方性法规、自治条例和单行条例、规章的审查程序 |
| 47 | `legislation-law-2015-a103-p0-root-286` | legislation-law-2015 / 103 | corrected | high | power / 中央军事委员会 / 根据宪法和法律制定军事法规 |
| 48 | `legislation-law-2015-a103-p1-root-287` | legislation-law-2015 / 103 | corrected | high | permission / 中央军事委员会各总部、军兵种、军区、中国人民武装警察部队 / 根据法律和中央军事委员会的军事法规、决定、命令在其权限范围内制定军事规章 |
| 49 | `legislation-law-2015-a103-p2-root-288` | legislation-law-2015 / 103 | corrected | high | effect / 军事法规、军事规章 / 在武装力量内部实施 |
| 50 | `legislation-law-2015-a103-p3-root-289` | legislation-law-2015 / 103 | corrected | high | power / 中央军事委员会 / 依照本法规定的原则规定军事法规、军事规章的制定、修改和废止办法 |
| 51 | `legislation-law-2015-a104-p0-root-290` | legislation-law-2015 / 104 | corrected | high | duty / 最高人民法院、最高人民检察院 / 主要针对具体的法律条文并符合立法的目的、原则和原意 |
| 52 | `legislation-law-2015-a104-p0-root-291` | legislation-law-2015 / 104 | corrected | high | duty / 最高人民法院、最高人民检察院 / 向全国人民代表大会常务委员会提出法律解释的要求或者提出制定、修改有关法律的议案；继承=legislation-law-2015-a104-p0-root-290；扩展quote |
| 53 | `legislation-law-2015-a104-p1-root-292` | legislation-law-2015 / 104 | corrected | high | duty / 最高人民法院、最高人民检察院 / 自公布之日起三十日内报全国人民代表大会常务委员会备案；time_scope=自公布之日起三十日内；继承=legislation-law-2015-a104-p0-root-290 |
| 54 | `legislation-law-2015-a104-p2-root-293` | legislation-law-2015 / 104 | corrected | high | prohibition / 最高人民法院、最高人民检察院以外的审判机关和检察机关 / 作出具体应用法律的解释 |
| 55 | `legislation-law-2015-a105-p0-root-294` | legislation-law-2015 / 105 | corrected | high | effect / 本法 / 自2000年7月1日起施行；time_scope=2000年7月1日起 |
| 56 | `legislation-law-2023-a1-p0-root-1` | legislation-law-2023 / 1 | corrected | medium | purpose / 全国人民代表大会 / 制定本法 |
| 57 | `legislation-law-2023-a2-p0-root-2` | legislation-law-2023 / 2 | corrected | high | procedure / 法律、行政法规、地方性法规、自治条例和单行条例的制定机关 / 适用本法 |
| 58 | `legislation-law-2023-a2-p1-root-3` | legislation-law-2023 / 2 | corrected | high | procedure / 国务院部门规章和地方政府规章的制定机关 / 依照本法的有关规定执行 |
| 59 | `legislation-law-2023-a3-p0-root-4` | legislation-law-2023 / 3 | corrected | medium | duty / 立法主体 / 坚持中国共产党的领导，坚持以马克思列宁主义、毛泽东思想、邓小平理论、“三个代表”重要思想、科学发展观、习近平新时代中国特色社会主义思想为指导，推进中国特色社会主义法治体系建设，保障在法治轨道上全面建设社会主义现代化国家 |
| 60 | `legislation-law-2023-a4-p0-root-5` | legislation-law-2023 / 4 | corrected | medium | duty / 立法主体 / 坚持以经济建设为中心，坚持改革开放，贯彻新发展理念，保障以中国式现代化全面推进中华民族伟大复兴 |
| 61 | `legislation-law-2023-a5-p0-root-6` | legislation-law-2023 / 5 | corrected | medium | duty / 立法主体 / 符合宪法的规定、原则和精神，依照法定的权限和程序，从国家整体利益出发，维护社会主义法制的统一、尊严、权威 |
| 62 | `legislation-law-2023-a6-p0-root-7` | legislation-law-2023 / 6 | corrected | medium | duty / 立法主体 / 坚持和发展全过程人民民主，尊重和保障人权，保障和促进社会公平正义 |
| 63 | `legislation-law-2023-a6-p1-root-8` | legislation-law-2023 / 6 | corrected | medium | duty / 立法主体 / 体现人民的意志，发扬社会主义民主，坚持立法公开，保障人民通过多种途径参与立法活动；继承=legislation-law-2023-a6-p0-root-7 |
| 64 | `legislation-law-2023-a7-p0-root-9` | legislation-law-2023 / 7 | corrected | medium | duty / 立法主体 / 从实际出发，适应经济社会发展和全面深化改革的要求，科学合理地规定公民、法人和其他组织的权利与义务、国家机关的权力与责任 |
| 65 | `legislation-law-2023-a7-p1-root-10` | legislation-law-2023 / 7 | corrected | medium | duty / 立法主体 / 使法律规范明确、具体，具有针对性和可执行性；继承=legislation-law-2023-a7-p0-root-9 |
| 66 | `legislation-law-2023-a8-p0-root-11` | legislation-law-2023 / 8 | corrected | medium | duty / 立法主体 / 倡导和弘扬社会主义核心价值观，坚持依法治国和以德治国相结合，铸牢中华民族共同体意识，推动社会主义精神文明建设 |
| 67 | `legislation-law-2023-a9-p0-root-12` | legislation-law-2023 / 9 | corrected | medium | duty / 立法主体 / 适应改革需要，坚持在法治下推进改革和在改革中完善法治相统一，引导、推动、规范、保障相关改革，发挥法治在国家治理体系和治理能力现代化中的重要作用 |
| 68 | `legislation-law-2023-a10-p0-root-13` | legislation-law-2023 / 10 | corrected | high | power / 全国人民代表大会和全国人民代表大会常务委员会 / 根据宪法规定行使国家立法权 |
| 69 | `legislation-law-2023-a10-p1-root-14` | legislation-law-2023 / 10 | corrected | high | power / 全国人民代表大会 / 制定和修改刑事、民事、国家机构的和其他的基本法律 |
| 70 | `legislation-law-2023-a10-p2-root-15` | legislation-law-2023 / 10 | corrected | high | power / 全国人民代表大会常务委员会 / 制定和修改除应当由全国人民代表大会制定的法律以外的其他法律 |
| 71 | `legislation-law-2023-a10-p2-root-16` | legislation-law-2023 / 10 | corrected | high | prohibition / 全国人民代表大会常务委员会 / 对全国人民代表大会制定的法律进行部分补充和修改时同该法律的基本原则相抵触；time_scope=全国人民代表大会闭会期间；继承=legislation-law-2023-a10-p2-root-15；扩展quote |
| 72 | `legislation-law-2023-a10-p3-root-17` | legislation-law-2023 / 10 | corrected | high | permission / 全国人民代表大会 / 授权全国人民代表大会常务委员会制定相关法律 |
| 73 | `legislation-law-2023-a11-p0-root-18` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 对第十一条所列事项制定法律 |
| 74 | `legislation-law-2023-a11-p1-一-19` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就国家主权的事项制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 75 | `legislation-law-2023-a11-p2-二-20` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就各级人民代表大会、人民政府、监察委员会、人民法院和人民检察院的产生、组织和职权制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 76 | `legislation-law-2023-a11-p3-三-21` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就民族区域自治制度、特别行政区制度、基层群众自治制度制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 77 | `legislation-law-2023-a11-p4-四-22` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就犯罪和刑罚制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 78 | `legislation-law-2023-a11-p5-五-23` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就对公民政治权利的剥夺、限制人身自由的强制措施和处罚制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 79 | `legislation-law-2023-a11-p6-六-24` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就税种的设立、税率的确定和税收征收管理等税收基本制度制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 80 | `legislation-law-2023-a11-p7-七-25` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就对非国有财产的征收、征用制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 81 | `legislation-law-2023-a11-p8-八-26` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就民事基本制度制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 82 | `legislation-law-2023-a11-p9-九-27` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就基本经济制度以及财政、海关、金融和外贸的基本制度制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 83 | `legislation-law-2023-a11-p10-十-28` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就诉讼制度和仲裁基本制度制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 84 | `legislation-law-2023-a11-p11-十一-29` | legislation-law-2023 / 11 | corrected | high | power / 全国人民代表大会及其常务委员会 / 就必须由全国人民代表大会及其常务委员会制定法律的其他事项制定法律；继承=legislation-law-2023-a11-p0-root-18 |
| 85 | `legislation-law-2023-a12-p0-root-30` | legislation-law-2023 / 12 | corrected | high | power / 全国人民代表大会及其常务委员会 / 作出决定授权国务院 |
| 86 | `legislation-law-2023-a12-p0-root-31` | legislation-law-2023 / 12 | corrected | high | permission / 国务院 / 根据实际需要对其中的部分事项先制定行政法规；继承=legislation-law-2023-a12-p0-root-30 |
| 87 | `legislation-law-2023-a13-p0-root-32` | legislation-law-2023 / 13 | corrected | high | duty / 全国人民代表大会及其常务委员会 / 在授权决定中明确授权的目的、事项、范围、期限以及被授权机关实施授权决定应当遵循的原则 |
| 88 | `legislation-law-2023-a13-p0-root-33` | legislation-law-2023 / 13 | rejected | high | 拒绝：同句第二个“应当”只修饰“被授权机关实施授权决定应当遵循的原则”，是授权决定必须写明的内容，并非被授权机关的独立义务；action_key“遵循的原则等”是无独立规范内容的残片，应并入第87号实例。 |
| 89 | `legislation-law-2023-a13-p1-root-34` | legislation-law-2023 / 13 | corrected | high | prohibition / 全国人民代表大会及其常务委员会 / 将授权期限规定为超过五年；time_scope=五年；继承=legislation-law-2023-a13-p0-root-32 |
| 90 | `legislation-law-2023-a13-p2-root-35` | legislation-law-2023 / 13 | corrected | high | duty / 被授权机关 / 在授权期限届满的六个月以前向授权机关报告授权决定实施的情况，并提出是否需要制定有关法律的意见；time_scope=授权期限届满的六个月以前；继承=legislation-law-2023-a13-p0-root-32 |
| 91 | `legislation-law-2023-a13-p2-root-36` | legislation-law-2023 / 13 | corrected | high | permission / 被授权机关 / 提出需要继续授权的相关意见；继承=legislation-law-2023-a13-p2-root-35；扩展quote |
| 92 | `legislation-law-2023-a14-p0-root-37` | legislation-law-2023 / 14 | corrected | high | duty / 全国人民代表大会及其常务委员会 / 及时制定法律 |
| 93 | `legislation-law-2023-a14-p0-root-38` | legislation-law-2023 / 14 | corrected | high | effect / 相应立法事项的授权 / 终止；继承=legislation-law-2023-a14-p0-root-37 |
| 94 | `legislation-law-2023-a15-p0-root-39` | legislation-law-2023 / 15 | corrected | high | duty / 被授权机关 / 严格按照授权决定行使被授予的权力 |
| 95 | `legislation-law-2023-a15-p1-root-40` | legislation-law-2023 / 15 | corrected | high | prohibition / 被授权机关 / 将被授予的权力转授给其他机关；继承=legislation-law-2023-a15-p0-root-39 |
| 96 | `legislation-law-2023-a16-p0-root-41` | legislation-law-2023 / 16 | corrected | high | permission / 全国人民代表大会及其常务委员会 / 根据改革发展的需要决定就特定事项授权在规定期限和范围内暂时调整或者暂时停止适用法律的部分规定；time_scope=在规定期限和范围内 |
| 97 | `legislation-law-2023-a16-p1-root-42` | legislation-law-2023 / 16 | corrected | high | duty / 全国人民代表大会及其常务委员会 / 及时修改有关法律；继承=legislation-law-2023-a16-p0-root-41 |
| 98 | `legislation-law-2023-a16-p1-root-43` | legislation-law-2023 / 16 | corrected | high | permission / 全国人民代表大会及其常务委员会 / 延长授权的期限或者恢复施行有关法律规定；继承=legislation-law-2023-a16-p0-root-41；扩展quote |
| 99 | `legislation-law-2023-a17-p0-root-44` | legislation-law-2023 / 17 | corrected | high | permission / 全国人民代表大会主席团 / 向全国人民代表大会提出法律案 |
| 100 | `legislation-law-2023-a17-p1-root-45` | legislation-law-2023 / 17 | corrected | high | permission / 全国人民代表大会常务委员会、国务院、中央军事委员会、国家监察委员会、最高人民法院、最高人民检察院、全国人民代表大会各专门委员会 / 向全国人民代表大会提出法律案 |

## 八、与历史缺陷报告的交叉核对

- `major-defects.md/json` 的 REP-0001/REP-0019 口径强调：不得把法规文本或审查对象当行为主体，不得把“根据/并/需要”等条件残片当动作，备案审查必须使用专门阶段。本片第95—102条已按同一口径修正；第36号实例仍记录了一条需要工程进一步拆分的复合程序。
- `skipped-fragments.md/json` 的核心风险是附件/附表误隔离及表格规范丢失。本片100条全部为正文、空 table，且两部法 inventory skipped_fragments 均为0，故无需恢复碎片；该报告不改变本片逐条语义裁定。

## 九、置信度与限制

- quote、span、文档版本、官方 URL、模态/动作/条件中可直接由条文确定的部分：high。
- 需要从制定/报送职能推断主体，或需要概括“立法主体/审查机关”的部分：medium，并已在逐条证据中说明。
- 本轮仅基于仓内官方法源和两份专家报告，未访问外部网页，未修改任何禁区文件。
