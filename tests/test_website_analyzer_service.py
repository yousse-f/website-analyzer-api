"""
Unit tests for WebsiteAnalyzer service.
Tests core functionality of website analysis including technology detection,
business information extraction, and SEO metrics calculation.
"""

import pytest
from unittest.mock import Mock, patch, AsyncMock
import asyncio
from datetime import datetime

from app.services.website_analyzer import WebsiteAnalyzer
from app.models import WebsiteAnalysisRequest, BusinessInfo, TechnologyInfo, SeoMetrics


class TestWebsiteAnalyzer:
    """Test suite for WebsiteAnalyzer service."""

    @pytest.fixture
    def analyzer(self):
        """Create WebsiteAnalyzer instance for testing."""
        return WebsiteAnalyzer()

    @pytest.fixture
    def sample_request(self):
        """Sample analysis request."""
        return WebsiteAnalysisRequest(url="https://example.com")

    @pytest.mark.asyncio
    async def test_analyze_website_success(self, analyzer, sample_request, mock_html_content):
        """Test successful website analysis."""
        # Mock HTTP client response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = mock_html_content
        mock_response.headers = {
            "content-type": "text/html; charset=utf-8",
            "content-length": "46284"
        }
        mock_response.elapsed.total_seconds.return_value = 0.15

        with patch.object(analyzer.http_client, 'fetch_website', return_value=mock_response):
            result = await analyzer.analyze_website(sample_request)

        # Verify result structure
        assert result is not None
        assert result.url == "https://example.com"
        assert result.status == "completed"
        assert result.business_info is not None
        assert result.technology_info is not None
        assert result.seo_metrics is not None

    @pytest.mark.asyncio
    async def test_analyze_website_http_error(self, analyzer, sample_request):
        """Test website analysis with HTTP error."""
        # Mock HTTP client to raise exception
        with patch.object(analyzer.http_client, 'fetch_website', side_effect=Exception("Connection failed")):
            result = await analyzer.analyze_website(sample_request)

        # Verify error handling
        assert result.status == "failed"
        assert "Connection failed" in result.error_message

    def test_detect_technologies_react(self, analyzer, mock_html_content):
        """Test React framework detection."""
        technologies = analyzer._detect_technologies(mock_html_content)
        
        assert "React" in technologies["frameworks"]
        assert "jQuery" in technologies["libraries"]
        assert "Bootstrap" in technologies["other_technologies"]

    def test_detect_technologies_wordpress(self, analyzer):
        """Test WordPress CMS detection."""
        wordpress_html = """
        <html>
        <head><script src="/wp-content/themes/theme/script.js"></script></head>
        <body>
            <div class="wp-block-group">
                <link rel="stylesheet" href="/wp-includes/css/style.css">
            </div>
        </body>
        </html>
        """
        
        technologies = analyzer._detect_technologies(wordpress_html)
        assert technologies["cms"] == "WordPress"

    def test_extract_business_info(self, analyzer, mock_html_content):
        """Test business information extraction."""
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(mock_html_content, 'html.parser')
        
        business_info = analyzer._extract_business_info(soup, "https://example.com")
        
        assert business_info.company_name == "Example Company"
        assert "web development" in business_info.description.lower()
        assert business_info.contact_email == "info@example.com"
        assert business_info.phone_number == "+1-555-0123"

    def test_extract_seo_metrics(self, analyzer, mock_html_content):
        """Test SEO metrics extraction."""
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(mock_html_content, 'html.parser')
        
        seo_metrics = analyzer._extract_seo_metrics(soup)
        
        assert seo_metrics.title == "Example Company - Web Development Services"
        assert "Professional web development" in seo_metrics.meta_description
        assert "Welcome to Example Company" in seo_metrics.h1_tags
        assert "Our Services" in seo_metrics.h2_tags
        assert len(seo_metrics.meta_keywords) > 0

    def test_analyze_content(self, analyzer, mock_html_content):
        """Test content analysis functionality."""
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(mock_html_content, 'html.parser')
        
        content_analysis = analyzer._analyze_content(soup)
        
        assert content_analysis.word_count > 0
        assert content_analysis.language is not None
        assert isinstance(content_analysis.readability_score, (int, float))
        assert len(content_analysis.main_topics) > 0

    def test_calculate_performance_metrics(self, analyzer, mock_http_response):
        """Test performance metrics calculation."""
        performance = analyzer._calculate_performance_metrics(mock_http_response)
        
        assert performance.response_time_ms == 150
        assert performance.page_size_kb > 0
        assert isinstance(performance.load_time_ms, int)
        assert isinstance(performance.ttfb_ms, int)

    @pytest.mark.parametrize("url,expected_valid", [
        ("https://example.com", True),
        ("http://test.org", True),
        ("invalid-url", False),
        ("ftp://files.example.com", False),
        ("", False),
        ("not-a-url", False)
    ])
    def test_url_validation(self, analyzer, url, expected_valid):
        """Test URL validation functionality."""
        is_valid = analyzer._is_valid_url(url)
        assert is_valid == expected_valid

    def test_sanitize_extracted_text(self, analyzer):
        """Test text sanitization functionality."""
        dirty_text = "   Hello\n\n\tWorld!   \r\n  Extra   spaces  "
        clean_text = analyzer._sanitize_text(dirty_text)
        
        assert clean_text == "Hello World! Extra spaces"
        assert not clean_text.startswith(" ")
        assert not clean_text.endswith(" ")

    @pytest.mark.asyncio
    async def test_analyze_website_timeout(self, analyzer, sample_request):
        """Test website analysis timeout handling."""
        # Mock timeout exception
        with patch.object(analyzer.http_client, 'fetch_website', side_effect=asyncio.TimeoutError()):
            result = await analyzer.analyze_website(sample_request)

        assert result.status == "failed"
        assert "timeout" in result.error_message.lower()

    def test_technology_confidence_scoring(self, analyzer):
        """Test technology detection confidence scoring."""
        # HTML with strong React indicators
        react_html = """
        <script src="react.production.min.js"></script>
        <div id="__NEXT_DATA__"></div>
        <div id="root"></div>
        """
        
        technologies = analyzer._detect_technologies(react_html)
        confidence = analyzer._calculate_tech_confidence(technologies, "React")
        
        assert confidence > 0.7  # High confidence for React detection

    @pytest.mark.asyncio
    async def test_concurrent_analysis_requests(self, analyzer):
        """Test handling of concurrent analysis requests."""
        requests = [
            WebsiteAnalysisRequest(url=f"https://example{i}.com")
            for i in range(5)
        ]
        
        # Mock HTTP responses for all requests
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = "<html><head><title>Test</title></head><body><h1>Test</h1></body></html>"
        mock_response.headers = {"content-type": "text/html"}
        mock_response.elapsed.total_seconds.return_value = 0.1
        
        with patch.object(analyzer.http_client, 'fetch_website', return_value=mock_response):
            # Run concurrent analyses
            tasks = [analyzer.analyze_website(req) for req in requests]
            results = await asyncio.gather(*tasks)
        
        # Verify all requests completed successfully
        assert len(results) == 5
        for result in results:
            assert result.status == "completed"
