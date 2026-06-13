from django.contrib import admin
from .models import User, Post


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = (
        "username",
        "first_name",
        "last_name",
        "email",
    )


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "text",
        "created_at",
        "updated_at",
    )