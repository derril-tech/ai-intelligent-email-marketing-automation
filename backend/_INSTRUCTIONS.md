# Backend Development Instructions

## 🎯 Overview
This is the FastAPI + Python backend for SkyMail AI. Follow these guidelines when adding or modifying backend code.

## 📁 Folder Structure & Responsibilities

### `/app/api/` - API Layer
- **Purpose**: FastAPI route definitions and endpoint handlers
- **Structure**:
  - `v1/`: API version 1 endpoints
  - `endpoints/`: Individual endpoint modules
  - `api.py`: Main API router configuration
- **Rules**:
  - Use dependency injection for services
  - Implement proper error handling
  - Use Pydantic schemas for validation
  - Follow RESTful conventions

### `/app/core/` - Core Application Modules
- **config.py**: Application configuration and settings
- **security.py**: Authentication and authorization logic
- **database.py**: Database connection and session management
- **logging.py**: Logging configuration and setup
- **exceptions.py**: Custom exception classes
- **Rules**:
  - Keep core modules focused and minimal
  - Use dependency injection patterns
  - Implement proper error handling
  - Follow single responsibility principle

### `/app/models/` - Database Models
- **Purpose**: SQLAlchemy database models and relationships
- **Rules**:
  - Use SQLAlchemy 2.0 syntax
  - Define proper relationships
  - Include proper indexes
  - Use UUIDs for primary keys
  - Implement soft deletes where appropriate

### `/app/schemas/` - Pydantic Schemas
- **Purpose**: Request/response validation and serialization
- **Rules**:
  - Use Pydantic v2 syntax
  - Define separate schemas for requests and responses
  - Include proper validation rules
  - Use field aliases when needed
  - Implement proper error messages

### `/app/services/` - Business Logic
- **Purpose**: Business logic and external service integrations
- **Rules**:
  - Keep services focused on single domain
  - Use dependency injection
  - Implement proper error handling
  - Use async/await for I/O operations
  - Include proper logging

### `/app/utils/` - Utility Functions
- **Purpose**: Helper functions and utilities
- **Rules**:
  - Keep functions pure when possible
  - Include proper type hints
  - Add unit tests for complex utilities
  - Document complex functions

### `/app/workers/` - Background Tasks
- **Purpose**: Celery background task processing
- **Rules**:
  - Use Celery for long-running tasks
  - Implement proper error handling
  - Use Redis for task queue
  - Include task monitoring and logging

## 🔧 Development Rules

### Python Best Practices
- Use Python 3.9+ features
- Follow PEP 8 style guidelines
- Use type hints for all functions
- Implement proper docstrings
- Use async/await for I/O operations

### FastAPI Best Practices
- Use dependency injection
- Implement proper error handling
- Use Pydantic for validation
- Follow RESTful conventions
- Implement proper CORS handling

### Database Best Practices
- Use SQLAlchemy 2.0 async syntax
- Implement proper migrations with Alembic
- Use connection pooling
- Implement proper indexing
- Use transactions appropriately

### Security Best Practices
- Implement JWT authentication
- Use secure password hashing
- Implement rate limiting
- Validate all inputs
- Use HTTPS in production
- Implement proper CORS policies

## 🧪 Testing Guidelines

### Unit Tests
- Test all service functions
- Test utility functions
- Test database models
- Use pytest and pytest-asyncio
- Mock external dependencies

### Integration Tests
- Test API endpoints
- Test database operations
- Test authentication flows
- Use test database
- Clean up test data

### Test Structure
```
tests/
├── unit/           # Unit tests
├── integration/    # Integration tests
├── fixtures/       # Test data and fixtures
└── conftest.py     # Pytest configuration
```

## 🔒 Security Considerations

### Authentication & Authorization
- Implement JWT token authentication
- Use secure token storage
- Implement token refresh mechanism
- Use role-based access control (RBAC)
- Implement proper session management

### Data Validation
- Validate all inputs using Pydantic
- Sanitize user data
- Implement proper error handling
- Use parameterized queries
- Implement input length limits

### API Security
- Implement rate limiting
- Use HTTPS in production
- Implement proper CORS policies
- Use secure headers
- Implement request validation

## 📊 Performance Guidelines

### Database Optimization
- Use proper indexing
- Implement connection pooling
- Use async database operations
- Implement query optimization
- Use database caching

### API Performance
- Implement response caching
- Use async endpoints
- Implement pagination
- Optimize response payloads
- Use compression

### Background Tasks
- Use Celery for long-running tasks
- Implement task queuing
- Use Redis for caching
- Implement task monitoring
- Handle task failures gracefully

## 🔄 AI Integration

### LangChain Integration
- Use LangChain for AI orchestration
- Implement proper prompt templates
- Use vector databases for embeddings
- Implement proper error handling
- Monitor AI API usage

### OpenAI & Claude Integration
- Implement proper API key management
- Use async API calls
- Implement retry logic
- Monitor API usage and costs
- Handle API rate limits

## 📋 TODO Markers

When adding new features, use these TODO markers:

```python
# TODO: Implement AI content generation service
# TODO: Add real-time WebSocket support for campaign updates
# TODO: Implement email sending service with SendGrid/SES
# TODO: Add advanced analytics and reporting
# TODO: Implement A/B testing functionality
# TODO: Add email template management
# TODO: Implement subscriber segmentation logic
# TODO: Add campaign scheduling service
# TODO: Implement email tracking and analytics
# TODO: Add export/import functionality
# TODO: Implement webhook system
# TODO: Add file upload and storage service
```

## 🚀 Deployment Guidelines

### Environment Configuration
- Use environment variables for configuration
- Implement proper secrets management
- Use different configs for different environments
- Validate required environment variables

### Database Migrations
- Use Alembic for database migrations
- Test migrations in staging environment
- Implement rollback procedures
- Document migration changes

### Monitoring & Logging
- Use structured logging with structlog
- Implement proper error tracking
- Monitor application performance
- Set up alerting for critical issues

## 🔄 AI Collaboration Guidelines

When working with AI assistants:
1. Provide clear, specific requirements
2. Include relevant context and existing code
3. Specify the exact file and location for changes
4. Request proper error handling
5. Ask for async/await implementation
6. Ensure proper type hints
7. Request proper documentation
8. Ask for test coverage

## 📚 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org)
- [Pydantic Documentation](https://docs.pydantic.dev)
- [Celery Documentation](https://docs.celeryproject.org)
- [LangChain Documentation](https://python.langchain.com)
- [Alembic Documentation](https://alembic.sqlalchemy.org)

## 🛠️ Development Setup

### Prerequisites
- Python 3.9+
- PostgreSQL 13+
- Redis 6+
- Node.js 18+ (for frontend)

### Local Development
1. Create virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Set up environment variables
4. Run database migrations
5. Start development server: `uvicorn main:app --reload`

### Environment Variables
Create `.env` file with:
```
DATABASE_URL=postgresql://user:password@localhost/skymail_ai
REDIS_URL=redis://localhost:6379
SECRET_KEY=your-secret-key
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
```

This structure ensures maintainable, scalable, and secure backend development for the SkyMail AI platform.
