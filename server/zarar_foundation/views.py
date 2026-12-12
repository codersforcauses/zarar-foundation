from .emails import send_application_received, send_admin_notification
import logging
from rest_framework import generics
from .models import News
from .serializers import NewsSerializer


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
    """GET /api/news/ returns every news article, including drafts."""

    queryset = News.objects.all()
    serializer_class = NewsSerializer


class NewsDetailAPIView(generics.RetrieveAPIView):
    """GET /api/news/<id>/ returns one news article."""

    queryset = News.objects.all()
    serializer_class = NewsSerializer
    lookup_url_kwarg = "id"
