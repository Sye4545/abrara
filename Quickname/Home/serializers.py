from rest_framework import serializers
from .models import User, Review

# -------------------------------
# User Serializer
# -------------------------------
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'phone', 'is_active']

# -------------------------------
# Review Serializer
# -------------------------------
class ReviewSerializer(serializers.ModelSerializer):
    # Optional: include user info in the review
    user = UserSerializer(read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'user', 'rating', 'comment', 'created_at', 'status']

# -------------------------------
# Create Review Serializer for POST
# -------------------------------
class CreateReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['rating', 'comment', 'user']

    # Ensure user is optional for anonymous reviews
    def create(self, validated_data):
        return Review.objects.create(**validated_data)
