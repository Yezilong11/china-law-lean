# norm-c220 规范实例复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c220.jsonl](<reviews/round2/norm-review/slices-compact/norm-c220.jsonl>) 全部 **100** 个实例，覆盖三部行政法规：
  - 《扫除文盲工作条例》第7—17条，34条；
  - 《行政区域边界争议处理条例》第1—22条，63条；
  - 《防止拆船污染环境管理条例》第1—3条，3条。
- 逐条比对对应 [normalized 文档](<data/normalized/>) 条文与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。100个 norm_id 均唯一并精确命中；切片字段与 inventory 一致。
- 100/100 原 quote 均为对应 normalized 条文的逐字连续子串，且与 inventory span 偏移吻合；本片全部 region=main、table={}。仅第100条因定义截取不完整而扩展 corrected_quote，扩展文本亦为连续子串。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片三部文档；本片仍按同一口径复核了对象/法源冒充主体、动作残片、整句自指条件、错误继承、责任条件串联和清单碎片。
- 三部文档在 inventory 中 skipped_fragments 均为0，无附件或表格误隔离恢复问题。
- 官方文本链接均取自 normalized 的 source.detail_url：
  - 扫除文盲工作条例：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f41585aaa22a1
  - 行政区域边界争议处理条例：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f4158ea5222c4
  - 防止拆船污染环境管理条例：https://flk.npc.gov.cn/detail?id=ff8080816f3cbb3c016f4159694422d7
- 未修改 inventory、黄金集、源码或 normalized 数据；仅输出本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 3 |
| corrected | 97 |
| rejected | 0 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 97 |
| medium | 3 |
| low | 0 |

97个 corrected 实例的字段修正数如下（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 47 |
| actor_role | 85 |
| action_key | 82 |
| stage | 21 |
| conditions | 85 |
| exceptions | 4 |
| time_scope | 14 |
| inherited_from | 47 |
| quote | 1 |
| consequence | 7 |
| priority | 5 |

所有非空 corrected_inherited_from 均指向 inventory 已存在的 norm_id，无自引用；97个修正模板ID均唯一。

## 三、主要缺陷与处理

1. **主体错配**：验收、发证、颁奖、解释、备案等条文的真实机关，以及被验收单位、责任人员、证据适用机关，被“政府”“国家”“企业”“组织”“人员”“法律”等泛称或对象替代，均按原文主语、被动句施事者或责任主体改正；原文未明示主体的，保留“未标明”而不臆造。
2. **模态与阶段**：应当/必须归duty，不得/不准/严禁归prohibition，可以归permission，起诉归right，解释及决定归power，生效/废止归effect，责任归liability，目的、定义、适用范围分别归purpose、definition、applicability；验收、备案、勘测、执行归execution，纠纷调查归investigation，协商失败后的处理归decision。
3. **动作与条件分离**：清除“第X条”“(一)”等序号污染和整句自指条件；把对象、触发行为、批准/受理状态、期限和地域条件放入applicability。第18、19条刑事责任不再继承前一档行政处分作为条件。
4. **例外与时间**：第12条三项资金渠道完整进入exceptions；第7条丧失学习能力、第3条海难事故冲滩进入exceptions。出生日期、材料形成时段与规范生效时段区别处理，避免把1981年办法发布日误作废止规范time_scope。
5. **继承与清单**：第7条脱盲标准、第8条验收发证、第10条禁止、第11—12条争议处理、第15—16条生效备案及第18—19条责任分句补足inherited_from。第4条三项界线和第7—8条证据清单不是噪声，保留为继承总括规则的范围/证据实例，未拒绝对待。
6. **拆分、合并与拒绝**：第8条考核与发证、第17条三项执行动作、第11—12条调解与决定含复合动作，受现有100行一一对应约束予以完整保留，并在evidence注明可工程上进一步拆分；第100条岸边拆船定义合并三种形态及例外，扩展quote。本片无纯结构噪声，故rejected=0；needs_legal_review=0。

## 四、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a7-p0-root-17` | 扫除文盲工作条例 / 7 | corrected | high | other / 脱盲公民 / 能够看懂浅显通俗的报刊、文章，能够记简单的帐目，能够书写简单的应用文 |
| 2 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a7-p1-root-18` | 扫除文盲工作条例 / 7 | corrected | high | duty / 省、自治区人民政府 / 根据前款规定制定脱盲标准 |
| 3 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a7-p2-root-19` | 扫除文盲工作条例 / 7 | corrected | high | other / 基本扫除文盲单位 / 非文盲人数在农村达到95%以上，在城镇达到98%以上 |
| 4 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a7-p2-root-20` | 扫除文盲工作条例 / 7 | corrected | high | other / 基本扫除文盲单位 / 复盲率低于5% |
| 5 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a7-p3-root-21` | 扫除文盲工作条例 / 7 | corrected | high | duty / 基本扫除文盲的单位 / 普及初等义务教育 |
| 6 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a8-p0-root-22` | 扫除文盲工作条例 / 8 | corrected | high | other / 未标明 / 实行验收制度 |
| 7 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a8-p0-root-23` | 扫除文盲工作条例 / 8 | corrected | high | duty / 所在乡(镇)人民政府、城市街道办事处或者同级企业、事业单位 / 组织扫除文盲学员考核，对达到脱盲标准者发给脱盲证书 |
| 8 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a8-p1-root-24` | 扫除文盲工作条例 / 8 | corrected | high | duty / 省、自治区、直辖市人民政府 / 验收基本扫除文盲的市、县(区) |
| 9 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a8-p1-root-25` | 扫除文盲工作条例 / 8 | corrected | high | duty / 上一级人民政府 / 验收乡(镇)、城市的街道 |
| 10 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a8-p1-root-26` | 扫除文盲工作条例 / 8 | corrected | high | duty / 所在地人民政府 / 验收企业、事业单位 |
| 11 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a8-p1-root-27` | 扫除文盲工作条例 / 8 | corrected | high | duty / 有关人民政府 / 对符合基本扫除文盲标准的单位发给基本扫除文盲单位证书 |
| 12 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a9-p0-root-28` | 扫除文盲工作条例 / 9 | confirmed_correct | high | 确认正确；第9条第一句的duty/地方各级人民政府/制定措施督促基本扫除文盲的单位制订规划继续扫除剩余文盲均正确；无适用条件、例外或时间范围，quote准确。 |
| 13 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a9-p0-root-29` | 扫除文盲工作条例 / 9 | corrected | high | duty / 地方各级人民政府 / 积极办好乡(镇)、村文化技术学校，采取农科教相结合等多种形式巩固扫盲成果 |
| 14 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a10-p0-root-30` | 扫除文盲工作条例 / 10 | corrected | high | duty / 乡(镇)、街道、村和企业、事业单位 / 聘用扫除文盲教师并给予相应报酬 |
| 15 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a10-p1-root-31` | 扫除文盲工作条例 / 10 | corrected | high | duty / 当地普通学校、文化馆(站)等有关方面 / 积极承担扫除文盲的教学工作 |
| 16 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a10-p2-root-32` | 扫除文盲工作条例 / 10 | corrected | medium | other / 有扫除文盲教育能力的社会人员 / 参与扫除文盲教学活动 |
| 17 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a11-p0-root-33` | 扫除文盲工作条例 / 11 | confirmed_correct | high | 确认正确；第11条的duty/地方各级人民政府/在教育事业编制中充实县、乡镇成人教育专职工作人员加强对农村扫除文盲工作的管理均正确；quote准确，无需修正。 |
| 18 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a12-p0-root-34` | 扫除文盲工作条例 / 12 | corrected | high | duty / 未标明 / 采取多渠道办法解决扫除文盲教育经费 |
| 19 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a12-p0-root-35` | 扫除文盲工作条例 / 12 | corrected | high | duty / 地方各级人民政府 / 给予必要的补助 |
| 20 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a12-p1-一-36` | 扫除文盲工作条例 / 12 | corrected | high | duty / 乡(镇)人民政府、街道办事处 / 组织村民委员会或者有关单位自筹扫除文盲经费 |
| 21 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a12-p2-二-37` | 扫除文盲工作条例 / 12 | corrected | high | duty / 企业、事业单位 / 在职工教育经费中列支扫除文盲经费 |
| 22 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a12-p3-三-38` | 扫除文盲工作条例 / 12 | corrected | high | duty / 未标明 / 安排一部分农村征收的教育事业费附加用于农村扫除文盲教育 |
| 23 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a12-p4-root-39` | 扫除文盲工作条例 / 12 | corrected | high | duty / 各级教育行政部门 / 在教育事业费中列支扫除文盲工作所需费用 |
| 24 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a12-p5-root-40` | 扫除文盲工作条例 / 12 | corrected | high | other / 社会力量和个人 / 自愿资助扫除文盲教育 |
| 25 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a13-p0-root-41` | 扫除文盲工作条例 / 13 | corrected | high | other / 行政领导 / 实行行政领导责任制 |
| 26 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a13-p0-root-42` | 扫除文盲工作条例 / 13 | corrected | high | duty / 县、乡(镇)、城市街道和企业、事业单位行政负责人 / 履行扫盲任务职责并接受工作成绩考核 |
| 27 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a13-p1-root-43` | 扫除文盲工作条例 / 13 | corrected | high | duty / 地方各级人民政府 / 处理未按规划完成扫除文盲任务的单位 |
| 28 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a13-p2-root-44` | 扫除文盲工作条例 / 13 | corrected | high | duty / 地方各级人民政府 / 定期向上一级人民政府报告扫除文盲工作情况并接受检查、监督 |
| 29 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a14-p0-root-45` | 扫除文盲工作条例 / 14 | corrected | high | duty / 国家教育委员会 / 定期对在扫除文盲工作中做出突出贡献的单位或者个人颁发扫盲奖 |
| 30 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a14-p0-root-46` | 扫除文盲工作条例 / 14 | corrected | high | duty / 地方各级人民政府 / 对在扫除文盲工作中成绩显著的单位或者个人予以表彰、奖励 |
| 31 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a14-p1-root-47` | 扫除文盲工作条例 / 14 | corrected | high | duty / 当地人民政府 / 进行批评教育，并采取切实有效的措施组织入学，使其达到脱盲标准 |
| 32 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a15-p0-root-48` | 扫除文盲工作条例 / 15 | confirmed_correct | high | 确认正确；第15条的permission/省、自治区、直辖市人民政府/根据本条例结合本地实际情况制定实施办法均正确；“根据本条例、结合本地实际情况”已完整保留在动作中，quote准确。 |
| 33 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a16-p0-root-49` | 扫除文盲工作条例 / 16 | corrected | high | power / 国家教育委员会 / 负责解释本条例 |
| 34 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a17-p0-root-50` | 扫除文盲工作条例 / 17 | corrected | high | effect / 本条例 / 自发布之日起施行 |
| 35 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a1-p0-root-1` | 行政区域边界争议处理条例 / 1 | corrected | high | purpose / 未标明 / 制定本条例 |
| 36 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a2-p0-root-2` | 行政区域边界争议处理条例 / 2 | corrected | high | definition / 未标明 / 边界争议是指省、自治区、直辖市之间，自治州、县、自治县、市、市辖区之间，乡、民族乡、镇之间双方人民政府对毗邻行政区域界线的争议 |
| 37 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a3-p0-root-3` | 行政区域边界争议处理条例 / 3 | corrected | high | duty / 争议双方人民政府 / 按照有利于各族人民的团结、国家统一管理、保护开发和利用自然资源的原则，从实际情况出发，兼顾双方群众生产生活，实事求是、互谅互让地协商解决边界争议 |
| 38 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a3-p0-root-4` | 行政区域边界争议处理条例 / 3 | corrected | high | power / 争议双方的上级人民政府 / 决定边界争议 |
| 39 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a3-p0-root-5` | 行政区域边界争议处理条例 / 3 | corrected | medium | permission / 有关人民政府 / 按照行政区划管理的权限，通过变更行政区域的方法解决边界争议 |
| 40 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a3-p1-root-6` | 行政区域边界争议处理条例 / 3 | corrected | medium | duty / 处理边界争议的机关 / 明确划定争议地区的行政区域界线 |
| 41 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a4-p0-root-7` | 行政区域边界争议处理条例 / 4 | corrected | high | duty / 未标明 / 严格遵守已明确划定或者核定的行政区域界线 |
| 42 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a4-p1-一-8` | 行政区域边界争议处理条例 / 4 | corrected | high | duty / 未标明 / 严格遵守上级人民政府在确定行政区划时明确划定的界线 |
| 43 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a4-p2-二-9` | 行政区域边界争议处理条例 / 4 | corrected | high | duty / 未标明 / 严格遵守由双方人民政府或者双方上级人民政府明确划定的争议地区界线 |
| 44 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a4-p3-三-10` | 行政区域边界争议处理条例 / 4 | corrected | high | duty / 未标明 / 严格遵守双方人民政府核定一致的界线 |
| 45 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a5-p0-root-11` | 行政区域边界争议处理条例 / 5 | corrected | high | duty / 争议双方人民政府的负责人 / 对国家和人民负责，顾全大局，及时解决边界争议 |
| 46 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a5-p0-root-12` | 行政区域边界争议处理条例 / 5 | corrected | high | prohibition / 争议双方人民政府的负责人 / 推诿和拖延 |
| 47 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a6-p0-root-13` | 行政区域边界争议处理条例 / 6 | corrected | high | other / 民政部 / 主管国务院处理边界争议工作 |
| 48 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a6-p1-root-14` | 行政区域边界争议处理条例 / 6 | corrected | high | other / 县级以上地方各级人民政府的民政部门 / 主管本级人民政府处理边界争议工作 |
| 49 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a7-p0-root-15` | 行政区域边界争议处理条例 / 7 | corrected | high | other / 处理边界争议的机关 / 将下列文件和材料作为处理边界争议的依据 |
| 50 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a7-p1-一-16` | 行政区域边界争议处理条例 / 7 | corrected | high | other / 处理边界争议的机关 / 将国务院（含政务院及其授权主管部门）批准的行政区划文件或者边界线地图作为处理边界争议的依据 |
| 51 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a7-p2-二-17` | 行政区域边界争议处理条例 / 7 | corrected | high | other / 处理边界争议的机关 / 将省、自治区、直辖市人民政府批准的不涉及毗邻省、自治区、直辖市的行政区划文件或者边界线地图作为处理边界争议的依据 |
| 52 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a7-p3-三-18` | 行政区域边界争议处理条例 / 7 | corrected | high | other / 处理边界争议的机关 / 将争议双方上级人民政府（含军政委员会、人民行政公署）解决边界争议的文件和所附边界线地图作为处理边界争议的依据 |
| 53 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a7-p4-四-19` | 行政区域边界争议处理条例 / 7 | corrected | high | other / 处理边界争议的机关 / 将争议双方人民政府解决边界争议的协议和所附边界线地图作为处理边界争议的依据 |
| 54 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a7-p5-五-20` | 行政区域边界争议处理条例 / 7 | corrected | high | other / 处理边界争议的机关 / 将双方人民政府在边界争议前核定一致的边界线文件或者盖章的边界线地图作为处理边界争议的依据 |
| 55 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a8-p0-root-21` | 行政区域边界争议处理条例 / 8 | corrected | high | other / 处理边界争议的机关 / 将解放以后直至边界争议发生前的下列文件和材料作为处理边界争议的参考 |
| 56 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a8-p1-一-22` | 行政区域边界争议处理条例 / 8 | corrected | high | other / 处理边界争议的机关 / 将根据有关法律规定确定自然资源权属时核发的证书作为处理边界争议的参考 |
| 57 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a8-p2-二-23` | 行政区域边界争议处理条例 / 8 | corrected | high | other / 处理边界争议的机关 / 将有关人民政府在争议地区行使行政管辖的文件和材料作为处理边界争议的参考 |
| 58 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a8-p3-三-24` | 行政区域边界争议处理条例 / 8 | corrected | high | other / 处理边界争议的机关 / 将争议双方上级人民政府及其所属部门或者双方人民政府及其所属部门开发争议地区自然资源的决定或者协议作为处理边界争议的参考 |
| 59 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a8-p4-四-25` | 行政区域边界争议处理条例 / 8 | corrected | high | other / 处理边界争议的机关 / 将根据有关政策规定确定土地权属的材料作为处理边界争议的参考 |
| 60 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a9-p0-root-26` | 行政区域边界争议处理条例 / 9 | corrected | high | prohibition / 处理边界争议的机关 / 将本条例第七条、第八条规定以外的文件和材料作为处理边界争议的依据或者参考 |
| 61 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a10-p0-root-27` | 行政区域边界争议处理条例 / 10 | corrected | high | duty / 争议双方人民政府 / 采取有效措施防止事态扩大 |
| 62 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a10-p0-root-28` | 行政区域边界争议处理条例 / 10 | corrected | high | prohibition / 边界争议任何一方 / 往争议地区迁移居民 |
| 63 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a10-p0-root-29` | 行政区域边界争议处理条例 / 10 | corrected | high | prohibition / 边界争议任何一方 / 在争议地区设置政权组织 |
| 64 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a10-p0-root-30` | 行政区域边界争议处理条例 / 10 | corrected | high | prohibition / 边界争议任何一方 / 破坏自然资源 |
| 65 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a10-p1-root-31` | 行政区域边界争议处理条例 / 10 | corrected | high | prohibition / 任何组织或者个人 / 聚众闹事、械斗伤人 |
| 66 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a10-p1-root-32` | 行政区域边界争议处理条例 / 10 | corrected | high | prohibition / 任何组织或者个人 / 抢夺和破坏国家、集体和个人的财产 |
| 67 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a10-p1-root-33` | 行政区域边界争议处理条例 / 10 | corrected | high | duty / 争议双方人民政府 / 立即派人到现场调查处理，并报告争议双方的上一级人民政府 |
| 68 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a11-p0-root-34` | 行政区域边界争议处理条例 / 11 | corrected | high | duty / 有关省、自治区、直辖市人民政府 / 协商解决省、自治区、直辖市之间的边界争议 |
| 69 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a11-p0-root-35` | 行政区域边界争议处理条例 / 11 | corrected | high | duty / 有关省、自治区、直辖市人民政府 / 将各自的解决方案并附边界线地形图报国务院处理 |
| 70 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a11-p1-root-36` | 行政区域边界争议处理条例 / 11 | corrected | high | duty / 民政部会同国务院有关部门 / 调解国务院受理的省、自治区、直辖市之间的边界争议 |
| 71 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a11-p1-root-37` | 行政区域边界争议处理条例 / 11 | corrected | high | duty / 民政部会同国务院有关部门 / 提出解决方案，报国务院决定 |
| 72 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a12-p0-root-38` | 行政区域边界争议处理条例 / 12 | corrected | high | duty / 争议双方人民政府 / 协商解决省、自治区、直辖市境内的边界争议 |
| 73 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a12-p0-root-39` | 行政区域边界争议处理条例 / 12 | corrected | high | duty / 争议双方人民政府 / 将各自的解决方案并附边界线地形图报双方的上一级人民政府处理 |
| 74 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a12-p1-root-40` | 行政区域边界争议处理条例 / 12 | corrected | high | duty / 争议双方上一级人民政府的民政部门会同有关部门 / 调解其受理的边界争议 |
| 75 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a12-p1-root-41` | 行政区域边界争议处理条例 / 12 | corrected | high | duty / 争议双方上一级人民政府的民政部门会同有关部门 / 提出解决方案，报本级人民政府决定 |
| 76 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a13-p0-root-42` | 行政区域边界争议处理条例 / 13 | corrected | high | duty / 双方人民政府的代表 / 在边界协议和所附边界线地形图上签字 |
| 77 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a14-p0-root-43` | 行政区域边界争议处理条例 / 14 | corrected | high | effect / 边界协议或者上级人民政府解决边界争议的决定 / 自边界协议签字或者上级人民政府解决边界争议的决定下达之日起生效 |
| 78 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a14-p1-root-44` | 行政区域边界争议处理条例 / 14 | corrected | high | duty / 争议双方人民政府或者上级人民政府 / 按照《国务院关于行政区管理的规定》有关行政区域界线变更的审批权限和程序办理 |
| 79 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a15-p0-root-45` | 行政区域边界争议处理条例 / 15 | corrected | high | duty / 争议双方人民政府 / 联合实地勘测边界线，标绘大比例尺的边界线地形图 |
| 80 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a15-p1-root-46` | 行政区域边界争议处理条例 / 15 | corrected | high | effect / 双方人民政府 / 以实地勘测的边界线地形图代替边界协议或者上级人民政府解决边界争议的决定所附的边界线地形图 |
| 81 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a16-p0-root-47` | 行政区域边界争议处理条例 / 16 | corrected | high | duty / 地方人民政府 / 履行备案手续 |
| 82 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a16-p0-root-48` | 行政区域边界争议处理条例 / 16 | corrected | high | duty / 争议双方人民政府 / 联合上报边界协议备案 |
| 83 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a16-p0-root-49` | 行政区域边界争议处理条例 / 16 | corrected | high | duty / 作出决定的人民政府 / 上报解决边界争议的决定备案 |
| 84 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a16-p0-root-50` | 行政区域边界争议处理条例 / 16 | corrected | high | duty / 上报备案的争议双方人民政府或者作出决定的人民政府 / 附实地勘测的边界线地形图 |
| 85 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a16-p1-root-51` | 行政区域边界争议处理条例 / 16 | corrected | high | duty / 有关省、自治区、直辖市人民政府 / 将省、自治区、直辖市之间的边界协议上报国务院备案 |
| 86 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a16-p2-root-52` | 行政区域边界争议处理条例 / 16 | corrected | high | duty / 有关自治州、自治县边界争议双方人民政府或者作出上级决定的人民政府 / 将自治州、自治县边界协议或者上级决定逐级上报国务院备案 |
| 87 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a16-p3-root-53` | 行政区域边界争议处理条例 / 16 | corrected | high | duty / 有关县、市、市辖区边界争议双方人民政府或者作出上级决定的人民政府 / 将县、市、市辖区边界协议或者上级决定逐级上报民政部备案 |
| 88 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a16-p4-root-54` | 行政区域边界争议处理条例 / 16 | corrected | high | duty / 有关乡、民族乡、镇边界争议双方人民政府或者作出上级决定的人民政府 / 将乡、民族乡、镇边界协议或者上级决定逐级上报本省（自治区、直辖市）人民政府备案 |
| 89 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a17-p0-root-55` | 行政区域边界争议处理条例 / 17 | corrected | high | duty / 争议双方人民政府 / 认真执行边界协议或者上级人民政府解决边界争议的决定，向有关地区群众公布正式划定的行政区域界线，教育当地干部和群众严格遵守 |
| 90 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a18-p0-root-56` | 行政区域边界争议处理条例 / 18 | corrected | high | liability / 争议双方人民政府的负责人 / 被给予行政处分 |
| 91 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a18-p0-root-57` | 行政区域边界争议处理条例 / 18 | corrected | high | liability / 争议双方人民政府的负责人 / 依法追究刑事责任 |
| 92 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a19-p0-root-58` | 行政区域边界争议处理条例 / 19 | corrected | high | liability / 直接责任人员和其他肇事者 / 分别给予行政处分、治安管理处罚 |
| 93 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a19-p0-root-59` | 行政区域边界争议处理条例 / 19 | corrected | high | liability / 直接责任人员和其他肇事者 / 依法追究刑事责任 |
| 94 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a20-p0-root-60` | 行政区域边界争议处理条例 / 20 | corrected | high | right / 当事一方 / 向有管辖权的人民法院起诉 |
| 95 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a21-p0-root-61` | 行政区域边界争议处理条例 / 21 | corrected | high | power / 民政部 / 负责解释本条例 |
| 96 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a22-p0-root-62` | 行政区域边界争议处理条例 / 22 | corrected | high | effect / 本条例 / 自发布之日起施行 |
| 97 | `external-audit-ff8080816f3cbb3c016f4158ea5222c4-a22-p0-root-63` | 行政区域边界争议处理条例 / 22 | corrected | high | effect / 《行政区域边界争议处理办法》 / 同时废止 |
| 98 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a1-p0-root-1` | 防止拆船污染环境管理条例 / 1 | corrected | high | purpose / 未标明 / 制定本条例 |
| 99 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a2-p0-root-2` | 防止拆船污染环境管理条例 / 2 | corrected | high | applicability / 从事岸边和水上拆船活动的单位和个人 / 适用本条例 |
| 100 | `external-audit-ff8080816f3cbb3c016f4159694422d7-a3-p0-root-3` | 防止拆船污染环境管理条例 / 3 | corrected | high | definition / 未标明 / 岸边拆船是指废船停靠拆船码头拆解、废船在船坞拆解、废船冲滩拆解 |
