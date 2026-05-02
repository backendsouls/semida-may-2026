import logging

from medallion_core import (
    ActionResult,
    DataReader,
    DataWriter
)

logger = logging.getLogger(__name__)


class GoldAggregationService:
    def __init__(self, reader: DataReader, writer: DataWriter):
        self.reader = reader
        self.writer = writer

    def aggregate(self, silver_path: str) -> ActionResult:
        logger.info(f"Starting Gold aggregation for: {silver_path}")
        rel = self.reader.read(silver_path)

        # Use DuckDB to pivot and aggregate
        agg_rel = rel.aggregate("""
            role,
            count_if(status = 'success') as success,
            count_if(status = 'denied') as denied,
            count_if(status = 'error') as error,
            count(*) as total_attempts
        """, "role")

        agg_rel = agg_rel.project("*, now() as aggregation_timestamp")

        output_path = self.writer.write(agg_rel)

        unique_roles = agg_rel.count("role").fetchone()[0]
        total_processed = agg_rel.sum("total_attempts").fetchone()[0]

        summary = {
            "Layer": "Gold",
            "Execution Engine": "DuckDB",
            "Summary Table": "RBAC Metrics",
            "Unique Roles": int(unique_roles),
            "Total Processed": int(total_processed or 0),
            "Aggregation": "Group by [Role, Status] (PIVOT)"
        }

        return ActionResult(
            count=int(unique_roles),
            message=f"Successfully aggregated data to Gold Delta Lake at {output_path}",
            sample=agg_rel.limit(10).arrow().read_all().to_pylist(),
            summary=summary
        )
