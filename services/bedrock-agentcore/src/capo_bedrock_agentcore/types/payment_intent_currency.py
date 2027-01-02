"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentIntentCurrency``."""

from typing import Literal, TypeAlias, cast

"""<p>The currencies that payment intents support. The currency must be one that the merchant's payment provider account accepts.</p>"""
PaymentIntentCurrency: TypeAlias = Literal[
    "USD",
    "EUR",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentIntentCurrency) -> str:
    return value


def _deserialize_json(data: str) -> PaymentIntentCurrency:
    return cast(PaymentIntentCurrency, data)
