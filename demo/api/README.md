# Data API Service

A decoupled microservice that serves security audit insights to consumers.

## Role

- High-performance REST endpoint for querying security metrics.
- **Decoupled from Data Lake**: It does not know about the Medallion architecture (Bronze/Silver/Gold) or Delta Lake.
- **Source of Truth**: Serves data exclusively from a local **SQLite database** (`.data/api_audit.db`).

## Architecture

- **Storage**: SQLite (SQL Table: `rbac_metrics`)
- **Engine**: Standard Python `sqlite3` driver.

## Running the Service

```bash
uv run python src/api/app.py
```

The service runs on port `8004`.
