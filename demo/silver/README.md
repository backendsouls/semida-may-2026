# Silver Service (Medallion Architecture)

The **Silver Layer** is the refinement stage of the data engineering pipeline. It transforms raw data from the Bronze
layer into a cleaned, normalized, and optimized format suitable for analytical querying and aggregation.

## Key Responsibilities

- **Data Refinement**: Reads raw audit events from the **Bronze Delta Lake**.
- **Normalization**: Standardizes data formats, such as lowercasing `role` strings for consistent grouping.
- **Type Casting**: Converts ISO 8601 strings into high-performance `TIMESTAMP` objects using DuckDB's casting engine.
- **Schema Selection**: Prunes unnecessary technical fields from the raw logs, keeping only the 7 core audit columns
  needed for business intelligence.
- **ACID Persistence**: Saves the refined dataset back into a **Delta Lake** at `.data/silver/`.

## Data Architecture & Flow

The Silver layer acts as the "source of truth" for cleaned events. Unlike the Bronze layer, which preserves the original
source format, Silver represents a validated and business-ready state of each event.

1. **Read**: Consumes the Bronze Delta table at `.data/bronze/` using DuckDB via Arrow.
2. **Transform**: Executes SQL-like projections:
    - `time::TIMESTAMP`
    - `lower(role)`
3. **Validate**: Ensures the data conforms to the expected Silver schema (Audit Fields).
4. **Write**: Overwrites the Silver Delta table at `.data/silver/`.

## Technical Stack

- **DuckDB**: Used as the primary transformation engine for its superior SQL support and performance.
- **Delta Lake**: Provides the reliable storage layer with support for schema evolution and time travel.
- **FastAPI**: Provides a modular REST interface for pipeline orchestration.
- **Medallion Core**: Shared library providing storage and I/O abstractions.

## API Usage

### Trigger Refinement

**POST** `/trigger`

```json
{
  "bronze_path": "manual"
}
```

## Running the Service

```bash
uv run python src/silver/app.py
```

The service runs on port `8002`.
