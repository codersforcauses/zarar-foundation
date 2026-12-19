import logging

from django.db.models import Prefetch
from rest_framework import generics

from .emails import send_admin_notification, send_application_received
from .models import Event, Initiative, News, NewsTag
from .serializers import (
    EventSerializer,
    NewsDetailSerializer,
    NewsListSerializer,
    ProgramSerializer,
    ProjectSerializer,
)


logger = logging.getLogger(__name__)


def safe_send(application):
    try:
        send_application_received(application)
    except Exception:
        logger.exception(
            "Failed to send confirmation email for application %s",
            application.pk,
        )

    try:
        send_admin_notification(application)
    except Exception:
        logger.exception(
            "Failed to send admin notification for application %s",
            application.pk,
        )


def published_news():
    """Published articles, newest first, with category, cover image and tags loaded up front."""
    return (
        News.objects.published()
        .select_related("category", "cover_image")
        .prefetch_related(
            Prefetch(
                "news_tags",
                queryset=NewsTag.objects.select_related("tag").order_by("tag__name"),
            )
        )
        .order_by("-published_at", "-id")
    )


class NewsListAPIView(generics.ListAPIView):
    """GET /api/news/ returns published articles, newest first.

    Optional query parameters:
    - exclude=<slug>  leave out one article (the article page uses this for
      "More News Stories", so the current article is not repeated)
    - limit=<n>       return at most n articles
    """

    serializer_class = NewsListSerializer

    def get_queryset(self):
        queryset = published_news()

        exclude = self.request.query_params.get("exclude")
        if exclude:
            queryset = queryset.exclude(slug=exclude)

        limit = self.request.query_params.get("limit")
        if limit and limit.isdigit() and int(limit) > 0:
            queryset = queryset[: int(limit)]

        return queryset


class NewsDetailAPIView(generics.RetrieveAPIView):
    """GET /api/news/<slug>/ returns one published article.

    Drafts and unknown slugs both return 404, so the public cannot tell a draft exists.
    """

    serializer_class = NewsDetailSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return published_news()


class EventListAPIView(generics.ListAPIView):
    """GET /api/events/ returns published events, soonest first."""

    queryset = Event.objects.filter(status=Event.Status.PUBLISHED).order_by("start_at")
    serializer_class = EventSerializer


class EventDetailAPIView(generics.RetrieveAPIView):
    """GET /api/events/<id>/ returns one event."""

    queryset = Event.objects.all()
    serializer_class = EventSerializer
    lookup_url_kwarg = "id"


class ProjectListAPIView(generics.ListAPIView):
    """GET /api/projects/ returns published projects, display order first."""

    queryset = Initiative.objects.filter(
        type=Initiative.Type.PROJECT,
        status=Initiative.Status.PUBLISHED,
    ).order_by("display_order", "title")
    serializer_class = ProjectSerializer


class ProjectDetailAPIView(generics.RetrieveAPIView):
    """GET /api/projects/<id>/ returns one project."""

    queryset = Initiative.objects.filter(type=Initiative.Type.PROJECT)
    serializer_class = ProjectSerializer
    lookup_url_kwarg = "id"


class ProgramListAPIView(generics.ListAPIView):
    """GET /api/programs/ returns published programs, display order first."""

    queryset = Initiative.objects.filter(
        type=Initiative.Type.PROGRAM,
        status=Initiative.Status.PUBLISHED,
    ).order_by("display_order", "title")
    serializer_class = ProgramSerializer


class ProgramDetailAPIView(generics.RetrieveAPIView):
    """GET /api/programs/<id>/ returns one program."""

    queryset = Initiative.objects.filter(type=Initiative.Type.PROGRAM)
    serializer_class = ProgramSerializer
    lookup_url_kwarg = "id"
