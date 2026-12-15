from datetime import datetime, timezone
from typing import Any, Literal
from pydantic import BaseModel, Field, HttpUrl, field_validator

VerificationStatus = Literal['verified', 'unverified', 'stale', 'unavailable']

def now_utc() -> datetime:
    return datetime.now(timezone.utc)

class EvidenceRecordIn(BaseModel):
    record_type: Literal['product', 'supplier', 'market', 'shipping', 'competitor']
    name: str = Field(min_length=2, max_length=180)
    market: str = Field(default='GLOBAL', min_length=2, max_length=80)
    source_name: str = Field(min_length=2, max_length=180)
    source_url: HttpUrl | None = None
    captured_at: datetime
    last_verified_at: datetime | None = None
    evidence_summary: str = Field(min_length=10, max_length=5000)
    confidence: float = Field(ge=0, le=1)
    verification_status: VerificationStatus = 'unverified'
    payload: dict[str, Any] = Field(default_factory=dict)
    @field_validator('market')
    @classmethod
    def normalize_market(cls, value: str) -> str:
        return value.strip().upper()

class ApprovalRequestIn(BaseModel):
    action_type: Literal['publish_product', 'publish_content', 'launch_meta_campaign', 'change_ad_budget', 'contact_supplier', 'contact_customer', 'place_supplier_order', 'issue_refund', 'change_live_store_settings', 'payment_or_payout']
    payload: dict[str, Any]
    requested_by: str = Field(min_length=2, max_length=120)

class ApprovalDecisionIn(BaseModel):
    decision: Literal['approved', 'rejected']
    reviewer: str = Field(min_length=2, max_length=120)
    reviewer_note: str = Field(default='', max_length=2000)
