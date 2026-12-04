from django.conf import settings
from django.shortcuts import render


def index(request):
    return render(request, "core/index.html", {
        "api_url": "https://detector-somnolencia-conductores-1.onrender.com"
    })