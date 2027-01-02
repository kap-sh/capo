"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ColumnsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.column_info

ColumnsList: TypeAlias = list["capo_iotsitewise.types.column_info.ColumnInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ColumnsList:
    import capo_iotsitewise.types.column_info

    out: ColumnsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.column_info._deserialize_json(item))
    return out
