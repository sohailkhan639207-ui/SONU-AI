from datetime import datetime, timezone
from typing import Any, Literal
from pydantic import BaseModel, Field, HttpUrl, field_validator

def now_utc() -> datetime:
    return datetime.now(timezone.utc)

class EvidenceRecordIn(BaseModel):
    """User-submitted evidence is always unverified until independently checked."""
    record_type: Literal["product", "supplier", "market", "shipping", "competitor"]
    name: str = Field(min_length=2, max_length=180)
    market: str = Field(default="GLOBAL", min_length=2, max_length=80)
    source_name: str = Field(min_length=2, max_length=180)
    source_url: HttpUrl | None = None
    captured_at: datetime
    evidence_summary: str = Field(min_length=10, max_length=5000)
    payload: dict[str, Any] = Field(default_factory=dict)

    @field_validator("market")
    @classmethod
    def normalize_market(cls, value: str) -> str:
        return value.strip().upper()

class ApprovalRequestIn(BaseModel):
    action_type: Literal[
        "publish_product", "publish_content", "launch_meta_campaign",
        "change_ad_budget", "contact_supplier", "contact_customer",
        "place_supplier_order", "issue_refund", "change_live_store_settings",
        "payment_or_payout"
    ]
    payload: dict[str, Any]
    requested_by: str = Field(min_length=2, max_length=120)

class ApprovalDecisionIn(BaseModel):
    decision: Literal["approved", "rejected"]
    reviewer: str = Field(min_length=2, max_length=120)
    reviewer_note: str = Field(default="", max_length=2000)
