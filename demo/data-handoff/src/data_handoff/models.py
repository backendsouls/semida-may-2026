from pydantic import BaseModel

class HandoffTrigger(BaseModel):
    gold_path: str = "manual"
