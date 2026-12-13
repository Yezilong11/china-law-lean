# 语义层 v3：黄金复核驱动改进

## 输入

- 107 个官方 DOCX、9,069 条条文；
- LEGO 民法典专家图谱；
- 3,161 个语义候选的 Orca 多智能体复核；
- 2,194 个负例回归用例；
- 967 个正例或外部复核用例。

## 复核结论

- `confirmed_issue`：0；
- `model_artifact`：1,534；
- `not_issue`：660；
- `external_law_dependency`：965；
- `ambiguity`：2。

没有候选被确认为真实规范冲突、定义冲突、循环或规则重复。主要问题是抽取、匹配、归属和外部引用口径。

## v3 改进

1. **外部引用分类器**
   - 区分内部引用、指名法律、行政法规、司法解释、外国法、国际条约、原则性授权、普通提及、自治文件、废止条款、证书表单名。
2. **模板键**
   - 纳入主体、阶段、条件和例外，不再仅用模态 + 动作短语。
3. **附表/附件隔离**
   - 1,009 个附表、附件、表格碎片不再作为规范实例。
4. **动作质量过滤**
   - 拒绝“根据”“转让”“人员”等残片。
5. **适用性判断**
   - 识别仲裁协议、案件相关性、培训合格等互斥条件；
   - 尊重 `inherited_from`、款号和法定例外；
   - 识别“协商一致”双边行为。
6. **主体与定义**
   - 增加“劳动者”“乡村医生”等主体；
   - 定义术语取“所称/是指”后的词，拒绝“前款”“本条例”。

## 全量结果

- 规范实例：26,617；
- 定义：196；
- 数据一致性错误：0；
- 启发式复核候选：0；
- 外部法依赖候选：1,569；
- 旧负例回归：40/40；
- LEGO 正文匹配：1,260/1,260。

## 外部引用分类器评估

在 2,122 个黄金外部引用候选上：

- TP：809；
- TN：966；
- FP：191；
- FN：156；
- 精确率：80.9%；
- 召回率：83.8%；
- 准确率：83.6%。

黄金标签在“原则性授权 vs 普通提及”上存在跨批次口径不一致，因此该指标是保守参考，不代表法律解释准确率。

## 复现

```bash
python -m cnlaw.cli semantic-verify
python tools/aggregate_orca_reviews.py
python tools/build_gold_dataset.py
python -m cnlaw.cli gold-verify
python -m cnlaw.cli semantic-query --document civil-code-2020 --article 395
python -m cnlaw.cli semantic-report
python -m unittest discover -s tests -v
lake build
```
