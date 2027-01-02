"""Generated from Smithy shape ``com.amazonaws.connect#DataTableSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.data_table_summary

DataTableSummaryList: TypeAlias = list[
    "capo_connect.types.data_table_summary.DataTableSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataTableSummaryList:
    import capo_connect.types.data_table_summary

    out: DataTableSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.data_table_summary._deserialize_json(item))
    return out
