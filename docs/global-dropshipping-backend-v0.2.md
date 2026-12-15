# SONU AI backend v0.2 — real-source-only foundation

## Data policy
No sample products, fake suppliers, placeholder inventory, invented delivery estimates, fabricated sales, profit, reviews, or ad metrics are inserted. User-submitted research is always stored as unverified with confidence 0. A record becomes verified only after a future trusted source-verification workflow, not because a client labels it verified.

## Real source adapters included
- Shopify Admin GraphQL API: read-only product retrieval. Requires an existing Shopify store, Admin API token, and the least-privilege `read_products` scope.
- Meta Marketing API Insights: read-only campaign insights. Requires a real Meta app/token/ad account and `ads_read` permission.
- Every live response includes source name, source URL, retrieval timestamp, and record count.
- Missing credentials return HTTP 424. Provider failures return an error; no fake fallback data is generated.

## Endpoints
- `GET /health`
- `GET /api/v1/status`
- `GET /api/v1/integrations/shopify/products?first=50`
- `GET /api/v1/integrations/meta/insights?date_preset=last_30d`
- `POST /api/v1/research` — stores only unverified submissions
- `GET /api/v1/research`
- `POST /api/v1/approvals`
- `GET /api/v1/approvals`
- `POST /api/v1/approvals/{id}/decision`
- `POST /api/v1/workflows/draft`

## What is not connected yet
There is no Shopify store yet, so no Shopify data can be fetched today. Meta is also not connected until the account owner configures the app and grants access. Supplier catalogs, live shipping quotations, global country eligibility, trend data, and payment/tax data are not claimed as integrated. They must each be connected to an actual provider and checked for licensing, coverage, and freshness before being used.

## Safety boundary
This version does not create Shopify products, publish listings, create or launch ads, spend money, contact suppliers/customers, place orders, issue refunds, or change live store settings. Any future external-action integration must be separately implemented with adult account-holder authorization and explicit approval. Do not deploy this development API publicly until authentication, authorization, rate limits, secret management, webhook verification, and security tests are added.

## Local run
From `backend/`: create/activate a virtual environment, install `requirements.txt`, copy `.env.example` to `.env`, set credentials privately when available, and run:
`uvicorn app.main:app --host 127.0.0.1 --port 8000`
