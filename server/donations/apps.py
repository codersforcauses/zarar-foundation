"""App configuration for donations.

Checks the Stripe settings once when Django starts, and sets up the Stripe
library, so a bad configuration fails loudly at startup instead of during a
donor's payment.
"""
import stripe
from django.apps import AppConfig
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

from .config_checks import stripe_config_problems


class DonationsConfig(AppConfig):
    name = "donations"

    def ready(self):
        """Runs once when Django finishes loading all apps."""

        # Check the Stripe-related settings. The rules live in config_checks.py
        # as a plain function so they can be unit-tested on their own.
        problems = stripe_config_problems(
            app_env=settings.APP_ENV,
            mode=settings.DONATIONS_CHECKOUT_MODE,
            secret_key=settings.STRIPE_SECRET_KEY,
            webhook_secret=settings.STRIPE_WEBHOOK_SECRET,
            frontend_url=settings.FRONTEND_URL,
        )

        # Refuse to start if anything is wrong. The messages name the setting,
        # never its value, so no secret ends up in logs or terminal output.
        if problems:
            raise ImproperlyConfigured(
                "Donations / Stripe configuration problems: " + "; ".join(problems)
            )

        # Configure the Stripe library once for the whole app.
        # In stub mode the key may be empty; that's fine because stub mode never calls Stripe.
        stripe.api_key = settings.STRIPE_SECRET_KEY

        # Retry briefly on network blips. Safe for creating sessions because we'll
        # add idempotency keys in Phase 2, so a retry can't create a duplicate.
        stripe.max_network_retries = 2
