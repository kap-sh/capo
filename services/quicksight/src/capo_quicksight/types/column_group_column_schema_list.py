"""Generated from Smithy shape ``com.amazonaws.quicksight#ColumnGroupColumnSchemaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.column_group_column_schema

ColumnGroupColumnSchemaList: TypeAlias = list[
    "capo_quicksight.types.column_group_column_schema.ColumnGroupColumnSchema"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnGroupColumnSchemaList) -> list:
    import capo_quicksight.types.column_group_column_schema

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.column_group_column_schema._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ColumnGroupColumnSchemaList:
    import capo_quicksight.types.column_group_column_schema

    out: ColumnGroupColumnSchemaList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.column_group_column_schema._deserialize_json(item)
        )
    return out
