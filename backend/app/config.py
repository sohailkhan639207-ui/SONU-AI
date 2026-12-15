from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    sonu_env: str = "development"
    sonu_database_path: str = "./data/sonu_ai.db"
    sonu_default_market: str = "GLOBAL"
    sonu_llm_provider: str = "gemini"
    shopify_store_domain: str = ""
    shopify_client_id: str = ""
    shopify_client_secret: str = ""
    shopify_admin_access_token: str = ""
    shopify_api_version: str = "2026-10"
    meta_app_id: str = ""
    meta_app_secret: str = ""
    meta_access_token: str = ""
    meta_ad_account_id: str = ""
    meta_api_version: str = "v27.0"

settings = Settings()
