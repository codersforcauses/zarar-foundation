from django.urls import path

from .views import CheckoutSessionView

urlpatterns = [
    path("checkout/", CheckoutSessionView.as_view(), name="donation-checkout"),
]
