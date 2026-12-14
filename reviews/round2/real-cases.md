# 第二轮真实法律案例真阳性回归评审

## 1. 结论与范围

- 正式纳入 **66 个**真实案例，达到“至少60个”的要求；全部为最高人民法院官方指导性案例页面，未使用二手转载。
- 覆盖任务要求的 **7 类**检测器：义务与禁止冲突、法定例外与优先适用、外部法依赖、定义或构成要件解释、程序／举证／救济、责任触发条件、版本与时间适用。
- 每个案例均有非空 `applicable_norm_ids`，且每个ID都存在于当前 `data/semantic/inventory_v2.json`。
- 裁判日期范围：**2004-07-13 至 2022-01-26**。
- 仓库内只写入 [real_cases.jsonl](../../data/semantic/regression/real_cases.jsonl) 与本报告；未修改源码、规范inventory或黄金集。

## 2. 官方来源与核验证据

### 2.1 来源统计

| 来源类型 | 数量 | 说明 |
|---|---:|---|
| 最高人民法院指导性案例（中国法院网官方页面） | 66 | 逐案读取“裁判要点／相关法条／基本案情／裁判结果／裁判理由”，并实时回访官方URL |
| 最高人民法院公报案例 | 0 | 本轮未纳入 |
| 最高人民检察院指导性案例／典型案例 | 0 | 本轮未纳入；不以二手转载凑数 |
| 国家法律法规数据库／中国人大网／国务院官方规范 | 0（案例来源） | 未作为案例来源；规范ID取自仓库inventory，未修改规范数据 |

### 2.2 实时核验方法

本轮于 **2026-12-14T15:18:47+08:00** 对 66 个 `https://www.court.gov.cn/` 官方URL逐一发起HTTP回访，并对页面正文做规范化匹配：

1. “指导案例N号”标题；
2. 法院／机构名称；
3. 最终审级案号（全角／半角括号与空白规范化后匹配）；
4. 裁判日期；
5. `facts`、`source_quote`、`expected_result` 各自官方正文前缀。

核验结果：**66/66 HTTP 200，标题、法院、案号、日期、案情、裁判要点和裁判结果全部匹配；0失败**。JSONL SHA-256：`b08e51f24b029c6e032bfa841004c1684475742edd3c426c8b8e75c68015e029`。

### 2.3 法院／机构分布

| 法院／机构 | 案例数 |
|---|---:|
| 最高人民法院 | 22 |
| 江苏省高级人民法院 | 4 |
| 浙江省高级人民法院 | 3 |
| 上海市第一中级人民法院 | 3 |
| 北京市第一中级人民法院 | 2 |
| 江苏省南京市中级人民法院 | 2 |
| 江西省高级人民法院 | 2 |
| 上海市第二中级人民法院 | 2 |
| 山东省高级人民法院 | 1 |
| 江苏省苏州市金阊区人民法院 | 1 |
| 黑龙江省高级人民法院 | 1 |
| 浙江省绍兴市越城区人民法院 | 1 |
| 河南省平顶山市新华区人民法院 | 1 |
| 浙江省杭州市滨江区人民法院 | 1 |
| 北京市东城区人民法院 | 1 |
| 四川省双流县人民法院 | 1 |
| 上海市浦东新区人民法院 | 1 |
| 上海市高级人民法院 | 1 |
| 四川省武侯区人民法院 | 1 |
| 江苏省扬州市中级人民法院 | 1 |
| 浙江省平阳县人民法院 | 1 |
| 江苏省宿迁市中级人民法院 | 1 |
| 山东省聊城市中级人民法院 | 1 |
| 陕西省高级人民法院 | 1 |
| 天津市第一中级人民法院 | 1 |
| 广东省高级人民法院 | 1 |
| 北京市第二中级人民法院 | 1 |
| 湖南省保靖县人民法院 | 1 |
| 海南省高级人民法院 | 1 |
| 北京市高级人民法院 | 1 |
| 江苏省连云港市中级人民法院 | 1 |
| 江苏省苏州市中级人民法院 | 1 |
| 江苏省南通市通州区人民法院 | 1 |
| 河南省焦作市中级人民法院 | 1 |

## 3. 覆盖矩阵

| 检测器类别 | `detector_family` | 案例数 | 案例 |
|---|---|---:|---|
| 义务与禁止冲突 | `duty_prohibition_conflict` | 4 | [spc-guiding-005](<https://www.court.gov.cn/shenpan/xiangqing/4218.html>)、[spc-guiding-096](<https://www.court.gov.cn/shenpan/xiangqing/104292.html>)、[spc-guiding-181](<https://www.court.gov.cn/shenpan/xiangqing/364651.html>)、[spc-guiding-184](<https://www.court.gov.cn/shenpan/xiangqing/364681.html>) |
| 法定例外与优先适用 | `statutory_exception_priority` | 7 | [spc-guiding-014](<https://www.court.gov.cn/shenpan/xiangqing/13320.html>)、[spc-guiding-018](<https://www.court.gov.cn/shenpan/xiangqing/6002.html>)、[spc-guiding-170](<https://www.court.gov.cn/shenpan/xiangqing/331211.html>)、[spc-guiding-171](<https://www.court.gov.cn/shenpan/xiangqing/331221.html>)、[spc-guiding-180](<https://www.court.gov.cn/shenpan/xiangqing/364641.html>)、[spc-guiding-182](<https://www.court.gov.cn/shenpan/xiangqing/364661.html>)、[spc-guiding-183](<https://www.court.gov.cn/shenpan/xiangqing/364671.html>) |
| 外部法依赖 | `external_law_dependency` | 3 | [spc-guiding-074](<https://www.court.gov.cn/shenpan/xiangqing/34312.html>)、[spc-guiding-114](<https://www.court.gov.cn/shenpan/xiangqing/216761.html>)、[spc-guiding-172](<https://www.court.gov.cn/shenpan/xiangqing/334681.html>) |
| 定义或构成要件解释 | `definition_element_interpretation` | 17 | [spc-guiding-003](<https://www.court.gov.cn/shenpan/xiangqing/4216.html>)、[spc-guiding-011](<https://www.court.gov.cn/shenpan/xiangqing/13308.html>)、[spc-guiding-013](<https://www.court.gov.cn/shenpan/xiangqing/13319.html>)、[spc-guiding-027](<https://www.court.gov.cn/shenpan/xiangqing/13333.html>)、[spc-guiding-032](<https://www.court.gov.cn/shenpan/xiangqing/13228.html>)、[spc-guiding-048](<https://www.court.gov.cn/shenpan/xiangqing/14246.html>)、[spc-guiding-052](<https://www.court.gov.cn/shenpan/xiangqing/14250.html>)、[spc-guiding-070](<https://www.court.gov.cn/shenpan/xiangqing/34272.html>)、[spc-guiding-093](<https://www.court.gov.cn/shenpan/xiangqing/104262.html>)、[spc-guiding-144](<https://www.court.gov.cn/shenpan/xiangqing/283881.html>)、[spc-guiding-145](<https://www.court.gov.cn/shenpan/xiangqing/283891.html>)、[spc-guiding-146](<https://www.court.gov.cn/shenpan/xiangqing/283901.html>)、[spc-guiding-147](<https://www.court.gov.cn/shenpan/xiangqing/283911.html>)、[spc-guiding-179](<https://www.court.gov.cn/shenpan/xiangqing/364631.html>)、[spc-guiding-186](<https://www.court.gov.cn/shenpan/xiangqing/382211.html>)、[spc-guiding-187](<https://www.court.gov.cn/shenpan/xiangqing/382221.html>)、[spc-guiding-190](<https://www.court.gov.cn/shenpan/xiangqing/382491.html>) |
| 程序、举证和救济 | `procedure_burden_remedy` | 25 | [spc-guiding-025](<https://www.court.gov.cn/shenpan/xiangqing/13329.html>)、[spc-guiding-049](<https://www.court.gov.cn/shenpan/xiangqing/14247.html>)、[spc-guiding-063](<https://www.court.gov.cn/shenpan/xiangqing/27561.html>)、[spc-guiding-087](<https://www.court.gov.cn/shenpan/xiangqing/37702.html>)、[spc-guiding-115](<https://www.court.gov.cn/shenpan/xiangqing/216771.html>)、[spc-guiding-117](<https://www.court.gov.cn/shenpan/xiangqing/216791.html>)、[spc-guiding-118](<https://www.court.gov.cn/shenpan/xiangqing/216801.html>)、[spc-guiding-119](<https://www.court.gov.cn/shenpan/xiangqing/216811.html>)、[spc-guiding-120](<https://www.court.gov.cn/shenpan/xiangqing/216821.html>)、[spc-guiding-121](<https://www.court.gov.cn/shenpan/xiangqing/216831.html>)、[spc-guiding-122](<https://www.court.gov.cn/shenpan/xiangqing/216841.html>)、[spc-guiding-123](<https://www.court.gov.cn/shenpan/xiangqing/216851.html>)、[spc-guiding-125](<https://www.court.gov.cn/shenpan/xiangqing/216871.html>)、[spc-guiding-126](<https://www.court.gov.cn/shenpan/xiangqing/216881.html>)、[spc-guiding-148](<https://www.court.gov.cn/shenpan/xiangqing/288591.html>)、[spc-guiding-149](<https://www.court.gov.cn/shenpan/xiangqing/288601.html>)、[spc-guiding-150](<https://www.court.gov.cn/shenpan/xiangqing/288611.html>)、[spc-guiding-151](<https://www.court.gov.cn/shenpan/xiangqing/288621.html>)、[spc-guiding-152](<https://www.court.gov.cn/shenpan/xiangqing/288631.html>)、[spc-guiding-153](<https://www.court.gov.cn/shenpan/xiangqing/288641.html>)、[spc-guiding-154](<https://www.court.gov.cn/shenpan/xiangqing/288651.html>)、[spc-guiding-155](<https://www.court.gov.cn/shenpan/xiangqing/288661.html>)、[spc-guiding-167](<https://www.court.gov.cn/shenpan/xiangqing/331181.html>)、[spc-guiding-169](<https://www.court.gov.cn/shenpan/xiangqing/331201.html>)、[spc-guiding-188](<https://www.court.gov.cn/shenpan/xiangqing/382231.html>) |
| 责任触发条件 | `liability_trigger` | 6 | [spc-guiding-062](<https://www.court.gov.cn/shenpan/xiangqing/27551.html>)、[spc-guiding-071](<https://www.court.gov.cn/shenpan/xiangqing/34282.html>)、[spc-guiding-166](<https://www.court.gov.cn/shenpan/xiangqing/331171.html>)、[spc-guiding-168](<https://www.court.gov.cn/shenpan/xiangqing/331191.html>)、[spc-guiding-175](<https://www.court.gov.cn/shenpan/xiangqing/334711.html>)、[spc-guiding-189](<https://www.court.gov.cn/shenpan/xiangqing/382481.html>) |
| 版本与时间适用 | `version_time_application` | 4 | [spc-guiding-004](<https://www.court.gov.cn/shenpan/xiangqing/4217.html>)、[spc-guiding-012](<https://www.court.gov.cn/shenpan/xiangqing/13317.html>)、[spc-guiding-028](<https://www.court.gov.cn/shenpan/xiangqing/13344.html>)、[spc-guiding-177](<https://www.court.gov.cn/shenpan/xiangqing/334731.html>) |

## 4. 规范文档覆盖

下表按“至少引用一个该文档规范ID的案例数”统计，同一案例可计入多个文档。

| inventory文档 | 覆盖案例数 |
|---|---:|
| `civil-procedure-law-2017` | 18 |
| `criminal-law-2009` | 12 |
| `criminal-law-2020` | 10 |
| `civil-code-2020` | 9 |
| `labor-contract-law-2012` | 8 |
| `external-audit-2c909fdd678bf17901678bf7c4060811` | 3 |
| `external-audit-ff8080816f3cbb3c016f404be4af02ad` | 2 |
| `administrative-licensing-law-2003` | 1 |
| `criminal-procedure-law-2012` | 1 |
| `company-law-2013` | 1 |
| `external-audit-ff8080816f3e9784016f424ff3ad04e9` | 1 |
| `external-audit-ff80808171e9e18101727e5543627f52` | 1 |
| `external-audit-ff80818185567186018562ddd6a70690` | 1 |

## 5. 置信度与版本映射说明

| 置信度 | 数量 | 含义 |
|---|---:|---|
| `high` | 32 | 官方引述条文与inventory对应版本一致，或仅为同版本段落级精确映射 |
| `medium` | 34 | 官方法条注明确现行对应条文、inventory缺历史版本而使用同义现行条文，或经人工段落级映射／元数据纠错；逐案理由见下表 |

### 5.1 中等置信度案例及理由

| [spc-guiding-004](<https://www.court.gov.cn/shenpan/xiangqing/4217.html>) | 2011-05-03 | 中华人民共和国刑法 | 裁判适用2011年《刑法修正案（八）》第五十条第二款；inventory的2009文本缺该款，映射到2020文本同义第五十条第二款。 |
| [spc-guiding-005](<https://www.court.gov.cn/shenpan/xiangqing/4218.html>) | 2011-04-29 | 中华人民共和国行政许可法 | 按官方引述映射到《行政许可法》第十五条第一款、第十六条第二款和第三款。 |
| [spc-guiding-011](<https://www.court.gov.cn/shenpan/xiangqing/13308.html>) | 2009-03-16 | 中华人民共和国刑法 | 按官方引述仅映射到《刑法》第三百八十二条第一款。 |
| [spc-guiding-012](<https://www.court.gov.cn/shenpan/xiangqing/13317.html>) | 2011-05-03 | 中华人民共和国刑法 | 裁判适用2011年《刑法修正案（八）》第五十条第二款；inventory的2009文本缺该款，映射到2020文本同义第五十条第二款。 |
| [spc-guiding-013](<https://www.court.gov.cn/shenpan/xiangqing/13319.html>) | 2012-03-31 | 中华人民共和国刑法 | 裁判时的第一百二十五条第二款对应2020文本同条第一款（毒害性等危险物质），未误映射到2009文本的单位犯罪款。 |
| [spc-guiding-014](<https://www.court.gov.cn/shenpan/xiangqing/13320.html>) | 2011-05-10 | 中华人民共和国刑法 | 裁判时的第七十二条第二款（禁止令）对应2020文本第七十二条第五款。 |
| [spc-guiding-018](<https://www.court.gov.cn/shenpan/xiangqing/6002.html>) | 2011-12-06 | 中华人民共和国劳动合同法 | 官方引述《劳动合同法》第三十九条、第四十条；inventory为2012年修正文本，映射到同号条文。 |
| [spc-guiding-025](<https://www.court.gov.cn/shenpan/xiangqing/13329.html>) | 2012-12-17 | 中华人民共和国保险法 | 《保险法》第六十条第一款映射到inventory现行文本；2012年《民事诉讼法》第二十八条因历史版本缺失未映射。 |
| [spc-guiding-028](<https://www.court.gov.cn/shenpan/xiangqing/13344.html>) | 2011-12-29 | 中华人民共和国刑法 | 《刑法》第二百七十六条之一第一款在2009文本缺失，映射到2020文本同条第一款。 |
| [spc-guiding-032](<https://www.court.gov.cn/shenpan/xiangqing/13228.html>) | 2013-01-21 | 中华人民共和国刑法 | 《刑法》第一百三十三条之一在2009文本缺失，映射到2020文本同条及追逐竞驶项。 |
| [spc-guiding-048](<https://www.court.gov.cn/shenpan/xiangqing/14246.html>) | 2006-12-13 | 计算机软件保护条例 | 按官方引述映射到《计算机软件保护条例》第二条、第三条第一款第一项、第二十四条第一款第三项；inventory为现行条例文本。 |
| [spc-guiding-049](<https://www.court.gov.cn/shenpan/xiangqing/14247.html>) | 2007-12-17 | 计算机软件保护条例 | 按官方引述映射到《计算机软件保护条例》第三条第一款第一项；inventory为现行条例文本。 |
| [spc-guiding-052](<https://www.court.gov.cn/shenpan/xiangqing/14250.html>) | 2004-07-13 | 中华人民共和国保险法 | 《保险法》第三十条在inventory现行文本中保持格式条款解释规则，按同条映射。 |
| [spc-guiding-063](<https://www.court.gov.cn/shenpan/xiangqing/27561.html>) | 2013-01-24 | 中华人民共和国刑事诉讼法、中华人民共和国刑法 | 按官方引述映射到《刑法》第十八条第一款及《刑事诉讼法》第二百八十四条。 |
| [spc-guiding-074](<https://www.court.gov.cn/shenpan/xiangqing/34312.html>) | 2014-05-30 | 中华人民共和国保险法 | 《保险法》第六十条第一款映射到inventory现行文本。 |
| [spc-guiding-096](<https://www.court.gov.cn/shenpan/xiangqing/104292.html>) | 2015-03-25 | 中华人民共和国公司法 | 按官方引述映射到《公司法》第十一条、第二十五条第二款、第三十五条、第七十四条。 |
| [spc-guiding-114](<https://www.court.gov.cn/shenpan/xiangqing/216761.html>) | 2018-04-26 | 中华人民共和国商标法实施条例 | 按官方引述映射到《商标法实施条例》第十三条、第五十二条；inventory为现行条例文本。 |
| [spc-guiding-122](<https://www.court.gov.cn/shenpan/xiangqing/216841.html>) | 2019-03-19 | 中华人民共和国民事诉讼法 | 最终监督裁定为最高人民法院（2018）最高法执监848、847、845号；已纠正早期草稿误取的河南执行裁定。 |
| [spc-guiding-145](<https://www.court.gov.cn/shenpan/xiangqing/283891.html>) | 2019-09-16 | 中华人民共和国刑法 | 裁判时的《刑法》第二百八十五条第一款、第二款对应2020文本同条第一款、第二款。 |
| [spc-guiding-146](<https://www.court.gov.cn/shenpan/xiangqing/283901.html>) | 2019-09-26 | 中华人民共和国刑法 | 裁判时的开设赌场罪对应2020文本《刑法》第三百零三条第一款。 |
| [spc-guiding-147](<https://www.court.gov.cn/shenpan/xiangqing/283911.html>) | 2020-05-18 | 中华人民共和国刑法 | 按官方引述仅映射到《刑法》第三百二十四条第二款（故意损毁名胜古迹）。 |
| [spc-guiding-166](<https://www.court.gov.cn/shenpan/xiangqing/331171.html>) | 2017-10-31 | 中华人民共和国民法典 | 官方法条注明确《合同法》第六条、第一百一十四条现行对应《民法典》第七条、第五百八十五条。 |
| [spc-guiding-167](<https://www.court.gov.cn/shenpan/xiangqing/331181.html>) | 2019-06-20 | 中华人民共和国民法典 | 官方法条注明确合同法解释（一）第二十条现行对应《民法典》第五百三十七条。 |
| [spc-guiding-168](<https://www.court.gov.cn/shenpan/xiangqing/331191.html>) | 2019-12-09 | 中华人民共和国民法典 | 官方法条注明确旧《物权法》第十五条及《合同法》相关条文现行对应《民法典》第二百一十五条、第五百七十七条、第五百八十四条、第五百九十一条第一款。 |
| [spc-guiding-169](<https://www.court.gov.cn/shenpan/xiangqing/331201.html>) | 2017-10-31 | 中华人民共和国民法典 | 官方法条注明确《合同法》第一百零七条现行对应《民法典》第五百七十七条。 |
| [spc-guiding-170](<https://www.court.gov.cn/shenpan/xiangqing/331211.html>) | 2019-12-19 | 中华人民共和国民法典 | 官方法条注明确旧《民法总则》第一百五十三条及《合同法》相关条文现行对应《民法典》第一百五十三条、第一百五十七条。 |
| [spc-guiding-171](<https://www.court.gov.cn/shenpan/xiangqing/331221.html>) | 2019-06-21 | 中华人民共和国民法典 | 官方法条注明确《合同法》第二百八十六条现行对应《民法典》第八百零七条。 |
| [spc-guiding-172](<https://www.court.gov.cn/shenpan/xiangqing/334681.html>) | 2018-08-03 | 中华人民共和国森林法、中华人民共和国民法典 | 官方法条注明确《民法典》第一百七十九条对应旧《侵权责任法》第十五条；森林法按官方列明的现行第五十六、五十七、七十六条映射，未把旧法同号条误当现行条。 |
| [spc-guiding-175](<https://www.court.gov.cn/shenpan/xiangqing/334711.html>) | 2019-12-31 | 中华人民共和国民法典 | 官方法条注明确《民法典》第一千一百六十八条对应旧《侵权责任法》第八条。 |
| [spc-guiding-177](<https://www.court.gov.cn/shenpan/xiangqing/334731.html>) | 2019-04-10 | 中华人民共和国野生动物保护法 | 官方法条注明确2018年《野生动物保护法》第三十三条对应2009年文本第二十三条；inventory现行文本以第三十七条第一、二款对应CITES名录和进出口许可规则。 |
| [spc-guiding-184](<https://www.court.gov.cn/shenpan/xiangqing/364681.html>) | 2018-08-22 | 中华人民共和国劳动合同法 | 按官方引述映射到《劳动合同法》第二十三条第二款、第二十四条、第二十六条第一款。 |
| [spc-guiding-186](<https://www.court.gov.cn/shenpan/xiangqing/382211.html>) | 2019-01-07 | 中华人民共和国刑法 | 裁判时的《刑法》第二百九十四条已含黑社会性质组织四项特征；inventory的2009文本缺该修正，映射到2020文本同条。 |
| [spc-guiding-188](<https://www.court.gov.cn/shenpan/xiangqing/382231.html>) | 2019-04-19 | 中华人民共和国刑法 | 裁判时的《刑法》第二百九十四条已含黑社会性质组织四项特征；inventory的2009文本缺该修正，映射到2020文本同条。 |
| [spc-guiding-189](<https://www.court.gov.cn/shenpan/xiangqing/382481.html>) | 2020-11-12 | 中华人民共和国民法典 | 官方法条注明确《合同法》第一百一十四条对应《民法典》第五百八十五条。 |

## 6. 无法映射而未纳入的案例

以下案例均有官方来源和完整官方文本，但为避免把历史法条错配到inventory的现行／其他版本，未写入真阳性JSONL。

| 案例 | 官方标题 | 裁判日期 | 官方相关法条 | 未纳入原因 |
|---|---|---|---|---|
| [spc-guiding-001](<https://www.court.gov.cn/shenpan/xiangqing/4214.html>) | 指导案例1号：上海中原物业顾问有限公司诉陶德华居间合同纠纷案 | 2009-09-04 | 《中华人民共和国合同法》第四百二十四条 | 不纳入：官方引述《合同法》第四百二十四条，inventory无《合同法》历史文本；官方页面未给出《民法典》现行对应条注，未擅自替换。 |
| [spc-guiding-002](<https://www.court.gov.cn/shenpan/xiangqing/4215.html>) | 指导案例2号：吴梅诉四川省眉山西城纸业有限公司买卖合同纠纷案 | 2010-07-07 | 《中华人民共和国民事诉讼法》第二百零七条第二款 | 不纳入：官方引述2010年《民事诉讼法》第二百零七条第二款，inventory无该历史版本；2017年文本条号已变，未按同号错配。 |
| [spc-guiding-006](<https://www.court.gov.cn/shenpan/xiangqing/4219.html>) | 指导案例6号：黄泽富、何伯琼、何熠诉四川省成都市金堂工商行政管理局行政处罚案 | 2006-09-28 | 《中华人民共和国行政处罚法》第四十二条 | 不纳入：裁判发生于2006年，官方引述1996年《行政处罚法》第四十二条；inventory仅有2021年文本，不能以现行条号替代历史法。 |
| [spc-guiding-008](<https://www.court.gov.cn/shenpan/xiangqing/4221.html>) | 指导案例8号：林方清诉常熟市凯莱实业有限公司、戴小明公司解散纠纷案 | 2010-10-19 | 《中华人民共和国公司法》第一百八十三条 | 不纳入：官方引述2005年《公司法》第一百八十三条，inventory无该历史版本；未把2013年同号条文当作裁判时法。 |
| [spc-guiding-137](<https://www.court.gov.cn/shenpan/xiangqing/216991.html>) | 指导案例137号：云南省剑川县人民检察院诉剑川县森林公安局怠于履行法定职责环境行政公益诉讼案 | 2017-06-19 | 1.《中华人民共和国森林法》第13条、第20条 2.《中华人民共和国森林法实施条例》第43条 3.《中华人民共和国行政诉讼法》第70条、第74条 | 不纳入：官方引述的旧《森林法》第十三条、第二十条和《森林法实施条例》第四十三条在inventory中无同版本文本，现行条文仅可作功能近似。 |
| [spc-guiding-178](<https://www.court.gov.cn/shenpan/xiangqing/334741.html>) | 指导案例178号： 北海市乃志海洋科技有限公司诉北海市海洋与渔业局行政处罚案 | 2019-06-26 | 《中华人民共和国行政处罚法》（2021年1月22日修订）第32条（本案适用的是2017年9月1日修订的《中华人民共和国行政处罚法》第27条） 《中华人民共和国海域使用管理法》第42条 | 不纳入：裁判适用2017年《行政处罚法》第二十七条和《海域使用管理法》第四十二条，inventory仅有2021年《行政处罚法》且缺海域法。 |

## 7. 逐案元数据与映射审计

| 案例ID／官方链接 | 案名 | 法院／机构 | 案号 | 裁判日期 | 检测器类别 | 规范ID数 | 规范文档 | 置信度 |
|---|---|---|---|---|---|---:|---|---|
| [spc-guiding-003](<https://www.court.gov.cn/shenpan/xiangqing/4216.html>) | 潘玉梅、陈宁受贿案 | 江苏省高级人民法院 | （2009）苏刑二终字第0028号 | 2009-11-30 | 定义或构成要件解释 | 1 | 中华人民共和国刑法 | high |
| [spc-guiding-004](<https://www.court.gov.cn/shenpan/xiangqing/4217.html>) | 王志才故意杀人案 | 山东省高级人民法院 | （2010）鲁刑四终字第2－1号 | 2011-05-03 | 版本与时间适用 | 1 | 中华人民共和国刑法 | medium |
| [spc-guiding-005](<https://www.court.gov.cn/shenpan/xiangqing/4218.html>) | 鲁潍（福建）盐业进出口有限公司苏州分公司诉江苏省苏州市盐务管理局盐业行政处罚案 | 江苏省苏州市金阊区人民法院 | （2009）金行初字第0027号 | 2011-04-29 | 义务与禁止冲突 | 8 | 中华人民共和国行政许可法 | medium |
| [spc-guiding-011](<https://www.court.gov.cn/shenpan/xiangqing/13308.html>) | 杨延虎等贪污案 | 浙江省高级人民法院 | （2009）浙刑二终字第34号 | 2009-03-16 | 定义或构成要件解释 | 1 | 中华人民共和国刑法 | medium |
| [spc-guiding-012](<https://www.court.gov.cn/shenpan/xiangqing/13317.html>) | 李飞故意杀人案 | 黑龙江省高级人民法院 | （2011）黑刑三终字第63号 | 2011-05-03 | 版本与时间适用 | 1 | 中华人民共和国刑法 | medium |
| [spc-guiding-013](<https://www.court.gov.cn/shenpan/xiangqing/13319.html>) | 王召成等非法买卖、储存危险物质案 | 浙江省绍兴市越城区人民法院 | （2011）绍越刑初字第205号 | 2012-03-31 | 定义或构成要件解释 | 1 | 中华人民共和国刑法 | medium |
| [spc-guiding-014](<https://www.court.gov.cn/shenpan/xiangqing/13320.html>) | 董某某、宋某某抢劫案 | 河南省平顶山市新华区人民法院 | （2011）新刑未初字第29号 | 2011-05-10 | 法定例外与优先适用 | 2 | 中华人民共和国刑法 | medium |
| [spc-guiding-018](<https://www.court.gov.cn/shenpan/xiangqing/6002.html>) | 中兴通讯（杭州）有限责任公司诉王鹏劳动合同纠纷案 | 浙江省杭州市滨江区人民法院 | （2011）杭滨民初字第885号 | 2011-12-06 | 法定例外与优先适用 | 3 | 中华人民共和国劳动合同法 | medium |
| [spc-guiding-025](<https://www.court.gov.cn/shenpan/xiangqing/13329.html>) | 华泰财产保险有限公司北京分公司诉李志贵、天安财产保险股份有限公司河北省分公司张家口支公司保险人代位求偿权纠纷案 | 北京市东城区人民法院 | （2012）东民初字第13663号 | 2012-12-17 | 程序、举证和救济 | 1 | 中华人民共和国保险法 | medium |
| [spc-guiding-027](<https://www.court.gov.cn/shenpan/xiangqing/13333.html>) | 臧进泉等盗窃、诈骗案 | 浙江省高级人民法院 | （2011）浙刑三终字第132号 | 2011-08-09 | 定义或构成要件解释 | 10 | 中华人民共和国刑法 | high |
| [spc-guiding-028](<https://www.court.gov.cn/shenpan/xiangqing/13344.html>) | 胡克金拒不支付劳动报酬案 | 四川省双流县人民法院 | （2011）双流刑初字第544号 | 2011-12-29 | 版本与时间适用 | 2 | 中华人民共和国刑法 | medium |
| [spc-guiding-032](<https://www.court.gov.cn/shenpan/xiangqing/13228.html>) | 张某某、金某危险驾驶案 | 上海市浦东新区人民法院 | （2012）浦刑初字第4245号 | 2013-01-21 | 定义或构成要件解释 | 2 | 中华人民共和国刑法 | medium |
| [spc-guiding-048](<https://www.court.gov.cn/shenpan/xiangqing/14246.html>) | 北京精雕科技有限公司诉上海奈凯电子科技 有限公司侵害计算机软件著作权纠纷案 | 上海市高级人民法院 | （2006）沪高民三(知)终字第110号 | 2006-12-13 | 定义或构成要件解释 | 4 | 计算机软件保护条例 | medium |
| [spc-guiding-049](<https://www.court.gov.cn/shenpan/xiangqing/14247.html>) | 石鸿林诉泰州华仁电子资讯 有限公司侵害计算机软件著作权纠纷案 | 江苏省高级人民法院 | （2007）苏民三终字第0018号 | 2007-12-17 | 程序、举证和救济 | 3 | 计算机软件保护条例 | medium |
| [spc-guiding-052](<https://www.court.gov.cn/shenpan/xiangqing/14250.html>) | 海南丰海粮油工业有限公司诉中国人民 财产保险股份有限公司海南省分公司 海上货物运输保险合同纠纷案 | 最高人民法院 | （2003）民四提字第5号 | 2004-07-13 | 定义或构成要件解释 | 2 | 中华人民共和国保险法 | medium |
| [spc-guiding-062](<https://www.court.gov.cn/shenpan/xiangqing/27551.html>) | 王新明合同诈骗案 | 北京市第一中级人民法院 | （2013）一中刑终字第4134号 | 2013-12-02 | 责任触发条件 | 2 | 中华人民共和国刑法 | high |
| [spc-guiding-063](<https://www.court.gov.cn/shenpan/xiangqing/27561.html>) | 徐加富强制医疗案 | 四川省武侯区人民法院 | （2013）武侯刑强初字第1号 | 2013-01-24 | 程序、举证和救济 | 3 | 中华人民共和国刑事诉讼法、中华人民共和国刑法 | medium |
| [spc-guiding-070](<https://www.court.gov.cn/shenpan/xiangqing/34272.html>) | 北京阳光一佰生物技术开发有限公司、习文有等生产、销售有毒、有害食品案 | 江苏省扬州市中级人民法院 | (2014)扬刑二终字第0032号 | 2014-06-13 | 定义或构成要件解释 | 3 | 中华人民共和国刑法 | high |
| [spc-guiding-071](<https://www.court.gov.cn/shenpan/xiangqing/34282.html>) | 毛建文拒不执行判决、裁定案 | 浙江省平阳县人民法院 | （2014）温平刑初字第314号 | 2014-06-17 | 责任触发条件 | 1 | 中华人民共和国刑法 | high |
| [spc-guiding-074](<https://www.court.gov.cn/shenpan/xiangqing/34312.html>) | 中国平安财产保险股份有限公司江苏分公司诉江苏镇江安装集团有限公司保险人代位求偿权纠纷案 | 江苏省高级人民法院 | （2012）苏商再提字第0035号 | 2014-05-30 | 外部法依赖 | 1 | 中华人民共和国保险法 | medium |
| [spc-guiding-087](<https://www.court.gov.cn/shenpan/xiangqing/37702.html>) | 郭明升、郭明锋、孙淑标假冒注册商标案 | 江苏省宿迁市中级人民法院 | （2015）宿中知刑初字第0004号 | 2015-09-08 | 程序、举证和救济 | 2 | 中华人民共和国刑法 | high |
| [spc-guiding-093](<https://www.court.gov.cn/shenpan/xiangqing/104262.html>) | 于欢故意伤害案 | 山东省聊城市中级人民法院 | （2017）鲁刑终151号 | 2017-06-23 | 定义或构成要件解释 | 4 | 中华人民共和国刑法 | high |
| [spc-guiding-096](<https://www.court.gov.cn/shenpan/xiangqing/104292.html>) | 宋文军诉西安市大华餐饮有限公司股东资格确认纠纷案 | 陕西省高级人民法院 | （2014）陕民二申字第00215号 | 2015-03-25 | 义务与禁止冲突 | 9 | 中华人民共和国公司法 | medium |
| [spc-guiding-114](<https://www.court.gov.cn/shenpan/xiangqing/216761.html>) | 克里斯蒂昂迪奥尔香料公司诉国家工商行政管理总局商标评审委员会商标申请驳回复审行政纠纷案 | 最高人民法院 | （2018）最高法行再26号 | 2018-04-26 | 外部法依赖 | 18 | 中华人民共和国商标法实施条例 | medium |
| [spc-guiding-115](<https://www.court.gov.cn/shenpan/xiangqing/216771.html>) | 瓦莱奥清洗系统公司诉厦门卢卡斯汽车配件有限公司等侵害发明专利权纠纷案 | 最高人民法院 | （2019）最高法知民终2号 | 2019-03-27 | 程序、举证和救济 | 1 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-117](<https://www.court.gov.cn/shenpan/xiangqing/216791.html>) | 中建三局第一建设工程有限责任公司与澳中财富（合肥）投资置业有限公司、安徽文峰置业有限公司执行复议案 | 最高人民法院 | （2017）最高法执复68号 | 2017-12-28 | 程序、举证和救济 | 4 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-118](<https://www.court.gov.cn/shenpan/xiangqing/216801.html>) | 东北电气发展股份有限公司与国家开发银行股份有限公司、沈阳高压开关有限责任公司等执行复议案 | 最高人民法院 | （2017）最高法执复27号 | 2017-08-31 | 程序、举证和救济 | 4 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-119](<https://www.court.gov.cn/shenpan/xiangqing/216811.html>) | 安徽省滁州市建筑安装工程有限公司与湖北追日电气股份有限公司执行复议案 | 最高人民法院 | （2018）最高法执复88号 | 2019-03-07 | 程序、举证和救济 | 4 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-120](<https://www.court.gov.cn/shenpan/xiangqing/216821.html>) | 青海金泰融资担保有限公司与上海金桥工程建设发展有限公司、青海三工置业有限公司执行复议案 | 最高人民法院 | （2017）最高法执复38号 | 2017-12-21 | 程序、举证和救济 | 4 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-121](<https://www.court.gov.cn/shenpan/xiangqing/216831.html>) | 株洲海川实业有限责任公司与中国银行股份有限公司长沙市蔡锷支行、湖南省德奕鸿金属材料有限公司财产保全执行复议案 | 最高人民法院 | （2017）最高法执复2号 | 2017-09-02 | 程序、举证和救济 | 4 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-122](<https://www.court.gov.cn/shenpan/xiangqing/216841.html>) | 河南神泉之源实业发展有限公司与赵五军、汝州博易观光医疗主题园区开发有限公司等执行监督案 | 最高人民法院 | （2018）最高法执监848、847、845号 | 2019-03-19 | 程序、举证和救济 | 5 | 中华人民共和国民事诉讼法 | medium |
| [spc-guiding-123](<https://www.court.gov.cn/shenpan/xiangqing/216851.html>) | 于红岩与锡林郭勒盟隆兴矿业有限责任公司执行监督案 | 最高人民法院 | (2017)最高法执监136号 | 2017-12-26 | 程序、举证和救济 | 5 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-125](<https://www.court.gov.cn/shenpan/xiangqing/216871.html>) | 陈载果与刘荣坤、广东省汕头渔业用品进出口公司等申请撤销拍卖执行监督案 | 最高人民法院 | （2017）最高法执监250号 | 2017-09-02 | 程序、举证和救济 | 5 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-126](<https://www.court.gov.cn/shenpan/xiangqing/216881.html>) | 江苏天宇建设集团有限公司与无锡时代盛业房地产开发有限公司执行监督案 | 最高人民法院 | （2018）最高法执监34号 | 2018-12-29 | 程序、举证和救济 | 5 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-144](<https://www.court.gov.cn/shenpan/xiangqing/283881.html>) | 张那木拉正当防卫案 | 天津市第一中级人民法院 | （2018）津01刑终326号 | 2018-12-14 | 定义或构成要件解释 | 4 | 中华人民共和国刑法 | high |
| [spc-guiding-145](<https://www.court.gov.cn/shenpan/xiangqing/283891.html>) | 张竣杰等非法控制计算机信息系统案 | 江苏省南京市中级人民法院 | （2019）苏01刑终768号 | 2019-09-16 | 定义或构成要件解释 | 3 | 中华人民共和国刑法 | medium |
| [spc-guiding-146](<https://www.court.gov.cn/shenpan/xiangqing/283901.html>) | 陈庆豪、陈淑娟、赵延海开设赌场案 | 江西省高级人民法院 | （2019）赣刑终93号 | 2019-09-26 | 定义或构成要件解释 | 2 | 中华人民共和国刑法 | medium |
| [spc-guiding-147](<https://www.court.gov.cn/shenpan/xiangqing/283911.html>) | 张永明、毛伟明、张鹭故意损毁名胜古迹案 | 江西省高级人民法院 | （2020）赣刑终44号 | 2020-05-18 | 定义或构成要件解释 | 1 | 中华人民共和国刑法 | medium |
| [spc-guiding-148](<https://www.court.gov.cn/shenpan/xiangqing/288591.html>) | 高光诉三亚天通国际酒店有限公司、海南博超房地产开发有限公司等第三人撤销之诉案 | 最高人民法院 | (2017)最高法民终63号 | 2017-06-22 | 程序、举证和救济 | 7 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-149](<https://www.court.gov.cn/shenpan/xiangqing/288601.html>) | 长沙广大建筑装饰有限公司诉中国工商银行股份有限公司广州粤秀支行、林传武、长沙广大 建筑装饰有限公司广州分公司等第三人撤销之诉案 | 广东省高级人民法院 | （2018）粤民终1151号 | 2018-06-22 | 程序、举证和救济 | 7 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-150](<https://www.court.gov.cn/shenpan/xiangqing/288611.html>) | 中国民生银行股份有限公司温州分行诉浙江山口建筑工程有限公司、青田依利高鞋业有限公司第三人撤销之诉案 | 浙江省高级人民法院 | （2018）浙民申3524号 | 2018-12-14 | 程序、举证和救济 | 7 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-151](<https://www.court.gov.cn/shenpan/xiangqing/288621.html>) | 台州德力奥汽车部件制造有限公司诉浙江建环机械有限公司管理人浙江安天律师事务所、中国光大银行股份有限公司台州温岭支行第三人撤销之诉案 | 最高人民法院 | （2020）最高法民申2033号 | 2020-05-27 | 程序、举证和救济 | 7 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-152](<https://www.court.gov.cn/shenpan/xiangqing/288631.html>) | 鞍山市中小企业信用担保中心诉汪薇、鲁金英第三人撤销之诉案 | 最高人民法院 | （2017）最高法民终626号 | 2018-05-30 | 程序、举证和救济 | 7 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-153](<https://www.court.gov.cn/shenpan/xiangqing/288641.html>) | 永安市燕诚房地产开发有限公司诉郑耀南、远东 （厦门）房地产发展有限公司等第三人撤销之诉案 | 最高人民法院 | （2017）最高法民终885号 | 2018-09-21 | 程序、举证和救济 | 7 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-154](<https://www.court.gov.cn/shenpan/xiangqing/288651.html>) | 王四光诉中天建设集团有限公司、白山和丰置业有限公司案外人执行异议之诉案 | 最高人民法院 | （2019）最高法民再39号 | 2019-03-28 | 程序、举证和救济 | 4 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-155](<https://www.court.gov.cn/shenpan/xiangqing/288661.html>) | 中国建设银行股份有限公司怀化市分行诉中国华融资产管理股份有限公司湖南省分公司等案外人执行异议之诉案 | 最高人民法院 | （2019）最高法民终603号 | 2019-09-23 | 程序、举证和救济 | 4 | 中华人民共和国民事诉讼法 | high |
| [spc-guiding-166](<https://www.court.gov.cn/shenpan/xiangqing/331171.html>) | 北京隆昌伟业贸易有限公司诉北京城建重工有限公司合同纠纷案 | 北京市第二中级人民法院 | （2017）京02民终8676号 | 2017-10-31 | 责任触发条件 | 7 | 中华人民共和国民法典 | medium |
| [spc-guiding-167](<https://www.court.gov.cn/shenpan/xiangqing/331181.html>) | 北京大唐燃料有限公司诉山东百富物流有限公司买卖合同纠纷案 | 最高人民法院 | （2019）最高法民终6号 | 2019-06-20 | 程序、举证和救济 | 2 | 中华人民共和国民法典 | medium |
| [spc-guiding-168](<https://www.court.gov.cn/shenpan/xiangqing/331191.html>) | 中信银行股份有限公司东莞分行诉陈志华等金融借款合同纠纷案 | 最高人民法院 | （2019）最高法民再155号 | 2019-12-09 | 责任触发条件 | 8 | 中华人民共和国民法典 | medium |
| [spc-guiding-169](<https://www.court.gov.cn/shenpan/xiangqing/331201.html>) | 徐欣诉招商银行股份有限公司上海延西支行银行卡纠纷案 | 上海市第一中级人民法院 | （2017）沪01民终9300号 | 2017-10-31 | 程序、举证和救济 | 1 | 中华人民共和国民法典 | medium |
| [spc-guiding-170](<https://www.court.gov.cn/shenpan/xiangqing/331211.html>) | 饶国礼诉某物资供应站等房屋租赁合同纠纷案 | 最高人民法院 | （2019）最高法民再97号 | 2019-12-19 | 法定例外与优先适用 | 8 | 中华人民共和国民法典 | medium |
| [spc-guiding-171](<https://www.court.gov.cn/shenpan/xiangqing/331221.html>) | 中天建设集团有限公司诉河南恒和置业有限公司建设工程施工合同纠纷案 | 最高人民法院 | （2019）最高法民终255号 | 2019-06-21 | 法定例外与优先适用 | 4 | 中华人民共和国民法典 | medium |
| [spc-guiding-172](<https://www.court.gov.cn/shenpan/xiangqing/334681.html>) | 秦家学滥伐林木刑事附带民事公益诉讼案 | 湖南省保靖县人民法院 | （2018）湘3125刑初5号 | 2018-08-03 | 外部法依赖 | 27 | 中华人民共和国森林法、中华人民共和国民法典 | medium |
| [spc-guiding-175](<https://www.court.gov.cn/shenpan/xiangqing/334711.html>) | 江苏省泰州市人民检察院诉王小朋等59人生态破坏民事公益诉讼案 | 江苏省高级人民法院 | （2019）苏民终1734号 | 2019-12-31 | 责任触发条件 | 1 | 中华人民共和国民法典 | medium |
| [spc-guiding-177](<https://www.court.gov.cn/shenpan/xiangqing/334731.html>) | 海南临高盈海船务有限公司诉三沙市渔政支队行政处罚案 | 海南省高级人民法院 | （2019）琼行终125号 | 2019-04-10 | 版本与时间适用 | 6 | 中华人民共和国野生动物保护法 | medium |
| [spc-guiding-179](<https://www.court.gov.cn/shenpan/xiangqing/364631.html>) | 聂美兰诉北京林氏兄弟文化有限公司确认劳动关系案 | 北京市高级人民法院 | （2019）京民申986号 | 2019-04-30 | 定义或构成要件解释 | 16 | 中华人民共和国劳动合同法 | high |
| [spc-guiding-180](<https://www.court.gov.cn/shenpan/xiangqing/364641.html>) | 孙贤锋诉淮安西区人力资源开发有限公司劳动合同纠纷案 | 江苏省连云港市中级人民法院 | （2019）苏07民终658号 | 2019-04-22 | 法定例外与优先适用 | 7 | 中华人民共和国劳动合同法 | high |
| [spc-guiding-181](<https://www.court.gov.cn/shenpan/xiangqing/364651.html>) | 郑某诉霍尼韦尔自动化控制（中国） 有限公司劳动合同纠纷案 | 上海市第一中级人民法院 | （2021）沪01民终2032号 | 2021-04-22 | 义务与禁止冲突 | 7 | 中华人民共和国劳动合同法 | high |
| [spc-guiding-182](<https://www.court.gov.cn/shenpan/xiangqing/364661.html>) | 彭宇翔诉南京市城市建设开发（集团）有限责任公司 追索劳动报酬纠纷案 | 江苏省南京市中级人民法院 | （2018）苏01民终10066号 | 2020-01-03 | 法定例外与优先适用 | 2 | 中华人民共和国劳动合同法 | high |
| [spc-guiding-183](<https://www.court.gov.cn/shenpan/xiangqing/364671.html>) | 房玥诉中美联泰大都会人寿保险有限公司劳动合同纠纷案 | 上海市第二中级人民法院 | （2018）沪02民终11292号 | 2019-03-04 | 法定例外与优先适用 | 4 | 中华人民共和国劳动合同法 | high |
| [spc-guiding-184](<https://www.court.gov.cn/shenpan/xiangqing/364681.html>) | 马筱楠诉北京搜狐新动力信息技术有限公司 竞业限制纠纷案 | 北京市第一中级人民法院 | （2018）京01民终5826号 | 2018-08-22 | 义务与禁止冲突 | 7 | 中华人民共和国劳动合同法 | medium |
| [spc-guiding-186](<https://www.court.gov.cn/shenpan/xiangqing/382211.html>) | 龚品文等组织、领导、参加黑社会性质组织案 | 江苏省苏州市中级人民法院 | （2018）苏05刑终1055号 | 2019-01-07 | 定义或构成要件解释 | 12 | 中华人民共和国刑法 | medium |
| [spc-guiding-187](<https://www.court.gov.cn/shenpan/xiangqing/382221.html>) | 吴强等敲诈勒索、抢劫、故意伤害案 | 江苏省南通市通州区人民法院 | （2017）苏0612刑初830号 | 2018-06-28 | 定义或构成要件解释 | 4 | 中华人民共和国刑法 | high |
| [spc-guiding-188](<https://www.court.gov.cn/shenpan/xiangqing/382231.html>) | 史广振等组织、领导、参加黑社会性质组织案 | 河南省焦作市中级人民法院 | （2019）豫08刑终68号 | 2019-04-19 | 程序、举证和救济 | 12 | 中华人民共和国刑法 | medium |
| [spc-guiding-189](<https://www.court.gov.cn/shenpan/xiangqing/382481.html>) | 上海熊猫互娱文化有限公司诉李岑、昆山播爱游信息技术有限公司合同纠纷案 | 上海市第二中级人民法院 | （2020）沪02民终562号 | 2020-11-12 | 责任触发条件 | 6 | 中华人民共和国民法典 | medium |
| [spc-guiding-190](<https://www.court.gov.cn/shenpan/xiangqing/382491.html>) | 王山诉万得信息技术股份有限公司竞业限制纠纷案 | 上海市第一中级人民法院 | （2021）沪01民终12282号 | 2022-01-26 | 定义或构成要件解释 | 6 | 中华人民共和国劳动合同法 | high |

## 8. 使用限制

1. 本集是“真实案例真阳性回归”，不是黄金集替代品；`expected_result` 保留官方裁判结果原文摘录，检测器期望由 `detector_family` 与 `applicable_norm_ids` 共同表达。
2. `source_quote` 来自官方“裁判要点”，`facts` 来自“基本案情”，`expected_result` 来自“裁判结果”；均为官方正文的截取，不是改写。
3. 中等置信度案例使用官方法条注明确的现行对应条文、同义现行条文，或经人工段落级映射／元数据纠错，已在第5节逐案披露；若回归器要求严格历史法版本，应先将对应历史版本加入inventory再提升为高置信度。
4. 来源集中于最高人民法院指导性案例，是本轮为保证官方可追溯性和完整裁判文本而作的保守选择；未以来源不明或无法核验的材料补足数量。
