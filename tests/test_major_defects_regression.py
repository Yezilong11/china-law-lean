"""Regression assertions for the two major semantic defects.

The 16 assertions mirror ``reviews/legal-experts/major-defects.json`` exactly.
They run against the committed v3 inventory so a stale regeneration fails the
suite, and they never accept candidate suppression as a stand-in for correct
semantics.
"""

from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "data" / "semantic" / "inventory_v2.json"
REGULATIONS = "legislation-law-2023"
LABOR = "labor-contract-law-2012"
LIABILITY_ARTICLES = [80, 81, 84, 86, 88, 89, 90, 93, 95]


def load_inventory() -> dict:
    return json.loads(INVENTORY.read_text(encoding="utf-8"))


_INV = load_inventory()


def doc_norms(document_id: str) -> list[dict]:
    for document in _INV["documents"]:
        if document["document"] == document_id:
            return document["norms"]
    raise AssertionError(f"missing document {document_id}")


def article_norms(document_id: str, article: int) -> list[dict]:
    return [norm for norm in doc_norms(document_id) if norm["span"]["article"] == article]


def condition_text(norm: dict) -> str:
    return " ".join(condition["text"] for condition in norm["applicability"]["conditions"])


def template_text(norm: dict) -> str:
    return norm["template"]["action_key"] + " " + norm["template"]["consequence"] + " " + condition_text(norm)


def is_compensation_liability(norm: dict) -> bool:
    return "承担赔偿责任" in norm["template"]["consequence"]


def evaluate() -> list[dict]:
    results: list[dict] = []

    def check(case_id: str, dimension: str, assertion: str, condition: bool, detail: str = "") -> None:
        results.append({
            "id": case_id,
            "dimension": dimension,
            "assertion": assertion,
            "passed": bool(condition),
            "detail": detail,
        })

    r111 = article_norms(REGULATIONS, 111)
    p0 = [n for n in r111 if n["span"]["paragraph"] == 0]
    p1 = [n for n in r111 if n["span"]["paragraph"] == 1]
    p0_perm = [n for n in p0 if n["template"]["modality"] == "permission"]
    actions0 = " ".join(n["template"]["action_key"] for n in p0_perm)
    actor0 = p0_perm[0]["template"]["actor_role"] if p0_perm else ""
    check(
        "A01", "主体/动作",
        "第111条第一款抽出主动审查和专项审查两个权限实例，主体含全国人民代表大会专门委员会和常务委员会工作机构。",
        len(p0_perm) >= 2 and "主动审查" in actions0 and "专项审查" in actions0
        and "全国人民代表大会专门委员会" in actor0 and "常务委员会工作机构" in actor0,
        f"permissions={len(p0_perm)} actor={actor0}",
    )

    p1_actors = {n["template"]["actor_role"] for n in p1}
    check(
        "A02", "主体",
        "第111条第二款两个实例主体均为国务院备案审查工作机构，不得为政府、地方性法规或泛称机构。",
        len(p1) >= 2 and p1_actors == {"国务院备案审查工作机构"},
        f"p1_actors={sorted(p1_actors)}",
    )

    fragments = {"根据", "并", "对", "按照", "依照"}
    bad_actions = [n["template"]["action_key"] for n in r111
                   if n["template"]["action_key"] in fragments or n["template"]["action_key"].endswith("并")]
    check(
        "A03", "动作",
        "第111条action_key不得为根据、并、对等残片，也不得以并结尾。",
        not bad_actions,
        f"bad_actions={bad_actions}",
    )

    special = [n for n in r111 if "专项审查" in n["template"]["action_key"]]
    special_ok = bool(special) and all(
        n["template"]["modality"] == "permission" and "根据需要" in condition_text(n)
        for n in special
    )
    no_duty_special = not any(
        n["template"]["modality"] == "duty" and "专项审查" in n["template"]["action_key"] for n in r111
    )
    check(
        "A04", "动作/条件",
        "第111条专项审查模态为permission且条件含根据需要，不得因需要判为duty。",
        special_ok and no_duty_special,
        f"special={[(n['template']['modality'], condition_text(n)) for n in special]}",
    )

    check(
        "A05", "阶段",
        "第111条所有实例标识备案审查阶段，不得为general、execution或立法审议阶段。",
        bool(r111) and all(n["template"]["stage"] == "record_review" for n in r111),
        f"stages={sorted({n['template']['stage'] for n in r111})}",
    )

    p0_active = [n for n in p0 if "主动审查" in n["template"]["action_key"]]
    p1_active = [n for n in p1 if "主动审查" in n["template"]["action_key"]]
    p0_has = bool(p0_active) and all("行政法规" in template_text(n) for n in p0_active)
    p1_has = bool(p1_active) and all("行政法规" not in template_text(n) for n in p1_active)
    check(
        "A06", "对象",
        "第111条第一款审查对象含行政法规，第二款审查对象不含行政法规。",
        p0_has and p1_has,
        f"p0_active={p0_has} p1_active={p1_has}",
    )

    a07_ok = True
    a07_detail = []
    for article in [80, 81, 84, 89]:
        liabs = [n for n in article_norms(LABOR, article) if is_compensation_liability(n)]
        actors = {n["template"]["actor_role"] for n in liabs}
        ok = bool(liabs) and actors == {"用人单位"}
        a07_ok = a07_ok and ok
        a07_detail.append(f"{article}:{sorted(actors)}")
    check(
        "A07", "主体",
        "劳动合同法第80、81、84、89条民事赔偿责任主体为用人单位，不得为劳动者。",
        a07_ok, "; ".join(a07_detail),
    )

    a88 = [n for n in article_norms(LABOR, 88) if is_compensation_liability(n)]
    a88_text = condition_text(a88[0]) if a88 else ""
    check(
        "A08", "主体/条件",
        "第88条赔偿责任主体为用人单位，条件保留各项违法用工行为，不得仅有给劳动者造成损害的。",
        bool(a88) and a88[0]["template"]["actor_role"] == "用人单位"
        and all(keyword in a88_text for keyword in ["强迫劳动", "违章指挥", "劳动条件恶劣"])
        and a88_text.strip() != "给劳动者造成损害的",
        f"actor={a88[0]['template']['actor_role'] if a88 else None} cond={a88_text[:80]}",
    )

    a90 = [n for n in article_norms(LABOR, 90) if is_compensation_liability(n)]
    a90_text = condition_text(a90[0]) if a90 else ""
    check(
        "A09", "主体/条件",
        "第90条赔偿责任主体为劳动者，条件含违法解除、违反保密义务或违反竞业限制。",
        bool(a90) and a90[0]["template"]["actor_role"] == "劳动者"
        and "违反" in a90_text and "解除" in a90_text and "保密" in a90_text and "竞业限制" in a90_text,
        f"actor={a90[0]['template']['actor_role'] if a90 else None} cond={a90_text[:80]}",
    )

    a86 = [n for n in article_norms(LABOR, 86) if is_compensation_liability(n)]
    a86_text = condition_text(a86[0]) if a86 else ""
    check(
        "A10", "主体/条件",
        "第86条赔偿责任主体为有过错的一方，条件含劳动合同被确认无效且给对方造成损害。",
        bool(a86) and a86[0]["template"]["actor_role"] == "有过错的一方"
        and "劳动合同" in a86_text and "被确认无效" in a86_text and "给对方造成损害" in a86_text,
        f"actor={a86[0]['template']['actor_role'] if a86 else None} cond={a86_text[:80]}",
    )

    a95_all = article_norms(LABOR, 95)
    a95_main = [n for n in a95_all if is_compensation_liability(n)]
    a95_actor = a95_main[0]["template"]["actor_role"] if a95_main else ""
    a95_consequences = " ".join(n["template"]["consequence"] for n in a95_all)
    check(
        "A11", "主体/动作",
        "第95条赔偿责任主体含劳动行政部门和其他有关主管部门及其工作人员，行政处分与刑事责任另例，不得标为用人单位。",
        bool(a95_main)
        and all(keyword in a95_actor for keyword in ["劳动行政部门", "其他有关主管部门", "工作人员"])
        and "用人单位" not in a95_actor
        and "行政处分" in a95_consequences and "追究刑事责任" in a95_consequences,
        f"actor={a95_actor}",
    )

    a93_pay = [n for n in article_norms(LABOR, 93)
               if "支付劳动报酬" in n["template"]["action_text"] or "赔偿金" in n["template"]["action_text"]]
    check(
        "A12", "主体/条件",
        "第93条支付报酬、经济补偿、赔偿金主体为该单位或者其出资人，不得为劳动者。",
        bool(a93_pay) and all(
            n["template"]["actor_role"] == "该单位或者其出资人" for n in a93_pay
        ),
        f"actors={sorted({n['template']['actor_role'] for n in a93_pay})}",
    )

    comp_norms = []
    for article in LIABILITY_ARTICLES:
        comp_norms.extend(n for n in article_norms(LABOR, article) if is_compensation_liability(n))
    comp_ids = [n["template"]["id"] for n in comp_norms]
    a80_ids = {n["template"]["id"] for n in article_norms(LABOR, 80) if is_compensation_liability(n)}
    a89_ids = {n["template"]["id"] for n in article_norms(LABOR, 89) if is_compensation_liability(n)}
    check(
        "A13", "模板键",
        "九处承担赔偿责任不得共用同一模板键；第80与89条触发行为不同也必须分键。",
        len(comp_norms) == 9 and len(set(comp_ids)) == 9 and a80_ids.isdisjoint(a89_ids),
        f"count={len(comp_norms)} unique={len(set(comp_ids))}",
    )

    a14_ok = all(
        "承担赔偿责任" in n["template"]["consequence"]
        and n["template"]["action_key"] != "承担赔偿责任"
        and n["applicability"]["conditions"]
        and n["template"]["actor_role"] in n["template"]["id"]
        and n["template"]["stage"] in n["template"]["id"]
        for n in comp_norms
    )
    check(
        "A14", "模板键",
        "承担赔偿责任进入consequence或责任类型字段，不能作为不含主体、触发行为和阶段的唯一规则身份。",
        a14_ok,
        f"sample={comp_norms[0]['template']['id'][:60] if comp_norms else ''}",
    )

    a15_ok = True
    a15_detail = []
    for article in [80, 81, 84, 89]:
        norms = article_norms(LABOR, article)
        admin = [n for n in norms if "责令" in n["span"]["quote"] and not is_compensation_liability(n)]
        liab = [n for n in norms if is_compensation_liability(n)]
        ok = bool(admin) and bool(liab) and {n["template"]["modality"] for n in admin}.isdisjoint(
            {n["template"]["modality"] for n in liab}
        )
        a15_ok = a15_ok and ok
        a15_detail.append(f"{article}:admin={sorted({n['template']['modality'] for n in admin})} liab={sorted({n['template']['modality'] for n in liab})}")
    check(
        "A15", "动作/阶段",
        "同一条文的行政责令改正与民事赔偿分别成例，不得相互继承为同一模态。",
        a15_ok, "; ".join(a15_detail),
    )

    p0_ids = {n["template"]["id"] for n in p0}
    p1_ids = {n["template"]["id"] for n in p1}
    all_ids = [n["template"]["id"] for n in r111]
    check(
        "A16", "模板键",
        "第111条两款主体不同其实例模板键不得相同，同款主动审查与专项审查模板键也不得相同。",
        p0_ids.isdisjoint(p1_ids) and len(set(all_ids)) == len(all_ids) and len(p0_ids) == len(p0),
        f"p0={len(p0_ids)} p1={len(p1_ids)} total={len(all_ids)}",
    )

    return results


class MajorDefectRegressionTests(unittest.TestCase):
    def test_all_sixteen_assertions_pass(self) -> None:
        results = evaluate()
        self.assertEqual(len(results), 16)
        failures = [row for row in results if not row["passed"]]
        self.assertEqual(failures, [], json.dumps(failures, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    for row in evaluate():
        print(("PASS" if row["passed"] else "FAIL"), row["id"], row["detail"])
    unittest.main()
