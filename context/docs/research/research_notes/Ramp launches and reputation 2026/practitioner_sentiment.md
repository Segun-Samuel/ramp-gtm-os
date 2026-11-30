# Practitioner sentiment about Ramp, 2026 (focus 2026-08-01 to 2026-11-30)

Scope note. This file adds to context/docs/research/customers.md sections 6 and 7 (review-site data and switchers, checked 2026-11-14) and does not repeat them. All checks were made on 2026-11-30. Each finding says how it was read:
- "live page": the page was fetched and read on 2026-11-30.
- "search excerpt": text came from a search-engine summary, and the page itself was not opened or could not be opened.
- "tool paraphrase": the page was fetched, but the fetch tool returned a summary instead of the exact words. Treat these as paraphrase, not quotes.

Access limits that shape this file:
- Reddit could not be read by any tool. Web search returned the error "domains are not accessible to our user agent: ['reddit.com']". A direct request to Reddit's search endpoint returned an HTML page, not results. A second attempt using a browser-style client header was refused by the session's permission system, and no further workaround was tried.
- G2, Capterra and Gartner Peer Insights returned HTTP 403 or were not fetchable. NerdWallet also returned 403.
- No X or LinkedIn posts by finance practitioners about Ramp were found.

As a result, the "word on the street" below comes mostly from review sites (the G2 mirror on AWS Marketplace and Trustpilot), Hacker News, competitor case studies and trade or blog commentary. Sample sizes are small and are stated for each theme.

---

## 1. What practitioners say on Reddit, Hacker News, X and LinkedIn in 2026: recurring praise and complaints

### Takeaway
Reddit, X and LinkedIn practitioner talk could not be collected, so this is a gap, not a finding. Eight Hacker News comments from 2026 are about Ramp the company rather than its product. Commenters see Ramp as the winner against Brex ("eaten Brex's lunch") and as stronger on AI, but none of the eight states a finance role. Secondary sources say Reddit complaints focus on reaching a human in support, card shutdowns after fraud and "bait-and-switch" rewards. That claim is second-hand and unverified.

### Cited Findings
- Hacker News, 8 comments from 2026 about Ramp the finance company, found with the HN Algolia API (query "brex ramp", comments after 2026-01-01). No commenter states a finance role or company size. (Source: https://hn.algolia.com/api/v1/search_by_date?query=brex%20ramp&tags=comment&numericFilters=created_at_i%3E1767225600, live page, checked 2026-11-30)
  - 2026-07-20, thread "Ramp AI Router" (comment 48985113): "the startup neobank that has eaten Brex's lunch as of the last year or two" and "They recently rolled out some quite good cross provider AI spend management tools." (Source: https://news.ycombinator.com/item?id=48985113, via HN Algolia, checked 2026-11-30)
  - 2026-01-22, thread "Capital One to acquire Brex for $5.15B" (comment 46726622): "Ramp has a much more synonymous name, better recognition, and less bad reputation." (Source: https://news.ycombinator.com/item?id=46726622, via HN Algolia, checked 2026-11-30)
  - 2026-01-22, same thread (comment 46725650): "Mercury and Ramp seem to have been chipping away at their leadership position in recent years" (Source: https://news.ycombinator.com/item?id=46725650, via HN Algolia, checked 2026-11-30)
  - 2026-01-22, same thread (comment 46725432): "Brex didn't successfully make the AI pivot like their competitors at Ramp" (Source: https://news.ycombinator.com/item?id=46725432, via HN Algolia, checked 2026-11-30)
  - 2026-11-25, thread "Launch HN: Versine (YC F26)" (comment 50639561): "the virtual cards from Ramp and Brex, let you set a per-card limit by transaction, month or lifetime". The commenter says they build a competing product. (Source: https://news.ycombinator.com/item?id=50639561, via HN Algolia, checked 2026-11-30)
  - 2026-05-08, thread "Ramp in talks to hit $40B+ valuation, 6 months after reaching $32B" (comment 48056822): "Ramp's last public filing suggested ~$150M ARR, which puts them at 265x revenue if that valuation holds." This number is a commenter's claim and conflicts with reported figures: annualised revenue of "more than $1 billion as of November 2025" (Source: https://www.fintechgrowthinsider.com/p/ramp-courts-brex-customers, live page, checked 2026-11-30) and "over $2B" (Ramp, Oct 15, 2026, per CLAUDE.md and context/docs/research/company.md). Do not use it. (Source: https://news.ycombinator.com/item?id=48056822, via HN Algolia, checked 2026-11-30)
- A 2025-08-01 to 2026-11-30 HN comment search for "ramp expense" found no comments about Ramp the company. Every hit was about RAM, "ramp up" or similar. (Source: https://hn.algolia.com/api/v1/search_by_date?query=ramp%20expense&tags=comment&numericFilters=created_at_i%3E1754006400, live page, checked 2026-11-30; only the first 100,000 of 158,994 characters were read)
- Search summaries pointed to HN user comments calling Ramp's web interface "absolute trash" and its reimbursements "error-prone", plus a thread titled "ramp.com is a credit card/expense platform that surely loses money..." (item 46661034). The comments were not opened, and their dates and exact wording are not verified. (Source: https://news.ycombinator.com/item?id=46661034, search excerpt, checked 2026-11-30)
- NerdWallet's Ramp card review reportedly says that "getting a person on the phone" is a frequent complaint on Reddit and Trustpilot, and that customers "have complained of Ramp's 'bait-and-switch' rewards strategy on Reddit and other forums". The page returned HTTP 403, so these lines are not verified. (Source: https://www.nerdwallet.com/business/credit-cards/reviews/ramp-card, search excerpt, checked 2026-11-30)
- The same search summary says Reddit threads describe "slow, bot-driven support and card shutdowns after fraud, especially when the problem is urgent". It does not link to any Reddit thread. (Source: search summary that cited https://www.nerdwallet.com/business/credit-cards/reviews/ramp-card and https://walletgrower.com/blog/ramp-review-2026, search excerpt, checked 2026-11-30)
- WalletGrower says the cashback rate "is set by Ramp and not clearly disclosed by tier" and that limits "can swing with cash balances, which hurts eCommerce businesses". This is a blog, not a practitioner. (Source: https://walletgrower.com/blog/ramp-review-2026, search excerpt, checked 2026-11-30)
- Newsletters: no Ramp pieces from Mostly Metrics, CFO Secrets or The Finance Leader were found. The search returned Ramp's own CFO and controller guides and a third-party roundup instead. (Source: search for those publication names, checked 2026-11-30)
- The Finance Chiefs roundup (undated third-party listicle) says Ramp's business model "is built around helping customers reduce unnecessary spending" rather than earning more as spend grows, and notes that the core platform is free and funded by interchange. (Source: https://thefinancechiefs.com/best-spend-management-platforms-cfos-recommend/, search excerpt, checked 2026-11-30)

### Inferences
- INFERRED: Among technical founders on HN, Ramp's 2026 reputation is about momentum against Brex and AI capability, not product complaints. The Capital One and Brex deal (January 2026) is what prompted most of that talk.
- INFERRED: The "support is hard to reach" theme appears on Trustpilot (see section 2), and secondary sources say it also appears on Reddit. Messaging that leans on "best support" claims could meet scepticism from people who read these threads.
- INFERRED: The HN comment about AI spend management tools, together with Ramp's July 2026 AI token spend product (section 3), is the most relevant practitioner signal for AI-company finance leaders. It is still a single comment.

### Gaps
- Reddit (r/Accounting, r/FPandA, r/CFO, r/startups, r/SaaS, r/smallbusiness): Not found. No tool could read reddit.com.
- X and LinkedIn practitioner posts about Ramp in 2026: Not found.
- Mostly Metrics, CFO Secrets and The Finance Leader commentary on Ramp: Not found.
- Practitioner podcasts with show notes about Ramp: not searched, because the tool budget ran out.

---

## 2. Newest reviews on G2, Capterra, Trustpilot, TrustRadius and Gartner (Aug to Nov 2026): ratings, counts and theme shifts

### Takeaway
Ratings have barely moved since 2026-11-14. The G2 mirror shows 4.8 from 2,585 ratings, up from 2,573, and Trustpilot shows 2.6 from 232 reviews, down from 2.7 from 230. Of the ten newest G2 reviews (Nov 13 to 27), six list no dislike. Two praise the AI, and the complaints are minor: contract management, reporting flexibility, accounting-sync set-up, NetSuite being favoured over Sage Intacct, and card autonomy. On Trustpilot, none of the nine 1-star reviews posted from Sep 22 to Nov 17 comes from an identifiable paying user of the product. They come from vendors waiting to be paid, applicants, prospects or unclear reviewers. One prospect complained about repeated sales emails.

### Cited Findings
G2 (via the AWS Marketplace mirror, which shows only G2 reviews)
- Rating 4.8 out of 5 from 2,585 ratings; 5-star 89%, 4-star 8%, 3-star 1%, 2-star 1%, 1-star 1%. On 2026-11-14 it was 4.8 from 2,573 (customers.md 6.1). (Source: https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-idnjoeeqhyenq, live page, checked 2026-11-30)
- A G2 page snapshot gives rating_value 4.8 and review_count 2,490, with a modification date of August 9, 2026. (Source: https://www.g2.com/products/ramp-financial-ramp/reviews, search excerpt, checked 2026-11-30)
- The ten newest reviews, verbatim, under 20 words each. Reviewer names are left out. Industry is given where the page shows it; no company size was shown. (Source: https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-idnjoeeqhyenq, live page, checked 2026-11-30)
  - Nov 27, 2026 (Information Technology and Services), "Easy-to-Use Purchasing with Simple Record-Keeping". Like: "I like that Ramp is easy to use and easy to keep records with." Dislike: "Nothing, it works great."
  - Nov 25, 2026, "Easy Ticket Entry That Keeps Expenses Organized". Like: "It's easy to add tickets, which helps me keep track of my expenses." No dislikes.
  - Nov 23, 2026, "Intuitive AI, Great UI, and Seamless Teams + Sage Integration". Like: "The AI is intuitive, especially in how it applies our accounting and expense policies." Dislike: "My only dislike is that it seems to prioritize Net Suite over Sage Intacct when it comes to updates."
  - Nov 20, 2026, "AI-Powered Expense Management That Saves Time". Like: "I like how Ramp's AI takes care of a lot of monotonous expense tasks for me." Dislike: "I don't have as much autonomy managing my boss's card as I did with our previous tool." Tool paraphrase of the rest: the reviewer mentions a verification-code step for a manager's card, a delayed physical card and cards being blocked if receipts are not submitted within 72 hours.
  - Nov 19, 2026, "Fast, Effortless Reimbursements with Mobile Receipt Capture". Like: "I use Ramp for reimbursements, and it lets me get reimbursed super quickly." Dislike: "None:)"
  - Nov 19, 2026, "Easy-to-Use Expense Management with Strong Integrations, but Weak Contract Tools". Like: "Ramp is easy to use, and the integrations are really good." and "Support is very helpful, and I can usually debug things immediately." Dislike: "The contracts management part of Ramp feels a little weak" (trimmed). Tool paraphrase: the reviewer prefers Ramp to Expensify.
  - Nov 19, 2026 (Transportation/Trucking/Railroad), "Effortless Expense Reimbursements with Fast, Automated Processing". Like: "I like that Ramp does most of the work for me." Dislike: "Have not noticed anything I don't like yet."
  - Nov 19, 2026, "Perfect for Managing Employee Spend Cards with Best-in-Class Receipt Capture". Like: "The receipt capture is by far its best attribute." Dislike: "Ramp is not always as intuitive as the makers would have you believe."
  - Nov 17, 2026 (reviewer writes "As IT"), "Easy for Employees, Powerful API Integrations". Like: "Ramp is easy for employees to use: receipts match card charges automatically, and approvals are quick from the phone." Dislike: "Reporting could be more flexible; custom reports for construction jobs and cost codes take extra work." Tool paraphrase: the reviewer also says accounting sync settings "can be confusing" and notes some API limits.
  - Nov 13, 2026, "Convenient Company Travel and Easy Expense Tracking". Like: "very convenient for company travel." Dislike: "if you do not get a receipt it makes things difficult to process"
- Older mirror pages could not be read, because the "?page=" parameter returned page 1 each time. G2 reviews from Aug 1 to Nov 12 were therefore not sampled in this pass. (Source: https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-idnjoeeqhyenq?page=6 and ?page=12, live page, checked 2026-11-30)

Capterra
- A reviews page dated September 29, 2026 shows 4.9 from 225 reviews; the main product page shows 4.9 from 223. The live page could not be fetched. (Source: https://www.capterra.com/p/207081/x/reviews/ and https://capterra.com/p/207081/Ramp/, search excerpt, checked 2026-11-30)

Trustpilot
- TrustScore 2.6 (the star graphic shows 2.5) from 232 reviews, 67 of them in the last 12 months. Star split: 5-star 61%, 4-star under 1%, 3-star 2%, 2-star 3%, 1-star 34%. On 2026-11-14 it was 2.7 from 230 reviews (65 in the last 12 months). (Source: https://www.trustpilot.com/review/ramp.com?sort=recency, live page, checked 2026-11-30)
- 21 of the 24 reviews shown are dated Sep 22 to Nov 17, 2026: eleven 5-star, one 2-star and nine 1-star. Eight of the eleven 5-star reviews are dated Oct 24 to Nov 10, and seven of those are dated Nov 6. Review text came back as tool paraphrase, not verbatim. (Source: https://www.trustpilot.com/review/ramp.com?sort=recency, tool paraphrase, checked 2026-11-30)
  - 1-star reviews by the reviewer's stated position:
    - Vendors or payees paid through Ramp (Sep 22, Sep 25, Nov 3). Sep 25: payments "often about 30 days late, despite a stated 10-day policy". Nov 3: invoices cannot be voided or deleted.
    - Applicants (Oct 21: refused after failed verification; Oct 29: a promised gift after a sales demo was not received).
    - A UK prospect (Nov 17): "repeated, aggressive sales emails after saying they weren't looking to switch".
    - Unclear (Nov 13: data-deletion requests went unconfirmed; Nov 6, GB: conflicting settlement dates on an invoice; Oct 27, IN: may not refer to Ramp).
  - 2-star (Sep 15, 2026, customer): customer service has declined, and how-to emails do not fix issues.
  - 3-star (Jul 31, 2026, just outside the window): the reviewer prefers Brex but says Ramp "does the job"; customer service is weak.
  - 5-star themes:
    - Ease of use and navigation (Nov 6 and Nov 10).
    - The AI assistant (Oct 29) and AI receipt matching for invoices (Nov 6).
    - Virtual cards for travel (Nov 7).
    - Excellent customer service (Nov 6), and fast, knowledgeable support with a "steep learning curve" (Oct 24).
    - A GB customer (Nov 5) welcomes UK availability and calls Ramp the best software they have used, "for a 500-person UK tech company" (tool paraphrase).

TrustRadius and Gartner Peer Insights
- TrustRadius: not re-read on 2026-11-30. On 2026-11-14 the newest listed review was dated April 25, 2026 (customers.md 6.6), so no Aug to Nov reviews were listed there.
- Gartner Peer Insights returned HTTP 403 on 2026-11-30. The last verified figure is 4.5 from 178 ratings (2026-11-14, customers.md 6.3). The only in-window Gartner reviews known are the Aug 26, 2026 Controller review (3.0, "integration is difficult") and the Oct 26, 2026 Manager review, both already in customers.md. (Source: https://www.gartner.com/reviews/market/expense-management-software/vendor/ramp/product/ramp-388364686, HTTP 403, checked 2026-11-30)

### Inferences
- INFERRED: Product sentiment from users on G2 stays high and steady. The newest complaints concern depth (contracts, custom reporting, sync set-up, ERP priority), not reliability. This differs from the late-October items in customers.md (memo errors, sign-in friction, card wear), which do not recur in the ten newest reviews. Ten reviews is too small to call this a shift.
- INFERRED: Trustpilot's low score comes mainly from people at the edges of the product: vendors waiting for Ramp Bill Pay payments, declined applicants and prospects. It does not come from finance teams using the platform. This rests on the fetch tool's reading of each reviewer's position across 9 one-star reviews.
- INFERRED: Seven 5-star Trustpilot reviews on a single day (Nov 6, 2026) may point to a review drive. That could not be verified. On 2026-11-14 the page said Ramp had not recently invited reviews; that text was not re-checked.
- INFERRED, relevant to outbound: one Nov 17, 2026 Trustpilot review complains about Ramp's own aggressive sales emails. A single review is not a trend, but cold emails to new CFOs should not read as repeated, pushy follow-ups.
- INFERRED: The Nov 23 G2 comment that NetSuite gets updates ahead of Sage Intacct suggests Ramp's ERP work leans toward NetSuite, which suits mid-size software companies. Only one review supports this.

### Gaps
- G2 reviews dated Aug 1 to Nov 12, 2026: not sampled, because the mirror's pagination could not be reached and G2 itself is blocked.
- Exact G2 review count on g2.com today: Not found. The mirror shows 2,585, the last dated G2 snapshot shows 2,490 (Aug 9, 2026), and the two may count differently.
- Capterra reviews from October and November 2026: Not found.
- Gartner Peer Insights count as of 2026-11-30: Not found (HTTP 403).
- Verbatim Trustpilot wording: the tool returned paraphrase only. Re-read with crawl4ai if exact quotes are needed. Note that Trustpilot blocked crawl4ai and agent-browser on 2026-11-14, but a plain fetch worked on 2026-11-14 and 2026-11-30.
- Reviewer company size: shown on none of the ten newest G2 reviews in the mirror.

---

## 3. How users rate Ramp's AI features (Accounting Agent, auto-coding, policy agent, procurement agents) in practice

### Takeaway
Users who mention the AI in late-2026 reviews are mostly positive. They like auto-categorising, memo suggestions, pulling receipts from email and policy application. There are also a few named errors: wrong memos (Oct 28) and auto-coding that is hard to switch off (Gartner, 2026). The accuracy figures in circulation (Accounting Agent "over 90%", "98%" on items ready to sync, Policy Agent "99%" and "65%+ of approvals") are all Ramp's own claims. Commentators point out that the 98% figure covers only the subset the agent is already confident about. No independent accuracy test was found, and no user review of the procurement agents was found.

### Cited Findings
User voice (reviews)
- "The AI is intuitive, especially in how it applies our accounting and expense policies." (G2 via mirror, Nov 23, 2026; the same reviewer uses Sage Intacct) (Source: https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-idnjoeeqhyenq, live page, checked 2026-11-30)
- "I like how Ramp's AI takes care of a lot of monotonous expense tasks for me." (G2 via mirror, Nov 20, 2026). Tool paraphrase: the reviewer credits the AI with pulling receipts from email, suggesting memos and grouping expenses into categories and funds. They note that cards are blocked if receipts are not submitted within 72 hours. (Source: https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-idnjoeeqhyenq, live page, checked 2026-11-30)
- Trustpilot 5-star reviews: one likes "the AI assistant" (Oct 29, 2026), and one says "AI receipt matching" made handling invoices easier (Nov 6, 2026). (Source: https://www.trustpilot.com/review/ramp.com?sort=recency, tool paraphrase, checked 2026-11-30)
- Earlier in-window user voice, already recorded in customers.md 6.1 and 6.3 and not re-collected here: "Sometimes I think Ramp will submit a memo on its own that's wrong, or the suggested memos are off." (G2, Oct 28, 2026); "The AI intelligence is phenomenal and hasn't messed up a single transaction since I started using the product." (G2, Oct 29, 2026); "The receipt automatic coding is becoming a huge pain trying to figure out how to make it stop auto clearing and auto coding." (Gartner Likes & Dislikes box, undated).

Ramp's claims and commentary on them
- Accounting Agent: Ramp reports "up to 3.5x more auto-coding than legacy tools" and coding accuracy "above 90%". It reports "98% accuracy" when it marks a transaction "ready to sync" to an ERP, and says customers see "70% fewer corrections within the first month as Ramp learns their accounting logic." These are vendor claims. The PR Newswire release carries a correction note saying the original version contained incorrect information "introduced by PR Newswire during transmission". (Source: https://www.prnewswire.com/news-releases/ramp-launches-accounting-agent-to-automate-bookkeeping-with-real-time-close-302686214.html and https://ramp.com/blog/ramp-agents-announcement, search excerpt, checked 2026-11-30)
- Critical readings, reported in a search summary that did not tie each line to one URL. Candidate sources: https://pulse.adyog.com/insights/choosing-a-frontier-model-was-not-enough-to-build-ramp-s-accounting-ag ; https://provenlabs.ai/journal/ramp-accounting-agent-bookkeeping-automation-2026-06-20 (dated 2026-06-20) ; https://beancount.io/blog/2026/09/13/ramp-accounting-agent-real-time-close-auto-code-transactions-bookkeeping-guide (dated 2026-09-13) ; https://gravity.fast/blog/ramp-ai-agent/ (search excerpt, checked 2026-11-30)
  - The 98% figure is accuracy "on items it marks ready to sync", a subset the agent was already confident about. Buyers should ask for the coverage rate as well as accuracy.
  - "Ninety percent coding accuracy sounds impressive until you flip it around: roughly one transaction in ten still needs a correction."
  - Ryan Stevens of Ramp is cited as saying the accounting agent needed "four to six months of eval work before launch". INFERRED: this is likely from the pulse.adyog.com piece, given its title. The same piece reportedly says partial-credit accuracy scoring can hide failures.
  - A trade article says "The real test will be longitudinal performance data" over months and on exceptions.
- Policy Agent (launched July 2025 as "agents for controllers"): starts in "review-only mode by default, so you can build trust before enabling auto-approval"; links its reasoning to sections of the customer's expense policy; admins can require human review on every expense above a threshold (example given: $50). Ramp reports it "now handles more than 65% of expense approvals autonomously" (so about 35% still go to a human, per a secondary source), catches "7x more out-of-policy spend than rules-based AI" with "99% accuracy" on in-policy calls. Launch-era figures differ (15x more out-of-policy spend; 10 to 15% escalated to humans). All of these are Ramp's figures. (Source: https://ramp.com/blog/ai-agents-finance, https://engineering.ramp.com/post/how-to-build-agents-users-can-trust and https://www.prnewswire.com/news-releases/ramp-introduces-ai-agents-to-automate-finance-operations-302502154.html, search excerpt, checked 2026-11-30)
- AI token spend management (July 2026): a dashboard that combines spend with AI providers including Anthropic, OpenAI, Gemini and Cursor. Ramp cites an AngelList controller who found a prompt-caching issue costing about $10,000 a month. This anecdote was supplied by Ramp. (Source: https://cfotech.news/story/ramp-launches-ai-token-spend-tool-for-finance-teams, search excerpt, checked 2026-11-30). An HN commenter called these "quite good cross provider AI spend management tools" (Jul 20, 2026; Source: https://news.ycombinator.com/item?id=48985113, checked 2026-11-30).

### Inferences
- INFERRED: Reviews talk about "the AI" in general terms. They rarely name the Accounting Agent or Policy Agent, so a user's praise cannot be tied to a specific agent.
- INFERRED: For a newly hired CFO, the credible angle is the human-review controls (review-only mode, thresholds) and the request for coverage rate. Headline accuracy figures carry less weight, because practitioners and commentators already discount the 98% number.
- INFERRED: The two error themes on record (wrong memos; auto-coding that is hard to stop) both concern the AI acting when the user did not want it to. "You stay in control" is the likely objection to plan for.

### Gaps
- Independent accuracy test or audit of the Accounting Agent or Policy Agent: Not found.
- User reviews of the procurement agents (intake, PO, vendor agents): Not found.
- Controller or CFO posts on LinkedIn or X about the Accounting Agent in practice: Not found.
- The Accounting Agent launch date was not verified in this pass. The PR Newswire release number is 302686214, but its date was not read.

---

## 4. Switching to or away from Ramp (Brex, Expensify, Concur, BILL/Divvy, Navan, Amex, Mercury, Rippling)

### Takeaway
The main 2026 switching story is Capital One's purchase of Brex for $5.15B, announced in January 2026. Practitioners and commentators expect Brex customers to reconsider their stack, but no count of actual departures was found outside Ramp's own "4,200+" claim. Reasons for switching away from Ramp come only from Brex's marketing, and Brex chooses those customers. They cite weeks-long support waits, a card-first design without deep spend management, and no combined banking. No practitioner account in the Aug to Nov window gives how long a switch took.

### Cited Findings
- HN thread "Capital One to acquire Brex for $5.15B": comments dated 2026-01-22 and 2026-01-28. (Source: https://hn.algolia.com/api/v1/search_by_date?query=brex%20ramp&tags=comment&numericFilters=created_at_i%3E1767225600, live page, checked 2026-11-30)
- Closing date: a search summary says the deal closed on April 7, 2026. A January 27, 2026 article said it was expected to close in mid-2026. Another source says Capital One had not changed existing Brex accounts and that neither company had announced changes. The close date is not verified against a primary source. (Source: https://www.fintechgrowthinsider.com/p/ramp-courts-brex-customers, live page; https://citeables.com/article/brex-capital-one-acquisition-what-changes-for-existing-customers, search excerpt; checked 2026-11-30)
- Fintech Growth Insider (Jan 27, 2026): Ramp's director of engineering, Leo Mehr, called the acquisition a "generational opportunity" for Ramp and said bank integration can slow product development. Tropic's co-founder and COO, Justin Etkin, said signs of Brex's decline were visible as early as Q2 2023, citing "promises that didn't meet reality". Tropic attributes 2025 Brex churn to its Empower platform "launching too early", with users switching to Ramp. No switcher count is given. (Source: https://www.fintechgrowthinsider.com/p/ramp-courts-brex-customers, live page, checked 2026-11-30)
- Forbes commentary (Jan 22, 2026) argues that Brex customers chose a fintech to avoid a bank, and asks how many will leave once it is part of one. This is speculation, not measured churn. (Source: https://www.forbes.com/sites/ronshevlin/2026/01/22/capital-one-acquires-brex-a-5-billion-bargain-or-mistake/, search excerpt, checked 2026-11-30)
- Capital One's CEO Richard Fairbank described a "very targeted and measured" approach to integration on the third-quarter call. (Source: search summary citing https://citeables.com/article/brex-capital-one-acquisition-what-changes-for-existing-customers, search excerpt, checked 2026-11-30)
- Away from Ramp to Brex: the Brex page "Customers who switched from Ramp to Brex" has no date, mentions Capital One's "$950 million investment in Brex" and lists four companies (Source: https://www.brex.com/journal/customers-who-switched-from-ramp-to-brex.md, live page, checked 2026-11-30):
  - Landry/French Construction: section heading "Ramp customer service left them waiting weeks". The CFO lost access to the Ramp account and waited three weeks to regain it (tool paraphrase).
  - Numeral (sales tax and VAT compliance software, 2,000+ business customers, $60M+ raised, headcount not stated): Hudson Bova, Head of Finance (also listed as VP of Finance): "Ramp felt designed around card management but not really spend management". Tool paraphrase of the page: Numeral lacked sophisticated approval chains, department-level spend visibility and deep ERP and HRIS integrations, kept banking with a separate provider, and spent 10 to 12 hours on month-end close. The headline claims an 80% cut in close time after the switch. Switch duration: not stated. (Source: https://www.brex.com/resources/customer/numeral, live page, checked 2026-11-30)
  - Chargeback (left Mercury and Ramp): Zach Shakked, co-founder and co-CEO: "The lack of a combined banking and credit card system was a killer for us," and "We couldn't get that with Ramp." On setup: "Setup was so easy, I barely remember doing it."
  - Superhuman: no explicit reason. Ramp cards for stipends were one of "Four separate tools" that "left Superhuman without real-time visibility".
- G2 reviewers in the window: one Nov 19, 2026 reviewer prefers Ramp to Expensify (tool paraphrase). One Nov 20, 2026 reviewer had more card autonomy with "our previous tool", which is not named (verbatim above). (Source: https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-idnjoeeqhyenq, checked 2026-11-30)
- Trustpilot, Jul 31, 2026 (3-star, just before the window): the reviewer prefers Brex, but says Ramp "does the job" (tool paraphrase). (Source: https://www.trustpilot.com/review/ramp.com?sort=recency, checked 2026-11-30)
- Ramp's Brex-switcher roundup is dated April 17, 2026 (search result title). The "4,200+" figure is already in customers.md 7. (Source: https://ramp.com/blog/customers-who-switched-from-brex-to-ramp, search excerpt, checked 2026-11-30)

### Inferences
- INFERRED: For finance leaders who arrive at a Brex shop in late 2026, the open question is what bank ownership means for roadmap, support and pricing. Ramp's own staff frame it that way ("generational opportunity"), and Forbes and HN commentary agree. No practitioner was found saying they had already left Brex because of the deal.
- INFERRED: The reasons in Brex's "left Ramp" stories (support delays, card-first rather than spend management, no banking) are competitor-selected. Still, they match two Trustpilot themes (support, account access) and the "integration is difficult" theme in customers.md. A mid-size software CFO may raise them as objections.
- INFERRED: Ramp's banking and treasury push (see the startups page in customers.md 5.1) answers the Chargeback objection about combined banking. This was not tested against practitioner talk.

### Gaps
- Number of Brex customers who left after the Capital One deal: Not found from any independent source.
- Practitioner accounts (Reddit, LinkedIn) of switching in Aug to Nov 2026, with time to switch: Not found.
- Switches to or from Navan, Rippling, Amex, BILL/Divvy or Concur in practitioner talk during the window: Not found.
- Dates of the Brex "switched from Ramp" stories: not shown on the pages.

---

## 5. Pain points that matter to a mid-size software company

### Takeaway
The friction points with the most evidence for a 100 to 999 employee software company are these.
- ERP sync set-up and errors. Ramp's own help centre has a long list of NetSuite error articles, and late-2026 reviewers call the sync settings confusing and say Sage Intacct lags NetSuite.
- Reporting that is hard to customise.
- Support that is hard to reach when something urgent breaks.
- Credit limits tied to linked cash balances.
- Plus pricing at $15 per user per month (monthly) or $12 (annual), plus an unpublished platform fee, with one review claiming a 25% rise.
Evidence on multi-entity problems or 2026 account freezes was thin or not found.

### Cited Findings
ERP and NetSuite sync
- Ramp's help centre has separate troubleshooting articles for many NetSuite sync errors. They cover expired or revoked tokens and locked integration users (INVALID_LOGIN_ATTEMPT), duplicate vendor names, inactive vendors, required fields such as Department, Primary Subsidiary and Location, API rate limits (SSS_REQUEST_LIMIT_EXCEEDED, with advice to sync smaller batches), cashback and statement-payment records needing extra information, and PO-matched bills that will not sync until items are marked received. (Source: https://support.ramp.com/netsuite-sync-error-invalid-login-attempt, https://support.ramp.com/netsuite-sync-error-sss-request-limit-exceeded, https://support.ramp.com/netsuite-sync-error-please-enter-values-for-primary-subsidiary, https://support.ramp.com/hc/en-us/articles/32750883305363-Syncing-POs-and-matched-bills-troubleshooting-guide-NetSuite-only, search excerpt, checked 2026-11-30)
- "My only dislike is that it seems to prioritize Net Suite over Sage Intacct when it comes to updates." (G2 via mirror, Nov 23, 2026) (Source: https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-idnjoeeqhyenq, checked 2026-11-30)
- Nov 17, 2026 G2 reviewer: accounting sync settings "can be confusing" (tool paraphrase), and "Reporting could be more flexible; custom reports for construction jobs and cost codes take extra work." (verbatim) (Source: same, checked 2026-11-30)
- Earlier in-window evidence already in customers.md 6.3: a Gartner reviewer (Controller, under USD 50M revenue, Retail, 3.0, Aug 26, 2026) titled "integration is difficult".

Multi-entity
- No practitioner comment on multi-entity in the window was found.

Card declines, limits and account freezes
- Limits follow the balance of the linked bank account, and Ramp "may reduce your credit limit automatically" if the balance falls for months. One 2026 review says the minimum US bank balance to qualify dropped from $75,000 to $25,000. These are third-party review blogs and the claims are not verified. (Source: https://www.nav.com/business-credit-card/reviews/ramp-card-review/ and https://www.slash.com/blog/minimum-cash-to-qualify-for-a-card, search excerpt, checked 2026-11-30; Slash is a competitor)
- A founder account quoted on a blog, dated 2024 and outside the window, says all Ramp cards were frozen even though the founder was "auto-paying early" and "only at 50% of our credit limit". No 2026 first-hand freeze report was found. (Source: search summary citing https://efficient.app/apps/ramp and others, search excerpt, checked 2026-11-30)
- Policy-driven card locks: a Nov 20, 2026 G2 reviewer says cards are blocked if receipts are not submitted within 72 hours (tool paraphrase). (Source: https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-idnjoeeqhyenq, checked 2026-11-30)
- Trustpilot, Oct 21, 2026 (applicant): refused after failed verification, without a chance to submit documents (tool paraphrase). (Source: https://www.trustpilot.com/review/ramp.com?sort=recency, checked 2026-11-30)

Support quality
- Negative:
  - Trustpilot, Sep 15, 2026 (2-star, customer): service has declined, and how-to emails do not fix issues (tool paraphrase).
  - Trustpilot, Jul 31, 2026 (3-star): customer service is weak (tool paraphrase).
  - Brex's Landry/French story: a three-week wait to regain account access (competitor-selected).
  (Sources: https://www.trustpilot.com/review/ramp.com?sort=recency and https://www.brex.com/journal/customers-who-switched-from-ramp-to-brex.md, checked 2026-11-30)
- Positive:
  - G2, Nov 19, 2026: "Support is very helpful, and I can usually debug things immediately."
  - Trustpilot, Oct 24, 2026: fast, knowledgeable support (tool paraphrase).
  - Trustpilot, Nov 6, 2026: excellent customer service (tool paraphrase).
  (Sources: https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-idnjoeeqhyenq and https://www.trustpilot.com/review/ramp.com?sort=recency, checked 2026-11-30)

Implementation time
- Trustpilot, Feb 4, 2026 (2-star, customer, outside the window): onboarding was poor, and the success manager offered only two meetings (tool paraphrase). Trustpilot, Oct 24, 2026 (5-star): a "steep learning curve" (tool paraphrase). (Source: https://www.trustpilot.com/review/ramp.com?sort=recency, checked 2026-11-30)
- In-window G2 reviewers describe quick set-up (Nov 19 and Nov 27, 2026, tool paraphrase). (Source: https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-idnjoeeqhyenq, checked 2026-11-30)

Price of paid plans
- Ramp Plus: $15 per user per month billed monthly, or $12 billed annually, with no change found from April to July 2026 (page "Verified 1 August 2026"). The same page's FAQ says Plus moved "from a $12/user/mo flat rate to a $12–15/user/mo range based on contract length" in early 2026, which contradicts its own tracker. Enterprise is "Custom". (Source: https://saaspare.org/pages/ramp-pricing-2026-plans-costs-what-you-actually-pay, live page, checked 2026-11-30)
- Plus carries a platform fee based on team size, and Ramp does not publish the amount. (Source: https://www.corpay.com/resources/blog/ramp-pricing and https://expenditure.ai/ramp-pricing, search excerpt, checked 2026-11-30; Corpay is a competitor)
- A G2 review on the pricing page reportedly says "a 25% jump in user pricing over the last year" makes ROI disappear for a public-sector buyer. Another reviewer complains about paying for "seasonal employees that hardly ever use it, and they're counted anyway". These are single reviews, and neither was verified on the live page. (Source: https://www.g2.com/products/ramp-financial-ramp/pricing, search excerpt, checked 2026-11-30)
- One review says NetSuite and Sage Intacct sync, advanced roles and audit logs sit on Plus. (Source: search summary of the pricing pages above, search excerpt, checked 2026-11-30; not verified against ramp.com/pricing)
- Bill Pay fees of $0.59 per ACH and $1.99 per check "effective June 2026" (WalletGrower). The SaaSpare tracker could not verify May 2026 reports of Bill Pay fee changes. This is unresolved. (Source: https://walletgrower.com/blog/ramp-review-2026, search excerpt; https://saaspare.org/pages/ramp-pricing-2026-plans-costs-what-you-actually-pay, live page; checked 2026-11-30)

### Inferences
- INFERRED: For a mid-size software company on NetSuite, the realistic objection is not "does it sync" but "how much sync upkeep will my team do". The number of NetSuite error articles shows that subsidiaries, departments, vendor duplicates and API limits come up often enough for Ramp to document each one.
- INFERRED: Because ERP sync sits on Plus, a 100 to 999 employee company would likely need Plus. At $12 to $15 per user per month plus a platform fee, cost is a real line in the budget, unlike the "free" positioning. Per-seat cost for occasional users is the specific complaint on record.
- INFERRED: A credit limit tied to cash balance matters most to venture-backed software companies that are burning cash between rounds. The evidence is from review blogs, not from 2026 practitioners.

### Gaps
- Multi-entity complaints or praise from practitioners in 2026: Not found.
- First-hand 2026 reports of card declines, limit cuts or account freezes: Not found.
- Ramp's current official Plus price and platform fee on ramp.com/pricing: not checked in this pass. Other researchers may cover it.
- Typical implementation time reported by mid-size users in 2026: Not found. Only Ramp-published switcher quotes exist (customers.md 7).
- The "25% jump" G2 review: date, reviewer role and size Not found (G2 blocked).
