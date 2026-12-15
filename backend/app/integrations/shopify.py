from datetime import datetime, timezone
import re
import httpx
from ..config import settings

PRODUCTS_QUERY = """
query SonuReadProducts($first: Int!) {
  products(first: $first) {
    edges {
      node {
        id
        title
        handle
        vendor
        status
        createdAt
        updatedAt
        variants(first: 20) {
          edges {
            node {
              id
              title
              price
              inventoryQuantity
            }
          }
        }
      }
    }
  }
}
"""

class IntegrationNotReady(Exception):
    pass

async def read_products(first: int = 50) -> dict:
    domain = settings.shopify_store_domain.strip().lower()
    token = settings.shopify_admin_access_token.strip()
    if not domain or not token:
        raise IntegrationNotReady("Shopify store domain and Admin API token are not configured.")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*\.myshopify\.com", domain):
        raise IntegrationNotReady("SHOPIFY_STORE_DOMAIN must be the store's *.myshopify.com domain.")
    version = settings.shopify_api_version
    url = f"https://{domain}/admin/api/{version}/graphql.json"
    async with httpx.AsyncClient(timeout=25.0) as client:
        response = await client.post(
            url,
            headers={"X-Shopify-Access-Token": token, "Content-Type": "application/json"},
            json={"query": PRODUCTS_QUERY, "variables": {"first": max(1, min(first, 100))}},
        )
    if response.status_code in (401, 403):
        raise IntegrationNotReady("Shopify rejected the token or required read_products access scope.")
    response.raise_for_status()
    payload = response.json()
    if payload.get("errors"):
        raise IntegrationNotReady(f"Shopify GraphQL returned errors: {payload['errors']}")
    edges = payload.get("data", {}).get("products", {}).get("edges", [])
    products = []
    for edge in edges:
        node = edge["node"]
        variants = [v["node"] for v in node.get("variants", {}).get("edges", [])]
        products.append({
            "id": node["id"], "title": node["title"], "handle": node["handle"],
            "vendor": node.get("vendor"), "status": node.get("status"),
            "created_at": node.get("createdAt"), "updated_at": node.get("updatedAt"),
            "variants": variants,
        })
    return {
        "source": "Shopify Admin GraphQL API",
        "source_url": url,
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "record_count": len(products),
        "data": products,
        "is_live_source_data": True,
    }
