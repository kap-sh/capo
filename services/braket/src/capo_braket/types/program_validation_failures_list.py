"""Generated from Smithy shape ``com.amazonaws.braket#ProgramValidationFailuresList``."""

from typing import TypeAlias

ProgramValidationFailuresList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProgramValidationFailuresList:
    return [item for item in data if item is not None]
