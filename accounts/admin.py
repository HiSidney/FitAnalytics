from django.contrib import admin
from .models import Profile

# Register your models here.
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "sex",
        "height",
        "activity_level",
        "created_at",
    )

    search_fields = (
        "user__username",
        "user__email",
    )

    list_filter = (
        "sex",
        "activity_level",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = (
        "user",
    )