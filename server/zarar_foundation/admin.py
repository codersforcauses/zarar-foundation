from functools import partial

from django.contrib import admin
from django.contrib.admin.checks import InlineModelAdminChecks
from django.core.exceptions import ValidationError
from django.forms import ModelForm
from django.forms.models import BaseModelFormSet, modelformset_factory
from django.utils.html import format_html

from .models import (
    Category,
    Event,
    EventTag,
    Initiative,
    MediaAsset,
    News,
    NewsTag,
    ProjectUpdate,
    Tag,
)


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


class InitiativeAdminForm(ModelForm):
    class Meta:
        model = Initiative
        fields = (
            "title",
            "slug",
            "type",
            "summary",
            "description",
            "location",
            "start_date",
            "end_date",
            "beneficiaries",
            "progress_percentage",
            "progress_description",
            "project_status",
            "display_order",
            "cover_image",
            "status",
            "published_at",
        )

    def clean(self):
        cleaned = super().clean()
        new_type = cleaned.get("type")
        if (
            self.instance.pk
            and new_type == Initiative.Type.PROGRAM
            and self.instance.updates.exists()
        ):
            raise ValidationError(
                "An update can only belong to a project. Remove the updates before changing this to a program."
            )
        return cleaned


class ProjectUpdateInlineChecks(InlineModelAdminChecks):
    def _check_relation(self, obj, parent_model):
        field = obj.model._meta.get_field("initiative")
        if field.remote_field.model is parent_model:
            return []
        return super()._check_relation(obj, parent_model)


class ProjectUpdateInlineFormSet(BaseModelFormSet):
    """Attach each update to the initiative's id and type."""

    def __init__(
        self,
        data=None,
        files=None,
        instance=None,
        save_as_new=False,
        prefix=None,
        queryset=None,
        **kwargs,
    ):
        self.instance = instance
        self.save_as_new = save_as_new
        if queryset is None:
            queryset = self.model._default_manager
        if instance is not None and instance.pk and not save_as_new:
            queryset = queryset.filter(project_id=instance.pk, project_type=instance.type)
        else:
            queryset = queryset.none()
        super().__init__(data=data, files=files, prefix=prefix, queryset=queryset, **kwargs)

    @classmethod
    def get_default_prefix(cls):
        return "projectupdate"

    def clean(self):
        super().clean()
        if any(self.errors):
            return
        has_update = any(
            form.has_changed() and not self._should_delete_form(form) for form in self.forms
        )
        if has_update and getattr(self.instance, "type", None) == Initiative.Type.PROGRAM:
            raise ValidationError("An update can only belong to a project.")

    def save_new(self, form, commit=True):
        self._attach_project(form.instance)
        return super().save_new(form, commit)

    def save_existing(self, form, instance, commit=True):
        self._attach_project(instance)
        return super().save_existing(form, instance, commit)

    def _attach_project(self, update):
        update.project_id = self.instance.pk
        update.project_type = self.instance.type


class ProjectUpdateInline(admin.TabularInline):
    model = ProjectUpdate
    formset = ProjectUpdateInlineFormSet
    checks_class = ProjectUpdateInlineChecks
    extra = 1
    fields = ("title", "update_date", "content", "status", "published_at")

    def get_formset(self, request, obj=None, **kwargs):
        kwargs.pop("fields", None)
        return modelformset_factory(
            self.model,
            formset=self.formset,
            fields=self.fields,
            extra=self.get_extra(request, obj),
            can_delete=self.can_delete and self.has_delete_permission(request, obj),
            formfield_callback=partial(self.formfield_for_dbfield, request=request),
        )


@admin.register(Initiative)
class InitiativeAdmin(admin.ModelAdmin):
    form = InitiativeAdminForm
    list_display = ("title", "type", "project_status", "status", "location", "published_at")
    list_filter = ("type", "project_status", "status")
    list_editable = ("status",)
    search_fields = ("title", "summary", "description", "location")
    prepopulated_fields = {"slug": ("title",)}
    autocomplete_fields = ("cover_image",)
    readonly_fields = ("created_at", "updated_at", "cover_preview")
    inlines = (ProjectUpdateInline,)
    actions = ("unpublish_selected",)
    fieldsets = (
        (None, {"fields": ("title", "slug", "type", "summary", "description")}),
        ("When and where", {"fields": ("location", "start_date", "end_date")}),
        (
            "Progress",
            {
                "fields": (
                    "beneficiaries",
                    "progress_percentage",
                    "progress_description",
                    "project_status",
                    "display_order",
                )
            },
        ),
        ("Cover image", {"fields": ("cover_image", "cover_preview")}),
        ("Publishing", {"fields": ("status", "published_at")}),
        ("Timestamps", {"fields": ("created_at", "updated_at")}),
    )

    @admin.display(description="Cover preview")
    def cover_preview(self, obj):
        if not obj.cover_image_id:
            return "No image"
        return image_preview(obj.cover_image.file_path)

    @admin.action(description="Unpublish selected initiatives")
    def unpublish_selected(self, request, queryset):
        queryset.update(status=Initiative.Status.DRAFT)
