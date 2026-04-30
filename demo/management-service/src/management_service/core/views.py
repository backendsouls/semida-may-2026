from django.shortcuts import render, redirect
from django.contrib import messages
import httpx
import asyncio
import os
import subprocess

# Service URLs
SERVICES = {
    "bronze": "http://localhost:8001/trigger",
    "silver": "http://localhost:8002/trigger",
    "gold": "http://localhost:8003/trigger",
    "api": "http://localhost:8004/status",
}

def index(request):
    return render(request, "core/index.html")

async def trigger_generator(request):
    try:
        # Run the source generator script
        script_path = os.path.abspath("../source-generator/src/source_generator/main.py")
        subprocess.Popen(["python", script_path], cwd=os.path.dirname(script_path))
        messages.success(request, "Source Generator started in background.")
    except Exception as e:
        messages.error(request, f"Error starting generator: {e}")
    return redirect("index")

async def trigger_service(request, service_name):
    url = SERVICES.get(service_name)
    if not url:
        messages.error(request, f"Unknown service: {service_name}")
        return redirect("index")
    
    # For manual triggers, we might need dummy paths if they expect them
    # For simplicity, we'll try to trigger with a placeholder or just status
    try:
        async with httpx.AsyncClient() as client:
            if service_name == "api":
                response = await client.get(url)
            else:
                # Placeholder path for manual trigger
                response = await client.post(url, json={"source_path": "manual", "bronze_path": "manual", "silver_path": "manual"})
            
            if response.status_code < 400:
                messages.success(request, f"Triggered {service_name} successfully!")
            else:
                messages.error(request, f"Failed to trigger {service_name}: {response.status_code}")
    except Exception as e:
        messages.error(request, f"Error reaching {service_name}: {e}")
        
    return redirect("index")
