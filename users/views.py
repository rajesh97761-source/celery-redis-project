from django.http import JsonResponse
from .tasks import send_welcome_email
from django.core.cache import cache


def create_user(request):

    username = "Rajesh"

    cached_user = cache.get(username)

    if cached_user:

        return JsonResponse({
            "message": "Data from Redis Cache",
            "user": cached_user
        })

    user_data = {
        "name": username,
        "email": "rajesh@gmail.com"
    }

    cache.set(username, user_data, timeout=60)

    send_welcome_email.delay(username)

    return JsonResponse({
        "message": "User created and email sending in background",
        "user": user_data
    })