import tempfile
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.utils import timezone
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Event, MediaAsset, News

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


# API tests. GET returns published articles, newest first. GET by id returns one article.
class NewsAPITests(MediaAndHostMixin, TestCase):
    def test_list_returns_published_articles_newest_first(self):
        news_article("Draft News", "draft-news")
        older = news_article("Older News", "older-news", status=News.Status.PUBLISHED)
        newer = news_article("Newer News", "newer-news", status=News.Status.PUBLISHED)
        older.published_at = timezone.now() - timedelta(days=2)
        newer.published_at = timezone.now()
        older.save(update_fields=["published_at"])
        newer.save(update_fields=["published_at"])

        response = self.client.get(reverse("news-list"))

        self.assertEqual(response.status_code, 200)
        titles = [item["title"] for item in response.json()]
        self.assertEqual(titles, ["Newer News", "Older News"])

    def test_detail_returns_the_article_with_that_id(self):
        article = news_article("White Cat", "white-cat")

        response = self.client.get(reverse("news-detail", args=[article.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["title"], "White Cat")
        self.assertEqual(response.json()["status"], "draft")

    def test_detail_returns_404_for_an_unknown_id(self):
        response = self.client.get(reverse("news-detail", args=[999999]))

        self.assertEqual(response.status_code, 404)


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
