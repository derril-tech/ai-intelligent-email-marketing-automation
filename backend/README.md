# SkyMail AI Backend

FastAPI + Python backend for the SkyMail AI intelligent email marketing automation platform.

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- PostgreSQL 13+
- Redis 6+
- Node.js 18+ (for frontend)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-intelligent-email-marketing-automation/backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

5. **Set up database**
   ```bash
   # Create PostgreSQL database
   createdb skymail_ai
   
   # Run migrations
   alembic upgrade head
   ```

6. **Start development server**
   ```bash
   uvicorn main:app --reload
   ```

7. **Access the API**
   - API: [http://localhost:8000](http://localhost:8000)
   - Documentation: [http://localhost:8000/docs](http://localhost:8000/docs)
   - Health Check: [http://localhost:8000/health](http://localhost:8000/health)

## 📁 Project Structure

```
backend/
├── app/
│   ├── api/                   # API route definitions
│   │   └── v1/               # API version 1
│   │       ├── endpoints/    # Individual endpoint modules
│   │       └── api.py        # API router configuration
│   ├── core/                 # Core application modules
│   │   ├── config.py         # Configuration settings
│   │   ├── security.py       # Authentication and security
│   │   ├── database.py       # Database connection
│   │   ├── logging.py        # Logging configuration
│   │   └── exceptions.py     # Custom exceptions
│   ├── models/               # SQLAlchemy database models
│   ├── schemas/              # Pydantic schemas
│   ├── services/             # Business logic services
│   ├── utils/                # Utility functions
│   └── workers/              # Celery background tasks
├── alembic/                  # Database migrations
├── tests/                    # Test suite
├── main.py                   # FastAPI application entry point
├── requirements.txt          # Python dependencies
├── alembic.ini              # Alembic configuration
└── env.example              # Environment template
```

## 🛠️ Available Scripts

- `uvicorn main:app --reload` - Start development server
- `uvicorn main:app --host 0.0.0.0 --port 8000` - Start production server
- `pytest` - Run tests
- `pytest --cov=app` - Run tests with coverage
- `alembic upgrade head` - Run database migrations
- `alembic revision --autogenerate -m "description"` - Create migration
- `black .` - Format code
- `isort .` - Sort imports
- `flake8 .` - Lint code
- `mypy .` - Type checking

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# Application Settings
APP_NAME=SkyMail AI
VERSION=1.0.0
ENVIRONMENT=development
DEBUG=true

# Security Settings
SECRET_KEY=your-super-secret-key-change-in-production-min-32-chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# Database Settings
DATABASE_URL=postgresql://user:password@localhost/skymail_ai
DATABASE_POOL_SIZE=20
DATABASE_MAX_OVERFLOW=30

# Redis Settings
REDIS_URL=redis://localhost:6379
REDIS_POOL_SIZE=10

# AI Provider Settings
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key

# Email Service Settings
SENDGRID_API_KEY=your-sendgrid-api-key
AWS_ACCESS_KEY_ID=your-aws-access-key
AWS_SECRET_ACCESS_KEY=your-aws-secret-key
AWS_REGION=us-east-1
AWS_SES_REGION=us-east-1
```

### Database Setup

1. **Install PostgreSQL**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install postgresql postgresql-contrib
   
   # macOS
   brew install postgresql
   
   # Windows
   # Download from https://www.postgresql.org/download/windows/
   ```

2. **Create database**
   ```bash
   createdb skymail_ai
   ```

3. **Install pgvector extension**
   ```sql
   CREATE EXTENSION IF NOT EXISTS vector;
   ```

### Redis Setup

1. **Install Redis**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install redis-server
   
   # macOS
   brew install redis
   
   # Windows
   # Download from https://redis.io/download
   ```

2. **Start Redis**
   ```bash
   redis-server
   ```

## 📊 Features

### Core Features
- **Authentication**: JWT-based authentication with refresh tokens
- **Campaign Management**: CRUD operations for email campaigns
- **Subscriber Management**: Email list and subscriber management
- **AI Integration**: GPT-4 and Claude AI for content generation
- **Email Sending**: Integration with SendGrid and AWS SES
- **Analytics**: Campaign performance tracking and reporting
- **Real-time Updates**: WebSocket support for live updates

### Technical Features
- **FastAPI**: Modern, fast web framework
- **SQLAlchemy 2.0**: Async database operations
- **Pydantic**: Data validation and serialization
- **Celery**: Background task processing
- **Redis**: Caching and task queue
- **Alembic**: Database migrations
- **Structured Logging**: Comprehensive logging system

## 🔒 Security

### Authentication & Authorization
- **JWT Tokens**: Secure token-based authentication
- **Password Hashing**: bcrypt for password security
- **Rate Limiting**: API rate limiting protection
- **CORS**: Configurable CORS policies
- **Input Validation**: Pydantic schema validation

### Data Protection
- **HTTPS**: Enforced in production
- **SQL Injection Protection**: SQLAlchemy ORM
- **XSS Protection**: Input sanitization
- **CSRF Protection**: Token-based CSRF protection

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_auth.py

# Run tests in parallel
pytest -n auto
```

### Test Structure

```
tests/
├── unit/           # Unit tests
├── integration/    # Integration tests
├── fixtures/       # Test data and fixtures
└── conftest.py     # Pytest configuration
```

### Test Database

Tests use a separate test database:

```bash
# Create test database
createdb skymail_ai_test

# Set test database URL
export DATABASE_URL=postgresql://user:password@localhost/skymail_ai_test
```

## 🚀 Deployment

### Production Setup

1. **Environment Configuration**
   ```bash
   export ENVIRONMENT=production
   export DEBUG=false
   export DATABASE_URL=your-production-db-url
   export REDIS_URL=your-production-redis-url
   ```

2. **Database Migration**
   ```bash
   alembic upgrade head
   ```

3. **Start Production Server**
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
   ```

### Docker Deployment

1. **Build Docker image**
   ```bash
   docker build -t skymail-ai-backend .
   ```

2. **Run container**
   ```bash
   docker run -p 8000:8000 --env-file .env skymail-ai-backend
   ```

### Cloud Deployment

#### Render (Recommended)

1. Connect your GitHub repository to Render
2. Configure environment variables
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

#### AWS/GCP/Azure

- Use containerized deployment
- Set up managed PostgreSQL and Redis
- Configure load balancer and auto-scaling
- Set up monitoring and logging

## 📈 Monitoring & Logging

### Logging Configuration

The application uses structured logging with structlog:

```python
import structlog

logger = structlog.get_logger()
logger.info("User logged in", user_id=user.id, ip_address=request.client.host)
```

### Health Checks

- **Health Endpoint**: `/health`
- **Database Health**: Checks database connectivity
- **Redis Health**: Checks Redis connectivity
- **External Services**: Checks AI provider connectivity

### Metrics

- **Prometheus Metrics**: Available at `/metrics`
- **Custom Metrics**: Application-specific metrics
- **Performance Monitoring**: Request timing and error rates

## 🔄 Background Tasks

### Celery Configuration

```python
# Start Celery worker
celery -A app.workers.celery_app worker --loglevel=info

# Start Celery beat (for scheduled tasks)
celery -A app.workers.celery_app beat --loglevel=info
```

### Task Examples

- **Email Sending**: Asynchronous email delivery
- **AI Processing**: Background AI content generation
- **Analytics**: Data processing and aggregation
- **Cleanup**: Periodic data cleanup tasks

## 🔄 Development Workflow

### Code Style

- **Black**: Code formatting
- **isort**: Import sorting
- **flake8**: Code linting
- **mypy**: Type checking

### Pre-commit Hooks

```bash
# Install pre-commit
pip install pre-commit

# Install hooks
pre-commit install
```

### Git Workflow

1. Create feature branch from `main`
2. Make changes following coding standards
3. Write tests for new features
4. Run linting and type checking
5. Submit pull request

## 📚 API Documentation

### Interactive Documentation

- **Swagger UI**: Available at `/docs`
- **ReDoc**: Available at `/redoc`
- **OpenAPI Schema**: Available at `/openapi.json`

### API Endpoints

See [API_SPEC.md](../docs/API_SPEC.md) for detailed API documentation.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:

- Check the [documentation](docs/)
- Open an [issue](https://github.com/your-repo/issues)
- Contact the development team

---

**SkyMail AI** - Intelligent Email Marketing Automation
