# Source Generator

This service simulates an RBAC (Role-Based Access Control) system from a company by generating security audit logs.

## Features
- Generates line-delimited JSON logs in **Bunyan format**.
- Simulates randomized user actions (`login`, `access_resource`, `delete_resource`, etc.).
- Implements basic role-based logic to determine `success` or `denied` status.

## Running the Service
Start the FastAPI server:

```bash
uv run python src/source_generator/app.py
```

The service runs on port `8005`.

### Endpoint
- `POST /generate`: Triggers the generation of a new batch of logs.

## Output
Logs are saved to `../.data/sources/rbac_logs_[timestamp].log`.
