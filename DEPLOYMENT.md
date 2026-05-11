# Deployment Guide

This project is ready to run locally with Docker and can be deployed to a VM, Azure App Service, Azure Container Apps, or any container platform that supports Docker images.

## Required Environment Variables

Local development works without Azure or Power BI credentials. Production cloud features need these values:

```text
SECRET_KEY=
DATABASE_URL=
REDIS_URL=
CELERY_BROKER_URL=
CELERY_RESULT_BACKEND=
UPLOAD_FOLDER=
AZURE_STORAGE_CONNECTION_STRING=
AZURE_STORAGE_CONTAINER=
POWER_BI_WORKSPACE_ID=
POWER_BI_DATASET_ID=
POWER_BI_TENANT_ID=
POWER_BI_CLIENT_ID=
POWER_BI_CLIENT_SECRET=
SCHEDULER_ENABLED=true
```

## Local Docker Deployment

```bash
docker compose up -d --build
docker compose exec web flask init-db
docker compose exec web pytest
```

Open:

```text
http://localhost:5000/
```

## Azure Blob Storage Setup

1. Create an Azure Storage Account.
2. Create a Blob container, for example `analytics`.
3. Copy the Storage Account connection string.
4. Set:

```text
AZURE_STORAGE_CONNECTION_STRING=<your connection string>
AZURE_STORAGE_CONTAINER=analytics
```

Then use:

```text
GET  /api/azure/blobs
GET  /api/azure/stats
POST /api/azure/process/<blob-name>
```

## Power BI Setup

1. Create a Microsoft Entra app registration.
2. Create a client secret.
3. Grant the app Power BI API permission for dataset refresh.
4. Allow service principals in the Power BI admin portal.
5. Add the service principal to the Power BI workspace.
6. Set:

```text
POWER_BI_TENANT_ID=<tenant id>
POWER_BI_CLIENT_ID=<app/client id>
POWER_BI_CLIENT_SECRET=<client secret>
POWER_BI_WORKSPACE_ID=<workspace id>
POWER_BI_DATASET_ID=<dataset id>
```

Then use:

```text
GET  /api/powerbi/status
POST /api/powerbi/refresh
```

## Scheduler

The scheduler container runs:

```bash
python -m app.scheduler
```

It triggers a Power BI refresh every day at `06:00 UTC` when Power BI credentials are configured.

## GitHub Actions

The workflow in `.github/workflows/ci.yml` installs dependencies and runs `pytest` on pushes and pull requests to `main`.
