# Medallion Architecture Demo

This workspace implements a functional, asynchronous medallion architecture pipeline.

## Services

- **Source Generator** (`source-generator`): Generates synthetic CSV data and notifies the management service.
- **Management Service** (`management-service`): Orchestrates the workflow. Receives notifications or manual REST triggers.
- **Bronze** (`bronze`): Ingests raw data.
- **Silver** (`silver`): Cleans and filters data.
- **Gold** (`gold`): Aggregates data for business consumption.
- **Data API** (`api`): Serves the final aggregated data.

## Workflow

1. `source-generator` -> `management-service` (POST /new-data)
2. `management-service` -> `bronze` (POST /trigger)
3. `bronze` -> `silver` (POST /trigger)
4. `silver` -> `gold` (POST /trigger)
5. `gold` (aggregates and saves)
6. `api` (reads from gold storage)

## How to Run

You can run each service using `uv run python -m <package_name>.app` (or similar).

### Start Services (in separate terminals or background)

```bash
# Terminal 1: Management Service (Django)
cd demo/management-service && uv run python src/management_service/manage.py runserver 8000

# Terminal 2: Bronze
cd demo/bronze && uv run python src/bronze/app.py

# Terminal 3: Silver
cd demo/silver && uv run python src/silver/app.py

# Terminal 4: Gold
cd demo/gold && uv run python src/gold/app.py

# Terminal 5: API
cd demo/api && uv run python src/api/app.py
```

### Trigger Data Generation

```bash
# Terminal 6: Source Generator
cd demo/source-generator && uv run python src/source_generator/main.py
```

### Manual Trigger

```bash
curl -X POST "http://localhost:8000/manual-trigger?source_path=/path/to/your/data.csv"
```
