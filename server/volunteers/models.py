from django.db import models


class VolunteerApplication(models.Model):
    """A volunteer application submitted from the public form."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    skills = models.TextField()
    availability = models.TextField()
    interests = models.TextField(blank=True)
    privacy_consent = models.BooleanField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "volunteer_applications"

    def __str__(self):
        return self.full_name