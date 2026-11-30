import re

# Week 2B, new-finance-leader-software. Builds Email 1 and Email 2 from the copy approved in
# workflow-spec.md (Copy section; C2 proof updated 2026-11-30). Spintax resolves to the first
# variant, as in the spec's samples. Only cells C2 and C3 reach this step.

SENDER = "Segun (GTM portfolio build)"
SUBJECT = "finance setup question"

L1 = {
    "FIRST_MONTH": "You're a few weeks into the {leader_title} role at {company}, so you're probably still learning how money moves there.",
    "SECOND_MONTH": "You took over as {leader_title} at {company} in {start_month}, so you're likely mapping how money moves there by now.",
    "THIRD_MONTH": "You've been {leader_title} at {company} since {start_month}, so you've probably got a clear picture of how money moves there.",
}
L2 = {
    "C2": "With {a_role_title} role open, it sounds like more volume is landing on finance.",
    "C3": "With several finance roles open, including {a_role_title}, it reads like you're building the team for the next stage.",
}
L3 = "Ramp puts your whole finance stack in one place: cards, expenses, bills and the close."
PROOF = {
    "C2": ("FirstBlood", "FirstBlood's CFO put it this way: \"We basically went from spending seven days coding down to one day, because the receipts are all there.\""),
    "C3": ("TaskHuman", "TaskHuman's Controller described that stage this way: \"We were growing too fast and needed a solution that could match that scale.\""),
}
CTA1 = "Worth sending over the full story?"

E2_APPROVED_ERPS = {"NetSuite", "Sage Intacct", "QuickBooks", "Xero"}
CTA2 = "Is that on your list for this quarter?"


def text_of(value):
    return value.strip() if isinstance(value, str) else ""


def clean_first(name):
    n = text_of(name).split(" ")[0] if text_of(name) else ""
    if n and (n.isupper() or n.islower()):
        n = n.capitalize()
    return n


def handler(context):
    first = clean_first(context.get_input("first_name"))
    v = {
        "leader_title": text_of(context.get_input("leader_title")),
        "company": text_of(context.get_input("company")),
        "start_month": text_of(context.get_input("start_month")),
        "role_title": text_of(context.get_input("role_title")),
    }
    # "a" or "an" before the role title (the spec writes "a {{role_title}}").
    rt = v["role_title"]
    v["a_role_title"] = ("an " if rt[:1].upper() in "AEIOU" and rt else "a ") + rt
    bucket = text_of(context.get_input("start_bucket"))
    cell = text_of(context.get_input("cell"))
    tool = text_of(context.get_input("incumbent_tool"))
    erp = text_of(context.get_input("erp"))

    e1l1 = L1.get(bucket, "").format(**v)
    e1l2 = L2.get(cell, "").format(**v)
    proof_customer, social_proof = PROOF.get(cell, ("", ""))

    if tool:
        route = "TOOL"
        e2l1 = "The {role_title} posting at {company} mentions {tool}, so my guess is part of the spend runs through it today.".format(tool=tool, **v)
        e2l2 = "If moving off it ever comes up, Ramp's line is: \"Most finance software takes months to implement. Ramp only takes days.\""
    elif erp in E2_APPROVED_ERPS:
        route = "ERP"
        e2l1 = "The {role_title} posting mentions {erp}, so I'm guessing that's where the books close.".format(erp=erp, **v)
        e2l2 = "Ramp integrates with {erp}, and its claim is simple: \"Close your books 3x faster.\"".format(erp=erp)
    else:
        route = "FALLBACK"
        e2l1 = "My guess is getting a clear view of spend is near the top of your list right now."
        e2l2 = "Ramp's policy agent reviews 100% of your expenses."

    ready = bool(first and e1l1 and e1l2 and social_proof)
    email1 = "\n\n".join([first + ",", e1l1, e1l2, L3, social_proof, CTA1, SENDER]) if ready else ""
    email2 = "\n\n".join([first + ",", e2l1, e2l2, CTA2, SENDER]) if ready else ""

    return {
        "draft_ready": ready,
        "e1_subject": SUBJECT if ready else "",
        "e1l1": e1l1,
        "e1l2": e1l2,
        "social_proof": social_proof,
        "proof_customer": proof_customer,
        "e2_route": route,
        "e2l1": e2l1,
        "e2l2": e2l2,
        "email1_body": email1,
        "email2_body": email2,
        "status": "Ready for review" if ready else "Held: draft incomplete",
    }
