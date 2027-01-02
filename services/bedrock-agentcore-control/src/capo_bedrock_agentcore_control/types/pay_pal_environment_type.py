"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PayPalEnvironmentType``."""

from typing import Literal, TypeAlias, cast

"""PayPal API environment. LIVE for production (api-m.paypal.com), SANDBOX for test (api-m.sandbox.paypal.com)."""
PayPalEnvironmentType: TypeAlias = Literal[
    "LIVE",
    "SANDBOX",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PayPalEnvironmentType) -> str:
    return value


def _deserialize_json(data: str) -> PayPalEnvironmentType:
    return cast(PayPalEnvironmentType, data)
