"""
Subscriber models for SkyMail AI.

This module contains the Subscriber model and related subscriber management models.
"""

from datetime import datetime
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, JSON, Enum, Integer, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
import enum

from app.core.database import Base


class SubscriberStatus(str, enum.Enum):
    """Subscriber status enumeration."""
    ACTIVE = "active"
    UNSUBSCRIBED = "unsubscribed"
    BOUNCED = "bounced"
    COMPLAINED = "complained"
    PENDING = "pending"


class Subscriber(Base):
    """Subscriber model for email list management."""
    
    __tablename__ = "subscribers"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Basic information
    email: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    first_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    last_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    phone: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    
    # Status and source
    status: Mapped[SubscriberStatus] = mapped_column(Enum(SubscriberStatus), default=SubscriberStatus.ACTIVE, nullable=False)
    source: Mapped[str] = mapped_column(String(50), nullable=False)  # website_signup, api_import, etc.
    
    # Tags and custom fields
    tags: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    custom_fields: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    
    # Preferences
    preferences: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    
    # Engagement metrics
    engagement: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    
    # Foreign keys
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    subscribed_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    unsubscribed_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    # Relationships
    organization: Mapped["Organization"] = relationship("Organization", back_populates="subscribers")
    subscriber_lists: Mapped["SubscriberList"] = relationship("SubscriberList", back_populates="subscriber")
    
    def __repr__(self) -> str:
        return f"<Subscriber(id={self.id}, email='{self.email}', status='{self.status}')>"
    
    @property
    def full_name(self) -> str:
        """Get the subscriber's full name."""
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        elif self.first_name:
            return self.first_name
        elif self.last_name:
            return self.last_name
        return "Unknown"
    
    @property
    def is_active(self) -> bool:
        """Check if subscriber is active."""
        return self.status == SubscriberStatus.ACTIVE
    
    @property
    def engagement_score(self) -> float:
        """Get the subscriber's engagement score."""
        return self.engagement.get("engagement_score", 0.0)


class SubscriberPreferences(Base):
    """Subscriber preferences model for detailed preference management."""
    
    __tablename__ = "subscriber_preferences"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Foreign key
    subscriber_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Email preferences
    email_frequency: Mapped[str] = mapped_column(String(20), default="weekly", nullable=False)
    categories: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    timezone: Mapped[str] = mapped_column(String(50), default="UTC", nullable=False)
    
    # Notification preferences
    email_notifications: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    sms_notifications: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    push_notifications: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    subscriber: Mapped["Subscriber"] = relationship("Subscriber")
    
    def __repr__(self) -> str:
        return f"<SubscriberPreferences(subscriber_id={self.subscriber_id})>"


class SubscriberEngagement(Base):
    """Subscriber engagement model for tracking interaction metrics."""
    
    __tablename__ = "subscriber_engagement"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Foreign key
    subscriber_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Engagement metrics
    total_opens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_clicks: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    last_open_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    last_click_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    # Calculated metrics
    avg_open_rate: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    avg_click_rate: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    lifetime_value: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    engagement_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    subscriber: Mapped["Subscriber"] = relationship("Subscriber")
    
    def __repr__(self) -> str:
        return f"<SubscriberEngagement(subscriber_id={self.subscriber_id}, score={self.engagement_score})>"
    
    def calculate_engagement_score(self) -> None:
        """Calculate the engagement score based on various metrics."""
        # Simple scoring algorithm - can be enhanced
        score = 0.0
        
        # Base score for being active
        score += 10.0
        
        # Points for opens (up to 40 points)
        if self.total_opens > 0:
            score += min(self.total_opens * 2, 40)
        
        # Points for clicks (up to 30 points)
        if self.total_clicks > 0:
            score += min(self.total_clicks * 3, 30)
        
        # Points for recent activity (up to 20 points)
        if self.last_open_at:
            days_since_last_open = (datetime.utcnow() - self.last_open_at).days
            if days_since_last_open <= 7:
                score += 20
            elif days_since_last_open <= 30:
                score += 10
            elif days_since_last_open <= 90:
                score += 5
        
        self.engagement_score = min(score, 100.0)
