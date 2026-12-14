# norm-c092 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c092.jsonl](<reviews/round2/norm-review/slices-compact/norm-c092.jsonl>) 全部 **100** 个实例：`company-law-2023` 第240—266条60条，`constitution-1982` 第1—10条40条。
- 逐条比对 [company-law-2023.json](<data/normalized/company-law-2023.json>)、[constitution-1982.json](<data/normalized/constitution-1982.json>) 对应条文及 [inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template、applicability、span、inherited_from、table。
- 已读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告未直接覆盖本片条文；本片同样出现专家报告提示的“法源/审查对象冒充主体、整句自指条件、动作残片、错误继承、清单成员误升格”等系统性缺陷。
- 引文核验：100/100 输入引文与 inventory span 及 normalized 条文连续子串一致；本片全部 `region=main`、`table={}`。仅第254条主干因合并两项列举事由而扩展 `corrected_quote` 为完整条文，其余 corrected_quote 均为 null。
- 专家报告统计 `company-law-2023` 曾有5个 table 隔离碎片，但当前 inventory 的该文档 `skipped_fragments=[]`；本片不涉及第62/110/123条等误隔离片段，无表格恢复问题。
- 官方法源：[国家法律法规数据库《中华人民共和国公司法》（2023）](https://flk.npc.gov.cn/detail?id=ff8081818c9108eb018cb6922f750c07)；[国家法律法规数据库《中华人民共和国宪法》（1982）](https://flk.npc.gov.cn/detail?title=%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E5%AE%AA%E6%B3%95%EF%BC%881982%E5%B9%B4%EF%BC%89&id=2c909fdd678bf17901678bf59eb80037)。URL 均取自 normalized 的 `source.detail_url`，未猜造。
- 本轮只写 [norm-c092.jsonl](<reviews/round2/norm-review/results/norm-c092.jsonl>) 与本报告，未修改 inventory、黄金集、源码、normalized 或 Lean 文件。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 1 |
| corrected | 96 |
| rejected | 3 |
| needs_legal_review | 0 |
| **合计** | **100** |

| confidence | 数量 |
|---|---:|
| high | 90 |
| medium | 10 |
| low | 0 |

修正模板ID共 96 个且全部唯一；非空 corrected_inherited_from 共 25 条，均指向本仓库已存在实例，无自引用；非空 corrected_quote 共 1 条。

### 保留实例的模态分布

| modality | 数量 |
|---|---:|
| duty | 20 |
| penalty | 19 |
| definition | 13 |
| effect | 9 |
| prohibition | 9 |
| permission | 7 |
| liability | 6 |
| other | 5 |
| procedure | 4 |
| right | 3 |
| power | 1 |

## 三、主要缺陷与处理

1. **主体错配**：第240—242条注销权限/责任、第244—249条外国公司义务、第252—253条发起人股东责任、第258—262条处罚权限与对象、宪法第1—10条的权利义务主体，均按条文主语、职责主体或责任对象改正；法规文本不再充当主体。
2. **模态与阶段**：行政处罚“可以罚款”仍归 penalty；第247条法律地位、第254条处罚、第257条责任、第258条人员处分、第262条吊证分别归 definition/penalty/liability；第240—242、249—264条按注销、清算、执法责任归 execution。宪法中的国家义务、人民管理权、民族自由、所有权效果分别归 duty/right/effect。
3. **动作残片**：清除“第X条”“一/二/三/四”“但是”“除外”等残片；第248条禁止动作删除末尾保护效果，第263条“赔偿·公司违反本法规定”改为完整优先责任动作。
4. **条件、例外与继承**：删除“下列”和整句自指条件；补足第250—253条触发违法、第257条不实证明与损失、第260条歇业例外、第263条财产不足、第266条存量公司条件；第240、241、249、260、266条显式继承前款语境。
5. **拆分/合并/拒绝**：第248条同句守法与禁止保留两行；第254条两项列举事由并入处罚主干，两个清单成员行拒绝；第265条纯定义引导句拒绝，控股股东定义续段继承主定义；宪法第4条两项禁止平行保留，不互相继承。
6. **同句复合规范**：第244条申请与批准后登记、第259/261条改正/关闭与罚款、宪法第3条产生方式与负责监督、第4条区域自治地位与自治权，以单一实例的 action/consequence/conditions 保全全部内容，并在 evidence 标明工程层可进一步拆分。

## 四、需工程修复清单

| 优先级 | 问题 | 涉及实例/条文 | 建议 |
|---|---|---|---|
| P0 | 清单成员误升格、纯列表引导句成例 | company-law-2023 root-864—866、root-881 | 落实本报告的合并/拒绝裁决；列表项只有在本身含独立规范效果时才成例。 |
| P0 | 法源/对象作主体 | company-law-2023 root-848/849、872—878；constitution root-20、37、38 | 禁止“法律/法规/国家/公司”等泛词直接替代具体义务主体、权限主体或责任对象。 |
| P1 | 条件自指与触发行为丢失 | company-law-2023 第250—253、257—264条；宪法第3—5条 | conditions 只保留触发事实、范围与累积/择一关系；主体、动作、后果分别归字段。 |
| P1 | 分句继承缺失 | company-law-2023 root-833—837、851、876、884、889—891、constitution root-25、33、38 | 继承前款/前句语境，但不得把平行规范串成继承链。 |
| P1 | 复合规范单行表示 | company-law-2023 第244、259、261、263条；宪法第3、4条 | 当前行已保全内容；工程模型应支持同条多动作、异主体/异模态分例。 |
| P2 | 定义与效果模态混淆 | company-law-2023 第243、247、265、266条；宪法第2、6—10条 | 对“所称/是指/属于/施行”建立 definition/effect 识别，避免 other 泛化。 |

## 五、需仲裁清单

- 本片没有 `needs_legal_review` 实例；以下为 **medium 置信度的建模口径**，建议工程/法律团队确认，但不影响已给出的文本解释：
  - `company-law-2023-a254-p0-root-864`：第254条主干未明示行为主体，本稿按公司法语境落实为“公司”；若模型要求严格文本明示，可改为“未标明”并在条件中保留两项行为。
  - `company-law-2023-a259-p0-root-873`、`company-law-2023-a261-p0-root-877`：采“公司登记机关享有可并处罚款权限”的口径；若 actor_role 只允许受罚对象，应另设处罚机关字段而不是改错主体。
  - `constitution-1982-a3-p1-root-8`、`a3-p2-root-9`、`a3-p3-root-10`、`a4-p2-root-16`：宪法组织原则兼含地位/效果/义务/权力，本稿分别按 duty/power 保全复合内容；如枚举更细，可拆分为地位效果与规范义务。
  - `constitution-1982-a4-p0-root-13/14`、`a5-p1-root-20`：条文未明示行为主体，分别保留“未标明”或还原“制定机关”；不得把“国家/地方性法规/法律”作为兜底主体。

## 六、100条逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或确认、拒绝理由 |
|---:|---|---|---|---|---|
| 1 | `company-law-2023-a240-p1-root-832` | company-law-2023 / 240 | corrected | high | duty / 公司 / 通过国家企业信用信息公示系统予以公告，公告期限不少于二十日 |
| 2 | `company-law-2023-a240-p1-root-833` | company-law-2023 / 240 | corrected | high | permission / 公司 / 在二十日内向公司登记机关申请注销公司登记 |
| 3 | `company-law-2023-a240-p2-root-834` | company-law-2023 / 240 | corrected | high | liability / 股东 / 对注销登记前的债务承担连带责任 |
| 4 | `company-law-2023-a241-p0-root-835` | company-law-2023 / 241 | corrected | high | permission / 公司登记机关 / 通过国家企业信用信息公示系统予以公告，公告期限不少于六十日 |
| 5 | `company-law-2023-a241-p0-root-836` | company-law-2023 / 241 | corrected | high | permission / 公司登记机关 / 注销公司登记 |
| 6 | `company-law-2023-a241-p1-root-837` | company-law-2023 / 241 | corrected | high | effect / 原公司股东、清算义务人 / 责任不受影响 |
| 7 | `company-law-2023-a242-p0-root-838` | company-law-2023 / 242 | corrected | high | procedure / 公司 / 依照有关企业破产的法律实施破产清算 |
| 8 | `company-law-2023-a243-p0-root-839` | company-law-2023 / 243 | corrected | high | definition / 外国公司 / 本法所称外国公司，是指依照外国法律在中华人民共和国境外设立的公司 |
| 9 | `company-law-2023-a244-p0-root-840` | company-law-2023 / 244 | corrected | high | duty / 外国公司 / 向中国主管机关提出申请，并提交其公司章程、所属国的公司登记证书等有关文件，经批准后，向公司登记机关依法办理登记，领取营业执照 |
| 10 | `company-law-2023-a244-p1-root-841` | company-law-2023 / 244 | corrected | high | procedure / 国务院 / 另行规定外国公司分支机构的审批办法 |
| 11 | `company-law-2023-a245-p0-root-842` | company-law-2023 / 245 | corrected | high | duty / 外国公司 / 在中华人民共和国境内指定负责该分支机构的代表人或者代理人，并向该分支机构拨付与其所从事的经营活动相适应的资金 |
| 12 | `company-law-2023-a245-p1-root-843` | company-law-2023 / 245 | corrected | high | procedure / 国务院 / 另行规定外国公司分支机构经营资金的最低限额 |
| 13 | `company-law-2023-a246-p0-root-844` | company-law-2023 / 246 | corrected | high | duty / 外国公司的分支机构 / 在其名称中标明该外国公司的国籍及责任形式 |
| 14 | `company-law-2023-a246-p1-root-845` | company-law-2023 / 246 | corrected | high | duty / 外国公司的分支机构 / 在本机构中置备该外国公司章程 |
| 15 | `company-law-2023-a247-p0-root-846` | company-law-2023 / 247 | corrected | high | definition / 外国公司在中华人民共和国境内设立的分支机构 / 不具有中国法人资格 |
| 16 | `company-law-2023-a247-p1-root-847` | company-law-2023 / 247 | corrected | high | liability / 外国公司 / 对其分支机构在中华人民共和国境内进行经营活动承担民事责任 |
| 17 | `company-law-2023-a248-p0-root-848` | company-law-2023 / 248 | corrected | high | duty / 经批准设立的外国公司分支机构 / 遵守中国的法律 |
| 18 | `company-law-2023-a248-p0-root-849` | company-law-2023 / 248 | corrected | high | prohibition / 经批准设立的外国公司分支机构 / 损害中国的社会公共利益 |
| 19 | `company-law-2023-a249-p0-root-850` | company-law-2023 / 249 | corrected | high | duty / 外国公司 / 依法清偿债务，依照本法有关公司清算程序的规定进行清算 |
| 20 | `company-law-2023-a249-p0-root-851` | company-law-2023 / 249 | corrected | high | prohibition / 外国公司 / 将其分支机构的财产转移至中华人民共和国境外 |
| 21 | `company-law-2023-a250-p0-root-852` | company-law-2023 / 250 | corrected | high | penalty / 公司 / 处以虚报注册资本金额百分之五以上百分之十五以下的罚款 |
| 22 | `company-law-2023-a250-p0-root-853` | company-law-2023 / 250 | corrected | high | penalty / 公司 / 处以五万元以上二百万元以下的罚款 |
| 23 | `company-law-2023-a250-p0-root-854` | company-law-2023 / 250 | corrected | high | penalty / 公司 / 被吊销营业执照 |
| 24 | `company-law-2023-a250-p0-root-855` | company-law-2023 / 250 | corrected | high | penalty / 直接负责的主管人员和其他直接责任人员 / 处以三万元以上三十万元以下的罚款 |
| 25 | `company-law-2023-a251-p0-root-856` | company-law-2023 / 251 | corrected | high | penalty / 公司 / 处以一万元以上五万元以下的罚款 |
| 26 | `company-law-2023-a251-p0-root-857` | company-law-2023 / 251 | corrected | high | penalty / 公司 / 处以五万元以上二十万元以下的罚款 |
| 27 | `company-law-2023-a251-p0-root-858` | company-law-2023 / 251 | corrected | high | penalty / 直接负责的主管人员和其他直接责任人员 / 处以一万元以上十万元以下的罚款 |
| 28 | `company-law-2023-a252-p0-root-859` | company-law-2023 / 252 | corrected | high | penalty / 公司的发起人、股东 / 处以五万元以上二十万元以下的罚款 |
| 29 | `company-law-2023-a252-p0-root-860` | company-law-2023 / 252 | corrected | high | penalty / 公司的发起人、股东 / 处以虚假出资或者未出资金额百分之五以上百分之十五以下的罚款 |
| 30 | `company-law-2023-a252-p0-root-861` | company-law-2023 / 252 | corrected | high | penalty / 直接负责的主管人员和其他直接责任人员 / 处以一万元以上十万元以下的罚款 |
| 31 | `company-law-2023-a253-p0-root-862` | company-law-2023 / 253 | corrected | high | penalty / 公司的发起人、股东 / 处以所抽逃出资金额百分之五以上百分之十五以下的罚款 |
| 32 | `company-law-2023-a253-p0-root-863` | company-law-2023 / 253 | corrected | high | penalty / 直接负责的主管人员和其他直接责任人员 / 处以三万元以上三十万元以下的罚款 |
| 33 | `company-law-2023-a254-p0-root-864` | company-law-2023 / 254 | corrected | medium | penalty / 公司 / 依照《中华人民共和国会计法》等法律、行政法规的规定受处罚 |
| 34 | `company-law-2023-a254-p1-一-865` | company-law-2023 / 254 | rejected | high | 这是第254条处罚事由的第一项，不是独立规范；已并入root-864的条件，避免把行为清单成员误升格为政府主体的other规范。 |
| 35 | `company-law-2023-a254-p2-二-866` | company-law-2023 / 254 | rejected | high | 这是第254条处罚事由的第二项，不是独立规范；已并入root-864的条件，独立成例会丢失处罚主体与法律后果。 |
| 36 | `company-law-2023-a255-p0-root-867` | company-law-2023 / 255 | corrected | high | penalty / 公司 / 对公司处以一万元以上十万元以下的罚款 |
| 37 | `company-law-2023-a256-p0-root-868` | company-law-2023 / 256 | corrected | high | penalty / 公司 / 对公司处以隐匿财产或者未清偿债务前分配公司财产金额百分之五以上百分之十以下的罚款 |
| 38 | `company-law-2023-a256-p0-root-869` | company-law-2023 / 256 | corrected | high | penalty / 直接负责的主管人员和其他直接责任人员 / 处以一万元以上十万元以下的罚款 |
| 39 | `company-law-2023-a257-p0-root-870` | company-law-2023 / 257 | corrected | high | penalty / 承担资产评估、验资或者验证的机构 / 依照《中华人民共和国资产评估法》、《中华人民共和国注册会计师法》等法律、行政法规的规定受处罚 |
| 40 | `company-law-2023-a257-p1-root-871` | company-law-2023 / 257 | corrected | high | liability / 承担资产评估、验资或者验证的机构 / 在其评估或者证明不实的金额范围内承担赔偿责任 |
| 41 | `company-law-2023-a258-p0-root-872` | company-law-2023 / 258 | corrected | high | liability / 公司登记机关负有责任的领导人员和直接责任人员 / 被依法给予政务处分 |
| 42 | `company-law-2023-a259-p0-root-873` | company-law-2023 / 259 | corrected | medium | permission / 公司登记机关 / 并处十万元以下的罚款 |
| 43 | `company-law-2023-a260-p0-root-874` | company-law-2023 / 260 | corrected | high | permission / 公司登记机关 / 吊销营业执照 |
| 44 | `company-law-2023-a260-p1-root-875` | company-law-2023 / 260 | corrected | high | duty / 公司登记机关 / 责令限期登记 |
| 45 | `company-law-2023-a260-p1-root-876` | company-law-2023 / 260 | corrected | high | penalty / 公司登记机关 / 处以一万元以上十万元以下的罚款 |
| 46 | `company-law-2023-a261-p0-root-877` | company-law-2023 / 261 | corrected | medium | permission / 公司登记机关 / 并处五万元以上二十万元以下的罚款 |
| 47 | `company-law-2023-a262-p0-root-878` | company-law-2023 / 262 | corrected | high | penalty / 公司 / 被吊销营业执照 |
| 48 | `company-law-2023-a263-p0-root-879` | company-law-2023 / 263 | corrected | high | liability / 公司 / 先承担民事赔偿责任 |
| 49 | `company-law-2023-a264-p0-root-880` | company-law-2023 / 264 | corrected | high | liability / 未标明 / 依法追究刑事责任 |
| 50 | `company-law-2023-a265-p0-root-881` | company-law-2023 / 265 | rejected | high | 这是“本法下列用语的含义”纯定义列表引导句，没有独立规范内容；具体定义由root-882至root-887承载，拒绝独立成例。 |
| 51 | `company-law-2023-a265-p1-一-882` | company-law-2023 / 265 | corrected | high | definition / 高级管理人员 / 高级管理人员是指公司的经理、副经理、财务负责人，上市公司董事会秘书和公司章程规定的其他人员 |
| 52 | `company-law-2023-a265-p2-二-883` | company-law-2023 / 265 | corrected | high | definition / 控股股东 / 控股股东是指其出资额占有限责任公司资本总额超过百分之五十或者其持有的股份占股份有限公司股本总额超过百分之五十的股东 |
| 53 | `company-law-2023-a265-p2-二-884` | company-law-2023 / 265 | corrected | high | definition / 控股股东 / 出资额或者持有股份的比例虽然低于百分之五十，但依其出资额或者持有的股份所享有的表决权已足以对股东会的决议产生重大影响的股东 |
| 54 | `company-law-2023-a265-p3-三-885` | company-law-2023 / 265 | corrected | high | definition / 实际控制人 / 实际控制人是指通过投资关系、协议或者其他安排，能够实际支配公司行为的人 |
| 55 | `company-law-2023-a265-p4-四-886` | company-law-2023 / 265 | corrected | high | definition / 公司控股股东、实际控制人、董事、监事、高级管理人员 / 关联关系是指公司控股股东、实际控制人、董事、监事、高级管理人员与其直接或者间接控制的企业之间的关系，以及可能导致公司利益转移的其他关系 |
| 56 | `company-law-2023-a265-p4-四-887` | company-law-2023 / 265 | corrected | high | definition / 国家控股的企业 / 国家控股的企业之间不仅因为同受国家控股而具有关联关系 |
| 57 | `company-law-2023-a266-p0-root-888` | company-law-2023 / 266 | corrected | high | effect / 未标明 / 本法自2024年7月1日起施行 |
| 58 | `company-law-2023-a266-p1-root-889` | company-law-2023 / 266 | corrected | high | duty / 本法施行前已登记设立的公司 / 逐步调整至本法规定的期限以内 |
| 59 | `company-law-2023-a266-p1-root-890` | company-law-2023 / 266 | corrected | high | permission / 公司登记机关 / 依法要求其及时调整 |
| 60 | `company-law-2023-a266-p1-root-891` | company-law-2023 / 266 | corrected | high | procedure / 国务院 / 规定具体实施办法 |
| 61 | `constitution-1982-a1-p0-root-1` | constitution-1982 / 1 | corrected | high | other / 中华人民共和国 / 中华人民共和国是工人阶级领导的、以工农联盟为基础的人民民主专政的社会主义国家 |
| 62 | `constitution-1982-a1-p1-root-2` | constitution-1982 / 1 | corrected | high | other / 中华人民共和国 / 社会主义制度是中华人民共和国的根本制度 |
| 63 | `constitution-1982-a1-p1-root-3` | constitution-1982 / 1 | corrected | high | prohibition / 任何组织或者个人 / 破坏社会主义制度 |
| 64 | `constitution-1982-a2-p0-root-4` | constitution-1982 / 2 | corrected | high | other / 人民 / 中华人民共和国的一切权力属于人民 |
| 65 | `constitution-1982-a2-p1-root-5` | constitution-1982 / 2 | corrected | high | definition / 全国人民代表大会和地方各级人民代表大会 / 人民行使国家权力的机关是全国人民代表大会和地方各级人民代表大会 |
| 66 | `constitution-1982-a2-p2-root-6` | constitution-1982 / 2 | corrected | high | right / 人民 / 依照法律规定，通过各种途径和形式，管理国家事务，管理经济和文化事业，管理社会事务 |
| 67 | `constitution-1982-a3-p0-root-7` | constitution-1982 / 3 | corrected | high | other / 中华人民共和国的国家机构 / 实行民主集中制的原则 |
| 68 | `constitution-1982-a3-p1-root-8` | constitution-1982 / 3 | corrected | medium | duty / 全国人民代表大会和地方各级人民代表大会 / 由民主选举产生，对人民负责，受人民监督 |
| 69 | `constitution-1982-a3-p2-root-9` | constitution-1982 / 3 | corrected | medium | duty / 国家行政机关、审判机关、检察机关 / 由人民代表大会产生，对它负责，受它监督 |
| 70 | `constitution-1982-a3-p3-root-10` | constitution-1982 / 3 | corrected | medium | duty / 中央和地方的国家机构 / 遵循在中央的统一领导下，充分发挥地方的主动性、积极性的原则 |
| 71 | `constitution-1982-a4-p0-root-11` | constitution-1982 / 4 | corrected | high | other / 中华人民共和国各民族 / 一律平等 |
| 72 | `constitution-1982-a4-p0-root-12` | constitution-1982 / 4 | corrected | high | duty / 国家 / 保障各少数民族的合法的权利和利益，维护和发展各民族的平等、团结、互助关系 |
| 73 | `constitution-1982-a4-p0-root-13` | constitution-1982 / 4 | corrected | medium | prohibition / 未标明 / 对任何民族的歧视和压迫 |
| 74 | `constitution-1982-a4-p0-root-14` | constitution-1982 / 4 | corrected | medium | prohibition / 未标明 / 破坏民族团结和制造民族分裂的行为 |
| 75 | `constitution-1982-a4-p1-root-15` | constitution-1982 / 4 | corrected | high | duty / 国家 / 根据各少数民族的特点和需要，帮助各少数民族地区加速经济和文化的发展 |
| 76 | `constitution-1982-a4-p2-root-16` | constitution-1982 / 4 | corrected | medium | power / 各少数民族聚居的地方 / 实行区域自治，设立自治机关，行使自治权 |
| 77 | `constitution-1982-a4-p2-root-17` | constitution-1982 / 4 | corrected | high | effect / 各民族自治地方 / 都是中华人民共和国不可分离的部分 |
| 78 | `constitution-1982-a4-p3-root-18` | constitution-1982 / 4 | corrected | high | right / 各民族 / 使用和发展自己的语言文字，保持或者改革自己的风俗习惯 |
| 79 | `constitution-1982-a5-p0-root-19` | constitution-1982 / 5 | corrected | high | duty / 国家 / 维护社会主义法制的统一和尊严 |
| 80 | `constitution-1982-a5-p1-root-20` | constitution-1982 / 5 | corrected | medium | prohibition / 法律、行政法规和地方性法规的制定机关 / 制定同宪法相抵触的法律、行政法规和地方性法规 |
| 81 | `constitution-1982-a5-p2-root-21` | constitution-1982 / 5 | corrected | high | duty / 一切国家机关和武装力量、各政党和各社会团体、各企业事业组织 / 遵守宪法和法律 |
| 82 | `constitution-1982-a5-p2-root-22` | constitution-1982 / 5 | corrected | high | duty / 未标明 / 予以追究 |
| 83 | `constitution-1982-a5-p3-root-23` | constitution-1982 / 5 | corrected | high | prohibition / 任何组织或者个人 / 有超越宪法和法律的特权 |
| 84 | `constitution-1982-a6-p0-root-24` | constitution-1982 / 6 | corrected | high | definition / 中华人民共和国 / 社会主义经济制度的基础是生产资料的社会主义公有制，即全民所有制和劳动群众集体所有制 |
| 85 | `constitution-1982-a6-p1-root-25` | constitution-1982 / 6 | corrected | high | effect / 社会主义公有制 / 消灭人剥削人的制度，实行各尽所能，按劳分配的原则 |
| 86 | `constitution-1982-a7-p0-root-26` | constitution-1982 / 7 | corrected | high | definition / 国营经济 / 国营经济是社会主义全民所有制经济，是国民经济中的主导力量 |
| 87 | `constitution-1982-a7-p0-root-27` | constitution-1982 / 7 | corrected | high | duty / 国家 / 保障国营经济的巩固和发展 |
| 88 | `constitution-1982-a8-p0-root-28` | constitution-1982 / 8 | corrected | high | definition / 农村各种形式的合作经济 / 农村人民公社、农业生产合作社和其他生产、供销、信用、消费等各种形式的合作经济，是社会主义劳动群众集体所有制经济 |
| 89 | `constitution-1982-a8-p0-root-29` | constitution-1982 / 8 | corrected | high | right / 参加农村集体经济组织的劳动者 / 在法律规定的范围内经营自留地、自留山、家庭副业和饲养自留畜 |
| 90 | `constitution-1982-a8-p1-root-30` | constitution-1982 / 8 | corrected | high | definition / 城镇各种形式的合作经济 / 城镇中的手工业、工业、建筑业、运输业、商业、服务业等行业的各种形式的合作经济，都是社会主义劳动群众集体所有制经济 |
| 91 | `constitution-1982-a8-p2-root-31` | constitution-1982 / 8 | corrected | high | duty / 国家 / 保护城乡集体经济组织的合法的权利和利益，鼓励、指导和帮助集体经济的发展 |
| 92 | `constitution-1982-a9-p0-root-32` | constitution-1982 / 9 | corrected | high | effect / 国家 / 矿藏、水流、森林、山岭、草原、荒地、滩涂等自然资源属于国家所有，即全民所有 |
| 93 | `constitution-1982-a9-p0-root-33` | constitution-1982 / 9 | corrected | high | effect / 集体 / 由法律规定属于集体所有的森林和山岭、草原、荒地、滩涂除外 |
| 94 | `constitution-1982-a9-p1-root-34` | constitution-1982 / 9 | corrected | high | duty / 国家 / 保障自然资源的合理利用，保护珍贵的动物和植物 |
| 95 | `constitution-1982-a9-p1-root-35` | constitution-1982 / 9 | corrected | high | prohibition / 任何组织或者个人 / 用任何手段侵占或者破坏自然资源 |
| 96 | `constitution-1982-a10-p0-root-36` | constitution-1982 / 10 | corrected | high | effect / 国家 / 城市的土地属于国家所有 |
| 97 | `constitution-1982-a10-p1-root-37` | constitution-1982 / 10 | corrected | high | effect / 集体 / 农村和城市郊区的土地属于集体所有 |
| 98 | `constitution-1982-a10-p1-root-38` | constitution-1982 / 10 | corrected | high | effect / 集体 / 宅基地和自留地、自留山属于集体所有 |
| 99 | `constitution-1982-a10-p2-root-39` | constitution-1982 / 10 | confirmed_correct | high | 维持原实例：permission / 国家 / 依照法律规定对土地实行征用；条件、阶段、引文及无继承均正确。 |
| 100 | `constitution-1982-a10-p3-root-40` | constitution-1982 / 10 | corrected | high | prohibition / 任何组织或者个人 / 侵占、买卖、出租或者以其他形式非法转让土地 |

## 七、校验结论

- JSONL 行数=100，norm_id 顺序与输入完全一致，无重复、无遗漏。
- 所有 corrected 行均含完整 template/applicability，actor_role、stage、priority 一致；conditions/exceptions 均为带 text、polarity、scope 的对象。
- 所有 corrected_quote 均为对应 normalized 条文的唯一连续子串；其余引文无需修正。
- 所有 inherited_from 引用均存在且非自引用；本片 table 全部为空，无表格元数据错误。
