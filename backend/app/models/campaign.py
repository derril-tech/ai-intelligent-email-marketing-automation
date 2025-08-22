"""
Campaign models for SkyMail AI.

This module contains the Campaign model and related campaign management models.
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import String, Boolean, DateTime, Text, JSON, Enum, Integer, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
import enum

from app.core.database import Base


class CampaignStatus(str, enum.Enum):
    """Campaign status enumeration."""
    DRAFT = "draft"
    SCHEDULED = "scheduled"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class CampaignType(str, enum.Enum):
    """Campaign type enumeration."""
    NEWSLETTER = "newsletter"
    PROMOTIONAL = "promotional"
    WELCOME = "welcome"
    ABANDONED_CART = "abandoned_cart"
    RE_ENGAGEMENT = "re_engagement"
    CUSTOM = "custom"


class Campaign(Base):
    """Campaign model for email campaign management."""
    
    __tablename__ = "campaigns"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Basic information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status: Mapped[CampaignStatus] = mapped_column(Enum(CampaignStatus), default=CampaignStatus.DRAFT, nullable=False)
    type: Mapped[CampaignType] = mapped_column(Enum(CampaignType), nullable=False)
    
    # Email content
    subject: Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[dict] = mapped_column(JSON, nullable=False)  # HTML, text, template_id, variables
    sender: Mapped[dict] = mapped_column(JSON, nullable=False)  # name, email, reply_to
    
    # Recipients
    recipients: Mapped[dict] = mapped_column(JSON, nullable=False)  # list_id, segment_id, count
    
    # Schedule
    schedule: Mapped[dict] = mapped_column(JSON, nullable=True)  # type, send_at, timezone, recurring
    
    # Settings
    settings: Mapped[dict] = mapped_column(JSON, nullable=False)  # tracking, optimization, personalization
    
    # Analytics
    analytics: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    
    # Foreign keys
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    created_by: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    sent_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    # Relationships
    organization: Mapped["Organization"] = relationship("Organization", back_populates="campaigns")
    created_by_user: Mapped["User"] = relationship("User", back_populates="campaigns")
    analytics_events: Mapped[List["AnalyticsEvent"]] = relationship("AnalyticsEvent", back_populates="campaign")
    
    def __repr__(self) -> str:
        return f"<Campaign(id={self.id}, name='{self.name}', status='{self.status}')>"
    
    @property
    def is_sent(self) -> bool:
        """Check if campaign has been sent."""
        return self.sent_at is not None
    
    @property
    def is_completed(self) -> bool:
        """Check if campaign is completed."""
        return self.status == CampaignStatus.COMPLETED
    
    @property
    def recipient_count(self) -> int:
        """Get the number of recipients."""
        return self.recipients.get("count", 0)


class CampaignSchedule(Base):
    """Campaign schedule model for advanced scheduling."""
    
    __tablename__ = "campaign_schedules"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Foreign key
    campaign_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Schedule details
    schedule_type: Mapped[str] = mapped_column(String(50), nullable=False)  # immediate, scheduled, recurring
    send_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    timezone: Mapped[str] = mapped_column(String(50), default="UTC", nullable=False)
    
    # Recurring schedule
    recurring_config: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    
    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    campaign: Mapped["Campaign"] = relationship("Campaign")
    
    def __repr__(self) -> str:
        return f"<CampaignSchedule(campaign_id={self.campaign_id}, type='{self.schedule_type}')>"


class CampaignSettings(Base):
    """Campaign settings model for detailed configuration."""
    
    __tablename__ = "campaign_settings"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Foreign key
    campaign_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Tracking settings
    track_opens: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    track_clicks: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    track_unsubscribes: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    allow_resubscribe: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    
    # Sending settings
    max_send_rate: Mapped[int] = mapped_column(Integer, default=1000, nullable=False)  # emails per hour
    retry_attempts: Mapped[int] = mapped_column(Integer, default=3, nullable=False)
    retry_delay: Mapped[int] = mapped_column(Integer, default=300, nullable=False)  # seconds
    
    # AI and personalization
    ai_optimization: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    personalization: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Compliance
    include_unsubscribe_link: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    include_physical_address: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    campaign: Mapped["Campaign"] = relationship("Campaign")
    
    def __repr__(self) -> str:
        return f"<CampaignSettings(campaign_id={self.campaign_id})>"


class CampaignAnalytics(Base):
    """Campaign analytics model for tracking performance metrics."""
    
    __tablename__ = "campaign_analytics"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Foreign key
    campaign_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Basic metrics
    sent: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    delivered: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    opened: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    clicked: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    unsubscribed: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    bounced: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    complaints: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    
    # Calculated rates
    open_rate: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    click_rate: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    click_to_open_rate: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    unsubscribe_rate: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    bounce_rate: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    
    # Revenue tracking
    revenue: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    campaign: Mapped["Campaign"] = relationship("Campaign")
    
    def __repr__(self) -> str:
        return f"<CampaignAnalytics(campaign_id={self.campaign_id}, sent={self.sent}, opened={self.opened})>"
    
    def calculate_rates(self) -> None:
        """Calculate all rate metrics based on current data."""
        if self.sent > 0:
            self.open_rate = (self.opened / self.sent) * 100
            self.click_rate = (self.clicked / self.sent) * 100
            self.unsubscribe_rate = (self.unsubscribed / self.sent) * 100
            self.bounce_rate = (self.bounced / self.sent) * 100
        
        if self.opened > 0:
            self.click_to_open_rate = (self.clicked / self.opened) * 100
