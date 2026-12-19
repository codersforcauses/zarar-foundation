from rest_framework import serializers

from .models import (
    Category,
    Event,
    Initiative,
    MediaAsset,
    News,
    ProjectUpdate,
    SharedFields,
)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]


class CoverImageSerializer(serializers.ModelSerializer):
    """The cover image as a full URL plus its alt text."""

    url = serializers.SerializerMethodField()

    class Meta:
        model = MediaAsset
        fields = ["url", "alt_text"]

    def get_url(self, asset):
        if not asset.file_path:
            return None
        url = asset.file_path.url
        request = self.context.get("request")
        # The frontend runs on another host, so it needs the full address.
        return request.build_absolute_uri(url) if request else url


class NewsListSerializer(serializers.ModelSerializer):
    """What a news card needs. Leaves out the full article to keep lists small."""

    category = CategorySerializer(read_only=True)
    cover_image = CoverImageSerializer(read_only=True)
    tags = serializers.SerializerMethodField()

    class Meta:
        model = News
        fields = [
            "id",
            "title",
            "slug",
            "summary",
            "published_at",
            "category",
            "cover_image",
            "tags",
        ]

    def get_tags(self, article):
        # news_tags (and each tag) are prefetched in the view, so this runs no extra query.
        return [
            {"id": link.tag.id, "name": link.tag.name, "slug": link.tag.slug}
            for link in article.news_tags.all()
        ]


class NewsDetailSerializer(NewsListSerializer):
    """Everything the article page shows, including the full text."""

    class Meta(NewsListSerializer.Meta):
        fields = NewsListSerializer.Meta.fields + ["content", "updated_at"]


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
