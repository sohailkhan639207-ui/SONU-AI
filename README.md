# SONU AI

SONU AI is a dropshipping research and operations assistant. The initial release focuses on evidence-backed research, workflow coordination, and a mobile-friendly web dashboard.

## Project status

- Initial repository blueprint
- Agent roles and boundaries defined
- Backend: Python + LangGraph (implementation next)
- Dashboard: planned, connected to backend through an API
- Persistent storage: PostgreSQL/Supabase target; local SQLite may be used for development
- No fabricated products, suppliers, stock, shipping rates, delivery promises, orders, or sales metrics

## Core principles

1. Store source URLs, retrieval timestamps, verification status, and evidence for researched records.
2. Label information as verified, unverified, stale, or unavailable.
3. Never invent missing supplier, product, market, shipping, or cost information.
4. Require explicit approval from the account holder before publishing listings, spending on ads, accepting payments, placing orders, or contacting suppliers/customers.
5. Keep API keys in backend environment variables only. Never commit secrets.
6. Keep a complete audit trail for agent actions and approvals.

## Initial agent team

See docs/agent-team.yaml.

## Video-derived 50+ sales automation workflow

The visual extraction of `1000137509.mp4` and the SONU AI adaptation are documented in `docs/video-01-sales-agent-workflow.md`. It records the visible Lead Generation, Outreach, Sales Calling, CRM Operations, Databases & Storage, Knowledge Layer, External Data & Intelligence, and Analytics & Reporting sections. The video title says 50+ agents, but individual agent names are not all legible.

## Video-derived 40-agent company architecture

The visual extraction of `1000137510.mp4` is documented in `docs/video-03-40-agent-zero-human-company.md`. It records the visible AI CEO / Brain, AI CMO, AI COO, AI CRO and AI CFO departments. The title says 40 agents, but the individual names are not legible enough to claim a verbatim list.

## Video-derived 48-agent venture-studio architecture

The visual extraction of `1000137511.mp4` and the SONU AI adaptation are documented in `docs/video-02-zero-human-venture-studio.md`. The proposed six-module / 48-role implementation map is in `docs/venture-studio-agent-map.yaml`. The source video visibly labels six modules with eight agents each, but does not make every individual agent name legible; proposed role names are explicitly marked as SONU AI adaptations, not verbatim source labels.

## Planned modules

- Product and niche research
- Country and market research
- Supplier verification
- Shipping and fulfilment research
- Product margin analysis
- Store listing content
- Ad and creative planning
- Customer support drafting
- Order status monitoring
- Inventory and operations monitoring
- Business analytics
- Master workflow supervisor

## Development

Python backend and LangGraph orchestration will be added under backend/. The dashboard will be added under dashboard/.

Do not use real customer data or connect payment/ad-spend credentials during development.

## Backend implementation v0.1

A working FastAPI + LangGraph backend foundation is now under `backend/`. It includes health/status endpoints, an evidence-backed research registry, an approval queue, audit events, and a research-to-draft workflow. Shopify and Meta are readiness placeholders only; live external actions are disabled. See `docs/global-dropshipping-backend-v0.1.md` for setup instructions and API routes.

### Start the backend

1. Enter `backend/`.
2. Create and activate a Python virtual environment.
3. Install `requirements.txt`.
4. Copy `.env.example` to `.env` and add secrets only locally.
5. Run `uvicorn app.main:app --host 127.0.0.1 --port 8000`.


## Real-source-only backend v0.2

The backend now has read-only adapters for the Shopify Admin GraphQL API and Meta Marketing API Insights. These return live provider data only when real credentials and permissions are configured. Missing credentials produce an unavailable response; no sample/demo business data is substituted. User-entered research is stored as unverified. See `docs/global-dropshipping-backend-v0.2.md`.

- Shopify: `GET /api/v1/integrations/shopify/products` (requires an existing store and read_products scope)
- Meta: `GET /api/v1/integrations/meta/insights` (requires an authorized ad account and ads_read)
- Live publishing, campaign creation/spend, supplier orders, refunds, and payments remain disabled.
