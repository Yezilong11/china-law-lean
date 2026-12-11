# 《行政处罚法》（2021）完整检验

本目录对《中华人民共和国行政处罚法》（2021 年修订）全部 86 条建立规范清单，并对核心决定与执行程序建立 Lean 状态机。

## 文件

- `build_inventory.py`：生成 86 条规范清单；
- `inventory.json`：167 条规范标注，覆盖全部条文；
- `schema.json`：规范清单 schema；
- `check_inventory.py`：覆盖、引用、模态冲突和程序锚点检查；
- `report.json` / `report.md`：机器报告与研究摘要；
- `../../../lean/ChinaLaw/Studies/AdministrativePunishment.lean`：程序状态机与 13 个 Lean 定理。

## 复现

```bash
python studies/administrative_punishment_2021/build_inventory.py
python studies/administrative_punishment_2021/check_inventory.py
lake build
```

## 当前结论

- 条文覆盖：86/86；
- 规范条目：167；
- 直接进入状态机的条文：42；
- 已确认机械或模态错误：0；
- 待法律复核候选：15。

0 错误只表示已实现检查下内部一致，不是法律意见。15 个候选涉及告知与放弃例外、听证与法制审核顺序、简易程序分流、罚缴分离、期限性质、行刑衔接和外部法依赖等。
