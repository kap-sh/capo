"""Generated from Smithy shape ``com.amazonaws.inspector2#CisTargetStatusComparison``."""

from typing import Literal, TypeAlias

CisTargetStatusComparison: TypeAlias = Literal["EQUALS",]


# --- restJson1 ser/de ---
def serialize_json(value: CisTargetStatusComparison) -> str:
    return value
