from unittest import mock

import stripe
from django.core.cache import cache
from django.test import SimpleTestCase, override_settings
from django.urls import reverse
from rest_framework.throttling import ScopedRateThrottle

from donations.config_checks import stripe_config_problems

# A valid local-development config. Each test overrides only what it's testing.
GOOD = {
    "app_env": "DEVELOPMENT",
    "mode": "stripe",
    "secret_key": "sk_test_abc123",
    "webhook_secret": "whsec_abc123",
    "frontend_url": "http://localhost:3000",
}

PROD_URL = "https://zararfoundation.org.au"


def check(**overrides):
    """Run the check on GOOD, with some values replaced."""
    return stripe_config_problems(**{**GOOD, **overrides})


class StripeConfigProblemsTests(SimpleTestCase):
    def test_good_development_config_has_no_problems(self):
        self.assertEqual(check(), [])

    # Rule 1: stripe mode needs both secrets
    def test_missing_secret_key_in_stripe_mode(self):
        self.assertIn("STRIPE_SECRET_KEY is empty", check(secret_key=""))

    def test_missing_webhook_secret_in_stripe_mode(self):
        self.assertIn("STRIPE_WEBHOOK_SECRET is empty", check(webhook_secret=""))

    def test_webhook_secret_with_wrong_prefix(self):
        """Catches pasting the wrong value into the wrong line."""
        self.assertIn(
            "STRIPE_WEBHOOK_SECRET does not start with 'whsec_'",
            check(webhook_secret="sk_test_oops"),
        )

    def test_stub_mode_needs_no_secrets(self):
        self.assertEqual(check(mode="stub", secret_key="", webhook_secret=""), [])

    # Typos in the mode
    def test_unknown_mode_is_a_problem(self):
        self.assertIn(
            "DONATIONS_CHECKOUT_MODE must be 'stub' or 'stripe'",
            check(mode="Stripe"),
        )

    # Rule 2: live keys only in production
    def test_live_key_outside_production(self):
        self.assertIn(
            "STRIPE_SECRET_KEY is a live key but APP_ENV is not PRODUCTION",
            check(secret_key="sk_live_abc123"),
        )

    # Rule 3: no test keys in production
    def test_test_key_in_production(self):
        self.assertIn(
            "STRIPE_SECRET_KEY is a test key but APP_ENV is PRODUCTION",
            check(app_env="PRODUCTION", frontend_url=PROD_URL),
        )

    # Rule 4: production must use real Stripe and HTTPS
    def test_stub_mode_in_production(self):
        self.assertIn(
            "DONATIONS_CHECKOUT_MODE is 'stub' but APP_ENV is PRODUCTION",
            check(app_env="PRODUCTION", mode="stub", secret_key="", webhook_secret="",
                  frontend_url=PROD_URL),
        )

    def test_http_frontend_url_in_production(self):
        self.assertIn(
            "FRONTEND_URL must start with https:// in PRODUCTION",
            check(app_env="PRODUCTION", secret_key="sk_live_abc123",
                  frontend_url="http://zararfoundation.org.au"),
        )

    def test_missing_frontend_url_in_production_does_not_crash(self):
        """FRONTEND_URL has no default in settings, so it can be None."""
        problems = check(app_env="PRODUCTION", secret_key="sk_live_abc123", frontend_url=None)
        self.assertIn("FRONTEND_URL must start with https:// in PRODUCTION", problems)

    # Case-insensitive APP_ENV
    def test_lowercase_production_is_treated_as_production(self):
        self.assertEqual(
            check(app_env="production", secret_key="sk_live_abc123", frontend_url=PROD_URL),
            [],
        )

    # Security: messages must never contain the secret itself
    def test_messages_never_include_the_key_value(self):
        problems = check(secret_key="sk_live_SUPERSECRET")
        self.assertNotIn("SUPERSECRET", " ".join(problems))


CHECKOUT_URL = "https://checkout.stripe.com/c/pay/cs_test_123"


@override_settings(DONATIONS_CHECKOUT_MODE="stripe", FRONTEND_URL="http://localhost:3000")
@mock.patch("stripe.checkout.Session.create")
class CheckoutSessionTests(SimpleTestCase):
    def setUp(self):
        cache.clear()  # reset the throttle between tests
        self.url = reverse("donation-checkout")

    def post(self, body):
        return self.client.post(self.url, body, content_type="application/json")

    def test_valid_amount_returns_the_checkout_url(self, create):
        create.return_value = mock.Mock(url=CHECKOUT_URL)

        response = self.post({"amount": 2500})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"url": CHECKOUT_URL})
        kwargs = create.call_args.kwargs
        self.assertEqual(kwargs["mode"], "payment")
        self.assertEqual(kwargs["submit_type"], "donate")
        price = kwargs["line_items"][0]["price_data"]
        self.assertEqual(price["currency"], "aud")
        self.assertEqual(price["unit_amount"], 2500)
        self.assertEqual(price["product_data"]["name"], "Donation to Zarar Foundation")
        self.assertEqual(kwargs["line_items"][0]["quantity"], 1)
        self.assertEqual(
            kwargs["success_url"],
            "http://localhost:3000/donate/success?session_id={CHECKOUT_SESSION_ID}",
        )
        self.assertEqual(kwargs["cancel_url"], "http://localhost:3000/donate")

    def test_minimum_and_maximum_amounts_are_allowed(self, create):
        create.return_value = mock.Mock(url=CHECKOUT_URL)

        self.assertEqual(self.post({"amount": 200}).status_code, 200)
        self.assertEqual(self.post({"amount": 1_000_000}).status_code, 200)

    def test_too_small_amount_is_rejected(self, create):
        response = self.post({"amount": 199})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"amount": ["The minimum donation is $2.00 (200 cents)."]})
        create.assert_not_called()

    def test_too_large_amount_is_rejected(self, create):
        response = self.post({"amount": 1_000_001})

        self.assertEqual(response.status_code, 400)
        self.assertIn("maximum", response.json()["amount"][0])
        create.assert_not_called()

    def test_non_integer_amounts_are_rejected(self, create):
        for amount in [25.5, 2500.0, "2500", "abc", True, None, [2500]]:
            with self.subTest(amount=amount):
                response = self.post({"amount": amount})
                self.assertEqual(response.status_code, 400)
                self.assertIn("amount", response.json())
        create.assert_not_called()

    def test_missing_amount_is_rejected(self, create):
        response = self.post({})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"amount": ["Amount is required."]})

    def test_stripe_error_returns_502_without_stripe_details(self, create):
        create.side_effect = stripe.APIConnectionError("secret internal detail")

        with self.assertLogs("donations.views", level="ERROR"):
            response = self.post({"amount": 2500})

        self.assertEqual(response.status_code, 502)
        self.assertNotIn("secret internal detail", response.content.decode())

    @override_settings(DONATIONS_CHECKOUT_MODE="stub")
    def test_stub_mode_returns_a_success_url_without_calling_stripe(self, create):
        response = self.post({"amount": 2500})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"url": "http://localhost:3000/donate/success?stub=1"})
        create.assert_not_called()

    def test_only_post_is_allowed(self, create):
        self.assertEqual(self.client.get(self.url).status_code, 405)

    # DRF reads the rates once at import, so patch the class instead of settings.
    @mock.patch.object(ScopedRateThrottle, "THROTTLE_RATES", {"donation_checkout": "2/hour"})
    def test_too_many_requests_are_throttled(self, create):
        create.return_value = mock.Mock(url=CHECKOUT_URL)

        self.post({"amount": 2500})
        self.post({"amount": 2500})

        self.assertEqual(self.post({"amount": 2500}).status_code, 429)
