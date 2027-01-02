"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentInstrumentStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a payment instrument.</p>"""
PaymentInstrumentStatus: TypeAlias = Literal[
    "INITIATED",
    "ACTIVE",
    "FAILED",
    "DELETED",
    "BLOCKED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PaymentInstrumentStatus:
    return cast(PaymentInstrumentStatus, data)
