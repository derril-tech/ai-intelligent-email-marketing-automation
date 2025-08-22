"""
Organization models for SkyMail AI.

This module contains the Organization model for multi-tenant organization management.
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import String, Boolean, DateTime, Text, JSON, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.core.database import Base


class Organization(Base):
    """Organization model for multi-tenant organization management."""
    
    __tablename__ = "organizations"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Basic information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    domain: Mapped[Optional[str]] = mapped_column(String(255), nullable=True, unique=True)
    
    # Settings
    settings: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)  # timezone, currency, date_format, etc.
    limits: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)  # subscriber limits, campaign limits, etc.
    
    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    users: Mapped[List["User"]] = relationship("User", back_populates="organization")
    campaigns: Mapped[List["Campaign"]] = relationship("Campaign", back_populates="organization")
    subscribers: Mapped[List["Subscriber"]] = relationship("Subscriber", back_populates="organization")
    
    def __repr__(self) -> str:
        return f"<Organization(id={self.id}, name='{self.name}', domain='{self.domain}')>"
    
    @property
    def timezone(self) -> str:
        """Get organization timezone."""
        return self.settings.get("timezone", "UTC")
    
    @property
    def currency(self) -> str:
        """Get organization currency."""
        return self.settings.get("currency", "USD")
    
    @property
    def subscriber_limit(self) -> int:
        """Get subscriber limit."""
        return self.limits.get("subscribers", 10000)
    
    @property
    def campaign_limit(self) -> int:
        """Get campaign limit."""
        return self.limits.get("campaigns_per_month", 100)


class OrganizationSettings(Base):
    """Organization settings model for detailed configuration."""
    
    __tablename__ = "organization_settings"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Foreign key
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # General settings
    timezone: Mapped[str] = mapped_column(String(50), default="UTC", nullable=False)
    currency: Mapped[str] = mapped_column(String(10), default="USD", nullable=False)
    date_format: Mapped[str] = mapped_column(String(20), default="MM/DD/YYYY", nullable=False)
    time_format: Mapped[str] = mapped_column(String(10), default="12h", nullable=False)
    
    # Branding settings
    branding: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)  # logo, colors, fonts
    
    # Compliance settings
    compliance: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)  # GDPR, CCPA, CAN-SPAM
    
    # Email settings
    email_settings: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)  # SMTP, sending limits
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    organization: Mapped["Organization"] = relationship("Organization")
    
    def __repr__(self) -> str:
        return f"<OrganizationSettings(organization_id={self.organization_id})>"


class OrganizationLimits(Base):
    """Organization limits model for usage tracking and limits."""
    
    __tablename__ = "organization_limits"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Foreign key
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Usage limits
    subscribers: Mapped[int] = mapped_column(Integer, default=10000, nullable=False)
    campaigns_per_month: Mapped[int] = mapped_column(Integer, default=100, nullable=False)
    emails_per_month: Mapped[int] = mapped_column(Integer, default=100000, nullable=False)
    storage_gb: Mapped[int] = mapped_column(Integer, default=10, nullable=False)
    team_members: Mapped[int] = mapped_column(Integer, default=5, nullable=False)
    
    # Current usage
    current_subscribers: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    current_campaigns_this_month: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    current_emails_this_month: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    current_storage_gb: Mapped[float] = mapped_column(default=0.0, nullable=False)
    current_team_members: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    organization: Mapped["Organization"] = relationship("Organization")
    
    def __repr__(self) -> str:
        return f"<OrganizationLimits(organization_id={self.organization_id})>"
    
    @property
    def subscriber_usage_percent(self) -> float:
        """Get subscriber usage percentage."""
        if self.subscribers == 0:
            return 0.0
        return (self.current_subscribers / self.subscribers) * 100
    
    @property
    def campaign_usage_percent(self) -> float:
        """Get campaign usage percentage."""
        if self.campaigns_per_month == 0:
            return 0.0
        return (self.current_campaigns_this_month / self.campaigns_per_month) * 100
    
    @property
    def email_usage_percent(self) -> float:
        """Get email usage percentage."""
        if self.emails_per_month == 0:
            return 0.0
        return (self.current_emails_this_month / self.emails_per_month) * 100
    
    @property
    def storage_usage_percent(self) -> float:
        """Get storage usage percentage."""
        if self.storage_gb == 0:
            return 0.0
        return (self.current_storage_gb / self.storage_gb) * 100
    
    def is_over_limit(self, limit_type: str) -> bool:
        """Check if organization is over a specific limit."""
        if limit_type == "subscribers":
            return self.current_subscribers >= self.subscribers
        elif limit_type == "campaigns":
            return self.current_campaigns_this_month >= self.campaigns_per_month
        elif limit_type == "emails":
            return self.current_emails_this_month >= self.emails_per_month
        elif limit_type == "storage":
            return self.current_storage_gb >= self.storage_gb
        elif limit_type == "team_members":
            return self.current_team_members >= self.team_members
        return False
