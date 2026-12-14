# norm-c004 规范实例复核报告

## 范围与方法

- 复核文件：`reviews/round2/norm-review/slices-compact/norm-c004.jsonl`，共 **100** 个实例，全部覆盖。
- 对应文档：`data/normalized/administrative-licensing-law-2003.json`《中华人民共和国行政许可法》（2003），第12—42条。
- 交叉核对：`data/semantic/inventory_v2.json` 中同100个规范实例；`reviews/legal-experts/major-defects.md/json` 的主体、动作、条件与拆分原则；`reviews/legal-experts/skipped-fragments.md/json` 的规范优先与表格/附件隔离原则。
- 本切片100个实例均为 `region=main`、`table={}`，不涉及 skipped-fragments 所揭示的表格或附件误隔离；但沿用其“规范优先于结构碎片”和“列表/例外不得丢失”的复核口径。
- 官方来源：国家法律法规数据库，https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf616a602c1。本次以仓库 normalized 官方文本为准，未修改 inventory、黄金集或源码。

## 统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 11 | 11% |
| corrected | 85 | 85% |
| rejected | 4 | 4% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 92 |
| medium | 8 |
| low | 0 |

## 主要结论

- 确认正确 **11** 条；需修正 **85** 条；应拒绝 **4** 条；无需仲裁 **0** 条。
- 高频问题：列表项被抽成独立名词化规范、主体/对象混淆、条件混入主体或错误继承、例外未进入 exceptions、动作残片、程序阶段过泛、复合禁止/义务的 quote 未拆分。
- 4条拒绝实例均为同 span 的错误重复或模态/主体碎片：a15-p1-root-42、a32-p3-三-89、a35-p0-root-98、a42-p0-root-116。
- 需新增拆分实例：第24条第二款“监督义务/法律责任”建议拆为两条；第32条第四项“补正告知义务/逾期视为受理”建议拆为两条。对应本切片保留实例已在 corrected_template/consequence 中给出可执行修正。

## 工程修复清单（按问题类型）

### 列表项继承（14）

- `administrative-licensing-law-2003-a12-p1-一-23`
- `administrative-licensing-law-2003-a12-p2-二-24`
- `administrative-licensing-law-2003-a12-p3-三-25`
- `administrative-licensing-law-2003-a12-p4-四-26`
- `administrative-licensing-law-2003-a12-p5-五-27`
- `administrative-licensing-law-2003-a12-p6-六-28`
- `administrative-licensing-law-2003-a13-p1-一-30`
- `administrative-licensing-law-2003-a13-p2-二-31`
- `administrative-licensing-law-2003-a13-p3-三-32`
- `administrative-licensing-law-2003-a13-p4-四-33`
- `administrative-licensing-law-2003-a39-p1-一-108`
- `administrative-licensing-law-2003-a39-p2-二-109`
- `administrative-licensing-law-2003-a39-p3-三-110`
- `administrative-licensing-law-2003-a39-p4-四-111`

### 重复拒绝（4）

- `administrative-licensing-law-2003-a15-p1-root-42`
- `administrative-licensing-law-2003-a32-p3-三-89`
- `administrative-licensing-law-2003-a35-p0-root-98`
- `administrative-licensing-law-2003-a42-p0-root-116`

### 拆分（8）

- `administrative-licensing-law-2003-a15-p1-root-44`
- `administrative-licensing-law-2003-a15-p1-root-45`
- `administrative-licensing-law-2003-a24-p1-root-64`
- `administrative-licensing-law-2003-a27-p1-root-71`
- `administrative-licensing-law-2003-a27-p1-root-72`
- `administrative-licensing-law-2003-a32-p4-四-90`
- `administrative-licensing-law-2003-a40-p0-root-113`
- `administrative-licensing-law-2003-a40-p0-root-114`

### 主体（49）

- `administrative-licensing-law-2003-a12-p1-一-23`
- `administrative-licensing-law-2003-a12-p2-二-24`
- `administrative-licensing-law-2003-a12-p3-三-25`
- `administrative-licensing-law-2003-a12-p4-四-26`
- `administrative-licensing-law-2003-a12-p5-五-27`
- `administrative-licensing-law-2003-a12-p6-六-28`
- `administrative-licensing-law-2003-a13-p1-一-30`
- `administrative-licensing-law-2003-a13-p2-二-31`
- `administrative-licensing-law-2003-a13-p3-三-32`
- `administrative-licensing-law-2003-a14-p0-root-35`
- `administrative-licensing-law-2003-a14-p1-root-36`
- `administrative-licensing-law-2003-a15-p0-root-38`
- `administrative-licensing-law-2003-a15-p0-root-39`
- `administrative-licensing-law-2003-a15-p1-root-45`
- `administrative-licensing-law-2003-a16-p2-root-48`
- `administrative-licensing-law-2003-a16-p3-root-49`
- `administrative-licensing-law-2003-a16-p3-root-50`
- `administrative-licensing-law-2003-a18-p0-root-52`
- `administrative-licensing-law-2003-a19-p0-root-53`
- `administrative-licensing-law-2003-a20-p0-root-54`
- `administrative-licensing-law-2003-a20-p0-root-55`
- `administrative-licensing-law-2003-a20-p1-root-56`
- `administrative-licensing-law-2003-a20-p2-root-57`
- `administrative-licensing-law-2003-a21-p0-root-58`
- `administrative-licensing-law-2003-a23-p0-root-60`
- `administrative-licensing-law-2003-a24-p0-root-63`
- `administrative-licensing-law-2003-a24-p2-root-65`
- `administrative-licensing-law-2003-a24-p2-root-66`
- `administrative-licensing-law-2003-a25-p0-root-67`
- `administrative-licensing-law-2003-a26-p1-root-69`
- `administrative-licensing-law-2003-a27-p1-root-71`
- `administrative-licensing-law-2003-a27-p1-root-72`
- `administrative-licensing-law-2003-a28-p0-root-73`
- `administrative-licensing-law-2003-a28-p0-root-74`
- `administrative-licensing-law-2003-a29-p0-root-75`
- `administrative-licensing-law-2003-a29-p1-root-78`
- `administrative-licensing-law-2003-a29-p1-root-79`
- `administrative-licensing-law-2003-a29-p2-root-80`
- `administrative-licensing-law-2003-a31-p0-root-83`
- `administrative-licensing-law-2003-a32-p3-三-89`
- `administrative-licensing-law-2003-a35-p0-root-98`
- `administrative-licensing-law-2003-a35-p0-root-99`
- `administrative-licensing-law-2003-a35-p0-root-100`
- `administrative-licensing-law-2003-a36-p0-root-102`
- `administrative-licensing-law-2003-a39-p4-四-111`
- `administrative-licensing-law-2003-a40-p0-root-114`
- `administrative-licensing-law-2003-a41-p0-root-115`
- `administrative-licensing-law-2003-a42-p0-root-120`
- `administrative-licensing-law-2003-a42-p1-root-121`

### 模态（23）

- `administrative-licensing-law-2003-a12-p1-一-23`
- `administrative-licensing-law-2003-a12-p2-二-24`
- `administrative-licensing-law-2003-a12-p3-三-25`
- `administrative-licensing-law-2003-a12-p4-四-26`
- `administrative-licensing-law-2003-a12-p5-五-27`
- `administrative-licensing-law-2003-a13-p1-一-30`
- `administrative-licensing-law-2003-a13-p2-二-31`
- `administrative-licensing-law-2003-a13-p3-三-32`
- `administrative-licensing-law-2003-a13-p4-四-33`
- `administrative-licensing-law-2003-a15-p1-root-41`
- `administrative-licensing-law-2003-a15-p1-root-42`
- `administrative-licensing-law-2003-a23-p0-root-60`
- `administrative-licensing-law-2003-a24-p1-root-64`
- `administrative-licensing-law-2003-a28-p0-root-74`
- `administrative-licensing-law-2003-a32-p3-三-88`
- `administrative-licensing-law-2003-a32-p3-三-89`
- `administrative-licensing-law-2003-a39-p1-一-108`
- `administrative-licensing-law-2003-a39-p2-二-109`
- `administrative-licensing-law-2003-a39-p3-三-110`
- `administrative-licensing-law-2003-a39-p4-四-111`
- `administrative-licensing-law-2003-a41-p0-root-115`
- `administrative-licensing-law-2003-a42-p0-root-116`
- `administrative-licensing-law-2003-a42-p0-root-120`

### 动作残片（37）

- `administrative-licensing-law-2003-a12-p1-一-23`
- `administrative-licensing-law-2003-a12-p2-二-24`
- `administrative-licensing-law-2003-a12-p3-三-25`
- `administrative-licensing-law-2003-a12-p4-四-26`
- `administrative-licensing-law-2003-a12-p5-五-27`
- `administrative-licensing-law-2003-a12-p6-六-28`
- `administrative-licensing-law-2003-a13-p1-一-30`
- `administrative-licensing-law-2003-a13-p2-二-31`
- `administrative-licensing-law-2003-a13-p3-三-32`
- `administrative-licensing-law-2003-a13-p4-四-33`
- `administrative-licensing-law-2003-a15-p1-root-41`
- `administrative-licensing-law-2003-a15-p1-root-42`
- `administrative-licensing-law-2003-a16-p0-root-46`
- `administrative-licensing-law-2003-a16-p1-root-47`
- `administrative-licensing-law-2003-a16-p2-root-48`
- `administrative-licensing-law-2003-a22-p0-root-59`
- `administrative-licensing-law-2003-a23-p0-root-61`
- `administrative-licensing-law-2003-a24-p2-root-65`
- `administrative-licensing-law-2003-a29-p0-root-77`
- `administrative-licensing-law-2003-a29-p1-root-79`
- `administrative-licensing-law-2003-a29-p2-root-80`
- `administrative-licensing-law-2003-a30-p1-root-82`
- `administrative-licensing-law-2003-a32-p0-root-85`
- `administrative-licensing-law-2003-a32-p3-三-88`
- `administrative-licensing-law-2003-a32-p4-四-90`
- `administrative-licensing-law-2003-a35-p0-root-98`
- `administrative-licensing-law-2003-a39-p0-root-107`
- `administrative-licensing-law-2003-a39-p1-一-108`
- `administrative-licensing-law-2003-a39-p2-二-109`
- `administrative-licensing-law-2003-a39-p3-三-110`
- `administrative-licensing-law-2003-a39-p4-四-111`
- `administrative-licensing-law-2003-a40-p0-root-113`
- `administrative-licensing-law-2003-a41-p0-root-115`
- `administrative-licensing-law-2003-a42-p0-root-116`
- `administrative-licensing-law-2003-a42-p0-root-118`
- `administrative-licensing-law-2003-a42-p0-root-120`
- `administrative-licensing-law-2003-a42-p1-root-121`

### 条件（61）

- `administrative-licensing-law-2003-a12-p6-六-28`
- `administrative-licensing-law-2003-a14-p0-root-34`
- `administrative-licensing-law-2003-a14-p0-root-35`
- `administrative-licensing-law-2003-a14-p1-root-36`
- `administrative-licensing-law-2003-a14-p1-root-37`
- `administrative-licensing-law-2003-a15-p0-root-38`
- `administrative-licensing-law-2003-a15-p0-root-39`
- `administrative-licensing-law-2003-a15-p1-root-41`
- `administrative-licensing-law-2003-a15-p1-root-43`
- `administrative-licensing-law-2003-a15-p1-root-44`
- `administrative-licensing-law-2003-a16-p0-root-46`
- `administrative-licensing-law-2003-a16-p1-root-47`
- `administrative-licensing-law-2003-a16-p2-root-48`
- `administrative-licensing-law-2003-a16-p3-root-49`
- `administrative-licensing-law-2003-a17-p0-root-51`
- `administrative-licensing-law-2003-a18-p0-root-52`
- `administrative-licensing-law-2003-a19-p0-root-53`
- `administrative-licensing-law-2003-a20-p0-root-54`
- `administrative-licensing-law-2003-a20-p1-root-56`
- `administrative-licensing-law-2003-a20-p2-root-57`
- `administrative-licensing-law-2003-a21-p0-root-58`
- `administrative-licensing-law-2003-a22-p0-root-59`
- `administrative-licensing-law-2003-a23-p0-root-60`
- `administrative-licensing-law-2003-a23-p0-root-61`
- `administrative-licensing-law-2003-a24-p0-root-62`
- `administrative-licensing-law-2003-a24-p0-root-63`
- `administrative-licensing-law-2003-a24-p2-root-65`
- `administrative-licensing-law-2003-a24-p2-root-66`
- `administrative-licensing-law-2003-a25-p0-root-67`
- `administrative-licensing-law-2003-a26-p1-root-69`
- `administrative-licensing-law-2003-a27-p0-root-70`
- `administrative-licensing-law-2003-a28-p0-root-74`
- `administrative-licensing-law-2003-a29-p0-root-75`
- `administrative-licensing-law-2003-a29-p0-root-76`
- `administrative-licensing-law-2003-a29-p0-root-77`
- `administrative-licensing-law-2003-a29-p1-root-78`
- `administrative-licensing-law-2003-a29-p2-root-80`
- `administrative-licensing-law-2003-a30-p1-root-82`
- `administrative-licensing-law-2003-a31-p0-root-83`
- `administrative-licensing-law-2003-a31-p0-root-84`
- `administrative-licensing-law-2003-a32-p0-root-85`
- `administrative-licensing-law-2003-a32-p3-三-88`
- `administrative-licensing-law-2003-a32-p4-四-90`
- `administrative-licensing-law-2003-a32-p6-root-92`
- `administrative-licensing-law-2003-a34-p0-root-95`
- `administrative-licensing-law-2003-a34-p2-root-97`
- `administrative-licensing-law-2003-a35-p0-root-99`
- `administrative-licensing-law-2003-a35-p0-root-100`
- `administrative-licensing-law-2003-a36-p0-root-102`
- `administrative-licensing-law-2003-a36-p0-root-103`
- `administrative-licensing-law-2003-a37-p0-root-104`
- `administrative-licensing-law-2003-a39-p0-root-107`
- `administrative-licensing-law-2003-a39-p1-一-108`
- `administrative-licensing-law-2003-a39-p2-二-109`
- `administrative-licensing-law-2003-a39-p3-三-110`
- `administrative-licensing-law-2003-a39-p4-四-111`
- `administrative-licensing-law-2003-a41-p0-root-115`
- `administrative-licensing-law-2003-a42-p0-root-117`
- `administrative-licensing-law-2003-a42-p0-root-118`
- `administrative-licensing-law-2003-a42-p0-root-119`
- `administrative-licensing-law-2003-a42-p1-root-121`

### 例外（10）

- `administrative-licensing-law-2003-a14-p1-root-37`
- `administrative-licensing-law-2003-a17-p0-root-51`
- `administrative-licensing-law-2003-a28-p0-root-73`
- `administrative-licensing-law-2003-a29-p1-root-78`
- `administrative-licensing-law-2003-a29-p1-root-79`
- `administrative-licensing-law-2003-a37-p0-root-104`
- `administrative-licensing-law-2003-a42-p0-root-117`
- `administrative-licensing-law-2003-a42-p0-root-118`
- `administrative-licensing-law-2003-a42-p0-root-119`
- `administrative-licensing-law-2003-a42-p0-root-120`

### 时限（5）

- `administrative-licensing-law-2003-a35-p0-root-99`
- `administrative-licensing-law-2003-a37-p0-root-104`
- `administrative-licensing-law-2003-a42-p0-root-117`
- `administrative-licensing-law-2003-a42-p0-root-118`
- `administrative-licensing-law-2003-a42-p0-root-119`

### 阶段（34）

- `administrative-licensing-law-2003-a22-p0-root-59`
- `administrative-licensing-law-2003-a23-p0-root-60`
- `administrative-licensing-law-2003-a24-p0-root-62`
- `administrative-licensing-law-2003-a24-p0-root-63`
- `administrative-licensing-law-2003-a24-p1-root-64`
- `administrative-licensing-law-2003-a24-p2-root-65`
- `administrative-licensing-law-2003-a24-p2-root-66`
- `administrative-licensing-law-2003-a27-p0-root-70`
- `administrative-licensing-law-2003-a27-p1-root-71`
- `administrative-licensing-law-2003-a27-p1-root-72`
- `administrative-licensing-law-2003-a28-p0-root-73`
- `administrative-licensing-law-2003-a28-p0-root-74`
- `administrative-licensing-law-2003-a29-p0-root-75`
- `administrative-licensing-law-2003-a29-p0-root-76`
- `administrative-licensing-law-2003-a29-p0-root-77`
- `administrative-licensing-law-2003-a29-p1-root-78`
- `administrative-licensing-law-2003-a29-p1-root-79`
- `administrative-licensing-law-2003-a29-p2-root-80`
- `administrative-licensing-law-2003-a30-p0-root-81`
- `administrative-licensing-law-2003-a30-p1-root-82`
- `administrative-licensing-law-2003-a31-p0-root-83`
- `administrative-licensing-law-2003-a31-p0-root-84`
- `administrative-licensing-law-2003-a32-p0-root-85`
- `administrative-licensing-law-2003-a33-p0-root-93`
- `administrative-licensing-law-2003-a33-p0-root-94`
- `administrative-licensing-law-2003-a34-p0-root-95`
- `administrative-licensing-law-2003-a34-p2-root-97`
- `administrative-licensing-law-2003-a35-p0-root-99`
- `administrative-licensing-law-2003-a35-p0-root-100`
- `administrative-licensing-law-2003-a38-p1-root-106`
- `administrative-licensing-law-2003-a42-p0-root-118`
- `administrative-licensing-law-2003-a42-p0-root-119`
- `administrative-licensing-law-2003-a42-p0-root-120`
- `administrative-licensing-law-2003-a42-p1-root-121`

### 引文（8）

- `administrative-licensing-law-2003-a15-p1-root-44`
- `administrative-licensing-law-2003-a15-p1-root-45`
- `administrative-licensing-law-2003-a27-p1-root-71`
- `administrative-licensing-law-2003-a27-p1-root-72`
- `administrative-licensing-law-2003-a40-p0-root-113`
- `administrative-licensing-law-2003-a40-p0-root-114`
- `administrative-licensing-law-2003-a42-p0-root-118`
- `administrative-licensing-law-2003-a42-p0-root-119`

### 继承（1）

- `administrative-licensing-law-2003-a20-p0-root-55`

### 继承主体（1）

- `administrative-licensing-law-2003-a15-p1-root-43`

## 逐条修复清单

| norm_id | verdict | confidence | 修复要点 |
|---|---|---|---|
| `administrative-licensing-law-2003-a12-p1-一-23` | corrected | high | 第12条第一项是许可设定范围条件，不是独立程序规范；应继承根实例a12-p0-root-22，主体保持未标明。 |
| `administrative-licensing-law-2003-a12-p2-二-24` | corrected | high | 第12条第二项是许可设定范围条件；当前other/国家及名词化动作均不符，应继承根权限。 |
| `administrative-licensing-law-2003-a12-p3-三-25` | corrected | high | 第12条第三项是资格、资质许可的设定条件，不是独立“其他”规范；应继承根权限。 |
| `administrative-licensing-law-2003-a12-p4-四-26` | corrected | high | 第12条第四项是许可设定范围条件；procedure/国家误把条件事项当作主体和程序，应继承根权限。 |
| `administrative-licensing-law-2003-a12-p5-五-27` | corrected | high | 第12条第五项中的企业是许可对象，不是设定许可的主体；应改为条件并继承根权限。 |
| `administrative-licensing-law-2003-a12-p6-六-28` | corrected | high | 第12条第六项是兜底范围条件；法律、行政法规是规范依据，不是本实例主体，且“下列”未指向本项。 |
| `administrative-licensing-law-2003-a13-p1-一-30` | corrected | high | 第13条第一项是“可以不设行政许可”的条件，不是公民程序义务；应继承根实例a13-p0-root-29。 |
| `administrative-licensing-law-2003-a13-p2-二-31` | corrected | high | 第13条第二项是市场调节条件；当前other/公民错误，应继承不设许可的权限。 |
| `administrative-licensing-law-2003-a13-p3-三-32` | corrected | high | 第13条第三项是自律管理条件，不是组织自身的独立规范；应继承根权限。 |
| `administrative-licensing-law-2003-a13-p4-四-33` | corrected | high | 第13条第四项是事后监督条件；应继承“不设行政许可”的权限，而非保留other名词化动作。 |
| `administrative-licensing-law-2003-a14-p0-root-34` | corrected | high | 第14条首句主体、模态、动作正确，但遗漏“本法第十二条所列事项”范围条件。 |
| `administrative-licensing-law-2003-a14-p0-root-35` | corrected | high | 第14条第二句条件应为“尚未制定法律的”，不应把主体“行政法规”拼入条件；范围同时受第12条限定。 |
| `administrative-licensing-law-2003-a14-p1-root-36` | corrected | high | 第14条第三句当前条件混入主体；应保留“必要时”和第12条范围条件。 |
| `administrative-licensing-law-2003-a14-p1-root-37` | corrected | high | 第14条第四句的“除临时性行政许可事项外”是例外而非正向条件；“实施后”指决定设定许可实施后。 |
| `administrative-licensing-law-2003-a15-p0-root-38` | corrected | high | 第15条首句权限正确，但条件混入主体且遗漏第12条范围，应拆出主体。 |
| `administrative-licensing-law-2003-a15-p0-root-39` | corrected | high | 第15条第二句主体为省级政府，条件不应混入“人民政府规章”；三项前提应完整保留。 |
| `administrative-licensing-law-2003-a15-p1-root-41` | corrected | high | 第15条第二款首句是禁止性规范；当前动作仅“设定”过粗，且错误继承临时许可满一年的条件。 |
| `administrative-licensing-law-2003-a15-p1-root-42` | rejected | high | 与a15-p1-root-41引文、span完全相同；把不得设定的对象当作duty动作，是同一禁止规范的错误重复实例。 |
| `administrative-licensing-law-2003-a15-p1-root-43` | corrected | high | 第15条第二款第二句主体承接上句，当前“临时性行政许可实施满一年”条件与本句无关。 |
| `administrative-licensing-law-2003-a15-p1-root-44` | corrected | high | 第15条第二款末句含两个禁止，应拆分；本实例保留第一个，quote应截到第一个禁止，避免与a15-p1-root-45重复覆盖。 |
| `administrative-licensing-law-2003-a15-p1-root-45` | corrected | high | 第15条第二款末句第二个禁止的主体仍是地方性法规和省级政府，企业是受保护对象；quote应仅覆盖第二禁止。 |
| `administrative-licensing-law-2003-a16-p0-root-46` | corrected | high | 第16条首句权限正确，但“在法律设定的行政许可事项范围内”是条件，不应吞入动作键。 |
| `administrative-licensing-law-2003-a16-p1-root-47` | corrected | high | 第16条第二句应把事项范围条件从动作中分离。 |
| `administrative-licensing-law-2003-a16-p2-root-48` | corrected | high | 第16条第三句主体是“规章”，不是地方性法规；范围条件应独立。 |
| `administrative-licensing-law-2003-a16-p3-root-49` | corrected | high | 第16条第四款首句禁止主体是法规、规章，不是仅地方性法规；条件应去除主体前缀。 |
| `administrative-licensing-law-2003-a16-p3-root-50` | corrected | high | 第16条第四款第二句禁止主体同为法规、规章；当前主体错标为地方性法规。 |
| `administrative-licensing-law-2003-a17-p0-root-51` | corrected | high | 第17条“除……外”是例外，不是正向条件；其他规范性文件一律不得设定许可。 |
| `administrative-licensing-law-2003-a18-p0-root-52` | corrected | high | 第18条义务主体是设定行政许可的机关，原文省略但上下文可确定；当前未标明过宽。 |
| `administrative-licensing-law-2003-a19-p0-root-53` | corrected | high | 第19条义务主体是“起草单位”，省级政府只是草案类型示例；条件不应混入主体。 |
| `administrative-licensing-law-2003-a20-p0-root-54` | corrected | high | 第20条首句主体明确为行政许可的设定机关；当前未标明，且把主体当条件。 |
| `administrative-licensing-law-2003-a20-p0-root-55` | corrected | high | 第20条首句第二分句主体承接“行政许可的设定机关”；inherited_from指向a20-p0-root-54正确，应补主体。 |
| `administrative-licensing-law-2003-a20-p1-root-56` | corrected | high | 第20条第二款主体是实施机关，不是条件；“已设定的行政许可”才是评价对象条件。 |
| `administrative-licensing-law-2003-a20-p2-root-57` | corrected | high | 第20条第三款主体应为公民、法人或者其他组织；当前遗漏其他组织且错误继承实施机关条件。 |
| `administrative-licensing-law-2003-a21-p0-root-58` | corrected | high | 第21条权限正确；条件应去除主体前缀并分层保留对象、判断和批准要件。 |
| `administrative-licensing-law-2003-a22-p0-root-59` | corrected | medium | 第22条是实施权配置；当前动作键含条号且整句名词化，应提取“在法定职权范围内实施行政许可”，阶段为执行。 |
| `administrative-licensing-law-2003-a23-p0-root-60` | corrected | medium | 第23条首句主体是获授权的公共事务职能组织，法律、法规是授权依据；该句配置实施权限。 |
| `administrative-licensing-law-2003-a23-p0-root-61` | corrected | high | 第23条第二句是准用性程序规范；动作不应重复主体，条件应为被授权组织身份。 |
| `administrative-licensing-law-2003-a24-p0-root-62` | corrected | high | 第24条首句委托权限正确；条件应去除主体并分层，阶段为实施。 |
| `administrative-licensing-law-2003-a24-p0-root-63` | corrected | high | 第24条第二句义务主体是委托机关；当前错误继承首句条件而未表明委托关系。 |
| `administrative-licensing-law-2003-a24-p1-root-64` | corrected | medium | 第24条第二款同一句包含监督义务和法律责任，宜拆成两条；本实例保留监督义务，法律责任放consequence并须另建liability实例。 |
| `administrative-licensing-law-2003-a24-p2-root-65` | corrected | high | 第24条第三款首句主体是受委托行政机关；当前动作重复主体，条件应仅保留委托范围。 |
| `administrative-licensing-law-2003-a24-p2-root-66` | corrected | high | 第24条第三款第二句禁止再委托，主体承接受委托行政机关；当前主体过泛。 |
| `administrative-licensing-law-2003-a25-p0-root-67` | corrected | high | 第25条权限正确；条件不应混入主体，批准与原则两项应分别保留。 |
| `administrative-licensing-law-2003-a26-p1-root-69` | corrected | high | 第26条第二款主体应精确为本级人民政府；条件不应混入主体。 |
| `administrative-licensing-law-2003-a27-p0-root-70` | corrected | high | 第27条首句禁止规范主体、动作正确；阶段应由general细化为实施阶段。 |
| `administrative-licensing-law-2003-a27-p1-root-71` | corrected | high | 第27条第二款含两个禁止，应拆分；本实例保留索取、收受财物，主体为工作人员，quote截到第一禁止。 |
| `administrative-licensing-law-2003-a27-p1-root-72` | corrected | high | 第27条第二款第二个禁止与a27-p1-root-71拆分正确，但主体应为工作人员，quote仅覆盖第二禁止。 |
| `administrative-licensing-law-2003-a28-p0-root-73` | corrected | medium | 第28条首句主体省略，不能直接断言为行政机关；“除……外”是例外，应移入exceptions。 |
| `administrative-licensing-law-2003-a28-p0-root-74` | corrected | high | 第28条第二句是法律责任规范，不是other；主体包括组织及有关人员，当前主体过窄。 |
| `administrative-licensing-law-2003-a29-p0-root-75` | corrected | high | 第29条首句主体遗漏“其他组织”；阶段为申请与服务，而非一般。 |
| `administrative-licensing-law-2003-a29-p0-root-76` | corrected | high | 第29条第二句义务正确；条件应去除主体，阶段为申请服务。 |
| `administrative-licensing-law-2003-a29-p0-root-77` | corrected | high | 第29条第三句禁止的是格式文本包含无关内容；当前动作缺少行为限定，阶段应为申请服务。 |
| `administrative-licensing-law-2003-a29-p1-root-78` | corrected | high | 第29条第二款首句主体是申请人，不是行政机关；次句但书是本权限的例外，应挂到本实例。 |
| `administrative-licensing-law-2003-a29-p1-root-79` | corrected | medium | 第29条第二款但书是委托代理权限的例外，并含依法到场的义务；当前动作以“除外”结尾，主体亦错。 |
| `administrative-licensing-law-2003-a29-p2-root-80` | corrected | high | 第29条第三款主体是申请人；当前错误继承前款“但是，依法”，动作遗漏“行政许可申请”。 |
| `administrative-licensing-law-2003-a30-p0-root-81` | corrected | high | 第30条首句公示义务正确；阶段应为申请服务而非general。 |
| `administrative-licensing-law-2003-a30-p1-root-82` | corrected | high | 第30条第二款动作应保留“公示内容”对象；条件去除主体，阶段为申请服务。 |
| `administrative-licensing-law-2003-a31-p0-root-83` | corrected | high | 第31条首句主体明确为申请人；当前未标明，阶段应为申请服务。 |
| `administrative-licensing-law-2003-a31-p0-root-84` | corrected | high | 第31条第二句禁止规范正确；阶段应为申请服务。 |
| `administrative-licensing-law-2003-a32-p0-root-85` | corrected | high | 第32条首句动作遗漏“对申请人提出的行政许可申请”，“下列”只是结构指针；阶段为受理前处理。 |
| `administrative-licensing-law-2003-a32-p3-三-88` | corrected | high | 第32条第三项“应当允许”是行政机关义务，不是permission；当前动作残片且条件截断。 |
| `administrative-licensing-law-2003-a32-p3-三-89` | rejected | high | 与a32-p3-三-88同一span、同一“应当允许当场更正”规范；本实例从申请人角度重复抽取且模态错误，应拒绝。 |
| `administrative-licensing-law-2003-a32-p4-四-90` | corrected | high | 第32条第四项先设补正告知义务，后设逾期不受理即视为受理的法律效果；应拆分，本实例保留义务，法律效果入consequence。 |
| `administrative-licensing-law-2003-a32-p6-root-92` | corrected | high | 第32条末句适用于受理或不予受理两种情形，当前错误继承第五项“材料齐全”条件。 |
| `administrative-licensing-law-2003-a33-p0-root-93` | corrected | high | 第33条首句电子政务义务正确；阶段应为申请服务。 |
| `administrative-licensing-law-2003-a33-p0-root-94` | corrected | high | 第33条第二句信息共享义务正确；阶段应为申请服务。 |
| `administrative-licensing-law-2003-a34-p0-root-95` | corrected | high | 第34条首句是材料审查义务；阶段应为review而非general。 |
| `administrative-licensing-law-2003-a34-p2-root-97` | corrected | high | 第34条第三款是实质核查，属审查阶段；条件应去除主体并保留两项前提。 |
| `administrative-licensing-law-2003-a35-p0-root-98` | rejected | high | 与a35-p0-root-99同一span、同一报送义务；本实例动作由条件前缀和主体拼成，主体未标明，是错误重复碎片。 |
| `administrative-licensing-law-2003-a35-p0-root-99` | corrected | high | 第35条首句主体是下级行政机关；当前仅“依法”条件过窄，阶段应为审查。 |
| `administrative-licensing-law-2003-a35-p0-root-100` | corrected | high | 第35条第二句禁止主体是上级行政机关；当前错误继承“依法”且缺少上下级审查语境。 |
| `administrative-licensing-law-2003-a36-p0-root-102` | corrected | high | 第36条第二句权利主体是申请人、利害关系人；该权利不以前句发现他人重大利益为条件。 |
| `administrative-licensing-law-2003-a36-p0-root-103` | corrected | high | 第36条第三句听取意见义务适用于审查中的申请人和利害关系人，不应错误继承“发现他人重大利益”条件。 |
| `administrative-licensing-law-2003-a37-p0-root-104` | corrected | high | 第37条“除当场作出行政许可决定的外”是例外，不是正向条件；应移入exceptions并保留法定期限。 |
| `administrative-licensing-law-2003-a38-p1-root-106` | corrected | high | 第38条第二款是不予许可决定后的说明理由和救济告知义务，阶段应为decision而非pre_decision。 |
| `administrative-licensing-law-2003-a39-p0-root-107` | corrected | high | 第39条首句当前仅“下列”条件不完整；应保留准予决定和需要颁证两项前提。 |
| `administrative-licensing-law-2003-a39-p1-一-108` | corrected | high | 第39条第一项是颁证范围条件，不是独立other规范；应继承根实例a39-p0-root-107。 |
| `administrative-licensing-law-2003-a39-p2-二-109` | corrected | high | 第39条第二项是资格、资质类许可证件范围；应继承根颁证义务。 |
| `administrative-licensing-law-2003-a39-p3-三-110` | corrected | high | 第39条第三项是批准文件、证明文件范围；应继承根颁证义务。 |
| `administrative-licensing-law-2003-a39-p4-四-111` | corrected | high | 第39条第四项是兜底证件范围；法律、法规是依据，不是颁证主体，应继承根义务。 |
| `administrative-licensing-law-2003-a40-p0-root-113` | corrected | high | 第40条含公开义务和公众查阅权，应拆分；本实例动作“予以公开公众”是残片，quote仅覆盖公开义务。 |
| `administrative-licensing-law-2003-a40-p0-root-114` | corrected | high | 第40条公众查阅权与a40-p0-root-113拆分正确；当前主体错为行政机关，quote应仅覆盖权利句。 |
| `administrative-licensing-law-2003-a41-p0-root-115` | corrected | medium | 第41条是行政许可效力规则，不是程序；法律、行政法规是设定依据，当前动作整句名词化。 |
| `administrative-licensing-law-2003-a42-p0-root-116` | rejected | high | 与a42-p0-root-117同一span、同一二十日决定义务；本实例把“除……外”错抽成permission且动作为主语残片，应拒绝。 |
| `administrative-licensing-law-2003-a42-p0-root-117` | corrected | high | 第42条首句义务正确；当前遗漏“除可以当场作出行政许可决定的外”例外。 |
| `administrative-licensing-law-2003-a42-p0-root-118` | corrected | high | 第42条第二句延长权限正确；动作应明确延长决定期限，阶段为decision，且受法律、法规另规定例外限制；quote仅覆盖延长权限。 |
| `administrative-licensing-law-2003-a42-p0-root-119` | corrected | high | 第42条第二句告知义务正确；阶段应为decision，条件应表明延长决定，并保留法律、法规另规定例外；quote仅覆盖告知义务。 |
| `administrative-licensing-law-2003-a42-p0-root-120` | corrected | medium | 第42条第三句是期限规则的例外准用，不是法律主体的程序；应作为exception关联a42-p0-root-117/118/119。 |
| `administrative-licensing-law-2003-a42-p1-root-121` | corrected | medium | 第42条第二款是联合/集中办理的时限禁止；法律不是行为主体，动作应完整，阶段为service。 |

## 确认正确清单

- `administrative-licensing-law-2003-a12-p0-root-22`：第12条首句为省略主语的许可设定权限；actor_role=未标明可成立，“下列”是范围指针，动作完整。
- `administrative-licensing-law-2003-a13-p0-root-29`：第13条首句“可以不设行政许可”为许可性规范，主体省略以未标明表示可成立；“下列”是条件指针。
- `administrative-licensing-law-2003-a15-p0-root-40`：第15条第三句义务主体由前句省级政府承接，动作、触发条件“实施满一年需要继续实施”及time_scope=一年均正确。
- `administrative-licensing-law-2003-a26-p0-root-68`：第26条首句义务主体、统一受理与送达动作、多机构办理条件及service阶段均正确。
- `administrative-licensing-law-2003-a32-p1-一-86`：第32条第一项义务主体、即时告知不受理动作、不需要许可的条件及pre_decision阶段均正确。
- `administrative-licensing-law-2003-a32-p2-二-87`：第32条第二项不予受理并告知转申请机关的复合义务、职权范围条件及pre_decision阶段均正确。
- `administrative-licensing-law-2003-a32-p5-五-91`：第32条第五项受理义务、职权与材料齐全/补正条件及pre_decision阶段均正确。
- `administrative-licensing-law-2003-a34-p1-root-96`：第34条第二款当场决定义务、材料齐全符合形式且能当场决定的条件及decision阶段均正确。
- `administrative-licensing-law-2003-a36-p0-root-101`：第36条首句告知义务、直接关系他人重大利益的触发条件及pre_decision阶段均正确。
- `administrative-licensing-law-2003-a38-p0-root-105`：第38条首句准予许可义务、符合法定条件标准的触发条件及decision阶段均正确。
- `administrative-licensing-law-2003-a39-p5-root-112`：第39条第二款加贴标签或盖章的许可、实施检验检测检疫条件及decision阶段均正确。

## 需仲裁清单

无。100条均可依据 normalized 条文与 inventory 源区间作出裁决；个别中等置信度项属于建模粒度选择，已在 evidence 中明确给出推荐处理。
