import logging

import stripe
from django.conf import settings
from rest_framework import status
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from .serializers import CheckoutSerializer

logger = logging.getLogger(__name__)


class CheckoutSessionView(APIView):
    """POST /api/donations/checkout/ with { "amount": 2500 } (AUD cents).

    Returns { "url": "<Stripe Checkout page>" } for the frontend to redirect
    the donor to. 400 for an invalid amount, 502 if Stripe fails.
    """

    # Donors are anonymous. No authentication also means no CSRF check, which
    # would otherwise block a request from a browser that is logged in to admin.
    authentication_classes = []
    permission_classes = []
    # Every call creates a Stripe session, so limit how often one IP can call it.
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "donation_checkout"

    def post(self, request):
        serializer = CheckoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        amount = serializer.validated_data["amount"]

        frontend_url = settings.FRONTEND_URL.rstrip("/")
        success_url = f"{frontend_url}/donate/success?session_id={{CHECKOUT_SESSION_ID}}"
        cancel_url = f"{frontend_url}/donate"

        # Stub mode never calls Stripe: it sends the donor straight to the
        # success page, so the frontend can be built without Stripe keys.
        if settings.DONATIONS_CHECKOUT_MODE == "stub":
            return Response({"url": f"{frontend_url}/donate/success?stub=1"})

        try:
            session = stripe.checkout.Session.create(
                mode="payment",
                line_items=[
                    {
                        "price_data": {
                            "currency": "aud",
                            "unit_amount": amount,
                            "product_data": {"name": "Donation to Zarar Foundation"},
                        },
                        "quantity": 1,
                    }
                ],
                success_url=success_url,
                cancel_url=cancel_url,
                submit_type="donate",
            )
        except stripe.StripeError:
            # Log the details for us; the donor only gets a plain message.
            logger.exception("Stripe could not create a Checkout Session")
            return Response(
                {"detail": "We couldn't reach the payment provider. Please try again."},
                status=status.HTTP_502_BAD_GATEWAY,
            )

        return Response({"url": session.url})
