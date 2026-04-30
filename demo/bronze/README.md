# Bronze Service

The first layer of the Medallion Architecture. It handles the raw ingestion of audit logs.

## Role
- Ingests raw Bunyan JSON logs from the `sources` directory.
- Converts JSON lines to a structured CSV format.
- Adds ingestion metadata (timestamps).
- Triggers the Silver layer upon successful completion.

## Running the Service
Start the FastAPI server:

```bash
uv run python src/bronze/app.py
```

The service runs on port `8001`.
