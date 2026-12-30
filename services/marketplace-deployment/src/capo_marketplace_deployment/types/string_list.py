"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#StringList``."""

from typing import TypeAlias

StringList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def serialize_json(value: StringList) -> list:
    return list(value)
