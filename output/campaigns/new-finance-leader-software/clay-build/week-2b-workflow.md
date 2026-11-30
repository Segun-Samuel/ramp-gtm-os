# Week 2B: audience segment and enrich-and-route workflow

The Week 2B build of [workflow-spec.md](../workflow-spec.md) in Clay Workflows and Audiences. Week 2 built the same play as a Clay workbook ([README.md](README.md)); Week 2B rebuilds the bare minimum of it as two workflows and one audience segment. It is a test run: nothing is sent.

Built and tested on 2026-11-30 with the Clay CLI (1.23.0, run from WSL). No lead data is kept in this repo: no exports, names or emails. Counts and credits come from the Clay run records.

## What was built

| Piece | Clay name | Link or id | State |
|---|---|---|---|
| Source workflow | 2B New finance leaders, US software: source | [Open in Clay](https://app.clay.com/workspaces/369873/terracotta/tc-workflows/wf_0tpbmtvRpbjdR6F5XNx) | Published (v1). Runs on request, no schedule |
| Audience segment | 2B New finance leaders, US software | `audseg_0tpbmv16EMAASoJP57c` (Audiences, people) | 11 people |
| Enrich-and-route workflow | 2B New finance leaders: enrich and route | [Open in Clay](https://app.clay.com/workspaces/369873/terracotta/tc-workflows/wf_0tpbmx0drVBnSNxnAuu) | Published (v1). Runs when someone joins the segment |

The workflow links open for members of the Clay workspace only.

## The objective, stripped down

Find CFOs and VP Finance leaders who started in the last 3 months at US mid-market software companies that are hiring finance staff. Read the tool and ERP from their job posts. Draft the approved emails only for those who pass every check.

Owner decisions (2026-11-30):

- The ICP and hiring checks live in the search, so only likely fits enter Audiences.
- The competitor tool found in job posts is a copy detail (Email 2), not a gate.
- A fresh 2B set of workflows. The owner's two earlier test workflows were left untouched.
- Drafts use the approved Email 1 and Email 2 from the spec, nothing new.

## 1. Source workflow: who enters the segment

```mermaid
flowchart LR
    A(["Find people search"]) --> B[["Tag for the 2B segment"]] --> C("Write to Audiences")
```

The search ([week-2b-code/source-search-query.txt](week-2b-code/source-search-query.txt)) asks for people whose current job:

- has a CFO-family title (CFO, Chief Financial Officer, VP Finance, Vice President of Finance, SVP Finance, Head of Finance) and no Interim, Fractional, Acting, Consultant, Advisor, Part-time or Outsourced in it
- started 3 months ago or less
- is at a company labelled Software Development; Technology, Information and Internet; or IT Services and IT Consulting
- is at a company with 100 to 999 employees, privately held, with its HQ in the US
- is at a company with an open finance-ops role (Controller, Assistant Controller, Accounting Manager, Accounts Payable, AP Specialist, Staff Accountant, Revenue Accountant, Procurement Manager) posted in the last 30 days

The person must be in the US. Write to Audiences looks people up by LinkedIn URL. A static value cannot feed Write to Audiences, so a one-line code step sets the tag `new-finance-leader-2b`, and the segment is every person with that tag.

## 2. Enrich-and-route workflow

```mermaid
flowchart TD
    T(["Segment"]) --> P("Enrich person")
    P --> J("Find open finance jobs")
    J --> R[["Read roles, tool and ERP"]]
    R --> Q{"Qualified?"}
    Q -- no --> H[["Held: no outreach"]]
    Q -- yes --> E["Work email (waterfall)"]
    E --> F{"Email found?"}
    F -- no --> N[["Held: no work email"]]
    F -- yes --> D[["Draft Email 1 and Email 2"]]
    H --> W("Write to Audiences")
    N --> W
    D --> W
```

| Step | Type | What it does |
|---|---|---|
| Enrich person | Clay action (Enrich person) | Current company, domain, company LinkedIn and start date. The search does not pass the matched job into the workflow, so this step supplies them |
| Find open finance jobs | Clay action (Find active job openings) | Up to 10 finance and accounting job posts from the last 90 days, with descriptions |
| Read roles, tool and ERP | Code ([read_jobs.py](week-2b-code/read_jobs.py)) | Counts finance-ops roles posted in the last 30 days (spec signal 4), leaving out the leader's own title family and non-finance "controller" titles. Picks the newest role title and the cell (1 role = C2, 2 or more = C3). Reads the incumbent tool and ERP from all the job text (signals 5 and 6). Sets the start bucket. Holds excluded companies (Ramp, competitors, named customers: the 108 Week 2 exclusion domains) and SAP, Oracle or Workday Financials mentions, which are checked by hand |
| Qualified? | Rules branch | Qualified goes on; anything else goes to Held |
| Work email | Native waterfall | The 10-provider email waterfall from the owner's test workflow, with Findymail validation |
| Email found? | Rules branch | Email found goes on; none goes to Held |
| Draft Email 1 and Email 2 | Code ([build_drafts.py](week-2b-code/build_drafts.py)) | The approved copy from the spec: Email 1 L1 by start bucket, L2 by cell, proof by cell (C2 FirstBlood, C3 TaskHuman), and Email 2 routed TOOL, then ERP (the four approved ERPs), then FALLBACK. Where the copy offers alternative wordings, the first is used, as in the spec's samples |
| Write to Audiences | Clay action | Writes back to the same record (by Audiences id): 2B Status, Cell, Open Finance Roles, role title, Incumbent Tool, ERP, start bucket and month, the company fields, email, Email 1 lines, Email 1 Subject and Body, Email 2 Body and Route |

On the canvas the steps sit in three groups: Read the hiring signal, Qualify and find email, Draft and write back.

**2B Status values:** Ready for review; Held: no work email found; Held: no open finance-ops role found; Held: check ERP by hand (...); Held: start date missing or over 90 days; Held: excluded company. To review drafts, filter the segment on 2B Status = Ready for review.

**Audiences fields created for 2B (people):** Campaign Tag, Role Start (YYYY-MM), 2B Status, Cell, Open Finance Roles, Incumbent Tool, ERP, Email 1 Subject, Email 1 Body, Email 2 Body, Email 2 Route. The Week 2 fields (e1_line_1, e1_line_2, social_proof, proof_customer, leader_title, start_month, start_bucket, role_title, Company, Company Domain, Company LinkedIn URL) are reused.

## Test run (2026-11-30)

| Step | People |
|---|---|
| Search matches when sized | 12 |
| Written to Audiences and in the segment | 11 |
| Ran through enrich and route (draft version, all 11) | 11, 0 failed |
| Held: no open finance-ops role found | 8 |
| Qualified (all C2) | 3 |
| Work email found | 3 of 3 |
| Ready for review (both drafts written) | 3 |

Why 8 were held:

- 5: the jobs action returned no finance posts for the company, although the search's job index said there was one. The two Clay sources disagree.
- 3: the only open roles were outside the spec's eight titles (Senior Accountant at two companies, VP of Strategic Finance at one).

Email 2 routes for the 3 drafts: ERP (QuickBooks), ERP (NetSuite), FALLBACK. No incumbent tool was named in these companies' posts.

**Sample draft** (made-up name and company; the real drafts are in Clay):

> Dana,
>
> You've been Vice President Finance at Example Software since September, so you've probably got a clear picture of how money moves there.
>
> With a Controller role open, it sounds like more volume is landing on finance.
>
> Ramp puts your whole finance stack in one place: cards, expenses, bills and the close.
>
> FirstBlood's CFO put it this way: "We basically went from spending seven days coding down to one day, because the receipts are all there."
>
> Worth sending over the full story?
>
> Segun (GTM portfolio build)

## Cost

| Run | Data credits | Action credits |
|---|---|---|
| Source search (11 people) | 0 | 0 |
| Enrich and route, first test (failed at the jobs step, see below) | 11 | 11 |
| Enrich and route, second test (11 people) | 18.5 | 20 |
| **Total** | **29.5** | **31** |

Clay's estimate for one enrich-and-route run is about 3.4 data credits; the action credits cannot be estimated in advance. The second test averaged about 1.7 data and 1.8 action credits per person, because the 8 held people never reached the email waterfall. The search uses the workspace's search-result allowance, not credits.

## What went wrong and was fixed

1. **Blank company domain and start date.** The search trigger passes only the person, latest title, company name and Clay company id, not the matched job. Fixed by adding Enrich person as the first step of the enrich-and-route workflow.
2. **All 11 runs failed at Find open finance jobs.** The action accepts a limit of 1 to 10, and it was set to 25. The failed runs cost 11 data and 11 action credits. Limit set to 10.
3. **A non-finance role counted as hiring.** One record from Week 2 had "Incident Controller" (an IT role) as its finance role. The role count now skips non-finance "controller" titles and jobs whose listed function is not finance or accounting.

## Known limits and open questions

- **Role list.** Senior Accountant and FP&A or Strategic Finance roles do not count as hiring under the spec's signal 4. Counting any finance or accounting role (one role posted in several places counted once) would have qualified at least 3 more people in this test. Not changed: the owner kept the spec as it is.
- **Two job sources disagree.** The search's job index and the Find active job openings action gave different answers for 5 companies. Worth a hand check of one or two before trusting either.
- **Start dates are month only.** The start bucket counts from the 15th of the start month, as the spec says.
- **Enrich person reads the latest job.** If a leader also holds a newer side role (a board seat, for example), the company fields could come from that role.
- **Old Week 2 values.** Five people were already in Audiences from the Week 2 import. Where this run had nothing to write (a held record has no role title, for example), their Week 2 value stays. Filtering on 2B Status avoids them.
- **Not sent anywhere.** No sequencer or LinkedIn tool is connected; drafts stay in Audiences.
