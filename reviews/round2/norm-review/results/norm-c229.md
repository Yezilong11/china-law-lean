# norm-c229 规范实例复核报告

## 一、范围、依据与校验

- 复核对象：[norm-c229.jsonl](<reviews/round2/norm-review/slices-compact/norm-c229.jsonl>) 全部 **100** 个实例：
  - 《医疗事故处理条例》第48—63条，80条；
  - 《中国公民出国旅游管理办法》第1—7条，20条。
- 逐条比对对应 [normalized 文档](<data/normalized/>) 条文与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。100个 norm_id 均唯一并精确命中；切片字段与 inventory 一致。
- 100/100 原 quote 均为对应 normalized 条文的逐字连续子串，且与 inventory span 偏移吻合；本片全部 region=main、table={}。5个总括实例因合并列表而扩展 corrected_quote，扩展文本仍为连续子串。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。major 报告未直接覆盖本片两部法规，但其“对象冒充主体、动作残片、条件丢失、责任后果单独成键”的共性问题按同一口径修正。
- skipped-fragments 报告指出医疗事故条例第49、55条曾被“事故等级”关键词误隔离；当前 inventory 中两部文档的 skipped_fragments 均为0，本片100条均不在隔离区域，无需另做恢复。
- 官方文本链接均取自 normalized 的 source.detail_url：
  - 医疗事故处理条例：https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f4243e3cb0416
  - 中国公民出国旅游管理办法：https://flk.npc.gov.cn/detail?id=ff8080816f3e9784016f424816c20464
- 未修改 inventory、黄金集、源码或 normalized 数据；仅输出本切片结果文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 0 |
| corrected | 77 |
| rejected | 23 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 74 |
| medium | 26 |
| low | 0 |

修正后模态分布：{"applicability": 1, "definition": 1, "duty": 19, "effect": 2, "liability": 5, "other": 2, "penalty": 14, "permission": 2, "procedure": 26, "prohibition": 3, "purpose": 1, "right": 1}。

修正后阶段分布：{"decision": 3, "execution": 2, "general": 66, "pre_decision": 1, "review": 5}。

所有非空 corrected_inherited_from 均指向 inventory 已存在的 norm_id，无自引用；77个修正模板ID均唯一。

## 三、主要缺陷与工程修复清单

1. **主体错配**：卫生行政部门、省级旅游行政部门、国务院旅游行政部门、承担赔偿责任的医疗机构等被泛标为“部门”“国家”“机构”“国务院”或“未标明”；定义、制裁、法律效果条款又把被定义对象、责任人员、旧法发布机关当作行为主体。已逐项纠正；原文确实未明示且无法可靠上下文补全者保留“未标明”。
2. **动作残片与整句自指条件**：清除“第X条”“（一）”“赔偿·”“例”等污染，删除把整条规范重复写入conditions的做法；条件只保留触发事件、资格、批准、期限等适用前提。
3. **模态与阶段**：可以归permission，应当/须归duty，不得归prohibition，刑事责任归liability，行政处分/警告/吊证归penalty，定义、适用范围、施行/废止、立法目的分别归definition/applicability/effect/purpose；调解、执行、许可审查等阶段分别标识。
4. **责任与触发条件**：第53、54、55、56、57、58、59条的刑事与行政责任不再以“部门”“机构”笼统表示；第61条赔偿诉权不再以“触犯刑律”为条件。
5. **例外、时间与继承**：第49条非医疗事故免责、第50条年龄上限、第60条非医疗机构管辖、旅游办法第2条专项旅游批准均作为例外规则；误把发布日期、参照年度、人数上限写入time_scope的已纠正。错误跨项继承改为继承总规则或同一分项。
6. **拆分、合并与拒绝**：第49条三项考虑因素、第54条五项违法情形、第56条十项违法情形、第58条两项违法情形、旅游办法第3条三项资格条件，共23个列表成员拒绝独立成例并合并至总括规则；总括规则的corrected_quote扩展至完整列表，条件逐项保留。第48条制作调解书与履行、第55条行政处罚与刑事责任、第7条填表义务与不得增添人员受一实例一行限制保留复合规则，并在evidence注明可工程上进一步拆分。

## 四、需仲裁清单

| norm_id | 议题 | 当前处理 |
|---|---|---|
| `external-audit-ff8080816f3e9784016f4243e3cb0416-a48-p0-root-151` | 第48条第二款省略主语，自愿原则义务主体存在解释空间 | 按承前句卫生行政部门补全，confidence=medium；如采用严格明示主体口径，可改为“未标明”。 |
| `external-audit-ff8080816f3e9784016f4243e3cb0416-a48-p0-root-152` | 第48条第二款省略主语，赔偿计算义务主体存在解释空间 | 按承前句卫生行政部门补全，confidence=medium；如采用严格明示主体口径，可改为“未标明”。 |
| `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p1-一-161` 等第50条分项 | 第50条未逐项明示付款主体 | 依同条例第52条“由承担医疗事故责任的医疗机构支付”补全，confidence=medium。 |
| `external-audit-ff8080816f3e9784016f4243e3cb0416-a59-p0-root-219` | 治安管理处罚实施机关未在条文中具名 | 按通常由公安机关作出补全，confidence=medium。 |

## 五、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a48-p0-root-150` | 医疗事故处理条例 / 48 | corrected | high | permission / 卫生行政部门 / 进行医疗事故赔偿调解 |
| 2 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a48-p0-root-151` | 医疗事故处理条例 / 48 | corrected | medium | duty / 卫生行政部门 / 遵循当事人双方自愿原则 |
| 3 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a48-p0-root-152` | 医疗事故处理条例 / 48 | corrected | medium | duty / 卫生行政部门 / 依据本条例的规定计算赔偿数额 |
| 4 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a48-p1-root-153` | 医疗事故处理条例 / 48 | corrected | high | duty / 卫生行政部门；双方当事人 / 制作调解书并履行调解协议 |
| 5 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a48-p1-root-154` | 医疗事故处理条例 / 48 | corrected | high | other / 卫生行政部门 / 不再调解 |
| 6 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a49-p0-root-155` | 医疗事故处理条例 / 49 | corrected | high | duty / 未标明 / 确定具体赔偿数额 |
| 7 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a49-p1-一-156` | 医疗事故处理条例 / 49 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 8 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a49-p2-二-157` | 医疗事故处理条例 / 49 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 9 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a49-p3-三-158` | 医疗事故处理条例 / 49 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 10 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a49-p4-root-159` | 医疗事故处理条例 / 49 | corrected | high | liability / 医疗机构 / 不承担赔偿责任 |
| 11 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p0-root-160` | 医疗事故处理条例 / 50 | corrected | high | procedure / 未标明 / 按照下列项目和标准计算医疗事故赔偿 |
| 12 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p1-一-161` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 计算并支付医疗费 |
| 13 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p1-一-162` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 按照基本医疗费用支付继续治疗费用 |
| 14 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p2-二-163` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 计算并支付误工费 |
| 15 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p2-二-164` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 按照上一年度职工年平均工资计算并支付误工费 |
| 16 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p3-三-165` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 按照出差伙食补助标准计算并支付住院伙食补助费 |
| 17 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p4-四-166` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 按照上一年度职工年平均工资计算并支付陪护费 |
| 18 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p5-五-167` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 计算并支付残疾生活补助费 |
| 19 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p5-五-168` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 残疾生活补助费赔偿年限不超过15年 |
| 20 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p5-五-169` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 残疾生活补助费赔偿年限不超过5年 |
| 21 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p6-六-170` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 按照普及型器具费用计算并支付残疾用具费 |
| 22 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p7-七-171` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 按照丧葬费补助标准计算并支付丧葬费 |
| 23 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p8-八-172` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 按照最低生活保障标准计算并支付被扶养人生活费 |
| 24 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p8-八-173` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 扶养至16周岁 |
| 25 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p8-八-174` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 扶养20年 |
| 26 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p8-八-175` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 被扶养人生活费扶养年限不超过15年 |
| 27 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p8-八-176` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 被扶养人生活费扶养年限不超过5年 |
| 28 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p9-九-177` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 计算并支付交通费 |
| 29 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p10-十-178` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 计算并支付住宿费 |
| 30 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p11-十一-179` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 计算并支付精神损害抚慰金 |
| 31 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p11-十一-180` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 精神损害抚慰金赔偿年限最长不超过6年 |
| 32 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a50-p11-十一-181` | 医疗事故处理条例 / 50 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 精神损害抚慰金赔偿年限最长不超过3年 |
| 33 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a51-p0-root-182` | 医疗事故处理条例 / 51 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 参照第五十条计算近亲属相关费用，人数不超过2人 |
| 34 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a51-p1-root-183` | 医疗事故处理条例 / 51 | corrected | medium | procedure / 承担医疗事故责任的医疗机构 / 参照第五十条计算丧葬活动近亲属相关费用，人数不超过2人 |
| 35 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a52-p0-root-184` | 医疗事故处理条例 / 52 | corrected | high | duty / 承担医疗事故责任的医疗机构 / 一次性结算并支付医疗事故赔偿费用 |
| 36 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a53-p0-root-185` | 医疗事故处理条例 / 53 | corrected | high | liability / 卫生行政部门的工作人员 / 依法追究刑事责任 |
| 37 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a53-p0-root-186` | 医疗事故处理条例 / 53 | corrected | high | penalty / 未标明 / 依法给予降级或者撤职的行政处分 |
| 38 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a54-p0-root-187` | 医疗事故处理条例 / 54 | corrected | high | penalty / 上级卫生行政部门 / 给予警告并责令限期改正 |
| 39 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a54-p0-root-188` | 医疗事故处理条例 / 54 | corrected | high | penalty / 未标明 / 依法给予行政处分 |
| 40 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a54-p1-一-189` | 医疗事故处理条例 / 54 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 41 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a54-p2-二-190` | 医疗事故处理条例 / 54 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 42 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a54-p3-三-191` | 医疗事故处理条例 / 54 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 43 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a54-p4-四-192` | 医疗事故处理条例 / 54 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 44 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a54-p5-五-193` | 医疗事故处理条例 / 54 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 45 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a55-p0-root-194` | 医疗事故处理条例 / 55 | corrected | high | penalty / 卫生行政部门 / 给予警告 |
| 46 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a55-p0-root-195` | 医疗事故处理条例 / 55 | corrected | high | penalty / 卫生行政部门；原发证部门 / 责令限期停业整顿，直至由原发证部门吊销执业许可证 |
| 47 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a55-p0-root-196` | 医疗事故处理条例 / 55 | corrected | high | penalty / 未标明 / 依法给予行政处分或者纪律处分 |
| 48 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a55-p1-root-197` | 医疗事故处理条例 / 55 | corrected | high | permission / 卫生行政部门 / 责令暂停6个月以上1年以下执业活动 |
| 49 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a55-p1-root-198` | 医疗事故处理条例 / 55 | corrected | high | penalty / 卫生行政部门 / 吊销其执业证书 |
| 50 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p0-root-199` | 医疗事故处理条例 / 56 | corrected | high | penalty / 卫生行政部门 / 责令改正 |
| 51 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p0-root-200` | 医疗事故处理条例 / 56 | corrected | high | penalty / 未标明 / 依法给予行政处分或者纪律处分 |
| 52 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p1-一-201` | 医疗事故处理条例 / 56 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 53 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p2-二-202` | 医疗事故处理条例 / 56 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 54 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p3-三-203` | 医疗事故处理条例 / 56 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 55 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p4-四-204` | 医疗事故处理条例 / 56 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 56 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p5-五-205` | 医疗事故处理条例 / 56 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 57 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p6-六-206` | 医疗事故处理条例 / 56 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 58 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p7-七-207` | 医疗事故处理条例 / 56 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 59 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p8-八-208` | 医疗事故处理条例 / 56 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 60 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p9-九-209` | 医疗事故处理条例 / 56 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 61 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a56-p10-十-210` | 医疗事故处理条例 / 56 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 62 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a57-p0-root-211` | 医疗事故处理条例 / 57 | corrected | high | liability / 参加医疗事故技术鉴定工作的人员 / 依法追究刑事责任 |
| 63 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a57-p0-root-212` | 医疗事故处理条例 / 57 | corrected | high | penalty / 原发证部门 / 吊销其执业证书或者资格证书 |
| 64 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a58-p0-root-213` | 医疗事故处理条例 / 58 | corrected | high | penalty / 卫生行政部门 / 责令改正，给予警告 |
| 65 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a58-p0-root-214` | 医疗事故处理条例 / 58 | corrected | high | penalty / 未标明 / 依法给予行政处分或者纪律处分 |
| 66 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a58-p0-root-215` | 医疗事故处理条例 / 58 | corrected | high | penalty / 原发证部门 / 吊销其执业证书或者资格证书 |
| 67 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a58-p1-一-216` | 医疗事故处理条例 / 58 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 68 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a58-p2-二-217` | 医疗事故处理条例 / 58 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 69 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a59-p0-root-218` | 医疗事故处理条例 / 59 | corrected | high | liability / 未标明 / 依法追究刑事责任 |
| 70 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a59-p0-root-219` | 医疗事故处理条例 / 59 | corrected | medium | penalty / 公安机关 / 依法给予治安管理处罚 |
| 71 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a60-p0-root-220` | 医疗事故处理条例 / 60 | corrected | high | definition / 未标明 / 医疗机构是指依照《医疗机构管理条例》规定取得《医疗机构执业许可证》的机构 |
| 72 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a60-p1-root-221` | 医疗事故处理条例 / 60 | corrected | high | applicability / 县级以上城市从事计划生育技术服务的机构 / 计划生育技术服务事故依照本条例有关规定处理 |
| 73 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a60-p1-root-222` | 医疗事故处理条例 / 60 | corrected | high | procedure / 计划生育行政部门 / 行使受理、交由医学会组织鉴定和赔偿调解的职能 |
| 74 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a60-p1-root-223` | 医疗事故处理条例 / 60 | corrected | high | other / 未标明 / 依法对发生计划生育技术服务事故的机构及其有关责任人员进行处理 |
| 75 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a61-p0-root-224` | 医疗事故处理条例 / 61 | corrected | high | liability / 非法行医人 / 依法追究刑事责任 |
| 76 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a61-p0-root-225` | 医疗事故处理条例 / 61 | corrected | high | right / 受害人 / 直接向人民法院提起民事诉讼 |
| 77 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a62-p0-root-226` | 医疗事故处理条例 / 62 | corrected | high | duty / 中国人民解放军卫生主管部门会同国务院卫生行政部门 / 依据本条例制定军队医疗机构的医疗事故处理办法 |
| 78 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a63-p0-root-227` | 医疗事故处理条例 / 63 | corrected | high | effect / 未标明 / 本条例自2002年9月1日起施行 |
| 79 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a63-p0-root-228` | 医疗事故处理条例 / 63 | corrected | high | effect / 未标明 / 《医疗事故处理办法》同时废止 |
| 80 | `external-audit-ff8080816f3e9784016f4243e3cb0416-a63-p0-root-229` | 医疗事故处理条例 / 63 | corrected | high | prohibition / 未标明 / 重新处理本条例施行前已经处理结案的医疗事故争议 |
| 81 | `external-audit-ff8080816f3e9784016f424816c20464-a1-p0-root-1` | 中国公民出国旅游管理办法 / 1 | corrected | high | purpose / 未标明 / 制定本办法 |
| 82 | `external-audit-ff8080816f3e9784016f424816c20464-a2-p0-root-2` | 中国公民出国旅游管理办法 / 2 | corrected | high | procedure / 国务院旅游行政部门；国务院有关部门；国务院 / 提出、批准并公布出国旅游目的地国家 |
| 83 | `external-audit-ff8080816f3e9784016f424816c20464-a2-p1-root-3` | 中国公民出国旅游管理办法 / 2 | corrected | high | prohibition / 任何单位和个人 / 组织中国公民到国务院旅游行政部门公布的出国旅游目的地国家以外的国家旅游 |
| 84 | `external-audit-ff8080816f3e9784016f424816c20464-a2-p1-root-4` | 中国公民出国旅游管理办法 / 2 | corrected | high | duty / 任何单位和个人 / 经国务院旅游行政部门批准 |
| 85 | `external-audit-ff8080816f3e9784016f424816c20464-a3-p0-root-5` | 中国公民出国旅游管理办法 / 3 | corrected | high | duty / 旅行社 / 具备经营出国旅游业务的条件 |
| 86 | `external-audit-ff8080816f3e9784016f424816c20464-a3-p1-一-6` | 中国公民出国旅游管理办法 / 3 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 87 | `external-audit-ff8080816f3e9784016f424816c20464-a3-p2-二-7` | 中国公民出国旅游管理办法 / 3 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 88 | `external-audit-ff8080816f3e9784016f424816c20464-a3-p3-三-8` | 中国公民出国旅游管理办法 / 3 | rejected | high | 列表成员，不独立成例（详见JSONL evidence） |
| 89 | `external-audit-ff8080816f3e9784016f424816c20464-a4-p0-root-9` | 中国公民出国旅游管理办法 / 4 | corrected | high | duty / 申请经营出国旅游业务的旅行社 / 向省、自治区、直辖市旅游行政部门提出申请 |
| 90 | `external-audit-ff8080816f3e9784016f424816c20464-a4-p0-root-10` | 中国公民出国旅游管理办法 / 4 | corrected | high | duty / 省、自治区、直辖市旅游行政部门 / 自受理申请之日起30个工作日内审查完毕，经审查同意的报国务院旅游行政部门批准 |
| 91 | `external-audit-ff8080816f3e9784016f424816c20464-a4-p0-root-11` | 中国公民出国旅游管理办法 / 4 | corrected | high | duty / 省、自治区、直辖市旅游行政部门 / 书面通知申请人并说明理由 |
| 92 | `external-audit-ff8080816f3e9784016f424816c20464-a4-p1-root-12` | 中国公民出国旅游管理办法 / 4 | corrected | high | duty / 国务院旅游行政部门 / 批准旅行社经营出国旅游业务 |
| 93 | `external-audit-ff8080816f3e9784016f424816c20464-a4-p2-root-13` | 中国公民出国旅游管理办法 / 4 | corrected | high | prohibition / 任何单位和个人 / 擅自经营或者以商务、考察、培训等方式变相经营出国旅游业务 |
| 94 | `external-audit-ff8080816f3e9784016f424816c20464-a5-p0-root-14` | 中国公民出国旅游管理办法 / 5 | corrected | high | duty / 国务院旅游行政部门 / 将取得出国旅游业务经营资格的旅行社名单予以公布，并通报国务院有关部门 |
| 95 | `external-audit-ff8080816f3e9784016f424816c20464-a6-p0-root-15` | 中国公民出国旅游管理办法 / 6 | corrected | high | duty / 国务院旅游行政部门 / 确定并下达本年度组织出国旅游的人数安排总量 |
| 96 | `external-audit-ff8080816f3e9784016f424816c20464-a6-p1-root-16` | 中国公民出国旅游管理办法 / 6 | corrected | high | duty / 省、自治区、直辖市旅游行政部门 / 核定各组团社本年度组织出国旅游的人数安排 |
| 97 | `external-audit-ff8080816f3e9784016f424816c20464-a6-p2-root-17` | 中国公民出国旅游管理办法 / 6 | corrected | high | duty / 国务院旅游行政部门 / 对核定组团社年度出国旅游人数安排及组团社组织公民出国旅游的情况进行监督 |
| 98 | `external-audit-ff8080816f3e9784016f424816c20464-a7-p0-root-18` | 中国公民出国旅游管理办法 / 7 | corrected | high | duty / 国务院旅游行政部门；省、自治区、直辖市旅游行政部门 / 统一印制、编号发放并核发《名单表》 |
| 99 | `external-audit-ff8080816f3e9784016f424816c20464-a7-p1-root-19` | 中国公民出国旅游管理办法 / 7 | corrected | high | duty / 组团社 / 按照核定的出国旅游人数安排组织出国旅游团队，填写《名单表》 |
| 100 | `external-audit-ff8080816f3e9784016f424816c20464-a7-p1-root-20` | 中国公民出国旅游管理办法 / 7 | corrected | high | duty / 旅游者及领队；组团社 / 首次或者再次出境填写在《名单表》中，经审核后的《名单表》不得增添人员 |
