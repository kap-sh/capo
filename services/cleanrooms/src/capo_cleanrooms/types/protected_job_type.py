"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobType``."""

from typing import Literal, TypeAlias

ProtectedJobType: TypeAlias = Literal["PYSPARK",]


# --- restJson1 ser/de ---
def _serialize_json(value: ProtectedJobType) -> str:
    return value
