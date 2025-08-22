# THE PROJECT BRIEF #

# Project Name #
Intelligent Email Marketing Automation

# Product Description / Presentation #

Intelligent Email Marketing Automation — Product Brief & Architecture

SkyMail AI — Intelligent Email Marketing Automation

Product Description / Presentation
SkyMail AI is the next-generation email marketing and automation system, redefining how businesses engage with their customers. By blending advanced AI-driven personalization with seamless campaign automation, SkyMail AI helps marketers craft impactful content, optimize campaigns in real time, and maximize customer engagement. Teams love it for its ease of use, scalable infrastructure, and ability to transform raw customer data into high-converting email campaigns that feel authentically personal. With SkyMail AI, every campaign is intelligent, adaptive, and results-driven.
Framework Choice and Why
Framework: LangChain + Multi-LLM Integration (OpenAI GPT-4 + Anthropic Claude)
LangChain provides the orchestration layer for chaining together prompt templates, vector database retrievals, and multi-agent workflows. GPT-4 powers intelligent content generation and campaign optimization, while Claude handles advanced reasoning for complex marketing workflows. Together, they provide a reliable, scalable, and future-proof foundation for intelligent automation in email marketing.
________________________________________
1. BACKEND ARCHITECTURE
•	Framework: FastAPI (Python 3.9+)
•	Authentication & Security: JWT authentication, OAuth2 for third-party integrations
•	Database:
o	PostgreSQL for structured email campaign and user data
o	pgvector extension for AI-powered personalization & similarity search
o	Redis for caching templates, user segments, and campaign stats
•	Email Processing: Asynchronous task queues with Celery + Redis
•	AI Orchestration: LangChain pipelines coordinating GPT-4 (content generation) and Claude (workflow reasoning)
•	API Layer: RESTful endpoints with OpenAPI/Swagger documentation
•	WebSockets: Real-time campaign tracking & live updates
•	File Management: Cloud storage integration (AWS S3 or GCP Storage) for email assets
•	Logging & Monitoring: Structured logging with ELK stack, Prometheus for metrics
2. FRONTEND ARCHITECTURE
•	Framework: Next.js 14 + React 18 + TypeScript
•	Styling: Tailwind CSS with theme customization (dark/light mode)
•	UI Components: Accessible, WCAG 2.1 AA compliant React components
•	State Management: React Context + Zustand for scalability
•	Real-time Updates: WebSocket integration for campaign dashboards
•	Campaign Builder: Drag-and-drop email template editor
•	Analytics Dashboard: Real-time metrics visualization (open rates, click-through, conversions)
•	User Management UI: Role-based access, campaign permissions
•	Notifications: In-app + email alerts for campaign milestones
3. DESIGN REQUIREMENTS (UI/UX)
•	Sleek, modern interface with professional branding options
•	Clear navigation flows for campaign creation, segmentation, and analytics
•	Accessibility-first: WCAG 2.1 AA compliance
•	Mobile-first layouts for campaign monitoring on-the-go
•	Micro-interactions: hover effects, real-time previews
•	Dynamic dashboards with smooth animations and transitions
4. CORE INTEGRATIONS
•	AI Providers: OpenAI GPT-4 + Anthropic Claude (via LangChain)
•	Email Services: Integration-ready (SendGrid, Amazon SES, Mailgun)
•	Auth: JWT, OAuth2 (Google Workspace, Microsoft 365)
•	Storage: AWS S3, GCP Cloud Storage, or Azure Blob
•	Notifications: Email + Slack/MS Teams integration
•	Analytics: Google Analytics 4 + custom attribution tracking
5. DELIVERABLES REQUIRED
•	Full Next.js 14 frontend with TypeScript + Tailwind CSS
•	FastAPI backend with JWT authentication & SQLAlchemy ORM
•	PostgreSQL + pgvector schema for AI-driven personalization
•	Real-time WebSocket server for campaign updates
•	AI orchestration (LangChain + GPT-4 + Claude)
•	File upload + storage integration for marketing assets
•	Email delivery integrations (SendGrid/SES/Mailgun)
•	Comprehensive testing suite & documentation
•	Deployment pipelines (Vercel frontend, Render backend)
6. SUCCESS CRITERIA
•	Production-ready, fully deployable system
•	Scale: 10,000+ concurrent marketers
•	Uptime: 99.9% with fallback handling
•	Performance: sub-2s dashboard load, sub-500ms campaign updates
•	WCAG-compliant UI
•	Unit/integration test coverage >90%
•	Secure storage & processing of customer data (GDPR/CCPA compliant)
7. IMPLEMENTATION GUIDELINES
•	React: hooks, custom hooks, context for shared state
•	TypeScript: strict typing for email + campaign data
•	FastAPI: async-first, dependency injection for clean code
•	SQLAlchemy 2.0 syntax with async sessions
•	Redis caching for campaign queries
•	Environment variable-driven config (12-factor app)
•	Git hooks: lint-staged, pre-commit checks
•	CI/CD: GitHub Actions pipeline for build/test/deploy
8. SECURITY & COMPLIANCE
•	JWT + OAuth2 authentication
•	Rate limiting & input validation
•	HTTPS enforced end-to-end
•	Email encryption (TLS for SMTP)
•	GDPR/CCPA compliance for data handling
•	Regular security scans (Snyk, Bandit)
•	Role-based access control (RBAC)
•	Secure API keys & secrets via environment variables
________________________________________
CRITICAL PROMPTS FOR CLAUDE
Prompt 1: Project Setup & Architecture
"Generate a complete project scaffold for SkyMail AI with Next.js 14 + TypeScript frontend, FastAPI backend with JWT auth, PostgreSQL + pgvector database, Redis caching, and LangChain AI orchestration. Include all necessary configuration files, environment variables, and deployment configs (Vercel + Render)."
Prompt 2: Backend Core Implementation
"Implement FastAPI backend for SkyMail AI with SQLAlchemy 2.0 async models, JWT authentication, AI orchestration with LangChain, OpenAI GPT-4 and Claude integrations, REST API endpoints for email campaigns, real-time WebSocket updates, and logging/error handling."
Prompt 3: Frontend Components & UI
"Build the SkyMail AI frontend in Next.js 14 + TypeScript. Implement campaign builder UI (drag-and-drop), campaign analytics dashboard, responsive Tailwind CSS design, dark/light mode, WebSocket live updates, role-based access, and WCAG 2.1 AA compliant components."
Prompt 4: AI Features & Email Workflows
"Integrate AI-powered email content generation and campaign optimization. Use GPT-4 for content, Claude for workflow reasoning. Implement personalization with pgvector, file upload for email assets, and real-time optimization feedback."
Prompt 5: Deployment & Optimization
"Prepare SkyMail AI for production deployment. Optimize Vercel frontend and Render backend performance, configure CI/CD pipeline, add API docs (Swagger/OpenAPI), enforce GDPR/CCPA compliance, ensure 99.9% uptime, and implement monitoring and alerting."






FOLLOW THIS 8 STEP PLAN TO PREPARE THE INFRASTRUCTURE
-----------------------------------------------------

# 🚀 Claude Fullstack Repo Prep – Optimized 8 Step Plan

  
The goal: build an extensive frontend + backend scaffold so Claude Code only has to finish ~20% of the work.  
Each step must be **completed ** before advancing  (this is important).
IMPORTANT: YOU ARE BUILDING ONLY THE INFRASTRUCTURE OF THE APPLICATION NOT THE APPLICATION ITSELF !!!. FOLLOW THE STEPS IN NUMERICAL ORDER !!! starting from step 1.
You are doing the groundwork for the application, including setting up the folder structure, configuration files, and any necessary boilerplate code.
IMPORTANT: the checklist in each step has to be checked off 100% before moving to the next step. And always provide comments to your code blocks so that even a non-tech person can understand what you have done.

---

## STEP 1 — Build the Rich Infrastructure
Create a **deep scaffold** for both frontend and backend so Claude code can recognize the architecture immediately.

- Build a **frontend app shell** with routing, placeholder pages, components, and styling setup.  
- Build a **backend app shell** with API structure, health endpoint, and config in place.  
- Include `REPO_MAP.md`, `API_SPEC.md`, and a draft `CLAUDE.md` in the `docs/` folder.  (create the docs folder if it does not  already exist)
- Add **TODO markers and folder-level `_INSTRUCTIONS.md`** files so Claude knows exactly where to add logic.

**Deliverables**
- Frontend app shell with routing, placeholder pages, components, and styling setup  
- Backend app shell with API structure, health endpoint, and config  
- `docs/REPO_MAP.md`, `docs/API_SPEC.md` (stub), and draft `docs/CLAUDE.md`  
- TODO markers + folder-level `_INSTRUCTIONS.md` files  

**Checklist**
- [ ] Frontend scaffold built  
- [ ] Backend scaffold built 
- [ ] Docs folder created with drafts (`REPO_MAP.md`, `API_SPEC.md`, `CLAUDE.md`)  
- [ ] TODO markers and `_INSTRUCTIONS.md` stubs in place  

---

## STEP 2 — Enrich the Scaffold
If the repo looks shallow, enrich it so Claude needs fewer leaps of imagination.  

Add:
- Sample frontend routes and components (`/`, `/about`, `/dashboard`)  
- Domain model stubs and types/interfaces  
- Mock data + fixtures for UI flows  
- README files with quick run instructions for both frontend and backend  
- Instructions embedded in folders (e.g. `CLAUDE_TASK: …`)

**Deliverables**
- Sample routes and pages (`/`, `/about`, `/dashboard`)  
- Domain model stubs and type definitions  
- Mock data and fixtures for UI flows  
- README files for frontend and backend with run instructions  
- Folder-level instructions (`_INSTRUCTIONS.md`)  

**Checklist**
- [ ] At least 2–3 sample routes/pages exist  
- [ ] Domain types/interfaces stubbed out  
- [ ] Mock data + fixtures included  
- [ ] README_FRONTEND.md and README_BACKEND.md added  
- [ ] Each folder has `_INSTRUCTIONS.md` where relevant 

---

## STEP 3 — Audit for Alignment
Check that the scaffold actually matches the product brief, tech specs, and UX /UI goals.
Add additional UI/UX elements (if needed) to make the application visually appealing (and update the design requirements after that)

- Do navigation and pages reflect the product’s main flows?  
- Do API endpoints match the UI needs?  
- Is the chosen tech stack consistent (no unused or conflicting libraries)?  
- Is the UX direction reflected (design tokens, layout, component stubs)?

**Deliverables**
- Alignment review across Product ↔ UI/UX ↔ Tech  
- Identify any missing flows, mismatched libraries, or conflicting instructions  

**Checklist**
- [ ] Navigation structure matches product journeys  
- [ ] Components/pages map to required features  
- [ ] API endpoints cover MVP needs  
- [ ] No contradictory or unused technologies  

---

## STEP 4 — Document the Architecture
Now make the docs **Claude-ready**:

- **REPO_MAP.md**: Full repo breakdown with roles of each folder  
- **API_SPEC.md**: Endpoints, payloads, error handling  
- **CLAUDE.md**: Editing rules, coding conventions, AI collaboration guidelines  

These three files are the **context backbone** Claude will use to understand the repo.

**Deliverables**
- `REPO_MAP.md`: full repo breakdown with folder purposes  
- `API_SPEC.md`: endpoints, models, error conventions  
- `CLAUDE.md`: collaboration rules, editing boundaries  

**Checklist**
- [ ] REPO_MAP.md fully describes structure  
- [ ] API_SPEC.md covers all MVP endpoints and schemas  
- [ ] CLAUDE.md includes project overview, editing rules, examples  

---

## STEP 5 — Improve the Prompt
Enhance the prompt (in `docs/PROMPT_DECLARATION.md`) with details Claude needs:

- FE/BE boundaries and data contracts  
- UX guidelines (states, accessibility, interaction patterns)  
- Performance budgets (bundle size, API latency)  
- Security constraints (auth, rate limits, PII handling)  
- Testing expectations (unit, integration, end-to-end)

**Deliverables**
- FE/BE boundaries and contracts  
- UX guidelines (states, accessibility, patterns)  
- Performance budgets (bundle size, latency targets)  
- Security constraints (auth, PII, rate limits)  
- Testing expectations  

**Checklist**
- [ ] Prompt includes FE/BE division of responsibility  
- [ ] UX principles and design tokens specified  
- [ ] Performance/security/testing requirements added  
- [ ] Prompt is concrete and actionable for Claude  

---

## STEP 6 — Expert Audit of the Prompt
Now do a **meticulous audit** of the one-page prompt declaration.

- Add Frontend Architecture, Backend Architecture, Design requirements, Core Integrations, Success Criteria, Implementation Guidelines and Security & Compliance categories from this Project Brief to the prompt declaration.
- Remove inconsistencies, duplicates, or unused technologies  
- Ensure Tech Stack → Product → Scaffold alignment (no mismatches)  
- Add UI/UX details that make the product visually appealing and usable  
- Double-check frontend and backend folders are ready  
- Confirm editing boundaries are clear (what Claude can/can’t touch)  
- Make the declaration **battle-tested and handoff-ready**

**Deliverables**
- Remove inconsistencies/duplicates  
- Ensure stack ↔ product ↔ scaffold alignment  
- Add UI/UX and accessibility details  
- Clarify file boundaries (editable vs do-not-touch)  
- Confirm prompt uses Claude-friendly syntax  

**Checklist**
- [ ] No unused or contradictory tech remains  
- [ ] UI/UX directives are product-specific and sufficient  
- [ ] Editing boundaries explicitly defined  
- [ ] Prompt syntax uses clear, imperative instructions  

---

## STEP 7 — Bird’s-Eye Repo Review
Do a quick top-level scan for missing pieces:

- All folders contain either code or `_INSTRUCTIONS.md`  
- `.env.example` files exist for both frontend and backend  
- CI/CD config is present and not trivially broken  
- Run scripts (`npm run dev`, `uvicorn …`) work end-to-end  
- No orphan TODOs without clear ownership

**Deliverables**
- Verify all core files exist  
- Confirm environment, CI, and scripts work end-to-end  

**Checklist**
- [ ] Every folder has code or `_INSTRUCTIONS.md`  
- [ ] `.env.example` present for both frontend and backend  
- [ ] CI pipeline triggers and passes basic checks  
- [ ] Dev script (`scripts/dev.sh`) runs both FE and BE  

---

## STEP 8 — Finalize CLAUDE.md
This is where Claude gets its **onboarding pack**. Make sure `CLAUDE.md` includes:

- **Project Overview**: one-paragraph purpose, stack, goals, target users  
- **Folder & File Structure**: what’s editable vs do-not-touch  
- **Coding Conventions**: style guides, naming rules, commenting expectations  
- **AI Collaboration Rules**: response format, edit rules, ambiguity handling  
- **Editing Rules**: full-file vs patches, locked files  
- **Dependencies & Setup**: frameworks, services, env vars  
- **Workflow & Tools**: how to run locally, FE/BE boundary, deployment notes  
- **Contextual Knowledge**: product quirks, domain rules, business logic caveats  
- **Examples**: good vs bad AI answer

**Deliverables**
- Project overview (purpose, stack, goals, users)  
- Folder & file structure with editable vs do-not-touch  
- Coding conventions (style, naming, commenting)  
- AI collaboration rules (response style, edit rules, ambiguity handling)  
- Dependencies and setup instructions  
- Workflow, deployment notes, contextual knowledge  
- Good vs bad answer examples  
- Fill out all the missing information in the CLAUDE.md file

**Checklist**
- [ ] Project overview section filled in  
- [ ] File boundaries clearly defined  
- [ ] Coding/style conventions included  
- [ ] AI collaboration & editing rules written  
- [ ] Dependencies & env notes covered  
- [ ] Workflow & deployment info added  
- [ ] Contextual knowledge documented  
- [ ] Good vs bad examples included  
- [ ] CLAUDE.md file does not miss any important information

---

# ✅ Outcome
When this 8-step plan is followed:
- The repo is a **rich, opinionated scaffold** (80% done).  
- Docs give Claude **clear boundaries + context**.  
- The one-page prompt is **battle-tested** and aligned.  
- Claude Code can safely and efficiently generate the missing 20%.  












