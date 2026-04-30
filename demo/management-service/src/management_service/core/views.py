from django.shortcuts import render, redirect
from django.contrib import messages
import httpx
import asyncio
import os
import subprocess

# Service URLs
SERVICES = {
    "generator": os.getenv("GENERATOR_URL", "http://localhost:8005/generate"),
    "bronze": os.getenv("BRONZE_URL", "http://localhost:8001/trigger"),
    "silver": os.getenv("SILVER_URL", "http://localhost:8002/trigger"),
    "gold": os.getenv("GOLD_URL", "http://localhost:8003/trigger"),
    "api": os.getenv("API_URL", "http://localhost:8004/status"),
}

def index(request):
    return render(request, "core/index.html")

from django.http import JsonResponse, HttpResponseRedirect

async def trigger_generator(request):
    url = SERVICES.get("generator")
    success = False
    message = ""
    try:
        # Increase timeout as file is now 10x larger
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(url)
            if response.status_code < 400:
                success = True
                data = response.json()
                message = f"Source Generator executed successfully! Generated {data.get('count')} logs."
            else:
                message = f"Source Generator failed: {response.status_code}"
    except Exception as e:
        message = f"Error reaching Source Generator: {e}"
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({"status": "success" if success else "error", "message": message})
    
    if success:
        messages.success(request, message)
    else:
        messages.error(request, message)
    return redirect("index")

async def trigger_service(request, service_name):
    url = SERVICES.get(service_name)
    success = False
    message = ""
    if not url:
        message = f"Unknown service: {service_name}"
    else:
        try:
            async with httpx.AsyncClient() as client:
                if service_name == "api":
                    response = await client.get(url)
                else:
                    response = await client.post(url, json={"source_path": "manual", "bronze_path": "manual", "silver_path": "manual"})
                
                if response.status_code < 400:
                    success = True
                    message = f"Triggered {service_name} successfully!"
                else:
                    message = f"Failed to trigger {service_name}: {response.status_code}"
        except Exception as e:
            message = f"Error reaching {service_name}: {e}"
            
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({"status": "success" if success else "error", "message": message})

    if success:
        messages.success(request, message)
    else:
        messages.error(request, message)
    return redirect("index")
