from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "is_published",
        "views",
        "likes",
        "created_at",
    )

    list_filter = (
        "is_published",
        "created_at",
    )

    search_fields = (
        "title",
        "subtitle",
        "text",
    )

    ordering = ("-created_at",)
    readonly_fields = ("created_at",)