from rest_framework import generics

from .models import Event, News
from .serializers import EventSerializer, NewsSerializer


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
