from pydantic import BaseModel

class GoldTrigger(BaseModel):
    silver_path: str
