import logging

from fastapi import APIRouter, Depends

from services import AuditRepository
from config import DB_PATH

router = APIRouter()
logger = logging.getLogger(__name__)


def get_audit_repository():
    return AuditRepository(DB_PATH)


@router.get("/audit/summary")
async def get_audit_summary(repo: AuditRepository = Depends(get_audit_repository)):
    try:
        return repo.get_summary()
    except FileNotFoundError:
        return {"error": "Audit data not yet available"}
    except Exception as e:
        logger.error(f"API Error: {e}")
        return {"error": "Internal server error"}


@router.get("/status")
async def get_status():
    return {"status": "API is running"}
