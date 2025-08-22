# SkyMail AI - API Specification

This document provides comprehensive API documentation for the SkyMail AI email marketing automation platform.

## 🔗 Base URL

- **Development**: `http://localhost:8000`
- **Staging**: `https://api-staging.skymail.ai`
- **Production**: `https://api.skymail.ai`

## 🔐 Authentication

All API endpoints require authentication using JWT tokens, except for public endpoints.

### Authentication Flow

1. **Login**: `POST /api/v1/auth/login`
2. **Receive Access Token**: Valid for 30 minutes
3. **Refresh Token**: `POST /api/v1/auth/refresh` (valid for 7 days)
4. **Include in Headers**: `Authorization: Bearer <access_token>`

### Headers

```
Authorization: Bearer <access_token>
Content-Type: application/json
Accept: application/json
```

## 📋 API Endpoints

### Authentication Endpoints

#### POST /api/v1/auth/register
Register a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123",
  "first_name": "John",
  "last_name": "Doe",
  "company_name": "Acme Corp"
}
```

**Response (201):**
```json
{
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "company_name": "Acme Corp",
    "created_at": "2024-01-01T00:00:00Z"
  },
  "access_token": "jwt_token",
  "refresh_token": "refresh_token"
}
```

#### POST /api/v1/auth/login
Authenticate user and receive tokens.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Response (200):**
```json
{
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe"
  },
  "access_token": "jwt_token",
  "refresh_token": "refresh_token"
}
```

#### POST /api/v1/auth/refresh
Refresh access token using refresh token.

**Request Body:**
```json
{
  "refresh_token": "refresh_token"
}
```

**Response (200):**
```json
{
  "access_token": "new_jwt_token",
  "refresh_token": "new_refresh_token"
}
```

#### POST /api/v1/auth/logout
Logout user and invalidate tokens.

**Response (200):**
```json
{
  "message": "Successfully logged out"
}
```

### User Management Endpoints

#### GET /api/v1/users/me
Get current user profile.

**Response (200):**
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "company_name": "Acme Corp",
  "subscription_plan": "pro",
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### PUT /api/v1/users/me
Update current user profile.

**Request Body:**
```json
{
  "first_name": "John",
  "last_name": "Smith",
  "company_name": "New Corp"
}
```

**Response (200):**
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Smith",
  "company_name": "New Corp",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

### Campaign Management Endpoints

#### GET /api/v1/campaigns
Get list of user campaigns with pagination.

**Query Parameters:**
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 20, max: 100)
- `status`: Filter by status (draft, scheduled, active, completed, paused)
- `search`: Search by campaign name

**Response (200):**
```json
{
  "campaigns": [
    {
      "id": "uuid",
      "name": "Welcome Series",
      "subject": "Welcome to our platform!",
      "status": "active",
      "created_at": "2024-01-01T00:00:00Z",
      "scheduled_at": "2024-01-01T10:00:00Z",
      "sent_count": 1500,
      "open_rate": 0.25,
      "click_rate": 0.08
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 45,
    "pages": 3
  }
}
```

#### POST /api/v1/campaigns
Create a new email campaign.

**Request Body:**
```json
{
  "name": "Welcome Series",
  "subject": "Welcome to our platform!",
  "content": "<html>...</html>",
  "sender_name": "John Doe",
  "sender_email": "john@company.com",
  "reply_to": "support@company.com",
  "scheduled_at": "2024-01-01T10:00:00Z",
  "segment_id": "uuid",
  "ai_optimization": true
}
```

**Response (201):**
```json
{
  "id": "uuid",
  "name": "Welcome Series",
  "subject": "Welcome to our platform!",
  "status": "draft",
  "created_at": "2024-01-01T00:00:00Z",
  "scheduled_at": "2024-01-01T10:00:00Z"
}
```

#### GET /api/v1/campaigns/{campaign_id}
Get campaign details.

**Response (200):**
```json
{
  "id": "uuid",
  "name": "Welcome Series",
  "subject": "Welcome to our platform!",
  "content": "<html>...</html>",
  "sender_name": "John Doe",
  "sender_email": "john@company.com",
  "reply_to": "support@company.com",
  "status": "active",
  "created_at": "2024-01-01T00:00:00Z",
  "scheduled_at": "2024-01-01T10:00:00Z",
  "sent_at": "2024-01-01T10:00:00Z",
  "segment": {
    "id": "uuid",
    "name": "New Users",
    "subscriber_count": 2500
  },
  "analytics": {
    "sent_count": 1500,
    "delivered_count": 1480,
    "opened_count": 370,
    "clicked_count": 120,
    "bounced_count": 20,
    "unsubscribed_count": 15,
    "open_rate": 0.25,
    "click_rate": 0.08,
    "bounce_rate": 0.013,
    "unsubscribe_rate": 0.01
  }
}
```

#### PUT /api/v1/campaigns/{campaign_id}
Update campaign details.

**Request Body:**
```json
{
  "name": "Updated Welcome Series",
  "subject": "Welcome to our amazing platform!",
  "content": "<html>Updated content...</html>",
  "scheduled_at": "2024-01-01T11:00:00Z"
}
```

**Response (200):**
```json
{
  "id": "uuid",
  "name": "Updated Welcome Series",
  "subject": "Welcome to our amazing platform!",
  "status": "draft",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### DELETE /api/v1/campaigns/{campaign_id}
Delete campaign (only if in draft status).

**Response (204):** No content

#### POST /api/v1/campaigns/{campaign_id}/send
Send campaign immediately.

**Response (200):**
```json
{
  "message": "Campaign scheduled for sending",
  "campaign_id": "uuid",
  "estimated_recipients": 2500
}
```

#### POST /api/v1/campaigns/{campaign_id}/pause
Pause active campaign.

**Response (200):**
```json
{
  "message": "Campaign paused successfully",
  "campaign_id": "uuid"
}
```

### Subscriber Management Endpoints

#### GET /api/v1/subscribers
Get list of subscribers with pagination.

**Query Parameters:**
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 20, max: 100)
- `status`: Filter by status (active, unsubscribed, bounced)
- `search`: Search by email or name

**Response (200):**
```json
{
  "subscribers": [
    {
      "id": "uuid",
      "email": "user@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "status": "active",
      "subscribed_at": "2024-01-01T00:00:00Z",
      "last_email_sent": "2024-01-01T10:00:00Z",
      "tags": ["new-user", "premium"]
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 1500,
    "pages": 75
  }
}
```

#### POST /api/v1/subscribers
Add new subscriber.

**Request Body:**
```json
{
  "email": "newuser@example.com",
  "first_name": "Jane",
  "last_name": "Smith",
  "tags": ["new-signup"],
  "segment_id": "uuid"
}
```

**Response (201):**
```json
{
  "id": "uuid",
  "email": "newuser@example.com",
  "first_name": "Jane",
  "last_name": "Smith",
  "status": "active",
  "subscribed_at": "2024-01-01T00:00:00Z"
}
```

#### PUT /api/v1/subscribers/{subscriber_id}
Update subscriber information.

**Request Body:**
```json
{
  "first_name": "Jane",
  "last_name": "Johnson",
  "tags": ["premium", "engaged"]
}
```

**Response (200):**
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "first_name": "Jane",
  "last_name": "Johnson",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

#### DELETE /api/v1/subscribers/{subscriber_id}
Unsubscribe subscriber.

**Response (200):**
```json
{
  "message": "Subscriber unsubscribed successfully",
  "subscriber_id": "uuid"
}
```

### AI-Powered Features Endpoints

#### POST /api/v1/ai/generate-content
Generate email content using AI.

**Request Body:**
```json
{
  "campaign_type": "welcome",
  "brand_voice": "professional",
  "target_audience": "new customers",
  "key_message": "Welcome to our platform",
  "tone": "friendly",
  "length": "medium"
}
```

**Response (200):**
```json
{
  "subject": "Welcome to [Company Name] - Let's Get Started!",
  "content": "<html><body>...</body></html>",
  "plain_text": "Welcome to our platform...",
  "suggestions": [
    "Consider adding a personalization token",
    "Include a clear call-to-action"
  ]
}
```

#### POST /api/v1/ai/optimize-campaign
Get AI-powered campaign optimization suggestions.

**Request Body:**
```json
{
  "campaign_id": "uuid",
  "optimization_type": "subject_line"
}
```

**Response (200):**
```json
{
  "suggestions": [
    {
      "type": "subject_line",
      "current": "Welcome to our platform",
      "suggested": "Welcome to [Company Name] - Your Journey Starts Here!",
      "confidence": 0.85,
      "reasoning": "More personalized and engaging"
    }
  ],
  "overall_score": 0.78
}
```

#### POST /api/v1/ai/segment-subscribers
AI-powered subscriber segmentation.

**Request Body:**
```json
{
  "criteria": {
    "engagement_level": "high",
    "purchase_history": "recent",
    "demographics": "age_25_35"
  },
  "segment_name": "High-Value Customers"
}
```

**Response (200):**
```json
{
  "segment_id": "uuid",
  "segment_name": "High-Value Customers",
  "subscriber_count": 450,
  "criteria": {
    "engagement_level": "high",
    "purchase_history": "recent",
    "demographics": "age_25_35"
  }
}
```

### Analytics Endpoints

#### GET /api/v1/analytics/overview
Get overall analytics dashboard data.

**Query Parameters:**
- `date_from`: Start date (YYYY-MM-DD)
- `date_to`: End date (YYYY-MM-DD)

**Response (200):**
```json
{
  "total_subscribers": 15000,
  "new_subscribers_this_month": 1200,
  "total_campaigns": 45,
  "active_campaigns": 8,
  "average_open_rate": 0.28,
  "average_click_rate": 0.09,
  "total_emails_sent": 250000,
  "revenue_generated": 45000.00,
  "top_performing_campaigns": [
    {
      "id": "uuid",
      "name": "Welcome Series",
      "open_rate": 0.35,
      "click_rate": 0.12
    }
  ]
}
```

#### GET /api/v1/analytics/campaigns/{campaign_id}
Get detailed campaign analytics.

**Response (200):**
```json
{
  "campaign_id": "uuid",
  "name": "Welcome Series",
  "sent_count": 1500,
  "delivered_count": 1480,
  "opened_count": 370,
  "clicked_count": 120,
  "bounced_count": 20,
  "unsubscribed_count": 15,
  "open_rate": 0.25,
  "click_rate": 0.08,
  "bounce_rate": 0.013,
  "unsubscribe_rate": 0.01,
  "revenue": 2500.00,
  "conversions": 45,
  "conversion_rate": 0.03,
  "timeline": [
    {
      "date": "2024-01-01",
      "sent": 500,
      "opened": 125,
      "clicked": 40
    }
  ],
  "device_breakdown": {
    "desktop": 0.45,
    "mobile": 0.40,
    "tablet": 0.15
  },
  "location_breakdown": {
    "US": 0.60,
    "UK": 0.15,
    "Canada": 0.10,
    "Other": 0.15
  }
}
```

### WebSocket Endpoints

#### WebSocket /api/v1/ws/campaigns/{campaign_id}
Real-time campaign updates.

**Connection:**
```
wss://api.skymail.ai/api/v1/ws/campaigns/{campaign_id}
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Events:**
- `campaign_started`: Campaign sending started
- `campaign_progress`: Sending progress update
- `campaign_completed`: Campaign sending completed
- `analytics_update`: Real-time analytics update

**Message Format:**
```json
{
  "event": "campaign_progress",
  "data": {
    "campaign_id": "uuid",
    "sent_count": 750,
    "total_count": 1500,
    "progress": 0.5
  },
  "timestamp": "2024-01-01T10:30:00Z"
}
```

## 📊 Error Responses

### Standard Error Format

```json
{
  "error": {
    "type": "ValidationError",
    "message": "Invalid email format",
    "status_code": 400,
    "details": {
      "field": "email",
      "value": "invalid-email"
    }
  }
}
```

### Common HTTP Status Codes

- **200**: Success
- **201**: Created
- **204**: No Content
- **400**: Bad Request
- **401**: Unauthorized
- **403**: Forbidden
- **404**: Not Found
- **422**: Validation Error
- **429**: Rate Limited
- **500**: Internal Server Error

### Rate Limiting

- **Authentication endpoints**: 5 requests per minute
- **Campaign endpoints**: 100 requests per hour
- **Analytics endpoints**: 1000 requests per hour
- **AI endpoints**: 50 requests per hour

Rate limit headers:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640995200
```

## 🔒 Security

### CORS Policy
- **Allowed Origins**: Configured per environment
- **Methods**: GET, POST, PUT, DELETE, OPTIONS
- **Headers**: Authorization, Content-Type, Accept
- **Credentials**: true

### Data Validation
- All input data validated using Pydantic schemas
- SQL injection protection via SQLAlchemy ORM
- XSS protection via content sanitization
- File upload validation and virus scanning

### Privacy Compliance
- GDPR compliant data handling
- CCPA compliance for California users
- Data retention policies enforced
- Right to be forgotten implementation

## 📈 Pagination

All list endpoints support pagination with the following format:

**Query Parameters:**
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 20, max: 100)

**Response Format:**
```json
{
  "data": [...],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 150,
    "pages": 8,
    "has_next": true,
    "has_prev": false
  }
}
```

## 🔄 Webhooks

### Webhook Configuration

**POST /api/v1/webhooks**
Configure webhook endpoints.

**Request Body:**
```json
{
  "url": "https://your-app.com/webhooks",
  "events": ["campaign.sent", "subscriber.subscribed"],
  "secret": "webhook_secret"
}
```

### Webhook Events

- `campaign.sent`: Campaign sent successfully
- `campaign.opened`: Email opened by subscriber
- `campaign.clicked`: Link clicked in email
- `subscriber.subscribed`: New subscriber added
- `subscriber.unsubscribed`: Subscriber unsubscribed
- `subscriber.bounced`: Email bounced

### Webhook Payload

```json
{
  "event": "campaign.sent",
  "timestamp": "2024-01-01T10:00:00Z",
  "data": {
    "campaign_id": "uuid",
    "subscriber_id": "uuid",
    "email": "user@example.com"
  },
  "signature": "sha256_signature"
}
```

This API specification provides a comprehensive guide for integrating with the SkyMail AI platform, ensuring secure and efficient email marketing automation.
