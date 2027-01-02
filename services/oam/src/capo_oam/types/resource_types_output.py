"""Generated from Smithy shape ``com.amazonaws.oam#ResourceTypesOutput``."""

from typing import TypeAlias

ResourceTypesOutput: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceTypesOutput:
    return [item for item in data if item is not None]
