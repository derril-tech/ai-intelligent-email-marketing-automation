# CLAUDE.md — Collaboration & Editing Guidelines

This document is Claude’s onboarding guide.  
It defines the **purpose of the project, coding conventions, editing rules, and collaboration workflow**.  
Claude should always respect these boundaries when generating code.

---

## 📌 Project Overview
- **Name:** SkyMail AI — Intelligent Email Marketing Automation  
- **Purpose:** Next-generation email marketing and automation system that combines advanced AI-driven personalization with seamless campaign automation to help marketers craft impactful content, optimize campaigns in real time, and maximize customer engagement.  
- **Target Users:** Marketers, email marketing teams, businesses of all sizes (10,000+ concurrent users)  
- **Goals:** Transform raw customer data into high-converting email campaigns with AI assistance, achieve 99.9% uptime, sub-2s dashboard loads, WCGA 2.1 AA compliance  
- **Tech Stack:**  
  - Frontend: Next.js 14 + React 18 + TypeScript + Tailwind CSS + Zustand + React Query  
  - Backend: FastAPI + Python 3.9+ + SQLAlchemy 2.0 + PostgreSQL + pgvector + Redis + Celery  
  - AI: LangChain + OpenAI GPT-4 + Anthropic Claude  
  - Services: SendGrid/SES/Mailgun, AWS S3/GCP Storage, WebSockets  

---

## 📂 Folder & File Structure
- **frontend/** → All UI code (React/TS components, pages, hooks, styles)  
- **backend/** → API, models, services, database, config  
- **docs/** → Specs (`REPO_MAP.md`, `API_SPEC.md`, `PROMPT_DECLARATION.md`, `CLAUDE.md`)  
- **scripts/** → Utility scripts (dev runner, seeders)  
- **.github/** → CI/CD workflows  

### Editable by Claude
- `frontend/src/**/*` (except `_INSTRUCTIONS.md`)  
- `backend/app/**/*` (except migrations unless asked)  
- Tests in `frontend/tests/` and `backend/tests/`  

### Do Not Touch
- Lockfiles (`package-lock.json`, `poetry.lock`, etc.)  
- CI/CD configs (`.github/workflows/*`) unless explicitly requested  
- Auto-generated code or migrations  
- This file (`CLAUDE.md`)  

---

## 🎨 Coding Conventions
- **Languages:** TypeScript (frontend), Python (backend)  
- **Style Guides:**  
  - Frontend: Prettier + ESLint (Airbnb rules)  
  - Backend: Black + ruff (PEP8)  
- **Naming:**  
  - Components: `PascalCase`  
  - Variables: `camelCase` (TS), `snake_case` (Python)  
  - Branches: `feature/…`, `fix/…`  
- **Commenting:**  
  - Document public components, functions, and non-obvious logic  
  - Use `// TODO:` or `# TODO:` for clear tasks  

---

## 🤝 AI Collaboration Rules
- Always respond with **full file rewrites** if >30 lines are changed.  
- Keep responses **concise in explanation, complete in code**.  
- Never remove error handling, logging, or comments unless replacing them with better versions.  
- Preserve imports and typing.  
- If ambiguity arises:  
  1. Ask up to **2 clarifying questions**  
  2. If unanswered, proceed with best guess and note assumptions  

---

## ✍️ Editing Rules
- **Editable Files:** All app source code under `frontend/src/` and `backend/app/`  
- **Avoid:** lockfiles, auto-generated files, CI configs  
- **Format of Responses:**  
  - Full file rewrites for large changes  
  - Patches (with clear diff context) for small fixes  
- **Error Handling:** must remain in place at all times  

---

## 📦 Project Dependencies
- **Frontend:** Next.js 14, React 18, TypeScript, Tailwind CSS, Zustand, React Query, Axios, React Hook Form, Framer Motion, Socket.io-client  
- **Backend:** FastAPI, Pydantic, SQLAlchemy 2.0, PostgreSQL, pgvector, Redis, Celery, LangChain, OpenAI, Anthropic, Structlog  
- **Services:** SendGrid/SES/Mailgun (email), AWS S3/GCP Storage (files), WebSockets (real-time), JWT/OAuth2 (auth)  
- **Environment:**  
  - Variables in `frontend/env.example` and `backend/env.example` must be respected  
  - Secrets should never be hardcoded  
  - Database URLs, API keys, and storage credentials are environment-specific  

---

## 🛠️ Workflow & Tools
- **Run locally:**  
  - Frontend: `cd frontend && npm run dev` (http://localhost:3000)  
  - Backend: `cd backend && uvicorn main:app --reload` (http://localhost:8000)  
- **FE ↔ BE boundary:** REST JSON via `/api/v1/*` + WebSocket for real-time updates  
- **Testing:**  
  - Frontend: Jest + React Testing Library + Coverage >90%  
  - Backend: Pytest + AsyncIO + Coverage >90%  
- **CI/CD:** GitHub Actions (lint, type-check, test, build, security scans)  
- **Deployment:** Vercel (Frontend) + Render/Railway (Backend) + PostgreSQL + Redis  

---

## 📚 Contextual Knowledge
- **Design System:** Tailwind CSS with custom color palette (primary: blue, secondary: gray, success: green, warning: yellow, error: red), Inter font family, dark/light mode support, responsive breakpoints  
- **Domain Rules:** Multi-tenant architecture (organization-scoped data), GDPR/CCPA compliance required, email deliverability best practices, AI-generated content must be reviewable before sending  
- **Scaffolding Rules:** Each feature follows CRUD pattern with proper validation, all database models use UUIDs, async/await patterns throughout backend, React Query for state management  
- **UX Principles:** WCAG 2.1 AA compliance mandatory, loading/error/empty states required for all data fetching, micro-interactions for better UX, mobile-first responsive design, real-time updates via WebSockets  

---

## ✅ Examples

### Good Answer Example
```tsx
// Good: Full file rewrite, proper types, loading/error states, accessibility
'use client';

import { useEffect, useState } from 'react';
import { useQuery } from 'react-query';
import { User } from '@/types';
import { fetchUsers } from '@/api/users';
import { UsersIcon } from '@heroicons/react/24/outline';

// CLAUDE_TASK: Fetch and display user list with proper error handling and accessibility
export default function UserList() {
  const { data: users, isLoading, error } = useQuery<User[]>('users', fetchUsers, {
    staleTime: 5 * 60 * 1000, // 5 minutes
    retry: 3,
  });

  if (isLoading) {
    return (
      <div className="animate-pulse space-y-4" role="status" aria-label="Loading users">
        {[...Array(3)].map((_, i) => (
          <div key={i} className="h-16 bg-gray-200 dark:bg-gray-700 rounded-lg" />
        ))}
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-8" role="alert">
        <div className="text-red-600 dark:text-red-400 mb-2">Failed to load users</div>
        <button onClick={() => window.location.reload()} className="btn-primary">
          Try Again
        </button>
      </div>
    );
  }

  if (!users?.length) {
    return (
      <div className="text-center py-12">
        <UsersIcon className="h-16 w-16 text-gray-400 mx-auto mb-4" />
        <p className="text-gray-600 dark:text-gray-300">No users found</p>
      </div>
    );
  }

  return (
    <ul className="space-y-2" role="list">
      {users.map((user) => (
        <li key={user.id} className="card hover-lift p-4">
          <div className="flex items-center space-x-3">
            <div className="w-10 h-10 bg-blue-600 rounded-full flex items-center justify-center text-white font-semibold">
              {user.initials}
            </div>
            <div>
              <p className="font-medium text-gray-900 dark:text-white">{user.full_name}</p>
              <p className="text-sm text-gray-500 dark:text-gray-400">{user.email}</p>
            </div>
          </div>
        </li>
      ))}
    </ul>
  );
}
```

### Bad Answer Example
```tsx
// Bad: Missing types, no error handling, poor accessibility, hardcoded data
export default function UserList() {
  const [users, setUsers] = useState([]);
  
  useEffect(() => {
    fetch('/api/users').then(res => res.json()).then(setUsers);
  }, []);

  return (
    <div>
      {users.map(user => (
        <div key={user.id}>
          <span>{user.name}</span>
          <span>{user.email}</span>
        </div>
      ))}
    </div>
  );
}
```

### Backend Example (Good)
```python
# Good: Proper async/await, error handling, type hints, logging
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
import structlog

from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse, UserCreate
from app.services.user_service import UserService

logger = structlog.get_logger()
router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=List[UserResponse])
async def get_users(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
) -> List[UserResponse]:
    """Get list of users with pagination."""
    try:
        users = await UserService.get_users(db, skip=skip, limit=limit)
        logger.info("Retrieved users", count=len(users), skip=skip, limit=limit)
        return [UserResponse.from_orm(user) for user in users]
    except Exception as e:
        logger.error("Failed to retrieve users", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve users"
        )

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    db: AsyncSession = Depends(get_db)
) -> UserResponse:
    """Create a new user."""
    try:
        user = await UserService.create_user(db, user_data)
        logger.info("Created user", user_id=user.id, email=user.email)
        return UserResponse.from_orm(user)
    except ValueError as e:
        logger.warning("Invalid user data", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error("Failed to create user", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create user"
        )
```

### Backend Example (Bad)
```python
# Bad: No error handling, no logging, no type hints, synchronous operations
from fastapi import APIRouter
from sqlalchemy.orm import Session

router = APIRouter()

@router.get("/users")
def get_users(db: Session):
    users = db.query(User).all()
    return users

@router.post("/users")
def create_user(user_data, db: Session):
    user = User(**user_data.dict())
    db.add(user)
    db.commit()
    return user
```

---

## 🚨 Critical Implementation Reminders

### Must-Have Features (Non-Negotiable)
1. **AI-Powered Content Generation**: GPT-4 integration for subject lines and email content
2. **Real-time Campaign Tracking**: WebSocket updates for live campaign metrics
3. **Drag-and-Drop Email Builder**: Visual email template editor with component library
4. **Advanced Segmentation**: Dynamic subscriber segments with behavioral triggers
5. **Multi-tenant Architecture**: Organization-scoped data isolation and security
6. **Deliverability Optimization**: SPF/DKIM/DMARC, IP warming, reputation management
7. **A/B Testing**: Statistical significance testing for subject lines and content
8. **Automation Workflows**: Drip campaigns, triggered emails, lifecycle marketing

### Code Quality Standards
- **TypeScript**: Strict mode enabled, no `any` types in production
- **Error Handling**: Comprehensive try/catch blocks with user-friendly messages
- **Loading States**: Every data fetch must have loading, error, and empty states
- **Accessibility**: All interactive elements keyboard accessible with ARIA labels
- **Performance**: Bundle analysis, lazy loading, image optimization mandatory
- **Security**: Input validation, SQL injection prevention, XSS protection

### Performance Benchmarks
- **Frontend**: <2s initial load, <500ms navigation, <100ms interactions
- **Backend**: <200ms API responses, <1s database queries, <5s file uploads
- **Database**: <100ms read queries, <500ms write operations
- **Email Delivery**: <30s queue processing, <5min delivery time

### Security Checklist
- [ ] JWT tokens with proper expiration and refresh
- [ ] Rate limiting on all endpoints
- [ ] Input validation and sanitization
- [ ] SQL injection prevention (use ORM)
- [ ] XSS protection (sanitize user input)
- [ ] CORS properly configured
- [ ] HTTPS enforced in production
- [ ] Secrets stored in environment variables
- [ ] Regular security dependency updates

---

## 🔄 Development Workflow

### Feature Development Process
1. **Plan**: Review requirements and create implementation plan
2. **Implement**: Write code following conventions and patterns
3. **Test**: Create unit and integration tests
4. **Review**: Self-review for quality and security
5. **Document**: Update documentation if needed

### Code Review Checklist
- [ ] TypeScript types are strict and accurate
- [ ] Error handling is comprehensive
- [ ] Loading and empty states implemented
- [ ] Accessibility requirements met
- [ ] Performance considerations addressed
- [ ] Security best practices followed
- [ ] Tests cover main functionality
- [ ] Documentation updated

### Deployment Checklist
- [ ] All tests passing
- [ ] Environment variables configured
- [ ] Database migrations applied
- [ ] Security scan completed
- [ ] Performance benchmarks met
- [ ] Documentation updated
- [ ] Rollback plan prepared

---

## 📞 Support & Resources

### When to Ask for Help
- **Technical Issues**: Complex bugs, performance problems, security concerns
- **Architecture Decisions**: Major design changes, technology choices
- **Business Logic**: Domain-specific requirements, compliance needs
- **Integration Problems**: Third-party service issues, API compatibility

### Available Resources
- **Documentation**: `docs/` folder contains comprehensive guides
- **Examples**: Check existing code for patterns and conventions
- **Testing**: Use test files as reference for expected behavior
- **API Spec**: `docs/API_SPEC.md` for endpoint documentation

### Emergency Procedures
- **Critical Bugs**: Document issue, create fix, test thoroughly
- **Security Issues**: Immediate fix, security review, user notification
- **Performance Problems**: Profile, optimize, monitor improvements
- **Data Issues**: Backup verification, recovery procedures, prevention measures




