# Live Demo
## Applied Medallion Architecture

- **Setup**: Spark Environment with Delta Lake
- **Workflow**:
    1. Ingesting CSV/JSON to **Bronze**
    2. Schema Enforcement & Cleaning to **Silver**
    3. Materializing Business Metrics to **Gold**

---

## Demo: Time Travel & ACID
- Demonstrating a rollback after a failed write.
- Querying historical versions of the Silver table.
