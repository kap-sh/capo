"""Generated from Smithy shape ``com.amazonaws.datazone#ProjectProfileAction``."""

from typing import Literal, TypeAlias

ProjectProfileAction: TypeAlias = Literal["DISASSOCIATE",]


# --- restJson1 ser/de ---
def _serialize_json(value: ProjectProfileAction) -> str:
    return value
