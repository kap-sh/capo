"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#SpecifierList``."""

from typing import TypeAlias

SpecifierList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: SpecifierList) -> list:
    return list(value)
