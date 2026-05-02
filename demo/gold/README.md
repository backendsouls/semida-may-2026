# Gold Service (Medallion Architecture)

The **Gold Layer** is the final stage of the data engineering pipeline. It transforms refined event-level data from the
Silver layer into business-ready aggregates and key performance indicators (KPIs).

## Key Responsibilities

- **Business Aggregation**: Consumes cleaned audit events from the **Silver Delta Lake**.
- **Metrics Calculation**: Computes summary statistics, specifically RBAC (Role-Based Access Control) metrics including
  success, denial, and error counts.
- **Data Pivoting**: Uses DuckDB to transform granular status events into a columnar summary format (Pivoting status
  counts per role).
- **Snapshot Persistence**: Materializes the aggregated results into the **Gold Delta Lake** for high-performance
  consumption by APIs and BI tools.

## Data Architecture & Flow

The Gold layer represents the highly curated, consumption-ready state of the data. It is optimized for reporting rather
than raw event inspection.

1. **Read**: Consumes the Silver Delta table at `.data/silver/` using DuckDB.
2. **Aggregate**: Executes analytical SQL queries:
    - `count_if(status = 'success')`
    - `count_if(status = 'denied')`
    - Group by `role`.
3. **Enrich**: Adds `aggregation_timestamp` to the summary.
4. **Write**: Overwrites the Gold Delta table at `.data/gold/`.

## Technical Stack

- **DuckDB**: Serves as the high-performance OLAP engine for complex aggregations and pivoting.
- **Delta Lake**: Provides the reliable storage layer for final business-ready tables.
- **FastAPI**: Provides a modular REST interface for triggering the final stage of the pipeline.
- **Medallion Core**: Shared library for storage abstractions and Arrow-based data transfers.

## API Usage

### Trigger Aggregation

**POST** `/trigger`

```json
{
    "silver_path": "manual"
}
```

## Running the Service

```bash
uv run python src/gold/app.py
```

The service runs on port `8003`.
