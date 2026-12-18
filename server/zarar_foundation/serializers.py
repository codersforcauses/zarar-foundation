from rest_framework import serializers

from .models import Event, News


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


class EventSerializer(serializers.ModelSerializer):
    """JSON for one event. Category and cover image are returned as ids."""

    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "slug",
            "summary",
            "description",
            "location",
            "start_at",
            "end_at",
            "registration_mode",
            "external_registration_url",
            "status",
            "published_at",
            "category",
            "cover_image",
        ]
