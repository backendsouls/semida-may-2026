import logging
import os

import duckdb

from medallion_core import (
    ActionResult,
    DataReader
)

logger = logging.getLogger(__name__)


class DataHandoffService:
    def __init__(self, reader: DataReader, db_path: str):
        self.reader = reader
        self.db_path = db_path

    def promote(self, gold_path: str) -> ActionResult:
        logger.info(f"Starting Data Handoff promotion to SQL: {gold_path}")
        rel = self.reader.read(gold_path)

        # Convert to Arrow Table to break connection affinity
        # This allows us to use the data in a new connection for the export
        arrow_data = rel.arrow().read_all()

        # Ensure the output directory exists
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)

        # Create a new connection for the SQLite export
        con = duckdb.connect()
        con.execute("INSTALL sqlite;")
        con.execute("LOAD sqlite;")

        # Export the Arrow data to the SQLite database
        con.execute(f"ATTACH '{self.db_path}' AS api_db (TYPE SQLITE);")
        con.execute("DROP TABLE IF EXISTS api_db.rbac_metrics;")
        # DuckDB can automatically scan the 'arrow_data' variable in the local scope
        con.execute("CREATE TABLE api_db.rbac_metrics AS SELECT * FROM arrow_data;")
        con.execute("DETACH api_db;")

        count = len(arrow_data)

        summary = {
            "Layer": "Handoff",
            "Promotion Target": "SQLite (API Database)",
            "Promoted Records": count,
            "SQL Table": "rbac_metrics",
            "Status": "Data Promoted to Production"
        }

        return ActionResult(
            count=count,
            message=f"Successfully promoted {count} roles to the SQL API Database at {self.db_path}",
            sample=rel.limit(10).arrow().read_all().to_pylist(),
            summary=summary
        )
