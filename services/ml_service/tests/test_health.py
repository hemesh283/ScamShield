"""
services.ml_service.tests.test_health — Health check tests for the ML Service.

Run from services/ml_service/:
    pytest tests/ -v
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_200():
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_ok_status():
    response = client.get("/health")
    data = response.json()
    assert data["status"] == "ok"


def test_health_returns_service_name():
    response = client.get("/health")
    data = response.json()
    assert data["service"] == "ml_service"


def test_predict_text_stub_returns_501():
    response = client.post("/predict/text", json={"text": "Test message"})
    assert response.status_code == 501


def test_predict_url_stub_returns_501():
    response = client.post("/predict/url", json={"url": "http://example.com"})
    assert response.status_code == 501
