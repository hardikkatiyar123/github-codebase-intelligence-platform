from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "GitHub Codebase Intelligence Platform"
    OPENAI_API_KEY: Optional[str] = None
    ENVIRONMENT: str = "development"
    PORT: int = 8000
    
    class Config:
        env_file = ".env"

settings = Settings()
