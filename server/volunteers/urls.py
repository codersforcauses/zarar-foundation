from django.urls import path

from .views import VolunteerApplicationCreateAPIView

urlpatterns = [
    path("volunteers/", VolunteerApplicationCreateAPIView.as_view(), name="volunteer-create"),
]