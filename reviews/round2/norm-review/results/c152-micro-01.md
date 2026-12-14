# c152-micro-01 复核报告

- 条数：5
- 范围：《中华人民共和国香港特别行政区基本法》第79条前言及第（二）至（六）项；第80条仅作边界上下文，不参与裁决。
- 方法：Python `JSONDecoder` 流式按文档 ID、`norm_id` 过滤 `inventory_v2.json`，按 `number=79/80` 提取 normalized 条文；未整读大 JSON。5/5 `norm_id` 唯一命中，切片与 inventory 的模板、applicability、继承、table、region 全部一致；5/5 原 quote 均为 normalized 对应偏移的连续原文，quote SHA-256 复算一致。
- 官方法源：[国家法律法规数据库](<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf5c6680131>)。本报告以仓内 normalized 版本（`2026-12-10`，官方状态“有效”）为准，未导入外部后续修正。

## 统计

- corrected：5；confirmed_correct：0；rejected：0；needs_legal_review：0。

## 总体问题

1. **规范效果遗漏**：五条均未承接第79条前言的‘由立法会主席宣告其丧失立法会议员的资格’，需在 `consequence` 中补足。
2. **主体错标或遗漏**：（二）（三）的议员主体来自前言，（四）的政府只是委任来源，（五）（六）的政府主体错误。实际职责应分别为立法会主席（宣告）或香港特别行政区立法会议员（资格状态事实）。
3. **动作整句化**：动作中夹带项号、条件及效果，需删除项号并区分规范动作与触发事实。
4. **条件自指**：原 `conditions` 基本是 quote 整句复述，应改为可复用的触发要件。
5. **继承错串**：（二）错误继承（一），（三）错误继承（二）；各项的触发事实相互独立，五条 `corrected_inherited_from` 均为 `[]`。
6. **阶段与期间**：（二）主席宣告为 decision；（三）至（五）为资格状态触发的 effect/general；（六）主席宣告为 decision。‘连续三个月’是（二）的触发期间；‘一个月以上’是（六）的刑事监禁刑期门槛，不是程序期限，故（六）的 `time_scope=""`。
7. **quote/table/region**：五条原 quote 均准确，无需 `corrected_quote`；均为正文单句单列表述，`table={}`、`region=main` 保持。

## 逐条结论

## external-audit-2c909fdd678bf17901678bf5c6680131-a79-p2-二-200

- verdict: corrected；confidence: high
- corrected_template: `procedure` / `立法会主席` / `宣告立法会议员丧失立法会议员的资格` / `decision`；consequence=`立法会议员丧失立法会议员的资格`。
- corrected_applicability: conditions=["未得到立法会主席同意，连续三个月不出席会议且无合理解释"]；exceptions=[]；time_scope="连续三个月"；inherited_from=[]。
- corrected_quote: null；table={}；region=main。
- evidence:
  - 第79条前言规定：‘香港特别行政区立法会议员如有下列情况之一，由立法会主席宣告其丧失立法会议员的资格：’；本项原文是‘（二）未得到立法会主席的同意，连续三个月不出席会议而无合理解释者；’。语法主干是立法会主席依触发事实宣告资格丧失，故modality=procedure、actor_role=立法会主席、action_key=宣告立法会议员丧失立法会议员的资格、stage=decision，consequence=立法会议员丧失立法会议员的资格。
  - conditions只保留‘未得到立法会主席同意，连续三个月不出席会议且无合理解释’，不再整句自指；time_scope=连续三个月；exceptions=[]。连续三个月是资格丧失触发事实的期间，不是宣告行为的期限，故不写入time_scope。
  - 依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第79条；data/semantic/inventory_v2.json 对应span 69-102。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
  - 拆分/合并/拒绝：资格宣告与议员缺席事实共同构成一个条件—程序—效果命题，不拆；不与其他六项合并；拒绝=否。inherited_from原指第79条（一）199，但（一）的疾病无力履职并非本项条件，改为[]。

## external-audit-2c909fdd678bf17901678bf5c6680131-a79-p3-三-201

- verdict: corrected；confidence: high
- corrected_template: `effect` / `香港特别行政区立法会议员` / `丧失或放弃香港特别行政区永久性居民的身份` / `general`；consequence=`由立法会主席宣告其丧失立法会议员的资格`。
- corrected_applicability: conditions=[]；exceptions=[]；time_scope=""；inherited_from=[]。
- corrected_quote: null；table={}；region=main。
- evidence:
  - 第79条前言加本项：‘香港特别行政区立法会议员如有下列情况之一，由立法会主席宣告其丧失立法会议员的资格：……（三）丧失或放弃香港特别行政区永久性居民的身份；’。主体是香港特别行政区立法会议员；本项本身不是议员实施资格宣告，而是触发主席宣告资格丧失的身份状态事实，故modality=effect、actor_role=香港特别行政区立法会议员、stage=general。
  - action_key删除项号，保留完整身份事实‘丧失或放弃香港特别行政区永久性居民的身份’；consequence补入前言‘由立法会主席宣告其丧失立法会议员的资格’；conditions=[]、exceptions=[]、time_scope=""。
  - 依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第79条；data/semantic/inventory_v2.json 对应span 103-127。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
  - 拆分/合并/拒绝：身份事实与同一前言的法律后果共同构成一个资格丧失触发命题，不拆；不与（二）的缺席条件合并；拒绝=否。inherited_from原指（二）200，（二）的三个月缺席及主席同意不是本项条件，改为[]。

## external-audit-2c909fdd678bf17901678bf5c6680131-a79-p4-四-202

- verdict: corrected；confidence: high
- corrected_template: `effect` / `香港特别行政区立法会议员` / `接受政府的委任而出任公务人员` / `general`；consequence=`由立法会主席宣告其丧失立法会议员的资格`。
- corrected_applicability: conditions=[]；exceptions=[]；time_scope=""；inherited_from=[]。
- corrected_quote: null；table={}；region=main。
- evidence:
  - 第79条前言规定立法会议员出现列举情形时由立法会主席宣告其丧失资格；本项是‘（四）接受政府的委任而出任公务人员；’。接受委任并出任公务人员的是立法会议员，政府只是委任来源，不是本项规范主体；这是资格丧失的身份/任职触发事实，故modality=effect、actor_role=香港特别行政区立法会议员、stage=general。
  - action_key删除项号，保留‘接受政府的委任而出任公务人员’；consequence补入‘由立法会主席宣告其丧失立法会议员的资格’；conditions=[]、exceptions=[]、time_scope=""、inherited_from=[]。
  - 依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第79条；data/semantic/inventory_v2.json 对应span 128-146。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
  - 拆分/合并/拒绝：公务人员任职事实与同一资格丧失后果构成一个触发命题，不拆；不与（三）的身份条件合并；拒绝=否。原actor_role=政府错误；原整句conditions自指。

## external-audit-2c909fdd678bf17901678bf5c6680131-a79-p5-五-203

- verdict: corrected；confidence: high
- corrected_template: `effect` / `香港特别行政区立法会议员` / `破产或经法庭裁定偿还债务而不履行` / `general`；consequence=`由立法会主席宣告其丧失立法会议员的资格`。
- corrected_applicability: conditions=[]；exceptions=[]；time_scope=""；inherited_from=[]。
- corrected_quote: null；table={}；region=main。
- evidence:
  - 第79条前言规定立法会议员出现列举情形时由立法会主席宣告其丧失资格；本项原文是‘（五）破产或经法庭裁定偿还债务而不履行；’。主体是香港特别行政区立法会议员，不是政府；本条不是法院的裁判程序，故modality=effect、actor_role=香港特别行政区立法会议员、stage=general。
  - action_key删除项号，完整保留两种替代触发事实‘破产或经法庭裁定偿还债务而不履行’；consequence补入‘由立法会主席宣告其丧失立法会议员的资格’；conditions=[]、exceptions=[]、time_scope=""、inherited_from=[]。
  - 依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第79条；data/semantic/inventory_v2.json 对应span 147-167。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
  - 拆分/合并/拒绝：破产与法庭裁定后不履行债务是两个替代触发事实，但主体、模态、阶段及资格丧失后果完全相同，为无损表达保留在本项复合action_key中，不强制拆分；不与相邻项合并；拒绝=否。原actor_role=政府、stage=decision错误。

## external-audit-2c909fdd678bf17901678bf5c6680131-a79-p6-六-204

- verdict: corrected；confidence: high
- corrected_template: `procedure` / `立法会主席` / `宣告立法会议员丧失立法会议员的资格` / `decision`；consequence=`立法会议员丧失立法会议员的资格`。
- corrected_applicability: conditions=["在香港特别行政区区内或区外被判犯有刑事罪行，判处监禁一个月以上", "立法会出席会议的议员三分之二通过解除其职务"]；exceptions=[]；time_scope=""；inherited_from=[]。
- corrected_quote: null；table={}；region=main。
- evidence:
  - 第79条前言的主干是‘由立法会主席宣告其丧失立法会议员的资格’；本项原文为‘（六）在香港特别行政区区内或区外被判犯有刑事罪行，判处监禁一个月以上，并经立法会出席会议的议员三分之二通过解除其职务；’。故modality=procedure、actor_role=立法会主席、action_key=宣告立法会议员丧失立法会议员的资格、stage=decision，consequence=立法会议员丧失立法会议员的资格。
  - conditions拆为两个独立且累积的要件：①在香港特别行政区区内或区外被判犯有刑事罪行，判处监禁一个月以上；②立法会出席会议的议员三分之二通过解除其职务。‘一个月以上’是刑事禁监刑期的门槛，不是资格宣告期限，故time_scope为空；exceptions=[]、inherited_from=[]。
  - 依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第79条；data/semantic/inventory_v2.json 对应span 168-227。原quote与normalized连续原文、inventory span.quote及quote_sha256一致，region=main、table={}，corrected_quote=null。
  - 拆分/合并/拒绝：主席宣告是规范动作，定罪量刑和三分之二表决是两项累积条件，不拆为独立规范；不与（七）的谴责条款合并；拒绝=否。原actor_role=政府错误，原conditions把宣告效果和表决条件整句自指，time_scope=一个月误用。

## 需工程修复清单

- 五条均需重建 `template` 与 `applicability`：恢复前言法律效果、修正主体/模态/阶段/动作、清除整句自指条件和错误继承。
- `corrected_quote` 全部为 `null`；quote 校验全通过，无需修改原文或 span。
- 第79条前言实例 `a79-p0-root-198` 不在本切片，若其模板仍为 `other/未标明/动作含‘下列’残片`，应由负责前言的切片另行修复；本报告不修改它。

## 需仲裁清单

- 第（五）项包含‘破产’与‘法庭裁定偿还债务而不履行’两个替代触发事实。本报告以同一主体、模态、阶段和后果为由保留为复合 `action_key`，不强制拆分；若下游要求一个事实对应一个规范，可再拆为两个 effect，但不能丢失其共同资格丧失后果。
- 无其他需法律仲裁项。

## 输出

- [c152-micro-01.jsonl](<c152-micro-01.jsonl>)：每行一个规范，字段严格为 `norm_id, verdict, corrected_template, corrected_applicability, corrected_quote, corrected_inherited_from, confidence, evidence, official_url`。
