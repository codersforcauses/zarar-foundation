from django.urls import path

from .views import NewsDetailAPIView, NewsListAPIView

urlpatterns = [
    path("news/", NewsListAPIView.as_view(), name="news-list"),
    path("news/<int:id>/", NewsDetailAPIView.as_view(), name="news-detail"),
]
