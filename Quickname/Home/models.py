from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

# --------- Custom User Model ---------
class User(AbstractUser):
    phone = models.CharField(max_length=15, blank=True, null=True)
    
    # Required for custom User
    REQUIRED_FIELDS = ['email']  # email required when creating superuser

    def __str__(self):
        return self.username

# --------- Review Model ---------
class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, default='approved')

    def __str__(self):
        return f"{self.user.username} - {self.rating} stars"
