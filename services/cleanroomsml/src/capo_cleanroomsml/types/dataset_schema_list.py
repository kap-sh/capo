"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#DatasetSchemaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.column_schema

DatasetSchemaList: TypeAlias = list[
    "capo_cleanroomsml.types.column_schema.ColumnSchema"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DatasetSchemaList) -> list:
    import capo_cleanroomsml.types.column_schema

    out: list = []
    for item in value:
        out.append(capo_cleanroomsml.types.column_schema._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DatasetSchemaList:
    import capo_cleanroomsml.types.column_schema

    out: DatasetSchemaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanroomsml.types.column_schema._deserialize_json(item))
    return out
