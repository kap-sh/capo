"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#TargetFrame``."""

from typing import TypeAlias

TargetFrame: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TargetFrame:
    return [item for item in data if item is not None]
