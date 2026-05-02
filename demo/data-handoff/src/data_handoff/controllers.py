import logging

from fastapi import APIRouter, Depends

from medallion_core import DeltaTableReader
from models import HandoffTrigger
from services import DataHandoffService
from config import DEFAULT_GOLD_DIR, DB_PATH

router = APIRouter()
logger = logging.getLogger(__name__)


def get_handoff_service():
    reader = DeltaTableReader(DEFAULT_GOLD_DIR)
    return DataHandoffService(reader, DB_PATH)


@router.post("/trigger")
async def trigger(
        message: HandoffTrigger,
        service: DataHandoffService = Depends(get_handoff_service)
):
    try:
        result = service.promote(message.gold_path)
        return {
            "status": "success",
            "message": result.message,
            "count": result.count,
            "sample": result.sample,
            "summary": result.summary
        }
    except Exception as e:
        logger.exception("Data handoff failed with unhandled exception")
        return {"status": "error", "message": str(e)}
