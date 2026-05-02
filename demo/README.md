# Medallion Architecture Demo: RBAC Audit Pipeline

This demo implements a functional, asynchronous medallion architecture pipeline using Python microservices and a
Django-based management dashboard.

## Architecture Overview

1. **Source Generator**: Simulates an RBAC system producing **Bunyan JSON logs**.
2. **Management Service (Django)**: A web dashboard to manually trigger and monitor the pipeline.
3. **Bronze Layer**: Ingests raw JSON logs into a **Delta Lake** partitioned by schema version.
4. **Silver Layer**: Refines and normalizes audit data using **DuckDB**.
5. **Gold Layer**: Aggregates security metrics using **DuckDB SQL**.
6. **Data API**: Serves final security insights from the Gold Delta Lake.

---

## Technical Stack

- **Engine**: DuckDB (Low-latency analytical processing)
- **Storage**: Delta Lake (ACID transactions, time-travel, schema evolution)
- **Language**: Python 3.12 (Microservices with FastAPI)
- **Management**: Django (Control Plane)

---

## Data Storage

The pipeline simulates a modern data lake in the `demo/.data/` folder:

- `/sources/`: Raw Bunyan logs (`.log`)
- `/bronze/`: Delta Lake (Raw partitioned data)
- `/silver/`: Delta Lake (Refined audit events)
- `/gold/`: Delta Lake (Final business aggregates)
