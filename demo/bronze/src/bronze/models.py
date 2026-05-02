from duckdb import DuckDBPyRelation


class SchemaValidator:
    """Enforces that the raw data matches the expected log format."""
    SCHEMA_VERSION = "v1"
    REQUIRED_COLUMNS = [
        "v", "level", "name", "hostname", "pid", "time",
        "msg", "user_id", "role", "action", "resource", "status"
    ]

    @classmethod
    def validate(cls, rel: DuckDBPyRelation):
        # Get column names from the DuckDB relation
        columns = rel.columns
        missing = [col for col in cls.REQUIRED_COLUMNS if col not in columns]
        if missing:
            raise ValueError(f"Schema Enforcement Failed: Missing required columns: {missing}")

        return rel
