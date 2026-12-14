# major 缺陷关闭复核（round2）

## 结论

| 记录 | 历史缺陷 | 当前判定 | 结论 |
|---|---|---|---|
| `repeat-06:REP-0001` | 劳动合同法九处“承担赔偿责任”共用过粗模板，触发违法行为未进入条件，责任主体错标 | `closed_fixed` | 关闭 |
| `repeat-06:REP-0019` | 立法法第111条动作被截成“根据”，审查主体错标为审查对象，专项审查被误判为 duty | `closed_fixed` | 关闭 |

两项均已在当前 `cnlaw/semantic_extract.py` 与当前 `data/semantic/inventory_v2.json` 中真正修复，不是通过压缩候选或隐藏实例达成。16 条历史回归断言对“已提交 inventory”和“当前代码内存重抽取”分别运行，均为 16/16 通过；两者针对相关规范逐字段一致。

## 复核基线

- `data/semantic/inventory_v2.json`：`schema_version=3`，107 个文档，26878 条规范，485 条定义。
- `data/semantic/gold/candidates.jsonl`：3161 条候选，`review_key` 唯一。
- 历史报告中的库存数字已过期：`reviews/legal-experts/major-defects.md/json` 记为 26617 条，`reviews/engineering/major-defects-implementation.md` 记为区域模块接入前的 26320 条。当前区域模块合并后的 inventory 为 26878 条，本复核以当前 inventory 为准，并用当前抽取器对 `data/normalized/labor-contract-law-2012.json` 与 `data/normalized/legislation-law-2023.json` 重新抽取交叉验证。
- 重抽取一致性：劳动合同法相关 25 条规范、立法法第111条 4 条规范，与已提交 inventory 的 modality、actor_role、action_key、consequence、stage、conditions、exceptions 全部一致（`fresh_only=0`、`committed_only=0`）。

## 一、repeat-06:REP-0001：劳动合同法通用责任模板

### 历史缺陷

`tpl:labor-contract-law-2012:duty:承担赔偿责任` 覆盖第80、81、84、86、88、89、90、93、95条共9处；仅共享“承担赔偿责任”这一通用法定后果，条件只剩“给劳动者造成损害的”，且第80、81、84、88、89条主体错标为劳动者，第90条错标为用人单位，第86条未识别“有过错的一方”，第95条错标为用人单位，第93条未识别“该单位或者其出资人”。

### 当前 inventory 实际规范实例

| 条 | 规范 ID | 主体 | 触发行为/条件（节选） | 模态 | 后果 |
|---|---|---|---|---|---|
| 80 | `labor-contract-law-2012-a80-p0-root-259` | 用人单位 | 规章制度违反法律、法规规定；给劳动者造成损害 | liability | 承担赔偿责任 |
| 81 | `labor-contract-law-2012-a81-p0-root-261` | 用人单位 | 未载明必备条款或未交付合同文本；给劳动者造成损害 | liability | 承担赔偿责任 |
| 84 | `labor-contract-law-2012-a84-p1-root-268` | 用人单位 | 违法以担保等名义收取财物；给劳动者造成损害 | liability | 承担赔偿责任 |
| 86 | `labor-contract-law-2012-a86-p0-root-277` | 有过错的一方 | 劳动合同被确认无效；给对方造成损害 | liability | 承担赔偿责任 |
| 88 | `labor-contract-law-2012-a88-p0-root-281` | 用人单位 | 第（一）至（四）项违法用工情形；给劳动者造成损害 | liability | 承担赔偿责任 |
| 89 | `labor-contract-law-2012-a89-p0-root-287` | 用人单位 | 未出具解除/终止书面证明；给劳动者造成损害 | liability | 承担赔偿责任 |
| 90 | `labor-contract-law-2012-a90-p0-root-288` | 劳动者 | 违法解除、违反保密义务或竞业限制；给用人单位造成损失 | liability | 承担赔偿责任 |
| 93 | `labor-contract-law-2012-a93-p0-root-296` / `-297` | 该单位或者其出资人 | 不具备合法经营资格、劳动者已付出劳动；给劳动者造成损害 | duty / liability | 支付劳动报酬、经济补偿、赔偿金 / 承担赔偿责任 |
| 95 | `labor-contract-law-2012-a95-p0-root-299` | 劳动行政部门和其他有关主管部门及其工作人员 | 玩忽职守、不履行法定职责或违法行使职权；给劳动者或用人单位造成损害 | liability | 承担赔偿责任 |

辅助实例：第95条行政处分见 `-300`，刑事责任见 `-301`，与赔偿责任分属不同规范。

### 关键字段核对

- 9 个 `承担赔偿责任` 实例的 `template.id` 互不相同（`count=9 unique=9`），第80与第89条模板键不相交。
- `action_key` 均为 `赔偿·<触发行为>`，不再以“承担赔偿责任”单独充当规则身份；通用后果保留在 `consequence`。
- 模板键包含主体与阶段：`actor_role in template.id`、`stage in template.id` 对9个实例全部成立。
- 第80、81、84、89条的行政“责令改正”与民事赔偿分属不同模态，未相互继承（80/81/89：`procedure` vs `liability`；84：`penalty`、`procedure` vs `liability`）。
- 第88条赔偿规则条件已并入（一）强迫劳动、（二）违章指挥/强令冒险作业、（三）侮辱体罚殴打非法搜查拘禁、（四）劳动条件恶劣等四项。

### 断言结果

A07、A08、A09、A10、A11、A12、A13、A14、A15 共9条全部通过。结论：`closed_fixed`。

### 非阻断残留

- 第84条第3款“劳动者依法解除或者终止劳动合同，用人单位扣押档案”作为独立 `procedure` 实例，其 `actor_role` 仍记为劳动者，属“对象作主体”的局部噪声；该实例不属于本记录所指9个赔偿责任实例。
- 第88条（二）至（四）项自身作为 `other` 分项实例，个别主体仍按句中名词标为劳动者；赔偿主规则主体与条件已正确。
- 部分 liability 条件字段含程序性附句或重复合并条件（如第86、90、95条），但触发行为、损害/损失、责任主体三项核心语义均在，且不影响模板键唯一性与断言。

以上均不影响 REP-0001 所涉“通用责任模板”缺陷的关闭，建议作为独立 minor 项后续清理。

## 二、repeat-06:REP-0019：立法法第111条备案审查

### 历史缺陷

“根据”被截为动作键，审查主体被标为地方性法规/政府，专项审查因“需要”被判为 duty，备案审查阶段缺失，对象范围跨款混乱。

### 当前 inventory 实际规范实例

| 款 | 规范 ID | 主体 | 动作 | 模态 | 阶段 | 条件 |
|---|---|---|---|---|---|---|
| 一 | `legislation-law-2023-a111-p0-root-299` | 全国人民代表大会专门委员会、常务委员会工作机构 | 对报送备案的行政法规、地方性法规、自治条例和单行条例等进行主动审查 | permission | record_review | 报送备案 |
| 一 | `legislation-law-2023-a111-p0-root-300` | 全国人民代表大会专门委员会、常务委员会工作机构 | 根据需要进行专项审查 | permission | record_review | 报送备案、根据需要 |
| 二 | `legislation-law-2023-a111-p1-root-301` | 国务院备案审查工作机构 | 对报送备案的地方性法规、自治条例和单行条例、部门规章和省级政府规章进行主动审查 | permission | record_review | 报送备案 |
| 二 | `legislation-law-2023-a111-p1-root-302` | 国务院备案审查工作机构 | 根据需要进行专项审查 | permission | record_review | 报送备案、根据需要 |

### 关键字段核对

- 第111条共4个实例，`stage` 全部为 `record_review`，`modality` 全部为 `permission`。
- 第二款两个实例主体均为“国务院备案审查工作机构”，不是“政府”“地方性法规”或泛称“机构”。
- `action_key` 无“根据”“并”“对”“按照”“依照”等残片，也不以“并”结尾。
- 专项审查条件含“根据需要”，未因“需要”被判为 duty。
- 第一款主动审查对象含“行政法规”；第二款主动审查对象不含“行政法规”。
- 4 个 `template.id` 互不相同，两款及同款主动/专项审查均分键。

### 断言结果

A01、A02、A03、A04、A05、A06、A16 共7条全部通过。结论：`closed_fixed`。

### 非阻断建议

专项审查 `action_key` 为“根据需要进行专项审查”，其中“根据需要”已单列为条件；后续可规范为“进行专项审查”，不影响语义正确性与本记录关闭。同类备案审查条款的存量风险仍按 `reviews/engineering/major-defects-corpus-audit.json` 跟踪。

## 三、16条回归断言逐条结果

对已提交 inventory 与当前代码内存重抽取分别运行，结果一致，均为 16/16：

| ID | 维度 | 断言 | 结果 | 证据 |
|---|---|---|---|---|
| A01 | 主体/动作 | 111条一款抽出主动审查与专项审查两个权限实例，主体含专门委员会和常委会工作机构 | PASS | permissions=2；actor=全国人民代表大会专门委员会、常务委员会工作机构 |
| A02 | 主体 | 111条二款两个实例主体均为国务院备案审查工作机构 | PASS | p1_actors=['国务院备案审查工作机构'] |
| A03 | 动作 | 111条 action_key 不得为根据/并/对等残片，也不得以并结尾 | PASS | bad=[] |
| A04 | 动作/条件 | 专项审查为 permission 且条件含根据需要，不得判为 duty | PASS | 2个专项实例均为 permission，条件“报送备案 根据需要” |
| A05 | 阶段 | 111条所有实例为备案审查阶段 | PASS | stages=['record_review'] |
| A06 | 对象 | 一款主动审查对象含行政法规，二款不含 | PASS | p0=True p1=True |
| A07 | 主体 | 80/81/84/89条赔偿责任主体为用人单位 | PASS | 四条的赔偿实例主体均为“用人单位” |
| A08 | 主体/条件 | 88条赔偿主体为用人单位，条件保留各项违法用工行为 | PASS | actor=用人单位；条件含强迫劳动、违章指挥、劳动条件恶劣及（一）至（四） |
| A09 | 主体/条件 | 90条赔偿主体为劳动者，条件含违法解除、保密、竞业限制 | PASS | actor=劳动者；条件四项关键词齐全 |
| A10 | 主体/条件 | 86条赔偿主体为有过错的一方，含合同无效且造成损害 | PASS | actor=有过错的一方；条件含劳动合同、被确认无效、给对方造成损害 |
| A11 | 主体/动作 | 95条赔偿主体含劳动行政部门、其他有关主管部门及其工作人员；行政处分与刑事责任另例 | PASS | actor=劳动行政部门和其他有关主管部门及其工作人员；consequence 含行政处分、追究刑事责任 |
| A12 | 主体/条件 | 93条支付劳动报酬、经济补偿、赔偿金主体为该单位或者其出资人 | PASS | actors=['该单位或者其出资人'] |
| A13 | 模板键 | 九处承担赔偿责任不得共用同一模板键；第80与89条必须分键 | PASS | count=9 unique=9；80/89模板键不相交 |
| A14 | 模板键 | 承担赔偿责任进入 consequence，不得作为唯一规则身份 | PASS | 9/9 满足 consequence、action_key、conditions、actor/stage 入键 |
| A15 | 动作/阶段 | 同条行政责令改正与民事赔偿分别成例，不互相继承模态 | PASS | 80/81/84/89 的行政模态与 liability 均不相交 |
| A16 | 模板键 | 111条两款及同款主动/专项审查模板键均不同 | PASS | p0=2 p1=2 total=4，4个ID唯一 |

## 四、黄金集更新与完整性

### 更新内容

仅修改 `data/semantic/gold/candidates.jsonl` 中两条记录，其他3159条候选内容逐字段未变：

| 记录 | 字段 | 更新前 | 更新后 |
|---|---|---|---|
| `repeat-06:REP-0001` | `adjudication_status` | `needs_human_review` | `closed_fixed` |
| `repeat-06:REP-0001` | `reasoning` / `recommendation` | 历史“建议修复”表述 | 记录当前 inventory 实证与关闭结论 |
| `repeat-06:REP-0019` | `adjudication_status` | `needs_human_review` | `closed_fixed` |
| `repeat-06:REP-0019` | `reasoning` / `recommendation` | 历史“建议修复”表述 | 记录当前 inventory 实证与关闭结论 |

`verdict`（均为 `model_artifact`）、`confidence`、`severity`、`evidence`、`norm_ids`、`template_ids` 等字段未改动。

### 重建结果

- `summary.json`：`reviewed=3161`、`missing=0`；`by_verdict` 保持 `model_artifact=1533`、`not_issue=671`、`external_law_dependency=957`；`by_adjudication_status` 变为 `accepted=2202`、`closed_fixed=2`、`needs_external_review=957`；`negative_regression_cases=2204`、`positive_cases=957`、`adjudication_policy=external-policy-1.0.0`、`relabels_applied=35`。
- `regression_negatives.jsonl`：2204条，与更新前相比仅上述两条记录的三个字段变化。
- `regression_positives.jsonl`：957条，内容与更新前一致。

### 校验

- `python -m cnlaw.cli gold-verify`：`ok=true`，candidates=3161，negatives=2204，positives=957，errors=[]。
- `python -m unittest tests.test_major_defects_regression -v`：1个测试通过，16/16断言通过。
- `python -m unittest tests.test_semantic_positive_regression -v`：7个测试全部通过（含黄金集计数冻结校验）。
- `python -m unittest discover -s tests -v`：83个测试全部通过。

## 五、边界与结论

- 未修改 `data/semantic/inventory_v2.json`、`cnlaw/semantic_extract.py` 或其他源码，也未修改其他候选记录。
- 两项历史 major 记录均判定为 `closed_fixed`：当前代码重抽取与已提交 inventory 一致，且16条回归断言全部通过。
- 历史复核报告中的库存数字已过期，不能据其“仍存在”结论否定当前修复；本次以当前 inventory 和当前抽取器为准。
