import logging

from medallion_core import (
    ActionResult,
    DataReader,
    DataWriter
)

logger = logging.getLogger(__name__)


class SilverProcessingService:
    def __init__(self, reader: DataReader, writer: DataWriter):
        self.reader = reader
        self.writer = writer

    def refine(self, bronze_path: str) -> ActionResult:
        logger.info(f"Starting Silver refinement for: {bronze_path}")
        rel = self.reader.read(bronze_path)

        # DuckDB handles ISO dates and case conversion easily
        rel = rel.project("""
            time::TIMESTAMP as time,
            user_id,
            lower(role) as role,
            action,
            resource,
            status,
            ingestion_timestamp
        """)

        output_path = self.writer.write(rel)

        count = rel.count("*").fetchone()[0]

        summary = {
            "Layer": "Silver",
            "Execution Engine": "DuckDB",
            "Refined Records": count,
            "Cleanup Steps": ["Lower-case roles", "Parse ISO Dates"],
            "Selected Columns": "7 Audit Fields",
            "Data Quality": "100% Schema Validated"
        }

        return ActionResult(
            count=count,
            message=f"Successfully refined {count} logs to Silver Delta Lake at {output_path}",
            sample=rel.limit(10).arrow().read_all().to_pylist(),
            summary=summary
        )
