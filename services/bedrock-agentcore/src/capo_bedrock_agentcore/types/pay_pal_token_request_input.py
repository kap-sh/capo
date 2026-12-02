"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PayPalTokenRequestInput``."""

from typing_extensions import TypedDict


class PayPalTokenRequestInput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: PayPalTokenRequestInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> PayPalTokenRequestInput:
    out: PayPalTokenRequestInput = {}  # type: ignore[typeddict-item]
    return out
