import logging

from fastapi import APIRouter, Depends

from medallion_core import (
    DeltaTableReader,
    DeltaTableWriter
)
from models import GoldTrigger
from services import GoldAggregationService
from config import DEFAULT_SILVER_DIR, DEFAULT_GOLD_DIR

router = APIRouter()
logger = logging.getLogger(__name__)


def get_gold_service():
    reader = DeltaTableReader(DEFAULT_SILVER_DIR)
    writer = DeltaTableWriter(DEFAULT_GOLD_DIR, mode="overwrite")
    return GoldAggregationService(reader, writer)


@router.post("/trigger")
async def trigger(
        message: GoldTrigger,
        service: GoldAggregationService = Depends(get_gold_service)
):
    try:
        result = service.aggregate(message.silver_path)
        return {
            "status": "success",
            "message": result.message,
            "count": result.count,
            "sample": result.sample,
            "summary": result.summary
        }
    except Exception as e:
        logger.exception("Gold aggregation failed with unhandled exception")
        return {"status": "error", "message": str(e)}
