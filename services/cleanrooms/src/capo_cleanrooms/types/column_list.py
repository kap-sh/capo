"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.column

ColumnList: TypeAlias = list["capo_cleanrooms.types.column.Column"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ColumnList:
    import capo_cleanrooms.types.column

    out: ColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.column._deserialize_json(item))
    return out
