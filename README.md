# Data Analytics Platform

Python data analytics platform with Flask APIs, PostgreSQL, Redis, Celery, Azure Blob Storage integration, and Power BI-ready analytics endpoints.

## Highlights

- Upload and profile CSV or Excel datasets.
- Query uploaded datasets through REST endpoints.
- Track processing status in PostgreSQL.
- Manage Duty -> Task -> Subtask hierarchy records.
- Summarize Azure Blob Storage files and storage usage.
- Expose analytics endpoints for dashboard, hierarchy, patient, revenue, and Power BI workflow metrics.
- Run locally with Docker Compose.
- Use the browser dashboard at `http://localhost:5000/`.
- Browse API docs at `http://localhost:5000/docs`.

## Architecture

```text
Client / Power BI
      |
      v
Flask REST API  ---> PostgreSQL
      |
      +---------> Redis + Celery worker
      |
      +---------> Azure Blob Storage
```

## Project Structure

```text
app/
  models/       SQLAlchemy models
  routes/       Flask blueprints for API endpoints
  services/     Data processing and Azure helpers
  tasks/        Celery background jobs
  scheduler.py  Scheduled Power BI refresh job
sample_data/    Demo CSV data
tests/          Pytest coverage
```

## Quick Start

```bash
cp .env.example .env
docker compose up -d --build
```

In another terminal, initialize the database:

```bash
docker compose exec web flask init-db
```

Open:

- Dashboard: `http://localhost:5000/`
- API docs: `http://localhost:5000/docs`
- Health check: `http://localhost:5000/health`
- Dataset list: `http://localhost:5000/api/data/datasets`

## Local Python Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
flask --app app.py init-db
flask --app app.py run
```

## Example API Usage

Upload the sample dataset:

```bash
curl -F "name=Video Metrics" -F "file=@sample_data/video_metrics.csv" http://localhost:5000/api/data/upload
```

Create a hierarchy task:

```bash
curl -X POST http://localhost:5000/api/tasks ^
  -H "Content-Type: application/json" ^
  -d "{\"duty\":\"Reporting\",\"task\":\"Publish\",\"subtask\":\"Power BI refresh\"}"
```

## Main Endpoints

| Area | Endpoint | Purpose |
|---|---|---|
| Health | `GET /health` | Service status |
| Docs | `GET /openapi.json` | OpenAPI specification |
| Data | `POST /api/data/upload` | Upload CSV or Excel dataset |
| Data | `GET /api/data/datasets` | List datasets |
| Data | `GET /api/data/datasets/{id}/query` | Query dataset records |
| Analytics | `GET /api/analytics/dashboard` | Processing totals |
| Analytics | `GET /api/analytics/hierarchy` | Duty/task/subtask drill-down |
| Analytics | `GET /api/analytics/revenue` | Revenue totals from uploaded data |
| Analytics | `GET /api/analytics/performance` | Video processing performance |
| Analytics | `GET /api/analytics/patients` | Patient totals from uploaded data |
| Azure | `GET /api/azure/blobs` | List blobs |
| Azure | `GET /api/azure/stats` | Storage statistics |
| Azure | `POST /api/azure/process/{blob}` | Process a CSV/Excel blob |
| Power BI | `GET /api/powerbi/status` | Check integration configuration |
| Power BI | `POST /api/powerbi/refresh` | Trigger a Power BI dataset refresh |
| Tasks | `GET /api/tasks` | List hierarchy entries |
| Tasks | `POST /api/tasks` | Create hierarchy entry |
| Tasks | `GET /api/tasks/validate` | Validate hierarchy quality |

## Testing

```bash
pytest
```

With Docker:

```bash
docker compose exec web pytest
```

## Completion Status

Completed locally:

- Browser dashboard
- CSV/Excel upload and profiling
- PostgreSQL dataset storage
- Analytics APIs for dataset, revenue, hierarchy, and video processing performance
- Task hierarchy management
- Azure Blob Storage listing, stats, and blob processing endpoints
- Power BI status and dataset refresh endpoint
- Daily scheduler service for Power BI refresh
- Docker Compose services for web, worker, scheduler, PostgreSQL, and Redis
- GitHub Actions CI
- Deployment guide
- Pytest suite

Requires your real cloud credentials:

- Azure Blob Storage live connection
- Power BI live dataset refresh

See [DEPLOYMENT.md](DEPLOYMENT.md) for the exact Azure and Power BI setup steps.

## Portfolio Talking Points

This project demonstrates backend API design, data engineering workflows, Azure cloud integration, asynchronous processing, Docker-based deployment, and Power BI-ready analytics endpoints. It is designed to connect directly to real reporting workflows such as video processing metrics, project performance tracking, and operational analytics.
