from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.mail import send_mail
from django.urls import reverse

# Send a confirmation email to the applicant after their volunteer application is received


def send_application_received(application):
    send_mail(
        subject="We've received your application",
        message=(
            f"Hi {application.full_name},\n\n"
            "Thank you for applying to volunteer with Zarar Foundation.\n\n"
            "We've received your application, and it is currently "
            "pending review.\n\n"
            "Our team will be in touch soon.\n\n"
            "Kind regards,\n"
            "Zarar Foundation"
        ),
        from_email=None,
        recipient_list=[application.email],
        fail_silently=False,
    )


# Notify the admin team of a new volunteer application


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

    # Send the application details to the admin team.
    send_mail(
        subject="New Volunteer Application",
        message=(
            "Dear Admin Team,\n\n"
            "A new volunteer application has been submitted.\n\n"
            f"Application ID: {application.pk}\n"
            f"Full Name: {application.full_name}\n"
            f"Email: {application.email}\n"
            f"Phone: {application.phone or 'Not provided'}\n"
            f"Skills: {application.skills}\n"
            f"Availability: {application.availability}\n"
            f"Interests: {application.interests or 'Not provided'}\n"
            f"Privacy Consent: {'Yes' if application.privacy_consent else 'No'}\n"
            f"Status: {application.status}\n"
            f"Submitted At: {application.created_at}\n\n"
            "Please review the application using the link below:\n"
            f"{review_url}\n\n"
            "Kind regards,\n"
            "Zarar Foundation"
        ),
        from_email=None,
        recipient_list=settings.ADMIN_NOTIFICATION_EMAILS,
        fail_silently=False,
    )
