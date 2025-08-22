"""
SkyMail AI - Configuration Settings

This module contains all configuration settings for the application.
Uses Pydantic Settings for type-safe environment variable management.
"""

from typing import List, Optional
from pydantic import BaseSettings, validator
import os

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    Provides type-safe configuration management with validation.
    """
    
    # Application settings
    APP_NAME: str = "SkyMail AI"
    VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = False
    
    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    ALLOWED_HOSTS: List[str] = ["*"]
    
    # Security settings
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # Database settings
    DATABASE_URL: str = "postgresql://user:password@localhost/skymail_ai"
    DATABASE_POOL_SIZE: int = 20
    DATABASE_MAX_OVERFLOW: int = 30
    
    # Redis settings
    REDIS_URL: str = "redis://localhost:6379"
    REDIS_POOL_SIZE: int = 10
    
    # AI Provider settings
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None
    
    # Email service settings
    SENDGRID_API_KEY: Optional[str] = None
    AWS_ACCESS_KEY_ID: Optional[str] = None
    AWS_SECRET_ACCESS_KEY: Optional[str] = None
    AWS_REGION: str = "us-east-1"
    AWS_SES_REGION: str = "us-east-1"
    
    # File storage settings
    STORAGE_PROVIDER: str = "local"  # local, s3, gcp
    STORAGE_BUCKET: Optional[str] = None
    STORAGE_REGION: str = "us-east-1"
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB
    
    # Monitoring and logging
    LOG_LEVEL: str = "INFO"
    SENTRY_DSN: Optional[str] = None
    ENABLE_METRICS: bool = True
    
    # Rate limiting
    RATE_LIMIT_PER_MINUTE: int = 100
    RATE_LIMIT_PER_HOUR: int = 1000
    
    # Email campaign settings
    MAX_EMAILS_PER_CAMPAIGN: int = 10000
    EMAIL_SEND_DELAY: float = 0.1  # seconds between emails
    CAMPAIGN_BATCH_SIZE: int = 100
    
    # WebSocket settings
    WS_HEARTBEAT_INTERVAL: int = 30
    WS_CONNECTION_TIMEOUT: int = 60
    
    @validator("ENVIRONMENT")
    def validate_environment(cls, v):
        """Validate environment setting."""
        allowed = ["development", "staging", "production", "testing"]
        if v not in allowed:
            raise ValueError(f"Environment must be one of {allowed}")
        return v
    
    @validator("SECRET_KEY")
    def validate_secret_key(cls, v):
        """Validate secret key length."""
        if len(v) < 32:
            raise ValueError("SECRET_KEY must be at least 32 characters long")
        return v
    
    @validator("DATABASE_URL")
    def validate_database_url(cls, v):
        """Validate database URL format."""
        if not v.startswith(("postgresql://", "postgres://")):
            raise ValueError("DATABASE_URL must be a valid PostgreSQL URL")
        return v
    
    @validator("REDIS_URL")
    def validate_redis_url(cls, v):
        """Validate Redis URL format."""
        if not v.startswith("redis://"):
            raise ValueError("REDIS_URL must be a valid Redis URL")
        return v
    
    @validator("STORAGE_PROVIDER")
    def validate_storage_provider(cls, v):
        """Validate storage provider."""
        allowed = ["local", "s3", "gcp"]
        if v not in allowed:
            raise ValueError(f"STORAGE_PROVIDER must be one of {allowed}")
        return v
    
    class Config:
        """Pydantic configuration."""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

# Create global settings instance
settings = Settings()

# Environment-specific overrides
if settings.ENVIRONMENT == "production":
    settings.DEBUG = False
    settings.ALLOWED_HOSTS = [
        "api.skymail.ai",
        "www.skymail.ai",
        "skymail.ai"
    ]
elif settings.ENVIRONMENT == "development":
    settings.DEBUG = True
    settings.ALLOWED_HOSTS = [
        "localhost",
        "127.0.0.1",
        "0.0.0.0",
        "*"
    ]

# Validate required settings for production
if settings.ENVIRONMENT == "production":
    required_settings = [
        "SECRET_KEY",
        "DATABASE_URL",
        "REDIS_URL",
        "OPENAI_API_KEY",
        "ANTHROPIC_API_KEY",
    ]
    
    for setting in required_settings:
        if not getattr(settings, setting):
            raise ValueError(f"{setting} is required in production environment")
