"""Generated from Smithy shape ``com.amazonaws.datazone#MatchCriteria``."""

from typing import TypeAlias

MatchCriteria: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MatchCriteria:
    return [item for item in data if item is not None]
