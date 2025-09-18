from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    # Database settings
    database_url: str
    
    # Security settings
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int
    
    # Google OAuth2 settings
    google_client_id: str
    google_client_secret: str
    oauth_redirect_uri: str
    allowed_redirect_uris: str
    
    # Session settings
    session_secret_key: str
    session_cookie_name: str
    session_cookie_samesite: str | None
    session_cookie_secure: bool

    # Service URLs
    redis_url: str
    rabbitmq_url: str
    auth_service_url: str
    chat_service_url: str
    schedule_service_url: str
    llm_service_url: str
    openai_api_key: str
    
    class Config:
        env_file = "../../.env"
        print(f"Loading .env from: {os.path.abspath(env_file)}")

settings = Settings()