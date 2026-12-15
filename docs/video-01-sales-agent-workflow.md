# Video 01 — Sales Automation Agent Workflow Extraction

## Source
- Uploaded source: `1000137509.mp4`
- Duration: approximately 57.7 seconds
- Visible title card: **“50+ Agents To Automate Sales”**
- Method: visual review of sampled video frames. The phone-screen diagram is small and some individual tool/agent labels are not legible. This document records readable labels and separates project adaptation from source evidence.
- Status: partial visual extraction; audio/transcript not independently transcribed.

## Clearly visible workflow sections
1. **01. Lead Generation** — visible labels include lead generation, databases, search, LinkedIn, Instagram, Facebook, lead lists, company/industry and research-related items.
2. **02. Outreach** — visible labels include email outreach, WhatsApp outreach, outreach agent, inbox, reply handling, qualification and follow-up.
3. **03. Sales Calling** — visible labels include outbound calling, voice AI / TTS / STT, lead qualification, call recording, call review, follow-up calls and calling tools.
4. **04. CRM Operations** — visible labels include lead capture, contact enrichment, deal pipeline/management, meeting scheduler, follow-up tracker, task reminder, customer segmentation, CRM integrations, HubSpot, Pipedrive and Zoho CRM.
5. **Databases & Storage** — shown as a shared infrastructure layer.
6. **Knowledge Layer** — shown as a shared knowledge/information layer.
7. **External Data & Intelligence** — shown as an information input layer.
8. **Analytics & Reporting** — visible labels include sales pipeline, agent performance, conversion rate, revenue tracking, daily/weekly reports and custom insights.

## Source-grounded interpretation
The diagram presents a sales automation system as multiple specialist agents grouped into workflow departments, connected to shared databases, a knowledge layer, external information sources and analytics/reporting. The video title claims 50+ agents, but the sampled frames do not allow a reliable complete count or transcription of all 50+ names. Do not invent missing agent names.

## SONU AI dropshipping adaptation
The following are proposed SONU AI roles inspired by the visible workflow; they are not claimed to be exact labels from the video.

### A. Product and market lead generation
- Product Discovery Agent
- Niche Research Agent
- Country Demand Research Agent
- Competitor & Store Research Agent
- Supplier Discovery Agent
- Supplier Evidence Checker

### B. Outreach and supplier communications
- Supplier Contact Drafting Agent
- Supplier Reply Classification Agent
- Supplier Follow-up Planner
- Supplier Qualification Agent
- Communication History Agent

### C. Sales and customer conversion
- Store Lead Capture Agent
- Customer Inquiry Classification Agent
- Product Recommendation Agent
- Sales Copy Agent
- Customer Support Drafting Agent
- Abandoned-Cart Follow-up Planner

### D. Store and order operations (dropshipping-specific extension)
- Product Listing Agent
- Price and Margin Calculator
- Shipping Route/Delivery Estimate Research Agent
- Order Status Monitor
- Tracking Update Monitor
- Inventory/Availability Monitor
- Returns and Refund Case Organizer

### E. CRM, data and knowledge
- Customer/Contact Record Agent
- Supplier CRM Agent
- Order and Deal Pipeline Agent
- Task and Follow-up Scheduler
- Persistent Data Store
- Knowledge Base/Retrieval Agent
- External Source Collector
- Data Quality and Freshness Checker

### F. Analytics and reporting
- Product Performance Agent
- Sales Funnel/Conversion Reporting Agent
- Revenue and Cost Reporting Agent
- Supplier Reliability Reporting Agent
- Shipping Performance Reporting Agent
- Daily/Weekly Summary Agent

## Architecture requirements for SONU AI
- Keep a permanent, append-only history of research observations and business records; allow corrected/current snapshots without erasing history.
- Store source URL/name, observed value, country/market, captured timestamp, last-verified timestamp, confidence and status for each research record.
- Use explicit statuses such as `verified`, `unverified`, `stale`, and `unavailable`.
- Never fabricate product demand, supplier legitimacy, shipping availability, delivery dates, prices, order states or analytics. If a source is unavailable, show that it is unavailable.
- Agents should pass structured outputs to the orchestrator and log their inputs, outputs, sources and errors.
- Require account-holder approval before external actions such as publishing a listing, sending supplier/customer messages, changing a live store, placing an order, issuing/accepting payments or spending advertising budget.
- Treat voice/calling, mass outreach and customer messaging as draft/approval workflows; no unattended bulk messaging.

## Traceability
- **Directly visible in video:** the eight workflow/infrastructure headings and the readable labels listed above.
- **SONU AI adaptation:** all dropshipping-specific agent names and architecture requirements in the sections above.
- **Not established by this video:** exact names of all 50+ agents, specific platforms/APIs beyond legible labels, supplier/shipping integrations, country coverage, automation implementation, pricing or performance claims.
