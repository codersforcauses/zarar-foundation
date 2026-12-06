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


class News(models.Model):
    """A news article staff can draft or publish."""

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="news_articles",
    )
    cover_image = models.ForeignKey(
        MediaAsset,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="news_covers",
    )
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    summary = models.TextField(blank=True)
    content = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
    )
    published_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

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

class Application(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)