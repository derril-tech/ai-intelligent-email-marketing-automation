"""
Database models for SkyMail AI backend.

This module contains all SQLAlchemy models for the application.
Models are organized by domain and follow SQLAlchemy 2.0 async patterns.
"""

from .user import User, UserPreferences, UserRole
from .organization import Organization, OrganizationSettings, OrganizationLimits
from .campaign import Campaign, CampaignSchedule, CampaignSettings, CampaignAnalytics
from .subscriber import Subscriber, SubscriberPreferences, SubscriberEngagement
from .list import List, Segment, SegmentFilter
from .template import EmailTemplate, TemplateVariable
from .analytics import AnalyticsEvent, AnalyticsReport
from .integration import Integration, Webhook
from .file import Attachment, FileUpload

__all__ = [
    # User models
    "User",
    "UserPreferences", 
    "UserRole",
    
    # Organization models
    "Organization",
    "OrganizationSettings",
    "OrganizationLimits",
    
    # Campaign models
    "Campaign",
    "CampaignSchedule",
    "CampaignSettings", 
    "CampaignAnalytics",
    
    # Subscriber models
    "Subscriber",
    "SubscriberPreferences",
    "SubscriberEngagement",
    
    # List and segment models
    "List",
    "Segment",
    "SegmentFilter",
    
    # Template models
    "EmailTemplate",
    "TemplateVariable",
    
    # Analytics models
    "AnalyticsEvent",
    "AnalyticsReport",
    
    # Integration models
    "Integration",
    "Webhook",
    
    # File models
    "Attachment",
    "FileUpload",
]
