# norm-c219 规范实例复核报告

## 一、范围与依据

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c219.jsonl` 全部 **100** 个实例，覆盖《中华人民共和国价格管理条例》第28—39条（42条）、《医疗用毒性药品管理办法》第1—14条（42条）、《扫除文盲工作条例》第1—7条（16条）。
- 原文依据：逐条读取三份 `data/normalized/<document-id>.json`。程序校验确认 **100/100 quote 均为对应条文的连续子串**；compact 切片与 `data/semantic/inventory_v2.json` 对应 template、applicability、span、inherited_from、table **无字段差异**。本报告仅提出修正，不改写库存。
- 专家意见：已读取 `reviews/legal-experts/major-defects.md/json` 与 `skipped-fragments.md/json`。两项 major 缺陷针对劳动合同法、立法法，不直接涉及本片；本片存在同型问题，包括主体由规制对象/追责机关替代、动作残片、触发条件丢失、自继承和错误串行继承。skipped-fragments 统计的15份文档不含本片三份文档；100条均为 `region=main`、`table={}`，无附表/表格碎片恢复问题。
- 官方来源：国家法律法规数据库，详见每条记录的 `official_url`。未使用二手来源，未修改 inventory、黄金集、源码或其他复核文件。

## 二、判定口径

1. **模态**：义务用 `duty`，禁止用 `prohibition`，授权/申请资格用 `permission`，权利/权限用 `right`/`power`，处罚用 `penalty`，刑事责任用 `liability`，定义、目的、转适用分别用 `definition`/`purpose`/`applicability`，施行与废止法律效果保留 `other`。
2. **主体**：义务主体、被处罚人、责任主体与追责机关分开。刑事责任实例的 `actor_role` 为承担刑事责任的行为人，司法机关写入 consequence；不能把人民法院、公安机关、国家机关等追责/监督机关误作违法责任主体。
3. **动作与后果**：`action_key` 去除条号、项号、连接词残片和整句自指；处罚、没收、刑责等写入 consequence。同句含多个动作而切片仅有一行时保留完整复合规则，并在证据中注明后续拆分建议。
4. **阶段**：定义、目的、一般管理用 `general`；立法/解释/制定细则用 `legislation`；处罚和强制执行用 `execution`；复议、起诉、监督纠正用 `review`；刑责追究用 `investigation`。
5. **条件、例外与继承**：“下列”必须替换为真实条件；年龄、资格、无资金、不能退还等进入 conditions；“除丧失学习能力”进入 exceptions；自继承、跨项链式继承和把并列许可当作前后阶段的继承均清理。
6. **拆分/合并/拒绝**：第29条引领句拒绝，13个枚举项作为定义保留；第30条统领句与六种处罚分别保留并通过 inherited_from 关联；同span但模态不同的义务/禁止拆分保留；第30条第（六）项、第38条、第9条处方管理、第39条施行与废止等建议后续拆分。
7. **时间、引文与表格**：时限保留起算事件；旧法发布日期不充当新法 time_scope。仅第100条定义引文不完整，扩引至第七条完整首句；其余 quote 无需修正。全部 table 为空且正确。

## 三、统计

| 裁决 | 数量 |
|---|---:|
| confirmed_correct | 5 |
| corrected | 94 |
| rejected | 1 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 97 |
| medium | 3 |
| low | 0 |

94 个 corrected 实例的字段修正分布（同一实例可计多字段）：

| 字段 | 修正数 |
|---|---:|
| modality | 49 |
| actor_role | 84 |
| action_key | 85 |
| consequence | 15 |
| stage | 41 |
| conditions | 83 |
| exceptions | 1 |
| time_scope | 16 |
| inherited_from | 36 |
| quote | 1 |

## 四、重点发现

- **价格条例第29条**：13项均为价格违法行为类型定义，原 `other/国家/execution` 泛化且把“国家定价”之国家误作主体；除第九项明示企业/行业组织外，其余未明示主体保留“未标明”。
- **价格条例第30条**：统领句和六种处罚的“下列”条件均落空；第六项原动作只剩“建议有关部门给予处分”，遗漏对直接责任人员和主管人员罚款；“以上处罚”错误继承第六项，已改回统领句。
- **责任主体与追责机关倒置**：价格条例第28、34、35条和毒性药品办法第11条刑事责任，改为违法/泄密/阻碍执法行为人承担责任，司法机关进入 consequence。
- **程序阶段错标**：价格条例第31条强制执行、第32条复议起诉、第33条监督纠正、第35条责任追究，以及毒性药品办法第12条复议起诉，均从 investigation/service/execution 等误标中纠正。
- **毒性药品办法**：第4—6条清除自继承和错误串行继承；第6条同span的义务与禁止拆分保留；第9条两类供应主体、处方剂量、调配复核和保存义务分别补全；第10条证明信、批准和购用量限制形成完整条件链。
- **扫除文盲条例**：第2条年龄条件与丧失学习能力例外分离；第3条基层单位负责人、村委会/居委会主体纠正；第4条“地方”义务主体和五年期限补全；第6条两种语言许可为并列选择，删除自继承和相互串联。
- **引文完整性**：第100条原quote在分号处截断，遗漏个人脱盲标准的三项累计能力要求，是本片唯一需要改写 quote 的实例。

## 五、拒绝与后续拆分

- **拒绝**：仅第3条（价格条例第29条引领句）。其规范内容已由第4—16条定义承载，独立保留属于重复父规则。
- **建议后续拆分**：价格条例第30条第（六）项（罚款与建议处分）、第36条（管理监督与核定收费标准）、第39条（施行与废止）；毒性药品办法第9条处方一次有效与保存二年；第10条科研教学申请与供应部门发售；扫除文盲条例第2条权利与义务。上述均为工程粒度建议，不改变本轮100条覆盖要求。

## 六、校验结果

- 输入/输出各100行，norm_id 顺序与集合完全一致，无遗漏、无重复。
- 100/100 原quote 是 normalized 对应条文的连续子串；第100条 corrected_quote 扩引后亦为完整连续子串。
- 所有 corrected_template 均含完整8字段，corrected_applicability 均含完整6字段；conditions/exceptions 均含 text/polarity/scope。
- 所有继承目标均存在，且无自继承；confirmed_correct 与 rejected 的 corrected_template/corrected_applicability 均为 null。
- 未修改 inventory、黄金集、源码或其他复核文件。

## 七、逐条覆盖索引

完整修正模板、适用条件、继承、证据和官方链接见同目录 `norm-c219.jsonl`。

| # | norm_id | 条/款/项 | verdict | 核心处理 |
|---:|---|---|---|---|
| 1 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a28-p0-root-77` | 28/p0 | corrected | penalty；主体=未标明；动作=对滥用职权、贪污受贿、徇私舞弊、玩忽职守的物价检查人员给予处分；stage=investigation；条件1项 |
| 2 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a28-p0-root-78` | 28/p0 | corrected | liability；主体=实施滥用职权、贪污受贿、徇私舞弊或者玩忽职守行为的物价检查人员；动作=承担刑事责任；stage=investigation；条件3项；继承=1项 |
| 3 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p0-root-79` | 29/p0 | rejected | 拒绝列举引领句；实质内容由第4—16条定义承载 |
| 4 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p1-一-80` | 29/p1/一 | corrected | definition；主体=未标明；动作=不执行国家定价收购、销售商品或者收取费用；stage=general；条件0项 |
| 5 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p2-二-81` | 29/p2/二 | corrected | definition；主体=未标明；动作=违反国家指导价的定价原则制定、调整商品价格或者收费标准；stage=general；条件0项 |
| 6 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p3-三-82` | 29/p3/三 | corrected | definition；主体=未标明；动作=抬级抬价、压级压价；stage=general；条件0项 |
| 7 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p4-四-83` | 29/p4/四 | corrected | definition；主体=未标明；动作=违反规定将计划内生产资料转为计划外高价出售；stage=general；条件0项 |
| 8 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p5-五-84` | 29/p5/五 | corrected | definition；主体=未标明；动作=将定量内供应城镇居民的商品按议价销售；stage=general；条件0项 |
| 9 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p6-六-85` | 29/p6/六 | corrected | definition；主体=未标明；动作=违反规定层层加价销售商品；stage=general；条件0项 |
| 10 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p7-七-86` | 29/p7/七 | corrected | definition；主体=未标明；动作=自立名目滥收费用；stage=general；条件0项 |
| 11 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p8-八-87` | 29/p8/八 | corrected | definition；主体=未标明；动作=采取以次充好、短尺少秤、降低质量等手段变相提高商品价格或者收费标准；stage=general；条件0项 |
| 12 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p9-九-88` | 29/p9/九 | corrected | definition；主体=企业或者行业组织；动作=企业之间或者行业组织商定垄断价格；stage=general；条件0项 |
| 13 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p10-十-89` | 29/p10/十 | corrected | definition；主体=未标明；动作=不执行提价申报制度；stage=general；条件0项 |
| 14 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p11-十一-90` | 29/p11/十一 | corrected | definition；主体=未标明；动作=不按规定明码标价；stage=general；条件0项 |
| 15 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p12-十二-91` | 29/p12/十二 | corrected | definition；主体=未标明；动作=泄露国家价格机密；stage=general；条件0项 |
| 16 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a29-p13-十三-92` | 29/p13/十三 | corrected | definition；主体=未标明；动作=其他违反价格法规、政策的行为；stage=general；条件0项 |
| 17 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a30-p0-root-93` | 30/p0 | corrected | penalty；主体=物价检查机构；动作=根据情节对第二十九条规定的价格违法行为予以处罚；stage=execution；条件1项 |
| 18 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a30-p1-一-94` | 30/p1/一 | corrected | penalty；主体=物价检查机构；动作=通报批评；stage=execution；条件1项；继承=1项 |
| 19 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a30-p2-二-95` | 30/p2/二 | corrected | penalty；主体=物价检查机构；动作=责令将非法所得退还购买者或者用户；stage=execution；条件1项；继承=1项 |
| 20 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a30-p3-三-96` | 30/p3/三 | corrected | penalty；主体=物价检查机构；动作=没收不能退还的非法所得；stage=execution；条件2项；继承=1项 |
| 21 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a30-p4-四-97` | 30/p4/四 | corrected | penalty；主体=物价检查机构；动作=处以罚款；stage=execution；条件1项；继承=1项 |
| 22 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a30-p5-五-98` | 30/p5/五 | corrected | penalty；主体=物价检查机构；动作=提请工商行政管理机关吊销营业执照；stage=execution；条件1项；继承=1项 |
| 23 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a30-p6-六-99` | 30/p6/六 | corrected | penalty；主体=物价检查机构；动作=对企业、事业单位的直接责任人员和主管人员处以罚款，并可以建议有关部门给予处分；stage=execution；条件2项；继承=1项 |
| 24 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a30-p7-root-100` | 30/p7 | corrected | permission；主体=物价检查机构；动作=并处第三十条所列处罚；stage=execution；条件1项；继承=1项 |
| 25 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a31-p0-root-101` | 31/p0 | corrected | permission；主体=物价检查机构；动作=按照有关规定通知其开户银行划拨拒缴的非法所得或者罚款；stage=execution；条件1项 |
| 26 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a31-p0-root-102` | 31/p0 | corrected | right；主体=物价检查机构；动作=将其商品变卖抵缴拒缴的非法所得或者罚款；stage=execution；条件2项 |
| 27 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a31-p1-root-103` | 31/p1 | corrected | duty；主体=被处罚的单位和个体工商户；动作=以退还或者被收缴的非法所得抵减结案年度的销售收入或者营业收入；stage=execution；条件2项；time=结案年度 |
| 28 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a31-p1-root-104` | 31/p1 | confirmed_correct | 字段与原文、库存一致，确认 |
| 29 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a32-p0-root-105` | 32/p0 | corrected | permission；主体=被处罚的单位和个人；动作=在收到处罚通知之日起十五日内向上一级物价检查机构申请复议；stage=review；条件1项；time=自收到处罚通知之日起十五日 |
| 30 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a32-p0-root-106` | 32/p0 | corrected | duty；主体=上一级物价检查机构；动作=在收到复议申请之日起三十日内作出复议决定；stage=review；条件1项；time=自收到复议申请之日起三十日；继承=1项 |
| 31 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a32-p0-root-107` | 32/p0 | corrected | procedure；主体=物价检查机构；动作=在复议期间照常执行原处罚决定；stage=execution；条件2项；time=复议期间；继承=1项 |
| 32 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a32-p0-root-108` | 32/p0 | corrected | permission；主体=申诉人；动作=在收到复议通知之日起十五日内向人民法院起诉；stage=review；条件1项；time=自收到复议通知之日起十五日；继承=1项 |
| 33 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a33-p0-root-109` | 33/p0 | corrected | right；主体=国家物价部门、上级物价检查机构；动作=纠正或者责令重新处理已经生效的处罚决定；stage=review；条件2项 |
| 34 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a34-p0-root-110` | 34/p0 | corrected | penalty；主体=公安机关；动作=依照《中华人民共和国治安管理处罚条例》的规定予以处罚；stage=execution；条件1项 |
| 35 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a34-p0-root-111` | 34/p0 | corrected | liability；主体=拒绝、阻碍物价检查人员依法执行职务的行为人；动作=承担刑事责任；stage=investigation；条件3项；继承=1项 |
| 36 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a35-p0-root-112` | 35/p0 | corrected | duty；主体=上级物价部门或者同级物价部门；动作=负责纠正违反价格管理权限、程序制定的商品价格或者收费标准，并按干部管理权限追究有关人员的责任；stage=review；条件1项 |
| 37 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a35-p1-root-113` | 35/p1 | corrected | liability；主体=泄露国家价格机密的行为人；动作=承担泄露国家价格机密的责任；stage=investigation；条件1项 |
| 38 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a36-p0-root-114` | 36/p0 | corrected | duty；主体=物价部门；动作=根据国家的价格方针、政策进行管理和监督，并会同有关部门核定收费标准；stage=general；条件1项 |
| 39 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a37-p0-root-115` | 37/p0 | corrected | applicability；主体=在我国境内设立的外商投资企业；动作=价格管理按照国家有关规定执行；stage=general；条件1项 |
| 40 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a38-p0-root-116` | 38/p0 | corrected | power；主体=国家物价局；动作=负责解释本条例；stage=legislation；条件0项 |
| 41 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a38-p0-root-117` | 38/p0 | corrected | power；主体=国家物价局；动作=制定施行细则；stage=legislation；条件0项 |
| 42 | `external-audit-ff8080816f3cbb3c016f414e564d2130-a39-p0-root-118` | 39/p0 | corrected | other；主体=未标明；动作=本条例自发布之日起施行，同时废止1982年7月7日国务院发布的《物价管理暂行条例》；stage=general；条件0项；time=自发布之日起 |
| 43 | `external-audit-ff8080816f3cbb3c016f415620d42280-a1-p0-root-1` | 1/p0 | corrected | purpose；主体=国务院；动作=制定本办法；stage=legislation；条件0项 |
| 44 | `external-audit-ff8080816f3cbb3c016f415620d42280-a2-p0-root-2` | 2/p0 | corrected | definition；主体=未标明；动作=医疗用毒性药品（以下简称毒性药品）是指毒性剧烈、治疗剂量与中毒剂量相近，使用不当会致人中毒或死亡的药品；stage=general；条件0项 |
| 45 | `external-audit-ff8080816f3cbb3c016f415620d42280-a2-p1-root-3` | 2/p1 | corrected | power；主体=卫生部会同国家医药管理局、国家中医药管理局；动作=规定毒性药品的管理品种；stage=general；条件1项 |
| 46 | `external-audit-ff8080816f3cbb3c016f415620d42280-a3-p0-root-4` | 3/p0 | corrected | duty；主体=省、自治区、直辖市医药管理部门、省、自治区、直辖市卫生行政部门；动作=根据医疗需要制定毒性药品年度生产、收购、供应和配制计划，经卫生行政部门审核后下达给指定单位并抄报卫生部、国家医药管理局和国家中医药管理局；stage=general；条件1项 |
| 47 | `external-audit-ff8080816f3cbb3c016f415620d42280-a3-p0-root-5` | 3/p0 | corrected | prohibition；主体=生产单位；动作=擅自改变生产计划自行销售；stage=general；条件1项；继承=1项 |
| 48 | `external-audit-ff8080816f3cbb3c016f415620d42280-a4-p0-root-6` | 4/p0 | corrected | duty；主体=药厂；动作=由医药专业人员负责生产、配制和质量检验，并建立严格的管理制度；stage=general；条件0项 |
| 49 | `external-audit-ff8080816f3cbb3c016f415620d42280-a4-p0-root-7` | 4/p0 | corrected | duty；主体=药厂；动作=防止与其他药品混杂；stage=general；条件1项；继承=1项 |
| 50 | `external-audit-ff8080816f3cbb3c016f415620d42280-a4-p0-root-8` | 4/p0 | corrected | duty；主体=药厂；动作=每次配料经二人以上复核无误，并详细记录每次生产所用原料和成品数；stage=review；条件1项；继承=1项 |
| 51 | `external-audit-ff8080816f3cbb3c016f415620d42280-a4-p0-root-9` | 4/p0 | corrected | duty；主体=经手人；动作=签字备查；stage=review；条件1项；继承=1项 |
| 52 | `external-audit-ff8080816f3cbb3c016f415620d42280-a4-p0-root-10` | 4/p0 | corrected | duty；主体=药厂；动作=将所用工具、容器处理干净；stage=execution；条件1项；继承=1项 |
| 53 | `external-audit-ff8080816f3cbb3c016f415620d42280-a4-p0-root-11` | 4/p0 | corrected | duty；主体=药厂；动作=确保标示量准确无误并在包装容器上设置毒药标志；stage=execution；条件0项；继承=1项 |
| 54 | `external-audit-ff8080816f3cbb3c016f415620d42280-a5-p0-root-12` | 5/p0 | corrected | duty；主体=各级医药管理部门指定的药品经营单位；动作=负责毒性药品的收购、经营；stage=general；条件1项 |
| 55 | `external-audit-ff8080816f3cbb3c016f415620d42280-a5-p0-root-13` | 5/p0 | corrected | duty；主体=国营药店、医疗单位；动作=负责配方用药；stage=general；条件1项 |
| 56 | `external-audit-ff8080816f3cbb3c016f415620d42280-a5-p0-root-14` | 5/p0 | corrected | prohibition；主体=其他任何单位或者个人；动作=从事毒性药品的收购、经营和配方业务；stage=general；条件1项 |
| 57 | `external-audit-ff8080816f3cbb3c016f415620d42280-a6-p0-root-15` | 6/p0 | corrected | duty；主体=收购、经营、加工、使用毒性药品的单位；动作=建立健全保管、验收、领发、核对等制度，严防收假、发错，划定仓间或仓位、专柜加锁并由专人保管；stage=general；条件1项 |
| 58 | `external-audit-ff8080816f3cbb3c016f415620d42280-a6-p0-root-16` | 6/p0 | corrected | prohibition；主体=收购、经营、加工、使用毒性药品的单位；动作=将毒性药品与其他药品混杂；stage=general；条件1项；继承=1项 |
| 59 | `external-audit-ff8080816f3cbb3c016f415620d42280-a6-p1-root-17` | 6/p1 | corrected | duty；主体=收购、经营、加工、使用毒性药品的单位；动作=在毒性药品包装容器上印有毒药标志；stage=general；条件1项；继承=1项 |
| 60 | `external-audit-ff8080816f3cbb3c016f415620d42280-a6-p1-root-18` | 6/p1 | corrected | duty；主体=未标明；动作=采取有效措施防止运输毒性药品过程中发生事故；stage=general；条件1项 |
| 61 | `external-audit-ff8080816f3cbb3c016f415620d42280-a7-p0-root-19` | 7/p0 | corrected | duty；主体=加工炮制毒性中药的单位或者个人；动作=按照《中华人民共和国药典》或者省、自治区、直辖市卫生行政部门制定的《炮制规范》的规定加工炮制毒性中药；stage=general；条件1项 |
| 62 | `external-audit-ff8080816f3cbb3c016f415620d42280-a7-p0-root-20` | 7/p0 | corrected | applicability；主体=未标明；动作=符合药用要求的药材方可供应、配方和用于中成药生产；stage=general；条件1项 |
| 63 | `external-audit-ff8080816f3cbb3c016f415620d42280-a8-p0-root-21` | 8/p0 | confirmed_correct | 字段与原文、库存一致，确认 |
| 64 | `external-audit-ff8080816f3cbb3c016f415620d42280-a8-p1-root-22` | 8/p1 | corrected | duty；主体=生产毒性药品及其制剂的单位；动作=妥善处理生产毒性药品过程中产生的废弃物；stage=execution；条件1项；继承=1项 |
| 65 | `external-audit-ff8080816f3cbb3c016f415620d42280-a8-p1-root-23` | 8/p1 | corrected | prohibition；主体=生产毒性药品及其制剂的单位；动作=污染环境；stage=execution；条件1项；继承=1项 |
| 66 | `external-audit-ff8080816f3cbb3c016f415620d42280-a9-p0-root-24` | 9/p0 | corrected | duty；主体=医疗单位；动作=凭医生签名的正式处方供应和调配毒性药品；stage=execution；条件1项 |
| 67 | `external-audit-ff8080816f3cbb3c016f415620d42280-a9-p0-root-25` | 9/p0 | corrected | duty；主体=国营药店；动作=凭盖有医生所在医疗单位公章的正式处方供应和调配毒性药品；stage=execution；条件1项 |
| 68 | `external-audit-ff8080816f3cbb3c016f415620d42280-a9-p0-root-26` | 9/p0 | corrected | prohibition；主体=未标明；动作=每次处方剂量超过二日极量；stage=general；条件1项；time=二日极量；继承=2项 |
| 69 | `external-audit-ff8080816f3cbb3c016f415620d42280-a9-p1-root-27` | 9/p1 | corrected | duty；主体=医疗单位、国营药店的调配人员；动作=认真负责、计量准确、按医嘱注明要求，并由配方人员及具有药师以上技术职称的复核人员签名盖章后方可发出；stage=review；条件1项；继承=2项 |
| 70 | `external-audit-ff8080816f3cbb3c016f415620d42280-a9-p1-root-28` | 9/p1 | corrected | duty；主体=医疗单位、国营药店；动作=对处方未注明“生用”的毒性中药付炮制品；stage=review；条件1项；继承=2项 |
| 71 | `external-audit-ff8080816f3cbb3c016f415620d42280-a9-p1-root-29` | 9/p1 | corrected | duty；主体=医疗单位、国营药店；动作=发现处方有疑问时，经原处方医生重新审定后再行调配；stage=review；条件1项；继承=2项 |
| 72 | `external-audit-ff8080816f3cbb3c016f415620d42280-a9-p1-root-30` | 9/p1 | corrected | duty；主体=医疗单位、国营药店；动作=处方一次有效，取药后保存二年备查；stage=review；条件1项；time=取药后二年；继承=2项 |
| 73 | `external-audit-ff8080816f3cbb3c016f415620d42280-a10-p0-root-31` | 10/p0 | corrected | duty；主体=科研和教学单位、供应部门；动作=科研和教学单位持本单位证明信并经单位所在地县以上卫生行政部门批准后，供应部门发售毒性药品；stage=general；条件3项 |
| 74 | `external-audit-ff8080816f3cbb3c016f415620d42280-a10-p1-root-32` | 10/p1 | corrected | duty；主体=购买者、供应部门；动作=群众自配民间单、秘、验方需用毒性中药时，购买者持有规定证明信后由供应部门发售；stage=general；条件2项 |
| 75 | `external-audit-ff8080816f3cbb3c016f415620d42280-a10-p1-root-33` | 10/p1 | corrected | prohibition；主体=购买者；动作=每次购用量超过二日极量；stage=general；条件1项；time=二日极量；继承=1项 |
| 76 | `external-audit-ff8080816f3cbb3c016f415620d42280-a11-p0-root-34` | 11/p0 | corrected | penalty；主体=违反本办法规定擅自生产、收购、经营毒性药品的单位或者个人；动作=擅自生产、收购、经营毒性药品；stage=execution；条件2项 |
| 77 | `external-audit-ff8080816f3cbb3c016f415620d42280-a11-p0-root-35` | 11/p0 | corrected | liability；主体=违反本办法规定擅自生产、收购、经营毒性药品且情节严重的单位或者个人；动作=承担刑事责任；stage=investigation；条件4项；继承=1项 |
| 78 | `external-audit-ff8080816f3cbb3c016f415620d42280-a12-p0-root-36` | 12/p0 | corrected | permission；主体=当事人；动作=在接到处罚通知之日起十五日内向作出处理的机关的上级机关申请复议；stage=review；条件1项；time=自接到处罚通知之日起十五日 |
| 79 | `external-audit-ff8080816f3cbb3c016f415620d42280-a12-p0-root-37` | 12/p0 | corrected | duty；主体=当事人；动作=在申请复议期间执行原处罚决定；stage=execution；条件1项；time=申请复议期间；继承=1项 |
| 80 | `external-audit-ff8080816f3cbb3c016f415620d42280-a12-p0-root-38` | 12/p0 | corrected | duty；主体=上级机关；动作=在接到申请之日起十日内作出答复；stage=review；条件1项；time=自接到申请之日起十日；继承=1项 |
| 81 | `external-audit-ff8080816f3cbb3c016f415620d42280-a12-p0-root-39` | 12/p0 | corrected | permission；主体=当事人；动作=在接到答复之日起十五日内向人民法院起诉；stage=review；条件1项；time=自接到答复之日起十五日；继承=1项 |
| 82 | `external-audit-ff8080816f3cbb3c016f415620d42280-a13-p0-root-40` | 13/p0 | corrected | power；主体=卫生部；动作=负责解释本办法；stage=legislation；条件0项 |
| 83 | `external-audit-ff8080816f3cbb3c016f415620d42280-a14-p0-root-41` | 14/p0 | corrected | other；主体=未标明；动作=本办法自发布之日起施行；stage=general；条件0项；time=自发布之日起 |
| 84 | `external-audit-ff8080816f3cbb3c016f415620d42280-a14-p0-root-42` | 14/p0 | corrected | other；主体=未标明；动作=废止1964年4月20日卫生部、商业部、化工部发布的《管理毒药、限制性剧药暂行规定》，1964年12月7日卫生部、商业部发布的《管理毒性中药的暂行办法》，1979年6月30日卫生部、国家医药管理总局发布的《医疗用毒药、限制性剧药管理规定》；stage=general；条件0项；time=自本办法发布之日起 |
| 85 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a1-p0-root-1` | 1/p0 | corrected | purpose；主体=国务院；动作=制定本条例；stage=legislation；条件0项 |
| 86 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a2-p0-root-2` | 2/p0 | corrected | duty；主体=年满十五周岁以上的文盲、半文盲公民；动作=接受扫除文盲教育；stage=general；条件2项；例外1项 |
| 87 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a2-p1-root-3` | 2/p1 | corrected | duty；主体=县级人民政府教育行政部门；动作=组织鉴定丧失学习能力者；stage=general；条件1项 |
| 88 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a3-p0-root-4` | 3/p0 | confirmed_correct | 字段与原文、库存一致，确认 |
| 89 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a3-p0-root-5` | 3/p0 | corrected | duty；主体=地方各级教育行政部门；动作=加强对扫除文盲工作的具体管理；stage=general；条件0项 |
| 90 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a3-p1-root-6` | 3/p1 | corrected | duty；主体=单位行政领导；动作=负责城乡基层单位的扫除文盲工作；stage=general；条件2项 |
| 91 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a3-p2-root-7` | 3/p2 | corrected | duty；主体=村民委员会、居民委员会；动作=积极协助组织扫除文盲工作；stage=general；条件0项 |
| 92 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a4-p0-root-8` | 4/p0 | corrected | duty；主体=未标明；动作=将扫除文盲与普及初等义务教育统筹规划、同步实施；stage=general；条件1项 |
| 93 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a4-p0-root-9` | 4/p0 | corrected | duty；主体=已经实现基本普及初等义务教育、尚未完成扫除文盲任务的地方的人民政府；动作=在五年以内实现基本扫除文盲的目标；stage=general；条件2项；time=五年以内 |
| 94 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a5-p0-root-10` | 5/p0 | confirmed_correct | 字段与原文、库存一致，确认 |
| 95 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a5-p1-root-11` | 5/p1 | corrected | duty；主体=未标明；动作=采取因地制宜、灵活多样的扫除文盲教育形式；stage=general；条件1项；继承=1项 |
| 96 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a5-p2-root-12` | 5/p2 | corrected | power；主体=省、自治区、直辖市教育行政部门；动作=审定扫除文盲教育教材；stage=general；条件1项 |
| 97 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a6-p0-root-13` | 6/p0 | confirmed_correct | 字段与原文、库存一致，确认 |
| 98 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a6-p0-root-14` | 6/p0 | corrected | permission；主体=少数民族地区的扫除文盲教学实施主体；动作=使用本民族语言文字教学；stage=general；条件1项；继承=1项 |
| 99 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a6-p0-root-15` | 6/p0 | corrected | permission；主体=少数民族地区的扫除文盲教学实施主体；动作=使用当地各民族通用的语言文字教学；stage=general；条件1项；继承=1项 |
| 100 | `external-audit-ff8080816f3cbb3c016f41585aaa22a1-a7-p0-root-16` | 7/p0 | corrected | definition；主体=个人；动作=个人脱盲标准：农民识一千五百个汉字，企业和事业单位职工、城镇居民识二千个汉字；能够看懂浅显通俗的报刊、文章，能够记简单的帐目，能够书写简单的应用文；stage=general；条件0项；扩引quote |
