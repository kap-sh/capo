"""Generated from Smithy shape ``com.amazonaws.appmonetization#CustomerSegment``."""

from typing import Literal, TypeAlias

"""Who buys the app."""
CustomerSegment: TypeAlias = Literal[
    "CONSUMER",
    "PROSUMER",
    "ENTERPRISE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomerSegment) -> str:
    return value
