"""Generated from Smithy shape ``com.amazonaws.connect#DataTableSearchConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.data_table_search_criteria

DataTableSearchConditionList: TypeAlias = list[
    "capo_connect.types.data_table_search_criteria.DataTableSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataTableSearchConditionList) -> list:
    import capo_connect.types.data_table_search_criteria

    out: list = []
    for item in value:
        out.append(capo_connect.types.data_table_search_criteria._serialize_json(item))
    return out
