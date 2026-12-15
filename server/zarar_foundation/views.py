from rest_framework import generics

from .models import News
from .serializers import NewsSerializer


class NewsListAPIView(generics.ListAPIView):
    """GET /api/news/ returns every news article, including drafts."""

    queryset = News.objects.all()
    serializer_class = NewsSerializer


class NewsDetailAPIView(generics.RetrieveAPIView):
    """GET /api/news/<id>/ returns one news article."""

    queryset = News.objects.all()
    serializer_class = NewsSerializer
    lookup_url_kwarg = "id"
