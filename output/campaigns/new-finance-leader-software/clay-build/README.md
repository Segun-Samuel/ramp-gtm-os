# Clay build: new finance leader, software

The Week 2 build of [workflow-spec.md](../workflow-spec.md) in Clay, made by following the [Clay build guide](new-finance-leader-software-clay-build-guide.md). It is a test run: nothing is sent.

Week 2B (Clay Workflows and an Audiences segment instead of a workbook) has its own record: [week-2b-workflow.md](week-2b-workflow.md), with its code steps and search query in [week-2b-code/](week-2b-code/).

**Clay workbook (all four tables, view access):** https://app.clay.com/shared-workbook/share_0tp46kbNBuW59dTVQ7x

Finance Leaders table on its own: https://app.clay.com/shared-table/share_0tp45swxBXdBZ9WgVrh

No lead data is kept in this repo: no exports, names or emails. The counts and costs below come from the Clay tables, as reported by the owner on 2026-11-26.

## Tables

| Table | What it does | Credits |
|---|---|---|
| Exclusions & Blocklist | Ramp, its 34 competitors and named Ramp customers, matched on domain (CSV kept locally, not in the repo) | 0 |
| Finance Leaders | One row per person: free Find People search, free checks, Enrich Person, `Still Employed?` (AI), routing, gates, Email 1 lines, email waterfall | 141.7 |
| Companies | One row per domain: Enrich Company, then the ICP check | 73 |
| Finance Jobs | Free job search of the ICP-pass companies, looked up back by domain | 0 |

## Funnel

| Step | Rows | Share of the step before |
|---|---|---|
| Find People search (13 trigger titles, US, 51 to 1,000 employees, software industry labels, started in the last 3 months) | 211 | |
| Imported | 75 | 36% of the search |
| Passed the free checks (title, start date, exclusions) | 73 | 97% |
| Companies, one per domain | 73 | one leader per company |
| Companies passing the ICP check (US HQ, 100 to 999 employees, software label, private) | 54 | 74% |
| Companies passing ICP final (no excluded ERP) | 54 | 100% |
| Leaders who joined from another company | 37 | 69% |
| `Still Employed?` = YES | 37 (0 REVIEW) | 100% |
| `Ready to Contact?` | 36 | 97% |
| Valid work email found | 35 | 97% |
| `Send Ready?` | 35 | 100% |

35 rows are enriched through the whole table, with the signal, a verified email and the AI column. The brief asks for at least 20.

## Cost

| Paid step | Table | Credits | Per row |
|---|---|---|---|
| Enrich Company | Companies | 73 | 1.0 per company (73) |
| Enrich Person | Finance Leaders | 52 | about 1.0 per person at an ICP-final company |
| `Still Employed?` (Use AI) | Finance Leaders | 3.6 | about 0.1 per person (37) |
| Email domain mismatch check | Finance Leaders | 0.3 | |
| Work email waterfall | Finance Leaders | 85.8 | about 2.4 per ready row (36) |
| **Total** | | **214.7** | **about 6.1 per send-ready lead (35)** |

The free steps cost nothing: the people search, the job search, imports, formulas, lookups and Send table data.

## Notes

- The email waterfall is 40% of the spend and runs last, only on ready rows, as the spec asks.
- No company was dropped for its ERP, no leader was marked REVIEW, and no company had two qualifying leaders, so those rules were built but not tested by this sample.
- Volume (INFERRED, from one search): about 211 leaders match the search filters per 3-month window, about 70 a month. If the rest of the funnel holds (35 send-ready from 75 imported), that is roughly 30 send-ready leads a month, at about 6 credits each.
