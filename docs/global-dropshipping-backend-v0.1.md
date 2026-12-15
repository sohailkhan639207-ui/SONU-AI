# SONU AI — Global Dropshipping Backend v0.1

## Setup decision
- Shopify store: not created yet.
- Target: global, limited to countries where product, payment, shipping, and legal availability can be verified.
- Backend: Python + FastAPI + LangGraph.
- Persistence: local SQLite for the first development milestone.

## Included
- FastAPI health and integration-status endpoints.
- Evidence-backed research record creation and filtering.
- Verification states: verified, unverified, stale, unavailable.
- Approval request queue and decision recording.
- LangGraph research-to-draft workflow, with a fallback if LangGraph is unavailable.
- Shopify and Meta credential readiness indicators.
- No live publishing, ad creation, spending, checkout, refunds, supplier orders, or customer messages are executed.

## API endpoints
- GET /health
- GET /api/v1/status
- POST /api/v1/research
- GET /api/v1/research?market=US&record_type=product
- POST /api/v1/approvals
- GET /api/v1/approvals?status=pending
- POST /api/v1/approvals/{id}/decision
- POST /api/v1/workflows/draft?task=...&market=GLOBAL

Interactive API docs are at /docs while the server runs.

## Run in Termux or desktop
1. Change directory to backend.
2. Create and activate a Python virtual environment.
3. Install dependencies from requirements.txt.
4. Copy .env.example to .env and keep real credentials private.
5. Start with: uvicorn app.main:app --host 127.0.0.1 --port 8000

## Next stages
1. Create the Shopify store and choose its permanent domain.
2. Configure a Shopify custom app with minimum required scopes; begin with read-only access.
3. Implement OAuth/token handling and webhook signature verification before store mutations.
4. Connect Meta in read-only mode first; then prepare campaign drafts and insights.
5. Build a country capability matrix for payment, shipping, taxes, currencies, and product restrictions.
6. Add verified supplier/shipping integrations.
7. Add authentication, role permissions, rate limits, tests, secret manager, and production PostgreSQL.

## Integrity and approvals
Never fabricate products, suppliers, inventory, delivery dates, orders, sales, revenue, profit, reviews, or ad metrics. Research records must retain source, capture time, market, evidence summary, confidence, and verification status. A recorded approval decision is not an executed external action. Live publishing, ad spend, supplier/customer contact, supplier orders, refunds, payments, and financial/legal submissions require explicit account-holder approval.
