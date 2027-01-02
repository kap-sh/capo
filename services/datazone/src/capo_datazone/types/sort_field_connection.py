"""Generated from Smithy shape ``com.amazonaws.datazone#SortFieldConnection``."""

from typing import Literal, TypeAlias

SortFieldConnection: TypeAlias = Literal["NAME",]


# --- restJson1 ser/de ---
def _serialize_json(value: SortFieldConnection) -> str:
    return value
