import pytest
from app.domain import run_tool, run_analytics


def test_crm_contact_quality_score():
    result = run_tool("contact_quality_score", {"email": True, "phone": True, "company": True, "jobTitle": True, "source": "REFERRAL"})
    assert result["score"] == 100
    assert result["priority"] == "HIGH"


def test_crm_pipeline_summary():
    result = run_analytics("pipeline-summary", {"deals": [{"stage": "new", "value": 100}, {"stage": "won", "value": 250}]})
    assert result["dealCount"] == 2
    assert result["pipelineValue"] == 350
    assert result["wonValue"] == 250


def test_unknown_tool_rejected():
    with pytest.raises(ValueError):
        run_tool("unknown", {})


def test_negative_deal_value_rejected():
    with pytest.raises(ValueError):
        run_analytics("pipeline-summary", {"deals": [{"stage": "new", "value": -1}]})


def test_contact_directory_pdf():
    from fastapi.testclient import TestClient
    from app.main import app
    response = TestClient(app).post("/api/v1/documents/contact-directory-pdf", json={"contacts":[{"name":"Alex Morgan","email":"alex@example.com","company":"Northwind","status":"qualified"}]})
    assert response.status_code == 200
    assert response.json()["filename"] == "crm-contact-directory.pdf"
    assert response.json()["contactCount"] == 1
    assert response.json()["contentBase64"]
