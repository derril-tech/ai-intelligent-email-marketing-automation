# SkyMail AI - Repository Map

This document provides a comprehensive overview of the SkyMail AI repository structure, explaining the purpose and organization of each folder and file.

## 📁 Root Directory Structure

```
ai-intelligent-email-marketing-automation/
├── frontend/                 # Next.js 14 + TypeScript frontend application
├── backend/                  # FastAPI + Python backend application
├── docs/                     # Project documentation and guides
├── scripts/                  # Development and deployment scripts
├── .github/                  # GitHub Actions CI/CD workflows
├── PROJECT_BRIEF.md          # Project requirements and specifications
├── PROMPT_DECLARATION.md     # AI collaboration guidelines
├── README.md                 # Main project README
└── .gitignore               # Git ignore patterns
```

## 🎨 Frontend Structure (`frontend/`)

The frontend is built with Next.js 14, TypeScript, and Tailwind CSS, following modern React patterns and best practices.

```
frontend/
├── src/
│   ├── app/                  # Next.js 13+ app directory
│   │   ├── (auth)/           # Authentication routes (login, signup)
│   │   ├── (dashboard)/      # Protected dashboard routes
│   │   ├── api/              # API routes (if needed)
│   │   ├── globals.css       # Global styles and Tailwind imports
│   │   ├── layout.tsx        # Root layout component
│   │   └── page.tsx          # Landing page
│   ├── components/           # Reusable React components
│   │   ├── ui/               # Base UI components (buttons, inputs, etc.)
│   │   ├── forms/            # Form components and validation
│   │   ├── layout/           # Layout components (header, sidebar, etc.)
│   │   ├── dashboard/        # Dashboard-specific components
│   │   ├── campaigns/        # Campaign management components
│   │   ├── analytics/        # Analytics and reporting components
│   │   ├── ai/               # AI-powered components
│   │   └── providers/        # Context providers (auth, theme, etc.)
│   ├── hooks/                # Custom React hooks
│   ├── lib/                  # Utility libraries and configurations
│   ├── types/                # TypeScript type definitions
│   ├── store/                # State management (Zustand stores)
│   ├── api/                  # API client and service functions
│   ├── utils/                # Utility functions
│   └── styles/               # Additional styles and themes
├── public/                   # Static assets
├── package.json              # Dependencies and scripts
├── next.config.js            # Next.js configuration
├── tailwind.config.js        # Tailwind CSS configuration
├── tsconfig.json             # TypeScript configuration
├── .env.example              # Environment variables template
└── README.md                 # Frontend-specific README
```

### Frontend Component Categories

- **UI Components**: Reusable base components (buttons, inputs, modals, etc.)
- **Form Components**: Form handling, validation, and submission logic
- **Layout Components**: Navigation, headers, sidebars, and page layouts
- **Dashboard Components**: Campaign management, analytics, and user interface
- **AI Components**: AI-powered features like content generation and optimization
- **Provider Components**: Context providers for global state management

## 🔧 Backend Structure (`backend/`)

The backend is built with FastAPI, SQLAlchemy, and follows clean architecture principles.

```
backend/
├── app/
│   ├── api/                  # API route definitions
│   │   └── v1/               # API version 1
│   │       ├── endpoints/    # Individual endpoint modules
│   │       │   ├── auth.py   # Authentication endpoints
│   │       │   ├── users.py  # User management endpoints
│   │       │   ├── campaigns.py # Campaign endpoints
│   │       │   ├── analytics.py # Analytics endpoints
│   │       │   └── ai.py     # AI service endpoints
│   │       └── api.py        # API router configuration
│   ├── core/                 # Core application modules
│   │   ├── config.py         # Configuration settings
│   │   ├── security.py       # Authentication and security
│   │   ├── database.py       # Database connection and session
│   │   ├── logging.py        # Logging configuration
│   │   └── exceptions.py     # Custom exception classes
│   ├── models/               # SQLAlchemy database models
│   │   ├── user.py           # User model
│   │   ├── campaign.py       # Campaign model
│   │   ├── email.py          # Email model
│   │   └── analytics.py      # Analytics model
│   ├── schemas/              # Pydantic schemas for validation
│   │   ├── user.py           # User schemas
│   │   ├── campaign.py       # Campaign schemas
│   │   └── common.py         # Common schemas
│   ├── services/             # Business logic services
│   │   ├── auth.py           # Authentication service
│   │   ├── email.py          # Email sending service
│   │   ├── ai.py             # AI integration service
│   │   └── analytics.py      # Analytics service
│   ├── utils/                # Utility functions
│   └── workers/              # Celery background tasks
├── alembic/                  # Database migrations
├── tests/                    # Test suite
│   ├── unit/                 # Unit tests
│   ├── integration/          # Integration tests
│   └── fixtures/             # Test data and fixtures
├── main.py                   # FastAPI application entry point
├── requirements.txt          # Python dependencies
├── alembic.ini              # Alembic configuration
├── .env.example             # Environment variables template
└── README.md                # Backend-specific README
```

### Backend Module Categories

- **API Layer**: FastAPI routes and endpoint handlers
- **Core Modules**: Configuration, security, database, and logging
- **Models**: SQLAlchemy database models and relationships
- **Schemas**: Pydantic models for request/response validation
- **Services**: Business logic and external service integrations
- **Workers**: Background task processing with Celery

## 📚 Documentation Structure (`docs/`)

```
docs/
├── REPO_MAP.md              # This file - repository structure guide
├── API_SPEC.md              # API documentation and specifications
├── CLAUDE.md                # AI collaboration guidelines and rules
├── DEPLOYMENT.md            # Deployment instructions and guides
├── DEVELOPMENT.md           # Development setup and guidelines
├── ARCHITECTURE.md          # System architecture documentation
└── TROUBLESHOOTING.md       # Common issues and solutions
```

## 🛠️ Scripts Structure (`scripts/`)

```
scripts/
├── dev.sh                   # Development environment setup
├── deploy.sh                # Production deployment script
├── backup.sh                # Database backup script
├── migrate.sh               # Database migration script
└── test.sh                  # Test execution script
```

## 🔄 CI/CD Structure (`.github/`)

```
.github/
├── workflows/
│   ├── ci.yml               # Continuous integration workflow
│   ├── deploy.yml           # Deployment workflow
│   └── security.yml         # Security scanning workflow
└── ISSUE_TEMPLATE/          # Issue templates
```

## 📋 File Naming Conventions

### Frontend
- **Components**: PascalCase (e.g., `CampaignBuilder.tsx`)
- **Hooks**: camelCase with "use" prefix (e.g., `useAuth.ts`)
- **Utilities**: camelCase (e.g., `formatDate.ts`)
- **Types**: PascalCase with "Type" suffix (e.g., `CampaignType.ts`)

### Backend
- **Modules**: snake_case (e.g., `campaign_service.py`)
- **Classes**: PascalCase (e.g., `CampaignService`)
- **Functions**: snake_case (e.g., `create_campaign`)
- **Constants**: UPPER_SNAKE_CASE (e.g., `MAX_EMAILS_PER_CAMPAIGN`)

## 🎯 Key Directories for Development

### For Frontend Development
- `frontend/src/components/` - Add new UI components here
- `frontend/src/hooks/` - Add custom React hooks here
- `frontend/src/store/` - Add Zustand stores here
- `frontend/src/api/` - Add API client functions here

### For Backend Development
- `backend/app/api/v1/endpoints/` - Add new API endpoints here
- `backend/app/services/` - Add business logic here
- `backend/app/models/` - Add database models here
- `backend/app/schemas/` - Add Pydantic schemas here

### For AI Features
- `frontend/src/components/ai/` - AI-powered frontend components
- `backend/app/services/ai.py` - AI integration service
- `backend/app/api/v1/endpoints/ai.py` - AI-related API endpoints

## 🔒 Security and Configuration

- **Environment Variables**: Use `.env.example` files as templates
- **Secrets**: Never commit API keys or sensitive data
- **Configuration**: Use `backend/app/core/config.py` for settings
- **Authentication**: JWT tokens with refresh mechanism
- **Rate Limiting**: Implemented at API level

## 📊 Monitoring and Logging

- **Frontend**: Error tracking with Sentry
- **Backend**: Structured logging with structlog
- **Database**: Query performance monitoring
- **API**: Request/response logging and metrics

This structure ensures a clean separation of concerns, maintainable code, and scalable architecture for the SkyMail AI email marketing automation platform.
