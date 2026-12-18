from django.db import models


class MediaAsset(models.Model):
    """A file stored under media/. News uses one of these as its cover image."""

    file_path = models.FileField(upload_to="assets", max_length=500, unique=True)
    original_filename = models.CharField(max_length=255)
    content_type = models.CharField(max_length=100, blank=True)
    file_size = models.BigIntegerField(blank=True, null=True)
    alt_text = models.CharField(max_length=255, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "media_assets"

    def __str__(self):
        return self.original_filename


class SharedFields(models.Model):
    """Shared fields for News, Events, and Projects."""
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"

    cover_image = models.ForeignKey(
        MediaAsset,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="%(class)s_covers",
    )
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    summary = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
    )
    published_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(models.Model):
    """A label for news or events. The same name can exist once per content type."""

    class ContentType(models.TextChoices):
        NEWS = "news", "News"
        EVENT = "event", "Event"

    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100)
    content_type = models.CharField(max_length=20, choices=ContentType.choices)

    class Meta:
        db_table = "categories"
        verbose_name = "category"
        verbose_name_plural = "categories"
        constraints = [
            models.UniqueConstraint(
                fields=["content_type", "slug"],
                name="categories_content_type_slug_uniq",
            )
        ]

    def __str__(self):
        return self.name


class Tag(models.Model):
    """A shared tag. News rows attach tags through news_tags."""

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        db_table = "tags"

    def __str__(self):
        return self.name


class News(SharedFields):
    """A news article staff can draft or publish."""

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="news_articles",
    )
    content = models.TextField()

    class Meta:
        db_table = "news"
        verbose_name = "news"
        verbose_name_plural = "news"
        indexes = [
            models.Index(fields=["status", "published_at"], name="news_status_published_idx"),
        ]

    def __str__(self):
        return self.title


class NewsTag(models.Model):
    """The link between one news article and one tag."""

    pk = models.CompositePrimaryKey("news_id", "tag_id")
    news = models.ForeignKey(News, on_delete=models.CASCADE, related_name="news_tags")
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name="news_tags")

    class Meta:
        db_table = "news_tags"

    def __str__(self):
        return f"{self.news_id} / {self.tag_id}"


class Event(SharedFields):
    """An event staff can draft or publish."""

    class RegistrationMode(models.TextChoices):
        NONE = "none", "None"
        INTERNAL = "internal", "Internal"
        EXTERNAL = "external", "External"

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="events",
    )
    description = models.TextField(blank=True)
    location = models.CharField(max_length=500, blank=True)
    start_at = models.DateTimeField()
    end_at = models.DateTimeField(blank=True, null=True)
    registration_mode = models.CharField(
        max_length=20,
        choices=RegistrationMode.choices,
        default=RegistrationMode.NONE,
    )
    external_registration_url = models.URLField(max_length=2048, blank=True)

    class Meta:
        db_table = "events"
        indexes = [
            models.Index(fields=["status", "start_at"], name="events_status_start_idx"),
        ]

    def __str__(self):
        return self.title


class EventTag(models.Model):
    """The link between one event and one tag."""

    pk = models.CompositePrimaryKey("event_id", "tag_id")
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="event_tags")
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name="event_tags")

    class Meta:
        db_table = "event_tags"

    def __str__(self):
        return f"{self.event_id} / {self.tag_id}"
