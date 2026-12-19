from rest_framework import serializers

MIN_AMOUNT = 200  # $2.00, in cents
MAX_AMOUNT = 1_000_000  # $10,000.00, in cents


class StrictIntegerField(serializers.IntegerField):
    """An IntegerField that only accepts real JSON integers.

    DRF's IntegerField also accepts "2500", 2500.0 and true. For money that
    hides frontend bugs, so anything that is not an integer is rejected.
    """

    default_error_messages = {
        "invalid": "Amount must be a whole number of cents, e.g. 2500 for $25.00.",
    }

    def to_internal_value(self, data):
        if isinstance(data, bool) or not isinstance(data, int):
            self.fail("invalid")
        return super().to_internal_value(data)


class CheckoutSerializer(serializers.Serializer):
    """Request body for POST /api/donations/checkout/: { "amount": 2500 }."""

    amount = StrictIntegerField(
        min_value=MIN_AMOUNT,
        max_value=MAX_AMOUNT,
        error_messages={
            "min_value": "The minimum donation is $2.00 (200 cents).",
            "max_value": "The maximum donation is $10,000.00 (1000000 cents).",
            "required": "Amount is required.",
            "null": "Amount is required.",
        },
    )
