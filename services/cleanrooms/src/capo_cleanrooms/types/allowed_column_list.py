"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AllowedColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.column_name

AllowedColumnList: TypeAlias = list["capo_cleanrooms.types.column_name.ColumnName"]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedColumnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AllowedColumnList:
    return [item for item in data if item is not None]
