# Bronze Service (Medallion Architecture)

The **Bronze Layer** is the first stage of the data engineering pipeline. It serves as the landing zone for raw data,
ensuring that source logs are captured faithfully while enforcing basic structural integrity.

## Key Responsibilities

- **Raw Ingestion**: Consumes Bunyan-formatted JSON logs from the source directory.
- **Schema Enforcement**: Performs strict validation of required fields (e.g., `v`, `level`, `user_id`, `status`) to
  prevent corrupted data from entering the lake.
- **Metadata Enrichment**: Injects technical metadata including `ingestion_timestamp` and `schema_version`.
- **Delta Lake Integration**: Persists data using the **Delta Lake** format, providing ACID transactions and efficient
  storage.
- **Physical Partitioning**: Organizes data on disk by `schema_version` to support future schema evolution and query
  optimization.

## Data Flow

1. **Read**: Scans `.data/sources` for the latest generated log file.
2. **Validate**: Ensures all 12 mandatory raw log columns are present.
3. **Enrich**: Adds `schema_version` (currently `v1`) and the current timestamp.
4. **Write**: Overwrites the Delta table at `.data/bronze`, partitioned by version.

## Technical Stack

- **DuckDB**: High-performance execution engine for schema validation and data processing.
- **Delta Lake (deltalake-python)**: High-performance storage layer with schema evolution support.
- **PyArrow**: Used for intermediate data representation and efficient Delta Lake writing.
- **Medallion Core**: Shared library for DuckDB-based storage abstractions.

## API Usage

### Trigger Ingestion

**POST** `/trigger`

```json
{
  "source_path": "manual"
}
```

## Running the Service

```bash
uv run python src/bronze/app.py
```

The service runs on port `8001`.
