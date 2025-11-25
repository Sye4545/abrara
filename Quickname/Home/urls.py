from django.urls import path
from .views import reviews_api

urlpatterns = [
    path('reviews/', reviews_api, name='reviews_api'),
]
