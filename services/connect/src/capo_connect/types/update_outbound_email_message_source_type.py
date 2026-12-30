"""Generated from Smithy shape ``com.amazonaws.connect#UpdateOutboundEmailMessageSourceType``."""

from typing import Literal, TypeAlias

UpdateOutboundEmailMessageSourceType: TypeAlias = Literal["RAW",]


# --- restJson1 ser/de ---
def serialize_json(value: UpdateOutboundEmailMessageSourceType) -> str:
    return value
