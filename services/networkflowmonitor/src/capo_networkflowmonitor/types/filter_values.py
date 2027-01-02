"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#FilterValues``."""

from typing import TypeAlias

FilterValues: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterValues) -> list:
    return list(value)
