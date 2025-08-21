# Locust Performance Test for Website Analyzer API
"""
Basic load testing configuration for Website Analyzer API.
Run with: locust --headless -u 10 -r 2 -t 30s --host http://localhost:8000 -f tests/locustfile.py
"""

from locust import HttpUser, task, between
import json


class WebsiteAnalyzerUser(HttpUser):
    """Load testing user for Website Analyzer API."""
    
    wait_time = between(1, 3)  # Wait 1-3 seconds between requests
    
    def on_start(self):
        """Called when a simulated user starts."""
        self.headers = {
            "X-API-Key": "test-performance-key",
            "Content-Type": "application/json"
        }
    
    @task(3)
    def test_health_endpoint(self):
        """Test the health check endpoint (lighter load)."""
        self.client.get("/api/v1/health")
    
    @task(1)
    def test_analyze_website(self):
        """Test the main website analysis endpoint."""
        payload = {
            "url": "https://example.com",
            "include_content_analysis": True,
            "include_technology_detection": True
        }
        
        with self.client.post(
            "/api/v1/website/analyze",
            json=payload,
            headers=self.headers,
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            elif response.status_code == 401:
                response.failure("Authentication failed")
            else:
                response.failure(f"Unexpected status code: {response.status_code}")
