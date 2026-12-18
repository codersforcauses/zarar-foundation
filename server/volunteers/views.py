from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle

from .models import VolunteerApplication
from .serializers import VolunteerApplicationSerializer


class VolunteerApplicationCreateAPIView(generics.CreateAPIView):
    """POST /api/volunteers/ stores a new application and returns only its id."""

    queryset = VolunteerApplication.objects.all()
    serializer_class = VolunteerApplicationSerializer
    throttle_classes = [AnonRateThrottle]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        application = serializer.save()
        return Response({"id": application.id}, status=status.HTTP_201_CREATED)