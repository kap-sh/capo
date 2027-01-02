"""Generated from Smithy shape ``com.amazonaws.athena#ColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.column

ColumnList: TypeAlias = list["capo_athena.types.column.Column"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ColumnList:
    import capo_athena.types.column

    out: ColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.column._deserialize_json(item))
    return out
