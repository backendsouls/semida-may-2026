import json
import logging
import os
import random
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List

import duckdb
import pyarrow as pa

logger = logging.getLogger(__name__)
logger.setLevel(logging.WARNING)

# --- Data ---
USERS = [
    {"id": "u101", "role": "admin"},
    {"id": "u102", "role": "developer"},
    {"id": "u103", "role": "developer"},
    {"id": "u104", "role": "manager"},
    {"id": "u105", "role": "guest"},
    {"id": "u106", "role": "developer"},
    {"id": "u107", "role": "admin"},
    {"id": "u108", "role": "analyst"},
    {"id": "u109", "role": "guest"},
    {"id": "u110", "role": "auditor"},
    {"id": "u111", "role": "developer"},
    {"id": "u112", "role": "manager"},
]

RESOURCES = [
    "database_prod", "code_repo", "hr_portal", "cloud_console", "api_gateway",
    "s3_storage_logs", "billing_system", "marketing_db", "customer_api",
    "k8s_cluster_prod", "vault_secrets", "monitoring_dashboard", "email_server"
]
ACTIONS = [
    "login", "access_resource", "logout", "update_permission", "delete_resource",
    "download_file", "upload_file", "rotate_keys", "patch_system", "query_data"
]
SERVICE_NAMES = [
    "rbac-service", "auth-service", "inventory-api", "payment-processor",
    "notification-hub", "data-ingestor", "audit-logger", "search-engine",
    "billing-engine", "user-profile-service", "metrics-collector"
]
HOSTNAMES = [
    "srv-alpha-01", "srv-alpha-02", "srv-beta-01", "srv-gamma-01", "cluster-node-04",
    "prod-db-01", "prod-web-05", "edge-proxy-02", "backup-worker-01", "worker-node-12"
]


class LogSink(ABC):
    @abstractmethod
    def save_logs(self, logs: List[dict]) -> str:
        pass


class FileLogSink(LogSink):
    def __init__(self, output_dir: str):
        self.output_dir = output_dir

    def save_logs(self, logs: List[dict]) -> str:
        os.makedirs(self.output_dir, exist_ok=True)
        for f in os.listdir(self.output_dir):
            if f.endswith(".log"):
                try:
                    os.remove(os.path.join(self.output_dir, f))
                except Exception as e:
                    logger.error(f"Failed to remove old log file {f}: {e}")

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"rbac_logs_{timestamp}.log"
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, "w") as f:
            for log in logs:
                f.write(json.dumps(log) + "\n")
        return os.path.abspath(filepath)


class LogGeneratorService:
    def __init__(self, sink: LogSink):
        self.sink = sink

    def _generate_single_log(self) -> dict:
        user = random.choice(USERS)
        action = random.choice(ACTIONS)
        resource = random.choice(RESOURCES)
        service_name = random.choice(SERVICE_NAMES)
        hostname = random.choice(HOSTNAMES)

        status = "success"
        if user["role"] == "guest" and action in ["delete_resource", "access_resource"]:
            status = "denied"
        elif user["role"] == "developer" and action == "delete_resource" and "prod" in resource:
            status = "denied"

        if random.random() < 0.02:
            status = "error"

        level = 30
        if status == "success":
            level = random.choice([20, 30])
        elif status == "denied":
            level = 40
        else:
            level = 50

        return {
            "v": 0, "level": level, "name": service_name, "hostname": hostname,
            "pid": os.getpid(), "time": datetime.now().isoformat(),
            "msg": f"User {user['id']} performed {action} on {resource}",
            "user_id": user["id"], "role": user["role"], "action": action,
            "resource": resource, "status": status
        }

    def generate_batch(self, count: int = 10000) -> dict:
        logger.info(f"Generating batch of {count} logs")
        logs = [self._generate_single_log() for _ in range(count)]
        filepath = self.sink.save_logs(logs)

        # Calculate summary using DuckDB on an Arrow table bridge
        # This is more robust than scanning a Python list directly
        logs_table = pa.Table.from_pylist(logs)
        summary_res = duckdb.query("""
            SELECT 
                count(*) as total,
                count(distinct name) as services,
                count(distinct hostname) as hosts,
                round(count_if(status = 'success') * 100.0 / count(*), 1) || '%' as success_rate,
                count_if(status = 'error') as errors,
                count_if(status = 'denied') as denied
            FROM logs_table
        """).fetchone()

        return {
            "status": "success",
            "filename": os.path.basename(filepath),
            "path": filepath,
            "count": len(logs),
            "summary": {
                "Total Records": int(summary_res[0]),
                "Services": int(summary_res[1]),
                "Hosts": int(summary_res[2]),
                "Success Rate": summary_res[3],
                "Errors Found": int(summary_res[4]),
                "Denied Access": int(summary_res[5])
            }
        }
