"""Generated from Smithy shape ``com.amazonaws.internetmonitor#FilterList``."""

from typing import TypeAlias

FilterList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterList) -> list:
    return list(value)
