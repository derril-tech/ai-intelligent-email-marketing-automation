"""
Integration models for SkyMail AI.

This module contains the Integration and Webhook models for third-party integrations.
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import String, Boolean, DateTime, Text, JSON, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
import enum

from app.core.database import Base


class IntegrationType(str, enum.Enum):
    """Integration type enumeration."""
    EMAIL_PROVIDER = "email_provider"
    CRM = "crm"
    ECOMMERCE = "ecommerce"
    ANALYTICS = "analytics"
    SOCIAL = "social"
    OTHER = "other"


class IntegrationStatus(str, enum.Enum):
    """Integration status enumeration."""
    CONNECTED = "connected"
    DISCONNECTED = "disconnected"
    ERROR = "error"
    PENDING = "pending"


class Integration(Base):
    """Integration model for third-party service connections."""
    
    __tablename__ = "integrations"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Basic information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    type: Mapped[IntegrationType] = mapped_column(Enum(IntegrationType), nullable=False)
    provider: Mapped[str] = mapped_column(String(100), nullable=False)  # sendgrid, salesforce, etc.
    
    # Status and configuration
    status: Mapped[IntegrationStatus] = mapped_column(Enum(IntegrationStatus), default=IntegrationStatus.PENDING, nullable=False)
    config: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)  # API keys, settings, etc.
    
    # Sync information
    last_sync_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    sync_interval: Mapped[int] = mapped_column(default=3600, nullable=False)  # seconds
    
    # Foreign keys
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    def __repr__(self) -> str:
        return f"<Integration(id={self.id}, name='{self.name}', provider='{self.provider}', status='{self.status}')>"
    
    @property
    def is_active(self) -> bool:
        """Check if integration is active."""
        return self.status == IntegrationStatus.CONNECTED


class Webhook(Base):
    """Webhook model for external event notifications."""
    
    __tablename__ = "webhooks"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Basic information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    url: Mapped[str] = mapped_column(String(500), nullable=False)
    
    # Events and configuration
    events: Mapped[list] = mapped_column(JSON, default=list, nullable=False)  # List of event types
    status: Mapped[str] = mapped_column(String(20), default="active", nullable=False)  # active, inactive
    secret: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)  # For signature verification
    
    # Retry configuration
    retry_attempts: Mapped[int] = mapped_column(default=3, nullable=False)
    retry_delay: Mapped[int] = mapped_column(default=300, nullable=False)  # seconds
    
    # Foreign keys
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    def __repr__(self) -> str:
        return f"<Webhook(id={self.id}, name='{self.name}', url='{self.url}', status='{self.status}')>"
    
    @property
    def is_active(self) -> bool:
        """Check if webhook is active."""
        return self.status == "active"
    
    def supports_event(self, event_type: str) -> bool:
        """Check if webhook supports a specific event type."""
        return event_type in self.events
