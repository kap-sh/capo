"""Generated from Smithy shape ``com.amazonaws.quicksight#RowSortList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.field_sort_options

RowSortList: TypeAlias = list[
    "capo_quicksight.types.field_sort_options.FieldSortOptions"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RowSortList) -> list:
    import capo_quicksight.types.field_sort_options

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.field_sort_options._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RowSortList:
    import capo_quicksight.types.field_sort_options

    out: RowSortList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.field_sort_options._deserialize_json(item))
    return out
