import tempfile
from datetime import date, timedelta

from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import RequestFactory, TestCase, override_settings
from django.urls import reverse

from .models import (
    Category,
    Event,
    Initiative,
    MediaAsset,
    News,
    NewsTag,
    ProjectUpdate,
    SharedFields,
    Tag,
)
from .serializers import ProgramSerializer, ProjectSerializer

User = get_user_model()


def news_article(title, slug, status=News.Status.DRAFT):
    return News.objects.create(title=title, slug=slug, content=title, status=status)


def event_item(title, slug, status=Event.Status.DRAFT, start_at=None):
    return Event.objects.create(
        title=title,
        slug=slug,
        description=title,
        status=status,
        start_at=start_at or timezone.now(),
    )


def initiative_item(title, slug, status=Initiative.Status.DRAFT, **kwargs):
    values = {
        "title": title,
        "slug": slug,
        "status": status,
        "type": Initiative.Type.PROJECT,
        "project_status": Initiative.ProjectStatus.ACTIVE,
    }
    values.update(kwargs)
    if values["type"] == Initiative.Type.PROGRAM:
        values["project_status"] = ""
    return Initiative.objects.create(**values)


def uploaded_asset(name="cat.jpg"):
    upload = SimpleUploadedFile(name, b"fake-image", content_type="image/jpeg")
    return MediaAsset.objects.create(file_path=upload, original_filename=name)


class MediaAndHostMixin:
    def setUp(self):
        self.media_dir = tempfile.TemporaryDirectory()
        self.settings_override = override_settings(
            MEDIA_ROOT=self.media_dir.name,
            ALLOWED_HOSTS=["testserver"],
        )
        self.settings_override.enable()
        super().setUp()

    def tearDown(self):
        super().tearDown()
        self.settings_override.disable()
        self.media_dir.cleanup()


# Admin tests. Staff search the list, unpublish an article, and see the saved image.
class NewsAdminTests(MediaAndHostMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.staff = User.objects.create_superuser(
            username="staff",
            email="staff@example.com",
            password="Password123!",
        )
        self.client.force_login(self.staff)
        self.list_url = reverse("admin:zarar_foundation_news_changelist")

    def test_search_finds_the_matching_article(self):
        news_article("Alpha Update", "alpha-update")
        news_article("Beta Story", "beta-story")

        response = self.client.get(self.list_url, {"q": "Alpha"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alpha Update")
        self.assertNotContains(response, "Beta Story")

    def test_unpublish_action_sets_status_back_to_draft(self):
        article = news_article("Published News", "published-news", status=News.Status.PUBLISHED)

        response = self.client.post(
            self.list_url,
            {"action": "unpublish_selected", "_selected_action": [str(article.pk)]},
        )

        self.assertEqual(response.status_code, 302)
        article.refresh_from_db()
        self.assertEqual(article.status, News.Status.DRAFT)

    def test_uploaded_image_is_stored_under_media_and_shown_in_admin(self):
        asset = uploaded_asset()
        self.assertTrue(asset.file_path.name.startswith("assets/"))

        url = reverse("admin:zarar_foundation_mediaasset_change", args=[asset.pk])
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, asset.file_path.url)


# API tests. The public API only ever returns published articles, looked up by slug.
class NewsAPITests(MediaAndHostMixin, TestCase):
    def test_list_returns_only_published_articles_newest_first(self):
        news_article("Draft News", "draft-news")
        older = news_article("Older News", "older-news", status=News.Status.PUBLISHED)
        newer = news_article("Newer News", "newer-news", status=News.Status.PUBLISHED)
        older.published_at = timezone.now() - timedelta(days=2)
        newer.published_at = timezone.now() - timedelta(days=1)
        older.save(update_fields=["published_at"])
        newer.save(update_fields=["published_at"])

        response = self.client.get(reverse("news-list"))

        self.assertEqual(response.status_code, 200)
        titles = [item["title"] for item in response.json()]
        self.assertEqual(titles, ["Newer News", "Older News"])

    def test_list_hides_articles_with_a_future_publish_date(self):
        article = news_article("Future News", "future-news", status=News.Status.PUBLISHED)
        News.objects.filter(pk=article.pk).update(
            published_at=timezone.now() + timedelta(days=1)
        )

        response = self.client.get(reverse("news-list"))

        self.assertEqual(response.json(), [])

    def test_list_can_exclude_one_article_and_limit_the_count(self):
        for number in range(5):
            news_article(f"News {number}", f"news-{number}", status=News.Status.PUBLISHED)

        response = self.client.get(reverse("news-list"), {"exclude": "news-0", "limit": "3"})

        slugs = [item["slug"] for item in response.json()]
        self.assertEqual(len(slugs), 3)
        self.assertNotIn("news-0", slugs)

    def test_list_leaves_out_the_full_article_text(self):
        news_article("Card News", "card-news", status=News.Status.PUBLISHED)

        item = self.client.get(reverse("news-list")).json()[0]

        self.assertNotIn("content", item)

    def test_detail_returns_a_published_article_by_slug_with_its_related_data(self):
        category = Category.objects.create(
            name="Education", slug="education", content_type=Category.ContentType.NEWS
        )
        tag = Tag.objects.create(name="Kenya", slug="kenya")
        asset = uploaded_asset()
        asset.alt_text = "Students in a classroom"
        asset.save()
        article = news_article("White Cat", "white-cat", status=News.Status.PUBLISHED)
        article.category = category
        article.cover_image = asset
        article.save()
        NewsTag.objects.create(news=article, tag=tag)

        response = self.client.get(reverse("news-detail", args=["white-cat"]))

        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertEqual(body["title"], "White Cat")
        self.assertEqual(body["content"], "White Cat")
        self.assertEqual(body["category"], {"id": category.id, "name": "Education", "slug": "education"})
        self.assertEqual(body["tags"], [{"id": tag.id, "name": "Kenya", "slug": "kenya"}])
        self.assertTrue(body["cover_image"]["url"].startswith("http://testserver/media/assets/"))
        self.assertEqual(body["cover_image"]["alt_text"], "Students in a classroom")
        self.assertNotIn("status", body)

    def test_detail_returns_null_for_missing_optional_fields(self):
        news_article("Plain News", "plain-news", status=News.Status.PUBLISHED)

        body = self.client.get(reverse("news-detail", args=["plain-news"])).json()

        self.assertIsNone(body["category"])
        self.assertIsNone(body["cover_image"])
        self.assertEqual(body["tags"], [])
        self.assertEqual(body["summary"], "")

    def test_detail_returns_404_for_a_draft(self):
        news_article("Secret Draft", "secret-draft")

        response = self.client.get(reverse("news-detail", args=["secret-draft"]))

        self.assertEqual(response.status_code, 404)

    def test_detail_returns_404_for_an_unknown_slug(self):
        response = self.client.get(reverse("news-detail", args=["does-not-exist"]))

        self.assertEqual(response.status_code, 404)

    def test_publishing_without_a_date_sets_the_date_to_now(self):
        article = news_article("Quick Publish", "quick-publish", status=News.Status.PUBLISHED)

        self.assertIsNotNone(article.published_at)
        self.assertLessEqual(article.published_at, timezone.now())

    def test_publishing_a_draft_with_update_fields_also_saves_the_date(self):
        article = news_article("Later Publish", "later-publish")
        article.status = News.Status.PUBLISHED
        article.save(update_fields=["status"])

        article.refresh_from_db()
        self.assertIsNotNone(article.published_at)

    def test_list_runs_a_fixed_number_of_queries(self):
        tag = Tag.objects.create(name="Kenya", slug="kenya")
        for number in range(5):
            article = news_article(f"News {number}", f"news-{number}", status=News.Status.PUBLISHED)
            NewsTag.objects.create(news=article, tag=tag)

        # 1 query for the articles (with category and image joined) + 1 for the tags.
        with self.assertNumQueries(2):
            self.client.get(reverse("news-list"))


# Admin tests. Staff search the event list and unpublish an event.
class EventAdminTests(MediaAndHostMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.staff = User.objects.create_superuser(
            username="staff",
            email="staff@example.com",
            password="Password123!",
        )
        self.client.force_login(self.staff)
        self.list_url = reverse("admin:zarar_foundation_event_changelist")

    def test_search_finds_the_matching_event(self):
        event_item("Alpha Fair", "alpha-fair")
        event_item("Beta Fair", "beta-fair")

        response = self.client.get(self.list_url, {"q": "Alpha"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alpha Fair")
        self.assertNotContains(response, "Beta Fair")

    def test_unpublish_action_sets_status_back_to_draft(self):
        item = event_item("Published Event", "published-event", status=Event.Status.PUBLISHED)

        response = self.client.post(
            self.list_url,
            {"action": "unpublish_selected", "_selected_action": [str(item.pk)]},
        )

        self.assertEqual(response.status_code, 302)
        item.refresh_from_db()
        self.assertEqual(item.status, Event.Status.DRAFT)


# API tests. GET returns published events, soonest first. GET by id returns one event.
class EventAPITests(MediaAndHostMixin, TestCase):
    def test_list_returns_published_events_soonest_first(self):
        event_item("Draft Event", "draft-event")
        later = event_item(
            "Later Event",
            "later-event",
            status=Event.Status.PUBLISHED,
            start_at=timezone.now() + timedelta(days=3),
        )
        sooner = event_item(
            "Sooner Event",
            "sooner-event",
            status=Event.Status.PUBLISHED,
            start_at=timezone.now(),
        )

        response = self.client.get(reverse("event-list"))

        self.assertEqual(response.status_code, 200)
        titles = [item["title"] for item in response.json()]
        self.assertEqual(titles, [sooner.title, later.title])

    def test_detail_returns_the_event_with_that_id(self):
        item = event_item("Open Day", "open-day")

        response = self.client.get(reverse("event-detail", args=[item.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["title"], "Open Day")
        self.assertEqual(response.json()["status"], "draft")

    def test_detail_returns_404_for_an_unknown_id(self):
        response = self.client.get(reverse("event-detail", args=[999999]))

        self.assertEqual(response.status_code, 404)


# API tests. GET returns published projects in display order. GET by id returns one project.
class ProjectAPITests(MediaAndHostMixin, TestCase):
    def test_list_returns_published_projects_in_display_order(self):
        initiative_item("Draft Project", "draft-project")
        initiative_item(
            "Published Program",
            "published-program",
            status=Initiative.Status.PUBLISHED,
            type=Initiative.Type.PROGRAM,
        )
        second = initiative_item(
            "Second Project",
            "second-project",
            status=Initiative.Status.PUBLISHED,
            display_order=2,
        )
        first = initiative_item(
            "First Project",
            "first-project",
            status=Initiative.Status.PUBLISHED,
            display_order=1,
        )

        response = self.client.get(reverse("project-list"))

        self.assertEqual(response.status_code, 200)
        titles = [item["title"] for item in response.json()]
        self.assertEqual(titles, [first.title, second.title])

    def test_detail_returns_the_project_with_that_id(self):
        item = initiative_item(
            "Community Garden",
            "community-garden",
            summary="A shared garden.",
        )

        response = self.client.get(reverse("project-detail", args=[item.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["title"], "Community Garden")
        self.assertEqual(response.json()["description"], "A shared garden.")
        self.assertEqual(response.json()["project_status"], "active")

    def test_detail_returns_404_for_a_program_id(self):
        program = initiative_item("Youth Classes", "youth-classes", type=Initiative.Type.PROGRAM)

        response = self.client.get(reverse("project-detail", args=[program.pk]))

        self.assertEqual(response.status_code, 404)


# API tests. GET returns published programs in display order. GET by id returns one program.
class ProgramAPITests(MediaAndHostMixin, TestCase):
    def test_list_returns_published_programs_in_display_order(self):
        initiative_item("Draft Program", "draft-program", type=Initiative.Type.PROGRAM)
        initiative_item("Published Project", "published-project", status=Initiative.Status.PUBLISHED)
        second = initiative_item(
            "Second Program",
            "second-program",
            status=Initiative.Status.PUBLISHED,
            type=Initiative.Type.PROGRAM,
            display_order=2,
        )
        first = initiative_item(
            "First Program",
            "first-program",
            status=Initiative.Status.PUBLISHED,
            type=Initiative.Type.PROGRAM,
            display_order=1,
        )

        response = self.client.get(reverse("program-list"))

        self.assertEqual(response.status_code, 200)
        titles = [item["title"] for item in response.json()]
        self.assertEqual(titles, [first.title, second.title])

    def test_detail_returns_the_program_with_that_id(self):
        item = initiative_item(
            "Youth Classes",
            "youth-classes",
            type=Initiative.Type.PROGRAM,
            summary="Weekly classes.",
        )

        response = self.client.get(reverse("program-detail", args=[item.pk]))

        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertEqual(body["title"], "Youth Classes")
        self.assertEqual(body["description"], "Weekly classes.")
        self.assertNotIn("project_status", body)
        self.assertNotIn("last_update", body)

    def test_detail_returns_404_for_a_project_id(self):
        project = initiative_item("Community Garden", "community-garden")

        response = self.client.get(reverse("program-detail", args=[project.pk]))

        self.assertEqual(response.status_code, 404)


# Admin tests. Staff search the initiative list, unpublish one, and add an update.
class InitiativeAdminTests(MediaAndHostMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.staff = User.objects.create_superuser(
            username="staff",
            email="staff@example.com",
            password="Password123!",
        )
        self.client.force_login(self.staff)
        self.list_url = reverse("admin:zarar_foundation_initiative_changelist")

    def test_search_finds_the_matching_initiative(self):
        initiative_item("Alpha Garden", "alpha-garden")
        initiative_item("Beta Garden", "beta-garden")

        response = self.client.get(self.list_url, {"q": "Alpha"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alpha Garden")
        self.assertNotContains(response, "Beta Garden")

    def test_unpublish_action_sets_status_back_to_draft(self):
        item = initiative_item("Published Project", "published-project", status=Initiative.Status.PUBLISHED)

        response = self.client.post(
            self.list_url,
            {"action": "unpublish_selected", "_selected_action": [str(item.pk)]},
        )

        self.assertEqual(response.status_code, 302)
        item.refresh_from_db()
        self.assertEqual(item.status, Initiative.Status.DRAFT)

    def test_update_inline_saves_on_a_project(self):
        item = initiative_item("Community Garden", "community-garden")
        url = reverse("admin:zarar_foundation_initiative_change", args=[item.pk])

        response = self.client.post(url, self._change_data(item, content="Beds are planted."))

        self.assertEqual(response.status_code, 302, response.content)
        update = ProjectUpdate.objects.get()
        self.assertEqual(update.project_id, item.pk)
        self.assertEqual(update.project_type, Initiative.Type.PROJECT)
        self.assertEqual(update.content, "Beds are planted.")

    def test_update_inline_rejects_a_program(self):
        item = initiative_item("Community Garden", "community-garden")
        url = reverse("admin:zarar_foundation_initiative_change", args=[item.pk])

        response = self.client.post(
            url,
            self._change_data(item, type=Initiative.Type.PROGRAM, project_status="", content="Too early."),
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "An update can only belong to a project.")
        self.assertEqual(ProjectUpdate.objects.count(), 0)
        item.refresh_from_db()
        self.assertEqual(item.type, Initiative.Type.PROJECT)

    def _change_data(self, item, content="", **overrides):
        data = {
            "title": item.title,
            "slug": item.slug,
            "type": item.type,
            "summary": "",
            "description": "",
            "location": "",
            "start_date": "",
            "end_date": "",
            "beneficiaries": "",
            "progress_percentage": "0",
            "progress_description": "",
            "project_status": item.project_status or "",
            "display_order": "0",
            "status": item.status,
            "published_at_0": "",
            "published_at_1": "",
            "cover_image": "",
            "projectupdate-TOTAL_FORMS": "1",
            "projectupdate-INITIAL_FORMS": "0",
            "projectupdate-MIN_NUM_FORMS": "0",
            "projectupdate-MAX_NUM_FORMS": "1000",
            "projectupdate-0-title": "",
            "projectupdate-0-content": content,
            "projectupdate-0-update_date": "2026-12-01",
            "projectupdate-0-status": "draft",
            "projectupdate-0-published_at_0": "",
            "projectupdate-0-published_at_1": "",
            "projectupdate-0-id": "",
            "projectupdate-0-DELETE": "",
            "_save": "Save",
        }
        data.update(overrides)
        return data


def project_update(project, content, update_date, status=SharedFields.Status.DRAFT):
    return ProjectUpdate.objects.create(
        project_id=project.pk,
        project_type=project.type,
        content=content,
        update_date=update_date,
        status=status,
    )


class PublishedAtTests(TestCase):
    def test_news_rejects_a_future_published_at(self):
        article = news_article("Future News", "future-news", status=News.Status.PUBLISHED)
        article.published_at = timezone.now() + timedelta(days=1)

        with self.assertRaises(ValidationError) as caught:
            article.full_clean()

        self.assertIn("published_at", caught.exception.message_dict)

    def test_project_update_rejects_a_future_published_at(self):
        project = initiative_item("Garden", "garden-future")
        update = project_update(
            project,
            "Later",
            date(2026, 12, 18),
            status=SharedFields.Status.PUBLISHED,
        )
        update.published_at = timezone.now() + timedelta(days=13)

        with self.assertRaises(ValidationError) as caught:
            update.full_clean()

        self.assertIn("published_at", caught.exception.message_dict)

    def test_project_update_allows_published_at_now(self):
        project = initiative_item("Garden Now", "garden-now")
        update = project_update(
            project,
            "Today",
            date(2026, 12, 18),
            status=SharedFields.Status.PUBLISHED,
        )
        update.published_at = timezone.now()

        update.full_clean()


class InitiativeSerializerTests(MediaAndHostMixin, TestCase):
    def test_project_json_uses_the_summary_cover_and_newest_published_update(self):
        cover = uploaded_asset("garden.jpg")
        project = initiative_item(
            "Community Garden",
            "community-garden",
            summary="A shared garden for local families.",
            location="Perth",
            cover_image=cover,
        )
        project_update(project, "Draft note", date(2026, 12, 2))
        project_update(
            project,
            "Beds are planted.",
            date(2026, 12, 1),
            status=SharedFields.Status.PUBLISHED,
        )
        project_update(
            project,
            "Older note",
            date(2026, 11, 1),
            status=SharedFields.Status.PUBLISHED,
        )
        request = RequestFactory().get("/api/projects/")

        data = ProjectSerializer(project, context={"request": request}).data

        self.assertEqual(data["project_status"], "active")
        self.assertEqual(data["title"], "Community Garden")
        self.assertEqual(data["location"], "Perth")
        self.assertEqual(data["description"], "A shared garden for local families.")
        self.assertEqual(
            data["last_update"],
            {"update_date": "2026-12-01", "content": "Beds are planted."},
        )
        self.assertTrue(data["img_url"].endswith(cover.file_path.url))

    def test_project_without_cover_or_published_update_returns_nulls(self):
        project = initiative_item("Empty Project", "empty-project")

        data = ProjectSerializer(project).data

        self.assertIsNone(data["img_url"])
        self.assertIsNone(data["last_update"])

    def test_program_json_has_the_card_fields_only(self):
        program = initiative_item(
            "Youth Classes",
            "youth-classes",
            type=Initiative.Type.PROGRAM,
            summary="Weekly classes for local students.",
            location="Perth",
        )

        data = ProgramSerializer(program).data

        self.assertEqual(
            set(data),
            {"id", "img_url", "title", "location", "description"},
        )
        self.assertEqual(data["description"], "Weekly classes for local students.")
        self.assertIsNone(data["img_url"])
