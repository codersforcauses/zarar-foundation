from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.mail import send_mail
from django.urls import reverse

# Send a confirmation email to the applicant after their volunteer application


def send_application_received(application):
    send_mail(
        subject="We've received your application",
        message=(
            f"Hi {application.name},\n\n"
            "Thanks for applying. We've received your application "
            "and will be in touch soon.\n\n"
            "Client Name"
        ),
        from_email=None,
        recipient_list=[application.email],
        fail_silently=False,
    )


def send_admin_notification(application):
    # Check admin email configuration
    if not settings.ADMIN_NOTIFICATION_EMAILS:
        raise ImproperlyConfigured(
            "Admin notification emails are not configured."
        )

    if not settings.ADMIN_SITE_URL:
        raise ImproperlyConfigured(
            "Admin site URL is not configured."
        )

    # Generate Django Admin review link
    admin_path = reverse(
        f"admin:{application._meta.app_label}_"
        f"{application._meta.model_name}_change",
        args=[application.pk],
    )

    review_url = (
        f"{settings.ADMIN_SITE_URL.rstrip('/')}{admin_path}"
    )

    # Send notification to administrators
    send_mail(
        subject="New Volunteer Application",
        message=(
            "Dear Admin Team,\n\n"
            "A new volunteer application has been submitted.\n\n"
            f"Application ID: {application.pk}\n"
            f"Name: {application.name}\n"
            f"Email: {application.email}\n"
            f"Message: {application.message}\n\n"
            "Please review the application using the link below:\n"
            f"{review_url}\n\n"
            "Kind regards,\n"
            "Zarar Foundation"
        ),
        from_email=None,
        recipient_list=settings.ADMIN_NOTIFICATION_EMAILS,
        fail_silently=False,
    )
