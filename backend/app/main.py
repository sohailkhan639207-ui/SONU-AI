from uuid import uuid4
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from . import db
from .config import settings
from .schemas import EvidenceRecordIn, ApprovalRequestIn, ApprovalDecisionIn, now_utc
from .workflows import build_graph
from .integrations.shopify import read_products, IntegrationNotReady
from .integrations.meta import read_ad_insights

app = FastAPI(title="SONU AI API", version="0.2.0", description="Evidence-first global dropshipping research. No seeded/demo business data.")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True, allow_methods=["GET", "POST"], allow_headers=["*"]
)
workflow = build_graph()

@app.on_event("startup")
def startup() -> None:
    db.init_db()

@app.get("/health")
def health():
    return {"status": "ok", "service": "sonu-ai", "environment": settings.sonu_env}

@app.get("/api/v1/status")
def status():
    shopify_ready = bool(settings.shopify_store_domain and settings.shopify_admin_access_token)
    meta_ready = bool(settings.meta_access_token and settings.meta_ad_account_id)
    return {
        "project": "SONU AI",
        "default_market": settings.sonu_default_market,
        "data_policy": "No demo, seeded, or fabricated business records. Missing sources are reported as unavailable.",
        "shopify": {
            "store_created": bool(settings.shopify_store_domain),
            "read_api_configured": shopify_ready,
            "read_products_scope_required": True,
            "live_write_actions_enabled": False,
        },
        "meta_ads": {
            "read_api_configured": meta_ready,
            "insights_permission_required": "ads_read",
            "campaign_creation_and_spend_enabled": False,
        },
        "workflow": "langgraph" if workflow else "unavailable",
    }

@app.get("/api/v1/integrations/shopify/products")
async def shopify_products(first: int = Query(default=50, ge=1, le=100)):
    try:
        return await read_products(first)
    except IntegrationNotReady as exc:
        raise HTTPException(status_code=424, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Shopify source request failed: {type(exc).__name__}")

@app.get("/api/v1/integrations/meta/insights")
async def meta_insights(date_preset: str = "last_30d"):
    try:
        return await read_ad_insights(date_preset)
    except IntegrationNotReady as exc:
        raise HTTPException(status_code=424, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Meta source request failed: {type(exc).__name__}")

@app.post("/api/v1/research", status_code=201)
def add_research(record: EvidenceRecordIn):
    record_id = str(uuid4())
    values = {
        "id": record_id, "record_type": record.record_type, "name": record.name,
        "market": record.market, "source_name": record.source_name,
        "source_url": str(record.source_url) if record.source_url else None,
        "captured_at": record.captured_at.isoformat(), "last_verified_at": None,
        "evidence_summary": record.evidence_summary, "confidence": 0.0,
        "verification_status": "unverified", "payload_json": record.model_dump_json(),
    }
    db.insert_record("research_records", values)
    db.audit("unverified_research_record_created", record_id, {"record_type": record.record_type}, now_utc().isoformat())
    return {"id": record_id, "verification_status": "unverified", "confidence": 0.0}

@app.get("/api/v1/research")
def list_research(market: str | None = None, record_type: str | None = None):
    query = "SELECT * FROM research_records WHERE 1=1"
    params: list[str] = []
    if market:
        query += " AND market = ?"; params.append(market.upper())
    if record_type:
        query += " AND record_type = ?"; params.append(record_type)
    query += " ORDER BY captured_at DESC"
    return {"items": db.fetch_all(query, tuple(params))}

@app.post("/api/v1/approvals", status_code=201)
def request_approval(request: ApprovalRequestIn):
    approval_id = str(uuid4()); created = now_utc().isoformat()
    db.insert_record("approvals", {
        "id": approval_id, "action_type": request.action_type,
        "payload_json": request.payload, "status": "pending",
        "requested_at": created, "reviewed_at": None, "reviewer_note": None,
    })
    db.audit("approval_requested", approval_id, {
        "action_type": request.action_type, "requested_by": request.requested_by
    }, created)
    return {"id": approval_id, "status": "pending", "external_action_executed": False}

@app.get("/api/v1/approvals")
def list_approvals(status: str = "pending"):
    return {"items": db.fetch_all(
        "SELECT * FROM approvals WHERE status = ? ORDER BY requested_at DESC", (status,)
    )}

@app.post("/api/v1/approvals/{approval_id}/decision")
def decide_approval(approval_id: str, decision: ApprovalDecisionIn):
    rows = db.fetch_all("SELECT * FROM approvals WHERE id = ?", (approval_id,))
    if not rows:
        raise HTTPException(status_code=404, detail="Approval request not found")
    if rows[0]["status"] != "pending":
        raise HTTPException(status_code=409, detail="Approval has already been reviewed")
    reviewed = now_utc().isoformat()
    db.execute(
        "UPDATE approvals SET status = ?, reviewed_at = ?, reviewer_note = ? WHERE id = ?",
        (decision.decision, reviewed, decision.reviewer_note, approval_id),
    )
    db.audit("approval_decided", approval_id, {
        "decision": decision.decision, "reviewer": decision.reviewer
    }, reviewed)
    return {
        "id": approval_id, "status": decision.decision,
        "note": "Decision recorded only; no external action is executed.",
    }

@app.post("/api/v1/workflows/draft")
def create_workflow_draft(task: str, market: str = "GLOBAL"):
    state = {"task": task, "market": market.upper(), "evidence": []}
    if workflow:
        return workflow.invoke(state)
    raise HTTPException(status_code=503, detail="LangGraph is not installed; workflow is unavailable.")
