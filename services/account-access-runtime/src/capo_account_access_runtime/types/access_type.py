"""Generated from Smithy shape ``com.amazonaws.accountaccessruntime#AccessType``."""

from typing import Literal, TypeAlias

AccessType: TypeAlias = Literal["PROGRAMMATIC_ACCESS",]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessType) -> str:
    return value
