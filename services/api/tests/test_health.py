"""
services.api.tests.test_health — Health check tests for the API Gateway.

Run from services/api/:
    pytest tests/ -v
"""

from __future__ import annotations

import os
import sys

# Add the service root to sys.path so 'app' is importable when running pytest
# from the repo root or from services/api/
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_200():
    """GET /health should return HTTP 200."""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_ok_status():
    """GET /health body should contain status=ok."""
    response = client.get("/health")
    data = response.json()
    assert data["status"] == "ok"


def test_health_returns_service_name():
    """GET /health body should identify the service as 'api'."""
    response = client.get("/health")
    data = response.json()
    assert data["service"] == "api"


def test_check_stub_returns_501():
    """POST /check should return HTTP 501 until implemented."""
    response = client.post(
        "/check",
        json={"type": "text", "content": "Test message"},
    )
    assert response.status_code == 501


def test_report_stub_returns_501():
    """POST /report should return HTTP 501 until implemented."""
    response = client.post(
        "/report",
        json={"content_hash": "abc123", "channel": "chakshu"},
    )
    assert response.status_code == 501
