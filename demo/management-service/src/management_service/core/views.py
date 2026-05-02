import os
import httpx
from django.contrib import messages
from django.shortcuts import render, redirect
from django.http import JsonResponse

# Service URLs
SERVICES = {
    "generator": os.getenv("GENERATOR_URL", "http://localhost:8005/generate"),
    "bronze": os.getenv("BRONZE_URL", "http://localhost:8001/trigger"),
    "silver": os.getenv("SILVER_URL", "http://localhost:8002/trigger"),
    "gold": os.getenv("GOLD_URL", "http://localhost:8003/trigger"),
    "handoff": os.getenv("HANDOFF_URL", "http://localhost:8006/trigger"),
    "api": os.getenv("API_URL", "http://localhost:8004/audit/summary"),
}

def index(request):
    return render(request, "core/index.html")

async def trigger_generator(request):
    url = SERVICES.get("generator")
    success = False
    message = ""
    result_data = {}
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(url)
            if response.status_code < 400:
                success = True
                result_data = response.json()
                message = f"Source Generator executed successfully! Generated {result_data.get('count')} logs."
                result_data["summary"] = {"Records Found": result_data.get("count")}
            else:
                message = f"Source Generator failed: {response.status_code}"
    except Exception as e:
        message = f"Error reaching Source Generator: {e}"

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({"status": "success" if success else "error", "message": message, **result_data})

    if success:
        messages.success(request, message)
    else:
        messages.error(request, message)
    return redirect("index")

async def trigger_service(request, service_name):
    url = SERVICES.get(service_name)
    success = False
    message = ""
    result_data = {}
    if not url:
        message = f"Unknown service: {service_name}"
    else:
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                if service_name == "api":
                    response = await client.get(url)
                elif service_name == "handoff":
                    response = await client.post(url, json={"gold_path": "manual"})
                else:
                    response = await client.post(url, json={"source_path": "manual", "bronze_path": "manual", "silver_path": "manual"})

                if response.status_code < 400:
                    success = True
                    try:
                        result_data = response.json()
                        if service_name == "api":
                            # The API returns a list of metrics, wrap it for the summary cards
                            message = "Successfully retrieved audit summary from Production SQL Database."
                            result_data = {
                                "summary": {
                                    "Source": "SQL Database",
                                    "Table": "rbac_metrics",
                                    "Total Roles": len(result_data)
                                },
                                "sample": result_data[:10]
                            }
                        else:
                            message = result_data.get("message") or f"Triggered {service_name} successfully!"
                    except:
                        message = f"Triggered {service_name} successfully!"
                else:
                    message = f"Failed to trigger {service_name}: {response.status_code}"
        except Exception as e:
            message = f"Error reaching {service_name}: {e}"

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({"status": "success" if success else "error", "message": message, **result_data})

    if success:
        messages.success(request, message)
    else:
        messages.error(request, message)
    return redirect("index")
