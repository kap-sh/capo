"""Generated from Smithy shape ``com.amazonaws.connect#OutboundMessageSourceType``."""

from typing import Literal, TypeAlias

OutboundMessageSourceType: TypeAlias = Literal[
    "TEMPLATE",
    "RAW",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OutboundMessageSourceType) -> str:
    return value
