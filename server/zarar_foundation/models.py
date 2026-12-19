from datetime import date

from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import F, Q
from django.utils import timezone


class MediaAsset(models.Model):
    """A file stored under media/. News uses one of these as its cover image."""

    file_path = models.FileField(
        upload_to="assets", max_length=500, unique=True)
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

    def clean(self):
        super().clean()
        reject_future_published_at(self.status, self.published_at)


def reject_future_published_at(status, published_at):
    if (
        status == SharedFields.Status.PUBLISHED
        and published_at is not None
        and published_at > timezone.now()
    ):
        raise ValidationError({"published_at": "Published at cannot be in the future."})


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


class NewsQuerySet(models.QuerySet):
    def published(self):
        """Articles the public may see: status Published and a publish date that has arrived."""
        return self.filter(
            status=SharedFields.Status.PUBLISHED,
            published_at__isnull=False,
            published_at__lte=timezone.now(),
        )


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

    # News.objects.published() returns only what the public may see.
    objects = NewsQuerySet.as_manager()

    class Meta:
        db_table = "news"
        verbose_name = "news"
        verbose_name_plural = "news"
        indexes = [
            models.Index(fields=["status", "published_at"],
                         name="news_status_published_idx"),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        # Publishing without a date uses "now", so the article does not stay
        # hidden from the public API by accident.
        if self.status == self.Status.PUBLISHED and self.published_at is None:
            self.published_at = timezone.now()
            update_fields = kwargs.get("update_fields")
            if update_fields is not None:
                kwargs["update_fields"] = {*update_fields, "published_at"}
        super().save(*args, **kwargs)


class NewsTag(models.Model):
    """The link between one news article and one tag."""

    pk = models.CompositePrimaryKey("news_id", "tag_id")
    news = models.ForeignKey(
        News, on_delete=models.CASCADE, related_name="news_tags")
    tag = models.ForeignKey(
        Tag, on_delete=models.CASCADE, related_name="news_tags")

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


class Initiative(SharedFields):
    """A program or a project. Projects are rows with type 'project'."""

    class Type(models.TextChoices):
        PROGRAM = "program", "Program"
        PROJECT = "project", "Project"

    class ProjectStatus(models.TextChoices):
        ACTIVE = "active", "Active"
        COMPLETED = "completed", "Completed"

    type = models.CharField(max_length=20, choices=Type.choices)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=500, blank=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    beneficiaries = models.TextField(blank=True)
    progress_percentage = models.PositiveSmallIntegerField(default=0)
    progress_description = models.TextField(blank=True)
    project_status = models.CharField(
        max_length=20,
        choices=ProjectStatus.choices,
        blank=True,
        default="",
    )
    display_order = models.IntegerField(default=0)

    class Meta:
        db_table = "initiatives"
        constraints = [
            models.UniqueConstraint(
                fields=["id", "type"],
                name="initiatives_id_type_uniq",
                violation_error_message="This initiative id and type pair must be unique.",
            ),
            models.CheckConstraint(
                condition=Q(end_date__isnull=True)
                | Q(start_date__isnull=True)
                | Q(end_date__gte=F("start_date")),
                name="initiatives_end_after_start",
                violation_error_message="End date must be on or after the start date.",
            ),
            models.CheckConstraint(
                condition=Q(progress_percentage__gte=0, progress_percentage__lte=100),
                name="initiatives_progress_range",
                violation_error_message="Progress must be a whole number from 0 to 100.",
            ),
            models.CheckConstraint(
                condition=Q(type="program", project_status="")
                | Q(type="project", project_status__in=["active", "completed"]),
                name="initiatives_status_by_type",
                violation_error_message=(
                    "A program must have no project status. "
                    "A project must be active or completed."
                ),
            ),
        ]
        indexes = [
            models.Index(
                fields=["type", "status", "project_status"],
                name="initiatives_type_status_idx",
            ),
        ]

    def __str__(self):
        return self.title


class ProjectUpdate(models.Model):
    """A dated update for one project. A project can have many of these."""

    project_id = models.BigIntegerField()
    project_type = models.CharField(max_length=20, default=Initiative.Type.PROJECT)
    initiative = models.ForeignObject(
        Initiative,
        on_delete=models.CASCADE,
        from_fields=["project_id", "project_type"],
        to_fields=["id", "type"],
        related_name="updates",
    )
    title = models.CharField(max_length=255, blank=True)
    content = models.TextField()
    update_date = models.DateField(default=date.today)
    status = models.CharField(
        max_length=20,
        choices=SharedFields.Status.choices,
        default=SharedFields.Status.DRAFT,
    )
    published_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "project_updates"
        constraints = [
            models.CheckConstraint(
                condition=Q(project_type="project"),
                name="project_updates_type_project",
                violation_error_message="An update can only belong to a project.",
            ),
        ]
        indexes = [
            models.Index(fields=["project_id", "update_date"], name="project_updates_date_idx"),
            models.Index(
                fields=["project_id", "status", "published_at"],
                name="project_updates_status_idx",
            ),
        ]

    def clean(self):
        super().clean()
        reject_future_published_at(self.status, self.published_at)

    def __str__(self):
        return self.title or str(self.update_date)
