from django.contrib import admin
from django.utils.html import format_html

from .models import Category, Event, EventTag, MediaAsset, News, NewsTag, Tag


def image_preview(file_field):
    if not file_field:
        return "No image"
    return format_html(
        '<img src="{}" alt="" style="max-height: 200px; max-width: 300px; object-fit: contain;" />',
        file_field.url,
    )


class NewsTagInline(admin.TabularInline):
    model = NewsTag
    extra = 1
    autocomplete_fields = ("tag",)


@admin.register(MediaAsset)
class MediaAssetAdmin(admin.ModelAdmin):
    list_display = ("original_filename", "content_type", "uploaded_at")
    search_fields = ("original_filename", "alt_text")
    readonly_fields = ("original_filename", "content_type", "file_size", "uploaded_at", "preview")

    def get_fields(self, request, obj=None):
        if obj is None:
            return ("file_path", "alt_text")
        return (
            "file_path",
            "original_filename",
            "alt_text",
            "content_type",
            "file_size",
            "uploaded_at",
            "preview",
        )

    @admin.display(description="Preview")
    def preview(self, obj):
        return image_preview(obj.file_path)

    def save_model(self, request, obj, form, change):
        upload = obj.file_path
        if upload and not obj.original_filename:
            obj.original_filename = upload.name.rsplit("/", 1)[-1]
        content_type = getattr(upload, "content_type", "")
        if content_type:
            obj.content_type = content_type
        size = getattr(upload, "size", None)
        if size is not None:
            obj.file_size = size
        super().save_model(request, obj, form, change)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "content_type", "slug")
    list_filter = ("content_type",)
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "category", "published_at", "updated_at")
    list_filter = ("status", "category")
    list_editable = ("status",)
    search_fields = ("title", "summary", "content")
    prepopulated_fields = {"slug": ("title",)}
    autocomplete_fields = ("category", "cover_image")
    readonly_fields = ("created_at", "updated_at", "cover_preview")
    inlines = (NewsTagInline,)
    actions = ("unpublish_selected",)
    fieldsets = (
        (None, {"fields": ("title", "slug", "category", "summary", "content")}),
        ("Cover image", {"fields": ("cover_image", "cover_preview")}),
        ("Publishing", {"fields": ("status", "published_at")}),
        ("Timestamps", {"fields": ("created_at", "updated_at")}),
    )

    @admin.display(description="Cover preview")
    def cover_preview(self, obj):
        if not obj.cover_image_id:
            return "No image"
        return image_preview(obj.cover_image.file_path)

    @admin.action(description="Unpublish selected news")
    def unpublish_selected(self, request, queryset):
        queryset.update(status=News.Status.DRAFT)


class EventTagInline(admin.TabularInline):
    model = EventTag
    extra = 1
    autocomplete_fields = ("tag",)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "category", "start_at", "published_at")
    list_filter = ("status", "category")
    list_editable = ("status",)
    search_fields = ("title", "summary", "description", "location")
    prepopulated_fields = {"slug": ("title",)}
    autocomplete_fields = ("category", "cover_image")
    readonly_fields = ("created_at", "updated_at", "cover_preview")
    inlines = (EventTagInline,)
    actions = ("unpublish_selected",)
    fieldsets = (
        (None, {"fields": ("title", "slug", "category", "summary", "description")}),
        ("When and where", {"fields": ("location", "start_at", "end_at")}),
        ("Cover image", {"fields": ("cover_image", "cover_preview")}),
        (
            "Registration",
            {"fields": ("registration_mode", "external_registration_url")},
        ),
        ("Publishing", {"fields": ("status", "published_at")}),
        ("Timestamps", {"fields": ("created_at", "updated_at")}),
    )

    @admin.display(description="Cover preview")
    def cover_preview(self, obj):
        if not obj.cover_image_id:
            return "No image"
        return image_preview(obj.cover_image.file_path)

    @admin.action(description="Unpublish selected events")
    def unpublish_selected(self, request, queryset):
        queryset.update(status=Event.Status.DRAFT)
