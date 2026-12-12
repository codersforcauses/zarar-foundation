from rest_framework import serializers
from .models import Application, News


class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ["name", "email", "message"]


class NewsSerializer(serializers.ModelSerializer):
    """JSON for one news article. Category and cover image are returned as ids."""

    class Meta:
        model = News
        fields = [
            "id",
            "title",
            "slug",
            "summary",
            "content",
            "status",
            "published_at",
            "category",
            "cover_image",
        ]
