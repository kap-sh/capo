"""Generated from Smithy shape ``com.amazonaws.finspacedata#ColumnNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace_data.types.column_name

ColumnNameList: TypeAlias = list["capo_finspace_data.types.column_name.ColumnName"]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ColumnNameList:
    return [item for item in data if item is not None]
