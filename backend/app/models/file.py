"""
File models for SkyMail AI.

This module contains the Attachment and FileUpload models for file management.
"""

from datetime import datetime
from typing import Optional
from sqlalchemy import String, Boolean, DateTime, Text, JSON, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.core.database import Base


class Attachment(Base):
    """Attachment model for email attachments."""
    
    __tablename__ = "attachments"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # File information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    size: Mapped[int] = mapped_column(Integer, nullable=False)  # Size in bytes
    type: Mapped[str] = mapped_column(String(100), nullable=False)  # MIME type
    url: Mapped[str] = mapped_column(String(500), nullable=False)  # Storage URL
    
    # Metadata
    metadata: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)  # Additional file metadata
    
    # Foreign keys
    campaign_id: Mapped[Optional[str]] = mapped_column(UUID(as_uuid=False), nullable=True, index=True)
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    uploaded_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    def __repr__(self) -> str:
        return f"<Attachment(id={self.id}, name='{self.name}', size={self.size})>"
    
    @property
    def size_mb(self) -> float:
        """Get file size in megabytes."""
        return self.size / (1024 * 1024)
    
    @property
    def is_image(self) -> bool:
        """Check if file is an image."""
        return self.type.startswith('image/')


class FileUpload(Base):
    """File upload model for tracking upload progress."""
    
    __tablename__ = "file_uploads"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # File information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    size: Mapped[int] = mapped_column(Integer, nullable=False)  # Size in bytes
    type: Mapped[str] = mapped_column(String(100), nullable=False)  # MIME type
    
    # Upload status
    status: Mapped[str] = mapped_column(String(20), default="uploading", nullable=False)  # uploading, processing, completed, failed
    progress: Mapped[int] = mapped_column(Integer, default=0, nullable=False)  # Progress percentage (0-100)
    
    # Storage information
    url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)  # Final storage URL
    storage_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)  # Storage path
    
    # Error handling
    error: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # Error message if failed
    
    # Foreign keys
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    uploaded_by: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    def __repr__(self) -> str:
        return f"<FileUpload(id={self.id}, name='{self.name}', status='{self.status}', progress={self.progress}%)>"
    
    @property
    def is_completed(self) -> bool:
        """Check if upload is completed."""
        return self.status == "completed"
    
    @property
    def is_failed(self) -> bool:
        """Check if upload failed."""
        return self.status == "failed"
    
    @property
    def size_mb(self) -> float:
        """Get file size in megabytes."""
        return self.size / (1024 * 1024)
