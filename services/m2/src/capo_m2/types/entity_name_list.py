"""Generated from Smithy shape ``com.amazonaws.m2#EntityNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.entity_name

EntityNameList: TypeAlias = list["capo_m2.types.entity_name.EntityName"]


# --- restJson1 ser/de ---
def _serialize_json(value: EntityNameList) -> list:
    return list(value)
