# CRM domain tool

Leave balance calculator: Estimate remaining contact quality after used and pending days.

Endpoint: `POST /api/tools/execute` with `{"tool": "contact_quality_score", "input": {"annualEntitlement": 24, "daysUsed": 8, "pendingDays": 3}}`. Authenticated workspace token required.
