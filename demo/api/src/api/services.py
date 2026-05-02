import logging
import sqlite3
import os

logger = logging.getLogger(__name__)

class AuditRepository:
    def __init__(self, db_path: str):
        self.db_path = db_path

    def get_summary(self) -> list:
        if not os.path.exists(self.db_path):
            raise FileNotFoundError("Database not found")
            
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            # Explicitly select columns to exclude aggregation_timestamp
            cursor.execute("SELECT role, success, denied, error, total_attempts FROM rbac_metrics")
            rows = cursor.fetchall()
            
            conn.close()
            return [dict(row) for row in rows]
        except Exception as e:
            logger.error(f"Failed to read audit summary from SQL: {e}")
            raise
