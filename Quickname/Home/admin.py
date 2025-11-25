from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Review

# -------------------------------
# Custom User Admin
# -------------------------------
class UserAdmin(BaseUserAdmin):
    model = User
    list_display = ('username', 'email', 'phone', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    search_fields = ('username', 'email', 'phone')
    ordering = ('username',)
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password', 'phone')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'phone', 'password1', 'password2', 'is_staff', 'is_active')}
        ),
    )

# -------------------------------
# Review Admin
# -------------------------------
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'rating', 'comment', 'created_at', 'status')
    list_filter = ('status', 'rating', 'created_at')
    search_fields = ('user__username', 'user__email', 'comment')
    ordering = ('-created_at',)

# -------------------------------
# Register models
# -------------------------------
admin.site.register(User, UserAdmin)
admin.site.register(Review, ReviewAdmin)
