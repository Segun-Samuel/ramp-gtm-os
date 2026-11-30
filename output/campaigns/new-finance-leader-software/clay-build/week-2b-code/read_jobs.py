import re
from datetime import date

# Week 2B, new-finance-leader-software. Reads the company's open finance jobs and the
# leader's start month, then decides the route. Rules follow workflow-spec.md sections 2 and 4.

EXCLUDED_DOMAINS = {
    "advisor360.com", "airbase.com", "airwallex.com", "americanexpress.com", "angellist.com",
    "appliedcompute.com", "apprentice.io", "arena.ai", "bankofamerica.com", "baseten.co",
    "betterment.com", "beyondpricing.com", "bill.com", "bluevine.com", "braintrust.dev",
    "brandtinfo.com", "brex.com", "browserbase.com", "bubble.io", "capitalone.com", "cartesia.ai",
    "causal.app", "chase.com", "citi.com", "classpass.com", "clay.com", "clearbit.com",
    "cognition.ai", "cognition.com", "concur.com", "corpay.com", "coupa.com", "creditonebank.com",
    "crossbeam.com", "crowdbotics.com", "cursor.com", "elementus.io", "elevenlabs.io",
    "eliseai.com", "eventbrite.com", "expensify.com", "figma.com", "finvari.com", "firstblood.io",
    "fitracking.com", "foursquare.com", "getcenter.com", "getdivvy.com", "groq.com", "harvey.ai",
    "hellobrigit.com", "hex.tech", "legora.com", "linear.app", "marqeta.com", "melio.com",
    "meliopayments.com", "mercury.com", "meshpayments.com", "mindbodyonline.com", "mode.com",
    "navan.com", "navyfederal.org", "netic.ai", "notion.com", "notion.so", "novo.co",
    "opendoor.com", "openrouter.ai", "perplexity.ai", "pinata.ai", "poshmark.com", "prosper.com",
    "quora.com", "ramp.com", "relayfi.com", "replit.com", "rho.co", "rippling.com", "robinhood.com",
    "sanabenefits.com", "sandboxx.us", "serval.com", "shopify.com", "sierra.ai", "slash.com",
    "snapdocs.com", "stripe.com", "svb.com", "taskhuman.com", "taskrabbit.com", "teampay.co",
    "tomo.com", "tryfi.com", "tryprofound.com", "uber.com", "upequity.com", "usbank.com",
    "vanta.com", "vercel.com", "visa.com", "wayup.com", "webflow.com", "wellsfargo.com",
    "wizehire.com", "zip.com", "ziphq.com", "zola.com",
}

# Signal 4: finance-ops roles that count. The leader's own title family never counts.
COUNTED = re.compile(
    r"\b(assistant controller|controller|accounting manager|accounts payable|ap specialist|"
    r"staff accountant|revenue accountant|procurement manager)\b", re.I)
# "Controller" titles outside finance (for example Incident Controller, an IT role) never count.
NON_FINANCE = re.compile(
    r"\b(incident|project|production|quality|document|inventory|traffic|network|flight|"
    r"game|stage|site|shift|access|data|process)\s+controller\b", re.I)
LEADER_FAMILY = re.compile(
    r"\b(cfo|chief financial officer|svp,? (of )?finance|vp,? (of )?finance|"
    r"vice president,? (of )?finance|head of finance)\b", re.I)

# Signal 5: incumbent tool, whole word, first match in the text wins.
TOOL = re.compile(r"\b(Expensify|Concur|Bill\.com|Divvy|Brex|Navan|Coupa|Amex)\b", re.I)
TOOL_NAMES = {"expensify": "Expensify", "concur": "SAP Concur", "bill.com": "Bill.com",
              "divvy": "Divvy", "brex": "Brex", "navan": "Navan", "coupa": "Coupa", "amex": "Amex"}

# Signal 6: ERP, whole word, in list order. Exclusions are held for a hand check.
ERPS = [("netsuite", "NetSuite"), ("sage intacct", "Sage Intacct"), ("quickbooks", "QuickBooks"),
        ("xero", "Xero"), ("rillet", "Rillet"), ("campfire", "Campfire")]
ERP_EXCLUDE = [
    re.compile(r"\bSAP\b(?!\s+Concur)", re.I),
    re.compile(r"\bOracle\b(?!\s+NetSuite)", re.I),
    re.compile(r"\bWorkday\s+(Financials|Financial Management|ERP)\b", re.I),
]

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def text_of(value):
    return value if isinstance(value, str) else ""


def parse_day(value):
    s = text_of(value)[:10]
    try:
        return date(int(s[0:4]), int(s[5:7]), int(s[8:10]))
    except (ValueError, IndexError):
        return None


def clean_role(title):
    t = re.split(r"\s+[-|]\s+|\s*\(", title)[0]
    return t.strip()


def short_company(name):
    n = text_of(name).strip()
    return re.sub(r",?\s+(inc|llc|ltd|corp|corporation|co)\.?$", "", n, flags=re.I).strip()


def handler(context):
    jobs = context.get_input("jobs") or []
    domain = text_of(context.get_input("company_domain")).strip().lower()
    start = text_of(context.get_input("start_month")).strip()
    today = date.today()

    counted = []
    texts = []
    for job in jobs if isinstance(jobs, list) else []:
        if not isinstance(job, dict):
            continue
        title = text_of(job.get("title"))
        texts.append(text_of(job.get("description")))
        posted = parse_day(job.get("posted_at"))
        recent = posted is None or (today - posted).days <= 30
        functions = [text_of(f).lower() for f in (job.get("functions") or []) if isinstance(job.get("functions"), list)]
        finance_fn = not functions or any("financ" in f or "account" in f for f in functions)
        if (recent and finance_fn and COUNTED.search(title) and not NON_FINANCE.search(title)
                and not LEADER_FAMILY.search(title)):
            counted.append((posted or today, clean_role(title)))
    counted.sort(key=lambda x: x[0], reverse=True)
    role_count = len(counted)
    role_title = counted[0][1] if counted else ""

    text = " ".join(texts)
    m = TOOL.search(text)
    tool = TOOL_NAMES.get(m.group(1).lower(), "") if m else ""
    erp = next((name for key, name in ERPS
                if re.search(r"\b" + re.escape(key) + r"\b", text, re.I)), "")
    erp_flag = ""
    for rx in ERP_EXCLUDE:
        hit = rx.search(text)
        if hit:
            erp_flag = hit.group(0)
            break

    bucket, month_name = "", ""
    try:
        y, mo = int(start[0:4]), int(start[5:7])
        days = (today - date(y, mo, 15)).days
        month_name = MONTHS[mo - 1]
        bucket = ("FIRST_MONTH" if days <= 30 else "SECOND_MONTH" if days <= 60
                  else "THIRD_MONTH" if days <= 90 else "OUTSIDE_WINDOW")
    except (ValueError, IndexError):
        pass

    cluster = "NOT_HIRING" if role_count == 0 else "ONE_ROLE" if role_count == 1 else "TEAM_BUILD"
    cell = {"NOT_HIRING": "C1", "ONE_ROLE": "C2", "TEAM_BUILD": "C3"}[cluster]

    if domain in EXCLUDED_DOMAINS:
        status = "Held: excluded company"
    elif bucket in ("", "OUTSIDE_WINDOW"):
        status = "Held: start date missing or over 90 days"
    elif erp_flag:
        status = "Held: check ERP by hand (" + erp_flag + ")"
    elif cluster == "NOT_HIRING":
        status = "Held: no open finance-ops role found"
    else:
        status = "Qualified"

    return {
        "qualified": status == "Qualified",
        "status": status,
        "cell": cell,
        "hiring_cluster": cluster,
        "role_count": role_count,
        "role_title": role_title,
        "incumbent_tool": tool,
        "erp": erp,
        "erp_flag": erp_flag,
        "start_bucket": bucket,
        "start_month_name": month_name,
        "company_short": short_company(context.get_input("company_name")),
        "jobs_read": len(texts),
    }
