"""
Analytics models for SkyMail AI.

This module contains the AnalyticsEvent and AnalyticsReport models for tracking and reporting.
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import String, Boolean, DateTime, Text, JSON, Enum, Integer, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
import enum

from app.core.database import Base


class EventType(str, enum.Enum):
    """Analytics event type enumeration."""
    EMAIL_SENT = "email_sent"
    EMAIL_DELIVERED = "email_delivered"
    EMAIL_OPENED = "email_opened"
    EMAIL_CLICKED = "email_clicked"
    EMAIL_BOUNCED = "email_bounced"
    EMAIL_UNSUBSCRIBED = "email_unsubscribed"
    EMAIL_COMPLAINED = "email_complained"
    SUBSCRIBER_ADDED = "subscriber_added"
    SUBSCRIBER_UPDATED = "subscriber_updated"
    SUBSCRIBER_REMOVED = "subscriber_removed"
    CAMPAIGN_CREATED = "campaign_created"
    CAMPAIGN_SENT = "campaign_sent"
    CAMPAIGN_COMPLETED = "campaign_completed"


class AnalyticsEvent(Base):
    """Analytics event model for tracking user interactions."""
    
    __tablename__ = "analytics_events"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Event details
    event_type: Mapped[EventType] = mapped_column(Enum(EventType), nullable=False)
    campaign_id: Mapped[Optional[str]] = mapped_column(UUID(as_uuid=False), nullable=True, index=True)
    subscriber_id: Mapped[Optional[str]] = mapped_column(UUID(as_uuid=False), nullable=True, index=True)
    
    # Event data
    data: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)  # Additional event data
    
    # Foreign keys
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    campaign: Mapped["Campaign"] = relationship("Campaign", back_populates="analytics_events")
    
    def __repr__(self) -> str:
        return f"<AnalyticsEvent(id={self.id}, type='{self.event_type}', campaign_id={self.campaign_id})>"


class AnalyticsReport(Base):
    """Analytics report model for generating and storing reports."""
    
    __tablename__ = "analytics_reports"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Report details
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    type: Mapped[str] = mapped_column(String(50), nullable=False)  # campaign, subscriber, revenue, custom
    
    # Date range
    date_range: Mapped[dict] = mapped_column(JSON, nullable=False)  # start, end, granularity
    
    # Metrics and filters
    metrics: Mapped[list] = mapped_column(JSON, default=list, nullable=False)  # List of metrics
    filters: Mapped[list] = mapped_column(JSON, default=list, nullable=False)  # List of filters
    
    # Report data
    data: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)  # Calculated report data
    
    # Foreign keys
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    created_by: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    created_by_user: Mapped["User"] = relationship("User", back_populates="analytics_reports")
    
    def __repr__(self) -> str:
        return f"<AnalyticsReport(id={self.id}, name='{self.name}', type='{self.type}')>"
