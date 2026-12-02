"""Generated from Smithy shape ``com.amazonaws.athena#ColumnInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.column_info

ColumnInfoList: TypeAlias = list["capo_athena.types.column_info.ColumnInfo"]


# --- restJson1 ser/de ---
def serialize_json(value: ColumnInfoList) -> list:
    import capo_athena.types.column_info

    out: list = []
    for item in value:
        out.append(capo_athena.types.column_info.serialize_json(item))
    return out


def deserialize_json(data: list) -> ColumnInfoList:
    import capo_athena.types.column_info

    out: ColumnInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.column_info.deserialize_json(item))
    return out
