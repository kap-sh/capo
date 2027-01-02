"""Generated from Smithy shape ``com.amazonaws.cleanrooms#TargetProtectedJobStatus``."""

from typing import Literal, TypeAlias

TargetProtectedJobStatus: TypeAlias = Literal["CANCELLED",]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetProtectedJobStatus) -> str:
    return value
