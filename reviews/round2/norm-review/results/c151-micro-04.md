# c151-micro-04 复核报告

- 条数：5

## external-audit-2c909fdd678bf17901678bf5c6680131-a25-p0-root-65

- verdict: corrected
- confidence: high
- evidence: ['第25条确认香港居民在法律面前一律平等，是实体权利；modality应由other改为right，actor_role由“法律”改为“香港居民”。', 'action_key删除条号，保留“在法律面前一律平等”；原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、inherited_from=[]均适当。', '依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第25条；inventory_v2对应span 0-20。原quote与normalized连续原文、inventory span及quote_sha256一致，region=main、table={}，corrected_quote=null。', '拆分/合并/拒绝：本条只有一个平等权命题，不拆；不与第26—28条的不同权利合并；拒绝=否。']

## external-audit-2c909fdd678bf17901678bf5c6680131-a26-p0-root-66

- verdict: corrected
- confidence: high
- evidence: ['第26条明确香港特别行政区永久性居民依法享有选举权和被选举权；modality应由other改为right，actor_role由“未标明”改为“香港特别行政区永久性居民”。', 'action_key删除条号，完整保留选举权和被选举权；“依法”是权利行使的法定限定，已保留在动作中，不再复述为条件。conditions=[]、exceptions=[]、time_scope=""；stage=general、inherited_from=[]。', '依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第26条；inventory_v2对应span 0-31。原quote与normalized连续原文、inventory span及quote_sha256一致，region=main、table={}，corrected_quote=null。', '拆分/合并/拒绝：选举权与被选举权主体、模态、阶段和适用条件完全相同，本条合并表达不损失规范内容，不拆；不与其他条文合并；拒绝=否。']

## external-audit-2c909fdd678bf17901678bf5c6680131-a27-p0-root-67

- verdict: corrected
- confidence: high
- evidence: ['第27条列举香港居民享有的自由和权利；modality应由other改为right，actor_role由“组织”改为“香港居民”，“组织”只是参加工会这一动作中的对象。', 'action_key删除条号并完整保留言论、新闻、出版、结社、集会、游行、示威以及组织、参加工会和罢工的全部内容；原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、inherited_from=[]。', '依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第27条；inventory_v2对应span 0-56。原quote与normalized连续原文、inventory span及quote_sha256一致，region=main、table={}，corrected_quote=null。', '拆分/合并/拒绝：本条各项自由权利具有同一主体、同一权利模态和同一适用框架，单条可无损承载；不拆、不与其他条文合并；拒绝=否。']

## external-audit-2c909fdd678bf17901678bf5c6680131-a28-p0-root-68

- verdict: corrected
- confidence: high
- evidence: ['第28条首句确认香港居民的人身自由不受侵犯，是实体权利；modality应由other改为right，actor_role由“未标明”改为“香港居民”。', 'action_key删除条号，保留“人身自由不受侵犯”；原conditions整句自指，清空为[]；stage=general、exceptions=[]、time_scope=""、inherited_from=[]。', '依据：data/normalized/external-audit-2c909fdd678bf17901678bf5c6680131.json 第28条；inventory_v2对应span 0-20。原quote与normalized连续原文、inventory span及quote_sha256一致，region=main、table={}，corrected_quote=null。', '拆分/合并/拒绝：本条是人身自由总括性权利，不拆；root-69及root-70/71分别承载同款后续具体保障和禁止，不与本条合并；拒绝=否。']

## external-audit-2c909fdd678bf17901678bf5c6680131-a28-p1-root-69

- verdict: corrected
- confidence: high
- evidence: ['第28条第二句确认香港居民不受任意或非法逮捕、拘留、监禁；modality应由other改为right，actor_role由“未标明”改为“香港居民”。', 'action_key已完整且无条号，可保留；原conditions“香港居民的人身自由不受侵犯”抄自上一句，属于跨句污染，清空为[]；“任意或非法”是权利保障的限定语，不是例外，exceptions=[]；time_scope=""；stage=general。', 'inherited_from原指向root-68，但本句并未明文援引或适用root-68的定义要件，前句原则不构成继承依赖，改为[]。依据：normalized第28条；inventory_v2对应span 21-41。原quote仅本句，与normalized连续原文、inventory span及quote_sha256一致，region=main、table={}，corrected_quote=null。', '拆分/合并/拒绝：逮捕、拘留、监禁三项并列保护可在一个权利命题中无损表达，不拆；不并入root-68，也不并入后两句禁止规范（库存root-70、root-71，均不在本切片）；拒绝=否。']
