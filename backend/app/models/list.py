"""
List and Segment models for SkyMail AI.

This module contains the List and Segment models for subscriber list management.
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import String, Boolean, DateTime, Text, JSON, Enum, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
import enum

from app.core.database import Base


class ListType(str, enum.Enum):
    """List type enumeration."""
    MANUAL = "manual"
    IMPORTED = "imported"
    API = "api"


class List(Base):
    """List model for subscriber list management."""
    
    __tablename__ = "lists"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Basic information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    type: Mapped[ListType] = mapped_column(Enum(ListType), default=ListType.MANUAL, nullable=False)
    
    # Metrics
    subscriber_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    tags: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    
    # Foreign keys
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    subscriber_lists: Mapped[List["SubscriberList"]] = relationship("SubscriberList", back_populates="list")
    
    def __repr__(self) -> str:
        return f"<List(id={self.id}, name='{self.name}', count={self.subscriber_count})>"


class Segment(Base):
    """Segment model for dynamic subscriber segmentation."""
    
    __tablename__ = "segments"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Basic information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Segmentation
    filters: Mapped[list] = mapped_column(JSON, nullable=False)  # List of filter conditions
    subscriber_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    is_dynamic: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    
    # Foreign keys
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    def __repr__(self) -> str:
        return f"<Segment(id={self.id}, name='{self.name}', count={self.subscriber_count})>"


class SegmentFilter(Base):
    """Segment filter model for storing filter conditions."""
    
    __tablename__ = "segment_filters"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Foreign key
    segment_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Filter details
    field: Mapped[str] = mapped_column(String(100), nullable=False)  # Field to filter on
    operator: Mapped[str] = mapped_column(String(50), nullable=False)  # equals, contains, greater_than, etc.
    value: Mapped[str] = mapped_column(Text, nullable=False)  # Filter value
    
    # Filter logic
    logical_operator: Mapped[str] = mapped_column(String(10), default="AND", nullable=False)  # AND, OR
    group_id: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # For grouping conditions
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    segment: Mapped["Segment"] = relationship("Segment")
    
    def __repr__(self) -> str:
        return f"<SegmentFilter(segment_id={self.segment_id}, field='{self.field}', operator='{self.operator}')>"


class SubscriberList(Base):
    """Many-to-many relationship between subscribers and lists."""
    
    __tablename__ = "subscriber_lists"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Foreign keys
    subscriber_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    list_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    subscriber: Mapped["Subscriber"] = relationship("Subscriber", back_populates="subscriber_lists")
    list: Mapped["List"] = relationship("List", back_populates="subscriber_lists")
    
    def __repr__(self) -> str:
        return f"<SubscriberList(subscriber_id={self.subscriber_id}, list_id={self.list_id})>"
