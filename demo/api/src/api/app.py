import uvicorn
from fastapi import FastAPI
import pandas as pd
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Data API")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
GOLD_DIR = os.path.join(BASE_DIR, ".data", "gold")
GOLD_FILE = os.path.join(GOLD_DIR, "rbac_role_summary.csv")

@app.get("/audit/summary")
async def get_audit_summary():
    if not os.path.exists(GOLD_FILE):
        return {"error": "Audit data not yet available"}
    
    try:
        df = pd.read_csv(GOLD_FILE)
        return df.to_dict(orient="records")
    except Exception as e:
        logger.error(f"Failed to read gold data: {e}")
        return {"error": str(e)}

@app.get("/status")
async def get_status():
    return {"status": "API is running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8004)
