import uvicorn
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
import pandas as pd
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Gold Service")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
GOLD_DIR = os.path.join(BASE_DIR, ".data", "gold")
SILVER_DIR = os.path.join(BASE_DIR, ".data", "silver")

class GoldTrigger(BaseModel):
    silver_path: str

import glob

async def process_gold(silver_path: str):
    logger.info(f"Aggregating {silver_path} to Gold")
    try:
        if silver_path == "manual":
            # Pick the latest .csv file from silver
            list_of_files = glob.glob(os.path.join(SILVER_DIR, "*.csv"))
            if not list_of_files:
                logger.error(f"No silver data found in {SILVER_DIR}")
                return
            silver_path = max(list_of_files, key=os.path.getctime)
            logger.info(f"Manual trigger: processing latest file {silver_path}")

        df = pd.read_csv(silver_path)
        
        # Aggregation 1: Access counts and denials per Role
        role_metrics = df.groupby(['role', 'status']).size().unstack(fill_value=0).reset_index()
        if 'denied' not in role_metrics.columns:
            role_metrics['denied'] = 0
        if 'success' not in role_metrics.columns:
            role_metrics['success'] = 0
            
        role_metrics['total_attempts'] = role_metrics['success'] + role_metrics['denied']
        role_metrics['aggregation_timestamp'] = pd.Timestamp.now()
        
        filename = "rbac_role_summary.csv"
        gold_path = os.path.join(GOLD_DIR, filename)
        
        os.makedirs(GOLD_DIR, exist_ok=True)
        role_metrics.to_csv(gold_path, index=False)
        logger.info(f"Saved RBAC summary to {gold_path}")
        
    except Exception as e:
        logger.error(f"Gold processing failed: {e}")

@app.post("/trigger")
async def trigger(message: GoldTrigger, background_tasks: BackgroundTasks):
    logger.info(f"Trigger received for {message.silver_path}")
    background_tasks.add_task(process_gold, message.silver_path)
    return {"status": "Gold aggregation initiated"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8003)
