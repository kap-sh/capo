"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.data_source_summary

DataSourceSummaryList: TypeAlias = list[
    "capo_quicksight.types.data_source_summary.DataSourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSourceSummaryList:
    import capo_quicksight.types.data_source_summary

    out: DataSourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.data_source_summary._deserialize_json(item))
    return out
