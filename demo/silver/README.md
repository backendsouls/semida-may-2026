# Silver Service

The second layer of the Medallion Architecture. It cleans and refines the raw data.

## Role
- Reads structured data from the Bronze layer.
- Performs data cleaning: lowercasing roles, parsing timestamps.
- Filters and selects security-relevant columns.
- Triggers the Gold layer upon successful completion.

## Running the Service
Start the FastAPI server:

```bash
uv run python src/silver/app.py
```

The service runs on port `8002`.
