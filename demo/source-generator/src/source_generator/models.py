from typing import List
from pydantic import BaseModel

class LogGenerationResult(BaseModel):
    status: str
    filename: str
    path: str
    count: int
    sample: List[dict]
    summary: dict
