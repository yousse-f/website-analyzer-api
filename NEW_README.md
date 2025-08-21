# Website Analyzer API

[![Build Status](https://github.com/yousse-f/website-analyzer-api/actions/workflows/ci.yml/badge.svg)](https://github.com/yousse-f/website-analyzer-api/actions)
[![codecov](https://codecov.io/gh/yousse-f/website-analyzer-api/branch/main/graph/badge.svg)](https://codecov.io/gh/yousse-f/website-analyzer-api)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104%2B-green.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/docker-ready-blue)](https://hub.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Security: bandit](https://img.shields.io/badge/security-bandit-yellow.svg)](https://github.com/PyCQA/bandit)

> **Advanced Website Analysis API for Business Intelligence and Technology Stack Detection**

A production-ready REST API that provides comprehensive website analysis including business intelligence extraction, technology stack detection, SEO metrics, and performance analysis. Built with FastAPI and optimized for scalability and reliability.

## 🚀 Features

- **🏢 Business Intelligence**: Automatic extraction of company information, industry, and contact details
- **🔧 Technology Detection**: Comprehensive stack analysis (frameworks, libraries, CMS, hosting)
- **📊 SEO Analysis**: Complete SEO metrics including title tags, meta descriptions, and optimization scores
- **⚡ Performance Metrics**: Response time analysis, page size, and loading performance
- **📝 Content Analysis**: Automatic content categorization and topic extraction
- **🔐 Secure API**: API key authentication with rate limiting
- **🔄 Resilient**: Built-in retry mechanisms and error handling
- **📋 Comprehensive Logging**: Structured logging for monitoring and debugging

## 🛠 Technology Stack

- **Framework**: FastAPI 0.104+
- **Language**: Python 3.11+
- **Web Scraping**: BeautifulSoup4, httpx, aiohttp
- **Validation**: Pydantic with custom validators
- **Authentication**: API Key middleware
- **Logging**: Structlog for structured logging
- **Containerization**: Docker with multi-stage builds
- **Testing**: Pytest with async support
- **Code Quality**: Black, isort formatting

## 📋 Prerequisites

- Python 3.11 or higher
- Docker and Docker Compose (optional)
- Valid API key configuration

## 🚀 Quick Start

### Docker Deployment (Recommended)

```bash
# 1. Clone the repository
git clone https://github.com/yousse-f/website-analyzer-api.git
cd website-analyzer-api

# 2. Configure environment
cp .env.example .env
# Edit .env with your configuration

# 3. Build and run with Docker
docker build -t website-analyzer-api .
docker run -p 8003:8003 --env-file .env website-analyzer-api
```

### Local Development

```bash
# 1. Set up virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env
# Edit .env with your configuration

# 4. Run the application
uvicorn app.main:app --host 0.0.0.0 --port 8003 --reload
```

## 📖 API Documentation

Once the application is running, visit:

- **Interactive API Docs**: http://localhost:8003/api/v1/docs
- **Alternative API Docs**: http://localhost:8003/api/v1/redoc
- **OpenAPI Schema**: http://localhost:8003/api/v1/openapi.json

## 💡 Usage Examples

### Python Client

```python
import requests
import json

# Configuration
API_BASE = "http://localhost:8003"
API_KEY = "your-api-key-here"
HEADERS = {"X-API-Key": API_KEY, "Content-Type": "application/json"}

# Analyze website
analysis_request = {
    "url": "https://example.com",
    "analysis_depth": "standard",
    "include_subdomains": False,
    "max_pages": 5
}

response = requests.post(
    f"{API_BASE}/api/v1/website/analyze",
    headers=HEADERS,
    json=analysis_request
)

if response.status_code == 200:
    analysis = response.json()
    print(f"Company: {analysis['business_info']['company_name']}")
    print(f"Technologies: {[tech['name'] for tech in analysis['technologies']]}")
    print(f"SEO Score: {analysis['seo_metrics'].get('seo_score', 'N/A')}")
else:
    print(f"Error: {response.status_code} - {response.text}")
```

### cURL Examples

```bash
# Health check
curl -X GET "http://localhost:8003/api/v1/health"

# Website analysis
curl -X POST "http://localhost:8003/api/v1/website/analyze" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://techcrunch.com",
    "analysis_depth": "comprehensive",
    "include_subdomains": false,
    "max_pages": 3
  }'
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `API_KEY` | API key for authentication | - | Yes |
| `API_HOST` | Host to bind the application | `0.0.0.0` | No |
| `API_PORT` | Port to run the application | `8003` | No |
| `LOG_LEVEL` | Logging level | `INFO` | No |
| `TIMEOUT_SECONDS` | HTTP request timeout | `30` | No |
| `RETRY_ATTEMPTS` | Number of retry attempts | `3` | No |
| `MAX_PAGES_LIMIT` | Maximum pages per analysis | `10` | No |

### Response Structure

```json
{
  "analyzed_url": "https://example.com",
  "analysis_depth": "standard",
  "analysis_timestamp": "2025-08-21T10:30:00Z",
  "analysis_duration_seconds": 15.5,
  "business_info": {
    "company_name": "Example Corp",
    "industry": "Technology",
    "description": "Leading technology solutions provider",
    "contact_email": "contact@example.com",
    "phone": "+1-555-0123",
    "address": "123 Tech Street, Silicon Valley"
  },
  "technologies": [
    {
      "name": "React",
      "category": "Frontend Framework",
      "version": "18.x",
      "confidence": 0.95
    },
    {
      "name": "Node.js",
      "category": "Backend Runtime",
      "confidence": 0.87
    }
  ],
  "seo_metrics": {
    "title_tag": "Example Corp - Leading Technology Solutions",
    "meta_description": "Innovative technology solutions for modern businesses",
    "h1_tags": ["Welcome to Example Corp", "Our Solutions"],
    "ssl_enabled": true,
    "mobile_friendly": true,
    "page_speed_score": 85
  },
  "performance_metrics": {
    "response_time_ms": 245,
    "page_size_kb": 1250,
    "total_requests": 15,
    "load_time_ms": 1850
  },
  "content_analysis": {
    "word_count": 1500,
    "main_topics": ["technology", "innovation", "solutions"],
    "language": "en",
    "readability_score": 7.2
  },
  "confidence_score": 0.89,
  "analysis_success": true
}
```

## 🧪 Testing

### Running Tests

```bash
# Install test dependencies
pip install -r requirements-dev.txt

# Run all tests
pytest

# Run tests with coverage
pytest --cov=app --cov-report=html --cov-report=term

# Run specific test categories
pytest -m "unit"          # Unit tests only
pytest -m "integration"   # Integration tests only
pytest -m "not slow"      # Skip slow tests

# Run tests in parallel (requires pytest-xdist)
pytest -n auto
```

### Test Categories

- **Unit Tests**: Test individual components and services
- **Integration Tests**: Test API endpoints and service interactions
- **Performance Tests**: Load testing with Locust

### Coverage Reports

Test coverage reports are generated in `htmlcov/` directory and can be viewed by opening `htmlcov/index.html` in a browser.

## 🔧 Code Quality

### Linting and Formatting

```bash
# Format code with Black
black app/ tests/

# Sort imports with isort
isort app/ tests/

# Check code style with flake8
flake8 app/ tests/

# Type checking with mypy
mypy app/

# Security scanning with bandit
bandit -r app/
```

### Pre-commit Hooks

```bash
# Install pre-commit hooks
pre-commit install

# Run all pre-commit hooks manually
pre-commit run --all-files

# Update pre-commit hooks
pre-commit autoupdate
```

## 🚀 CI/CD Pipeline

The project includes a comprehensive GitHub Actions workflow that:

- ✅ **Code Quality**: Black formatting, isort, flake8 linting, mypy type checking
- ✅ **Testing**: Unit tests, integration tests, coverage reporting
- ✅ **Security**: Bandit security scanning, dependency vulnerability checks
- ✅ **Docker**: Container build and startup verification
- ✅ **Performance**: Basic load testing with Locust

### Workflow Triggers

- **Push**: All commits to `main` and `develop` branches
- **Pull Requests**: All PRs targeting `main` and `develop`
- **Manual**: Workflow can be triggered manually from GitHub Actions tab

## 🔒 Security

- **API Key Authentication**: Secure endpoint access with configurable keys
- **Input Validation**: Comprehensive URL and parameter validation
- **Rate Limiting**: Configurable request limits to prevent abuse
- **Secure Headers**: CORS and security headers configuration
- **Error Handling**: Structured error responses without sensitive information exposure

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

### Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yousse-f/website-analyzer-api.git`
3. Create a feature branch: `git checkout -b feature/amazing-feature`
4. Set up development environment: `pip install -r requirements-dev.txt`
5. Install pre-commit hooks: `pre-commit install`

### Development Guidelines

- **Code Style**: Follow PEP 8, use Black for formatting
- **Type Hints**: Use type hints for all functions and methods
- **Documentation**: Add docstrings for all public functions
- **Testing**: Write tests for new features (aim for >80% coverage)
- **Commit Messages**: Use conventional commit format

### Pull Request Process

1. Ensure all tests pass: `pytest`
2. Check code quality: `pre-commit run --all-files`
3. Update documentation if needed
4. Commit changes: `git commit -m 'feat: add amazing feature'`
5. Push to branch: `git push origin feature/amazing-feature`
6. Create a Pull Request with detailed description

### Code Review Guidelines

- All PRs require at least one review
- CI/CD pipeline must pass
- Maintain test coverage above 80%
- Follow the established code style

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Related Projects

- [Instagram Analytics API](https://github.com/yousse-f/instagram-analytics-api)
- [YouTube Data Scraper API](https://github.com/yousse-f/youtube-data-scraper-api)

## 📞 Support

For questions and support:

- 📧 Email: yussyjob@gmail.com
- 🐛 Issues: [GitHub Issues](https://github.com/yousse-f/website-analyzer-api/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/yousse-f/website-analyzer-api/discussions)

---

**Made with ❤️ for the Business Intelligence and Data Analysis community**
