# recommendation/urls.py

from django.urls import path
from .views import get_recommendation

urlpatterns = [
    path('get/', get_recommendation, name='get_recommendation'),
]
