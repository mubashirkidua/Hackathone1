from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database settings
    database_url: str = "postgresql://user:password@localhost/robotics_book"
    
    # Qdrant settings
    qdrant_url: str = "https://your-cluster-url.qdrant.io"
    qdrant_api_key: Optional[str] = None
    
    # OpenAI settings
    openai_api_key: Optional[str] = None
    
    # Auth settings
    secret_key: str = "your-secret-key-here"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Better-Auth settings
    better_auth_secret: Optional[str] = None
    better_auth_url: str = "http://localhost:3000"
    
    class Config:
        env_file = ".env"

settings = Settings()