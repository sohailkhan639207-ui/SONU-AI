from datetime import datetime, timezone
import httpx
from ..config import settings
from .shopify import IntegrationNotReady

async def read_ad_insights(date_preset: str = "last_30d") -> dict:
    token = settings.meta_access_token.strip()
    account_id = settings.meta_ad_account_id.strip()
    if not token or not account_id:
        raise IntegrationNotReady("Meta access token and ad account ID are not configured.")
    if not account_id.startswith("act_"):
        account_id = f"act_{account_id}"
    allowed = {"today", "yesterday", "last_7d", "last_30d", "this_month", "last_month"}
    if date_preset not in allowed:
        raise ValueError(f"date_preset must be one of: {', '.join(sorted(allowed))}")
    url = f"https://graph.facebook.com/{settings.meta_api_version}/{account_id}/insights"
    params = {
        "fields": "account_id,campaign_name,campaign_id,impressions,reach,clicks,spend,ctr,cpc,cpm,actions",
        "date_preset": date_preset,
        "level": "campaign",
        "limit": 100,
    }
    async with httpx.AsyncClient(timeout=25.0) as client:
        response = await client.get(
            url,
            params=params,
            headers={"Authorization": f"Bearer {token}"},
        )
    if response.status_code in (401, 403):
        raise IntegrationNotReady("Meta rejected the token or it lacks ads_read permission.")
    response.raise_for_status()
    payload = response.json()
    return {
        "source": "Meta Marketing API Insights",
        "source_url": url,
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "date_preset": date_preset,
        "record_count": len(payload.get("data", [])),
        "data": payload.get("data", []),
        "paging": payload.get("paging"),
        "is_live_source_data": True,
    }
