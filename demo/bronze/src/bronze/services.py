import logging
import os
import shutil

from medallion_core import (
    DataWriter,
    DataReader,
    ActionResult,
)
from models import SchemaValidator

logger = logging.getLogger(__name__)


class BronzeIngestionService:
    def __init__(self, reader: DataReader, writer: DataWriter, bronze_dir: str):
        self.reader = reader
        self.writer = writer
        self.bronze_dir = bronze_dir

    def ingest(self, source_path: str) -> ActionResult:
        logger.info(f"Starting ingestion for: {source_path}")
        rel = self.reader.read(source_path)

        # Schema Enforcement
        logger.info("Enforcing Bronze schema...")
        rel = SchemaValidator.validate(rel)

        # Add Partitioning Metadata using DuckDB projections
        rel = rel.project(f"*, '{SchemaValidator.SCHEMA_VERSION}' as schema_version, now() as ingestion_timestamp")

        # Physically remove the old table to ensure a "new" one
        if os.path.exists(self.bronze_dir):
            logger.info(f"Removing old Delta table directory: {self.bronze_dir}")
            shutil.rmtree(self.bronze_dir)

        output_path = self.writer.write(rel)

        count = rel.count("*").fetchone()[0]

        summary = {
            "Layer": "Bronze",
            "Storage Format": "Delta Lake",
            "Execution Engine": "DuckDB",
            "Schema Enforcement": "Active (Strict)",
            "Partitioning": "schema_version",
            "Ingested Records": count,
            "Schema Columns": len(rel.columns),
            "Metadata Added": ["ingestion_timestamp", "schema_version"]
        }

        return ActionResult(
            count=count,
            message=f"Successfully ingested {count} logs to a NEW Bronze Delta Lake at {output_path}",
            sample=rel.limit(10).arrow().read_all().to_pylist(),
            summary=summary
        )
