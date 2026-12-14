你是china-law-lean项目的审计测试工程师。仓库位于 E:\法律+AI计划\05-Lean的形式化\china-law-lean。

任务：建立真阳性回归集，证明审计器不会把所有候选都压掉。

必须读取：
1. cnlaw/semantic_audit.py
2. cnlaw/semantic_extract.py
3. data/semantic/gold/regression_negatives.jsonl
4. reviews/legal-experts/major-defects.json
5. reviews/legal-experts/external-policy.json

要求：
- 构造至少30个合成或人工确认的真阳性用例，覆盖：
  - 同主体同条件义务/禁止冲突；
  - 同主体同条件许可/禁止冲突；
  - 同源区间真实重复规范；
  - 同作用域真实定义冲突；
  - 真正无锚定义循环；
  - 金额下限大于上限；
  - 期限下限大于上限；
  - 悬空内部引用；
  - 真实外部法依赖。
- 每个用例包含输入规范、预期故障规则、预期严重度和理由。
- 将真阳性接入测试，确保当前审计器能检出；若不能检出，修复审计器。
- 同时回归2194个负例，确保真阳性增加后误报不失控。
- 输出精确率、召回率和混淆矩阵。

输出：
1. data/semantic/regression/positive_cases.jsonl
2. tests/test_semantic_positive_regression.py
3. reviews/engineering/positive-regression.md
4. reviews/engineering/positive-regression-evaluation.json

验收：真阳性全部检出；负例回归通过；全量测试通过。
