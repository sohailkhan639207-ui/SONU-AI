from uuid import uuid4
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from . import db
from .config import settings
from .schemas import EvidenceRecordIn, ApprovalRequestIn, ApprovalDecisionIn, now_utc
from .workflows import build_graph

app = FastAPI(title='SONU AI API', version='0.1.0', description='Evidence-first global dropshipping research and approval-gated operations.')
app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:3000', 'http://localhost:5173'], allow_credentials=True, allow_methods=['GET', 'POST'], allow_headers=['*'])
workflow = build_graph()

@app.on_event('startup')
def startup() -> None:
    db.init_db()

@app.get('/health')
def health():
    return {'status': 'ok', 'service': 'sonu-ai', 'environment': settings.sonu_env}

@app.get('/api/v1/status')
def status():
    return {'project': 'SONU AI', 'default_market': settings.sonu_default_market,
      'shopify': {'store_created': bool(settings.shopify_store_domain), 'credentials_configured': bool(settings.shopify_client_id and settings.shopify_client_secret), 'live_actions_enabled': False, 'note': 'Create a Shopify store and configure server-side credentials before connecting.'},
      'meta_ads': {'credentials_configured': bool(settings.meta_app_id and settings.meta_access_token), 'mode': 'draft_only', 'live_campaign_actions_enabled': False},
      'workflow': 'langgraph' if workflow else 'fallback', 'fabricated_data': False}

@app.post('/api/v1/research', status_code=201)
def add_research(record: EvidenceRecordIn):
    record_id = str(uuid4())
    values = {'id': record_id, 'record_type': record.record_type, 'name': record.name,
      'market': record.market, 'source_name': record.source_name,
      'source_url': str(record.source_url) if record.source_url else None,
      'captured_at': record.captured_at.isoformat(),
      'last_verified_at': record.last_verified_at.isoformat() if record.last_verified_at else None,
      'evidence_summary': record.evidence_summary, 'confidence': record.confidence,
      'verification_status': record.verification_status, 'payload_json': record.model_dump_json()}
    db.insert_record('research_records', values)
    db.audit('research_record_created', record_id, {'record_type': record.record_type}, now_utc().isoformat())
    return {'id': record_id, 'verification_status': record.verification_status}

@app.get('/api/v1/research')
def list_research(market: str | None = None, record_type: str | None = None):
    query = 'SELECT * FROM research_records WHERE 1=1'
    params: list[str] = []
    if market:
        query += ' AND market = ?'; params.append(market.upper())
    if record_type:
        query += ' AND record_type = ?'; params.append(record_type)
    query += ' ORDER BY captured_at DESC'
    return {'items': db.fetch_all(query, tuple(params))}

@app.post('/api/v1/approvals', status_code=201)
def request_approval(request: ApprovalRequestIn):
    approval_id = str(uuid4()); created = now_utc().isoformat()
    db.insert_record('approvals', {'id': approval_id, 'action_type': request.action_type,
      'payload_json': request.payload, 'status': 'pending', 'requested_at': created,
      'reviewed_at': None, 'reviewer_note': None})
    db.audit('approval_requested', approval_id, {'action_type': request.action_type, 'requested_by': request.requested_by}, created)
    return {'id': approval_id, 'status': 'pending', 'external_action_executed': False}

@app.get('/api/v1/approvals')
def list_approvals(status: str = 'pending'):
    return {'items': db.fetch_all('SELECT * FROM approvals WHERE status = ? ORDER BY requested_at DESC', (status,))}

@app.post('/api/v1/approvals/{approval_id}/decision')
def decide_approval(approval_id: str, decision: ApprovalDecisionIn):
    rows = db.fetch_all('SELECT * FROM approvals WHERE id = ?', (approval_id,))
    if not rows: raise HTTPException(status_code=404, detail='Approval request not found')
    if rows[0]['status'] != 'pending': raise HTTPException(status_code=409, detail='Approval has already been reviewed')
    reviewed = now_utc().isoformat()
    db.execute('UPDATE approvals SET status = ?, reviewed_at = ?, reviewer_note = ? WHERE id = ?', (decision.decision, reviewed, decision.reviewer_note, approval_id))
    db.audit('approval_decided', approval_id, {'decision': decision.decision, 'reviewer': decision.reviewer}, reviewed)
    return {'id': approval_id, 'status': decision.decision, 'note': 'Decision recorded; this endpoint does not execute the external action.'}

@app.post('/api/v1/workflows/draft')
def create_workflow_draft(task: str, market: str = 'GLOBAL'):
    state = {'task': task, 'market': market.upper(), 'evidence': []}
    if workflow:
        return workflow.invoke(state)
    return {'task': task, 'market': market.upper(), 'evidence': [], 'draft': {'task': task, 'market': market.upper(), 'evidence_count': 0, 'external_action_executed': False}, 'status': 'draft_created'}
