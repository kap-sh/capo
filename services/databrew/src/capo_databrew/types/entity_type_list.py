"""Generated from Smithy shape ``com.amazonaws.databrew#EntityTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.entity_type

EntityTypeList: TypeAlias = list["capo_databrew.types.entity_type.EntityType"]


# --- restJson1 ser/de ---
def _serialize_json(value: EntityTypeList) -> list:
    return list(value)


def _deserialize_json(data: list) -> EntityTypeList:
    return [item for item in data if item is not None]
