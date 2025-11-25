from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from .models import Review
from django.utils import timezone

User = get_user_model()

# --------- Reviews API ---------
@api_view(['POST'])
def reviews_api(request):
    data = request.data
    try:
        # Find user by email (or create if you want)
        user, created = User.objects.get_or_create(
            email=data.get('email'),
            defaults={'username': data.get('name', 'Anonymous')}
        )

        review = Review.objects.create(
            user=user,
            rating=data.get('rating'),
            comment=data.get('comment'),
            created_at=timezone.now(),
            status='approved'
        )

        return Response({
            "id": review.id,
            "name": user.username,
            "email": user.email,
            "rating": review.rating,
            "comment": review.comment,
            "date": review.created_at.date(),
            "status": review.status
        }, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
