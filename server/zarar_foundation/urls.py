from django.urls import path

from .views import (
    EventDetailAPIView,
    EventListAPIView,
    NewsDetailAPIView,
    NewsListAPIView,
    ProgramDetailAPIView,
    ProgramListAPIView,
    ProjectDetailAPIView,
    ProjectListAPIView,
)

urlpatterns = [
    path("news/", NewsListAPIView.as_view(), name="news-list"),
    path("news/<slug:slug>/", NewsDetailAPIView.as_view(), name="news-detail"),
    path("events/", EventListAPIView.as_view(), name="event-list"),
    path("events/<int:id>/", EventDetailAPIView.as_view(), name="event-detail"),
    path("projects/", ProjectListAPIView.as_view(), name="project-list"),
    path("projects/<int:id>/", ProjectDetailAPIView.as_view(), name="project-detail"),
    path("programs/", ProgramListAPIView.as_view(), name="program-list"),
    path("programs/<int:id>/", ProgramDetailAPIView.as_view(), name="program-detail"),
]
