"""Generated from Smithy shape ``com.amazonaws.datazone#FailedQueryProcessingErrorMessages``."""

from typing import TypeAlias

FailedQueryProcessingErrorMessages: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedQueryProcessingErrorMessages:
    return [item for item in data if item is not None]
