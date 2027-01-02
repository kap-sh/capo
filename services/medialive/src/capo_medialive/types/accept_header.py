"""Generated from Smithy shape ``com.amazonaws.medialive#AcceptHeader``."""

from typing import Literal, TypeAlias

"""The HTTP Accept header. Indicates the requested type fothe thumbnail."""
AcceptHeader: TypeAlias = Literal["image/jpeg",]


# --- restJson1 ser/de ---
def _serialize_json(value: AcceptHeader) -> str:
    return value
