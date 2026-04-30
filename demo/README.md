# Medallion Architecture Demo: RBAC Audit Pipeline

This demo implements a functional, asynchronous medallion architecture pipeline using Python microservices and a Django-based management dashboard.

## Architecture Overview

1.  **Source Generator**: Simulates an RBAC system producing **Bunyan JSON logs**.
2.  **Management Service (Django)**: A web dashboard to manually trigger and monitor the pipeline.
3.  **Bronze Layer**: Ingests raw JSON logs into a structured CSV format.
4.  **Silver Layer**: Cleans, refines, and filters the audit data.
5.  **Gold Layer**: Aggregates security metrics (e.g., access denials per role).
6.  **Data API**: Serves the final security insights via REST.

---

## Prerequisites

- **Python 3.12+**
- **uv** (Python package and project manager): `curl -LsSf https://astral.sh/uv/install.sh | sh`

---

## Running with Docker Compose

If you have Docker installed, you can run all services with a single command:

```bash
cd demo
docker compose up --build
```

The dashboard will be available at [http://localhost:8000](http://localhost:8000).

---

## Running Locally (Manually)

### 1. Initialize the Management Service (Django Migrations)

The management service requires a local SQLite database to handle session and message data.

```bash
cd demo/management-service
uv run python src/management_service/manage.py migrate
```

### 2. Start the Services

Open 5 separate terminal windows (or use background processes) to start each component of the architecture:

#### Terminal 1: Management Dashboard (Port 8000)
```bash
cd demo/management-service
uv run python src/management_service/manage.py runserver 8000
```

#### Terminal 2: Bronze Service (Port 8001)
```bash
cd demo/bronze
uv run python src/bronze/app.py
```

#### Terminal 3: Silver Service (Port 8002)
```bash
cd demo/silver
uv run python src/silver/app.py
```

#### Terminal 4: Gold Service (Port 8003)
```bash
cd demo/gold
uv run python src/gold/app.py
```

#### Terminal 5: Data API (Port 8004)
```bash
cd demo/api
uv run python src/api/app.py
```

#### Terminal 6: Source Generator Service (Port 8005)
```bash
cd demo/source-generator
uv run python src/source_generator/app.py
```

---

## Usage Guide

1.  **Access the Dashboard**: Open [http://localhost:8000](http://localhost:8000) in your browser.
2.  **Generate Logs**: Click **"Trigger Source Generator"**. This will create a new Bunyan log file in `demo/.data/sources/`.
3.  **Process Data**:
    - Click **"Trigger Bronze"** to move data to the Bronze layer.
    - Click **"Trigger Silver"** to clean the data.
    - Click **"Trigger Gold"** to generate the security audit summary.
4.  **Check Results**:
    - Click **"Check API Status"** to ensure the API is up.
    - Visit `http://localhost:8004/audit/summary` to see the final aggregated security metrics.

---

## Data Storage
The pipeline simulates a data lake in the `demo/.data/` folder:
- `/sources/`: Raw Bunyan logs (`.log`)
- `/bronze/`: Structured raw data (`.csv`)
- `/silver/`: Cleaned and refined data (`.csv`)
- `/gold/`: Final business aggregates (`.csv`)
