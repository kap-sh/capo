"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AmountMode``."""

from typing import Literal, TypeAlias, cast

"""How to interpret the checkout amount for a payment intent. EXACT charges the exact totalAmount (default, immediate buyer-present purchase). UPTO treats totalAmount as a ceiling: off-session charges accumulate up to it, and the service rejects any charge that would take the total above it. Used by the save-and-reuse standing-instruction flow."""
AmountMode: TypeAlias = Literal[
    "EXACT",
    "UPTO",
]


# --- restJson1 ser/de ---
def serialize_json(value: AmountMode) -> str:
    return value


def deserialize_json(data: str) -> AmountMode:
    return cast(AmountMode, data)
