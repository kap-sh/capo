"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PaymentConnectorType``."""

from typing import Literal, TypeAlias, cast

PaymentConnectorType: TypeAlias = Literal[
    "CoinbaseCDP",
    "StripePrivy",
    "Stripe",
    "PayPal",
    "AmazonPay",
    "AwsBilling",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentConnectorType) -> str:
    return value


def _deserialize_json(data: str) -> PaymentConnectorType:
    return cast(PaymentConnectorType, data)
