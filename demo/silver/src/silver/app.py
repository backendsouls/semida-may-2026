import uvicorn
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
import httpx
import pandas as pd
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Silver Service")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
SILVER_DIR = os.path.join(BASE_DIR, ".data", "silver")
BRONZE_DIR = os.path.join(BASE_DIR, ".data", "bronze")
GOLD_URL = os.getenv("GOLD_URL", "http://localhost:8003/trigger")

class SilverTrigger(BaseModel):
    bronze_path: str

import glob

async def process_silver(bronze_path: str):
    logger.info(f"Refining {bronze_path} to Silver")
    try:
        if bronze_path == "manual":
            # Pick the latest .csv file from bronze
            list_of_files = glob.glob(os.path.join(BRONZE_DIR, "*.csv"))
            if not list_of_files:
                logger.error(f"No bronze data found in {BRONZE_DIR}")
                return
            bronze_path = max(list_of_files, key=os.path.getctime)
            logger.info(f"Manual trigger: processing latest file {bronze_path}")

        df = pd.read_csv(bronze_path)
        
        # Refining: Parse timestamps and filter columns
        df['time'] = pd.to_datetime(df['time'])
        
        # Cleaning: Ensure consistency (e.g., lower case roles)
        df['role'] = df['role'].str.lower()
        
        # Select relevant audit fields
        cols = ['time', 'user_id', 'role', 'action', 'resource', 'status']
        df = df[cols]
        
        filename = os.path.basename(bronze_path)
        silver_path = os.path.join(SILVER_DIR, filename)
        
        os.makedirs(SILVER_DIR, exist_ok=True)
        df.to_csv(silver_path, index=False)
        logger.info(f"Saved to {silver_path}")
        
    except Exception as e:
        logger.error(f"Silver processing failed: {e}")

@app.post("/trigger")
async def trigger(message: SilverTrigger, background_tasks: BackgroundTasks):
    logger.info(f"Trigger received for {message.bronze_path}")
    background_tasks.add_task(process_silver, message.bronze_path)
    return {"status": "Silver cleaning initiated"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8002)
