"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#ColumnTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.column_type

ColumnTypeList: TypeAlias = list["capo_cleanroomsml.types.column_type.ColumnType"]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnTypeList) -> list:
    import capo_cleanroomsml.types.column_type

    out: list = []
    for item in value:
        out.append(capo_cleanroomsml.types.column_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ColumnTypeList:
    import capo_cleanroomsml.types.column_type

    out: ColumnTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanroomsml.types.column_type._deserialize_json(item))
    return out
