"""Generated from Smithy shape ``com.amazonaws.connect#InboundMessageSourceType``."""

from typing import Literal, TypeAlias

InboundMessageSourceType: TypeAlias = Literal["RAW",]


# --- restJson1 ser/de ---
def _serialize_json(value: InboundMessageSourceType) -> str:
    return value
