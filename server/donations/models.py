import uuid

from django.db import models


class Donation(models.Model):
    """One attempt to donate through Stripe Checkout."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"          # session created, not paid yet
        PROCESSING = "processing", "Processing"  # bank payment on its way
        PAID = "paid", "Paid"                    # Stripe webhook confirmed payment
        FAILED = "failed", "Failed"              # bank payment failed
        EXPIRED = "expired", "Expired"           # donor never paid
        REFUNDED = "refunded", "Refunded"        # refunded in Stripe (later phase)

    # Random ID, so URLs don't reveal how many donations exist
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # unique=True: the DATABASE guarantees one donation per Checkout Session
    stripe_session_id = models.CharField(max_length=255, unique=True)
    stripe_payment_intent_id = models.CharField(max_length=255, blank=True, db_index=True)

    # Money in whole cents (2500 = $25.00). Never floats.
    amount = models.PositiveIntegerField(help_text="Amount in cents")
    amount_refunded = models.PositiveIntegerField(default=0)
    currency = models.CharField(max_length=3, default="aud")

    status = models.CharField(
        max_length=12, choices=Status.choices, default=Status.PENDING, db_index=True
    )

    # Filled in from Stripe's data when the donor pays (blank until then)
    donor_email = models.EmailField(blank=True)
    donor_name = models.CharField(max_length=255, blank=True)

    livemode = models.BooleanField(default=False)      # real money or test? :>
    needs_review = models.BooleanField(default=False)  # something odd, a human should check

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    receipt_sent_at = models.DateTimeField(null=True, blank=True)
    receipt_number = models.CharField(max_length=20, unique=True, null=True, blank=True)

    class Meta:
        db_table = "donations"
        ordering = ["-created_at"]  # newest first

    def __str__(self):
        return f"${self.amount / 100:,.2f} {self.currency.upper()} ({self.status})"
