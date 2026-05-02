import logging

from fastapi import APIRouter, Depends

from medallion_core import (
    TriggerMessage,
    FileSystemJsonReader,
    DeltaTableWriter
)
from services import BronzeIngestionService
from config import DEFAULT_SOURCES_DIR, DEFAULT_BRONZE_DIR

router = APIRouter()
logger = logging.getLogger(__name__)


def get_ingestion_service():
    reader = FileSystemJsonReader(DEFAULT_SOURCES_DIR)
    writer = DeltaTableWriter(DEFAULT_BRONZE_DIR, mode="overwrite", partition_by=["schema_version"])
    return BronzeIngestionService(reader, writer, DEFAULT_BRONZE_DIR)


@router.post("/trigger")
async def trigger(
        message: TriggerMessage,
        service: BronzeIngestionService = Depends(get_ingestion_service)
):
    try:
        result = service.ingest(message.source_path)
        return {
            "status": "success",
            "message": result.message,
            "count": result.count,
            "sample": result.sample,
            "summary": result.summary
        }
    except Exception as e:
        logger.exception("Ingestion failed with unhandled exception")
        return {"status": "error", "message": str(e)}
