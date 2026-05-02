import logging

from fastapi import APIRouter, Depends

from medallion_core import (
    DeltaTableReader,
    DeltaTableWriter
)
from models import SilverTrigger
from services import SilverProcessingService
from config import DEFAULT_BRONZE_DIR, DEFAULT_SILVER_DIR

router = APIRouter()
logger = logging.getLogger(__name__)


def get_silver_service():
    reader = DeltaTableReader(DEFAULT_BRONZE_DIR)
    writer = DeltaTableWriter(DEFAULT_SILVER_DIR, mode="overwrite")
    return SilverProcessingService(reader, writer)


@router.post("/trigger")
async def trigger(
        message: SilverTrigger,
        service: SilverProcessingService = Depends(get_silver_service)
):
    try:
        result = service.refine(message.bronze_path)
        return {
            "status": "success",
            "message": result.message,
            "count": result.count,
            "sample": result.sample,
            "summary": result.summary
        }
    except Exception as e:
        logger.exception("Silver processing failed with unhandled exception")
        return {"status": "error", "message": str(e)}
