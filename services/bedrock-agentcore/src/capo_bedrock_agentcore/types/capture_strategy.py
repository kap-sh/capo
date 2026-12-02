"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CaptureStrategy``."""

from typing import Literal, TypeAlias, cast

"""Capture timing strategy for a payment intent. INSTANT captures funds at authorization FUTURE holds funds for a later CapturePaymentIntent. SETUP saves a payment method with no charge (save-and-reuse). The service starts a Stripe-hosted Checkout Session in setup mode; later CapturePaymentIntent calls charge the saved method off-session, one or more times, until the charges total the UPTO ceiling. SETUP is supported for Stripe connectors only."""
CaptureStrategy: TypeAlias = Literal[
    "INSTANT",
    "FUTURE",
    "SETUP",
]


# --- restJson1 ser/de ---
def serialize_json(value: CaptureStrategy) -> str:
    return value


def deserialize_json(data: str) -> CaptureStrategy:
    return cast(CaptureStrategy, data)
