"""Generated from Smithy shape ``com.amazonaws.quicksight#ColumnHierarchyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.column_hierarchy

ColumnHierarchyList: TypeAlias = list[
    "capo_quicksight.types.column_hierarchy.ColumnHierarchy"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnHierarchyList) -> list:
    import capo_quicksight.types.column_hierarchy

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.column_hierarchy._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ColumnHierarchyList:
    import capo_quicksight.types.column_hierarchy

    out: ColumnHierarchyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.column_hierarchy._deserialize_json(item))
    return out
