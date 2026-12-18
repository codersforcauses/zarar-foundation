from django.core.cache import cache
from rest_framework import status
from rest_framework.test import APITestCase

from .models import VolunteerApplication

URL = "/api/volunteers/"


class VolunteerApplicationCreateTests(APITestCase):
    """POST /api/volunteers/ stores applications and returns only an id."""

    def setUp(self):
        # Throttle counts live in the cache. Clear them so tests don't affect each other.
        cache.clear()
        self.valid_payload = {
            "full_name": "Test Person",
            "email": "test@example.com",
            "phone": "0400 000 000",
            "skills": "cooking",
            "availability": "weekends",
            "interests": "events",
            "privacy_consent": True,
        }

    def test_valid_application_is_created_as_pending(self):
        response = self.client.post(URL, self.valid_payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(VolunteerApplication.objects.count(), 1)

        application = VolunteerApplication.objects.get()
        self.assertEqual(application.status, VolunteerApplication.Status.PENDING)
        # Only the id comes back: no personal data.
        self.assertEqual(response.json(), {"id": application.id})

    def test_missing_email_is_rejected(self):
        payload = {**self.valid_payload}
        del payload["email"]

        response = self.client.post(URL, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.json())
        self.assertEqual(VolunteerApplication.objects.count(), 0)

    def test_privacy_consent_false_is_rejected(self):
        payload = {**self.valid_payload, "privacy_consent": False}

        response = self.client.post(URL, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("privacy_consent", response.json())
        self.assertEqual(VolunteerApplication.objects.count(), 0)

    def test_throttle_blocks_sixth_request_in_an_hour(self):
        for _ in range(5):
            response = self.client.post(URL, self.valid_payload, format="json")
            self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        response = self.client.post(URL, self.valid_payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)