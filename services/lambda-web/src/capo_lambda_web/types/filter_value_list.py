"""Generated from Smithy shape ``com.amazonaws.lambdaweb#FilterValueList``."""

from typing import TypeAlias

FilterValueList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterValueList) -> list:
    return list(value)
