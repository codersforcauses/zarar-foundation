from rest_framework import serializers

from .models import Event, Initiative, News, ProjectUpdate, SharedFields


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


class ProjectLastUpdateSerializer(serializers.ModelSerializer):
    """The newest published update shown on a project card."""

    class Meta:
        model = ProjectUpdate
        fields = ["update_date", "content"]


class ProjectSerializer(serializers.ModelSerializer):
    """JSON for one published project, including its newest published update."""

    description = serializers.CharField(source="summary", read_only=True)
    img_url = serializers.SerializerMethodField()
    last_update = serializers.SerializerMethodField()

    class Meta:
        model = Initiative
        fields = [
            "id",
            "project_status",
            "img_url",
            "title",
            "location",
            "description",
            "last_update",
        ]

    def get_img_url(self, initiative):
        if not initiative.cover_image_id:
            return None
        url = initiative.cover_image.file_path.url
        request = self.context.get("request")
        if request is None:
            return url
        return request.build_absolute_uri(url)

    def get_last_update(self, initiative):
        update = (
            initiative.updates.filter(status=SharedFields.Status.PUBLISHED)
            .order_by("-update_date", "-id")
            .first()
        )
        if update is None:
            return None
        return ProjectLastUpdateSerializer(update).data


class ProgramSerializer(serializers.ModelSerializer):
    """JSON for one published program. Programs have no project status and no updates."""

    description = serializers.CharField(source="summary", read_only=True)
    img_url = serializers.SerializerMethodField()

    class Meta:
        model = Initiative
        fields = ["id", "img_url", "title", "location", "description"]

    def get_img_url(self, initiative):
        if not initiative.cover_image_id:
            return None
        url = initiative.cover_image.file_path.url
        request = self.context.get("request")
        if request is None:
            return url
        return request.build_absolute_uri(url)
