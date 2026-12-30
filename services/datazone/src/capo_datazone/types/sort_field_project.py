"""Generated from Smithy shape ``com.amazonaws.datazone#SortFieldProject``."""

from typing import Literal, TypeAlias

SortFieldProject: TypeAlias = Literal["NAME",]


# --- restJson1 ser/de ---
def serialize_json(value: SortFieldProject) -> str:
    return value
