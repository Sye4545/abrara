from django.urls import path
from .views import submit_review, list_reviews

urlpatterns = [
    path('submit-review/', submit_review),
    path('list-reviews/', list_reviews),
]
