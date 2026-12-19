from .emails import send_application_received, send_admin_notification
import logging
from rest_framework import generics

from .models import Event, Initiative, News
from .serializers import EventSerializer, NewsSerializer, ProgramSerializer, ProjectSerializer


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


class NewsListAPIView(generics.ListAPIView):
    """GET /api/news/ returns published articles, newest first."""

    queryset = News.objects.filter(status=News.Status.PUBLISHED).order_by("-published_at")
    serializer_class = NewsSerializer


class NewsDetailAPIView(generics.RetrieveAPIView):
    """GET /api/news/<id>/ returns one news article."""

    queryset = News.objects.all()
    serializer_class = NewsSerializer
    lookup_url_kwarg = "id"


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
