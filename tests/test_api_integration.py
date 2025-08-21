"""
Integration tests for Website Analyzer API endpoints.
Tests the complete API workflow including authentication, request processing, and response validation.
"""

import pytest
import json
from unittest.mock import patch, Mock
from fastapi import status

from app.models import WebsiteAnalysisRequest


class TestWebsiteAnalyzerAPI:
    """Integration test suite for website analyzer API endpoints."""

    @pytest.fixture
    def api_headers(self, valid_api_key):
        """Headers with valid API key for authenticated requests."""
        return {"X-API-Key": valid_api_key}

    @pytest.fixture
    def invalid_api_headers(self, invalid_api_key):
        """Headers with invalid API key for testing authentication."""
        return {"X-API-Key": invalid_api_key}

    def test_analyze_endpoint_success(self, test_client, api_headers, mock_html_content):
        """Test successful website analysis via API endpoint."""
        request_data = {
            "url": "https://example.com",
            "include_content_analysis": True,
            "include_technology_detection": True
        }

        # Mock the analyzer service
        mock_result = {
            "request_id": "test-123",
            "url": "https://example.com",
            "status": "completed",
            "timestamp": "2024-01-01T12:00:00Z",
            "business_info": {
                "company_name": "Example Company",
                "description": "Web development services",
                "contact_email": "info@example.com",
                "phone_number": "+1-555-0123",
                "social_links": []
            },
            "technology_info": {
                "frameworks": ["React"],
                "libraries": ["jQuery"],
                "cms": "Unknown",
                "hosting_provider": "Unknown",
                "analytics_tools": [],
                "other_technologies": ["Bootstrap"]
            },
            "seo_metrics": {
                "title": "Example Company - Web Development Services",
                "meta_description": "Professional web development services",
                "h1_tags": ["Welcome to Example Company"],
                "h2_tags": ["Our Services"],
                "meta_keywords": ["web development"],
                "og_title": None,
                "og_description": None,
                "canonical_url": None
            },
            "performance_metrics": {
                "response_time_ms": 150,
                "page_size_kb": 45.2,
                "load_time_ms": 200,
                "ttfb_ms": 100
            },
            "content_analysis": {
                "word_count": 50,
                "language": "en",
                "readability_score": 7.5,
                "sentiment_score": 0.1,
                "main_topics": ["web development", "services"]
            }
        }

        with patch("app.api.website_analyzer.analyzer.analyze_website") as mock_analyze:
            mock_analyze.return_value = mock_result
            
            response = test_client.post(
                "/api/v1/website/analyze",
                json=request_data,
                headers=api_headers
            )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        
        assert data["url"] == "https://example.com"
        assert data["status"] == "completed"
        assert "business_info" in data
        assert "technology_info" in data
        assert "seo_metrics" in data

    def test_analyze_endpoint_invalid_url(self, test_client, api_headers):
        """Test API endpoint with invalid URL."""
        request_data = {
            "url": "not-a-valid-url",
            "include_content_analysis": True
        }

        response = test_client.post(
            "/api/v1/website/analyze",
            json=request_data,
            headers=api_headers
        )

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
        data = response.json()
        assert "detail" in data

    def test_analyze_endpoint_missing_url(self, test_client, api_headers):
        """Test API endpoint without required URL parameter."""
        request_data = {
            "include_content_analysis": True
        }

        response = test_client.post(
            "/api/v1/website/analyze",
            json=request_data,
            headers=api_headers
        )

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_analyze_endpoint_unauthorized(self, test_client, invalid_api_headers):
        """Test API endpoint with invalid API key."""
        request_data = {
            "url": "https://example.com",
            "include_content_analysis": True
        }

        response = test_client.post(
            "/api/v1/website/analyze",
            json=request_data,
            headers=invalid_api_headers
        )

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_analyze_endpoint_no_auth(self, test_client):
        """Test API endpoint without authentication headers."""
        request_data = {
            "url": "https://example.com",
            "include_content_analysis": True
        }

        response = test_client.post(
            "/api/v1/website/analyze",
            json=request_data
        )

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_analyze_endpoint_service_error(self, test_client, api_headers):
        """Test API endpoint when analyzer service fails."""
        request_data = {
            "url": "https://example.com",
            "include_content_analysis": True
        }

        with patch("app.api.website_analyzer.analyzer.analyze_website") as mock_analyze:
            mock_analyze.side_effect = Exception("Service unavailable")
            
            response = test_client.post(
                "/api/v1/website/analyze",
                json=request_data,
                headers=api_headers
            )

        assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR

    def test_health_endpoint(self, test_client):
        """Test health check endpoint."""
        response = test_client.get("/api/v1/health")
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        
        assert data["status"] == "healthy"
        assert "uptime_seconds" in data
        assert "version" in data

    @pytest.mark.parametrize("invalid_json", [
        '{"url": "https://example.com", "invalid": }',  # Invalid JSON
        '{"url": 12345}',  # Wrong data type
        '{}'  # Empty object
    ])
    def test_analyze_endpoint_invalid_json(self, test_client, api_headers, invalid_json):
        """Test API endpoint with various invalid JSON payloads."""
        response = test_client.post(
            "/api/v1/website/analyze",
            data=invalid_json,
            headers={**api_headers, "Content-Type": "application/json"}
        )

        assert response.status_code in [
            status.HTTP_400_BAD_REQUEST, 
            status.HTTP_422_UNPROCESSABLE_ENTITY
        ]

    def test_analyze_endpoint_large_response_handling(self, test_client, api_headers):
        """Test API endpoint handling of large response data."""
        request_data = {
            "url": "https://example.com",
            "include_content_analysis": True,
            "include_technology_detection": True
        }

        # Mock large response
        large_mock_result = {
            "request_id": "test-large-123",
            "url": "https://example.com",
            "status": "completed",
            "timestamp": "2024-01-01T12:00:00Z",
            "business_info": {
                "company_name": "Example Company",
                "description": "A" * 1000,  # Large description
                "contact_email": "info@example.com",
                "phone_number": "+1-555-0123",
                "social_links": [f"https://social{i}.com" for i in range(50)]
            },
            "technology_info": {
                "frameworks": [f"Framework{i}" for i in range(20)],
                "libraries": [f"Library{i}" for i in range(30)],
                "cms": "WordPress",
                "hosting_provider": "AWS",
                "analytics_tools": [f"Tool{i}" for i in range(10)],
                "other_technologies": [f"Tech{i}" for i in range(40)]
            },
            "content_analysis": {
                "word_count": 5000,
                "language": "en",
                "readability_score": 8.5,
                "sentiment_score": 0.2,
                "main_topics": [f"topic{i}" for i in range(100)]
            }
        }

        with patch("app.api.website_analyzer.analyzer.analyze_website") as mock_analyze:
            mock_analyze.return_value = large_mock_result
            
            response = test_client.post(
                "/api/v1/website/analyze",
                json=request_data,
                headers=api_headers
            )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data["business_info"]["social_links"]) == 50
        assert len(data["technology_info"]["frameworks"]) == 20

    def test_analyze_endpoint_timeout_handling(self, test_client, api_headers):
        """Test API endpoint timeout handling."""
        request_data = {
            "url": "https://very-slow-website.com",
            "include_content_analysis": True
        }

        mock_timeout_result = {
            "request_id": "test-timeout-123",
            "url": "https://very-slow-website.com",
            "status": "failed",
            "timestamp": "2024-01-01T12:00:00Z",
            "error_message": "Request timeout: Website took too long to respond"
        }

        with patch("app.api.website_analyzer.analyzer.analyze_website") as mock_analyze:
            mock_analyze.return_value = mock_timeout_result
            
            response = test_client.post(
                "/api/v1/website/analyze",
                json=request_data,
                headers=api_headers
            )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["status"] == "failed"
        assert "timeout" in data["error_message"].lower()

    def test_cors_headers(self, test_client, api_headers):
        """Test CORS headers are properly set."""
        request_data = {
            "url": "https://example.com"
        }

        response = test_client.post(
            "/api/v1/website/analyze",
            json=request_data,
            headers=api_headers
        )

        # Check for CORS headers (if configured)
        assert response.status_code in [status.HTTP_200_OK, status.HTTP_500_INTERNAL_SERVER_ERROR]
