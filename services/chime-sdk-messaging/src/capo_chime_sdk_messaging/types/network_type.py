"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#NetworkType``."""

from typing import Literal, TypeAlias

NetworkType: TypeAlias = Literal[
    "IPV4_ONLY",
    "DUAL_STACK",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkType) -> str:
    return value
