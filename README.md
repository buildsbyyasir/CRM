# CRM

An CRM workspace for contact records, departments, deals and activities, follow-ups, onboarding, and sales pipeline tracking.

**Status:** Functional portfolio MVP scaffold with tenant-scoped records, account registration/login, configurable workflow transitions, related records, activity history, dashboard metrics, and responsive web UI. It is not represented as a hardened enterprise production service.

## Product scope

- Main workspace entity: **Contact**.
- Lifecycle: onboarding, active, on_leave, offboarded.
- Workflow actions: activate, start_leave, return, offboard.
- Related modules: Departments, Leave requests, Attendance entries, Payroll runs.
- Domain fields: Contact ID (contactCode), Work email (email), Job title (jobTitle), Department (department), Manager (manager), Start date (startDate).

## Stack

- Next.js 15 + React 19 + TypeScript + responsive CSS.
- NestJS 11 REST API with JWT authentication, validation, Helmet, and Swagger.
- MySQL 8.4 + Prisma 6.
- Tenant-scoped records, related items and activity events.

## Requirements

Node.js 20.19+ and npm 10+, Python 3.11+, Docker Desktop (or MySQL 8.4), and a terminal.

## Run locally

1. Copy `backend/.env.example` to `backend/.env` and `frontend/.env.example` to `frontend/.env.local`.
2. The MySQL port in `backend/.env.example` is preconfigured to match this project’s Docker port.
3. Start MySQL and the Python sidecar with Docker (recommended):

```bash
docker compose up -d mysql python
```

   Or, to run Python locally instead of Docker, start only MySQL with `docker compose up -d mysql`, then in a separate terminal run `npm run python:install` and `npm run python:dev`.

4. From the project root, install Node dependencies and start the web/API workspaces:

```bash
npm install
npm run db:generate
npm run db:migrate
npm run db:seed
npm run dev
```

- Web: http://localhost:3000
- API: http://localhost:4000/api
- Swagger: http://localhost:4000/api/docs
- Health: http://localhost:4000/api/health

Demo login: `demo@crm.local` / `ChangeMe123!` (local demo only; change it before exposing the app).

## Product-specific tools

Open the **Business tools** page in the web app to run a dedicated calculator for this product. Business calculations are served by the project-specific Python FastAPI service and called through the authenticated NestJS API. The TypeScript backend remains responsible for authentication and workspace access control.

## API overview

- `POST /api/auth/register`, `POST /api/auth/login`
- `GET /api/dashboard/summary`
- `GET /api/tools/catalog`, `POST /api/tools/execute` — product-specific calculator/analysis tool
- `GET/POST /api/records`
- `GET/PATCH/DELETE /api/records/:id`
- `POST /api/records/:id/actions`
- `GET/POST /api/records/:id/related`
- `PATCH/DELETE /api/records/related/:childId`

Authenticated endpoints require `Authorization: Bearer <accessToken>`. The server derives `orgId` from the verified JWT; it never accepts a browser-supplied workspace ID for data scoping.

## Quality commands

```bash
npm run lint
npm test
npm run build
npm run python:test
```

## Security and production notes

- Replace the development JWT secret with a random secret of at least 32 characters.
- Keep `.env` files out of Git.
- Configure HTTPS, secure cookies/token storage, email verification, password reset, audit retention, backups, monitoring, rate limits, and a security review before production.
- Demo data and credentials are not production defaults.

## Publish

Create an empty GitHub repository named `CRM` and run:

```bash
bash scripts/push-to-github.sh https://github.com/YOUR_USERNAME/CRM.git
```

## Python service

The domain tool is implemented in a dedicated FastAPI service under `python-service/`. The NestJS API authenticates the user and forwards the validated tool request to that private service.


## Python document export

The Python FastAPI sidecar exposes `POST /api/v1/documents/contact-directory-pdf` for a printable CRM contact-directory PDF. It accepts up to 200 contact rows supplied by the authenticated application layer. Payroll/payslip functionality is not part of this CRM project.
