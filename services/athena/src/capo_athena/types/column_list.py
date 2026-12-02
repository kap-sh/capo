"""Generated from Smithy shape ``com.amazonaws.athena#ColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.column

ColumnList: TypeAlias = list["capo_athena.types.column.Column"]


# --- restJson1 ser/de ---
def serialize_json(value: ColumnList) -> list:
    import capo_athena.types.column

    out: list = []
    for item in value:
        out.append(capo_athena.types.column.serialize_json(item))
    return out


def deserialize_json(data: list) -> ColumnList:
    import capo_athena.types.column

    out: ColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.column.deserialize_json(item))
    return out
