"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSetSearchFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_search_filter

DataSetSearchFilterList: TypeAlias = list[
    "capo_quicksight.types.data_set_search_filter.DataSetSearchFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetSearchFilterList) -> list:
    import capo_quicksight.types.data_set_search_filter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.data_set_search_filter._serialize_json(item))
    return out
