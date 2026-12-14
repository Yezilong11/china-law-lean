# external-policy-1.0.0 实现报告

- policy_version：`external-policy-1.0.0`
- 实现对象：`cnlaw/reference_classifier.py`、`cnlaw/semantic_audit.py`
- 日期：2026-12-14
- 黄金集：按所有权许可，仅将第58条 `external-01:EXT-0049`、`external-01:EXT-0072` 两条裁决更新为 `model_artifact / minor / high`；其余建议只输出到改判建议文件，不改黄金集。

## 一、实现摘要

分类器从“见到书名号即外部依赖”改为按 `decision_order` 短路判定的适用效果模型：

1. **先判句法功能，再识别法源。** 书名号本身不再产生外部依赖；只有出现适用、权限/保留、授权或实质补足规范的句法才判 `is_external=true`。
2. **片段级拆分。** 以 `。；;` 切句后逐片段判定，内部引用、自治文件、证书表单、废止/施行片段各自成标签，但不再整句短路；同句中的真实外部依赖仍被识别。
3. **立法依据分离。** “根据/依据《X》……制定本条例”判为 `legislative_basis`，`is_external=false`，`dependency_function=basis`，不计入适用型外部依赖。
4. **语料内跨文档仍为外部。** 被引法源命中 `data/normalized` 标题时输出 `corpus_presence=in_corpus`，不降级为内部引用，也不存在 `in_corpus => internal_reference` 规则。
5. **多标签输出。** 同一片段可同时得到 `reservation` 与 `private_autonomy` 等标签，主类按 `foreign_law > treaty > judicial_interpretation > named_* > normative_list > authority > reservation > generic_*` 排序，并保留 `all_categories`。

## 二、新增字段

`ReferenceClassification` 现输出：

- `category`
- `is_external`
- `dependency_function`：`application / authority / basis / mention / historical / none`
- `source_kind`：`law / administrative_regulation / department_rule / local_rule / department_normative_document / normative_list / international_treaty / judicial_interpretation / foreign_law`
- `corpus_presence`：`in_corpus / out_of_corpus / unknown / not_applicable`
- `target_status`：`resolved / unresolved / not_applicable`
- `all_categories`
- `sources`
- `exception_scope`（保留型外部例外的段落作用域）
- `reason`、`evidence_span`

`semantic_audit.detect_external_refs` 会把上述字段及 `reason` 写入每条 `external_law_dependency` 证据，便于复核分类原因。

## 三、决策顺序落地

| 步骤 | 类别 | 实现要点 |
|---|---|---|
| 1 | `no_reference_span` | 无书名号、无法源、无概括法源短语时返回 |
| 2 | `repeal_commencement` | 仅历史片段成标签，不吞同句适用 |
| 3 | `legislative_basis` | `根据/依据 + 制定` 且无独立适用分句 |
| 4 | `internal_reference` | `本法/本条例/本条/前款…` 片段屏蔽后继续扫描 |
| 5 | `private_autonomy` | 章程、决议、约定、村规民约等 |
| 6 | `certificate_form` | 许可证、资格证、格式文本、申请书、决定书等对象 |
| 7 | `foreign_law` | 准据法、住所地法、行为地法、法院地法等 |
| 8 | `treaty` | 条约/议定书/公约，或互惠+协助规则 |
| 9 | `judicial_interpretation` | 具体司法解释，排除“加强司法解释工作” |
| 10 | `named_*` | 标题类型 + 申请功能双重确认，后缀不自动升级为行政法规 |
| 11 | `authority` | 法律保留、授权、变通限制及“不得对宪法/民族区域自治法变通” |
| 12 | `reservation` | 有法律/行政法规/法规主语且为“另有规定/从其规定/除外”结构 |
| 13 | `generic_application` | “依照法律、法规的规定……”等实质补足规范，允许 `target_status=unresolved` |
| 14 | `generic_mention` | 独立审判、起诉权利、法定权限程序等原则宣示 |
| 15 | `none` | 兜底 |

## 四、第58条裁决的落实

- `article_58_exception_scope()` 固化 `applies_to_paragraphs=["58.1"]`、`does_not_apply_to_paragraphs=["58.2","58.3"]`、`inheritance="paragraph_local_only"`。
- `article_58_paragraphs()` 生成三款记录：58.2 为独立、无例外的格式文本免费禁止，`external_reference=false`、`inherits_exception=false`。
- 分类器对 58.2 原文“行政机关提供行政许可申请书格式文本，不得收费。”判为 `certificate_form` / `is_external=false`，不继承第一款的保留型外部依赖。
- 详细验证见 `reviews/engineering/ambiguity-58-implementation.md` 与 `ambiguity-58-regression.json`。

## 五、回归断言

`tests/test_external_policy.py` 覆盖：

- `EXT-0012=true`、`EXT-0129=false`、`EXT-0137=true`、`EXT-0008=true`、`EXT-0014=false`、`EXT-0089=true`。
- `EXT-0045` 同时得到 `reservation=true` 与 `private_autonomy=false` 片段。
- 语料内 `船舶吨税法` 引用为 `is_external=true` 且 `corpus_presence=in_corpus`。
- 证书表单、废止片段不吞同句适用；书名号不自动为 true。
- 第58条两款文本相同、例外作用域相同、第二款无外部依赖。

全部测试结果：`83 passed`。语义审计：数据错误 `0`，启发式复核 `0`，冻结负例 `40/40`，外部依赖候选 `1064`（未通过关闭外部依赖规避验收）。

## 六、评估（2,122 条 external_reference 候选）

- `adjudication_policy = external-policy-1.0.0`
- 黄金集已按政策应用 35 条改判：`external_law_dependency=957`、`model_artifact=1533`、`not_issue=671`、`ambiguity=0`。
- 评估脚本：`tools/evaluate_external_policy.py`，结果：`reviews/engineering/external-policy-evaluation.json`。分类器以候选 `evidence` 文本判定，期望值取 `verdict == external_law_dependency`。

| 口径 | precision | recall | accuracy | TP/FP/FN |
|---|---|---|---|---|
| 历史基线（改动前，旧标签） | 0.809 | 0.838 | 0.836 | 809 / 191 / 156 |
| 黄金集已按政策改判 + 新分类器 | 0.836 | 0.731 | 0.814 | 700 / 137 / 257 |

- 旧标签在泛指法律表述上跨切片不一致，且把若干真实概括适用标为 `model_artifact`；新政策收紧 `mention/basis` 后召回下降属于预期，precision 反而高于旧基线。
- 细分指标：具名依赖召回 `0.729`（582 条），泛指依赖精确率 `0.768`（预测 469 条），`basis/mention` 误判为外的数量为 `basis=28`、`mention=55`。
- `corpus_presence` 分布：`in_corpus=86`、`out_of_corpus=159`、`unknown=592`、`not_applicable=1285`。

## 七、改判建议

改判建议单独输出为 `reviews/engineering/external-policy-relabels.json`（含 external-policy 的 `relabel_suggestions` 以及第58条 `EXT-0049/EXT-0072` 改判记录）。协调者已按 `adjudication_policy=external-policy-1.0.0` 将 35 条改判应用至黄金集并重新生成 `data/semantic/gold/`；本文件与评估 JSON 均记录该政策版本。
