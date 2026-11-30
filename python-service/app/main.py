from __future__ import annotations
from typing import Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from app.domain import run_tool, run_analytics

APP_NAME = "CRM Python Service"
app = FastAPI(title=APP_NAME, version="1.0.0", description='CRM contact quality scoring and sales pipeline analytics.')

class ExecuteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tool: str = Field(min_length=1, max_length=80)
    input: dict[str, Any] = Field(default_factory=dict)

class AnalyticsRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    data: dict[str, Any] = Field(default_factory=dict)

@app.get("/health")
def health():
    return {"status": "ok", "service": APP_NAME}

@app.get("/api/v1/capabilities")
def capabilities():
    return {"service": APP_NAME, "tool": "contact_quality_score", "analytics": "project-specific"}

@app.post("/api/v1/tools/execute")
def execute_tool(request: ExecuteRequest):
    try:
        return {"tool": request.tool, "result": run_tool(request.tool, request.input)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

@app.post("/api/v1/analytics/{action}")
def analytics(action: str, request: AnalyticsRequest):
    try:
        return {"action": action, "result": run_analytics(action, request.data)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/api/v1/documents/contact-directory-pdf")
def contact_directory_pdf(data: dict[str, Any]):
    """Render a compact, printable contact directory from workspace-supplied rows."""
    try:
        from io import BytesIO
        import base64
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas
        contacts = data.get("contacts", [])
        if not isinstance(contacts, list) or len(contacts) > 200:
            raise ValueError("contacts must be a list containing at most 200 rows.")
        buffer = BytesIO()
        pdf = canvas.Canvas(buffer, pagesize=letter)
        pdf.setTitle("CRM Contact Directory")
        y = 740
        pdf.setFont("Helvetica-Bold", 18)
        pdf.drawString(48, y, "CRM Contact Directory")
        y -= 32
        pdf.setFont("Helvetica", 9)
        pdf.drawString(48, y, f"Contacts exported: {len(contacts)}")
        y -= 28
        for index, contact in enumerate(contacts, 1):
            if y < 95:
                pdf.showPage()
                y = 740
            if not isinstance(contact, dict):
                continue
            name = str(contact.get("name") or contact.get("fullName") or "Unnamed contact")[:90]
            email = str(contact.get("email") or "—")[:100]
            company = str(contact.get("company") or "—")[:80]
            status = str(contact.get("status") or "—")[:30]
            pdf.setFont("Helvetica-Bold", 10)
            pdf.drawString(48, y, f"{index}. {name}")
            y -= 15
            pdf.setFont("Helvetica", 9)
            pdf.drawString(62, y, f"Email: {email}   Company: {company}   Status: {status}")
            y -= 22
        pdf.save()
        return {"filename": "crm-contact-directory.pdf", "contentBase64": base64.b64encode(buffer.getvalue()).decode("ascii"), "mediaType": "application/pdf", "contactCount": len(contacts)}
    except Exception as exc:
        raise HTTPException(status_code=422, detail="Could not generate the CRM contact directory PDF.") from exc
