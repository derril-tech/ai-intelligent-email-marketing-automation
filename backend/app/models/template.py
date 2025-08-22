"""
Template models for SkyMail AI.

This module contains the EmailTemplate model for email template management.
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import String, Boolean, DateTime, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.core.database import Base


class EmailTemplate(Base):
    """Email template model for reusable email content."""
    
    __tablename__ = "email_templates"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Basic information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    category: Mapped[str] = mapped_column(String(100), nullable=False)  # welcome, promotional, newsletter, etc.
    
    # Content
    html: Mapped[str] = mapped_column(Text, nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    
    # Variables and configuration
    variables: Mapped[list] = mapped_column(JSON, default=list, nullable=False)  # List of template variables
    thumbnail: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    is_default: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    # Foreign keys
    organization_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    created_by: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    created_by_user: Mapped["User"] = relationship("User")
    
    def __repr__(self) -> str:
        return f"<EmailTemplate(id={self.id}, name='{self.name}', category='{self.category}')>"
    
    def get_variable_names(self) -> List[str]:
        """Get list of variable names used in the template."""
        return [var.get("name") for var in self.variables if var.get("name")]
    
    def has_variable(self, variable_name: str) -> bool:
        """Check if template uses a specific variable."""
        return variable_name in self.get_variable_names()


class TemplateVariable(Base):
    """Template variable model for defining template parameters."""
    
    __tablename__ = "template_variables"
    
    # Primary key
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    
    # Foreign key
    template_id: Mapped[str] = mapped_column(UUID(as_uuid=False), nullable=False, index=True)
    
    # Variable details
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    type: Mapped[str] = mapped_column(String(50), nullable=False)  # string, number, boolean, date, array, object
    required: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    default_value: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Validation
    validation_rules: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)  # min, max, pattern, etc.
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    template: Mapped["EmailTemplate"] = relationship("EmailTemplate")
    
    def __repr__(self) -> str:
        return f"<TemplateVariable(template_id={self.template_id}, name='{self.name}', type='{self.type}')>"
