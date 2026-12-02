"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentIntentCurrency``."""

from typing import Literal, TypeAlias, cast

"""Currency codes supported for payment intents. The charge currency must be one the merchant's payment partner account accepts."""
PaymentIntentCurrency: TypeAlias = Literal[
    "USD",
    "EUR",
]


# --- restJson1 ser/de ---
def serialize_json(value: PaymentIntentCurrency) -> str:
    return value


def deserialize_json(data: str) -> PaymentIntentCurrency:
    return cast(PaymentIntentCurrency, data)
