# norm-c162 规范实例复核报告

## 一、范围、依据与结论

- 复核对象：[norm-c162.jsonl](<reviews/round2/norm-review/slices-compact/norm-c162.jsonl>) 全部 **100** 个实例：海岛保护法第57—58条5项，石油天然气管道保护法第1—39条95项。
- 逐条比对两份 normalized 对应条文、[inventory_v2.json](<data/semantic/inventory_v2.json>) 的 template/applicability/span/inherited_from/table，并读取 [major-defects.md](<reviews/legal-experts/major-defects.md>)、[major-defects.json](<reviews/legal-experts/major-defects.json>)、[skipped-fragments.md](<reviews/legal-experts/skipped-fragments.md>)、[skipped-fragments.json](<reviews/legal-experts/skipped-fragments.json>)。两份专家报告未直接覆盖本片两部法律；本片仍排查同类主体错配、占位条件、错误继承、清单碎片及附件误隔离风险。
- 引文核验：100/100 原 quote 与 inventory span 及 normalized 条文连续子串一致；全部 region=main、table={}。本片无 skipped_fragments 或附件/表格恢复问题。第31、35、36条将清单并入总规则时扩展 corrected_quote，扩展部分均为同条连续原文。
- 官方文本链接取自 normalized 的 source.detail_url（国家法律法规数据库）。未修改 inventory、黄金集、源码或 normalized 数据。

## 二、裁决统计

| verdict | 数量 |
|---|---:|
| confirmed_correct | 15 |
| corrected | 74 |
| rejected | 11 |
| needs_legal_review | 0 |
| **合计** | **100** |

| 置信度 | 数量 |
|---|---:|
| high | 93 |
| medium | 7 |
| low | 0 |

## 三、主要缺陷与处理

1. **定义与条号污染**：海岛保护法第57条四项定义删除项号、整句自指条件及无意义链式继承；施行条删除条号并补足日期起算。
2. **主体与模态**：法源“法律”不是行为主体；被动句按施事者或上下文补足；任何单位和个人不得缩为个人；许可、义务、禁止、权利、责任例外和定义分别归位。
3. **条件、例外与时间**：将“下列”占位替换为真实对象、地域或法定条件；第26条“另有约定”归入exceptions；第32、33条但书单列；第20、37条保留并补全期限起算。
4. **继承清理**：定义无须继承；第13条环评不继承地理限制特例；第28、30条各项只继承总禁止句而非上一项；第38、39条补足必要的上下文继承。
5. **拆分/合并/拒绝**：第31、35、36条9个清单成员无独立谓语，拒绝独立成例并并入各自总规则条件；第38条“人或者使用权人”权利残片及重复赔偿实例拒绝；第38条许可与告知、审查与交付等复合规则在现有100行内保全完整内容，证据注明可进一步工程拆分。
6. **表格**：本片全部table={}，无表格规范；专家报告所述税率、事故等级和附件三误隔离不适用于本片。

## 四、逐条裁决

| # | norm_id | 文档/条 | 裁决 | 置信度 | 修正后模态/主体/动作或理由 |
|---:|---|---|---|---|---|
| 1 | `external-audit-2c909fdd678bf17901678bf707d50569-a57-p2-二-130` | 海岛保护法 / 57 | corrected | high | definition / 未标明 / 无居民海岛，是指不属于居民户籍管理的住址登记地的海岛 / general |
| 2 | `external-audit-2c909fdd678bf17901678bf707d50569-a57-p3-三-131` | 海岛保护法 / 57 | corrected | high | definition / 未标明 / 低潮高地，是指在低潮时四面环海水并高于水面但在高潮时没入水中的自然形成的陆地区域 / general |
| 3 | `external-audit-2c909fdd678bf17901678bf707d50569-a57-p4-四-132` | 海岛保护法 / 57 | corrected | high | definition / 未标明 / 填海连岛，是指通过填海造地等方式将海岛与陆地或者海岛与海岛连接起来的行为 / general |
| 4 | `external-audit-2c909fdd678bf17901678bf707d50569-a57-p5-五-133` | 海岛保护法 / 57 | corrected | high | definition / 未标明 / 临时性利用无居民海岛，是指因公务、教学、科学调查、救灾、避险等需要而短期登临、停靠无居民海岛的行为 / general |
| 5 | `external-audit-2c909fdd678bf17901678bf707d50569-a58-p0-root-134` | 海岛保护法 / 58 | corrected | high | other / 未标明 / 本法自2010年3月1日起施行 / general |
| 6 | `external-audit-2c909fdd678bf17901678bf70e16059b-a1-p0-root-1` | 石油天然气管道保护法 / 1 | corrected | medium | purpose / 全国人民代表大会常务委员会 / 制定本法 / general |
| 7 | `external-audit-2c909fdd678bf17901678bf70e16059b-a2-p0-root-2` | 石油天然气管道保护法 / 2 | corrected | high | procedure / 未标明 / 中华人民共和国境内输送石油、天然气的管道的保护，适用本法 / general |
| 8 | `external-audit-2c909fdd678bf17901678bf70e16059b-a2-p1-root-3` | 石油天然气管道保护法 / 2 | corrected | high | procedure / 未标明 / 城镇燃气管道和炼油、化工等企业厂区内管道的保护，不适用本法 / general |
| 9 | `external-audit-2c909fdd678bf17901678bf70e16059b-a3-p0-root-4` | 石油天然气管道保护法 / 3 | corrected | high | definition / 未标明 / 本法所称石油包括原油和成品油，所称天然气包括天然气、煤层气和煤制气 / general |
| 10 | `external-audit-2c909fdd678bf17901678bf70e16059b-a3-p1-root-5` | 石油天然气管道保护法 / 3 | corrected | high | definition / 未标明 / 本法所称管道包括管道及管道附属设施 / general |
| 11 | `external-audit-2c909fdd678bf17901678bf70e16059b-a4-p0-root-6` | 石油天然气管道保护法 / 4 | corrected | high | duty / 国务院能源主管部门 / 主管全国管道保护工作；组织编制并实施全国管道发展规划；统筹协调全国管道发展规划与其他专项规划的衔接；协调跨省、自治区、直辖市管道保护的重大问题 / general |
| 12 | `external-audit-2c909fdd678bf17901678bf70e16059b-a4-p0-root-7` | 石油天然气管道保护法 / 4 | corrected | high | duty / 国务院其他有关部门 / 负责管道保护的相关工作 / general |
| 13 | `external-audit-2c909fdd678bf17901678bf70e16059b-a5-p0-root-8` | 石油天然气管道保护法 / 5 | corrected | high | duty / 省、自治区、直辖市人民政府能源主管部门和设区的市级、县级人民政府指定的部门 / 主管本行政区域的管道保护工作；协调处理本行政区域管道保护的重大问题；指导、监督有关单位履行管道保护义务；依法查处危害管道安全的违法行为 / general |
| 14 | `external-audit-2c909fdd678bf17901678bf70e16059b-a5-p0-root-9` | 石油天然气管道保护法 / 5 | corrected | high | duty / 县级以上地方人民政府其他有关部门 / 负责管道保护的相关工作 / general |
| 15 | `external-audit-2c909fdd678bf17901678bf70e16059b-a5-p1-root-10` | 石油天然气管道保护法 / 5 | corrected | high | definition / 未标明 / 省、自治区、直辖市人民政府能源主管部门和设区的市级、县级人民政府指定的部门，统称为县级以上地方人民政府主管管道保护工作的部门 / general |
| 16 | `external-audit-2c909fdd678bf17901678bf70e16059b-a6-p0-root-11` | 石油天然气管道保护法 / 6 | corrected | high | duty / 县级以上地方人民政府 / 加强对本行政区域管道保护工作的领导；督促、检查有关部门依法履行管道保护职责；组织排除管道的重大外部安全隐患 / general |
| 17 | `external-audit-2c909fdd678bf17901678bf70e16059b-a7-p0-root-12` | 石油天然气管道保护法 / 7 | corrected | high | duty / 管道企业 / 遵守本法和有关规划、建设、安全生产、质量监督、环境保护等法律、行政法规；执行国家技术规范的强制性要求；建立、健全本企业有关管道保护的规章制度和操作规程并组织实施；宣传管道安全与保护知识；履行管道保护义务；接受人民政府及其有关部门依法实施的监督；保障管道安全运行 / execution |
| 18 | `external-audit-2c909fdd678bf17901678bf70e16059b-a8-p0-root-13` | 石油天然气管道保护法 / 8 | corrected | high | prohibition / 任何单位和个人 / 实施危害管道安全的行为 / general |
| 19 | `external-audit-2c909fdd678bf17901678bf70e16059b-a8-p1-root-14` | 石油天然气管道保护法 / 8 | corrected | high | right / 任何单位和个人 / 向县级以上地方人民政府主管管道保护工作的部门或者其他有关部门举报 / general |
| 20 | `external-audit-2c909fdd678bf17901678bf70e16059b-a8-p1-root-15` | 石油天然气管道保护法 / 8 | corrected | high | duty / 接到举报的部门 / 在职责范围内及时处理 / general |
| 21 | `external-audit-2c909fdd678bf17901678bf70e16059b-a9-p0-root-16` | 石油天然气管道保护法 / 9 | corrected | high | other / 国家 / 鼓励和促进管道保护新技术的研究开发和推广应用 / general |
| 22 | `external-audit-2c909fdd678bf17901678bf70e16059b-a10-p0-root-17` | 石油天然气管道保护法 / 10 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；主体未明示，保留未标明；规划建设适用对象作为条件正确。 |
| 23 | `external-audit-2c909fdd678bf17901678bf70e16059b-a11-p0-root-18` | 石油天然气管道保护法 / 11 | corrected | high | duty / 国务院能源主管部门 / 根据国民经济和社会发展的需要组织编制全国管道发展规划 / general |
| 24 | `external-audit-2c909fdd678bf17901678bf70e16059b-a11-p0-root-19` | 石油天然气管道保护法 / 11 | corrected | high | duty / 国务院能源主管部门 / 征求国务院有关部门以及有关省、自治区、直辖市人民政府的意见 / general |
| 25 | `external-audit-2c909fdd678bf17901678bf70e16059b-a11-p1-root-20` | 石油天然气管道保护法 / 11 | corrected | high | duty / 国务院能源主管部门 / 使全国管道发展规划符合国家能源规划，并与土地利用总体规划、城乡规划以及矿产资源、环境保护、水利、铁路、公路、航道、港口、电信等规划相协调 / general |
| 26 | `external-audit-2c909fdd678bf17901678bf70e16059b-a12-p0-root-21` | 石油天然气管道保护法 / 12 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；依据全国管道发展规划是适用条件；其余主体、动作与阶段正确。 |
| 27 | `external-audit-2c909fdd678bf17901678bf70e16059b-a12-p0-root-22` | 石油天然气管道保护法 / 12 | corrected | medium | duty / 城乡规划主管部门 / 依法将经审核符合城乡规划的管道建设选线方案纳入当地城乡规划 / general |
| 28 | `external-audit-2c909fdd678bf17901678bf70e16059b-a12-p1-root-23` | 石油天然气管道保护法 / 12 | corrected | high | prohibition / 任何单位和个人 / 擅自改变纳入城乡规划的管道建设用地的用途 / general |
| 29 | `external-audit-2c909fdd678bf17901678bf70e16059b-a13-p0-root-24` | 石油天然气管道保护法 / 13 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；选线要求未明示主体，保留未标明；动作、条件和执行阶段正确。 |
| 30 | `external-audit-2c909fdd678bf17901678bf70e16059b-a13-p1-root-25` | 石油天然气管道保护法 / 13 | corrected | high | duty / 管道企业 / 提出防护方案，经管道保护方面的专家评审论证，并经管道所在地县级以上地方人民政府主管管道保护工作的部门批准后，方可建设 / execution |
| 31 | `external-audit-2c909fdd678bf17901678bf70e16059b-a13-p2-root-26` | 石油天然气管道保护法 / 13 | corrected | high | duty / 管道企业 / 依法对管道建设项目进行环境影响评价 / execution |
| 32 | `external-audit-2c909fdd678bf17901678bf70e16059b-a14-p0-root-27` | 石油天然气管道保护法 / 14 | corrected | high | procedure / 未标明 / 依照《中华人民共和国土地管理法》等法律、行政法规的规定执行管道建设使用土地 / execution |
| 33 | `external-audit-2c909fdd678bf17901678bf70e16059b-a14-p1-root-28` | 石油天然气管道保护法 / 14 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；土地类型、影响土地使用及管道企业主体语义正确；条件末尾虽重复主体但无实质错误。 |
| 34 | `external-audit-2c909fdd678bf17901678bf70e16059b-a15-p0-root-29` | 石油天然气管道保护法 / 15 | corrected | high | prohibition / 任何单位和个人 / 阻碍依照法律和国务院的规定取得行政许可或者已报送备案并符合开工条件的管道项目建设 / general |
| 35 | `external-audit-2c909fdd678bf17901678bf70e16059b-a16-p0-root-30` | 石油天然气管道保护法 / 16 | corrected | medium | duty / 管道建设单位 / 遵守法律、行政法规有关建设工程质量管理的规定 / execution |
| 36 | `external-audit-2c909fdd678bf17901678bf70e16059b-a16-p1-root-31` | 石油天然气管道保护法 / 16 | corrected | high | duty / 管道企业 / 依照有关法律、行政法规的规定，选择具备相应资质的勘察、设计、施工、工程监理单位进行管道建设 / execution |
| 37 | `external-audit-2c909fdd678bf17901678bf70e16059b-a16-p2-root-32` | 石油天然气管道保护法 / 16 | corrected | high | duty / 管道企业 / 使管道的安全保护设施与管道主体工程同时设计、同时施工、同时投入使用 / execution |
| 38 | `external-audit-2c909fdd678bf17901678bf70e16059b-a16-p3-root-33` | 石油天然气管道保护法 / 16 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；产品质量要求、主体、条件及执行阶段正确。 |
| 39 | `external-audit-2c909fdd678bf17901678bf70e16059b-a17-p0-root-34` | 石油天然气管道保护法 / 17 | corrected | high | duty / 管道企业 / 遵守本法和有关法律、行政法规，执行国家技术规范的强制性要求 / execution |
| 40 | `external-audit-2c909fdd678bf17901678bf70e16059b-a18-p0-root-35` | 石油天然气管道保护法 / 18 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；企业主体、设置标志动作、条件和执行阶段均正确。 |
| 41 | `external-audit-2c909fdd678bf17901678bf70e16059b-a18-p0-root-36` | 石油天然气管道保护法 / 18 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；触发条件正确；条件末尾虽重复主体但无实质错误。 |
| 42 | `external-audit-2c909fdd678bf17901678bf70e16059b-a19-p0-root-37` | 石油天然气管道保护法 / 19 | corrected | medium | duty / 管道企业 / 按照国家有关规定进行竣工验收 / execution |
| 43 | `external-audit-2c909fdd678bf17901678bf70e16059b-a19-p0-root-38` | 石油天然气管道保护法 / 19 | corrected | medium | duty / 管道企业 / 审查管道是否符合本法规定的管道保护要求；验收合格后方可正式交付使用 / execution |
| 44 | `external-audit-2c909fdd678bf17901678bf70e16059b-a20-p0-root-39` | 石油天然气管道保护法 / 20 | corrected | high | duty / 管道企业 / 自管道竣工验收合格之日起六十日内，将竣工测量图报管道所在地县级以上地方人民政府主管管道保护工作的部门备案 / execution |
| 45 | `external-audit-2c909fdd678bf17901678bf70e16059b-a20-p0-root-40` | 石油天然气管道保护法 / 20 | corrected | high | duty / 县级以上地方人民政府主管管道保护工作的部门 / 将管道企业报送的管道竣工测量图分送本级人民政府规划、建设、国土资源、铁路、交通、水利、公安、安全生产监督管理等部门和有关军事机关 / execution |
| 46 | `external-audit-2c909fdd678bf17901678bf70e16059b-a21-p0-root-41` | 石油天然气管道保护法 / 21 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；规划调整触发条件、主体及协商补偿动作均正确。 |
| 47 | `external-audit-2c909fdd678bf17901678bf70e16059b-a22-p0-root-42` | 石油天然气管道保护法 / 22 | corrected | high | duty / 管道企业 / 建立、健全管道巡护制度，配备专门人员对管道线路进行日常巡护 / execution |
| 48 | `external-audit-2c909fdd678bf17901678bf70e16059b-a22-p0-root-43` | 石油天然气管道保护法 / 22 | corrected | high | duty / 管道巡护人员 / 按照规定及时处理和报告危害管道安全的情形或者隐患 / execution |
| 49 | `external-audit-2c909fdd678bf17901678bf70e16059b-a23-p0-root-44` | 石油天然气管道保护法 / 23 | corrected | high | duty / 管道企业 / 定期对管道进行检测、维修，确保其处于良好状态 / execution |
| 50 | `external-audit-2c909fdd678bf17901678bf70e16059b-a23-p0-root-45` | 石油天然气管道保护法 / 23 | corrected | high | duty / 管道企业 / 对管道安全风险较大的区段和场所进行重点监测，采取有效措施防止管道事故的发生 / execution |
| 51 | `external-audit-2c909fdd678bf17901678bf70e16059b-a23-p1-root-46` | 石油天然气管道保护法 / 23 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；更新改造停用义务正确；清除条件中的主体并将阶段改为execution。 |
| 52 | `external-audit-2c909fdd678bf17901678bf70e16059b-a24-p0-root-47` | 石油天然气管道保护法 / 24 | corrected | high | duty / 管道企业 / 配备管道保护所必需的人员和技术装备；研究开发和使用先进适用的管道保护技术；保证管道保护所必需的经费投入；对在管道保护中做出突出贡献的单位和个人给予奖励 / execution |
| 53 | `external-audit-2c909fdd678bf17901678bf70e16059b-a25-p0-root-48` | 石油天然气管道保护法 / 25 | corrected | high | duty / 管道企业 / 及时排除发现的管道安全隐患 / execution |
| 54 | `external-audit-2c909fdd678bf17901678bf70e16059b-a25-p0-root-49` | 石油天然气管道保护法 / 25 | corrected | high | duty / 管道企业 / 向县级以上地方人民政府主管管道保护工作的部门报告 / execution |
| 55 | `external-audit-2c909fdd678bf17901678bf70e16059b-a25-p0-root-50` | 石油天然气管道保护法 / 25 | corrected | high | duty / 主管管道保护工作的部门 / 及时协调排除或者报请人民政府及时组织排除安全隐患 / execution |
| 56 | `external-audit-2c909fdd678bf17901678bf70e16059b-a26-p0-root-51` | 石油天然气管道保护法 / 26 | corrected | high | prohibition / 任何单位和个人 / 侵占管道企业依法取得使用权的土地 / general |
| 57 | `external-audit-2c909fdd678bf17901678bf70e16059b-a26-p1-root-52` | 石油天然气管道保护法 / 26 | corrected | high | permission / 管道企业 / 与有关单位、个人约定，同意有关单位、个人种植浅根农作物 / general |
| 58 | `external-audit-2c909fdd678bf17901678bf70e16059b-a26-p1-root-53` | 石油天然气管道保护法 / 26 | corrected | high | liability / 管道企业 / 不予赔偿因管道巡护、检测、维修造成的农作物损失 / general |
| 59 | `external-audit-2c909fdd678bf17901678bf70e16059b-a27-p0-root-54` | 石油天然气管道保护法 / 27 | corrected | high | duty / 管道沿线的有关单位、个人 / 给予必要的便利 / execution |
| 60 | `external-audit-2c909fdd678bf17901678bf70e16059b-a27-p1-root-55` | 石油天然气管道保护法 / 27 | corrected | high | duty / 管道企业 / 依法给予赔偿 / execution |
| 61 | `external-audit-2c909fdd678bf17901678bf70e16059b-a28-p0-root-56` | 石油天然气管道保护法 / 28 | corrected | high | prohibition / 任何单位和个人 / 实施下列危害管道安全的行为 / general |
| 62 | `external-audit-2c909fdd678bf17901678bf70e16059b-a28-p1-一-57` | 石油天然气管道保护法 / 28 | corrected | high | prohibition / 任何单位和个人 / 擅自开启、关闭管道阀门 / general |
| 63 | `external-audit-2c909fdd678bf17901678bf70e16059b-a28-p2-二-58` | 石油天然气管道保护法 / 28 | corrected | high | prohibition / 任何单位和个人 / 采用移动、切割、打孔、砸撬、拆卸等手段损坏管道 / general |
| 64 | `external-audit-2c909fdd678bf17901678bf70e16059b-a28-p3-三-59` | 石油天然气管道保护法 / 28 | corrected | high | prohibition / 任何单位和个人 / 移动、毁损、涂改管道标志 / general |
| 65 | `external-audit-2c909fdd678bf17901678bf70e16059b-a28-p4-四-60` | 石油天然气管道保护法 / 28 | corrected | high | prohibition / 任何单位和个人 / 在埋地管道上方巡查便道上行驶重型车辆 / general |
| 66 | `external-audit-2c909fdd678bf17901678bf70e16059b-a28-p5-五-61` | 石油天然气管道保护法 / 28 | corrected | high | prohibition / 任何单位和个人 / 在地面管道线路、架空管道线路和管桥上行走或者放置重物 / general |
| 67 | `external-audit-2c909fdd678bf17901678bf70e16059b-a29-p0-root-62` | 石油天然气管道保护法 / 29 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；原文未明示禁止主体，保留未标明；动作完整、无占位条件，地域范围保留在动作中可接受。 |
| 68 | `external-audit-2c909fdd678bf17901678bf70e16059b-a30-p0-root-63` | 石油天然气管道保护法 / 30 | corrected | high | prohibition / 任何单位和个人 / 实施下列危害管道安全的行为 / general |
| 69 | `external-audit-2c909fdd678bf17901678bf70e16059b-a30-p1-一-64` | 石油天然气管道保护法 / 30 | corrected | high | prohibition / 任何单位和个人 / 种植乔木、灌木、藤类、芦苇、竹子或者其他根系深达管道埋设部位可能损坏管道防腐层的深根植物 / general |
| 70 | `external-audit-2c909fdd678bf17901678bf70e16059b-a30-p2-二-65` | 石油天然气管道保护法 / 30 | corrected | high | prohibition / 任何单位和个人 / 取土、采石、用火、堆放重物、排放腐蚀性物质、使用机械工具进行挖掘施工 / general |
| 71 | `external-audit-2c909fdd678bf17901678bf70e16059b-a30-p3-三-66` | 石油天然气管道保护法 / 30 | corrected | high | prohibition / 任何单位和个人 / 挖塘、修渠、修晒场、修建水产养殖场、建温室、建家畜棚圈、建房以及修建其他建筑物、构筑物 / general |
| 72 | `external-audit-2c909fdd678bf17901678bf70e16059b-a31-p0-root-67` | 石油天然气管道保护法 / 31 | corrected | high | duty / 建筑物、构筑物修建单位 / 使建筑物、构筑物与管道线路和管道附属设施的距离符合国家技术规范的强制性要求 / execution |
| 73 | `external-audit-2c909fdd678bf17901678bf70e16059b-a31-p1-一-68` | 石油天然气管道保护法 / 31 | rejected | high | normalized 第31条；inventory span 90-124，原quote逐字一致、region=main、table={}。 |
| 74 | `external-audit-2c909fdd678bf17901678bf70e16059b-a31-p2-二-69` | 石油天然气管道保护法 / 31 | rejected | high | normalized 第31条；inventory span 125-166，原quote逐字一致、region=main、table={}。 |
| 75 | `external-audit-2c909fdd678bf17901678bf70e16059b-a31-p3-root-70` | 石油天然气管道保护法 / 31 | corrected | medium | duty / 未标明 / 按照保障管道及建筑物、构筑物安全和节约用地的原则确定前款规定的国家技术规范的强制性要求 / execution |
| 76 | `external-audit-2c909fdd678bf17901678bf70e16059b-a32-p0-root-71` | 石油天然气管道保护法 / 32 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；禁止行为、地域条件和一般阶段均正确；未明示主体不作臆造。 |
| 77 | `external-audit-2c909fdd678bf17901678bf70e16059b-a32-p0-root-72` | 石油天然气管道保护法 / 32 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；作为第32条禁止规范的但书例外，安全条件和防洪通航目的应独立，例外全文不再重复填入conditions/exceptions。 |
| 78 | `external-audit-2c909fdd678bf17901678bf70e16059b-a33-p0-root-73` | 石油天然气管道保护法 / 33 | corrected | high | prohibition / 任何单位和个人 / 采石、采矿、爆破 / general |
| 79 | `external-audit-2c909fdd678bf17901678bf70e16059b-a33-p1-root-74` | 石油天然气管道保护法 / 33 | corrected | medium | duty / 施工作业单位 / 经管道所在地县级人民政府主管管道保护工作的部门批准，并采取必要的安全防护措施，方可实施采石、爆破作业 / general |
| 80 | `external-audit-2c909fdd678bf17901678bf70e16059b-a34-p0-root-75` | 石油天然气管道保护法 / 34 | corrected | high | prohibition / 其他单位 / 使用管道专用伴行道路、管道水工防护设施、管道专用隧道等管道附属设施 / general |
| 81 | `external-audit-2c909fdd678bf17901678bf70e16059b-a35-p0-root-76` | 石油天然气管道保护法 / 35 | corrected | high | duty / 施工单位 / 向管道所在地县级人民政府主管管道保护工作的部门提出申请 / general |
| 82 | `external-audit-2c909fdd678bf17901678bf70e16059b-a35-p1-一-77` | 石油天然气管道保护法 / 35 | rejected | high | normalized 第35条；inventory span 50-64，原quote逐字一致、region=main、table={}。 |
| 83 | `external-audit-2c909fdd678bf17901678bf70e16059b-a35-p2-二-78` | 石油天然气管道保护法 / 35 | rejected | high | normalized 第35条；inventory span 65-163，原quote逐字一致、region=main、table={}。 |
| 84 | `external-audit-2c909fdd678bf17901678bf70e16059b-a35-p3-三-79` | 石油天然气管道保护法 / 35 | rejected | high | normalized 第35条；inventory span 164-236，原quote逐字一致、region=main、table={}。 |
| 85 | `external-audit-2c909fdd678bf17901678bf70e16059b-a35-p4-root-80` | 石油天然气管道保护法 / 35 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；主体、接到申请条件及协商签约动作正确；条件重复主体不构成实质错误。 |
| 86 | `external-audit-2c909fdd678bf17901678bf70e16059b-a35-p4-root-81` | 石油天然气管道保护法 / 35 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；协商不成是独立触发条件；安全评审与批准决定阶段正确，补足上下文继承。 |
| 87 | `external-audit-2c909fdd678bf17901678bf70e16059b-a36-p0-root-82` | 石油天然气管道保护法 / 36 | corrected | high | duty / 申请施工作业的单位 / 满足具有符合管道安全和公共安全要求的施工作业方案、已制定事故应急预案、施工作业人员具备管道保护知识、具有保障安全施工作业的设备和设施四项法定条件 / general |
| 88 | `external-audit-2c909fdd678bf17901678bf70e16059b-a36-p1-一-83` | 石油天然气管道保护法 / 36 | rejected | high | normalized 第36条；inventory span 44-70，原quote逐字一致、region=main、table={}。 |
| 89 | `external-audit-2c909fdd678bf17901678bf70e16059b-a36-p2-二-84` | 石油天然气管道保护法 / 36 | rejected | high | normalized 第36条；inventory span 71-84，原quote逐字一致、region=main、table={}。 |
| 90 | `external-audit-2c909fdd678bf17901678bf70e16059b-a36-p3-三-85` | 石油天然气管道保护法 / 36 | rejected | high | normalized 第36条；inventory span 85-103，原quote逐字一致、region=main、table={}。 |
| 91 | `external-audit-2c909fdd678bf17901678bf70e16059b-a36-p4-四-86` | 石油天然气管道保护法 / 36 | rejected | high | normalized 第36条；inventory span 104-124，原quote逐字一致、region=main、table={}。 |
| 92 | `external-audit-2c909fdd678bf17901678bf70e16059b-a37-p0-root-87` | 石油天然气管道保护法 / 37 | corrected | high | duty / 施工单位 / 在开工七日前书面通知管道企业 / execution |
| 93 | `external-audit-2c909fdd678bf17901678bf70e16059b-a37-p0-root-88` | 石油天然气管道保护法 / 37 | corrected | high | duty / 管道企业 / 指派专门人员到现场进行管道保护安全指导 / execution |
| 94 | `external-audit-2c909fdd678bf17901678bf70e16059b-a38-p0-root-89` | 石油天然气管道保护法 / 38 | corrected | high | permission / 管道企业 / 先行使用他人土地或者设施 / execution |
| 95 | `external-audit-2c909fdd678bf17901678bf70e16059b-a38-p0-root-90` | 石油天然气管道保护法 / 38 | corrected | high | duty / 管道企业 / 及时告知土地或者设施的所有权人或者使用权人 / execution |
| 96 | `external-audit-2c909fdd678bf17901678bf70e16059b-a38-p0-root-91` | 石油天然气管道保护法 / 38 | rejected | high | normalized 第38条；inventory span 0-65，原quote逐字一致、region=main、table={}。 |
| 97 | `external-audit-2c909fdd678bf17901678bf70e16059b-a38-p0-root-92` | 石油天然气管道保护法 / 38 | rejected | high | normalized 第38条；inventory span 65-102，原quote逐字一致、region=main、table={}。 |
| 98 | `external-audit-2c909fdd678bf17901678bf70e16059b-a38-p0-root-93` | 石油天然气管道保护法 / 38 | corrected | high | duty / 管道企业 / 依法给予赔偿 / execution |
| 99 | `external-audit-2c909fdd678bf17901678bf70e16059b-a39-p0-root-94` | 石油天然气管道保护法 / 39 | confirmed_correct | high | 字段语义、引文与适用范围核验通过；应急预案制定备案义务、主体与阶段正确。 |
| 100 | `external-audit-2c909fdd678bf17901678bf70e16059b-a39-p0-root-95` | 石油天然气管道保护法 / 39 | corrected | high | duty / 管道企业 / 配备抢险救援人员和设备，并定期进行管道事故应急救援演练 / execution |

## 五、官方文本

- [海岛保护法](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf707d50569)
- [石油天然气管道保护法](https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf70e16059b)
