"""Generated from Smithy shape ``com.amazonaws.ssmincidents#IntegerList``."""

from typing import TypeAlias

IntegerList: TypeAlias = list["int"]


# --- restJson1 ser/de ---
def serialize_json(value: IntegerList) -> list:
    return list(value)
