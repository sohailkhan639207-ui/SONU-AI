# Video 02 — “40 AI Agents Running a Zero Human Company” Extraction

## Source and review method
- Uploaded source: `1000137510.mp4`
- Duration: approximately 92.2 seconds.
- Visible creator/brand mark: ReStructure AI.
- Main title: **40 AI AGENTS RUNNING A ZERO HUMAN COMPANY**.
- Method: visual inspection of sampled frames throughout the video, including enlarged diagram sections.
- Status: diagram text transcribed where legible. Small app/tool icons are not treated as confirmed integrations unless a readable label supports them. Spoken narration has not been independently transcribed.

## 1. Central control layer — “The Brain · AI CEO”
The central brain panel assigns five responsibilities:
1. Weekly goals & tasks
2. Company strategy
3. What matters most today
4. Hands work to the right team
5. The numbers

**SONU AI adaptation:** a Master Orchestrator that receives approved business goals, prioritizes tasks, routes work to specialist agents, checks outcomes and prepares management reports. It must not independently authorize financial or other consequential external actions.

## 2. Four departments and their visible agent roles

### AI CMO — Content & Brand + Ads & Growth
Caption in diagram: “you show up everywhere, and new leads come in while you sleep”.

1. Content Manager
2. Trend Researcher
3. Writer
4. Video Maker
5. Voiceover
6. Publisher
7. Growth Manager
8. Ad Writer
9. Ad Creative
10. Media Buyer
11. Budget Guard
12. Lead Capture

**SONU AI dropshipping mapping**
- Product-page content, product descriptions and brand voice.
- Trend and niche research by country.
- Product demonstration video and voiceover drafts.
- Social/store content calendar and publishing queue.
- Ad copy and creative drafts.
- Campaign performance analysis and lead capture.
- Budget monitoring and campaign recommendations.
- Publishing, media buying and spend changes remain approval-gated.

### AI CRO — Sales & Outreach + Customer Success
Caption in diagram: “no lead goes cold, and customers keep coming back”.

1. Sales Manager
2. Speed Responder
3. Call Booker
4. Voice Agent
5. Follow-Up
6. Proposal Writer
7. Success Manager
8. Onboarding
9. Check-Ins
10. Upsell Spotter
11. Review Requester
12. Win-Back

**SONU AI dropshipping mapping**
- Customer inquiry and lead pipeline management.
- Fast response drafting and inquiry classification.
- Appointment/call scheduling where appropriate.
- Voice support workflow, with consent and human oversight.
- Follow-up reminders and message drafts.
- Supplier/customer proposal and offer drafts.
- Customer onboarding and post-purchase check-ins.
- Product recommendations and repeat-purchase opportunities.
- Review request drafts and inactive-customer recovery plans.
- Do not send bulk or unsolicited messages automatically.

### AI COO — Delivery & Operations + Customer Support
Caption in diagram: “the work gets done and every ticket is answered”.

1. Operations Manager
2. Job Starter
3. Project Tracker
4. Vendor Coordinator
5. Quality Check
6. SOP Writer
7. Support Manager
8. Chat Agent
9. Phone Support
10. Ticket Router
11. Help Center
12. Escalation

**SONU AI dropshipping mapping**
- Workflow/task orchestration and job creation.
- Order lifecycle and fulfilment task tracking.
- Supplier/vendor record coordination.
- Product listing and order data quality checks.
- Standard operating procedure/documentation generation.
- Customer support knowledge base and draft replies.
- Support ticket classification, routing and escalation.
- Shipping/tracking issue monitoring.
- Escalate disputes, refunds, delivery exceptions and unclear cases to an authorized person.

### AI CFO — Billing & Collections + Finance & Analytics
Caption in diagram: “you get paid on time and always know where your money is”.

1. Billing Manager
2. Invoicer
3. Reminder
4. Payment Matcher
5. Refund Desk
6. Subscriptions
7. Finance Manager
8. Bookkeeper
9. Expense Watcher
10. Cash Forecaster
11. Tax Prep
12. Morning Reporter

**SONU AI dropshipping mapping**
- Cost, billing and invoice record organization.
- Draft invoices and payment reminders.
- Reconcile payment records using authorized data.
- Refund/return case preparation and status tracking.
- Subscription/payment plan record tracking if used by the store.
- Bookkeeping categorization and expense monitoring.
- Cash-flow and margin forecasting from real stored records.
- Tax document organization, not tax/legal advice.
- Daily business summary and exception report.
- Payment acceptance, transfers, refunds, tax submissions and financial account changes require authorized account-holder approval.

> **Count note:** The title says “40 AI Agents”, while the visible diagram appears to list 12 roles in each of four departments (48 role labels). This source-count discrepancy is preserved rather than silently reconciled. The role names above are transcribed from the diagram.

## 3. Shared data, knowledge and control infrastructure

### System of Record
A shared record layer is explicitly labelled **SYSTEM OF RECORD** and shows multiple connected business apps. SONU AI should use a durable source of truth for customers, products, suppliers, orders, tasks, messages, payments and audit events.

### Knowledge Layer
Visible knowledge paths:
- `/company`
- `/brand`
- `/offer`
- `/sales`
- `/operations`
- `/finance`
- `/compliance`
- `/reporting`

SONU AI should keep a versioned knowledge base with source, owner, timestamps and access controls. Agents should retrieve only the relevant business knowledge for their tasks.

### Customer database and knowledge index
Visible labels:
- `customers.db` — displayed with an example row count of 1,248.
- `knowledge.db` — displayed with an example of 24 files and 8 folders.

These are illustrative figures shown in the video, not SONU AI data or verified real operating metrics.

### Cost & Errors
A side panel visibly lists:
- usage
- scores
- approvals

SONU AI should track model/API usage and cost, agent quality/evaluation scores, failures and approval events.

### Data & Observability
A separate panel is labelled **DATA & OBSERVABILITY** and shows several analytics/operations platform icons. The exact names of all icon-only tools are not reliably legible. The architecture idea is to centralize operational events, metrics and observability.

## 4. Server boundaries shown in the diagram

### Signal Server
Visible service labels:
- leads
- payments
- tickets

### Content Server
Visible service labels:
- videos
- voice
- ads

### Sales Server
Visible service labels:
- calls
- proposals
- follow-ups

### Agent Server
Visible service labels:
- head
- workflows
- traces

**SONU AI adaptation:** separate service modules or API boundaries for research/lead signals, content generation, sales/support workflow, and agent orchestration/traces. These are architecture groupings in the diagram; the video does not prove any particular backend implementation or API is already connected.

## 5. Human Handoff
The diagram explicitly shows three human-facing handoff groups:
- You (The Boss)
- Customers
- Vendors & Accountant

The boss handoff panel shows collaboration/notification app icons. Customer handoff shows customer communication/CRM icons. Vendor/accountant handoff shows email/accounting app icons. Some icons are not text-labelled, so they should not be treated as a definitive integration list.

**SONU AI rule:** AI can research, draft, classify, recommend and prepare. Require an authorized account-holder to approve live store changes, supplier orders, customer/vendor messages, ad publishing or spend, payments, refunds and other consequential actions.

## 6. “What interrupts the loop” — visible exception triggers
1. Ad Spend Hits Your Cap
2. Ad Makes a Risky Claim
3. Hot Lead Replies
4. Angry Customer
5. Invoice 30 Days Late
6. Weird Payment
7. Refund Over Your Limit
8. Credits Running Low

**SONU AI adaptation:** implement an exception queue with severity, reason, related record, evidence, assigned reviewer, decision and audit history. Pause or hold the relevant workflow when a budget cap, risky claim, unusual payment, high-value refund or low-credit threshold is reached.

## 7. Morning status terminal
The video shows an example command:
`company status --morning`

Example output displayed:
- leads captured: 38
- calls booked: 14
- invoices paid: 27
- tickets answered: 212
- waiting on you: 3
- morning-page.md: 7:00

These are example/demo figures from the video. They are not SONU AI live data and must never be copied into production as real metrics.

**SONU AI adaptation:** generate a daily report from actual database events, showing verified counts, source time window, exceptions, spend/cost, fulfilment issues and approvals waiting. If no data exists, report “not available” rather than inventing numbers.

## 8. Combined SONU AI implementation map

### Orchestration
- Master Operations Orchestrator / AI CEO
- Weekly goal and task planner
- Strategy and priority planner
- Agent router
- Evaluation and quality gate
- Audit/trace logger

### Marketing and growth
- Product and trend researcher
- Content manager and writer
- Product video/voiceover creator
- Ad copy and creative assistant
- Growth analyst
- Lead capture and budget monitor

### Sales and customer success
- Sales pipeline manager
- Inquiry responder/drafter
- Call/meeting scheduler
- Follow-up planner
- Proposal writer
- Customer onboarding/check-in assistant
- Review and win-back planner

### Operations and support
- Operations manager
- Job/task starter
- Project/order tracker
- Supplier/vendor coordinator
- Listing/order quality checker
- SOP and help-center writer
- Support ticket router
- Chat/phone support drafting
- Escalation manager

### Finance and analytics
- Billing and invoice organizer
- Payment reconciliation assistant
- Reminder planner
- Refund case organizer
- Bookkeeping and expense monitor
- Cash-flow/margin analyst
- Tax document organizer
- Morning reporting agent

### Shared platform
- Persistent database and append-only event history
- Versioned knowledge base
- External source registry
- Usage/cost and error monitoring
- Quality/evaluation scores
- Approval queue and human handoff
- Server/API boundaries for signals, content, sales and agents
- Daily status report generated only from real records

## 9. Data integrity and safety rules for SONU AI
- Distinguish video-derived role names from proposed dropshipping adaptations.
- Store source URLs/identifiers, capture timestamps, last-verified timestamps, evidence and confidence for research records.
- Use `verified`, `unverified`, `stale` and `unavailable` states.
- Never present demo counts, sample database sizes or diagram claims as live SONU AI metrics.
- Do not fabricate supplier legitimacy, product demand, shipping availability, prices, delivery estimates, payment status, customer records or campaign results.
- Preserve historical records and log corrections rather than silently overwriting important events.
- Keep credentials in backend secrets/environment configuration; never commit API keys.
- Require explicit authorized human approval for external actions, payments, refunds, ad spend, supplier purchases, public publishing and consequential customer/vendor communication.

## 10. Source limitations
- The source title says 40 agents, but the visible role boxes appear to contain 48 labels (12 per department).
- Some integrations are represented only by icons; icon-only names are not asserted as confirmed.
- The example database sizes and terminal metrics are illustrative content from the video, not verified real-world company data.
- The video does not provide API credentials, implementation code, pricing, legal permissions, supplier/shipping guarantees or proof of actual autonomous operation.
- Spoken audio has not been independently transcribed; this document is based on visible frames.
