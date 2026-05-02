from fastapi import APIRouter, Depends

from services import LogGeneratorService, FileLogSink
from config import DEFAULT_SOURCES_DIR

router = APIRouter()


def get_generator_service():
    sink = FileLogSink(DEFAULT_SOURCES_DIR)
    return LogGeneratorService(sink)


@router.post("/generate")
async def generate(service: LogGeneratorService = Depends(get_generator_service)):
    return service.generate_batch()
