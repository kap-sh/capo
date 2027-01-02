"""Generated from Smithy shape ``com.amazonaws.neptunedata#Encoding``."""

from typing import Literal, TypeAlias

Encoding: TypeAlias = Literal["gzip",]


# --- restJson1 ser/de ---
def _serialize_json(value: Encoding) -> str:
    return value
