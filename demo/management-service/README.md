# Management Service

A Django-based orchestration dashboard that manages the Medallion Architecture pipeline.

## Features
- **Web Interface**: A dashboard to manually trigger each stage of the pipeline.
- **REST Endpoints**: Receives notifications from the Source Generator.
- **Asynchronous Triggers**: Uses `httpx` to non-blockingly trigger processing layers.

## Setup
You must run migrations before the first execution:

```bash
uv run python src/management_service/manage.py migrate
```

## Running the Service
Start the Django development server:

```bash
uv run python src/management_service/manage.py runserver 8000
```

Access the dashboard at [http://localhost:8000](http://localhost:8000).
