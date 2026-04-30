# Gold Service

The final layer of the Medallion Architecture. It provides business-level aggregations.

## Role
- Reads refined data from the Silver layer.
- Aggregates security metrics: calculates access counts and denial rates per user role.
- Materializes the final summary for business consumption.

## Running the Service
Start the FastAPI server:

```bash
uv run python src/gold/app.py
```

The service runs on port `8003`.
