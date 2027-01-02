"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CallLegType``."""

from typing import Literal, TypeAlias

CallLegType: TypeAlias = Literal[
    "Caller",
    "Callee",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CallLegType) -> str:
    return value
