"""Generated from Smithy shape ``com.amazonaws.connect#DataTableValueSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.data_table_value_summary

DataTableValueSummaryList: TypeAlias = list[
    "capo_connect.types.data_table_value_summary.DataTableValueSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataTableValueSummaryList:
    import capo_connect.types.data_table_value_summary

    out: DataTableValueSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.data_table_value_summary._deserialize_json(item))
    return out
