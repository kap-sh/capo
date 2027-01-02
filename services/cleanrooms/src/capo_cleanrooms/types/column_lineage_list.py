"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ColumnLineageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.column_lineage_entry

ColumnLineageList: TypeAlias = list[
    "capo_cleanrooms.types.column_lineage_entry.ColumnLineageEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ColumnLineageList:
    import capo_cleanrooms.types.column_lineage_entry

    out: ColumnLineageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.column_lineage_entry._deserialize_json(item))
    return out
