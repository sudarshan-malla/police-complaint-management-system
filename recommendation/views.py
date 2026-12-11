# recommendation/views.py

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .rules import recommend_from_text

@csrf_exempt
def get_recommendation(request):
    if request.method == "POST":
        user_text = request.POST.get("text", "")
        data = recommend_from_text(user_text)
        return JsonResponse(data)

    return JsonResponse({"error": "Invalid request"})
