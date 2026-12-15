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