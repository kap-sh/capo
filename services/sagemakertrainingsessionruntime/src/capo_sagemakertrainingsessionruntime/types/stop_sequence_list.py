"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#StopSequenceList``."""

from typing import TypeAlias

StopSequenceList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: StopSequenceList) -> list:
    return list(value)
