"""
Test configuration for Website Analyzer API.
Shared fixtures and test utilities.
"""

import pytest
import asyncio
from unittest.mock import Mock, patch
from httpx import AsyncClient
from fastapi.testclient import TestClient

from app.main import app
from app.models import WebsiteAnalysisResult, BusinessInfo, TechnologyInfo, SeoMetrics, PerformanceMetrics, ContentAnalysis


@pytest.fixture
def test_client():
    """Create a test client for the FastAPI app."""
    return TestClient(app)


@pytest.fixture
def async_client():
    """Create an async test client."""
    return AsyncClient(app=app, base_url="http://test")


@pytest.fixture
def valid_api_key():
    """Return a valid API key for testing."""
    return "test-api-key-123"


@pytest.fixture
def invalid_api_key():
    """Return an invalid API key for testing."""
    return "invalid-key"


@pytest.fixture
def sample_website_url():
    """Sample website URL for testing."""
    return "https://example.com"


@pytest.fixture
def mock_html_content():
    """Mock HTML content for testing website analysis."""
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <title>Example Company - Web Development Services</title>
        <meta name="description" content="Professional web development and digital solutions for businesses worldwide.">
        <meta name="keywords" content="web development, digital solutions, business">
        <script src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
        <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body>
        <h1>Welcome to Example Company</h1>
        <h2>Our Services</h2>
        <p>We provide professional web development services including:</p>
        <ul>
            <li>React applications</li>
            <li>API development</li>
            <li>Database design</li>
        </ul>
        <footer>
            <p>Contact us: info@example.com | +1-555-0123</p>
            <p>&copy; 2024 Example Company. All rights reserved.</p>
        </footer>
    </body>
    </html>
    """


@pytest.fixture
def expected_analysis_result():
    """Expected analysis result for testing."""
    return WebsiteAnalysisResult(
        request_id="test-123",
        url="https://example.com",
        status="completed",
        timestamp="2024-01-01T12:00:00Z",
        business_info=BusinessInfo(
            company_name="Example Company",
            description="Professional web development and digital solutions for businesses worldwide.",
            contact_email="info@example.com",
            phone_number="+1-555-0123",
            social_links=[]
        ),
        technology_info=TechnologyInfo(
            frameworks=["React"],
            libraries=["jQuery"],
            cms="Unknown",
            hosting_provider="Unknown",
            analytics_tools=[],
            other_technologies=["Bootstrap"]
        ),
        seo_metrics=SeoMetrics(
            title="Example Company - Web Development Services",
            meta_description="Professional web development and digital solutions for businesses worldwide.",
            h1_tags=["Welcome to Example Company"],
            h2_tags=["Our Services"],
            meta_keywords=["web development", "digital solutions", "business"],
            og_title=None,
            og_description=None,
            canonical_url=None
        ),
        performance_metrics=PerformanceMetrics(
            response_time_ms=150,
            page_size_kb=45.2,
            load_time_ms=200,
            ttfb_ms=100
        ),
        content_analysis=ContentAnalysis(
            word_count=50,
            language="en",
            readability_score=7.5,
            sentiment_score=0.1,
            main_topics=["web development", "digital solutions", "services"]
        )
    )


@pytest.fixture
def mock_http_response():
    """Mock HTTP response for testing."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.headers = {
        "content-type": "text/html; charset=utf-8",
        "content-length": "46284"
    }
    mock_response.elapsed.total_seconds.return_value = 0.15
    return mock_response


# Event loop fixture for async tests
@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()
