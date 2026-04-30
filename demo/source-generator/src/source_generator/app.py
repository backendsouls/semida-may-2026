import json
import os
import random
import socket
import logging
from datetime import datetime
from fastapi import FastAPI
import uvicorn

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Source Generator Service")

SOURCES_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))), ".data", "sources")

USERS = [
    {"id": "u101", "role": "admin"},
    {"id": "u102", "role": "developer"},
    {"id": "u103", "role": "developer"},
    {"id": "u104", "role": "manager"},
    {"id": "u105", "role": "guest"},
]

RESOURCES = ["database_prod", "code_repo", "hr_portal", "cloud_console", "api_gateway"]
ACTIONS = ["login", "access_resource", "logout", "update_permission", "delete_resource"]

def generate_bunyan_log(user, action, resource, status):
    return {
        "v": 0,
        "level": 30 if status == "success" else 40,
        "name": "rbac-service",
        "hostname": socket.gethostname(),
        "pid": os.getpid(),
        "time": datetime.now().isoformat(),
        "msg": f"User {user['id']} performed {action} on {resource}",
        "user_id": user["id"],
        "role": user["role"],
        "action": action,
        "resource": resource,
        "status": status
    }

@app.post("/generate")
async def generate_logs():
    logger.info("Generating new batch of logs...")
    os.makedirs(SOURCES_DIR, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"rbac_logs_{timestamp}.log"
    filepath = os.path.join(SOURCES_DIR, filename)
    
    logs = []
    for _ in range(500):
        user = random.choice(USERS)
        action = random.choice(ACTIONS)
        resource = random.choice(RESOURCES)
        
        status = "success"
        if user["role"] == "guest" and action in ["delete_resource", "access_resource"]:
            status = "denied"
        elif user["role"] == "developer" and action == "delete_resource" and "prod" in resource:
            status = "denied"
            
        logs.append(generate_bunyan_log(user, action, resource, status))
    
    with open(filepath, "w") as f:
        for log in logs:
            f.write(json.dumps(log) + "\n")
            
    logger.info(f"Generated {filepath}")
    return {
        "status": "success",
        "filename": filename,
        "path": os.path.abspath(filepath),
        "count": len(logs)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8005)
