"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentIntentStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a payment intent.</p>"""
PaymentIntentStatus: TypeAlias = Literal[
    "CREATED",
    "INITIATED",
    "AUTHORIZED",
    "PARTIALLY_CAPTURED",
    "CAPTURED",
    "FAILED",
    "CANCELLED",
    "SAVE_PENDING",
    "SAVED",
    "SAVE_FAILED",
    "REAUTH_REQUIRED",
    "PAYMENT_DECLINED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PaymentIntentStatus:
    return cast(PaymentIntentStatus, data)
