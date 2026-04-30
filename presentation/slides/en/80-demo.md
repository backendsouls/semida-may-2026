# Live Demo
## Applied Medallion Architecture

- **Workspace**: Python-based microservices using `uv`
- **Data Source**: RBAC Audit Logs (**Bunyan format**)
- **Services**:
    - `source-generator`: RBAC log production (JSON)
    - `management-service`: Workflow orchestration (Async/REST)
    - `bronze`, `silver`, `gold`: Sequential audit processing
    - `api`: Security metrics serving

---

## Demo Workflow
1. **Trigger**: `source-generator` creates a Bunyan log and notifies `management`.
2. **Orchestration**: `management` triggers the `bronze` service.
3. **Propagation**: Data flows through `silver` (cleaning) to `gold` (audit aggregation).
4. **Consumption**: Security insights served via the `api`.
