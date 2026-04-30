import json
import httpx
import asyncio
import os
import random
import socket
from datetime import datetime

MANAGEMENT_URL = "http://localhost:8000/new-data"
SOURCES_DIR = "../data/sources"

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

async def generate_logs():
    os.makedirs(SOURCES_DIR, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"rbac_logs_{timestamp}.log"
    filepath = os.path.join(SOURCES_DIR, filename)
    
    logs = []
    for _ in range(50):
        user = random.choice(USERS)
        action = random.choice(ACTIONS)
        resource = random.choice(RESOURCES)
        
        # Guest cannot access prod or delete
        status = "success"
        if user["role"] == "guest" and action in ["delete_resource", "access_resource"]:
            status = "denied"
        elif user["role"] == "developer" and action == "delete_resource" and "prod" in resource:
            status = "denied"
            
        logs.append(generate_bunyan_log(user, action, resource, status))
    
    with open(filepath, "w") as f:
        for log in logs:
            f.write(json.dumps(log) + "\n")
            
    print(f"Generated {filepath}")
    
    # Notify management service
    async with httpx.AsyncClient() as client:
        try:
            abs_path = os.path.abspath(filepath)
            response = await client.post(MANAGEMENT_URL, json={
                "source_path": abs_path,
                "message": f"Generated new RBAC logs: {filename}"
            })
            print(f"Management service notified: {response.status_code}")
        except Exception as e:
            print(f"Failed to notify management service: {e}")

if __name__ == "__main__":
    asyncio.run(generate_logs())
