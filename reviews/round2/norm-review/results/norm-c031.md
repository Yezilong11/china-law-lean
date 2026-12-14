# norm-c031 规范实例复核报告

## 范围与方法

- 复核对象：`reviews/round2/norm-review/slices-compact/norm-c031.jsonl`，共 **100** 条，覆盖《中华人民共和国民法典》（2020）第810—857条。
- 逐条对照 `data/normalized/civil-code-2020.json` 的条文、`data/semantic/inventory_v2.json` 的同名规范记录，以及 `reviews/legal-experts/major-defects.md/json`、`reviews/legal-experts/skipped-fragments.md/json`。
- 已核对 inventory schema_version=3；100/100 norm_id 唯一且匹配，切片与 inventory 的模板字段、span、applicability、inherited_from、table 一致。100/100 原 quote 均可在对应条文中逐字定位，均为 `region=main`、`table={}`。
- 两份法律专家报告的直接缺陷对象不包含民法典。本复核沿用其“主体不得由对象/规范来源替代”“责任须保留触发行为与损害”“并列动作拆分”“条件不得截断”“孤立但书不误作独立禁止”“规范优先于表格/附件隔离”等口径。
- 本片无表格或附件误隔离。official_url 统一使用 normalized 文档登记的国家法律法规数据库详情页；未访问外网，结论以仓库内官方来源快照为准。
- 只写本目录 `norm-c031.jsonl` 与 `norm-c031.md`，未修改 inventory、黄金集、源码或其他切片。

## 统计

| verdict | 数量 | 占比 |
|---|---:|---:|
| confirmed_correct | 4 | 4% |
| corrected | 92 | 92% |
| rejected | 4 | 4% |
| needs_legal_review | 0 | 0% |
| **合计** | **100** | **100%** |

| confidence | 数量 |
|---|---:|
| high | 95 |
| medium | 5 |
| low | 0 |

- 需重算 quote 对应 span/quote_sha256 的拆分实例：**10** 条。
- `corrected_template.id` 与 conditions/exceptions 的 scope 以本实例 corrected_quote 的实际偏移为准；跨句条件的 scope 指向实际包含该条件的来源实例（如 root-1909→root-1908、root-1943→root-1942）。未收窄 quote 的修正沿用原 span 区间。

## 拒绝与合并决定

| norm_id | 决定 | 依据 |
|---|---|---|
| `civil-code-2020-a819-p0-root-1921` | rejected | “注意的事项”是告知义务的宾语残片，与 root-1920 同 span；拒绝并并入 root-1920。 |
| `civil-code-2020-a820-p0-root-1926` | rejected | “不可归责于承运人的除外”是 root-1925 的赔偿例外，不是禁止；拒绝并并入 root-1925.exceptions。 |
| `civil-code-2020-a835-p0-root-1959` | rejected | 与 root-1960 同 span、同禁止、同条件，且动作是残片；保留 root-1960。 |
| `civil-code-2020-a840-p0-root-1970` | rejected | “不可转让单据”是单据类型，不是禁止转让规范；拒绝并并入 root-1969 的可/不可转让选择。 |

## 确认正确

- `civil-code-2020-a845-p1-root-1977`：《中华人民共和国民法典》第845条：第845条第二款 permission/当事人/execution 正确；与履行有关的技术文档清单及“按照当事人的约定”条件完整，动作“作为合同的组成部分”是完整谓语而非残片；无例外、期间、继承或表格问题。
- `civil-code-2020-a845-p2-root-1978`：《中华人民共和国民法典》第845条：第845条第三款 duty/当事人/execution 正确；涉及专利的条件、须注明的专利信息清单、动作、空例外/期间/继承及 table 均与条文一致。
- `civil-code-2020-a846-p0-root-1980`：《中华人民共和国民法典》第846条：第846条首句后段 permission/当事人/general 正确；提成支付或提成支付附加预付入门费的动作完整，条件为支付方式由当事人约定，且无例外、期间、继承或表格问题。
- `civil-code-2020-a846-p1-root-1982`：《中华人民共和国民法典》第846条：第846条第二款后段 permission/当事人/general 正确；按照约定的其他方式计算动作完整，条件“约定提成支付”准确，其他字段无实质问题。

## 工程修复清单

1. **主体精确化**：第810—813、815—819、822—828、830—832、835—837、840—842、847—849、852—856条补明承运人、旅客、托运人、收货人、经营人、研究开发人等明确主体；“法律”“组织”等不得替代行为主体。
2. **动作去残片**：重点修复 root-1908/1911（串入后段主体）、root-1920（告知动作截断）、root-1925（错误运输义务前缀）、root-1942（“拒绝运输也”）、root-1944（“但是”尾）、root-1946（“收货人”尾）、root-1953（“抗力、……”残片）、root-1969（“是可转让单据也”）、root-1979/1981（“也”尾）。
3. **责任与效果分例**：root-1942 保留承运人处置权限，root-1943 改为托运人费用承担效果；root-1944 保留变更权限，root-1945 独立为补偿义务；root-1931/1953 为责任排除效果，root-1926 不得作禁止。
4. **条件与例外清洗**：删除条件末尾的主体残留和整句重复；root-1925 保留异常运输与损失因果；root-1933 保留承运人过错；root-1953 完整保留承运人证明及三类替代原因；root-1956/1962 的特别法规定进入条件并标 priority=exception。
5. **期间字段**：root-1902、1913—1914、1929—1932、1944—1948、1949—1951、1952—1953、1955、1968 等补入约定/合理期限、运输过程、交付前、到达后、提货时、交付时等 time_scope。
6. **阶段重分类**：运输履行、票款支付、包装、货损及技术开发履行统一为 execution；通知、退改、安置、提货、检验、签单等为 service；合同成立、定义、技术合同总则及权利配置为 general。
7. **继承关系**：删除 root-1908/1911/1920/1925/1944/1946/1959/1960 等自继承；纠正 root-1910—1912、1919、1921—1922、1969—1970 的错误串联。root-1932 同时继承主规则与例外；root-1940 继承包装义务及补充适用；root-1956 同时继承约定与法定计算；root-1962 同时继承不得请求运费与返还运费。
8. **quote/span 同步**：root-1908/1909、1911/1912、1942/1943、1944/1945、1946/1947 已收窄 quote；工程落地时须按 corrected_quote 重新定位 start/end、计算 quote_sha256，并采用结果中的 template.id/applicability scope。

## 需仲裁清单

- **无需法律复审的条文**：100 条均可在第810—857条文义内裁决，故 `needs_legal_review=0`。
- **复合义务/权利的工程粒度**：root-1920（严格履行安全运输义务＋及时告知）、root-1965（履行/组织履行＋全程承运人权利义务）、root-1989（署名权＋荣誉奖励取得权）本次以复合模板完整承载；若系统要求一个实例一个原子动作，应分别新建实例，不得删减后半动作。
- **例外建模口径**：root-1931、root-1953 本次按独立 effect/exception 承载；若工程统一把但书附属于主规则，可将其移入主规则 exceptions，但必须保留全部事由和证明要求。
- **主体补全口径**：root-1975、root-1993 的技术合同当事人，以及 root-1990 的技术合同当事人，是依同章上下文补全；法律条文未逐字列名，若 schema 只允许文内显式主语，可退为“未标明”，但不得改为“法律”或定义中的其他名词。

## 逐条裁决索引

| 行 | norm_id | 条 | verdict | confidence | 关键裁决 |
|---:|---|---:|---|---|---|
| 1 | `civil-code-2020-a810-p0-root-1901` | 810 | corrected | high | 主体漏标；主语误作条件；阶段改为履行 |
| 2 | `civil-code-2020-a811-p0-root-1902` | 811 | corrected | high | 主体漏标；补期间；阶段改为履行 |
| 3 | `civil-code-2020-a812-p0-root-1903` | 812 | corrected | high | 主体漏标；阶段改为履行 |
| 4 | `civil-code-2020-a813-p0-root-1904` | 813 | corrected | high | 主体漏标；阶段改为履行 |
| 5 | `civil-code-2020-a813-p0-root-1905` | 813 | corrected | high | 主体漏标；条件去主体；保留付款义务继承 |
| 6 | `civil-code-2020-a814-p0-root-1906` | 814 | corrected | high | other改effect；去条号；分离成立规则与例外 |
| 7 | `civil-code-2020-a815-p0-root-1907` | 815 | corrected | high | 主体漏标；阶段改为履行 |
| 8 | `civil-code-2020-a815-p0-root-1908` | 815 | corrected | high | 动作去串主体；删除自继承；quote收窄 |
| 9 | `civil-code-2020-a815-p0-root-1909` | 815 | corrected | high | 主体漏标；清除错误继承；quote收窄 |
| 10 | `civil-code-2020-a815-p0-root-1910` | 815 | corrected | high | 主体漏标；条件去主体；清除错误继承 |
| 11 | `civil-code-2020-a815-p1-root-1911` | 815 | corrected | high | 动作去串主体；清除错误继承；quote收窄 |
| 12 | `civil-code-2020-a815-p1-root-1912` | 815 | corrected | high | 主体漏标；纠正继承；quote收窄 |
| 13 | `civil-code-2020-a816-p0-root-1913` | 816 | corrected | high | 主体漏标；补期间；阶段改为服务 |
| 14 | `civil-code-2020-a816-p0-root-1914` | 816 | corrected | high | 主体漏标；补足逾期条件与期间 |
| 15 | `civil-code-2020-a817-p0-root-1915` | 817 | corrected | high | 主体漏标；动作补对象；阶段改为履行 |
| 16 | `civil-code-2020-a817-p0-root-1916` | 817 | corrected | high | 主体漏标；阶段改为履行 |
| 17 | `civil-code-2020-a818-p0-root-1917` | 818 | corrected | high | 主体漏标；阶段改为履行 |
| 18 | `civil-code-2020-a818-p1-root-1918` | 818 | corrected | high | 主体漏标；条件去主体 |
| 19 | `civil-code-2020-a818-p1-root-1919` | 818 | corrected | high | 主体漏标；条件去主体；纠正继承 |
| 20 | `civil-code-2020-a819-p0-root-1920` | 819 | corrected | high | 动作补全；删除自继承；阶段改为履行 |
| 21 | `civil-code-2020-a819-p0-root-1921` | 819 | rejected | high | 拒绝重复碎片并并入1920 |
| 22 | `civil-code-2020-a819-p0-root-1922` | 819 | corrected | high | 主体漏标；条件去主体；清除错误继承 |
| 23 | `civil-code-2020-a820-p0-root-1923` | 820 | corrected | high | 主体漏标；阶段改为履行 |
| 24 | `civil-code-2020-a820-p0-root-1924` | 820 | corrected | high | 主体漏标；阶段由决定前改为服务 |
| 25 | `civil-code-2020-a820-p0-root-1925` | 820 | corrected | high | 责任动作去错误前缀；条件去重；删除自继承 |
| 26 | `civil-code-2020-a820-p0-root-1926` | 820 | rejected | high | 拒绝孤立但书并并入1925例外 |
| 27 | `civil-code-2020-a821-p0-root-1927` | 821 | corrected | high | 主体漏标；阶段改为服务 |
| 28 | `civil-code-2020-a821-p0-root-1928` | 821 | corrected | high | 补主体；补提高标准条件；避免错误继承 |
| 29 | `civil-code-2020-a822-p0-root-1929` | 822 | corrected | high | 主体漏标；条件去主体；补运输期间 |
| 30 | `civil-code-2020-a823-p0-root-1930` | 823 | corrected | high | 主体漏标；补伤亡条件与期间；清理后果 |
| 31 | `civil-code-2020-a823-p0-root-1931` | 823 | corrected | high | other改例外效果；拆分替代事由；继承主干 |
| 32 | `civil-code-2020-a823-p1-root-1932` | 823 | corrected | high | procedure改适用效果；补受益主体；继承主规则及例外 |
| 33 | `civil-code-2020-a824-p0-root-1933` | 824 | corrected | high | 动作补对象；条件去重并保留过错要件 |
| 34 | `civil-code-2020-a824-p1-root-1934` | 824 | corrected | high | 补主体；条件去整句重复；清除错误继承 |
| 35 | `civil-code-2020-a825-p0-root-1935` | 825 | corrected | high | 主体漏标；阶段改为履行 |
| 36 | `civil-code-2020-a825-p1-root-1936` | 825 | corrected | high | 责任动作结构化；条件去重；继承申报义务 |
| 37 | `civil-code-2020-a826-p0-root-1937` | 826 | corrected | high | 主体漏标；条件去主体；阶段改为履行 |
| 38 | `civil-code-2020-a827-p0-root-1938` | 827 | corrected | high | 主体漏标；阶段改为履行 |
| 39 | `civil-code-2020-a827-p0-root-1939` | 827 | corrected | high | 补主体；动作去整句；继承包装义务 |
| 40 | `civil-code-2020-a827-p1-root-1940` | 827 | corrected | high | 主体漏标；条件去主体；补齐前款继承 |
| 41 | `civil-code-2020-a828-p0-root-1941` | 828 | corrected | high | 主体漏标；阶段改为履行 |
| 42 | `civil-code-2020-a828-p1-root-1942` | 828 | corrected | high | 动作去残片；quote收窄；权限与费用分例 |
| 43 | `civil-code-2020-a828-p1-root-1943` | 828 | corrected | high | permission改费用效果；补主体与因果条件；quote收窄 |
| 44 | `civil-code-2020-a829-p0-root-1944` | 829 | corrected | high | 动作去但书残片；删除自继承；quote收窄 |
| 45 | `civil-code-2020-a829-p0-root-1945` | 829 | corrected | high | 补主体；补偿义务独立；quote收窄并继承权限 |
| 46 | `civil-code-2020-a830-p0-root-1946` | 830 | corrected | high | 动作去串主体；删除自继承；quote收窄 |
| 47 | `civil-code-2020-a830-p0-root-1947` | 830 | corrected | high | 主体漏标；删除自继承；去除不属于本句的条件；quote收窄 |
| 48 | `civil-code-2020-a830-p0-root-1948` | 830 | corrected | high | 主体漏标；补期间；继承提货义务 |
| 49 | `civil-code-2020-a831-p0-root-1949` | 831 | corrected | high | 主体漏标；补期间；阶段改为服务 |
| 50 | `civil-code-2020-a831-p0-root-1950` | 831 | corrected | high | 主体漏标；保留累积前提；继承检验义务 |
| 51 | `civil-code-2020-a831-p0-root-1951` | 831 | corrected | high | procedure改证明效果；补主体；条件去整句重复 |
| 52 | `civil-code-2020-a832-p0-root-1952` | 832 | corrected | high | 动作去拼接前缀；条件结构化；补期间 |
| 53 | `civil-code-2020-a832-p0-root-1953` | 832 | corrected | high | 禁止改例外效果；补全三类证明事由；继承主干 |
| 54 | `civil-code-2020-a833-p0-root-1954` | 833 | corrected | high | procedure改效果；去条号；条件去整句重复 |
| 55 | `civil-code-2020-a833-p0-root-1955` | 833 | corrected | high | 动作补全计算时点与地点；补足累积条件；继承约定规则 |
| 56 | `civil-code-2020-a833-p0-root-1956` | 833 | corrected | high | 主体由法律改未标明；分离特别法条件与例外；补齐继承 |
| 57 | `civil-code-2020-a834-p0-root-1957` | 834 | corrected | high | 主体漏标；条件去主体重复；阶段改为履行 |
| 58 | `civil-code-2020-a834-p0-root-1958` | 834 | corrected | high | other改责任；补复合主体；继承联运主干 |
| 59 | `civil-code-2020-a835-p0-root-1959` | 835 | rejected | high | 拒绝重复实例并保留1960 |
| 60 | `civil-code-2020-a835-p0-root-1960` | 835 | corrected | high | 主体漏标；补全不可抗力与未收费条件；删除自继承 |
| 61 | `civil-code-2020-a835-p0-root-1961` | 835 | corrected | high | 补主体；补不可抗力灭失条件；继承主规则 |
| 62 | `civil-code-2020-a835-p0-root-1962` | 835 | corrected | high | 主体由法律改未标明；例外独立化；补齐继承 |
| 63 | `civil-code-2020-a836-p0-root-1963` | 836 | corrected | high | other改权利；补主体；分离留置条件与约定例外 |
| 64 | `civil-code-2020-a837-p0-root-1964` | 837 | corrected | high | 主体漏标；条件去主体；阶段改为服务 |
| 65 | `civil-code-2020-a838-p0-root-1965` | 838 | corrected | medium | 主体由组织改经营人；义务与全程权义分离；阶段改为履行 |
| 66 | `civil-code-2020-a839-p0-root-1966` | 839 | corrected | high | 主体漏标；条件去主体；阶段改为履行 |
| 67 | `civil-code-2020-a839-p0-root-1967` | 839 | corrected | high | other改效果；补主体；但书非例外；继承权限规则 |
| 68 | `civil-code-2020-a840-p0-root-1968` | 840 | corrected | high | 主体漏标；补收货时点 |
| 69 | `civil-code-2020-a840-p0-root-1969` | 840 | corrected | high | 动作去残片并补签发；补主体；继承签单义务 |
| 70 | `civil-code-2020-a840-p0-root-1970` | 840 | rejected | high | 拒绝类型清单误作禁止并并入1969 |
| 71 | `civil-code-2020-a841-p0-root-1971` | 841 | corrected | high | 责任动作结构化；条件去重并保留即使情形 |
| 72 | `civil-code-2020-a842-p0-root-1972` | 842 | corrected | high | 主体由法律改经营人；动作去条号；条件去整句重复 |
| 73 | `civil-code-2020-a842-p0-root-1973` | 842 | corrected | high | 主体由法律改经营人；动作去整句；避免继承相反区段条件 |
| 74 | `civil-code-2020-a843-p0-root-1974` | 843 | corrected | high | other改定义；定义主体改未标明；去条号并清空条件 |
| 75 | `civil-code-2020-a844-p0-root-1975` | 844 | corrected | medium | 依上下文补主体；补订立条件 |
| 76 | `civil-code-2020-a845-p0-root-1976` | 845 | corrected | high | 去条号；清空重复条件；阶段改一般 |
| 77 | `civil-code-2020-a845-p1-root-1977` | 845 | confirmed_correct | high | 确认正确 |
| 78 | `civil-code-2020-a845-p2-root-1978` | 845 | confirmed_correct | high | 确认正确 |
| 79 | `civil-code-2020-a846-p0-root-1979` | 846 | corrected | high | 动作去也残片 |
| 80 | `civil-code-2020-a846-p0-root-1980` | 846 | confirmed_correct | high | 确认正确 |
| 81 | `civil-code-2020-a846-p1-root-1981` | 846 | corrected | high | 动作去也残片 |
| 82 | `civil-code-2020-a846-p1-root-1982` | 846 | confirmed_correct | high | 确认正确 |
| 83 | `civil-code-2020-a846-p1-root-1983` | 846 | corrected | high | 条件改为约定提成支付 |
| 84 | `civil-code-2020-a846-p2-root-1984` | 846 | corrected | high | 条件去主体 |
| 85 | `civil-code-2020-a847-p0-root-1985` | 847 | corrected | high | 补全复合主体；条件去主体重复 |
| 86 | `civil-code-2020-a847-p0-root-1986` | 847 | corrected | high | other改权利；主体改完成人；条件去整句重复 |
| 87 | `civil-code-2020-a847-p1-root-1987` | 847 | corrected | high | other改定义；主体与阶段改一般；清空条件 |
| 88 | `civil-code-2020-a848-p0-root-1988` | 848 | corrected | high | 主体精确化；条件去主体重复 |
| 89 | `civil-code-2020-a849-p0-root-1989` | 849 | corrected | medium | other改权利；去条号；清空重复条件 |
| 90 | `civil-code-2020-a850-p0-root-1990` | 850 | corrected | medium | other改效果；拆分无效事由；去条号 |
| 91 | `civil-code-2020-a851-p0-root-1991` | 851 | corrected | high | other改定义；定义主体改未标明；去条号并清空条件 |
| 92 | `civil-code-2020-a851-p1-root-1992` | 851 | corrected | high | 定义主体改未标明；清空重复条件；补定义继承 |
| 93 | `civil-code-2020-a851-p2-root-1993` | 851 | corrected | medium | 依上下文补主体；条件改为订立合同；补定义继承 |
| 94 | `civil-code-2020-a851-p3-root-1994` | 851 | corrected | high | 动作去整句；条件去重复；补被参照规则继承 |
| 95 | `civil-code-2020-a852-p0-root-1995` | 852 | corrected | high | 主体漏标；清空主体条件；阶段改为履行 |
| 96 | `civil-code-2020-a853-p0-root-1996` | 853 | corrected | high | 主体漏标；清空主体条件；阶段改履行 |
| 97 | `civil-code-2020-a854-p0-root-1997` | 854 | corrected | high | 主体漏标；条件结构化；继承双方义务 |
| 98 | `civil-code-2020-a855-p0-root-1998` | 855 | corrected | high | 清空主体条件；阶段改为履行 |
| 99 | `civil-code-2020-a856-p0-root-1999` | 856 | corrected | high | 主体漏标；条件结构化；继承合作开发义务 |
| 100 | `civil-code-2020-a857-p0-root-2000` | 857 | corrected | high | 条件去主体并拆分两项前提 |

## 置信度与限制

- 高置信度 **95** 条：主体、动作、条件、例外或拆分可由条文明示或同款上下文直接确定。
- 中置信度 **5** 条、低置信度 **0** 条。
- 本复核是语义抽取审计，不构成对具体案件适用结论的法律意见；stage 的细分枚举属于工程建模选择，已在逐条 evidence 中说明理由。
