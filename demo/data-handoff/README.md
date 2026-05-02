# Data Handoff Service

This service is responsible for exporting data from the **Gold Delta Lake** to the **Data API** or other consumer-facing storage.

## Role
- Reads the final aggregates from the Gold layer.
- Performs final formatting or validation for the consumer.
- Acts as the gatekeeper for data promotion to production-facing APIs.

## Architecture
- **Input**: Gold Delta Lake (`.data/gold`)
- **Output**: Handed-off dataset (Simulated by verifying the data readiness)

## Running the Service
```bash
uv run python src/data_handoff/app.py
```
The service runs on port `8006`.
