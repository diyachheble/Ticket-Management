import os
from functools import lru_cache
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """
    # GitHub Configuration
    GITHUB_TOKEN: str
    GITHUB_OWNER: str
    GITHUB_REPO: str
    GITHUB_PROJECT_ID: str
    GITHUB_SPRINT_FIELD_ID: str
    GITHUB_STATUS_FIELD_ID: str
    GITHUB_PRIORITY_FIELD_ID: str
    GITHUB_STORY_POINTS_FIELD_ID: str

    # Application Configuration
    APP_NAME: str = "GitHub Ticket Automation System"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # File Upload Configuration
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_FILE_TYPES: list = [".xlsx", ".xls"]
    UPLOAD_DIRECTORY: str = "uploads"
    
    # API Configuration
    CORS_ORIGINS: list = ["*"]
    
    # Async Configuration
    MAX_CONCURRENT_REQUESTS: int = 10
    REQUEST_TIMEOUT: int = 30
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """
    Get cached settings instance.
    """
    return Settings()
