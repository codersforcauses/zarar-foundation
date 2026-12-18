from django.urls import path

from .views import EventDetailAPIView, EventListAPIView, NewsDetailAPIView, NewsListAPIView

urlpatterns = [
    path("news/", NewsListAPIView.as_view(), name="news-list"),
    path("news/<int:id>/", NewsDetailAPIView.as_view(), name="news-detail"),
    path("events/", EventListAPIView.as_view(), name="event-list"),
    path("events/<int:id>/", EventDetailAPIView.as_view(), name="event-detail"),
]
