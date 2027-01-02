"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#EntityTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.entity_type

EntityTypeList: TypeAlias = list["capo_cleanroomsml.types.entity_type.EntityType"]


# --- restJson1 ser/de ---
def _serialize_json(value: EntityTypeList) -> list:
    import capo_cleanroomsml.types.entity_type

    out: list = []
    for item in value:
        out.append(capo_cleanroomsml.types.entity_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EntityTypeList:
    import capo_cleanroomsml.types.entity_type

    out: EntityTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanroomsml.types.entity_type._deserialize_json(item))
    return out
