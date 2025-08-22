"""
Fixtures and mock data for SkyMail AI backend development and testing.

This module contains sample data that can be used for development, testing, and seeding the database.
"""

from datetime import datetime, timedelta
from typing import Dict, List, Any
import uuid

# Sample user data
SAMPLE_USERS = [
    {
        "id": str(uuid.uuid4()),
        "email": "admin@skymail.ai",
        "first_name": "Admin",
        "last_name": "User",
        "hashed_password": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/RK.s5wJmG",  # password: admin123
        "role": "admin",
        "organization_id": "org-001",
        "is_active": True,
        "is_verified": True,
        "email_verified_at": datetime.utcnow(),
        "created_at": datetime.utcnow() - timedelta(days=30),
        "updated_at": datetime.utcnow(),
        "last_login_at": datetime.utcnow() - timedelta(hours=2)
    },
    {
        "id": str(uuid.uuid4()),
        "email": "manager@skymail.ai",
        "first_name": "Manager",
        "last_name": "User",
        "hashed_password": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/RK.s5wJmG",  # password: manager123
        "role": "manager",
        "organization_id": "org-001",
        "is_active": True,
        "is_verified": True,
        "email_verified_at": datetime.utcnow(),
        "created_at": datetime.utcnow() - timedelta(days=25),
        "updated_at": datetime.utcnow(),
        "last_login_at": datetime.utcnow() - timedelta(hours=1)
    },
    {
        "id": str(uuid.uuid4()),
        "email": "editor@skymail.ai",
        "first_name": "Editor",
        "last_name": "User",
        "hashed_password": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/RK.s5wJmG",  # password: editor123
        "role": "editor",
        "organization_id": "org-001",
        "is_active": True,
        "is_verified": True,
        "email_verified_at": datetime.utcnow(),
        "created_at": datetime.utcnow() - timedelta(days=20),
        "updated_at": datetime.utcnow(),
        "last_login_at": datetime.utcnow() - timedelta(hours=3)
    }
]

# Sample user preferences
SAMPLE_USER_PREFERENCES = [
    {
        "user_id": SAMPLE_USERS[0]["id"],
        "theme": "dark",
        "language": "en",
        "timezone": "America/New_York",
        "default_dashboard_view": "overview",
        "dashboard_widgets": {
            "campaigns": True,
            "subscribers": True,
            "analytics": True,
            "recent_activity": True
        },
        "refresh_interval": 300,
        "email_notifications": True,
        "push_notifications": True,
        "campaign_updates": True,
        "subscriber_activity": False,
        "system_alerts": True,
        "email_frequency": "immediate",
        "digest_summary": False,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    },
    {
        "user_id": SAMPLE_USERS[1]["id"],
        "theme": "light",
        "language": "en",
        "timezone": "Europe/London",
        "default_dashboard_view": "campaigns",
        "dashboard_widgets": {
            "campaigns": True,
            "analytics": True,
            "recent_activity": True
        },
        "refresh_interval": 600,
        "email_notifications": True,
        "push_notifications": False,
        "campaign_updates": True,
        "subscriber_activity": True,
        "system_alerts": True,
        "email_frequency": "daily",
        "digest_summary": True,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
]

# Sample organization data
SAMPLE_ORGANIZATIONS = [
    {
        "id": "org-001",
        "name": "SkyMail AI",
        "domain": "skymail.ai",
        "timezone": "UTC",
        "currency": "USD",
        "date_format": "MM/DD/YYYY",
        "time_format": "12h",
        "branding": {
            "logo": "/logo.png",
            "colors": {
                "primary": "#3B82F6",
                "secondary": "#1F2937",
                "accent": "#10B981"
            },
            "fonts": {
                "heading": "Inter",
                "body": "Inter"
            }
        },
        "compliance": {
            "gdpr_compliant": True,
            "ccpa_compliant": True,
            "can_spam_compliant": True,
            "unsubscribe_required": True,
            "physical_address": "123 Main St, City, State 12345"
        },
        "limits": {
            "subscribers": 100000,
            "campaigns_per_month": 1000,
            "emails_per_month": 1000000,
            "storage_gb": 100,
            "team_members": 50
        },
        "created_at": datetime.utcnow() - timedelta(days=30),
        "updated_at": datetime.utcnow()
    }
]

# Sample campaign data
SAMPLE_CAMPAIGNS = [
    {
        "id": str(uuid.uuid4()),
        "name": "Welcome Series - Day 1",
        "description": "First email in our welcome series for new subscribers",
        "status": "active",
        "type": "welcome",
        "subject": "Welcome to SkyMail AI! 🚀",
        "content": {
            "html": "<h1>Welcome to SkyMail AI!</h1><p>We're excited to have you on board.</p>",
            "text": "Welcome to SkyMail AI! We're excited to have you on board.",
            "template_id": "welcome-1",
            "variables": {
                "firstName": "{{firstName}}",
                "companyName": "SkyMail AI"
            }
        },
        "sender": {
            "name": "SkyMail AI Team",
            "email": "hello@skymail.ai",
            "reply_to": "support@skymail.ai"
        },
        "recipients": {
            "list_id": "list-001",
            "segment_id": None,
            "count": 1250
        },
        "schedule": {
            "type": "immediate",
            "send_at": None,
            "timezone": "UTC",
            "recurring": None
        },
        "settings": {
            "track_opens": True,
            "track_clicks": True,
            "track_unsubscribes": True,
            "allow_resubscribe": True,
            "max_send_rate": 1000,
            "retry_attempts": 3,
            "retry_delay": 300,
            "ai_optimization": True,
            "personalization": True
        },
        "analytics": {
            "sent": 1250,
            "delivered": 1230,
            "opened": 312,
            "clicked": 89,
            "unsubscribed": 5,
            "bounced": 20,
            "complaints": 0,
            "revenue": 2340,
            "open_rate": 25.4,
            "click_rate": 7.2,
            "click_to_open_rate": 28.5,
            "unsubscribe_rate": 0.4,
            "bounce_rate": 1.6
        },
        "organization_id": "org-001",
        "created_by": SAMPLE_USERS[0]["id"],
        "created_at": datetime.utcnow() - timedelta(hours=2),
        "updated_at": datetime.utcnow() - timedelta(hours=1),
        "sent_at": datetime.utcnow() - timedelta(hours=1)
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Product Launch Announcement",
        "description": "Announcing our new AI-powered features",
        "status": "draft",
        "type": "promotional",
        "subject": "🚀 New AI Features: Transform Your Email Marketing",
        "content": {
            "html": "<h1>New AI Features</h1><p>Discover how AI can transform your email marketing.</p>",
            "text": "New AI Features: Discover how AI can transform your email marketing.",
            "template_id": "product-launch",
            "variables": {
                "productName": "AI Personalization",
                "discount": "20%"
            }
        },
        "sender": {
            "name": "SkyMail AI",
            "email": "product@skymail.ai",
            "reply_to": "product@skymail.ai"
        },
        "recipients": {
            "list_id": None,
            "segment_id": "segment-001",
            "count": 8900
        },
        "schedule": {
            "type": "scheduled",
            "send_at": datetime.utcnow() + timedelta(days=1),
            "timezone": "UTC",
            "recurring": None
        },
        "settings": {
            "track_opens": True,
            "track_clicks": True,
            "track_unsubscribes": True,
            "allow_resubscribe": True,
            "max_send_rate": 1000,
            "retry_attempts": 3,
            "retry_delay": 300,
            "ai_optimization": True,
            "personalization": True
        },
        "analytics": {
            "sent": 0,
            "delivered": 0,
            "opened": 0,
            "clicked": 0,
            "unsubscribed": 0,
            "bounced": 0,
            "complaints": 0,
            "revenue": 0,
            "open_rate": 0,
            "click_rate": 0,
            "click_to_open_rate": 0,
            "unsubscribe_rate": 0,
            "bounce_rate": 0
        },
        "organization_id": "org-001",
        "created_by": SAMPLE_USERS[1]["id"],
        "created_at": datetime.utcnow() - timedelta(hours=4),
        "updated_at": datetime.utcnow() - timedelta(hours=2)
    }
]

# Sample subscriber data
SAMPLE_SUBSCRIBERS = [
    {
        "id": str(uuid.uuid4()),
        "email": "alice@example.com",
        "first_name": "Alice",
        "last_name": "Johnson",
        "phone": "+1-555-0123",
        "status": "active",
        "source": "website_signup",
        "tags": ["premium", "engaged"],
        "custom_fields": {
            "company": "Tech Corp",
            "industry": "Technology",
            "annual_revenue": "1000000"
        },
        "preferences": {
            "email_frequency": "weekly",
            "categories": ["newsletter", "product-updates"],
            "language": "en",
            "timezone": "America/New_York"
        },
        "engagement": {
            "total_opens": 45,
            "total_clicks": 12,
            "last_open_at": datetime.utcnow() - timedelta(hours=2),
            "last_click_at": datetime.utcnow() - timedelta(hours=8),
            "avg_open_rate": 85.2,
            "avg_click_rate": 22.1,
            "lifetime_value": 1250,
            "engagement_score": 92
        },
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(days=14),
        "updated_at": datetime.utcnow() - timedelta(hours=2),
        "subscribed_at": datetime.utcnow() - timedelta(days=14),
        "unsubscribed_at": None
    },
    {
        "id": str(uuid.uuid4()),
        "email": "bob@example.com",
        "first_name": "Bob",
        "last_name": "Smith",
        "phone": None,
        "status": "active",
        "source": "api_import",
        "tags": ["new", "trial"],
        "custom_fields": {
            "company": "Startup Inc",
            "industry": "E-commerce"
        },
        "preferences": {
            "email_frequency": "daily",
            "categories": ["product-updates", "promotions"],
            "language": "en",
            "timezone": "America/Los_Angeles"
        },
        "engagement": {
            "total_opens": 8,
            "total_clicks": 2,
            "last_open_at": datetime.utcnow() - timedelta(hours=12),
            "last_click_at": datetime.utcnow() - timedelta(hours=24),
            "avg_open_rate": 65.0,
            "avg_click_rate": 15.0,
            "lifetime_value": 0,
            "engagement_score": 45
        },
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(days=5),
        "updated_at": datetime.utcnow() - timedelta(hours=12),
        "subscribed_at": datetime.utcnow() - timedelta(days=5),
        "unsubscribed_at": None
    }
]

# Sample lists
SAMPLE_LISTS = [
    {
        "id": "list-001",
        "name": "Newsletter Subscribers",
        "description": "Main newsletter list for all subscribers",
        "type": "manual",
        "subscriber_count": 15420,
        "tags": ["newsletter", "main"],
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(days=30),
        "updated_at": datetime.utcnow()
    },
    {
        "id": "list-002",
        "name": "Product Updates",
        "description": "Subscribers interested in product updates",
        "type": "imported",
        "subscriber_count": 8900,
        "tags": ["product", "updates"],
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(days=25),
        "updated_at": datetime.utcnow() - timedelta(hours=8)
    }
]

# Sample segments
SAMPLE_SEGMENTS = [
    {
        "id": "segment-001",
        "name": "High Engagement Users",
        "description": "Users with high open and click rates",
        "filters": [
            {
                "field": "avg_open_rate",
                "operator": "greater_than",
                "value": 50
            },
            {
                "field": "avg_click_rate",
                "operator": "greater_than",
                "value": 10
            }
        ],
        "subscriber_count": 4200,
        "is_dynamic": True,
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(days=20),
        "updated_at": datetime.utcnow()
    },
    {
        "id": "segment-002",
        "name": "Recent Subscribers",
        "description": "Users who subscribed in the last 30 days",
        "filters": [
            {
                "field": "subscribed_at",
                "operator": "greater_than",
                "value": "2023-12-15T00:00:00Z"
            }
        ],
        "subscriber_count": 1250,
        "is_dynamic": True,
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(days=15),
        "updated_at": datetime.utcnow()
    }
]

# Sample email templates
SAMPLE_TEMPLATES = [
    {
        "id": str(uuid.uuid4()),
        "name": "Welcome Email",
        "description": "Standard welcome email for new subscribers",
        "category": "welcome",
        "html": "<h1>Welcome {{firstName}}!</h1><p>We're excited to have you on board.</p>",
        "text": "Welcome {{firstName}}! We're excited to have you on board.",
        "variables": [
            {
                "name": "firstName",
                "type": "string",
                "required": True,
                "description": "Subscriber's first name"
            },
            {
                "name": "companyName",
                "type": "string",
                "required": False,
                "default_value": "SkyMail AI",
                "description": "Company name"
            }
        ],
        "thumbnail": "/templates/welcome-email.jpg",
        "is_default": True,
        "organization_id": "org-001",
        "created_by": SAMPLE_USERS[0]["id"],
        "created_at": datetime.utcnow() - timedelta(days=30),
        "updated_at": datetime.utcnow()
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Product Launch",
        "description": "Template for product launch announcements",
        "category": "promotional",
        "html": "<h1>{{productName}} is Here!</h1><p>Get {{discount}} off today.</p>",
        "text": "{{productName}} is Here! Get {{discount}} off today.",
        "variables": [
            {
                "name": "productName",
                "type": "string",
                "required": True,
                "description": "Product name"
            },
            {
                "name": "discount",
                "type": "string",
                "required": False,
                "default_value": "20%",
                "description": "Discount percentage"
            }
        ],
        "thumbnail": "/templates/product-launch.jpg",
        "is_default": False,
        "organization_id": "org-001",
        "created_by": SAMPLE_USERS[1]["id"],
        "created_at": datetime.utcnow() - timedelta(days=25),
        "updated_at": datetime.utcnow() - timedelta(hours=8)
    }
]

# Sample AI recommendations
SAMPLE_AI_RECOMMENDATIONS = [
    {
        "id": str(uuid.uuid4()),
        "type": "subject_line",
        "title": "Optimize Subject Line for Higher Open Rates",
        "description": "Your subject line could be more engaging. Try adding urgency or personalization.",
        "confidence": 0.85,
        "impact": "high",
        "implementation": "Add 'Limited Time' or use subscriber's first name",
        "campaign_id": SAMPLE_CAMPAIGNS[1]["id"],
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(hours=1)
    },
    {
        "id": str(uuid.uuid4()),
        "type": "timing",
        "title": "Send at Optimal Time for Your Audience",
        "description": "Based on your subscribers' behavior, sending at 10 AM EST yields 23% higher open rates.",
        "confidence": 0.92,
        "impact": "medium",
        "implementation": "Schedule campaigns for 10 AM EST",
        "campaign_id": None,
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(hours=2)
    }
]

# Sample analytics events
SAMPLE_ANALYTICS_EVENTS = [
    {
        "id": str(uuid.uuid4()),
        "event_type": "email_sent",
        "campaign_id": SAMPLE_CAMPAIGNS[0]["id"],
        "subscriber_id": SAMPLE_SUBSCRIBERS[0]["id"],
        "data": {
            "email": "alice@example.com",
            "timestamp": datetime.utcnow() - timedelta(hours=1)
        },
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(hours=1)
    },
    {
        "id": str(uuid.uuid4()),
        "event_type": "email_opened",
        "campaign_id": SAMPLE_CAMPAIGNS[0]["id"],
        "subscriber_id": SAMPLE_SUBSCRIBERS[0]["id"],
        "data": {
            "email": "alice@example.com",
            "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
            "ip_address": "192.168.1.1",
            "timestamp": datetime.utcnow() - timedelta(minutes=30)
        },
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(minutes=30)
    }
]

# Sample integrations
SAMPLE_INTEGRATIONS = [
    {
        "id": str(uuid.uuid4()),
        "name": "SendGrid Email Provider",
        "type": "email_provider",
        "provider": "sendgrid",
        "status": "connected",
        "config": {
            "api_key": "SG.sample_key_123",
            "from_email": "hello@skymail.ai",
            "from_name": "SkyMail AI"
        },
        "last_sync_at": datetime.utcnow() - timedelta(hours=1),
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(days=30),
        "updated_at": datetime.utcnow() - timedelta(hours=1)
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Salesforce CRM",
        "type": "crm",
        "provider": "salesforce",
        "status": "connected",
        "config": {
            "instance_url": "https://company.salesforce.com",
            "access_token": "sample_token_123",
            "refresh_token": "sample_refresh_token_123"
        },
        "last_sync_at": datetime.utcnow() - timedelta(hours=6),
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(days=20),
        "updated_at": datetime.utcnow() - timedelta(hours=6)
    }
]

# Sample webhooks
SAMPLE_WEBHOOKS = [
    {
        "id": str(uuid.uuid4()),
        "name": "Campaign Events Webhook",
        "url": "https://api.example.com/webhooks/campaigns",
        "events": ["campaign.sent", "campaign.opened", "campaign.clicked"],
        "status": "active",
        "secret": "webhook_secret_123",
        "organization_id": "org-001",
        "created_at": datetime.utcnow() - timedelta(days=15),
        "updated_at": datetime.utcnow()
    }
]

# Export all sample data
__all__ = [
    "SAMPLE_USERS",
    "SAMPLE_USER_PREFERENCES",
    "SAMPLE_ORGANIZATIONS",
    "SAMPLE_CAMPAIGNS",
    "SAMPLE_SUBSCRIBERS",
    "SAMPLE_LISTS",
    "SAMPLE_SEGMENTS",
    "SAMPLE_TEMPLATES",
    "SAMPLE_AI_RECOMMENDATIONS",
    "SAMPLE_ANALYTICS_EVENTS",
    "SAMPLE_INTEGRATIONS",
    "SAMPLE_WEBHOOKS"
]
