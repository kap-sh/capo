"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PayPalEnvironmentType``."""

from typing import Literal, TypeAlias, cast

"""PayPal API environment. LIVE for production (api-m.paypal.com), SANDBOX for test (api-m.sandbox.paypal.com)."""
PayPalEnvironmentType: TypeAlias = Literal[
    "LIVE",
    "SANDBOX",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PayPalEnvironmentType:
    return cast(PayPalEnvironmentType, data)
