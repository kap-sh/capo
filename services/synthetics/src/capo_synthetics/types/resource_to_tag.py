"""Generated from Smithy shape ``com.amazonaws.synthetics#ResourceToTag``."""

from typing import Literal, TypeAlias

ResourceToTag: TypeAlias = Literal["lambda-function",]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceToTag) -> str:
    return value
