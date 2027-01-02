"""Generated from Smithy shape ``com.amazonaws.finspacedata#ColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace_data.types.column_definition

ColumnList: TypeAlias = list[
    "capo_finspace_data.types.column_definition.ColumnDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnList) -> list:
    import capo_finspace_data.types.column_definition

    out: list = []
    for item in value:
        out.append(capo_finspace_data.types.column_definition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ColumnList:
    import capo_finspace_data.types.column_definition

    out: ColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace_data.types.column_definition._deserialize_json(item))
    return out
