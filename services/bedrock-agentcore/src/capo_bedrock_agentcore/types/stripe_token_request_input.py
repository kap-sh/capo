"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#StripeTokenRequestInput``."""

from typing_extensions import TypedDict


class StripeTokenRequestInput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: StripeTokenRequestInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StripeTokenRequestInput:
    out: StripeTokenRequestInput = {}  # type: ignore[typeddict-item]
    return out
