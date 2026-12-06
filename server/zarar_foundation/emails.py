from django.core.mail import send_mail

def send_application_received(application):
    send_mail(
        subject="We've received your application",
        message=(
            f"Hi {application.name},\n\n"
            "Thanks for applying. We've received your application "
            "and will be in touch soon.\n\n"
            "Client Name"
        ),
        from_email=None,                 # uses DEFAULT_FROM_EMAIL
        recipient_list=[application.email],
        fail_silently=False,
    )