import uvicorn
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
import httpx
import pandas as pd
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Bronze Service")

BRONZE_DIR = "../.data/bronze"
SILVER_URL = "http://localhost:8002/trigger"

class TriggerMessage(BaseModel):
    source_path: str

import glob

async def process_bronze(source_path: str):
    logger.info(f"Ingesting {source_path} to Bronze")
    try:
        if source_path == "manual":
            # Pick the latest .log file from sources
            list_of_files = glob.glob('../.data/sources/*.log')
            if not list_of_files:
                logger.error("No source logs found for manual trigger")
                return
            source_path = max(list_of_files, key=os.path.getctime)
            logger.info(f"Manual trigger: processing latest file {source_path}")

        # Bunyan logs are line-delimited JSON
        df = pd.read_json(source_path, lines=True)
        
        # In Bronze, we store as-is with ingestion metadata
        df['ingestion_timestamp'] = pd.Timestamp.now()
        
        filename = os.path.basename(source_path).replace('.log', '.csv')
        bronze_path = os.path.join(BRONZE_DIR, filename)
        
        os.makedirs(BRONZE_DIR, exist_ok=True)
        df.to_csv(bronze_path, index=False)
        logger.info(f"Saved to {bronze_path}")
        
    except Exception as e:
        logger.error(f"Bronze processing failed: {e}")

@app.post("/trigger")
async def trigger(message: TriggerMessage, background_tasks: BackgroundTasks):
    logger.info(f"Trigger received for {message.source_path}")
    background_tasks.add_task(process_bronze, message.source_path)
    return {"status": "Bronze ingestion initiated"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
