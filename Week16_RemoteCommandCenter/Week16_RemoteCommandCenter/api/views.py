from datetime import datetime

from django.http import JsonResponse


def status(request):
    data = {
        "status": "ok",
        "studio": "SnapStudio",
        "server_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "appointments_today": 7,
        "pending_requests": 3,
        "photographers_on_duty": 4,
    }
    return JsonResponse(data)
