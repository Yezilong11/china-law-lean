# norm-c007 规范实例逐条复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c007.jsonl](<reviews/round2/norm-review/slices-compact/norm-c007.jsonl>) 全部 **100** 个规范实例，均属《中华人民共和国行政许可法》（`administrative-licensing-law-2019`，2019 年修正，仓内标记为现行有效）第二十条至第五十三条。
- 原文依据：[administrative-licensing-law-2019.json](<data/normalized/administrative-licensing-law-2019.json>)。100/100 条原 quote 均为对应条文的逐字连续子串，且与 [inventory_v2.json](<data/semantic/inventory_v2.json>) 中 `span.quote` 一致；100 个 `norm_id` 均能在 inventory 中唯一对应。
- 交叉核对：[major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份报告均未直接涉及行政许可法；本片出现的“条件中的情态词误触发”“法规文本作主体”“动作残片/重复实例”与 major-defects 所述系统模式同型。该文档 inventory 的 `skipped_fragments` 为 0，全部实例 `region=main`、`table={}`。
- 官方文本来源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=ff8080816f135f46016f216bf96b1ae6>)。本轮未修改 inventory、黄金集或源码。
- 判定口径：以“主体＋触发条件＋动作＋程序阶段＋例外”为最小规则粒度；纯但书、重复触发残片和证件清单成员不独立成规范，分别并入主干或拒绝。

## 二、统计

| 裁决 | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 21 | 21% |
| corrected | 65 | 65% |
| rejected | 14 | 14% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

置信度：high 90，medium 10，low 0。

修正字段分布（仅统计 65 个 corrected，同一实例可计多字段）：

| 字段 | 修正数 | 实例 |
|---|---:|---|
| modality | 11 | `a22-p0-root-61`、`a23-p0-root-62`、`a24-p1-root-66`、`a24-p2-root-67`、`a28-p0-root-76`、`a32-p3-三-92`、`a41-p0-root-119`、`a45-p0-root-132`、`a47-p1-root-138`、`a48-p4-四-145`、`a50-p1-root-154` |
| actor_role | 35 | `a20-p2-root-59`、`a22-p0-root-61`、`a23-p0-root-62`、`a23-p0-root-63`、`a24-p0-root-65`、`a24-p1-root-66`、`a24-p2-root-67`、`a24-p2-root-68`、`a26-p1-root-71`、`a27-p1-root-73`、`a27-p1-root-74`、`a28-p0-root-76`、`a29-p0-root-77`、`a29-p1-root-80`、`a29-p2-root-82`、`a31-p0-root-85`、`a35-p0-root-103`、`a35-p0-root-104`、`a36-p0-root-106`、`a40-p0-root-118`、`a41-p0-root-119`、`a42-p1-root-125`、`a42-p1-root-126`、`a42-p1-root-127`、`a43-p0-root-129`、`a47-p1-root-138`、`a48-p3-三-143`、`a48-p4-四-144`、`a48-p4-四-145`、`a48-p5-五-146`、`a48-p5-五-147`、`a49-p0-root-149`、`a50-p0-root-151`、`a51-p0-root-155`、`a51-p0-root-156` |
| action_key | 39 | `a22-p0-root-61`、`a23-p0-root-62`、`a23-p0-root-63`、`a24-p1-root-66`、`a24-p2-root-67`、`a26-p1-root-71`、`a28-p0-root-75`、`a28-p0-root-76`、`a29-p2-root-82`、`a32-p0-root-89`、`a32-p3-三-92`、`a32-p4-四-94`、`a37-p0-root-108`、`a39-p0-root-111`、`a40-p0-root-117`、`a40-p0-root-118`、`a41-p0-root-119`、`a42-p0-root-121`、`a42-p0-root-122`、`a42-p1-root-125`、`a42-p1-root-126`、`a43-p0-root-129`、`a44-p0-root-131`、`a45-p0-root-132`、`a47-p0-root-137`、`a47-p1-root-138`、`a48-p1-一-140`、`a48-p2-二-141`、`a48-p3-三-142`、`a48-p4-四-144`、`a48-p5-五-146`、`a48-p5-五-147`、`a50-p0-root-151`、`a50-p1-root-153`、`a50-p1-root-154`、`a51-p0-root-155`、`a51-p0-root-156`、`a52-p0-root-157`、`a53-p0-root-158` |
| stage | 14 | `a32-p0-root-89`、`a34-p0-root-99`、`a34-p2-root-101`、`a35-p0-root-103`、`a35-p0-root-104`、`a38-p1-root-110`、`a42-p0-root-122`、`a42-p0-root-123`、`a42-p1-root-125`、`a42-p1-root-126`、`a42-p1-root-127`、`a43-p0-root-129`、`a44-p0-root-131`、`a48-p6-root-148` |
| conditions | 65 | `a20-p2-root-59`、`a22-p0-root-61`、`a23-p0-root-62`、`a23-p0-root-63`、`a24-p0-root-65`、`a24-p1-root-66`、`a24-p2-root-67`、`a24-p2-root-68`、`a26-p0-root-70`、`a26-p1-root-71`、`a27-p1-root-73`、`a27-p1-root-74`、`a28-p0-root-75`、`a28-p0-root-76`、`a29-p0-root-77`、`a29-p0-root-79`、`a29-p1-root-80`、`a29-p2-root-82`、`a31-p0-root-85`、`a32-p0-root-89`、`a32-p3-三-92`、`a32-p4-四-94`、`a32-p6-root-96`、`a34-p0-root-99`、`a34-p2-root-101`、`a35-p0-root-103`、`a35-p0-root-104`、`a36-p0-root-106`、`a37-p0-root-108`、`a38-p1-root-110`、`a39-p0-root-111`、`a40-p0-root-117`、`a40-p0-root-118`、`a41-p0-root-119`、`a42-p0-root-121`、`a42-p0-root-122`、`a42-p0-root-123`、`a42-p1-root-125`、`a42-p1-root-126`、`a42-p1-root-127`、`a43-p0-root-129`、`a44-p0-root-131`、`a45-p0-root-132`、`a45-p0-root-133`、`a46-p0-root-135`、`a47-p0-root-137`、`a47-p1-root-138`、`a48-p1-一-140`、`a48-p2-二-141`、`a48-p3-三-142`、`a48-p3-三-143`、`a48-p4-四-144`、`a48-p4-四-145`、`a48-p5-五-146`、`a48-p5-五-147`、`a48-p6-root-148`、`a49-p0-root-149`、`a49-p0-root-150`、`a50-p0-root-151`、`a50-p1-root-153`、`a50-p1-root-154`、`a51-p0-root-155`、`a51-p0-root-156`、`a52-p0-root-157`、`a53-p0-root-158` |
| exceptions | 7 | `a28-p0-root-75`、`a29-p1-root-80`、`a37-p0-root-108`、`a42-p0-root-121`、`a43-p0-root-129`、`a50-p0-root-151`、`a53-p0-root-158` |
| time_scope | 13 | `a35-p0-root-103`、`a37-p0-root-108`、`a42-p0-root-121`、`a42-p0-root-122`、`a42-p0-root-123`、`a42-p1-root-126`、`a42-p1-root-127`、`a43-p0-root-129`、`a44-p0-root-131`、`a47-p0-root-137`、`a48-p1-一-140`、`a50-p0-root-151`、`a50-p1-root-153` |
| quote | 6 | `a29-p1-root-80`、`a39-p0-root-111`、`a42-p0-root-121`、`a43-p0-root-129`、`a50-p0-root-151`、`a53-p0-root-158` |

- `inherited_from`：非空原实例仅 `a51-p0-root-156`，其指向 `a51-p0-root-155` 是同句互补关系而非语义继承来源；本报告在 evidence 中要求清空。因输出 schema 无 `corrected_inherited_from` 字段，汇总应用时需单独处理。
- `table`：100/100 为空且正确，无需修正。
- `consequence`：对复合责任/法律效果作了结构化承载，涉及 `a24-p1-root-66`、`a28-p0-root-76`、`a32-p4-四-94`、`a41-p0-root-119`、`a45-p0-root-132`、`a50-p1-root-154`。

## 三、需修复清单

### P0：规范身份、主体与动作

1. **主体修正（35 个）**：`a20-p2-root-59`、`a22-p0-root-61`、`a23-p0-root-62`、`a23-p0-root-63`、`a24-p0-root-65`、`a24-p1-root-66`、`a24-p2-root-67`、`a24-p2-root-68`、`a26-p1-root-71`、`a27-p1-root-73`、`a27-p1-root-74`、`a28-p0-root-76`、`a29-p0-root-77`、`a29-p1-root-80`、`a29-p2-root-82`、`a31-p0-root-85`、`a35-p0-root-103`、`a35-p0-root-104`、`a36-p0-root-106`、`a40-p0-root-118`、`a41-p0-root-119`、`a42-p1-root-125`、`a42-p1-root-126`、`a42-p1-root-127`、`a43-p0-root-129`、`a47-p1-root-138`、`a48-p3-三-143`、`a48-p4-四-144`、`a48-p4-四-145`、`a48-p5-五-146`、`a48-p5-五-147`、`a49-p0-root-149`、`a50-p0-root-151`、`a51-p0-root-155`、`a51-p0-root-156`。重点包括“法律/法规”不当主体、许可申请人/公众/被许可人/听证参加人错标为行政机关，以及受委托机关、委托机关、上下级机关等复合角色不精确。
2. **动作键去残片（39 个）**：`a22-p0-root-61`、`a23-p0-root-62`、`a23-p0-root-63`、`a24-p1-root-66`、`a24-p2-root-67`、`a26-p1-root-71`、`a28-p0-root-75`、`a28-p0-root-76`、`a29-p2-root-82`、`a32-p0-root-89`、`a32-p3-三-92`、`a32-p4-四-94`、`a37-p0-root-108`、`a39-p0-root-111`、`a40-p0-root-117`、`a40-p0-root-118`、`a41-p0-root-119`、`a42-p0-root-121`、`a42-p0-root-122`、`a42-p1-root-125`、`a42-p1-root-126`、`a43-p0-root-129`、`a44-p0-root-131`、`a45-p0-root-132`、`a47-p0-root-137`、`a47-p1-root-138`、`a48-p1-一-140`、`a48-p2-二-141`、`a48-p3-三-142`、`a48-p4-四-144`、`a48-p5-五-146`、`a48-p5-五-147`、`a50-p0-root-151`、`a50-p1-root-153`、`a50-p1-root-154`、`a51-p0-root-155`、`a51-p0-root-156`、`a52-p0-root-157`、`a53-p0-root-158`。重点包括条号/序号残留、条件或主体残片、把下一分句主体拼入动作，以及动作未补足对象。
3. **拒绝 14 个非独立实例**：`a29-p1-root-81`、`a32-p3-三-93`、`a35-p0-root-102`、`a39-p1-一-112`、`a39-p2-二-113`、`a39-p3-三-114`、`a39-p4-四-115`、`a42-p0-root-120`、`a42-p0-root-124`、`a43-p0-root-128`、`a43-p0-root-130`、`a46-p0-root-134`、`a48-p0-root-139`、`a50-p0-root-152`。
   - 纯但书/例外：`a29-p1-root-81`→并入 80；`a42-p0-root-124`→并入 121/122/123；`a43-p0-root-130`→并入 129；`a50-p0-root-152`→并入 151。
   - 重复或情态词误触发残片：`a32-p3-三-93`、`a35-p0-root-102`、`a42-p0-root-120`、`a43-p0-root-128`、`a46-p0-root-134`。
   - 证件清单成员：`a39-p1-一-112` 至 `a39-p4-四-115`→并入 111。
   - 列表引导句：`a48-p0-root-139`；具体程序由 140—148 承载。

### P1：模态、阶段与作用域

4. **模态修正（11 个）**：`a22-p0-root-61`、`a23-p0-root-62`、`a24-p1-root-66`、`a24-p2-root-67`、`a28-p0-root-76`、`a32-p3-三-92`、`a41-p0-root-119`、`a45-p0-root-132`、`a47-p1-root-138`、`a48-p4-四-145`、`a50-p1-root-154`。主要包括 other→power/duty/liability/effect、procedure→effect/right、“应当允许”误作 permission、公众/申请人权利主体错位等。
5. **阶段修正（14 个）**：`a32-p0-root-89`、`a34-p0-root-99`、`a34-p2-root-101`、`a35-p0-root-103`、`a35-p0-root-104`、`a38-p1-root-110`、`a42-p0-root-122`、`a42-p0-root-123`、`a42-p1-root-125`、`a42-p1-root-126`、`a42-p1-root-127`、`a43-p0-root-129`、`a44-p0-root-131`、`a48-p6-root-148`。决定前审查、决定、决定后颁送达及期间计算应分别进入 pre_decision、decision、service 或 effect 语义。
6. **条件重建（65 个）**：`a20-p2-root-59`、`a22-p0-root-61`、`a23-p0-root-62`、`a23-p0-root-63`、`a24-p0-root-65`、`a24-p1-root-66`、`a24-p2-root-67`、`a24-p2-root-68`、`a26-p0-root-70`、`a26-p1-root-71`、`a27-p1-root-73`、`a27-p1-root-74`、`a28-p0-root-75`、`a28-p0-root-76`、`a29-p0-root-77`、`a29-p0-root-79`、`a29-p1-root-80`、`a29-p2-root-82`、`a31-p0-root-85`、`a32-p0-root-89`、`a32-p3-三-92`、`a32-p4-四-94`、`a32-p6-root-96`、`a34-p0-root-99`、`a34-p2-root-101`、`a35-p0-root-103`、`a35-p0-root-104`、`a36-p0-root-106`、`a37-p0-root-108`、`a38-p1-root-110`、`a39-p0-root-111`、`a40-p0-root-117`、`a40-p0-root-118`、`a41-p0-root-119`、`a42-p0-root-121`、`a42-p0-root-122`、`a42-p0-root-123`、`a42-p1-root-125`、`a42-p1-root-126`、`a42-p1-root-127`、`a43-p0-root-129`、`a44-p0-root-131`、`a45-p0-root-132`、`a45-p0-root-133`、`a46-p0-root-135`、`a47-p0-root-137`、`a47-p1-root-138`、`a48-p1-一-140`、`a48-p2-二-141`、`a48-p3-三-142`、`a48-p3-三-143`、`a48-p4-四-144`、`a48-p4-四-145`、`a48-p5-五-146`、`a48-p5-五-147`、`a48-p6-root-148`、`a49-p0-root-149`、`a49-p0-root-150`、`a50-p0-root-151`、`a50-p1-root-153`、`a50-p1-root-154`、`a51-p0-root-155`、`a51-p0-root-156`、`a52-p0-root-157`、`a53-p0-root-158`。删除“下列”“依法”等占位词，清除跨句/跨款污染，补足申请、审查、听证、延续等真实触发前提。
7. **例外归并（7 个）**：`a28-p0-root-75`、`a29-p1-root-80`、`a37-p0-root-108`、`a42-p0-root-121`、`a43-p0-root-129`、`a50-p0-root-151`、`a53-p0-root-158`。但书应进入主干 `exceptions`，不得独立成规范，也不得重复写入 positive conditions。
8. **time_scope 修正（13 个）**：`a35-p0-root-103`、`a37-p0-root-108`、`a42-p0-root-121`、`a42-p0-root-122`、`a42-p0-root-123`、`a42-p1-root-126`、`a42-p1-root-127`、`a43-p0-root-129`、`a44-p0-root-131`、`a47-p0-root-137`、`a48-p1-一-140`、`a50-p0-root-151`、`a50-p1-root-153`。将起算点、期限与告知义务分离；五日申请窗口不再混入机关二十日组织听证期限。

### P2：文本与元数据

9. **quote 扩展 6 条**：`a29-p1-root-80`、`a39-p0-root-111`、`a42-p0-root-121`、`a43-p0-root-129`、`a50-p0-root-151`、`a53-p0-root-158`。分别用于保存委托代理但书、证件清单、第42条完整第一款及但书、第43条但书、第50条但书、第53条但书。应用 `corrected_quote` 时必须同步扩展对应 `span.end` 并重算 `quote_sha256`；否则会造成 quote 与 span 偏移不一致。
10. **inherited_from 清理**：`a51-p0-root-156` 应清空对 155 的继承；其余 99 条原 `inherited_from=[]`，无需改动。
11. **表格/附件**：本片无表格或附件，`table={}` 全部正确；无需触发 skipped-fragments 恢复分支。

## 四、已确认正确清单

`a21-p0-root-60`、`a24-p0-root-64`、`a25-p0-root-69`、`a27-p0-root-72`、`a29-p0-root-78`、`a30-p0-root-83`、`a30-p1-root-84`、`a31-p0-root-86`、`a31-p1-root-87`、`a31-p1-root-88`、`a32-p1-一-90`、`a32-p2-二-91`、`a32-p5-五-95`、`a33-p0-root-97`、`a33-p0-root-98`、`a34-p1-root-100`、`a36-p0-root-105`、`a36-p0-root-107`、`a38-p0-root-109`、`a39-p5-root-116`、`a47-p0-root-136`

## 五、逐条覆盖索引

> 以下为完整 100 条索引；每条的完整修正 template/applicability、quote、证据和官方 URL 见 [norm-c007.jsonl](<reviews/round2/norm-review/results/norm-c007.jsonl>)。

| # | norm_id（省略文档前缀） | 条 | 裁决 | 置信度 |
|---:|---|---:|---|---|
| 1 | `a20-p2-root-59` | 20 | corrected | high |
| 2 | `a21-p0-root-60` | 21 | confirmed_correct | high |
| 3 | `a22-p0-root-61` | 22 | corrected | medium |
| 4 | `a23-p0-root-62` | 23 | corrected | medium |
| 5 | `a23-p0-root-63` | 23 | corrected | high |
| 6 | `a24-p0-root-64` | 24 | confirmed_correct | high |
| 7 | `a24-p0-root-65` | 24 | corrected | high |
| 8 | `a24-p1-root-66` | 24 | corrected | medium |
| 9 | `a24-p2-root-67` | 24 | corrected | high |
| 10 | `a24-p2-root-68` | 24 | corrected | high |
| 11 | `a25-p0-root-69` | 25 | confirmed_correct | high |
| 12 | `a26-p0-root-70` | 26 | corrected | high |
| 13 | `a26-p1-root-71` | 26 | corrected | high |
| 14 | `a27-p0-root-72` | 27 | confirmed_correct | high |
| 15 | `a27-p1-root-73` | 27 | corrected | high |
| 16 | `a27-p1-root-74` | 27 | corrected | high |
| 17 | `a28-p0-root-75` | 28 | corrected | medium |
| 18 | `a28-p0-root-76` | 28 | corrected | high |
| 19 | `a29-p0-root-77` | 29 | corrected | high |
| 20 | `a29-p0-root-78` | 29 | confirmed_correct | high |
| 21 | `a29-p0-root-79` | 29 | corrected | high |
| 22 | `a29-p1-root-80` | 29 | corrected | high |
| 23 | `a29-p1-root-81` | 29 | rejected | high |
| 24 | `a29-p2-root-82` | 29 | corrected | high |
| 25 | `a30-p0-root-83` | 30 | confirmed_correct | high |
| 26 | `a30-p1-root-84` | 30 | confirmed_correct | high |
| 27 | `a31-p0-root-85` | 31 | corrected | high |
| 28 | `a31-p0-root-86` | 31 | confirmed_correct | high |
| 29 | `a31-p1-root-87` | 31 | confirmed_correct | high |
| 30 | `a31-p1-root-88` | 31 | confirmed_correct | high |
| 31 | `a32-p0-root-89` | 32 | corrected | high |
| 32 | `a32-p1-一-90` | 32 | confirmed_correct | high |
| 33 | `a32-p2-二-91` | 32 | confirmed_correct | high |
| 34 | `a32-p3-三-92` | 32 | corrected | medium |
| 35 | `a32-p3-三-93` | 32 | rejected | high |
| 36 | `a32-p4-四-94` | 32 | corrected | medium |
| 37 | `a32-p5-五-95` | 32 | confirmed_correct | high |
| 38 | `a32-p6-root-96` | 32 | corrected | high |
| 39 | `a33-p0-root-97` | 33 | confirmed_correct | high |
| 40 | `a33-p0-root-98` | 33 | confirmed_correct | high |
| 41 | `a34-p0-root-99` | 34 | corrected | high |
| 42 | `a34-p1-root-100` | 34 | confirmed_correct | high |
| 43 | `a34-p2-root-101` | 34 | corrected | high |
| 44 | `a35-p0-root-102` | 35 | rejected | high |
| 45 | `a35-p0-root-103` | 35 | corrected | high |
| 46 | `a35-p0-root-104` | 35 | corrected | high |
| 47 | `a36-p0-root-105` | 36 | confirmed_correct | high |
| 48 | `a36-p0-root-106` | 36 | corrected | high |
| 49 | `a36-p0-root-107` | 36 | confirmed_correct | high |
| 50 | `a37-p0-root-108` | 37 | corrected | high |
| 51 | `a38-p0-root-109` | 38 | confirmed_correct | high |
| 52 | `a38-p1-root-110` | 38 | corrected | high |
| 53 | `a39-p0-root-111` | 39 | corrected | high |
| 54 | `a39-p1-一-112` | 39 | rejected | high |
| 55 | `a39-p2-二-113` | 39 | rejected | high |
| 56 | `a39-p3-三-114` | 39 | rejected | high |
| 57 | `a39-p4-四-115` | 39 | rejected | high |
| 58 | `a39-p5-root-116` | 39 | confirmed_correct | high |
| 59 | `a40-p0-root-117` | 40 | corrected | high |
| 60 | `a40-p0-root-118` | 40 | corrected | high |
| 61 | `a41-p0-root-119` | 41 | corrected | medium |
| 62 | `a42-p0-root-120` | 42 | rejected | high |
| 63 | `a42-p0-root-121` | 42 | corrected | high |
| 64 | `a42-p0-root-122` | 42 | corrected | high |
| 65 | `a42-p0-root-123` | 42 | corrected | high |
| 66 | `a42-p0-root-124` | 42 | rejected | high |
| 67 | `a42-p1-root-125` | 42 | corrected | high |
| 68 | `a42-p1-root-126` | 42 | corrected | high |
| 69 | `a42-p1-root-127` | 42 | corrected | high |
| 70 | `a43-p0-root-128` | 43 | rejected | high |
| 71 | `a43-p0-root-129` | 43 | corrected | high |
| 72 | `a43-p0-root-130` | 43 | rejected | high |
| 73 | `a44-p0-root-131` | 44 | corrected | high |
| 74 | `a45-p0-root-132` | 45 | corrected | medium |
| 75 | `a45-p0-root-133` | 45 | corrected | high |
| 76 | `a46-p0-root-134` | 46 | rejected | high |
| 77 | `a46-p0-root-135` | 46 | corrected | high |
| 78 | `a47-p0-root-136` | 47 | confirmed_correct | high |
| 79 | `a47-p0-root-137` | 47 | corrected | high |
| 80 | `a47-p1-root-138` | 47 | corrected | medium |
| 81 | `a48-p0-root-139` | 48 | rejected | high |
| 82 | `a48-p1-一-140` | 48 | corrected | high |
| 83 | `a48-p2-二-141` | 48 | corrected | high |
| 84 | `a48-p3-三-142` | 48 | corrected | high |
| 85 | `a48-p3-三-143` | 48 | corrected | high |
| 86 | `a48-p4-四-144` | 48 | corrected | high |
| 87 | `a48-p4-四-145` | 48 | corrected | high |
| 88 | `a48-p5-五-146` | 48 | corrected | high |
| 89 | `a48-p5-五-147` | 48 | corrected | high |
| 90 | `a48-p6-root-148` | 48 | corrected | high |
| 91 | `a49-p0-root-149` | 49 | corrected | high |
| 92 | `a49-p0-root-150` | 49 | corrected | high |
| 93 | `a50-p0-root-151` | 50 | corrected | high |
| 94 | `a50-p0-root-152` | 50 | rejected | high |
| 95 | `a50-p1-root-153` | 50 | corrected | high |
| 96 | `a50-p1-root-154` | 50 | corrected | medium |
| 97 | `a51-p0-root-155` | 51 | corrected | high |
| 98 | `a51-p0-root-156` | 51 | corrected | high |
| 99 | `a52-p0-root-157` | 52 | corrected | high |
| 100 | `a53-p0-root-158` | 53 | corrected | high |

## 六、需仲裁/建模口径

本轮没有 `needs_legal_review`，100 条均可依现行条文确定。以下为不影响 verdict 的建模口径，建议汇总层确认：

| # | 口径 | 本轮处理 | 涉及实例 |
|---:|---|---|---|
| 1 | 权限配置用 power 还是 competence | 沿用现有枚举 power | `a22-p0-root-61`、`a23-p0-root-62` |
| 2 | 同一分句的监督义务与法律责任如何拆分 | 单实例以 duty＋consequence 承载，建议工程拆两条 | `a24-p1-root-66` |
| 3 | “应当允许申请人当场更正”是 duty 还是 permission | duty，因为“应当允许”约束行政机关 | `a32-p3-三-92` |
| 4 | 告知义务与“视为受理”效果如何拆分 | duty＋consequence，建议工程拆两条 | `a32-p4-四-94` |
| 5 | 地域效力、期间不计入、逾期视为准予延续的模态 | effect | `a41-p0-root-119`、`a45-p0-root-132`、`a50-p1-root-154` |
| 6 | 听证费用豁免的模态 | right，主体为申请人、利害关系人 | `a47-p1-root-138` |
| 7 | 第51条准用规范的 actor | 行政机关，而非未标明 | `a51-p0-root-155`、`a51-p0-root-156` |

## 七、与历史缺陷报告的交叉核对

- major-defects 的 REP-0001/REP-0019 不直接覆盖本片，但本片再次出现同类问题：条件中的“可以”被误抽为权限（120）、法规文本被当作主体（61/62/119/125）、动作在连接词处混入下一分句（117/142/144）、专项条件丢失（135）。
- skipped-fragments 报告关注的附件/附表误隔离不适用于本片；行政许可法在 inventory 中无 skipped fragments，100 条均在 main 区域。
- 本片主要风险不是 quote 错误，而是**主体绑定、列表/但书误升格、动作残片和阶段混用**。建议先修复主体与分句边界，再按本报告 P0/P1 清单回归。

## 八、置信度与限制

- high 90 条：文本、主体、动作、阶段或例外可由条文直接验证。
- medium 10 条：主要为 power/effect/right 的模态选择、复合规范单实例承载方式及个别省略主体的解释。
- low 0 条：无。
- 限制：只复核分配的 100 个实例，不推断该法其他未分配实例或全库错误率；未修改 inventory、黄金集或源码。
