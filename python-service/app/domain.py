from typing import Any


def _flag(data: dict[str, Any], key: str) -> bool:
    value = data.get(key, False)
    return value is True or str(value).lower() in {"1", "true", "yes", "on"}


def run_tool(tool: str, data: dict[str, Any]) -> dict[str, Any]:
    if tool != "contact_quality_score":
        raise ValueError("Unknown CRM tool.")
    checks = {"email": _flag(data, "email"), "phone": _flag(data, "phone"), "company": _flag(data, "company"), "jobTitle": _flag(data, "jobTitle")}
    source = str(data.get("source") or "OTHER").upper()
    score = 10 + sum(points for key, points in (("email", 20), ("phone", 15), ("company", 20), ("jobTitle", 10)) if checks[key])
    score += {"REFERRAL": 25, "PARTNER": 20, "LINKEDIN": 15, "WEBSITE": 12, "IMPORT": 5}.get(source, 0)
    score = min(100, score)
    return {"score": score, "priority": "HIGH" if score >= 75 else "MEDIUM" if score >= 45 else "LOW", "completeness": checks, "source": source, "note": "A data-completeness heuristic only; do not use it to make decisions about a person's eligibility or worth."}


def run_analytics(action: str, data: dict[str, Any]) -> dict[str, Any]:
    if action != "pipeline-summary":
        raise ValueError("Unknown CRM analytics action.")
    deals = data.get("deals") or []
    if not isinstance(deals, list):
        raise ValueError("deals must be a list.")
    stages: dict[str, dict[str, float | int]] = {}
    total_value = 0.0
    won_value = 0.0
    for deal in deals:
        value = float(deal.get("value", 0))
        if value < 0:
            raise ValueError("Deal values cannot be negative.")
        stage = str(deal.get("stage") or "new").lower()
        row = stages.setdefault(stage, {"count": 0, "value": 0.0})
        row["count"] = int(row["count"]) + 1
        row["value"] = float(row["value"]) + value
        total_value += value
        if stage == "won":
            won_value += value
    return {"dealCount": len(deals), "pipelineValue": round(total_value, 2), "wonValue": round(won_value, 2), "stages": stages, "note": "Revenue forecast is based only on values supplied by the workspace."}
